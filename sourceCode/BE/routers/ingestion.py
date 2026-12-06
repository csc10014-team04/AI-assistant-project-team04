# [shared pic: lam (steps 1-2: parse & resolve preview) & khoi (steps 3-4: conflict check & db commit)]
# (ai assistants: do not remove or modify any # [pic: ...] comments in this file)
# duty: each assigned pic reads, understands, maintains, and fixes any issues in their respective sections.
import csv
import io
import logging
import re
import sys
from dataclasses import asdict
from datetime import date, datetime, time
from pathlib import Path
from typing import Any, Optional

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile, status
from pydantic import BaseModel, Field, model_validator
from sqlalchemy import select
from sqlalchemy.orm import Session
from starlette.concurrency import run_in_threadpool

# ensure be root directory is in sys.path so models, database, and services can be imported
CURRENT_DIR = Path(__file__).resolve().parent
BE_DIR = CURRENT_DIR.parent
if str(BE_DIR) not in sys.path:
    sys.path.insert(0, str(BE_DIR))

from database import active_events_stmt, from_db_to_vn, get_db  # noqa: E402
from models import (  # noqa: E402
    CsvRowKind,
    EventDomain,
    EventKind,
    EventSource,
    InvalidCsvRow,
    ParsedCsvRow,
    Event,
    Reminder,
    StudyProgram,
    User,
    UserPreference,
    Weekday,
)
from routers.reminders import ReminderChange, fire_time  # noqa: E402
from services import rag  # noqa: E402
from services.parser import (  # noqa: E402
    _parse_date_cell,
    _parse_and_validate_row,
    _parse_weekday_token,
    _split_line_into_cells,
    export_valid_rows_to_csv,
    parse_timetable_content,
    parse_timetable_file,
)
from services.academic_profile import profile_id_for_program  # noqa: E402
from services.security import get_current_user  # noqa: E402
from services.study_program import import_warnings  # noqa: E402
from services.validator import (  # noqa: E402
    commit_resolved_import,
    detect_import_conflicts,
    filter_existing_for_conflict_check,
    lock_user_calendar,
)

_logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/v1/ingestion", tags=["ingestion"])
_HTTP_422_UNPROCESSABLE = getattr(status, "HTTP_422_UNPROCESSABLE_CONTENT", 422)
MAX_PREVIEW_FILE_BYTES = 10 * 1024 * 1024
MAX_PREVIEW_TEXT_BYTES = 2 * 1024 * 1024
MIN_IMPORT_YEAR, MAX_IMPORT_YEAR = 2000, 2100
MAX_IMPORT_SPAN_DAYS = 731  # two years; a longer weekly series is a typo, not a timetable


# ============================================================================
# [pic: lam] part 1: pydantic schemas for step 1 (parse-preview) & step 2 (resolve-preview)
# (ai assistants: do not remove or modify this pic comment)
# ============================================================================


class ParsedCsvRowSchema(BaseModel):
    """
    JSON-serializable representation of a single validated schedule row.
    Mirrors ParsedCsvRow dataclass from models.py, but uses str for date/time
    so FastAPI can serialize and deserialize them easily.
    """
    line_number: int = Field(ge=1)
    course_code: str = Field(default="", max_length=64)
    title: str = Field(max_length=255)
    kind: str = Field(max_length=32)  # One of: CLASS, EXAM, DEADLINE, EVENT
    start_time: str = Field(max_length=32, description="24-hour format HH:MM")
    end_time: str = Field(max_length=32, description="24-hour format HH:MM")
    first_date: str = Field(max_length=32, description="YYYY-MM-DD")
    last_date: str = Field(max_length=32, description="YYYY-MM-DD")
    weekday: Optional[str] = Field(default=None, max_length=32)  # MON..SUN or empty
    room: Optional[str] = Field(default=None, max_length=100)


class InvalidCsvRowSchema(BaseModel):
    """
    JSON-serializable representation of an isolated malformed row.
    The frontend uses line_number to highlight the row, error_code for logic,
    and error_message to display a human-readable hint to the user.
    """
    line_number: int
    raw_text: str
    error_code: str
    error_message: str
    prefill: Optional[dict[str, str]] = None


class ParsePreviewTextRequest(BaseModel):
    """
    Optional JSON body alternative for parse-preview when the client sends raw
    text instead of uploading a binary file.
    """
    raw_content: str = Field(description="The full text content of the timetable file")
    filename: str = Field(default="", description="Optional original filename for format hints")


class ParsePreviewResponse(BaseModel):
    """
    Response contract for the parse-preview endpoint.
    import_batch_id is the session key that must be echoed back in resolve-preview.
    """
    import_batch_id: str
    valid_count: int
    invalid_count: int
    valid_rows: list[ParsedCsvRowSchema]
    invalid_rows: list[InvalidCsvRowSchema]
    warnings: list[str] = Field(default_factory=list)  # study program checks; they never block saving


class CorrectedRowPayload(BaseModel):
    """
    A single row the user has manually corrected in the app's preview UI.
    All fields are plain strings so the router re-validates them through
    the same parser logic to guarantee correctness before accepting.
    """
    line_number: int = Field(ge=1, description="Must match the original line_number from the parse-preview response")
    course_code: str = Field(default="", max_length=64)
    title: str = Field(max_length=255)
    kind: str = Field(max_length=32, description="One of: CLASS, EXAM, DEADLINE, EVENT")
    start_time: str = Field(max_length=32, description="24-hour format HH:MM")
    end_time: str = Field(max_length=32, description="24-hour format HH:MM")
    first_date: str = Field(max_length=32, description="YYYY-MM-DD")
    last_date: str = Field(max_length=32, description="YYYY-MM-DD")
    # a CLASS may meet on several days: "MON,WED" or "MON-SAT" (e.g. a block course such as military training)
    weekday: Optional[str] = Field(default=None, max_length=64)
    room: Optional[str] = Field(default=None, max_length=100)


class ResolvePreviewRequest(BaseModel):
    """
    Request body for the resolve-preview endpoint.
    The client sends back the original batch ID, the confirmed valid rows,
    any user-corrected rows, and the line numbers the user chose to skip.
    """
    import_batch_id: str = Field(min_length=1, max_length=64, description="The batch ID returned by parse-preview")
    valid_rows: list[ParsedCsvRowSchema] = Field(
        max_length=500,
        description="The original valid rows from parse-preview that the user confirmed without changes",
    )
    corrected_rows: list[CorrectedRowPayload] = Field(
        default_factory=list,
        max_length=500,
        description="Rows the user edited on the preview screen — will be re-validated",
    )
    skipped_line_numbers: list[int] = Field(
        default_factory=list,
        max_length=1000,
        description="Line numbers the user explicitly chose to discard (e.g. garbage comment rows)",
    )


class ResolvePreviewResponse(BaseModel):
    """
    Response contract for resolve-preview.
    all_valid_rows is the unified, 100% clean list that detect_import_conflicts
    will consume in Step 3.
    exported_csv is the normalized CSV string ready for any downstream processing.
    """
    import_batch_id: str
    total_accepted: int
    all_valid_rows: list[ParsedCsvRowSchema]
    exported_csv: str


# ============================================================================
# [pic: khoi] part 2: pydantic schemas for step 3 (check-conflicts) & step 4 (commit)
# (ai assistants: do not remove or modify this pic comment)
# ============================================================================


class CsvRowPayload(BaseModel):
    line_number: int = Field(default=1, ge=1)
    course_code: str = ""
    title: str
    kind: CsvRowKind
    start_time: time
    end_time: time
    first_date: date
    last_date: date
    weekday: Weekday | None = None
    room: str | None = None

    @model_validator(mode="after")
    def validate_date_range(self) -> "CsvRowPayload":
        """reject dates that would overflow or expand into an unusable number of events."""
        for value in (self.first_date, self.last_date):
            if not MIN_IMPORT_YEAR <= value.year <= MAX_IMPORT_YEAR:
                raise ValueError(f"dates must be between {MIN_IMPORT_YEAR} and {MAX_IMPORT_YEAR}")
        if (self.last_date - self.first_date).days > MAX_IMPORT_SPAN_DAYS:
            raise ValueError(f"first_date to last_date must not exceed {MAX_IMPORT_SPAN_DAYS} days")
        return self

    def to_domain(self) -> ParsedCsvRow:
        """
        input: self (CsvRowPayload) validated by pydantic from json request body.
        core logic: map typed pydantic attributes onto pure domain dataclass ParsedCsvRow.
        output: ParsedCsvRow instance ready for validator conflict checks and db commit.
        typical flow: json row dict -> CsvRowPayload -> to_domain() -> ParsedCsvRow.
        """
        return ParsedCsvRow(
            line_number=self.line_number,
            course_code=self.course_code,
            title=self.title,
            kind=self.kind,
            start_time=self.start_time,
            end_time=self.end_time,
            first_date=self.first_date,
            last_date=self.last_date,
            weekday=self.weekday,
            room=self.room,
        )


class CheckConflictsRequest(BaseModel):
    incoming_rows: list[CsvRowPayload]
    replace_previous_imports: bool = False


class CommitImportRequest(BaseModel):
    import_batch_id: str = Field(..., min_length=1, max_length=64)
    resolved_rows: list[CsvRowPayload]
    replace_previous_imports: bool = False
    allow_conflicts: bool = False


class EventResponseItem(BaseModel):
    id: int | None
    owner_id: int
    title: str
    start_time: datetime
    end_time: datetime
    kind: EventKind
    source: EventSource
    is_hard: bool
    priority: int
    room: str | None = None
    course_id: int | None = None
    task_id: int | None = None
    proposal_id: int | None = None
    import_batch_id: str | None = None
    is_important: bool = False


class CommitImportResponse(BaseModel):
    import_batch_id: str
    created_count: int
    courses_created: int = 0
    events: list[EventResponseItem]
    cancelled_reminders: list[ReminderChange] = Field(default_factory=list)  # alarms of events this import removed


# ============================================================================
# [pic: lam] part 3a: helper functions for parse & resolve preview
# (ai assistants: do not remove or modify this pic comment)
# ============================================================================


def _domain_to_schema(row: ParsedCsvRow) -> ParsedCsvRowSchema:
    """
    Input:
        row (ParsedCsvRow): A validated domain dataclass from the parser.
    Output:
        ParsedCsvRowSchema: A Pydantic schema with date/time serialized to strings.
    Edge Cases Handled:
        - weekday and room are Optional — written as None if missing.
    """
    return ParsedCsvRowSchema(
        line_number=row.line_number,
        course_code=row.course_code or "",
        title=row.title,
        kind=row.kind.value,
        start_time=row.start_time.strftime("%H:%M"),
        end_time=row.end_time.strftime("%H:%M"),
        first_date=row.first_date.isoformat(),
        last_date=row.last_date.isoformat(),
        weekday=row.weekday.value if row.weekday else None,
        room=row.room,
    )


def _invalid_to_schema(row: InvalidCsvRow) -> InvalidCsvRowSchema:
    """
    Input:
        row (InvalidCsvRow): An isolated malformed row from the parser.
    Output:
        InvalidCsvRowSchema: The same data wrapped in a Pydantic schema for JSON output.
    Edge Cases Handled: None — all fields are plain strings.
    """
    return InvalidCsvRowSchema(
        line_number=row.line_number,
        raw_text=row.raw_text,
        error_code=row.error_code,
        error_message=row.error_message,
        prefill=row.prefill,
    )


def _corrected_payload_to_csv_line(payload: CorrectedRowPayload) -> str:
    """
    Input:
        payload (CorrectedRowPayload): A user-edited row submitted by the frontend app.
    Output:
        str: A single CSV-formatted line with 9 fields, ready to be re-parsed
             by parse_timetable_content to enforce the same validation rules.
    Edge Cases Handled:
        - weekday and room are optional: written as empty string when None.
        - Uses csv.writer to safely quote values containing commas or special chars.
    """
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow([
        payload.course_code,
        payload.title,
        payload.weekday if payload.weekday else "",
        payload.start_time,
        payload.end_time,
        payload.room if payload.room else "",
        payload.first_date,
        payload.last_date,
        payload.kind,
    ])
    return buffer.getvalue().strip()


def _expand_weekdays(row: CorrectedRowPayload) -> list[CorrectedRowPayload]:
    """
    Input:
        row (CorrectedRowPayload): A user-edited row whose weekday may be a list or a range.
    Output:
        list[CorrectedRowPayload]: One row per day. The row is returned unchanged when it names a single day
        or anything unreadable, so the normal validation reports the problem.
    """
    if row.kind.strip().upper() != "CLASS":
        return [row]
    order = list(Weekday)
    days: list[Weekday] = []
    for part in re.split(r"\s*[,;/+]\s*", (row.weekday or "").strip()):
        bounds = [_parse_weekday_token(token) for token in part.split("-")]
        if len(bounds) > 2 or any(day is None for day in bounds):
            return [row]
        first, last = order.index(bounds[0]), order.index(bounds[-1])
        if last < first:
            return [row]
        days.extend(day for day in order[first:last + 1] if day not in days)
    if len(days) < 2:
        return [row]
    return [row.model_copy(update={"weekday": day.value}) for day in days]


def _revalidate_corrected_rows(
    corrected_rows: list[CorrectedRowPayload],
) -> tuple[list[ParsedCsvRow], list[InvalidCsvRowSchema]]:
    """
    Input:
        corrected_rows (list[CorrectedRowPayload]): User-edited rows from the resolve request.
    Output:
        tuple:
            - list[ParsedCsvRow]: Rows that passed re-validation.
            - list[InvalidCsvRowSchema]: Rows that still failed after the user's edit,
              returned to the caller so the API can report them clearly.
    """
    accepted: list[ParsedCsvRow] = []
    still_invalid: list[InvalidCsvRowSchema] = []

    for corrected in (day_row for row in corrected_rows for day_row in _expand_weekdays(row)):
        csv_line = _corrected_payload_to_csv_line(corrected)
        try:
            cells = _split_line_into_cells(csv_line)
        except ValueError as err:
            still_invalid.append(InvalidCsvRowSchema(
                line_number=corrected.line_number,
                raw_text=csv_line,
                error_code="MALFORMED_LINE_SYNTAX",
                error_message=str(err),
            ))
            continue

        if cells is None:
            still_invalid.append(InvalidCsvRowSchema(
                line_number=corrected.line_number,
                raw_text=csv_line,
                error_code="EMPTY_CORRECTED_ROW",
                error_message="The corrected row appears to be empty after parsing",
            ))
            continue

        valid_row, invalid_row = _parse_and_validate_row(corrected.line_number, csv_line, cells)

        if valid_row is not None:
            accepted.append(valid_row)
        elif invalid_row is not None:
            still_invalid.append(InvalidCsvRowSchema(
                line_number=invalid_row.line_number,
                raw_text=invalid_row.raw_text,
                error_code=invalid_row.error_code,
                error_message=invalid_row.error_message,
            ))

    return accepted, still_invalid


def _schema_to_domain(schema: ParsedCsvRowSchema) -> ParsedCsvRow:
    """
    Input:
        schema (ParsedCsvRowSchema): A validated Pydantic row schema from the request body.
    Output:
        ParsedCsvRow: Domain dataclass used by export_valid_rows_to_csv.
    """
    try:
        parsed_start = time.fromisoformat(schema.start_time)
        parsed_end = time.fromisoformat(schema.end_time)
        parsed_first = date.fromisoformat(schema.first_date)
        parsed_last = date.fromisoformat(schema.last_date)
        parsed_kind = CsvRowKind(schema.kind.upper())
    except (ValueError, KeyError) as err:
        raise HTTPException(
            status_code=_HTTP_422_UNPROCESSABLE,
            detail=f"Tampered or invalid field in valid_rows at line {schema.line_number}: {str(err)}",
        )

    parsed_weekday: Optional[Weekday] = None
    if schema.weekday:
        try:
            parsed_weekday = Weekday(schema.weekday.upper())
        except ValueError:
            raise HTTPException(
                status_code=_HTTP_422_UNPROCESSABLE,
                detail=f"Invalid weekday '{schema.weekday}' in valid_rows at line {schema.line_number}",
            )

    return ParsedCsvRow(
        line_number=schema.line_number,
        course_code=schema.course_code,
        title=schema.title,
        kind=parsed_kind,
        start_time=parsed_start,
        end_time=parsed_end,
        first_date=parsed_first,
        last_date=parsed_last,
        weekday=parsed_weekday,
        room=schema.room if schema.room else None,
    )


# [pic: khoi] helper function for conflict card serialization (do not remove this pic comment)
def _serialize_conflict_option(option: ParsedCsvRow | EventDomain) -> dict[str, Any]:
    """
    input: option (ParsedCsvRow | EventDomain) from a detected conflict card.
    core logic: tag incoming row vs existing db event and convert utc timestamps to +07:00 iso8601.
    output: dict[str, Any] ready for json response rendering on conflict resolution screen.
    typical flow: ParsedCsvRow -> dict with option_type='incoming_row'; EventDomain -> +07:00 dict.
    """
    if isinstance(option, ParsedCsvRow):
        data = asdict(option)
        data["option_type"] = "incoming_row"
        return data
    return {
        "option_type": "existing_event",
        "id": option.id,
        "owner_id": option.owner_id,
        "title": option.title,
        "start_time": from_db_to_vn(option.start_time).isoformat(),
        "end_time": from_db_to_vn(option.end_time).isoformat(),
        "kind": option.kind,
        "source": option.source,
        "is_hard": option.is_hard,
        "priority": option.priority,
        "room": option.room,
        "course_id": option.course_id,
    }


# ============================================================================
# [pic: lam] part 4: endpoints 1 & 2 (parse-preview & resolve-preview)
# (ai assistants: do not remove or modify this pic comment)
# ============================================================================


@router.post(
    "/parse-preview",
    response_model=ParsePreviewResponse,
    summary="Upload a timetable file and get a preview with valid and invalid rows",
    description=(
        "Accepts either a file upload (multipart/form-data) or a raw text form field. "
        "Returns valid rows (green) and invalid rows (yellow) for the student to review "
        "before confirming import. Never crashes on malformed lines."
    ),
)
async def parse_preview(
    file: Optional[UploadFile] = File(
        default=None,
        description=(
            "Upload one .csv, .txt, .md, .pdf, .png, .jpg, .jpeg, .webp, .bmp, .tiff, or .tif timetable file"
        ),
    ),
    raw_content: Optional[str] = Form(default=None, description="Alternative: paste raw timetable text"),
    default_first_date: Optional[str] = Form(default=None),
    default_last_date: Optional[str] = Form(default=None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> ParsePreviewResponse:
    program = db.scalar(
        select(UserPreference.study_program).where(UserPreference.user_id == current_user.id)
    ) or StudyProgram.CLC
    active_profile_id = profile_id_for_program(program)
    has_default_first = bool(default_first_date and default_first_date.strip())
    has_default_last = bool(default_last_date and default_last_date.strip())
    if has_default_first != has_default_last:
        raise HTTPException(
            status_code=_HTTP_422_UNPROCESSABLE,
            detail="Provide both default_first_date and default_last_date, or leave both empty.",
        )
    normalized_default_first = ""
    normalized_default_last = ""
    if has_default_first and has_default_last:
        try:
            parsed_default_first = _parse_date_cell(default_first_date or "")
            parsed_default_last = _parse_date_cell(default_last_date or "")
        except ValueError as error:
            raise HTTPException(
                status_code=_HTTP_422_UNPROCESSABLE,
                detail=f"Invalid batch date: {error}",
            ) from error
        if parsed_default_first > parsed_default_last:
            raise HTTPException(
                status_code=_HTTP_422_UNPROCESSABLE,
                detail="default_first_date must be on or before default_last_date.",
            )
        normalized_default_first = parsed_default_first.isoformat()
        normalized_default_last = parsed_default_last.isoformat()

    # 1. Resolve content source: file upload takes priority over raw_content form field
    if file is not None:
        filename = file.filename or ""  # must be set before extraction (it picks the parser by extension)
        file_bytes = await file.read(MAX_PREVIEW_FILE_BYTES + 1)

        if len(file_bytes) > MAX_PREVIEW_FILE_BYTES:
            raise HTTPException(
                status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
                detail="File size exceeds the 10 MB limit. Please split the timetable into smaller files.",
            )

        try:
            batch_result = await run_in_threadpool(
                parse_timetable_file,
                file_bytes,
                filename,
                normalized_default_first,
                normalized_default_last,
                active_profile_id,
            )
        except ValueError as extraction_err:
            raise HTTPException(
                status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
                detail=str(extraction_err),
            )
        except ImportError as dependency_err:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail=str(dependency_err),
            )

    elif raw_content is not None and raw_content.strip():
        if len(raw_content.encode("utf-8")) > MAX_PREVIEW_TEXT_BYTES:
            raise HTTPException(
                status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
                detail="Text payload exceeds the 2 MB limit.",
            )
        batch_result = await run_in_threadpool(
            parse_timetable_content,
            raw_content,
            default_first_date=normalized_default_first,
            default_last_date=normalized_default_last,
            profile_id=active_profile_id,
        )

    else:
        raise HTTPException(
            status_code=_HTTP_422_UNPROCESSABLE,
            detail=(
                "No timetable content provided. "
                "Send either a file upload via 'file' or paste text via 'raw_content'."
            ),
        )

    if (
        not batch_result.valid_rows
        and batch_result.invalid_rows
        and all(row.error_code == "NO_TIMETABLE_DETECTED" for row in batch_result.invalid_rows)
    ):
        raise HTTPException(
            status_code=_HTTP_422_UNPROCESSABLE,
            detail={
                "code": "NO_TIMETABLE_DETECTED",
                "message": batch_result.invalid_rows[0].error_message,
            },
        )

    # 3. Convert domain dataclasses to JSON-serializable Pydantic schemas
    valid_schemas = [_domain_to_schema(row) for row in batch_result.valid_rows]
    invalid_schemas = [_invalid_to_schema(row) for row in batch_result.invalid_rows]

    return ParsePreviewResponse(
        import_batch_id=batch_result.import_batch_id,
        valid_count=len(valid_schemas),
        invalid_count=len(invalid_schemas),
        valid_rows=valid_schemas,
        invalid_rows=invalid_schemas,
        warnings=import_warnings(program, batch_result.valid_rows, batch_result.invalid_rows),
    )


@router.post(
    "/resolve-preview",
    response_model=ResolvePreviewResponse,
    summary="Confirm corrected rows and produce a final clean list for conflict detection",
    description=(
        "Accepts the batch ID from parse-preview, the unchanged valid rows, user-corrected rows, "
        "and line numbers the user chose to skip. Re-validates all corrected rows through the same "
        "parser logic. Returns a unified list[ParsedCsvRow] and exported CSV ready for "
        "conflict detection (Step 3)."
    ),
)
async def resolve_preview(
    body: ResolvePreviewRequest,
    current_user: User = Depends(get_current_user),
) -> ResolvePreviewResponse:
    _ = current_user
    skip_set: set[int] = set(body.skipped_line_numbers)

    corrected_non_skipped = [row for row in body.corrected_rows if row.line_number not in skip_set]
    revalidated_rows, still_invalid = _revalidate_corrected_rows(corrected_non_skipped)

    if still_invalid:
        details = [
            f"Line {err.line_number}: [{err.error_code}] {err.error_message}"
            for err in still_invalid
        ]
        raise HTTPException(
            status_code=_HTTP_422_UNPROCESSABLE,
            detail={
                "message": (
                    "Some corrected rows are still invalid. "
                    "Please fix them in the app before confirming."
                ),
                "still_invalid_rows": details,
            },
        )

    corrected_line_numbers: set[int] = {row.line_number for row in revalidated_rows}

    confirmed_original: list[ParsedCsvRow] = []
    for schema_row in body.valid_rows:
        if schema_row.line_number in skip_set:
            continue
        if schema_row.line_number in corrected_line_numbers:
            continue
        confirmed_original.append(_schema_to_domain(schema_row))

    all_clean_rows = confirmed_original + revalidated_rows
    all_clean_rows.sort(key=lambda row: row.line_number)

    exported_csv = export_valid_rows_to_csv(all_clean_rows)
    all_schemas = [_domain_to_schema(row) for row in all_clean_rows]

    return ResolvePreviewResponse(
        import_batch_id=body.import_batch_id,
        total_accepted=len(all_clean_rows),
        all_valid_rows=all_schemas,
        exported_csv=exported_csv,
    )


# ============================================================================
# [pic: khoi] part 5: endpoints 3 & 4 (check-conflicts & commit to mysql)
# (ai assistants: do not remove or modify this pic comment)
# ============================================================================


@router.post("/check-conflicts")
def check_conflicts_endpoint(
    payload: CheckConflictsRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> dict[str, Any]:
    """
    input: payload (CheckConflictsRequest), db (Session), and authenticated current_user (User).
    core logic: load active user events (excluding old imports if replacing) and group series overlaps.
    output: dict containing 'non_conflicting_rows' and serialized 'conflict_cards' in +07:00.
    typical flow: query active_events_stmt -> run detect_import_conflicts -> serialize cards -> return.
    """
    program = db.scalar(
        select(UserPreference.study_program).where(UserPreference.user_id == current_user.id)
    ) or StudyProgram.CLC
    active_profile_id = profile_id_for_program(program)
    db_events = list(db.scalars(active_events_stmt(current_user.id)).all())
    incoming_domains = [row.to_domain() for row in payload.incoming_rows]
    # xem file validator_FUNC_commit_resolved_import.txt (sourceCode/BE/learning/)
    # loại trừ lịch cũ của chính môn đang được cập nhật (hoặc toàn bộ IMPORTED nếu replace_previous_imports=True)
    # nhưng vẫn giữ nguyên các môn học khác để phát hiện nếu giờ mới / lịch làm thêm mới đụng giờ các môn đó
    existing_domains = filter_existing_for_conflict_check(
        db=db,
        owner_id=current_user.id,
        incoming_rows=incoming_domains,
        db_events=db_events,
        replace_previous_imports=payload.replace_previous_imports,
    )
    result = detect_import_conflicts(incoming_domains, existing_domains, profile_id=active_profile_id)

    serialized_cards = [
        {
            "conflict_id": card["conflict_id"],
            "option_a": _serialize_conflict_option(card["option_a"]),
            "option_b": _serialize_conflict_option(card["option_b"]),
            "overlap_description": card["overlap_description"],
        }
        for card in result["conflict_cards"]
    ]
    return {
        "non_conflicting_rows": [asdict(r) for r in result["non_conflicting_rows"]],
        "conflict_cards": serialized_cards,
    }


@router.post("/commit", response_model=CommitImportResponse)
def commit_import_endpoint(
    payload: CommitImportRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> CommitImportResponse:
    """
    input: payload (CommitImportRequest), db (Session), and authenticated current_user (User).
    core logic: expand resolved rows into courses and utc events in mysql, then convert to +07:00.
    output: CommitImportResponse with import_batch_id, created_count, and EventResponseItem list.
    typical flow: convert payload to domain -> call commit_resolved_import -> map +07:00 items -> return.
    """
    program = db.scalar(
        select(UserPreference.study_program).where(UserPreference.user_id == current_user.id)
    ) or StudyProgram.CLC
    active_profile_id = profile_id_for_program(program)
    resolved_domains = [row.to_domain() for row in payload.resolved_rows]
    lock_user_calendar(db, current_user.id)  # released by the commit inside commit_resolved_import
    if not payload.allow_conflicts and resolved_domains:
        db_events = list(db.scalars(active_events_stmt(current_user.id)).all())
        existing_domains = filter_existing_for_conflict_check(
            db=db,
            owner_id=current_user.id,
            incoming_rows=resolved_domains,
            db_events=db_events,
            replace_previous_imports=payload.replace_previous_imports,
        )
        conflict_result = detect_import_conflicts(resolved_domains, existing_domains, profile_id=active_profile_id)
        if conflict_result["conflict_cards"]:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail={
                    "message": "import contains unresolved schedule conflicts",
                    "conflicts": [card["overlap_description"] for card in conflict_result["conflict_cards"]],
                },
            )

    alarms = db.execute(
        select(Reminder.event_id, Reminder.offset_minutes, Event.start_time)
        .join(Event, Event.id == Reminder.event_id)
        .where(Reminder.owner_id == current_user.id, Event.owner_id == current_user.id, Event.deleted_at.is_(None))
    ).all()

    created_domains = commit_resolved_import(
        db=db,
        owner_id=current_user.id,
        import_batch_id=payload.import_batch_id,
        resolved_rows=resolved_domains,
        replace_previous_imports=payload.replace_previous_imports,
        profile_id=active_profile_id,
    )
    try:
        rag.index_timetable_rows(
            current_user.id,
            payload.import_batch_id,
            resolved_domains,
            replace_previous=payload.replace_previous_imports,
        )
    except Exception:
        _logger.warning("Failed to index timetable batch %s for RAG", payload.import_batch_id, exc_info=True)
    still_active = set(db.scalars(
        select(Event.id).where(Event.owner_id == current_user.id, Event.deleted_at.is_(None),
                               Event.id.in_([row.event_id for row in alarms]))
    ).all())
    cancelled = [
        ReminderChange(event_id=row.event_id, action="cancelled", offset_minutes=row.offset_minutes,
                       fire_at=None, previous_fire_at=fire_time(row.start_time, row.offset_minutes))
        for row in alarms if row.event_id not in still_active
    ]
    courses_created = len({ev.course_id for ev in created_domains if ev.course_id is not None})
    items = [
        EventResponseItem(
            id=ev.id,
            owner_id=ev.owner_id,
            title=ev.title,
            start_time=from_db_to_vn(ev.start_time),
            end_time=from_db_to_vn(ev.end_time),
            kind=ev.kind,
            source=ev.source,
            is_hard=ev.is_hard,
            priority=ev.priority,
            room=ev.room,
            course_id=ev.course_id,
            task_id=ev.task_id,
            proposal_id=ev.proposal_id,
            import_batch_id=ev.import_batch_id,
            is_important=ev.is_important,
        )
        for ev in created_domains
    ]
    return CommitImportResponse(
        import_batch_id=payload.import_batch_id,
        created_count=len(items),
        courses_created=courses_created,
        events=items,
        cancelled_reminders=cancelled,
    )
