# [pic: khoi] study program rules (CLC / regular) used when previewing a timetable import
"""rules of each study program and the warnings shown while previewing a timetable. Warnings never block saving."""
from dataclasses import dataclass
from datetime import date, timedelta

from models import CsvRowKind, InvalidCsvRow, ParsedCsvRow, StudyProgram
from services.academic_profile import load_calendars, normalize_semester_code, profile_id_for_program


@dataclass(frozen=True)
class ProgramRule:
    label: str
    max_semesters_per_year: int
    min_courses: int
    max_courses: int
    summer_min_courses: int | None = None
    summer_max_courses: int | None = None


# flexible soft bounds based on HCMUS 2026-2027 academic plans (CLC and Dai tra / Tai nang both have HK1, HK2, HK He)
PROGRAM_RULES: dict[StudyProgram, ProgramRule] = {
    StudyProgram.CLC: ProgramRule("CLC", max_semesters_per_year=3, min_courses=3, max_courses=10, summer_min_courses=1, summer_max_courses=4),
    StudyProgram.DAI_TRA: ProgramRule("regular", max_semesters_per_year=3, min_courses=3, max_courses=10, summer_min_courses=1, summer_max_courses=4),
}


def semester_of(first: date, last: date, program: StudyProgram | None = None) -> str | None:
    """the known semester code whose teaching window holds [first, last]; None for dates outside every calendar."""
    calendars = (
        [*load_calendars(profile_id=profile_id_for_program(program)), *load_calendars()]
        if program is not None
        else load_calendars()
    )
    for calendar in calendars:
        for code, entry in (calendar.get("semesters") or {}).items():
            try:
                start = date.fromisoformat(entry["teaching_start"])
                end = date.fromisoformat(entry["teaching_end"])
            except (KeyError, TypeError, ValueError):
                continue
            # a hand-typed range may start or end a few days off; it still belongs to this semester
            if start - timedelta(days=7) <= first <= last <= end + timedelta(days=7):
                return normalize_semester_code(str(code))
    return None


def _course_key(code: str, title: str) -> str:
    return (code or "").strip().upper() or " ".join((title or "").split()).lower()


def _invalid_course(row: InvalidCsvRow, program: StudyProgram | None = None) -> tuple[str, str | None]:
    """(course key, semester) of a row that could not become a session, e.g. a course without a schedule."""
    data = row.prefill or {}
    key = _course_key(data.get("course_code", ""), data.get("title", ""))
    try:
        semester = semester_of(
            date.fromisoformat(data["first_date"]),
            date.fromisoformat(data["last_date"]),
            program=program,
        )
    except (KeyError, ValueError):
        semester = None
    return key, semester


def import_warnings(program: StudyProgram, rows: list[ParsedCsvRow], invalid_rows: list[InvalidCsvRow]) -> list[str]:
    """
    input: the student's program and the parsed preview rows.
    core logic: group classes into known semesters, count distinct courses (including registered courses without
                a published schedule) and flag only clearly unusual loads against flexible bounds.
    output: human-readable warnings (never blocking save); empty when counts fit typical ranges.
    """
    rule = PROGRAM_RULES[program]
    courses: dict[str, set[str]] = {}
    for row in rows:
        if row.kind != CsvRowKind.CLASS:
            continue
        semester = semester_of(row.first_date, row.last_date, program=program)
        if semester:
            courses.setdefault(semester, set()).add(_course_key(row.course_code, row.title))
    for invalid in invalid_rows:
        key, semester = _invalid_course(invalid, program=program)
        if key and semester in courses:
            courses[semester].add(key)

    warnings: list[str] = []
    for semester, found in sorted(courses.items()):
        sem_num = int(semester.split("/")[0])
        if sem_num > rule.max_semesters_per_year:
            warnings.append(
                f"The {rule.label} program supports up to {rule.max_semesters_per_year} semesters a year, "
                f"but this timetable is for semester {semester}."
            )
        low = rule.summer_min_courses if sem_num == 3 and rule.summer_min_courses is not None else rule.min_courses
        high = rule.summer_max_courses if sem_num == 3 and rule.summer_max_courses is not None else rule.max_courses
        count = len(found)
        if count < low or count > high:
            warnings.append(
                f"Semester {semester}: {count} course(s) found (typical {rule.label} load is {low}-{high}). "
                "Check for missing or extra rows if unintended."
            )
    return warnings
