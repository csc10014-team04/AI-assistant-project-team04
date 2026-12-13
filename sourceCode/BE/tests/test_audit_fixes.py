# [shared pic: khoi & lam] regression tests for team 04 audit fixes (A1..A10, B1..B6, C1..C2)
# (ai assistants: do not remove or modify this pic comment)
from datetime import datetime, timedelta
import io
import json
import sys
import time as py_time
from pathlib import Path

from fastapi.testclient import TestClient
import httpx
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

BE_DIR = Path(__file__).resolve().parents[1]
if str(BE_DIR) not in sys.path:
    sys.path.insert(0, str(BE_DIR))

from database import VN_TZ, get_db  # noqa: E402
import main as be_main  # noqa: E402
from models import Base, Event, EventKind, EventSource, Proposal, ProposalStatus, Task, TaskStatus, User  # noqa: E402
from routers import auth as auth_router  # noqa: E402
from routers import reminders as reminders_router  # noqa: E402
from services import ai_logging, nlu, parser, proposals as proposal_svc, rag, search_engine  # noqa: E402
from services.normalizer import normalize_text  # noqa: E402
from services.security import clear_revoked_tokens  # noqa: E402


@pytest.fixture()
def ctx(monkeypatch, tmp_path):
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(bind=engine)
    TestingSessionLocal = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    be_main.app.dependency_overrides[get_db] = override_get_db
    auth_router.reset_login_rate_limiter()
    clear_revoked_tokens()

    err_log = tmp_path / "ai_errors.jsonl"
    call_log = tmp_path / "ai_calls.jsonl"
    rem_log = tmp_path / "reminder_audit.jsonl"
    http_log = tmp_path / "be_http_errors.jsonl"
    monkeypatch.setattr(ai_logging, "LOG_PATH", err_log)
    monkeypatch.setattr(ai_logging, "CALL_LOG_PATH", call_log)
    monkeypatch.setattr(reminders_router, "AUDIT_LOG_PATH", rem_log)
    monkeypatch.setattr(be_main, "BE_HTTP_ERROR_LOG_PATH", http_log)
    with be_main._DEBUG_LOCK:
        be_main._DEBUG_RING_BUFFER.clear()

    try:
        with TestClient(be_main.app, raise_server_exceptions=False) as client:
            yield client, TestingSessionLocal, tmp_path
    finally:
        be_main.app.dependency_overrides.clear()


def _register(client: TestClient, username: str) -> dict:
    res = client.post(
        "/api/v1/auth/register",
        json={"username": username, "password": "Password123!", "display_name": username},
    )
    assert res.status_code == 201, res.text
    body = res.json()
    return {"id": body["user_id"], "h": {"Authorization": f"Bearer {body['access_token']}"}}


def test_a1_a2_debug_endpoint_gated_and_500_sanitized(ctx, monkeypatch):
    client, _, _ = ctx

    # A1: disabled by default -> 404
    monkeypatch.delenv("ENABLE_DEBUG_API", raising=False)
    monkeypatch.delenv("DEBUG_API_KEY", raising=False)
    assert client.get("/api/v1/debug/logs").status_code == 404

    # A1: enabled without matching key -> 403
    monkeypatch.setenv("ENABLE_DEBUG_API", "1")
    monkeypatch.setenv("DEBUG_API_KEY", "secret-debug-key-123")
    assert client.get("/api/v1/debug/logs").status_code == 403
    assert client.get("/api/v1/debug/logs", headers={"X-Debug-Key": "wrong"}).status_code == 403

    # A1: log a failure with prompt & user_id, verify debug logs redacts both
    ai_logging.log_ai_failure("TIMEOUT", "xep lich bi mat 123", "timed out", user_id=42)
    ai_logging.log_ai_call("scheduling_nlu", "FALLBACK", "http://127.0.0.1:8000", "qwen", "bi mat", user_id=42)
    ok = client.get("/api/v1/debug/logs", headers={"X-Debug-Key": "secret-debug-key-123"})
    assert ok.status_code == 200
    dbg = ok.json()
    assert dbg["recent_ai_errors"][0]["user_id"] == "redacted"
    assert dbg["recent_ai_errors"][0]["prompt"] == "[redacted]"
    assert dbg["recent_ai_calls"][0]["user_id"] == "redacted"
    assert dbg["recent_ai_calls"][0]["prompt"] == "[redacted]"

    # A2:Unhandled 500 exception returns only detail + request_id without traceback
    def _boom(*_args, **_kwargs):
        raise RuntimeError("sensitive internal connection string failure")

    monkeypatch.setattr(search_engine, "execute_local_search", lambda *_a, **_kw: _boom())
    u = _register(client, "err_user")
    monkeypatch.setattr("routers.search.execute_local_search", _boom)
    res_500 = client.get("/api/v1/search/events?q=test", headers=u["h"])
    assert res_500.status_code == 500
    body = res_500.json()
    assert body["detail"] == "Internal Server Error"
    assert "request_id" in body
    assert "traceback" not in body
    assert "debug_origin" not in body
    assert "sensitive internal connection string" not in res_500.text


def test_a4_a5_ingestion_auth_limits_and_magic_bytes(ctx, monkeypatch):
    client, _, _ = ctx
    u = _register(client, "ing_user")

    # A4 & A5: unauthenticated parse-preview and resolve-preview return 401
    assert client.post("/api/v1/ingestion/parse-preview", data={"raw_content": "abc"}).status_code == 401
    assert (
        client.post(
            "/api/v1/ingestion/resolve-preview",
            json={"import_batch_id": "b1", "valid_rows": [], "corrected_rows": [], "skipped_line_numbers": []},
        ).status_code
        == 401
    )

    # A5: spoofed magic bytes rejected with 415/ValueError
    spoof_pdf = client.post(
        "/api/v1/ingestion/parse-preview",
        headers=u["h"],
        files={"file": ("fake.pdf", b"not a pdf file at all", "application/pdf")},
    )
    assert spoof_pdf.status_code == 415
    assert "signature" in spoof_pdf.json()["detail"].lower()

    spoof_png = client.post(
        "/api/v1/ingestion/parse-preview",
        headers=u["h"],
        files={"file": ("fake.png", b"MZ\x90\x00not_a_png", "image/png")},
    )
    assert spoof_png.status_code == 415
    assert "signature" in spoof_png.json()["detail"].lower()

    # A5: PDF page cap (> MAX_PDF_PAGES) rejected
    class _FakePdf:
        pages = [object() for _ in range(5)]
        def __enter__(self): return self
        def __exit__(self, *a): return False

    monkeypatch.setattr(parser, "MAX_PDF_PAGES", 3)
    if parser._PDFPLUMBER_AVAILABLE:
        monkeypatch.setattr(parser.pdfplumber, "open", lambda *_a, **_kw: _FakePdf())
        with pytest.raises(ValueError, match="maximum supported limit of 3 pages"):
            parser._parse_pdf_timetable(b"%PDF-1.4\n1 0 obj", "big.pdf")

    # A4: resolve-preview rejects > 500 valid_rows with 422
    row = {
        "line_number": 1,
        "course_code": "CSC101",
        "title": "Intro",
        "kind": "CLASS",
        "start_time": "08:00",
        "end_time": "10:00",
        "first_date": "2026-09-07",
        "last_date": "2026-12-14",
        "weekday": "MON",
        "room": "A1",
    }
    oversized = client.post(
        "/api/v1/ingestion/resolve-preview",
        headers=u["h"],
        json={"import_batch_id": "b1", "valid_rows": [row] * 501, "corrected_rows": [], "skipped_line_numbers": []},
    )
    assert oversized.status_code == 422


def test_a6_a7_a10_auth_422_admin_kb_guard_and_delete_scrub(ctx, monkeypatch, tmp_path):
    client, _, _ = ctx

    # A6: username == password returns 422 instead of 500 AttributeError
    same_pw = client.post(
        "/api/v1/auth/register",
        json={"username": "UserPass1!", "password": "UserPass1!", "display_name": "Same"},
    )
    assert same_pw.status_code == 422

    # A7: shared academic KB upload endpoint removed (loaded offline via load_into_backend_kb.py)
    u = _register(client, "student_only")
    removed = client.post(
        "/api/v1/search/academic/documents",
        headers=u["h"],
        files={"file": ("doc.txt", b"Quy che 138 tin chi", "text/plain")},
    )
    assert removed.status_code == 404

    # A10: DELETE /me scrubs user's JSONL entries from ai_errors, ai_calls, and reminder_audit
    other = _register(client, "other_keep")
    ai_logging.log_ai_failure("TIMEOUT", "secret prompt u", "timeout", user_id=u["id"])
    ai_logging.log_ai_failure("TIMEOUT", "keep prompt other", "timeout", user_id=other["id"])
    ai_logging.log_ai_call("scheduling_nlu", "OK", "http://127.0.0.1:8000", "qwen", "p_u", user_id=u["id"])
    ai_logging.log_ai_call("scheduling_nlu", "OK", "http://127.0.0.1:8000", "qwen", "p_o", user_id=other["id"])

    ev_res = client.post(
        "/api/v1/events",
        headers=u["h"],
        json={
            "title": "Keep Audit Test",
            "kind": "TASK",
            "start_time": "2026-12-10T09:00:00+07:00",
            "end_time": "2026-12-10T10:00:00+07:00",
            "is_important": True,
        },
    )
    assert ev_res.status_code == 201
    client.post(f"/api/v1/events/{ev_res.json()['id']}/reminder-audit", headers=u["h"], json={"offset_minutes": 15})

    ev_other = client.post(
        "/api/v1/events",
        headers=other["h"],
        json={
            "title": "Other Audit Keep",
            "kind": "TASK",
            "start_time": "2026-12-10T09:00:00+07:00",
            "end_time": "2026-12-10T10:00:00+07:00",
            "is_important": True,
        },
    )
    client.post(f"/api/v1/events/{ev_other.json()['id']}/reminder-audit", headers=other["h"], json={"offset_minutes": 15})

    del_res = client.request(
        "DELETE",
        "/api/v1/auth/me",
        headers=u["h"],
        json={"current_password": "Password123!"},
    )
    assert del_res.status_code == 200

    err_uids = [json.loads(line)["user_id"] for line in ai_logging.LOG_PATH.read_text(encoding="utf-8").splitlines() if line]
    call_uids = [json.loads(line)["user_id"] for line in ai_logging.get_call_log_path().read_text(encoding="utf-8").splitlines() if line]
    rem_uids = [json.loads(line)["owner_id"] for line in reminders_router.AUDIT_LOG_PATH.read_text(encoding="utf-8").splitlines() if line]
    assert u["id"] not in err_uids and other["id"] in err_uids
    assert u["id"] not in call_uids and other["id"] in call_uids
    assert u["id"] not in rem_uids and other["id"] in rem_uids


def test_b1_b2_b3_b4_events_conflicts_atomic_confirm_and_nl_prefs(ctx):
    client, SessionLocal, _ = ctx
    u = _register(client, "sched_user")

    # B3: unsupported recurrence_rule or description -> 422 instead of silent drop
    assert (
        client.post(
            "/api/v1/events",
            headers=u["h"],
            json={
                "title": "Recurring Test",
                "kind": "EVENT",
                "start_time": "2026-12-08T08:00:00+07:00",
                "end_time": "2026-12-08T09:00:00+07:00",
                "recurrence_rule": "FREQ=WEEKLY",
            },
        ).status_code
        == 422
    )
    assert (
        client.post(
            "/api/v1/events",
            headers=u["h"],
            json={
                "title": "Desc Test",
                "kind": "EVENT",
                "start_time": "2026-12-08T08:00:00+07:00",
                "end_time": "2026-12-08T09:00:00+07:00",
                "description": "Important details",
            },
        ).status_code
        == 422
    )

    # B1: create event then verify overlapping POST /events, PATCH /events/{id}, and ingestion/commit return 409
    ev1 = client.post(
        "/api/v1/events",
        headers=u["h"],
        json={
            "title": "Morning Class",
            "kind": "CLASS",
            "start_time": "2026-12-07T08:00:00+07:00",
            "end_time": "2026-12-07T10:00:00+07:00",
        },
    )
    assert ev1.status_code == 201

    clash = client.post(
        "/api/v1/events",
        headers=u["h"],
        json={
            "title": "Overlapping Study",
            "kind": "TASK",
            "start_time": "2026-12-07T09:00:00+07:00",
            "end_time": "2026-12-07T11:00:00+07:00",
        },
    )
    assert clash.status_code == 409
    assert "Morning Class" in clash.json()["detail"]

    ev2 = client.post(
        "/api/v1/events",
        headers=u["h"],
        json={
            "title": "Afternoon Study",
            "kind": "TASK",
            "start_time": "2026-12-07T14:00:00+07:00",
            "end_time": "2026-12-07T16:00:00+07:00",
        },
    )
    assert ev2.status_code == 201
    ev2_id = ev2.json()["id"]

    # Patch ev2 to slightly shift within its own old window (must exclude self and succeed)
    self_shift = client.patch(
        f"/api/v1/events/{ev2_id}",
        headers=u["h"],
        json={"start_time": "2026-12-07T15:00:00+07:00", "end_time": "2026-12-07T17:00:00+07:00"},
    )
    assert self_shift.status_code == 200

    # Patch ev2 to collide with Morning Class -> 409
    patch_clash = client.patch(
        f"/api/v1/events/{ev2_id}",
        headers=u["h"],
        json={"start_time": "2026-12-07T08:30:00+07:00", "end_time": "2026-12-07T09:30:00+07:00"},
    )
    assert patch_clash.status_code == 409

    # B1: ingestion/commit rejects intra-batch overlap with 409
    bad_commit = client.post(
        "/api/v1/ingestion/commit",
        headers=u["h"],
        json={
            "import_batch_id": "b-overlap",
            "resolved_rows": [
                {
                    "line_number": 1, "course_code": "C1", "title": "Sub A", "kind": "CLASS",
                    "weekday": "TUE", "start_time": "08:00", "end_time": "10:00",
                    "first_date": "2026-12-08", "last_date": "2026-12-08",
                },
                {
                    "line_number": 2, "course_code": "C2", "title": "Sub B", "kind": "CLASS",
                    "weekday": "TUE", "start_time": "09:00", "end_time": "11:00",
                    "first_date": "2026-12-08", "last_date": "2026-12-08",
                },
            ],
        },
    )
    assert bad_commit.status_code == 409

    # B2: confirm_proposal atomic transition prevents double creation
    with SessionLocal() as db:
        t = Task(owner_id=u["id"], title="Atomic Task", duration_minutes=60, priority=2, status=TaskStatus.PENDING)
        db.add(t)
        db.flush()
        p = Proposal(
            owner_id=u["id"],
            task_id=t.id,
            start_time=datetime(2026, 12, 9, 10, 0, tzinfo=VN_TZ).astimezone(VN_TZ).replace(tzinfo=None)
            - timedelta(hours=7),
            end_time=datetime(2026, 12, 9, 11, 0, tzinfo=VN_TZ).astimezone(VN_TZ).replace(tzinfo=None)
            - timedelta(hours=7),
            status=ProposalStatus.PROPOSED,
        )
        db.add(p)
        db.commit()
        pid = p.id

    c1 = client.post(f"/api/v1/proposals/{pid}/confirm", headers=u["h"])
    c2 = client.post(f"/api/v1/proposals/{pid}/confirm", headers=u["h"])
    assert c1.status_code == 200
    assert c2.status_code == 409

    # B4: natural_language_preference updates fields or raises 422 if unrecognized
    nl_ok = client.post(
        "/api/v1/user/preferences",
        headers=u["h"],
        json={"natural_language_preference": "không học sau 22h, dậy lúc 6h30, nghỉ giữa ca 20 phút, tối đa 2 tiếng"},
    )
    assert nl_ok.status_code == 200
    nl_body = nl_ok.json()
    assert nl_body["sleep_start"] == "22:00"
    assert nl_body["sleep_end"] == "06:30"
    assert nl_body["min_break_minutes"] == 20
    assert nl_body["max_block_minutes"] == 120
    assert set(nl_body["applied_natural_language_fields"]) == {
        "sleep_start", "sleep_end", "min_break_minutes", "max_block_minutes"
    }

    nl_bad = client.post(
        "/api/v1/user/preferences",
        headers=u["h"],
        json={"natural_language_preference": "toi thich mau xanh"},
    )
    assert nl_bad.status_code == 422


def test_b5_b6_c1_c2_normalizer_search_rag_and_nlu_budget(ctx, tmp_path):
    client, SessionLocal, _ = ctx

    # B5: "5 k" must not turn into "5 không" and "room cc" must keep "cc"
    n_run = normalize_text("xếp lịch chay bo 5 k chiều nay")
    assert "không" not in n_run.text and "5 k" in n_run.text
    n_room = normalize_text("lớp học ở room cc nhé")
    assert "cc" in n_room.text.lower() and not n_room.profanity_found

    # B6: exact lexical match does not pull vector-only peer math course
    u = _register(client, "search_cov")
    for title in ("Xác suất thống kê", "Toán tổ hợp"):
        client.post(
            "/api/v1/events",
            headers=u["h"],
            json={
                "title": title,
                "kind": "CLASS",
                "start_time": (
                    "2026-12-10T08:00:00+07:00" if title == "Xác suất thống kê" else "2026-12-10T13:30:00+07:00"
                ),
                "end_time": (
                    "2026-12-10T10:00:00+07:00" if title == "Xác suất thống kê" else "2026-12-10T15:30:00+07:00"
                ),
            },
        )
    res_exact = client.get("/api/v1/search/events?q=x%C3%A1c%20su%E1%BA%A5t%20th%E1%BB%91ng%20k%C3%AA", headers=u["h"]).json()
    assert [e["title"] for e in res_exact["events"]] == ["Xác suất thống kê"]
    res_broad = client.get("/api/v1/search/events?q=m%C3%B4n%20to%C3%A1n", headers=u["h"]).json()
    assert len(res_broad["events"]) == 2

    # C1: two separate VectorIndex handles writing distinct sources preserve both
    idx_a = rag.VectorIndex(99, directory=tmp_path)
    idx_b = rag.VectorIndex(99, directory=tmp_path)
    idx_a.replace_source("src_a", ["Lớp Xác suất thống kê sáng thứ 2"])
    idx_b.replace_source("src_b", ["Lớp Mạng máy tính chiều thứ 4"])
    reloaded = rag.VectorIndex(99, directory=tmp_path)
    sources = {item["source"] for item in reloaded._items}
    assert sources == {"src_a", "src_b"}

    # C2: total timeout budget prevents retry once remaining budget <= 0.25s
    attempts = 0

    def _slow_bad_json(_req: httpx.Request) -> httpx.Response:
        nonlocal attempts
        attempts += 1
        py_time.sleep(0.95)
        return httpx.Response(200, json={"choices": [{"message": {"content": "{not-json"}}]})

    transport = httpx.MockTransport(_slow_bad_json)
    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(nlu, "LLM_TIMEOUT_SECONDS", 0.2)
        mp.setattr(nlu, "QUEUE_MAX_WAIT_SECONDS", 0.8)
        with httpx.Client(transport=transport) as hc:
            out = nlu.understand_prompt("xếp 2 tiếng học bài ngày mai", datetime.now(VN_TZ), client=hc)
    assert out.fallback_mode is True
    assert attempts == 1


def test_request_proposal_slot_deterministic_past_guard(ctx):
    client, SessionLocal, _ = ctx
    u = _register(client, "slot_now_user")
    ref_now = datetime(2026, 12, 10, 12, 0, tzinfo=VN_TZ)

    with SessionLocal() as db:
        task = Task(owner_id=u["id"], title="Study Slot", duration_minutes=60, priority=2, status=TaskStatus.PENDING)
        db.add(task)
        db.flush()
        prop = Proposal(
            owner_id=u["id"],
            task_id=task.id,
            start_time=datetime(2026, 12, 11, 7, 0),
            end_time=datetime(2026, 12, 11, 8, 0),
            status=ProposalStatus.PROPOSED,
        )
        db.add(prop)
        db.commit()

        # >15 minutes before `ref_now` (beyond PAST_TOLERANCE) must fail deterministically with 422
        with pytest.raises(proposal_svc.ProposalError) as exc_info:
            proposal_svc.request_proposal_slot(
                db,
                u["id"],
                prop.id,
                start_time=ref_now - timedelta(minutes=30),
                end_time=ref_now + timedelta(minutes=30),
                now=ref_now,
            )
        assert exc_info.value.status_code == 422

        # slot starting in the future relative to `ref_now` emits a child proposal
        child = proposal_svc.request_proposal_slot(
            db,
            u["id"],
            prop.id,
            start_time=ref_now + timedelta(hours=2),
            end_time=ref_now + timedelta(hours=3),
            now=ref_now,
        )
        assert child.parent_id == prop.id
        assert child.status == ProposalStatus.PROPOSED


def test_nguyen_qa_b1_b2_b3_and_slang_fixes(ctx, monkeypatch):
    from routers import assistant as assistant_router

    # B1: anti-conflation rule present in ACADEMIC_RAG_SYSTEM_PROMPT
    assert "NEVER merge or transfer attributes" in search_engine.ACADEMIC_RAG_SYSTEM_PROMPT

    # B2: bare 24h/am-pm clock points like '14h' set requested_start without becoming a 14-hour duration
    assert nlu.parse_clock_constraint("xếp lịch tập gym 14h ngày mai 1 tiếng") == (840, 1380)
    assert nlu.extract_duration_minutes("xếp lịch tập gym 14h ngày mai 1 tiếng") == 60
    # weekday + period without 'h' must NOT turn 'thứ 2 sáng' into 02:00
    assert nlu.parse_clock_constraint("xếp 2 tiếng học bài thứ 2 sáng") is None

    # Image 1 teencode + 'tìm ... buổi ... để tập' scheduling phrasing
    norm = normalize_text("hello ní, tui là tui ko thik tập gym buổi chiều á, ní tìm cho tui mấy bủi ok để tập trong tuần sau đi")
    assert "không" in norm.text and "thích" in norm.text and "tôi" in norm.text and "buổi" in norm.text
    res = nlu.rule_based_understand(norm.text)
    assert res.intent == "schedule_task"
    assert res.avoid_time_of_day == "afternoon"
    assert res.date_hint == "tuần sau"
    assert res.duration_minutes is None

    # B3: multiple distinct weekdays in one prompt returns single-session notice alongside proposal
    client, _, _ = ctx
    u = _register(client, "multi_day_user")
    fake_nlu = nlu.NluResult(
        intent="schedule_task",
        title="chạy bộ",
        duration_minutes=60,
        requested_start="06:00",
        requested_end="23:00",
        window_start=(datetime.now(VN_TZ) + timedelta(days=1)).date(),
        window_end=(datetime.now(VN_TZ) + timedelta(days=7)).date(),
        source="llm",
    )
    monkeypatch.setattr(assistant_router, "understand_prompt", lambda *a, **kw: fake_nlu)
    resp = client.post(
        "/api/v1/assistant/understand",
        headers=u["h"],
        json={"prompt": "xếp lịch chạy bộ 1 tiếng thứ 3, thứ 5, thứ 6, thứ 7, CN 6h"},
    )
    assert resp.status_code == 200, resp.text
    body = resp.json()
    assert body["proposal"] is not None
    assert "one session per proposal" in (body["message"] or "").lower()


def test_fallback_slots_scored_with_35_point_rubric_and_tags():
    from models import TimeSlot
    from routers.assistant import _slice_fallback_slots

    day = datetime(2026, 12, 14, 0, 0, tzinfo=VN_TZ)
    raw = [
        TimeSlot(day.replace(hour=19), day.replace(hour=21)),  # avoided evening slot
        TimeSlot(day.replace(hour=14), day.replace(hour=16)),  # preferred afternoon slot
    ]
    ranked = _slice_fallback_slots(
        raw,
        60,
        prefer="afternoon",
        avoid="evening",
        daily_busy_minutes={day.date(): 60},
        reference_date=day.date(),
    )
    assert len(ranked) >= 2
    assert ranked[0].start_time.startswith("2026-12-14T14:00")
    assert ranked[0].score is not None and ranked[0].score > ranked[-1].score
    assert "Best fit" in ranked[0].reason_tags
    assert "Matches afternoon" in ranked[0].reason_tags
    assert "Avoided evening" in ranked[-1].reason_tags
