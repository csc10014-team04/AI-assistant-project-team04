# [pic: lam] p1-8, p2-4 & p2-5 proposal lifecycle, slot scoring, task splitting & priority queue (ai assistants: do not remove or modify this pic comment)
# duty: pic reads, understands, maintains, and fixes any issues in this module.
from dataclasses import dataclass
from datetime import date, datetime, time, timedelta
import re
from typing import Any, cast

from sqlalchemy import select, update
from sqlalchemy.engine import CursorResult
from sqlalchemy.orm import Session

from database import VN_TZ, active_events_stmt, from_db_to_vn, round_up_to_15m, to_db_utc
from models import (
    Event,
    EventKind,
    EventSource,
    PrioritySource,
    Proposal,
    ProposalStatus,
    Reminder,
    Task,
    TaskStatus,
    TimeSlot,
    UserPreference,
    ensure_aware,
)
from services.nlu import NluResult
from services.search_engine import _build_sleep_intervals, find_user_free_slots
from services.validator import check_hard_conflict, find_conflicting_events

DEFAULT_REMINDER_OFFSET_MIN = 30
DEFAULT_WINDOW_DAYS = 7  # when the user gave no date, search one week ahead
STEP = timedelta(minutes=15)
MIN_BLOCK_MIN = 30  # smallest piece a split task may be cut into
MAX_PIECES = 6  # a task split into more pieces than this is not a useful schedule
PAST_TOLERANCE = timedelta(minutes=15)  # a block that started a few minutes ago may still be accepted
# preferred / avoided part of the day, as [start_hour, end_hour) in Vietnam time
TIME_OF_DAY = {"morning": (6, 12), "afternoon": (12, 18), "evening": (18, 23)}


class ProposalError(Exception):
    """business-rule failure; the router maps `status_code` to the HTTP response."""

    def __init__(self, status_code: int, detail: str):
        super().__init__(detail)
        self.status_code, self.detail = status_code, detail


@dataclass
class ConfirmResult:
    proposal: Proposal
    events: list[Event]
    reminders: list[Reminder]


def _slots_of(proposal: Proposal) -> list[TimeSlot]:
    """main block + any blocks stored in extra_slots_json (task splitting storage rule)."""
    slots = [TimeSlot(from_db_to_vn(proposal.start_time), from_db_to_vn(proposal.end_time))]
    for extra in proposal.extra_slots_json or []:
        slots.append(TimeSlot(datetime.fromisoformat(extra["start_time"]), datetime.fromisoformat(extra["end_time"])))
    return slots


def _search_window(nlu: NluResult, now_vn: datetime, fallback_start: date | None = None) -> tuple[datetime, datetime]:
    """convert the NLU date window into aware datetimes; never search the past."""
    if fallback_start is not None and (nlu.window_start is None or nlu.date_assumed):
        start_day = fallback_start
        end_day = fallback_start + timedelta(days=DEFAULT_WINDOW_DAYS - 1)
    else:
        start_day = nlu.window_start or fallback_start or now_vn.date()
        end_day = nlu.window_end or (start_day + timedelta(days=DEFAULT_WINDOW_DAYS - 1))
    ws = datetime.combine(start_day, time(0), tzinfo=VN_TZ)
    we = datetime.combine(end_day + timedelta(days=1), time(0), tzinfo=VN_TZ)
    return max(ws, round_up_to_15m(now_vn)), we


def _score(candidate: TimeSlot, prefer: str | None, avoid: str | None) -> float:
    """lower is better: preferred part of day < normal waking hours < early/late < avoided part of day."""
    hour = candidate.start.hour
    if prefer in TIME_OF_DAY:
        a, b = TIME_OF_DAY[prefer]
        same_day = candidate.end.date() == candidate.start.date()
        if a <= hour < b and same_day and candidate.end.hour * 60 + candidate.end.minute <= b * 60:
            return 0.0
    if avoid in TIME_OF_DAY:
        a, b = TIME_OF_DAY[avoid]
        midnight = candidate.start.replace(hour=0, minute=0, second=0, microsecond=0)
        # any overlap counts: a 17:30-19:00 block is not "outside the evening"
        if candidate.start < midnight + timedelta(hours=b) and candidate.end > midnight + timedelta(hours=a):
            return 3.0
    return 1.0 if 8 <= hour < 21 else 2.0


def _compute_daily_busy_minutes(
    db: Session,
    owner_id: int,
    window_start: datetime,
    window_end: datetime,
) -> dict[date, int]:
    """sum busy minutes per VN local date from active availability-blocking events."""
    day_floor = window_start.replace(hour=0, minute=0, second=0, microsecond=0)
    rows = db.scalars(active_events_stmt(owner_id, day_floor, window_end)).all()
    daily: dict[date, int] = {}
    for ev in rows:
        if ev.kind == EventKind.DEADLINE:
            continue
        ev_start = max(from_db_to_vn(ev.start_time), day_floor)
        ev_end = min(from_db_to_vn(ev.end_time), window_end)
        if ev_end <= ev_start:
            continue
        cur_day = ev_start.date()
        last_day = ev_end.date()
        while cur_day <= last_day:
            day_start = datetime.combine(cur_day, time(0, 0), tzinfo=VN_TZ)
            day_end = day_start + timedelta(days=1)
            seg_start = max(ev_start, day_start)
            seg_end = min(ev_end, day_end)
            if seg_end > seg_start:
                mins = int((seg_end - seg_start).total_seconds() // 60)
                daily[cur_day] = daily.get(cur_day, 0) + mins
            cur_day += timedelta(days=1)
    return daily


def score_candidate_35(
    candidate: TimeSlot,
    gap: TimeSlot,
    prefer: str | None,
    avoid: str | None,
    *,
    daily_busy_minutes: dict[date, int] | None = None,
    deadline_dt: datetime | None = None,
    reference_date: date | None = None,
    earliness_decay_per_day: float = 0.5,
) -> float:
    """score a free-slot candidate on the 35-point rubric with an earliness tie-breaker."""
    if deadline_dt is not None and candidate.end > deadline_dt:
        return 0.0

    # base = G_overlap (10) + G_deadline (10) for non-overlapping, before-deadline candidates
    base = 20.0

    tod_tier = _score(candidate, prefer, avoid)
    if tod_tier == 3.0:
        i_pref = 0.0
    elif tod_tier == 0.0:
        i_pref = 1.0
    elif prefer is not None:
        i_pref = 0.2 if tod_tier == 1.0 else 0.1
    elif tod_tier == 1.0:
        i_pref = 1.0
    else:
        i_pref = 0.5

    busy = (daily_busy_minutes or {}).get(candidate.start.date(), 0)
    s1_balance = 5.0 * i_pref * max(0.0, 1.0 - busy / 480.0)

    if deadline_dt is not None:
        margin_h = max(0.0, (deadline_dt - candidate.end).total_seconds() / 3600.0)
        s2_margin = 5.0 * min(1.0, margin_h / 24.0)
    else:
        s2_margin = 5.0

    left_min = max(0.0, (candidate.start - gap.start).total_seconds() / 60.0)
    right_min = max(0.0, (gap.end - candidate.end).total_seconds() / 60.0)
    left_clean = left_min == 0.0 or left_min >= 60.0
    right_clean = right_min == 0.0 or right_min >= 60.0
    s4_packing = 5.0 if (left_clean and right_clean) else (3.5 if (left_clean or right_clean) else 2.5)

    # slight daily decay keeps light weekday slots ahead of empty weekend days
    day_offset = max(0, (candidate.start.date() - reference_date).days) if reference_date is not None else 0
    return base + s1_balance + s2_margin + s4_packing - (earliness_decay_per_day * day_offset)


def _parse_hhmm_minutes(hhmm: str) -> int:
    h_str, m_str = hhmm.split(":")
    return int(h_str) * 60 + int(m_str)


def _pick_slot(
    gaps: list[TimeSlot],
    duration: int,
    prefer: str | None,
    avoid: str | None,
    excluded: list[TimeSlot],
    want_start: str | None = None,
    want_end: str | None = None,
    *,
    daily_busy_minutes: dict[date, int] | None = None,
    deadline_dt: datetime | None = None,
    reference_date: date | None = None,
) -> TimeSlot | None:
    """Find the highest-scoring duration-long block on the 35-point rubric."""
    explicit = want_start is not None or want_end is not None
    if explicit and (want_start is None or want_end is None):
        return None
    ws_min = _parse_hhmm_minutes(want_start) if want_start is not None else 0
    we_min = _parse_hhmm_minutes(want_end) if want_end is not None else 0

    best: tuple[float, float, float, TimeSlot] | None = None
    length = timedelta(minutes=duration)

    for gap in gaps:
        start = gap.start
        while start + length <= gap.end:
            cand = TimeSlot(start, start + length)

            if explicit:
                cand_start_min = cand.start.hour * 60 + cand.start.minute
                cand_end_min = cand.end.hour * 60 + cand.end.minute
                if cand.end.date() == cand.start.date() and we_min > ws_min:
                    within_window = cand_start_min >= ws_min and cand_end_min <= we_min
                else:
                    within_window = (
                        f"{cand.start:%H:%M}" == want_start
                        and f"{cand.end:%H:%M}" == want_end
                    )
                if not within_window:
                    start += STEP
                    continue

            if not any(cand.overlaps(x) for x in excluded):
                rank_score = score_candidate_35(
                    cand,
                    gap,
                    prefer,
                    avoid,
                    daily_busy_minutes=daily_busy_minutes,
                    deadline_dt=deadline_dt,
                    reference_date=reference_date,
                )
                if rank_score <= 0.0:
                    start += STEP
                    continue
                exact_bonus = 1.0 if (explicit and f"{cand.start:%H:%M}" == want_start) else 0.0
                key = (exact_bonus, rank_score, -cand.start.timestamp())
                if best is None or key > best[:3]:
                    best = (*key, cand)

            start += STEP

    return best[3] if best else None


def _clip_gaps_to_clock_window(gaps: list[TimeSlot], want_start: str, want_end: str) -> list[TimeSlot]:
    """clip free gaps to a requested daily clock range [want_start, want_end]."""
    sh, sm = map(int, want_start.split(":"))
    eh, em = map(int, want_end.split(":"))
    clipped: list[TimeSlot] = []
    for gap in gaps:
        day = gap.start.date()
        end_day = gap.end.date()
        while day <= end_day:
            ws = datetime.combine(day, time(sh, sm), tzinfo=gap.start.tzinfo)
            we = datetime.combine(day, time(eh, em), tzinfo=gap.start.tzinfo)
            if we <= ws:
                we += timedelta(days=1)
            cs, ce = max(gap.start, ws), min(gap.end, we)
            if ce > cs:
                clipped.append(TimeSlot(cs, ce))
            day += timedelta(days=1)
    return clipped


def _subtract(gaps: list[TimeSlot], excluded: list[TimeSlot]) -> list[TimeSlot]:
    """cut every excluded interval out of the free gaps (used to avoid previously rejected blocks)."""
    out = list(gaps)
    for ex in excluded:
        nxt: list[TimeSlot] = []
        for g in out:
            if not g.overlaps(ex):
                nxt.append(g)
                continue
            if g.start < ex.start:
                nxt.append(TimeSlot(g.start, ex.start))
            if ex.end < g.end:
                nxt.append(TimeSlot(ex.end, g.end))
        out = nxt
    return out


def split_task(
    gaps: list[TimeSlot],
    remaining: int,
    cap: int,
    min_block: int = MIN_BLOCK_MIN,
    depth: int = 0,
    *,
    min_break: int = 0,
    slot_step: int = 15,
) -> list[TimeSlot] | None:
    """
    recursive task splitting (P2-4): when no single free gap can hold the task or duration > cap,
    cut it into smaller pieces separated by at least `min_break` minutes (aligned up to `slot_step`).
    """
    if remaining <= 0:
        return []
    if depth >= MAX_PIECES:
        return None
    best: tuple[int, int] | None = None  # (piece minutes, gap index)
    for i, gap in enumerate(gaps):
        room = gap.duration_minutes() // 15 * 15
        size = min(remaining, cap, room)
        left = remaining - size
        if 0 < left < min_block and size - (min_block - left) >= min_block:
            size -= min_block - left  # leave a usable last piece instead of a sliver
        if size >= min(min_block, remaining) and (
            best is None or size > best[0] or (size == best[0] and gap.start < gaps[best[1]].start)
        ):
            best = (size, i)
    if best is None:
        return None
    size, i = best
    gap = gaps[i]
    piece = TimeSlot(gap.start, gap.start + timedelta(minutes=size))
    step = max(1, slot_step)
    break_step = ((min_break + step - 1) // step) * step if min_break > 0 else 0  # keep grid alignment
    if break_step > 0:
        break_td = timedelta(minutes=break_step)
        rest = _subtract(gaps, [TimeSlot(piece.start - break_td, piece.end + break_td)])
    else:
        rest = gaps[:i] + [TimeSlot(piece.end, gap.end)] + gaps[i + 1 :]
    tail = split_task(rest, remaining - size, cap, min_block, depth + 1, min_break=min_break, slot_step=slot_step)
    if tail is None:
        return None
    return sorted([piece, *tail], key=lambda t: t.start)


def _ancestor_slots(db: Session, owner_id: int, proposal: Proposal) -> list[TimeSlot]:
    """slots of the proposal and of every proposal it was rescheduled from (all rejected by the user)."""
    out: list[TimeSlot] = []
    current: Proposal | None = proposal
    seen: set[int] = set()
    while current is not None and current.id not in seen:
        seen.add(current.id)
        out.extend(_slots_of(current))
        current = (
            db.scalar(select(Proposal).where(Proposal.id == current.parent_id, Proposal.owner_id == owner_id))
            if current.parent_id
            else None
        )
    return out


def _resolve_split_reschedule_targets(
    parent_slots: list[TimeSlot],
    target_slot_indices: list[int] | None,
) -> tuple[list[TimeSlot], list[TimeSlot]]:
    """split parent_slots into (to_reschedule, locked_to_keep); empty locked list means full reschedule."""
    if len(parent_slots) <= 1 or not target_slot_indices:
        return parent_slots, []
    valid_indices = {idx for idx in target_slot_indices if 0 <= idx < len(parent_slots)}
    if not valid_indices or len(valid_indices) == len(parent_slots):
        return parent_slots, []
    target_slots = [parent_slots[i] for i in sorted(valid_indices)]
    locked_slots = [parent_slots[i] for i in range(len(parent_slots)) if i not in valid_indices]
    return target_slots, locked_slots


def _filter_ancestor_excluded(
    ancestor_slots: list[TimeSlot],
    nlu: NluResult,
    window_start: datetime,
    window_end: datetime,
) -> list[TimeSlot]:
    """drop refused ancestor slots that match an explicit clock range so users can reclaim a prior slot."""
    if nlu.requested_start is None or nlu.requested_end is None:
        return list(ancestor_slots)
    try:
        sh, sm = map(int, nlu.requested_start.split(":"))
        eh, em = map(int, nlu.requested_end.split(":"))
    except (ValueError, AttributeError):
        return list(ancestor_slots)

    explicit_windows: list[TimeSlot] = []
    day = window_start.astimezone(VN_TZ).date()
    end_day = window_end.astimezone(VN_TZ).date()
    while day <= end_day:
        ws = datetime.combine(day, time(sh, sm), tzinfo=VN_TZ)
        we = datetime.combine(day, time(eh, em), tzinfo=VN_TZ)
        if we <= ws:
            we += timedelta(days=1)
        explicit_windows.append(TimeSlot(ws, we))
        day += timedelta(days=1)

    return [
        ex for ex in ancestor_slots
        if not any(ex.overlaps(win) for win in explicit_windows)
    ]


def get_proposal(db: Session, owner_id: int, proposal_id: int) -> Proposal:
    """owner-scoped lookup (anti-IDOR): another user's id behaves exactly like a missing one."""
    proposal = db.scalar(select(Proposal).where(Proposal.id == proposal_id, Proposal.owner_id == owner_id))
    if proposal is None:
        raise ProposalError(404, "proposal not found")
    return proposal


def _require_live_task(proposal: Proposal) -> None:
    """a proposal of a soft-deleted task can no longer be used to book or reschedule anything."""
    if proposal.task.deleted_at is not None:
        raise ProposalError(404, "task was deleted")


def _is_past(start: datetime, now: datetime | None = None) -> bool:
    """true when an aware start time lies further back than the tolerance."""
    ref = _to_vn_aware(now) if now is not None else datetime.now(VN_TZ)
    return start < ref - PAST_TOLERANCE


def list_pending_proposals(db: Session, owner_id: int) -> list[Proposal]:
    """suggestions still waiting for an answer, earliest first; stale ones and deleted tasks are left out."""
    return list(db.scalars(
        select(Proposal)
        .join(Task, Task.id == Proposal.task_id)
        .where(
            Proposal.owner_id == owner_id,
            Task.owner_id == owner_id,
            Task.deleted_at.is_(None),
            Proposal.status == ProposalStatus.PROPOSED,
            Proposal.start_time >= to_db_utc(datetime.now(VN_TZ) - PAST_TOLERANCE),
        )
        .order_by(Proposal.start_time, Proposal.id)
    ).all())


def create_proposal(
    db: Session,
    owner_id: int,
    nlu: NluResult,
    prompt: str,
    now: datetime,
    parent: Proposal | None = None,
    task: Task | None = None,
    extra_excluded: list[TimeSlot] | None = None,
    target_slot_indices: list[int] | None = None,
) -> Proposal | None:
    """
    input: validated NLU result, the raw prompt, current time, optional parent proposal being rescheduled,
           optional existing `task` (batch scheduling) and slots already promised to other tasks.
    core logic: find free gaps in the NLU window (respecting sleep/break preferences), choose the best block for
                the requested part of the day, skip blocks of the parent chain, then store a PROPOSED row.
                The AI never writes to `events` - only a proposal is created.
    output: the new Proposal, or None when no free block exists in the window.
    """
    ensure_aware(now, "now")
    now_vn = now.astimezone(VN_TZ)
    if parent is not None:  # inherit the task context from the proposal being rescheduled
        _require_live_task(parent)
        parent_title = (parent.task.title or "").strip()
        new_title = re.sub(r"[\x00-\x1f\x7f]+", " ", (nlu.title or "")).strip()[:255]
        title_changed = bool(new_title and new_title.lower() != parent_title.lower())
        duration_changed = bool(
            nlu.duration_minutes is not None and nlu.duration_minutes != parent.task.duration_minutes
        )
        time_change_requested = bool(
            nlu.requested_start is not None
            or nlu.requested_end is not None
            or nlu.preferred_time_of_day is not None
            or nlu.avoid_time_of_day is not None
            or nlu.date_hint is not None
            or (nlu.window_start is not None and not nlu.date_assumed)
            or duration_changed
        )
        if title_changed and not time_change_requested:
            # user changed only the title during reschedule; preserve the existing suggested slot
            updated_task = Task(
                owner_id=owner_id,
                title=new_title,
                duration_minutes=parent.task.duration_minutes,
                priority=parent.task.priority,
                priority_source=parent.task.priority_source,
                status=TaskStatus.PENDING,
                is_queued=False,
            )
            db.add(updated_task)
            db.flush()
            kept_proposal = Proposal(
                owner_id=owner_id,
                task_id=updated_task.id,
                parent_id=parent.id,
                start_time=parent.start_time,
                end_time=parent.end_time,
                extra_slots_json=parent.extra_slots_json,
                rationale=f"Updated activity title to '{new_title}', keeping the previously suggested slot.",
                source_prompt=prompt[:2000],
                status=ProposalStatus.PROPOSED,
            )
            db.add(kept_proposal)
            db.flush()
            return kept_proposal
        locked_slots: list[TimeSlot] = []
        parent_slots = _slots_of(parent)
        target_slots, locked_slots = _resolve_split_reschedule_targets(parent_slots, target_slot_indices)
        if title_changed or duration_changed or locked_slots:
            task = None
            title = new_title or parent_title
            if locked_slots:
                duration = nlu.duration_minutes or sum(s.duration_minutes() for s in target_slots)
            else:
                duration = nlu.duration_minutes or parent.task.duration_minutes
        else:
            task = parent.task
            title, duration = task.title, task.duration_minutes
        raw_ancestor_excluded = _ancestor_slots(db, owner_id, parent)
        fallback_start = from_db_to_vn(target_slots[0].start).date()
    elif task is not None:  # an existing pending task (priority queue)
        title, duration = task.title, task.duration_minutes
        locked_slots, raw_ancestor_excluded, fallback_start = [], [], None
    else:
        title = (nlu.title or "Task").strip()[:255]
        duration = nlu.duration_minutes or 60
        locked_slots, raw_ancestor_excluded, fallback_start = [], [], None

    if duration <= 0:
        raise ProposalError(422, "duration_minutes must be positive")

    window_start, window_end = _search_window(nlu, now_vn, fallback_start)
    pref = db.scalar(select(UserPreference).where(UserPreference.user_id == owner_id))
    cap = pref.max_block_minutes if pref else 180  # longest continuous work block the user accepts
    min_break = pref.min_break_minutes if pref else 0
    slot_step = pref.slot_step_minutes if pref else 15
    requested_duration = duration
    if slot_step > 1 and duration % slot_step != 0:
        duration = min(720, ((duration + slot_step - 1) // slot_step) * slot_step)

    ancestor_excluded = _filter_ancestor_excluded(raw_ancestor_excluded, nlu, window_start, window_end)
    break_td = timedelta(minutes=min_break)
    locked_buffers = [
        TimeSlot(lk.start - break_td, lk.end + break_td) if min_break > 0 else lk
        for lk in locked_slots
    ]
    excluded = ancestor_excluded + locked_buffers + list(extra_excluded or [])

    # One calendar scan supplies gaps for both continuous placement and task splitting.
    gap_floor = min(duration, MIN_BLOCK_MIN)
    gaps = find_user_free_slots(db, owner_id, window_start, window_end, gap_floor)
    daily_busy = _compute_daily_busy_minutes(db, owner_id, window_start, window_end)
    deadline_dt = datetime.combine(nlu.deadline, time(23, 59, 59), tzinfo=VN_TZ) if nlu.deadline is not None else None
    ref_date = window_start.date()
    usable_gaps = _subtract(gaps, excluded)
    pieces: list[TimeSlot] | None = None
    explicit_clock = (
        nlu.requested_start is not None
        or nlu.requested_end is not None
    )

    if explicit_clock:
        if nlu.requested_start is None or nlu.requested_end is None:
            return None
        if duration <= cap:
            chosen = _pick_slot(
                usable_gaps,
                duration,
                nlu.preferred_time_of_day,
                nlu.avoid_time_of_day,
                [],
                want_start=nlu.requested_start,
                want_end=nlu.requested_end,
                daily_busy_minutes=daily_busy,
                deadline_dt=deadline_dt,
                reference_date=ref_date,
            )
            pieces = [chosen] if chosen else None
        if pieces is None:
            clipped_gaps = _clip_gaps_to_clock_window(usable_gaps, nlu.requested_start, nlu.requested_end)
            if clipped_gaps:
                pieces = split_task(clipped_gaps, duration, cap, min_break=min_break, slot_step=slot_step)
    else:
        if duration <= cap:
            chosen = _pick_slot(
                usable_gaps,
                duration,
                nlu.preferred_time_of_day,
                nlu.avoid_time_of_day,
                [],
                daily_busy_minutes=daily_busy,
                deadline_dt=deadline_dt,
                reference_date=ref_date,
            )
            pieces = [chosen] if chosen else None

        if pieces is None:
            pieces = split_task(usable_gaps, duration, cap, min_break=min_break, slot_step=slot_step)
    if not pieces:
        return None
    final_pieces = sorted(locked_slots + pieces, key=lambda s: s.start)
    chosen = final_pieces[0]
    extra = [{"start_time": p.start.isoformat(), "end_time": p.end.isoformat()} for p in final_pieces[1:]] or None
    total_duration = sum(p.duration_minutes() for p in final_pieces)

    if task is None:
        task = Task(
            owner_id=owner_id,
            title=title,
            duration_minutes=total_duration,
            priority=nlu.priority or 3,
            priority_source=PrioritySource.AI if nlu.priority else PrioritySource.DEFAULT,
            status=TaskStatus.PENDING,
            is_queued=False,
        )
        db.add(task)
        db.flush()

    bullets: list[str] = []
    if locked_slots:
        kept_str = ", ".join(f"{s.start:%H:%M}-{s.end:%H:%M}" for s in locked_slots)
        moved_str = ", ".join(f"{s.start:%H:%M}-{s.end:%H:%M} ({s.start:%d/%m})" for s in pieces)
        bullets.append(f"- Kept: {kept_str}")
        bullets.append(f"- Rescheduled: {moved_str}")
        if duration != requested_duration:
            bullets.append(f"- Duration rounded: {requested_duration}m -> {duration}m ({slot_step}m grid)")
    else:
        if extra:
            split_reason = (
                f"{cap}m max/block, {min_break}m break as set in Scheduling Preferences."
                if duration > cap
                else "no single gap long enough"
            )
            bullets.append(f"- Split into {len(final_pieces)} blocks ({split_reason})")
        if duration != requested_duration:
            bullets.append(f"- Duration rounded: {requested_duration}m -> {duration}m ({slot_step}m grid)")
        if parent is None and nlu.date_assumed:
            bullets.append("- Date window: next 7 days (no date given)")
        if extra:
            bullets.append("- Conflict-free: avoids classes & sleep hours")
        else:
            bullets.append(
                f"- Slot: {chosen.start:%H:%M}-{chosen.end:%H:%M} ({chosen.start:%d/%m}), avoids classes & sleep"
            )
    rationale = "\n".join(bullets)
    proposal = Proposal(
        owner_id=owner_id,
        task_id=task.id,
        parent_id=parent.id if parent else None,
        start_time=to_db_utc(chosen.start),
        end_time=to_db_utc(chosen.end),
        extra_slots_json=extra,
        rationale=rationale,
        source_prompt=prompt[:2000],
        status=ProposalStatus.PROPOSED,
    )
    db.add(proposal)
    db.flush()
    return proposal


def _validate_slots_against_calendar(db: Session, owner_id: int, slots: list[TimeSlot]) -> None:
    """raise ProposalError(409) when any slot overlaps a hard or busy calendar event."""
    clash = find_conflicting_events(db, owner_id, slots)
    if clash:
        raise ProposalError(409, f"time slot conflicts with: {', '.join(sorted({e.title for e in clash}))}")


def _sanitize_proposal_title(title: str) -> str:
    clean = re.sub(r"[\x00-\x1f\x7f]+", " ", title).strip()
    if not clean or len(clean) > 255:
        raise ProposalError(422, "title must be 1..255 characters")
    return clean


def _to_vn_aware(dt: datetime) -> datetime:
    return dt.replace(tzinfo=VN_TZ) if dt.tzinfo is None else dt.astimezone(VN_TZ)


def update_proposal(
    db: Session,
    owner_id: int,
    proposal_id: int,
    title: str | None = None,
    duration_minutes: int | None = None,
    start_time: datetime | None = None,
    end_time: datetime | None = None,
    now: datetime | None = None,
) -> Proposal:
    """directly edit a PROPOSED proposal's title, duration, and/or time window with sanitization and conflict check."""
    proposal = get_proposal(db, owner_id, proposal_id)
    if proposal.status != ProposalStatus.PROPOSED:
        raise ProposalError(409, f"proposal is already {proposal.status.value}")
    _require_live_task(proposal)
    if title is None and duration_minutes is None and start_time is None and end_time is None:
        return proposal

    if title is not None:
        proposal.task.title = _sanitize_proposal_title(title)

    if start_time is not None or end_time is not None or duration_minutes is not None:
        new_start = _to_vn_aware(start_time) if start_time is not None else from_db_to_vn(proposal.start_time)
        if end_time is not None:
            new_end = _to_vn_aware(end_time)
        elif duration_minutes is not None:
            new_end = new_start + timedelta(minutes=duration_minutes)
        else:
            new_end = new_start + timedelta(minutes=proposal.task.duration_minutes)

        actual_dur = int((new_end - new_start).total_seconds() // 60)
        if new_end <= new_start or not (15 <= actual_dur <= 720):
            raise ProposalError(422, "invalid proposal time range (must be 15..720 minutes)")
        if start_time is not None and _is_past(new_start, now=now):
            raise ProposalError(422, "start time must not be in the past")
        if proposal.task.deadline is not None:
            deadline_end = datetime.combine(proposal.task.deadline, time(23, 59, 59), tzinfo=VN_TZ)
            if new_end > deadline_end:
                raise ProposalError(
                    422,
                    f"end time must not exceed task deadline ({proposal.task.deadline.isoformat()})",
                )

        kept_extra = _slots_of(proposal)[1:] if proposal.extra_slots_json else []
        if kept_extra:
            new_slot = TimeSlot(new_start, new_end)
            if any(new_slot.overlaps(extra_slot) for extra_slot in kept_extra):
                raise ProposalError(409, "adjusted slot overlaps another block of this split proposal")

        _validate_slots_against_calendar(db, owner_id, [TimeSlot(new_start, new_end)])
        proposal.start_time = to_db_utc(new_start)
        proposal.end_time = to_db_utc(new_end)
        if kept_extra:
            proposal.task.duration_minutes = actual_dur + sum(s.duration_minutes() for s in kept_extra)
        else:
            proposal.extra_slots_json = None
            proposal.task.duration_minutes = actual_dur
        proposal.rationale = f"Manually adjusted to {new_start:%H:%M}-{new_end:%H:%M} on {new_start:%d/%m}."

    db.flush()
    return proposal


def request_proposal_slot(
    db: Session,
    owner_id: int,
    proposal_id: int,
    start_time: datetime,
    end_time: datetime,
    title: str | None = None,
    now: datetime | None = None,
    target_slot_indices: list[int] | None = None,
) -> Proposal:
    """validate a user-requested replacement slot against calendar & sleep hours and emit a new proposal."""
    parent = get_proposal(db, owner_id, proposal_id)
    if parent.status != ProposalStatus.PROPOSED:
        raise ProposalError(409, f"proposal is already {parent.status.value}")
    _require_live_task(parent)

    new_start = _to_vn_aware(start_time)
    new_end = _to_vn_aware(end_time)
    actual_dur = int((new_end - new_start).total_seconds() // 60)
    if new_end <= new_start or not (15 <= actual_dur <= 720):
        raise ProposalError(422, "invalid proposal time range (must be 15..720 minutes)")
    if _is_past(new_start, now=now):
        raise ProposalError(422, "start time must not be in the past")
    if parent.task.deadline is not None:
        deadline_end = datetime.combine(parent.task.deadline, time(23, 59, 59), tzinfo=VN_TZ)
        if new_end > deadline_end:
            raise ProposalError(
                422,
                f"end time must not exceed task deadline ({parent.task.deadline.isoformat()})",
            )

    req_slot = TimeSlot(new_start, new_end)
    _validate_slots_against_calendar(db, owner_id, [req_slot])

    parent_slots = _slots_of(parent)
    _, locked_slots = _resolve_split_reschedule_targets(parent_slots, target_slot_indices)
    if any(req_slot.overlaps(lk) for lk in locked_slots):
        raise ProposalError(409, "requested slot overlaps a kept block of the same proposal")

    final_pieces = sorted(locked_slots + [req_slot], key=lambda s: s.start)
    chosen = final_pieces[0]
    extra = [{"start_time": p.start.isoformat(), "end_time": p.end.isoformat()} for p in final_pieces[1:]] or None
    total_dur = sum(p.duration_minutes() for p in final_pieces)

    parent_title = (parent.task.title or "").strip()
    clean_title = _sanitize_proposal_title(title) if title is not None else parent_title
    if clean_title.lower() != parent_title.lower() or total_dur != parent.task.duration_minutes:
        task = Task(
            owner_id=owner_id,
            title=clean_title,
            duration_minutes=total_dur,
            priority=parent.task.priority,
            priority_source=parent.task.priority_source,
            status=TaskStatus.PENDING,
            is_queued=False,
            deadline=parent.task.deadline,
        )
        db.add(task)
        db.flush()
    else:
        task = parent.task

    pref = db.scalar(select(UserPreference).where(UserPreference.user_id == owner_id))
    overlaps_sleep = False
    if pref is not None and pref.sleep_start is not None and pref.sleep_end is not None:
        sleep_intervals = _build_sleep_intervals(
            new_start - timedelta(days=1),
            new_end + timedelta(days=1),
            pref.sleep_start,
            pref.sleep_end,
        )
        overlaps_sleep = any(iv[0] < req_slot.end and iv[1] > req_slot.start for iv in sleep_intervals)

    if locked_slots:
        kept_str = ", ".join(f"{s.start:%H:%M}-{s.end:%H:%M}" for s in locked_slots)
        rationale = (
            f"Kept {kept_str}; moved selected block to {new_start:%H:%M}-{new_end:%H:%M} on {new_start:%d/%m}."
        )
    elif overlaps_sleep:
        rationale = (
            f"Requested slot {new_start:%H:%M}-{new_end:%H:%M} on {new_start:%d/%m} "
            "has no calendar conflicts (note: overlaps your configured sleep hours)."
        )
    else:
        rationale = (
            f"Requested slot {new_start:%H:%M}-{new_end:%H:%M} on {new_start:%d/%m} "
            "is free with no conflicts, avoiding classes and sleep hours."
        )

    parent.status = ProposalStatus.RESCHEDULED
    child = Proposal(
        owner_id=owner_id,
        task_id=task.id,
        parent_id=parent.id,
        start_time=to_db_utc(chosen.start),
        end_time=to_db_utc(chosen.end),
        extra_slots_json=extra,
        rationale=rationale,
        source_prompt=f"Requested slot {new_start.isoformat()}..{new_end.isoformat()}",
        status=ProposalStatus.PROPOSED,
    )
    db.add(child)
    db.flush()
    return child


def unsplit_proposal(
    db: Session,
    owner_id: int,
    proposal_id: int,
    now: datetime | None = None,
) -> Proposal:
    """merge a multi-block split proposal into 1 continuous block per user override without changing max_block_minutes."""
    proposal = get_proposal(db, owner_id, proposal_id)
    if proposal.status != ProposalStatus.PROPOSED:
        raise ProposalError(409, f"proposal is already {proposal.status.value}")
    _require_live_task(proposal)
    if not proposal.extra_slots_json:
        raise ProposalError(400, "proposal is already a single continuous block")

    slots = _slots_of(proposal)
    total_duration = sum(s.duration_minutes() for s in slots)
    if total_duration <= 0 or total_duration > 720:
        raise ProposalError(400, "total duration exceeds 12 hours; cannot merge into 1 continuous block")

    pref = db.scalar(select(UserPreference).where(UserPreference.user_id == owner_id))
    cap = pref.max_block_minutes if pref else 180
    slot_step = pref.slot_step_minutes if pref else 15
    if slot_step > 1 and total_duration % slot_step != 0:
        total_duration = min(720, ((total_duration + slot_step - 1) // slot_step) * slot_step)

    now_vn = _to_vn_aware(now) if now is not None else datetime.now(VN_TZ)
    first_day = slots[0].start.date()
    window_start = max(round_up_to_15m(now_vn), datetime.combine(first_day, time(0, 0), tzinfo=VN_TZ))
    window_end = datetime.combine(first_day + timedelta(days=DEFAULT_WINDOW_DAYS), time(0, 0), tzinfo=VN_TZ)
    if window_end <= window_start:
        window_end = window_start + timedelta(days=DEFAULT_WINDOW_DAYS)
    deadline_dt: datetime | None = None
    if proposal.task.deadline is not None:
        deadline_dt = datetime.combine(proposal.task.deadline, time(23, 59, 59), tzinfo=VN_TZ)
        window_end = min(window_end, deadline_dt)
        if window_end <= window_start:
            raise ProposalError(
                409,
                f"no continuous {total_duration}-minute slot fits before task deadline ({proposal.task.deadline.isoformat()})",
            )

    gaps = find_user_free_slots(db, owner_id, window_start, window_end, total_duration, respect_preferences=True)
    daily_busy = _compute_daily_busy_minutes(db, owner_id, window_start, window_end)
    chosen = _pick_slot(
        gaps,
        total_duration,
        prefer=None,
        avoid=None,
        excluded=[],
        daily_busy_minutes=daily_busy,
        reference_date=first_day,
        deadline_dt=deadline_dt,
    )
    if chosen is None:
        raise ProposalError(
            409,
            f"no continuous {total_duration}-minute free slot found avoiding classes and sleep hours",
        )

    proposal.status = ProposalStatus.RESCHEDULED
    rationale = "\n".join([
        f"- Kept as 1 continuous block ({total_duration}m) per your override (normal limit: {cap}m)",
        f"- Slot: {chosen.start:%H:%M}-{chosen.end:%H:%M} ({chosen.start:%d/%m}), avoids classes & sleep",
    ])
    child = Proposal(
        owner_id=owner_id,
        task_id=proposal.task_id,
        parent_id=proposal.id,
        start_time=to_db_utc(chosen.start),
        end_time=to_db_utc(chosen.end),
        extra_slots_json=None,
        rationale=rationale,
        source_prompt=proposal.source_prompt,
        status=ProposalStatus.PROPOSED,
    )
    db.add(child)
    db.flush()
    return child


def _create_events(
    db: Session, owner_id: int, task: Task, slots: list[TimeSlot], source: EventSource, proposal_id: int | None
) -> tuple[list[Event], list[Reminder]]:
    """validate every block against the user's calendar, then insert Event + default Reminder rows."""
    _validate_slots_against_calendar(db, owner_id, slots)
    events, reminders = [], []
    for slot in slots:
        event = Event(
            owner_id=owner_id,
            task_id=task.id,
            proposal_id=proposal_id,
            title=task.title,
            kind=EventKind.TASK,
            source=source,
            start_time=to_db_utc(slot.start),
            end_time=to_db_utc(slot.end),
            is_hard=False,
            priority=task.priority,
        )
        db.add(event)
        db.flush()
        reminder = Reminder(owner_id=owner_id, event_id=event.id, offset_minutes=DEFAULT_REMINDER_OFFSET_MIN)
        db.add(reminder)
        events.append(event)
        reminders.append(reminder)
    db.flush()
    return events, reminders


def confirm_proposal(db: Session, owner_id: int, proposal_id: int, now: datetime | None = None) -> ConfirmResult:
    """PROPOSED -> CONFIRMED: atomically claim PROPOSED status, re-run conflict check, then create events."""
    claimed = cast(
        CursorResult[Any],
        db.execute(
            update(Proposal)
            .where(
                Proposal.id == proposal_id,
                Proposal.owner_id == owner_id,
                Proposal.status == ProposalStatus.PROPOSED,
            )
            .values(status=ProposalStatus.CONFIRMED)
        ),
    )
    proposal = get_proposal(db, owner_id, proposal_id)
    if claimed.rowcount != 1:
        raise ProposalError(409, f"proposal is already {proposal.status.value}")
    db.refresh(proposal)
    _require_live_task(proposal)  # raising rolls the claim above back
    if _is_past(_slots_of(proposal)[0].start, now=now):
        raise ProposalError(409, "the proposed time is already in the past")
    events, reminders = _create_events(
        db, owner_id, proposal.task, _slots_of(proposal), EventSource.AI_CREATED, proposal.id
    )
    proposal.task.status = TaskStatus.SCHEDULED
    db.flush()
    return ConfirmResult(proposal, events, reminders)


def reject_proposal(db: Session, owner_id: int, proposal_id: int) -> Proposal:
    """PROPOSED -> REJECTED atomically. Nothing is written to the calendar."""
    claimed = cast(
        CursorResult[Any],
        db.execute(
            update(Proposal)
            .where(
                Proposal.id == proposal_id,
                Proposal.owner_id == owner_id,
                Proposal.status == ProposalStatus.PROPOSED,
            )
            .values(status=ProposalStatus.REJECTED)
        ),
    )
    proposal = get_proposal(db, owner_id, proposal_id)
    if claimed.rowcount != 1:
        raise ProposalError(409, f"proposal is already {proposal.status.value}")
    db.refresh(proposal)
    db.flush()
    return proposal


def create_manual_event(
    db: Session, owner_id: int, title: str, duration_minutes: int, slot_start: datetime, slot_end: datetime,
    now: datetime | None = None,
) -> ConfirmResult:
    """
    manual fallback picker: the user picked a free gap themselves (no AI involved), so the proposal is created
    already CONFIRMED and its event is stored with source MANUAL. The task is placed at the start of the gap.
    """
    for label, value in (("slot_start", slot_start), ("slot_end", slot_end)):
        if value.tzinfo is None or value.utcoffset() is None:
            raise ProposalError(422, f"{label} must be timezone-aware")
    clean_title = title.strip()[:255]
    if not clean_title:
        raise ProposalError(422, "title must not be blank")
    if duration_minutes <= 0:
        raise ProposalError(422, "duration_minutes must be positive")

    start = slot_start.astimezone(VN_TZ).replace(second=0, microsecond=0)
    gap_end = slot_end.astimezone(VN_TZ)
    if start.minute % 15 != 0:
        raise ProposalError(422, "slot_start must be on the 15-minute grid")
    if _is_past(start, now=now):
        raise ProposalError(422, "slot_start must not be in the past")
    end = start + timedelta(minutes=duration_minutes)
    if end > gap_end:
        raise ProposalError(422, "the chosen slot is shorter than the task duration")
    task = Task(
        owner_id=owner_id, title=clean_title, duration_minutes=duration_minutes,
        priority=3, priority_source=PrioritySource.DEFAULT, status=TaskStatus.SCHEDULED,
        is_queued=False,
    )
    db.add(task)
    db.flush()
    proposal = Proposal(
        owner_id=owner_id, task_id=task.id, start_time=to_db_utc(start), end_time=to_db_utc(end),
        rationale="Manually selected by user.", source_prompt=None, status=ProposalStatus.CONFIRMED,
    )
    db.add(proposal)
    db.flush()
    events, reminders = _create_events(db, owner_id, task, [TimeSlot(start, end)], EventSource.MANUAL, proposal.id)
    return ConfirmResult(proposal, events, reminders)


# ---------------------------------------------------------------------------------------------
# priority queue (P2-5) and edge-case handling for a batch of pending tasks (P2-4)
# ---------------------------------------------------------------------------------------------
PRIORITY_LABEL = {1: "high", 2: "medium", 3: "low"}


def sort_queue(tasks: list[Task]) -> list[Task]:
    """Input: task rows. Output: stable priority + EDF deadline order. Edge Cases: missing deadlines or naive timestamps."""
    def sort_key(task: Task) -> tuple[int, bool, date, bool, datetime, int]:
        """Input: one task. Output: comparable queue key. Edge Cases: optional deadline and database-naive timestamps."""
        created = from_db_to_vn(task.created_at) if task.created_at is not None else None
        fallback = datetime.max.replace(tzinfo=VN_TZ)
        return (
            task.priority,
            task.deadline is None,
            task.deadline or date.max,
            created is None,
            created or fallback,
            task.id or 0,
        )

    return sorted(tasks, key=sort_key)


@dataclass
class BatchResult:
    proposals: list[Proposal]
    unscheduled: list[tuple[Task, str]]  # (task, reason) dropped because no time is left


def schedule_pending_tasks(
    db: Session, owner_id: int, now: datetime, window_start: date | None = None, window_end: date | None = None
) -> BatchResult:
    """
    allocate time to every PENDING task of the user, highest priority first. A task gets the earliest good
    block (or a split) that does not overlap the classes, the sleep time or blocks already promised to a
    more important task of this batch. Tasks that no longer fit are returned as `unscheduled` with a reason
    instead of silently disappearing: the low-priority items are the ones dropped, never the urgent ones.
    """
    pending = db.scalars(
        select(Task).where(
            Task.owner_id == owner_id,
            Task.deleted_at.is_(None),
            Task.status == TaskStatus.PENDING,
            Task.is_queued.is_(True),
        )
    ).all()
    waiting = {
        pid for (pid,) in db.execute(
            select(Proposal.task_id).where(Proposal.owner_id == owner_id, Proposal.status == ProposalStatus.PROPOSED)
        )
    }
    # keep rejected queued tasks schedulable on later AUTO-SCHEDULE ALL rounds; only skip active PROPOSED drafts
    queue = sort_queue([t for t in pending if t.id not in waiting])
    pref = db.scalar(select(UserPreference).where(UserPreference.user_id == owner_id))
    min_break = pref.min_break_minutes if pref else 0
    step = max(1, pref.slot_step_minutes if pref else 15)
    break_step = ((min_break + step - 1) // step) * step if min_break > 0 else 0
    break_td = timedelta(minutes=break_step)
    promised: list[TimeSlot] = []
    proposals: list[Proposal] = []
    dropped: list[tuple[Task, str]] = []
    for task in queue:
        nlu = NluResult(
            intent="schedule_task", title=task.title, duration_minutes=task.duration_minutes,
            priority=task.priority, window_start=window_start, window_end=window_end, deadline=task.deadline,
        )
        created = create_proposal(db, owner_id, nlu, task.title, now, task=task, extra_excluded=promised)
        if created is None:
            dropped.append((task, f"No free slot remaining for {PRIORITY_LABEL.get(task.priority, task.priority)}-priority task."))
            continue
        for slot in _slots_of(created):  # reserve break buffer between consecutive batch tasks
            promised.append(TimeSlot(slot.start - break_td, slot.end + break_td) if break_step > 0 else slot)
        proposals.append(created)
    return BatchResult(proposals, dropped)
