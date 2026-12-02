# [pic: khoi] study program rules (CLC / regular) used when previewing a timetable import
"""rules of each study program and the warnings shown while previewing a timetable. Warnings never block saving."""
from dataclasses import dataclass
from datetime import date, timedelta

from models import CsvRowKind, InvalidCsvRow, ParsedCsvRow, StudyProgram
from services.academic_profile import load_calendars, normalize_semester_code


@dataclass(frozen=True)
class ProgramRule:
    label: str
    semesters_per_year: int
    courses_per_semester: int
    exact: bool  # True: exactly that many courses; False: at least that many


PROGRAM_RULES: dict[StudyProgram, ProgramRule] = {
    StudyProgram.CLC: ProgramRule("CLC", semesters_per_year=3, courses_per_semester=6, exact=False),
    # no regular-program timetable or calendar has been provided yet; these are the team's placeholder rules
    StudyProgram.DAI_TRA: ProgramRule("regular", semesters_per_year=2, courses_per_semester=4, exact=True),
}


def semester_of(first: date, last: date) -> str | None:
    """the known semester code whose teaching window holds [first, last]; None for dates outside every calendar."""
    for calendar in load_calendars():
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


def _invalid_course(row: InvalidCsvRow) -> tuple[str, str | None]:
    """(course key, semester) of a row that could not become a session, e.g. a course without a schedule."""
    data = row.prefill or {}
    key = _course_key(data.get("course_code", ""), data.get("title", ""))
    try:
        semester = semester_of(date.fromisoformat(data["first_date"]), date.fromisoformat(data["last_date"]))
    except (KeyError, ValueError):
        semester = None
    return key, semester


def import_warnings(program: StudyProgram, rows: list[ParsedCsvRow], invalid_rows: list[InvalidCsvRow]) -> list[str]:
    """
    input: the student's program and the parsed preview rows.
    core logic: group classes into known semesters, count distinct courses (including registered courses without
                a published schedule) and compare with the program rule.
    output: human-readable warnings; empty when everything fits or no semester can be identified.
    """
    rule = PROGRAM_RULES[program]
    courses: dict[str, set[str]] = {}
    for row in rows:
        if row.kind != CsvRowKind.CLASS:
            continue
        semester = semester_of(row.first_date, row.last_date)
        if semester:
            courses.setdefault(semester, set()).add(_course_key(row.course_code, row.title))
    for invalid in invalid_rows:
        key, semester = _invalid_course(invalid)
        if key and semester in courses:
            courses[semester].add(key)

    warnings: list[str] = []
    for semester, found in sorted(courses.items()):
        if int(semester.split("/")[0]) > rule.semesters_per_year:
            warnings.append(
                f"The {rule.label} program has {rule.semesters_per_year} semesters a year, "
                f"but this timetable is for semester {semester}."
            )
        count = len(found)
        wrong = count != rule.courses_per_semester if rule.exact else count < rule.courses_per_semester
        if wrong:
            expected = "exactly" if rule.exact else "at least"
            warnings.append(
                f"Semester {semester}: {count} course(s) found, the {rule.label} program expects "
                f"{expected} {rule.courses_per_semester}. Check for missing or extra rows."
            )
    return warnings
