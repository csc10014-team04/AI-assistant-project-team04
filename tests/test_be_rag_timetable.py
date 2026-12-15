"""RG-01, RG-05: timetable rows stay in the calendar database only; the row description stays readable."""
from conftest import class_row
from services import rag


def commit(client, acc, batch, rows, replace=False):
    res = client.post("/api/v1/ingestion/commit", headers=acc.h,
                      json={"import_batch_id": batch, "resolved_rows": rows, "replace_previous_imports": replace})
    assert res.status_code == 200, res.text
    return res


def test_RG01_commit_no_longer_creates_a_personal_index(client, alice):
    commit(client, alice, "b1", [class_row(title="Computational Thinking")])
    assert rag.VectorIndex(alice.id).search("Computational Thinking", 10) == []


def test_RG05_row_description_is_readable_vietnamese_with_dates():
    from types import SimpleNamespace
    from datetime import date, time
    row = SimpleNamespace(course_code="X1", title="Lab", kind="CLASS", weekday="SAT", room=None,
                          start_time=time(7, 30), end_time=time(9, 0), first_date=date(2026, 9, 7), last_date=date(2026, 12, 1))
    assert rag.describe_timetable_row(row) == "X1 Lab (CLASS): Thứ 7 07:30-09:00, từ 2026-09-07 đến 2026-12-01"
