import json
import time as py_time
import uuid
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path

import httpx
import pytest
from sqlalchemy import select

from database import VN_TZ
from models import CsvRowKind, Event, EventDomain, EventKind, EventSource, ParsedCsvRow, Proposal, ProposalStatus, Reminder, Weekday
from routers import assistant as assistant_router
from services import nlu, parser, privacy, rag, search_engine, security, validator
from services.normalizer import normalize_text
from services.temporal import resolve_date_hint


REAL_HTTPX_CLIENT = httpx.Client


def _register(client, prefix: str = "cov") -> dict:
    """register a fresh test user and return id and auth headers."""
    uname = f"{prefix}_{uuid.uuid4().hex[:8]}"
    res = client.post(
        "/api/v1/auth/register",
        json={"username": uname, "password": "StrongPass@2026", "display_name": "Coverage User"},
    )
    assert res.status_code == 201, res.text
    body = res.json()
    return {"id": body["user_id"], "h": {"Authorization": f"Bearer {body['access_token']}"}}


def _mock_llm(monkeypatch, answer_text: str) -> None:
    """route outbound httpx calls in search_engine to an in-memory mock response."""
    def _factory(*args, **kwargs):
        return REAL_HTTPX_CLIENT(
            transport=httpx.MockTransport(
                lambda req: httpx.Response(200, json={"choices": [{"message": {"content": answer_text}}]})
            )
        )

    monkeypatch.setattr(search_engine.httpx, "Client", _factory)


# ---------------------------------------------------------------------------
# events router lifecycle & preferences edge cases
# ---------------------------------------------------------------------------


def test_events_edge_cases_and_preferences_bounds(client):
    u = _register(client, "evt_cov")

    # whitespace-only title -> 422
    bad_title = client.post(
        "/api/v1/events",
        headers=u["h"],
        json={
            "title": "   ",
            "kind": "TASK",
            "start_time": "2026-10-20T08:00:00+07:00",
            "end_time": "2026-10-20T09:00:00+07:00",
        },
    )
    assert bad_title.status_code == 422

    # naive timestamps default to +07:00; exam sets is_hard=True
    res_exam = client.post(
        "/api/v1/events",
        headers=u["h"],
        json={
            "title": "Thi giua ky",
            "kind": "EXAM",
            "start_time": "2026-10-25T07:30:00",
            "end_time": "2026-10-25T09:30:00",
        },
    )
    assert res_exam.status_code == 201, res_exam.text
    exam = res_exam.json()
    assert exam["is_hard"] is True
    assert exam["start_time"].endswith("+07:00")

    # soft event patch: title, room, invalid date -> 422, end <= start -> 400
    res_task = client.post(
        "/api/v1/events",
        headers=u["h"],
        json={
            "title": "Doc sach",
            "kind": "EVENT",
            "start_time": "2026-10-26T14:00:00+07:00",
            "end_time": "2026-10-26T15:00:00+07:00",
        },
    )
    assert res_task.status_code == 201
    ev_id = res_task.json()["id"]

    assert client.patch(
        f"/api/v1/events/{ev_id}",
        headers=u["h"],
        json={"title": "Doc sach chieu", "room": "Thu vien"},
    ).json()["room"] == "Thu vien"

    assert client.patch(
        f"/api/v1/events/{ev_id}",
        headers=u["h"],
        json={"start_time": "invalid-dt"},
    ).status_code == 422

    # deadline patch preserves zero duration whether only start or only end is supplied
    dl = client.post(
        "/api/v1/events",
        headers=u["h"],
        json={
            "title": "Nop bao cao",
            "kind": "DEADLINE",
            "start_time": "2026-10-28T23:00:00+07:00",
            "end_time": "2026-10-28T23:00:00+07:00",
        },
    ).json()
    p1 = client.patch(
        f"/api/v1/events/{dl['id']}",
        headers=u["h"],
        json={"start_time": "2026-10-29T20:00:00+07:00"},
    ).json()
    assert p1["start_time"] == p1["end_time"]

    p2 = client.patch(
        f"/api/v1/events/{dl['id']}",
        headers=u["h"],
        json={"end_time": "2026-10-29T22:00:00+07:00"},
    ).json()
    assert p2["start_time"] == p2["end_time"] == "2026-10-29T22:00:00+07:00"

    # reminder-audit creates then updates existing reminder record
    r1 = client.post(f"/api/v1/events/{ev_id}/reminder-audit", headers=u["h"], json={"offset_minutes": 15})
    r2 = client.post(f"/api/v1/events/{ev_id}/reminder-audit", headers=u["h"], json={"offset_minutes": 45})
    assert r1.status_code == 200 and r2.status_code == 200
    assert r2.json()["offset_minutes"] == 45

    # preferences clamping & explicit sleep_start/sleep_end fields
    pref_res = client.post(
        "/api/v1/user/preferences",
        headers=u["h"],
        json={
            "sleep_start": "23:45",
            "sleep_end": "07:15",
            "min_break_minutes": -10,
            "max_block_minutes": 999,
        },
    )
    assert pref_res.status_code == 200
    pref_body = pref_res.json()
    assert pref_body["sleep_start"] == "23:45"
    assert pref_body["sleep_end"] == "07:15"
    assert pref_body["min_break_minutes"] == 0
    assert pref_body["max_block_minutes"] == 720

    # run end<=start rejection last so dirty orm time mutation in shared test session stays isolated
    assert client.patch(
        f"/api/v1/events/{ev_id}",
        headers=u["h"],
        json={"start_time": "2026-10-26T16:00:00+07:00"},
    ).status_code == 400


# ---------------------------------------------------------------------------
# search endpoints & search_engine coverage + b-16 & b-17 regressions
# ---------------------------------------------------------------------------


def test_search_events_filters_semantic_and_b16_redirect(client):
    u = _register(client, "search_cov")

    # check query parser features
    now_ref = datetime(2026, 10, 19, 8, 0, tzinfo=VN_TZ)
    q_meta = search_engine.optimize_search_query("lịch thi xstk chiều mai phòng B1.02", now_ref)
    assert q_meta["kind"] == EventKind.EXAM
    assert q_meta["time_of_day"] == "afternoon"
    assert q_meta["room_hint"] == "B1.02"
    assert "xác suất thống kê" in q_meta["normalized_query"]

    # seed sample events across categories
    for payload in [
        {
            "title": "Xác suất thống kê",
            "kind": "CLASS",
            "start_time": "2026-10-20T07:30:00+07:00",
            "end_time": "2026-10-20T09:30:00+07:00",
            "room": "B1.02",
        },
        {
            "title": "Thi cuối kỳ CTDL",
            "kind": "EXAM",
            "start_time": "2026-10-21T13:30:00+07:00",
            "end_time": "2026-10-21T15:30:00+07:00",
            "room": "E202",
        },
        {
            "title": "Sinh hoạt câu lạc bộ",
            "kind": "EVENT",
            "start_time": "2026-10-22T18:00:00+07:00",
            "end_time": "2026-10-22T20:00:00+07:00",
            "room": "Hoi truong",
        },
    ]:
        assert client.post("/api/v1/events", headers=u["h"], json=payload).status_code == 201

    # empty query returns seeded events via sql path
    all_res = client.get("/api/v1/search/events", headers=u["h"], params={"q": ""})
    assert all_res.status_code == 200 and all_res.json()["total"] == 3

    # invalid time range rejected
    bad_range = client.get(
        "/api/v1/search/events",
        headers=u["h"],
        params={"q": "xstk", "start_from": "2026-10-22T10:00:00+07:00", "end_until": "2026-10-20T10:00:00+07:00"},
    )
    assert bad_range.status_code == 422

    # abbreviation & semantic concept matching + room/kind filter
    math_res = client.get("/api/v1/search/events", headers=u["h"], params={"q": "toan", "room": "B1"})
    assert math_res.status_code == 200
    assert any("Xác suất thống kê" in ev["title"] for ev in math_res.json()["events"])

    exam_res = client.get("/api/v1/search/events", headers=u["h"], params={"q": "ctdl", "kind": "EXAM"})
    assert exam_res.status_code == 200 and exam_res.json()["total"] == 1

    # b-16: scheduling commands in search tab must redirect to chat_home
    for cmd in ("xếp 2 tiếng học bài", "lên lịch học bài ngày mai", "schedule 2 hours study"):
        redir = client.get("/api/v1/search/events", headers=u["h"], params={"q": cmd})
        assert redir.status_code == 200
        body = redir.json()
        assert body["redirect_target"] == "chat_home"
        assert body["redirect_button_label"] == "AI Assistant"

    # genuine schedule queries must not redirect
    for qry in ("what is my schedule today", "lịch thi xstk"):
        normal = client.get("/api/v1/search/events", headers=u["h"], params={"q": qry})
        assert normal.status_code == 200 and normal.json()["redirect_target"] is None

    # /search/free-slots valid and invalid window
    ok_free = client.post(
        "/api/v1/search/free-slots",
        headers=u["h"],
        json={
            "window_start": "2026-10-23T06:30:00+07:00",
            "window_end": "2026-10-23T12:00:00+07:00",
            "duration_minutes": 60,
        },
    )
    assert ok_free.status_code == 200 and ok_free.json()["total"] >= 1

    bad_free = client.post(
        "/api/v1/search/free-slots",
        headers=u["h"],
        json={
            "window_start": "2026-10-23T12:00:00+07:00",
            "window_end": "2026-10-23T10:00:00+07:00",
            "duration_minutes": 60,
        },
    )
    assert bad_free.status_code == 422


def test_academic_rag_b17_refusal_clears_citations_and_upload_validation(client, monkeypatch, tmp_path):
    u = _register(client, "rag_cov")
    monkeypatch.setattr(rag, "RAG_DIR", tmp_path)

    # shared academic KB upload endpoint is removed (404), and unsupported extension raises ValueError in loader
    removed = client.post(
        "/api/v1/search/academic/documents",
        headers=u["h"],
        files={"file": ("quy_che.txt", b"Quy che 138 tin chi", "text/plain")},
    )
    assert removed.status_code == 404
    with pytest.raises(ValueError):
        search_engine.ingest_academic_document(b"dummy", "sheet.xlsx")

    # seed academic doc so retrieval returns hits
    handbook = "Quy chế đào tạo đại học KHTN: sinh viên cần tích lũy đủ 138 tín chỉ để tốt nghiệp.\n".encode("utf-8")
    assert search_engine.ingest_academic_document(handbook, "quy_che.txt") >= 1

    # empty whitespace query -> english validation prompt
    empty_q = search_engine.ask_academic_knowledge_base("   ", directory=tmp_path)
    assert empty_q["answer"] == "Please enter an academic question."

    # b-17: when llm states the context does not mention the topic, drop unrelated citations
    _mock_llm(monkeypatch, "Tài liệu không đề cập đến mức lương lập trình viên tại Mỹ.")
    refusal = client.post(
        "/api/v1/search/academic/ask",
        headers=u["h"],
        json={"query": "Quy định đào tạo về lương lập trình viên tại Mỹ là bao nhiêu?"},
    )
    assert refusal.status_code == 200
    body = refusal.json()
    assert body["fallback_mode"] is False
    assert body["citations"] == []


# ---------------------------------------------------------------------------
# regression tests for fixed qa bugs (b-02..b-15)
# ---------------------------------------------------------------------------


def test_b02_b03_b04_parser_timezone_and_bom_regressions():
    header = "course_code,title,weekday,start_time,end_time,room,first_date,last_date,kind\n"
    # b-02 + b-04: timezone suffixes on start/end must be isolated without crashing
    for s_t, e_t in (("08:00Z", "10:00"), ("08:00", "10:00Z"), ("08:00+07:00", "10:00"), ("08:00Z", "10:00Z")):
        content = f"{header}CSC101,Intro,MON,{s_t},{e_t},A1,2026-09-07,2026-12-14,CLASS\n"
        res = parser.parse_timetable_content(content, "tz.csv")
        assert len(res.valid_rows) == 0
        assert len(res.invalid_rows) == 1
        assert res.invalid_rows[0].error_code in {"INVALID_START_TIME", "INVALID_END_TIME"}

    # b-03: utf-8 bom header parses cleanly
    bom_bytes = ("\ufeff" + header + "CSC101,Intro,MON,08:00,10:00,A1,2026-09-07,2026-12-14,CLASS\n").encode("utf-8")
    res_bom = parser.parse_timetable_file(bom_bytes, "excel_bom.csv")
    assert len(res_bom.valid_rows) == 1
    assert res_bom.invalid_rows == []


def test_b05_b06_nlu_delete_variants_and_english_queries():
    assert nlu.rule_based_understand("xoá buổi gym hôm nay").intent == "delete_event"
    assert nlu.rule_based_understand("huỷ lịch học nhóm").intent == "delete_event"
    assert nlu.rule_based_understand("what is on my schedule today").intent == "query_schedule"
    assert nlu.rule_based_understand("show my schedule for tomorrow").intent == "query_schedule"
    assert nlu.rule_based_understand("schedule 2 hours study tomorrow").intent == "schedule_task"


def test_b07_validator_sweep_line_equivalence_and_speed():
    # build 120 rows across monday/tuesday to exercise sweep-line speed and overnight existing check
    incoming = [
        ParsedCsvRow(
            line_number=i + 2,
            title=f"Course {i}",
            kind=CsvRowKind.CLASS,
            start_time=time(7 + (i % 10), 0),
            end_time=time(8 + (i % 10), 0),
            first_date=date(2026, 9, 7),
            last_date=date(2026, 12, 14),
            course_code=f"CS{i:03d}",
            weekday=Weekday.MON if i % 2 == 0 else Weekday.TUE,
            room=f"B{i}",
        )
        for i in range(120)
    ]
    # include an overnight existing event touching monday morning
    existing = [
        EventDomain(
            id=1,
            owner_id=1,
            title="Overnight Maintenance",
            start_time=datetime(2026, 9, 6, 22, 0, tzinfo=VN_TZ),
            end_time=datetime(2026, 9, 7, 7, 30, tzinfo=VN_TZ),
            kind=EventKind.EVENT,
            source=EventSource.MANUAL,
            is_hard=False,
        )
    ]
    t0 = py_time.perf_counter()
    res = validator.detect_import_conflicts(incoming, existing)
    elapsed = py_time.perf_counter() - t0
    assert elapsed < 0.5
    assert len(res["conflict_cards"]) > 0
    assert any(c["option_b"] == existing[0] for c in res["conflict_cards"])


def test_b08_b09_b12_b15_security_rag_and_deadlock_fixes(monkeypatch, tmp_path):
    # b-08: production mode refuses default jwt secret
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.delenv("JWT_SECRET_KEY", raising=False)
    monkeypatch.setattr(security, "JWT_SECRET_KEY", security._DEFAULT_JWT_SECRET)
    with pytest.raises(RuntimeError):
        security.validate_security_config()

    # b-09: plain json VectorIndex persists chunks and resets cleanly on corrupted file
    monkeypatch.setenv("APP_ENV", "development")
    idx = rag.VectorIndex(11, tmp_path)
    idx.replace_source("doc1", ["Cau truc du lieu va giai thuat thu 2"])
    reloaded = rag.VectorIndex(11, tmp_path)
    assert len(reloaded) == 1
    assert json.loads(idx.path.read_text(encoding="utf-8"))[0]["source"] == "doc1"
    idx.path.write_text("not-valid-json", encoding="utf-8")
    corrupted = rag.VectorIndex(11, tmp_path)
    assert len(corrupted) == 0
    corrupted.replace_source("doc2", ["new payload"])
    assert len(rag.VectorIndex(11, tmp_path)) == 1
    corrupted.clear()
    assert not corrupted.path.exists()

    # b-12: weekday separation & abbreviation matching while keeping accent invariance
    assert rag.embed("đồ án") == rag.embed("do an")
    v_ctdl = rag.embed("ctdl")
    v_full = rag.embed("Cấu trúc dữ liệu và giải thuật")
    assert sum(a * b for a, b in zip(v_ctdl, v_full)) >= 0.45
    v_t7 = rag.embed("thứ 7")
    v_t2 = rag.embed("thứ 2")
    v_sat = rag.embed("saturday")
    assert sum(a * b for a, b in zip(v_t7, v_sat)) > 0.99
    assert sum(a * b for a, b in zip(v_t7, v_t2)) < 0.30

    # b-15: runtime ddl helper removed from assistant router
    assert not hasattr(assistant_router, "_ensure_clarification_table")


def test_reschedule_afternoon_not_redirected_and_query_does_not_mutate_parent(client, db_session, monkeypatch):
    u = _register(client, "resched_guard")
    replies = iter([
        {"intent": "schedule_task", "title": "play basketball", "duration_minutes": 60, "date_hint": "tomorrow"},
        {"intent": "query_schedule", "preferred_time_of_day": "afternoon"},
        {"intent": "schedule_task", "title": "play basketball", "duration_minutes": 60, "date_hint": "tomorrow"},
        {"intent": "query_schedule"},
    ])
    monkeypatch.setattr(
        nlu.httpx,
        "Client",
        lambda *a, **kw: REAL_HTTPX_CLIENT(
            transport=httpx.MockTransport(
                lambda req: httpx.Response(200, json={"choices": [{"message": {"content": json.dumps(next(replies))}}]})
            )
        ),
    )

    # 1. initial proposal at 8am tomorrow -> rescheduled cleanly by "in the afternoon please" even if llm returned query_schedule
    p1_res = client.post(
        "/api/v1/assistant/understand",
        headers=u["h"],
        json={"prompt": "play basketball 1 hour tomorrow at 8am"},
    )
    assert p1_res.status_code == 200
    p1_id = p1_res.json()["proposal"]["id"]

    resched = client.post(
        "/api/v1/assistant/understand",
        headers=u["h"],
        json={"prompt": "in the afternoon please", "reschedule_proposal_id": p1_id},
    )
    assert resched.status_code == 200
    r_body = resched.json()
    assert r_body["redirect_target"] is None
    assert r_body["nlu"]["intent"] == "reschedule"
    assert r_body["proposal"] is not None
    p1_row = db_session.get(Proposal, p1_id)
    assert p1_row is not None and p1_row.status == ProposalStatus.RESCHEDULED

    # 2. explicit schedule query during reschedule redirects without mutating parent status to RESCHEDULED
    p2_res = client.post(
        "/api/v1/assistant/understand",
        headers=u["h"],
        json={"prompt": "play basketball 1 hour tomorrow at 8am"},
    )
    assert p2_res.status_code == 200
    p2_id = p2_res.json()["proposal"]["id"]

    q_res = client.post(
        "/api/v1/assistant/understand",
        headers=u["h"],
        json={"prompt": "tuần này mình có lịch gì?", "reschedule_proposal_id": p2_id},
    )
    assert q_res.status_code == 200
    q_body = q_res.json()
    assert q_body["redirect_target"] == "search_home"
    assert q_body["proposal"] is None
    p2_row = db_session.get(Proposal, p2_id)
    assert p2_row is not None and p2_row.status == ProposalStatus.PROPOSED


def test_parse_preview_prefill_and_resolve_preview_batch_dates(client):
    # use an unmapped future semester so missing dates still exercise the manual prefill + resolve-preview path
    u = _register(client, "prev_user")
    hcmus_csv = (
        "Mã MH,Tên MH,Học Kỳ,Lịch LT,Lịch TH\n"
        'CSC10008,Mạng máy tính,1/29-30,"T4 07:30-09:10 (C.45)\nT6 07:30-09:10 (I.44)",\n'
        "BAA00030,Giáo dục quốc phòng - An ninh,1/29-30,,\n"
    ).encode("utf-8")

    prev = client.post(
        "/api/v1/ingestion/parse-preview",
        headers=u["h"],
        files={"file": ("tkb_hcmus.csv", hcmus_csv, "text/csv")},
    )
    assert prev.status_code == 200, prev.text
    p_body = prev.json()
    assert p_body["valid_count"] == 0
    assert p_body["invalid_count"] == 3

    inv = p_body["invalid_rows"]
    missing_date_rows = [r for r in inv if r["error_code"] == "EMPTY_FIRST_DATE"]
    no_sched_rows = [r for r in inv if r["error_code"] == "NO_SCHEDULE_PUBLISHED"]
    assert len(missing_date_rows) == 2
    assert len(no_sched_rows) == 1
    assert {r["prefill"]["weekday"] for r in missing_date_rows} == {"WED", "FRI"}
    assert {r["prefill"]["room"] for r in missing_date_rows} == {"C.45", "I.44"}

    corrected = []
    for r in missing_date_rows:
        item = dict(r["prefill"])
        item["line_number"] = r["line_number"]
        item["first_date"] = "2026-09-28"
        item["last_date"] = "2026-12-12"
        corrected.append(item)

    res = client.post(
        "/api/v1/ingestion/resolve-preview",
        headers=u["h"],
        json={
            "import_batch_id": p_body["import_batch_id"],
            "valid_rows": [],
            "corrected_rows": corrected,
            "skipped_line_numbers": [r["line_number"] for r in no_sched_rows],
        },
    )
    assert res.status_code == 200, res.text
    r_body = res.json()
    assert r_body["total_accepted"] == 2
    assert {row["weekday"] for row in r_body["all_valid_rows"]} == {"WED", "FRI"}
    assert {row["room"] for row in r_body["all_valid_rows"]} == {"C.45", "I.44"}


def test_event_patch_atomic_deadline_and_reminder_cleanup(client, db_session):
    u = _register(client, "patch_reg")
    ev = client.post(
        "/api/v1/events",
        headers=u["h"],
        json={
            "title": "Study Session",
            "kind": "TASK",
            "start_time": "2026-11-28T09:00:00+07:00",
            "end_time": "2026-11-28T10:30:00+07:00",
            "is_important": True,
        },
    ).json()
    ev_id = ev["id"]

    # arm and deliver reminder, then verify invalid range rolls back atomically
    assert client.post(f"/api/v1/events/{ev_id}/reminder-audit", headers=u["h"], json={"offset_minutes": 30}).status_code == 200
    assert client.post(f"/api/v1/reminders/{ev_id}/delivered", headers=u["h"], json={}).status_code == 200

    bad = client.patch(
        f"/api/v1/events/{ev_id}",
        headers=u["h"],
        json={"start_time": "2026-11-28T15:00:00+07:00", "end_time": "2026-11-28T14:00:00+07:00", "title": "ShouldRollback"},
    )
    assert bad.status_code == 400
    ev_row = db_session.get(Event, ev_id)
    assert ev_row is not None and ev_row.title == "Study Session"

    # disabling importance deletes delivered reminders too
    off = client.patch(f"/api/v1/events/{ev_id}", headers=u["h"], json={"is_important": False})
    assert off.status_code == 200
    assert db_session.scalar(select(Reminder).where(Reminder.event_id == ev_id)) is None

    # deadline time edits remain permitted
    dl = client.post(
        "/api/v1/events",
        headers=u["h"],
        json={
            "title": "Submit HW",
            "kind": "DEADLINE",
            "start_time": "2026-11-29T23:00:00+07:00",
            "end_time": "2026-11-29T23:00:00+07:00",
        },
    ).json()
    dl_edit = client.patch(
        f"/api/v1/events/{dl['id']}",
        headers=u["h"],
        json={"start_time": "2026-11-29T21:00:00+07:00", "end_time": "2026-11-29T21:00:00+07:00"},
    )
    assert dl_edit.status_code == 200


def test_reminder_scheduled_auto_creates_missing_and_preserves_idor(client):
    u1 = _register(client, "rem_own")
    u2 = _register(client, "rem_other")
    ev = client.post(
        "/api/v1/events",
        headers=u1["h"],
        json={
            "title": "Lab Prep",
            "kind": "TASK",
            "start_time": "2026-11-30T09:00:00+07:00",
            "end_time": "2026-11-30T10:00:00+07:00",
            "is_important": False,
        },
    ).json()
    ev_id = ev["id"]

    # /delivered still returns 404 before any reminder exists, while /scheduled auto-creates for owner
    assert client.post(f"/api/v1/reminders/{ev_id}/delivered", headers=u1["h"], json={}).status_code == 404
    assert client.post(f"/api/v1/reminders/{ev_id}/scheduled", headers=u2["h"], json={}).status_code == 404
    ok = client.post(f"/api/v1/reminders/{ev_id}/scheduled", headers=u1["h"], json={})
    assert ok.status_code == 200 and ok.json()["event_id"] == ev_id


def test_assistant_reset_wide_window_english_dates_and_normalizer(client, monkeypatch):
    u = _register(client, "ai_cov")

    # pure english tokens must not be rewritten into vietnamese diacritics
    assert "gap" in normalize_text("Mind the gap vs other").text.lower()
    assert nlu.rule_based_understand("play soccer on Friday from 2pm to 5pm for 1 hour").title == "play soccer"
    assert nlu.rule_based_understand("I want to play Identity V morning at 9am, schedule it").title == "play Identity V"
    assert nlu.rule_based_understand("I want to play Identity V in the morning, help me schedule it").title == "play Identity V"
    assert nlu.rule_based_understand("I also have a conference on Sunday, help me schedule it").title == "conference"

    # english weekday & iso date resolution
    ref = datetime(2026, 11, 24, 9, 0, tzinfo=VN_TZ)  # tuesday
    assert resolve_date_hint("Friday", ref).start == date(2026, 11, 27)
    assert resolve_date_hint("2026-12-18", ref).start == date(2026, 12, 18)

    replies = iter([
        {"intent": "schedule_task", "title": "học bài", "duration_minutes": None, "date_hint": "tomorrow"},
        {"intent": "schedule_task", "title": "play soccer", "duration_minutes": 60, "date_hint": "Friday"},
        {"intent": "schedule_task", "title": None, "duration_minutes": 120, "date_hint": None},
    ])
    monkeypatch.setattr(
        nlu.httpx,
        "Client",
        lambda *a, **kw: REAL_HTTPX_CLIENT(
            transport=httpx.MockTransport(
                lambda req: httpx.Response(200, json={"choices": [{"message": {"content": json.dumps(next(replies))}}]})
            )
        ),
    )

    # 1. ask without duration -> pending clarification, then wide clock window (3h for 1h task -> 60m slot)
    r1 = client.post("/api/v1/assistant/understand", headers=u["h"], json={"prompt": "Xếp lịch học bài ngày mai"})
    assert r1.status_code == 200 and r1.json()["nlu"]["needs_clarification"] is True

    rst = client.post("/api/v1/assistant/reset", headers=u["h"])
    assert rst.status_code == 200

    r_wide = client.post(
        "/api/v1/assistant/understand",
        headers=u["h"],
        json={"prompt": "play soccer on Friday from 2pm to 5pm for 1 hour"},
    )
    assert r_wide.status_code == 200
    prop = r_wide.json()["proposal"]
    assert prop is not None
    mins = (datetime.fromisoformat(prop["end_time"]) - datetime.fromisoformat(prop["start_time"])).total_seconds() / 60
    assert mins == 60

    # reset_context=True discards any leftover clarification before a new request
    r_dur = client.post("/api/v1/assistant/understand", headers=u["h"], json={"prompt": "2 hours", "reset_context": True})
    assert r_dur.status_code == 200 and r_dur.json()["proposal"] is None and r_dur.json()["nlu"]["needs_clarification"] is True


def test_search_date_word_boundary_ctdl_not_thursday():
    meta = search_engine.optimize_search_query("ctdl", datetime(2026, 11, 24, 9, 0, tzinfo=VN_TZ))
    assert meta["date_hint"] is None and meta["window_start"] is None


def test_casual_durations_and_one_sided_clock_bounds():
    cases = [
        ("one and a half hr", 90),
        ("1 n a half pls", 90),
        ("an hour and a half", 90),
        ("1 hr n a half", 90),
        ("two and a half hours", 150),
        ("half an hour", 30),
        ("half hr", 30),
        ("a quarter of an hour", 15),
        ("a couple hours", 120),
        ("one hr", 60),
        ("thirty mins", 30),
        ("45m", 45),
        ("1h30m", 90),
        ("một tiếng rưỡi", 90),
        ("nửa tiếng", 30),
    ]
    for phrase, expected in cases:
        assert nlu.extract_duration_minutes(phrase) == expected, phrase
        assert nlu.has_duration_phrase(phrase) is True, phrase

    bare_res = nlu.rule_based_understand("1 n a half pls")
    assert bare_res.intent == "schedule_task"
    assert bare_res.duration_minutes == 90
    assert bare_res.title is None

    titled_res = nlu.rule_based_understand("play basketball for one and a half hr")
    assert titled_res.intent == "schedule_task"
    assert titled_res.duration_minutes == 90
    assert titled_res.title == "play basketball"

    # one-sided clock bounds must constrain requested_start/end without inventing fake duration
    assert nlu.parse_clock_constraint("i want to play on dec 26, after 3pm") == (900, 1380)
    assert nlu.extract_time_range_minutes("i want to play on dec 26, after 3pm") is None
    assert nlu.parse_clock_constraint("before 5pm") == (360, 1020)
    assert nlu.parse_clock_constraint("sau 3h") == (900, 1380)
    assert nlu.parse_clock_constraint("at 4pm") == (960, 1380)


def test_reschedule_after_3pm_does_not_redirect_to_search(client, monkeypatch):
    from datetime import timedelta

    u = _register(client, "resched_3pm")
    target_day = datetime.now(VN_TZ).date() + timedelta(days=20)
    day_hint = target_day.strftime("%b %d").lower()
    target_day_2 = target_day + timedelta(days=2)
    day_hint_2 = target_day_2.strftime("%b %d").lower()

    replies = iter([
        {"intent": "schedule_task", "title": "play basketball", "duration_minutes": 90, "date_hint": None},
        {"intent": "reschedule", "title": None, "duration_minutes": None, "date_hint": day_hint},
        {"intent": "reschedule", "title": None, "duration_minutes": None, "date_hint": day_hint_2},
        {"intent": "query_schedule", "title": None, "duration_minutes": None, "date_hint": None},
    ])
    monkeypatch.setattr(
        nlu.httpx,
        "Client",
        lambda *a, **kw: REAL_HTTPX_CLIENT(
            transport=httpx.MockTransport(
                lambda req: httpx.Response(200, json={"choices": [{"message": {"content": json.dumps(next(replies))}}]})
            )
        ),
    )

    # 1. initial proposal
    r1 = client.post(
        "/api/v1/assistant/understand",
        headers=u["h"],
        json={"prompt": "play basketball 1.5 hr"},
    )
    assert r1.status_code == 200
    p1 = r1.json()["proposal"]
    assert p1 is not None

    # 2. reschedule with date + "after 3pm" -> must land >= 15:00 on target_day
    r2 = client.post(
        "/api/v1/assistant/understand",
        headers=u["h"],
        json={"prompt": f"i want to play on {day_hint}, after 3pm", "reschedule_proposal_id": p1["id"]},
    )
    assert r2.status_code == 200
    body2 = r2.json()
    assert body2["redirect_target"] is None
    p2 = body2["proposal"]
    assert p2 is not None
    p2_start = datetime.fromisoformat(p2["start_time"]).astimezone(VN_TZ)
    assert p2_start.date() == target_day
    assert p2_start.hour >= 15

    # 3. reschedule to target_day_2 without time constraint (gets < 15:00 slot like 08:00/12:00),
    # then reschedule with bare "after 3pm please" while LLM guesses query_schedule -> must stay on target_day_2 & >= 15:00
    r3 = client.post(
        "/api/v1/assistant/understand",
        headers=u["h"],
        json={"prompt": f"i want to play on {day_hint_2}", "reschedule_proposal_id": p2["id"]},
    )
    assert r3.status_code == 200 and r3.json()["proposal"] is not None
    p3 = r3.json()["proposal"]

    r4 = client.post(
        "/api/v1/assistant/understand",
        headers=u["h"],
        json={"prompt": "after 3pm please", "reschedule_proposal_id": p3["id"]},
    )
    assert r4.status_code == 200
    body4 = r4.json()
    assert body4["redirect_target"] is None
    p4 = body4["proposal"]
    assert p4 is not None
    p4_start = datetime.fromisoformat(p4["start_time"]).astimezone(VN_TZ)
    assert p4_start.date() == target_day_2
    assert p4_start.hour >= 15


def test_academic_rag_vietnamese_vs_english_bilingual_policy(client, monkeypatch, tmp_path):
    u = _register(client, "rag_bilingual")
    monkeypatch.setattr(rag, "RAG_DIR", tmp_path)

    handbook = (
        "Quy chế học vụ ngành Công nghệ Thông tin (CNTT): Sinh viên cần tích lũy tối thiểu 138 tín chỉ "
        "và đạt chuẩn ngoại ngữ đầu ra để xét tốt nghiệp.\n"
    ).encode("utf-8")
    assert search_engine.ingest_academic_document(handbook, "quy_che_cntt.txt") >= 1

    # language detector must skip accented Vietnamese, unaccented Vietnamese, and course codes
    assert search_engine._is_english_academic_query("Điều kiện tốt nghiệp ngành CNTT?") is False
    assert search_engine._is_english_academic_query("hoc phi mot tin chi bao nhieu") is False
    assert search_engine._is_english_academic_query("dieu kien tot nghiep cntt") is False
    assert search_engine._is_english_academic_query("giang vien le hoai bac") is False
    assert search_engine._is_english_academic_query("CSC10004") is False
    assert search_engine._is_english_academic_query("How many credits are required to graduate in CNTT?") is True

    prompts_seen: list[list[dict]] = []

    def dispatch(request: httpx.Request) -> httpx.Response:
        body = json.loads(request.content)
        msgs = body.get("messages") or []
        prompts_seen.append(msgs)
        sys_msg = msgs[0]["content"] if msgs else ""
        if "concise Vietnamese search keywords" in sys_msg:
            return httpx.Response(200, json={"choices": [{"message": {"content": "điều kiện tốt nghiệp tín chỉ công nghệ thông tin"}}]})
        return httpx.Response(200, json={"choices": [{"message": {"content": "Sinh viên ngành CNTT cần tích lũy tối thiểu 138 tín chỉ để xét tốt nghiệp."}}]})

    monkeypatch.setattr(
        search_engine.httpx,
        "Client",
        lambda *a, **kw: REAL_HTTPX_CLIENT(transport=httpx.MockTransport(dispatch)),
    )

    # 1. unaccented Vietnamese -> 0 translation calls (only 1 synthesis call), Vietnamese output, NO English note
    res_vn_unacc = client.post(
        "/api/v1/search/academic/ask",
        headers=u["h"],
        json={"query": "dieu kien tot nghiep nganh cntt"},
    )
    assert res_vn_unacc.status_code == 200
    b_vn = res_vn_unacc.json()
    assert len(prompts_seen) == 1
    assert search_engine.ENGLISH_QUERY_VN_OUTPUT_NOTE not in b_vn["answer"]
    assert "138 tín chỉ" in b_vn["answer"]

    # 2. English query -> calls EN->VN keyword translation + VN RAG synthesis, preserves Vietnamese answer + English note
    prompts_seen.clear()
    res_en = client.post(
        "/api/v1/search/academic/ask",
        headers=u["h"],
        json={"query": "What is the minimum credit requirement for graduation in CNTT?"},
    )
    assert res_en.status_code == 200
    b_en = res_en.json()
    assert len(prompts_seen) == 2
    assert prompts_seen[1][0]["content"].find("in Vietnamese") != -1
    assert b_en["answer"].startswith(search_engine.ENGLISH_QUERY_VN_OUTPUT_NOTE)
    assert "138 tín chỉ" in b_en["answer"]

    # 3. English query when translation LLM times out -> falls back cleanly to static _KB_ABBREVIATIONS without crash
    def trans_timeout_rag_ok(request: httpx.Request) -> httpx.Response:
        body = json.loads(request.content)
        msgs = body.get("messages") or []
        sys_msg = msgs[0]["content"] if msgs else ""
        if "concise Vietnamese search keywords" in sys_msg:
            raise httpx.ReadTimeout("translation timed out")
        return httpx.Response(200, json={"choices": [{"message": {"content": "Theo quy chế, cần tối thiểu 138 tín chỉ để xét tốt nghiệp."}}]})

    monkeypatch.setattr(
        search_engine.httpx,
        "Client",
        lambda *a, **kw: REAL_HTTPX_CLIENT(transport=httpx.MockTransport(trans_timeout_rag_ok)),
    )
    res_en_dict_fb = client.post(
        "/api/v1/search/academic/ask",
        headers=u["h"],
        json={"query": "How many credits for graduation in CNTT?"},
    )
    assert res_en_dict_fb.status_code == 200
    b_en_fb = res_en_dict_fb.json()
    assert b_en_fb["fallback_mode"] is False
    assert b_en_fb["answer"].startswith(search_engine.ENGLISH_QUERY_VN_OUTPUT_NOTE)
    assert "138 tín chỉ" in b_en_fb["answer"]


def test_academic_fallback_dedup_language_urls_and_sentence_chunking(client, monkeypatch, tmp_path):
    # 1. ambiguous Vietnamese phrases must NOT trigger English detection or English note
    for vn_phrase in ("mang may tinh", "may tinh mang", "diem ren luyen", "dinh ba tien"):
        assert search_engine._is_english_academic_query(vn_phrase) is False
    assert search_engine._is_english_academic_query("computer network") is True
    assert "originally written in Vietnamese" in search_engine.ENGLISH_QUERY_VN_OUTPUT_NOTE

    # 2. sentence-aware chunk_text must never split mid-word/mid-sentence on overlap or discard tail text
    long_doc = (
        "Khoa Công nghệ Thông tin có chín phòng máy tính thực hành kết nối internet tốc độ cao. "
        "Các máy tính được bảo trì thường xuyên và nâng cấp định kỳ hàng năm để phục vụ sinh viên nghiên cứu. "
        "Sinh viên phải tuân thủ quy định sử dụng AI có trách nhiệm trong học tập và thi cử tại trường."
    )
    chunks = rag.chunk_text(long_doc, size=140, overlap=95)
    assert len(chunks) >= 2
    assert all(len(c) <= 140 for c in chunks)
    assert "trí tuệ" not in chunks[1]
    assert chunks[1].startswith(("Các máy", "Sinh viên"))
    assert "thi cử tại trường." in chunks[-1]

    # 3. _parse_uniinfo_markdown extracts public source_url and strips frontmatter + decorative runs
    crawler_path = Path(__file__).resolve().parents[2] / "Database" / "knowledgebase" / "crawler" / "load_into_backend_kb.py"
    import importlib.util
    spec = importlib.util.spec_from_file_location("_test_kb_loader", crawler_path)
    loader_mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(loader_mod)
    sample_md = (
        "---\n"
        "title: \"Thong bao diem ren luyen\"\n"
        "source_url: https://hcmus.edu.vn/diem-ren-luyen-hk2/\n"
        "---\n\n"
        "## Điểm rèn luyện sinh viên\n"
        "Thông báo chính thức —————————— Kết quả rèn luyện học kỳ 2.\n"
    )
    src_url, body = loader_mod._parse_uniinfo_markdown(sample_md, "hcmus")
    assert src_url == "https://hcmus.edu.vn/diem-ren-luyen-hk2/"
    assert "---" not in body and "##" not in body and "————" not in body

    # 4. offline LLM fallback answer must stay concise (zero duplicated excerpt or internal .md refs)
    rag_dir = tmp_path / "rag"
    rag.VectorIndex(search_engine.ACADEMIC_KB_OWNER_ID, directory=rag_dir).replace_source(
        src_url, [body] + chunks
    )
    monkeypatch.setenv("RAG_DATA_DIR", str(rag_dir))
    u = _register(client, "fb_dedup")
    def _offline(_req: httpx.Request) -> httpx.Response:
        raise httpx.ConnectTimeout("ai offline")

    monkeypatch.setattr(
        search_engine.httpx,
        "Client",
        lambda *a, **kw: REAL_HTTPX_CLIENT(transport=httpx.MockTransport(_offline)),
    )
    res_vn = search_engine.ask_academic_knowledge_base(
        "diem ren luyen", db=None, user_id=u["id"], directory=rag_dir
    )
    assert res_vn["fallback_mode"] is True
    assert "ai assistant is currently busy" in res_vn["answer"].lower()
    assert search_engine.ENGLISH_QUERY_VN_OUTPUT_NOTE not in res_vn["answer"]
    assert all(c["source"].startswith("https://") for c in res_vn["citations"])
    assert res_vn["citations"][0]["source"] not in res_vn["answer"]
    assert res_vn["citations"][0]["text"][:25] not in res_vn["answer"]

    res_en = search_engine.ask_academic_knowledge_base(
        "computer network", db=None, user_id=u["id"], directory=rag_dir
    )
    assert res_en["fallback_mode"] is True
    assert res_en["answer"].startswith(search_engine.ENGLISH_QUERY_VN_OUTPUT_NOTE)


def test_structured_kb_excludes_pending_rows(db_session):
    from database import UTC_TZ
    from services.kb_models import KbFaculty, KbLecturer, KbSource

    suffix = uuid.uuid4().hex[:6]
    src = KbSource(
        site_id=f"s17_{suffix}",
        url=f"https://fit.hcmus.edu.vn/test-s17-{suffix}",
        url_hash=f"h_s17_{suffix}",
        title="Test S17",
        fetched_at=datetime.now(UTC_TZ).replace(tzinfo=None),
    )
    db_session.add(src)
    db_session.flush()
    fac = KbFaculty(
        site_id=f"s17_{suffix}",
        name="Khoa Test S17",
        name_folded="khoa test s17",
        home_url="https://fit.hcmus.edu.vn",
        source_id=src.id,
    )
    db_session.add(fac)
    db_session.flush()
    db_session.add_all([
        KbLecturer(
            faculty_id=fac.id,
            source_id=src.id,
            full_name="Giảng Viên Chờ Duyệt S17",
            name_folded="giang vien cho duyet s17",
            review_status="PENDING",
            is_active=True,
        ),
        KbLecturer(
            faculty_id=fac.id,
            source_id=src.id,
            full_name="Giảng Viên Đã Duyệt S17",
            name_folded="giang vien da duyet s17",
            review_status="APPROVED",
            is_active=True,
        ),
    ])
    db_session.flush()

    hits = search_engine._retrieve_structured_kb_hits(db_session, "giang vien duyet s17", top_k=5)
    joined = " ".join(h.text for h in hits)
    assert "Giảng Viên Đã Duyệt S17" in joined
    assert "Giảng Viên Chờ Duyệt S17" not in joined


def test_ocr_line_band_sorting_and_image_upscaling():
    from PIL import Image

    # 1. words on the same visual line with +/- 3px top jitter from diacritics must stay left-to-right
    line1_scrambled_by_top = [
        (12, 10, 20, "Kinh"),
        (10, 58, 22, "tế"),
        (13, 88, 19, "đại"),
        (11, 125, 21, "cương"),
    ]
    assert parser._sort_cell_words_by_line(line1_scrambled_by_top) == "Kinh tế đại cương"

    # 2. multi-line cell keeps line 1 before line 2 and sorts left-to-right within each line
    multiline_words = [
        (45, 90, 18, "(C.45)"),
        (12, 10, 18, "T4"),
        (10, 42, 20, "07:30-09:10"),
        (43, 12, 19, "Phòng"),
    ]
    assert parser._sort_cell_words_by_line(multiline_words) == "T4 07:30-09:10 Phòng (C.45)"

    # 3. small web screenshot is upscaled, while already-large image keeps original size
    small_img = Image.new("L", (1024, 345), 255)
    prepared_small = parser._prepare_ocr_image(small_img)
    assert prepared_small.mode == "RGB"
    assert prepared_small.size == (3072, 1035)

    large_img = Image.new("RGB", (2400, 1200), (255, 255, 255))
    prepared_large = parser._prepare_ocr_image(large_img)
    assert prepared_large.size == (2400, 1200)


def test_structured_kb_whole_token_partial_name_and_false_refusal_guard(db_session, tmp_path):
    from database import UTC_TZ
    from services.kb_models import KbFaculty, KbLecturer, KbSource
    import httpx

    suffix = uuid.uuid4().hex[:6]
    src = KbSource(
        site_id=f"kb_{suffix}",
        url=f"https://fit.hcmus.edu.vn/team-{suffix}",
        url_hash=f"hk_{suffix}",
        title="Team",
        fetched_at=datetime.now(UTC_TZ).replace(tzinfo=None),
    )
    db_session.add(src)
    db_session.flush()
    fac = KbFaculty(
        site_id=f"kb_{suffix}",
        name="Khoa Công nghệ Thông tin",
        name_folded="khoa cong nghe thong tin",
        home_url="https://fit.hcmus.edu.vn",
        source_id=src.id,
    )
    db_session.add(fac)
    db_session.flush()
    db_session.add_all([
        KbLecturer(
            faculty_id=fac.id,
            source_id=src.id,
            full_name="Đinh Bá Tiến",
            name_folded="dinh ba tien",
            academic_title="TS.",
            position="Trưởng khoa",
            review_status="APPROVED",
            is_active=True,
        ),
        KbLecturer(
            faculty_id=fac.id,
            source_id=src.id,
            full_name="Lê Hoài Bắc",
            name_folded="le hoai bac",
            academic_title="GS.TS.",
            review_status="APPROVED",
            is_active=True,
        ),
        KbLecturer(
            faculty_id=fac.id,
            source_id=src.id,
            full_name="Trần Hoàng Quân",
            name_folded="tran hoang quan",
            academic_title="ThS.",
            review_status="APPROVED",
            is_active=True,
        ),
    ])
    db_session.flush()

    # partial name 'ba tien' must match 'Đinh Bá Tiến' (>=0.90) without matching 'ba' inside 'bac'
    ba_tien_hits = search_engine._retrieve_structured_kb_hits(db_session, "ba tien", top_k=5)
    assert ba_tien_hits
    assert "Đinh Bá Tiến" in ba_tien_hits[0].text
    assert ba_tien_hits[0].score >= 0.90
    assert all("Lê Hoài Bắc" not in h.text for h in ba_tien_hits)

    # refusal detector covers 'khong the tim thay' phrasings
    assert search_engine._is_academic_rag_refusal(
        "Tôi xin lỗi, nhưng tôi không thể tìm thấy thông tin về ba tien."
    ) is True

    # false refusal guard returns structured facts + citations when brief exact match exists
    def _mock_handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            200,
            json={"choices": [{"message": {"content": "Tôi không tìm thấy thông tin về tran hoang quan."}}]},
        )

    mock_client = httpx.Client(transport=httpx.MockTransport(_mock_handler))
    rag_dir = tmp_path / "academic_kb"
    res = search_engine.ask_academic_knowledge_base(
        "tran hoang quan",
        db=db_session,
        user_id=999,
        directory=rag_dir,
        client=mock_client,
    )
    assert "Trần Hoàng Quân" in res["answer"]
    assert res["citations"]
    assert "Trần Hoàng Quân" in res["citations"][0]["text"]


def test_academic_qna_group1_hardening(db_session, tmp_path):
    from database import UTC_TZ
    from services.kb_models import KbDepartment, KbFaculty, KbLecturer, KbSource
    import httpx

    suffix = uuid.uuid4().hex[:6]
    src = KbSource(
        site_id=f"g1_{suffix}",
        url=f"https://fit.hcmus.edu.vn/g1-{suffix}",
        url_hash=f"hg1_{suffix}",
        title="FIT Team",
        fetched_at=datetime.now(UTC_TZ).replace(tzinfo=None),
    )
    db_session.add(src)
    db_session.flush()
    fac = KbFaculty(
        site_id=f"g1_{suffix}",
        name="Khoa Công nghệ Thông tin",
        name_folded="khoa cong nghe thong tin",
        short_name="FIT",
        home_url="https://fit.hcmus.edu.vn",
        source_id=src.id,
    )
    db_session.add(fac)
    db_session.flush()
    dept = KbDepartment(
        faculty_id=fac.id,
        source_id=src.id,
        name="Khoa học máy tính",
        name_folded="khoa hoc may tinh",
        description="Nghiên cứu trí tuệ nhân tạo và học máy.",
        review_status="APPROVED",
    )
    db_session.add(dept)
    db_session.flush()
    db_session.add_all([
        KbLecturer(
            faculty_id=fac.id,
            department_id=dept.id,
            source_id=src.id,
            full_name="Đinh Bá Tiến",
            name_folded="dinh ba tien",
            academic_title="TS.",
            position="Trưởng khoa",
            review_status="APPROVED",
            is_active=True,
        ),
        KbLecturer(
            faculty_id=fac.id,
            department_id=dept.id,
            source_id=src.id,
            full_name="Lê Hoài Bắc",
            name_folded="le hoai bac",
            academic_title="GS.TS.",
            position="Trưởng bộ môn",
            bio="GS.TS. Lê Hoài Bắc hiện là Trưởng Bộ môn Khoa học Máy tính.",
            review_status="APPROVED",
            is_active=True,
        ),
    ])
    db_session.flush()

    # 1. split course code join and new abbreviations
    expanded = search_engine._expand_kb_abbreviations("dkhp mon csc 10008 ctda kltn drl")
    assert "CSC10008" in expanded
    assert "đăng ký học phần" in expanded
    assert "khóa luận tốt nghiệp" in expanded
    assert "điểm rèn luyện" in expanded

    # 2. stuck-word boundary prevents glued phrase match 'nhiêuđinh bá tiến' -> 0.98
    glued_hits = search_engine._retrieve_structured_kb_hits(
        db_session, "giá vàng bao nhiêuđinh bá tiến", top_k=5
    )
    assert all(
        not ("Đinh Bá Tiến" in h.text and h.score >= 0.98) for h in glued_hits
    )

    # 3. role + department ranks department head above department row
    role_hits = search_engine._retrieve_structured_kb_hits(
        db_session, "trưởng bộ môn khoa học máy tính là ai", top_k=5
    )
    assert role_hits
    assert "Lê Hoài Bắc" in role_hits[0].text
    assert role_hits[0].score == 0.96

    # 4. _is_direct_entity_lookup distinguishes name/code lookups from rule/role/negation queries
    assert search_engine._is_direct_entity_lookup("ba tien", ["ba", "tien"]) is True
    assert search_engine._is_direct_entity_lookup(
        "truong bo mon khoa hoc may tinh", ["bo", "mon", "khoa", "may", "tinh"]
    ) is False
    assert search_engine._is_direct_entity_lookup(
        "khoa cong nghe thong tin khong co bo mon nao", ["cong", "nghe", "thong", "tin", "bo", "mon"]
    ) is False

    # 5. refusal detector separates full refusals from substantiated partial answers
    assert search_engine._is_academic_rag_refusal(
        "Xin lỗi, nhưng tôi không thể giúp bạn với câu hỏi này."
    ) is True
    assert search_engine._is_academic_rag_refusal(
        "Tôi không hiểu rõ câu hỏi của bạn. Tuy nhiên, tôi có thể cung cấp thông tin về Tiên tiến."
    ) is True
    assert search_engine._is_academic_rag_refusal(
        "Xin lỗi, tôi không thể cung cấp giá vàng. Tuy nhiên, theo nguồn Khoa Toán - Tin học, "
        "học phí Chương trình Tăng cường tiếng Anh là 40,5 triệu đồng/năm học."
    ) is False

    # 6. personal schedule query misrouted to Academic Q&A returns My Schedule guidance without calling LLM
    llm_calls = 0

    def _fail_if_called(request: httpx.Request) -> httpx.Response:
        nonlocal llm_calls
        llm_calls += 1
        return httpx.Response(500)

    mock_client = httpx.Client(transport=httpx.MockTransport(_fail_if_called))
    personal_res = search_engine.ask_academic_knowledge_base(
        "ngày mai tôi học môn gì",
        db=db_session,
        user_id=999,
        directory=tmp_path / "empty_kb",
        client=mock_client,
    )
    assert llm_calls == 0
    assert personal_res["citations"] == []
    assert personal_res["redirect_target"] is None
    assert "My Schedule" in personal_res["answer"]


def test_reschedule_title_change_and_patch_proposal(client, db_session):
    from database import VN_TZ
    from services import proposals as proposal_svc
    from services.nlu import NluResult

    u = _register(client, "resched_patch")
    d = datetime.now(VN_TZ).date() + timedelta(days=7)
    day = d.isoformat()
    # add a hard CLASS event on 2026-12-10 09:00-11:00 +07:00
    cls_res = client.post(
        "/api/v1/events",
        headers=u["h"],
        json={
            "title": "Operating Systems",
            "kind": "CLASS",
            "start_time": f"{day}T09:00:00+07:00",
            "end_time": f"{day}T11:00:00+07:00",
            "is_hard": True,
        },
    )
    assert cls_res.status_code in (200, 201), cls_res.text

    now = datetime.combine(d - timedelta(days=1), time(8, 0), tzinfo=VN_TZ)
    base_nlu = NluResult(
        intent="schedule_task",
        title="play basketball",
        duration_minutes=90,
        requested_start="13:00",
        requested_end="14:30",
        window_start=d,
        window_end=d,
        date_assumed=False,
    )
    parent = proposal_svc.create_proposal(
        db_session, u["id"], base_nlu, "play basketball tomorrow 13:00-14:30", now
    )
    assert parent is not None
    db_session.commit()

    # 1. PATCH editing only title keeps exact start_time and end_time
    patch_title = client.patch(
        f"/api/v1/proposals/{parent.id}",
        headers=u["h"],
        json={"title": "  play badminton\n"},
    )
    assert patch_title.status_code == 200, patch_title.text
    p_body = patch_title.json()
    assert p_body["task_title"] == "play badminton"
    assert p_body["start_time"].startswith(f"{day}T13:00:00")
    assert p_body["end_time"].startswith(f"{day}T14:30:00")

    # 2. PATCH editing time into hard CLASS conflict returns 409
    patch_clash = client.patch(
        f"/api/v1/proposals/{parent.id}",
        headers=u["h"],
        json={
            "start_time": f"{day}T09:30:00+07:00",
            "end_time": f"{day}T10:30:00+07:00",
        },
    )
    assert patch_clash.status_code == 409

    # 3. PATCH editing time into free slot succeeds and updates duration_minutes
    patch_ok = client.patch(
        f"/api/v1/proposals/{parent.id}",
        headers=u["h"],
        json={
            "title": "play badminton singles",
            "start_time": f"{day}T15:00:00+07:00",
            "end_time": f"{day}T17:00:00+07:00",
        },
    )
    assert patch_ok.status_code == 200, patch_ok.text
    ok_body = patch_ok.json()
    assert ok_body["task_title"] == "play badminton singles"
    assert ok_body["duration_minutes"] == 120
    assert ok_body["start_time"].startswith(f"{day}T15:00:00")

    # 4. Conversational reschedule changing title only keeps parent start/end time (no slot push-down)
    child = proposal_svc.create_proposal(
        db_session,
        u["id"],
        NluResult(intent="reschedule", title="play volleyball"),
        "sorry, I wanna play volleyball",
        now,
        parent=parent,
    )
    assert child is not None
    assert child.task.title == "play volleyball"
    assert child.start_time == parent.start_time
    assert child.end_time == parent.end_time
    db_session.commit()

    # 5. POST /proposals/{id}/request-slot rejects hard conflicts (409), succeeds on free slot (200),
    # and rejects already-ABANDONED proposals (409)
    conflict_req = client.post(
        f"/api/v1/proposals/{child.id}/request-slot",
        headers=u["h"],
        json={
            "title": "play tennis",
            "start_time": f"{day}T09:30:00+07:00",
            "end_time": f"{day}T10:30:00+07:00",
        },
    )
    assert conflict_req.status_code == 409
    assert "Operating Systems" in conflict_req.json()["detail"]

    ok_req = client.post(
        f"/api/v1/proposals/{child.id}/request-slot",
        headers=u["h"],
        json={
            "title": "play tennis",
            "start_time": f"{day}T18:30:00+07:00",
            "end_time": f"{day}T20:00:00+07:00",
        },
    )
    assert ok_req.status_code == 200, ok_req.text
    req_body = ok_req.json()
    assert req_body["parent_id"] == child.id
    assert req_body["task_title"] == "play tennis"
    assert req_body["duration_minutes"] == 90
    assert req_body["start_time"].startswith(f"{day}T18:30:00")
    assert "no conflicts" in req_body["rationale"]
    assert client.get(f"/api/v1/proposals/{child.id}", headers=u["h"]).json()["status"] == "RESCHEDULED"

    from models import Proposal, ProposalStatus
    db_session.query(Proposal).filter(Proposal.id == req_body["id"]).update({"status": ProposalStatus.ABANDONED})
    db_session.commit()
    abandoned_req = client.post(
        f"/api/v1/proposals/{req_body['id']}/request-slot",
        headers=u["h"],
        json={
            "title": "play tennis",
            "start_time": f"{day}T18:30:00+07:00",
            "end_time": f"{day}T20:00:00+07:00",
        },
    )
    assert abandoned_req.status_code == 409
    assert "ABANDONED" in abandoned_req.json()["detail"]


def test_event_priority_is_hard_and_allow_hard_edit_contract(client):
    u = _register(client, "prio_user")

    # POST /events accepts priority (1..3) and is_hard overrides and echoes priority/source in EventOut
    res_cls = client.post(
        "/api/v1/events",
        headers=u["h"],
        json={
            "title": "Operating Systems",
            "kind": "CLASS",
            "room": "C.45",
            "start_time": "2026-12-15T07:30:00+07:00",
            "end_time": "2026-12-15T09:30:00+07:00",
            "priority": 1,
            "is_hard": True,
        },
    )
    assert res_cls.status_code == 201, res_cls.text
    ev = res_cls.json()
    assert ev["priority"] == 1 and ev["is_hard"] is True and ev["source"] == "MANUAL"

    # Metadata edits (title, room, priority) succeed directly on hard CLASS events
    meta = client.patch(
        f"/api/v1/events/{ev['id']}",
        headers=u["h"],
        json={"title": "Operating Systems (Room Change)", "room": "I.44", "priority": 2},
    )
    assert meta.status_code == 200, meta.text
    assert meta.json()["title"] == "Operating Systems (Room Change)"
    assert meta.json()["room"] == "I.44"
    assert meta.json()["priority"] == 2

    # Time edit without allow_hard_edit still returns 400 (backward compatible)
    blocked = client.patch(
        f"/api/v1/events/{ev['id']}",
        headers=u["h"],
        json={"start_time": "2026-12-15T09:30:00+07:00", "end_time": "2026-12-15T11:30:00+07:00"},
    )
    assert blocked.status_code == 400

    # Time edit with allow_hard_edit=True shifts a single hard CLASS session and preserves metadata
    shifted = client.patch(
        f"/api/v1/events/{ev['id']}",
        headers=u["h"],
        json={
            "start_time": "2026-12-15T09:30:00+07:00",
            "end_time": "2026-12-15T11:30:00+07:00",
            "allow_hard_edit": True,
        },
    )
    assert shifted.status_code == 200, shifted.text
    assert shifted.json()["start_time"].startswith("2026-12-15T09:30:00")

    # Toggling is_hard=False allows subsequent time edits without allow_hard_edit
    unhard = client.patch(
        f"/api/v1/events/{ev['id']}",
        headers=u["h"],
        json={"is_hard": False, "start_time": "2026-12-15T13:30:00+07:00", "end_time": "2026-12-15T15:30:00+07:00"},
    )
    assert unhard.status_code == 200 and unhard.json()["is_hard"] is False


def test_single_worker_dockerfile_clarification_race_guards_and_gpu_warning(db_session, monkeypatch, caplog):
    from sqlalchemy.exc import IntegrityError
    from sqlalchemy.orm.exc import StaleDataError
    from models import PendingClarification
    from services import security, telemetry

    dockerfile = (Path(__file__).resolve().parents[1] / "Dockerfile").read_text(encoding="utf-8")
    assert '"--workers", "1"' in dockerfile

    uid = int(security.hash_password("Abcdef12!") and 990101)
    from models import User
    if db_session.get(User, uid) is None:
        db_session.add(User(id=uid, display_name="Race Guard"))
        db_session.commit()

    # _upsert_pending_clarification handles insert then update and recovers on IntegrityError
    first = assistant_router._upsert_pending_clarification(db_session, uid, {"step": 1})
    assert first.context_json == {"step": 1}
    second = assistant_router._upsert_pending_clarification(db_session, uid, {"step": 2})
    assert second.context_json == {"step": 2}

    orig_flush = db_session.flush
    calls = {"n": 0}

    def flaky_flush(*args, **kwargs):
        calls["n"] += 1
        if calls["n"] == 1:
            raise IntegrityError("stmt", {}, Exception("dup pk"))
        return orig_flush(*args, **kwargs)

    monkeypatch.setattr(db_session, "flush", flaky_flush)
    recovered = assistant_router._upsert_pending_clarification(db_session, uid, {"step": 3})
    assert recovered.context_json == {"step": 3}

    # _delete_pending_clarification swallows StaleDataError cleanly
    def stale_flush(*args, **kwargs):
        raise StaleDataError("already deleted")

    monkeypatch.setattr(db_session, "flush", stale_flush)
    assistant_router._delete_pending_clarification(db_session, uid)
    monkeypatch.undo()
    assistant_router._delete_pending_clarification(db_session, uid)
    assert db_session.get(PendingClarification, uid) is None

    # _gpu_memory_mb warns once when nvidia-smi is absent
    monkeypatch.setattr(telemetry.shutil, "which", lambda _cmd: None)
    monkeypatch.setattr(telemetry, "_warned_no_gpu", False)
    with caplog.at_level("WARNING", logger=telemetry._logger.name):
        assert telemetry._gpu_memory_mb() is None
        assert telemetry._gpu_memory_mb() is None
    gpu_warnings = [r for r in caplog.records if "nvidia-smi unavailable" in r.message]
    assert len(gpu_warnings) == 1


def test_deferred_abandonment_implicit_adjust_guard_and_offline_clarification(client, db_session, monkeypatch):
    u = _register(client, "defer_aband")
    replies = iter([
        {"intent": "schedule_task", "title": "watch a play", "duration_minutes": 180},
        # simulate LLM misclassifying short adjustment "on the 2nd of Jan pls" as query_schedule
        {"intent": "query_schedule", "date_hint": "2nd of Jan"},
        {"intent": "query_schedule"},
        {"intent": "schedule_task", "title": "read book", "duration_minutes": 60, "date_hint": "tomorrow"},
    ])
    monkeypatch.setattr(
        nlu.httpx,
        "Client",
        lambda *a, **kw: REAL_HTTPX_CLIENT(
            transport=httpx.MockTransport(
                lambda _req: httpx.Response(200, json={"choices": [{"message": {"content": json.dumps(next(replies))}}]})
            )
        ),
    )

    p1 = client.post(
        "/api/v1/assistant/understand",
        headers=u["h"],
        json={"prompt": "I want to watch a play 3 hr"},
    ).json()
    assert p1["proposal"] is not None
    pid = p1["proposal"]["id"]

    # 1. Implicit date adjustment without clicking Reschedule must NOT abandon p1 or redirect to Search
    adj = client.post(
        "/api/v1/assistant/understand",
        headers=u["h"],
        json={"prompt": "on the 2nd of Jan pls"},
    ).json()
    assert adj["abandoned_proposals"] == 0
    assert adj["redirect_target"] is None
    assert "reschedule" in (adj["message"] or "").lower()
    assert db_session.get(Proposal, pid).status == ProposalStatus.PROPOSED

    # 2. Genuine query_schedule redirects to Search without abandoning the active proposal
    q = client.post(
        "/api/v1/assistant/understand",
        headers=u["h"],
        json={"prompt": "what is my schedule tomorrow"},
    ).json()
    assert q["abandoned_proposals"] == 0 and q["redirect_target"] == "search_home"
    assert db_session.get(Proposal, pid).status == ProposalStatus.PROPOSED

    # 3. Genuine new schedule_task abandons p1 after NLU confirms it
    nxt = client.post(
        "/api/v1/assistant/understand",
        headers=u["h"],
        json={"prompt": "schedule read book 1 hr tomorrow"},
    ).json()
    assert nxt["abandoned_proposals"] >= 1 and nxt["proposal"] is not None
    db_session.refresh(db_session.get(Proposal, pid))
    assert db_session.get(Proposal, pid).status == ProposalStatus.ABANDONED

    # 4. Offline rule fallback on "go to the gym" asks for duration first before opening manual slots
    def down(_req):
        raise httpx.ConnectError("offline")

    monkeypatch.setattr(
        nlu.httpx,
        "Client",
        lambda *a, **kw: REAL_HTTPX_CLIENT(transport=httpx.MockTransport(down)),
    )
    t1 = client.post(
        "/api/v1/assistant/understand",
        headers=u["h"],
        json={"prompt": "go to the gym", "reset_context": True},
    ).json()
    assert t1["nlu"]["intent"] == "schedule_task"
    assert t1["nlu"]["needs_clarification"] is True
    assert t1["available_slots"] == []

    t2 = client.post(
        "/api/v1/assistant/understand",
        headers=u["h"],
        json={"prompt": "2 hr"},
    ).json()
    assert t2["nlu"]["fallback_mode"] is True
    assert t2["nlu"]["duration_minutes"] == 120
    assert "gym" in (t2["nlu"]["title"] or "").lower()
    assert len(t2["available_slots"]) >= 1


def test_unsplit_proposal_override_and_offline_split_fallback(client, db_session, monkeypatch):
    from datetime import timedelta

    # 1. User with free schedule gets a 240m task split (max_block=180), then overrides to 1 continuous block
    u_free = _register(client, "unsplit_ok")
    target_day = datetime.now(VN_TZ).date() + timedelta(days=15)
    day_iso = target_day.isoformat()
    monkeypatch.setattr(
        nlu.httpx,
        "Client",
        lambda *a, **kw: REAL_HTTPX_CLIENT(
            transport=httpx.MockTransport(
                lambda _req: httpx.Response(
                    200,
                    json={
                        "choices": [
                            {
                                "message": {
                                    "content": json.dumps(
                                        {
                                            "intent": "schedule_task",
                                            "title": "attend concert",
                                            "duration_minutes": 240,
                                            "date_hint": day_iso,
                                        }
                                    )
                                }
                            }
                        ]
                    },
                )
            )
        ),
    )

    res_split = client.post(
        "/api/v1/assistant/understand",
        headers=u_free["h"],
        json={"prompt": f"attend concert 4 hours on {day_iso}"},
    ).json()
    split_prop = res_split["proposal"]
    assert split_prop is not None and len(split_prop["extra_slots"]) >= 1

    res_unsplit = client.post(f"/api/v1/proposals/{split_prop['id']}/unsplit", headers=u_free["h"])
    assert res_unsplit.status_code == 200, res_unsplit.text
    merged = res_unsplit.json()
    assert merged["extra_slots"] == []
    assert merged["parent_id"] == split_prop["id"]
    mins = (datetime.fromisoformat(merged["end_time"]) - datetime.fromisoformat(merged["start_time"])).total_seconds() / 60
    assert mins == 240
    db_session.refresh(db_session.get(Proposal, split_prop["id"]))
    assert db_session.get(Proposal, split_prop["id"]).status == ProposalStatus.RESCHEDULED
    # Calling unsplit on an already-continuous proposal is rejected with 400
    assert client.post(f"/api/v1/proposals/{merged['id']}/unsplit", headers=u_free["h"]).status_code == 400

    # 2. Packed user where largest continuous gap is 180m -> split succeeds (180 + 60), unsplit returns 409
    u_busy = _register(client, "unsplit_409")
    pack_start = datetime.now(VN_TZ).date() + timedelta(days=25)
    for d_off in range(7):
        d = pack_start + timedelta(days=d_off)
        for sh, sm, eh, em in ((8, 0, 9, 0), (12, 30, 15, 0), (18, 0, 23, 0)):
            r_ev = client.post(
                "/api/v1/events",
                headers=u_busy["h"],
                json={
                    "title": f"Busy {d_off}-{sh}",
                    "kind": "CLASS",
                    "start_time": datetime.combine(d, time(sh, sm), tzinfo=VN_TZ).isoformat(),
                    "end_time": datetime.combine(d, time(eh, em), tzinfo=VN_TZ).isoformat(),
                },
            )
            assert r_ev.status_code in (200, 201), r_ev.text

    # Re-use LLM mock on packed day (response #2)
    monkeypatch.setattr(
        nlu.httpx,
        "Client",
        lambda *a, **kw: REAL_HTTPX_CLIENT(
            transport=httpx.MockTransport(
                lambda _req: httpx.Response(
                    200,
                    json={
                        "choices": [
                            {
                                "message": {
                                    "content": json.dumps(
                                        {
                                            "intent": "schedule_task",
                                            "title": "team workshop",
                                            "duration_minutes": 240,
                                            "date_hint": pack_start.isoformat(),
                                        }
                                    )
                                }
                            }
                        ]
                    },
                )
            )
        ),
    )
    busy_split = client.post(
        "/api/v1/assistant/understand",
        headers=u_busy["h"],
        json={"prompt": f"team workshop 4 hours on {pack_start.isoformat()}"},
    ).json()["proposal"]
    assert busy_split is not None and len(busy_split["extra_slots"]) >= 1
    assert client.post(f"/api/v1/proposals/{busy_split['id']}/unsplit", headers=u_busy["h"]).status_code == 409

    # 3. Offline fallback with duration 210 (> default max_block 180) returns deterministic split Proposal
    def down(_req):
        raise httpx.ConnectError("offline")

    monkeypatch.setattr(
        nlu.httpx,
        "Client",
        lambda *a, **kw: REAL_HTTPX_CLIENT(transport=httpx.MockTransport(down)),
    )
    off_split = client.post(
        "/api/v1/assistant/understand",
        headers=u_free["h"],
        json={"prompt": f"go to the gym 210 min on {(target_day + timedelta(days=2)).isoformat()}", "reset_context": True},
    ).json()
    assert off_split["nlu"]["fallback_mode"] is True
    assert off_split["proposal"] is not None
    assert len(off_split["proposal"]["extra_slots"]) >= 1
    assert off_split["available_slots"] == []


def test_recurring_events_conflicts_program_lock_and_queue_isolation(client, db_session, monkeypatch):
    from datetime import timedelta

    u = _register(client, "rec_prog_q")
    base_d = datetime.now(VN_TZ).date() + timedelta(days=30)
    # align to Monday so weekly + weekdays behavior is predictable
    base_d = base_d + timedelta(days=(7 - base_d.weekday()) % 7)
    d1 = base_d
    d2 = base_d + timedelta(days=7)
    d3 = base_d + timedelta(days=14)

    # Create a soft TASK conflict on d1 and a hard CLASS conflict on d2
    soft_ev = client.post(
        "/api/v1/events",
        headers=u["h"],
        json={
            "title": "Soft Meeting",
            "kind": "TASK",
            "start_time": datetime.combine(d1, time(9, 0), tzinfo=VN_TZ).isoformat(),
            "end_time": datetime.combine(d1, time(10, 0), tzinfo=VN_TZ).isoformat(),
        },
    )
    assert soft_ev.status_code == 201
    soft_id = soft_ev.json()["id"]

    hard_ev = client.post(
        "/api/v1/events",
        headers=u["h"],
        json={
            "title": "Core Lecture",
            "kind": "CLASS",
            "start_time": datetime.combine(d2, time(9, 0), tzinfo=VN_TZ).isoformat(),
            "end_time": datetime.combine(d2, time(10, 0), tzinfo=VN_TZ).isoformat(),
        },
    )
    assert hard_ev.status_code == 201

    # 1. Creating a weekly recurring event returns 409 RECURRENCE_CONFLICTS with per-day can_override flags
    r_conf = client.post(
        "/api/v1/events",
        headers=u["h"],
        json={
            "title": "Weekly Gym",
            "kind": "EVENT",
            "start_time": datetime.combine(d1, time(9, 0), tzinfo=VN_TZ).isoformat(),
            "end_time": datetime.combine(d1, time(10, 0), tzinfo=VN_TZ).isoformat(),
            "recurrence_rule": "weekly",
            "recurrence_end_date": d3.isoformat(),
        },
    )
    assert r_conf.status_code == 409
    detail = r_conf.json()["detail"]
    assert detail["code"] == "RECURRENCE_CONFLICTS"
    by_date = {c["date"]: c for c in detail["conflicts"]}
    assert by_date[d1.isoformat()]["can_override"] is True
    assert by_date[d2.isoformat()]["can_override"] is False

    # Attempting to override the hard CLASS date must still return 409
    r_bad_ov = client.post(
        "/api/v1/events",
        headers=u["h"],
        json={
            "title": "Weekly Gym",
            "kind": "EVENT",
            "start_time": datetime.combine(d1, time(9, 0), tzinfo=VN_TZ).isoformat(),
            "end_time": datetime.combine(d1, time(10, 0), tzinfo=VN_TZ).isoformat(),
            "recurrence_rule": "weekly",
            "recurrence_end_date": d3.isoformat(),
            "conflict_resolutions": {d1.isoformat(): "skip", d2.isoformat(): "override"},
        },
    )
    assert r_bad_ov.status_code == 409

    # Overriding d1 (soft) + skipping d2 (hard) creates d1 and d3 cleanly
    r_ok = client.post(
        "/api/v1/events",
        headers=u["h"],
        json={
            "title": "Weekly Gym",
            "kind": "EVENT",
            "start_time": datetime.combine(d1, time(9, 0), tzinfo=VN_TZ).isoformat(),
            "end_time": datetime.combine(d1, time(10, 0), tzinfo=VN_TZ).isoformat(),
            "recurrence_rule": "weekly",
            "recurrence_end_date": d3.isoformat(),
            "conflict_resolutions": {d1.isoformat(): "override", d2.isoformat(): "skip"},
        },
    )
    assert r_ok.status_code == 201, r_ok.text
    assert r_ok.json()["created_count"] == 2 and r_ok.json()["skipped_count"] == 1
    db_session.expire_all()
    assert db_session.get(Event, soft_id).deleted_at is not None

    # 2. Study program allows 1 change after sign-up then locks against further toggling
    p1 = client.post("/api/v1/user/preferences", headers=u["h"], json={"study_program": "DAI_TRA"})
    assert p1.status_code == 200 and p1.json()["study_program_locked"] is True
    p2 = client.post("/api/v1/user/preferences", headers=u["h"], json={"study_program": "CLC"})
    assert p2.status_code == 409
    p_other = client.post("/api/v1/user/preferences", headers=u["h"], json={"min_break_minutes": 30})
    assert p_other.status_code == 200 and p_other.json()["min_break_minutes"] == 30

    # 3. Chat proposals must NOT leak into GET /api/v1/tasks, only explicit backlog tasks do
    monkeypatch.setattr(
        nlu.httpx,
        "Client",
        lambda *a, **kw: REAL_HTTPX_CLIENT(
            transport=httpx.MockTransport(
                lambda _req: httpx.Response(
                    200,
                    json={
                        "choices": [
                            {
                                "message": {
                                    "content": json.dumps(
                                        {
                                            "intent": "schedule_task",
                                            "title": "chat draft study",
                                            "duration_minutes": 60,
                                            "date_hint": (d3 + timedelta(days=2)).isoformat(),
                                        }
                                    )
                                }
                            }
                        ]
                    },
                )
            )
        ),
    )
    chat_res = client.post(
        "/api/v1/assistant/understand",
        headers=u["h"],
        json={"prompt": f"study linear algebra 1 hr on {(d3 + timedelta(days=2)).isoformat()}"},
    )
    assert chat_res.status_code == 200 and chat_res.json()["proposal"] is not None
    assert client.get("/api/v1/tasks", headers=u["h"]).json() == []

    q_add = client.post(
        "/api/v1/tasks",
        headers=u["h"],
        json={"title": "Backlog Lab Report", "duration_minutes": 60, "priority": 1},
    )
    assert q_add.status_code == 201
    listed = client.get("/api/v1/tasks", headers=u["h"]).json()
    assert [t["title"] for t in listed] == ["Backlog Lab Report"]


def test_priority_queue_no_ai_infer_and_optional_deadline(client):
    from datetime import timedelta
    from database import VN_TZ

    u = _register(client, "prio_dl_user")
    today = datetime.now(VN_TZ).date()
    dl_soon = (today + timedelta(days=1)).isoformat()
    dl_later = (today + timedelta(days=3)).isoformat()

    # 1. omitting priority defaults to 3 (DEFAULT) without AI inference even on urgent wording
    t_no_dl = client.post(
        "/api/v1/tasks",
        headers=u["h"],
        json={"title": "nộp bài gấp", "duration_minutes": 60},
    )
    assert t_no_dl.status_code == 201, t_no_dl.text
    b_no_dl = t_no_dl.json()
    assert b_no_dl["priority"] == 3 and b_no_dl["priority_source"] == "DEFAULT"
    assert b_no_dl["deadline"] is None

    # 2. within same priority, tasks with earlier deadlines precede later/null deadlines
    t_later = client.post(
        "/api/v1/tasks",
        headers=u["h"],
        json={"title": "Task later", "duration_minutes": 60, "priority": 2, "deadline": dl_later},
    )
    t_soon = client.post(
        "/api/v1/tasks",
        headers=u["h"],
        json={"title": "Task soon", "duration_minutes": 60, "priority": 2, "deadline": dl_soon},
    )
    assert t_later.status_code == 201 and t_soon.status_code == 201
    listed = client.get("/api/v1/tasks", headers=u["h"]).json()
    assert [t["title"] for t in listed] == ["Task soon", "Task later", "nộp bài gấp"]

    # 3. batch scheduling respects task deadline (never places past deadline)
    sched = client.post(
        "/api/v1/tasks/schedule",
        headers=u["h"],
        json={"window_start": dl_soon, "window_end": dl_later},
    )
    assert sched.status_code == 200, sched.text
    by_title = {p["task_title"]: p for p in sched.json()["proposals"]}
    assert by_title["Task soon"]["end_time"][:10] <= dl_soon
    assert by_title["Task later"]["end_time"][:10] <= dl_later

    # 4. GET /api/v1/proposals exposes task_priority & task_deadline, and PATCH rejects moving past deadline
    pending_props = client.get("/api/v1/proposals", headers=u["h"]).json()
    soon_prop = next(p for p in pending_props if p["task_title"] == "Task soon")
    assert soon_prop["task_priority"] == 2
    assert soon_prop["task_deadline"] == dl_soon

    past_dl_day = (today + timedelta(days=5)).isoformat()
    move_past = client.patch(
        f"/api/v1/proposals/{soon_prop['id']}",
        headers=u["h"],
        json={
            "start_time": f"{past_dl_day}T10:00:00+07:00",
            "end_time": f"{past_dl_day}T11:00:00+07:00",
        },
    )
    assert move_past.status_code == 422

    # 5. POST /api/v1/proposals/abandon-pending clears unconfirmed suggestions cleanly
    ab = client.post("/api/v1/proposals/abandon-pending", headers=u["h"])
    assert ab.status_code == 200 and ab.json()["abandoned"] >= 1
    assert client.get("/api/v1/proposals", headers=u["h"]).json() == []

    # 6. PATCH /api/v1/tasks/{id} can edit and clear deadline while keeping priority intact
    tid = b_no_dl["id"]
    upd_dl = client.patch(f"/api/v1/tasks/{tid}", headers=u["h"], json={"deadline": dl_later})
    assert upd_dl.status_code == 200
    assert upd_dl.json()["deadline"] == dl_later and upd_dl.json()["priority"] == 3
    clr_dl = client.patch(f"/api/v1/tasks/{tid}", headers=u["h"], json={"deadline": None})
    assert clr_dl.status_code == 200
    assert clr_dl.json()["deadline"] is None and clr_dl.json()["priority"] == 3


def test_academic_structure_chunking_bm25_cache_and_e5_skip_translation(tmp_path, monkeypatch):
    # 1. structure-aware chunking isolates chapters, keeps short sections whole, and adds contextual headers
    md = (
        "---\n"
        'title: "Quy chế đào tạo HCMUS"\n'
        "---\n"
        "## Chương 1: Quy định chung\n"
        "Đoạn cuối của Chương 1 nói về cảnh báo học vụ và điều kiện dự thi.\n"
        "## Chương 2: Chuẩn đầu ra\n"
        + ("Ngành Kỹ thuật phần mềm yêu cầu 138 tín chỉ tích lũy. " * 12)
    )
    chunks = rag.chunk_markdown_structured(md, section_max_chars=200, subchunk_chars=180, overlap=40)
    assert len(chunks) >= 3
    ch1_chunks = [c for c in chunks if c.current_section == "Chương 1: Quy định chung"]
    ch2_chunks = [c for c in chunks if c.current_section == "Chương 2: Chuẩn đầu ra"]
    assert len(ch1_chunks) == 1
    assert "Chuẩn đầu ra" not in ch1_chunks[0].text and "138 tín chỉ" not in ch1_chunks[0].text
    assert all("cảnh báo học vụ" not in c.text for c in ch2_chunks)
    assert all(c.text.startswith("[Quy chế đào tạo HCMUS > Chương 2: Chuẩn đầu ra]\n") for c in ch2_chunks)
    assert ch2_chunks[-1].section_path == ["Chương 2: Chuẩn đầu ra"]

    # 2. Okapi BM25 scores rare domain token ('baoluu123') higher than ubiquitous filler ('sinh vien')
    bm = rag.BM25Index([
        "sinh vien chuong trinh dao tao chung",
        "sinh vien chuong trinh dao tao bao luu ket qua baoluu123",
    ])
    scores = bm.score_all("sinh vien baoluu123")
    assert scores[1] > scores[0] and scores[1] > 0.0

    # 3. mtime cache hits on repeated reads and invalidates cleanly after replacement
    rag_dir = tmp_path / "rag"
    idx = rag.VectorIndex(0, directory=rag_dir)
    idx.replace_structured_sources_batch([("https://hcmus.edu.vn/qc", chunks)], use_academic_embedder=False)
    resolved = idx.path.resolve()
    assert resolved in rag._INDEX_CACHE
    calls = {"read": 0}
    orig_load = rag.VectorIndex._load

    def _counting_load(self):
        calls["read"] += 1
        return orig_load(self)

    monkeypatch.setattr(rag.VectorIndex, "_load", _counting_load)
    _ = rag.retrieve_bm25(0, "cảnh báo học vụ", k=3, directory=rag_dir)
    assert calls["read"] == 0
    monkeypatch.undo()

    # 4. mocked multilingual-e5-small enforces query/passage prefixes and skips LLM keyword translation
    recorded_inputs: list[list[str]] = []

    class _FakeE5:
        def encode(self, texts, normalize_embeddings=True):
            recorded_inputs.append(list(texts))
            return [[1.0 if i == 0 else 0.0 for i in range(384)] for _ in texts]

    monkeypatch.setattr(rag, "_get_academic_embedder", lambda: _FakeE5())
    e5_dir = tmp_path / "rag_e5"
    idx_e5 = rag.VectorIndex(0, directory=e5_dir)
    idx_e5.replace_structured_sources_batch(
        [("https://hcmus.edu.vn/grad", [rag.StructuredChunk(text="[Quy chế]\nĐiều kiện xét tốt nghiệp", doc_title="Quy chế", current_section="Tốt nghiệp", section_path=["Tốt nghiệp"])])],
        use_academic_embedder=True,
    )
    assert recorded_inputs[-1][0].startswith("passage: ")
    assert rag.is_academic_e5_active(0, directory=e5_dir) is True

    translate_called = {"n": 0}
    monkeypatch.setattr(
        search_engine,
        "_translate_query_to_vietnamese_keywords",
        lambda *a, **kw: translate_called.__setitem__("n", translate_called["n"] + 1) or "",
    )
    res_en = search_engine.ask_academic_knowledge_base(
        "graduation requirements",
        db=None,
        user_id=1,
        directory=e5_dir,
        client=httpx.Client(
            transport=httpx.MockTransport(
                lambda _req: httpx.Response(200, json={"choices": [{"message": {"content": "Cần đủ điều kiện tốt nghiệp."}}]})
            )
        ),
    )
    assert translate_called["n"] == 0
    assert any(inp.startswith("query: ") for batch in recorded_inputs[1:] for inp in batch)
    assert res_en["citations"]
    assert res_en["fallback_mode"] is False

    # 5. Union (top-5 per source, max 15 pairs) -> mocked Multilingual Cross-Encoder reranking
    recorded_pairs: list[tuple[str, str]] = []

    class _FakeCrossEncoder:
        def predict(self, pairs):
            recorded_pairs.extend(pairs)
            return [4.0 if "138 tín chỉ" in doc else -1.0 for _q, doc in pairs]

    monkeypatch.setattr(rag, "_get_academic_reranker", lambda: _FakeCrossEncoder())
    structured_pool = [
        rag.Hit(text=f"Bản ghi cấu trúc số {i}", score=0.95 - i * 0.01, source="https://fit.hcmus.edu.vn/s")
        for i in range(6)
    ]
    bm25_pool = [
        rag.Hit(text=f"Đoạn BM25 số {i}", score=5.0 - i * 0.2, source="https://hcmus.edu.vn/b")
        for i in range(6)
    ]
    dense_pool = [
        rag.Hit(text=structured_pool[0].text, score=0.88, source="https://fit.hcmus.edu.vn/s"),
        rag.Hit(text="Đoạn dense số 1", score=0.85, source="https://hcmus.edu.vn/d1"),
        rag.Hit(text="Đoạn dense số 2", score=0.84, source="https://hcmus.edu.vn/d2"),
        rag.Hit(text="Đoạn dense số 3", score=0.83, source="https://hcmus.edu.vn/d3"),
        rag.Hit(text="[Quy chế > Tốt nghiệp]\nNgành KTPM cần đủ 138 tín chỉ tích lũy.", score=0.79, source="https://hcmus.edu.vn/d4"),
        rag.Hit(text="Đoạn dense vượt top-5", score=0.75, source="https://hcmus.edu.vn/d5"),
    ]
    reranked = search_engine._rank_academic_candidates(
        "điều kiện tốt nghiệp 138 tín chỉ",
        structured_pool,
        bm25_pool,
        dense_pool,
        top_k=3,
    )
    assert len(recorded_pairs) <= 15
    assert all(q == "điều kiện tốt nghiệp 138 tín chỉ" for q, _ in recorded_pairs)
    assert len({doc for _, doc in recorded_pairs}) == len(recorded_pairs)
    assert all("Đoạn dense vượt top-5" not in doc for _, doc in recorded_pairs)
    assert len(reranked) == 3
    assert "138 tín chỉ" in reranked[0].text
    assert reranked[0].score > 0.9


def test_bootstrap_rebuilds_corrupted_or_legacy_encrypted_academic_idx(tmp_path, monkeypatch):
    import importlib
    import main as main_mod
    from services import search_engine

    uniinfo_dir = tmp_path / "UniInfo"
    crawler_dir = tmp_path / "crawler"
    kb_dir = tmp_path / "academic_kb"
    uniinfo_dir.mkdir()
    crawler_dir.mkdir()
    kb_dir.mkdir()

    # simulate an unreadable legacy Fernet-encrypted or corrupted owner_0.idx on disk
    idx_file = kb_dir / f"owner_{search_engine.ACADEMIC_KB_OWNER_ID}.idx"
    idx_file.write_text("gAAAAABlegacy_encrypted_payload_cannot_json_decode", encoding="utf-8")

    # minimal stub loader scripts inside tmp crawler_dir
    (crawler_dir / "kb_load.py").write_text(
        "def load(db, uniinfo_dir, approve=True):\n    return {}\n",
        encoding="utf-8",
    )
    (crawler_dir / "load_into_backend_kb.py").write_text(
        "def load(uniinfo_dir, rebuild=False):\n"
        "    (uniinfo_dir.parent / 'rebuilt.flag').write_text(str(rebuild), encoding='utf-8')\n"
        "    return {'pages': 1, 'chunks': 2, 'failed': []}\n",
        encoding="utf-8",
    )

    monkeypatch.delenv("PYTEST_CURRENT_TEST", raising=False)
    monkeypatch.setenv("AUTO_SEED_ACADEMIC_KB", "1")
    monkeypatch.setattr(main_mod, "_academic_seed_dirs", lambda _p: (uniinfo_dir, crawler_dir))
    monkeypatch.setattr(search_engine, "_get_academic_kb_dir", lambda _d=None: kb_dir)
    monkeypatch.setattr(main_mod.KbBase.metadata, "create_all", lambda **_kw: None)

    class _DummySession:
        def __init__(self, *_a, **_kw):
            pass

        def __enter__(self):
            return self

        def __exit__(self, *_a):
            return False

        def scalar(self, *_a, **_kw):
            return 1  # skip SQL kb_* load, exercise vector recovery check

    monkeypatch.setattr(main_mod, "Session", _DummySession)
    importlib.invalidate_caches()
    main_mod._bootstrap_academic_kb_if_empty()

    flag = tmp_path / "rebuilt.flag"
    assert flag.is_file() and flag.read_text(encoding="utf-8") == "True"


def test_consistency_fixes_backlog_reject_deadline_unsplit_patch_and_ce_floor(client, db_session, monkeypatch):
    from datetime import date, datetime, time, timedelta
    from database import VN_TZ
    from models import UserPreference
    from services import rag, search_engine
    from sqlalchemy import select

    u = _register(client, "consist_fix_u")
    today = datetime.now(VN_TZ).date()
    d_target = today + timedelta(days=2)
    dl = d_target

    # 1. Queued task stays schedulable after its preview draft is removed (rejected)
    t_res = client.post(
        "/api/v1/tasks",
        headers=u["h"],
        json={"title": "Queued Essay", "duration_minutes": 60, "priority": 1, "deadline": dl.isoformat()},
    )
    assert t_res.status_code == 201, t_res.text
    task_id = t_res.json()["id"]

    s1 = client.post(
        "/api/v1/tasks/schedule",
        headers=u["h"],
        json={"window_start": d_target.isoformat(), "window_end": d_target.isoformat()},
    )
    assert s1.status_code == 200, s1.text
    assert len(s1.json()["proposals"]) == 1
    prop_id = s1.json()["proposals"][0]["id"]

    rej = client.post(f"/api/v1/proposals/{prop_id}/reject", headers=u["h"])
    assert rej.status_code == 200, rej.text

    s2 = client.post(
        "/api/v1/tasks/schedule",
        headers=u["h"],
        json={"window_start": d_target.isoformat(), "window_end": d_target.isoformat()},
    )
    assert s2.status_code == 200, s2.text
    assert len(s2.json()["proposals"]) == 1
    prop2_id = s2.json()["proposals"][0]["id"]
    assert s2.json()["proposals"][0]["task_id"] == task_id

    # 2. request-slot rejects end_time beyond task deadline (422) and copies deadline on title change
    after_dl_start = datetime.combine(dl + timedelta(days=1), time(9, 0), tzinfo=VN_TZ)
    bad_req = client.post(
        f"/api/v1/proposals/{prop2_id}/request-slot",
        headers=u["h"],
        json={
            "start_time": after_dl_start.isoformat(),
            "end_time": (after_dl_start + timedelta(minutes=60)).isoformat(),
        },
    )
    assert bad_req.status_code == 422, bad_req.text

    ok_req_start = datetime.combine(dl, time(10, 0), tzinfo=VN_TZ)
    ok_req = client.post(
        f"/api/v1/proposals/{prop2_id}/request-slot",
        headers=u["h"],
        json={
            "title": "Queued Essay v2",
            "start_time": ok_req_start.isoformat(),
            "end_time": (ok_req_start + timedelta(minutes=60)).isoformat(),
        },
    )
    assert ok_req.status_code == 200, ok_req.text
    assert ok_req.json()["task_deadline"] == dl.isoformat()

    # 3. PATCH /proposals/{id} preserves extra_slots_json on split proposals and rejects overlap
    pref = db_session.scalar(select(UserPreference).where(UserPreference.user_id == u["id"]))
    pref.max_block_minutes = 60
    db_session.commit()

    split_task = client.post(
        "/api/v1/tasks",
        headers=u["h"],
        json={"title": "Split Draft Task", "duration_minutes": 120, "priority": 2, "deadline": (dl + timedelta(days=2)).isoformat()},
    )
    assert split_task.status_code == 201, split_task.text
    s3 = client.post(
        "/api/v1/tasks/schedule",
        headers=u["h"],
        json={"window_start": (dl + timedelta(days=1)).isoformat(), "window_end": (dl + timedelta(days=1)).isoformat()},
    )
    assert s3.status_code == 200, s3.text
    split_props = [p for p in s3.json()["proposals"] if p["task_id"] == split_task.json()["id"]]
    assert split_props and len(split_props[0]["extra_slots"]) >= 1
    sp = split_props[0]
    kept_extra_start = datetime.fromisoformat(sp["extra_slots"][0]["start_time"])

    # Overlap with extra_slots must return 409
    ov_patch = client.patch(
        f"/api/v1/proposals/{sp['id']}",
        headers=u["h"],
        json={"start_time": kept_extra_start.isoformat(), "end_time": (kept_extra_start + timedelta(minutes=60)).isoformat()},
    )
    assert ov_patch.status_code == 409, ov_patch.text

    # Non-overlapping move of block 0 preserves extra_slots
    mv_start = datetime.combine(dl + timedelta(days=1), time(16, 0), tzinfo=VN_TZ)
    ok_patch = client.patch(
        f"/api/v1/proposals/{sp['id']}",
        headers=u["h"],
        json={"start_time": mv_start.isoformat(), "end_time": (mv_start + timedelta(minutes=60)).isoformat()},
    )
    assert ok_patch.status_code == 200, ok_patch.text
    assert len(ok_patch.json()["extra_slots"]) == len(sp["extra_slots"])
    assert ok_patch.json()["duration_minutes"] == sp["duration_minutes"]

    # 4. _rank_academic_candidates filters < 0.05 noise for general queries, preserves direct_lookup
    monkeypatch.setattr(rag, "rerank_academic_pairs", lambda _q, texts: [0.01, 0.85][: len(texts)])
    h_low = rag.Hit(text="noise text", score=0.5, source="https://hcmus.edu.vn/a")
    h_high = rag.Hit(text="tuition regulation", score=0.6, source="https://hcmus.edu.vn/b")
    ranked_general = search_engine._rank_academic_candidates(
        "tuition", [], [h_low, h_high], [], top_k=3, is_direct_lookup=False
    )
    assert [h.text for h in ranked_general] == ["tuition regulation"]

    ranked_direct = search_engine._rank_academic_candidates(
        "Giảng viên X", [h_low, h_high], [], [], top_k=3, is_direct_lookup=True
    )
    assert len(ranked_direct) == 2


def test_startup_warmup_preloads_academic_index_and_models(tmp_path, monkeypatch):
    import main as main_mod
    from services import rag as rag_svc
    from services import search_engine

    import json

    kb_dir = tmp_path / "academic_kb"
    kb_dir.mkdir(parents=True)
    (kb_dir / "owner_0.idx").write_text(
        json.dumps([
            {
                "source": "https://hcmus.edu.vn/about",
                "doc_title": "About",
                "current_section": "Intro",
                "embed_model": "intfloat/multilingual-e5-small",
                "text": "[About > Intro]\nHCMUS academic regulations",
                "vec": [0.1] * 4,
            }
        ]),
        encoding="utf-8",
    )

    calls = []

    class _FakeEmbedder:
        def encode(self, texts, normalize_embeddings=True):
            calls.append(("encode", tuple(texts), normalize_embeddings))
            return [[0.1] * 384]

    class _FakeReranker:
        def predict(self, pairs):
            calls.append(("predict", tuple(pairs)))
            return [0.5]

    monkeypatch.setattr(rag_svc, "_get_academic_embedder", lambda: _FakeEmbedder())
    monkeypatch.setattr(rag_svc, "_get_academic_reranker", lambda: _FakeReranker())
    monkeypatch.setattr(search_engine, "_get_academic_kb_dir", lambda _d=None: kb_dir)
    monkeypatch.setattr(main_mod, "_bootstrap_academic_kb_if_empty", lambda: calls.append(("bootstrap",)))
    monkeypatch.delenv("PYTEST_CURRENT_TEST", raising=False)
    monkeypatch.setenv("AUTO_WARMUP_ACADEMIC_MODELS", "1")

    main_mod._startup_academic_kb_and_warmup()

    assert ("bootstrap",) in calls
    assert any(c[0] == "encode" for c in calls)
    assert any(c[0] == "predict" for c in calls)





