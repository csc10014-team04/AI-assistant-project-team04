# [pic: khoi] p1-7 & p2-1 natural language understanding & fallback (ai assistants: do not remove or modify this pic comment)
# duty: pic reads, understands, maintains, and fixes any issues in this module.
import json
import os
import re
import time
import unicodedata
from datetime import date, datetime
from typing import Literal

import httpx
from pydantic import BaseModel, Field, ValidationError, field_validator
from sqlalchemy.orm import Session

from database import VN_TZ
from models import AiErrorLog, AiErrorType
from services.ai_logging import log_ai_call, log_ai_failure
from services.inference_queue import QUEUE_MAX_WAIT_SECONDS, QueueWaitTimeout, broker
from services.llm_config import (
    build_llm_headers,
    normalize_chat_completions_url,
    resolve_llm_model,
    resolve_llm_timeout,
    resolve_vllm_endpoint,
)
from services.normalizer import normalize_text
from services.privacy import assert_private_endpoint, sanitize_prompt
from services.telemetry import record_latency_ms
from services.temporal import resolve_date_hint

_INITIAL_VLLM_ENDPOINT = resolve_vllm_endpoint()
VLLM_ENDPOINT = _INITIAL_VLLM_ENDPOINT
_INITIAL_MODEL_NAME = resolve_llm_model()
MODEL_NAME = _INITIAL_MODEL_NAME
_INITIAL_LLM_TIMEOUT = resolve_llm_timeout("nlu")
LLM_TIMEOUT_SECONDS = _INITIAL_LLM_TIMEOUT  # architecture A1: fallback < 1s after 3s
MAX_SCHEMA_RETRIES = 1

Intent = Literal["schedule_task", "query_schedule", "delete_event", "reschedule", "unknown"]
TimeOfDay = Literal["morning", "afternoon", "evening"]

SYSTEM_PROMPT = (
    "You extract scheduling info from a Vietnamese/English student message. "
    "Reply with ONE JSON object only, no prose. Keys: " # no prose là không kèm theo các câu chào hỏi, dẫn nhập/giải thích rườm rà ở đầu và cuối (văn xuôi)
    'intent (schedule_task|query_schedule|delete_event|reschedule|unknown), '
    "title (string|null), duration_minutes (int|null), priority (1-3|null, 1=highest), "
    "preferred_time_of_day (morning|afternoon|evening|null), avoid_time_of_day "
    "(morning|afternoon|evening|null), date_hint (copy the user's date words or null), "
    "deadline_hint (copy the user's deadline/due-date words if stated, else null). "
    "Never invent values the user did not state; use null instead. "
    "Never output calendar dates, only copy the user's own date words. "
    "Distinguish schedule_task vs query_schedule: 'xếp lịch', 'sắp xếp', or scheduling an activity is schedule_task; "
    "'xem lịch', 'có lịch gì', 'khi nào rảnh', or academic handbook/course/lecturer/regulation questions is query_schedule. "
    "Do not include time of day words (sáng, chiều, tối) in date_hint or deadline_hint."
)

FEW_SHOT: list[dict[str, str]] = [
    {"role": "user", "content": "xếp 3 tiếng làm đồ án CTDL, không làm buổi tối"},
    {"role": "assistant", "content": '{"intent":"schedule_task","title":"làm đồ án CTDL","duration_minutes":180,"priority":null,"preferred_time_of_day":null,"avoid_time_of_day":"evening","date_hint":null,"deadline_hint":null}'},
    {"role": "user", "content": "mình cần học bài gấp 90 phút chiều thứ sáu"},
    {"role": "assistant", "content": '{"intent":"schedule_task","title":"học bài","duration_minutes":90,"priority":1,"preferred_time_of_day":"afternoon","avoid_time_of_day":null,"date_hint":"thứ sáu","deadline_hint":null}'},
    {"role": "user", "content": "hạn nộp bài tập CTDL là thứ sáu, xếp cho mình 2 tiếng làm bài trong tuần này"},
    {"role": "assistant", "content": '{"intent":"schedule_task","title":"làm bài tập CTDL","duration_minutes":120,"priority":1,"preferred_time_of_day":null,"avoid_time_of_day":null,"date_hint":"tuần này","deadline_hint":"thứ sáu"}'},
    {"role": "user", "content": "xóa buổi gym ngày mai"},
    {"role": "assistant", "content": '{"intent":"delete_event","title":"gym","duration_minutes":null,"priority":null,"preferred_time_of_day":null,"avoid_time_of_day":null,"date_hint":"ngày mai","deadline_hint":null}'},
    {"role": "user", "content": "tuần này mình có lịch gì"},
    {"role": "assistant", "content": '{"intent":"query_schedule","title":null,"duration_minutes":null,"priority":null,"preferred_time_of_day":null,"avoid_time_of_day":null,"date_hint":"tuần này","deadline_hint":null}'},
    {"role": "user", "content": "xếp lịch học bài"},
    {"role": "assistant", "content": '{"intent":"schedule_task","title":"học bài","duration_minutes":null,"priority":null,"preferred_time_of_day":null,"avoid_time_of_day":null,"date_hint":null,"deadline_hint":null}'},
    {"role": "user", "content": "hôm nay trời đẹp quá"},
    {"role": "assistant", "content": '{"intent":"unknown","title":null,"duration_minutes":null,"priority":null,"preferred_time_of_day":null,"avoid_time_of_day":null,"date_hint":null,"deadline_hint":null}'},
    {"role": "user", "content": "thank you"},
    {"role": "assistant", "content": '{"intent":"unknown","title":null,"duration_minutes":null,"priority":null,"preferred_time_of_day":null,"avoid_time_of_day":null,"date_hint":null,"deadline_hint":null}'},
    {"role": "user", "content": "dịch giúp mình câu này sang tiếng Anh"},
    {"role": "assistant", "content": '{"intent":"unknown","title":null,"duration_minutes":null,"priority":null,"preferred_time_of_day":null,"avoid_time_of_day":null,"date_hint":null,"deadline_hint":null}'},
]


class NluResult(BaseModel):
    intent: Intent = "unknown"
    title: str | None = Field(default=None, max_length=255)
    duration_minutes: int | None = Field(default=None)
    priority: int | None = Field(default=None)
    preferred_time_of_day: TimeOfDay | None = None
    avoid_time_of_day: TimeOfDay | None = None
    date_hint: str | None = Field(default=None, max_length=100)
    # deadline_hint separates hard due-date phrases (e.g., "hạn nộp thứ 6", "trước thứ 6") from general search windows
    # so find_user_free_slots and the 35-point slot scorer clamp window_end <= deadline and never suggest late slots
    deadline_hint: str | None = Field(default=None, max_length=100)
    window_start: date | None = None  # resolved deterministically from date_hint (P2-3)
    window_end: date | None = None
    # literal clock range from the prompt ("từ 11h sáng đến 5h chiều" -> "11:00" / "17:00", VN time); the manual
    # picker places the task there instead of at the start of the whole free gap
    requested_start: str | None = None
    requested_end: str | None = None
    deadline: date | None = None  # hard upper-bound date resolved from deadline_hint for No-Missed-Deadline gate
    date_assumed: bool = False  # True when a default window was applied
    needs_clarification: bool = False
    clarification_question: str | None = None
    profanity_found: bool = False
    fallback_mode: bool = False  # True when the llm failed and rules produced this result
    source: Literal["llm", "rules"] = "llm"
    fallback_reason: str | None = None  # "<CATEGORY>: <reason>" when fallback_mode is True (for diagnosis)

    @field_validator("duration_minutes", mode="before")
    @classmethod
    def _validate_duration(cls, v: int | float | None) -> int | None:
        if v is None:
            return None
        try:
            val = round(float(v))
        except (ValueError, TypeError):
            return None
        return val if 15 <= val <= 720 else None

    @field_validator("priority", mode="before")
    @classmethod
    def _validate_priority(cls, v: int | None) -> int | None:
        if v is None:
            return None
        try:
            val = int(v)
        except (ValueError, TypeError):
            return None
        return val if 1 <= val <= 3 else None


# ---------------------------------------------------------------------------
# deterministic rule-based extractor (also the zero-hallucination fallback)
# ---------------------------------------------------------------------------

_DURATION_RE = re.compile(
    r"\b(\d+(?:[.,]\d+)?)\s*(tiếng|tieng|giờ|gio|h|hours?|hrs?|phút|phut|p|mins?|minutes?|m)\b",
    re.IGNORECASE,
)
_EN_MONTH_PAT = (
    r"(?:january|jan|february|feb|march|mar|april|apr|may|june|jun|"
    r"july|jul|august|aug|september|sept|sep|october|oct|november|nov|december|dec)"
)
_EN_WEEKDAY_PAT = (
    r"(?:(?:this|next)\s+)?(?:monday|mon|tuesday|tues|tue|wednesday|wed|"
    r"thursday|thurs|thur|thu|friday|fri|saturday|sat|sunday|sun)"
)
_DATE_HINT_RE = re.compile(
    rf"\b(\d{{4}}-\d{{1,2}}-\d{{1,2}}|\d{{1,2}}[/-]\d{{1,2}}(?:[/-]\d{{2,4}})?|"
    rf"{_EN_MONTH_PAT}\s+\d{{1,2}}(?:st|nd|rd|th)?(?:,?\s+\d{{4}})?|"
    rf"\d{{1,2}}(?:st|nd|rd|th)?\s+(?:of\s+)?{_EN_MONTH_PAT}(?:,?\s+\d{{4}})?|"
    r"hôm nay|hom nay|ngày mai|ngay mai|ngày kia|"
    r"(?:thứ\s*(?:hai|ba|tư|năm|sáu|bảy|[2-7])|chủ nhật)(?:\s+(?:tuần\s+này|tuan\s+nay|tuần\s+sau|tuan\s+sau))?|"
    r"cuối tuần|cuoi tuan|cuối tháng|tháng sau|"
    r"tuần này|tuan nay|tuần sau|tuan sau|"
    rf"(?:this|next)\s+weekend|weekend|{_EN_WEEKDAY_PAT}|"
    r"\d{1,2}(?:st|nd|rd|th)|today|tomorrow|this week|next week|"
    # vague phrases (P2-3): captured so temporal.resolve_date_hint can ask a clarifying question
    r"sớm|som|lúc nào đó|luc nao do|sắp tới|sap toi|dạo này|dao nay|khi nào rảnh|khi nao ranh|"
    r"một lúc nào|mot luc nao|vài hôm nữa|vai hom nua|soon|sometime|whenever)\b",
    re.IGNORECASE,
)
# matches explicit deadline clauses ("hạn nộp bài tập CTDL là thứ 6", "deadline 25/11", "nộp trước thứ sáu")
_DEADLINE_HINT_RE = re.compile(
    r"\b(?:hạn\s+nộp|hạn\s+chót|deadline|nộp\s+trước|hoàn\s+thành\s+trước|due)"
    r"[^,.;\n]{0,60}?"
    rf"\b(\d{{4}}-\d{{1,2}}-\d{{1,2}}|\d{{1,2}}[/-]\d{{1,2}}(?:[/-]\d{{2,4}})?|hôm nay|hom nay|ngày mai|ngay mai|ngày kia|tuần này|tuan nay|tuần sau|tuan sau|"
    rf"cuối tuần|cuoi tuan|(?:this|next)\s+weekend|weekend|{_EN_WEEKDAY_PAT}|thứ\s*(?:hai|ba|tư|năm|sáu|bảy|[2-7])|chủ nhật|today|tomorrow)\b",
    re.IGNORECASE,
)
_TIME_OF_DAY = {
    "morning": ("sáng", "sang", "morning"),
    "afternoon": ("chiều", "chieu", "afternoon"),
    "evening": ("tối", "toi", "evening", "night"),
}
_NEGATION = ("không", "khong", "ko", "đừng", "dung", "tránh", "tranh", "not", "avoid", "no")
_HIGH_PRIORITY = ("gấp", "gap", "quan trọng", "quan trong", "urgent", "asap", "deadline", "hạn nộp", "hạn chót", "thi", "exam")


# clock times are NOT durations: "từ 7h đến 18h" is a time range, "lúc 9h" is a moment. Reading "7h" in them as
# "7 hours" produced wrong durations and left words such as "từ ... đến" in the title.
_PERIOD = r"(sáng|sang|trưa|trua|chiều|chieu|tối|toi|pm|am)"
_CLOCK_RANGE_RE = re.compile(
    r"(?:từ|tu|from|between)?\s*(\d{1,2})(?:\s*(?:h|giờ|gio|:)\s*(\d{2})?)?\s*" + _PERIOD + r"?\s*"
    r"(?:đến|den|tới|toi|to|until|and|-|–)\s*(\d{1,2})(?:\s*(?:h|giờ|gio|:)\s*(\d{2})?)?\s*" + _PERIOD + r"?",
    re.IGNORECASE,
)
_CLOCK_POINT_RE = re.compile(
    r"(?:lúc|luc|vào\s+lúc|at|around|trước|truoc|sau|by|until|after|before|from)\s*\d{1,2}(?:\s*(?:h|giờ|gio|:)\s*\d{0,2}\s*(?:am|pm|sáng|sang|trưa|trua|chiều|chieu|tối|toi)?|\s*(?:am|pm|sáng|sang|trưa|trua|chiều|chieu|tối|toi))(?:\s*(?:onwards|trở\s+đi|tro\s+di))?",
    re.IGNORECASE,
)
_CLOCK_BOUND_RE = re.compile(
    r"\b(?P<kind>after|from|sau|từ|tu|before|by|until|trước|truoc|vào\s+lúc|lúc|luc|at|around)\s+"
    r"(?P<hour>\d{1,2})(?:\s*(?P<sep>h|giờ|gio|:)\s*(?P<minute>\d{2})?)?\s*(?P<period>" + _PERIOD + r")?"
    r"(?:\s*(?:onwards|trở\s+đi|tro\s+di))?\b",
    re.IGNORECASE,
)
# unambiguous bare clock points without a preposition: 13h..23h ("14h", "19h30"), HH:MM ("06:00"), "<h>h <period>", or "<h>am/pm"
_BARE_CLOCK_RE = re.compile(
    r"\b(?:"
    r"(?P<h24>1[3-9]|2[0-3])\s*(?P<sep24>h|giờ|gio|:)\s*(?P<m24>\d{2})?\s*(?P<p24>" + _PERIOD + r")?"
    r"|(?P<hc>\d{1,2}):(?P<mc>[0-5]\d)\s*(?P<pc>" + _PERIOD + r")?"
    r"|(?P<hp>1[0-2]|0?[1-9])\s*(?:h|giờ|gio)\s*(?P<mp>\d{2})?\s*(?P<pp>" + _PERIOD + r")"
    r"|(?P<hap>1[0-2]|0?[1-9])\s*(?P<pap>am|pm)"
    r")\b",
    re.IGNORECASE,
)
_HOURS_MINUTES_RE = re.compile(r"\b(\d{1,2})\s*(?:h|giờ|gio|tiếng|tieng|hours?|hrs?)\s*(\d{1,2})\s*(?:phút|phut|p|mins?|minutes?|m)?\b", re.IGNORECASE)
_HALF_HOURS_RE = re.compile(r"(\d{1,2})\s*(?:tiếng|tieng|giờ|gio|h)\s*(?:rưỡi|ruoi)\b", re.IGNORECASE)
_DURATION_RANGE_RE = re.compile(
    r"(?:(?:trong|khoảng|khoang|tầm|cỡ|kéo\s+dài|mất|for|about|around)\s+(?:từ\s+|tu\s+)?|\b(?:từ|tu)?\s*)"
    r"(\d{1,2}(?:[.,]\d+)?)\s*(?:h|giờ|gio|tiếng|tieng|hours?|hrs?)?\s*"
    r"(?:đến|den|tới|toi|to|-|–)\s*(\d{1,2}(?:[.,]\d+)?)\s*(tiếng|tieng|hours?|hrs?)\b"
    r"|(?:trong|khoảng|khoang|tầm|cỡ|kéo\s+dài|mất|for|about|around)\s+"
    r"(\d{1,2}(?:[.,]\d+)?)\s*(?:h|giờ|gio)?\s*(?:đến|den|tới|toi|to|-|–)\s*(\d{1,2}(?:[.,]\d+)?)\s*(?:h|giờ|gio)\b",
    re.IGNORECASE,
)

_EN_NUM_WORDS: dict[str, int] = {
    "a": 1, "an": 1, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
    "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12,
    "couple": 2, "few": 3,
}
_VN_NUM_WORDS: dict[str, int] = {
    "một": 1, "mot": 1, "hai": 2, "ba": 3, "bốn": 4, "bon": 4, "năm": 5, "nam": 5,
    "sáu": 6, "sau": 6, "bảy": 7, "bay": 7, "tám": 8, "tam": 8, "chín": 9, "chin": 9, "mười": 10, "muoi": 10,
}
_EN_MIN_WORDS: dict[str, int] = {
    "fifteen": 15, "twenty": 20, "thirty": 30, "forty": 40,
    "forty-five": 45, "forty five": 45, "fifty": 50, "sixty": 60, "ninety": 90,
}
_VN_MIN_WORDS: dict[str, int] = {
    "mười lăm": 15, "muoi lam": 15, "hai mươi": 20, "hai muoi": 20, "ba mươi": 30, "ba muoi": 30,
    "bốn lăm": 45, "bon lam": 45, "bốn mươi lăm": 45, "bon muoi lam": 45,
}
_ALL_HOUR_WORDS = (
    r"an|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|"
    r"a\s+couple(?:\s+of)?|couple(?:\s+of)?|a\s+few|few"
)
_VN_HOUR_WORDS = r"một|mot|hai|ba|bốn|bon|năm|nam|sáu|sau|bảy|bay|tám|tam|chín|chin|mười|muoi"
_HALF_CONN = r"(?:\band\b|&|'n'|n'|\bn\b)"
_AND_A_HALF_BEFORE_UNIT_RE = re.compile(
    rf"\b(\d{{1,2}}|{_ALL_HOUR_WORDS})\s*{_HALF_CONN}\s*a\s+half(?:\s*(?:hours?|hrs?|h))?\b",
    re.IGNORECASE,
)
_UNIT_BEFORE_AND_A_HALF_RE = re.compile(
    rf"\b(\d{{1,2}}|an|a|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)\s*"
    rf"(?:hours?|hrs?|h)\s*{_HALF_CONN}\s*a\s+half\b",
    re.IGNORECASE,
)
_STANDALONE_HALF_HOUR_RE = re.compile(
    r"\b(?:(?:a\s+)?half\s+(?:an?\s+)?(?:hours?|hrs?|h)|(?:nửa|nua)\s+(?:tiếng|tieng|giờ|gio))\b",
    re.IGNORECASE,
)
_QUARTER_HOUR_RE = re.compile(
    r"\b(?:(?:a\s+)?quarter\s+(?:of\s+an?\s+)?(?:hours?|hrs?))\b",
    re.IGNORECASE,
)
_VN_WORD_HALF_RE = re.compile(
    rf"\b(?:({_VN_HOUR_WORDS})\s+)?(?:tiếng|tieng|giờ|gio)\s*(?:rưỡi|ruoi)\b",
    re.IGNORECASE,
)
_WORD_HOUR_DURATION_RE = re.compile(
    rf"\b(?:(a(?=\s+hrs?\b)|{_ALL_HOUR_WORDS})\s+(?:hours?|hrs?)|({_VN_HOUR_WORDS})\s+(?:tiếng|tieng|giờ|gio))\b",
    re.IGNORECASE,
)
_WORD_MIN_DURATION_RE = re.compile(
    r"\b(forty[- ]five|fifteen|twenty|thirty|forty|fifty|sixty|ninety|"
    r"mười\s+lăm|muoi\s+lam|hai\s+mươi|hai\s+muoi|ba\s+mươi|ba\s+muoi|"
    r"bốn\s+lăm|bon\s+lam|bốn\s+mươi\s+lăm|bon\s+muoi\s+lam)\s*"
    r"(?:mins?|minutes?|phút|phut)\b",
    re.IGNORECASE,
)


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
    """parse casual/word-based durations such as 'one and a half hr', '1 n a half pls', 'half an hour', 'a couple hours'."""
    for pat in (_UNIT_BEFORE_AND_A_HALF_RE, _AND_A_HALF_BEFORE_UNIT_RE):
        m = pat.search(text)
        if m:
            val = _word_to_int(m.group(1))
            if val is not None and 15 <= val * 60 + 30 <= 720:
                return val * 60 + 30
    vm = _VN_WORD_HALF_RE.search(text)
    if vm:
        base = _word_to_int(vm.group(1)) if vm.group(1) else 1
        if base is not None and 15 <= base * 60 + 30 <= 720:
            return base * 60 + 30
    if _STANDALONE_HALF_HOUR_RE.search(text):
        return 30
    if _QUARTER_HOUR_RE.search(text):
        return 15
    wh = _WORD_HOUR_DURATION_RE.search(text)
    if wh:
        val = _word_to_int(wh.group(1) or wh.group(2))
        if val is not None and 15 <= val * 60 <= 720:
            return val * 60
    wm = _WORD_MIN_DURATION_RE.search(text)
    if wm:
        key = re.sub(r"\s+", " ", wm.group(1).strip().lower()).replace("-", " ")
        mins = _EN_MIN_WORDS.get(key) or _EN_MIN_WORDS.get(wm.group(1).strip().lower()) or _VN_MIN_WORDS.get(key)
        if mins is not None and 15 <= mins <= 720:
            return mins
    return None


def _strip_clock_times(text: str) -> str:
    """remove clock time ranges and bounds so their numbers are not read as durations."""
    masked = _DURATION_RANGE_RE.sub(" ", text)
    masked = _CLOCK_RANGE_RE.sub(" ", masked)
    masked = _CLOCK_BOUND_RE.sub(lambda m: " " if (m.group("sep") or m.group("period")) else m.group(0), masked)
    masked = _CLOCK_POINT_RE.sub(" ", masked)
    return _BARE_CLOCK_RE.sub(" ", masked)


def _has_explicit_duration(text: str) -> bool:
    """true when the prompt contains an explicit length phrase or duration range."""
    if _DURATION_RANGE_RE.search(text):
        return True
    stripped = _strip_clock_times(text)
    return bool(
        _HALF_HOURS_RE.search(stripped)
        or _extract_casual_duration(stripped) is not None
        or _HOURS_MINUTES_RE.search(stripped)
        or _DURATION_RE.search(stripped)
    )


def _hour24(hour: int, period: str | None) -> int:
    period = (period or "").lower()
    if period == "am":
        return 0 if hour == 12 else hour
    if period == "pm":
        return 12 if hour == 12 else hour + 12
    if period in {"chiều", "chieu", "tối", "toi"} and hour < 12:
        return hour + 12
    if period in {"trưa", "trua"} and hour < 11:
        return hour + 12
    return hour


def parse_clock_window(text: str) -> tuple[int, int] | None:
    """
    "từ 11h sáng đến 5h chiều" -> (660, 1020): start/end as minutes after midnight (VN local time).
    A bare end hour that would not be after the start ("từ 11h sáng đến 5h") is read as the afternoon.
    None when there is no range, an hour is out of range, or the length is not 15..720 minutes.
    """
    cleaned_for_clock = _DURATION_RANGE_RE.sub(" ", text)
    m = _CLOCK_RANGE_RE.search(cleaned_for_clock)
    if not m or int(m.group(1)) > 23 or int(m.group(4)) > 23:
        return None
    start_h, end_h = _hour24(int(m.group(1)), m.group(3)), _hour24(int(m.group(4)), m.group(6))
    if (
        not m.group(3)
        and not m.group(6)
        and 1 <= start_h <= 5
        and end_h <= 11
        and not re.search(r"\b(sáng|sang|morning)\b", text, re.IGNORECASE)
    ):
        start_h, end_h = start_h + 12, end_h + 12  # "từ 3h đến 5h" without morning cue shifts to afternoon
    start, end = start_h * 60 + int(m.group(2) or 0), end_h * 60 + int(m.group(5) or 0)
    if end <= start and not m.group(6) and start_h < 12 and end_h < 12:
        end += 12 * 60
    return (start, end) if 15 <= end - start <= 720 else None


def parse_clock_constraint(text: str) -> tuple[int, int] | None:
    """
    parse two-sided clock windows ("từ 11h đến 17h") OR one-sided clock bounds
    such as "after 3pm" / "sau 3h" -> (900, 1380), "before 5pm" -> (360, 1020), "at 4pm" -> (960, 1380).
    """
    win = parse_clock_window(text)
    if win is not None:
        return win
    cleaned_for_clock = _DURATION_RANGE_RE.sub(" ", text)
    for m in _CLOCK_BOUND_RE.finditer(cleaned_for_clock):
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
    for bm in _BARE_CLOCK_RE.finditer(cleaned_for_clock):
        raw_h = int(bm.group("h24") or bm.group("hc") or bm.group("hp") or bm.group("hap"))
        raw_m = int(bm.group("m24") or bm.group("mc") or bm.group("mp") or 0)
        if raw_h > 23 or raw_m > 59:
            continue
        period = bm.group("p24") or bm.group("pc") or bm.group("pp") or bm.group("pap")
        mins = _hour24(raw_h, period) * 60 + raw_m
        if 0 <= mins <= 22 * 60 + 45:
            return (mins, 23 * 60)
    return None


def extract_time_range_minutes(text: str) -> int | None:
    """length in minutes of "từ 7h đến 18h" (660); None when there is no range or it is not 15..720 minutes."""
    window = parse_clock_window(text)
    return window[1] - window[0] if window else None


def has_duration_phrase(text: str) -> bool:
    """true when the text states a length ("2 tiếng", "1h30", "45 phút") or a time range ("từ 7h đến 11h")."""
    return bool(_has_explicit_duration(text) or extract_time_range_minutes(text))


def extract_duration_minutes(text: str) -> int | None:
    """
    input: text (str) sanitized prompt.
    output: int minutes (15..720) from the first "<number> <unit>" phrase, else None.
    typical flow: "1,5 tiếng" -> 90; "45 phút" -> 45; "3h" -> 180; "1h30" -> 90; "từ 7h đến 18h" -> 660.
    """
    dr = _DURATION_RANGE_RE.search(text)
    if dr:  # "5 đến 6 tiếng" / "khoảng 5 đến 6 giờ" -> upper bound hours
        raw_upper = dr.group(2) or dr.group(5)
        minutes = round(float(raw_upper.replace(",", ".")) * 60)
        if 15 <= minutes <= 720:
            return minutes
    stripped = _strip_clock_times(text)
    hh = _HALF_HOURS_RE.search(stripped)
    if hh:  # "2 tiếng rưỡi" -> hours plus 30 minutes
        total = int(hh.group(1)) * 60 + 30
        if 15 <= total <= 720:
            return total
    casual = _extract_casual_duration(stripped)
    if casual is not None:
        return casual
    hm = _HOURS_MINUTES_RE.search(stripped)
    if hm:  # "1h30" / "2 tiếng 15 phút" -> hours plus minutes
        total = int(hm.group(1)) * 60 + int(hm.group(2))
        if 15 <= total <= 720:
            return total
    match = _DURATION_RE.search(stripped)
    if not match:
        return extract_time_range_minutes(text)  # no explicit length: a range such as "từ 7h đến 11h" gives one
    value = float(match.group(1).replace(",", "."))
    unit = match.group(2).lower()
    minutes = round(value * (1 if unit in {"phút", "phut", "p", "min", "mins", "minute", "minutes", "m"} else 60))
    return minutes if 15 <= minutes <= 720 else None


def _time_of_day_flags(text: str) -> tuple[TimeOfDay | None, TimeOfDay | None]:
    """returns (preferred, avoided) by checking a negation word in the current clause before the period word."""
    lowered = text.lower()
    preferred: TimeOfDay | None = None
    avoided: TimeOfDay | None = None
    for period, words in _TIME_OF_DAY.items():
        for word in words:
            for m in re.finditer(rf"\b{word}\b", lowered):
                clause = re.split(r"[,.;!?]|\b(?:nhưng|nhung|but|còn|con)\b", lowered[: m.start()])[-1]
                before = clause.split()[-6:]
                if any(neg in before for neg in _NEGATION):
                    avoided = period  # type: ignore[assignment]
                else:
                    preferred = period  # type: ignore[assignment]
    return preferred, avoided


def _extract_title(text: str) -> str | None:
    """strip request boilerplate, duration and date words; what remains is the activity name."""
    cleaned = _strip_clock_times(text)
    cleaned = _HALF_HOURS_RE.sub(" ", cleaned)
    for pat in (
        _UNIT_BEFORE_AND_A_HALF_RE,
        _AND_A_HALF_BEFORE_UNIT_RE,
        _STANDALONE_HALF_HOUR_RE,
        _QUARTER_HOUR_RE,
        _VN_WORD_HALF_RE,
        _WORD_HOUR_DURATION_RE,
        _WORD_MIN_DURATION_RE,
    ):
        cleaned = pat.sub(" ", cleaned)
    cleaned = _HOURS_MINUTES_RE.sub(" ", cleaned)
    cleaned = _DURATION_RE.sub(" ", cleaned)
    cleaned = re.sub(r"\b(?:xếp|xep|sắp xếp|sap xep)\s+lịch\b", " ", cleaned, flags=re.IGNORECASE)  # the request words, not the activity
    cleaned = re.sub(
        r"\b(?:i\s+(?:also\s+)?(?:want|need|would\s+like)\s+to|i'd\s+like\s+to|"
        r"i\s+(?:also\s+)?have(?:\s+(?:a|an))?|i've\s+(?:also\s+)?got(?:\s+(?:a|an))?|"
        r"there\s+is(?:\s+(?:a|an))?|can\s+you(?:\s+please)?|"
        r"could\s+you(?:\s+please)?|help\s+me(?:\s+to)?|let's)\b",
        " ",
        cleaned,
        flags=re.IGNORECASE,
    )
    cleaned = re.sub(
        r"\b(?:schedule|plan|book|add)\s+(?:it|this|that|them)\b",
        " ",
        cleaned,
        flags=re.IGNORECASE,
    )
    cleaned = re.sub(
        r"\b(?:in\s+the\s+(?:morning|afternoon|evening)|at\s+night|"
        r"this\s+(?:morning|afternoon|evening)|tonight|morning|afternoon|evening|night)\b",
        " ",
        cleaned,
        flags=re.IGNORECASE,
    )
    cleaned = _DATE_HINT_RE.sub(" ", cleaned)
    cleaned = re.sub(
        r"\b(xếp|xep|sắp xếp|sap xep|hãy|giúp|giup|cho|mình|minh|tôi|toi|vào|vao|không|khong|buổi|buoi|lịch|lich|"
        r"hạn\s+nộp|hạn\s+chót|deadline|nộp\s+trước|là|trong|"
        r"khoảng|khoang|tầm|cỡ|chừng|chắc|ước\s+chừng|đồng\s+hồ|rưỡi|ruoi|thôi|nữa|ạ|nhỉ|"
        r"about|around|approximately|approx|roughly|maybe|for|me|also|"
        r"sáng|sang|chiều|chieu|tối|toi|nhé|nhe|nha|please|pls|plz|thx|thanks|schedule|plan|book|session|activity)\b",
        " ",
        cleaned,
        flags=re.IGNORECASE,
    )
    cleaned = re.sub(r"[^\w\s]", " ", cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    # strip leading/trailing English connecting prepositions or dangling pronouns left after stripping times/dates
    while True:
        updated = re.sub(r"^(?:on|at|in|by|from|to|between|for|a|an|the|also)\b\s*", "", cleaned, flags=re.IGNORECASE)
        updated = re.sub(r"\s*\b(?:on|at|in|by|from|to|between|for|it|this|that)$", "", updated, flags=re.IGNORECASE).strip()
        if updated == cleaned:
            break
        cleaned = updated
    return cleaned[:255] or None


_ENGLISH_QUERY_SCHEDULE_RE = re.compile(
    r"\b(?:what(?:'s|\s+is|\s+are)?|when|show|view|check|see|list|on\s+my|my|the)\s+(?:\w+\s+){0,2}schedule\b",
    re.IGNORECASE,
)
_EXPLICIT_EN_SCHED_VERB_RE = re.compile(
    r"(?:^|\b(?:please|can\s+you|could\s+you|help\s+me|want\s+to|need\s+to|let's|to)\s+)(?:schedule|plan|book)\b",
    re.IGNORECASE,
)
_GREETING_OR_CHITCHAT_RE = re.compile(
    r"(?:hello|hi|hey|yo|good\s+(?:morning|afternoon|evening|night)|thanks|thank\s+you|thx|"
    r"ok|okay|bye|goodbye|alright|sure|cool|nice|xin\s+chào|chào|cảm\s+ơn|cam\s+on|tạm\s+biệt)[!.]*",
    re.IGNORECASE,
)
_QUESTION_PREFIX_RE = re.compile(
    r"^(?:what|when|where|who|why|how|which|is\s+there|are\s+there|do\s+i\s+have|"
    r"can\s+you\s+(?:tell|explain|show)|có\s+phải|tại\s+sao|vì\s+sao|như\s+thế\s+nào)\b",
    re.IGNORECASE,
)
_COMMON_ACTIVITY_VERB_RE = re.compile(
    r"\b(?:go\s+(?:to|for|out\s+for)|visit|attend|join|meet(?:\s+with)?|watch|read|write|"
    r"study|review|revise|practice|prepare|finish|complete|submit|code|debug|build|design|"
    r"research|draft|edit|clean|cook|eat|buy|shop|run|jog|swim|play|exercise|"
    r"work\s+on|work\s+out|workout|take|call|present|rehearse|paint|draw|fix|"
    r"organize|pack|walk|train|"
    r"đi|di\s+(?:học|hoc|tập|tap|chơi|choi|làm|lam|xem|mua|khám|kham|chạy|chay|bơi|boi|gym)|"
    r"học|hoc\s+(?:bài|bai|môn|mon|nhóm|nhom|toán|toan|lý|ly|hóa|hoa|anh|lập\s+trình|lap\s+trinh|ctdl|giải\s+tích|giai\s+tich)|"
    r"ôn|on\s+(?:bài|bai|tập|tap|thi|môn|mon|kiến\s+thức|kien\s+thuc)|"
    r"làm|lam\s+(?:bài|bai|bt|đồ\s+án|do\s+an|báo\s+cáo|bao\s+cao|dự\s+án|du\s+an|việc|viec)|"
    r"tập|tap\s+(?:gym|thể\s+dục|the\s+duc|thể\s+thao|the\s+thao|yoga|chạy|chay|bơi|boi|võ|vo|nhảy|nhay|hát|hat)|"
    r"chơi|choi\s+(?:thể\s+thao|the\s+thao|bóng|bong|cầu\s+lông|cau\s+long|cờ|co|game|nhạc|nhac)|"
    r"xem|đọc|doc\s+(?:sách|sach|tài\s+liệu|tai\s+lieu|bài|bai)|viết|viet|"
    r"chuẩn\s+bị|chuan\s+bi|soạn|soan|hoàn\s+thành|hoan\s+thanh|nộp|nop|"
    r"gặp|gap\s+(?:bạn|ban|nhóm|nhom|thầy|thay|cô|co)|"
    r"họp|hop\s+(?:nhóm|nhom|lớp|lop|team|online)|"
    r"mua|nấu|nau|dọn|don\s+(?:dẹp|dep|nhà|nha|phòng|phong)|chạy|chay|bơi|boi|"
    r"tham\s+gia|tham\s+dự|tham\s+du|nghe|vẽ|ve\s+(?:tranh|sơ\s+đồ|so\s+do)|sửa|sua|"
    r"thực\s+hành|thuc\s+hanh|luyện|luyen|nghiên\s+cứu|nghien\s+cuu|thuyết\s+trình|thuyet\s+trinh)\b",
    re.IGNORECASE,
)


def _has_scheduling_verb(lowered: str) -> bool:
    """distinguish English/Vietnamese scheduling commands from passive schedule queries like 'what is my schedule'."""
    if re.search(r"\b(xếp|xep|sắp xếp|sap xep|đặt lịch|lên lịch)\b", lowered):
        return True
    if re.search(r"\b(?:tìm|tim)\b[^.?!]{0,50}\b(?:buổi|buoi|slot)\b[^.?!]{0,40}\b(?:để|de|tập|tap)\b", lowered):
        return True
    if _EXPLICIT_EN_SCHED_VERB_RE.search(lowered):
        return True
    if re.search(r"\b(schedule|plan|book)\b", lowered) and not _ENGLISH_QUERY_SCHEDULE_RE.search(lowered):
        if not re.match(r"^\s*(what|when|where|which|show|view|check|list|do\s+i\s+have)\b", lowered):
            return True
    return False


def rule_based_understand(text: str) -> NluResult:
    """
    input: text (str) sanitized prompt.
    core logic: regex extraction of duration, time-of-day, date hint, deadline hint, priority and intent.
    output: NluResult(source="rules"); every field is None when not literally present in the text.
    """
    lowered = text.lower()
    duration = extract_duration_minutes(text)
    preferred, avoided = _time_of_day_flags(text)
    deadline_match = _DEADLINE_HINT_RE.search(text)
    deadline_hint = deadline_match.group(1) if deadline_match else None
    text_without_deadline = (
        text[: deadline_match.start(1)] + " " + text[deadline_match.end(1) :]
        if deadline_match
        else text
    )
    date_match = _DATE_HINT_RE.search(text_without_deadline)

    stripped_clock = _strip_clock_times(text)
    has_explicit_duration = _has_explicit_duration(text)
    has_clock_window = extract_time_range_minutes(text) is not None
    extracted_title = _extract_title(text_without_deadline)
    has_sched_verb = _has_scheduling_verb(lowered)

    if re.search(r"\b(xóa|xoá|xoa|hủy|huỷ|huy|delete|cancel)\b", lowered):
        intent: Intent = "delete_event"
    elif re.search(r"\b(dời|doi|đổi|chuyển|chuyen|move|reschedule)\b", lowered):
        intent = "reschedule"
    elif has_sched_verb or ((has_explicit_duration or has_clock_window) and extracted_title is not None):
        intent = "schedule_task"
    elif has_explicit_duration and extracted_title is None:
        intent = "schedule_task"  # bare duration ("2 tiếng", "5 tiếng") asks for activity without triggering busy fallback
    elif re.search(
        r"\b(lịch(?!\s+sự\b(?!\s+kiện))|lich(?!\s+su\b(?!\s+kien))|có gì(?!\s+đâu\b)|co gi(?!\s+dau\b)|khi nào|khi nao|mấy giờ|quy chế|quy định|tín chỉ|học vụ|"
        r"tốt nghiệp|giảng viên|học phần|môn học|graduation|credits|lecturer|prerequisite|regulations|"
        r"schedule|what(?:'s|\s+is|\s+are|\s+do|\s+time))\b",
        lowered,
    ):
        intent = "query_schedule"
    elif (
        extracted_title is not None
        and not _GREETING_OR_CHITCHAT_RE.fullmatch(lowered.strip())
        and not _QUESTION_PREFIX_RE.match(lowered.strip())
        and _COMMON_ACTIVITY_VERB_RE.search(lowered)
    ):
        intent = "schedule_task"
    else:
        intent = "unknown"

    priority = 1 if any(re.search(rf"\b{w}\b", lowered) for w in _HIGH_PRIORITY) else None
    keep_date_hint = intent != "unknown" or has_clock_window or bool(date_match)
    return NluResult(
        intent=intent,
        title=extracted_title if intent == "schedule_task" else None,
        duration_minutes=duration,
        priority=priority,
        preferred_time_of_day=preferred,
        avoid_time_of_day=avoided,
        date_hint=date_match.group(0) if date_match and keep_date_hint else None,
        deadline_hint=deadline_hint if intent != "unknown" else None,
        fallback_mode=False,
        source="rules",
    )


# ---------------------------------------------------------------------------
# llm call + schema validation + retry
# ---------------------------------------------------------------------------

def _extract_json_object(raw: str) -> dict:
    """pull the first {...} block out of a model reply and parse it (raises ValueError / JSONDecodeError)."""
    start, end = raw.find("{"), raw.rfind("}")
    if start == -1 or end <= start:
        raise ValueError("no json object in model output")
    parsed = json.loads(raw[start : end + 1])
    if not isinstance(parsed, dict):
        raise ValueError("json root is not an object")
    return parsed


def log_ai_error(
    db: Session | None,
    user_id: int | None,
    prompt: str,
    raw_output: str | None,
    error_type: AiErrorType,
    retry_count: int,
) -> None:
    """persist one AiErrorLog row (flush only; the request owner commits). No-op when db is None."""
    if db is None:
        return
    db.add(
        AiErrorLog(
            user_id=user_id,
            prompt_text=prompt,
            raw_output=(raw_output or "")[:4000] or None,
            error_type=error_type,
            retry_count=retry_count,
            triggered_fallback=True,
        )
    )
    db.flush()


_TOD_GUARD_WORDS_FOLDED = ("sang", "trua", "chieu", "toi", "morning", "afternoon", "evening", "night")
_DEADLINE_CUE_RE = re.compile(
    r"\b(?:han\s+nop|han\s+chot|deadline|nop\s+truoc|hoan\s+thanh\s+truoc|due|before|by|truoc)\b",
    re.IGNORECASE,
)
_TIME_OF_DAY_GUARD_WORDS: dict[str, tuple[str, ...]] = {
    "morning": ("sang", "morning", "am"),
    "afternoon": ("chieu", "afternoon", "trua", "pm"),
    "evening": ("toi", "evening", "night", "dem", "tonight", "pm"),
}
_NEGATION_FOLDED = ("khong", "ko", "dung", "tranh", "not", "avoid", "no")
_PRIORITY_CUE_WORDS_FOLDED = (
    "gap", "quan trong", "urgent", "asap", "deadline", "han nop", "han chot",
    "thi", "exam", "uu tien", "priority", "important", "khan", "high",
    "binh thuong", "normal", "medium", "thap", "low", "thong tha", "optional", "nhe",
)


def _fold_for_guard(text: str) -> str:
    """fold Vietnamese diacritics and collapse whitespace for literal-text checks."""
    folded = text.lower().replace("đ", "d")
    decomposed = unicodedata.normalize("NFKD", folded)
    stripped = "".join(ch for ch in decomposed if not unicodedata.combining(ch))
    return re.sub(r"\s+", " ", stripped).strip()


def _count_literal_phrase_in_prompt(phrase: str, prompt: str) -> int:
    """count whole-word occurrences of a folded phrase inside the folded prompt."""
    p_fold = _fold_for_guard(phrase)
    text_fold = _fold_for_guard(prompt)
    if not p_fold or not text_fold:
        return 0
    return len(re.findall(rf"(?<!\w){re.escape(p_fold)}(?!\w)", text_fold))


def _literal_phrase_in_prompt(phrase: str, prompt: str) -> bool:
    """true only when phrase appears in prompt on word boundaries after accent folding."""
    return _count_literal_phrase_in_prompt(phrase, prompt) > 0


def _contains_tod_word(phrase: str) -> bool:
    """true when phrase contains any Vietnamese or English time-of-day token."""
    tokens = set(re.findall(r"\w+", _fold_for_guard(phrase)))
    return any(tod in tokens for tod in _TOD_GUARD_WORDS_FOLDED)


def _prompt_supports_tod(bucket: str, prompt: str) -> bool:
    """true when prompt explicitly contains a matching time-of-day cue or 12h meridiem."""
    cues = _TIME_OF_DAY_GUARD_WORDS.get(bucket, ())
    if any(_literal_phrase_in_prompt(tok, prompt) for tok in cues):
        return True
    p_fold = _fold_for_guard(prompt)
    if bucket == "morning":
        return re.search(r"\d\s*am\b", p_fold) is not None
    if bucket in {"afternoon", "evening"}:
        return re.search(r"\d\s*pm\b", p_fold) is not None
    return False


def _title_grounded_in_prompt(title: str, prompt: str) -> bool:
    """true when at least one significant word of an LLM-extracted title appears in prompt."""
    title_tokens = re.findall(r"\w+", _fold_for_guard(title))
    if not title_tokens:
        return False
    sig_tokens = [tok for tok in title_tokens if len(tok) >= 2] or title_tokens
    prompt_tokens = set(re.findall(r"\w+", _fold_for_guard(prompt)))
    return any(tok in prompt_tokens for tok in sig_tokens)


def _finalize(
    result: NluResult,
    rules: NluResult,
    prompt: str,
    now: datetime,
    norm_profanity: bool,
    *,
    parent_title: str | None = None,
    parent_duration: int | None = None,
) -> NluResult:
    """shared post-processing: literal-text guards, deterministic date window, clarification, profanity flag."""
    if rules.duration_minutes is not None:
        result.duration_minutes = rules.duration_minutes  # literal text wins over the model
    elif not has_duration_phrase(prompt):
        result.duration_minutes = None  # model invented a duration
    if result.duration_minutes is None and parent_duration is not None:
        result.duration_minutes = parent_duration
    if result.title and parent_title is None and result.source == "llm" and not _title_grounded_in_prompt(result.title, prompt):
        result.title = rules.title  # reject ungrounded activity title invented by the model
    if not result.title and parent_title is not None:
        result.title = parent_title
    # literal text guard: arranging/scheduling words must never be treated as schedule query
    if result.intent == "query_schedule" and rules.intent == "schedule_task":
        result.intent = "schedule_task"
        if not result.title:
            result.title = rules.title
    elif (
        result.intent == "unknown"
        and rules.intent == "query_schedule"
        and parent_title is None
        and (
            result.source == "rules"
            or re.search(
                r"\b(quy chế|quy định|tín chỉ|học vụ|tốt nghiệp|giảng viên|học phần|"
                r"graduation|credits|lecturer|prerequisite|regulations|xem\s+lịch|"
                r"lịch\s+(?:học|thi|trình|tuần|ngày|hôm\s+nay|ngày\s+mai)|"
                r"what(?:'s|\s+is|\s+are)?\s+(?:on\s+)?(?:my\s+|the\s+)?schedule)\b",
                prompt,
                re.IGNORECASE,
            )
        )
    ):
        result.intent = "query_schedule"
    # temporal hallucination guard: only a date phrase appearing on word boundaries (after folding) is kept
    hint = rules.date_hint
    if hint is None and result.date_hint and _literal_phrase_in_prompt(result.date_hint, prompt):
        if not _contains_tod_word(result.date_hint):
            hint = result.date_hint
    result.date_hint = hint

    # deadline hallucination guard: require literal phrase, deadline cue word, and no single-date duplication
    dl_hint = rules.deadline_hint
    if dl_hint is None and result.deadline_hint and _literal_phrase_in_prompt(result.deadline_hint, prompt):
        if not _contains_tod_word(result.deadline_hint) and _DEADLINE_CUE_RE.search(_fold_for_guard(prompt)):
            same_as_date = hint is not None and _fold_for_guard(result.deadline_hint) == _fold_for_guard(hint)
            if not same_as_date or _count_literal_phrase_in_prompt(result.deadline_hint, prompt) >= 2:
                dl_hint = result.deadline_hint
    result.deadline_hint = dl_hint

    if result.intent in {"schedule_task", "query_schedule", "reschedule"}:
        window = resolve_date_hint(hint, now)
        result.window_start, result.window_end = window.start, window.end
        result.date_assumed = window.assumed
        if window.clarification_question:
            result.needs_clarification, result.clarification_question = True, window.clarification_question
        if dl_hint is not None:
            dl_window = resolve_date_hint(dl_hint, now)
            result.deadline = dl_window.end
            # clamp search window upper bound to hard deadline so sort-and-sweep never suggests late slots
            if result.window_end is not None and result.deadline is not None and result.window_end > result.deadline:
                result.window_end = result.deadline
            if result.window_start is not None and result.deadline is not None and result.window_start > result.deadline:
                result.window_start = now.astimezone(VN_TZ).date()
    if result.intent == "schedule_task" and result.duration_minutes is None:
        result.needs_clarification = True
        result.clarification_question = (
            result.clarification_question
            or "How long would you like to spend on this activity?"
        )
    if result.intent == "schedule_task" and not result.title:
        result.needs_clarification = True
        result.clarification_question = (
            result.clarification_question
            or "What activity would you like to schedule?"
        )
    # priority literal guard: strip hallucinated priority when no priority cue exists in prompt
    if result.priority is not None:
        if result.priority not in (1, 2, 3):
            result.priority = rules.priority
        elif rules.priority is None and not any(_literal_phrase_in_prompt(w, prompt) for w in _PRIORITY_CUE_WORDS_FOLDED):
            result.priority = None
    if result.priority is None:
        result.priority = rules.priority
    # time-of-day literal guards: require supporting cue (and negation cue for avoid_time_of_day)
    if result.preferred_time_of_day is not None and result.preferred_time_of_day != rules.preferred_time_of_day:
        if not _prompt_supports_tod(result.preferred_time_of_day, prompt):
            result.preferred_time_of_day = None
    if result.avoid_time_of_day is not None and result.avoid_time_of_day != rules.avoid_time_of_day:
        has_negation = any(_literal_phrase_in_prompt(neg, prompt) for neg in _NEGATION_FOLDED)
        if not (_prompt_supports_tod(result.avoid_time_of_day, prompt) and has_negation):
            result.avoid_time_of_day = None
    if (
        result.preferred_time_of_day is None
        and rules.preferred_time_of_day is not None
        and result.avoid_time_of_day != rules.preferred_time_of_day
    ):
        result.preferred_time_of_day = rules.preferred_time_of_day
    if (
        result.avoid_time_of_day is None
        and rules.avoid_time_of_day is not None
        and result.preferred_time_of_day != rules.avoid_time_of_day
    ):
        result.avoid_time_of_day = rules.avoid_time_of_day
    window_clock = parse_clock_constraint(prompt)
    if window_clock:
        result.requested_start = f"{window_clock[0] // 60:02d}:{window_clock[0] % 60:02d}"
        result.requested_end = f"{window_clock[1] // 60:02d}:{window_clock[1] % 60:02d}"
    else:
        result.requested_start = result.requested_end = None
    result.profanity_found = norm_profanity
    return result


def understand_prompt(
    prompt: str,
    reference_now: datetime,
    *,
    db: Session | None = None,
    user_id: int | None = None,
    client: httpx.Client | None = None,
    parent_title: str | None = None,
    parent_duration: int | None = None,
) -> NluResult:
    """
    input: prompt (str) raw user message, reference_now (aware datetime), optional db/user_id for error logs.
    core logic: sanitize + normalize (P2-6) -> few-shot llm call through the FIFO broker
                (P2-10) -> strict json/pydantic validation with one retry (P2-1) -> deterministic date window
                and clarification (P2-3). Any failure (TIMEOUT, INFRA_CRASH, JSON_PARSE/SCHEMA_VALIDATION,
                SEMANTIC_FAILURE) is logged to ai_error_logs + the jsonl taxonomy file (P2-12) and the
                rule-based result is returned with fallback_mode=True.
    output: NluResult. Never raises for AI failures, so the mobile UI can always open the manual picker.
    """
    if reference_now.tzinfo is None:
        raise ValueError("reference_now must be timezone-aware")
    started = time.monotonic()
    normalized = normalize_text(sanitize_prompt(prompt, max_chars=1500))
    safe_prompt = normalized.text
    if not safe_prompt:
        return NluResult(intent="unknown", fallback_mode=True, source="rules", profanity_found=normalized.profanity_found)

    base = rule_based_understand(safe_prompt)
    rules = _finalize(
        base.model_copy(),
        base,
        safe_prompt,
        reference_now,
        normalized.profanity_found,
        parent_title=parent_title,
        parent_duration=parent_duration,
    )
    # nlu extracts intent/entities/deadline_hint only; schedule queries & free slots run on live mysql events
    context: list[str] = []
    # resolve runtime config while honoring test monkeypatches on module globals
    endpoint = (
        normalize_chat_completions_url(VLLM_ENDPOINT)
        if VLLM_ENDPOINT != _INITIAL_VLLM_ENDPOINT
        else resolve_vllm_endpoint()
    )
    model_name = MODEL_NAME if MODEL_NAME != _INITIAL_MODEL_NAME else resolve_llm_model()
    timeout_sec = LLM_TIMEOUT_SECONDS if LLM_TIMEOUT_SECONDS != _INITIAL_LLM_TIMEOUT else resolve_llm_timeout("nlu")

    now_vn = reference_now.astimezone(VN_TZ)
    system = f"{SYSTEM_PROMPT} Now: {now_vn:%Y-%m-%d %A %H:%M} (+07:00)."
    messages = [{"role": "system", "content": system}, *FEW_SHOT, {"role": "user", "content": safe_prompt}]
    payload = {
        "model": model_name,
        "messages": messages,
        "max_tokens": 200,
        "temperature": 0.0,
        "response_format": {"type": "json_object"},
    }

    req_timeout = httpx.Timeout(timeout_sec, connect=min(3.0, timeout_sec))
    deadline = started + timeout_sec + QUEUE_MAX_WAIT_SECONDS
    llm_headers = build_llm_headers()
    http = client or httpx.Client(timeout=req_timeout)
    raw_output: str | None = None
    last_http_status: int | None = None
    last_usage: dict | None = None
    retries = 0
    category = "SEMANTIC_FAILURE"
    reason = "unresolvable intent"
    try:
        assert_private_endpoint(endpoint)
        while True:
            remaining_budget = deadline - time.monotonic()
            if remaining_budget <= 0.1:
                raise httpx.TimeoutException("NLU total timeout budget exhausted")
            queue_wait_cap = min(QUEUE_MAX_WAIT_SECONDS, remaining_budget)

            def _do_post():
                call_remaining = max(0.1, deadline - time.monotonic())
                attempt_timeout = httpx.Timeout(
                    min(timeout_sec, call_remaining),
                    connect=min(3.0, call_remaining),
                )
                if llm_headers:
                    return http.post(endpoint, json=payload, headers=llm_headers, timeout=attempt_timeout)
                return http.post(endpoint, json=payload, timeout=attempt_timeout)

            try:
                response = broker.run(
                    _do_post,
                    user_id=user_id,
                    max_wait=queue_wait_cap,
                )
                last_http_status = getattr(response, "status_code", None)
                response.raise_for_status()
                resp_json = response.json()
                last_usage = resp_json.get("usage") if isinstance(resp_json, dict) else None
                raw_output = resp_json["choices"][0]["message"]["content"]
                result = NluResult.model_validate(_extract_json_object(raw_output))
            except (ValueError, ValidationError, KeyError, IndexError) as exc:
                category = "SCHEMA_VALIDATION" if isinstance(exc, ValidationError) else "JSON_PARSE"
                reason = f"{type(exc).__name__}: {str(exc)[:200]}"
                if retries < MAX_SCHEMA_RETRIES and (deadline - time.monotonic()) > 0.25:
                    retries += 1  # reject malformed output and retry once if budget permits
                    continue
                break
            if (
                parent_title is None
                and not re.search(
                    r"\b(schedule|plan|add|book|xếp|xep|sắp xếp|sap xep|đặt lịch|lên lịch|"
                    r"what|when|lich|lịch|co gi|có gì|khi nao|khi nào)\b",
                    safe_prompt,
                    re.IGNORECASE,
                )
                and rules.requested_start
                and rules.requested_end
                and re.fullmatch(
                    r"\s*(?:từ|tu|from)?\s*\d{1,2}(?:\s*(?:h|giờ|gio|:)\s*\d{0,2})?\s*"
                    r"(?:sáng|sang|trưa|trua|chiều|chieu|tối|toi|am|pm)?\s*"
                    r"(?:đến|den|tới|toi|to|until|[-–—])\s*"
                    r"\d{1,2}(?:\s*(?:h|giờ|gio|:)\s*\d{0,2})?\s*"
                    r"(?:sáng|sang|trưa|trua|chiều|chieu|tối|toi|am|pm)?\s*",
                    safe_prompt,
                    re.IGNORECASE,
                )
            ):
                rules.intent = "unknown"
                rules.title = None
                rules.needs_clarification = True
                rules.clarification_question = (
                    "What would you like to do between "
                    f"{rules.requested_start} and {rules.requested_end}?"
                )
                rules.source, rules.fallback_mode = "llm", False
                latency_ms = (time.monotonic() - started) * 1000
                record_latency_ms(latency_ms)
                log_ai_call(
                    "scheduling_nlu",
                    "OK",
                    endpoint,
                    model_name,
                    safe_prompt,
                    http_status=last_http_status,
                    latency_ms=latency_ms,
                    raw_output=raw_output,
                    usage=last_usage,
                    user_id=user_id,
                    source="llm",
                )
                return rules
            # Never treat a healthy LLM "unknown" reply (e.g. bare duration or chitchat) as AI busy/down
            if result.intent == "unknown":
                bare_duration = _has_explicit_duration(safe_prompt) and not _extract_title(safe_prompt)
                has_explicit_sched = _has_scheduling_verb(safe_prompt.lower()) and (
                    rules.title is not None or rules.duration_minutes is not None
                )
                if bare_duration or has_explicit_sched:
                    result.intent = "schedule_task"
                    if not result.title:
                        result.title = rules.title
            result.source, result.fallback_mode = "llm", False
            latency_ms = (time.monotonic() - started) * 1000
            record_latency_ms(latency_ms)
            log_ai_call(
                "scheduling_nlu",
                "OK",
                endpoint,
                model_name,
                safe_prompt,
                http_status=last_http_status,
                latency_ms=latency_ms,
                raw_output=raw_output,
                usage=last_usage,
                user_id=user_id,
                source="llm",
            )
            return _finalize(
                result,
                rules,
                safe_prompt,
                reference_now,
                normalized.profanity_found,
                parent_title=parent_title,
                parent_duration=parent_duration,
            )
    except (httpx.TimeoutException, QueueWaitTimeout) as exc:
        category, reason = "TIMEOUT", f"{type(exc).__name__}: {exc}"
    except (httpx.TransportError, httpx.HTTPStatusError, ValueError) as exc:
        if isinstance(exc, httpx.HTTPStatusError) and exc.response is not None:
            last_http_status = exc.response.status_code
        category, reason = "INFRA_CRASH", f"{type(exc).__name__}: {str(exc)[:200]}"
    finally:
        if client is None:
            http.close()

    latency_ms = (time.monotonic() - started) * 1000
    record = log_ai_failure(category, safe_prompt, reason, retrieved_context=context, raw_output=raw_output,
                            user_id=user_id, retry_count=retries)
    log_ai_error(db, user_id, safe_prompt, raw_output, AiErrorType(record["db_error_type"]), retries)
    log_ai_call(
        "scheduling_nlu",
        "FALLBACK",
        endpoint,
        model_name,
        safe_prompt,
        http_status=last_http_status,
        latency_ms=latency_ms,
        raw_output=raw_output,
        usage=last_usage,
        user_id=user_id,
        source="rules",
        fallback_reason=f"{category}: {reason}",
    )
    record_latency_ms(latency_ms)
    rules.fallback_mode = True
    rules.fallback_reason = f"{category}: {reason}"[:300]
    return rules
