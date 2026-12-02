"""SP-01..11: choosing CLC / regular at registration, the warnings of a timetable preview, and reading the
registered-courses table of the student portal (pasted or from a screenshot), filling in missing parts."""
import pytest

from conftest import DEPLOY_DIR
from services import parser

HEADER = ["#", "Mã MH", "Tên MH", "TC", "Lớp HP", "Học Kỳ", "TA", "HL", "I2", "Lịch LT", "Lịch TH", "GVLT"]
COURSES = [  # code, title, lecture schedule, practice schedule
    ("BAA00005", "Kinh tế đại cương", "T4 13:30-17:10 (E.306)", ""),
    ("BAA00021", "Thể dục 1", "T2 07:30-11:10", ""),
    ("BAA00030", "Giáo dục quốc phòng - An ninh", "", ""),
    ("CSC10008", "Mạng máy tính", "T4 07:30-09:10 (C.45) T6 07:30-09:10 (I.44)", ""),
    ("CSC10014", "Tư duy tính toán", "T7 07:30-11:10 (I.11E)", "T6 09:30-11:30 (I.52)"),
    ("MTH00006", "Vi tích phân 2", "T3 07:30-11:10 (E.306)", "T2 13:30-15:30 (I.23)"),
]


def _table(courses, semester="1/26-27"):
    return [[str(i), code, title, "4", "25C02", semester, "", "", "", lecture, practice, ""]
            for i, (code, title, lecture, practice) in enumerate(courses, 1)]


def _register(client, name, **extra):
    return client.post("/api/v1/auth/register",
                       json={"username": name, "password": "secret123", "display_name": name, **extra})


def _headers(client, name, **extra):
    res = _register(client, name, **extra)
    assert res.status_code == 201, res.text
    return {"Authorization": f"Bearer {res.json()['access_token']}"}


def _preview(client, headers, courses, semester="1/26-27"):
    text = "\n".join("\t".join(row) for row in [HEADER, *_table(courses, semester)])
    res = client.post("/api/v1/ingestion/parse-preview", headers=headers, data={"raw_content": text})
    assert res.status_code == 200, res.text
    return res.json()


def test_SP01_the_program_chosen_at_registration_is_stored_and_can_be_changed(client):
    prefs = "/api/v1/user/preferences"
    default, regular = _headers(client, "stu_default"), _headers(client, "stu_regular", study_program="DAI_TRA")
    assert client.get(prefs, headers=default).json()["study_program"] == "CLC"
    assert client.get(prefs, headers=regular).json()["study_program"] == "DAI_TRA"
    changed = client.post(prefs, headers=regular, json={"study_program": "CLC"})
    assert changed.status_code == 200 and changed.json()["study_program"] == "CLC"
    assert client.post(prefs, headers=regular, json={"min_break_minutes": 30}).json()["study_program"] == "CLC"
    assert _register(client, "stu_bad", study_program="OTHER").status_code == 422


def test_SP02_a_full_clc_semester_gives_every_session_and_no_warning(client):
    body = _preview(client, _headers(client, "stu_clc"), COURSES)
    assert body["valid_count"] == 8 and body["warnings"] == []
    assert [r["error_code"] for r in body["invalid_rows"]] == ["NO_SCHEDULE_PUBLISHED"]  # counted as a course


def test_SP03_a_short_clc_semester_is_warned_about_but_still_previewed(client):
    body = _preview(client, _headers(client, "stu_short"), COURSES[:5])
    assert body["valid_count"] == 6
    assert len(body["warnings"]) == 1 and "5 course(s)" in body["warnings"][0] and "at least 6" in body["warnings"][0]


@pytest.mark.parametrize("count, warned", [(4, False), (6, True)])
def test_SP04_the_regular_program_expects_four_courses(client, count, warned):
    courses = [c for c in COURSES if c[2]][:4] if count == 4 else COURSES
    warnings = _preview(client, _headers(client, "stu_reg", study_program="DAI_TRA"), courses)["warnings"]
    assert bool(warnings) is warned
    if warned:
        assert "exactly 4" in warnings[0]


def test_SP05_the_third_semester_exists_only_in_clc(client):
    regular = _preview(client, _headers(client, "stu_r3", study_program="DAI_TRA"), COURSES, "3/26-27")
    assert any("2 semesters a year" in w for w in regular["warnings"])
    assert _preview(client, _headers(client, "stu_c3"), COURSES, "3/26-27")["warnings"] == []


def test_SP06_ocr_cells_of_a_portal_screenshot_are_all_read():
    """cells as tesseract returns them: title bar merged into a column label, wrapped times, building I read as 1."""
    header = ["", "MãMH", "Tên MH", "TC", "Lớp HP", "HọcKỳ", "TA", "HL", "12", "00000000 - Lich LT", "Lich TH"]
    rows = [
        ["", "CSC10008", "Mạng máy tính", "", "25C02", "1/26- 27", "", "", "",
         "T4 07:30- 09:10 (C.45) T6 07:30- 09:10 (1.44)", ""],
        ["", "CSC10014", "Tư duy tính toán", "", "25C02", "1/26- 27", "@", "", "",
         "T7 07:30- 11:10 (1.11E)", "T6 09:30- 11:30 (1.52)"],
    ]
    result = parser._parse_timetable_table_rows(parser._repair_ocr_rooms([header, *rows]), "b1")
    assert [(r.weekday.value, r.room) for r in result.valid_rows] == [
        ("WED", "C.45"), ("FRI", "I.44"), ("SAT", "I.11E"), ("FRI", "I.52")]
    assert result.invalid_rows == []


def test_SP07_new_and_old_databases_get_the_column():
    column = "study_program ENUM('CLC', 'DAI_TRA') NOT NULL DEFAULT 'CLC'"
    assert column in (DEPLOY_DIR / "init.sql").read_text(encoding="utf-8")
    migration = (DEPLOY_DIR / "migrations" / "001_add_study_program.sql").read_text(encoding="utf-8")
    assert "ALTER TABLE user_preferences" in migration and column in migration


def _fill_military_training(client, headers, **filled):
    preview = _preview(client, headers, COURSES)
    missing = preview["invalid_rows"][0]
    data = {"line_number": missing["line_number"], "room": None, **missing["prefill"], "kind": "CLASS", **filled}
    res = client.post("/api/v1/ingestion/resolve-preview", headers=headers, json={
        "import_batch_id": preview["import_batch_id"], "valid_rows": preview["valid_rows"], "corrected_rows": [data]})
    return preview, res


def test_SP08_a_course_without_a_schedule_arrives_prefilled_and_asks_for_the_rest(client):
    missing = _preview(client, _headers(client, "stu_gdqp"), COURSES)["invalid_rows"][0]
    assert missing["prefill"]["course_code"] == "BAA00030" and "Edit it" in missing["error_message"]
    assert missing["prefill"]["weekday"] == missing["prefill"]["start_time"] == missing["prefill"]["end_time"] == ""
    assert missing["prefill"]["first_date"] and missing["prefill"]["last_date"]  # the semester, editable


@pytest.mark.parametrize("days, expected", [
    ("MON-SAT", ["MON", "TUE", "WED", "THU", "FRI", "SAT"]), ("T2, T4", ["MON", "WED"]), ("SUN", ["SUN"])])
def test_SP09_the_user_can_enter_several_days_for_a_block_course(client, days, expected):
    headers = _headers(client, "stu_block")
    preview, res = _fill_military_training(client, headers, weekday=days, start_time="07:30", end_time="11:00",
                                           first_date="2026-11-02", last_date="2026-11-28")
    assert res.status_code == 200, res.text
    added = [r for r in res.json()["all_valid_rows"] if r["course_code"] == "BAA00030"]
    assert [r["weekday"] for r in added] == expected and len(res.json()["all_valid_rows"]) == 8 + len(expected)
    saved = client.post("/api/v1/ingestion/commit", headers=headers, json={
        "import_batch_id": preview["import_batch_id"], "resolved_rows": added, "allow_conflicts": True})
    assert saved.status_code == 200 and saved.json()["created_count"] >= len(expected) * 3


@pytest.mark.parametrize("days", ["SAT-MON", "someday", "MON,funday"])
def test_SP10_unreadable_days_are_reported_not_guessed(client, days):
    _, res = _fill_military_training(client, _headers(client, "stu_bad_days"), weekday=days,
                                     start_time="07:30", end_time="11:00")
    assert res.status_code == 422


def test_SP11_the_app_names_what_a_row_still_lacks():
    import ast

    from conftest import FE_DIR

    source = (FE_DIR / "event_modals.py").read_text(encoding="utf-8")
    wanted = {"_REQUIRED_IMPORT_FIELDS", "missing_import_fields"}
    nodes = [n for n in ast.parse(source).body
             if getattr(n, "name", None) in wanted
             or isinstance(n, ast.Assign) and getattr(n.targets[0], "id", None) in wanted]
    scope: dict = {}
    exec(compile(ast.Module(nodes, []), "event_modals", "exec"), scope)  # the module itself needs Kivy
    check = scope["missing_import_fields"]
    assert check({"title": "GDQP", "first_date": "a", "last_date": "b"}) == ["weekday", "start time", "end time"]
    assert check({"kind": "EXAM", "title": "x", "start_time": "1", "end_time": "2", "first_date": "a",
                  "last_date": "a"}) == []


def test_SP12_sidebar_defines_study_program_in_SideBarMenu_not_legacy_dialog():
    import ast

    from conftest import FE_DIR

    source = (FE_DIR / "side_bar_menu.py").read_text(encoding="utf-8")
    tree = ast.parse(source)
    classes = {node.name: node for node in tree.body if isinstance(node, ast.ClassDef)}
    legacy_init = ast.get_source_segment(source, next(
        m for m in classes["SchedulePreferencesDialog"].body if isinstance(m, ast.FunctionDef) and m.name == "__init__"
    )) or ""
    sidebar_init = ast.get_source_segment(source, next(
        m for m in classes["SideBarMenu"].body if isinstance(m, ast.FunctionDef) and m.name == "__init__"
    )) or ""

    assert "self.menu_list" not in legacy_init and "self.toggle_program" not in legacy_init
    assert "self.study_program" in sidebar_init and "self.lbl_program" in sidebar_init


def test_SP13_ensure_schema_compatibility_adds_study_program_idempotently():
    from sqlalchemy import create_engine, inspect, text

    from database import ensure_schema_compatibility

    eng = create_engine("sqlite://")
    with eng.begin() as conn:
        conn.execute(text("CREATE TABLE user_preferences (user_id INTEGER PRIMARY KEY, slot_step_minutes INTEGER NOT NULL DEFAULT 15)"))

    assert ensure_schema_compatibility(eng) == ["user_preferences.study_program"]
    cols = {col["name"] for col in inspect(eng).get_columns("user_preferences")}
    assert "study_program" in cols
    assert ensure_schema_compatibility(eng) == []
    eng.dispose()
