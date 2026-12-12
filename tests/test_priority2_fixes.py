"""P2F-01..11: reminder times after edits, personal retrieval in the NLU prompt, suggested slots on the calendar,
reminders shown by the Android service, and telemetry in docker."""
import json
import os
import sys
import time
from datetime import datetime, timedelta, timezone

import httpx
import pytest

from conftest import _REAL_HTTPX_CLIENT, DEPLOY_DIR, FE_DIR, class_row
from database import VN_TZ
from services import rag
from services.nlu import understand_prompt

sys.path.append(str(FE_DIR))
import alarm_queue  # noqa: E402
import event_store as es  # noqa: E402
import notifier  # noqa: E402

EVENTS = "/api/v1/events"


def _day(offset=7, hour=9):
    return (datetime.now(VN_TZ) + timedelta(days=offset)).replace(hour=hour, minute=0, second=0, microsecond=0)


def _event(client, user, important=True, hour=9):
    start = _day(hour=hour)
    res = client.post(EVENTS, headers=user.h, json={
        "title": "Gym", "kind": "EVENT", "start_time": start.isoformat(),
        "end_time": (start + timedelta(hours=1)).isoformat(), "is_important": important})
    assert res.status_code == 201, res.text
    return res.json(), start


def test_P2F01_moving_or_unflagging_an_event_returns_the_reminder_change(client, alice):
    event, start = _event(client, alice)
    old = (start - timedelta(minutes=30)).isoformat()
    assert event["reminder"] == {"event_id": event["id"], "action": "updated", "offset_minutes": 30,
                                 "fire_at": old, "previous_fire_at": None}
    url = f"{EVENTS}/{event['id']}"
    later = start + timedelta(hours=3)
    moved = client.patch(url, headers=alice.h, json={
        "start_time": later.isoformat(), "end_time": (later + timedelta(hours=1)).isoformat()}).json()["reminder"]
    assert moved["action"] == "updated" and moved["previous_fire_at"] == old
    assert moved["fire_at"] == (later - timedelta(minutes=30)).isoformat()
    assert client.patch(url, headers=alice.h, json={"title": "Swim"}).json()["reminder"] is None
    off = client.patch(url, headers=alice.h, json={"is_important": False}).json()["reminder"]
    assert off["action"] == "cancelled" and off["fire_at"] is None and off["previous_fire_at"] == moved["fire_at"]


def test_P2F02_deleting_an_event_names_the_alarm_to_cancel(client, alice):
    event, start = _event(client, alice)
    res = client.delete(f"{EVENTS}/{event['id']}", headers=alice.h)
    assert res.status_code == 204 and res.headers["X-Reminder-Offset-Minutes"] == "30"
    assert res.headers["X-Reminder-Cancelled-Fire-At"] == (start - timedelta(minutes=30)).isoformat()
    plain, _ = _event(client, alice, important=False, hour=14)
    res = client.delete(f"{EVENTS}/{plain['id']}", headers=alice.h)
    assert res.status_code == 204 and "X-Reminder-Cancelled-Fire-At" not in res.headers


def test_P2F03_a_replacing_import_returns_the_alarms_of_removed_classes(client, alice):
    day = _day().date().isoformat()
    first = client.post("/api/v1/ingestion/commit", headers=alice.h,
                        json={"import_batch_id": "b1", "resolved_rows": [class_row(first=day, last=_day(21).date().isoformat())]})
    event_id = first.json()["events"][0]["id"]
    assert first.json()["cancelled_reminders"] == []
    assert client.put(f"/api/v1/reminders/{event_id}", headers=alice.h, json={"offset_minutes": 15}).status_code == 200
    second = client.post("/api/v1/ingestion/commit", headers=alice.h, json={
        "import_batch_id": "b2", "replace_previous_imports": True,
        "resolved_rows": [class_row(code="MTH1", title="Calculus", weekday="TUE", first=day, last=_day(21).date().isoformat())]})
    assert second.status_code == 200, second.text
    cancelled = second.json()["cancelled_reminders"]
    assert [(c["event_id"], c["action"], c["offset_minutes"]) for c in cancelled] == [(event_id, "cancelled", 15)]


def _sent_system_prompt(user_id, prompt):
    sent = []

    def handler(request):
        sent.append(json.loads(request.content))
        reply = {"intent": "schedule_task", "title": "on thi", "duration_minutes": 120}
        return httpx.Response(200, json={"choices": [{"message": {"content": json.dumps(reply)}}]})

    result = understand_prompt(prompt, datetime.now(VN_TZ), user_id=user_id,
                               client=_REAL_HTTPX_CLIENT(transport=httpx.MockTransport(handler)))
    assert result.fallback_mode is False
    return sent[0]["messages"][0]["content"]


def test_P2F04_the_nlu_prompt_does_not_inject_personal_timetable_rag():
    rag.VectorIndex(1).replace_source("timetable-a", ["MTH00012 Vi tích phân 2 (CLASS): Thứ 2 07:30-09:30"])
    rag.VectorIndex(2).replace_source("timetable-b", ["SECRET99 Vi tích phân 2 của người khác"])
    prompt = "xếp 2 tiếng ôn Vi tích phân 2"
    system = _sent_system_prompt(1, prompt)
    assert "own timetable" not in system and "MTH00012" not in system and "SECRET99" not in system
    assert "own timetable" not in _sent_system_prompt(3, prompt)

@pytest.mark.parametrize("content", ["{not valid json", '{"not": "a list"}'])
def test_P2F05_a_corrupt_index_does_not_break_understanding(content):
    path = rag.VectorIndex(1).path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="ascii")
    assert "own timetable" not in _sent_system_prompt(1, "xếp 2 tiếng ôn Vi tích phân 2")

def test_P2F06_pending_suggestions_are_listed_for_their_owner_until_answered(client, alice, bob):
    for title in ("Report", "Slides"):
        client.post("/api/v1/tasks", headers=alice.h, json={"title": title, "duration_minutes": 60})
    made = client.post("/api/v1/tasks/schedule", headers=alice.h, json={}).json()["proposals"]
    listed = client.get("/api/v1/proposals", headers=alice.h).json()
    assert sorted(p["id"] for p in listed) == sorted(p["id"] for p in made)
    assert client.get("/api/v1/proposals", headers=bob.h).json() == []
    assert client.post(f"/api/v1/proposals/{made[0]['id']}/reject", headers=alice.h).status_code == 200
    assert client.delete(f"/api/v1/tasks/{made[1]['task_id']}", headers=alice.h).status_code == 204
    assert client.get("/api/v1/proposals", headers=alice.h).json() == []


class SuggestApi:
    access_token = "t"
    reply = [{"id": 5, "task_title": "Report", "start_time": "2026-11-10T09:00:00+07:00",
              "end_time": "2026-11-10T10:00:00+07:00",
              "extra_slots": [{"start_time": "2026-11-11T09:00:00+07:00", "end_time": "2026-11-11T10:00:00+07:00"}]}]
    down = False

    def list_events(self, start, end, ok, failed, error, top_k=200):
        ok(None, {"events": []})

    def list_pending_proposals(self, ok, failed, error):
        error(None, "timed out") if self.down else ok(None, self.reply)


def test_P2F07_suggested_blocks_are_kept_apart_from_real_events():
    store, api = es.EventStore(), SuggestApi()
    store.refresh(api)
    assert store.events == [] and [s["kind"] for s in store.suggestions] == ["SUGGESTED"] * 2
    assert [s["proposal_id"] for s in store.suggestions] == [5, 5]
    api.down = True
    store.refresh(api)
    assert store.suggestions == []


def test_P2F08_the_alarm_queue_hands_each_due_alarm_to_one_reader(tmp_path):
    queue = str(tmp_path / alarm_queue.QUEUE_NAME)
    alarm_queue.put(queue, {"event_id": 1, "fire_at_epoch": 100.0})
    alarm_queue.put(queue, {"event_id": 1, "fire_at_epoch": 200.0})  # moved: replaces the old one
    alarm_queue.put(queue, {"event_id": 2, "fire_at_epoch": 900.0})
    lock = queue + ".lock"
    open(lock, "w").close()
    os.utime(lock, (time.time() - 60, time.time() - 60))  # left behind by a killed process
    assert [a["event_id"] for a in alarm_queue.claim_due(queue, 300.0)] == [1]
    assert alarm_queue.claim_due(queue, 300.0) == []
    assert [a["event_id"] for a in alarm_queue.pending(queue)] == [2]
    assert alarm_queue.was_delivered(queue, 1, 200.0) and not alarm_queue.was_delivered(queue, 1, 100.0)
    alarm_queue.forget_delivered(queue, 1, 200.0)
    assert alarm_queue.delivered(queue) == []


class Phone:
    """the scheduler on a pretend Android device with a real queue file."""

    def __init__(self, tmp_path, monkeypatch):
        self.queue = str(tmp_path / alarm_queue.QUEUE_NAME)
        monkeypatch.setattr(notifier, "_device_queue", lambda: self.queue)
        self.now = datetime(2026, 11, 9, 8, 0, tzinfo=timezone(timedelta(hours=7)))
        self.timers, self.shown, self.delivered = [], [], []
        self.scheduler = notifier.ReminderScheduler(
            reporter=self, notify=lambda *a: self.shown.append(a), now=lambda: self.now,
            timer=lambda delay, cb: self.timers.append(cb))
        self.fire_at = (self.now + timedelta(minutes=10)).isoformat()
        self.epoch = datetime.fromisoformat(self.fire_at).timestamp()

    def report_reminder_scheduled(self, event_id):
        pass

    def report_reminder_delivered(self, event_id, at=None, on_done=None):
        self.delivered.append((event_id, at))
        if on_done:
            on_done()

    def get_reminders(self, on_success):
        on_success(None, [{"event_id": 7, "fire_at": self.fire_at, "offset_minutes": 30, "delivered_at": None}])

    access_token = "t"


def test_P2F09_a_reminder_is_shown_once_whoever_fires_first(tmp_path, monkeypatch):
    phone = Phone(tmp_path, monkeypatch)
    phone.scheduler.schedule(7, phone.fire_at, "Gym")
    phone.timers[-1]()  # app first: the service must find nothing left
    assert len(phone.shown) == 1 and alarm_queue.claim_due(phone.queue, phone.epoch + 60) == []

    phone.scheduler.schedule(7, phone.fire_at, "Gym")
    alarm_queue.claim_due(phone.queue, phone.epoch + 1)  # service first
    phone.timers[-1]()
    assert len(phone.shown) == 1 and len(phone.delivered) == 1


def test_P2F10_service_deliveries_are_reported_with_their_time_and_not_repeated(tmp_path, monkeypatch):
    phone = Phone(tmp_path, monkeypatch)
    alarm_queue.put(phone.queue, {"event_id": 7, "fire_at_epoch": phone.epoch})
    alarm_queue.claim_due(phone.queue, phone.epoch + 5)
    phone.scheduler.sync_from_backend(phone, [])
    assert [e for e, _ in phone.delivered] == [7]
    assert datetime.fromisoformat(phone.delivered[0][1]).timestamp() == phone.epoch + 5
    assert phone.scheduler.pending() == [] and alarm_queue.delivered(phone.queue) == []
    assert phone.scheduler.apply_cancellations({"cancelled_reminders": [{"event_id": 7}]}) == 1


def test_P2F11_docker_turns_telemetry_on():
    compose = (DEPLOY_DIR / "docker-compose.yml").read_text(encoding="utf-8")
    assert "TELEMETRY_INTERVAL_SECONDS: ${TELEMETRY_INTERVAL_SECONDS:-60}" in compose
    assert "INFERENCE_QUEUE_LOGGING: ${INFERENCE_QUEUE_LOGGING:-1}" in compose
