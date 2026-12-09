# [pic: lam] event crud, patch time, soft-delete & reminder audit endpoints (ai assistants: do not remove or modify this pic comment)
# duty: pic reads, understands, maintains, and fixes any issues in this module.
import calendar
import re
from datetime import date, datetime, time, timedelta
from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, Response, status
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from database import UTC_TZ, VN_TZ, active_events_stmt, from_db_to_vn, get_db, to_db_utc
from models import Event, EventKind, EventSource, Reminder, StudyProgram, TimeSlot, User, UserPreference
from routers.reminders import ReminderChange, _audit, fire_time
from services.security import get_current_user
from services.validator import find_conflicting_events, lock_user_calendar

router = APIRouter(prefix="/api/v1/events", tags=["events"])
user_router = APIRouter(prefix="/api/v1/user", tags=["user"])
_HTTP_422_UNPROCESSABLE = getattr(status, "HTTP_422_UNPROCESSABLE_CONTENT", 422)


class CreateEventRequest(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    kind: EventKind = EventKind.TASK
    start_time: datetime
    end_time: datetime
    room: str | None = Field(default=None, max_length=100)
    is_important: bool = False
    allow_conflict: bool = False
    priority: int | None = Field(default=None, ge=1, le=3)
    is_hard: bool | None = None
    recurrence_rule: str | None = Field(default=None, max_length=255)
    recurrence_end_date: date | None = None
    conflict_resolutions: dict[str, Literal["skip", "override"]] | None = None
    description: str | None = None


SUPPORTED_RECURRENCE_RULES = {"daily", "weekdays", "weekends", "weekly", "monthly", "yearly"}


class EventPatchRequest(BaseModel):
    start_time: str | None = None  # ISO 8601
    end_time: str | None = None    # ISO 8601
    is_important: bool | None = None
    allow_conflict: bool | None = None
    title: str | None = None
    room: str | None = None
    priority: int | None = Field(default=None, ge=1, le=3)
    is_hard: bool | None = None
    allow_hard_edit: bool = False


class ReminderAuditRequest(BaseModel):
    offset_minutes: int = Field(default=30, ge=0, le=7 * 24 * 60)
    scheduled_on_device_at: datetime | None = None


class EventOut(BaseModel):
    id: int
    title: str
    room: str | None
    kind: str
    start_time: str  # ISO 8601 +07:00
    end_time: str
    is_hard: bool
    is_important: bool
    priority: int = 3
    source: str = "MANUAL"
    reminder: ReminderChange | None = None  # set when the local alarm must be registered, moved or cancelled
    created_count: int = 1
    skipped_count: int = 0


def _reminder_state(db: Session, owner_id: int, event: Event) -> tuple[int, str] | None:
    """(offset, alarm time) of the event's reminder, or None when it has none."""
    offset = db.scalar(
        select(Reminder.offset_minutes).where(Reminder.event_id == event.id, Reminder.owner_id == owner_id)
    )
    return None if offset is None else (offset, fire_time(event.start_time, offset))


def _reminder_change(
    event_id: int, before: tuple[int, str] | None, after: tuple[int, str] | None
) -> ReminderChange | None:
    if before == after:
        return None
    if after is None:
        assert before is not None
        return ReminderChange(event_id=event_id, action="cancelled", offset_minutes=before[0],
                              fire_at=None, previous_fire_at=before[1])
    return ReminderChange(event_id=event_id, action="updated", offset_minutes=after[0],
                          fire_at=after[1], previous_fire_at=before[1] if before else None)


def _event_out(e: Event, created_count: int = 1, skipped_count: int = 0) -> EventOut:
    return EventOut(
        id=e.id,
        title=e.title,
        room=e.room,
        kind=e.kind.value if hasattr(e.kind, "value") else str(e.kind),
        start_time=from_db_to_vn(e.start_time).isoformat(),
        end_time=from_db_to_vn(e.end_time).isoformat(),
        is_hard=e.is_hard,
        is_important=e.is_important,
        priority=e.priority,
        source=e.source.value if hasattr(e.source, "value") else str(e.source),
        created_count=created_count,
        skipped_count=skipped_count,
    )


def _expand_recurrence_dates(start_d: date, end_d: date, rule: str) -> list[date]:
    """expand a manual recurrence rule across [start_d, end_d] (capped safely to <= 1 year)."""
    dates: list[date] = []
    if rule == "daily":
        cur = start_d
        while cur <= end_d:
            dates.append(cur)
            cur += timedelta(days=1)
    elif rule == "weekdays":
        cur = start_d
        while cur <= end_d:
            if cur.weekday() < 5:
                dates.append(cur)
            cur += timedelta(days=1)
    elif rule == "weekends":
        cur = start_d
        while cur <= end_d:
            if cur.weekday() >= 5:
                dates.append(cur)
            cur += timedelta(days=1)
    elif rule == "weekly":
        cur = start_d
        while cur <= end_d:
            dates.append(cur)
            cur += timedelta(days=7)
    elif rule == "monthly":
        step = 0
        while True:
            total_months = (start_d.year * 12 + (start_d.month - 1)) + step
            yr, mo0 = divmod(total_months, 12)
            mo = mo0 + 1
            last_day = calendar.monthrange(yr, mo)[1]
            cand = date(yr, mo, min(start_d.day, last_day))
            if cand > end_d:
                break
            dates.append(cand)
            step += 1
    elif rule == "yearly":
        yr = start_d.year
        while True:
            last_day = calendar.monthrange(yr, start_d.month)[1]
            cand = date(yr, start_d.month, min(start_d.day, last_day))
            if cand > end_d:
                break
            dates.append(cand)
            yr += 1
    return dates


def _get_event(db: Session, owner_id: int, event_id: int) -> Event:
    event = db.scalar(active_events_stmt(owner_id).where(Event.id == event_id))
    if event is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "event not found")
    return event


def _parse_aware_dt(raw: datetime | str) -> datetime:
    """parse iso string or datetime and default naive timestamps to +07:00."""
    try:
        dt = datetime.fromisoformat(raw) if isinstance(raw, str) else raw
    except ValueError as exc:
        raise HTTPException(422, f"invalid datetime: {raw}") from exc
    if dt.tzinfo is None or dt.tzinfo.utcoffset(dt) is None:
        return dt.replace(tzinfo=VN_TZ)
    return dt


@router.post("", response_model=EventOut, status_code=status.HTTP_201_CREATED)
def create_event(
    body: CreateEventRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> EventOut:
    """create a manual calendar event (single or recurring series) for any of the 5 event kinds."""
    clean_title = body.title.strip()
    if not clean_title:
        raise HTTPException(_HTTP_422_UNPROCESSABLE, "title must not be empty")
    if body.description and body.description.strip():
        raise HTTPException(
            _HTTP_422_UNPROCESSABLE,
            "description is not supported yet for manual events",
        )
    rule = body.recurrence_rule.strip().lower() if body.recurrence_rule and body.recurrence_rule.strip() else None
    if rule is not None and rule not in SUPPORTED_RECURRENCE_RULES:
        raise HTTPException(
            _HTTP_422_UNPROCESSABLE,
            f"unsupported recurrence_rule '{rule}'; allowed: {', '.join(sorted(SUPPORTED_RECURRENCE_RULES))}",
        )

    start_aware = _parse_aware_dt(body.start_time).astimezone(VN_TZ)
    end_aware = _parse_aware_dt(body.end_time).astimezone(VN_TZ)
    lock_user_calendar(db, current_user.id)
    if body.kind == EventKind.DEADLINE:
        end_aware = start_aware  # deadlines must be zero-duration point events
    elif end_aware <= start_aware:
        raise HTTPException(_HTTP_422_UNPROCESSABLE, "end_time must be strictly after start_time")

    default_priority = 1 if body.kind in (EventKind.EXAM, EventKind.DEADLINE) else (2 if body.kind == EventKind.CLASS else 3)
    resolved_priority = body.priority if body.priority is not None else default_priority
    resolved_is_hard = (body.kind in (EventKind.CLASS, EventKind.EXAM)) if body.is_hard is None else bool(body.is_hard)
    clean_room = body.room.strip() or None if body.room else None

    if rule is None:
        if body.kind != EventKind.DEADLINE and not body.allow_conflict:
            conflicts = find_conflicting_events(db, current_user.id, [TimeSlot(start_aware, end_aware)])
            if conflicts:
                raise HTTPException(
                    status.HTTP_409_CONFLICT,
                    f"time slot conflicts with: {', '.join(sorted({ev.title for ev in conflicts}))}",
                )

        event = Event(
            owner_id=current_user.id,
            title=clean_title,
            room=clean_room,
            kind=body.kind,
            source=EventSource.MANUAL,
            start_time=to_db_utc(start_aware),
            end_time=to_db_utc(end_aware),
            is_hard=resolved_is_hard,
            priority=resolved_priority,
            is_important=bool(body.is_important),
        )
        db.add(event)
        db.flush()

        if event.is_important:
            db.add(Reminder(owner_id=current_user.id, event_id=event.id, offset_minutes=30))

        db.commit()
        db.refresh(event)
        out = _event_out(event)
        out.reminder = _reminder_change(event.id, None, _reminder_state(db, current_user.id, event))
        return out

    start_d = start_aware.date()
    max_end = start_d + timedelta(days=365)
    if body.recurrence_end_date is not None:
        if body.recurrence_end_date < start_d:
            raise HTTPException(_HTTP_422_UNPROCESSABLE, "recurrence_end_date must not be earlier than start date")
        if body.recurrence_end_date > max_end:
            raise HTTPException(_HTTP_422_UNPROCESSABLE, "recurrence_end_date cannot exceed 1 year from start date")
        resolved_end_d = body.recurrence_end_date
    else:
        resolved_end_d = start_d + timedelta(days=365 if rule == "yearly" else 90)

    occ_dates = _expand_recurrence_dates(start_d, resolved_end_d, rule)
    if not occ_dates:
        raise HTTPException(_HTTP_422_UNPROCESSABLE, "no occurrences fall inside the selected date range")

    dur_td = end_aware - start_aware
    resolutions = body.conflict_resolutions or {}
    unresolved_items: list[dict] = []
    override_targets: list[Event] = []
    skipped_count = 0
    to_create: list[tuple[datetime, datetime]] = []

    for d in occ_dates:
        occ_start = datetime.combine(d, start_aware.time(), tzinfo=VN_TZ)
        occ_end = occ_start if body.kind == EventKind.DEADLINE else (occ_start + dur_td)
        d_iso = d.isoformat()
        clashes = (
            []
            if (body.kind == EventKind.DEADLINE or body.allow_conflict)
            else find_conflicting_events(db, current_user.id, [TimeSlot(occ_start, occ_end)])
        )
        if clashes:
            has_hard = any(ev.is_hard for ev in clashes)
            action = resolutions.get(d_iso)
            if action is None:
                unresolved_items.append(
                    {
                        "date": d_iso,
                        "start_time": occ_start.isoformat(),
                        "end_time": occ_end.isoformat(),
                        "conflicting_titles": sorted({ev.title for ev in clashes}),
                        "can_override": not has_hard,
                    }
                )
                continue
            if action == "skip":
                skipped_count += 1
                continue
            if action == "override":
                if has_hard:
                    raise HTTPException(
                        status.HTTP_409_CONFLICT,
                        f"Cannot override locked hard event on {d_iso}",
                    )
                override_targets.extend(clashes)
        to_create.append((occ_start, occ_end))

    if unresolved_items:
        raise HTTPException(
            status.HTTP_409_CONFLICT,
            detail={
                "code": "RECURRENCE_CONFLICTS",
                "message": f"Found {len(unresolved_items)} conflicting date(s) in this series.",
                "conflicts": unresolved_items,
            },
        )
    if not to_create:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "All occurrences were skipped; no events were created.")

    if override_targets:
        now_utc_naive = datetime.now(UTC_TZ).replace(tzinfo=None)
        seen_ids = list({old_ev.id for old_ev in override_targets if old_ev.id is not None})
        if seen_ids:
            db.query(Event).filter(
                Event.owner_id == current_user.id,
                Event.id.in_(seen_ids),
            ).update({"deleted_at": now_utc_naive}, synchronize_session=False)
            db.query(Reminder).filter(
                Reminder.owner_id == current_user.id,
                Reminder.event_id.in_(seen_ids),
            ).delete(synchronize_session=False)

    created_events: list[Event] = []
    for occ_start, occ_end in to_create:
        ev = Event(
            owner_id=current_user.id,
            title=clean_title,
            room=clean_room,
            kind=body.kind,
            source=EventSource.MANUAL,
            start_time=to_db_utc(occ_start),
            end_time=to_db_utc(occ_end),
            is_hard=resolved_is_hard,
            priority=resolved_priority,
            is_important=bool(body.is_important),
        )
        db.add(ev)
        created_events.append(ev)
    db.flush()

    if bool(body.is_important):
        for ev in created_events:
            db.add(Reminder(owner_id=current_user.id, event_id=ev.id, offset_minutes=30))

    db.commit()
    db.refresh(created_events[0])
    out = _event_out(created_events[0], created_count=len(created_events), skipped_count=skipped_count)
    out.reminder = _reminder_change(created_events[0].id, None, _reminder_state(db, current_user.id, created_events[0]))
    return out


@router.patch("/{event_id}", response_model=EventOut)
def patch_event(
    event_id: int,
    body: EventPatchRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> EventOut:
    lock_user_calendar(db, current_user.id)
    event = _get_event(db, current_user.id, event_id)
    reminder_before = _reminder_state(db, current_user.id, event)
    start_changed = False
    if body.start_time is not None or body.end_time is not None:
        if event.is_hard and event.kind != EventKind.DEADLINE and not body.allow_hard_edit and body.is_hard is not False:
            raise HTTPException(status.HTTP_400_BAD_REQUEST, "cannot edit time of hard events (CLASS/EXAM)")
        cand_start = to_db_utc(_parse_aware_dt(body.start_time)) if body.start_time is not None else event.start_time
        cand_end = to_db_utc(_parse_aware_dt(body.end_time)) if body.end_time is not None else event.end_time
        if event.kind == EventKind.DEADLINE:
            # keep deadline zero duration regardless of whether only start or end was supplied
            if body.start_time is not None:
                cand_end = cand_start
            else:
                cand_start = cand_end
        elif cand_end <= cand_start:
            raise HTTPException(status.HTTP_400_BAD_REQUEST, "end_time must be strictly after start_time")
        elif not body.allow_conflict:
            conflicts = find_conflicting_events(
                db,
                current_user.id,
                [TimeSlot(from_db_to_vn(cand_start), from_db_to_vn(cand_end))],
                exclude_event_ids={event.id},
            )
            if conflicts:
                raise HTTPException(
                    status.HTTP_409_CONFLICT,
                    f"time slot conflicts with: {', '.join(sorted({ev.title for ev in conflicts}))}",
                )
        start_changed = cand_start != event.start_time
        event.start_time = cand_start
        event.end_time = cand_end

    if body.is_important is not None:
        event.is_important = bool(body.is_important)
        if not event.is_important:
            db.query(Reminder).filter(
                Reminder.event_id == event_id,
                Reminder.owner_id == current_user.id,
            ).delete(synchronize_session=False)
        else:
            existing_rem = db.scalar(
                select(Reminder).where(Reminder.event_id == event_id, Reminder.owner_id == current_user.id)
            )
            if existing_rem is None:
                try:
                    with db.begin_nested():
                        db.add(Reminder(owner_id=current_user.id, event_id=event_id, offset_minutes=30))
                        db.flush()
                except IntegrityError:
                    pass
    if start_changed:
        existing_rem = db.scalar(
            select(Reminder).where(Reminder.event_id == event_id, Reminder.owner_id == current_user.id)
        )
        if existing_rem is not None:
            existing_rem.scheduled_on_device_at = None
            existing_rem.delivered_at = None

    if body.title is not None and body.title.strip():
        event.title = body.title.strip()

    if body.room is not None:
        event.room = body.room.strip() or None

    if body.priority is not None:
        event.priority = body.priority

    if body.is_hard is not None:
        event.is_hard = bool(body.is_hard)

    db.commit()
    db.refresh(event)
    out = _event_out(event)
    out.reminder = _reminder_change(event.id, reminder_before, _reminder_state(db, current_user.id, event))
    return out


@router.delete("/{event_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_event(
    event_id: int,
    response: Response,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """soft delete. When the event had a reminder, headers name the local alarm the phone must cancel."""
    event = _get_event(db, current_user.id, event_id)
    reminder = _reminder_state(db, current_user.id, event)
    event.deleted_at = datetime.now(UTC_TZ).replace(tzinfo=None)
    db.commit()
    if reminder is not None:
        response.headers["X-Reminder-Offset-Minutes"] = str(reminder[0])
        response.headers["X-Reminder-Cancelled-Fire-At"] = reminder[1]


@router.post("/{event_id}/reminder-audit")
def reminder_audit(
    event_id: int,
    body: ReminderAuditRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    event = _get_event(db, current_user.id, event_id)
    event.is_important = True

    reminder = db.scalar(select(Reminder).where(Reminder.event_id == event_id, Reminder.owner_id == current_user.id))
    scheduled_at = to_db_utc(_parse_aware_dt(body.scheduled_on_device_at or datetime.now(UTC_TZ)))
    if reminder is None:
        try:
            with db.begin_nested():
                reminder = Reminder(
                    owner_id=current_user.id,
                    event_id=event_id,
                    offset_minutes=body.offset_minutes,
                    scheduled_on_device_at=scheduled_at,
                )
                db.add(reminder)
                db.flush()
        except IntegrityError:
            reminder = db.scalar(select(Reminder).where(Reminder.event_id == event_id, Reminder.owner_id == current_user.id))
            if reminder is not None:
                reminder.offset_minutes = body.offset_minutes
                reminder.scheduled_on_device_at = scheduled_at
                reminder.delivered_at = None
    else:
        reminder.offset_minutes = body.offset_minutes
        reminder.scheduled_on_device_at = scheduled_at
        reminder.delivered_at = None

    if reminder is None:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Failed to persist reminder")
    db.commit()
    db.refresh(reminder)
    _audit("scheduled", reminder, current_user.id)
    fire_at = from_db_to_vn(event.start_time) - timedelta(minutes=body.offset_minutes)
    return {
        "status": "ok",
        "event_id": event_id,
        "offset_minutes": body.offset_minutes,
        "fire_at": fire_at.isoformat(),
    }


class UserPreferencesPayload(BaseModel):
    sleep_schedule: str | None = None
    sleep_start: str | None = None
    sleep_end: str | None = None
    min_break_minutes: int | str | None = None
    max_continuous_minutes: int | str | None = None
    max_block_minutes: int | str | None = None
    natural_language_preference: str | None = None
    study_program: StudyProgram | None = None


def _parse_time_str(val: str) -> time | None:
    if not val:
        return None
    match = re.search(r"(\d{1,2}):(\d{2})", val)
    if match:
        h, m = int(match.group(1)), int(match.group(2))
        if 0 <= h <= 23 and 0 <= m <= 59:
            return time(h, m)
    return None


_NL_BEDTIME_RE = re.compile(
    r"(?:không\s+học\s+sau|khong\s+hoc\s+sau|ngừng\s+học\s+(?:lúc|sau)?|nghỉ\s+học\s+sau|"
    r"(?:đi\s+|di\s+)?ngủ\s+(?:lúc|vào)?|ngu\s+(?:luc|vao)?|giờ\s+ngủ|bedtime|"
    r"sleep\s+(?:at|from)?|no\s+study\s+after)\s*"
    r"(\d{1,2})(?:\s*(?:h|giờ|gio|:)\s*(\d{1,2})?)?(?:\s*(am|pm))?",
    re.IGNORECASE,
)
_NL_WAKEUP_RE = re.compile(
    r"(?:thức\s+dậy\s*(?:lúc|vào)?|dậy\s*(?:lúc|vào)?|day\s*(?:luc|vao)?|giờ\s+dậy|"
    r"không\s+học\s+trước|khong\s+hoc\s+truoc|wake\s*up\s*(?:at)?|wakeup|no\s+study\s+before)\s*"
    r"(\d{1,2})(?:\s*(?:h|giờ|gio|:)\s*(\d{1,2})?)?(?:\s*(am|pm))?",
    re.IGNORECASE,
)
_NL_BREAK_RE = re.compile(
    r"(?:nghỉ\s+giữa\s+(?:các\s+)?(?:ca|buổi|phiên)|nghi\s+giua\s+(?:ca|buoi|phien)|"
    r"nghỉ\s+giải\s+lao|nghỉ|nghi|break(?:\s+time)?)\s*"
    r"(?:ít\s+nhất|tối\s+thiểu|it\s+nhat|toi\s+thieu)?\s*"
    r"(\d{1,3})\s*(?:phút|phut|p|mins?|minutes?|m)\b",
    re.IGNORECASE,
)
_NL_MAX_BLOCK_RE = re.compile(
    r"(?:tối\s+đa|toi\s+da|học\s+tối\s+đa|không\s+học\s+quá|khong\s+hoc\s+qua|"
    r"làm\s+(?:việc\s+)?tối\s+đa|max(?:\s+block)?(?:\s+time)?|at\s+most)\s*"
    r"(\d{1,3}(?:[.,]\d+)?)\s*(tiếng|tieng|giờ|gio|h|hours?|hrs?|phút|phut|p|mins?|minutes?)\b",
    re.IGNORECASE,
)


def _match_to_time(hour_raw: str, min_raw: str | None, meridiem: str | None) -> time | None:
    hour = int(hour_raw)
    minute = int(min_raw) if min_raw is not None else 0
    if meridiem:
        mer = meridiem.lower()
        if mer == "pm" and hour < 12:
            hour += 12
        elif mer == "am" and hour == 12:
            hour = 0
    if hour == 24 and minute == 0:
        return time(23, 59)
    if 0 <= hour <= 23 and 0 <= minute <= 59:
        return time(hour, minute)
    return None


def _parse_natural_language_preference(text: str, pref: UserPreference) -> list[str]:
    """extract structured preference updates from Vietnamese/English constraints."""
    applied: list[str] = []
    if bed := _NL_BEDTIME_RE.search(text):
        parsed = _match_to_time(bed.group(1), bed.group(2), bed.group(3))
        if parsed is not None:
            pref.sleep_start = parsed
            applied.append("sleep_start")
    if wake := _NL_WAKEUP_RE.search(text):
        parsed = _match_to_time(wake.group(1), wake.group(2), wake.group(3))
        if parsed is not None:
            pref.sleep_end = parsed
            applied.append("sleep_end")
    if brk := _NL_BREAK_RE.search(text):
        pref.min_break_minutes = max(0, min(int(brk.group(1)), 360))
        applied.append("min_break_minutes")
    if blk := _NL_MAX_BLOCK_RE.search(text):
        amount = float(blk.group(1).replace(",", "."))
        unit = blk.group(2).lower()
        minutes = round(amount * 60) if unit in {"tiếng", "tieng", "giờ", "gio", "h", "hour", "hours", "hr", "hrs"} else round(amount)
        pref.max_block_minutes = max(15, min(minutes, 720))
        applied.append("max_block_minutes")
    return applied


@user_router.get("/preferences")
def get_user_preferences(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    pref = db.scalar(select(UserPreference).where(UserPreference.user_id == current_user.id))
    if pref is None:
        pref = UserPreference(user_id=current_user.id)
        db.add(pref)
        db.commit()
        db.refresh(pref)
    return {
        "user_id": pref.user_id,
        "sleep_start": pref.sleep_start.strftime("%H:%M") if pref.sleep_start else "23:30",
        "sleep_end": pref.sleep_end.strftime("%H:%M") if pref.sleep_end else "06:30",
        "min_break_minutes": pref.min_break_minutes,
        "max_block_minutes": pref.max_block_minutes,
        "slot_step_minutes": pref.slot_step_minutes,
        "study_program": pref.study_program.value,
        "study_program_locked": bool(pref.study_program_locked),
    }


@user_router.post("/preferences")
def save_user_preferences(
    body: UserPreferencesPayload,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    pref = db.scalar(select(UserPreference).where(UserPreference.user_id == current_user.id))
    if pref is None:
        pref = UserPreference(user_id=current_user.id)
        db.add(pref)

    if body.study_program is not None and body.study_program != pref.study_program:
        if pref.study_program_locked:
            raise HTTPException(
                status.HTTP_409_CONFLICT,
                "Study program is locked and can only be changed once after sign-up.",
            )
        pref.study_program = body.study_program
        pref.study_program_locked = True

    if body.sleep_schedule:
        # Format might be "Ngủ: 23:30 - Dậy: 06:30" or "23:30 - 06:30"
        times = re.findall(r"(\d{1,2}:\d{2})", body.sleep_schedule)
        if len(times) >= 2:
            t_start = _parse_time_str(times[0])
            t_end = _parse_time_str(times[1])
            if t_start:
                pref.sleep_start = t_start
            if t_end:
                pref.sleep_end = t_end

    if body.sleep_start:
        t = _parse_time_str(body.sleep_start)
        if t:
            pref.sleep_start = t

    if body.sleep_end:
        t = _parse_time_str(body.sleep_end)
        if t:
            pref.sleep_end = t

    if body.min_break_minutes is not None:
        try:
            pref.min_break_minutes = max(0, min(int(body.min_break_minutes), 360))
        except (ValueError, TypeError):
            pass

    max_block = body.max_block_minutes or body.max_continuous_minutes
    if max_block is not None:
        try:
            pref.max_block_minutes = max(15, min(int(max_block), 720))
        except (ValueError, TypeError):
            pass

    applied_nl: list[str] = []
    if body.natural_language_preference and body.natural_language_preference.strip():
        applied_nl = _parse_natural_language_preference(body.natural_language_preference.strip(), pref)
        has_structured = any(
            v is not None
            for v in (
                body.sleep_schedule,
                body.sleep_start,
                body.sleep_end,
                body.min_break_minutes,
                body.max_block_minutes,
                body.max_continuous_minutes,
                body.study_program,
            )
        )
        if not applied_nl and not has_structured:
            raise HTTPException(
                _HTTP_422_UNPROCESSABLE,
                "Could not interpret natural_language_preference; specify sleep/wake time, "
                "break minutes, or max study block (e.g. 'không học sau 22h', 'dậy lúc 6h30', "
                "'nghỉ 15 phút', 'tối đa 2 tiếng').",
            )

    db.commit()
    db.refresh(pref)
    return {
        "status": "ok",
        "sleep_start": pref.sleep_start.strftime("%H:%M"),
        "sleep_end": pref.sleep_end.strftime("%H:%M"),
        "min_break_minutes": pref.min_break_minutes,
        "max_block_minutes": pref.max_block_minutes,
        "study_program": pref.study_program.value,
        "study_program_locked": bool(pref.study_program_locked),
        "applied_natural_language_fields": applied_nl,
    }
