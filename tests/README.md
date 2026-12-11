# System test suite (tester-owned)

Black-box / integration tests for **Backend, Database and Frontend**. They only *read* `sourceCode/`; nothing under
`sourceCode/` is modified. The module-level tests that the developers wrote stay in `sourceCode/BE/tests/`.

## Run

```bash
pip install -r requirements-fullStack.txt              # backend + UI + pytest + crawler
python -m pytest tests -v                              # from the repository root
python -m pytest tests -rx                             # also list every known defect / gap (xfail reasons)
```

- `sourceCode/BE/tests` are different: they use the MySQL on port 3307 when it is running (each test is rolled back)
  and SQLite otherwise. Point `TEST_DATABASE_URL` at an unused port to force SQLite.
- **Default database: in-memory SQLite.** No Docker, fresh schema for every test; full runs have taken between 2 and 20 minutes on a developer laptop.
- **Against real MySQL:** `set TEST_DATABASE_URL=mysql+pymysql://user:pw@127.0.0.1:3307/<scratch_schema>` first.
  Tables are dropped and recreated per test, so use a scratch schema, never `university_assistant` with real data.
- The AI engine (vLLM) is always simulated: down by default, scripted per test. No GPU needed.
- Runtime files (AI error log, reminder audit, RAG index) are redirected to pytest temp folders.

## Files and cases

<!-- BEGIN:test-table -->

703 test functions in 38 files (parametrized tests count once).

| Level          | Files | Test functions |
| -------------- | ----- | -------------- |
| Unit           | 12    | 308            |
| Integration    | 17    | 265            |
| Functional     | 6     | 106            |
| System         | 2     | 14             |
| Project health | 1     | 10             |

| Level          | File                               | IDs                  | Tests | Covers                                                                                                                 |
| -------------- | ---------------------------------- | -------------------- | ----- | ---------------------------------------------------------------------------------------------------------------------- |
| Unit           | `test_fe_event_store.py`         | ES-01..08, ST-01..03 | 12    | ES-01..ES-08 (event store: the calendar shows real events) and ST-01..ST-03 (Docker status page).                      |
| Unit           | `test_fe_fallback.py`            | FB-01..09            | 9     | client-side AI timeout fallback helpers (P1-9). Pure Python, no Kivy needed.                                           |
| Unit           | `test_fe_notifier.py`            | NT-01..10            | 10    | local reminder scheduling on the phone (P2-9), with fake timers and a fake notifier.                                   |
| Unit           | `test_free_slots_accuracy.py`    | -                    | 48    | QA: accuracy of services.search_engine.find_free_slots (sort-and-sweep free-time engine).                              |
| Unit           | `test_kb_crawler.py`             | KB-01..19            | 19    | knowledge-base collector (offline, no network): extraction, link rules, robots, privacy, loader.                       |
| Unit           | `test_nlu_and_normalizer.py`     | NLU-01..32           | 32    | NLU pipeline and normalizer tests.                                                                                     |
| Unit           | `test_parser_formats.py`         | -                    | 42    | QA: timetable parser beyond the 9-column CSV: aliased/Markdown/TSV tables, multi-session schedule cells, text-file     |
| Unit           | `test_parser_import.py`          | -                    | 24    | QA: timetable CSV parser (services.parser.parse_timetable_content) and import conflict detection (services.validator). |
| Unit           | `test_priority_queue.py`         | PRI-01..22           | 22    | Priority queue and batch scheduling tests.                                                                             |
| Unit           | `test_scheduling_engine.py`      | ENG-01..35           | 35    | Scheduling engine unit tests.                                                                                          |
| Unit           | `test_split_task.py`             | -                    | 25    | QA: accuracy of services.proposals.split_task (greedy recursive task splitting, P2-4).                                 |
| Unit           | `test_time_and_grid.py`          | TIME-01..30          | 30    | Timezone and 15-minute grid contract tests.                                                                            |
| Integration    | `test_ai_layer.py`               | AI-01..24            | 24    | NLU pipeline through the HTTP API (P1-7, P2-1/2/3/6), fallback (P1-9 server side), privacy (P1-2), reminders (P2-13).  |
| Integration    | `test_be_domain_and_auth.py`     | BE-01..20            | 20    | domain rules (AGENTS.md sections 3, 6), validator (P1-6) and authentication (P1-3).                                    |
| Integration    | `test_be_ingestion_search.py`    | BE-21..42            | 22    | timetable parser (P1-4), ingestion API, conflict resolution, re-import, data isolation, search engine.                 |
| Integration    | `test_be_oauth.py`               | OA-01..09            | 9     | Google / GitHub sign-in (P2-8) with a fake provider (no network).                                                      |
| Integration    | `test_be_proposals.py`           | PR-01..12            | 12    | proposal lifecycle API (AGENTS.md section 4): create -> confirm / reject / reschedule, manual picker.                  |
| Integration    | `test_be_rag_timetable.py`       | RG-01..05            | 5     | confirmed timetable rows are indexed for retrieval (P1-4).                                                             |
| Integration    | `test_be_scheduling.py`          | SC-01..10            | 10    | edge-case scheduling (P2-4 splitting, demotion), priority queue (P2-5). Builds on the proposal API.                    |
| Integration    | `test_database_layer.py`         | DB-01..22            | 22    | schema parity (init.sql vs ORM), constraints, soft-delete helpers, Docker/deploy configuration.                        |
| Integration    | `test_events_api.py`             | -                    | 4     | Coverage boost tests for routers/events.py and services/temporal.py (no server required).                              |
| Integration    | `test_fe_oauth_flow.py`          | OF-01..06            | 6     | the app side of Google / GitHub sign-in (P2-8): loopback redirect, state check, backend exchange.                      |
| Integration    | `test_kb_structured.py`          | KS-01..18            | 18    | structured extraction (pages -> rows) and loading into the kb_* tables (SQLite stands in for MySQL).                   |
| Integration    | `test_oauth_flow.py`             | OA2-01..10           | 10    | OAuth state hardening and account separation (P2-8). Complements test_be_oauth.py.                                     |
| Integration    | `test_proposal_state_machine.py` | PSM-01..28           | 28    | Proposal state machine tests.                                                                                          |
| Integration    | `test_reminders_audit.py`        | REM-01..22           | 22    | Reminders and audit trail tests.                                                                                       |
| Integration    | `test_search_schema.py`          | SS-01..07            | 7     | the search-engine SQL file is separate from the scheduling schema (static checks, no MySQL needed).                    |
| Integration    | `test_security_matrix.py`        | SEC-01..35           | 32    | Security matrix tests.                                                                                                 |
| Integration    | `test_user_data_db.py`           | UD-01..14            | 14    | the local user-data database (sourceCode/Database/user_data/create_user_db.py).                                        |
| Functional     | `test_e2e_student_journeys.py`   | E2E-01..35           | 35    | End-to-end student workflow tests.                                                                                     |
| Functional     | `test_frontend.py`               | FE-01..17            | 22    | frontend deliverables (P1-1, P1-8, P1-9) and the only UI that exists today                                             |
| Functional     | `test_priority1_fixes.py`        | P1F-01..09           | 10    | user-visible bugs around rejected / deleted tasks, past bookings, clashes, chat requests,                              |
| Functional     | `test_priority2_fixes.py`        | P2F-01..11           | 11    | reminder times after edits, personal retrieval in the NLU prompt, suggested slots on the calendar,                     |
| Functional     | `test_security_and_ops.py`       | SO-01..11            | 12    | token revocation that survives a restart, app logs and local storage without secrets, resuming a                       |
| Functional     | `test_study_program.py`          | SP-01..16            | 16    | choosing CLC / regular at registration, the warnings of a timetable preview, and reading the                           |
| System         | `test_rag_quality.py`            | -                    | 9     | QA: retrieval quality of the offline vector index (services.rag: feature-hashing embed + VectorIndex.search).          |
| System         | `test_release_blockers.py`       | RB-01..04            | 5     | regressions for the broken database init, default secrets in Docker and double booking.                                |
| Project health | `test_project_health.py`         | PH-01..10            | 10    | whole-repository health checks that catch merge accidents, broken wiring and stale docs.                               |

<!-- END:test-table -->

## Known defects and gaps

No test is currently failing. The earlier expected failures (DEFECT-01 file upload crash, DEFECT-02 vague dates,
DEFECT-03 hard-coded IP, GAP-01..04 engine / chat UI / fallback / Android spec) were fixed and their `xfail` markers removed. New gaps should be added
as `@pytest.mark.xfail(strict=True, reason="...")` tests so they stay visible and turn red when fixed.

What is still NOT covered by automated tests: the live model (JSON adherence >= 98 %, latency < 4 s), real Android
devices (AlarmManager, buildozer build), MySQL-only behaviour (run `sourceCode/BE/tests` against the host database),
and encryption of MySQL data at rest.
