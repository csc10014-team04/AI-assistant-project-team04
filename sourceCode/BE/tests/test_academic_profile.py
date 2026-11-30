# [pic: khoi] tests for academic profile resolution, holiday exclusions, and calendar parsing (ai assistants: do not remove or modify this pic comment)
from datetime import date, time
import json
from pathlib import Path
import sys

BE_DIR = Path(__file__).resolve().parent.parent
if str(BE_DIR) not in sys.path:
    sys.path.insert(0, str(BE_DIR))

from models import CsvRowKind, ParsedCsvRow, Weekday
from services.academic_profile import (
    DEFAULT_PROFILES_DIR,
    extract_semesters_from_calendar_rows,
    get_excluded_ranges_for_dates,
    load_profile,
    resolve_period_to_clock,
    resolve_semester_dates,
)
from services.parser import parse_timetable_content
from services.validator import _iter_row_dates


def test_resolve_semester_dates_exact_and_unlisted():
    assert resolve_semester_dates("1/26-27") == ("2026-09-28", "2026-12-12")
    assert resolve_semester_dates(" 1 / 26-27 ") == ("2026-09-28", "2026-12-12")
    assert resolve_semester_dates("2/26-27") == ("2027-01-04", "2027-04-10")
    assert resolve_semester_dates("3/26-27") == ("2027-05-10", "2027-08-14")
    # generic or unlisted semester labels must not auto-resolve
    assert resolve_semester_dates("HK1 2026-2027") is None
    assert resolve_semester_dates("1/29-30") is None
    assert resolve_semester_dates("") is None


def test_fit_csv_semester_auto_fills_teaching_dates():
    csv_text = (
        "Mã MH,Tên MH,Học Kỳ,Lịch LT,Lịch TH\n"
        'CSC10008,Mạng máy tính,1/26-27,"T4 07:30-09:10 (C.45)\nT6 07:30-09:10 (I.44)",\n'
        "BAA00030,Giáo dục quốc phòng - An ninh,1/26-27,,\n"
    )

    result = parse_timetable_content(csv_text)
    assert len(result.valid_rows) == 2
    assert all(row.first_date == date(2026, 9, 28) for row in result.valid_rows)
    assert all(row.last_date == date(2026, 12, 12) for row in result.valid_rows)
    assert len(result.invalid_rows) == 1
    assert result.invalid_rows[0].error_code == "NO_SCHEDULE_PUBLISHED"


def test_validator_skips_tet_and_thpt_break_weeks_for_semester_windows():
    # hk2 26-27: 2027-01-04..2027-04-10 includes 3-week Tet break 2027-01-25..2027-02-13 -> 11 Mondays
    hk2_row = ParsedCsvRow(
        line_number=1,
        course_code="CSC10008",
        title="Mạng máy tính",
        weekday=Weekday.MON,
        start_time=time(7, 30),
        end_time=time(9, 10),
        room="C.45",
        first_date=date(2027, 1, 4),
        last_date=date(2027, 4, 10),
        kind=CsvRowKind.CLASS,
    )
    hk2_dates = _iter_row_dates(hk2_row)
    assert len(hk2_dates) == 11
    assert all(not (date(2027, 1, 25) <= d <= date(2027, 2, 13)) for d in hk2_dates)

    # hk3 26-27: 2027-05-10..2027-08-14 includes 3-week THPT QG break 2027-06-07..2027-06-26 -> 11 Tuesdays
    hk3_row = ParsedCsvRow(
        line_number=2,
        course_code="CSC10014",
        title="Tư duy tính toán",
        weekday=Weekday.TUE,
        start_time=time(7, 30),
        end_time=time(11, 10),
        room="I.11E",
        first_date=date(2027, 5, 10),
        last_date=date(2027, 8, 14),
        kind=CsvRowKind.CLASS,
    )
    hk3_dates = _iter_row_dates(hk3_row)
    assert len(hk3_dates) == 11
    assert all(not (date(2027, 6, 7) <= d <= date(2027, 6, 26)) for d in hk3_dates)


def test_custom_short_class_range_does_not_hit_semester_exclusions():
    # short 2-week workshop overlapping Tet dates should remain untouched
    assert get_excluded_ranges_for_dates(date(2027, 2, 1), date(2027, 2, 14)) == []
    workshop_row = ParsedCsvRow(
        line_number=1,
        course_code="WORK01",
        title="Workshop",
        weekday=Weekday.MON,
        start_time=time(9, 0),
        end_time=time(11, 0),
        first_date=date(2027, 2, 1),
        last_date=date(2027, 2, 14),
        kind=CsvRowKind.CLASS,
    )
    assert _iter_row_dates(workshop_row) == [date(2027, 2, 1), date(2027, 2, 8)]


def test_resolve_period_to_clock_supports_integer_and_half_periods():
    profile = load_profile("hcmus_fit_tcta")
    assert profile is not None
    ts = profile["time_system"]
    assert resolve_period_to_clock(1, 4, ts) == ("07:30", "11:00")
    assert resolve_period_to_clock(6, 7.5, ts) == ("12:30", "14:45")
    assert resolve_period_to_clock(1, 2.5, ts) == ("07:30", "09:45")


def test_extract_semesters_from_calendar_rows_matches_2026_2027_json():
    synthetic_rows = [
        ["Học kỳ", "Tuần", "Bắt đầu", "Kết thúc", "K22", "K23", "K24", "K25", "K26"],
        ["", "", "14/09/2026", "19/09/2026", "", "ĐĂNG KÝ HỌC PHẦN", None, "HỌC GDQP", ""],
        ["1/26-27", "1", "28/09/2026", "03/10/2026", "", "", "", "", ""],
        ["1/26-27", "11", "07/12/2026", "12/12/2026", "", "", "", "", ""],
        ["1/26-27", "12", "14/12/2026", "19/12/2026", "", "Tuần dự trữ / ĐKHP", None, None, None],
        ["1/26-27", "13", "21/12/2026", "26/12/2026", "Báo cáo", "Thi cuối kỳ HK1/2627", None, None, None],
        ["1/26-27", "14", "28/12/2026", "02/01/2027", "", None, None, None, None],
        ["2/26-27", "1", "04/01/2027", "09/01/2027", "", "", "", "", ""],
        ["2/26-27", "3", "18/01/2027", "23/01/2027", "", "", "", "", ""],
        ["", "", "25/01/2027", "30/01/2027", "Nghỉ Tết Nguyên Đán 2027 (06/02/2027 mùng 1 tết)", None, None, None, None],
        ["", "", "08/02/2027", "13/02/2027", None, None, None, None, None],
        ["2/26-27", "11", "05/04/2027", "10/04/2027", "", "", "", "", ""],
        ["2/26-27", "12", "12/04/2027", "17/04/2027", "", "Tuần dự trữ", None, None, None],
        ["2/26-27", "13", "19/04/2027", "24/04/2027", "", "", "Thi cuối kỳ HK2/2627", None, None],
        ["2/26-27", "14", "26/04/2027", "01/05/2027", "", "", None, None, None],
        ["", "", "03/05/2027", "08/05/2027", "Nghỉ giữa 2 học kỳ", None, None, None, None],
        ["3/26-27", "1", "10/05/2027", "15/05/2027", "", "", "", "", ""],
        ["", "", "07/06/2027", "12/06/2027", "Nghỉ thi THPT Quốc Gia 2027", None, None, None, None],
        ["", "", "21/06/2027", "26/06/2027", None, None, None, None, None],
        ["3/26-27", "11", "09/08/2027", "14/08/2027", "", "", "", "", ""],
        ["3/26-27", "12", "16/08/2027", "21/08/2027", "", "", "", None, None],
        ["3/26-27", "13", "23/08/2027", "28/08/2027", "", "", "Thi cuối kỳ HK3/2627", None, None],
    ]
    extracted = extract_semesters_from_calendar_rows(synthetic_rows)
    calendar_json = json.loads((DEFAULT_PROFILES_DIR / "hcmus_fit_2026_2027.json").read_text(encoding="utf-8"))
    assert extracted == calendar_json["semesters"]
