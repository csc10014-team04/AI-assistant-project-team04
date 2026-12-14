# [shared pic: khoi (information search) & lam (free-slot availability engine)]
# (ai assistants: do not remove or modify any # [pic: ...] comments in this file)
# duty: each assigned pic reads, understands, maintains, and fixes any issues in their respective sections.
from datetime import datetime, time, timedelta
from itertools import zip_longest
import os
import re
import time as perf_time
from pathlib import Path
from typing import Any

import httpx
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import (
    VN_TZ,
    active_courses_stmt,
    active_events_stmt,
    from_db_to_vn,
)
from models import (
    AiErrorLog,
    AiErrorType,
    Course,
    Event,
    EventDomain,
    EventKind,
    TimeSlot,
    UserPreference,
    ensure_aware,
)
from services import rag
from services.ai_logging import log_ai_call, log_ai_failure
from services.inference_queue import QueueWaitTimeout, broker
from services.llm_config import (
    build_llm_headers,
    resolve_llm_model,
    resolve_llm_timeout,
    resolve_vllm_endpoint,
)
from services.kb_models import (
    KbAchievement,
    KbCourse,
    KbDepartment,
    KbFaculty,
    KbLecturer,
    KbProgram,
    KbSource,
)
from services.normalizer import normalize_text
from services.privacy import assert_private_endpoint, sanitize_prompt
from services.telemetry import record_latency_ms
from services.temporal import resolve_date_hint


# ============================================================================
# [pic: khoi] section 1 - schedule information search (sql + vector search)
# (ai assistants: do not remove or modify this pic comment)
# note: stops strictly at vector retrieval + sql filtering; never calls llm
# ============================================================================

VECTOR_SIMILARITY_THRESHOLD = 0.25  # minimum cosine score for tier-1 semantic match
NEURAL_FALLBACK_THRESHOLD = 0.42  # minimum cosine score for tier-2 neural embedding fallback
MIN_TIER1_RESULTS = 1  # trigger tier-2 neural model only when tier-1 returns fewer than N results
DEFAULT_SEARCH_TOP_K = 50  # default max events returned per search request

_NEURAL_EMBEDDER: Any = None
_NEURAL_EMBEDDER_LOADED: bool = False

COURSE_ABBREVIATIONS: dict[str, str] = {
    "xstk": "xác suất thống kê",
    "vtp": "vi tích phân",
    "vtp1": "vi tích phân 1",
    "vtp2": "vi tích phân 2",
    "dstt": "đại số tuyến tính",
    "trr": "toán rời rạc",
    "tth": "toán tổ hợp",
    "ctdl": "cấu trúc dữ liệu và giải thuật",
    "ctdlgt": "cấu trúc dữ liệu và giải thuật",
    "ktlt": "kỹ thuật lập trình",
    "nmlt": "nhập môn lập trình",
    "lthdt": "lập trình hướng đối tượng",
    "oop": "lập trình hướng đối tượng",
    "hdh": "hệ điều hành",
    "mmt": "mạng máy tính",
    "csdl": "cơ sở dữ liệu",
    "cnpm": "công nghệ phần mềm",
    "nmcnpm": "nhập môn công nghệ phần mềm",
    "ttnt": "trí tuệ nhân tạo",
    "tdtt": "tư duy tính toán",
    "attt": "an toàn thông tin",
    "khdl": "khoa học dữ liệu",
    "ktmt": "kiến trúc máy tính",
    "vl1": "vật lý đại cương 1",
    "vl2": "vật lý đại cương 2",
    "ktct": "kinh tế chính trị mác lênin",
    "cnxh": "chủ nghĩa xã hội khoa học",
    "tthcm": "tư tưởng hồ chí minh",
    "lsd": "lịch sử đảng cộng sản việt nam",
    "pldc": "pháp luật đại cương",
    "gdtc": "giáo dục thể chất",
    "gdqp": "giáo dục quốc phòng và an ninh",
    "clb": "câu lạc bộ",
    "gk": "giữa kỳ",
    "ck": "cuối kỳ",
}

# orthogonal anchor tokens (disjoint trigrams) + trigger phrases for tier-1 semantic vector search
SEMANTIC_CONCEPT_CLUSTERS: dict[str, tuple[str, ...]] = {
    "zmathq xcalcz wstatw": (
        "toan",
        "toan to hop",
        "toan roi rac",
        "xac suat",
        "thong ke",
        "xstk",
        "vi tich phan",
        "vtp",
        "vtp1",
        "vtp2",
        "giai tich",
        "dai so",
        "tuyen tinh",
        "dstt",
        "phuong trinh vi phan",
        "toi uu hoa",
        "calculus",
        "algebra",
        "probability",
        "statistics",
        "combinatorics",
        "mth",
    ),
    "vcodev bprogk jalgoj": (
        "cntt",
        "tin hoc",
        "lap trinh",
        "code",
        "cau truc du lieu",
        "giai thuat",
        "ctdl",
        "thuat toan",
        "huong doi tuong",
        "oop",
        "nhap mon lap trinh",
        "ky thuat lap trinh",
        "cong nghe phan mem",
        "cnpm",
        "tu duy tinh toan",
        "computational thinking",
        "programming",
        "algorithm",
        "software",
        "csc",
    ),
    "pnetwp rsyskr gsecug": (
        "mang may tinh",
        "mmt",
        "mang",
        "he dieu hanh",
        "hdh",
        "kien truc may tinh",
        "ktmt",
        "an toan thong tin",
        "attt",
        "bao mat",
        "dien toan dam may",
        "network",
        "operating system",
        "security",
    ),
    "daimld hdatah fsqlbf": (
        "tri tue nhan tao",
        "ttnt",
        "hoc may",
        "hoc sau",
        "machine learning",
        "deep learning",
        "khoa hoc du lieu",
        "khdl",
        "co so du lieu",
        "csdl",
        "database",
        "sql",
    ),
    "uphysu ymechy qoptiq": (
        "vat ly",
        "vat ly dai cuong",
        "co hoc",
        "dien tu",
        "quang hoc",
        "hoa hoc",
        "sinh hoc",
        "physics",
        "phy",
    ),
    "lengll nvocab mfluen": (
        "ngoai ngu",
        "tieng anh",
        "anh van",
        "anh ngu",
        "tieng nhat",
        "tieng phap",
        "ielts",
        "toeic",
        "english",
        "eng",
    ),
    "kpolik mmarxm slawss": (
        "dai cuong",
        "chinh tri",
        "ly luan chinh tri",
        "triet",
        "triet hoc",
        "mac lenin",
        "kinh te chinh tri",
        "ktct",
        "chu nghia xa hoi",
        "cnxh",
        "tu tuong ho chi minh",
        "tthcm",
        "lich su dang",
        "lsd",
        "phap luat",
        "phap luat dai cuong",
        "pldc",
        "baa",
    ),
    "psport gfitne mdefen": (
        "the duc",
        "the chat",
        "giao duc the chat",
        "gdtc",
        "the thao",
        "bong chuyen",
        "bong ro",
        "bong da",
        "cau long",
        "boi loi",
        "vo thuat",
        "co vua",
        "quoc phong",
        "giao duc quoc phong",
        "gdqp",
        "quan su",
    ),
    "sskill cclubx mteamw": (
        "ky nang",
        "ky nang mem",
        "thuyet trinh",
        "lam viec nhom",
        "clb",
        "cau lac bo",
        "sinh hoat",
        "ngoai khoa",
        "tinh nguyen",
        "hoi thao",
        "seminar",
        "workshop",
        "caravan",
    ),
}

_SEARCH_EN_WEEKDAYS = (
    r"(?:(?:this|next)\s+)?(?:monday|mon|tuesday|tues|tue|wednesday|wed|"
    r"thursday|thurs|thur|thu|friday|fri|saturday|sat|sunday|sun)"
)
_SEARCH_DATE_RE = re.compile(
    rf"\b(\d{{4}}-\d{{1,2}}-\d{{1,2}}|\d{{1,2}}[/-]\d{{1,2}}(?:[/-]\d{{2,4}})?|hôm nay|ngày mai|ngày kia|tuần này|tuần sau|"
    rf"cuối tuần|cuối tháng|tháng sau|(?:this|next)\s+weekend|weekend|{_SEARCH_EN_WEEKDAYS}|"
    r"thứ\s*(?:hai|ba|tư|năm|sáu|bảy|[2-7])|"
    r"chủ nhật|today|tomorrow|this week|next week)\b",
    re.IGNORECASE,
)

_ROOM_HINT_RE = re.compile(
    r"\b(?:phòng|phong|room)\s+([a-z0-9][a-z0-9._-]{0,20})\b",
    re.IGNORECASE,
)

_TIME_PERIOD_BOUNDS: dict[str, tuple[time, time]] = {
    "morning": (time(0, 0), time(11, 59)),
    "afternoon": (time(12, 0), time(17, 59)),
    "evening": (time(18, 0), time(23, 59)),
}

_QUERY_STOPWORDS_RE = re.compile(
    r"\b(lịch\s+thi|lịch\s+học|lịch\s+trình|lịch|xem|tìm\s+kiếm|tìm|kiếm|tra\s+cứu|"
    r"cho|mình|tôi|hỏi|có\s+gì|có|gì|không|khi\s+nào|mấy\s+giờ|ở\s+đâu|vào|buổi|"
    r"sáng|chiều|tối|môn|học|schedule|search|find|what|when|where|"
    # words that only say WHICH KIND of item or WHICH DAY; the filters already carry that meaning, so they must not
    # remain as keywords (otherwise "deadline" or "ngày 9/11" would look for those words inside event titles)
    r"deadline|hạn\s+nộp|hạn\s+chót|exam|ngày|hôm\s+nay|ngày\s+mai)\b",
    re.IGNORECASE,
)


def _expand_course_abbreviations(text: str) -> str:
    """
    input: text (str) normalized query or document title.
    core logic: expand whole-word university course shorthand into full vietnamese names.
    output: str containing expanded subject phrases while preserving other words.
    typical flow: 'lịch xstk và vtp2' -> 'lịch xác suất thống kê và vi tích phân 2'.
    """
    expanded = text
    for short_key in sorted(COURSE_ABBREVIATIONS, key=len, reverse=True):
        full_val = COURSE_ABBREVIATIONS[short_key]
        pattern = re.compile(rf"(?<![\w]){re.escape(short_key)}(?![\w])", re.IGNORECASE)
        expanded = pattern.sub(full_val, expanded)  # replace whole token only
    return expanded


def _extract_concept_tags(text: str, course_code: str = "") -> list[str]:
    """
    input: text (str) and optional course_code (str) from course metadata.
    core logic: match folded tokens/phrases and course code prefixes against concept clusters.
    output: list[str] of matched semantic concept identifiers.
    typical flow: 'Xác suất thống kê' or 'MTH00040' -> ['domain_math_subject'].
    """
    folded = rag.fold(f"{text} {_expand_course_abbreviations(text)} {course_code}")
    code_prefix = re.match(r"^[a-z]{3}", course_code.strip().lower())
    prefix_token = code_prefix.group(0) if code_prefix else ""

    matched_tags: list[str] = []
    for tag, phrases in SEMANTIC_CONCEPT_CLUSTERS.items():
        for phrase in phrases:
            if phrase == prefix_token and prefix_token:
                matched_tags.append(tag)
                break
            if re.search(rf"(?<![\w]){re.escape(phrase)}(?![\w])", folded):
                matched_tags.append(tag)
                break
    return matched_tags


def _build_semantic_vector(text: str, course_code: str = "") -> list[float]:
    """
    input: text (str) from query or event, plus optional course_code (str).
    core logic: augment expanded text with repeated domain concept tags before feature hashing.
    output: list[float] l2-normalized 512-dim embedding vector via rag.embed.
    typical flow: 'toán' -> 'toán domain_math_subject ...' -> 512-dim unit vector.
    """
    expanded = _expand_course_abbreviations(text)
    tags = _extract_concept_tags(expanded, course_code)
    tag_boost = " ".join(tag for tag in tags for _ in range(2))  # boost shared concept dimensions
    enriched = f"{expanded} {course_code} {tag_boost}".strip()
    return rag.embed(enriched)


def _cosine_similarity(vec_a: list[float], vec_b: list[float]) -> float:
    """
    input: vec_a (list[float]) and vec_b (list[float]) l2-normalized vectors of equal length.
    core logic: compute inner product over matching vector coordinates.
    output: float similarity score in [-1.0, 1.0].
    typical flow: related math subjects -> ~0.45..0.85; unrelated subjects -> ~0.0.
    """
    return sum(a * b for a, b in zip(vec_a, vec_b))


_SCHEDULING_CMD_RE = re.compile(
    r"\b("
    r"xếp\s+lịch|xep\s+lich|sắp\s+xếp|sap\s+xep|"
    r"xếp\s+(?:cho\s+mình|cho\s+toi|cho\s+tôi|giúp\s+mình|giup\s+minh|giúp\s+tôi|giup\s+toi|giúp\s+\d|giup\s+\d)|"
    r"xep\s+(?:cho\s+minh|cho\s+toi|giup\s+minh|giup\s+toi|giup\s+\d)|"
    r"(?:xếp|xep)\s+\d+(?:[.,]\d+)?\s*(?:tiếng|tieng|giờ|gio|h|phút|phut|p|hours?|hrs?|mins?|minutes?)|"
    r"đặt\s+lịch|dat\s+lich|lên\s+lịch|len\s+lich|thêm\s+lịch|them\s+lich|"
    r"dời\s+lịch|doi\s+lich|dời\s+buổi|doi\s+buoi|"
    r"xóa\s+lịch|xoá\s+lịch|xoa\s+lich|xóa\s+buổi|xoá\s+buổi|xoa\s+buoi|"
    r"hủy\s+lịch|huỷ\s+lịch|huy\s+lich|hủy\s+buổi|huỷ\s+buổi|huy\s+buoi|"
    r"(?:i\s+(?:want|need|would\s+like)\s+to|please|help\s+me)\s+(?:schedule|plan|book|study\s+\w+\s+(?:tomorrow|today|from))|"
    r"schedule\s+(?:for\s+me|a\s+|an\s+|\d+(?:\.\d+)?\s*(?:hours?|hrs?|h|mins?|minutes?)|study|meeting|math)|"
    r"(?:plan|book)\s+\d+(?:\.\d+)?\s*(?:hours?|hrs?|h|mins?|minutes?)|"
    r"reschedule\s+(?:my\s+|the\s+)?"
    r")\b",
    re.IGNORECASE,
)


def is_scheduling_command(raw_query: str) -> bool:
    """
    input: raw_query (str) typed into the search tab.
    core logic: detect scheduling/modification verbs so search tab can redirect user to 'Trợ lý AI'.
    output: bool (True if query is a scheduling/action command rather than a read-only search).
    typical flow: 'xếp cho mình 2 tiếng học bài' -> True; 'lịch thi xstk' -> False.
    """
    clean = normalize_text(sanitize_prompt(raw_query or "", max_chars=500)).text
    return bool(_SCHEDULING_CMD_RE.search(clean))


def _compute_neural_fallback_scores(
    query_keywords: str, candidate_texts: list[str]
) -> list[float]:
    """
    input: query_keywords (str) and candidate_texts (list[str]) when tier-1 returns < MIN_TIER1_RESULTS.
    core logic: lazy-load lightweight multilingual sentence-transformer on cpu to score unseen synonyms.
    output: list[float] cosine similarity scores in [-1.0, 1.0], or 0.0 list if model unavailable.
    typical flow: tier-1 misses rare synonym -> tier-2 neural model encodes & ranks candidates.
    """
    global _NEURAL_EMBEDDER, _NEURAL_EMBEDDER_LOADED
    if not query_keywords or not candidate_texts:
        return [0.0 for _ in candidate_texts]
    if not _NEURAL_EMBEDDER_LOADED:
        _NEURAL_EMBEDDER_LOADED = True
        model_id = os.getenv(
            "SEARCH_NEURAL_EMBED_MODEL",
            "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2",
        )
        if os.getenv("ENABLE_NEURAL_SEARCH_FALLBACK", "0") == "1":
            try:
                from sentence_transformers import SentenceTransformer  # type: ignore[import-not-found]

                _NEURAL_EMBEDDER = SentenceTransformer(model_id, device="cpu")
            except Exception:
                _NEURAL_EMBEDDER = None
    if _NEURAL_EMBEDDER is None:
        return [0.0 for _ in candidate_texts]
    try:
        q_emb = _NEURAL_EMBEDDER.encode(
            [query_keywords], normalize_embeddings=True, show_progress_bar=False
        )[0].tolist()
        c_embs = _NEURAL_EMBEDDER.encode(
            candidate_texts, normalize_embeddings=True, show_progress_bar=False
        ).tolist()
        return [_cosine_similarity(q_emb, c_vec) for c_vec in c_embs]
    except Exception:
        return [0.0 for _ in candidate_texts]


def _detect_time_of_day(text: str) -> str | None:
    """
    input: text (str) normalized search query.
    core logic: check vietnamese/english period keywords for morning, afternoon, or evening.
    output: str ('morning' | 'afternoon' | 'evening') or None.
    typical flow: 'lịch chiều mai' -> 'afternoon'; 'toán' -> None.
    """
    lowered = text.lower()
    if re.search(r"\b(buổi\s+sáng|sáng|morning)\b", lowered):
        return "morning"
    if re.search(r"\b(buổi\s+chiều|chiều|afternoon)\b", lowered):
        return "afternoon"
    if re.search(r"\b(buổi\s+tối|tối|evening|night)\b", lowered):
        return "evening"
    return None


def _detect_event_kind(text: str) -> EventKind | None:
    """
    input: text (str) normalized search query.
    core logic: map unambiguous exam or deadline query markers to EventKind enum.
    output: EventKind or None when user searches across all calendar item types.
    typical flow: 'lịch thi cuối kỳ' -> EventKind.EXAM; 'toán' -> None.
    """
    lowered = text.lower()
    if re.search(r"\b(lịch\s+thi|phòng\s+thi|ca\s+thi|exam)\b", lowered):
        return EventKind.EXAM
    if re.search(r"\b(deadline|hạn\s+nộp|hạn\s+chót)\b", lowered):
        return EventKind.DEADLINE
    return None


def optimize_search_query(
    raw_query: str, reference_now: datetime
) -> dict[str, Any]:
    """
    input: raw_query (str) student search text and reference_now (aware datetime).
    core logic: normalize teencode/diacritics, expand abbreviations, extract date/room/kind filters.
    output: dict containing normalized_query, keywords, window_start, window_end, kind, room_hint, top_k.
    typical flow: 'lich thi xstk tuan sau' -> kind=EXAM, keywords='xác suất thống kê', next-week bounds.
    """
    ensure_aware(reference_now, "reference_now")
    clean_raw = sanitize_prompt(raw_query or "", max_chars=500)
    normalized = normalize_text(clean_raw).text
    expanded = _expand_course_abbreviations(normalized)

    room_match = _ROOM_HINT_RE.search(expanded)
    room_hint = room_match.group(1) if room_match else None

    date_match = _SEARCH_DATE_RE.search(expanded)
    date_hint = date_match.group(0) if date_match else None
    period = _detect_time_of_day(expanded)
    kind_filter = _detect_event_kind(expanded)

    window_start: datetime | None = None
    window_end: datetime | None = None
    if date_hint is not None:
        resolved = resolve_date_hint(date_hint, reference_now, prefer_future=False)
        start_clock, end_clock = _TIME_PERIOD_BOUNDS.get(
            period or "", (time(0, 0), time(23, 59, 59))
        )
        window_start = datetime.combine(resolved.start, start_clock, tzinfo=VN_TZ)
        window_end = datetime.combine(resolved.end, end_clock, tzinfo=VN_TZ)

    # strip date, room, and query boilerplate so only semantic subject keywords remain
    stripped = expanded
    if date_hint:
        stripped = _SEARCH_DATE_RE.sub(" ", stripped)
    if room_match:
        stripped = _ROOM_HINT_RE.sub(" ", stripped)
    stripped = _QUERY_STOPWORDS_RE.sub(" ", stripped)
    stripped = re.sub(r"[^\w\s]", " ", stripped)
    keywords = re.sub(r"\s+", " ", stripped).strip()

    return {
        "raw_query": raw_query,
        "normalized_query": expanded,
        "keywords": keywords,
        "date_hint": date_hint,
        "time_of_day": period,
        "window_start": window_start,
        "window_end": window_end,
        "kind": kind_filter,
        "room_hint": room_hint,
        "top_k": DEFAULT_SEARCH_TOP_K,
    }


def _compute_lexical_score(query_keywords: str, candidate_text: str) -> float:
    """
    input: query_keywords (str) and candidate_text (str) combining event title, code, and room.
    core logic: check exact folded substring match first, then compute token overlap ratio.
    output: float score in [0.0, 1.0] reflecting sql-like exact/token precision.
    typical flow: 'toan' in 'toan to hop' -> 1.0; 'xac suat' in 'xac suat thong ke' -> 1.0.
    """
    q_fold = rag.fold(_expand_course_abbreviations(query_keywords)).strip()
    c_fold = rag.fold(_expand_course_abbreviations(candidate_text)).strip()
    if not q_fold or not c_fold:
        return 0.0
    if re.search(rf"(?<![\w]){re.escape(q_fold)}(?![\w])", c_fold):
        return 1.0  # exact whole-phrase match inside candidate text
    q_tokens = [tok for tok in re.findall(r"\w+", q_fold) if len(tok) >= 2]
    c_tokens = set(re.findall(r"\w+", c_fold))
    if not q_tokens or not c_tokens:
        return 0.0
    hits = sum(1 for tok in q_tokens if tok in c_tokens)
    return 0.85 * (hits / len(q_tokens))


def execute_local_search(
    db: Session, owner_id: int, structured_filters: dict[str, Any]
) -> list[EventDomain]:
    """
    input: db (Session), owner_id (int), and structured_filters (dict) from optimize_search_query.
    core logic: run anti-idor sql filter on events, then rank by hybrid lexical + vector similarity.
    output: list[EventDomain] of matching user schedule items (stops at vector top-k, zero llm).
    typical flow: sql filters owner/date/kind/room -> embed query & events -> return ranked top-k.
    """
    window_start: datetime | None = structured_filters.get("window_start")
    window_end: datetime | None = structured_filters.get("window_end")
    kind_filter: EventKind | None = structured_filters.get("kind")
    room_hint: str | None = structured_filters.get("room_hint")
    keywords: str = (structured_filters.get("keywords") or "").strip()
    top_k: int = int(structured_filters.get("top_k") or DEFAULT_SEARCH_TOP_K)

    stmt = active_events_stmt(
        owner_id=owner_id,
        start_from=window_start,
        end_until=window_end,
    )
    if kind_filter is not None:
        stmt = stmt.where(Event.kind == kind_filter)  # exact sql enum filter
    if room_hint:
        stmt = stmt.where(Event.room.ilike(f"%{room_hint}%"))  # sql case-insensitive room match

    orm_events = list(db.scalars(stmt).all())
    if not orm_events:
        structured_filters["_scores"] = {}
        return []

    domain_events = [ev.to_domain() for ev in orm_events]

    # pure sql filter query (e.g., 'lịch ngày mai' with no subject keywords)
    if not keywords:
        selected = domain_events[:top_k]
        structured_filters["_scores"] = {
            ev.id: 1.0 for ev in selected if ev.id is not None
        }
        return selected

    course_rows = list(db.scalars(active_courses_stmt(owner_id)).all())
    course_map: dict[int, Course] = {c.id: c for c in course_rows}

    query_vec = _build_semantic_vector(keywords)  # step 1 (tier 1): embed query into concept-enriched vector
    lexical_items: list[tuple[float, EventDomain]] = []
    vector_only_items: list[tuple[float, EventDomain]] = []
    candidate_texts: list[str] = []

    # step 2 (tier 1 core): scan sql-filtered candidate events for lexical + concept-hashed vector similarity
    for ev in domain_events:
        course = course_map.get(ev.course_id) if ev.course_id is not None else None
        course_code = course.course_code if course is not None else ""
        searchable_text = f"{ev.title} {course_code} {ev.room or ''}".strip()
        candidate_texts.append(searchable_text)

        lex_score = _compute_lexical_score(keywords, searchable_text)
        doc_vec = _build_semantic_vector(ev.title, course_code)
        vec_score = _cosine_similarity(query_vec, doc_vec)

        if lex_score >= 0.5:
            hybrid_score = max(lex_score, 0.5 * lex_score + 0.5 * vec_score)
            lexical_items.append((hybrid_score, ev))
        elif vec_score >= VECTOR_SIMILARITY_THRESHOLD:
            hybrid_score = (
                max(lex_score, 0.5 * lex_score + 0.5 * vec_score)
                if lex_score > 0
                else vec_score
            )
            vector_only_items.append((hybrid_score, ev))

    # Do not mix pure vector-only hits from the same broad domain when strong lexical hits exist for a specific query (B6)
    kw_expanded_folded = rag.fold(_expand_course_abbreviations(keywords)).strip()
    kw_tokens = [tok for tok in re.findall(r"\w+", kw_expanded_folded) if len(tok) >= 2]
    is_broad_domain_query = (
        len(kw_tokens) == 1 and not any(ch.isdigit() for ch in kw_expanded_folded)
    ) or kw_expanded_folded in {
        "lap trinh",
        "tin hoc",
        "ngoai ngu",
        "tieng anh",
        "vat ly",
        "dai cuong",
        "chinh tri",
        "the thao",
        "the duc",
        "ky nang",
    }
    if lexical_items and not is_broad_domain_query:
        scored_items: list[tuple[float, EventDomain]] = list(lexical_items)
    else:
        scored_items = list(lexical_items) + list(vector_only_items)

    # step 2b (tier 2 fallback): if tier 1 returned fewer than MIN_TIER1_RESULTS, invoke neural embedding fallback
    min_tier1 = int(structured_filters.get("min_tier1_results") or MIN_TIER1_RESULTS)
    if len(scored_items) < min_tier1 and domain_events:
        matched_ids = {ev.id for _, ev in scored_items if ev.id is not None}
        neural_scores = _compute_neural_fallback_scores(keywords, candidate_texts)
        for ev, n_score in zip(domain_events, neural_scores):
            if ev.id not in matched_ids and n_score >= NEURAL_FALLBACK_THRESHOLD:
                scored_items.append((n_score, ev))

    # step 3: sort top-k results by similarity descending, then start_time ascending
    scored_items.sort(key=lambda pair: (-round(pair[0], 4), pair[1].start_time))
    top_matches = scored_items[:top_k]
    structured_filters["_scores"] = {
        ev.id: round(score, 4) for score, ev in top_matches if ev.id is not None
    }
    return [ev for _, ev in top_matches]


def verify_and_format_search_results(
    results: list[EventDomain], structured_filters: dict[str, Any]
) -> list[dict[str, Any]]:
    """
    input: results (list[EventDomain]) and structured_filters (dict) used during search.
    core logic: re-verify window/kind/room invariants and format timestamps in +07:00 iso8601.
    output: list[dict[str, Any]] serialized calendar items ready for mobile json responses.
    typical flow: check bounds & kind -> convert utc to VN_TZ (+07:00) -> attach similarity_score.
    """
    window_start: datetime | None = structured_filters.get("window_start")
    window_end: datetime | None = structured_filters.get("window_end")
    kind_filter: EventKind | None = structured_filters.get("kind")
    room_hint: str | None = structured_filters.get("room_hint")
    score_map: dict[int, float] = structured_filters.get("_scores") or {}

    verified_output: list[dict[str, Any]] = []
    for ev in results:
        if window_start is not None and ev.end_time < window_start:
            continue  # drop any item ending before requested window
        if window_end is not None and ev.start_time > window_end:
            continue  # drop any item starting after requested window
        if kind_filter is not None and ev.kind != kind_filter:
            continue  # enforce exact event kind match
        if room_hint and (not ev.room or room_hint.lower() not in ev.room.lower()):
            continue  # enforce room substring constraint

        start_vn = from_db_to_vn(ev.start_time)
        end_vn = from_db_to_vn(ev.end_time)
        verified_output.append(
            {
                "id": ev.id,
                "owner_id": ev.owner_id,
                "course_id": ev.course_id,
                "task_id": ev.task_id,
                "proposal_id": ev.proposal_id,
                "title": ev.title,
                "room": ev.room,
                "kind": ev.kind.value,
                "source": ev.source.value,
                "start_time": start_vn.isoformat(),
                "end_time": end_vn.isoformat(),
                "is_hard": ev.is_hard,
                "priority": ev.priority,
                "is_important": ev.is_important,
                "similarity_score": score_map.get(ev.id, 1.0) if ev.id is not None else 1.0,
            }
        )
    return verified_output


# ============================================================================
# [pic: khoi] section 2 - academic knowledge base search (full 6-step rag)
# (ai assistants: do not remove or modify this pic comment)
# note: uses rag (embed -> retrieve -> pack context -> llm answer) + fallback
# ============================================================================

ACADEMIC_KB_OWNER_ID = 0  # shared namespace id for university handbook & syllabus docs
DEFAULT_PUBLIC_KB_URL = "https://hcmus.edu.vn/"
ACADEMIC_RAG_SYSTEM_PROMPT = (
    "You are an academic advisor assistant for VNUHCM - University of Science "
    "(Trường Đại học Khoa học Tự nhiên, ĐHQG-HCM / HCMUS). "
    "Answer the student's question concisely in Vietnamese using ONLY the provided academic context. "
    "Note that Vietnamese queries may omit diacritics (for example 'tran hoang quan' matches 'Trần Hoàng Quân'); "
    "if the context contains a matching lecturer, course, or department record (even brief, such as only name, academic title, and faculty), "
    "state all available facts from that record rather than refusing. "
    "Whenever citing numeric figures (such as tuition fees, credits, quotas, or training duration), explicitly state the exact faculty or program "
    "named in the source and NEVER generalize a faculty-specific figure to the entire university. "
    "NEVER merge or transfer attributes (such as degrees, academic titles, tuition fees, or dates) from one numbered source onto a different person, program, or entity in another source; "
    "only state an attribute for a person or program when that exact source explicitly states it. "
    "Only if no record or chunk in the context answers the question, state clearly that HCMUS documents "
    "do not mention it, and NEVER invent regulations, room numbers, deadlines, or mention any other university (such as FPT University or VNU Hanoi)."
)
ENGLISH_QUERY_VN_OUTPUT_NOTE = (
    "[Note: We understood your English question. Because the official university regulations "
    "and administrative documents are originally written in Vietnamese and require strict "
    "legal and factual accuracy, the original Vietnamese information and official source "
    "excerpts are returned without translation.]"
)

_RAG_REFUSAL_PATTERNS = (
    "khong de cap",
    "khong co thong tin",
    "khong du thong tin",
    "khong tim thay",
    "khong the tim thay",
    "khong co du lieu",
    "khong cung cap thong tin",
    "khong the cung cap",
    "khong the giup",
    "khong hieu ro",
    "khong lien quan den ngu canh",
    "khong nam trong",
    "ngoai pham vi",
    "tai lieu khong",
    "so tay khong",
    "khong du du lieu",
    "chua co thong tin",
    "khong the tra loi",
    "does not mention",
    "do not mention",
    "not enough information",
    "not contain enough",
    "cannot answer",
    "cannot find",
    "could not find",
)

_PARTIAL_PIVOT_RE = re.compile(r"\b(?:tuy nhien|ngoai ra)\b")
_NON_ANSWER_FILLER_PHRASES = (
    "co the giup ban",
    "ban muon hoi",
    "vui long cung cap",
    "hay thu",
    "ban co the hoi",
)


def _is_academic_rag_refusal(answer: str) -> bool:
    """detect full-refusal answers while preserving valid citations on substantiated partial answers."""
    folded = rag.fold(answer or "")
    if "khong hieu ro" in folded:
        return True
    has_refusal = any(pat in folded for pat in _RAG_REFUSAL_PATTERNS) or bool(
        re.search(r"ngu\s+canh[^\n.]{0,60}khong\s+(?:de\s+cap|co\s+thong\s+tin|du)", folded)
    )
    if not has_refusal:
        return False
    pivot_match = _PARTIAL_PIVOT_RE.search(folded)
    if pivot_match:
        tail = folded[pivot_match.end():].lstrip(" ,.:;-")
        if (
            len(tail) >= 40
            and not any(pat in tail for pat in _RAG_REFUSAL_PATTERNS)
            and not any(filler in tail for filler in _NON_ANSWER_FILLER_PHRASES)
        ):
            return False
    return True


def _get_academic_kb_dir(directory: Path | None = None) -> Path:
    """
    input: optional custom directory (Path | None) for testing isolation.
    core logic: resolve dedicated 'academic_kb' folder inside rag.RAG_DIR unless overridden.
    output: Path pointing to the encrypted academic knowledge base storage directory.
    typical flow: production -> data/rag/academic_kb; test -> tmp_path/academic_kb.
    """
    return directory if directory is not None else (rag.RAG_DIR / "academic_kb")


def ingest_academic_document(
    file_bytes: bytes,
    filename: str,
    *,
    directory: Path | None = None,
) -> int:
    """
    input: file_bytes (bytes) of .pdf/.md/.txt/image academic document and filename (str).
    core logic: extract text, chunk, embed, and store in shared encrypted academic kb index.
    output: int count of indexed text chunks; raises ValueError if unreadable.
    typical flow: handbook.pdf -> extract text -> chunk -> embed -> replace source in kb.
    """
    kb_dir = _get_academic_kb_dir(directory)
    return rag.ingest_file(ACADEMIC_KB_OWNER_ID, file_bytes, filename, directory=kb_dir)


MAX_RAG_CONTEXT_CHARS = 2400

_KB_ABBREVIATIONS: dict[str, str] = {
    "cntt": "công nghệ thông tin",
    "khmt": "khoa học máy tính",
    "httt": "hệ thống thông tin",
    "ktpm": "kỹ thuật phần mềm",
    "tgmt": "thị giác máy tính",
    "khtn": "khoa học tự nhiên",
    "dkhp": "đăng ký học phần",
    "ctda": "chương trình đề án tăng cường tiếng anh chất lượng cao",
    "tcta": "tăng cường tiếng anh",
    "clc": "chất lượng cao",
    "kltn": "khóa luận tốt nghiệp",
    "drl": "điểm rèn luyện",
    "ctdt": "chương trình đào tạo",
    "dtbhk": "điểm trung bình học kỳ",
    "dtb": "điểm trung bình",
    "pdt": "phòng đào tạo",
    "ctsv": "công tác sinh viên",
    "graduation": "tốt nghiệp",
    "requirements": "điều kiện chuẩn đầu ra",
    "requirement": "điều kiện yêu cầu",
    "credits": "tín chỉ",
    "credit": "tín chỉ",
    "computer network": "mạng máy tính",
    "computer": "máy tính",
    "network": "mạng",
    "lecturer": "giảng viên",
    "faculty": "khoa",
    "department": "bộ môn",
    "prerequisite": "tiên quyết",
    "regulations": "quy chế học vụ",
    "tuition": "học phí",
    "scholarship": "học bổng",
    "thesis": "khóa luận tốt nghiệp",
    "internship": "thực tập",
    "bridging": "liên thông",
    "elective": "tự chọn",
    "compulsory": "bắt buộc",
    "mandatory": "bắt buộc",
    "dean": "trưởng khoa",
    "exam": "thi",
    "warning": "cảnh cáo học vụ",
    "gpa": "điểm trung bình",
    "syllabus": "đề cương môn học",
    "handbook": "sổ tay sinh viên",
}

_KB_QUERY_STOPWORDS = {
    "la", "ai", "gi", "cua", "va", "co", "khong", "nao", "o", "dau",
    "cho", "hoi", "ve", "thong", "tin", "gioi", "thieu", "truong",
    "minh", "toi", "ban", "muon", "biet", "gom", "nhung", "cac", "bao",
    "nhieu", "can", "de", "giup", "xin", "voi", "trong", "the", "duoc",
    "nhu", "hay", "nhe", "nha", "thay", "chuc", "vu", "day", "thuoc",
    "may", "lam", "sao", "hoc", "phan", "tin", "chi",
    # English function words prevented from diluting Vietnamese token overlap ratio
    "what", "when", "where", "who", "whom", "whose", "which", "why", "how",
    "is", "are", "was", "were", "am", "be", "been", "being",
    "do", "does", "did", "can", "could", "would", "should", "will", "may", "might",
    "have", "has", "had", "the", "an", "and", "or", "for", "of", "in", "on", "to",
    "with", "from", "under", "about", "between", "into", "this", "that", "these", "those",
    "many", "much", "please", "tell", "explain", "list", "describe", "show", "give",
    "need", "want", "required", "require",
}

_VN_UNACCENTED_ACADEMIC_TOKENS = {
    "cho", "hoi", "minh", "toi", "cua", "nhung", "cac", "nao", "bao", "nhieu",
    "khong", "duoc", "nhu", "giup", "xin", "voi", "trong", "ngoai", "giua", "truoc",
    "khi", "phai", "muon", "biet", "gom", "chua", "dang", "khoa", "nganh", "mon",
    "diem", "thi", "hanh", "bong", "nghiep", "luan", "chuan", "tich", "luy", "truong",
    "sinh", "vien", "giang", "thay", "quy", "che", "dinh", "tuyen", "xet", "tinh",
    "dong", "rut", "huy", "canh", "buoc", "thoi", "chuong", "trinh", "dao", "tao",
    "cuong", "chuyen", "thong", "nang", "chat", "luong", "dieu", "kien", "phu", "luc",
    "ctdt", "dtbhk", "dtb", "ctsv", "pdt", "ctda", "dkhp", "tcta", "clc", "kltn", "drl",
    "mang", "tinh", "ren", "luyen", "phong", "vat", "lich", "thu", "tuc", "giai",
    "thuat", "lieu", "tri", "tue", "nhan", "phan", "mem", "cung", "lop", "nhom",
    "hinh", "thuc", "nop", "phuc", "khao", "luu", "sung", "khieu", "nai", "ket",
    "qua", "chinh", "dia", "chi", "dien", "thoai", "pho", "nha", "tang", "toa",
    "nhap", "lap", "kien", "truc", "giac", "bai", "tap", "hoc", "toan", "hoa",
}
_VN_UNACCENTED_BIGRAMS = (
    "hoc phi", "tin chi", "mon hoc", "hoc phan", "tot nghiep", "hoc bong",
    "do an", "thuc tap", "giang vien", "bao nhieu", "nhu the", "khi nao",
    "o dau", "cho minh", "minh hoi", "dieu kien", "canh cao", "lien thong",
    "chuyen nganh", "co so", "khoa luan", "mien giam", "truong khoa", "bo mon",
    "mang may tinh", "may tinh", "phong may", "diem ren luyen", "ren luyen",
    "co so vat chat", "vat chat", "thong bao", "lich thi", "thu vien",
    "ky tuc xa", "van phong", "hoc ky", "sinh vien", "khoa hoc", "cong nghe",
    "thong tin", "he dieu hanh", "co so du lieu", "tri tue nhan tao",
    "cong nghe phan mem", "lap trinh", "giai thuat", "phuc khao", "bao luu",
    "lien he", "dia chi", "so dien thoai",
)
_EN_ACADEMIC_CUES = {
    "what", "when", "where", "who", "whom", "whose", "which", "why", "how",
    "could", "would", "should", "will", "might", "is", "are",
    "was", "were", "does", "did", "have", "has", "had", "many", "much",
    "about", "the", "this", "that", "these", "those", "for", "with", "from",
    "under", "between", "into", "tell", "explain", "list", "describe", "show",
    "find", "give", "please", "need", "want", "require", "required",
    "requirement", "requirements", "eligible", "eligibility", "transfer",
    "credit", "credits", "tuition", "fee", "fees", "scholarship",
    "graduation", "graduate", "program", "programs", "course", "courses",
    "faculty", "faculties", "department", "departments", "dean", "lecturer",
    "lecturers", "professor", "regulations", "regulation", "handbook",
    "syllabus", "thesis", "internship", "prerequisite", "prerequisites",
    "bridging", "elective", "electives", "compulsory", "mandatory", "gpa",
    "academic", "policy", "policies",
    "computer", "network", "software", "science", "student", "students",
    "score", "schedule", "exam", "exams", "library", "dormitory", "office",
    "contact", "email", "phone", "address", "campus", "building", "room",
    "lab", "major", "degree", "register", "registration", "enroll",
    "enrollment", "deadline", "semester", "per", "of", "and", "not",
    "any", "all", "some",
}


_SPLIT_COURSE_CODE_RE = re.compile(r"\b([a-zA-Z]{3})\s+(\d{5})\b")
_LECTURER_ROLE_CUES = (
    "pho truong bo mon",
    "truong bo mon",
    "pho bo mon",
    "truong khoa",
    "pho khoa",
)
_NON_DIRECT_ENTITY_CUES_RE = re.compile(
    r"\b(?:khong\s+co|khong\s+thuoc|truong\s+bo\s+mon|pho\s+bo\s+mon|"
    r"pho\s+truong\s+bo\s+mon|truong\s+khoa|pho\s+khoa|giang\s+vien\s+nao|"
    r"ai\s+day|ai\s+la\s+truong|nghien\s+cuu|dieu\s+kien|quy\s+dinh|quy\s+che|"
    r"thuc\s+tap|hoc\s+phi|hoc\s+bong|canh\s+cao|buoc\s+thoi|chuan\s+dau\s+ra|"
    r"lien\s+thong|tot\s+nghiep|dang\s+ky|so\s+sanh)\b"
)
_PERSONAL_ACADEMIC_BLOCKER_RE = re.compile(
    r"\b(?:quy\s+che|quy\s+dinh|hoc\s+phi|hoc\s+bong|giang\s+vien|tin\s+chi|"
    r"khoa|nganh|chuong\s+trinh|tot\s+nghiep|dang\s+ky\s+hoc\s+phan|dkhp|"
    r"tien\s+quyet|bo\s+mon|ctda|tcta|kltn|drl|sinh\s+vien|thuc\s+tap|"
    r"canh\s+cao|buoc\s+thoi|lien\s+thong|xet\s+tuyen|nhap\s+hoc)\b"
)
_PERSONAL_PRONOUN_SCHEDULE_RE = re.compile(
    r"\b(?:toi|minh|em|my|i)\b[^\n.]{0,40}\b(?:hoc\s+mon\s+gi|co\s+lich|"
    r"lich\s+hoc|lich\s+thi|ranh|ban\s+gi|deadline|schedule|classes|exams|free)\b"
)
_PERSONAL_DATE_SCHEDULE_RE = re.compile(
    r"\b(?:hom\s+nay|ngay\s+mai|tuan\s+nay|tuan\s+sau|thu\s+[2-7]|chu\s+nhat|"
    r"today|tomorrow|next\s+week)\b[^\n.]{0,40}\b(?:hoc\s+mon\s+gi|co\s+lich\s+gi|"
    r"thi\s+mon\s+gi|ranh\s+may\s+gio|ranh\s+khong|co\s+tiet\s+nao|classes|exams)\b"
)


def _expand_kb_abbreviations(text: str) -> str:
    """normalize split course codes and expand academic faculty/program shorthand."""
    joined_codes = _SPLIT_COURSE_CODE_RE.sub(lambda m: f"{m.group(1).upper()}{m.group(2)}", text)
    expanded = _expand_course_abbreviations(joined_codes)
    for short_key in sorted(_KB_ABBREVIATIONS, key=len, reverse=True):
        pattern = re.compile(rf"(?<![\w]){re.escape(short_key)}(?![\w])", re.IGNORECASE)
        expanded = pattern.sub(_KB_ABBREVIATIONS[short_key], expanded)
    return expanded


def _contains_whole_phrase(haystack: str, phrase: str) -> bool:
    """check whether folded phrase occurs on word boundaries (prevents glued-word false matches)."""
    cleaned = re.sub(r"\s+", " ", phrase.strip())
    if not cleaned:
        return False
    return re.search(rf"(?<!\w){re.escape(cleaned)}(?!\w)", haystack) is not None


def _is_direct_entity_lookup(q_fold: str, q_tokens: list[str]) -> bool:
    """return True only for short direct entity queries (name or course code), excluding rule/role queries."""
    return 1 <= len(q_tokens) <= 5 and _NON_DIRECT_ENTITY_CUES_RE.search(q_fold) is None


def _is_personal_schedule_query(raw_text: str) -> bool:
    """detect personal timetable questions accidentally entered in Academic Q&A instead of My Schedule."""
    folded = rag.fold(raw_text or "")
    if not folded or _PERSONAL_ACADEMIC_BLOCKER_RE.search(folded):
        return False
    return bool(_PERSONAL_PRONOUN_SCHEDULE_RE.search(folded) or _PERSONAL_DATE_SCHEDULE_RE.search(folded))


def _pack_rag_context(hits: list[rag.Hit], max_chars: int = MAX_RAG_CONTEXT_CHARS) -> str:
    """format retrieved hits while capping total prompt context length for the 2048-token model window."""
    parts: list[str] = []
    remaining = max_chars
    for idx, h in enumerate(hits):
        if remaining <= 40:
            break
        prefix = f"[{idx + 1}] ({h.source}): "
        budget = remaining - len(prefix) - (2 if parts else 0)
        if budget <= 20:
            break
        snippet = h.text if len(h.text) <= budget else h.text[: max(0, budget - 3)] + "..."
        entry = f"{prefix}{snippet}"
        parts.append(entry)
        remaining -= len(entry) + (2 if len(parts) > 1 else 0)
    return "\n\n".join(parts)


def _token_set(folded_text: str) -> set[str]:
    """extract folded whole-word tokens for exact-word matching without substring false positives."""
    return set(re.findall(r"\w+", folded_text))


def _retrieve_structured_kb_hits(
    db: Session | None,
    normalized_query: str,
    top_k: int = 3,
) -> list[rag.Hit]:
    """
    input: db (Session | None), normalized_query (str), and top_k (int).
    core logic: query structured kb_* tables (faculties, lecturers, departments, programs, courses, achievements)
                using folded whole-token matching and format matching rows as rag.Hit records.
    output: list[rag.Hit] sorted by relevance score; safely returns [] if kb_* tables are absent.
    typical flow: fold query -> match KbFaculty/KbLecturer/KbDepartment/KbProgram/KbCourse -> return top-k hits.
    """
    if db is None or not normalized_query:
        return []
    q_fold = rag.fold(_expand_kb_abbreviations(normalized_query)).strip()
    q_tokens = [
        tok for tok in re.findall(r"\w+", q_fold)
        if len(tok) >= 2 and tok not in _KB_QUERY_STOPWORDS
    ]
    if not q_tokens:
        return []
    q_phrase = " ".join(q_tokens)

    hits: list[rag.Hit] = []
    try:
        faculties = {f.id: f for f in db.scalars(select(KbFaculty)).all()}
        departments = {d.id: d for d in db.scalars(select(KbDepartment)).all()}
        sources = {s.id: s for s in db.scalars(select(KbSource)).all()}

        # 0. check faculties
        for faculty in faculties.values():
            cand = rag.fold(
                f"khoa {faculty.name} {faculty.name_folded} {faculty.short_name or ''} {faculty.site_id} {faculty.description or ''}"
            )
            cand_tokens = _token_set(cand)
            matched = sum(1 for tok in q_tokens if tok in cand_tokens)
            exact_fac = bool(
                (faculty.name_folded and _contains_whole_phrase(q_fold, faculty.name_folded))
                or (faculty.short_name and rag.fold(faculty.short_name) in q_tokens)
                or (faculty.site_id and rag.fold(faculty.site_id) in q_tokens)
            )
            if matched == 0 and not exact_fac:
                continue
            score = 0.90 if exact_fac else 0.80 * (matched / len(q_tokens))
            if score >= 0.4:
                src = sources.get(faculty.source_id) if faculty.source_id else None
                text = f"Khoa: {faculty.name}"
                if faculty.description:
                    text += f" | Giới thiệu: {faculty.description[:240]}"
                hits.append(rag.Hit(text=text, score=round(score, 4), source=(src.url if src else None) or faculty.home_url or DEFAULT_PUBLIC_KB_URL))

        # 1. check active APPROVED lecturers and achievements only (S17)
        lecturers = list(
            db.scalars(
                select(KbLecturer).where(
                    KbLecturer.is_active.is_(True),
                    KbLecturer.review_status == "APPROVED",
                )
            ).all()
        )
        achievements = list(
            db.scalars(
                select(KbAchievement).where(KbAchievement.review_status == "APPROVED")
            ).all()
        )
        ach_by_lecturer: dict[int, list[KbAchievement]] = {}
        for ach in achievements:
            if ach.lecturer_id is not None:
                ach_by_lecturer.setdefault(ach.lecturer_id, []).append(ach)

        for lec in lecturers:
            dept = departments.get(lec.department_id) if lec.department_id else None
            fac = faculties.get(lec.faculty_id)
            name_fold = rag.fold(lec.name_folded or lec.full_name or "").strip()
            name_tokens = _token_set(name_fold)
            candidate_fold = rag.fold(
                f"{lec.full_name} {lec.name_folded} {lec.academic_title or ''} "
                f"{lec.position or ''} {dept.name if dept else ''} "
                f"{fac.name if fac else ''} {fac.short_name if fac and fac.short_name else ''} {lec.bio or ''}"
            )
            cand_tokens = _token_set(candidate_fold)
            matched = sum(1 for tok in q_tokens if tok in cand_tokens)
            full_name_in_query = bool(name_fold and _contains_whole_phrase(q_fold, name_fold))
            partial_name_phrase = bool(
                len(q_tokens) >= 2 and q_phrase and _contains_whole_phrase(name_fold, q_phrase)
            )
            all_tokens_in_name = bool(q_tokens and all(tok in name_tokens for tok in q_tokens))
            role_text = rag.fold(f"{lec.position or ''} {lec.bio or ''}")
            dept_fold = rag.fold(dept.name_folded or dept.name or "") if dept is not None else ""
            fac_fold = rag.fold(fac.name_folded or fac.name or "") if fac is not None else ""
            role_unit_match = bool(
                any(
                    _contains_whole_phrase(q_fold, cue) and _contains_whole_phrase(role_text, cue)
                    for cue in _LECTURER_ROLE_CUES
                )
                and (
                    (dept_fold and _contains_whole_phrase(q_fold, dept_fold))
                    or (fac_fold and _contains_whole_phrase(q_fold, fac_fold))
                    or (
                        fac is not None
                        and fac.short_name
                        and _contains_whole_phrase(q_fold, rag.fold(fac.short_name))
                    )
                )
            )
            if matched == 0 and not full_name_in_query and not partial_name_phrase and not role_unit_match:
                continue
            if full_name_in_query:
                score = 0.98
            elif role_unit_match:
                score = 0.96
            elif partial_name_phrase:
                score = 0.93
            elif all_tokens_in_name:
                score = 0.90
            else:
                name_hits = sum(1 for tok in q_tokens if tok in name_tokens)
                score = min(0.85, 0.80 * (matched / len(q_tokens)) + (0.05 if name_hits > 0 else 0.0))
            if score < 0.35:
                continue
            title_prefix = f"{lec.academic_title} " if lec.academic_title else ""
            parts = [f"Giảng viên: {title_prefix}{lec.full_name}".strip()]
            if lec.position:
                parts.append(f"Chức vụ: {lec.position}")
            if dept is not None:
                parts.append(f"Bộ môn: {dept.name}")
            if fac is not None:
                parts.append(f"Khoa: {fac.name}")
            if lec.bio:
                parts.append(f"Thông tin: {lec.bio[:240]}")
            lec_achs = ach_by_lecturer.get(lec.id, [])
            if lec_achs:
                ach_titles = "; ".join(
                    f"{a.title} ({a.year})" if a.year else a.title for a in lec_achs[:3]
                )
                parts.append(f"Thành tựu/Công bố: {ach_titles}")
            src = sources.get(lec.source_id) if lec.source_id else None
            src_label = (src.url if src else None) or lec.profile_url or (fac.home_url if fac else None) or DEFAULT_PUBLIC_KB_URL
            hits.append(rag.Hit(text=" | ".join(parts), score=round(score, 4), source=src_label))

        # 2. check APPROVED departments, programs, and kb courses (S17)
        for dept in departments.values():
            if dept.review_status != "APPROVED":
                continue
            fac = faculties.get(dept.faculty_id)
            fac_ctx = f"khoa {fac.name} {fac.name_folded} {fac.short_name or ''} {fac.site_id}" if fac else ""
            cand = rag.fold(f"bộ môn {dept.name} {dept.name_folded} {dept.description or ''} {fac_ctx}")
            cand_tokens = _token_set(cand)
            matched = sum(1 for tok in q_tokens if tok in cand_tokens)
            exact_dept = bool(dept.name_folded and _contains_whole_phrase(q_fold, dept.name_folded))
            if matched == 0 and not exact_dept:
                continue
            score = 0.95 if exact_dept else 0.82 * (matched / len(q_tokens))
            if score >= 0.4:
                src = sources.get(dept.source_id) if dept.source_id else None
                text = f"Bộ môn: {dept.name}"
                if fac is not None:
                    text += f" | Khoa: {fac.name}"
                if dept.description:
                    text += f" | Mô tả: {dept.description[:240]}"
                hits.append(rag.Hit(text=text, score=round(score, 4), source=(src.url if src else None) or (fac.home_url if fac else None) or DEFAULT_PUBLIC_KB_URL))

        programs = list(
            db.scalars(select(KbProgram).where(KbProgram.review_status == "APPROVED")).all()
        )
        for prog in programs:
            fac = faculties.get(prog.faculty_id)
            fac_ctx = f"khoa {fac.name} {fac.name_folded} {fac.short_name or ''} {fac.site_id}" if fac else ""
            cand = rag.fold(f"chương trình đào tạo {prog.name} {prog.name_folded} {prog.level or ''} {prog.description or ''} {fac_ctx}")
            cand_tokens = _token_set(cand)
            matched = sum(1 for tok in q_tokens if tok in cand_tokens)
            exact_prog = bool(prog.name_folded and _contains_whole_phrase(q_fold, prog.name_folded))
            if matched == 0 and not exact_prog:
                continue
            score = 0.95 if exact_prog else 0.82 * (matched / len(q_tokens))
            if score >= 0.4:
                src = sources.get(prog.source_id) if prog.source_id else None
                text = f"Chương trình đào tạo: {prog.name}"
                if prog.level:
                    text += f" ({prog.level})"
                if fac is not None:
                    text += f" | Khoa: {fac.name}"
                if prog.description:
                    text += f" | Mô tả: {prog.description[:240]}"
                hits.append(rag.Hit(text=text, score=round(score, 4), source=(src.url if src else None) or (fac.home_url if fac else None) or DEFAULT_PUBLIC_KB_URL))

        kb_courses = list(
            db.scalars(select(KbCourse).where(KbCourse.review_status == "APPROVED")).all()
        )
        for crs in kb_courses:
            fac = faculties.get(crs.faculty_id)
            fac_ctx = f"khoa {fac.name} {fac.name_folded} {fac.short_name or ''} {fac.site_id}" if fac else ""
            cand = rag.fold(f"{crs.course_code or ''} {crs.name} {crs.name_folded} {crs.description or ''} {fac_ctx}")
            cand_tokens = _token_set(cand)
            matched = sum(1 for tok in q_tokens if tok in cand_tokens)
            code_fold = rag.fold(crs.course_code) if crs.course_code else ""
            exact_course = bool(
                (crs.name_folded and _contains_whole_phrase(q_fold, crs.name_folded))
                or (code_fold and code_fold in q_tokens)
            )
            if matched == 0 and not exact_course:
                continue
            score = 0.95 if exact_course else 0.85 * (matched / len(q_tokens))
            if score >= 0.4:
                src = sources.get(crs.source_id) if crs.source_id else None
                code_str = f"[{crs.course_code}] " if crs.course_code else ""
                credits_str = f" ({crs.credits} tín chỉ)" if crs.credits is not None else ""
                text = f"Học phần: {code_str}{crs.name}{credits_str}"
                if crs.description:
                    text += f" | Mô tả: {crs.description[:240]}"
                hits.append(rag.Hit(text=text, score=round(score, 4), source=(src.url if src else None) or (fac.home_url if fac else None) or DEFAULT_PUBLIC_KB_URL))
    except Exception:
        return []

    hits.sort(key=lambda item: item.score, reverse=True)
    return hits[:top_k]


def _is_english_academic_query(raw_text: str, normalized_plain: str | None = None) -> bool:
    """
    return True only for English academic queries; Vietnamese queries (accented, teencode-restored,
    or unaccented Vietnamese) and pure course codes return False so no translation LLM is invoked.
    """
    if not raw_text or not raw_text.strip():
        return False
    norm = normalized_plain if normalized_plain is not None else normalize_text(raw_text).text
    if re.search(r"[\u00C0-\u1EF9]", raw_text) or re.search(r"[\u00C0-\u1EF9]", norm):
        return False
    folded = rag.fold(raw_text)
    tokens = re.findall(r"[a-z]+", folded)
    if not tokens:
        return False
    alpha_num_tokens = re.findall(r"[a-z0-9]+", folded)
    non_code_words = [
        tok for tok in alpha_num_tokens
        if not re.fullmatch(r"[a-z]{2,5}\d{2,6}", tok) and len(tok) >= 2 and re.search(r"[a-z]", tok)
    ]
    if not non_code_words:
        return False
    en_hits = sum(1 for tok in tokens if tok in _EN_ACADEMIC_CUES)
    vn_hits = sum(1 for tok in tokens if tok in _VN_UNACCENTED_ACADEMIC_TOKENS)
    joined_alpha = " ".join(tokens)
    has_vn_bigram = any(re.search(rf"\b{re.escape(bg)}\b", joined_alpha) for bg in _VN_UNACCENTED_BIGRAMS)
    if has_vn_bigram and en_hits == 0:
        return False
    if vn_hits > en_hits:
        return False
    if en_hits > 0:
        return True
    return False


def _translate_query_to_vietnamese_keywords(
    query: str,
    *,
    client: httpx.Client | None = None,
    user_id: int | None = None,
    normalized_plain: str | None = None,
) -> str:
    """Translate an English academic query into Vietnamese search keywords via vLLM; returns '' on skip/error."""
    if not _is_english_academic_query(query, normalized_plain):
        return ""
    vllm_endpoint = resolve_vllm_endpoint()
    model_name = resolve_llm_model()
    timeout_sec = min(resolve_llm_timeout("academic_rag"), 4.0)
    req_timeout = httpx.Timeout(timeout_sec, connect=min(2.5, timeout_sec))
    payload = {
        "model": model_name,
        "messages": [
            {
                "role": "system",
                "content": (
                    "Translate the university academic question into concise Vietnamese search keywords only. "
                    "Output only the Vietnamese keywords/phrase, with no explanation."
                ),
            },
            {"role": "user", "content": query},
        ],
        "max_tokens": 64,
        "temperature": 0.0,
    }
    started = perf_time.monotonic()
    last_status: int | None = None
    try:
        assert_private_endpoint(vllm_endpoint)
        llm_headers = build_llm_headers()
        post_kwargs: dict[str, Any] = {"json": payload, "timeout": req_timeout}
        if llm_headers:
            post_kwargs["headers"] = llm_headers
        if client is not None:
            response = broker.run(
                lambda: client.post(vllm_endpoint, **post_kwargs),
                user_id=user_id,
            )
        else:
            with httpx.Client(timeout=req_timeout) as temp_client:
                response = broker.run(
                    lambda: temp_client.post(vllm_endpoint, **post_kwargs),
                    user_id=user_id,
                )
        last_status = getattr(response, "status_code", None)
        response.raise_for_status()
        resp_json = response.json()
        translated = resp_json["choices"][0]["message"]["content"].strip()
        try:
            log_ai_call(
                "academic_rag_translate",
                "OK",
                vllm_endpoint,
                model_name,
                query,
                http_status=last_status,
                latency_ms=(perf_time.monotonic() - started) * 1000,
                raw_output=translated,
                usage=resp_json.get("usage") if isinstance(resp_json, dict) else None,
                user_id=user_id,
                source="llm",
            )
        except Exception:
            pass
        return translated
    except Exception as exc:
        try:
            log_ai_call(
                "academic_rag_translate",
                "FALLBACK",
                vllm_endpoint,
                model_name,
                query,
                http_status=last_status,
                latency_ms=(perf_time.monotonic() - started) * 1000,
                user_id=user_id,
                source="rules",
                fallback_reason=f"{type(exc).__name__}: {str(exc)[:160]}",
            )
        except Exception:
            pass
        return ""


ACADEMIC_CROSS_ENCODER_MIN_SCORE = 0.05


def _rank_academic_candidates(
    query: str,
    structured_hits: list[rag.Hit],
    bm25_hits: list[rag.Hit],
    dense_hits: list[rag.Hit],
    *,
    top_k: int,
    is_direct_lookup: bool = False,
    sig_tokens: list[str] | None = None,
) -> list[rag.Hit]:
    """
    build a deduplicated Union (up to top-5 per source, max 15 pairs) and rerank via Multilingual Cross-Encoder.
    falls back to deterministic interleaved priority order when the local Cross-Encoder is unavailable.
    """
    toks = sig_tokens or []
    filtered_bm25 = bm25_hits
    filtered_dense = dense_hits
    if is_direct_lookup and toks:
        filtered_bm25 = [
            h for h in bm25_hits
            if all(tok in _token_set(rag.fold(h.text)) for tok in toks)
        ]
        filtered_dense = [
            h for h in dense_hits
            if h.score >= 0.70 or all(tok in _token_set(rag.fold(h.text)) for tok in toks)
        ]

    per_source = max(top_k, 5)
    max_union = max(15, 3 * top_k)
    union_hits: list[rag.Hit] = []
    seen_texts: set[str] = set()
    for hit_list in (
        structured_hits[:per_source],
        filtered_bm25[:per_source],
        filtered_dense[:per_source],
    ):
        for h in hit_list:
            if h.text in seen_texts:
                continue
            seen_texts.add(h.text)
            union_hits.append(h)
            if len(union_hits) >= max_union:
                break
        if len(union_hits) >= max_union:
            break

    if not union_hits:
        return []

    ce_scores = rag.rerank_academic_pairs(query, [h.text for h in union_hits])
    if ce_scores is not None and len(ce_scores) == len(union_hits):
        ranked = [
            rag.Hit(
                text=h.text,
                score=round(sc, 4),
                source=h.source,
                section=h.section,
            )
            for h, sc in zip(union_hits, ce_scores)
            if is_direct_lookup or sc >= ACADEMIC_CROSS_ENCODER_MIN_SCORE
        ]
        ranked.sort(key=lambda item: item.score, reverse=True)
        return ranked[:top_k]

    # deterministic interleaved fallback without mechanical RRF when Cross-Encoder is unavailable
    interleaved: list[rag.Hit] = []
    seen_fallback: set[str] = set()
    lists = (structured_hits, filtered_bm25, filtered_dense)
    max_len = max((len(lst) for lst in lists), default=0)
    for idx in range(max_len):
        for lst in lists:
            if idx >= len(lst):
                continue
            h = lst[idx]
            if h.text in seen_fallback:
                continue
            seen_fallback.add(h.text)
            interleaved.append(h)
            if len(interleaved) >= top_k:
                return interleaved
    return interleaved[:top_k]


def ask_academic_knowledge_base(
    raw_query: str,
    *,
    top_k: int = 3,
    db: Session | None = None,
    user_id: int | None = None,
    directory: Path | None = None,
    client: httpx.Client | None = None,
) -> dict[str, Any]:
    """
    input: raw_query (str), top_k (int), optional db/user_id for ai error logging, optional httpx client.
    core logic: run hybrid RAG over structured kb_* tables, Okapi BM25, and dense vectors (multilingual-e5-small
                with native EN->VN matching or feature-hash fallback) -> Union (top-5 per source, max 15 pairs)
                -> Multilingual Cross-Encoder reranking -> Llama 3.1 synthesis.
    output: dict with query, normalized_query, answer, citations, and fallback_mode.
    typical flow: hits found -> llm synthesizes grounded Vietnamese answer; llm down -> fallback returns citations.
    """
    started = perf_time.monotonic()
    clean_query = sanitize_prompt(raw_query or "", max_chars=1000)
    normalized_plain = normalize_text(clean_query).text
    normalized_query = _expand_course_abbreviations(normalized_plain)
    if not normalized_query:
        return {
            "query": raw_query,
            "normalized_query": "",
            "answer": "Please enter an academic question.",
            "citations": [],
            "fallback_mode": False,
            "redirect_target": None,
            "redirect_button_label": None,
        }
    if is_scheduling_command(clean_query):
        msg = (
            "It looks like you want to schedule a task. "
            "The Search tab is for looking up events and academic information; "
            "tap 'AI Assistant' to switch to the scheduling assistant."
        )
        return {
            "query": raw_query,
            "normalized_query": normalized_query,
            "answer": msg,
            "message": msg,
            "citations": [],
            "fallback_mode": False,
            "redirect_target": "chat_home",
            "redirect_button_label": "AI Assistant",
        }
    if _is_personal_schedule_query(clean_query):
        return {
            "query": raw_query,
            "normalized_query": normalized_query,
            "answer": (
                "Câu hỏi này thuộc về lịch trình cá nhân của bạn. "
                "Chế độ 'Academic Q&A' chỉ tra cứu thông tin học vụ của trường; "
                "vui lòng chuyển sang chế độ 'My Schedule' ở thanh trên để xem lịch học, lịch thi hoặc khung giờ rảnh của bạn."
            ),
            "citations": [],
            "fallback_mode": False,
            "redirect_target": None,
            "redirect_button_label": None,
        }

    is_english_query = _is_english_academic_query(clean_query, normalized_plain)
    kb_dir = _get_academic_kb_dir(directory)
    e5_active = rag.is_academic_e5_active(ACADEMIC_KB_OWNER_ID, kb_dir)

    # steps 1, 2, 3: expand abbreviations; skip LLM translation when multilingual-e5-small handles cross-lingual dense search
    kb_query = _expand_kb_abbreviations(normalized_query)
    bm25_query = kb_query if kb_query == normalized_query else f"{normalized_query} {kb_query}"
    translated_vi = (
        ""
        if e5_active or not is_english_query
        else _translate_query_to_vietnamese_keywords(
            clean_query,
            client=client,
            user_id=user_id,
            normalized_plain=normalized_plain,
        )
    )
    if translated_vi:
        translated_norm = _expand_course_abbreviations(normalize_text(translated_vi).text)
        if translated_norm:
            kb_query = f"{kb_query} {translated_norm}"
            bm25_query = f"{bm25_query} {translated_norm}"

    pool_k = max(top_k, 5)
    structured_hits = _retrieve_structured_kb_hits(db, kb_query, top_k=pool_k)
    bm25_hits = rag.retrieve_bm25(ACADEMIC_KB_OWNER_ID, bm25_query, k=pool_k, directory=kb_dir)
    dense_query = kb_query if e5_active else bm25_query
    dense_hits = rag.retrieve_dense(
        ACADEMIC_KB_OWNER_ID,
        dense_query,
        k=pool_k,
        directory=kb_dir,
        log_misses=(not bm25_hits and not structured_hits),
    )

    kb_q_fold = rag.fold(kb_query).strip()
    sig_tokens = [
        tok for tok in re.findall(r"\w+", kb_q_fold)
        if len(tok) >= 2 and tok not in _KB_QUERY_STOPWORDS
    ]
    direct_entity_hits = [
        h for h in structured_hits
        if h.score >= 0.90 and h.text.startswith(("Giảng viên:", "Học phần:"))
    ]
    is_direct_lookup = bool(direct_entity_hits) and _is_direct_entity_lookup(kb_q_fold, sig_tokens)
    hits = _rank_academic_candidates(
        clean_query,
        direct_entity_hits if is_direct_lookup else structured_hits,
        bm25_hits,
        dense_hits,
        top_k=top_k,
        is_direct_lookup=is_direct_lookup,
        sig_tokens=sig_tokens,
    )
    citations = [
        {"source": h.source, "text": h.text, "score": round(h.score, 4)}
        for h in hits
    ]
    if not hits:
        return {
            "query": raw_query,
            "normalized_query": normalized_query,
            "answer": "No matching information was found in the academic knowledge base.",
            "citations": [],
            "fallback_mode": False,
        }

    # step 4: pack original question + retrieved chunks into bounded rag prompt
    context_block = _pack_rag_context(hits, MAX_RAG_CONTEXT_CHARS)
    user_prompt = f"Ngữ cảnh học vụ:\n{context_block}\n\nCâu hỏi: {clean_query}"

    vllm_endpoint = resolve_vllm_endpoint()
    model_name = resolve_llm_model()
    timeout_sec = resolve_llm_timeout("academic_rag")

    payload = {
        "model": model_name,
        "messages": [
            {"role": "system", "content": ACADEMIC_RAG_SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
        "max_tokens": 300,
        "temperature": 0.1,
    }

    # steps 5 & 6: dispatch prompt through fifo broker to vllm and read generated answer
    req_timeout = httpx.Timeout(timeout_sec, connect=min(3.0, timeout_sec))
    http = client or httpx.Client(timeout=req_timeout)
    db_err_type = AiErrorType.INFRA_CRASH
    err_category = "INFRA_CRASH"
    err_reason = "llm unavailable"
    raw_output: str | None = None
    last_http_status: int | None = None
    last_usage: dict | None = None

    try:
        assert_private_endpoint(vllm_endpoint)
        llm_headers = build_llm_headers()
        post_kwargs: dict[str, Any] = {"json": payload, "timeout": req_timeout}
        if llm_headers:
            post_kwargs["headers"] = llm_headers
        response = broker.run(
            lambda: http.post(vllm_endpoint, **post_kwargs),
            user_id=user_id,
        )
        last_http_status = getattr(response, "status_code", None)
        response.raise_for_status()
        resp_json = response.json()
        last_usage = resp_json.get("usage") if isinstance(resp_json, dict) else None
        raw_output = resp_json["choices"][0]["message"]["content"].strip()
        if raw_output:
            latency_ms = (perf_time.monotonic() - started) * 1000
            record_latency_ms(latency_ms)
            log_ai_call(
                "academic_rag",
                "OK",
                vllm_endpoint,
                model_name,
                clean_query,
                http_status=last_http_status,
                latency_ms=latency_ms,
                raw_output=raw_output,
                usage=last_usage,
                user_id=user_id,
                source="llm",
            )
            is_refusal = _is_academic_rag_refusal(raw_output)
            if is_refusal and is_direct_lookup:
                # guard against false llm refusal on brief verified direct-entity records
                grounded = direct_entity_hits[:top_k]
                raw_output = "Thông tin tìm thấy trong cơ sở dữ liệu học vụ:\n" + "\n".join(
                    f"- {h.text}" for h in grounded
                )
                citations = [
                    {"source": h.source, "text": h.text, "score": round(h.score, 4)}
                    for h in grounded
                ]
                is_refusal = False
            final_answer = (
                f"{ENGLISH_QUERY_VN_OUTPUT_NOTE}\n\n{raw_output}"
                if is_english_query
                else raw_output
            )
            return {
                "query": raw_query,
                "normalized_query": normalized_query,
                "answer": final_answer,
                "citations": [] if is_refusal else citations,
                "fallback_mode": False,
            }
        db_err_type = AiErrorType.SEMANTIC_FAILURE
        err_category = "SEMANTIC_FAILURE"
        err_reason = "empty llm answer"
    except (httpx.TimeoutException, QueueWaitTimeout) as exc:
        db_err_type = AiErrorType.TIMEOUT
        err_category = "TIMEOUT"
        err_reason = f"{type(exc).__name__}: {str(exc)[:200]}"
    except Exception as exc:
        if isinstance(exc, httpx.HTTPStatusError) and exc.response is not None:
            last_http_status = exc.response.status_code
        db_err_type = AiErrorType.INFRA_CRASH
        err_category = "INFRA_CRASH"
        err_reason = f"{type(exc).__name__}: {str(exc)[:200]}"
    finally:
        if client is None:
            http.close()

    # graceful fallback (agents.md section 8): log failure and return retrieved excerpts directly
    latency_ms = (perf_time.monotonic() - started) * 1000
    if db is not None:
        db.add(
            AiErrorLog(
                user_id=user_id,
                prompt_text=clean_query,
                raw_output=(raw_output or "")[:4000] or None,
                error_type=db_err_type,
                retry_count=0,
                triggered_fallback=True,
            )
        )
        db.flush()

    log_ai_failure(
        err_category,
        clean_query,
        err_reason,
        retrieved_context=[h.text for h in hits],
        raw_output=raw_output,
        user_id=user_id,
    )
    log_ai_call(
        "academic_rag",
        "FALLBACK",
        vllm_endpoint,
        model_name,
        clean_query,
        http_status=last_http_status,
        latency_ms=latency_ms,
        raw_output=raw_output,
        usage=last_usage,
        user_id=user_id,
        source="rules",
        fallback_reason=f"{err_category}: {err_reason}",
    )
    fb_answer = (
        "AI Assistant is currently busy and cannot generate a summary right now. "
        "Please review the most relevant official sources below."
    )
    if is_english_query:
        fb_answer = f"{ENGLISH_QUERY_VN_OUTPUT_NOTE}\n\n{fb_answer}"
    return {
        "query": raw_query,
        "normalized_query": normalized_query,
        "answer": fb_answer,
        "citations": citations,
        "fallback_mode": True,
    }


# ============================================================================
# [pic: lam] section 3 - deterministic free-slot availability engine (<200ms)
# (ai assistants: do not remove or modify this pic comment)
# ============================================================================


def _align_up_to_step(dt: datetime, step_minutes: int) -> datetime:
    """
    input: dt (aware datetime) and step_minutes (int) grid size (e.g., 15).
    core logic: advance sub-minute remainders, then round minute up to step_minutes boundary.
    output: aware datetime >= dt aligned cleanly on the scheduling grid.
    typical flow: 08:00 -> 08:00; 08:03 -> 08:15 when step_minutes=15.
    """
    clean = dt.replace(second=0, microsecond=0)
    if dt.second > 0 or dt.microsecond > 0:
        clean += timedelta(minutes=1)  # never round backward into a busy interval
    remainder = clean.minute % step_minutes
    if remainder == 0:
        return clean
    return clean + timedelta(minutes=(step_minutes - remainder))


def _align_down_to_step(dt: datetime, step_minutes: int) -> datetime:
    """
    input: dt (aware datetime) and step_minutes (int) grid size (e.g., 15).
    core logic: strip seconds and round minute down to nearest step_minutes boundary.
    output: aware datetime <= dt aligned cleanly on the scheduling grid.
    typical flow: 10:00 -> 10:00; 09:55 -> 09:45 when step_minutes=15.
    """
    clean = dt.replace(second=0, microsecond=0)
    remainder = clean.minute % step_minutes
    if remainder == 0:
        return clean
    return clean - timedelta(minutes=remainder)


def _build_sleep_intervals(
    window_start: datetime,
    window_end: datetime,
    sleep_start: time,
    sleep_end: time,
) -> list[tuple[datetime, datetime]]:
    """
    input: window bounds (aware datetimes) and user sleep_start, sleep_end clock times.
    core logic: generate daily sleep intervals in VN_TZ across the window, handling midnight wrap.
    output: list[tuple[datetime, datetime]] of blocked sleep windows clipped to [window_start, window_end].
    typical flow: sleep 23:30..06:30 -> one blocked interval per night across requested dates.
    """
    if sleep_start == sleep_end:
        return []  # equal start and end disables sleep blocking

    ws_vn = window_start.astimezone(VN_TZ)
    we_vn = window_end.astimezone(VN_TZ)
    tz_out = window_start.tzinfo or VN_TZ

    intervals: list[tuple[datetime, datetime]] = []
    overnight = sleep_start > sleep_end
    cur_date = ws_vn.date() - (timedelta(days=1) if overnight else timedelta(days=0))
    end_date = we_vn.date()

    while cur_date <= end_date:
        s_vn = datetime.combine(cur_date, sleep_start, tzinfo=VN_TZ)
        next_date = cur_date + timedelta(days=1) if overnight else cur_date
        e_vn = datetime.combine(next_date, sleep_end, tzinfo=VN_TZ)

        clipped_start = max(s_vn.astimezone(tz_out), window_start)
        clipped_end = min(e_vn.astimezone(tz_out), window_end)
        if clipped_end > clipped_start:
            intervals.append((clipped_start, clipped_end))
        cur_date += timedelta(days=1)

    return intervals


def find_free_slots(
    existing_events: list[EventDomain],
    window_start: datetime,
    window_end: datetime,
    duration_minutes: int,
    *,
    sleep_start: time | None = None,
    sleep_end: time | None = None,
    min_break_minutes: int = 0,
    slot_step_minutes: int = 15,
) -> list[TimeSlot]:
    """
    input: existing_events (list[EventDomain]), aware window bounds, duration_minutes, optional prefs.
    core logic: o(n log n) sort-and-sweep merges busy + sleep intervals, then extracts aligned free gaps.
    output: list[TimeSlot] of zero-overlap free windows each >= duration_minutes.
    typical flow: filter blocking events -> merge overlaps -> sweep gaps -> align 15m grid -> return slots.
    """
    ensure_aware(window_start, "window_start")
    ensure_aware(window_end, "window_end")
    if window_end <= window_start:
        return []  # empty or inverted search window yields no slots
    if duration_minutes <= 0:
        raise ValueError("duration_minutes must be positive")
    if slot_step_minutes <= 0:
        raise ValueError("slot_step_minutes must be positive")

    tz_ref = window_start.tzinfo or VN_TZ
    break_delta = timedelta(minutes=max(0, min_break_minutes))
    busy_intervals: list[tuple[datetime, datetime]] = []

    # collect blocking events (deadlines have blocks_availability false and are skipped)
    for ev in existing_events:
        if not ev.blocks_availability:
            continue
        ev_start = ev.start_time.astimezone(tz_ref) - break_delta
        ev_end = ev.end_time.astimezone(tz_ref) + break_delta
        if ev_end <= window_start or ev_start >= window_end:
            continue  # skip event completely outside search window
        busy_intervals.append((max(ev_start, window_start), min(ev_end, window_end)))

    if sleep_start is not None and sleep_end is not None:
        busy_intervals.extend(
            _build_sleep_intervals(window_start, window_end, sleep_start, sleep_end)
        )

    # sort-and-sweep merge of overlapping or contiguous busy intervals
    busy_intervals.sort(key=lambda item: item[0])
    merged: list[tuple[datetime, datetime]] = []
    for b_start, b_end in busy_intervals:
        if not merged or b_start > merged[-1][1]:
            merged.append((b_start, b_end))
        elif b_end > merged[-1][1]:
            merged[-1] = (merged[-1][0], b_end)

    min_duration = timedelta(minutes=duration_minutes)
    free_slots: list[TimeSlot] = []
    cursor = window_start

    for b_start, b_end in merged:
        if b_start > cursor:
            aligned_start = _align_up_to_step(cursor, slot_step_minutes)
            aligned_end = _align_down_to_step(b_start, slot_step_minutes)
            if aligned_end - aligned_start >= min_duration:
                free_slots.append(TimeSlot(start=aligned_start, end=aligned_end))
        if b_end > cursor:
            cursor = b_end

    # check trailing free gap after the last busy interval up to window_end
    if window_end > cursor:
        aligned_start = _align_up_to_step(cursor, slot_step_minutes)
        aligned_end = _align_down_to_step(window_end, slot_step_minutes)
        if aligned_end - aligned_start >= min_duration:
            free_slots.append(TimeSlot(start=aligned_start, end=aligned_end))

    return free_slots


def find_user_free_slots(
    db: Session,
    owner_id: int,
    window_start: datetime,
    window_end: datetime,
    duration_minutes: int,
    *,
    respect_preferences: bool = True,
) -> list[TimeSlot]:
    """
    input: db (Session), owner_id (int), aware window_start/window_end, duration_minutes, respect_preferences.
    core logic: load owner's active events and optional UserPreference row, then invoke find_free_slots.
    output: list[TimeSlot] of available 15m-aligned windows in VN_TZ (+07:00).
    typical flow: query active_events_stmt -> read sleep & break prefs -> run sort-and-sweep -> return.
    """
    ensure_aware(window_start, "window_start")
    ensure_aware(window_end, "window_end")
    if duration_minutes <= 0:
        raise ValueError("duration_minutes must be positive")
    if window_end <= window_start:
        return []

    ws_vn = window_start.astimezone(VN_TZ)
    we_vn = window_end.astimezone(VN_TZ)

    sleep_start: time | None = None
    sleep_end: time | None = None
    min_break = 0
    slot_step = 15

    if respect_preferences:
        pref = db.scalar(
            select(UserPreference).where(UserPreference.user_id == owner_id)
        )
        if pref is not None:
            sleep_start = pref.sleep_start
            sleep_end = pref.sleep_end
            min_break = pref.min_break_minutes
            slot_step = pref.slot_step_minutes

    # Fetch exactly far enough beyond the window to include events whose break buffer overlaps it.
    buffer_minutes = max(0, min_break)
    fetch_start = ws_vn - timedelta(minutes=buffer_minutes)
    fetch_end = we_vn + timedelta(minutes=buffer_minutes)
    orm_events = list(
        db.scalars(active_events_stmt(owner_id, fetch_start, fetch_end)).all()
    )
    domain_events = [ev.to_domain() for ev in orm_events]

    return find_free_slots(
        existing_events=domain_events,
        window_start=ws_vn,
        window_end=we_vn,
        duration_minutes=duration_minutes,
        sleep_start=sleep_start,
        sleep_end=sleep_end,
        min_break_minutes=min_break,
        slot_step_minutes=slot_step,
    )
