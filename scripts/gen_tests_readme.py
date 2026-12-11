"""
Generate (or check) the file table of tests/README.md from the test files themselves, so the numbers cannot go stale.

    python scripts/gen_tests_readme.py            # print the block
    python scripts/gen_tests_readme.py --write    # rewrite the block between the markers in tests/README.md
    python scripts/gen_tests_readme.py --check    # exit 1 when tests/README.md is out of date

tests/README.md must contain these two marker lines; everything between them is generated:
    <!-- BEGIN:test-table -->
    <!-- END:test-table -->

What is counted: functions named test_* (also methods). A parametrized test counts once here, pytest reports one case per value.
Run `pytest tests --collect-only -q` when you need the number of collected cases.
"""
from __future__ import annotations

import argparse
import ast
import re
import sys
from pathlib import Path

BEGIN, END = "<!-- BEGIN:test-table -->", "<!-- END:test-table -->"

# level of each file (edit when a file is added); a file missing here is listed under "Unclassified"
LEVELS: dict[str, list[str]] = {
    "Unit": [
        "test_free_slots_accuracy", "test_split_task", "test_scheduling_engine", "test_time_and_grid",
        "test_nlu_and_normalizer", "test_parser_formats", "test_parser_import", "test_priority_queue",
        "test_fe_fallback", "test_fe_notifier", "test_fe_event_store", "test_kb_crawler",
    ],
    "Integration": [
        "test_be_domain_and_auth", "test_be_ingestion_search", "test_be_proposals", "test_be_scheduling",
        "test_be_oauth", "test_be_rag_timetable", "test_proposal_state_machine", "test_reminders_audit",
        "test_security_matrix", "test_oauth_flow", "test_fe_oauth_flow", "test_database_layer",
        "test_user_data_db", "test_kb_structured", "test_search_schema", "test_events_api", "test_ai_layer",
    ],
    "Functional": [
        "test_e2e_student_journeys", "test_study_program", "test_priority1_fixes", "test_priority2_fixes",
        "test_security_and_ops", "test_frontend",
    ],
    "System": ["test_rag_quality", "test_release_blockers"],
    "Project health": ["test_project_health"],
}
LEVEL_ORDER = list(LEVELS) + ["Unclassified"]
LEVEL_OF = {stem: level for level, stems in LEVELS.items() for stem in stems}

# test_<PREFIX>[_]<digits>[letter]_...  e.g. test_E2E01_x, test_P2F05_x, test_DB22_x, test_FE17a_x
ID_RE = re.compile(r"^test_([A-Z][A-Z0-9]*?)_?(\d{2,})[a-z]?_")
ID_ONLY_RE = re.compile(r"[A-Z0-9][A-Z0-9\-\.\s,]*")  # a docstring head such as "BE-01..20"


def summarise(path: Path) -> dict:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    names = [n.name for n in ast.walk(tree)
             if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name.startswith("test_")]
    ranges: dict[str, list[int]] = {}
    for name in names:
        m = ID_RE.match(name)
        if m:
            ranges.setdefault(m.group(1), []).append(int(m.group(2)))
    ids = ", ".join(f"{p}-{min(v):02d}..{max(v):02d}" if min(v) != max(v) else f"{p}-{min(v):02d}"
                    for p, v in ranges.items()) or "-"
    doc = (ast.get_docstring(tree) or "").strip()
    first = next((ln.strip() for ln in doc.splitlines() if ln.strip()), "")
    head, sep, tail = first.partition(": ")
    if sep and ".." in head and ID_ONLY_RE.fullmatch(head):
        first = tail  # drop a leading "BE-01..20:" id range, it has its own column
    first = first.replace("|", "/")
    covers = first if len(first) <= 150 else first[:147].rstrip() + "..."
    return {"stem": path.stem, "count": len(names), "ids": ids, "covers": covers or "-",
            "level": LEVEL_OF.get(path.stem, "Unclassified")}


def render(tests_dir: Path) -> str:
    rows = [summarise(p) for p in sorted(tests_dir.glob("test_*.py"))]
    total = sum(r["count"] for r in rows)
    by_level = {lv: [r for r in rows if r["level"] == lv] for lv in LEVEL_ORDER}
    out = [f"{total} test functions in {len(rows)} files (parametrized tests count once).", ""]
    out += ["| Level | Files | Test functions |", "|---|---|---|"]
    for lv in LEVEL_ORDER:
        if by_level[lv]:
            out.append(f"| {lv} | {len(by_level[lv])} | {sum(r['count'] for r in by_level[lv])} |")
    out += ["", "| Level | File | IDs | Tests | Covers |", "|---|---|---|---|---|"]
    for lv in LEVEL_ORDER:
        for r in by_level[lv]:
            out.append(f"| {lv} | `{r['stem']}.py` | {r['ids']} | {r['count']} | {r['covers']} |")
    unclassified = [r["stem"] for r in by_level["Unclassified"]]
    if unclassified:
        out += ["", f"Unclassified (add to LEVELS in scripts/gen_tests_readme.py): {', '.join(unclassified)}"]
    return "\n".join(out)


def splice(readme_text: str, block: str) -> str | None:
    if BEGIN not in readme_text or END not in readme_text:
        return None
    head, rest = readme_text.split(BEGIN, 1)
    _, tail = rest.split(END, 1)
    return f"{head}{BEGIN}\n{block}\n{END}{tail}"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent,
                    help="repository root (default: parent of scripts/)")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true", help="rewrite the generated block in tests/README.md")
    mode.add_argument("--check", action="store_true", help="exit 1 when tests/README.md is out of date")
    args = ap.parse_args()

    tests_dir = args.root / "tests"
    readme = tests_dir / "README.md"
    block = render(tests_dir)
    if not (args.write or args.check):
        print(block)
        return 0

    current = readme.read_text(encoding="utf-8")
    updated = splice(current, block)
    if updated is None:
        print(f"{readme}: add the two marker lines first:\n{BEGIN}\n{END}")
        return 2
    if args.check:
        if updated.replace("\r\n", "\n") != current.replace("\r\n", "\n"):
            print("tests/README.md is out of date; run: python scripts/gen_tests_readme.py --write")
            return 1
        print("tests/README.md is up to date")
        return 0
    readme.write_text(updated, encoding="utf-8", newline="\n")
    print(f"updated {readme}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
