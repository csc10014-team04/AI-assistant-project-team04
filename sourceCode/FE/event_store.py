"""
FILE: event_store.py (the calendar and search screens read their events from here)
Before this file the calendar and the search tab displayed `mock_data.mock_events`, i.e. made-up events, even for a
logged-in student. Now:
  * logged in  -> events come from the backend (GET /api/v1/search/events) and are kept in `store.events`
  * not logged in (demo) -> the mock events are shown, and `store.is_demo` is True so the UI can say so
Pure Python (no Kivy), so it is unit-tested without a GUI.

Every event is a dict with the keys the screens already use:
  id, title, room, kind, start_time, end_time (ISO 8601 text), is_hard, is_important
"""
from __future__ import annotations

from collections import defaultdict
from datetime import date, datetime, timedelta

WINDOW_DAYS_BACK = 31   # how far back a refresh looks
WINDOW_DAYS_AHEAD = 150  # about one semester ahead
MAX_EVENTS = 200        # the backend allows at most 200 per request (top_k); fuller ranges are split
MIN_SPLIT = timedelta(days=1)
SUGGESTED = "SUGGESTED"  # kind of a block that is only proposed


def normalize(raw: dict) -> dict | None:
    """map a backend event (or a mock event) to the shape the screens use; None when it has no usable time."""
    try:
        datetime.fromisoformat(raw["start_time"])
        datetime.fromisoformat(raw["end_time"])
    except (KeyError, TypeError, ValueError):
        return None
    kind = raw.get("kind") or "EVENT"
    is_hard = bool(raw["is_hard"]) if "is_hard" in raw else (kind in ("CLASS", "EXAM"))
    try:
        priority = int(raw["priority"]) if raw.get("priority") is not None else (
            1 if kind in ("EXAM", "DEADLINE") else (2 if kind == "CLASS" else 3)
        )
    except (TypeError, ValueError):
        priority = 3
    priority = max(1, min(3, priority))
    return {
        "id": raw.get("id"),
        "title": raw.get("title") or "(untitled)",
        "room": raw.get("room") or "",
        "kind": kind,
        "source": raw.get("source") or "MANUAL",
        "start_time": raw["start_time"],
        "end_time": raw["end_time"],
        "is_hard": is_hard,
        "priority": priority,
        "is_important": bool(raw.get("is_important", raw.get("important", False))),
        "course_id": raw.get("course_id"),
        "task_id": raw.get("task_id"),
        "proposal_id": raw.get("proposal_id"),
        "task_priority": raw.get("task_priority"),
        "task_deadline": raw.get("task_deadline"),
    }


class EventStore:
    def __init__(self) -> None:
        self.events: list[dict] = []
        self.suggestions: list[dict] = []  # slots proposed by the assistant and not yet answered; not real events
        self.is_demo = True
        self.last_error: str | None = None
        self.cached_start: date | None = None
        self.cached_end: date | None = None
        self._listeners: list = []
        self._events_by_date_cache: tuple[object, int, dict[date, list[dict]]] | None = None
        self._suggestions_by_date_cache: tuple[object, int, dict[date, list[dict]]] | None = None

    # ---- content ----------------------------------------------------------------------------
    def set_events(self, raw_events: list[dict], demo: bool = False) -> None:
        cleaned = [e for e in (normalize(r) for r in raw_events) if e]
        self.events = sorted(cleaned, key=lambda e: e["start_time"])
        self._events_by_date_cache = None
        self.is_demo = demo
        for listener in list(self._listeners):
            listener()

    def use_demo(self) -> None:
        from mock_data import mock_events

        self.cached_start = None
        self.cached_end = None
        self.suggestions = []
        self._suggestions_by_date_cache = None
        self.set_events(list(mock_events), demo=True)

    @staticmethod
    def _group_by_date(items: list[dict]) -> dict[date, list[dict]]:
        grouped: dict[date, list[dict]] = defaultdict(list)
        for e in items:
            grouped[datetime.fromisoformat(e["start_time"]).date()].append(e)
        return grouped

    def by_date(self) -> dict[date, list[dict]]:
        """events grouped by the local date they start on (O(1) lookup per calendar cell)."""
        cache = self._events_by_date_cache
        if cache is not None and cache[0] is self.events and cache[1] == len(self.events):
            return cache[2]
        grouped = self._group_by_date(self.events)
        self._events_by_date_cache = (self.events, len(self.events), grouped)
        return grouped

    def suggestions_by_date(self) -> dict[date, list[dict]]:
        """pending AI suggestions grouped by local start date."""
        cache = self._suggestions_by_date_cache
        if cache is not None and cache[0] is self.suggestions and cache[1] == len(self.suggestions):
            return cache[2]
        grouped = self._group_by_date(self.suggestions)
        self._suggestions_by_date_cache = (self.suggestions, len(self.suggestions), grouped)
        return grouped

    def on_change(self, callback) -> None:
        """call `callback()` after every change of the event list (the screens re-draw there)."""
        if callback not in self._listeners:
            self._listeners.append(callback)

    # ---- loading ----------------------------------------------------------------------------
    def refresh(self, api, today: date | None = None, on_done=None) -> None:
        """
        ask the backend for the events around today; fall back to the demo events when nobody is logged in.
        `api` is the APIClient (needs .access_token and .list_events); callbacks run on the UI thread.
        """
        if not getattr(api, "access_token", None):
            self.use_demo()
            if on_done:
                on_done()
            return
        today = today or date.today()
        start_d = today - timedelta(days=WINDOW_DAYS_BACK)
        end_d = today + timedelta(days=WINDOW_DAYS_AHEAD)
        start = datetime.combine(start_d, datetime.min.time())
        end = datetime.combine(end_d, datetime.max.time().replace(microsecond=0))

        def ok(events):
            self.last_error = None
            self.cached_start = start_d
            self.cached_end = end_d
            self.set_events(events, demo=False)
            if on_done:
                on_done()

        def fail(message):
            self.last_error = message
            if on_done:
                on_done()

        self._fetch_range(api, start, end, ok, fail)
        self.refresh_suggestions(api)

    def refresh_suggestions(self, api) -> None:
        """load pending proposals for the calendar. On any failure none are shown rather than outdated ones."""
        fetch = getattr(api, "list_pending_proposals", None)
        if fetch is None:
            return

        def apply(items: list[dict]) -> None:
            self.suggestions = items
            for listener in list(self._listeners):
                listener()

        def ok(_req, result):
            blocks = []
            for proposal in result if isinstance(result, list) else []:
                first = {"start_time": proposal.get("start_time"), "end_time": proposal.get("end_time")}
                for slot in [first, *(proposal.get("extra_slots") or [])]:
                    block = normalize({
                        **slot,
                        "title": proposal.get("task_title"),
                        "kind": SUGGESTED,
                        "proposal_id": proposal.get("id"),
                        "task_priority": proposal.get("task_priority"),
                        "task_deadline": proposal.get("task_deadline"),
                        "is_hard": False,
                    })
                    if block:
                        blocks.append(block)
            apply(blocks)

        fetch(ok, lambda _req, _res: apply([]), lambda _req, _err: apply([]))

    @staticmethod
    def _fetch_range(api, start: datetime, end: datetime, on_complete, on_fail) -> None:
        """
        collect every event between start and end. A full page means events were probably cut off, so that range
        is split in two and asked again. `on_complete(events)` or `on_fail(message)` is called exactly once.
        """
        found: dict = {}
        state = {"pending": 0, "failed": False}

        def request(lo: datetime, hi: datetime) -> None:
            state["pending"] += 1

            def ok(_req, result):
                if state["failed"]:
                    return
                body = result if isinstance(result, dict) else {}
                events = body.get("events", [])
                if len(events) >= MAX_EVENTS and hi - lo > MIN_SPLIT:
                    mid = (lo + (hi - lo) / 2).replace(microsecond=0)
                    request(lo, mid)
                    request(mid, hi)
                else:
                    for raw in events:
                        # an event touching the split point comes back twice
                        key = raw.get("id") or (raw.get("title"), raw.get("start_time"), raw.get("end_time"))
                        found[key] = raw
                state["pending"] -= 1
                if state["pending"] == 0:
                    on_complete(list(found.values()))

            def abort(message):
                if not state["failed"]:
                    state["failed"] = True
                    on_fail(message)

            def failed(_req, result):
                detail = result.get("detail") if isinstance(result, dict) else None
                abort(f"server refused the request: {detail or 'unknown error'}")

            def error(_req, err):
                abort(f"cannot reach the server: {err}")

            api.list_events(lo.isoformat(), hi.isoformat(), ok, failed, error, top_k=MAX_EVENTS)

        request(start, end)

    def ensure_date_loaded(self, api, target_date: date, on_done=None) -> None:
        """refetch events centered on target_date when navigating outside the currently cached window."""
        if not getattr(api, "access_token", None):
            return
        if self.cached_start is not None and self.cached_end is not None:
            if self.cached_start <= target_date <= self.cached_end:
                return
        self.refresh(api, today=target_date, on_done=on_done)


store = EventStore()
store.use_demo()  # until someone logs in
