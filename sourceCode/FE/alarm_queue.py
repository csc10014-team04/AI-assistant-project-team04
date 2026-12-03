"""
FILE: alarm_queue.py (shared by notifier.py in the app and service/main.py in the Android reminder service)
Two files in the app's private directory:
  alarm_queue.json      alarms still waiting          [{event_id, fire_at_epoch, title, message}]
  alarm_delivered.json  alarms the service has shown  [{event_id, fire_at_epoch, delivered_epoch}]
The app and the service are separate processes, so every read-modify-write holds a lock file.
Pure Python (no Kivy / jnius) so it is unit-tested on a PC.
"""
from __future__ import annotations

import json
import os
import time
from contextlib import contextmanager

QUEUE_NAME = "alarm_queue.json"
DELIVERED_NAME = "alarm_delivered.json"
MAX_DELIVERED = 100
LOCK_WAIT_SECONDS = 2.0
STALE_LOCK_SECONDS = 5.0  # a process killed while holding the lock must not block reminders forever


@contextmanager
def _locked(queue_path: str):
    lock = queue_path + ".lock"
    deadline = time.monotonic() + LOCK_WAIT_SECONDS
    while True:
        try:
            handle = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            break
        except (FileExistsError, PermissionError):
            try:
                if time.time() - os.path.getmtime(lock) > STALE_LOCK_SECONDS:
                    os.remove(lock)
                    continue
            except OSError:
                pass
            if time.monotonic() > deadline:
                raise TimeoutError(f"alarm queue is locked: {lock}")
            time.sleep(0.02)
    try:
        yield
    finally:
        os.close(handle)
        try:
            os.remove(lock)
        except OSError:
            pass


def _delivered_path(queue_path: str) -> str:
    return os.path.join(os.path.dirname(queue_path), DELIVERED_NAME)


def _read(path: str) -> list[dict]:
    try:
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
    except (OSError, ValueError):
        return []
    return [item for item in data if isinstance(item, dict)] if isinstance(data, list) else []


def _write(path: str, items: list[dict]) -> None:
    tmp = f"{path}.{os.getpid()}.tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(items, fh)
    os.replace(tmp, path)


def _same(item: dict, event_id: int, fire_at_epoch: float) -> bool:
    return item.get("event_id") == event_id and abs(float(item.get("fire_at_epoch", 0)) - fire_at_epoch) < 1


def pending(queue_path: str) -> list[dict]:
    return _read(queue_path)


def put(queue_path: str, alarm: dict) -> None:
    """add an alarm, replacing an older one of the same event."""
    with _locked(queue_path):
        items = [a for a in _read(queue_path) if a.get("event_id") != alarm["event_id"]]
        _write(queue_path, items + [alarm])


def remove(queue_path: str, event_id: int) -> bool:
    with _locked(queue_path):
        items = _read(queue_path)
        kept = [a for a in items if a.get("event_id") != event_id]
        if len(kept) == len(items):
            return False
        _write(queue_path, kept)
    return True


def claim_due(queue_path: str, now_epoch: float) -> list[dict]:
    """
    take every due alarm off the queue and note it as delivered in the same locked step, so the app never shows
    one the service is already showing. Call `forget_delivered` for an alarm that could not be shown.
    """
    with _locked(queue_path):
        items = _read(queue_path)
        due = [a for a in items
               if isinstance(a.get("fire_at_epoch"), (int, float)) and a["fire_at_epoch"] <= now_epoch]
        if not due:
            return []
        _write(queue_path, [a for a in items if a not in due])
        log = _read(_delivered_path(queue_path))
        log += [{"event_id": a.get("event_id"), "fire_at_epoch": a["fire_at_epoch"], "delivered_epoch": now_epoch}
                for a in due]
        _write(_delivered_path(queue_path), log[-MAX_DELIVERED:])
    return due


def delivered(queue_path: str) -> list[dict]:
    """alarms the service showed that the app has not yet reported to the backend."""
    return _read(_delivered_path(queue_path))


def was_delivered(queue_path: str, event_id: int, fire_at_epoch: float) -> bool:
    return any(_same(item, event_id, fire_at_epoch) for item in delivered(queue_path))


def forget_delivered(queue_path: str, event_id: int, fire_at_epoch: float) -> None:
    with _locked(queue_path):
        path = _delivered_path(queue_path)
        _write(path, [item for item in _read(path) if not _same(item, event_id, fire_at_epoch)])


def notification_id_for(event_id: int | None = None) -> int:
    """Return a consistent positive 15-bit Android notification ID for both app and service."""
    if event_id is not None and not isinstance(event_id, bool):
        try:
            return int(event_id) & 0x7FFF
        except (TypeError, ValueError):
            pass
    return int(time.time()) & 0x7FFF
