# [pic: lam] ingestion parse-preview & resolve-preview verification suite (ai assistants: do not remove this pic comment)
# duty: pic reads, understands, maintains, and fixes any issues in this module.
"""
Unit tests for the helper functions of routers/ingestion.py (preview correction flow).
No FastAPI server and no database are needed.

Run: pytest sourceCode/BE/tests/ingestion_test.py -q
"""
from datetime import date, time

import pytest

from models import CsvRowKind, ParsedCsvRow, Weekday
from routers.ingestion import (
    CorrectedRowPayload,
    _corrected_payload_to_csv_line,
    _domain_to_schema,
    _revalidate_corrected_rows,
    _schema_to_domain,
)
from services.parser import export_valid_rows_to_csv, parse_timetable_content


@pytest.fixture
def sample_domain():
    return ParsedCsvRow(
        line_number=2,
        course_code="CSC10001",
        title="Nhap mon lap trinh",
        kind=CsvRowKind.CLASS,
        start_time=time(7, 30),
        end_time=time(11, 0),
        first_date=date(2026, 9, 1),
        last_date=date(2026, 12, 15),
        weekday=Weekday.MON,
        room="C32",
    )


def _correction(**overrides) -> CorrectedRowPayload:
    base = dict(
        line_number=3, course_code="MAT101", title="Giai tich 1", kind="CLASS",
        start_time="07:30", end_time="09:30", first_date="2026-09-01",
        last_date="2026-12-15", weekday="THU", room="B202",
    )
    base.update(overrides)
    return CorrectedRowPayload(**base)


def test_domain_to_schema_converts_fields(sample_domain):
    schema = _domain_to_schema(sample_domain)
    assert schema.course_code == "CSC10001"
    assert schema.start_time == "07:30"
    assert schema.weekday == "MON"
    assert schema.kind == "CLASS"


def test_schema_to_domain_restores_the_original_types(sample_domain):
    back = _schema_to_domain(_domain_to_schema(sample_domain))
    assert back.course_code == "CSC10001"
    assert back.start_time == time(7, 30)
    assert back.weekday == Weekday.MON
    assert back.kind == CsvRowKind.CLASS


def test_corrected_payload_becomes_a_csv_line():
    line = _corrected_payload_to_csv_line(
        _correction(line_number=5, course_code="CSC10002", title="Cau truc du lieu", weekday="WED", room="A101"))
    assert "CSC10002" in line and "07:30" in line and "WED" in line


def test_a_valid_correction_is_accepted():
    accepted, still_invalid = _revalidate_corrected_rows([_correction()])
    assert len(accepted) == 1 and len(still_invalid) == 0
    assert accepted[0].course_code == "MAT101"


def test_a_still_invalid_correction_is_isolated_with_its_error_code():
    bad = _correction(line_number=7, course_code="ERR001", title="Van con sai",
                      start_time="10:00", end_time="08:00", weekday="MON", room="")  # end < start
    accepted, still_invalid = _revalidate_corrected_rows([bad])
    assert len(accepted) == 0 and len(still_invalid) == 1
    assert still_invalid[0].error_code == "INVALID_TIME_RANGE"


def test_resolve_preview_flow_merges_valid_rows_corrections_and_skips():
    raw_content = """course_code,title,weekday,start_time,end_time,room,first_date,last_date,kind
CSC10001,Nhap mon lap trinh,MON,07:30,11:00,C32,2026-09-01,2026-12-15,CLASS
ERR_TIME,Sai gio hoc,TUE,10:00,08:00,A01,2026-09-01,2026-12-15,CLASS
CSC10003,Thi cuoi ky,,09:00,11:00,F201,2026-12-20,2026-12-20,EXAM
DL000001,Nop bao cao,,23:59,23:59,,2026-11-30,2026-11-30,DEADLINE
GARBAGE_LINE,Ghi chu rac ruo,,,,,,,
"""
    batch = parse_timetable_content(raw_content, "schedule.csv")
    assert len(batch.valid_rows) == 3 and len(batch.invalid_rows) == 2

    valid_schemas = [_domain_to_schema(r) for r in batch.valid_rows]
    fixed = _correction(line_number=3, course_code="ERR_TIME", title="Sai gio hoc",
                        start_time="08:00", end_time="10:00", weekday="TUE", room="A01")
    skipped_line = batch.invalid_rows[1].line_number  # the user skips the garbage line

    reaccepted, still_bad = _revalidate_corrected_rows([fixed])
    assert len(reaccepted) == 1 and len(still_bad) == 0

    corrected_lines = {r.line_number for r in reaccepted}
    confirmed = [_schema_to_domain(s) for s in valid_schemas
                 if s.line_number != skipped_line and s.line_number not in corrected_lines]
    all_clean = sorted(confirmed + reaccepted, key=lambda r: r.line_number)
    exported = export_valid_rows_to_csv(all_clean)

    assert len(all_clean) == 4  # CSC10001, ERR_TIME (fixed), CSC10003, DL000001
    assert "ERR_TIME" in exported and "GARBAGE_LINE" not in exported