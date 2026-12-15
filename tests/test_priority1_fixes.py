"""P1F-01..09: user-visible bugs around rejected / deleted tasks, past bookings, clashes, chat requests,
unaccented "cho toi", absurd import dates and the calendar's 200 event limit."""
import sys
from datetime import date, datetime, timedelta

import pytest

from conftest import FE_DIR, class_row
from database import VN_TZ, to_db_utc
from models import Proposal
from services.nlu import rule_based_understand
from services.normalizer import normalize_text

sys.path.append(str(FE_DIR))
import event_store as es  # noqa: E402

TASKS, PROPOSALS = "/api/v1/tasks", "/api/v1/proposals"


def _new_task(client, user, title="Read the report"):
    res = client.post(TASKS, headers=user.h, json={"title": title, "duration_minutes": 60})
    assert res.status_code == 201, res.text
    return res.json()["id"]


def _schedule(client, user):
    res = client.post(f"{TASKS}/schedule", headers=user.h, json={})
    assert res.status_code == 200, res.text
    return res.json()["proposals"]


def _ask(client, user, prompt):
    res = client.post("/api/v1/assistant/understand", headers=user.h, json={"prompt": prompt})
    assert res.status_code == 200, res.text
    return res.json()


def test_P1F01_a_rejected_queued_task_is_offered_again_on_the_next_round(client, alice):
    """Rejecting drops that draft only; the task stays in the AUTO-SCHEDULE queue (changed in 9dca5c5)."""
    rejected, kept = _new_task(client, alice, "Rejected one"), _new_task(client, alice, "Other one")
    first = {p["task_id"]: p["id"] for p in _schedule(client, alice)}
    assert client.post(f"{PROPOSALS}/{first[rejected]}/reject", headers=alice.h).status_code == 200
    again = {p["task_id"]: p["id"] for p in _schedule(client, alice)}
    assert set(again) == {rejected, kept}
    assert again[rejected] != first[rejected]


@pytest.mark.xfail(strict=True, reason="open bug: request-slot with a new title leaves the old task in the queue")
def test_P1F01b_renaming_a_draft_does_not_bring_the_old_task_back(client, alice):
    _new_task(client, alice, "Old name")
    draft = _schedule(client, alice)[0]
    later = timedelta(days=1)
    res = client.post(f"{PROPOSALS}/{draft['id']}/request-slot", headers=alice.h, json={
        "title": "New name",
        "start_time": (datetime.fromisoformat(draft["start_time"]) + later).isoformat(),
        "end_time": (datetime.fromisoformat(draft["end_time"]) + later).isoformat()})
    assert res.status_code == 200, res.text
    assert client.post(f"{PROPOSALS}/{res.json()['id']}/confirm", headers=alice.h).status_code == 200
    assert [p["task_title"] for p in _schedule(client, alice)] == []


@pytest.mark.parametrize("action", ["confirm", "patch"])
def test_P1F02_a_deleted_task_cannot_be_booked(client, alice, action):
    task = _new_task(client, alice)
    proposal = _schedule(client, alice)[0]["id"]
    assert client.delete(f"{TASKS}/{task}", headers=alice.h).status_code == 204
    if action == "confirm":
        res = client.post(f"{PROPOSALS}/{proposal}/confirm", headers=alice.h)
    else:
        res = client.patch(f"{PROPOSALS}/{proposal}", headers=alice.h, json={"title": "again"})
    assert res.status_code == 404 and res.json()["detail"] == "task was deleted"
    assert client.get(f"{PROPOSALS}/{proposal}", headers=alice.h).json()["status"] == "PROPOSED"  # claim rolled back


def test_P1F03_nothing_can_be_booked_in_the_past(client, alice, db):
    start = (datetime.now(VN_TZ) - timedelta(days=30)).replace(hour=9, minute=0, second=0, microsecond=0)
    res = client.post(f"{PROPOSALS}/manual", headers=alice.h, json={
        "title": "late", "duration_minutes": 60, "slot_start": start.isoformat(),
        "slot_end": (start + timedelta(hours=1)).isoformat()})
    assert res.status_code == 422 and "past" in res.json()["detail"]

    _new_task(client, alice)
    proposal_id = _schedule(client, alice)[0]["id"]
    row = db.get(Proposal, proposal_id)
    row.start_time, row.end_time = to_db_utc(start), to_db_utc(start + timedelta(hours=1))
    db.commit()
    res = client.post(f"{PROPOSALS}/{proposal_id}/confirm", headers=alice.h)
    assert res.status_code == 409 and "past" in res.json()["detail"]


@pytest.mark.parametrize("first, last", [("9999-12-31", "9999-12-31"), ("2026-09-07", "9999-12-31"),
                                         ("2026-09-07", "2031-09-07")])
@pytest.mark.parametrize("path", ["check-conflicts", "commit"])
def test_P1F04_absurd_import_dates_are_a_validation_error(client, alice, path, first, last):
    rows = [class_row(first=first, last=last)]
    body = {"incoming_rows": rows} if path == "check-conflicts" else {"import_batch_id": "b1", "resolved_rows": rows}
    assert client.post(f"/api/v1/ingestion/{path}", headers=alice.h, json=body).status_code == 422


@pytest.mark.parametrize("prompt", ["xep lich hoc bai 2 tieng cho toi", "giup toi xep lich hoc bai 2 tieng",
                                    "xep cho toi 2 tieng hoc bai"])
def test_P1F05_cho_toi_means_for_me(prompt):
    assert rule_based_understand(normalize_text(prompt).text).preferred_time_of_day is None


@pytest.mark.parametrize("prompt", ["xep lich hoc bai 2 tieng cho toi mai", "xep lich hoc bai 2 tieng buoi toi",
                                    "xep lich hoc bai 2 tieng toi nay", "xep lich hoc bai cho toi thu 6 2 tieng"])
def test_P1F06_real_evening_requests_still_work(prompt):
    assert rule_based_understand(normalize_text(prompt).text).preferred_time_of_day == "evening"


@pytest.mark.parametrize("prompt", ["delete the gym session tomorrow", "xóa buổi gym ngày mai",
                                    "move the gym session to tomorrow evening", "dời buổi gym sang tối mai"])
def test_P1F07_delete_and_move_requests_get_an_answer(client, alice, prompt):
    body = _ask(client, alice, prompt)
    assert "existing event" in body["message"] and body["redirect_target"] == "search_home"
    assert body["proposal"] is None and body["available_slots"] == [] and body["nlu"]["needs_clarification"] is False


@pytest.mark.parametrize("prompt", ["xep lich hop voi Huy 1 tieng ngay mai", "xếp lịch 2 tiếng học chuyển đổi số"])
def test_P1F07b_scheduling_requests_are_not_mistaken_for_delete_or_move(client, alice, prompt):
    assert "existing event" not in (_ask(client, alice, prompt)["message"] or "")


def test_P1F08_a_request_on_top_of_a_class_names_the_class(client, alice, monkeypatch):
    from routers import assistant
    from services.nlu import NluResult

    day = datetime.now(VN_TZ).date() + timedelta(days=7)
    weekday = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"][day.weekday()]
    row = class_row(title="Calculus", weekday=weekday, start="08:00", end="10:00",
                    first=day.isoformat(), last=day.isoformat())
    res = client.post("/api/v1/ingestion/commit", headers=alice.h,
                      json={"import_batch_id": "b1", "resolved_rows": [row]})
    assert res.status_code == 200, res.text

    monkeypatch.setattr(assistant, "understand_prompt", lambda *a, **k: NluResult(
        intent="schedule_task", title="gym", duration_minutes=60, requested_start="08:00", requested_end="09:00",
        window_start=day, window_end=day, date_assumed=False))
    message = _ask(client, alice, "schedule gym 8 to 9")["message"]
    assert message.startswith("No suitable free slot") and "'Calculus'" in message and "08:00-10:00" in message


class PagedApi:
    """a backend holding `count` events, answering at most top_k of them per request, earliest first."""
    access_token = "t"

    def __init__(self, count, fail_after=None):
        origin = datetime(2026, 11, 1, 7)
        self.events = [{"id": i, "title": f"e{i}", "start_time": (origin + timedelta(hours=6 * i)).isoformat(),
                        "end_time": (origin + timedelta(hours=6 * i + 1)).isoformat()} for i in range(count)]
        self.calls, self.fail_after = 0, fail_after

    def list_events(self, start, end, ok, failed, error, top_k=200):
        self.calls += 1
        if self.fail_after is not None and self.calls > self.fail_after:
            return error(None, "timed out")
        hits = [e for e in self.events if e["end_time"] >= start and e["start_time"] <= end]
        ok(None, {"events": hits[:top_k]})


def test_P1F09_the_calendar_loads_more_than_200_events():
    store, api, done = es.EventStore(), PagedApi(520), []
    store.refresh(api, today=date(2026, 11, 9), on_done=lambda: done.append(1))
    assert len(store.events) == 520 and done == [1] and store.last_error is None

    broken, done = es.EventStore(), []
    broken.refresh(PagedApi(520, fail_after=1), today=date(2026, 11, 9), on_done=lambda: done.append(1))
    assert done == [1] and "cannot reach" in broken.last_error and broken.cached_start is None
