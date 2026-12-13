"""
FILE: fallback.py (duty P1-9: graceful fallback to a manual form when the AI is too slow)
Pure Python (no Kivy) so it can be unit-tested anywhere.
- AI_TIMEOUT_SECONDS: strict client-side limit for the AI request. The server itself gives up on the model after
  ~3 s and answers with fallback_mode=true, so this limit is only the safety net for a hung connection.
- is_timeout(): tells a timeout apart from "server unreachable".
- parse_request(): a tiny offline parser (duration + activity name) so the manual picker can open with sensible
  values even though the server could not be asked.
"""
import os
import re

AI_TIMEOUT_SECONDS = float(os.getenv("ASSISTANT_AI_TIMEOUT", "9"))

_DURATION = re.compile(r"\b(\d+(?:[.,]\d+)?)\s*(tiếng|tieng|giờ|gio|h|hours?|hrs?|phút|phut|p|mins?|minutes?|m)\b", re.IGNORECASE)
_FILLER = re.compile(
    r"\b(?:i\s+(?:also\s+)?(?:want|need|would\s+like)\s+to|i'd\s+like\s+to|"
    r"i\s+(?:also\s+)?have(?:\s+(?:a|an))?|i've\s+(?:also\s+)?got(?:\s+(?:a|an))?|"
    r"there\s+is(?:\s+(?:a|an))?|can\s+you(?:\s+please)?|"
    r"could\s+you(?:\s+please)?|help\s+me(?:\s+to)?|let's|"
    r"(?:schedule|plan|book|add)\s+(?:it|this|that|them)|"
    r"xếp|xep|sắp xếp|sap xep|giúp|giup|cho|mình|minh|tôi|toi|vào|vao|nhé|nhe|nha|hãy|lịch|lich|"
    r"please|pls|plz|thx|thanks|schedule|plan|book|session|activity|for\s+me|also)\b",
    re.IGNORECASE,
)
_DATE_PHRASE = re.compile(
    r"\b(?:\d{4}-\d{1,2}-\d{1,2}|\d{1,2}[/-]\d{1,2}(?:[/-]\d{2,4})?|"
    r"(?:january|jan|february|feb|march|mar|april|apr|may|june|jun|july|jul|august|aug|"
    r"september|sept|sep|october|oct|november|nov|december|dec)\s+\d{1,2}(?:st|nd|rd|th)?|"
    r"(?:(?:this|next)\s+)?(?:monday|mon|tuesday|tues|tue|wednesday|wed|"
    r"thursday|thurs|thur|thu|friday|fri|saturday|sat|sunday|sun)|"
    r"today|tomorrow|yesterday|(?:this|next)\s+week(?:end)?|weekend|"
    r"hôm\s+nay|hom\s+nay|ngày\s+mai|ngay\s+mai|ngày\s+kia|"
    r"(?:thứ\s*(?:hai|ba|tư|năm|sáu|bảy|[2-7])|chủ\s+nhật|chu\s+nhat)|"
    r"tuần\s+này|tuan\s+nay|tuần\s+sau|tuan\s+sau|cuối\s+tuần|cuoi\s+tuan)\b",
    re.IGNORECASE,
)
_TOD_PHRASE = re.compile(
    r"\b(?:in\s+the\s+(?:morning|afternoon|evening)|at\s+night|"
    r"this\s+(?:morning|afternoon|evening)|tonight|morning|afternoon|evening|night|"
    r"buổi\s+(?:sáng|chiều|tối)|sáng|sang|chiều|chieu|tối|toi)\b",
    re.IGNORECASE,
)
_MINUTE_UNITS = {"phút", "phut", "p", "min", "mins", "minute", "minutes", "m"}

_EN_NUM_WORDS = {
    "a": 1, "an": 1, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
    "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12,
    "couple": 2, "few": 3,
}
_VN_NUM_WORDS = {
    "một": 1, "mot": 1, "hai": 2, "ba": 3, "bốn": 4, "bon": 4, "năm": 5, "nam": 5,
    "sáu": 6, "sau": 6, "bảy": 7, "bay": 7, "tám": 8, "tam": 8, "chín": 9, "chin": 9, "mười": 10, "muoi": 10,
}
_EN_MIN_WORDS = {"fifteen": 15, "twenty": 20, "thirty": 30, "forty": 40, "forty-five": 45, "forty five": 45, "fifty": 50, "sixty": 60, "ninety": 90}
_VN_MIN_WORDS = {"mười lăm": 15, "muoi lam": 15, "hai mươi": 20, "hai muoi": 20, "ba mươi": 30, "ba muoi": 30, "bốn lăm": 45, "bon lam": 45, "bốn mươi lăm": 45, "bon muoi lam": 45}
_ALL_HOUR_WORDS = r"an|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|a\s+couple(?:\s+of)?|couple(?:\s+of)?|a\s+few|few"
_VN_HOUR_WORDS = r"một|mot|hai|ba|bốn|bon|năm|nam|sáu|sau|bảy|bay|tám|tam|chín|chin|mười|muoi"
_HALF_CONN = r"(?:\band\b|&|'n'|n'|\bn\b)"
_AND_A_HALF_BEFORE_UNIT = re.compile(rf"\b(\d{{1,2}}|{_ALL_HOUR_WORDS})\s*{_HALF_CONN}\s*a\s+half(?:\s*(?:hours?|hrs?|h))?\b", re.IGNORECASE)
_UNIT_BEFORE_AND_A_HALF = re.compile(rf"\b(\d{{1,2}}|an|a|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)\s*(?:hours?|hrs?|h)\s*{_HALF_CONN}\s*a\s+half\b", re.IGNORECASE)
_STANDALONE_HALF_HOUR = re.compile(r"\b(?:(?:a\s+)?half\s+(?:an?\s+)?(?:hours?|hrs?|h)|(?:nửa|nua)\s+(?:tiếng|tieng|giờ|gio))\b", re.IGNORECASE)
_QUARTER_HOUR = re.compile(r"\b(?:(?:a\s+)?quarter\s+(?:of\s+an?\s+)?(?:hours?|hrs?))\b", re.IGNORECASE)
_VN_WORD_HALF = re.compile(rf"\b(?:({_VN_HOUR_WORDS}|\d{{1,2}})\s+)?(?:tiếng|tieng|giờ|gio)\s*(?:rưỡi|ruoi)\b", re.IGNORECASE)
_WORD_HOUR_DURATION = re.compile(rf"\b(?:(a(?=\s+hrs?\b)|{_ALL_HOUR_WORDS})\s+(?:hours?|hrs?)|({_VN_HOUR_WORDS})\s+(?:tiếng|tieng|giờ|gio))\b", re.IGNORECASE)
_WORD_MIN_DURATION = re.compile(
    r"\b(forty[- ]five|fifteen|twenty|thirty|forty|fifty|sixty|ninety|"
    r"mười\s+lăm|muoi\s+lam|hai\s+mươi|hai\s+muoi|ba\s+mươi|ba\s+muoi|"
    r"bốn\s+lăm|bon\s+lam|bốn\s+mươi\s+lăm|bon\s+muoi\s+lam)\s*"
    r"(?:mins?|minutes?|phút|phut)\b",
    re.IGNORECASE,
)


_PERIOD = r"(sáng|sang|trưa|trua|chiều|chieu|tối|toi|pm|am)"
_CLOCK_RANGE = re.compile(
    r"(?:từ|tu|from|between)?\s*(\d{1,2})(?:\s*(?:h|giờ|gio|:)\s*(\d{2})?)?\s*" + _PERIOD + r"?\s*"
    r"(?:đến|den|tới|toi|to|until|and|-|–)\s*(\d{1,2})(?:\s*(?:h|giờ|gio|:)?\s*(\d{2})?)?\s*" + _PERIOD + r"?",
    re.IGNORECASE,
)
_CLOCK_POINT = re.compile(
    r"(?:lúc|luc|vào\s+lúc|at|around|trước|truoc|sau|by|until|after|before|from)\s*\d{1,2}(?:\s*(?:h|giờ|gio|:)\s*\d{0,2}\s*(?:am|pm|sáng|sang|trưa|trua|chiều|chieu|tối|toi)?|\s*(?:am|pm|sáng|sang|trưa|trua|chiều|chieu|tối|toi))(?:\s*(?:onwards|trở\s+đi|tro\s+di))?",
    re.IGNORECASE,
)
_CLOCK_BOUND = re.compile(
    r"\b(?P<kind>after|from|sau|từ|tu|before|by|until|trước|truoc|vào\s+lúc|lúc|luc|at|around)\s+"
    r"(?P<hour>\d{1,2})(?:\s*(?P<sep>h|giờ|gio|:)\s*(?P<minute>\d{2})?)?\s*(?P<period>" + _PERIOD + r")?"
    r"(?:\s*(?:onwards|trở\s+đi|tro\s+di))?\b",
    re.IGNORECASE,
)
_HOURS_MINUTES = re.compile(r"\b(\d{1,2})\s*(?:h|giờ|gio|tiếng|tieng|hours?|hrs?)\s*(\d{1,2})\s*(?:phút|phut|p|mins?|minutes?|m)?\b", re.IGNORECASE)


def _has_clock_marker(match) -> bool:
    """require at least one clock separator or time-of-day period so number ranges like '5 to 6 hours' are excluded."""
    if match.group(3) or match.group(6):
        return True
    return bool(re.search(r"(?:h|giờ|gio|:)", match.group(0), re.IGNORECASE))


def _strip_clock(text: str) -> str:
    """times of day ("từ 7h đến 18h", "lúc 9h") are not durations"""
    masked = _CLOCK_RANGE.sub(lambda m: " " if _has_clock_marker(m) else m.group(0), text)
    return _CLOCK_POINT.sub(" ", masked)


def _hour24(hour: int, period: str | None) -> int:
    period = (period or "").lower()
    if period == "am" and hour == 12:
        return 0
    if period in {"chiều", "chieu", "tối", "toi", "pm"} and hour < 12:
        return hour + 12
    if period in {"trưa", "trua"} and hour < 11:
        return hour + 12
    return hour


def parse_clock_window(text: str) -> tuple[int, int] | None:
    """"từ 11h sáng đến 5h chiều" -> (660, 1020) minutes after midnight; None if absent or not 15..720 minutes."""
    for m in _CLOCK_RANGE.finditer(text):
        if not _has_clock_marker(m):
            continue
        if int(m.group(1)) >= 24 or int(m.group(4)) > 24:
            continue
        start_h, end_h = _hour24(int(m.group(1)), m.group(3)), _hour24(int(m.group(4)), m.group(6))
        if not m.group(3) and not m.group(6) and 1 <= start_h <= 5 and end_h <= 11:
            start_h, end_h = start_h + 12, end_h + 12  # "từ 3h đến 5h" without a period: nobody studies at 3 a.m.
        start, end = start_h * 60 + int(m.group(2) or 0), end_h * 60 + int(m.group(5) or 0)
        if end <= start and not m.group(6) and start_h < 12 and end_h < 12:
            end += 12 * 60
        if 15 <= end - start <= 720:
            return (start, end)
    return None


def parse_clock_constraint(text: str) -> tuple[int, int] | None:
    """parse two-sided clock windows or one-sided bounds such as 'after 3pm' or 'before 5pm'."""
    win = parse_clock_window(text)
    if win is not None:
        return win
    for m in _CLOCK_BOUND.finditer(text):
        if not m.group("sep") and not m.group("period"):
            continue
        raw_h = int(m.group("hour"))
        raw_m = int(m.group("minute") or 0)
        if raw_h > 23 or raw_m > 59:
            continue
        h = _hour24(raw_h, m.group("period"))
        if not m.group("period") and 1 <= h <= 6 and not re.search(r"\b(sáng|sang|morning)\b", text, re.IGNORECASE):
            h += 12
        mins = h * 60 + raw_m
        kind = re.sub(r"\s+", " ", m.group("kind").lower())
        if kind in {"before", "by", "until", "trước", "truoc"}:
            if 6 * 60 + 15 <= mins <= 23 * 60 + 45:
                return (6 * 60, mins)
        else:
            if 0 <= mins <= 22 * 60 + 45:
                return (mins, 23 * 60)
    return None


def _ceil_15m(dt):
    """round a datetime up to the next 15-minute wall-clock grid mark."""
    from datetime import timedelta

    clean = dt.replace(second=0, microsecond=0)
    if clean < dt:
        clean += timedelta(minutes=1)
    rem = clean.minute % 15
    if rem:
        clean += timedelta(minutes=15 - rem)
    return clean


def _range_minutes(text: str) -> int | None:
    window = parse_clock_window(text)
    return window[1] - window[0] if window else None


def clip_slot_to_window(
    slot_start: str,
    slot_end: str,
    window: tuple[str, str] | None,
    duration_minutes: int | None = None,
) -> tuple[str, str]:
    """
    place the task inside the chosen free gap at the user's requested clock window ("11:00".."17:00"),
    and cap its end time to `start + duration_minutes` so the booked slot matches the stated duration.
    """
    from datetime import datetime, timedelta

    try:
        gs, ge = datetime.fromisoformat(slot_start), datetime.fromisoformat(slot_end)
    except (ValueError, TypeError):
        return slot_start, slot_end

    if window:
        try:
            sh, sm = map(int, window[0].split(":"))
            eh, em = map(int, window[1].split(":"))
            ws = gs.replace(hour=sh, minute=sm, second=0, microsecond=0)
            we = gs.replace(hour=eh, minute=em, second=0, microsecond=0)
            if gs <= ws < we <= ge:
                gs, ge = ws, we
        except (ValueError, TypeError):
            pass

    gs = _ceil_15m(gs)
    if duration_minutes is not None and duration_minutes > 0:
        target_end = gs + timedelta(minutes=int(duration_minutes))
        if target_end <= ge:
            return gs.isoformat(), target_end.isoformat()

    if gs < ge:
        return gs.isoformat(), ge.isoformat()
    return slot_start, slot_end


def slice_slots_to_duration(
    slots: list[dict],
    duration_minutes: int,
    requested_window: tuple[str, str] | None = None,
    max_slots: int = 12,
) -> list[dict]:
    """expand wide free gaps into duration-sized blocks matching the scheduled duration."""
    from datetime import datetime, timedelta

    dur = max(15, int(duration_minutes or 60))
    dur_td = timedelta(minutes=dur)

    def _with_meta(item: dict, src: dict) -> dict:
        if isinstance(src, dict):
            if src.get("score") is not None:
                item["score"] = src["score"]
            if src.get("reason_tags"):
                item["reason_tags"] = list(src["reason_tags"])
        return item

    if requested_window and len(requested_window) == 2 and requested_window[0] and requested_window[1]:
        try:
            sh, sm = map(int, requested_window[0].split(":"))
            eh, em = map(int, requested_window[1].split(":"))
            windowed: list[dict] = []
            for s in slots:
                try:
                    gs = datetime.fromisoformat(s["start_time"])
                    ge = datetime.fromisoformat(s["end_time"])
                except (KeyError, TypeError, ValueError):
                    continue
                ws = gs.replace(hour=sh, minute=sm, second=0, microsecond=0)
                we = gs.replace(hour=eh, minute=em, second=0, microsecond=0)
                if we <= ws:
                    we += timedelta(days=1)
                cur, bound = _ceil_15m(max(gs, ws)), min(ge, we)
                while cur + dur_td <= bound and len(windowed) < max_slots:
                    windowed.append(_with_meta({
                        "start_time": cur.isoformat(),
                        "end_time": (cur + dur_td).isoformat(),
                        "duration_minutes": dur,
                    }, s))
                    cur += dur_td
            if windowed:
                return windowed
        except (ValueError, TypeError):
            pass

    out: list[dict] = []
    for s in slots:
        try:
            cur = _ceil_15m(datetime.fromisoformat(s["start_time"]))
            ge = datetime.fromisoformat(s["end_time"])
        except (KeyError, TypeError, ValueError):
            continue
        while cur + dur_td <= ge and len(out) < max_slots:
            out.append(_with_meta({
                "start_time": cur.isoformat(),
                "end_time": (cur + dur_td).isoformat(),
                "duration_minutes": dur,
            }, s))
            cur += dur_td
    return out


def is_timeout(error) -> bool:
    """True for socket/urllib timeouts; False for refused connections and DNS failures."""
    if isinstance(error, TimeoutError):
        return True
    return "timed out" in str(error).lower() or "timeout" in type(error).__name__.lower()


def _word_to_int(raw: str) -> int | None:
    token = re.sub(r"\s+", " ", raw.strip().lower())
    if token.isdigit():
        return int(token)
    if token in _EN_NUM_WORDS:
        return _EN_NUM_WORDS[token]
    if token in _VN_NUM_WORDS:
        return _VN_NUM_WORDS[token]
    if "couple" in token:
        return 2
    if "few" in token:
        return 3
    return None


def _extract_casual_duration(text: str) -> int | None:
    for pat in (_UNIT_BEFORE_AND_A_HALF, _AND_A_HALF_BEFORE_UNIT):
        m = pat.search(text)
        if m:
            val = _word_to_int(m.group(1))
            if val is not None and 15 <= val * 60 + 30 <= 720:
                return val * 60 + 30
    vm = _VN_WORD_HALF.search(text)
    if vm:
        base = _word_to_int(vm.group(1)) if vm.group(1) else 1
        if base is not None and 15 <= base * 60 + 30 <= 720:
            return base * 60 + 30
    if _STANDALONE_HALF_HOUR.search(text):
        return 30
    if _QUARTER_HOUR.search(text):
        return 15
    wh = _WORD_HOUR_DURATION.search(text)
    if wh:
        val = _word_to_int(wh.group(1) or wh.group(2))
        if val is not None and 15 <= val * 60 <= 720:
            return val * 60
    wm = _WORD_MIN_DURATION.search(text)
    if wm:
        key = re.sub(r"\s+", " ", wm.group(1).strip().lower()).replace("-", " ")
        mins = _EN_MIN_WORDS.get(key) or _EN_MIN_WORDS.get(wm.group(1).strip().lower()) or _VN_MIN_WORDS.get(key)
        if mins is not None and 15 <= mins <= 720:
            return mins
    return None


def parse_request(text: str, default_minutes: int = 60) -> dict:
    """returns {"title", "duration_minutes", "fallback_mode": True} for the manual picker."""
    stripped = _strip_clock(text)
    duration = default_minutes
    hm = _HOURS_MINUTES.search(stripped)
    match = _DURATION.search(stripped)
    casual = _extract_casual_duration(stripped)
    if hm and 15 <= int(hm.group(1)) * 60 + int(hm.group(2)) <= 720:
        duration = int(hm.group(1)) * 60 + int(hm.group(2))
    elif casual is not None:
        duration = casual
    elif match:
        value = float(match.group(1).replace(",", "."))
        minutes = round(value * (1 if match.group(2).lower() in _MINUTE_UNITS else 60))
        if 15 <= minutes <= 720:
            duration = minutes
    elif _range_minutes(text):
        duration = _range_minutes(text)
    cleaned = _HOURS_MINUTES.sub(" ", stripped)
    for pat in (
        _UNIT_BEFORE_AND_A_HALF,
        _AND_A_HALF_BEFORE_UNIT,
        _STANDALONE_HALF_HOUR,
        _QUARTER_HOUR,
        _VN_WORD_HALF,
        _WORD_HOUR_DURATION,
        _WORD_MIN_DURATION,
        _DURATION,
    ):
        cleaned = pat.sub(" ", cleaned)
    cleaned = re.sub(r"\b(?:xếp|xep|sắp xếp|sap xep)\s+lịch\b", " ", cleaned, flags=re.IGNORECASE)
    cleaned = _DATE_PHRASE.sub(" ", cleaned)
    cleaned = _TOD_PHRASE.sub(" ", cleaned)
    cleaned = _FILLER.sub(" ", cleaned)
    cleaned = re.sub(r"[^\w\s]", " ", cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    while True:
        updated = re.sub(r"^(?:on|at|in|by|from|to|between|for|a|an|the|also)\b\s*", "", cleaned, flags=re.IGNORECASE)
        updated = re.sub(r"\s*\b(?:on|at|in|by|from|to|between|for|it|this|that)$", "", updated, flags=re.IGNORECASE).strip()
        if updated == cleaned:
            break
        cleaned = updated
    title = cleaned[:100] or "Activity"
    result = {"title": title, "duration_minutes": duration, "fallback_mode": True}
    window = parse_clock_constraint(text)
    if window:
        result["requested_start"] = f"{window[0] // 60:02d}:{window[0] % 60:02d}"
        result["requested_end"] = f"{window[1] // 60:02d}:{window[1] % 60:02d}"
    return result


def compute_offline_free_slots(
    events: list[dict],
    window_start_iso: str,
    window_end_iso: str,
    duration_minutes: int,
    sleep_start: str = "23:30",
    sleep_end: str = "06:30",
    min_break_minutes: int = 15,
    max_results: int = 24,
) -> list[dict]:
    """Compute 15-minute aligned free gaps purely from cached events when offline (B13)."""
    from datetime import datetime, time, timedelta, timezone

    vn_tz = timezone(timedelta(hours=7))

    def _parse(iso_str: str) -> datetime:
        dt = datetime.fromisoformat(str(iso_str).replace("Z", "+00:00"))
        return dt.astimezone(vn_tz) if dt.tzinfo is not None else dt.replace(tzinfo=vn_tz)

    def _round_up_15m(dt: datetime) -> datetime:
        dt = dt.replace(second=0, microsecond=0)
        rem = dt.minute % 15
        return dt + timedelta(minutes=(15 - rem) if rem else 0)

    try:
        w_start = _round_up_15m(_parse(window_start_iso))
        w_end = _parse(window_end_iso).replace(second=0, microsecond=0)
    except ValueError:
        return []
    if w_end <= w_start:
        return []

    dur = max(15, int(duration_minutes or 60))
    brk = timedelta(minutes=max(0, int(min_break_minutes or 0)))

    busy: list[tuple[datetime, datetime]] = []
    for ev in events or ():
        try:
            st = _parse(ev["start_time"])
            et = _parse(ev["end_time"])
        except (KeyError, TypeError, ValueError):
            continue
        if et <= st:  # zero-duration DEADLINE does not block availability
            continue
        b_start = st - brk
        b_end = et + brk
        if b_end > w_start and b_start < w_end:
            busy.append((max(w_start, b_start), min(w_end, b_end)))

    # Add daily sleep blocks across [w_start.date() - 1, w_end.date() + 1]
    try:
        sh, sm = map(int, str(sleep_start).split(":"))
        eh, em = map(int, str(sleep_end).split(":"))
        s_t, e_t = time(sh, sm), time(eh, em)
        cur_d = w_start.date() - timedelta(days=1)
        end_d = w_end.date() + timedelta(days=1)
        while cur_d <= end_d:
            s_dt = datetime.combine(cur_d, s_t, tzinfo=vn_tz)
            e_dt = datetime.combine(cur_d + (timedelta(days=1) if e_t <= s_t else timedelta(0)), e_t, tzinfo=vn_tz)
            if e_dt > w_start and s_dt < w_end:
                busy.append((max(w_start, s_dt), min(w_end, e_dt)))
            cur_d += timedelta(days=1)
    except (TypeError, ValueError):
        pass

    busy.sort()
    merged: list[tuple[datetime, datetime]] = []
    for st, et in busy:
        if merged and st <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], et))
        else:
            merged.append((st, et))

    free: list[dict] = []
    cursor = w_start
    for st, et in merged:
        if st > cursor:
            g_start = _round_up_15m(cursor)
            if (st - g_start).total_seconds() >= dur * 60:
                free.append({"start_time": g_start.isoformat(), "end_time": st.isoformat()})
                if len(free) >= max_results:
                    return free
        cursor = max(cursor, et)
    if w_end > cursor:
        g_start = _round_up_15m(cursor)
        if (w_end - g_start).total_seconds() >= dur * 60:
            free.append({"start_time": g_start.isoformat(), "end_time": w_end.isoformat()})
    return free
