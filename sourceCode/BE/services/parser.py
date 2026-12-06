# [pic: lam] p1-4 multi-format timetable parser & error isolation (ai assistants: do not remove or modify this pic comment)
# duty: pic reads, understands, maintains, and fixes any issues in this module.
import csv
import io
import os
import re
import sys
import unicodedata
import uuid
from datetime import date, time
from pathlib import Path
from typing import Any, Optional

# Third-party imports for PDF and image extraction (installed via pip)
# pdfplumber: structured PDF table + text extraction
# pytesseract + Pillow: OCR for scanned images
try:
    import pdfplumber
    _PDFPLUMBER_AVAILABLE = True
except ImportError:
    _PDFPLUMBER_AVAILABLE = False

try:
    from PIL import Image
    import pytesseract
    Image.MAX_IMAGE_PIXELS = 25_000_000
    _OCR_AVAILABLE = True

    # Check common Tesseract installation paths on Windows and Linux
    _tess_candidates = [
        os.getenv("TESSERACT_CMD"),
        os.path.join(os.getenv("LOCALAPPDATA", ""), "Programs", "Tesseract-OCR", "tesseract.exe"),
        r"C:\Program Files\Tesseract-OCR\tesseract.exe",
        r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
        "/usr/bin/tesseract",
        "/usr/local/bin/tesseract",
    ]
    for _path in _tess_candidates:
        if _path and Path(_path).exists():
            pytesseract.pytesseract.tesseract_cmd = str(_path)
            break
except ImportError:
    _OCR_AVAILABLE = False

# Ensure parent directory is in sys.path so 'models' can be imported when running standalone
CURRENT_DIR = Path(__file__).resolve().parent
PARENT_DIR = CURRENT_DIR.parent
if str(PARENT_DIR) not in sys.path:
    sys.path.insert(0, str(PARENT_DIR))

from models import (
    CsvRowKind,
    InvalidCsvRow,
    ParseBatchResult,
    ParsedCsvRow,
    Weekday,
)
from services.academic_profile import (
    DAI_TRA_PROFILE_ID,
    DEFAULT_PROFILE_ID,
    infer_semester_end_for_start_date,
    load_profile,
    resolve_period_to_clock,
    resolve_semester_dates,
)

MAX_PDF_PAGES = int(os.getenv("MAX_PDF_PAGES", "20"))
OCR_TIMEOUT_SECONDS = int(os.getenv("OCR_TIMEOUT_SECONDS", "15"))


def _validate_file_magic_bytes(file_bytes: bytes, extension: str) -> None:
    """verify leading magic bytes match the declared PDF or raster image extension."""
    ext = extension.lower()
    if ext == ".pdf":
        if not file_bytes.lstrip().startswith(b"%PDF-"):
            raise ValueError("Failed to read PDF: invalid or mismatched PDF signature.")
        return
    if ext == ".png":
        ok = file_bytes.startswith(b"\x89PNG\r\n\x1a\n")
    elif ext in (".jpg", ".jpeg"):
        ok = file_bytes.startswith(b"\xff\xd8\xff")
    elif ext == ".bmp":
        ok = file_bytes.startswith(b"BM")
    elif ext == ".webp":
        ok = len(file_bytes) >= 12 and file_bytes[:4] == b"RIFF" and file_bytes[8:12] == b"WEBP"
    elif ext in (".tif", ".tiff"):
        ok = len(file_bytes) >= 4 and file_bytes[:4] in (b"II*\x00", b"MM\x00*")
    else:
        return
    if not ok:
        raise ValueError(f"Cannot read image file: invalid or mismatched {ext} signature.")

# Standard mapping to normalize weekday names across various input styles
WEEKDAY_LOOKUP: dict[str, Weekday] = {
    "MON": Weekday.MON,
    "MON.": Weekday.MON,
    "MONDAY": Weekday.MON,
    "TUES": Weekday.TUE,
    "WED.": Weekday.WED,
    "THURS": Weekday.THU,
    "THUR": Weekday.THU,
    "T2": Weekday.MON,
    "THU 2": Weekday.MON,
    "THỨ 2": Weekday.MON,
    "THỨ HAI": Weekday.MON,
    "THU HAI": Weekday.MON,
    "TUE": Weekday.TUE,
    "TUESDAY": Weekday.TUE,
    "T3": Weekday.TUE,
    "THU 3": Weekday.TUE,
    "THỨ 3": Weekday.TUE,
    "THỨ BA": Weekday.TUE,
    "THU BA": Weekday.TUE,
    "WED": Weekday.WED,
    "WEDNESDAY": Weekday.WED,
    "T4": Weekday.WED,
    "THU 4": Weekday.WED,
    "THỨ 4": Weekday.WED,
    "THỨ TƯ": Weekday.WED,
    "THU TU": Weekday.WED,
    "THU": Weekday.THU,
    "THURSDAY": Weekday.THU,
    "T5": Weekday.THU,
    "THU 5": Weekday.THU,
    "THỨ 5": Weekday.THU,
    "THỨ NĂM": Weekday.THU,
    "THU NAM": Weekday.THU,
    "FRI": Weekday.FRI,
    "FRIDAY": Weekday.FRI,
    "T6": Weekday.FRI,
    "THU 6": Weekday.FRI,
    "THỨ 6": Weekday.FRI,
    "THỨ SÁU": Weekday.FRI,
    "THU SAU": Weekday.FRI,
    "SAT": Weekday.SAT,
    "SATURDAY": Weekday.SAT,
    "T7": Weekday.SAT,
    "THU 7": Weekday.SAT,
    "THỨ 7": Weekday.SAT,
    "THỨ BẢY": Weekday.SAT,
    "THU BAY": Weekday.SAT,
    "SUN": Weekday.SUN,
    "SUNDAY": Weekday.SUN,
    "CN": Weekday.SUN,
    "CHU NHAT": Weekday.SUN,
    "CHỦ NHẬT": Weekday.SUN,
}

# Header aliases used by common university timetable exports. These aliases
# are only used to map a table into the existing ParsedCsvRow contract.
_TABLE_HEADER_ALIASES: dict[str, str] = {
    "ma": "course_code",
    "code": "course_code",
    "ma lop": "course_code",
    "malop": "course_code",
    "lop hp": "course_code",
    "ma mh": "course_code",
    "mamh": "course_code",
    "ma mon": "course_code",
    "mamon": "course_code",
    "ma mon hoc": "course_code",
    "mamonhoc": "course_code",
    "ma hp": "course_code",
    "mahp": "course_code",
    "ma hoc phan": "course_code",
    "mahocphan": "course_code",
    "course code": "course_code",
    "coursecode": "course_code",
    "course id": "course_code",
    "courseid": "course_code",
    "subject code": "course_code",
    "subjectcode": "course_code",
    "ten mh": "title",
    "tenmh": "title",
    "ten mon": "title",
    "tenmon": "title",
    "ten mon hoc": "title",
    "tenmonhoc": "title",
    "ten hoc phan": "title",
    "tenhocphan": "title",
    "ten hoc phan hoc": "title",
    "course name": "title",
    "coursename": "title",
    "subject name": "title",
    "subjectname": "title",
    "title": "title",
    "mon": "title",
    "mon hoc": "title",
    "ten": "title",
    "ten su kien": "title",
    "su kien": "title",
    "noi dung": "title",
    "subject": "title",
    "course": "title",
    "event": "title",
    "name": "title",
    "thu": "weekday",
    "thu hoc": "weekday",
    "ngay trong tuan": "weekday",
    "weekday": "weekday",
    "day of week": "weekday",
    "day": "weekday",
    "gio bat dau": "start_time",
    "start time": "start_time",
    "gio ket thuc": "end_time",
    "end time": "end_time",
    "tu gio": "start_time",
    "bat dau": "start_time",
    "start": "start_time",
    "den gio": "end_time",
    "ket thuc": "end_time",
    "end": "end_time",
    "phong": "room",
    "phong hoc": "room",
    "room": "room",
    "classroom": "room",
    "dia diem": "room",
    "location": "room",
    "co so": "room",
    "phong thi": "room",
    "giang duong": "room",
    "place": "room",
    "ngay bat dau": "first_date",
    "tu ngay": "first_date",
    "tuan bat dau": "first_date",
    "tuanbatdau": "first_date",
    "start week": "first_date",
    "first date": "first_date",
    "start date": "first_date",
    "from": "first_date",
    "from date": "first_date",
    "begin date": "first_date",
    "ngay mo": "first_date",
    "bat dau ngay": "first_date",
    "ngay ket thuc": "last_date",
    "den ngay": "last_date",
    "last date": "last_date",
    "end date": "last_date",
    "to": "last_date",
    "to date": "last_date",
    "finish date": "last_date",
    "ket thuc ngay": "last_date",
    "date range": "date_range",
    "khoang ngay": "date_range",
    "thoi gian hoc": "date_range",
    "kind": "kind",
    "loai": "kind",
    "loai lich": "kind",
    "loai su kien": "kind",
    "event type": "kind",
    "hoc ky": "semester",
    "hocky": "semester",
    "semester": "semester",
    "term": "semester",
    "lich lt": "lecture_schedule",
    "lichlt": "lecture_schedule",
    "lich ly thuyet": "lecture_schedule",
    "ly thuyet": "lecture_schedule",
    "lecture schedule": "lecture_schedule",
    "theory schedule": "lecture_schedule",
    "lich th": "practice_schedule",
    "lichth": "practice_schedule",
    "lich thuc hanh": "practice_schedule",
    "thuc hanh": "practice_schedule",
    "practice schedule": "practice_schedule",
    "lab schedule": "practice_schedule",
    "lich hoc": "schedule",
    "lichhoc": "schedule",
    "thoi khoa bieu": "schedule",
    "time range": "schedule_time_range",
    "time": "schedule_time_range",
    "time slot": "schedule_time_range",
    "period": "schedule_time_range",
    "gio": "schedule_time_range",
    "gio hoc": "schedule_time_range",
    "khung gio": "schedule_time_range",
    "thoi gian": "schedule_time_range",
    "schedule": "schedule",
    "timetable": "schedule",
}

_SCHEDULE_WEEKDAY_RE = re.compile(
    r"(?<![A-Z0-9])(?:THỨ\s*[2-7]|THU\s*[2-7]|T\s*[2-7]|CN|CHỦ\s*NHẬT|CHU\s*NHAT|"
    r"THỨ\s*HAI|THU\s*HAI|THỨ\s*BA|THU\s*BA|THỨ\s*TƯ|THU\s*TU|THỨ\s*NĂM|THU\s*NAM|THỨ\s*SÁU|THU\s*SAU|THỨ\s*BẢY|THU\s*BAY|"
    r"MONDAY|MON|TUESDAY|TUE|WEDNESDAY|WED|THURSDAY|THU|FRIDAY|FRI|"
    r"SATURDAY|SAT|SUNDAY|SUN)(?![A-Z0-9])",
    re.IGNORECASE,
)
_TIME_RANGE_RE = re.compile(
    r"(?<!\d)((?:\d{1,2}(?:[:.]\d{2}|[hHgG]\d{0,2}))\s*(?:AM|PM)?)"
    r"\s*[-–—]\s*"
    r"((?:\d{1,2}(?:[:.]\d{2}|[hHgG]\d{0,2}))\s*(?:AM|PM)?)(?!\d)",
    re.IGNORECASE,
)
_PERIOD_PAREN_RE = re.compile(
    r"\(\s*(\d{1,2}(?:\.5)?)\s*[-–—]\s*(\d{1,2}(?:\.5)?)\s*\)"
)
_PERIOD_KEYWORD_RE = re.compile(
    r"\b(?:ti[eếệ]t|tiet|period|periods)\s*[:.]?\s*(\d{1,2}(?:\.5)?)\s*[-–—]\s*(\d{1,2}(?:\.5)?)\b",
    re.IGNORECASE,
)


def _split_line_into_cells(raw_line: str) -> Optional[list[str]]:
    """
    Input:
        raw_line (str): A single line of text from the uploaded timetable file.
    Output:
        Optional[list[str]]: List of cell values stripped of leading/trailing spaces,
                             or None if the line is empty or is a Markdown divider.
    Edge Cases Handled:
        - Completely blank lines or whitespace-only lines (returns None to skip).
        - Markdown table divider rows like '| --- | :---: |' (returns None to skip).
        - Markdown rows enclosed in '|' pipes.
        - Tab-separated and semicolon-separated lines.
        - Standard comma-separated lines (properly handles quotes via csv.reader).
    """
    stripped_line = raw_line.strip()
    if not stripped_line:
        # Ignore blank lines silently
        return None

    # Check if this line is a Markdown table row or divider
    if stripped_line.startswith("|") and stripped_line.endswith("|"):
        # Split by pipe and remove outermost empty elements caused by leading/trailing pipes
        raw_cells = stripped_line[1:-1].split("|")
        cleaned_cells = [cell.strip() for cell in raw_cells]

        # Check if the row is a markdown separator (e.g., '---' or ':---:')
        is_separator = True
        for cell in cleaned_cells:
            # A valid separator cell only has dashes, colons, or whitespace
            non_marker_chars = cell.replace("-", "").replace(":", "").strip()
            if non_marker_chars != "" or len(cell) == 0:
                is_separator = False
                break

        if is_separator:
            # Markdown table divider row, safe to skip
            return None

        return cleaned_cells

    # Check if tab-delimited (and has no commas)
    if "\t" in raw_line and "," not in raw_line:
        return [cell.strip() for cell in raw_line.split("\t")]

    # Check if semicolon-delimited (and has no commas)
    if ";" in raw_line and "," not in raw_line:
        reader = csv.reader([raw_line], delimiter=";")
        return [cell.strip() for cell in next(reader)]

    # Default to standard CSV parsing with comma delimiter
    try:
        reader = csv.reader([raw_line])
        return [cell.strip() for cell in next(reader)]
    except csv.Error as csv_err:
        # Raise ValueError to be caught and recorded as an InvalidCsvRow
        raise ValueError(f"Malformed CSV formatting: {str(csv_err)}")


def _is_header_row(cells: list[str]) -> bool:
    """
    Input:
        cells (list[str]): Parsed column cells from a line.
    Output:
        bool: True if the row represents the schema header, False otherwise.
    Edge Cases Handled:
        - Case insensitivity (e.g. 'Course_Code', 'COURSE_CODE').
        - Header with spaces or markdown artifacts.
    """
    if len(cells) >= 2:
        first_cell = cells[0].lower().replace(" ", "_").strip("#")
        second_cell = cells[1].lower().replace(" ", "_")
        if first_cell == "course_code" and "title" in second_cell:
            return True
    return False


def _parse_time_cell(value: str) -> time:
    """Normalize common 24-hour, Vietnamese, or AM/PM clock text to one time value.

    Input: a time cell such as '08:00', '7h30', '07.30', or '1:30 PM'.
    Output: a naive time value.
    Edge Cases Handled: Rejects ISO timezone suffixes ('08:00Z', '08:00+07:00') with ValueError
    so callers isolate malformed rows instead of crashing or stripping offsets.
    """
    normalized_value = value.strip()
    if re.search(r"(?:Z|[+-]\d{2}(?::?\d{2})?)$", normalized_value, re.IGNORECASE):
        raise ValueError(f"Timezone suffix is not allowed in time cell: {value!r}")

    am_pm_match = re.fullmatch(r"(\d{1,2}):(\d{2})\s*(AM|PM)", normalized_value, re.IGNORECASE)
    if am_pm_match is not None:
        hour, minute, meridiem = am_pm_match.groups()
        hour_value = int(hour) % 12
        if meridiem.upper() == "PM":
            hour_value += 12
        return time(hour_value, int(minute))

    clock_match = re.fullmatch(r"(\d{1,2})[:.](\d{2})", normalized_value)
    if clock_match is not None:
        hour, minute = clock_match.groups()
        return time(int(hour), int(minute))

    vietnamese_match = re.fullmatch(r"(\d{1,2})\s*[hHgG]\s*(\d{0,2})", normalized_value)
    if vietnamese_match is not None:
        hour, minute = vietnamese_match.groups()
        return time(int(hour), int(minute or "0"))

    parsed_time = time.fromisoformat(normalized_value)
    if parsed_time.tzinfo is not None:
        raise ValueError(f"Timezone suffix is not allowed in time cell: {value!r}")
    return parsed_time


def _parse_date_cell(value: str) -> date:
    """Parse supported ISO or day-first date formats into the shared date type."""
    normalized_value = value.strip()

    year_first_match = re.fullmatch(r"(\d{4})([-/])(\d{2})\2(\d{2})", normalized_value)
    if year_first_match is not None:
        year_text, _separator, month_text, day_text = year_first_match.groups()
        return date(int(year_text), int(month_text), int(day_text))

    day_first_match = re.fullmatch(
        r"(\d{1,2})([/.-])(\d{1,2})\2(\d{4})",
        normalized_value,
    )
    if day_first_match is not None:
        day_text, _separator, month_text, year_text = day_first_match.groups()
        return date(int(year_text), int(month_text), int(day_text))

    raise ValueError("Unsupported date format")


def _parse_date_range_cell(value: str) -> tuple[date, date] | None:
    parts = re.split(r"\s*(?:->|–|—|\s+-\s+|\s+to\s+|\s+đến\s+)\s*", value.strip(), maxsplit=1, flags=re.IGNORECASE)
    if len(parts) != 2:
        return None
    try:
        first, last = (_parse_date_cell(part) for part in parts)
    except ValueError:
        return None
    return (first, last) if first <= last else (last, first)


def _is_parseable_date_or_range(value: str) -> bool:
    return _parse_date_range_cell(value) is not None or _can_parse_date(value)


def _normalize_room_cell(value: str) -> str:
    normalized = value.strip()
    normalized = re.sub(
        r"^\s*(?:ph[oò]ng\s+|P\.\s*|@\s*)",
        "",
        normalized,
        flags=re.IGNORECASE,
    )
    return normalized.strip()


def _can_parse_date(value: str) -> bool:
    try:
        _parse_date_cell(value)
        return True
    except ValueError:
        return False


def _normalize_kind_token(value: str) -> Optional[CsvRowKind]:
    normalized = _normalize_header_label(value)
    aliases = {
        "class": CsvRowKind.CLASS, "lt": CsvRowKind.CLASS, "bt": CsvRowKind.CLASS, "th": CsvRowKind.CLASS,
        "ly thuyet": CsvRowKind.CLASS, "bai tap": CsvRowKind.CLASS, "thuc hanh": CsvRowKind.CLASS,
        "hoc": CsvRowKind.CLASS, "mon hoc": CsvRowKind.CLASS, "lecture": CsvRowKind.CLASS,
        "lab": CsvRowKind.CLASS, "practice": CsvRowKind.CLASS, "seminar": CsvRowKind.CLASS,
        "exam": CsvRowKind.EXAM, "thi": CsvRowKind.EXAM, "kiem tra": CsvRowKind.EXAM,
        "kt": CsvRowKind.EXAM, "giua ky": CsvRowKind.EXAM, "cuoi ky": CsvRowKind.EXAM,
        "midterm": CsvRowKind.EXAM, "final": CsvRowKind.EXAM, "quiz": CsvRowKind.EXAM,
        "test": CsvRowKind.EXAM,
        "deadline": CsvRowKind.DEADLINE, "han nop": CsvRowKind.DEADLINE,
        "nop bai": CsvRowKind.DEADLINE, "due": CsvRowKind.DEADLINE,
        "submission": CsvRowKind.DEADLINE,
        "event": CsvRowKind.EVENT, "su kien": CsvRowKind.EVENT,
        "hoat dong": CsvRowKind.EVENT, "hop": CsvRowKind.EVENT, "clb": CsvRowKind.EVENT,
        "meeting": CsvRowKind.EVENT, "activity": CsvRowKind.EVENT,
    }
    if not normalized:
        return None
    return aliases.get(normalized)


def _parse_and_validate_row(
    line_number: int,
    raw_text: str,
    cells: list[str],
) -> tuple[Optional[ParsedCsvRow], Optional[InvalidCsvRow]]:
    """
    Input:
        line_number (int): 1-indexed line number in the source file.
        raw_text (str): The original line text for diagnostic logging.
        cells (list[str]): The extracted cell strings.
    Output:
        tuple[Optional[ParsedCsvRow], Optional[InvalidCsvRow]]: Exactly one of the two will be non-None.
    Edge Cases Handled:
        - Incorrect column counts (must be exactly 9 columns).
        - course_code is optional — an empty string is accepted and stored as "".
        - Missing mandatory fields (title, kind, dates, times).
        - Invalid enum kinds (must be CLASS, EXAM, DEADLINE, EVENT).
        - DEADLINE rows with empty start_time (auto-copied from end_time).
        - DEADLINE rows with non-matching start/end time or differing dates.
        - CLASS rows with missing weekday or reversed times/dates.
        - EXAM and EVENT rows spanning multiple days or with reversed times.
        - Invalid time (HH:MM) or unsupported date formatting.
    """
    # Expected 9-column schema:
    # 0: course_code, 1: title, 2: weekday, 3: start_time, 4: end_time,
    # 5: room, 6: first_date, 7: last_date, 8: kind
    if len(cells) != 9:
        return None, InvalidCsvRow(
            line_number=line_number,
            raw_text=raw_text,
            error_code="INVALID_COLUMN_COUNT",
            error_message=f"Expected exactly 9 columns, found {len(cells)}",
        )

    course_code = cells[0].strip()
    title = cells[1].strip()
    weekday_raw = cells[2].strip().upper()
    start_time_raw = cells[3].strip()
    end_time_raw = cells[4].strip()
    room_raw = _normalize_room_cell(cells[5])
    first_date_raw = cells[6].strip()
    last_date_raw = cells[7].strip()
    kind_raw = cells[8].strip().upper()

    prefill: dict[str, str] = {  # prefill fields so fe edit modal can correct invalid rows quickly
        "course_code": course_code,
        "title": title,
        "weekday": weekday_raw,
        "start_time": start_time_raw,
        "end_time": end_time_raw,
        "room": room_raw,
        "first_date": first_date_raw,
        "last_date": last_date_raw,
        "kind": kind_raw or "CLASS",
    }

    def _invalid(error_code: str, error_message: str) -> tuple[None, InvalidCsvRow]:
        return None, InvalidCsvRow(
            line_number=line_number,
            raw_text=raw_text,
            error_code=error_code,
            error_message=error_message,
            prefill=dict(prefill),
        )
    if not title:
        return _invalid("EMPTY_TITLE", "Event or course title cannot be empty")
    row_kind: Optional[CsvRowKind] = _normalize_kind_token(kind_raw) if kind_raw else None
    if kind_raw and row_kind is None:
        return None, InvalidCsvRow(
            line_number=line_number,
            raw_text=raw_text,
            error_code="INVALID_KIND",
            error_message=(
                f"Invalid kind '{kind_raw}'. Use CLASS, EXAM, DEADLINE, EVENT, "
                "or a recognized equivalent"
            ),
        )

    # 2. Validate weekday using the same tolerant normalizer for every input route.
    parsed_weekday: Optional[Weekday] = None
    if weekday_raw:
        parsed_weekday = _parse_weekday_token(weekday_raw)
        if parsed_weekday is None:
            return None, InvalidCsvRow(
                line_number=line_number,
                raw_text=raw_text,
                error_code="INVALID_WEEKDAY",
                error_message=f"Invalid weekday '{cells[2]}'. Expected one of MON, TUE, WED, THU, FRI, SAT, SUN",
            )

    # 3. Handle DEADLINE special rule: set start_time = end_time if start_time is omitted
    # Why: Deadlines are point-in-time milestones with 0 duration in our unified events table
    if row_kind == CsvRowKind.DEADLINE:
        if not start_time_raw and end_time_raw:
            start_time_raw = end_time_raw
        elif start_time_raw and not end_time_raw:
            end_time_raw = start_time_raw
        prefill["start_time"] = start_time_raw
        prefill["end_time"] = end_time_raw

    # 5. Validate presence of time values
    if not start_time_raw:
        return _invalid("EMPTY_START_TIME", "Start time cannot be empty")

    if not end_time_raw:
        return _invalid("EMPTY_END_TIME", "End time cannot be empty")

    # Parse 24-hour HH:MM time
    try:
        parsed_start_time = _parse_time_cell(start_time_raw)
    except ValueError:
        return None, InvalidCsvRow(
            line_number=line_number,
            raw_text=raw_text,
            error_code="INVALID_START_TIME",
            error_message=f"Invalid start_time '{start_time_raw}'. Use a valid 24-hour or AM/PM time.",
        )

    try:
        parsed_end_time = _parse_time_cell(end_time_raw)
    except ValueError:
        return None, InvalidCsvRow(
            line_number=line_number,
            raw_text=raw_text,
            error_code="INVALID_END_TIME",
            error_message=f"Invalid end_time '{end_time_raw}'. Use a valid 24-hour or AM/PM time.",
        )

    # 6. Validate presence of date values
    if not first_date_raw:
        return _invalid("EMPTY_FIRST_DATE", "First date cannot be empty")

    if not last_date_raw:
        return _invalid("EMPTY_LAST_DATE", "Last date cannot be empty")

    # Accept the existing ISO format and common user-entered day-first dates.
    try:
        parsed_first_date = _parse_date_cell(first_date_raw)
    except ValueError:
        return None, InvalidCsvRow(
            line_number=line_number,
            raw_text=raw_text,
            error_code="INVALID_FIRST_DATE",
            error_message=(
                f"Invalid first_date '{first_date_raw}'. Expected YYYY-MM-DD, YYYY/MM/DD, "
                "DD/MM/YYYY, D/M/YYYY, DD-MM-YYYY, D-M-YYYY, DD.MM.YYYY, or D.M.YYYY"
            ),
        )

    try:
        parsed_last_date = _parse_date_cell(last_date_raw)
    except ValueError:
        return None, InvalidCsvRow(
            line_number=line_number,
            raw_text=raw_text,
            error_code="INVALID_LAST_DATE",
            error_message=(
                f"Invalid last_date '{last_date_raw}'. Expected YYYY-MM-DD, YYYY/MM/DD, "
                "DD/MM/YYYY, D/M/YYYY, DD-MM-YYYY, D-M-YYYY, DD.MM.YYYY, or D.M.YYYY"
            ),
        )

    if row_kind is None:
        if parsed_weekday is not None or parsed_first_date != parsed_last_date:
            row_kind = CsvRowKind.CLASS
        elif parsed_start_time == parsed_end_time:
            row_kind = CsvRowKind.DEADLINE
        else:
            row_kind = CsvRowKind.EVENT

    if row_kind == CsvRowKind.CLASS and parsed_weekday is None:
        parsed_weekday = list(Weekday)[parsed_first_date.weekday()]

    # Room is optional; store None if empty
    parsed_room: Optional[str] = room_raw if room_raw else None

    # 7. Cross-field semantic validation according to system architecture
    if row_kind == CsvRowKind.DEADLINE:
        # Deadlines must represent a point-in-time: start == end and on a single date
        if parsed_start_time != parsed_end_time:
            return _invalid(
                "DEADLINE_TIME_MISMATCH",
                f"DEADLINE requires start_time == end_time (found {start_time_raw} vs {end_time_raw})",
            )
        if parsed_first_date != parsed_last_date:
            return _invalid(
                "DEADLINE_DATE_MISMATCH",
                f"DEADLINE requires first_date == last_date (found {first_date_raw} vs {last_date_raw})",
            )

    elif row_kind == CsvRowKind.CLASS:
        # Recurring weekly class sessions must have positive duration and valid date range
        if parsed_start_time >= parsed_end_time:
            return _invalid(
                "INVALID_TIME_RANGE",
                f"CLASS start_time ({start_time_raw}) must be strictly earlier than end_time ({end_time_raw})",
            )
        if parsed_first_date > parsed_last_date:
            return _invalid(
                "INVALID_DATE_RANGE",
                f"CLASS first_date ({first_date_raw}) cannot be after last_date ({last_date_raw})",
            )

    elif row_kind in (CsvRowKind.EXAM, CsvRowKind.EVENT):
        # One-off exams and fixed events must have positive duration and occur on a single date
        if parsed_start_time >= parsed_end_time:
            return _invalid(
                "INVALID_TIME_RANGE",
                f"{row_kind.value} start_time ({start_time_raw}) must be strictly earlier than end_time ({end_time_raw})",
            )
        if parsed_first_date != parsed_last_date:
            return _invalid(
                "INVALID_DATE_RANGE",
                f"{row_kind.value} is a single-day event and requires first_date == last_date (found {first_date_raw} vs {last_date_raw})",
            )

    # All validations passed: construct clean ParsedCsvRow
    valid_row = ParsedCsvRow(
        line_number=line_number,
        course_code=course_code,
        title=title,
        kind=row_kind,
        start_time=parsed_start_time,
        end_time=parsed_end_time,
        first_date=parsed_first_date,
        last_date=parsed_last_date,
        weekday=parsed_weekday,
        room=parsed_room,
    )
    return valid_row, None


# the portal's title bar ("<student id> - <name>") sits on the header row and OCR can merge it into a column label
_HEADER_STUDENT_ID_RE = re.compile(r"^\s*\d{7,10}\s*[-–—]?\s*")
# HCMUS rooms start with a building letter; OCR reads building "I" as the digit 1 ("I.23" -> "1.23")
_OCR_ROOM_I_RE = re.compile(r"\(\s*[1l|]\.(\d{2}[A-Z]?)\b")


def _repair_ocr_rooms(table_rows: list[list[str]]) -> list[list[str]]:
    """Input: OCR table rows. Output: rows with '(1.23)' read back as '(I.23)'. Edge Cases: other rooms untouched."""
    return [[_OCR_ROOM_I_RE.sub(r"(I.\1", cell) for cell in row] for row in table_rows]


def _normalize_header_label(label: str) -> str:
    """Normalize a table heading before matching known timetable aliases.

    Input: label, one heading cell from a CSV, Markdown, PDF, or OCR table.
    Output: lowercase ASCII words with accents and punctuation removed.
    Edge Cases Handled: Vietnamese accents, the letter đ, extra spaces, and punctuation.
    """
    label = _HEADER_STUDENT_ID_RE.sub("", label)
    normalized = unicodedata.normalize("NFKD", label.lower().replace("đ", "d"))
    without_accents = "".join(
        character for character in normalized if not unicodedata.combining(character)
    )
    words = " ".join(re.sub(r"[^a-z0-9]+", " ", without_accents).split())
    for schedule_label in ("lich lt", "lich th", "lich hoc", "tuan bat dau"):  # title-bar words merged in front
        if words.endswith(" " + schedule_label):
            return schedule_label
    return words


def _map_table_headers(header_cells: list[str]) -> dict[str, int]:
    """Map recognized table headings to fields supported by ParsedCsvRow.

    Input: header_cells, cells from one candidate header row.
    Output: semantic field names mapped to their zero-based column positions.
    Edge Cases Handled: Unknown columns are ignored and duplicate aliases keep the first match.
    """
    mapped: dict[str, int] = {}
    for column_index, header in enumerate(header_cells):
        normalized_header = _normalize_header_label(header)
        field_name = _TABLE_HEADER_ALIASES.get(normalized_header)
        if field_name is not None and field_name not in mapped:
            mapped[field_name] = column_index
    return mapped


def _is_canonical_nine_column_header(header_cells: list[str]) -> bool:
    """Identify the original locked CSV header that must keep the old parser path.

    Input: header_cells, one candidate header row.
    Output: True only when all nine fields are in the original canonical order.
    Edge Cases Handled: Header case, spaces, and a UTF-8 BOM.
    """
    expected_fields = [
        "course code",
        "title",
        "weekday",
        "start time",
        "end time",
        "room",
        "first date",
        "last date",
        "kind",
    ]
    normalized_fields = [_normalize_header_label(cell) for cell in header_cells]
    return normalized_fields == expected_fields


def _table_header_is_supported(header_map: dict[str, int]) -> bool:
    """Check whether a header has enough fields to describe timetable sessions.

    Input: header_map, semantic column positions produced by _map_table_headers.
    Output: True for a course title plus schedule columns or weekday/time columns.
    Edge Cases Handled: Course code stays optional as required by the existing parser contract.
    """
    has_schedule_cell = any(
        field_name in header_map
        for field_name in (
            "lecture_schedule", "practice_schedule", "schedule", "schedule_time_range"
        )
    )
    has_split_time = all(
        field_name in header_map for field_name in ("weekday", "start_time", "end_time")
    )
    has_weekday_and_range = "weekday" in header_map and "schedule_time_range" in header_map
    return "title" in header_map and (has_schedule_cell or has_split_time or has_weekday_and_range)


def _table_cell(row: list[str], header_map: dict[str, int], field_name: str) -> str:
    """Read a table cell by semantic field name without indexing past short rows.

    Input: row, the current data row; header_map, semantic positions; field_name, requested field.
    Output: trimmed cell text, or an empty string when that field is absent.
    Edge Cases Handled: Short/ragged rows and optional columns.
    """
    column_index = header_map.get(field_name)
    if column_index is None or column_index >= len(row):
        return ""
    return row[column_index].strip()


def _parse_weekday_token(token: str) -> Optional[Weekday]:
    """Convert one recognized weekday token into the existing Weekday enum.

    Input: token, a Vietnamese or English weekday abbreviation/name.
    Output: Weekday enum value, or None when the token is not recognized.
    Edge Cases Handled: T 2 spacing, accented Vietnamese names, and common abbreviations.
    """
    normalized = re.sub(r"\s+", " ", token.strip().upper()).rstrip(".")
    if re.fullmatch(r"T\s*[2-7]", normalized):
        normalized = normalized.replace(" ", "")
    if normalized in {"2", "3", "4", "5", "6", "7", "8"}:
        normalized = str(int(normalized) - 1)
        return {
            "1": Weekday.MON,
            "2": Weekday.TUE,
            "3": Weekday.WED,
            "4": Weekday.THU,
            "5": Weekday.FRI,
            "6": Weekday.SAT,
            "7": Weekday.SUN,
        }[normalized]
    return WEEKDAY_LOOKUP.get(normalized)


def _resolve_period_match(period_match: re.Match[str], profile_id: Optional[str]) -> tuple[str, str]:
    profile = load_profile(profile_id or DAI_TRA_PROFILE_ID) or load_profile(DEFAULT_PROFILE_ID) or {}
    time_system = profile.get("time_system") or {}
    return resolve_period_to_clock(float(period_match.group(1)), float(period_match.group(2)), time_system)


def _schedule_entries_from_text(
    schedule_text: str,
    profile_id: Optional[str] = None,
) -> list[tuple[Optional[Weekday], str, str, Optional[str], Optional[str]]]:
    """Split one schedule cell into individual weekday/time/room entries.

    Input: schedule_text, for example 'T4 07:30-09:10 (C.45)' or 'T5(6-10)-P.cs2:F104'.
    Output: tuples of weekday, start, end, room, and an optional parse error.
    Edge Cases Handled: Explicit clocks, period ranges (including .5 half-periods),
    '-P.campus:room' suffixes, multiline OCR text, missing time ranges, and unknown weekdays.
    """
    entries: list[tuple[Optional[Weekday], str, str, Optional[str], Optional[str]]] = []
    weekday_matches = list(_SCHEDULE_WEEKDAY_RE.finditer(schedule_text.upper()))

    if not weekday_matches:
        if schedule_text.strip():
            entries.append((None, "", "", None, "No weekday marker was found in this schedule cell."))
        return entries

    for match_index, weekday_match in enumerate(weekday_matches):
        segment_end = len(schedule_text)
        if match_index + 1 < len(weekday_matches):
            segment_end = weekday_matches[match_index + 1].start()
        segment = schedule_text[weekday_match.start():segment_end]

        weekday = _parse_weekday_token(weekday_match.group(0))
        time_match = _TIME_RANGE_RE.search(segment)
        period_match = None if time_match is not None else (_PERIOD_PAREN_RE.search(segment) or _PERIOD_KEYWORD_RE.search(segment))
        room_segment = segment
        if period_match is not None:
            room_segment = segment[:period_match.start()] + segment[period_match.end():]

        room_match = re.search(r"\(([^()]*)\)", room_segment)
        if room_match:
            room = room_match.group(1).strip()
        else:
            labelled_room = re.search(
                r"(?:\bph[oò]ng\s+|\bP\.\s*|@\s*)([^\s,;()]+)",
                room_segment,
                re.IGNORECASE,
            )
            room = labelled_room.group(1).strip() if labelled_room else None

        if time_match is not None:
            try:
                start_text = _parse_time_cell(time_match.group(1)).strftime("%H:%M")
                end_text = _parse_time_cell(time_match.group(2)).strftime("%H:%M")
            except ValueError as error:
                entries.append((weekday, "", "", room, str(error)))
                continue
        elif period_match is not None:
            try:
                start_text, end_text = _resolve_period_match(period_match, profile_id)
            except ValueError as error:
                entries.append((weekday, "", "", room, str(error)))
                continue
        else:
            entries.append((weekday, "", "", room, "No HH:MM-HH:MM time range was found for this weekday."))
            continue
        entries.append((weekday, start_text, end_text, room, None))

    return entries


def _parse_timetable_table_rows(
    table_rows: list[list[str]],
    import_batch_id: str,
    line_number_start: int = 1,
    low_confidence_cells: Optional[set[tuple[int, int]]] = None,
    default_first_date: str = "",
    default_last_date: str = "",
    profile_id: Optional[str] = None,
) -> Optional[ParseBatchResult]:
    """Convert an aliased timetable table into the existing parser result contract.

    Input: table_rows, extracted row/cell strings; import_batch_id, the current batch ID;
    line_number_start, first unique output line number for expanded sessions;
    low_confidence_cells, optional OCR cells that need human confirmation.
    Output: ParseBatchResult when a supported header is found, otherwise None.
    Edge Cases Handled: Repeated headers, merged course cells, multiple schedule cells,
    empty schedules, missing semester dates, and ragged rows.
    """
    header_position: Optional[int] = None
    header_map: dict[str, int] = {}

    for candidate_index, candidate_row in enumerate(table_rows[:6]):
        candidate_map = _map_table_headers(candidate_row)
        if _table_header_is_supported(candidate_map):
            header_position = candidate_index
            header_map = candidate_map
            break

    if header_position is None:
        return None

    if _is_canonical_nine_column_header(table_rows[header_position]):
        return None

    neutral_date_columns: list[int] = []
    if "first_date" not in header_map and "last_date" not in header_map:
        mapped_columns = set(header_map.values())
        neutral_groups: dict[str, list[int]] = {}
        for column_index, heading in enumerate(table_rows[header_position]):
            if column_index in mapped_columns:
                continue
            normalized_heading = _normalize_header_label(heading)
            neutral_match = re.fullmatch(r"(date|moc|khung ngay) ([12ab])", normalized_heading)
            if neutral_match:
                neutral_groups.setdefault(neutral_match.group(1), []).append(column_index)
        named_neutral_pair = next(
            (columns for columns in neutral_groups.values() if len(columns) == 2),
            None,
        )
        if named_neutral_pair is not None:
            neutral_date_columns = named_neutral_pair

        for column_index, heading in enumerate(table_rows[header_position]):
            if column_index in mapped_columns or neutral_date_columns:
                continue
            nonempty_values = [
                row[column_index].strip()
                for row in table_rows[header_position + 1:]
                if column_index < len(row) and row[column_index].strip()
            ]
            if not nonempty_values:
                continue
            valid_date_count = sum(
                1 for value in nonempty_values
                if _is_parseable_date_or_range(value)
            )
            if valid_date_count / len(nonempty_values) >= 0.8:
                neutral_date_columns.append(column_index)

    has_schedule_columns = any(
        field_name in header_map
        for field_name in (
            "lecture_schedule", "practice_schedule", "schedule", "schedule_time_range"
        )
    )
    valid_rows: list[ParsedCsvRow] = []
    invalid_rows: list[InvalidCsvRow] = []
    next_line_number = line_number_start
    previous_course_code = ""
    previous_title = ""
    previous_semester = ""
    _ = low_confidence_cells  # kept for caller signature compatibility; UI warnings are suppressed

    for table_row in table_rows[header_position + 1:]:
        if not any(cell.strip() for cell in table_row):
            continue

        repeated_header_map = _map_table_headers(table_row)
        if _table_header_is_supported(repeated_header_map):
            continue

        course_code = _table_cell(table_row, header_map, "course_code")
        title = _table_cell(table_row, header_map, "title")
        semester = _table_cell(table_row, header_map, "semester")

        if has_schedule_columns:
            if not course_code:
                course_code = previous_course_code
            if not title:
                title = previous_title
            if not semester:
                semester = previous_semester

        if course_code:
            previous_course_code = course_code
        if title:
            previous_title = title
        if semester:
            previous_semester = semester

        first_date = _table_cell(table_row, header_map, "first_date")
        last_date = _table_cell(table_row, header_map, "last_date")
        room = _table_cell(table_row, header_map, "room") or None
        kind = _table_cell(table_row, header_map, "kind")
        raw_text = " | ".join(cell.strip() for cell in table_row)

        schedule_entries: list[
            tuple[Optional[Weekday], str, str, Optional[str], Optional[str]]
        ] = []
        if has_schedule_columns:
            for field_name in ("lecture_schedule", "practice_schedule", "schedule"):
                schedule_cell = _table_cell(table_row, header_map, field_name)
                if schedule_cell:
                    schedule_entries.extend(_schedule_entries_from_text(schedule_cell, profile_id=profile_id))
            time_range_cell = _table_cell(table_row, header_map, "schedule_time_range")
            if time_range_cell:
                weekday_text = _table_cell(table_row, header_map, "weekday")
                if weekday_text:
                    schedule_entries.extend(
                        _schedule_entries_from_text(f"{weekday_text} {time_range_cell}", profile_id=profile_id)
                    )
                else:
                    schedule_entries.extend(
                        (None, match.group(1), match.group(2), None, None)
                        for match in _TIME_RANGE_RE.finditer(time_range_cell)
                    )
        else:
            weekday_text = _table_cell(table_row, header_map, "weekday")
            start_text = _table_cell(table_row, header_map, "start_time")
            end_text = _table_cell(table_row, header_map, "end_time")
            row_kind_text = _table_cell(table_row, header_map, "kind").upper() or "CLASS"
            if row_kind_text in ("EXAM", "EVENT", "DEADLINE") and not weekday_text:
                if start_text or end_text:
                    schedule_entries.append((None, start_text, end_text, room, None))
            elif weekday_text or start_text or end_text:
                combined_schedule = f"{weekday_text} {start_text}-{end_text}".strip()
                schedule_entries.extend(_schedule_entries_from_text(combined_schedule, profile_id=profile_id))

        if not first_date and not last_date:
            date_range_text = _table_cell(table_row, header_map, "date_range")
            if date_range_text:
                date_range = _parse_date_range_cell(date_range_text)
                if date_range is None:
                    invalid_rows.append(InvalidCsvRow(
                        line_number=next_line_number,
                        raw_text=raw_text,
                        error_code="INVALID_DATE_RANGE_VALUE",
                        error_message="Date range must contain two supported dates.",
                    ))
                    next_line_number += 1
                    continue
                first_date, last_date = (item.isoformat() for item in date_range)

        if len(neutral_date_columns) > 2 and schedule_entries:
            invalid_rows.append(InvalidCsvRow(
                line_number=next_line_number,
                raw_text=raw_text,
                error_code="AMBIGUOUS_DATE_COLUMNS",
                error_message="More than two unlabelled date columns were found; label first_date and last_date explicitly.",
            ))
            next_line_number += 1
            continue
        if len(neutral_date_columns) == 2 and not first_date and not last_date:
            date_values = [
                table_row[column_index].strip() if column_index < len(table_row) else ""
                for column_index in neutral_date_columns
            ]
            nonempty_dates = [value for value in date_values if value]
            if len(nonempty_dates) == 1:
                invalid_rows.append(InvalidCsvRow(
                    line_number=next_line_number,
                    raw_text=raw_text,
                    error_code="AMBIGUOUS_SINGLE_DATE",
                    error_message="Only one unlabelled date was found. Enter the missing boundary date or label the columns first_date and last_date.",
                ))
                next_line_number += 1
                continue
            if len(nonempty_dates) == 2:
                try:
                    parsed_dates = sorted(_parse_date_cell(value) for value in nonempty_dates)
                except ValueError:
                    invalid_rows.append(InvalidCsvRow(
                        line_number=next_line_number,
                        raw_text=raw_text,
                        error_code="INVALID_DATE_FORMAT",
                        error_message="Both unlabelled date cells must use a supported date format.",
                    ))
                    next_line_number += 1
                    continue
                first_date, last_date = (item.isoformat() for item in parsed_dates)

        first_date = first_date or default_first_date
        last_date = last_date or default_last_date
        if (not first_date or not last_date) and semester:
            resolved_dates = resolve_semester_dates(semester, profile_id=profile_id)
            if resolved_dates is not None:
                first_date = first_date or resolved_dates[0]
                last_date = last_date or resolved_dates[1]
        if first_date and not last_date:
            normalized_kind = _normalize_kind_token(kind) if kind else CsvRowKind.CLASS
            if normalized_kind == CsvRowKind.CLASS:
                try:
                    parsed_start = _parse_date_cell(first_date)
                except ValueError:
                    parsed_start = None
                if parsed_start is not None:
                    inferred_end = infer_semester_end_for_start_date(
                        parsed_start,
                        profile_id=profile_id,
                    )
                    if inferred_end is not None:
                        last_date = inferred_end.isoformat()

        if not schedule_entries:
            invalid_rows.append(InvalidCsvRow(
                line_number=next_line_number,
                raw_text=raw_text,
                error_code=(
                    "NO_SCHEDULE_PUBLISHED" if title or course_code
                    else "NO_SCHEDULE_DETECTED"
                ),
                error_message=(
                    "This course has no published schedule. Edit it to enter the days, times and dates, or skip it."
                    if title or course_code
                    else "No recognizable schedule data was found in this row."
                ),
                prefill={
                    "course_code": course_code,
                    "title": title,
                    "weekday": "",
                    "start_time": "",
                    "end_time": "",
                    "room": room or "",
                    "first_date": first_date,
                    "last_date": last_date,
                    "kind": kind,
                },
            ))
            next_line_number += 1
            continue

        for weekday, start_text, end_text, room_from_schedule, schedule_error in schedule_entries:
            row_line_number = next_line_number
            next_line_number += 1
            if schedule_error is not None:
                invalid_rows.append(InvalidCsvRow(
                    line_number=row_line_number,
                    raw_text=raw_text,
                    error_code="UNPARSEABLE_SCHEDULE",
                    error_message=schedule_error,
                    prefill={
                        "course_code": course_code,
                        "title": title,
                        "weekday": weekday.value if weekday else "",
                        "start_time": start_text or "",
                        "end_time": end_text or "",
                        "room": room_from_schedule or room or "",
                        "first_date": first_date,
                        "last_date": last_date,
                        "kind": kind,
                    },
                ))
                continue

            normalized_cells = [
                course_code,
                " ".join(title.split()),
                weekday.value if weekday is not None else "",
                start_text,
                end_text,
                room_from_schedule or room or "",
                first_date,
                last_date,
                kind,
            ]
            valid_row, invalid_row = _parse_and_validate_row(
                row_line_number,
                raw_text,
                normalized_cells,
            )

            if invalid_row is not None:
                if semester and invalid_row.error_code in ("EMPTY_FIRST_DATE", "EMPTY_LAST_DATE"):
                    invalid_row.error_message = (
                        f"Academic term '{semester}' does not provide exact recurrence dates. "
                        "Enter first_date and last_date as YYYY-MM-DD before importing this class."
                    )
                invalid_rows.append(invalid_row)
            elif valid_row is not None:
                valid_rows.append(valid_row)

    return ParseBatchResult(
        import_batch_id=import_batch_id,
        valid_rows=valid_rows,
        invalid_rows=invalid_rows,
    )


def _table_rows_from_text(raw_content: str) -> Optional[list[list[str]]]:
    """Split text or Markdown into table rows for aliased-header detection.

    Input: raw_content, decoded timetable text.
    Output: parsed rows, or None when malformed syntax needs the legacy line error path.
    Edge Cases Handled: Quoted CSV fields, Markdown divider rows, empty files, and malformed lines.
    """
    has_markdown_rows = re.search(r"(?m)^\s*\|", raw_content) is not None
    if not has_markdown_rows:
        delimited_rows = _read_delimited_table(raw_content)
        if delimited_rows or not raw_content.strip():
            return delimited_rows
        return None

    rows: list[list[str]] = []
    for line in raw_content.splitlines():
        try:
            cells = _split_line_into_cells(line)
        except ValueError:
            return None
        if cells is not None:
            rows.append(cells)
    return rows


def _parse_positional_table_rows(
    table_rows: list[list[str]],
    import_batch_id: str,
    default_first_date: str = "",
    default_last_date: str = "",
) -> ParseBatchResult:
    """Validate already-parsed rows using the locked nine-column field order.

    Input: table_rows from one CSV/Markdown read and an import batch ID.
    Output: ParseBatchResult with the same row validation used by the legacy parser.
    Edge Cases Handled: Headered/headerless canonical rows, malformed column counts, and empty rows.
    """
    valid_rows: list[ParsedCsvRow] = []
    invalid_rows: list[InvalidCsvRow] = []

    for row_number, cells in enumerate(table_rows, start=1):
        if not any(cell.strip() for cell in cells):
            continue
        if _is_header_row(cells):
            continue

        normalized_cells = list(cells)
        if len(normalized_cells) == 9:
            normalized_cells[6] = normalized_cells[6].strip() or default_first_date
            normalized_cells[7] = normalized_cells[7].strip() or default_last_date
        raw_text = _table_rows_to_csv([normalized_cells]).rstrip("\r\n")
        valid_row, invalid_row = _parse_and_validate_row(
            row_number,
            raw_text,
            normalized_cells,
        )
        if valid_row is not None:
            valid_rows.append(valid_row)
        elif invalid_row is not None:
            invalid_rows.append(invalid_row)

    return ParseBatchResult(
        import_batch_id=import_batch_id,
        valid_rows=valid_rows,
        invalid_rows=invalid_rows,
    )


def _parse_headered_text_table(
    raw_content: str,
    import_batch_id: str,
    default_first_date: str = "",
    default_last_date: str = "",
    profile_id: Optional[str] = None,
) -> Optional[ParseBatchResult]:
    """Recognize common non-canonical CSV/Markdown headers before line parsing.

    Input: raw_content and an import batch ID.
    Output: a normalized ParseBatchResult, or None when no supported table header exists.
    Edge Cases Handled: Vietnamese headings, extra columns, and multi-session schedule cells.
    """
    table_rows = _table_rows_from_text(raw_content)
    if table_rows is None:
        return None

    for candidate_row in table_rows[:6]:
        if _is_canonical_nine_column_header(candidate_row):
            # Keep legacy semantics while reusing cells already read by csv.reader.
            return _parse_positional_table_rows(
                table_rows, import_batch_id, default_first_date, default_last_date
            )

    structured_result = _parse_timetable_table_rows(
        table_rows,
        import_batch_id,
        default_first_date=default_first_date,
        default_last_date=default_last_date,
        profile_id=profile_id,
    )
    if structured_result is not None:
        return structured_result

    return _parse_positional_table_rows(
        table_rows, import_batch_id, default_first_date, default_last_date
    )


def parse_timetable_content(
    raw_content: str,
    filename: str = "",
    default_first_date: str = "",
    default_last_date: str = "",
    profile_id: Optional[str] = None,
) -> ParseBatchResult:
    """
    Input:
        raw_content (str): The raw text, CSV, or Markdown content of a student timetable file.
        filename (str, optional): The original filename of the uploaded schedule.
    Output:
        ParseBatchResult: Object containing a unique import_batch_id, a list of valid_rows (ParsedCsvRow),
                          and a list of isolated invalid_rows (InvalidCsvRow).
    Edge Cases Handled:
        - Completely empty or whitespace-only files (returns empty lists with generated batch_id).
        - Markdown tables with header rows and divider lines (| --- | --- |).
        - CSV files with or without standard header row.
        - Malformed rows (bad column count, invalid time, or unsupported date formats).
        - DEADLINE rows with missing start_time (automatically matched to end_time).
        - Never crashes the entire batch when encountering malformed lines (error isolation).
    """
    # Generate unique 16-character hex identifier for this import batch
    import_batch_id: str = uuid.uuid4().hex[:16]

    structured_result = _parse_headered_text_table(
        raw_content, import_batch_id, default_first_date, default_last_date, profile_id=profile_id
    )
    if structured_result is not None:
        return structured_result

    valid_rows: list[ParsedCsvRow] = []
    invalid_rows: list[InvalidCsvRow] = []

    # Split into lines and iterate with 1-indexed line numbers
    lines = raw_content.splitlines()

    for line_idx, line in enumerate(lines, start=1):
        # 1. Attempt to extract cell values from the line
        try:
            cells = _split_line_into_cells(line)
        except ValueError as err:
            # Catch formatting syntax errors (e.g. unclosed quotes) and isolate
            invalid_rows.append(
                InvalidCsvRow(
                    line_number=line_idx,
                    raw_text=line,
                    error_code="MALFORMED_LINE_SYNTAX",
                    error_message=str(err),
                )
            )
            continue

        # 2. Skip non-data lines (blank lines or markdown dividers)
        if cells is None:
            continue

        # 3. Skip header lines (e.g., 'course_code,title,...')
        if _is_header_row(cells):
            continue

        if len(cells) == 9:
            cells[6] = cells[6].strip() or default_first_date
            cells[7] = cells[7].strip() or default_last_date

        # 4. Parse and validate the data cells
        valid_row, invalid_row = _parse_and_validate_row(line_idx, line, cells)

        if valid_row is not None:
            valid_rows.append(valid_row)
        elif invalid_row is not None:
            invalid_rows.append(invalid_row)

    return ParseBatchResult(
        import_batch_id=import_batch_id,
        valid_rows=valid_rows,
        invalid_rows=invalid_rows,
    )


def export_valid_rows_to_csv(rows: list[ParsedCsvRow]) -> str:
    """
    Input:
        rows (list[ParsedCsvRow]): A list of validated schedule rows ready for export or conflict detection.
    Output:
        str: A standardized UTF-8 CSV string with the locked 9-column schema.
    Edge Cases Handled:
        - Empty list of rows (returns CSV string containing only the header row).
        - Optional fields (weekday and room properly serialized as empty strings when None).
        - Special characters or commas in titles/rooms safely escaped by standard csv.writer.
    """
    output_buffer = io.StringIO()
    writer = csv.writer(output_buffer, lineterminator="\n")

    # Locked 9-column schema header
    writer.writerow([
        "course_code",
        "title",
        "weekday",
        "start_time",
        "end_time",
        "room",
        "first_date",
        "last_date",
        "kind",
    ])

    for row in rows:
        weekday_str = row.weekday.value if row.weekday is not None else ""
        room_str = row.room if row.room is not None else ""

        writer.writerow([
            row.course_code,
            row.title,
            weekday_str,
            row.start_time.strftime("%H:%M"),
            row.end_time.strftime("%H:%M"),
            room_str,
            row.first_date.isoformat(),
            row.last_date.isoformat(),
            row.kind.value,
        ])

    return output_buffer.getvalue()


# ============================================================================
# FILE-FORMAT EXTRACTION HELPERS (PDF, IMAGE OCR, PLAIN TEXT)
# ============================================================================


def _extract_text_from_pdf(file_bytes: bytes) -> str:
    """
    Input:
        file_bytes (bytes): Raw bytes of a PDF file.
    Output:
        str: Concatenated text extracted from all pages of the PDF.
             For pages that contain a structured table, each row is joined
             by commas (CSV-style) so downstream parsing can recognize columns.
             For pages without a table, raw text is used as a fallback.
    Edge Cases Handled:
        - pdfplumber not installed on server: raises ImportError with a clear message.
        - Password-protected / encrypted PDFs: raises ValueError.
        - PDFs where every page yields no text AND no table: raises ValueError.
        - Partial pages: pages with no content are silently skipped, not crashed on.
    """
    if not _PDFPLUMBER_AVAILABLE:
        raise ImportError(
            "pdfplumber is not installed on the server. "
            "Ask the administrator to run: pip install pdfplumber"
        )

    page_texts: list[str] = []
    _validate_file_magic_bytes(file_bytes, ".pdf")

    try:
        with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
            if len(pdf.pages) > MAX_PDF_PAGES:
                raise ValueError(
                    f"PDF exceeds the maximum supported limit of {MAX_PDF_PAGES} pages."
                )
            for page in pdf.pages:
                # Try structured table extraction first (handles bordered/ruled tables)
                table = page.extract_table()
                if table:
                    # Each table row is a list of cells (may contain None for empty cells)
                    row_lines: list[str] = []
                    for table_row in table:
                        # Replace None cells with empty string, then join as CSV line
                        cleaned_cells = [
                            (cell.strip() if cell else "") for cell in table_row
                        ]
                        row_lines.append(",".join(cleaned_cells))
                    page_texts.append("\n".join(row_lines))
                else:
                    # Fallback: plain text extraction for pages without a drawn table
                    plain = page.extract_text()
                    if plain:
                        page_texts.append(plain.strip())
    except Exception as exc:
        exc_name = type(exc).__name__
        # pdfminer raises PDFPasswordIncorrect for encrypted files
        if "PDFPasswordIncorrect" in exc_name or "password" in str(exc).lower():
            raise ValueError(
                "PDF is password-protected. Please remove the password and re-upload."
            ) from exc
        # Re-raise unknown errors so the router can surface them
        raise ValueError(f"Failed to read PDF: {exc_name}: {exc}") from exc

    if not page_texts:
        raise ValueError(
            "No readable text found in PDF. "
            "The file may be scanned or image-only. Try uploading the image directly."
        )

    return "\n".join(page_texts)


def _ocr_with_lang_fallback(ocr_fn: Any, image: Any, **kwargs: Any) -> Any:
    """run pytesseract with vie+eng first and fall back to eng or default when vie data is missing."""
    last_exc: Optional[Exception] = None
    for lang in ("vie+eng", "eng", None):
        try:
            call_kwargs = dict(kwargs)
            call_kwargs.setdefault("timeout", OCR_TIMEOUT_SECONDS)
            if lang is not None:
                call_kwargs["lang"] = lang
            return ocr_fn(image, **call_kwargs)
        except pytesseract.TesseractNotFoundError:
            raise
        except Exception as exc:
            last_exc = exc
    assert last_exc is not None
    raise last_exc


def _prepare_ocr_image(image: Any) -> Any:
    """upscale small raster screenshots (e.g. web timetable captures) and normalize to RGB for sharper OCR."""
    if getattr(image, "mode", None) != "RGB":
        prepared = image.convert("RGB")
    else:
        image.load()  # materialize pixels before caller's Image.open() context closes fp
        prepared = image.copy()
    width, height = prepared.size
    if width <= 0 or height <= 0:
        return prepared
    scale = 1
    if width < 900 or height < 450:
        scale = 3
    elif width < 1800 or height < 900:
        scale = 2
    if scale > 1:
        max_dim = 4000
        if width * scale > max_dim or height * scale > max_dim:
            scale = min(max_dim / width, max_dim / height)
        if scale > 1.1:
            new_size = (max(1, int(round(width * scale))), max(1, int(round(height * scale))))
            resampling_ns = getattr(Image, "Resampling", Image)
            resample = getattr(resampling_ns, "LANCZOS", getattr(resampling_ns, "BICUBIC", 3))
            prepared = prepared.resize(new_size, resample=resample)
    return prepared


def _sort_cell_words_by_line(words_in_cell: list[tuple[int, int, int, str]]) -> str:
    """group words within the same visual text line before sorting left-to-right so tall accents never scramble word order."""
    if not words_in_cell:
        return ""
    heights = sorted(h for _, _, h, _ in words_in_cell if h > 0)
    median_h = heights[len(heights) // 2] if heights else 16
    line_tol = max(6.0, median_h * 0.55)

    # sort by vertical center first so words on the same baseline cluster together regardless of diacritic height
    by_y = sorted(words_in_cell, key=lambda item: (item[0] + item[2] / 2.0, item[1]))
    lines: list[list[tuple[int, int, int, str]]] = []
    current_line: list[tuple[int, int, int, str]] = []
    anchor_cy = 0.0
    for item in by_y:
        cy = item[0] + item[2] / 2.0
        if not current_line or abs(cy - anchor_cy) <= line_tol:
            current_line.append(item)
            anchor_cy = sum(w[0] + w[2] / 2.0 for w in current_line) / len(current_line)
        else:
            lines.append(current_line)
            current_line = [item]
            anchor_cy = cy
    if current_line:
        lines.append(current_line)

    ordered_words: list[str] = []
    for line_words in lines:
        line_words.sort(key=lambda item: item[1])  # left-to-right within the visual line
        ordered_words.extend(w[3] for w in line_words)
    return " ".join(ordered_words)


def _extract_text_from_image(file_bytes: bytes, extension: str = "") -> str:
    """
    Input:
        file_bytes (bytes): Raw bytes of an image file (PNG, JPEG, BMP, WEBP, TIFF).
    Output:
        str: Text extracted from the image via Tesseract OCR.
             Uses Vietnamese + English language models ('vie+eng') so that
             course names and labels in Vietnamese are recognized correctly.
    Edge Cases Handled:
        - Pillow or pytesseract not installed: raises ImportError.
        - Tesseract binary not found on the server: raises ValueError with admin guidance.
        - Image file is corrupt or unreadable: raises ValueError.
        - OCR finds no text (blank or non-text image): returns empty string
          (the caller / parse_timetable_content will produce 0 valid rows, not crash).
    """
    if not _OCR_AVAILABLE:
        raise ImportError(
            "Pillow and pytesseract are not installed on the server. "
            "Ask the administrator to run: pip install Pillow pytesseract"
        )

    _validate_file_magic_bytes(file_bytes, extension)
    try:
        with Image.open(io.BytesIO(file_bytes)) as opened:
            image = _prepare_ocr_image(opened)
    except Exception as exc:
        raise ValueError(
            f"Cannot read image file: {type(exc).__name__}: {exc}"
        ) from exc

    try:
        text = _fix_ocr_course_codes(str(_ocr_with_lang_fallback(pytesseract.image_to_string, image)))
        if not text.strip():  # some tesseract builds return nothing for a ruled table: read it cell by cell
            with Image.open(io.BytesIO(file_bytes)) as original:
                table = _extract_image_table_rows(original)
            if table is not None:
                text = "\n".join(line for line in (" ".join(c for c in row if c) for row in table[0]) if line)
        return text
    except pytesseract.TesseractNotFoundError as exc:
        raise ValueError(
            "Tesseract OCR engine is not installed on this server. "
            "Contact the system administrator to install Tesseract."
        ) from exc
    except Exception as exc:
        raise ValueError(
            f"OCR failed on image: {type(exc).__name__}: {exc}"
        ) from exc


def _grid_line_positions(image: Any, horizontal: bool) -> list[int]:
    """Find long, dark table rules in a raster image using Pillow only.

    Input: image, a Pillow image; horizontal selects row rules, otherwise column rules.
    Output: sorted pixel positions for detected grid boundaries.
    Edge Cases Handled: Anti-aliased gray borders, shaded cells, and non-table images.
    """
    gray_image = image.convert("L")
    width, height = gray_image.size
    pixels = gray_image.load()
    axis_length = height if horizontal else width
    scan_length = width if horizontal else height
    # A real table rule spans most of the scan axis; this rejects ordinary text strokes.
    required_dark_pixels = int(scan_length * 0.72)
    candidate_positions: list[int] = []

    for axis_position in range(axis_length):
        dark_pixel_count = 0
        for scan_position in range(scan_length):
            x_position = scan_position if horizontal else axis_position
            y_position = axis_position if horizontal else scan_position
            if pixels[x_position, y_position] < 242:
                dark_pixel_count += 1
        if dark_pixel_count >= required_dark_pixels:
            candidate_positions.append(axis_position)

    grouped_positions: list[int] = []
    group_start: Optional[int] = None
    previous_position: Optional[int] = None

    for position in candidate_positions:
        if group_start is None:
            group_start = position
        elif previous_position is not None and position > previous_position + 2:
            # Collapse a slightly anti-aliased rule into one boundary coordinate.
            grouped_positions.append((group_start + previous_position) // 2)
            group_start = position
        previous_position = position

    if group_start is not None and previous_position is not None:
        grouped_positions.append((group_start + previous_position) // 2)

    if len(grouped_positions) < 2:
        return []

    if grouped_positions[0] > 2:
        grouped_positions.insert(0, 0)
    if grouped_positions[-1] < axis_length - 3:
        grouped_positions.append(axis_length - 1)
    return grouped_positions


def _coordinate_band_index(coordinate: float, boundaries: list[int]) -> Optional[int]:
    """Return the interval containing one OCR coordinate.

    Input: coordinate, a text-box center; boundaries, sorted table grid positions.
    Output: the zero-based cell interval, or None if the coordinate is outside the grid.
    Edge Cases Handled: Coordinates on outer borders and images with incomplete grids.
    """
    for band_index in range(len(boundaries) - 1):
        if boundaries[band_index] <= coordinate < boundaries[band_index + 1]:
            return band_index
    return None


# a grid cell the full-page pass left empty although it visibly contains text is read again on its own
_CELL_INK_THRESHOLD = 150
_CELL_MIN_INK_RATIO = 0.01
MAX_CELL_RETRIES = 60
_OCR_COURSE_CODE_RE = re.compile(r"\b([A-Z]{2}[A-Za-z])(\d{4,5})\b")


def _fix_ocr_course_codes(text: str) -> str:
    """Input: OCR text. Output: course codes in capitals ('CSc10001' -> 'CSC10001'). Other words are untouched."""
    return _OCR_COURSE_CODE_RE.sub(lambda m: m.group(1).upper() + m.group(2), text)


_OCR_WEEKDAY_RE = re.compile(r"^[1lI|]\s?([2-7])$")  # "T2" read as "12" in a weekday column
_WEEKDAY_HEADINGS = {"thu", "weekday"}


def _repair_ocr_weekdays(rows: list[list[str]]) -> list[list[str]]:
    """
    Input: OCR table rows. Output: rows whose weekday column reads 'T2' again. Edge Cases: only cells under a
    heading that names the weekday are touched, so numbers elsewhere stay numbers.
    """
    columns: set[int] = set()
    for row in rows:
        headings = {i for i, cell in enumerate(row) if _normalize_header_label(cell) in _WEEKDAY_HEADINGS}
        if headings:
            columns = headings
            continue
        for index in columns:
            if index < len(row):
                row[index] = _OCR_WEEKDAY_RE.sub(r"T\1", row[index])
    return rows


def _reread_empty_cells(image: Any, rows: list[list[str]], horizontal: list[int], vertical: list[int]) -> None:
    """
    Input: the prepared image, the table rows and the grid positions. Output: rows updated in place.
    Edge Cases Handled: really empty cells (too little ink), border pixels, slivers, and a cap on extra OCR calls.
    """
    retries = 0
    for row_index, row in enumerate(rows):
        for column_index, text in enumerate(row):
            if text or retries >= MAX_CELL_RETRIES:
                continue
            left, right = vertical[column_index] + 8, vertical[column_index + 1] - 8
            top, bottom = horizontal[row_index] + 8, horizontal[row_index + 1] - 8
            if right - left < 30 or bottom - top < 20:
                continue
            cell = image.crop((left, top, right, bottom)).convert("L")
            histogram = cell.histogram()
            ink = sum(histogram[:_CELL_INK_THRESHOLD]) / (cell.width * cell.height)
            if not _CELL_MIN_INK_RATIO <= ink <= 0.5:
                continue
            retries += 1
            try:
                found = str(_ocr_with_lang_fallback(pytesseract.image_to_string, cell, config="--psm 7"))
            except Exception:
                continue
            row[column_index] = " ".join(found.split()).strip("|_ ")


def _extract_image_table_rows(
    image: Any,
) -> Optional[tuple[list[list[str]], set[tuple[int, int]]]]:
    """Use OCR word coordinates and detected grid lines to rebuild table cells.

    Input: image, a readable Pillow image.
    Output: table rows plus low-confidence cell coordinates, or None when no grid is found.
    Edge Cases Handled: Multiline cells, Vietnamese/English OCR, empty cells, low confidence,
    and OCR errors.
    """
    if not _OCR_AVAILABLE:
        raise ImportError(
            "Pillow and pytesseract are required to read timetable images."
        )

    prepared_image = _prepare_ocr_image(image)
    horizontal_boundaries = _grid_line_positions(prepared_image, horizontal=True)
    vertical_boundaries = _grid_line_positions(prepared_image, horizontal=False)
    if len(horizontal_boundaries) < 2 or len(vertical_boundaries) < 2:
        return None

    try:
        ocr_data = _ocr_with_lang_fallback(
            pytesseract.image_to_data,
            prepared_image,
            output_type=pytesseract.Output.DICT,
        )
    except pytesseract.TesseractNotFoundError as error:
        raise ValueError(
            "Tesseract OCR engine is not installed on this server."
        ) from error
    except Exception as error:
        raise ValueError(
            f"OCR table extraction failed: {type(error).__name__}: {error}"
        ) from error

    row_count = len(horizontal_boundaries) - 1
    column_count = len(vertical_boundaries) - 1
    cell_words: list[list[list[tuple[int, int, int, str]]]] = [
        [[] for _ in range(column_count)] for _ in range(row_count)
    ]
    low_confidence_cells: set[tuple[int, int]] = set()

    word_count = len(ocr_data.get("text", []))
    for word_index in range(word_count):
        word = str(ocr_data["text"][word_index]).strip()
        if not word:
            continue

        try:
            left = int(ocr_data["left"][word_index])
            top = int(ocr_data["top"][word_index])
            word_width = int(ocr_data["width"][word_index])
            word_height = int(ocr_data["height"][word_index])
        except (KeyError, TypeError, ValueError, IndexError):
            continue

        column_index = _coordinate_band_index(
            left + (word_width / 2),
            vertical_boundaries,
        )
        row_index = _coordinate_band_index(
            top + (word_height / 2),
            horizontal_boundaries,
        )
        if column_index is None or row_index is None:
            continue

        cell_words[row_index][column_index].append((top, left, word_height, word))
        confidence_values = ocr_data.get("conf", [])
        confidence = 100.0
        if word_index < len(confidence_values):
            try:
                confidence = float(confidence_values[word_index])
            except (TypeError, ValueError):
                confidence = 0.0
        if confidence < 45:
            low_confidence_cells.add((row_index, column_index))

    table_rows: list[list[str]] = []
    for row in cell_words:
        table_cells: list[str] = []
        for words_in_cell in row:
            table_cells.append(_sort_cell_words_by_line(words_in_cell))
        table_rows.append(table_cells)

    _reread_empty_cells(prepared_image, table_rows, horizontal_boundaries, vertical_boundaries)
    # a grid line caught inside a cell is read as "|"
    table_rows = [[_fix_ocr_course_codes(cell.strip("| ")) for cell in row] for row in table_rows]
    table_rows = _repair_ocr_weekdays(table_rows)
    return table_rows, low_confidence_cells


def extract_raw_text_from_file(file_bytes: bytes, filename: str) -> str:
    """
    Public dispatcher: reads file_bytes according to the file extension inferred
    from filename and returns the raw text string for downstream timetable parsing.

    Input:
        file_bytes (bytes): Raw bytes of the uploaded file.
        filename   (str):   Original filename including extension (e.g. 'schedule.pdf').
                            Extension determines which extraction strategy is used.
    Output:
        str: Decoded/extracted text content of the file.
    Edge Cases Handled:
        - .pdf  → PDF table/text extraction via pdfplumber.
        - .png, .jpg, .jpeg, .webp, .bmp, .tiff, .tif → OCR via pytesseract + Pillow.
        - .csv, .txt, .md → UTF-8 decode with latin-1 fallback.
        - Unknown / unsupported extension → raises ValueError immediately.
        - Filename with no extension (or empty filename) → treated as plain text.
    """
    ext = Path(filename).suffix.lower()  # e.g. '' or '.pdf' or '.PNG'

    # --- PDF ---
    if ext == ".pdf":
        return _extract_text_from_pdf(file_bytes)

    # --- Image (OCR) ---
    if ext in (".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tiff", ".tif"):
        return _extract_text_from_image(file_bytes, ext)

    # --- Plain text formats: CSV, Markdown, plain text ---
    if ext in (".csv", ".txt", ".md", ""):
        # Strip optional Excel UTF-8 BOM before falling back to latin-1
        try:
            return file_bytes.decode("utf-8-sig")
        except UnicodeDecodeError:
            return file_bytes.decode("latin-1")

    # --- Everything else is unsupported ---
    raise ValueError(
        f"Unsupported file type '{ext}'. "
        "Accepted formats: .csv, .txt, .md (plain text), .pdf, "
        ".png, .jpg, .jpeg, .webp, .bmp, .tiff, .tif (image OCR)."
    )


def _read_delimited_table(raw_content: str) -> list[list[str]]:
    """Read a complete delimited document so quoted cells may contain line breaks.

    Input: raw_content, decoded CSV/TSV/semicolon-delimited text.
    Output: trimmed rows from csv.reader using a detected common delimiter.
    Edge Cases Handled: UTF-8 BOM, quoted commas/newlines, and unknown dialects.
    """
    sample = raw_content[:8192]
    candidate_delimiters = [",", "\t", ";"]
    try:
        detected = csv.Sniffer().sniff(sample, delimiters=",;\t").delimiter
        candidate_delimiters.remove(detected)
        candidate_delimiters.insert(0, detected)
    except csv.Error:
        pass

    candidates: list[tuple[tuple[int, float, int], list[list[str]]]] = []
    had_parse_error = False
    for delimiter in candidate_delimiters:
        try:
            reader = csv.reader(io.StringIO(raw_content), delimiter=delimiter, strict=True)
            rows = [[cell.strip().lstrip("\ufeff") for cell in row] for row in reader]
        except csv.Error:
            had_parse_error = True
            continue
        nonempty_widths = [len(row) for row in rows if any(cell for cell in row)]
        if not nonempty_widths:
            return rows
        counts = {width: nonempty_widths.count(width) for width in set(nonempty_widths)}
        common_width, common_count = max(counts.items(), key=lambda item: (item[1], item[0]))
        consistency = common_count / len(nonempty_widths)
        score = (int(common_width > 1), consistency, common_width)
        candidates.append((score, rows))

    if candidates:
        best_score, best_rows = max(candidates, key=lambda candidate: candidate[0])
        if had_parse_error and best_score[2] == 1:
            return []
        return best_rows
    # Let the established line parser isolate malformed quote syntax by source line.
    return []


def _table_rows_to_csv(table_rows: list[list[str]]) -> str:
    """Serialize extracted cells safely before passing them through the old row validator.

    Input: table_rows, extracted cells from PDF or image table recognition.
    Output: CSV text with quoted commas and empty cells preserved.
    Edge Cases Handled: Commas, quotes, and optional empty cells in table content.
    """
    output = io.StringIO()
    writer = csv.writer(output, lineterminator="\n")
    writer.writerows(table_rows)
    return output.getvalue()


def _combine_parse_results(
    import_batch_id: str,
    results: list[ParseBatchResult],
) -> ParseBatchResult:
    """Merge page/table parse results while assigning unique preview line numbers.

    Input: import_batch_id and ordered parser results from one uploaded file.
    Output: one ParseBatchResult using the original model contract.
    Edge Cases Handled: Repeated page line numbers and multiple sessions expanded from one row.
    """
    valid_rows: list[ParsedCsvRow] = []
    invalid_rows: list[InvalidCsvRow] = []
    next_line_number = 1

    for result in results:
        combined_items: list[ParsedCsvRow | InvalidCsvRow] = []
        combined_items.extend(result.valid_rows)
        combined_items.extend(result.invalid_rows)
        combined_items.sort(key=lambda item: item.line_number)

        for item in combined_items:
            item.line_number = next_line_number
            next_line_number += 1
            if isinstance(item, ParsedCsvRow):
                valid_rows.append(item)
            else:
                invalid_rows.append(item)

    valid_rows.sort(key=lambda row: row.line_number)
    invalid_rows.sort(key=lambda row: row.line_number)
    return ParseBatchResult(
        import_batch_id=import_batch_id,
        valid_rows=valid_rows,
        invalid_rows=invalid_rows,
    )


def _result_has_rows(result: ParseBatchResult) -> bool:
    """Return whether parsing produced any valid or flagged row.

    Input: result, one ParseBatchResult.
    Output: True when a row is available for preview.
    Edge Cases Handled: Empty documents and documents containing only headers.
    """
    return bool(result.valid_rows or result.invalid_rows)


def _no_timetable_result(import_batch_id: str, filename: str) -> ParseBatchResult:
    """Create a visible parser error instead of silently accepting an unrelated image.

    Input: import_batch_id and uploaded filename.
    Output: ParseBatchResult with one NO_TIMETABLE_DETECTED invalid row.
    Edge Cases Handled: Blank or unrelated images that produce no text or table rows.
    """
    return ParseBatchResult(
        import_batch_id=import_batch_id,
        valid_rows=[],
        invalid_rows=[InvalidCsvRow(
            line_number=1,
            raw_text=filename,
            error_code="NO_TIMETABLE_DETECTED",
            error_message=(
                "No timetable table or recognizable weekday/time entries were detected. "
                "Upload a clearer timetable image or PDF."
            ),
        )],
    )


def _parse_pdf_timetable(
    file_bytes: bytes,
    filename: str,
    default_first_date: str = "",
    default_last_date: str = "",
    profile_id: Optional[str] = None,
) -> ParseBatchResult:
    """Parse PDF tables, text, or scanned pages into the existing row contract.

    Input: file_bytes and filename for one uploaded PDF.
    Output: one ParseBatchResult spanning all readable pages.
    Edge Cases Handled: Multiple tables/pages, repeated headers, scanned pages, and OCR failures.
    """
    if not _PDFPLUMBER_AVAILABLE:
        raise ImportError(
            "pdfplumber is not installed on the server. Install the backend PDF dependencies."
        )

    import_batch_id = uuid.uuid4().hex[:16]
    page_results: list[ParseBatchResult] = []
    _validate_file_magic_bytes(file_bytes, ".pdf")

    try:
        with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
            if len(pdf.pages) > MAX_PDF_PAGES:
                raise ValueError(
                    f"PDF exceeds the maximum supported limit of {MAX_PDF_PAGES} pages."
                )
            for page_number, page in enumerate(pdf.pages, start=1):
                page_had_table = False
                try:
                    extracted_tables = page.extract_tables()
                except Exception as error:
                    extracted_tables = []
                    page_results.append(ParseBatchResult(
                        import_batch_id=import_batch_id,
                        invalid_rows=[InvalidCsvRow(
                            line_number=page_number,
                            raw_text=f"{filename} page {page_number}",
                            error_code="PDF_TABLE_EXTRACTION_FAILED",
                            error_message=(
                                f"Could not extract table structure: {type(error).__name__}: {error}"
                            ),
                        )],
                    ))

                for extracted_table in extracted_tables or []:
                    page_had_table = True
                    table_rows = [
                        [(cell or "").replace("\n", " ").strip() for cell in row]
                        for row in extracted_table
                    ]
                    parsed_table = _parse_timetable_table_rows(
                        table_rows,
                        import_batch_id,
                        default_first_date=default_first_date,
                        default_last_date=default_last_date,
                        profile_id=profile_id,
                    )
                    if parsed_table is not None:
                        page_results.append(parsed_table)
                    else:
                        page_results.append(
                            _parse_positional_table_rows(
                                table_rows, import_batch_id, default_first_date, default_last_date
                            )
                        )

                if page_had_table:
                    continue

                page_text = page.extract_text() or ""
                if page_text.strip():
                    page_results.append(parse_timetable_content(
                        page_text, filename, default_first_date, default_last_date, profile_id=profile_id
                    ))
                    continue

                if not _OCR_AVAILABLE:
                    page_results.append(ParseBatchResult(
                        import_batch_id=import_batch_id,
                        invalid_rows=[InvalidCsvRow(
                            line_number=page_number,
                            raw_text=f"{filename} page {page_number}",
                            error_code="PDF_PAGE_REQUIRES_OCR",
                            error_message=(
                                "This scanned PDF page cannot be read right now. "
                                "Please upload a text-based PDF, .csv, or .txt file."
                            ),
                        )],
                    ))
                    continue

                try:
                    page_image = page.to_image(resolution=220).original
                    image_table = _extract_image_table_rows(page_image)
                    if image_table is not None:
                        table_rows, low_confidence_cells = image_table
                        parsed_table = _parse_timetable_table_rows(
                            table_rows,
                            import_batch_id,
                            low_confidence_cells=low_confidence_cells,
                            default_first_date=default_first_date,
                            default_last_date=default_last_date,
                            profile_id=profile_id,
                        )
                        if parsed_table is not None:
                            page_results.append(parsed_table)
                            continue
                        table_result = _parse_positional_table_rows(
                            table_rows,
                            import_batch_id,
                            default_first_date,
                            default_last_date,
                        )
                        if _result_has_rows(table_result):
                            page_results.append(table_result)
                            continue

                    page_ocr_text = str(
                        _ocr_with_lang_fallback(pytesseract.image_to_string, page_image)
                    )
                    page_results.append(parse_timetable_content(
                        page_ocr_text, filename, default_first_date, default_last_date, profile_id=profile_id
                    ))
                except Exception:
                    page_results.append(ParseBatchResult(
                        import_batch_id=import_batch_id,
                        invalid_rows=[InvalidCsvRow(
                            line_number=page_number,
                            raw_text=f"{filename} page {page_number}",
                            error_code="PDF_PAGE_OCR_FAILED",
                            error_message=(
                                "Could not read this scanned page clearly. "
                                "Please upload a clearer image or a .csv/.txt file."
                            ),
                        )],
                    ))
    except Exception as error:
        if "PDFPasswordIncorrect" in type(error).__name__ or "password" in str(error).lower():
            raise ValueError(
                "PDF is password-protected. Remove its password and upload it again."
            ) from error
        if isinstance(error, (ImportError, ValueError)):
            raise
        raise ValueError(
            f"Failed to read PDF: {type(error).__name__}: {error}"
        ) from error

    combined = _combine_parse_results(import_batch_id, page_results)
    if _result_has_rows(combined):
        has_only_unstructured_lines = bool(combined.invalid_rows) and all(
            row.error_code == "INVALID_COLUMN_COUNT" for row in combined.invalid_rows
        )
        if (
            not combined.valid_rows
            and has_only_unstructured_lines
            and not _SCHEDULE_WEEKDAY_RE.search(
                " ".join(row.raw_text.upper() for row in combined.invalid_rows)
            )
            and not _TIME_RANGE_RE.search(
                " ".join(row.raw_text for row in combined.invalid_rows)
            )
        ):
            return _no_timetable_result(import_batch_id, filename)
        return combined
    return _no_timetable_result(import_batch_id, filename)


def parse_timetable_file(
    file_bytes: bytes,
    filename: str,
    default_first_date: str = "",
    default_last_date: str = "",
    profile_id: Optional[str] = None,
) -> ParseBatchResult:
    """Parse one uploaded timetable file through its format-specific reader.

    Input: file_bytes and filename for one CSV, TXT, Markdown, PDF, or image file.
    Output: ParseBatchResult containing valid ParsedCsvRow values and isolated invalid rows.
    Edge Cases Handled: Aliased headers, multiline cells, multiple sessions per course,
    scanned PDFs, empty images, unsupported extensions, and the existing canonical CSV format.
    """
    extension = Path(filename).suffix.lower()
    import_batch_id = uuid.uuid4().hex[:16]

    if extension == ".pdf":
        return _parse_pdf_timetable(
            file_bytes, filename, default_first_date, default_last_date, profile_id=profile_id
        )

    if extension in (".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tiff", ".tif"):
        if not _OCR_AVAILABLE:
            raise ImportError(
                "Pillow and pytesseract are required to read timetable images."
            )
        _validate_file_magic_bytes(file_bytes, extension)
        image_table: Optional[tuple[list[list[str]], set[tuple[int, int]]]] = None
        try:
            with Image.open(io.BytesIO(file_bytes)) as image:
                image_table = _extract_image_table_rows(image)
        except ValueError:
            raise
        except Exception as error:
            raise ValueError(
                f"Cannot read image file: {type(error).__name__}: {error}"
            ) from error

        if image_table is not None:
            table_rows, low_confidence_cells = image_table
            table_rows = _repair_ocr_rooms(table_rows)
            structured_result = _parse_timetable_table_rows(
                table_rows,
                import_batch_id,
                low_confidence_cells=low_confidence_cells,
                default_first_date=default_first_date,
                default_last_date=default_last_date,
                profile_id=profile_id,
            )
            if structured_result is not None:
                return structured_result
            table_result = _parse_positional_table_rows(
                table_rows, import_batch_id, default_first_date, default_last_date
            )
            if table_result.valid_rows:
                return table_result
            if any(row.error_code != "INVALID_COLUMN_COUNT" for row in table_result.invalid_rows):
                return table_result
            table_text = " ".join(cell for row in table_rows for cell in row).upper()
            if _SCHEDULE_WEEKDAY_RE.search(table_text) or _TIME_RANGE_RE.search(table_text):
                return table_result

        extracted_text = _extract_text_from_image(file_bytes, extension)
        result = parse_timetable_content(
            extracted_text, filename, default_first_date, default_last_date, profile_id=profile_id
        )
        if result.valid_rows:
            return result
        if any(row.error_code != "INVALID_COLUMN_COUNT" for row in result.invalid_rows):
            return result
        if _SCHEDULE_WEEKDAY_RE.search(extracted_text.upper()) or _TIME_RANGE_RE.search(extracted_text):
            return result
        return _no_timetable_result(import_batch_id, filename)

    extracted_text = extract_raw_text_from_file(file_bytes, filename)
    return parse_timetable_content(
        extracted_text, filename, default_first_date, default_last_date, profile_id=profile_id
    )
