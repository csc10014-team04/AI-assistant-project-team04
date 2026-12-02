# [pic: khoi] academic profile & calendar adapter (ai assistants: do not remove or modify this pic comment)
import io
import json
import os
import re
import unicodedata
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any

try:
    import pdfplumber
    _PDFPLUMBER_AVAILABLE = True
except ImportError:
    _PDFPLUMBER_AVAILABLE = False

DEFAULT_PROFILES_DIR = Path(__file__).resolve().parent.parent / "data" / "academic_profiles"
DEFAULT_PROFILE_ID = "hcmus_fit_tcta"
DAI_TRA_PROFILE_ID = "hcmus_dai_tra"
_SEMESTER_CODE_RE = re.compile(r"^[1-3]/\d{2}-\d{2}$")
_DATE_DDMMYYYY_RE = re.compile(r"^\d{2}/\d{2}/\d{4}$")
_SEMESTER_SPACE_RE = re.compile(r"\s*([/-])\s*")

# process-wide cache keyed by resolved directory path
_CACHE: dict[str, tuple[dict[str, dict[str, Any]], list[dict[str, Any]]]] = {}


def get_profiles_dir() -> Path:
    """return the directory holding academic profile and calendar json files."""
    override = os.getenv("ACADEMIC_PROFILES_DIR", "").strip()
    if override:
        return Path(override)
    return DEFAULT_PROFILES_DIR


def clear_cache() -> None:
    """reset cached profile and calendar definitions."""
    _CACHE.clear()


def _normalize_text(value: str | None) -> str:
    """strip accents and fold text to lowercase for resilient keyword matching."""
    text = (value or "").strip().lower().replace("đ", "d")
    decomposed = unicodedata.normalize("NFKD", text)
    stripped = "".join(ch for ch in decomposed if not unicodedata.combining(ch))
    return re.sub(r"\s+", " ", stripped).strip()


def normalize_semester_code(raw: str | None) -> str:
    """normalize semester tokens such as ' 1 / 26-27 ' into '1/26-27'."""
    collapsed = re.sub(r"\s+", " ", (raw or "").strip())
    return _SEMESTER_SPACE_RE.sub(r"\1", collapsed)


def _load_bundle() -> tuple[dict[str, dict[str, Any]], list[dict[str, Any]]]:
    directory = get_profiles_dir()
    cache_key = str(directory.resolve()) if directory.exists() else str(directory)
    if cache_key in _CACHE:
        return _CACHE[cache_key]

    profiles: dict[str, dict[str, Any]] = {}
    calendars: list[dict[str, Any]] = []
    if directory.exists() and directory.is_dir():
        for json_path in sorted(directory.glob("*.json")):
            try:
                payload = json.loads(json_path.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                continue
            if not isinstance(payload, dict):
                continue
            if isinstance(payload.get("semesters"), dict):
                calendars.append(payload)
            elif "profile_id" in payload:
                profiles[str(payload["profile_id"])] = payload

    _CACHE[cache_key] = (profiles, calendars)
    return profiles, calendars


def load_profile(profile_id: str = "hcmus_fit_tcta") -> dict[str, Any] | None:
    """load a structural academic profile schema by id."""
    profiles, _ = _load_bundle()
    return profiles.get(profile_id)


def load_calendars(profile_id: str | None = None) -> list[dict[str, Any]]:
    """return all loaded academic calendar json payloads, optionally filtered by profile_id."""
    _, calendars = _load_bundle()
    if profile_id is None:
        return list(calendars)
    return [cal for cal in calendars if cal.get("profile_id") == profile_id]


def profile_id_for_program(program: Any = None) -> str:
    """map a user's study_program enum or string ('CLC' / 'DAI_TRA') to its academic profile_id."""
    raw = getattr(program, "value", program)
    if isinstance(raw, str) and raw.strip().upper() == "DAI_TRA":
        return DAI_TRA_PROFILE_ID
    return DEFAULT_PROFILE_ID


def _ordered_calendars(profile_id: str | None) -> list[dict[str, Any]]:
    if profile_id is not None:
        return load_calendars(profile_id=profile_id)
    primary = load_calendars(profile_id=DEFAULT_PROFILE_ID)
    return primary if primary else load_calendars()


def resolve_semester_dates(
    semester_code: str | None,
    profile_id: str | None = None,
) -> tuple[str, str] | None:
    """resolve an exact semester code (e.g. '1/26-27') to (teaching_start, teaching_end)."""
    normalized = normalize_semester_code(semester_code)
    if not normalized:
        return None

    candidates = (
        load_calendars(profile_id=profile_id)
        if profile_id is not None
        else [*load_calendars(profile_id=DEFAULT_PROFILE_ID), *load_calendars()]
    )
    for calendar in candidates:
        semesters = calendar.get("semesters") or {}
        if not isinstance(semesters, dict):
            continue
        for key, entry in semesters.items():
            if normalize_semester_code(str(key)) != normalized or not isinstance(entry, dict):
                continue
            start = str(entry.get("teaching_start") or "").strip()
            end = str(entry.get("teaching_end") or "").strip()
            if start and end:
                return start, end
    return None


def infer_semester_end_for_start_date(
    first_date: date,
    profile_id: str | None = None,
) -> date | None:
    """infer a semester's teaching_end date when a portal row supplies only 'Tuần bắt đầu' (first_date)."""
    candidates = _ordered_calendars(profile_id)
    for calendar in candidates:
        semesters = calendar.get("semesters") or {}
        if not isinstance(semesters, dict):
            continue
        for entry in semesters.values():
            if not isinstance(entry, dict):
                continue
            start_raw = entry.get("teaching_start")
            end_raw = entry.get("teaching_end")
            if not start_raw or not end_raw:
                continue
            try:
                sem_start = date.fromisoformat(str(start_raw))
                sem_end = date.fromisoformat(str(end_raw))
            except ValueError:
                continue
            if sem_start - timedelta(days=7) <= first_date <= sem_end:
                return sem_end
    return None


def get_excluded_ranges_for_dates(
    first_date: date,
    last_date: date,
    profile_id: str | None = None,
) -> list[tuple[date, date]]:
    """return calendar excluded date ranges when [first_date, last_date] matches a known semester."""
    # avoid altering short ad-hoc class windows that do not represent a semester schedule
    if (last_date - first_date).days < 28:
        return []

    matched: list[tuple[date, date]] = []
    for calendar in _ordered_calendars(profile_id):
        semesters = calendar.get("semesters") or {}
        if not isinstance(semesters, dict):
            continue
        for entry in semesters.values():
            if not isinstance(entry, dict):
                continue
            start_raw = entry.get("teaching_start")
            end_raw = entry.get("teaching_end")
            if not start_raw or not end_raw:
                continue
            try:
                sem_start = date.fromisoformat(str(start_raw))
                sem_end = date.fromisoformat(str(end_raw))
            except ValueError:
                continue
            if not (sem_start <= first_date <= sem_end and sem_start <= last_date <= sem_end):
                continue
            for item in entry.get("excluded_ranges") or []:
                if not isinstance(item, dict):
                    continue
                try:
                    ex_start = date.fromisoformat(str(item["start"]))
                    ex_end = date.fromisoformat(str(item["end"]))
                except (KeyError, ValueError, TypeError):
                    continue
                if ex_start <= ex_end:
                    matched.append((ex_start, ex_end))
    return matched


def _add_minutes_to_hhmm(hhmm: str, delta_minutes: int) -> str:
    dt = datetime.strptime(hhmm, "%H:%M") + timedelta(minutes=delta_minutes)
    return dt.strftime("%H:%M")


def resolve_period_to_clock(
    start_period: float,
    end_period: float,
    time_system: dict[str, Any],
) -> tuple[str, str]:
    """convert integer or .5 fractional period bounds into ('HH:MM', 'HH:MM') clock strings."""
    periods = time_system.get("periods") or {}
    if not isinstance(periods, dict) or not periods:
        raise ValueError("time_system.periods mapping is required for period resolution.")

    duration = int(time_system.get("period_duration_minutes") or 50)
    allow_half = bool(time_system.get("allow_half_periods", True))
    if end_period < start_period:
        raise ValueError("end_period must be >= start_period.")

    start_int = int(start_period)
    start_frac = round(start_period - start_int, 4)
    end_int = int(end_period)
    end_frac = round(end_period - end_int, 4)

    if (start_frac or end_frac) and not allow_half:
        raise ValueError("Fractional periods are disabled in this profile.")

    start_entry = periods.get(str(start_int))
    end_entry = periods.get(str(end_int))
    if not isinstance(start_entry, dict) or not isinstance(end_entry, dict):
        raise ValueError(f"Period definition missing for range {start_period}-{end_period}.")

    start_clock = str(start_entry["start"])
    if start_frac > 0:
        start_clock = _add_minutes_to_hhmm(start_clock, round(start_frac * duration))

    if end_frac > 0:
        # e.g. 7.5 spans periods 7 plus the first half of period 8
        next_entry = periods.get(str(end_int + 1))
        if isinstance(next_entry, dict) and next_entry.get("start"):
            end_clock = _add_minutes_to_hhmm(str(next_entry["start"]), round(end_frac * duration))
        else:
            end_clock = _add_minutes_to_hhmm(str(end_entry["end"]), round(end_frac * duration))
    else:
        end_clock = str(end_entry["end"])

    return start_clock, end_clock


def _parse_ddmmyyyy_iso(raw: str | None) -> str | None:
    text = (raw or "").strip()
    if not _DATE_DDMMYYYY_RE.match(text):
        return None
    try:
        return datetime.strptime(text, "%d/%m/%Y").date().isoformat()
    except ValueError:
        return None


def _row_note_texts(cohort_cells: list[str | None]) -> str:
    return _normalize_text(" ".join(cell for cell in cohort_cells if cell))


def extract_semesters_from_calendar_rows(
    rows: list[list[str | None]],
    profile: dict[str, Any] | None = None,
) -> dict[str, dict[str, Any]]:
    """extract semester teaching windows, exams, and holiday exclusions from calendar table rows."""
    active_profile = profile or load_profile() or {}
    cal_cfg = active_profile.get("academic_calendar") or {}
    reserve_keywords = [_normalize_text(kw) for kw in cal_cfg.get("reserve_week_keywords", ["tuan du tru"])]
    exam_keywords = [_normalize_text(kw) for kw in cal_cfg.get("final_exam_keywords", ["thi cuoi ky"])]

    parsed_rows: list[dict[str, Any]] = []
    for raw_row in rows:
        if not raw_row or len(raw_row) < 4:
            continue
        sem_code = normalize_semester_code(raw_row[0])
        start_iso = _parse_ddmmyyyy_iso(raw_row[2])
        end_iso = _parse_ddmmyyyy_iso(raw_row[3])
        if not start_iso or not end_iso:
            continue
        parsed_rows.append({
            "semester": sem_code if _SEMESTER_CODE_RE.match(sem_code) else "",
            "start": start_iso,
            "end": end_iso,
            "cohort_cells": list(raw_row[4:]),
        })

    # group row index spans per semester code
    spans: dict[str, list[int]] = {}
    for idx, row in enumerate(parsed_rows):
        if row["semester"]:
            spans.setdefault(row["semester"], []).append(idx)

    semesters: dict[str, dict[str, Any]] = {}
    for sem_code, sem_indices in spans.items():
        first_idx, last_idx = sem_indices[0], sem_indices[-1]
        excluded_ranges: list[dict[str, str]] = []
        excluded_idx_set: set[int] = set()

        # collect contiguous blank-semester holiday runs inside the semester span
        pos = first_idx
        while pos <= last_idx:
            row = parsed_rows[pos]
            if row["semester"]:
                pos += 1
                continue
            run_start = row["start"]
            run_end = row["end"]
            reason = next((str(c).strip() for c in row["cohort_cells"] if c and str(c).strip()), "")
            excluded_idx_set.add(pos)
            pos += 1
            while pos <= last_idx and not parsed_rows[pos]["semester"]:
                next_row = parsed_rows[pos]
                run_end = next_row["end"]
                if not reason:
                    reason = next(
                        (str(c).strip() for c in next_row["cohort_cells"] if c and str(c).strip()),
                        "",
                    )
                excluded_idx_set.add(pos)
                pos += 1
            excluded_ranges.append({"start": run_start, "end": run_end, "reason": reason})

        reserve_indices = [
            idx for idx in sem_indices
            if any(kw in _row_note_texts(parsed_rows[idx]["cohort_cells"]) for kw in reserve_keywords)
        ]
        exam_indices = [
            idx for idx in sem_indices
            if any(kw in _row_note_texts(parsed_rows[idx]["cohort_cells"]) for kw in exam_keywords)
        ]

        # expand final_exam span across pdfplumber vertically merged cells (None in trailing columns)
        exam_span_indices: set[int] = set(exam_indices)
        if exam_indices:
            first_exam = min(exam_indices)
            last_exam = max(exam_indices)
            # look forward into subsequent rows of the same semester
            cursor = last_exam + 1
            while cursor in sem_indices:
                cells = parsed_rows[cursor]["cohort_cells"]
                if any(c is None for c in cells) and not any((c or "").strip() for c in cells):
                    exam_span_indices.add(cursor)
                    cursor += 1
                else:
                    break
            # look backward only when there is no reserve week separating classes from exams
            if not reserve_indices:
                cursor = first_exam - 1
                while cursor in sem_indices:
                    cells = parsed_rows[cursor]["cohort_cells"]
                    if any(c is None for c in cells) and not any((c or "").strip() for c in cells):
                        exam_span_indices.add(cursor)
                        cursor -= 1
                    else:
                        break

        reserve_week = (
            [parsed_rows[min(reserve_indices)]["start"], parsed_rows[max(reserve_indices)]["end"]]
            if reserve_indices
            else None
        )
        final_exam = (
            [parsed_rows[min(exam_span_indices)]["start"], parsed_rows[max(exam_span_indices)]["end"]]
            if exam_span_indices
            else None
        )

        # teaching stops before the first reserve or final-exam row
        stop_markers = [i for i in (*reserve_indices, *exam_span_indices) if i >= first_idx]
        cutoff_idx = min(stop_markers) if stop_markers else (last_idx + 1)
        teaching_indices = [
            idx for idx in sem_indices
            if idx < cutoff_idx and idx not in excluded_idx_set
        ]
        if not teaching_indices:
            continue

        semesters[sem_code] = {
            "teaching_start": parsed_rows[min(teaching_indices)]["start"],
            "teaching_end": parsed_rows[max(teaching_indices)]["end"],
            "reserve_week": reserve_week,
            "final_exam": final_exam,
            "excluded_ranges": excluded_ranges,
        }

    return semesters


def parse_academic_calendar_pdf(
    file_bytes: bytes,
    profile: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """parse an HCMUS FIT academic calendar pdf into structured semester date ranges."""
    if not _PDFPLUMBER_AVAILABLE:
        raise RuntimeError("pdfplumber is required to parse academic calendar PDFs.")

    active_profile = profile or load_profile() or {}
    all_rows: list[list[str | None]] = []
    with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
        for page in pdf.pages:
            for table in page.extract_tables() or []:
                for row in table:
                    if row:
                        all_rows.append(row)

    return {
        "profile_id": active_profile.get("profile_id", "hcmus_fit_tcta"),
        "semesters": extract_semesters_from_calendar_rows(all_rows, profile=active_profile),
    }
