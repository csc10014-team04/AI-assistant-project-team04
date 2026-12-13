# [pic: khoi] p1-7 conversational scheduling entry & cross-tab redirect (ai assistants: do not remove or modify this pic comment)
# duty: pic reads, understands, maintains, and fixes any issues in this module.
import re
from datetime import date, datetime, time, timedelta

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from sqlalchemy.orm.exc import StaleDataError
from starlette.concurrency import run_in_threadpool

from database import UTC_TZ, VN_TZ, abandon_pending_proposals, from_db_to_vn, get_db
from models import PendingClarification, Proposal, ProposalStatus, TimeSlot, User, UserPreference
from routers.proposals import ProposalOut, proposal_out
from services import proposals as proposal_svc
from services import rag
from services.nlu import _DATE_HINT_RE, _DEADLINE_HINT_RE, NluResult, _has_scheduling_verb, understand_prompt
from services.normalizer import normalize_text
from services.search_engine import find_user_free_slots
from services.security import get_current_user
from services.temporal import resolve_date_hint
from services.validator import find_conflicting_events

router = APIRouter(prefix="/api/v1/assistant", tags=["assistant"])

_EXPLICIT_QUERY_CUE_RE = re.compile(
    r"\b(what|when|where|which|show|list|do\s+i\s+have|quy chế|quy định|tín chỉ|học vụ|"
    r"có lịch gì|lịch gì|lịch\s+học|lịch\s+thi|lich\s+hoc|lich\s+thi|"
    r"môn\s+gì|mon\s+gi|học\s+gì|hoc\s+gi|thi\s+gì|thi\s+gi|"
    r"khi nào|khi nao|mấy giờ|ở đâu|xem lịch|tra cứu)\b|\?\s*$",
    re.IGNORECASE,
)
_RESCHEDULE_SHIFT_CUE_RE = re.compile(
    r"\b(later|earlier|another\s+time|different\s+time|other\s+slot|next\s+slot|"
    r"muộn\s+hơn|muon\s+hon|sớm\s+hơn|som\s+hon|giờ\s+khác|gio\s+khac|"
    r"khung\s+giờ\s+khác|khung\s+gio\s+khac|đổi\s+giờ|doi\s+gio|dời|doi)\b",
    re.IGNORECASE,
)
_IMPLICIT_ADJUST_CUE_RE = re.compile(
    r"\b(make\s+it|change\s+(?:it\s+)?to|instead|actually|other\s+(?:day|time|slot)|another\s+(?:day|time|slot)|"
    r"morning|afternoon|evening|night|tonight|tomorrow|today|next\s+\w+|"
    r"on\s+(?:the\s+)?\d{1,2}(?:st|nd|rd|th)?|"
    r"sáng|sang|chiều|chieu|tối|toi|đổi\s+thành|doi\s+thanh|chuyển\s+sang|chuyen\s+sang|"
    r"lúc\s+khác|luc\s+khac|ngày\s+khác|ngay\s+khac|đừng\s+xếp|dung\s+xep|không\s+xếp|khong\s+xep)\b|"
    r"^no\s*,\s*",
    re.IGNORECASE,
)


class UnderstandRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=2000)
    reschedule_proposal_id: int | None = None  # set when the user taps "Reschedule" on a proposal
    target_slot_indices: list[int] | None = None  # optional 0-based indices when rescheduling specific split blocks
    reset_context: bool = False  # set when switching/starting a new chat thread on FE


class FallbackSlotOut(BaseModel):
    start_time: str
    end_time: str
    duration_minutes: int
    score: float | None = None
    reason_tags: list[str] = Field(default_factory=list)


def _build_slot_reason_tags(
    cand: TimeSlot,
    gap: TimeSlot,
    prefer: str | None,
    avoid: str | None,
    daily_busy_minutes: dict[date, int] | None,
    deadline_dt: datetime | None,
    is_top: bool,
) -> list[str]:
    """derive up to 3 plain-language badges from the 35-point scoring criteria."""
    tags: list[str] = []
    if is_top:
        tags.append("Best fit")
    tod_tier = proposal_svc._score(cand, prefer, avoid)
    if prefer and tod_tier == 0.0:
        tags.append(f"Matches {prefer}")
    elif avoid and tod_tier == 3.0:
        tags.append(f"Avoided {avoid}")
    busy = (daily_busy_minutes or {}).get(cand.start.date(), 0)
    if busy <= 180:
        tags.append("Light day")
    elif busy >= 360:
        tags.append("Busy day")
    if deadline_dt is not None and (deadline_dt - cand.end).total_seconds() >= 24 * 3600:
        tags.append("Safe before deadline")
    left_min = max(0.0, (cand.start - gap.start).total_seconds() / 60.0)
    right_min = max(0.0, (gap.end - cand.end).total_seconds() / 60.0)
    if (left_min == 0.0 or left_min >= 60.0) and (right_min == 0.0 or right_min >= 60.0):
        tags.append("Clean fit")
    return tags[:3]


def _slice_fallback_slots(
    raw_slots,
    duration_minutes: int,
    requested_start: str | None = None,
    requested_end: str | None = None,
    limit: int = 20,
    *,
    prefer: str | None = None,
    avoid: str | None = None,
    daily_busy_minutes: dict[date, int] | None = None,
    deadline_dt: datetime | None = None,
    reference_date: date | None = None,
) -> list[FallbackSlotOut]:
    """slice free gaps into duration-matched blocks ranked by the 35-point scorer."""
    dur = max(15, int(duration_minutes or 60))
    dur_td = timedelta(minutes=dur)
    candidate_cap = max(limit * 3, 60)
    candidates: list[tuple[TimeSlot, TimeSlot]] = []

    if requested_start and requested_end:
        try:
            sh, sm = map(int, requested_start.split(":"))
            eh, em = map(int, requested_end.split(":"))
            for slot in raw_slots:
                gs, ge = from_db_to_vn(slot.start), from_db_to_vn(slot.end)
                gap_vn = TimeSlot(gs, ge)
                ws = gs.replace(hour=sh, minute=sm, second=0, microsecond=0)
                we = gs.replace(hour=eh, minute=em, second=0, microsecond=0)
                if we <= ws:
                    we += timedelta(days=1)
                rem = ws.minute % 15
                if rem:
                    ws += timedelta(minutes=15 - rem)
                we -= timedelta(minutes=we.minute % 15)
                if we <= ws:
                    continue
                cur, bound = max(gs, ws), min(ge, we)
                while cur + dur_td <= bound and len(candidates) < candidate_cap:
                    candidates.append((TimeSlot(cur, cur + dur_td), gap_vn))
                    cur += dur_td
        except (ValueError, TypeError):
            candidates = []

    if not candidates:
        for slot in raw_slots:
            gs, ge = from_db_to_vn(slot.start), from_db_to_vn(slot.end)
            gap_vn = TimeSlot(gs, ge)
            cur = gs
            while cur + dur_td <= ge and len(candidates) < candidate_cap:
                candidates.append((TimeSlot(cur, cur + dur_td), gap_vn))
                cur += dur_td

    scored: list[tuple[float, TimeSlot, TimeSlot]] = []
    for cand, parent_gap in candidates:
        val = proposal_svc.score_candidate_35(
            cand,
            parent_gap,
            prefer,
            avoid,
            daily_busy_minutes=daily_busy_minutes,
            deadline_dt=deadline_dt,
            reference_date=reference_date,
        )
        if val > 0.0:
            scored.append((val, cand, parent_gap))

    scored.sort(key=lambda item: (-item[0], item[1].start.timestamp()))
    return [
        FallbackSlotOut(
            start_time=cand.start.isoformat(),
            end_time=cand.end.isoformat(),
            duration_minutes=dur,
            score=round(val, 2),
            reason_tags=_build_slot_reason_tags(
                cand, parent_gap, prefer, avoid, daily_busy_minutes, deadline_dt, is_top=(idx == 0)
            ),
        )
        for idx, (val, cand, parent_gap) in enumerate(scored[:limit])
    ]


_MAX_CLASHES_SHOWN = 3
_MAX_CLASH_DAYS = 14


_WEEKDAY_TOKEN_RE = re.compile(
    r"\b(?:"
    r"thứ\s*(?:2|hai)|monday|mon|"
    r"thứ\s*(?:3|ba)|tuesday|tues|tue|"
    r"thứ\s*(?:4|tư)|wednesday|wed|"
    r"thứ\s*(?:5|năm)|thursday|thurs|thur|thu|"
    r"thứ\s*(?:6|sáu)|friday|fri|"
    r"thứ\s*(?:7|bảy)|saturday|sat|"
    r"chủ\s*nhật|sunday|sun"
    r")\b",
    re.IGNORECASE,
)
_WEEKDAY_CANON = {
    "2": "MON", "hai": "MON", "monday": "MON", "mon": "MON",
    "3": "TUE", "ba": "TUE", "tuesday": "TUE", "tues": "TUE", "tue": "TUE",
    "4": "WED", "tư": "WED", "wednesday": "WED", "wed": "WED",
    "5": "THU", "năm": "THU", "thursday": "THU", "thurs": "THU", "thur": "THU", "thu": "THU",
    "6": "FRI", "sáu": "FRI", "friday": "FRI", "fri": "FRI",
    "7": "SAT", "bảy": "SAT", "saturday": "SAT", "sat": "SAT",
    "chủ nhật": "SUN", "sunday": "SUN", "sun": "SUN",
}


def _distinct_weekday_mentions(raw_prompt: str) -> list[str]:
    """return ordered distinct canonical weekdays mentioned outside deadline clauses."""
    without_deadline = _DEADLINE_HINT_RE.sub(" ", raw_prompt)
    normalized = normalize_text(without_deadline).text.lower()
    seen: list[str] = []
    for match in _WEEKDAY_TOKEN_RE.finditer(normalized):
        tok = re.sub(r"\s+", " ", match.group(0)).strip()
        tok = re.sub(r"^thứ\s+", "", tok)
        canon = _WEEKDAY_CANON.get(tok)
        if canon and canon not in seen:
            seen.append(canon)
    return seen


def _upsert_pending_clarification(db: Session, user_id: int, context_data: dict) -> PendingClarification:
    """save or update multi-turn clarification state without failing on concurrent inserts."""
    now_naive = datetime.now(UTC_TZ).replace(tzinfo=None)
    try:
        with db.begin_nested():
            existing = db.get(PendingClarification, user_id)
            if existing is None:
                existing = PendingClarification(user_id=user_id, context_json=context_data)
                db.add(existing)
            else:
                existing.context_json = context_data
                existing.created_at = now_naive
            db.flush()
            return existing
    except IntegrityError:
        with db.begin_nested():
            existing = db.get(PendingClarification, user_id)
            if existing is None:
                raise
            existing.context_json = context_data
            existing.created_at = now_naive
            db.flush()
            return existing


def _delete_pending_clarification(db: Session, user_id: int) -> None:
    """delete multi-turn clarification state safely even if another request removed it first."""
    try:
        with db.begin_nested():
            existing = db.get(PendingClarification, user_id)
            if existing is not None:
                db.delete(existing)
                db.flush()
    except StaleDataError:
        pass  # another concurrent request already removed the pending row


def _describe_clashes(db: Session, owner_id: int, nlu: NluResult, now: datetime) -> str:
    """name the calendar entries occupying the requested clock range; empty text when none do."""
    if not nlu.requested_start or not nlu.requested_end:
        return ""
    now_vn = now.astimezone(VN_TZ)
    first = max(nlu.window_start or now_vn.date(), now_vn.date())
    last = min(nlu.window_end or first + timedelta(days=6), first + timedelta(days=_MAX_CLASH_DAYS - 1))
    start_clock, end_clock = time.fromisoformat(nlu.requested_start), time.fromisoformat(nlu.requested_end)
    wanted: list[TimeSlot] = []
    day = first
    while day <= last:
        start = datetime.combine(day, start_clock, tzinfo=VN_TZ)
        end = datetime.combine(day, end_clock, tzinfo=VN_TZ)
        if end <= start:
            end += timedelta(days=1)
        if end > now_vn:
            wanted.append(TimeSlot(start, end))
        day += timedelta(days=1)
    clashes = sorted(find_conflicting_events(db, owner_id, wanted), key=lambda e: e.start_time)
    if not clashes:
        return ""
    shown = []
    for event in clashes[:_MAX_CLASHES_SHOWN]:
        start, end = event.start_time.astimezone(VN_TZ), event.end_time.astimezone(VN_TZ)
        shown.append(f"'{event.title}' ({start:%d/%m %H:%M}-{end:%H:%M})")
    more = f" and {len(clashes) - len(shown)} more" if len(clashes) > len(shown) else ""
    return f" That time overlaps {', '.join(shown)}{more}."


class UnderstandResponse(BaseModel):
    nlu: NluResult
    abandoned_proposals: int
    message: str | None = None
    proposal: ProposalOut | None = None  # set when a free slot was found; the chat renders Accept / Reject / Reschedule
    # candidate free slots returned when fallback_mode=True so the mobile UI can open the manual slot picker immediately
    available_slots: list[FallbackSlotOut] = Field(default_factory=list)
    # optional ui navigation metadata so kivy ChatBubble can render a one-tap redirect button
    redirect_target: str | None = None
    redirect_button_label: str | None = None


@router.post("/understand", response_model=UnderstandResponse)
def understand(
    body: UnderstandRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> UnderstandResponse:
    """
    input: authenticated user's free-text prompt (optionally a reschedule follow-up).
    core logic: a new root prompt abandons the user's pending proposals (AGENTS.md section 4), then NLU runs;
                if user asks a schedule/academic question in the AI scheduling chat, return a redirect notice
                pointing to 'search_home'; AI failures are logged and returned as fallback_mode=True along with
                deterministic available_slots so the mobile UI can open the manual slot picker immediately.
    output: extracted intent/entities, optional available_slots, optional redirect_target/redirect_button_label.
    """
    parent = None
    abandoned = 0
    now = datetime.now(UTC_TZ)
    pending = db.get(PendingClarification, current_user.id)
    context = None

    if pending is not None:
        created_at = pending.created_at
        if created_at.tzinfo is None:
            created_at = created_at.replace(tzinfo=UTC_TZ)

        if now - created_at <= timedelta(minutes=10):
            context = pending.context_json
        else:
            _delete_pending_clarification(db, current_user.id)
            pending = None

    if body.reset_context:
        if pending is not None:
            _delete_pending_clarification(db, current_user.id)
            pending = None
        context = None

    prompt_lower = body.prompt.strip().lower()

    is_cancel = bool(
        re.fullmatch(
            r"(cancel|never mind|nevermind|stop|huy|huỷ|hủy|thôi|bỏ qua)[.!]?",
            prompt_lower,
        )
    )

    is_new_topic = bool(
        re.search(
            r"\b(delete|remove|what|when|show|find|check|"
            r"graduation|credits|regulations|lecturer|prerequisite|"
            r"xóa|xoá|xem|tra cứu|có lịch gì|lịch gì|"
            r"quy chế|quy định|tín chỉ|học vụ|tốt nghiệp|giảng viên)\b|"
            r"\b(xếp|xep|sắp xếp|sap xep|đặt|dat|lên|len)\s+"
            r"(?:lịch|lich|(?:giúp|giup|cho)\s+(?:mình|minh|tôi|toi))\b|"
            r"^(?:please\s+|i\s+want\s+to\s+|can\s+you\s+)?(?:schedule|plan|book)\b",
            prompt_lower,
        )
    )

    if body.reschedule_proposal_id is not None:
        try:
            parent = proposal_svc.get_proposal(
                db, current_user.id, body.reschedule_proposal_id
            )
        except proposal_svc.ProposalError as exc:
            raise HTTPException(exc.status_code, exc.detail) from exc

        if parent.status != ProposalStatus.PROPOSED:
            raise HTTPException(409, f"proposal is already {parent.status.value}")

        same_reschedule_ctx = (
            context is not None
            and context.get("reschedule_proposal_id") == body.reschedule_proposal_id
            and not is_cancel
            and not is_new_topic
        )
        if not same_reschedule_ctx:
            if pending is not None:
                db.delete(pending)
                db.flush()
                pending = None
            context = None

    if is_cancel:
        if pending is not None:
            db.delete(pending)
            db.flush()
            pending = None
        context = None

    elif context is not None and not is_new_topic:
        if parent is None:
            reschedule_pid = context.get("reschedule_proposal_id")
            if reschedule_pid is not None:
                try:
                    cand_parent = proposal_svc.get_proposal(db, current_user.id, int(reschedule_pid))
                    if cand_parent.status == ProposalStatus.PROPOSED:
                        parent = cand_parent
                except proposal_svc.ProposalError:
                    parent = None

        original_prompt = context["original_prompt"]
        if context.get("requested_start") and context.get("requested_end") and not context.get("title"):
            combined_prompt = f"Schedule {body.prompt.strip()} {original_prompt}"
        else:
            combined_prompt = f"{original_prompt} {body.prompt.strip()}".strip()

        eff_targets = body.target_slot_indices if body.target_slot_indices is not None else context.get("target_slot_indices")
        eff_parent_dur = parent.task.duration_minutes if parent is not None else context.get("duration_minutes")
        if parent is not None and eff_targets:
            t_slots, l_slots = proposal_svc._resolve_split_reschedule_targets(
                proposal_svc._slots_of(parent), eff_targets
            )
            if l_slots:
                eff_parent_dur = sum(s.duration_minutes() for s in t_slots)
        result = understand_prompt(
            combined_prompt,
            now,
            db=db,
            user_id=current_user.id,
            parent_title=(parent.task.title if parent is not None else context.get("title")),
            parent_duration=eff_parent_dur,
        )

        if result.requested_start is None and context.get("requested_start"):
            result.requested_start = context["requested_start"]
        if result.requested_end is None and context.get("requested_end"):
            result.requested_end = context["requested_end"]
        if result.duration_minutes is None and context.get("duration_minutes") is not None:
            result.duration_minutes = context["duration_minutes"]
        if not result.title and context.get("title"):
            result.title = context["title"]

        if context.get("window_start") and (result.window_start is None or result.date_assumed):
            result.window_start = date.fromisoformat(context["window_start"])
            if context.get("window_end"):
                result.window_end = date.fromisoformat(context["window_end"])
            result.date_assumed = False

        if result.intent == "unknown" and (context.get("intent") in {"schedule_task", "reschedule"} or result.title):
            ctx_intent = context.get("intent")
            result.intent = ctx_intent if ctx_intent in {"schedule_task", "reschedule"} else "schedule_task"

        if result.intent == "schedule_task" and not result.title and parent is None:
            result.needs_clarification = True
            result.clarification_question = (
                result.clarification_question or "What activity would you like to schedule?"
            )
        elif result.intent in {"schedule_task", "reschedule"} and result.duration_minutes is None and parent is None:
            result.needs_clarification = True
            result.clarification_question = (
                result.clarification_question or "How long would you like to spend on this activity?"
            )
        elif result.intent in {"schedule_task", "reschedule"} and result.duration_minutes is not None and (result.title or parent is not None) and not result.date_assumed:
            result.needs_clarification = False
            result.clarification_question = None

    else:
        if pending is not None:
            _delete_pending_clarification(db, current_user.id)
            pending = None
        context = None

    if context is None and not is_cancel:
        eff_parent_dur = parent.task.duration_minutes if parent is not None else None
        if parent is not None and body.target_slot_indices:
            t_slots, l_slots = proposal_svc._resolve_split_reschedule_targets(
                proposal_svc._slots_of(parent), body.target_slot_indices
            )
            if l_slots:
                eff_parent_dur = sum(s.duration_minutes() for s in t_slots)
        result = understand_prompt(
            body.prompt,
            now,
            db=db,
            user_id=current_user.id,
            parent_title=parent.task.title if parent is not None else None,
            parent_duration=eff_parent_dur,
        )

    if is_cancel:
        result = NluResult(
            intent="unknown",
            title=None,
            needs_clarification=False,
            clarification_question=None,
            fallback_mode=False,
            source="rules",
        )
        message = "Clarification cancelled."
    else:
        message = None

    # the chat only creates schedules: deleting, or moving an event without the Reschedule button, happens elsewhere
    existing_event_request = None
    # a scheduling verb wins: the keyword rules also read the name "Huy" or "chuyển đổi số" as delete / move
    if not is_cancel and parent is None and not _has_scheduling_verb(prompt_lower):
        if result.intent == "delete_event":
            existing_event_request = "delete"
        elif result.intent == "reschedule" and context is None:
            existing_event_request = "move"
    if existing_event_request:
        result.needs_clarification, result.clarification_question = False, None
        result.fallback_mode = False

    should_save_clarification = bool(
        not is_cancel
        and result.needs_clarification
        and (
            (result.intent == "unknown" and result.requested_start and result.requested_end)
            or result.intent in {"schedule_task", "reschedule"}
        )
    )
    if should_save_clarification:
        base_prompt = context["original_prompt"] if context is not None else body.prompt
        if result.date_assumed and result.clarification_question:
            base_prompt = re.sub(r"\s+", " ", _DATE_HINT_RE.sub(" ", base_prompt)).strip()
        context_data = {
            "original_prompt": base_prompt,
            "intent": result.intent,
            "title": result.title,
            "requested_start": result.requested_start,
            "requested_end": result.requested_end,
            "duration_minutes": result.duration_minutes,
            "window_start": (
                None if result.date_assumed else (result.window_start.isoformat() if result.window_start else None)
            ),
            "window_end": (
                None if result.date_assumed else (result.window_end.isoformat() if result.window_end else None)
            ),
            "reschedule_proposal_id": (
                body.reschedule_proposal_id
                if body.reschedule_proposal_id is not None
                else (context.get("reschedule_proposal_id") if context is not None else None)
            ),
            "target_slot_indices": (
                body.target_slot_indices
                if body.target_slot_indices is not None
                else (context.get("target_slot_indices") if context is not None else None)
            ),
        }

        pending = _upsert_pending_clarification(db, current_user.id, context_data)

    elif pending is not None:
        _delete_pending_clarification(db, current_user.id)
        pending = None

    if (
        parent is not None
        and not is_cancel
        and (
            result.intent == "unknown"
            or (result.intent == "query_schedule" and not _EXPLICIT_QUERY_CUE_RE.search(body.prompt))
        )
    ):
        has_date_cue = result.date_hint is not None or bool(_DATE_HINT_RE.search(body.prompt))
        title_changed = bool(
            result.title
            and result.title.strip().lower() != (parent.task.title or "").strip().lower()
        )
        if (
            result.preferred_time_of_day is not None
            or result.avoid_time_of_day is not None
            or result.requested_start is not None
            or result.requested_end is not None
            or result.duration_minutes is not None
            or has_date_cue
            or title_changed
            or bool(_RESCHEDULE_SHIFT_CUE_RE.search(body.prompt))
        ):
            result.intent = "reschedule"
            if result.date_hint is None:
                m = _DATE_HINT_RE.search(body.prompt)
                if m:
                    result.date_hint = m.group(0)
            if result.window_start is None and result.date_hint is not None:
                win = resolve_date_hint(result.date_hint, now)
                result.window_start, result.window_end = win.start, win.end
                result.date_assumed = win.assumed

    proposal = None
    if not is_cancel:
        message = None
    available_slots: list[FallbackSlotOut] = []

    has_active_proposal = (
        parent is None
        and db.scalar(
            select(Proposal.id)
            .where(Proposal.owner_id == current_user.id, Proposal.status == ProposalStatus.PROPOSED)
            .limit(1)
        )
        is not None
    )
    implicit_adjustment_notice = False
    if (
        parent is None
        and has_active_proposal
        and not is_cancel
        and not body.reset_context
        and not existing_event_request
        and not result.needs_clarification
        and result.intent in {"query_schedule", "unknown", "reschedule"}
        and not _EXPLICIT_QUERY_CUE_RE.search(body.prompt)
        and (
            result.date_hint is not None
            or result.requested_start is not None
            or result.preferred_time_of_day is not None
            or result.avoid_time_of_day is not None
            or result.duration_minutes is not None
            or bool(_IMPLICIT_ADJUST_CUE_RE.search(body.prompt))
            or bool(_DATE_HINT_RE.search(body.prompt))
        )
    ):
        # keep the active proposal intact when user sends a short follow-up adjustment without tapping Reschedule
        result.intent = "unknown"
        result.needs_clarification = False
        result.clarification_question = None
        result.fallback_mode = False
        if pending is not None:
            _delete_pending_clarification(db, current_user.id)
            pending = None
        implicit_adjustment_notice = True
        message = (
            "Your current proposal is still active. "
            "Tap 'Reschedule' on the proposal card to adjust its date, time, or duration."
        )

    should_abandon_active = bool(
        parent is None
        and not implicit_adjustment_notice
        and (
            body.reset_context
            or is_cancel
            or (result.intent == "schedule_task" and not existing_event_request)
        )
    )
    if should_abandon_active:
        abandoned = abandon_pending_proposals(db, current_user.id)

    if implicit_adjustment_notice:
        pass
    elif existing_event_request:
        message = (
            f"I can't {existing_event_request} an existing event from this chat. "
            "Tap 'Search' to find it, or open it in the Calendar tab, to edit or delete it."
        )
    elif result.fallback_mode and result.needs_clarification:
        # missing title or duration in offline rule-based mode: ask clarification before opening manual picker
        available_slots = []
    elif result.fallback_mode:
        should_offer_manual_picker = bool(
            result.intent in {"schedule_task", "reschedule"}
            or parent is not None
            or result.duration_minutes is not None
            or result.requested_start is not None
        )
        if should_offer_manual_picker:
            waited_in_line = "QueueWaitTimeout" in (result.fallback_reason or "")
            dur = result.duration_minutes or 60
            pref = db.scalar(select(UserPreference).where(UserPreference.user_id == current_user.id))
            max_block = pref.max_block_minutes if pref else 180
            if dur > max_block:
                effective_target_slots = (
                    body.target_slot_indices
                    if body.target_slot_indices is not None
                    else (context.get("target_slot_indices") if context is not None else None)
                )
                created = proposal_svc.create_proposal(
                    db,
                    current_user.id,
                    result,
                    body.prompt,
                    now,
                    parent,
                    target_slot_indices=effective_target_slots,
                )
                if created is not None:
                    if parent is not None:
                        parent.status = ProposalStatus.RESCHEDULED
                    db.flush()
                    proposal = proposal_out(created)
                    available_slots = []
                    message = (
                        "AI Assistant is busy. Created a deterministic split proposal respecting your focus limit "
                        "- tap 'Reschedule' to adjust individual slots."
                    )
            if proposal is None:
                message = (
                    "AI Assistant is serving another request. Switching to manual slot selection."
                    if waited_in_line
                    else "AI Assistant is currently busy. Switching to manual slot selection."
                )
                now_vn = now.astimezone(VN_TZ)
                start_date = result.window_start or now_vn.date()
                end_date = result.window_end or (start_date + timedelta(days=6))
                if end_date < start_date:
                    end_date = start_date
                ws_vn = max(datetime.combine(start_date, time(0, 0), tzinfo=VN_TZ), now_vn)
                we_vn = datetime.combine(end_date, time(23, 59), tzinfo=VN_TZ)
                if we_vn > ws_vn:
                    raw_slots = find_user_free_slots(
                        db=db,
                        owner_id=current_user.id,
                        window_start=ws_vn,
                        window_end=we_vn,
                        duration_minutes=dur,
                        respect_preferences=True,
                    )
                    daily_busy = proposal_svc._compute_daily_busy_minutes(db, current_user.id, ws_vn, we_vn)
                    deadline_dt = (
                        datetime.combine(result.deadline, time(23, 59, 59), tzinfo=VN_TZ)
                        if result.deadline is not None
                        else None
                    )
                    available_slots = _slice_fallback_slots(
                        raw_slots,
                        dur,
                        requested_start=result.requested_start,
                        requested_end=result.requested_end,
                        limit=20,
                        prefer=result.preferred_time_of_day,
                        avoid=result.avoid_time_of_day,
                        daily_busy_minutes=daily_busy,
                        deadline_dt=deadline_dt,
                        reference_date=start_date,
                    )
        elif result.intent == "unknown":
            result.fallback_mode = False
            message = (
                "I can help schedule tasks and study sessions. "
                "Please tell me what activity you want to schedule, its duration, and when."
            )
        else:
            message = "AI Assistant is currently busy."
    elif not result.needs_clarification and (
        result.intent == "schedule_task" or (parent is not None and result.intent == "reschedule")
    ):
        effective_target_slots = (
            body.target_slot_indices
            if body.target_slot_indices is not None
            else (context.get("target_slot_indices") if context is not None else None)
        )
        created = proposal_svc.create_proposal(
            db,
            current_user.id,
            result,
            body.prompt,
            now,
            parent,
            target_slot_indices=effective_target_slots,
        )
        if created is None:
            message = (
                "No suitable free slot was found in this time range."
                f"{_describe_clashes(db, current_user.id, result, now)} Please try another time or date."
            )
        else:
            if parent is not None:
                parent.status = ProposalStatus.RESCHEDULED
            db.flush()
            proposal = proposal_out(created)
            if parent is None and len(_distinct_weekday_mentions(body.prompt)) > 1:
                message = (
                    "Here is a suggested time slot for one matching day. "
                    "Note: chat schedules one session per proposal, so remaining days were not created yet; "
                    "please schedule them separately or add recurring classes in Calendar."
                )
            else:
                message = "Here is a suggested time slot. Please confirm or adjust it."
    db.commit()

    redirect_target: str | None = None
    redirect_button_label: str | None = None
    is_reschedule_followup = parent is not None and not _EXPLICIT_QUERY_CUE_RE.search(body.prompt)
    if result.intent == "query_schedule" and proposal is None and not is_reschedule_followup:  # a calendar / academic question belongs in the search tab
        message = (
            "It looks like you want to search your schedule or ask an academic question. "
            "The AI Assistant tab is for scheduling tasks; tap 'Search' to switch to the Search tab."
        )
        redirect_target = "search_home"
        redirect_button_label = "Search"
    elif existing_event_request:
        redirect_target = "search_home"
        redirect_button_label = "Search"
    elif is_reschedule_followup and proposal is None and not result.fallback_mode and message is None:
        message = (
            "Please tell me what day or time you prefer for rescheduling "
            "(for example: 'tomorrow afternoon' or 'after 3pm')."
        )

    return UnderstandResponse(
        nlu=result,
        abandoned_proposals=abandoned,
        message=message,
        proposal=proposal,
        available_slots=available_slots,
        redirect_target=redirect_target,
        redirect_button_label=redirect_button_label,
    )


@router.post("/reset")
def reset_assistant_context(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> dict[str, int | str]:
    """clear multi-turn clarification state and abandon waiting proposals when user starts a new chat."""
    _delete_pending_clarification(db, current_user.id)
    abandoned = abandon_pending_proposals(db, current_user.id)
    db.commit()
    return {"status": "ok", "abandoned_proposals": abandoned}


MAX_UPLOAD_BYTES = 10 * 1024 * 1024

