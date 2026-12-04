# Kiểm thử

[Về mục lục](../README.md) · [Bảng đối chiếu](../90-doi-chieu.md)

> Phần ghi **(tự động dò)** do script sinh từ mã bằng `ast`; phần còn lại viết tay sau khi đọc mã. Sinh lại: `python docs/learning_handbook/tools/build.py`.

## Mục lục trang

- [`sourceCode/BE/tests/conftest.py`](#sourcecode-be-tests-conftest-py) (8 định nghĩa)
- [`sourceCode/BE/tests/ingestion_test.py`](#sourcecode-be-tests-ingestion_test-py)
- [`sourceCode/BE/tests/parser_test.py`](#sourcecode-be-tests-parser_test-py) (2 định nghĩa)
- [`sourceCode/BE/tests/test_academic_profile.py`](#sourcecode-be-tests-test_academic_profile-py) (6 định nghĩa)
- [`sourceCode/BE/tests/test_ai_endpoints_audit.py`](#sourcecode-be-tests-test_ai_endpoints_audit-py) (13 định nghĩa)
- [`sourceCode/BE/tests/test_assistant_reminders_api.py`](#sourcecode-be-tests-test_assistant_reminders_api-py) (28 định nghĩa)
- [`sourceCode/BE/tests/test_audit_fixes.py`](#sourcecode-be-tests-test_audit_fixes-py) (13 định nghĩa)
- [`sourceCode/BE/tests/test_auth.py`](#sourcecode-be-tests-test_auth-py) (8 định nghĩa)
- [`sourceCode/BE/tests/test_events_and_search_coverage.py`](#sourcecode-be-tests-test_events_and_search_coverage-py) (31 định nghĩa)
- [`sourceCode/BE/tests/test_p2_ai.py`](#sourcecode-be-tests-test_p2_ai-py) (29 định nghĩa)
- [`sourceCode/BE/tests/test_privacy_nlu.py`](#sourcecode-be-tests-test_privacy_nlu-py) (32 định nghĩa)
- [`sourceCode/BE/tests/test_validator.py`](#sourcecode-be-tests-test_validator-py) (7 định nghĩa)
- [`tests/bench_pure.py`](#tests-bench_pure-py) (14 định nghĩa)
- [`tests/conftest.py`](#tests-conftest-py) (14 định nghĩa)
- [`tests/test_ai_layer.py`](#tests-test_ai_layer-py) (29 định nghĩa)
- [`tests/test_be_domain_and_auth.py`](#tests-test_be_domain_and_auth-py) (22 định nghĩa)
- [`tests/test_be_ingestion_search.py`](#tests-test_be_ingestion_search-py) (23 định nghĩa)
- [`tests/test_be_oauth.py`](#tests-test_be_oauth-py) (15 định nghĩa)
- [`tests/test_be_proposals.py`](#tests-test_be_proposals-py) (13 định nghĩa)
- [`tests/test_be_rag_timetable.py`](#tests-test_be_rag_timetable-py) (6 định nghĩa)
- [`tests/test_be_scheduling.py`](#tests-test_be_scheduling-py) (14 định nghĩa)
- [`tests/test_coverage_boost.py`](#tests-test_coverage_boost-py) (4 định nghĩa)
- [`tests/test_crypto.py`](#tests-test_crypto-py) (24 định nghĩa)
- [`tests/test_database_layer.py`](#tests-test_database_layer-py) (25 định nghĩa)
- [`tests/test_e2e_student_journeys.py`](#tests-test_e2e_student_journeys-py) (37 định nghĩa)
- [`tests/test_fe_event_store.py`](#tests-test_fe_event_store-py) (16 định nghĩa)
- [`tests/test_fe_fallback.py`](#tests-test_fe_fallback-py) (8 định nghĩa)
- [`tests/test_fe_notifier.py`](#tests-test_fe_notifier-py) (17 định nghĩa)
- [`tests/test_fe_oauth_flow.py`](#tests-test_fe_oauth_flow-py) (12 định nghĩa)
- [`tests/test_free_slots_accuracy.py`](#tests-test_free_slots_accuracy-py) (59 định nghĩa)
- [`tests/test_frontend.py`](#tests-test_frontend-py) (32 định nghĩa)
- [`tests/test_kb_crawler.py`](#tests-test_kb_crawler-py) (31 định nghĩa)
- [`tests/test_kb_structured.py`](#tests-test_kb_structured-py) (20 định nghĩa)
- [`tests/test_nlu_and_normalizer.py`](#tests-test_nlu_and_normalizer-py) (32 định nghĩa)
- [`tests/test_oauth_flow.py`](#tests-test_oauth_flow-py) (12 định nghĩa)
- [`tests/test_parser_formats.py`](#tests-test_parser_formats-py) (56 định nghĩa)
- [`tests/test_parser_import.py`](#tests-test_parser_import-py) (34 định nghĩa)
- [`tests/test_priority1_fixes.py`](#tests-test_priority1_fixes-py) (16 định nghĩa)
- [`tests/test_priority2_fixes.py`](#tests-test_priority2_fixes-py) (23 định nghĩa)
- [`tests/test_priority_queue.py`](#tests-test_priority_queue-py) (23 định nghĩa)
- [`tests/test_project_health.py`](#tests-test_project_health-py) (11 định nghĩa)
- [`tests/test_proposal_state_machine.py`](#tests-test_proposal_state_machine-py) (30 định nghĩa)
- [`tests/test_rag_quality.py`](#tests-test_rag_quality-py) (17 định nghĩa)
- [`tests/test_release_blockers.py`](#tests-test_release_blockers-py) (8 định nghĩa)
- [`tests/test_reminders_audit.py`](#tests-test_reminders_audit-py) (23 định nghĩa)
- [`tests/test_scheduling_engine.py`](#tests-test_scheduling_engine-py) (38 định nghĩa)
- [`tests/test_search_schema.py`](#tests-test_search_schema-py) (10 định nghĩa)
- [`tests/test_security_and_ops.py`](#tests-test_security_and_ops-py) (20 định nghĩa)
- [`tests/test_security_matrix.py`](#tests-test_security_matrix-py) (37 định nghĩa)
- [`tests/test_split_task.py`](#tests-test_split_task-py) (35 định nghĩa)
- [`tests/test_study_program.py`](#tests-test_study_program-py) (18 định nghĩa)
- [`tests/test_time_and_grid.py`](#tests-test_time_and_grid-py) (34 định nghĩa)
- [`tests/test_user_data_db.py`](#tests-test_user_data_db-py) (16 định nghĩa)
- [`sourceCode/BE/tests/README.md`](#sourcecode-be-tests-readme-md)
- [`sourceCode/BE/tests/data/nlu_eval.jsonl`](#sourcecode-be-tests-data-nlu_eval-jsonl)
- [`tests/QA_REPORT.md`](#tests-qa_report-md)
- [`tests/README.md`](#tests-readme-md)
- [`tests/bench_results.json`](#tests-bench_results-json)
- [`tests/requirements-ci.txt`](#tests-requirements-ci-txt)
- [`tests/search_eval.jsonl`](#tests-search_eval-jsonl)
- [`tests/search_eval_corpus.jsonl`](#tests-search_eval_corpus-jsonl)

<a id="sourcecode-be-tests-conftest-py"></a>
<!-- file: sourceCode/BE/tests/conftest.py -->
## `sourceCode/BE/tests/conftest.py`

**Vai trò.** Fixture của test module backend: ưu tiên MySQL Docker (3307) với savepoint rollback, tự chuyển SQLite khi không kết nối được. PIC: khoi.

**Biến:** `TEST_DATABASE_URL`, `REQUIRE_MYSQL`, `PERSIST_TEST_DATA`. **Chạy:** trong `sourceCode/BE`: `python -m pytest tests -q`.

**Cảnh báo:** nhánh SQLite gọi `drop_all`; nhánh `PERSIST_TEST_DATA=1` ghi thật vào database.

**Kiến thức:** SAVEPOINT, `join_transaction_mode="create_savepoint"`, test isolation.

- **File:** [sourceCode/BE/tests/conftest.py](../../../sourceCode/BE/tests/conftest.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/routers/reminders.py`, `sourceCode/BE/services/ai_logging.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="sourcecode-be-tests-conftest-py-_isolate_runtime_logs"></a>
<!-- def: sourceCode/BE/tests/conftest.py::_isolate_runtime_logs -->
#### `_isolate_runtime_logs`

- **Mục đích.** Log lỗi AI và audit vào thư mục tạm.
- **Input/Output (tự động dò).** Vào: `tmp_path`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng.** monkeypatch.
- **Lời gọi theo thứ tự (tự động dò).** `fixture`, `setattr`
- **Kiến thức.** Autouse.
- **Lỗi thường gặp.** Log lời gọi AI đi theo `LOG_PATH.parent` nên cũng vào tạm.
- **Vị trí.** [sourceCode/BE/tests/conftest.py:27](../../../sourceCode/BE/tests/conftest.py#L27)

<a id="sourcecode-be-tests-conftest-py-_bigint_as_integer"></a>
<!-- def: sourceCode/BE/tests/conftest.py::_bigint_as_integer -->
#### `_bigint_as_integer`

- **Mục đích.** SQLite tự tăng.
- **Input/Output (tự động dò).** Vào: `type_`, `compiler`, `kw`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng.** INTEGER.
- **Lời gọi theo thứ tự (tự động dò).** `compiles`
- **Kiến thức.** Dialect.
- **Lỗi thường gặp.** Không đáng kể.
- **Vị trí.** [sourceCode/BE/tests/conftest.py:37](../../../sourceCode/BE/tests/conftest.py#L37)

<a id="sourcecode-be-tests-conftest-py-_sqlite_fallback_engine"></a>
<!-- def: sourceCode/BE/tests/conftest.py::_sqlite_fallback_engine -->
#### `_sqlite_fallback_engine`

- **Mục đích.** Engine SQLite bộ nhớ.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `Engine`.
- **Luồng.** `StaticPool`.
- **Lời gọi theo thứ tự (tự động dò).** `create_engine`
- **Kiến thức.** Một connection chung.
- **Lỗi thường gặp.** Không kiểm được hành vi riêng MySQL.
- **Vị trí.** [sourceCode/BE/tests/conftest.py:41](../../../sourceCode/BE/tests/conftest.py#L41)

<a id="sourcecode-be-tests-conftest-py-resolve_test_database_url"></a>
<!-- def: sourceCode/BE/tests/conftest.py::resolve_test_database_url -->
#### `resolve_test_database_url`

- **Mục đích.** URL cho test.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `str`.
- **Luồng.** `TEST_DATABASE_URL` hoặc cấu hình dự án.
- **Lời gọi theo thứ tự (tự động dò).** `getenv`, `strip`, `replace`, `resolve_database_url`
- **Kiến thức.** Cấu hình.
- **Lỗi thường gặp.** Mặc định trỏ database phát triển.
- **Vị trí.** [sourceCode/BE/tests/conftest.py:46](../../../sourceCode/BE/tests/conftest.py#L46)

<a id="sourcecode-be-tests-conftest-py-mysql_engine"></a>
<!-- def: sourceCode/BE/tests/conftest.py::mysql_engine -->
#### `mysql_engine`

- **Mục đích.** Engine phiên test.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `Generator[Engine, None, None]`.
- **Luồng.** `SELECT 1`, `create_all`, compatibility; lỗi thì fallback hoặc fail.
- **Lời gọi theo thứ tự (tự động dò).** `fixture`, `resolve_test_database_url`, `create_engine`, `connect`, `execute`, `text`, `create_all`, `ensure_schema_compatibility`, `dispose`, `getenv` …
- **Kiến thức.** Session scope.
- **Lỗi thường gặp.** Chỉ bắt `OperationalError`.
- **Vị trí.** [sourceCode/BE/tests/conftest.py:60](../../../sourceCode/BE/tests/conftest.py#L60)

<a id="sourcecode-be-tests-conftest-py-db_session"></a>
<!-- def: sourceCode/BE/tests/conftest.py::db_session -->
#### `db_session`

- **Mục đích.** Session cô lập mỗi test.
- **Input/Output (tự động dò).** Vào: `mysql_engine` (`Engine`). Ra: `Generator[Session, None, None]`.
- **Luồng.** Outer transaction rồi rollback.
- **Lời gọi theo thứ tự (tự động dò).** `fixture`, `drop_all`, `create_all`, `Session`, `close`, `getenv`, `strip`, `connect`, `begin`, `rollback`
- **Kiến thức.** Savepoint.
- **Lỗi thường gặp.** DDL trong MySQL tự commit, không rollback được.
- **Vị trí.** [sourceCode/BE/tests/conftest.py:90](../../../sourceCode/BE/tests/conftest.py#L90)

<a id="sourcecode-be-tests-conftest-py-client"></a>
<!-- def: sourceCode/BE/tests/conftest.py::client -->
#### `client`

- **Mục đích.** TestClient trên session cô lập.
- **Input/Output (tự động dò).** Vào: `db_session` (`Session`). Ra: `Generator[TestClient, None, None]`.
- **Luồng.** Override `get_db`.
- **Lời gọi theo thứ tự (tự động dò).** `fixture`, `TestClient`, `clear`
- **Kiến thức.** Dependency override.
- **Lỗi thường gặp.** Không đáng kể.
- **Vị trí.** [sourceCode/BE/tests/conftest.py:133](../../../sourceCode/BE/tests/conftest.py#L133)

<a id="sourcecode-be-tests-conftest-py-client-_override_get_db"></a>
<!-- def: sourceCode/BE/tests/conftest.py::client._override_get_db -->
#### `client._override_get_db`

- **Mục đích.** Trả session test.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `Generator[Session, None, None]`.
- **Luồng.** yield.
- **Kiến thức.** Không đáng kể.
- **Lỗi thường gặp.** Không đáng kể.
- **Vị trí.** [sourceCode/BE/tests/conftest.py:140](../../../sourceCode/BE/tests/conftest.py#L140)

<a id="sourcecode-be-tests-ingestion_test-py"></a>
<!-- file: sourceCode/BE/tests/ingestion_test.py -->
## `sourceCode/BE/tests/ingestion_test.py`

Script kiểm tra độc lập cho `routers/ingestion.py` (chạy cấp module, không định nghĩa hàm test). **Chạy:** trong `sourceCode/BE`: `python tests/ingestion_test.py`.

- **File:** [sourceCode/BE/tests/ingestion_test.py](../../../sourceCode/BE/tests/ingestion_test.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/models.py`, `sourceCode/BE/routers/ingestion.py`, `sourceCode/BE/services/parser.py`

<a id="sourcecode-be-tests-parser_test-py"></a>
<!-- file: sourceCode/BE/tests/parser_test.py -->
## `sourceCode/BE/tests/parser_test.py`

Kiểm parser của Lâm; chạy bằng `python -m pytest tests/parser_test.py` (tên không theo mẫu `test_*.py` nên `pytest tests/` mặc định không tự thu thập).

- **File:** [sourceCode/BE/tests/parser_test.py](../../../sourceCode/BE/tests/parser_test.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/services/parser.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="sourcecode-be-tests-parser_test-py-check"></a>
<!-- def: sourceCode/BE/tests/parser_test.py::check -->
#### `check`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: check.
- **Input/Output (tự động dò).** Vào: `label` (`str`), `condition` (`bool`). Ra: `None`.
- **Lời gọi theo thứ tự (tự động dò).** `print`
- **Vị trí.** [sourceCode/BE/tests/parser_test.py:19](../../../sourceCode/BE/tests/parser_test.py#L19)

<a id="sourcecode-be-tests-parser_test-py-counted_table_reader"></a>
<!-- def: sourceCode/BE/tests/parser_test.py::counted_table_reader -->
#### `counted_table_reader`

- **Mục đích.** (docstring) Count calls to the parser's CSV table reader during one file upload. Input: one decoded source string. Output: parsed rows from the original CSV reader. Edge Cases Handled: The original reader is restored in the surrounding finally block.
- **Input/Output (tự động dò).** Vào: `raw_content` (`str`). Ra: `list[list[str]]`.
- **Lời gọi theo thứ tự (tự động dò).** `original_table_reader`
- **Vị trí.** [sourceCode/BE/tests/parser_test.py:45](../../../sourceCode/BE/tests/parser_test.py#L45)

<a id="sourcecode-be-tests-test_academic_profile-py"></a>
<!-- file: sourceCode/BE/tests/test_academic_profile.py -->
## `sourceCode/BE/tests/test_academic_profile.py`

Lịch học vụ, mã học kỳ, kỳ nghỉ, tiết -> giờ.

- **File:** [sourceCode/BE/tests/test_academic_profile.py](../../../sourceCode/BE/tests/test_academic_profile.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/models.py`, `sourceCode/BE/services/academic_profile.py`, `sourceCode/BE/services/parser.py`, `sourceCode/BE/services/validator.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="sourcecode-be-tests-test_academic_profile-py-test_resolve_semester_dates_exact_and_unlisted"></a>
<!-- def: sourceCode/BE/tests/test_academic_profile.py::test_resolve_semester_dates_exact_and_unlisted -->
#### `test_resolve_semester_dates_exact_and_unlisted`

- **Mục đích.** (suy từ tên) Kiểm chứng: resolve semester dates exact and unlisted.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `resolve_semester_dates`
- **Khẳng định (tự động dò, 7).** `resolve_semester_dates('1/26-27') == ('2026-09-28', '2026-12-12')`; `resolve_semester_dates(' 1 / 26-27 ') == ('2026-09-28', '2026-12-12')`; `resolve_semester_dates('2/26-27') == ('2027-01-04', '2027-04-10')`
- **Vị trí.** [sourceCode/BE/tests/test_academic_profile.py:24](../../../sourceCode/BE/tests/test_academic_profile.py#L24)

<a id="sourcecode-be-tests-test_academic_profile-py-test_fit_csv_semester_auto_fills_teaching_dates"></a>
<!-- def: sourceCode/BE/tests/test_academic_profile.py::test_fit_csv_semester_auto_fills_teaching_dates -->
#### `test_fit_csv_semester_auto_fills_teaching_dates`

- **Mục đích.** (suy từ tên) Kiểm chứng: fit csv semester auto fills teaching dates.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse_timetable_content`, `all`, `date`
- **Khẳng định (tự động dò, 5).** `len(result.valid_rows) == 2`; `all((row.first_date == date(2026, 9, 28) for row in result.valid_rows))`; `all((row.last_date == date(2026, 12, 12) for row in result.valid_rows))`
- **Vị trí.** [sourceCode/BE/tests/test_academic_profile.py:35](../../../sourceCode/BE/tests/test_academic_profile.py#L35)

<a id="sourcecode-be-tests-test_academic_profile-py-test_validator_skips_tet_and_thpt_break_weeks_for_semester_windows"></a>
<!-- def: sourceCode/BE/tests/test_academic_profile.py::test_validator_skips_tet_and_thpt_break_weeks_for_semester_windows -->
#### `test_validator_skips_tet_and_thpt_break_weeks_for_semester_windows`

- **Mục đích.** (suy từ tên) Kiểm chứng: validator skips tet and thpt break weeks for semester windows.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ParsedCsvRow`, `time`, `date`, `_iter_row_dates`, `all`
- **Khẳng định (tự động dò, 4).** `len(hk2_dates) == 11`; `all((not date(2027, 1, 25) <= d <= date(2027, 2, 13) for d in hk2_dates))`; `len(hk3_dates) == 11`
- **Vị trí.** [sourceCode/BE/tests/test_academic_profile.py:50](../../../sourceCode/BE/tests/test_academic_profile.py#L50)

<a id="sourcecode-be-tests-test_academic_profile-py-test_custom_short_class_range_does_not_hit_semester_exclusions"></a>
<!-- def: sourceCode/BE/tests/test_academic_profile.py::test_custom_short_class_range_does_not_hit_semester_exclusions -->
#### `test_custom_short_class_range_does_not_hit_semester_exclusions`

- **Mục đích.** (suy từ tên) Kiểm chứng: custom short class range does not hit semester exclusions.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `get_excluded_ranges_for_dates`, `date`, `ParsedCsvRow`, `time`, `_iter_row_dates`
- **Khẳng định (tự động dò, 2).** `get_excluded_ranges_for_dates(date(2027, 2, 1), date(2027, 2, 14)) == []`; `_iter_row_dates(workshop_row) == [date(2027, 2, 1), date(2027, 2, 8)]`
- **Vị trí.** [sourceCode/BE/tests/test_academic_profile.py:86](../../../sourceCode/BE/tests/test_academic_profile.py#L86)

<a id="sourcecode-be-tests-test_academic_profile-py-test_resolve_period_to_clock_supports_integer_and_half_periods"></a>
<!-- def: sourceCode/BE/tests/test_academic_profile.py::test_resolve_period_to_clock_supports_integer_and_half_periods -->
#### `test_resolve_period_to_clock_supports_integer_and_half_periods`

- **Mục đích.** (suy từ tên) Kiểm chứng: resolve period to clock supports integer and half periods.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `load_profile`, `resolve_period_to_clock`
- **Khẳng định (tự động dò, 4).** `profile is not None`; `resolve_period_to_clock(1, 4, ts) == ('07:30', '11:00')`; `resolve_period_to_clock(6, 7.5, ts) == ('12:30', '14:45')`
- **Vị trí.** [sourceCode/BE/tests/test_academic_profile.py:103](../../../sourceCode/BE/tests/test_academic_profile.py#L103)

<a id="sourcecode-be-tests-test_academic_profile-py-test_extract_semesters_from_calendar_rows_matches_2026_2027_json"></a>
<!-- def: sourceCode/BE/tests/test_academic_profile.py::test_extract_semesters_from_calendar_rows_matches_2026_2027_json -->
#### `test_extract_semesters_from_calendar_rows_matches_2026_2027_json`

- **Mục đích.** (suy từ tên) Kiểm chứng: extract semesters from calendar rows matches 2026 2027 json.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `extract_semesters_from_calendar_rows`, `loads`, `read_text`
- **Khẳng định (tự động dò, 1).** `extracted == calendar_json['semesters']`
- **Vị trí.** [sourceCode/BE/tests/test_academic_profile.py:112](../../../sourceCode/BE/tests/test_academic_profile.py#L112)

<a id="sourcecode-be-tests-test_ai_endpoints_audit-py"></a>
<!-- file: sourceCode/BE/tests/test_ai_endpoints_audit.py -->
## `sourceCode/BE/tests/test_ai_endpoints_audit.py`

Kiểm endpoint AI và dữ liệu KB, log lời gọi AI.

- **File:** [sourceCode/BE/tests/test_ai_endpoints_audit.py](../../../sourceCode/BE/tests/test_ai_endpoints_audit.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/services/ai_logging.py`, `sourceCode/BE/services/llm_config.py`, `sourceCode/BE/services/nlu.py`, `sourceCode/BE/services/rag.py`, `sourceCode/BE/services/search_engine.py`, `sourceCode/BE/services/kb_models.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="sourcecode-be-tests-test_ai_endpoints_audit-py-_register_user"></a>
<!-- def: sourceCode/BE/tests/test_ai_endpoints_audit.py::_register_user -->
#### `_register_user`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: register user.
- **Input/Output (tự động dò).** Vào: `client`, `prefix` (`str`). Ra: `dict`.
- **Lời gọi theo thứ tự (tự động dò).** `uuid4`, `post`, `json`
- **Khẳng định (tự động dò, 1).** `res.status_code == 201`
- **Vị trí.** [sourceCode/BE/tests/test_ai_endpoints_audit.py:29](../../../sourceCode/BE/tests/test_ai_endpoints_audit.py#L29)

<a id="sourcecode-be-tests-test_ai_endpoints_audit-py-_mock_llm_transport"></a>
<!-- def: sourceCode/BE/tests/test_ai_endpoints_audit.py::_mock_llm_transport -->
#### `_mock_llm_transport`

- **Mục đích.** (docstring) route outbound httpx calls in both nlu and search_engine to an in-memory mock transport.
- **Input/Output (tự động dò).** Vào: `monkeypatch`, `handler`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `append`, `loads`, `handler`, `REAL_HTTPX_CLIENT`, `MockTransport`, `setattr`
- **Vị trí.** [sourceCode/BE/tests/test_ai_endpoints_audit.py:40](../../../sourceCode/BE/tests/test_ai_endpoints_audit.py#L40)

<a id="sourcecode-be-tests-test_ai_endpoints_audit-py-_mock_llm_transport-dispatch"></a>
<!-- def: sourceCode/BE/tests/test_ai_endpoints_audit.py::_mock_llm_transport.dispatch -->
#### `_mock_llm_transport.dispatch`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: dispatch.
- **Input/Output (tự động dò).** Vào: `request` (`httpx.Request`). Ra: `httpx.Response`.
- **Lời gọi theo thứ tự (tự động dò).** `append`, `loads`, `handler`
- **Vị trí.** [sourceCode/BE/tests/test_ai_endpoints_audit.py:44](../../../sourceCode/BE/tests/test_ai_endpoints_audit.py#L44)

<a id="sourcecode-be-tests-test_ai_endpoints_audit-py-_openai_reply"></a>
<!-- def: sourceCode/BE/tests/test_ai_endpoints_audit.py::_openai_reply -->
#### `_openai_reply`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: openai reply.
- **Input/Output (tự động dò).** Vào: `content` (`object`), `prompt_tokens` (`int`), `completion_tokens` (`int`). Ra: `httpx.Response`.
- **Lời gọi theo thứ tự (tự động dò).** `dumps`, `Response`
- **Vị trí.** [sourceCode/BE/tests/test_ai_endpoints_audit.py:54](../../../sourceCode/BE/tests/test_ai_endpoints_audit.py#L54)

<a id="sourcecode-be-tests-test_ai_endpoints_audit-py-_read_jsonl"></a>
<!-- def: sourceCode/BE/tests/test_ai_endpoints_audit.py::_read_jsonl -->
#### `_read_jsonl`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: read jsonl.
- **Input/Output (tự động dò).** Vào: `path`. Ra: `list[dict]`.
- **Lời gọi theo thứ tự (tự động dò).** `exists`, `loads`, `read_text`, `splitlines`, `strip`
- **Vị trí.** [sourceCode/BE/tests/test_ai_endpoints_audit.py:69](../../../sourceCode/BE/tests/test_ai_endpoints_audit.py#L69)

<a id="sourcecode-be-tests-test_ai_endpoints_audit-py-_isolated_rag_and_call_logs"></a>
<!-- def: sourceCode/BE/tests/test_ai_endpoints_audit.py::_isolated_rag_and_call_logs -->
#### `_isolated_rag_and_call_logs`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: isolated rag and call logs.
- **Input/Output (tự động dò).** Vào: `tmp_path`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `fixture`, `setattr`, `delenv`
- **Vị trí.** [sourceCode/BE/tests/test_ai_endpoints_audit.py:76](../../../sourceCode/BE/tests/test_ai_endpoints_audit.py#L76)

<a id="sourcecode-be-tests-test_ai_endpoints_audit-py-test_llm_config_dotenv_precedence_normalization_and_timeouts"></a>
<!-- def: sourceCode/BE/tests/test_ai_endpoints_audit.py::test_llm_config_dotenv_precedence_normalization_and_timeouts -->
#### `test_llm_config_dotenv_precedence_normalization_and_timeouts`

- **Mục đích.** (suy từ tên) Kiểm chứng: llm config dotenv precedence normalization and timeouts.
- **Input/Output (tự động dò).** Vào: `tmp_path`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `write_text`, `get`, `setattr`, `pop`, `load_be_dotenv`, `resolve_vllm_endpoint`, `resolve_llm_model`, `resolve_llm_timeout`, `items`
- **Khẳng định (tự động dò, 9).** `llm_config.resolve_vllm_endpoint() == 'http://<IP>:8000/v1/chat/completions'`; `llm_config.resolve_llm_model() == 'deploy-model'`; `llm_config.resolve_vllm_endpoint() == 'http://127.0.0.1:8000/v1/chat/completions'`
- **Vị trí.** [sourceCode/BE/tests/test_ai_endpoints_audit.py:86](../../../sourceCode/BE/tests/test_ai_endpoints_audit.py#L86)

<a id="sourcecode-be-tests-test_ai_endpoints_audit-py-test_feature2_tc01_to_tc11_and_edge_cases_invoke_llm_and_write_audit_log"></a>
<!-- def: sourceCode/BE/tests/test_ai_endpoints_audit.py::test_feature2_tc01_to_tc11_and_edge_cases_invoke_llm_and_write_audit_log -->
#### `test_feature2_tc01_to_tc11_and_edge_cases_invoke_llm_and_write_audit_log`

- **Mục đích.** (suy từ tên) Kiểm chứng: feature2 tc01 to tc11 and edge cases invoke llm and write audit log.
- **Input/Output (tự động dò).** Vào: `client`, `db_session`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `loads`, `lower`, `_openai_reply`, `_mock_llm_transport`, `_register_user`, `json`, `post`, `fromisoformat`, `endswith`, `weekday` …
- **Khẳng định (tự động dò, 37).** `r1['nlu']['source'] == 'llm' and (not r1['nlu']['fallback_mode'])`; `r1['nlu']['duration_minutes'] == 120 and r1['nlu']['preferred_time_of_day'] == 'afternoon'`; `r1['proposal'] is not None`
- **Vị trí.** [sourceCode/BE/tests/test_ai_endpoints_audit.py:146](../../../sourceCode/BE/tests/test_ai_endpoints_audit.py#L146)

<a id="sourcecode-be-tests-test_ai_endpoints_audit-py-test_feature2_tc01_to_tc11_and_edge_cases_invoke_llm_and_write_audit_log-scripted_llm"></a>
<!-- def: sourceCode/BE/tests/test_ai_endpoints_audit.py::test_feature2_tc01_to_tc11_and_edge_cases_invoke_llm_and_write_audit_log.scripted_llm -->
#### `test_feature2_tc01_to_tc11_and_edge_cases_invoke_llm_and_write_audit_log.scripted_llm`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: scripted llm.
- **Input/Output (tự động dò).** Vào: `request` (`httpx.Request`). Ra: `httpx.Response`.
- **Lời gọi theo thứ tự (tự động dò).** `loads`, `lower`, `_openai_reply`
- **Vị trí.** [sourceCode/BE/tests/test_ai_endpoints_audit.py:147](../../../sourceCode/BE/tests/test_ai_endpoints_audit.py#L147)

<a id="sourcecode-be-tests-test_ai_endpoints_audit-py-test_feature2_tc12_llm_down_logs_fallback_and_returns_slots"></a>
<!-- def: sourceCode/BE/tests/test_ai_endpoints_audit.py::test_feature2_tc12_llm_down_logs_fallback_and_returns_slots -->
#### `test_feature2_tc12_llm_down_logs_fallback_and_returns_slots`

- **Mục đích.** (suy từ tên) Kiểm chứng: feature2 tc12 llm down logs fallback and returns slots.
- **Input/Output (tự động dò).** Vào: `client`, `db_session`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ConnectError`, `_mock_llm_transport`, `_register_user`, `post`, `json`, `count`, `filter_by`, `query`, `_read_jsonl`, `get_call_log_path` …
- **Khẳng định (tự động dò, 7).** `res.status_code == 200`; `body['nlu']['fallback_mode'] is True and body['nlu']['source'] == 'rules'`; `body['nlu']['duration_minutes'] == 120`
- **Vị trí.** [sourceCode/BE/tests/test_ai_endpoints_audit.py:308](../../../sourceCode/BE/tests/test_ai_endpoints_audit.py#L308)

<a id="sourcecode-be-tests-test_ai_endpoints_audit-py-test_feature2_tc12_llm_down_logs_fallback_and_returns_slots-down"></a>
<!-- def: sourceCode/BE/tests/test_ai_endpoints_audit.py::test_feature2_tc12_llm_down_logs_fallback_and_returns_slots.down -->
#### `test_feature2_tc12_llm_down_logs_fallback_and_returns_slots.down`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: down.
- **Input/Output (tự động dò).** Vào: `request` (`httpx.Request`). Ra: `httpx.Response`.
- **Lời gọi theo thứ tự (tự động dò).** `ConnectError`
- **Vị trí.** [sourceCode/BE/tests/test_ai_endpoints_audit.py:309](../../../sourceCode/BE/tests/test_ai_endpoints_audit.py#L309)

<a id="sourcecode-be-tests-test_ai_endpoints_audit-py-_seed_kb_tables"></a>
<!-- def: sourceCode/BE/tests/test_ai_endpoints_audit.py::_seed_kb_tables -->
#### `_seed_kb_tables`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: seed kb tables.
- **Input/Output (tự động dò).** Vào: `db` (`Session`). Ra: `None`.
- **Lời gọi theo thứ tự (tự động dò).** `create_all`, `get_bind`, `execute`, `delete`, `flush`, `KbSource`, `now`, `replace`, `add`, `KbFaculty` …
- **Vị trí.** [sourceCode/BE/tests/test_ai_endpoints_audit.py:333](../../../sourceCode/BE/tests/test_ai_endpoints_audit.py#L333)

<a id="sourcecode-be-tests-test_ai_endpoints_audit-py-test_feature1_academic_rag_structured_vector_redirect_empty_and_fallback"></a>
<!-- def: sourceCode/BE/tests/test_ai_endpoints_audit.py::test_feature1_academic_rag_structured_vector_redirect_empty_and_fallback -->
#### `test_feature1_academic_rag_structured_vector_redirect_empty_and_fallback`

- **Mục đích.** (suy từ tên) Kiểm chứng: feature1 academic rag structured vector redirect empty and fallback.
- **Input/Output (tự động dò).** Vào: `client`, `db_session`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_seed_kb_tables`, `_mock_llm_transport`, `_openai_reply`, `_register_user`, `setenv`, `encode`, `post`, `json`, `any`, `join` …
- **Khẳng định (tự động dò, 17).** `up.status_code == 200 and up.json()['chunks_indexed'] >= 1`; `res_prog.status_code == 200`; `b_prog['fallback_mode'] is False and len(b_prog['citations']) >= 2`
- **Vị trí.** [sourceCode/BE/tests/test_ai_endpoints_audit.py:376](../../../sourceCode/BE/tests/test_ai_endpoints_audit.py#L376)

<a id="sourcecode-be-tests-test_assistant_reminders_api-py"></a>
<!-- file: sourceCode/BE/tests/test_assistant_reminders_api.py -->
## `sourceCode/BE/tests/test_assistant_reminders_api.py`

API assistant và reminders, gồm hội thoại làm rõ và fallback.

- **File:** [sourceCode/BE/tests/test_assistant_reminders_api.py](../../../sourceCode/BE/tests/test_assistant_reminders_api.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/routers/reminders.py`, `sourceCode/BE/services/ai_logging.py`, `sourceCode/BE/services/nlu.py`, `sourceCode/BE/services/proposals.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="sourcecode-be-tests-test_assistant_reminders_api-py-_no_llm_and_isolated_logs"></a>
<!-- def: sourceCode/BE/tests/test_assistant_reminders_api.py::_no_llm_and_isolated_logs -->
#### `_no_llm_and_isolated_logs`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: no llm and isolated logs.
- **Input/Output (tự động dò).** Vào: `tmp_path`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `fixture`, `setattr`
- **Vị trí.** [sourceCode/BE/tests/test_assistant_reminders_api.py:14](../../../sourceCode/BE/tests/test_assistant_reminders_api.py#L14)

<a id="sourcecode-be-tests-test_assistant_reminders_api-py-_register"></a>
<!-- def: sourceCode/BE/tests/test_assistant_reminders_api.py::_register -->
#### `_register`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: register.
- **Input/Output (tự động dò).** Vào: `client`, `name` (`str`). Ra: `dict`.
- **Lời gọi theo thứ tự (tự động dò).** `post`, `json`
- **Khẳng định (tự động dò, 1).** `res.status_code in (200, 201)`
- **Vị trí.** [sourceCode/BE/tests/test_assistant_reminders_api.py:20](../../../sourceCode/BE/tests/test_assistant_reminders_api.py#L20)

<a id="sourcecode-be-tests-test_assistant_reminders_api-py-_event"></a>
<!-- def: sourceCode/BE/tests/test_assistant_reminders_api.py::_event -->
#### `_event`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: event.
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `owner_id` (`int`), `hours_ahead` (`int`). Ra: `Event`.
- **Lời gọi theo thứ tự (tự động dò).** `now`, `timedelta`, `Event`, `to_db_utc`, `add`, `commit`
- **Vị trí.** [sourceCode/BE/tests/test_assistant_reminders_api.py:27](../../../sourceCode/BE/tests/test_assistant_reminders_api.py#L27)

<a id="sourcecode-be-tests-test_assistant_reminders_api-py-test_understand_requires_auth"></a>
<!-- def: sourceCode/BE/tests/test_assistant_reminders_api.py::test_understand_requires_auth -->
#### `test_understand_requires_auth`

- **Mục đích.** (suy từ tên) Kiểm chứng: understand requires auth.
- **Input/Output (tự động dò).** Vào: `client`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `post`
- **Khẳng định (tự động dò, 1).** `client.post('/api/v1/assistant/understand', json={'prompt': 'xếp 2 tiếng'}).status_code == 401`
- **Vị trí.** [sourceCode/BE/tests/test_assistant_reminders_api.py:36](../../../sourceCode/BE/tests/test_assistant_reminders_api.py#L36)

<a id="sourcecode-be-tests-test_assistant_reminders_api-py-test_understand_falls_back_logs_and_abandons"></a>
<!-- def: sourceCode/BE/tests/test_assistant_reminders_api.py::test_understand_falls_back_logs_and_abandons -->
#### `test_understand_falls_back_logs_and_abandons`

- **Mục đích.** (suy từ tên) Kiểm chứng: understand falls back logs and abandons.
- **Input/Output (tự động dò).** Vào: `client`, `db_session`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_register`, `Task`, `add`, `flush`, `to_db_utc`, `now`, `Proposal`, `commit`, `post`, `json` …
- **Khẳng định (tự động dò, 5).** `res.status_code == 200`; `body['nlu']['fallback_mode'] is True and body['nlu']['duration_minutes'] == 180`; `body['abandoned_proposals'] == 1 and body['message']`
- **Vị trí.** [sourceCode/BE/tests/test_assistant_reminders_api.py:40](../../../sourceCode/BE/tests/test_assistant_reminders_api.py#L40)

<a id="sourcecode-be-tests-test_assistant_reminders_api-py-test_reschedule_prompt_does_not_abandon"></a>
<!-- def: sourceCode/BE/tests/test_assistant_reminders_api.py::test_reschedule_prompt_does_not_abandon -->
#### `test_reschedule_prompt_does_not_abandon`

- **Mục đích.** (suy từ tên) Kiểm chứng: reschedule prompt does not abandon.
- **Input/Output (tự động dò).** Vào: `client`, `db_session`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_register`, `Task`, `add`, `flush`, `to_db_utc`, `now`, `timedelta`, `Proposal`, `commit`, `post` …
- **Khẳng định (tự động dò, 1).** `res.status_code == 200 and res.json()['abandoned_proposals'] == 0`
- **Vị trí.** [sourceCode/BE/tests/test_assistant_reminders_api.py:60](../../../sourceCode/BE/tests/test_assistant_reminders_api.py#L60)

<a id="sourcecode-be-tests-test_assistant_reminders_api-py-test_reschedule_of_an_unknown_or_foreign_proposal_is_404"></a>
<!-- def: sourceCode/BE/tests/test_assistant_reminders_api.py::test_reschedule_of_an_unknown_or_foreign_proposal_is_404 -->
#### `test_reschedule_of_an_unknown_or_foreign_proposal_is_404`

- **Mục đích.** (suy từ tên) Kiểm chứng: reschedule of an unknown or foreign proposal is 404.
- **Input/Output (tự động dò).** Vào: `client`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_register`, `post`
- **Khẳng định (tự động dò, 1).** `res.status_code == 404`
- **Vị trí.** [sourceCode/BE/tests/test_assistant_reminders_api.py:80](../../../sourceCode/BE/tests/test_assistant_reminders_api.py#L80)

<a id="sourcecode-be-tests-test_assistant_reminders_api-py-test_reminder_lifecycle_and_audit"></a>
<!-- def: sourceCode/BE/tests/test_assistant_reminders_api.py::test_reminder_lifecycle_and_audit -->
#### `test_reminder_lifecycle_and_audit`

- **Mục đích.** (suy từ tên) Kiểm chứng: reminder lifecycle and audit.
- **Input/Output (tự động dò).** Vào: `client`, `db_session`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_register`, `_event`, `put`, `endswith`, `json`, `post`, `get`, `read_text`, `splitlines`
- **Khẳng định (tự động dò, 6).** `put.status_code == 200 and put.json()['fire_at'].endswith('+07:00')`; `client.put(f'/api/v1/reminders/{ev.id}', headers=u['h'], json={'offset_minutes': 15}).json()['offse…`; `client.post(f'/api/v1/reminders/{ev.id}/scheduled', headers=u['h'], json={}).json()['scheduled_on_d…`
- **Vị trí.** [sourceCode/BE/tests/test_assistant_reminders_api.py:87](../../../sourceCode/BE/tests/test_assistant_reminders_api.py#L87)

<a id="sourcecode-be-tests-test_assistant_reminders_api-py-test_reminder_idor_blocked"></a>
<!-- def: sourceCode/BE/tests/test_assistant_reminders_api.py::test_reminder_idor_blocked -->
#### `test_reminder_idor_blocked`

- **Mục đích.** (suy từ tên) Kiểm chứng: reminder idor blocked.
- **Input/Output (tự động dò).** Vào: `client`, `db_session`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_register`, `_event`, `put`, `post`, `get`, `json`
- **Khẳng định (tự động dò, 3).** `client.put(f'/api/v1/reminders/{ev.id}', headers=b['h'], json={'offset_minutes': 5}).status_code ==…`; `client.post(f'/api/v1/reminders/{ev.id}/delivered', headers=b['h'], json={}).status_code == 404`; `client.get('/api/v1/reminders/audit', headers=b['h']).json() == []`
- **Vị trí.** [sourceCode/BE/tests/test_assistant_reminders_api.py:101](../../../sourceCode/BE/tests/test_assistant_reminders_api.py#L101)

<a id="sourcecode-be-tests-test_assistant_reminders_api-py-test_events_create_patch_delete_and_audit"></a>
<!-- def: sourceCode/BE/tests/test_assistant_reminders_api.py::test_events_create_patch_delete_and_audit -->
#### `test_events_create_patch_delete_and_audit`

- **Mục đích.** (suy từ tên) Kiểm chứng: events create patch delete and audit.
- **Input/Output (tự động dò).** Vào: `client`, `db_session`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_register`, `post`, `json`, `count`, `filter_by`, `query`, `patch`, `exists`, `any`, `read_text` …
- **Khẳng định (tự động dò, 27).** `unauth.status_code == 401`; `res_task.status_code == 201`; `task_body['title'] == 'Ôn tập CTDL'`
- **Vị trí.** [sourceCode/BE/tests/test_assistant_reminders_api.py:109](../../../sourceCode/BE/tests/test_assistant_reminders_api.py#L109)

<a id="sourcecode-be-tests-test_assistant_reminders_api-py-test_user_preferences_get_and_post"></a>
<!-- def: sourceCode/BE/tests/test_assistant_reminders_api.py::test_user_preferences_get_and_post -->
#### `test_user_preferences_get_and_post`

- **Mục đích.** (suy từ tên) Kiểm chứng: user preferences get and post.
- **Input/Output (tự động dò).** Vào: `client`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_register`, `get`, `json`, `post`
- **Khẳng định (tự động dò, 10).** `res_get.status_code == 200`; `defaults['sleep_start'] == '23:30' and defaults['sleep_end'] == '06:30'`; `res_post.status_code == 200`
- **Vị trí.** [sourceCode/BE/tests/test_assistant_reminders_api.py:244](../../../sourceCode/BE/tests/test_assistant_reminders_api.py#L244)

<a id="sourcecode-be-tests-test_assistant_reminders_api-py-test_x_process_time_ms_header"></a>
<!-- def: sourceCode/BE/tests/test_assistant_reminders_api.py::test_x_process_time_ms_header -->
#### `test_x_process_time_ms_header`

- **Mục đích.** (suy từ tên) Kiểm chứng: x process time ms header.
- **Input/Output (tự động dò).** Vào: `client`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `get`, `float`, `post`
- **Khẳng định (tự động dò, 6).** `ok_res.status_code == 200`; `float(ok_res.headers['X-Process-Time-Ms']) >= 0.0`; `not_found.status_code == 404`
- **Vị trí.** [sourceCode/BE/tests/test_assistant_reminders_api.py:273](../../../sourceCode/BE/tests/test_assistant_reminders_api.py#L273)

<a id="sourcecode-be-tests-test_assistant_reminders_api-py-_fake_model"></a>
<!-- def: sourceCode/BE/tests/test_assistant_reminders_api.py::_fake_model -->
#### `_fake_model`

- **Mục đích.** (docstring) answer only the model call; the test client is an httpx.Client too and must keep working.
- **Input/Output (tự động dò).** Vào: `monkeypatch`, `answer`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `answer`, `real_post`, `setattr`
- **Vị trí.** [sourceCode/BE/tests/test_assistant_reminders_api.py:287](../../../sourceCode/BE/tests/test_assistant_reminders_api.py#L287)

<a id="sourcecode-be-tests-test_assistant_reminders_api-py-_fake_model-post"></a>
<!-- def: sourceCode/BE/tests/test_assistant_reminders_api.py::_fake_model.post -->
#### `_fake_model.post`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: post.
- **Input/Output (tự động dò).** Vào: `url`, `args`, `kwargs`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `answer`, `real_post`
- **Vị trí.** [sourceCode/BE/tests/test_assistant_reminders_api.py:291](../../../sourceCode/BE/tests/test_assistant_reminders_api.py#L291)

<a id="sourcecode-be-tests-test_assistant_reminders_api-py-test_reschedule_inherits_parent_duration_without_clarification"></a>
<!-- def: sourceCode/BE/tests/test_assistant_reminders_api.py::test_reschedule_inherits_parent_duration_without_clarification -->
#### `test_reschedule_inherits_parent_duration_without_clarification`

- **Mục đích.** (suy từ tên) Kiểm chứng: reschedule inherits parent duration without clarification.
- **Input/Output (tự động dò).** Vào: `client`, `db_session`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `dumps`, `_fake_model`, `_FakeResp`, `_register`, `Task`, `add`, `flush`, `to_db_utc`, `now`, `timedelta` …
- **Khẳng định (tự động dò, 6).** `res.status_code == 200`; `body['nlu']['needs_clarification'] is False`; `body['nlu']['duration_minutes'] == 60`
- **Vị trí.** [sourceCode/BE/tests/test_assistant_reminders_api.py:299](../../../sourceCode/BE/tests/test_assistant_reminders_api.py#L299)

<a id="sourcecode-be-tests-test_assistant_reminders_api-py-test_reschedule_inherits_parent_duration_without_clarification-_fakeresp"></a>
<!-- def: sourceCode/BE/tests/test_assistant_reminders_api.py::test_reschedule_inherits_parent_duration_without_clarification._FakeResp -->
#### `test_reschedule_inherits_parent_duration_without_clarification._FakeResp`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `_FakeResp`.
- **Input/Output (tự động dò).** Method: `__init__`, `raise_for_status`, `json`.
- **Vị trí.** [sourceCode/BE/tests/test_assistant_reminders_api.py:302](../../../sourceCode/BE/tests/test_assistant_reminders_api.py#L302)

<a id="sourcecode-be-tests-test_assistant_reminders_api-py-test_reschedule_inherits_parent_duration_without_clarification-_fakeresp-__init__"></a>
<!-- def: sourceCode/BE/tests/test_assistant_reminders_api.py::test_reschedule_inherits_parent_duration_without_clarification._FakeResp.__init__ -->
#### `test_reschedule_inherits_parent_duration_without_clarification._FakeResp.__init__`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: init.
- **Input/Output (tự động dò).** Vào: `payload` (`dict`). Ra: không trả giá trị (tác dụng phụ).
- **Vị trí.** [sourceCode/BE/tests/test_assistant_reminders_api.py:303](../../../sourceCode/BE/tests/test_assistant_reminders_api.py#L303)

<a id="sourcecode-be-tests-test_assistant_reminders_api-py-test_reschedule_inherits_parent_duration_without_clarification-_fakeresp-raise_for_status"></a>
<!-- def: sourceCode/BE/tests/test_assistant_reminders_api.py::test_reschedule_inherits_parent_duration_without_clarification._FakeResp.raise_for_status -->
#### `test_reschedule_inherits_parent_duration_without_clarification._FakeResp.raise_for_status`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: raise for status.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `None`.
- **Vị trí.** [sourceCode/BE/tests/test_assistant_reminders_api.py:306](../../../sourceCode/BE/tests/test_assistant_reminders_api.py#L306)

<a id="sourcecode-be-tests-test_assistant_reminders_api-py-test_reschedule_inherits_parent_duration_without_clarification-_fakeresp-json"></a>
<!-- def: sourceCode/BE/tests/test_assistant_reminders_api.py::test_reschedule_inherits_parent_duration_without_clarification._FakeResp.json -->
#### `test_reschedule_inherits_parent_duration_without_clarification._FakeResp.json`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: json.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `dict`.
- **Lời gọi theo thứ tự (tự động dò).** `dumps`
- **Vị trí.** [sourceCode/BE/tests/test_assistant_reminders_api.py:309](../../../sourceCode/BE/tests/test_assistant_reminders_api.py#L309)

<a id="sourcecode-be-tests-test_assistant_reminders_api-py-test_clarification_duration_reply_keeps_task_and_no_busy_fallback"></a>
<!-- def: sourceCode/BE/tests/test_assistant_reminders_api.py::test_clarification_duration_reply_keeps_task_and_no_busy_fallback -->
#### `test_clarification_duration_reply_keeps_task_and_no_busy_fallback`

- **Mục đích.** (suy từ tên) Kiểm chứng: clarification duration reply keeps task and no busy fallback.
- **Input/Output (tự động dò).** Vào: `client`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `dumps`, `get`, `_FakeResp`, `_fake_model`, `_register`, `post`, `json`
- **Khẳng định (tự động dò, 8).** `turn1.status_code == 200`; `b1['nlu']['needs_clarification'] is True and b1['nlu']['fallback_mode'] is False`; `turn2.status_code == 200`
- **Vị trí.** [sourceCode/BE/tests/test_assistant_reminders_api.py:346](../../../sourceCode/BE/tests/test_assistant_reminders_api.py#L346)

<a id="sourcecode-be-tests-test_assistant_reminders_api-py-test_clarification_duration_reply_keeps_task_and_no_busy_fallback-_fakeresp"></a>
<!-- def: sourceCode/BE/tests/test_assistant_reminders_api.py::test_clarification_duration_reply_keeps_task_and_no_busy_fallback._FakeResp -->
#### `test_clarification_duration_reply_keeps_task_and_no_busy_fallback._FakeResp`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `_FakeResp`.
- **Input/Output (tự động dò).** Trường: `status_code`. Method: `__init__`, `raise_for_status`, `json`.
- **Vị trí.** [sourceCode/BE/tests/test_assistant_reminders_api.py:349](../../../sourceCode/BE/tests/test_assistant_reminders_api.py#L349)

<a id="sourcecode-be-tests-test_assistant_reminders_api-py-test_clarification_duration_reply_keeps_task_and_no_busy_fallback-_fakeresp-__init__"></a>
<!-- def: sourceCode/BE/tests/test_assistant_reminders_api.py::test_clarification_duration_reply_keeps_task_and_no_busy_fallback._FakeResp.__init__ -->
#### `test_clarification_duration_reply_keeps_task_and_no_busy_fallback._FakeResp.__init__`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: init.
- **Input/Output (tự động dò).** Vào: `payload` (`dict`). Ra: không trả giá trị (tác dụng phụ).
- **Vị trí.** [sourceCode/BE/tests/test_assistant_reminders_api.py:351](../../../sourceCode/BE/tests/test_assistant_reminders_api.py#L351)

<a id="sourcecode-be-tests-test_assistant_reminders_api-py-test_clarification_duration_reply_keeps_task_and_no_busy_fallback-_fakeresp-raise_for_status"></a>
<!-- def: sourceCode/BE/tests/test_assistant_reminders_api.py::test_clarification_duration_reply_keeps_task_and_no_busy_fallback._FakeResp.raise_for_status -->
#### `test_clarification_duration_reply_keeps_task_and_no_busy_fallback._FakeResp.raise_for_status`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: raise for status.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `None`.
- **Vị trí.** [sourceCode/BE/tests/test_assistant_reminders_api.py:354](../../../sourceCode/BE/tests/test_assistant_reminders_api.py#L354)

<a id="sourcecode-be-tests-test_assistant_reminders_api-py-test_clarification_duration_reply_keeps_task_and_no_busy_fallback-_fakeresp-json"></a>
<!-- def: sourceCode/BE/tests/test_assistant_reminders_api.py::test_clarification_duration_reply_keeps_task_and_no_busy_fallback._FakeResp.json -->
#### `test_clarification_duration_reply_keeps_task_and_no_busy_fallback._FakeResp.json`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: json.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `dict`.
- **Lời gọi theo thứ tự (tự động dò).** `dumps`
- **Vị trí.** [sourceCode/BE/tests/test_assistant_reminders_api.py:357](../../../sourceCode/BE/tests/test_assistant_reminders_api.py#L357)

<a id="sourcecode-be-tests-test_assistant_reminders_api-py-test_clarification_duration_reply_keeps_task_and_no_busy_fallback-fake_post"></a>
<!-- def: sourceCode/BE/tests/test_assistant_reminders_api.py::test_clarification_duration_reply_keeps_task_and_no_busy_fallback.fake_post -->
#### `test_clarification_duration_reply_keeps_task_and_no_busy_fallback.fake_post`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: fake post.
- **Input/Output (tự động dò).** Vào: `args`, `kwargs`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `get`, `_FakeResp`
- **Vị trí.** [sourceCode/BE/tests/test_assistant_reminders_api.py:360](../../../sourceCode/BE/tests/test_assistant_reminders_api.py#L360)

<a id="sourcecode-be-tests-test_assistant_reminders_api-py-test_split_task_and_batch_respect_min_break_between_max_blocks"></a>
<!-- def: sourceCode/BE/tests/test_assistant_reminders_api.py::test_split_task_and_batch_respect_min_break_between_max_blocks -->
#### `test_split_task_and_batch_respect_min_break_between_max_blocks`

- **Mục đích.** (suy từ tên) Kiểm chứng: split task and batch respect min break between max blocks.
- **Input/Output (tự động dò).** Vào: `client`, `db_session`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `datetime`, `TimeSlot`, `timedelta`, `split_task`, `duration_minutes`, `_register`, `scalar`, `select`, `where`, `flush` …
- **Khẳng định (tự động dò, 8).** `split_task(exact_6h, 360, 180, min_break=30) is None`; `pieces is not None and len(pieces) == 2`; `pieces[0].duration_minutes() == 180 and pieces[1].duration_minutes() == 180`
- **Vị trí.** [sourceCode/BE/tests/test_assistant_reminders_api.py:393](../../../sourceCode/BE/tests/test_assistant_reminders_api.py#L393)

<a id="sourcecode-be-tests-test_assistant_reminders_api-py-test_fallback_available_slots_match_requested_duration"></a>
<!-- def: sourceCode/BE/tests/test_assistant_reminders_api.py::test_fallback_available_slots_match_requested_duration -->
#### `test_fallback_available_slots_match_requested_duration`

- **Mục đích.** (suy từ tên) Kiểm chứng: fallback available slots match requested duration.
- **Input/Output (tự động dò).** Vào: `client`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_register`, `post`, `json`, `fromisoformat`, `timedelta`
- **Khẳng định (tự động dò, 6).** `res.status_code == 200`; `body['nlu']['fallback_mode'] is True`; `body['nlu']['duration_minutes'] == 180`
- **Vị trí.** [sourceCode/BE/tests/test_assistant_reminders_api.py:440](../../../sourceCode/BE/tests/test_assistant_reminders_api.py#L440)

<a id="sourcecode-be-tests-test_assistant_reminders_api-py-test_fe_fallback_slot_slicing_and_clip_duration"></a>
<!-- def: sourceCode/BE/tests/test_assistant_reminders_api.py::test_fe_fallback_slot_slicing_and_clip_duration -->
#### `test_fe_fallback_slot_slicing_and_clip_duration`

- **Mục đích.** (suy từ tên) Kiểm chứng: fe fallback slot slicing and clip duration.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `Path`, `resolve`, `insert`, `slice_slots_to_duration`, `endswith`, `clip_slot_to_window`
- **Khẳng định (tự động dò, 4).** `len(sliced) == 2`; `sliced[0]['start_time'].endswith('06:30:00+07:00') and sliced[0]['end_time'].endswith('09:30:00+07:…`; `sliced[1]['start_time'].endswith('09:30:00+07:00') and sliced[1]['end_time'].endswith('12:30:00+07:…`
- **Vị trí.** [sourceCode/BE/tests/test_assistant_reminders_api.py:459](../../../sourceCode/BE/tests/test_assistant_reminders_api.py#L459)

<a id="sourcecode-be-tests-test_audit_fixes-py"></a>
<!-- file: sourceCode/BE/tests/test_audit_fixes.py -->
## `sourceCode/BE/tests/test_audit_fixes.py`

Hồi quy các lỗi từ đợt audit.

- **File:** [sourceCode/BE/tests/test_audit_fixes.py](../../../sourceCode/BE/tests/test_audit_fixes.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/routers/auth.py`, `sourceCode/BE/routers/reminders.py`, `sourceCode/BE/services/ai_logging.py`, `sourceCode/BE/services/nlu.py`, `sourceCode/BE/services/parser.py`, `sourceCode/BE/services/proposals.py`, `sourceCode/BE/services/rag.py`, `sourceCode/BE/services/search_engine.py`, `sourceCode/BE/services/normalizer.py`, `sourceCode/BE/services/security.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="sourcecode-be-tests-test_audit_fixes-py-ctx"></a>
<!-- def: sourceCode/BE/tests/test_audit_fixes.py::ctx -->
#### `ctx`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: ctx.
- **Input/Output (tự động dò).** Vào: `monkeypatch`, `tmp_path`. Ra: generator.
- **Lời gọi theo thứ tự (tự động dò).** `fixture`, `create_engine`, `create_all`, `sessionmaker`, `TestingSessionLocal`, `close`, `reset_login_rate_limiter`, `clear_revoked_tokens`, `setattr`, `clear` …
- **Vị trí.** [sourceCode/BE/tests/test_audit_fixes.py:32](../../../sourceCode/BE/tests/test_audit_fixes.py#L32)

<a id="sourcecode-be-tests-test_audit_fixes-py-ctx-override_get_db"></a>
<!-- def: sourceCode/BE/tests/test_audit_fixes.py::ctx.override_get_db -->
#### `ctx.override_get_db`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: override get db.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: generator.
- **Lời gọi theo thứ tự (tự động dò).** `TestingSessionLocal`, `close`
- **Vị trí.** [sourceCode/BE/tests/test_audit_fixes.py:41](../../../sourceCode/BE/tests/test_audit_fixes.py#L41)

<a id="sourcecode-be-tests-test_audit_fixes-py-_register"></a>
<!-- def: sourceCode/BE/tests/test_audit_fixes.py::_register -->
#### `_register`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: register.
- **Input/Output (tự động dò).** Vào: `client` (`TestClient`), `username` (`str`). Ra: `dict`.
- **Lời gọi theo thứ tự (tự động dò).** `post`, `json`
- **Khẳng định (tự động dò, 1).** `res.status_code == 201`
- **Vị trí.** [sourceCode/BE/tests/test_audit_fixes.py:70](../../../sourceCode/BE/tests/test_audit_fixes.py#L70)

<a id="sourcecode-be-tests-test_audit_fixes-py-test_a1_a2_debug_endpoint_gated_and_500_sanitized"></a>
<!-- def: sourceCode/BE/tests/test_audit_fixes.py::test_a1_a2_debug_endpoint_gated_and_500_sanitized -->
#### `test_a1_a2_debug_endpoint_gated_and_500_sanitized`

- **Mục đích.** (suy từ tên) Kiểm chứng: a1 a2 debug endpoint gated and 500 sanitized.
- **Input/Output (tự động dò).** Vào: `ctx`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `delenv`, `get`, `setenv`, `log_ai_failure`, `log_ai_call`, `json`, `RuntimeError`, `setattr`, `_boom`, `_register`
- **Khẳng định (tự động dò, 14).** `client.get('/api/v1/debug/logs').status_code == 404`; `client.get('/api/v1/debug/logs').status_code == 403`; `client.get('/api/v1/debug/logs', headers={'X-Debug-Key': 'wrong'}).status_code == 403`
- **Vị trí.** [sourceCode/BE/tests/test_audit_fixes.py:80](../../../sourceCode/BE/tests/test_audit_fixes.py#L80)

<a id="sourcecode-be-tests-test_audit_fixes-py-test_a1_a2_debug_endpoint_gated_and_500_sanitized-_boom"></a>
<!-- def: sourceCode/BE/tests/test_audit_fixes.py::test_a1_a2_debug_endpoint_gated_and_500_sanitized._boom -->
#### `test_a1_a2_debug_endpoint_gated_and_500_sanitized._boom`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: boom.
- **Input/Output (tự động dò).** Vào: `_args`, `_kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `RuntimeError`
- **Vị trí.** [sourceCode/BE/tests/test_audit_fixes.py:106](../../../sourceCode/BE/tests/test_audit_fixes.py#L106)

<a id="sourcecode-be-tests-test_audit_fixes-py-test_a4_a5_ingestion_auth_limits_and_magic_bytes"></a>
<!-- def: sourceCode/BE/tests/test_audit_fixes.py::test_a4_a5_ingestion_auth_limits_and_magic_bytes -->
#### `test_a4_a5_ingestion_auth_limits_and_magic_bytes`

- **Mục đích.** (suy từ tên) Kiểm chứng: a4 a5 ingestion auth limits and magic bytes.
- **Input/Output (tự động dò).** Vào: `ctx`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_register`, `post`, `json`, `lower`, `object`, `setattr`, `_FakePdf`, `raises`, `_parse_pdf_timetable`
- **Khẳng định (tự động dò, 7).** `client.post('/api/v1/ingestion/parse-preview', data={'raw_content': 'abc'}).status_code == 401`; `client.post('/api/v1/ingestion/resolve-preview', json={'import_batch_id': 'b1', 'valid_rows': [], '…`; `spoof_pdf.status_code == 415`
- **Vị trí.** [sourceCode/BE/tests/test_audit_fixes.py:122](../../../sourceCode/BE/tests/test_audit_fixes.py#L122)

<a id="sourcecode-be-tests-test_audit_fixes-py-test_a4_a5_ingestion_auth_limits_and_magic_bytes-_fakepdf"></a>
<!-- def: sourceCode/BE/tests/test_audit_fixes.py::test_a4_a5_ingestion_auth_limits_and_magic_bytes._FakePdf -->
#### `test_a4_a5_ingestion_auth_limits_and_magic_bytes._FakePdf`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `_FakePdf`.
- **Input/Output (tự động dò).** Trường: `pages`. Method: `__enter__`, `__exit__`.
- **Vị trí.** [sourceCode/BE/tests/test_audit_fixes.py:154](../../../sourceCode/BE/tests/test_audit_fixes.py#L154)

<a id="sourcecode-be-tests-test_audit_fixes-py-test_a4_a5_ingestion_auth_limits_and_magic_bytes-_fakepdf-__enter__"></a>
<!-- def: sourceCode/BE/tests/test_audit_fixes.py::test_a4_a5_ingestion_auth_limits_and_magic_bytes._FakePdf.__enter__ -->
#### `test_a4_a5_ingestion_auth_limits_and_magic_bytes._FakePdf.__enter__`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: enter.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Vị trí.** [sourceCode/BE/tests/test_audit_fixes.py:156](../../../sourceCode/BE/tests/test_audit_fixes.py#L156)

<a id="sourcecode-be-tests-test_audit_fixes-py-test_a4_a5_ingestion_auth_limits_and_magic_bytes-_fakepdf-__exit__"></a>
<!-- def: sourceCode/BE/tests/test_audit_fixes.py::test_a4_a5_ingestion_auth_limits_and_magic_bytes._FakePdf.__exit__ -->
#### `test_a4_a5_ingestion_auth_limits_and_magic_bytes._FakePdf.__exit__`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: exit.
- **Input/Output (tự động dò).** Vào: `a`. Ra: có trả giá trị (không khai báo kiểu).
- **Vị trí.** [sourceCode/BE/tests/test_audit_fixes.py:157](../../../sourceCode/BE/tests/test_audit_fixes.py#L157)

<a id="sourcecode-be-tests-test_audit_fixes-py-test_a6_a7_a10_auth_422_admin_kb_guard_and_delete_scrub"></a>
<!-- def: sourceCode/BE/tests/test_audit_fixes.py::test_a6_a7_a10_auth_422_admin_kb_guard_and_delete_scrub -->
#### `test_a6_a7_a10_auth_422_admin_kb_guard_and_delete_scrub`

- **Mục đích.** (suy từ tên) Kiểm chứng: a6 a7 a10 auth 422 admin kb guard and delete scrub.
- **Input/Output (tự động dò).** Vào: `ctx`, `monkeypatch`, `tmp_path`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `post`, `_register`, `setattr`, `setenv`, `log_ai_failure`, `log_ai_call`, `json`, `request`, `loads`, `read_text` …
- **Khẳng định (tự động dò, 8).** `same_pw.status_code == 422`; `denied.status_code == 403`; `allowed.status_code == 200`
- **Vị trí.** [sourceCode/BE/tests/test_audit_fixes.py:186](../../../sourceCode/BE/tests/test_audit_fixes.py#L186)

<a id="sourcecode-be-tests-test_audit_fixes-py-test_b1_b2_b3_b4_events_conflicts_atomic_confirm_and_nl_prefs"></a>
<!-- def: sourceCode/BE/tests/test_audit_fixes.py::test_b1_b2_b3_b4_events_conflicts_atomic_confirm_and_nl_prefs -->
#### `test_b1_b2_b3_b4_events_conflicts_atomic_confirm_and_nl_prefs`

- **Mục đích.** (suy từ tên) Kiểm chứng: b1 b2 b3 b4 events conflicts atomic confirm and nl prefs.
- **Input/Output (tự động dò).** Vào: `ctx`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_register`, `post`, `json`, `patch`, `SessionLocal`, `Task`, `add`, `flush`, `Proposal`, `astimezone` …
- **Khẳng định (tự động dò, 18).** `client.post('/api/v1/events', headers=u['h'], json={'title': 'Recurring Test', 'kind': 'EVENT', 'st…`; `client.post('/api/v1/events', headers=u['h'], json={'title': 'Desc Test', 'kind': 'EVENT', 'start_t…`; `ev1.status_code == 201`
- **Vị trí.** [sourceCode/BE/tests/test_audit_fixes.py:264](../../../sourceCode/BE/tests/test_audit_fixes.py#L264)

<a id="sourcecode-be-tests-test_audit_fixes-py-test_b5_b6_c1_c2_normalizer_search_rag_and_nlu_budget"></a>
<!-- def: sourceCode/BE/tests/test_audit_fixes.py::test_b5_b6_c1_c2_normalizer_search_rag_and_nlu_budget -->
#### `test_b5_b6_c1_c2_normalizer_search_rag_and_nlu_budget`

- **Mục đích.** (suy từ tên) Kiểm chứng: b5 b6 c1 c2 normalizer search rag and nlu budget.
- **Input/Output (tự động dò).** Vào: `ctx`, `tmp_path`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `normalize_text`, `lower`, `_register`, `post`, `get`, `json`, `VectorIndex`, `replace_source`, `sleep`, `Response` …
- **Khẳng định (tự động dò, 7).** `'không' not in n_run.text and '5 k' in n_run.text`; `'cc' in n_room.text.lower() and (not n_room.profanity_found)`; `[e['title'] for e in res_exact['events']] == ['Xác suất thống kê']`
- **Vị trí.** [sourceCode/BE/tests/test_audit_fixes.py:422](../../../sourceCode/BE/tests/test_audit_fixes.py#L422)

<a id="sourcecode-be-tests-test_audit_fixes-py-test_b5_b6_c1_c2_normalizer_search_rag_and_nlu_budget-_slow_bad_json"></a>
<!-- def: sourceCode/BE/tests/test_audit_fixes.py::test_b5_b6_c1_c2_normalizer_search_rag_and_nlu_budget._slow_bad_json -->
#### `test_b5_b6_c1_c2_normalizer_search_rag_and_nlu_budget._slow_bad_json`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: slow bad json.
- **Input/Output (tự động dò).** Vào: `_req` (`httpx.Request`). Ra: `httpx.Response`.
- **Lời gọi theo thứ tự (tự động dò).** `sleep`, `Response`
- **Vị trí.** [sourceCode/BE/tests/test_audit_fixes.py:465](../../../sourceCode/BE/tests/test_audit_fixes.py#L465)

<a id="sourcecode-be-tests-test_auth-py"></a>
<!-- file: sourceCode/BE/tests/test_auth.py -->
## `sourceCode/BE/tests/test_auth.py`

Băm mật khẩu, JWT, đăng ký/đăng nhập 3 bảng, đổi username, UTC round-trip và CHECK.

- **File:** [sourceCode/BE/tests/test_auth.py](../../../sourceCode/BE/tests/test_auth.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/services/security.py`, `sourceCode/BE/routers/auth.py`, `sourceCode/BE/services/rag.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="sourcecode-be-tests-test_auth-py-_unique_username"></a>
<!-- def: sourceCode/BE/tests/test_auth.py::_unique_username -->
#### `_unique_username`

- **Mục đích.** (docstring) input: base_name (str) chosen by the user. core logic: append a unique suffix to keep test runs isolated across repeated executions. output: str username without system-forced prefixes. typical flow: base_name='minhkhoi' -> 'minhkhoi_a1b2c3d4'.
- **Input/Output (tự động dò).** Vào: `base_name` (`str`). Ra: `str`.
- **Lời gọi theo thứ tự (tự động dò).** `uuid4`
- **Vị trí.** [sourceCode/BE/tests/test_auth.py:33](../../../sourceCode/BE/tests/test_auth.py#L33)

<a id="sourcecode-be-tests-test_auth-py-test_password_hashing_and_verification"></a>
<!-- def: sourceCode/BE/tests/test_auth.py::test_password_hashing_and_verification -->
#### `test_password_hashing_and_verification`

- **Mục đích.** (docstring) input: plaintext password strings and intentionally malformed hash strings. core logic: verify bcrypt random salting, exact match True, wrong password False, bad hash False. output: assertions confirming zero plaintext exposure and crash-free verification. typical flow: hash same password twice -> d
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `None`.
- **Lời gọi theo thứ tự (tự động dò).** `hash_password`, `verify_password`
- **Khẳng định (tự động dò, 5).** `digest_1 != raw_pwd`; `digest_1 != digest_2`; `verify_password(raw_pwd, digest_1) is True`
- **Vị trí.** [sourceCode/BE/tests/test_auth.py:43](../../../sourceCode/BE/tests/test_auth.py#L43)

<a id="sourcecode-be-tests-test_auth-py-test_jwt_lifecycle_and_current_user_guard"></a>
<!-- def: sourceCode/BE/tests/test_auth.py::test_jwt_lifecycle_and_current_user_guard -->
#### `test_jwt_lifecycle_and_current_user_guard`

- **Mục đích.** (docstring) input: db_session (Session) bound to real docker mysql 8.0. core logic: insert real User in mysql, test valid jwt, expired jwt, tampered jwt, and missing user. output: assertions confirming user_id resolution and HTTP 401 rejection on invalid tokens. typical flow: insert User -> sign token -> get_cu
- **Input/Output (tự động dò).** Vào: `db_session` (`Session`). Ra: `None`.
- **Lời gọi theo thứ tự (tự động dò).** `User`, `add`, `commit`, `refresh`, `create_access_token`, `timedelta`, `decode_access_token`, `get_current_user`, `raises`
- **Khẳng định (tự động dò, 6).** `decode_access_token(valid_token) == user.id`; `resolved_user.id == user.id`; `resolved_user.display_name == 'Trần Văn Kiểm Thử'`
- **Vị trí.** [sourceCode/BE/tests/test_auth.py:61](../../../sourceCode/BE/tests/test_auth.py#L61)

<a id="sourcecode-be-tests-test_auth-py-test_register_login_and_mysql_three_table_atomicity"></a>
<!-- def: sourceCode/BE/tests/test_auth.py::test_register_login_and_mysql_three_table_atomicity -->
#### `test_register_login_and_mysql_three_table_atomicity`

- **Mục đích.** (docstring) input: client (TestClient) and db_session (Session) connected to docker mysql 8.0. core logic: register user without prefixes, verify 3 mysql tables + 409 on duplicate + login 200/401. output: assertions proving atomic 3-table creation and strict duplicate rejection on mysql. typical flow: POST /reg
- **Input/Output (tự động dò).** Vào: `client` (`TestClient`), `db_session` (`Session`). Ra: `None`.
- **Lời gọi theo thứ tự (tự động dò).** `_unique_username`, `post`, `json`, `scalar`, `select`, `where`, `time`, `decode_access_token`
- **Khẳng định (tự động dò, 16).** `reg_res.status_code == 201`; `reg_data['username'] == chosen_username`; `user_row is not None and user_row.display_name == 'Nguyễn Minh Khôi'`
- **Vị trí.** [sourceCode/BE/tests/test_auth.py:95](../../../sourceCode/BE/tests/test_auth.py#L95)

<a id="sourcecode-be-tests-test_auth-py-test_update_username_and_uniqueness"></a>
<!-- def: sourceCode/BE/tests/test_auth.py::test_update_username_and_uniqueness -->
#### `test_update_username_and_uniqueness`

- **Mục đích.** (docstring) input: client (TestClient) and db_session (Session) with two distinct registered users. core logic: change username via PATCH /username, reject collision with existing user, allow unique change. output: assertions proving username can be updated and uniqueness is enforced across all accounts. typica
- **Input/Output (tự động dò).** Vào: `client` (`TestClient`), `db_session` (`Session`). Ra: `None`.
- **Lời gọi theo thứ tự (tự động dò).** `_unique_username`, `post`, `json`, `patch`, `scalar`, `select`, `where`
- **Khẳng định (tự động dò, 8).** `res_a.status_code == 201`; `res_b.status_code == 201`; `conflict_res.status_code == 409`
- **Vị trí.** [sourceCode/BE/tests/test_auth.py:162](../../../sourceCode/BE/tests/test_auth.py#L162)

<a id="sourcecode-be-tests-test_auth-py-test_mysql_utc_roundtrip_check_constraints_and_owner_isolation"></a>
<!-- def: sourceCode/BE/tests/test_auth.py::test_mysql_utc_roundtrip_check_constraints_and_owner_isolation -->
#### `test_mysql_utc_roundtrip_check_constraints_and_owner_isolation`

- **Mục đích.** (docstring) input: db_session (Session) executing directly against mysql 8.0 innodb engine. core logic: verify +07:00 -> utc storage roundtrip, owner_id isolation, and mysql CHECK constraints. output: assertions confirming exact timezone conversion, anti-idor filtering, and error on bad priority. typical flow: 
- **Input/Output (tự động dò).** Vào: `db_session` (`Session`). Ra: `None`.
- **Lời gọi theo thứ tự (tự động dò).** `User`, `add_all`, `commit`, `datetime`, `Event`, `to_db_utc`, `add`, `refresh`, `from_db_to_vn`, `all` …
- **Khẳng định (tự động dò, 4).** `ev_a.start_time == datetime(2026, 11, 9, 0, 30)`; `from_db_to_vn(ev_a.start_time) == vn_start`; `len(events_for_a) == 1`
- **Vị trí.** [sourceCode/BE/tests/test_auth.py:223](../../../sourceCode/BE/tests/test_auth.py#L223)

<a id="sourcecode-be-tests-test_auth-py-test_security_password_policy_lockout_refresh_logout_and_change_password"></a>
<!-- def: sourceCode/BE/tests/test_auth.py::test_security_password_policy_lockout_refresh_logout_and_change_password -->
#### `test_security_password_policy_lockout_refresh_logout_and_change_password`

- **Mục đích.** (docstring) verify S7 (lockout), S8/S12 (password strength + >72B safety), S9 (refresh/logout), S11 (change-password).
- **Input/Output (tự động dò).** Vào: `client` (`TestClient`). Ra: `None`.
- **Lời gọi theo thứ tự (tự động dò).** `reset_login_rate_limiter`, `clear_revoked_tokens`, `_unique_username`, `post`, `json`, `get`
- **Khẳng định (tự động dò, 19).** `ACCESS_TOKEN_EXPIRE_MINUTES <= 60`; `res_bad.status_code == 422`; `reg.status_code == 201`
- **Vị trí.** [sourceCode/BE/tests/test_auth.py:282](../../../sourceCode/BE/tests/test_auth.py#L282)

<a id="sourcecode-be-tests-test_auth-py-test_delete_account_hard_deletes_all_user_data_and_revokes_tokens"></a>
<!-- def: sourceCode/BE/tests/test_auth.py::test_delete_account_hard_deletes_all_user_data_and_revokes_tokens -->
#### `test_delete_account_hard_deletes_all_user_data_and_revokes_tokens`

- **Mục đích.** (docstring) verify S29 Option A: DELETE /me requires password (or confirm=True for OAuth), purges all owned data, and revokes tokens.
- **Input/Output (tự động dò).** Vào: `client` (`TestClient`), `db_session` (`Session`), `tmp_path`, `monkeypatch`. Ra: `None`.
- **Lời gọi theo thứ tự (tự động dò).** `setattr`, `_unique_username`, `post`, `json`, `Course`, `add`, `flush`, `Task`, `datetime`, `Proposal` …
- **Khẳng định (tự động dò, 12).** `reg.status_code == 201`; `idx.path.is_file()`; `bad_del.status_code == 401`
- **Vị trí.** [sourceCode/BE/tests/test_auth.py:365](../../../sourceCode/BE/tests/test_auth.py#L365)

<a id="sourcecode-be-tests-test_events_and_search_coverage-py"></a>
<!-- file: sourceCode/BE/tests/test_events_and_search_coverage.py -->
## `sourceCode/BE/tests/test_events_and_search_coverage.py`

Phủ router events và search engine (tìm lịch, KB, RAG).

- **File:** [sourceCode/BE/tests/test_events_and_search_coverage.py](../../../sourceCode/BE/tests/test_events_and_search_coverage.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/routers/assistant.py`, `sourceCode/BE/services/nlu.py`, `sourceCode/BE/services/parser.py`, `sourceCode/BE/services/privacy.py`, `sourceCode/BE/services/rag.py`, `sourceCode/BE/services/search_engine.py`, `sourceCode/BE/services/security.py`, `sourceCode/BE/services/validator.py`, `sourceCode/BE/services/normalizer.py`, `sourceCode/BE/services/temporal.py`, `sourceCode/BE/services/kb_models.py`, `sourceCode/BE/services/proposals.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="sourcecode-be-tests-test_events_and_search_coverage-py-_register"></a>
<!-- def: sourceCode/BE/tests/test_events_and_search_coverage.py::_register -->
#### `_register`

- **Mục đích.** (docstring) register a fresh test user and return id and auth headers.
- **Input/Output (tự động dò).** Vào: `client`, `prefix` (`str`). Ra: `dict`.
- **Lời gọi theo thứ tự (tự động dò).** `uuid4`, `post`, `json`
- **Khẳng định (tự động dò, 1).** `res.status_code == 201`
- **Vị trí.** [sourceCode/BE/tests/test_events_and_search_coverage.py:23](../../../sourceCode/BE/tests/test_events_and_search_coverage.py#L23)

<a id="sourcecode-be-tests-test_events_and_search_coverage-py-_mock_llm"></a>
<!-- def: sourceCode/BE/tests/test_events_and_search_coverage.py::_mock_llm -->
#### `_mock_llm`

- **Mục đích.** (docstring) route outbound httpx calls in search_engine to an in-memory mock response.
- **Input/Output (tự động dò).** Vào: `monkeypatch`, `answer_text` (`str`). Ra: `None`.
- **Lời gọi theo thứ tự (tự động dò).** `REAL_HTTPX_CLIENT`, `MockTransport`, `Response`, `setattr`
- **Vị trí.** [sourceCode/BE/tests/test_events_and_search_coverage.py:35](../../../sourceCode/BE/tests/test_events_and_search_coverage.py#L35)

<a id="sourcecode-be-tests-test_events_and_search_coverage-py-_mock_llm-_factory"></a>
<!-- def: sourceCode/BE/tests/test_events_and_search_coverage.py::_mock_llm._factory -->
#### `_mock_llm._factory`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: factory.
- **Input/Output (tự động dò).** Vào: `args`, `kwargs`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `REAL_HTTPX_CLIENT`, `MockTransport`, `Response`
- **Vị trí.** [sourceCode/BE/tests/test_events_and_search_coverage.py:37](../../../sourceCode/BE/tests/test_events_and_search_coverage.py#L37)

<a id="sourcecode-be-tests-test_events_and_search_coverage-py-test_events_edge_cases_and_preferences_bounds"></a>
<!-- def: sourceCode/BE/tests/test_events_and_search_coverage.py::test_events_edge_cases_and_preferences_bounds -->
#### `test_events_edge_cases_and_preferences_bounds`

- **Mục đích.** (suy từ tên) Kiểm chứng: events edge cases and preferences bounds.
- **Input/Output (tự động dò).** Vào: `client`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_register`, `post`, `json`, `endswith`, `patch`
- **Khẳng định (tự động dò, 17).** `bad_title.status_code == 422`; `res_exam.status_code == 201`; `exam['is_hard'] is True`
- **Vị trí.** [sourceCode/BE/tests/test_events_and_search_coverage.py:52](../../../sourceCode/BE/tests/test_events_and_search_coverage.py#L52)

<a id="sourcecode-be-tests-test_events_and_search_coverage-py-test_search_events_filters_semantic_and_b16_redirect"></a>
<!-- def: sourceCode/BE/tests/test_events_and_search_coverage.py::test_search_events_filters_semantic_and_b16_redirect -->
#### `test_search_events_filters_semantic_and_b16_redirect`

- **Mục đích.** (suy từ tên) Kiểm chứng: search events filters semantic and b16 redirect.
- **Input/Output (tự động dò).** Vào: `client`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_register`, `datetime`, `optimize_search_query`, `post`, `get`, `json`, `any`
- **Khẳng định (tự động dò, 16).** `q_meta['kind'] == EventKind.EXAM`; `q_meta['time_of_day'] == 'afternoon'`; `q_meta['room_hint'] == 'B1.02'`
- **Vị trí.** [sourceCode/BE/tests/test_events_and_search_coverage.py:172](../../../sourceCode/BE/tests/test_events_and_search_coverage.py#L172)

<a id="sourcecode-be-tests-test_events_and_search_coverage-py-test_academic_rag_b17_refusal_clears_citations_and_upload_validation"></a>
<!-- def: sourceCode/BE/tests/test_events_and_search_coverage.py::test_academic_rag_b17_refusal_clears_citations_and_upload_validation -->
#### `test_academic_rag_b17_refusal_clears_citations_and_upload_validation`

- **Mục đích.** (suy từ tên) Kiểm chứng: academic rag b17 refusal clears citations and upload validation.
- **Input/Output (tự động dò).** Vào: `client`, `monkeypatch`, `tmp_path`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_register`, `setattr`, `setenv`, `post`, `encode`, `ask_academic_knowledge_base`, `_mock_llm`, `json`
- **Khẳng định (tự động dò, 6).** `bad_ext.status_code == 422`; `up_ok.status_code == 200`; `empty_q['answer'] == 'Please enter an academic question.'`
- **Vị trí.** [sourceCode/BE/tests/test_events_and_search_coverage.py:266](../../../sourceCode/BE/tests/test_events_and_search_coverage.py#L266)

<a id="sourcecode-be-tests-test_events_and_search_coverage-py-test_b02_b03_b04_parser_timezone_and_bom_regressions"></a>
<!-- def: sourceCode/BE/tests/test_events_and_search_coverage.py::test_b02_b03_b04_parser_timezone_and_bom_regressions -->
#### `test_b02_b03_b04_parser_timezone_and_bom_regressions`

- **Mục đích.** (suy từ tên) Kiểm chứng: b02 b03 b04 parser timezone and bom regressions.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse_timetable_content`, `encode`, `parse_timetable_file`
- **Khẳng định (tự động dò, 5).** `len(res.valid_rows) == 0`; `len(res.invalid_rows) == 1`; `res.invalid_rows[0].error_code in {'INVALID_START_TIME', 'INVALID_END_TIME'}`
- **Vị trí.** [sourceCode/BE/tests/test_events_and_search_coverage.py:311](../../../sourceCode/BE/tests/test_events_and_search_coverage.py#L311)

<a id="sourcecode-be-tests-test_events_and_search_coverage-py-test_b05_b06_nlu_delete_variants_and_english_queries"></a>
<!-- def: sourceCode/BE/tests/test_events_and_search_coverage.py::test_b05_b06_nlu_delete_variants_and_english_queries -->
#### `test_b05_b06_nlu_delete_variants_and_english_queries`

- **Mục đích.** (suy từ tên) Kiểm chứng: b05 b06 nlu delete variants and english queries.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `rule_based_understand`
- **Khẳng định (tự động dò, 5).** `nlu.rule_based_understand('xoá buổi gym hôm nay').intent == 'delete_event'`; `nlu.rule_based_understand('huỷ lịch học nhóm').intent == 'delete_event'`; `nlu.rule_based_understand('what is on my schedule today').intent == 'query_schedule'`
- **Vị trí.** [sourceCode/BE/tests/test_events_and_search_coverage.py:328](../../../sourceCode/BE/tests/test_events_and_search_coverage.py#L328)

<a id="sourcecode-be-tests-test_events_and_search_coverage-py-test_b07_validator_sweep_line_equivalence_and_speed"></a>
<!-- def: sourceCode/BE/tests/test_events_and_search_coverage.py::test_b07_validator_sweep_line_equivalence_and_speed -->
#### `test_b07_validator_sweep_line_equivalence_and_speed`

- **Mục đích.** (suy từ tên) Kiểm chứng: b07 validator sweep line equivalence and speed.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ParsedCsvRow`, `time`, `date`, `EventDomain`, `datetime`, `perf_counter`, `detect_import_conflicts`, `any`
- **Khẳng định (tự động dò, 3).** `elapsed < 0.5`; `len(res['conflict_cards']) > 0`; `any((c['option_b'] == existing[0] for c in res['conflict_cards']))`
- **Vị trí.** [sourceCode/BE/tests/test_events_and_search_coverage.py:336](../../../sourceCode/BE/tests/test_events_and_search_coverage.py#L336)

<a id="sourcecode-be-tests-test_events_and_search_coverage-py-test_b08_b09_b12_b15_security_rag_and_deadlock_fixes"></a>
<!-- def: sourceCode/BE/tests/test_events_and_search_coverage.py::test_b08_b09_b12_b15_security_rag_and_deadlock_fixes -->
#### `test_b08_b09_b12_b15_security_rag_and_deadlock_fixes`

- **Mục đích.** (suy từ tên) Kiểm chứng: b08 b09 b12 b15 security rag and deadlock fixes.
- **Input/Output (tự động dò).** Vào: `monkeypatch`, `tmp_path`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `setenv`, `delenv`, `raises`, `validate_security_config`, `encrypt_text`, `decrypt_text`, `Fernet`, `urlsafe_b64encode`, `digest`, `sha256` …
- **Khẳng định (tự động dò, 11).** `privacy.decrypt_text(tok) == 'sensitive data'`; `privacy.decrypt_text(legacy_tok) is None`; `privacy.decrypt_text(legacy_tok) == 'old data'`
- **Vị trí.** [sourceCode/BE/tests/test_events_and_search_coverage.py:374](../../../sourceCode/BE/tests/test_events_and_search_coverage.py#L374)

<a id="sourcecode-be-tests-test_events_and_search_coverage-py-test_reschedule_afternoon_not_redirected_and_query_does_not_mutate_parent"></a>
<!-- def: sourceCode/BE/tests/test_events_and_search_coverage.py::test_reschedule_afternoon_not_redirected_and_query_does_not_mutate_parent -->
#### `test_reschedule_afternoon_not_redirected_and_query_does_not_mutate_parent`

- **Mục đích.** (suy từ tên) Kiểm chứng: reschedule afternoon not redirected and query does not mutate parent.
- **Input/Output (tự động dò).** Vào: `client`, `db_session`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_register`, `iter`, `setattr`, `REAL_HTTPX_CLIENT`, `MockTransport`, `Response`, `dumps`, `next`, `post`, `json` …
- **Khẳng định (tự động dò, 11).** `p1_res.status_code == 200`; `resched.status_code == 200`; `r_body['redirect_target'] is None`
- **Vị trí.** [sourceCode/BE/tests/test_events_and_search_coverage.py:432](../../../sourceCode/BE/tests/test_events_and_search_coverage.py#L432)

<a id="sourcecode-be-tests-test_events_and_search_coverage-py-test_parse_preview_prefill_and_resolve_preview_batch_dates"></a>
<!-- def: sourceCode/BE/tests/test_events_and_search_coverage.py::test_parse_preview_prefill_and_resolve_preview_batch_dates -->
#### `test_parse_preview_prefill_and_resolve_preview_batch_dates`

- **Mục đích.** (suy từ tên) Kiểm chứng: parse preview prefill and resolve preview batch dates.
- **Input/Output (tự động dò).** Vào: `client`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_register`, `encode`, `post`, `json`, `append`
- **Khẳng định (tự động dò, 11).** `prev.status_code == 200`; `p_body['valid_count'] == 0`; `p_body['invalid_count'] == 3`
- **Vị trí.** [sourceCode/BE/tests/test_events_and_search_coverage.py:494](../../../sourceCode/BE/tests/test_events_and_search_coverage.py#L494)

<a id="sourcecode-be-tests-test_events_and_search_coverage-py-test_event_patch_atomic_deadline_and_reminder_cleanup"></a>
<!-- def: sourceCode/BE/tests/test_events_and_search_coverage.py::test_event_patch_atomic_deadline_and_reminder_cleanup -->
#### `test_event_patch_atomic_deadline_and_reminder_cleanup`

- **Mục đích.** (suy từ tên) Kiểm chứng: event patch atomic deadline and reminder cleanup.
- **Input/Output (tự động dò).** Vào: `client`, `db_session`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_register`, `json`, `post`, `patch`, `get`, `scalar`, `select`, `where`
- **Khẳng định (tự động dò, 7).** `client.post(f'/api/v1/events/{ev_id}/reminder-audit', headers=u['h'], json={'offset_minutes': 30}).…`; `client.post(f'/api/v1/reminders/{ev_id}/delivered', headers=u['h'], json={}).status_code == 200`; `bad.status_code == 400`
- **Vị trí.** [sourceCode/BE/tests/test_events_and_search_coverage.py:546](../../../sourceCode/BE/tests/test_events_and_search_coverage.py#L546)

<a id="sourcecode-be-tests-test_events_and_search_coverage-py-test_reminder_scheduled_auto_creates_missing_and_preserves_idor"></a>
<!-- def: sourceCode/BE/tests/test_events_and_search_coverage.py::test_reminder_scheduled_auto_creates_missing_and_preserves_idor -->
#### `test_reminder_scheduled_auto_creates_missing_and_preserves_idor`

- **Mục đích.** (suy từ tên) Kiểm chứng: reminder scheduled auto creates missing and preserves idor.
- **Input/Output (tự động dò).** Vào: `client`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_register`, `json`, `post`
- **Khẳng định (tự động dò, 3).** `client.post(f'/api/v1/reminders/{ev_id}/delivered', headers=u1['h'], json={}).status_code == 404`; `client.post(f'/api/v1/reminders/{ev_id}/scheduled', headers=u2['h'], json={}).status_code == 404`; `ok.status_code == 200 and ok.json()['event_id'] == ev_id`
- **Vị trí.** [sourceCode/BE/tests/test_events_and_search_coverage.py:598](../../../sourceCode/BE/tests/test_events_and_search_coverage.py#L598)

<a id="sourcecode-be-tests-test_events_and_search_coverage-py-test_assistant_reset_wide_window_english_dates_and_normalizer"></a>
<!-- def: sourceCode/BE/tests/test_events_and_search_coverage.py::test_assistant_reset_wide_window_english_dates_and_normalizer -->
#### `test_assistant_reset_wide_window_english_dates_and_normalizer`

- **Mục đích.** (suy từ tên) Kiểm chứng: assistant reset wide window english dates and normalizer.
- **Input/Output (tự động dò).** Vào: `client`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_register`, `lower`, `normalize_text`, `rule_based_understand`, `datetime`, `resolve_date_hint`, `date`, `iter`, `setattr`, `REAL_HTTPX_CLIENT` …
- **Khẳng định (tự động dò, 13).** `'gap' in normalize_text('Mind the gap vs other').text.lower()`; `nlu.rule_based_understand('play soccer on Friday from 2pm to 5pm for 1 hour').title == 'play soccer'`; `nlu.rule_based_understand('I want to play Identity V morning at 9am, schedule it').title == 'play I…`
- **Vị trí.** [sourceCode/BE/tests/test_events_and_search_coverage.py:621](../../../sourceCode/BE/tests/test_events_and_search_coverage.py#L621)

<a id="sourcecode-be-tests-test_events_and_search_coverage-py-test_search_date_word_boundary_ctdl_not_thursday"></a>
<!-- def: sourceCode/BE/tests/test_events_and_search_coverage.py::test_search_date_word_boundary_ctdl_not_thursday -->
#### `test_search_date_word_boundary_ctdl_not_thursday`

- **Mục đích.** (suy từ tên) Kiểm chứng: search date word boundary ctdl not thursday.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `optimize_search_query`, `datetime`
- **Khẳng định (tự động dò, 1).** `meta['date_hint'] is None and meta['window_start'] is None`
- **Vị trí.** [sourceCode/BE/tests/test_events_and_search_coverage.py:674](../../../sourceCode/BE/tests/test_events_and_search_coverage.py#L674)

<a id="sourcecode-be-tests-test_events_and_search_coverage-py-test_casual_durations_and_one_sided_clock_bounds"></a>
<!-- def: sourceCode/BE/tests/test_events_and_search_coverage.py::test_casual_durations_and_one_sided_clock_bounds -->
#### `test_casual_durations_and_one_sided_clock_bounds`

- **Mục đích.** (suy từ tên) Kiểm chứng: casual durations and one sided clock bounds.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `extract_duration_minutes`, `has_duration_phrase`, `rule_based_understand`, `parse_clock_constraint`, `extract_time_range_minutes`
- **Khẳng định (tự động dò, 13).** `nlu.extract_duration_minutes(phrase) == expected`; `nlu.has_duration_phrase(phrase) is True`; `bare_res.intent == 'schedule_task'`
- **Vị trí.** [sourceCode/BE/tests/test_events_and_search_coverage.py:679](../../../sourceCode/BE/tests/test_events_and_search_coverage.py#L679)

<a id="sourcecode-be-tests-test_events_and_search_coverage-py-test_reschedule_after_3pm_does_not_redirect_to_search"></a>
<!-- def: sourceCode/BE/tests/test_events_and_search_coverage.py::test_reschedule_after_3pm_does_not_redirect_to_search -->
#### `test_reschedule_after_3pm_does_not_redirect_to_search`

- **Mục đích.** (suy từ tên) Kiểm chứng: reschedule after 3pm does not redirect to search.
- **Input/Output (tự động dò).** Vào: `client`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_register`, `date`, `now`, `timedelta`, `lower`, `strftime`, `iter`, `setattr`, `REAL_HTTPX_CLIENT`, `MockTransport` …
- **Khẳng định (tự động dò, 13).** `r1.status_code == 200`; `p1 is not None`; `r2.status_code == 200`
- **Vị trí.** [sourceCode/BE/tests/test_events_and_search_coverage.py:719](../../../sourceCode/BE/tests/test_events_and_search_coverage.py#L719)

<a id="sourcecode-be-tests-test_events_and_search_coverage-py-test_academic_rag_vietnamese_vs_english_bilingual_policy"></a>
<!-- def: sourceCode/BE/tests/test_events_and_search_coverage.py::test_academic_rag_vietnamese_vs_english_bilingual_policy -->
#### `test_academic_rag_vietnamese_vs_english_bilingual_policy`

- **Mục đích.** (suy từ tên) Kiểm chứng: academic rag vietnamese vs english bilingual policy.
- **Input/Output (tự động dò).** Vào: `client`, `monkeypatch`, `tmp_path`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_register`, `setattr`, `setenv`, `encode`, `post`, `_is_english_academic_query`, `loads`, `get`, `append`, `Response` …
- **Khẳng định (tự động dò, 20).** `up_ok.status_code == 200`; `search_engine._is_english_academic_query('Điều kiện tốt nghiệp ngành CNTT?') is False`; `search_engine._is_english_academic_query('hoc phi mot tin chi bao nhieu') is False`
- **Vị trí.** [sourceCode/BE/tests/test_events_and_search_coverage.py:794](../../../sourceCode/BE/tests/test_events_and_search_coverage.py#L794)

<a id="sourcecode-be-tests-test_events_and_search_coverage-py-test_academic_rag_vietnamese_vs_english_bilingual_policy-dispatch"></a>
<!-- def: sourceCode/BE/tests/test_events_and_search_coverage.py::test_academic_rag_vietnamese_vs_english_bilingual_policy.dispatch -->
#### `test_academic_rag_vietnamese_vs_english_bilingual_policy.dispatch`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: dispatch.
- **Input/Output (tự động dò).** Vào: `request` (`httpx.Request`). Ra: `httpx.Response`.
- **Lời gọi theo thứ tự (tự động dò).** `loads`, `get`, `append`, `Response`
- **Vị trí.** [sourceCode/BE/tests/test_events_and_search_coverage.py:821](../../../sourceCode/BE/tests/test_events_and_search_coverage.py#L821)

<a id="sourcecode-be-tests-test_events_and_search_coverage-py-test_academic_rag_vietnamese_vs_english_bilingual_policy-trans_timeout_rag_ok"></a>
<!-- def: sourceCode/BE/tests/test_events_and_search_coverage.py::test_academic_rag_vietnamese_vs_english_bilingual_policy.trans_timeout_rag_ok -->
#### `test_academic_rag_vietnamese_vs_english_bilingual_policy.trans_timeout_rag_ok`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: trans timeout rag ok.
- **Input/Output (tự động dò).** Vào: `request` (`httpx.Request`). Ra: `httpx.Response`.
- **Lời gọi theo thứ tự (tự động dò).** `loads`, `get`, `ReadTimeout`, `Response`
- **Vị trí.** [sourceCode/BE/tests/test_events_and_search_coverage.py:863](../../../sourceCode/BE/tests/test_events_and_search_coverage.py#L863)

<a id="sourcecode-be-tests-test_events_and_search_coverage-py-test_academic_fallback_dedup_language_urls_and_sentence_chunking"></a>
<!-- def: sourceCode/BE/tests/test_events_and_search_coverage.py::test_academic_fallback_dedup_language_urls_and_sentence_chunking -->
#### `test_academic_fallback_dedup_language_urls_and_sentence_chunking`

- **Mục đích.** (suy từ tên) Kiểm chứng: academic fallback dedup language urls and sentence chunking.
- **Input/Output (tự động dò).** Vào: `client`, `monkeypatch`, `tmp_path`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_is_english_academic_query`, `chunk_text`, `all`, `startswith`, `Path`, `resolve`, `spec_from_file_location`, `module_from_spec`, `exec_module`, `_parse_uniinfo_markdown` …
- **Khẳng định (tự động dò, 19).** `search_engine._is_english_academic_query(vn_phrase) is False`; `search_engine._is_english_academic_query('computer network') is True`; `'originally written in Vietnamese' in search_engine.ENGLISH_QUERY_VN_OUTPUT_NOTE`
- **Vị trí.** [sourceCode/BE/tests/test_events_and_search_coverage.py:888](../../../sourceCode/BE/tests/test_events_and_search_coverage.py#L888)

<a id="sourcecode-be-tests-test_events_and_search_coverage-py-test_academic_fallback_dedup_language_urls_and_sentence_chunking-_offline"></a>
<!-- def: sourceCode/BE/tests/test_events_and_search_coverage.py::test_academic_fallback_dedup_language_urls_and_sentence_chunking._offline -->
#### `test_academic_fallback_dedup_language_urls_and_sentence_chunking._offline`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: offline.
- **Input/Output (tự động dò).** Vào: `_req` (`httpx.Request`). Ra: `httpx.Response`.
- **Lời gọi theo thứ tự (tự động dò).** `ConnectTimeout`
- **Vị trí.** [sourceCode/BE/tests/test_events_and_search_coverage.py:934](../../../sourceCode/BE/tests/test_events_and_search_coverage.py#L934)

<a id="sourcecode-be-tests-test_events_and_search_coverage-py-test_structured_kb_excludes_pending_rows"></a>
<!-- def: sourceCode/BE/tests/test_events_and_search_coverage.py::test_structured_kb_excludes_pending_rows -->
#### `test_structured_kb_excludes_pending_rows`

- **Mục đích.** (suy từ tên) Kiểm chứng: structured kb excludes pending rows.
- **Input/Output (tự động dò).** Vào: `db_session`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `uuid4`, `KbSource`, `now`, `replace`, `add`, `flush`, `KbFaculty`, `add_all`, `KbLecturer`, `_retrieve_structured_kb_hits` …
- **Khẳng định (tự động dò, 2).** `'Giảng Viên Đã Duyệt S17' in joined`; `'Giảng Viên Chờ Duyệt S17' not in joined`
- **Vị trí.** [sourceCode/BE/tests/test_events_and_search_coverage.py:959](../../../sourceCode/BE/tests/test_events_and_search_coverage.py#L959)

<a id="sourcecode-be-tests-test_events_and_search_coverage-py-test_ocr_line_band_sorting_and_image_upscaling"></a>
<!-- def: sourceCode/BE/tests/test_events_and_search_coverage.py::test_ocr_line_band_sorting_and_image_upscaling -->
#### `test_ocr_line_band_sorting_and_image_upscaling`

- **Mục đích.** (suy từ tên) Kiểm chứng: ocr line band sorting and image upscaling.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_sort_cell_words_by_line`, `new`, `_prepare_ocr_image`
- **Khẳng định (tự động dò, 5).** `parser._sort_cell_words_by_line(line1_scrambled_by_top) == 'Kinh tế đại cương'`; `parser._sort_cell_words_by_line(multiline_words) == 'T4 07:30-09:10 Phòng (C.45)'`; `prepared_small.mode == 'RGB'`
- **Vị trí.** [sourceCode/BE/tests/test_events_and_search_coverage.py:1008](../../../sourceCode/BE/tests/test_events_and_search_coverage.py#L1008)

<a id="sourcecode-be-tests-test_events_and_search_coverage-py-test_structured_kb_whole_token_partial_name_and_false_refusal_guard"></a>
<!-- def: sourceCode/BE/tests/test_events_and_search_coverage.py::test_structured_kb_whole_token_partial_name_and_false_refusal_guard -->
#### `test_structured_kb_whole_token_partial_name_and_false_refusal_guard`

- **Mục đích.** (suy từ tên) Kiểm chứng: structured kb whole token partial name and false refusal guard.
- **Input/Output (tự động dò).** Vào: `db_session`, `tmp_path`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `uuid4`, `KbSource`, `now`, `replace`, `add`, `flush`, `KbFaculty`, `add_all`, `KbLecturer`, `_retrieve_structured_kb_hits` …
- **Khẳng định (tự động dò, 8).** `ba_tien_hits`; `'Đinh Bá Tiến' in ba_tien_hits[0].text`; `ba_tien_hits[0].score >= 0.9`
- **Vị trí.** [sourceCode/BE/tests/test_events_and_search_coverage.py:1040](../../../sourceCode/BE/tests/test_events_and_search_coverage.py#L1040)

<a id="sourcecode-be-tests-test_events_and_search_coverage-py-test_structured_kb_whole_token_partial_name_and_false_refusal_guard-_mock_handler"></a>
<!-- def: sourceCode/BE/tests/test_events_and_search_coverage.py::test_structured_kb_whole_token_partial_name_and_false_refusal_guard._mock_handler -->
#### `test_structured_kb_whole_token_partial_name_and_false_refusal_guard._mock_handler`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: mock handler.
- **Input/Output (tự động dò).** Vào: `request` (`httpx.Request`). Ra: `httpx.Response`.
- **Lời gọi theo thứ tự (tự động dò).** `Response`
- **Vị trí.** [sourceCode/BE/tests/test_events_and_search_coverage.py:1109](../../../sourceCode/BE/tests/test_events_and_search_coverage.py#L1109)

<a id="sourcecode-be-tests-test_events_and_search_coverage-py-test_academic_qna_group1_hardening"></a>
<!-- def: sourceCode/BE/tests/test_events_and_search_coverage.py::test_academic_qna_group1_hardening -->
#### `test_academic_qna_group1_hardening`

- **Mục đích.** (suy từ tên) Kiểm chứng: academic qna group1 hardening.
- **Input/Output (tự động dò).** Vào: `db_session`, `tmp_path`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `uuid4`, `KbSource`, `now`, `replace`, `add`, `flush`, `KbFaculty`, `KbDepartment`, `add_all`, `KbLecturer` …
- **Khẳng định (tự động dò, 18).** `'CSC10008' in expanded`; `'đăng ký học phần' in expanded`; `'khóa luận tốt nghiệp' in expanded`
- **Vị trí.** [sourceCode/BE/tests/test_events_and_search_coverage.py:1129](../../../sourceCode/BE/tests/test_events_and_search_coverage.py#L1129)

<a id="sourcecode-be-tests-test_events_and_search_coverage-py-test_academic_qna_group1_hardening-_fail_if_called"></a>
<!-- def: sourceCode/BE/tests/test_events_and_search_coverage.py::test_academic_qna_group1_hardening._fail_if_called -->
#### `test_academic_qna_group1_hardening._fail_if_called`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: fail if called.
- **Input/Output (tự động dò).** Vào: `request` (`httpx.Request`). Ra: `httpx.Response`.
- **Lời gọi theo thứ tự (tự động dò).** `Response`
- **Vị trí.** [sourceCode/BE/tests/test_events_and_search_coverage.py:1238](../../../sourceCode/BE/tests/test_events_and_search_coverage.py#L1238)

<a id="sourcecode-be-tests-test_events_and_search_coverage-py-test_reschedule_title_change_and_patch_proposal"></a>
<!-- def: sourceCode/BE/tests/test_events_and_search_coverage.py::test_reschedule_title_change_and_patch_proposal -->
#### `test_reschedule_title_change_and_patch_proposal`

- **Mục đích.** (suy từ tên) Kiểm chứng: reschedule title change and patch proposal.
- **Input/Output (tự động dò).** Vào: `client`, `db_session`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_register`, `post`, `datetime`, `NluResult`, `date`, `create_proposal`, `commit`, `patch`, `json`, `startswith` …
- **Khẳng định (tự động dò, 26).** `cls_res.status_code in (200, 201)`; `parent is not None`; `patch_title.status_code == 200`
- **Vị trí.** [sourceCode/BE/tests/test_events_and_search_coverage.py:1257](../../../sourceCode/BE/tests/test_events_and_search_coverage.py#L1257)

<a id="sourcecode-be-tests-test_events_and_search_coverage-py-test_event_priority_is_hard_and_allow_hard_edit_contract"></a>
<!-- def: sourceCode/BE/tests/test_events_and_search_coverage.py::test_event_priority_is_hard_and_allow_hard_edit_contract -->
#### `test_event_priority_is_hard_and_allow_hard_edit_contract`

- **Mục đích.** (suy từ tên) Kiểm chứng: event priority is hard and allow hard edit contract.
- **Input/Output (tự động dò).** Vào: `client`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_register`, `post`, `json`, `patch`, `startswith`
- **Khẳng định (tự động dò, 10).** `res_cls.status_code == 201`; `ev['priority'] == 1 and ev['is_hard'] is True and (ev['source'] == 'MANUAL')`; `meta.status_code == 200`
- **Vị trí.** [sourceCode/BE/tests/test_events_and_search_coverage.py:1396](../../../sourceCode/BE/tests/test_events_and_search_coverage.py#L1396)

<a id="sourcecode-be-tests-test_p2_ai-py"></a>
<!-- file: sourceCode/BE/tests/test_p2_ai.py -->
## `sourceCode/BE/tests/test_p2_ai.py`

Normalizer, temporal, hàng đợi suy luận, script eval NLU.

- **File:** [sourceCode/BE/tests/test_p2_ai.py](../../../sourceCode/BE/tests/test_p2_ai.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/services/ai_logging.py`, `sourceCode/BE/services/nlu.py`, `sourceCode/BE/services/rag.py`, `sourceCode/BE/services/telemetry.py`, `sourceCode/BE/services/inference_queue.py`, `sourceCode/BE/services/normalizer.py`, `sourceCode/BE/services/temporal.py`, `sourceCode/BE/tools/eval_nlu.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="sourcecode-be-tests-test_p2_ai-py-test_parse_clock_windows"></a>
<!-- def: sourceCode/BE/tests/test_p2_ai.py::test_parse_clock_windows -->
#### `test_parse_clock_windows`

- **Mục đích.** (suy từ tên) Kiểm chứng: parse clock windows.
- **Input/Output (tự động dò).** Vào: `prompt`, `expected`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `parse_clock_window`
- **Khẳng định (tự động dò, 1).** `nlu.parse_clock_window(prompt) == expected`
- **Vị trí.** [sourceCode/BE/tests/test_p2_ai.py:27](../../../sourceCode/BE/tests/test_p2_ai.py#L27)

<a id="sourcecode-be-tests-test_p2_ai-py-test_resolve_ordinal_dates"></a>
<!-- def: sourceCode/BE/tests/test_p2_ai.py::test_resolve_ordinal_dates -->
#### `test_resolve_ordinal_dates`

- **Mục đích.** (suy từ tên) Kiểm chứng: resolve ordinal dates.
- **Input/Output (tự động dò).** Vào: `hint`, `expected`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `date`, `resolve_date_hint`
- **Khẳng định (tự động dò, 3).** `w.start == expected`; `w.end == expected`; `w.clarification_question is None`
- **Vị trí.** [sourceCode/BE/tests/test_p2_ai.py:35](../../../sourceCode/BE/tests/test_p2_ai.py#L35)

<a id="sourcecode-be-tests-test_p2_ai-py-_isolate_logs"></a>
<!-- def: sourceCode/BE/tests/test_p2_ai.py::_isolate_logs -->
#### `_isolate_logs`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: isolate logs.
- **Input/Output (tự động dò).** Vào: `tmp_path`, `monkeypatch`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `fixture`, `setattr`
- **Vị trí.** [sourceCode/BE/tests/test_p2_ai.py:42](../../../sourceCode/BE/tests/test_p2_ai.py#L42)

<a id="sourcecode-be-tests-test_p2_ai-py-_client"></a>
<!-- def: sourceCode/BE/tests/test_p2_ai.py::_client -->
#### `_client`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: client.
- **Input/Output (tự động dò).** Vào: `handler`. Ra: `httpx.Client`.
- **Lời gọi theo thứ tự (tự động dò).** `Client`, `MockTransport`
- **Vị trí.** [sourceCode/BE/tests/test_p2_ai.py:47](../../../sourceCode/BE/tests/test_p2_ai.py#L47)

<a id="sourcecode-be-tests-test_p2_ai-py-_reply"></a>
<!-- def: sourceCode/BE/tests/test_p2_ai.py::_reply -->
#### `_reply`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: reply.
- **Input/Output (tự động dò).** Vào: `obj`. Ra: `httpx.Response`.
- **Lời gọi theo thứ tự (tự động dò).** `dumps`, `Response`
- **Vị trí.** [sourceCode/BE/tests/test_p2_ai.py:51](../../../sourceCode/BE/tests/test_p2_ai.py#L51)

<a id="sourcecode-be-tests-test_p2_ai-py-test_normalizer_non_diacritic_and_teencode"></a>
<!-- def: sourceCode/BE/tests/test_p2_ai.py::test_normalizer_non_diacritic_and_teencode -->
#### `test_normalizer_non_diacritic_and_teencode`

- **Mục đích.** (suy từ tên) Kiểm chứng: normalizer non diacritic and teencode.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `normalize_text`
- **Khẳng định (tự động dò, 1).** `r.text == 'xếp lịch 3 tiếng làm đồ án không buổi tối nhé'`
- **Vị trí.** [sourceCode/BE/tests/test_p2_ai.py:57](../../../sourceCode/BE/tests/test_p2_ai.py#L57)

<a id="sourcecode-be-tests-test_p2_ai-py-test_normalizer_profanity_emoji_specials"></a>
<!-- def: sourceCode/BE/tests/test_p2_ai.py::test_normalizer_profanity_emoji_specials -->
#### `test_normalizer_profanity_emoji_specials`

- **Mục đích.** (suy từ tên) Kiểm chứng: normalizer profanity emoji specials.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `normalize_text`
- **Khẳng định (tự động dò, 2).** `r.profanity_found`; `'vcl' not in r.text and '😀' not in r.text and ('#' not in r.text) and ('<' not in r.text)`
- **Vị trí.** [sourceCode/BE/tests/test_p2_ai.py:62](../../../sourceCode/BE/tests/test_p2_ai.py#L62)

<a id="sourcecode-be-tests-test_p2_ai-py-test_normalizer_keeps_duration_h_and_empty"></a>
<!-- def: sourceCode/BE/tests/test_p2_ai.py::test_normalizer_keeps_duration_h_and_empty -->
#### `test_normalizer_keeps_duration_h_and_empty`

- **Mục đích.** (suy từ tên) Kiểm chứng: normalizer keeps duration h and empty.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `normalize_text`
- **Khẳng định (tự động dò, 2).** `'3h' in normalize_text('xếp 3h học').text`; `normalize_text('').text == ''`
- **Vị trí.** [sourceCode/BE/tests/test_p2_ai.py:68](../../../sourceCode/BE/tests/test_p2_ai.py#L68)

<a id="sourcecode-be-tests-test_p2_ai-py-test_resolve_dates"></a>
<!-- def: sourceCode/BE/tests/test_p2_ai.py::test_resolve_dates -->
#### `test_resolve_dates`

- **Mục đích.** (suy từ tên) Kiểm chứng: resolve dates.
- **Input/Output (tự động dò).** Vào: `hint`, `start`, `end`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `date`, `resolve_date_hint`
- **Khẳng định (tự động dò, 1).** `(w.start, w.end) == (start, end) and w.clarification_question is None`
- **Vị trí.** [sourceCode/BE/tests/test_p2_ai.py:86](../../../sourceCode/BE/tests/test_p2_ai.py#L86)

<a id="sourcecode-be-tests-test_p2_ai-py-test_resolve_default_and_vague"></a>
<!-- def: sourceCode/BE/tests/test_p2_ai.py::test_resolve_default_and_vague -->
#### `test_resolve_default_and_vague`

- **Mục đích.** (suy từ tên) Kiểm chứng: resolve default and vague.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `resolve_date_hint`
- **Khẳng định (tự động dò, 3).** `d.assumed and (d.end - d.start).days == 6 and (d.clarification_question is None)`; `v.assumed and v.clarification_question`; `resolve_date_hint('31/02', NOW).clarification_question`
- **Vị trí.** [sourceCode/BE/tests/test_p2_ai.py:91](../../../sourceCode/BE/tests/test_p2_ai.py#L91)

<a id="sourcecode-be-tests-test_p2_ai-py-test_resolve_today_weekday_flagged"></a>
<!-- def: sourceCode/BE/tests/test_p2_ai.py::test_resolve_today_weekday_flagged -->
#### `test_resolve_today_weekday_flagged`

- **Mục đích.** (suy từ tên) Kiểm chứng: resolve today weekday flagged.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `resolve_date_hint`, `date`
- **Khẳng định (tự động dò, 1).** `w.start == NOW.date() and w.assumed`
- **Vị trí.** [sourceCode/BE/tests/test_p2_ai.py:99](../../../sourceCode/BE/tests/test_p2_ai.py#L99)

<a id="sourcecode-be-tests-test_p2_ai-py-test_llm_result_gets_window_and_few_shot_prompt"></a>
<!-- def: sourceCode/BE/tests/test_p2_ai.py::test_llm_result_gets_window_and_few_shot_prompt -->
#### `test_llm_result_gets_window_and_few_shot_prompt`

- **Mục đích.** (suy từ tên) Kiểm chứng: llm result gets window and few shot prompt.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `loads`, `_reply`, `understand_prompt`, `_client`, `date`
- **Khẳng định (tự động dò, 3).** `r.window_start == date(2026, 10, 20) and (not r.needs_clarification) and (not r.date_assumed)`; `len(seen['body']['messages']) == 2 + len(nlu.FEW_SHOT)`; `seen['body']['messages'][-1]['content'] == 'xếp 2 tiếng học ngày mai'`
- **Vị trí.** [sourceCode/BE/tests/test_p2_ai.py:105](../../../sourceCode/BE/tests/test_p2_ai.py#L105)

<a id="sourcecode-be-tests-test_p2_ai-py-test_llm_result_gets_window_and_few_shot_prompt-handler"></a>
<!-- def: sourceCode/BE/tests/test_p2_ai.py::test_llm_result_gets_window_and_few_shot_prompt.handler -->
#### `test_llm_result_gets_window_and_few_shot_prompt.handler`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: handler.
- **Input/Output (tự động dò).** Vào: `req`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `loads`, `_reply`
- **Vị trí.** [sourceCode/BE/tests/test_p2_ai.py:108](../../../sourceCode/BE/tests/test_p2_ai.py#L108)

<a id="sourcecode-be-tests-test_p2_ai-py-test_temporal_hallucination_dropped"></a>
<!-- def: sourceCode/BE/tests/test_p2_ai.py::test_temporal_hallucination_dropped -->
#### `test_temporal_hallucination_dropped`

- **Mục đích.** (suy từ tên) Kiểm chứng: temporal hallucination dropped.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `understand_prompt`, `_client`, `_reply`
- **Khẳng định (tự động dò, 1).** `r.date_hint is None and r.date_assumed`
- **Vị trí.** [sourceCode/BE/tests/test_p2_ai.py:118](../../../sourceCode/BE/tests/test_p2_ai.py#L118)

<a id="sourcecode-be-tests-test_p2_ai-py-test_missing_duration_asks_clarification"></a>
<!-- def: sourceCode/BE/tests/test_p2_ai.py::test_missing_duration_asks_clarification -->
#### `test_missing_duration_asks_clarification`

- **Mục đích.** (suy từ tên) Kiểm chứng: missing duration asks clarification.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `understand_prompt`, `_client`, `_reply`, `lower`
- **Khẳng định (tự động dò, 1).** `r.needs_clarification and r.duration_minutes is None and ('how long' in r.clarification_question.lo…`
- **Vị trí.** [sourceCode/BE/tests/test_p2_ai.py:124](../../../sourceCode/BE/tests/test_p2_ai.py#L124)

<a id="sourcecode-be-tests-test_p2_ai-py-test_failures_are_taxonomized"></a>
<!-- def: sourceCode/BE/tests/test_p2_ai.py::test_failures_are_taxonomized -->
#### `test_failures_are_taxonomized`

- **Mục đích.** (suy từ tên) Kiểm chứng: failures are taxonomized.
- **Input/Output (tự động dò).** Vào: `_isolate_logs`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `understand_prompt`, `_client`, `_reply`, `ReadTimeout`, `read_text`, `splitlines`, `loads`
- **Khẳng định (tự động dò, 2).** `[json.loads(x)['category'] for x in lines] == ['JSON_PARSE', 'SCHEMA_VALIDATION', 'TIMEOUT']`; `rec['prompt'] and rec['raw_output'] == 'garbage' and (rec['retry_count'] == 1)`
- **Vị trí.** [sourceCode/BE/tests/test_p2_ai.py:130](../../../sourceCode/BE/tests/test_p2_ai.py#L130)

<a id="sourcecode-be-tests-test_p2_ai-py-test_failures_are_taxonomized-boom"></a>
<!-- def: sourceCode/BE/tests/test_p2_ai.py::test_failures_are_taxonomized.boom -->
#### `test_failures_are_taxonomized.boom`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: boom.
- **Input/Output (tự động dò).** Vào: `q`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ReadTimeout`
- **Vị trí.** [sourceCode/BE/tests/test_p2_ai.py:134](../../../sourceCode/BE/tests/test_p2_ai.py#L134)

<a id="sourcecode-be-tests-test_p2_ai-py-test_profanity_flagged_not_blocking"></a>
<!-- def: sourceCode/BE/tests/test_p2_ai.py::test_profanity_flagged_not_blocking -->
#### `test_profanity_flagged_not_blocking`

- **Mục đích.** (suy từ tên) Kiểm chứng: profanity flagged not blocking.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `understand_prompt`, `_client`, `_reply`
- **Khẳng định (tự động dò, 1).** `r.profanity_found and r.intent == 'schedule_task'`
- **Vị trí.** [sourceCode/BE/tests/test_p2_ai.py:144](../../../sourceCode/BE/tests/test_p2_ai.py#L144)

<a id="sourcecode-be-tests-test_p2_ai-py-test_unknown_log_category_rejected"></a>
<!-- def: sourceCode/BE/tests/test_p2_ai.py::test_unknown_log_category_rejected -->
#### `test_unknown_log_category_rejected`

- **Mục đích.** (suy từ tên) Kiểm chứng: unknown log category rejected.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `raises`, `log_ai_failure`
- **Vị trí.** [sourceCode/BE/tests/test_p2_ai.py:150](../../../sourceCode/BE/tests/test_p2_ai.py#L150)

<a id="sourcecode-be-tests-test_p2_ai-py-test_eval_dataset_rules_quality"></a>
<!-- def: sourceCode/BE/tests/test_p2_ai.py::test_eval_dataset_rules_quality -->
#### `test_eval_dataset_rules_quality`

- **Mục đích.** (suy từ tên) Kiểm chứng: eval dataset rules quality.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `evaluate`
- **Khẳng định (tự động dò, 1).** `s['bad_dates'] == 0 and s['duration_acc_pct'] >= 95 and (s['intent_acc_pct'] >= 95)`
- **Vị trí.** [sourceCode/BE/tests/test_p2_ai.py:155](../../../sourceCode/BE/tests/test_p2_ai.py#L155)

<a id="sourcecode-be-tests-test_p2_ai-py-test_broker_is_fifo_and_serial"></a>
<!-- def: sourceCode/BE/tests/test_p2_ai.py::test_broker_is_fifo_and_serial -->
#### `test_broker_is_fifo_and_serial`

- **Mục đích.** (suy từ tên) Kiểm chứng: broker is fifo and serial.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `InferenceBroker`, `Event`, `max`, `wait`, `append`, `Thread`, `run`, `job`, `start`, `sleep` …
- **Khẳng định (tự động dò, 2).** `broker.depth == 5`; `order == [0, 1, 2, 3, 4] and peak[0] == 1 and (broker.depth == 0)`
- **Vị trí.** [sourceCode/BE/tests/test_p2_ai.py:163](../../../sourceCode/BE/tests/test_p2_ai.py#L163)

<a id="sourcecode-be-tests-test_p2_ai-py-test_broker_is_fifo_and_serial-job"></a>
<!-- def: sourceCode/BE/tests/test_p2_ai.py::test_broker_is_fifo_and_serial.job -->
#### `test_broker_is_fifo_and_serial.job`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: job.
- **Input/Output (tự động dò).** Vào: `i`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `max`, `wait`, `append`
- **Vị trí.** [sourceCode/BE/tests/test_p2_ai.py:167](../../../sourceCode/BE/tests/test_p2_ai.py#L167)

<a id="sourcecode-be-tests-test_p2_ai-py-test_broker_is_fifo_and_serial-job-fn"></a>
<!-- def: sourceCode/BE/tests/test_p2_ai.py::test_broker_is_fifo_and_serial.job.fn -->
#### `test_broker_is_fifo_and_serial.job.fn`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: fn.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `max`, `wait`, `append`
- **Vị trí.** [sourceCode/BE/tests/test_p2_ai.py:168](../../../sourceCode/BE/tests/test_p2_ai.py#L168)

<a id="sourcecode-be-tests-test_p2_ai-py-test_broker_wait_timeout_and_records"></a>
<!-- def: sourceCode/BE/tests/test_p2_ai.py::test_broker_wait_timeout_and_records -->
#### `test_broker_wait_timeout_and_records`

- **Mục đích.** (suy từ tên) Kiểm chứng: broker wait timeout and records.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `InferenceBroker`, `Event`, `Thread`, `run`, `wait`, `start`, `sleep`, `raises`, `join`
- **Khẳng định (tự động dò, 2).** `[r['status'].value for r in rec] == ['TIMEOUT', 'COMPLETED']`; `broker.depth == 0`
- **Vị trí.** [sourceCode/BE/tests/test_p2_ai.py:190](../../../sourceCode/BE/tests/test_p2_ai.py#L190)

<a id="sourcecode-be-tests-test_p2_ai-py-test_telemetry_sample_and_collector"></a>
<!-- def: sourceCode/BE/tests/test_p2_ai.py::test_telemetry_sample_and_collector -->
#### `test_telemetry_sample_and_collector`

- **Mục đích.** (suy từ tên) Kiểm chứng: telemetry sample and collector.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `record_latency_ms`, `collect_sample`, `TelemetryCollector`, `append`, `start`, `sleep`, `stop`
- **Khẳng định (tự động dò, 3).** `{'queue_depth', 'nlu_latency_p50_ms', 'nlu_latency_p95_ms'} <= names`; `len(calls) >= 2`; `off._thread is None`
- **Vị trí.** [sourceCode/BE/tests/test_p2_ai.py:206](../../../sourceCode/BE/tests/test_p2_ai.py#L206)

<a id="sourcecode-be-tests-test_p2_ai-py-test_chunking_keeps_rows_whole"></a>
<!-- def: sourceCode/BE/tests/test_p2_ai.py::test_chunking_keeps_rows_whole -->
#### `test_chunking_keeps_rows_whole`

- **Mục đích.** (suy từ tên) Kiểm chứng: chunking keeps rows whole.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `chunk_text`, `all`, `splitlines`
- **Khẳng định (tự động dò, 2).** `len(chunks) > 1 and all((len(c) <= 130 for c in chunks))`; `all((line in TIMETABLE for c in chunks for line in c.splitlines()))`
- **Vị trí.** [sourceCode/BE/tests/test_p2_ai.py:230](../../../sourceCode/BE/tests/test_p2_ai.py#L230)

<a id="sourcecode-be-tests-test_p2_ai-py-test_embedding_ignores_diacritics_and_ranks"></a>
<!-- def: sourceCode/BE/tests/test_p2_ai.py::test_embedding_ignores_diacritics_and_ranks -->
#### `test_embedding_ignores_diacritics_and_ranks`

- **Mục đích.** (suy từ tên) Kiểm chứng: embedding ignores diacritics and ranks.
- **Input/Output (tự động dò).** Vào: `tmp_path`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `embed`, `VectorIndex`, `replace_source`, `search`
- **Khẳng định (tự động dò, 2).** `rag.embed('đồ án') == rag.embed('do an')`; `'Giải tích' in idx.search('giai tich phong E202', 1)[0].text`
- **Vị trí.** [sourceCode/BE/tests/test_p2_ai.py:236](../../../sourceCode/BE/tests/test_p2_ai.py#L236)

<a id="sourcecode-be-tests-test_p2_ai-py-test_index_encrypted_isolated_and_replaced"></a>
<!-- def: sourceCode/BE/tests/test_p2_ai.py::test_index_encrypted_isolated_and_replaced -->
#### `test_index_encrypted_isolated_and_replaced`

- **Mục đích.** (suy từ tên) Kiểm chứng: index encrypted isolated and replaced.
- **Input/Output (tự động dò).** Vào: `tmp_path`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `VectorIndex`, `replace_source`, `read_bytes`
- **Khẳng định (tự động dò, 3).** `b'secret' not in a.path.read_bytes()`; `len(rag.VectorIndex(2, tmp_path)) == 0`; `len(rag.VectorIndex(1, tmp_path)) == 2`
- **Vị trí.** [sourceCode/BE/tests/test_p2_ai.py:243](../../../sourceCode/BE/tests/test_p2_ai.py#L243)

<a id="sourcecode-be-tests-test_p2_ai-py-test_ingest_text_file_and_failures"></a>
<!-- def: sourceCode/BE/tests/test_p2_ai.py::test_ingest_text_file_and_failures -->
#### `test_ingest_text_file_and_failures`

- **Mục đích.** (suy từ tên) Kiểm chứng: ingest text file and failures.
- **Input/Output (tự động dò).** Vào: `tmp_path`, `_isolate_logs`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ingest_file`, `encode`, `retrieve`, `loads`, `read_text`, `splitlines`, `raises`
- **Khẳng định (tự động dò, 4).** `rag.ingest_file(5, TIMETABLE.encode(), 'tt.csv', tmp_path) >= 1`; `rag.retrieve(5, 'giai tich', 2, tmp_path)`; `rag.retrieve(5, 'zzzzzz qqqqq', 1, tmp_path) == []`
- **Vị trí.** [sourceCode/BE/tests/test_p2_ai.py:252](../../../sourceCode/BE/tests/test_p2_ai.py#L252)

<a id="sourcecode-be-tests-test_privacy_nlu-py"></a>
<!-- file: sourceCode/BE/tests/test_privacy_nlu.py -->
## `sourceCode/BE/tests/test_privacy_nlu.py`

Redaction, endpoint riêng tư, cấu hình LLM, OAuth, NLU.

- **File:** [sourceCode/BE/tests/test_privacy_nlu.py](../../../sourceCode/BE/tests/test_privacy_nlu.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/services/nlu.py`, `sourceCode/BE/services/privacy.py`, `sourceCode/BE/routers/oauth.py`, `sourceCode/BE/services/llm_config.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="sourcecode-be-tests-test_privacy_nlu-py-_client"></a>
<!-- def: sourceCode/BE/tests/test_privacy_nlu.py::_client -->
#### `_client`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: client.
- **Input/Output (tự động dò).** Vào: `handler`. Ra: `httpx.Client`.
- **Lời gọi theo thứ tự (tự động dò).** `Client`, `MockTransport`
- **Vị trí.** [sourceCode/BE/tests/test_privacy_nlu.py:17](../../../sourceCode/BE/tests/test_privacy_nlu.py#L17)

<a id="sourcecode-be-tests-test_privacy_nlu-py-_llm_reply"></a>
<!-- def: sourceCode/BE/tests/test_privacy_nlu.py::_llm_reply -->
#### `_llm_reply`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: llm reply.
- **Input/Output (tự động dò).** Vào: `obj_or_text`. Ra: `httpx.Response`.
- **Lời gọi theo thứ tự (tự động dò).** `dumps`, `Response`
- **Vị trí.** [sourceCode/BE/tests/test_privacy_nlu.py:21](../../../sourceCode/BE/tests/test_privacy_nlu.py#L21)

<a id="sourcecode-be-tests-test_privacy_nlu-py-test_sanitize_redacts_pii_and_control_chars"></a>
<!-- def: sourceCode/BE/tests/test_privacy_nlu.py::test_sanitize_redacts_pii_and_control_chars -->
#### `test_sanitize_redacts_pii_and_control_chars`

- **Mục đích.** (suy từ tên) Kiểm chứng: sanitize redacts pii and control chars.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `sanitize_prompt`
- **Khẳng định (tự động dò, 4).** `'[phone]' in out and '[email]' in out and ('[url]' in out)`; `'[id]' in out and '[card]' in out and ('[secret]' in out)`; `'079201001234' not in out and '4111' not in out and ('secretToken12345678' not in out)`
- **Vị trí.** [sourceCode/BE/tests/test_privacy_nlu.py:26](../../../sourceCode/BE/tests/test_privacy_nlu.py#L26)

<a id="sourcecode-be-tests-test_privacy_nlu-py-test_sanitize_truncates"></a>
<!-- def: sourceCode/BE/tests/test_privacy_nlu.py::test_sanitize_truncates -->
#### `test_sanitize_truncates`

- **Mục đích.** (suy từ tên) Kiểm chứng: sanitize truncates.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `sanitize_prompt`
- **Khẳng định (tự động dò, 1).** `len(sanitize_prompt('a' * 5000)) == 500`
- **Vị trí.** [sourceCode/BE/tests/test_privacy_nlu.py:36](../../../sourceCode/BE/tests/test_privacy_nlu.py#L36)

<a id="sourcecode-be-tests-test_privacy_nlu-py-test_private_endpoint"></a>
<!-- def: sourceCode/BE/tests/test_privacy_nlu.py::test_private_endpoint -->
#### `test_private_endpoint`

- **Mục đích.** (suy từ tên) Kiểm chứng: private endpoint.
- **Input/Output (tự động dò).** Vào: `url`, `ok`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `is_private_endpoint`
- **Khẳng định (tự động dò, 1).** `is_private_endpoint(url) is ok`
- **Vị trí.** [sourceCode/BE/tests/test_privacy_nlu.py:45](../../../sourceCode/BE/tests/test_privacy_nlu.py#L45)

<a id="sourcecode-be-tests-test_privacy_nlu-py-test_encrypt_roundtrip_and_tamper"></a>
<!-- def: sourceCode/BE/tests/test_privacy_nlu.py::test_encrypt_roundtrip_and_tamper -->
#### `test_encrypt_roundtrip_and_tamper`

- **Mục đích.** (suy từ tên) Kiểm chứng: encrypt roundtrip and tamper.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `encrypt_text`, `decrypt_text`
- **Khẳng định (tự động dò, 2).** `token != 'xếp lịch học' and decrypt_text(token) == 'xếp lịch học'`; `decrypt_text(token[:-4] + 'AAAA') is None`
- **Vị trí.** [sourceCode/BE/tests/test_privacy_nlu.py:49](../../../sourceCode/BE/tests/test_privacy_nlu.py#L49)

<a id="sourcecode-be-tests-test_privacy_nlu-py-test_rules_extract_duration_and_avoid_evening"></a>
<!-- def: sourceCode/BE/tests/test_privacy_nlu.py::test_rules_extract_duration_and_avoid_evening -->
#### `test_rules_extract_duration_and_avoid_evening`

- **Mục đích.** (suy từ tên) Kiểm chứng: rules extract duration and avoid evening.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `rule_based_understand`
- **Khẳng định (tự động dò, 3).** `r.intent == 'schedule_task' and r.duration_minutes == 180`; `r.avoid_time_of_day == 'evening' and r.preferred_time_of_day is None`; `r.date_hint == 'tuần này' and 'đồ án' in r.title`
- **Vị trí.** [sourceCode/BE/tests/test_privacy_nlu.py:55](../../../sourceCode/BE/tests/test_privacy_nlu.py#L55)

<a id="sourcecode-be-tests-test_privacy_nlu-py-test_rules_decimal_and_minutes"></a>
<!-- def: sourceCode/BE/tests/test_privacy_nlu.py::test_rules_decimal_and_minutes -->
#### `test_rules_decimal_and_minutes`

- **Mục đích.** (suy từ tên) Kiểm chứng: rules decimal and minutes.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `extract_duration_minutes`
- **Khẳng định (tự động dò, 3).** `nlu.extract_duration_minutes('1,5 tiếng') == 90`; `nlu.extract_duration_minutes('45 phút') == 45`; `nlu.extract_duration_minutes('100 giờ') is None`
- **Vị trí.** [sourceCode/BE/tests/test_privacy_nlu.py:62](../../../sourceCode/BE/tests/test_privacy_nlu.py#L62)

<a id="sourcecode-be-tests-test_privacy_nlu-py-test_llm_happy_path_and_duration_guard"></a>
<!-- def: sourceCode/BE/tests/test_privacy_nlu.py::test_llm_happy_path_and_duration_guard -->
#### `test_llm_happy_path_and_duration_guard`

- **Mục đích.** (suy từ tên) Kiểm chứng: llm happy path and duration guard.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `understand_prompt`, `_client`, `_llm_reply`
- **Khẳng định (tự động dò, 1).** `r.source == 'llm' and (not r.fallback_mode) and (r.duration_minutes == 120)`
- **Vị trí.** [sourceCode/BE/tests/test_privacy_nlu.py:68](../../../sourceCode/BE/tests/test_privacy_nlu.py#L68)

<a id="sourcecode-be-tests-test_privacy_nlu-py-test_llm_invented_duration_dropped"></a>
<!-- def: sourceCode/BE/tests/test_privacy_nlu.py::test_llm_invented_duration_dropped -->
#### `test_llm_invented_duration_dropped`

- **Mục đích.** (suy từ tên) Kiểm chứng: llm invented duration dropped.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `understand_prompt`, `_client`, `_llm_reply`
- **Khẳng định (tự động dò, 1).** `r.duration_minutes is None`
- **Vị trí.** [sourceCode/BE/tests/test_privacy_nlu.py:75](../../../sourceCode/BE/tests/test_privacy_nlu.py#L75)

<a id="sourcecode-be-tests-test_privacy_nlu-py-test_malformed_json_retries_then_falls_back"></a>
<!-- def: sourceCode/BE/tests/test_privacy_nlu.py::test_malformed_json_retries_then_falls_back -->
#### `test_malformed_json_retries_then_falls_back`

- **Mục đích.** (suy từ tên) Kiểm chứng: malformed json retries then falls back.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `append`, `_llm_reply`, `understand_prompt`, `_client`
- **Khẳng định (tự động dò, 1).** `len(calls) == 2 and r.fallback_mode and (r.source == 'rules') and (r.duration_minutes == 120)`
- **Vị trí.** [sourceCode/BE/tests/test_privacy_nlu.py:81](../../../sourceCode/BE/tests/test_privacy_nlu.py#L81)

<a id="sourcecode-be-tests-test_privacy_nlu-py-test_malformed_json_retries_then_falls_back-handler"></a>
<!-- def: sourceCode/BE/tests/test_privacy_nlu.py::test_malformed_json_retries_then_falls_back.handler -->
#### `test_malformed_json_retries_then_falls_back.handler`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: handler.
- **Input/Output (tự động dò).** Vào: `req`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `append`, `_llm_reply`
- **Vị trí.** [sourceCode/BE/tests/test_privacy_nlu.py:83](../../../sourceCode/BE/tests/test_privacy_nlu.py#L83)

<a id="sourcecode-be-tests-test_privacy_nlu-py-test_retry_recovers_on_second_attempt"></a>
<!-- def: sourceCode/BE/tests/test_privacy_nlu.py::test_retry_recovers_on_second_attempt -->
#### `test_retry_recovers_on_second_attempt`

- **Mục đích.** (suy từ tên) Kiểm chứng: retry recovers on second attempt.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `iter`, `dumps`, `understand_prompt`, `_client`, `_llm_reply`, `next`
- **Khẳng định (tự động dò, 1).** `r.source == 'llm' and r.duration_minutes == 30`
- **Vị trí.** [sourceCode/BE/tests/test_privacy_nlu.py:90](../../../sourceCode/BE/tests/test_privacy_nlu.py#L90)

<a id="sourcecode-be-tests-test_privacy_nlu-py-test_timeout_and_crash_fall_back"></a>
<!-- def: sourceCode/BE/tests/test_privacy_nlu.py::test_timeout_and_crash_fall_back -->
#### `test_timeout_and_crash_fall_back`

- **Mục đích.** (suy từ tên) Kiểm chứng: timeout and crash fall back.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ReadTimeout`, `ConnectError`, `understand_prompt`, `_client`
- **Khẳng định (tự động dò, 2).** `nlu.understand_prompt('xếp 2 tiếng học', NOW, client=_client(timeout)).fallback_mode`; `nlu.understand_prompt('xếp 2 tiếng học', NOW, client=_client(refused)).fallback_mode`
- **Vị trí.** [sourceCode/BE/tests/test_privacy_nlu.py:96](../../../sourceCode/BE/tests/test_privacy_nlu.py#L96)

<a id="sourcecode-be-tests-test_privacy_nlu-py-test_timeout_and_crash_fall_back-timeout"></a>
<!-- def: sourceCode/BE/tests/test_privacy_nlu.py::test_timeout_and_crash_fall_back.timeout -->
#### `test_timeout_and_crash_fall_back.timeout`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: timeout.
- **Input/Output (tự động dò).** Vào: `req`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ReadTimeout`
- **Vị trí.** [sourceCode/BE/tests/test_privacy_nlu.py:97](../../../sourceCode/BE/tests/test_privacy_nlu.py#L97)

<a id="sourcecode-be-tests-test_privacy_nlu-py-test_timeout_and_crash_fall_back-refused"></a>
<!-- def: sourceCode/BE/tests/test_privacy_nlu.py::test_timeout_and_crash_fall_back.refused -->
#### `test_timeout_and_crash_fall_back.refused`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: refused.
- **Input/Output (tự động dò).** Vào: `req`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ConnectError`
- **Vị trí.** [sourceCode/BE/tests/test_privacy_nlu.py:98](../../../sourceCode/BE/tests/test_privacy_nlu.py#L98)

<a id="sourcecode-be-tests-test_privacy_nlu-py-test_5xx_falls_back"></a>
<!-- def: sourceCode/BE/tests/test_privacy_nlu.py::test_5xx_falls_back -->
#### `test_5xx_falls_back`

- **Mục đích.** (suy từ tên) Kiểm chứng: 5xx falls back.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `understand_prompt`, `_client`, `Response`
- **Khẳng định (tự động dò, 1).** `r.fallback_mode and r.duration_minutes == 120`
- **Vị trí.** [sourceCode/BE/tests/test_privacy_nlu.py:103](../../../sourceCode/BE/tests/test_privacy_nlu.py#L103)

<a id="sourcecode-be-tests-test_privacy_nlu-py-test_naive_now_rejected"></a>
<!-- def: sourceCode/BE/tests/test_privacy_nlu.py::test_naive_now_rejected -->
#### `test_naive_now_rejected`

- **Mục đích.** (suy từ tên) Kiểm chứng: naive now rejected.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `raises`, `understand_prompt`, `datetime`
- **Vị trí.** [sourceCode/BE/tests/test_privacy_nlu.py:108](../../../sourceCode/BE/tests/test_privacy_nlu.py#L108)

<a id="sourcecode-be-tests-test_privacy_nlu-py-test_private_endpoint_allowlist_and_tailscale"></a>
<!-- def: sourceCode/BE/tests/test_privacy_nlu.py::test_private_endpoint_allowlist_and_tailscale -->
#### `test_private_endpoint_allowlist_and_tailscale`

- **Mục đích.** (suy từ tên) Kiểm chứng: private endpoint allowlist and tailscale.
- **Input/Output (tự động dò).** Vào: `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `is_private_endpoint`, `setenv`
- **Khẳng định (tự động dò, 5).** `is_private_endpoint('http://<IP>:8000/v1')`; `not is_private_endpoint('http://<IP>:8000/v1')`; `is_private_endpoint('http://<IP>:8000/v1')`
- **Vị trí.** [sourceCode/BE/tests/test_privacy_nlu.py:113](../../../sourceCode/BE/tests/test_privacy_nlu.py#L113)

<a id="sourcecode-be-tests-test_privacy_nlu-py-test_rules_explicit_duration_without_xep"></a>
<!-- def: sourceCode/BE/tests/test_privacy_nlu.py::test_rules_explicit_duration_without_xep -->
#### `test_rules_explicit_duration_without_xep`

- **Mục đích.** (suy từ tên) Kiểm chứng: rules explicit duration without xep.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `rule_based_understand`
- **Khẳng định (tự động dò, 2).** `r.intent == 'schedule_task' and r.duration_minutes == 120`; `bare.intent == 'unknown'`
- **Vị trí.** [sourceCode/BE/tests/test_privacy_nlu.py:123](../../../sourceCode/BE/tests/test_privacy_nlu.py#L123)

<a id="sourcecode-be-tests-test_privacy_nlu-py-test_healthy_llm_unknown_never_triggers_busy_fallback"></a>
<!-- def: sourceCode/BE/tests/test_privacy_nlu.py::test_healthy_llm_unknown_never_triggers_busy_fallback -->
#### `test_healthy_llm_unknown_never_triggers_busy_fallback`

- **Mục đích.** (suy từ tên) Kiểm chứng: healthy llm unknown never triggers busy fallback.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_client`, `_llm_reply`, `understand_prompt`
- **Khẳng định (tự động dò, 3).** `not r.fallback_mode and r.source == 'llm'`; `r.needs_clarification and r.duration_minutes is not None and (r.title is None)`; `not r.fallback_mode and r.source == 'llm' and (r.intent == 'unknown')`
- **Vị trí.** [sourceCode/BE/tests/test_privacy_nlu.py:131](../../../sourceCode/BE/tests/test_privacy_nlu.py#L131)

<a id="sourcecode-be-tests-test_privacy_nlu-py-test_half_hour_ruoi_duration_and_title"></a>
<!-- def: sourceCode/BE/tests/test_privacy_nlu.py::test_half_hour_ruoi_duration_and_title -->
#### `test_half_hour_ruoi_duration_and_title`

- **Mục đích.** (suy từ tên) Kiểm chứng: half hour ruoi duration and title.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `rule_based_understand`
- **Khẳng định (tự động dò, 1).** `r.duration_minutes == 150 and r.title is None`
- **Vị trí.** [sourceCode/BE/tests/test_privacy_nlu.py:144](../../../sourceCode/BE/tests/test_privacy_nlu.py#L144)

<a id="sourcecode-be-tests-test_privacy_nlu-py-test_clock_range_vs_duration_range_disambiguation"></a>
<!-- def: sourceCode/BE/tests/test_privacy_nlu.py::test_clock_range_vs_duration_range_disambiguation -->
#### `test_clock_range_vs_duration_range_disambiguation`

- **Mục đích.** (suy từ tên) Kiểm chứng: clock range vs duration range disambiguation.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `rule_based_understand`, `parse_clock_window`
- **Khẳng định (tự động dò, 8).** `r_clock.intent == 'schedule_task'`; `r_clock.duration_minutes == 60`; `nlu.parse_clock_window(clock_prompt) == (17 * 60, 18 * 60)`
- **Vị trí.** [sourceCode/BE/tests/test_privacy_nlu.py:149](../../../sourceCode/BE/tests/test_privacy_nlu.py#L149)

<a id="sourcecode-be-tests-test_privacy_nlu-py-test_long_prompt_header_auth_and_oauth_email_masking"></a>
<!-- def: sourceCode/BE/tests/test_privacy_nlu.py::test_long_prompt_header_auth_and_oauth_email_masking -->
#### `test_long_prompt_header_auth_and_oauth_email_masking`

- **Mục đích.** (suy từ tên) Kiểm chứng: long prompt header auth and oauth email masking.
- **Input/Output (tự động dò).** Vào: `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `setenv`, `build_llm_headers`, `loads`, `get`, `_llm_reply`, `understand_prompt`, `_client`, `Response`, `Request`, `setattr` …
- **Khẳng định (tự động dò, 5).** `build_llm_headers() == {'Authorization': 'Bearer unit-test-vllm-secret'}`; `req.headers.get('authorization') == 'Bearer unit-test-vllm-secret'`; `len(long_prompt) > 700`
- **Vị trí.** [sourceCode/BE/tests/test_privacy_nlu.py:170](../../../sourceCode/BE/tests/test_privacy_nlu.py#L170)

<a id="sourcecode-be-tests-test_privacy_nlu-py-test_long_prompt_header_auth_and_oauth_email_masking-capture_handler"></a>
<!-- def: sourceCode/BE/tests/test_privacy_nlu.py::test_long_prompt_header_auth_and_oauth_email_masking.capture_handler -->
#### `test_long_prompt_header_auth_and_oauth_email_masking.capture_handler`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: capture handler.
- **Input/Output (tự động dò).** Vào: `req` (`httpx.Request`). Ra: `httpx.Response`.
- **Lời gọi theo thứ tự (tự động dò).** `loads`, `get`, `_llm_reply`
- **Khẳng định (tự động dò, 1).** `req.headers.get('authorization') == 'Bearer unit-test-vllm-secret'`
- **Vị trí.** [sourceCode/BE/tests/test_privacy_nlu.py:181](../../../sourceCode/BE/tests/test_privacy_nlu.py#L181)

<a id="sourcecode-be-tests-test_privacy_nlu-py-test_long_prompt_header_auth_and_oauth_email_masking-_mockoauthclient"></a>
<!-- def: sourceCode/BE/tests/test_privacy_nlu.py::test_long_prompt_header_auth_and_oauth_email_masking._MockOAuthClient -->
#### `test_long_prompt_header_auth_and_oauth_email_masking._MockOAuthClient`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `_MockOAuthClient`.
- **Input/Output (tự động dò).** Method: `__init__`, `__enter__`, `__exit__`, `post`, `get`.
- **Vị trí.** [sourceCode/BE/tests/test_privacy_nlu.py:197](../../../sourceCode/BE/tests/test_privacy_nlu.py#L197)

<a id="sourcecode-be-tests-test_privacy_nlu-py-test_long_prompt_header_auth_and_oauth_email_masking-_mockoauthclient-__init__"></a>
<!-- def: sourceCode/BE/tests/test_privacy_nlu.py::test_long_prompt_header_auth_and_oauth_email_masking._MockOAuthClient.__init__ -->
#### `test_long_prompt_header_auth_and_oauth_email_masking._MockOAuthClient.__init__`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: init.
- **Input/Output (tự động dò).** Vào: `a`, `kw`. Ra: không trả giá trị (tác dụng phụ).
- **Vị trí.** [sourceCode/BE/tests/test_privacy_nlu.py:198](../../../sourceCode/BE/tests/test_privacy_nlu.py#L198)

<a id="sourcecode-be-tests-test_privacy_nlu-py-test_long_prompt_header_auth_and_oauth_email_masking-_mockoauthclient-__enter__"></a>
<!-- def: sourceCode/BE/tests/test_privacy_nlu.py::test_long_prompt_header_auth_and_oauth_email_masking._MockOAuthClient.__enter__ -->
#### `test_long_prompt_header_auth_and_oauth_email_masking._MockOAuthClient.__enter__`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: enter.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Vị trí.** [sourceCode/BE/tests/test_privacy_nlu.py:201](../../../sourceCode/BE/tests/test_privacy_nlu.py#L201)

<a id="sourcecode-be-tests-test_privacy_nlu-py-test_long_prompt_header_auth_and_oauth_email_masking-_mockoauthclient-__exit__"></a>
<!-- def: sourceCode/BE/tests/test_privacy_nlu.py::test_long_prompt_header_auth_and_oauth_email_masking._MockOAuthClient.__exit__ -->
#### `test_long_prompt_header_auth_and_oauth_email_masking._MockOAuthClient.__exit__`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: exit.
- **Input/Output (tự động dò).** Vào: `a`. Ra: có trả giá trị (không khai báo kiểu).
- **Vị trí.** [sourceCode/BE/tests/test_privacy_nlu.py:204](../../../sourceCode/BE/tests/test_privacy_nlu.py#L204)

<a id="sourcecode-be-tests-test_privacy_nlu-py-test_long_prompt_header_auth_and_oauth_email_masking-_mockoauthclient-post"></a>
<!-- def: sourceCode/BE/tests/test_privacy_nlu.py::test_long_prompt_header_auth_and_oauth_email_masking._MockOAuthClient.post -->
#### `test_long_prompt_header_auth_and_oauth_email_masking._MockOAuthClient.post`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: post.
- **Input/Output (tự động dò).** Vào: `a`, `kw`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `Response`, `Request`
- **Vị trí.** [sourceCode/BE/tests/test_privacy_nlu.py:207](../../../sourceCode/BE/tests/test_privacy_nlu.py#L207)

<a id="sourcecode-be-tests-test_privacy_nlu-py-test_long_prompt_header_auth_and_oauth_email_masking-_mockoauthclient-get"></a>
<!-- def: sourceCode/BE/tests/test_privacy_nlu.py::test_long_prompt_header_auth_and_oauth_email_masking._MockOAuthClient.get -->
#### `test_long_prompt_header_auth_and_oauth_email_masking._MockOAuthClient.get`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: get.
- **Input/Output (tự động dò).** Vào: `a`, `kw`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `Response`, `Request`
- **Vị trí.** [sourceCode/BE/tests/test_privacy_nlu.py:210](../../../sourceCode/BE/tests/test_privacy_nlu.py#L210)

<a id="sourcecode-be-tests-test_privacy_nlu-py-test_finalize_literal_text_guards_prevent_hallucinations"></a>
<!-- def: sourceCode/BE/tests/test_privacy_nlu.py::test_finalize_literal_text_guards_prevent_hallucinations -->
#### `test_finalize_literal_text_guards_prevent_hallucinations`

- **Mục đích.** (suy từ tên) Kiểm chứng: finalize literal text guards prevent hallucinations.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `NluResult`, `_finalize`, `understand_prompt`, `_client`, `_llm_reply`, `lower`
- **Khẳng định (tự động dò, 13).** `res_kept.date_hint == 'thứ sáu'`; `r_sub.date_hint is None and r_sub.date_assumed is True`; `r_tod.date_hint is None or r_tod.date_hint.lower() != 'morning'`
- **Vị trí.** [sourceCode/BE/tests/test_privacy_nlu.py:222](../../../sourceCode/BE/tests/test_privacy_nlu.py#L222)

<a id="sourcecode-be-tests-test_validator-py"></a>
<!-- file: sourceCode/BE/tests/test_validator.py -->
## `sourceCode/BE/tests/test_validator.py`

Ràng buộc cứng, gom xung đột theo chuỗi, commit/re-import.

- **File:** [sourceCode/BE/tests/test_validator.py](../../../sourceCode/BE/tests/test_validator.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/services/validator.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="sourcecode-be-tests-test_validator-py-_unique_username"></a>
<!-- def: sourceCode/BE/tests/test_validator.py::_unique_username -->
#### `_unique_username`

- **Mục đích.** (docstring) input: prefix (str) identifying the test scenario. core logic: append an 8-char uuid suffix so usernames never collide. output: str unique username safe for repeated test executions. typical flow: prefix='khoi_validator' -> 'khoi_validator_a1b2c3d4'.
- **Input/Output (tự động dò).** Vào: `prefix` (`str`). Ra: `str`.
- **Lời gọi theo thứ tự (tự động dò).** `uuid4`
- **Vị trí.** [sourceCode/BE/tests/test_validator.py:29](../../../sourceCode/BE/tests/test_validator.py#L29)

<a id="sourcecode-be-tests-test_validator-py-_register_and_get_headers"></a>
<!-- def: sourceCode/BE/tests/test_validator.py::_register_and_get_headers -->
#### `_register_and_get_headers`

- **Mục đích.** (docstring) input: client (TestClient) and Vietnamese utf8mb4 display_name (str). core logic: call POST /api/v1/auth/register and build HTTP Authorization Bearer header dict. output: tuple of (user_id, username, auth_headers_dict). typical flow: generate unique username -> POST /register (201) -> return (id, us
- **Input/Output (tự động dò).** Vào: `client` (`TestClient`), `display_name` (`str`). Ra: `tuple[int, str, dict[str, str]]`.
- **Lời gọi theo thứ tự (tự động dò).** `_unique_username`, `post`, `json`
- **Khẳng định (tự động dò, 1).** `res.status_code == 201`
- **Vị trí.** [sourceCode/BE/tests/test_validator.py:39](../../../sourceCode/BE/tests/test_validator.py#L39)

<a id="sourcecode-be-tests-test_validator-py-test_check_hard_conflict_boundary_cases"></a>
<!-- def: sourceCode/BE/tests/test_validator.py::test_check_hard_conflict_boundary_cases -->
#### `test_check_hard_conflict_boundary_cases`

- **Mục đích.** (docstring) input: candidate TimeSlot and domain events (hard CLASS, soft TASK, 0-min DEADLINE). core logic: verify overlap triggers only on is_hard=True & blocks_availability=True intervals. output: assertions proving zero false positives on soft tasks, deadlines, and touching boundaries. typical flow: test in
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `None`.
- **Lời gọi theo thứ tự (tự động dò).** `EventDomain`, `datetime`, `TimeSlot`, `check_hard_conflict`
- **Khẳng định (tự động dò, 2).** `len(hits) == 1 and hits[0].id == 1`; `check_hard_conflict(touching_and_soft_slot, existing) == []`
- **Vị trí.** [sourceCode/BE/tests/test_validator.py:63](../../../sourceCode/BE/tests/test_validator.py#L63)

<a id="sourcecode-be-tests-test_validator-py-test_detect_import_conflicts_series_grouping_and_api"></a>
<!-- def: sourceCode/BE/tests/test_validator.py::test_detect_import_conflicts_series_grouping_and_api -->
#### `test_detect_import_conflicts_series_grouping_and_api`

- **Mục đích.** (docstring) input: client (TestClient), db_session (Session), and two 15-week Monday rows + 1 Wednesday row. core logic: verify 15 weekly Monday collisions collapse into 1 ConflictCard both in service and HTTP API. output: assertions confirming 1 conflict card and 1 clean Wednesday row via /api/v1/ingestion/che
- **Input/Output (tự động dò).** Vào: `client` (`TestClient`), `db_session` (`Session`). Ra: `None`.
- **Lời gọi theo thứ tự (tự động dò).** `_register_and_get_headers`, `post`, `json`
- **Khẳng định (tự động dò, 5).** `res.status_code == 200`; `len(data['conflict_cards']) == 1`; `len(data['non_conflicting_rows']) == 1`
- **Vị trí.** [sourceCode/BE/tests/test_validator.py:118](../../../sourceCode/BE/tests/test_validator.py#L118)

<a id="sourcecode-be-tests-test_validator-py-test_commit_import_endpoint_and_safe_reimport_on_mysql"></a>
<!-- def: sourceCode/BE/tests/test_validator.py::test_commit_import_endpoint_and_safe_reimport_on_mysql -->
#### `test_commit_import_endpoint_and_safe_reimport_on_mysql`

- **Mục đích.** (docstring) input: client (TestClient) and db_session (Session) against real docker mysql 8.0. core logic: commit 3-week CLASS + EXAM + DEADLINE, add MANUAL task, then re-import with replace=True. output: assertions proving weekly expansion, +07:00 response, soft-delete of old imports, and survival of MANUAL ta
- **Input/Output (tự động dò).** Vào: `client` (`TestClient`), `db_session` (`Session`). Ra: `None`.
- **Lời gọi theo thứ tự (tự động dò).** `_register_and_get_headers`, `post`, `json`, `endswith`, `Event`, `to_db_utc`, `datetime`, `add`, `commit`, `all` …
- **Khẳng định (tự động dò, 9).** `commit_1.status_code == 200`; `body_1['created_count'] == 5`; `body_1['events'][0]['start_time'].endswith('+07:00')`
- **Vị trí.** [sourceCode/BE/tests/test_validator.py:182](../../../sourceCode/BE/tests/test_validator.py#L182)

<a id="sourcecode-be-tests-test_validator-py-test_smart_diff_partial_update_and_part_time_import"></a>
<!-- def: sourceCode/BE/tests/test_validator.py::test_smart_diff_partial_update_and_part_time_import -->
#### `test_smart_diff_partial_update_and_part_time_import`

- **Mục đích.** (docstring) input: 5 initial courses, a 2-course schedule update from week 3, a full 5-course re-import, and a part-time file. core logic: verify unchanged courses keep their exact DB Event IDs, past weeks survive, and part-time coexists. output: assertions confirming zero data loss and zero redundant DB row re
- **Input/Output (tự động dò).** Vào: `client` (`TestClient`), `db_session` (`Session`). Ra: `None`.
- **Lời gọi theo thứ tự (tự động dò).** `_register_and_get_headers`, `post`, `json`, `all`, `scalars`, `active_events_stmt`
- **Khẳng định (tự động dò, 9).** `res1.status_code == 200`; `res1.json()['created_count'] == 20`; `len(tdtt_ids_before) == 4`
- **Vị trí.** [sourceCode/BE/tests/test_validator.py:287](../../../sourceCode/BE/tests/test_validator.py#L287)

<a id="sourcecode-be-tests-test_validator-py-test_multi_interval_recurrence_biweekly_3weekly_and_monthly"></a>
<!-- def: sourceCode/BE/tests/test_validator.py::test_multi_interval_recurrence_biweekly_3weekly_and_monthly -->
#### `test_multi_interval_recurrence_biweekly_3weekly_and_monthly`

- **Mục đích.** (docstring) input: CLASS rows with '2 tuần/lần', '3 tuần/lần', and 'hàng tháng' recurrence markers. core logic: verify _iter_row_dates steps by 14 days, 21 days, and nth-weekday of each month. output: assertions confirming exact occurrence counts and weekday alignment.
- **Input/Output (tự động dò).** Vào: `client` (`TestClient`), `db_session` (`Session`). Ra: `None`.
- **Lời gọi theo thứ tự (tự động dò).** `_register_and_get_headers`, `post`, `json`
- **Khẳng định (tự động dò, 2).** `res.status_code == 200`; `body['created_count'] == 12`
- **Vị trí.** [sourceCode/BE/tests/test_validator.py:448](../../../sourceCode/BE/tests/test_validator.py#L448)

<a id="tests-bench_pure-py"></a>
<!-- file: tests/bench_pure.py -->
## `tests/bench_pure.py`

Benchmark hàm thuần (p50/p95/p99, số mũ tăng trưởng) cho free-slot, parser, crypto, normalizer, temporal, conflict. **Chạy:** trong `sourceCode/BE`: `..\..\.venv\Scripts\python.exe ..\..\tests\bench_pure.py --runs 100`. SLO: `find_free_slots` p95 < 200 ms trên 300 sự kiện. **Kiến thức:** warm-up, percentile, độ phức tạp thực nghiệm.

- **File:** [tests/bench_pure.py](../../../tests/bench_pure.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/services/normalizer.py`, `sourceCode/BE/services/parser.py`, `sourceCode/BE/services/privacy.py`, `sourceCode/BE/services/search_engine.py`, `sourceCode/BE/services/temporal.py`, `sourceCode/BE/services/validator.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-bench_pure-py-percentile"></a>
<!-- def: tests/bench_pure.py::percentile -->
#### `percentile`

- **Mục đích.** (docstring) nearest-rank percentile.
- **Input/Output (tự động dò).** Vào: `sorted_ms` (`list[float]`), `p` (`float`). Ra: `float`.
- **Lời gọi theo thứ tự (tự động dò).** `max`, `ceil`
- **Vị trí.** [tests/bench_pure.py:49](../../../tests/bench_pure.py#L49)

<a id="tests-bench_pure-py-measure"></a>
<!-- def: tests/bench_pure.py::measure -->
#### `measure`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: measure.
- **Input/Output (tự động dò).** Vào: `fn`, `runs` (`int`), `warmup` (`int`). Ra: `dict`.
- **Lời gọi theo thứ tự (tự động dò).** `fn`, `perf_counter_ns`, `append`, `sort`, `percentile`, `sum`
- **Vị trí.** [tests/bench_pure.py:55](../../../tests/bench_pure.py#L55)

<a id="tests-bench_pure-py-slope"></a>
<!-- def: tests/bench_pure.py::slope -->
#### `slope`

- **Mục đích.** (docstring) least-squares slope of log(p50) vs log(n).
- **Input/Output (tự động dò).** Vào: `points` (`list[tuple[int, float]]`). Ra: `float | None`.
- **Lời gọi theo thứ tự (tự động dò).** `log`, `max`, `sum`
- **Vị trí.** [tests/bench_pure.py:68](../../../tests/bench_pure.py#L68)

<a id="tests-bench_pure-py-hardware"></a>
<!-- def: tests/bench_pure.py::hardware -->
#### `hardware`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: hardware.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `dict`.
- **Lời gọi theo thứ tự (tự động dò).** `processor`, `run`, `split`, `strip`, `python_version`, `platform`, `cpu_count`
- **Vị trí.** [tests/bench_pure.py:78](../../../tests/bench_pure.py#L78)

<a id="tests-bench_pure-py-make_events"></a>
<!-- def: tests/bench_pure.py::make_events -->
#### `make_events`

- **Mục đích.** (docstring) n CLASS events, ~3 per day, so the density stays constant as n grows.
- **Input/Output (tự động dò).** Vào: `n` (`int`), `seed` (`int`). Ra: `tuple[list[EventDomain], datetime, datetime]`.
- **Lời gọi theo thứ tự (tự động dò).** `Random`, `max`, `timedelta`, `randrange`, `randint`, `choice`, `append`, `EventDomain`
- **Vị trí.** [tests/bench_pure.py:88](../../../tests/bench_pure.py#L88)

<a id="tests-bench_pure-py-make_csv"></a>
<!-- def: tests/bench_pure.py::make_csv -->
#### `make_csv`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: make csv.
- **Input/Output (tự động dò).** Vào: `n_rows` (`int`), `seed` (`int`). Ra: `str`.
- **Lời gọi theo thứ tự (tự động dò).** `Random`, `randint`, `choice`, `append`, `join`
- **Vị trí.** [tests/bench_pure.py:101](../../../tests/bench_pure.py#L101)

<a id="tests-bench_pure-py-make_prompt"></a>
<!-- def: tests/bench_pure.py::make_prompt -->
#### `make_prompt`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: make prompt.
- **Input/Output (tự động dò).** Vào: `n_chars` (`int`), `seed` (`int`). Ra: `str`.
- **Lời gọi theo thứ tự (tự động dò).** `Random`, `choice`
- **Vị trí.** [tests/bench_pure.py:114](../../../tests/bench_pure.py#L114)

<a id="tests-bench_pure-py-build_free_slots"></a>
<!-- def: tests/bench_pure.py::build_free_slots -->
#### `build_free_slots`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: build free slots.
- **Input/Output (tự động dò).** Vào: `n`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `make_events`, `find_free_slots`, `dtime`
- **Vị trí.** [tests/bench_pure.py:122](../../../tests/bench_pure.py#L122)

<a id="tests-bench_pure-py-build_normalizer"></a>
<!-- def: tests/bench_pure.py::build_normalizer -->
#### `build_normalizer`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: build normalizer.
- **Input/Output (tự động dò).** Vào: `n_chars`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `make_prompt`, `normalize_text`
- **Vị trí.** [tests/bench_pure.py:127](../../../tests/bench_pure.py#L127)

<a id="tests-bench_pure-py-build_temporal"></a>
<!-- def: tests/bench_pure.py::build_temporal -->
#### `build_temporal`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: build temporal.
- **Input/Output (tự động dò).** Vào: `n_calls`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `resolve_date_hint`
- **Vị trí.** [tests/bench_pure.py:135](../../../tests/bench_pure.py#L135)

<a id="tests-bench_pure-py-build_validator"></a>
<!-- def: tests/bench_pure.py::build_validator -->
#### `build_validator`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: build validator.
- **Input/Output (tự động dò).** Vào: `n_rows`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `parse_timetable_content`, `make_csv`, `make_events`, `max`, `detect_import_conflicts`
- **Vị trí.** [tests/bench_pure.py:139](../../../tests/bench_pure.py#L139)

<a id="tests-bench_pure-py-build_parser"></a>
<!-- def: tests/bench_pure.py::build_parser -->
#### `build_parser`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: build parser.
- **Input/Output (tự động dò).** Vào: `n_rows`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `make_csv`, `parse_timetable_content`
- **Vị trí.** [tests/bench_pure.py:145](../../../tests/bench_pure.py#L145)

<a id="tests-bench_pure-py-build_crypto_roundtrip"></a>
<!-- def: tests/bench_pure.py::build_crypto_roundtrip -->
#### `build_crypto_roundtrip`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: build crypto roundtrip.
- **Input/Output (tự động dò).** Vào: `n_bytes`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `decrypt_text`, `encrypt_text`
- **Vị trí.** [tests/bench_pure.py:150](../../../tests/bench_pure.py#L150)

<a id="tests-bench_pure-py-main"></a>
<!-- def: tests/bench_pure.py::main -->
#### `main`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: main.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `int`.
- **Lời gọi theo thứ tự (tự động dò).** `ArgumentParser`, `add_argument`, `parse_args`, `hardware`, `print`, `now`, `items`, `build`, `max`, `measure` …
- **Vị trí.** [tests/bench_pure.py:166](../../../tests/bench_pure.py#L166)

<a id="tests-conftest-py"></a>
<!-- file: tests/conftest.py -->
## `tests/conftest.py`

**Vai trò.** Fixture của bộ test hệ thống: đưa BE vào `sys.path`, trỏ file phiên FE vào thư mục tạm, mặc định SQLite trong bộ nhớ (hoặc `TEST_DATABASE_URL`), cô lập log/RAG, giả lập vLLM chết.

**Chạy:** từ gốc repo `python -m pytest tests -q`. **Cảnh báo:** với `TEST_DATABASE_URL`, bảng bị drop/tạo lại mỗi test: chỉ dùng schema nháp.

**Kiến thức:** fixture scope, `autouse`, `monkeypatch`, `tmp_path`, `dependency_overrides`, `httpx.MockTransport`, `StaticPool`.

- **File:** [tests/conftest.py](../../../tests/conftest.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/routers/reminders.py`, `sourceCode/BE/services/ai_logging.py`, `sourceCode/BE/services/nlu.py`, `sourceCode/BE/services/rag.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-conftest-py-_bigint_as_integer"></a>
<!-- def: tests/conftest.py::_bigint_as_integer -->
#### `_bigint_as_integer`

- **Mục đích.** Cho SQLite tự tăng khóa BigInteger.
- **Input/Output (tự động dò).** Vào: `type_`, `compiler`, `kw`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng.** Biên dịch thành INTEGER.
- **Lời gọi theo thứ tự (tự động dò).** `compiles`
- **Kiến thức.** Dialect compiler.
- **Lỗi thường gặp.** Hành vi SQLite khác MySQL.
- **Vị trí.** [tests/conftest.py:40](../../../tests/conftest.py#L40)

<a id="tests-conftest-py-_isolate_runtime_output"></a>
<!-- def: tests/conftest.py::_isolate_runtime_output -->
#### `_isolate_runtime_output`

- **Mục đích.** Chuyển log AI, audit nhắc, RAG vào thư mục tạm và làm vLLM "chết" mặc định.
- **Input/Output (tự động dò).** Vào: `tmp_path`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng.** `monkeypatch` thuộc tính module; transport ném `ConnectError`.
- **Lời gọi theo thứ tự (tự động dò).** `fixture`, `setattr`, `ConnectError`, `_REAL_HTTPX_CLIENT`, `MockTransport`
- **Kiến thức.** Autouse fixture.
- **Lỗi thường gặp.** Module giữ tham chiếu riêng sẽ không bị patch.
- **Vị trí.** [tests/conftest.py:45](../../../tests/conftest.py#L45)

<a id="tests-conftest-py-_isolate_runtime_output-_down"></a>
<!-- def: tests/conftest.py::_isolate_runtime_output._down -->
#### `_isolate_runtime_output._down`

- **Mục đích.** Giả lập lỗi kết nối.
- **Input/Output (tự động dò).** Vào: `request`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng.** Ném `httpx.ConnectError`.
- **Lời gọi theo thứ tự (tự động dò).** `ConnectError`
- **Kiến thức.** MockTransport handler.
- **Lỗi thường gặp.** Không đáng kể.
- **Vị trí.** [tests/conftest.py:56](../../../tests/conftest.py#L56)

<a id="tests-conftest-py-engine"></a>
<!-- def: tests/conftest.py::engine -->
#### `engine`

- **Mục đích.** Engine sạch cho mỗi test.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: generator.
- **Luồng.** drop_all, create_all, dispose.
- **Lời gọi theo thứ tự (tự động dò).** `fixture`, `getenv`, `strip`, `create_engine`, `replace`, `drop_all`, `create_all`, `dispose`
- **Kiến thức.** Fixture có teardown (yield).
- **Lỗi thường gặp.** Trỏ nhầm DB thật sẽ mất dữ liệu.
- **Vị trí.** [tests/conftest.py:63](../../../tests/conftest.py#L63)

<a id="tests-conftest-py-db"></a>
<!-- def: tests/conftest.py::db -->
#### `db`

- **Mục đích.** Session gắn engine.
- **Input/Output (tự động dò).** Vào: `engine`. Ra: generator.
- **Luồng.** yield và đóng.
- **Lời gọi theo thứ tự (tự động dò).** `fixture`, `Session`, `close`
- **Kiến thức.** Session.
- **Lỗi thường gặp.** Không đáng kể.
- **Vị trí.** [tests/conftest.py:77](../../../tests/conftest.py#L77)

<a id="tests-conftest-py-client"></a>
<!-- def: tests/conftest.py::client -->
#### `client`

- **Mục đích.** TestClient dùng chung session.
- **Input/Output (tự động dò).** Vào: `db`. Ra: generator.
- **Luồng.** Override `get_db`, chạy lifespan.
- **Lời gọi theo thứ tự (tự động dò).** `fixture`, `TestClient`, `clear`
- **Kiến thức.** Dependency override.
- **Lỗi thường gặp.** Quên clear override.
- **Vị trí.** [tests/conftest.py:84](../../../tests/conftest.py#L84)

<a id="tests-conftest-py-client-_override"></a>
<!-- def: tests/conftest.py::client._override -->
#### `client._override`

- **Mục đích.** Thay `get_db`.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: generator.
- **Luồng.** yield session test.
- **Kiến thức.** Generator dependency.
- **Lỗi thường gặp.** Không đáng kể.
- **Vị trí.** [tests/conftest.py:85](../../../tests/conftest.py#L85)

<a id="tests-conftest-py-account"></a>
<!-- def: tests/conftest.py::Account -->
#### `Account`

- **Mục đích.** Tài khoản thử.
- **Input/Output (tự động dò).** Method: `__init__`.
- **Luồng.** id, username, token, header.
- **Kiến thức.** Test helper.
- **Lỗi thường gặp.** Không đáng kể.
- **Vị trí.** [tests/conftest.py:94](../../../tests/conftest.py#L94)

<a id="tests-conftest-py-account-__init__"></a>
<!-- def: tests/conftest.py::Account.__init__ -->
#### `Account.__init__`

- **Mục đích.** Dựng header bearer.
- **Input/Output (tự động dò).** Vào: `user_id` (`int`), `username` (`str`), `token` (`str`). Ra: không trả giá trị (tác dụng phụ).
- **Luồng.** Gán.
- **Kiến thức.** Không đáng kể.
- **Lỗi thường gặp.** Không đáng kể.
- **Vị trí.** [tests/conftest.py:95](../../../tests/conftest.py#L95)

<a id="tests-conftest-py-register"></a>
<!-- def: tests/conftest.py::register -->
#### `register`

- **Mục đích.** Factory đăng ký tài khoản.
- **Input/Output (tự động dò).** Vào: `client`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng.** POST register, assert 201.
- **Lời gọi theo thứ tự (tự động dò).** `fixture`, `post`, `title`, `json`, `Account`
- **Khẳng định (tự động dò, 1).** `res.status_code == 201`
- **Kiến thức.** Factory fixture.
- **Lỗi thường gặp.** Mật khẩu mặc định phải đạt chính sách.
- **Vị trí.** [tests/conftest.py:101](../../../tests/conftest.py#L101)

<a id="tests-conftest-py-register-_make"></a>
<!-- def: tests/conftest.py::register._make -->
#### `register._make`

- **Mục đích.** Tạo một tài khoản.
- **Input/Output (tự động dò).** Vào: `username` (`str`), `password` (`str`). Ra: `Account`.
- **Luồng.** Gọi API.
- **Lời gọi theo thứ tự (tự động dò).** `post`, `title`, `json`, `Account`
- **Khẳng định (tự động dò, 1).** `res.status_code == 201`
- **Kiến thức.** Không đáng kể.
- **Lỗi thường gặp.** Trùng username.
- **Vị trí.** [tests/conftest.py:103](../../../tests/conftest.py#L103)

<a id="tests-conftest-py-alice"></a>
<!-- def: tests/conftest.py::alice -->
#### `alice`

- **Mục đích.** Người dùng A.
- **Input/Output (tự động dò).** Vào: `register`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng.** `register("alice")`.
- **Lời gọi theo thứ tự (tự động dò).** `fixture`, `register`
- **Kiến thức.** Fixture phụ thuộc fixture.
- **Lỗi thường gặp.** Không đáng kể.
- **Vị trí.** [tests/conftest.py:114](../../../tests/conftest.py#L114)

<a id="tests-conftest-py-bob"></a>
<!-- def: tests/conftest.py::bob -->
#### `bob`

- **Mục đích.** Người dùng B để kiểm cô lập.
- **Input/Output (tự động dò).** Vào: `register`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng.** `register("bob")`.
- **Lời gọi theo thứ tự (tự động dò).** `fixture`, `register`
- **Kiến thức.** IDOR test.
- **Lỗi thường gặp.** Không đáng kể.
- **Vị trí.** [tests/conftest.py:119](../../../tests/conftest.py#L119)

<a id="tests-conftest-py-class_row"></a>
<!-- def: tests/conftest.py::class_row -->
#### `class_row`

- **Mục đích.** Một dòng JSON import mẫu.
- **Input/Output (tự động dò).** Vào: `code`, `title`, `weekday`, `start`, `end`, `first`, `last`, `room`, `kind`. Ra: `dict`.
- **Luồng.** Tham số mặc định.
- **Kiến thức.** Test data builder.
- **Lỗi thường gặp.** Không đáng kể.
- **Vị trí.** [tests/conftest.py:123](../../../tests/conftest.py#L123)

<a id="tests-test_ai_layer-py"></a>
<!-- file: tests/test_ai_layer.py -->
## `tests/test_ai_layer.py`

AI-01..: NLU qua HTTP API, dữ liệu bẩn, mơ hồ, fallback và taxonomy log, privacy, RAG cô lập, reminder audit. vLLM được giả lập theo kịch bản. **Chạy:** `python -m pytest tests/test_ai_layer.py -q`. **Học:** fake LLM server bằng MockTransport.

- **File:** [tests/test_ai_layer.py](../../../tests/test_ai_layer.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/services/nlu.py`, `sourceCode/BE/services/privacy.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_ai_layer-py-llm"></a>
<!-- def: tests/test_ai_layer.py::llm -->
#### `llm`

- **Mục đích.** (docstring) route nlu's outbound call to a fake vLLM; returns the list of captured request bodies.
- **Input/Output (tự động dò).** Vào: `monkeypatch`, `handler`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `append`, `loads`, `handler`, `setattr`, `REAL_CLIENT`, `MockTransport`
- **Vị trí.** [tests/test_ai_layer.py:17](../../../tests/test_ai_layer.py#L17)

<a id="tests-test_ai_layer-py-llm-wrapped"></a>
<!-- def: tests/test_ai_layer.py::llm.wrapped -->
#### `llm.wrapped`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: wrapped.
- **Input/Output (tự động dò).** Vào: `request`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `append`, `loads`, `handler`
- **Vị trí.** [tests/test_ai_layer.py:21](../../../tests/test_ai_layer.py#L21)

<a id="tests-test_ai_layer-py-reply"></a>
<!-- def: tests/test_ai_layer.py::reply -->
#### `reply`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: reply.
- **Input/Output (tự động dò).** Vào: `obj`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `Response`, `dumps`
- **Vị trí.** [tests/test_ai_layer.py:29](../../../tests/test_ai_layer.py#L29)

<a id="tests-test_ai_layer-py-understand"></a>
<!-- def: tests/test_ai_layer.py::understand -->
#### `understand`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: understand.
- **Input/Output (tự động dò).** Vào: `client`, `acc`, `prompt`, `extra`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `post`
- **Vị trí.** [tests/test_ai_layer.py:33](../../../tests/test_ai_layer.py#L33)

<a id="tests-test_ai_layer-py-test_ai01_happy_path_extracts_intent_duration_and_window"></a>
<!-- def: tests/test_ai_layer.py::test_AI01_happy_path_extracts_intent_duration_and_window -->
#### `test_AI01_happy_path_extracts_intent_duration_and_window`

- **Mục đích.** (suy từ tên) Kiểm chứng: AI01 happy path extracts intent duration and window.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `llm`, `reply`, `json`, `understand`, `lower`
- **Khẳng định (tự động dò, 3).** `n['intent'] == 'schedule_task' and n['duration_minutes'] == 180 and (n['source'] == 'llm')`; `n['avoid_time_of_day'] == 'evening' and n['window_start'] and (n['fallback_mode'] is False)`; `'busy' not in (body['message'] or '').lower()`
- **Vị trí.** [tests/test_ai_layer.py:38](../../../tests/test_ai_layer.py#L38)

<a id="tests-test_ai_layer-py-test_ai02_model_hallucinated_duration_is_overridden_by_the_users_words"></a>
<!-- def: tests/test_ai_layer.py::test_AI02_model_hallucinated_duration_is_overridden_by_the_users_words -->
#### `test_AI02_model_hallucinated_duration_is_overridden_by_the_users_words`

- **Mục đích.** (suy từ tên) Kiểm chứng: AI02 model hallucinated duration is overridden by the users words.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `llm`, `reply`, `json`, `understand`
- **Khẳng định (tự động dò, 1).** `understand(client, alice, 'xếp 2 tiếng học bài').json()['nlu']['duration_minutes'] == 120`
- **Vị trí.** [tests/test_ai_layer.py:48](../../../tests/test_ai_layer.py#L48)

<a id="tests-test_ai_layer-py-test_ai03_invented_date_not_in_prompt_is_discarded"></a>
<!-- def: tests/test_ai_layer.py::test_AI03_invented_date_not_in_prompt_is_discarded -->
#### `test_AI03_invented_date_not_in_prompt_is_discarded`

- **Mục đích.** (suy từ tên) Kiểm chứng: AI03 invented date not in prompt is discarded.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `llm`, `reply`, `json`, `understand`
- **Khẳng định (tự động dò, 1).** `n['date_hint'] is None and n['date_assumed'] is True`
- **Vị trí.** [tests/test_ai_layer.py:53](../../../tests/test_ai_layer.py#L53)

<a id="tests-test_ai_layer-py-test_ai04_malformed_json_is_retried_once_then_falls_back"></a>
<!-- def: tests/test_ai_layer.py::test_AI04_malformed_json_is_retried_once_then_falls_back -->
#### `test_AI04_malformed_json_is_retried_once_then_falls_back`

- **Mục đích.** (suy từ tên) Kiểm chứng: AI04 malformed json is retried once then falls back.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `llm`, `reply`, `json`, `understand`, `scalar`, `select`, `where`
- **Khẳng định (tự động dò, 3).** `len(seen) == 2`; `body['nlu']['fallback_mode'] is True and body['nlu']['duration_minutes'] == 120 and body['message']`; `db.scalar(select(AiErrorLog).where(AiErrorLog.user_id == alice.id)).retry_count == 1`
- **Vị trí.** [tests/test_ai_layer.py:59](../../../tests/test_ai_layer.py#L59)

<a id="tests-test_ai_layer-py-test_ai05_llm_down_returns_200_fallback_never_500"></a>
<!-- def: tests/test_ai_layer.py::test_AI05_llm_down_returns_200_fallback_never_500 -->
#### `test_AI05_llm_down_returns_200_fallback_never_500`

- **Mục đích.** (suy từ tên) Kiểm chứng: AI05 llm down returns 200 fallback never 500.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `understand`, `json`, `startswith`
- **Khẳng định (tự động dò, 3).** `res.status_code == 200`; `n['fallback_mode'] is True and n['duration_minutes'] == 180 and n['window_start']`; `n['fallback_reason'].startswith('INFRA_CRASH')`
- **Vị trí.** [tests/test_ai_layer.py:67](../../../tests/test_ai_layer.py#L67)

<a id="tests-test_ai_layer-py-test_ai06_every_failure_is_logged_in_db_and_in_taxonomy_file"></a>
<!-- def: tests/test_ai_layer.py::test_AI06_every_failure_is_logged_in_db_and_in_taxonomy_file -->
#### `test_AI06_every_failure_is_logged_in_db_and_in_taxonomy_file`

- **Mục đích.** (suy từ tên) Kiểm chứng: AI06 every failure is logged in db and in taxonomy file.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `db`, `tmp_path`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `understand`, `scalar`, `select`, `where`, `loads`, `read_text`, `splitlines`
- **Khẳng định (tự động dò, 2).** `row.error_type.value == 'INFRA_CRASH' and row.triggered_fallback is True and ('xếp' in row.prompt_t…`; `line['category'] == 'INFRA_CRASH' and line['prompt'] and line['reason']`
- **Vị trí.** [tests/test_ai_layer.py:75](../../../tests/test_ai_layer.py#L75)

<a id="tests-test_ai_layer-py-test_ai07_dirty_input_still_yields_clean_extraction"></a>
<!-- def: tests/test_ai_layer.py::test_AI07_dirty_input_still_yields_clean_extraction -->
#### `test_AI07_dirty_input_still_yields_clean_extraction`

- **Mục đích.** (suy từ tên) Kiểm chứng: AI07 dirty input still yields clean extraction.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `prompt`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `json`, `understand`
- **Khẳng định (tự động dò, 1).** `n['duration_minutes'] == 120 and n['intent'] == 'schedule_task' and (n['date_hint'] == 'ngày mai')`
- **Vị trí.** [tests/test_ai_layer.py:90](../../../tests/test_ai_layer.py#L90)

<a id="tests-test_ai_layer-py-test_ai08_profanity_is_flagged_for_the_ui"></a>
<!-- def: tests/test_ai_layer.py::test_AI08_profanity_is_flagged_for_the_ui -->
#### `test_AI08_profanity_is_flagged_for_the_ui`

- **Mục đích.** (suy từ tên) Kiểm chứng: AI08 profanity is flagged for the ui.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `json`, `understand`
- **Khẳng định (tự động dò, 1).** `understand(client, alice, 'xếp 2 tiếng học bài vcl').json()['nlu']['profanity_found'] is True`
- **Vị trí.** [tests/test_ai_layer.py:95](../../../tests/test_ai_layer.py#L95)

<a id="tests-test_ai_layer-py-test_ai09_missing_duration_triggers_clarifying_question"></a>
<!-- def: tests/test_ai_layer.py::test_AI09_missing_duration_triggers_clarifying_question -->
#### `test_AI09_missing_duration_triggers_clarifying_question`

- **Mục đích.** (suy từ tên) Kiểm chứng: AI09 missing duration triggers clarifying question.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `json`, `understand`, `lower`
- **Khẳng định (tự động dò, 1).** `n['needs_clarification'] is True and 'how long' in n['clarification_question'].lower()`
- **Vị trí.** [tests/test_ai_layer.py:99](../../../tests/test_ai_layer.py#L99)

<a id="tests-test_ai_layer-py-test_ai10_vague_date_asks_instead_of_guessing"></a>
<!-- def: tests/test_ai_layer.py::test_AI10_vague_date_asks_instead_of_guessing -->
#### `test_AI10_vague_date_asks_instead_of_guessing`

- **Mục đích.** (suy từ tên) Kiểm chứng: AI10 vague date asks instead of guessing.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `json`, `understand`
- **Khẳng định (tự động dò, 1).** `n['needs_clarification'] is True and n['date_assumed'] is True`
- **Vị trí.** [tests/test_ai_layer.py:104](../../../tests/test_ai_layer.py#L104)

<a id="tests-test_ai_layer-py-test_ai11_prompt_is_sanitized_before_leaving_the_server"></a>
<!-- def: tests/test_ai_layer.py::test_AI11_prompt_is_sanitized_before_leaving_the_server -->
#### `test_AI11_prompt_is_sanitized_before_leaving_the_server`

- **Mục đích.** (suy từ tên) Kiểm chứng: AI11 prompt is sanitized before leaving the server.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `llm`, `reply`, `understand`
- **Khẳng định (tự động dò, 1).** `'0901234567' not in sent and '<email>' not in sent and ('evil.io' not in sent)`
- **Vị trí.** [tests/test_ai_layer.py:109](../../../tests/test_ai_layer.py#L109)

<a id="tests-test_ai_layer-py-test_ai12_new_root_prompt_abandons_pending_proposals_but_reschedule_does_not"></a>
<!-- def: tests/test_ai_layer.py::test_AI12_new_root_prompt_abandons_pending_proposals_but_reschedule_does_not -->
#### `test_AI12_new_root_prompt_abandons_pending_proposals_but_reschedule_does_not`

- **Mục đích.** (suy từ tên) Kiểm chứng: AI12 new root prompt abandons pending proposals but reschedule does not.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `Task`, `add`, `flush`, `to_db_utc`, `now`, `Proposal`, `commit`, `json`, `understand`, `refresh`
- **Khẳng định (tự động dò, 4).** `understand(client, alice, 'dời sang tối', reschedule_proposal_id=p.id).json()['abandoned_proposals'…`; `p.status == ProposalStatus.PROPOSED`; `understand(client, alice, 'xếp 1 tiếng đọc sách').json()['abandoned_proposals'] == 1`
- **Vị trí.** [tests/test_ai_layer.py:117](../../../tests/test_ai_layer.py#L117)

<a id="tests-test_ai_layer-py-test_ai13_abandonment_never_touches_another_users_proposals"></a>
<!-- def: tests/test_ai_layer.py::test_AI13_abandonment_never_touches_another_users_proposals -->
#### `test_AI13_abandonment_never_touches_another_users_proposals`

- **Mục đích.** (suy từ tên) Kiểm chứng: AI13 abandonment never touches another users proposals.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `bob`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `Task`, `add`, `flush`, `to_db_utc`, `now`, `Proposal`, `commit`, `understand`, `refresh`
- **Khẳng định (tự động dò, 1).** `p.status == ProposalStatus.PROPOSED`
- **Vị trí.** [tests/test_ai_layer.py:133](../../../tests/test_ai_layer.py#L133)

<a id="tests-test_ai_layer-py-test_ai14_llm_calls_are_only_allowed_to_private_hosts"></a>
<!-- def: tests/test_ai_layer.py::test_AI14_llm_calls_are_only_allowed_to_private_hosts -->
#### `test_AI14_llm_calls_are_only_allowed_to_private_hosts`

- **Mục đích.** (suy từ tên) Kiểm chứng: AI14 llm calls are only allowed to private hosts.
- **Input/Output (tự động dò).** Vào: `url`, `private`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `is_private_endpoint`
- **Khẳng định (tự động dò, 1).** `privacy.is_private_endpoint(url) is private`
- **Vị trí.** [tests/test_ai_layer.py:151](../../../tests/test_ai_layer.py#L151)

<a id="tests-test_ai_layer-py-test_ai15_public_llm_endpoint_is_refused_and_falls_back"></a>
<!-- def: tests/test_ai_layer.py::test_AI15_public_llm_endpoint_is_refused_and_falls_back -->
#### `test_AI15_public_llm_endpoint_is_refused_and_falls_back`

- **Mục đích.** (suy từ tên) Kiểm chứng: AI15 public llm endpoint is refused and falls back.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `setattr`, `llm`, `reply`, `json`, `understand`
- **Khẳng định (tự động dò, 1).** `seen == [] and n['fallback_mode'] is True`
- **Vị trí.** [tests/test_ai_layer.py:155](../../../tests/test_ai_layer.py#L155)

<a id="tests-test_ai_layer-py-test_ai16_rag_index_is_per_user_and_encrypted_on_disk"></a>
<!-- def: tests/test_ai_layer.py::test_AI16_rag_index_is_per_user_and_encrypted_on_disk -->
#### `test_AI16_rag_index_is_per_user_and_encrypted_on_disk`

- **Mục đích.** (suy từ tên) Kiểm chứng: AI16 rag index is per user and encrypted on disk.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `bob`, `tmp_path`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `post`, `encode`, `json`, `glob`, `read_bytes`
- **Khẳng định (tự động dò, 3).** `res.status_code == 200 and res.json()['chunks_indexed'] >= 1`; `len(files) == 1 and b'SECRET1' not in files[0].read_bytes()`; `empty.status_code == 422`
- **Vị trí.** [tests/test_ai_layer.py:162](../../../tests/test_ai_layer.py#L162)

<a id="tests-test_ai_layer-py-_event_id"></a>
<!-- def: tests/test_ai_layer.py::_event_id -->
#### `_event_id`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: event id.
- **Input/Output (tự động dò).** Vào: `client`, `acc`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `post`, `class_row`, `json`
- **Vị trí.** [tests/test_ai_layer.py:174](../../../tests/test_ai_layer.py#L174)

<a id="tests-test_ai_layer-py-test_ai17_reminder_lifecycle_is_audited"></a>
<!-- def: tests/test_ai_layer.py::test_AI17_reminder_lifecycle_is_audited -->
#### `test_AI17_reminder_lifecycle_is_audited`

- **Mục đích.** (suy từ tên) Kiểm chứng: AI17 reminder lifecycle is audited.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `tmp_path`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_event_id`, `json`, `put`, `startswith`, `endswith`, `post`, `get`, `loads`, `read_text`, `splitlines`
- **Khẳng định (tự động dò, 5).** `put['fire_at'].startswith('2026-09-07T07:00:00') and put['fire_at'].endswith('+07:00')`; `client.post(f'/api/v1/reminders/{eid}/scheduled', headers=alice.h, json={}).json()['scheduled_on_de…`; `client.post(f'/api/v1/reminders/{eid}/delivered', headers=alice.h, json={}).json()['delivered_at']`
- **Vị trí.** [tests/test_ai_layer.py:180](../../../tests/test_ai_layer.py#L180)

<a id="tests-test_ai_layer-py-test_ai18_reminders_are_owner_isolated"></a>
<!-- def: tests/test_ai_layer.py::test_AI18_reminders_are_owner_isolated -->
#### `test_AI18_reminders_are_owner_isolated`

- **Mục đích.** (suy từ tên) Kiểm chứng: AI18 reminders are owner isolated.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `bob`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_event_id`, `put`, `post`, `get`, `json`
- **Khẳng định (tự động dò, 3).** `client.put(f'/api/v1/reminders/{eid}', headers=bob.h, json={'offset_minutes': 5}).status_code == 404`; `client.post(f'/api/v1/reminders/{eid}/delivered', headers=bob.h, json={}).status_code == 404`; `client.get('/api/v1/reminders/audit', headers=bob.h).json() == []`
- **Vị trí.** [tests/test_ai_layer.py:192](../../../tests/test_ai_layer.py#L192)

<a id="tests-test_ai_layer-py-test_ai19_reminder_offset_limits_and_missing_event"></a>
<!-- def: tests/test_ai_layer.py::test_AI19_reminder_offset_limits_and_missing_event -->
#### `test_AI19_reminder_offset_limits_and_missing_event`

- **Mục đích.** (suy từ tên) Kiểm chứng: AI19 reminder offset limits and missing event.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_event_id`, `put`, `post`
- **Khẳng định (tự động dò, 3).** `client.put(f'/api/v1/reminders/{eid}', headers=alice.h, json={'offset_minutes': -1}).status_code ==…`; `client.put('/api/v1/reminders/999999', headers=alice.h, json={'offset_minutes': 5}).status_code == …`; `client.post(f'/api/v1/reminders/{eid}/delivered', headers=alice.h, json={}).status_code == 404`
- **Vị trí.** [tests/test_ai_layer.py:199](../../../tests/test_ai_layer.py#L199)

<a id="tests-test_ai_layer-py-test_ai20_deleted_event_disappears_from_reminder_audit"></a>
<!-- def: tests/test_ai_layer.py::test_AI20_deleted_event_disappears_from_reminder_audit -->
#### `test_AI20_deleted_event_disappears_from_reminder_audit`

- **Mục đích.** (suy từ tên) Kiểm chứng: AI20 deleted event disappears from reminder audit.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_event_id`, `put`, `get`, `datetime`, `commit`, `json`
- **Khẳng định (tự động dò, 1).** `client.get('/api/v1/reminders/audit', headers=alice.h).json() == []`
- **Vị trí.** [tests/test_ai_layer.py:206](../../../tests/test_ai_layer.py#L206)

<a id="tests-test_ai_layer-py-test_ai21_other_vague_phrases_also_trigger_a_question"></a>
<!-- def: tests/test_ai_layer.py::test_AI21_other_vague_phrases_also_trigger_a_question -->
#### `test_AI21_other_vague_phrases_also_trigger_a_question`

- **Mục đích.** (suy từ tên) Kiểm chứng: AI21 other vague phrases also trigger a question.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `json`, `understand`, `lower`
- **Khẳng định (tự động dò, 1).** `n['needs_clarification'] is True and 'which date' in n['clarification_question'].lower()`
- **Vị trí.** [tests/test_ai_layer.py:214](../../../tests/test_ai_layer.py#L214)

<a id="tests-test_ai_layer-py-test_ai22_rules_read_ranges_clock_times_and_compound_durations"></a>
<!-- def: tests/test_ai_layer.py::test_AI22_rules_read_ranges_clock_times_and_compound_durations -->
#### `test_AI22_rules_read_ranges_clock_times_and_compound_durations`

- **Mục đích.** (suy từ tên) Kiểm chứng: AI22 rules read ranges clock times and compound durations.
- **Input/Output (tự động dò).** Vào: `sentence`, `title`, `minutes`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `rule_based_understand`
- **Khẳng định (tự động dò, 1).** `r.duration_minutes == minutes and r.title == title`
- **Vị trí.** [tests/test_ai_layer.py:230](../../../tests/test_ai_layer.py#L230)

<a id="tests-test_ai_layer-py-test_ai23_a_clock_time_alone_is_not_a_duration_so_the_server_asks"></a>
<!-- def: tests/test_ai_layer.py::test_AI23_a_clock_time_alone_is_not_a_duration_so_the_server_asks -->
#### `test_AI23_a_clock_time_alone_is_not_a_duration_so_the_server_asks`

- **Mục đích.** (suy từ tên) Kiểm chứng: AI23 a clock time alone is not a duration so the server asks.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `json`, `understand`, `lower`
- **Khẳng định (tự động dò, 1).** `n['duration_minutes'] is None and n['needs_clarification'] is True and ('how long' in n['clarificat…`
- **Vị trí.** [tests/test_ai_layer.py:235](../../../tests/test_ai_layer.py#L235)

<a id="tests-test_ai_layer-py-test_ai24_range_longer_than_twelve_hours_or_backwards_gives_no_duration"></a>
<!-- def: tests/test_ai_layer.py::test_AI24_range_longer_than_twelve_hours_or_backwards_gives_no_duration -->
#### `test_AI24_range_longer_than_twelve_hours_or_backwards_gives_no_duration`

- **Mục đích.** (suy từ tên) Kiểm chứng: AI24 range longer than twelve hours or backwards gives no duration.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `extract_time_range_minutes`
- **Khẳng định (tự động dò, 4).** `nlu.extract_time_range_minutes('từ 6h đến 22h') is None`; `nlu.extract_time_range_minutes('từ 18h đến 7h') is None`; `nlu.extract_time_range_minutes('từ 7h đến 7h10') is None`
- **Vị trí.** [tests/test_ai_layer.py:240](../../../tests/test_ai_layer.py#L240)

<a id="tests-test_be_domain_and_auth-py"></a>
<!-- file: tests/test_be_domain_and_auth.py -->
## `tests/test_be_domain_and_auth.py`

BE-01..20: múi giờ/lưới 15 phút, deadline, validator, bcrypt, JWT giả mạo/hết hạn/alg none, đăng ký/đăng nhập, mọi endpoint bảo vệ từ chối ẩn danh. **Học:** security testing.

- **File:** [tests/test_be_domain_and_auth.py](../../../tests/test_be_domain_and_auth.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/services/security.py`, `sourceCode/BE/services/validator.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_be_domain_and_auth-py-vn"></a>
<!-- def: tests/test_be_domain_and_auth.py::vn -->
#### `vn`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: vn.
- **Input/Output (tự động dò).** Vào: `h`, `m`, `day`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `datetime`
- **Vị trí.** [tests/test_be_domain_and_auth.py:13](../../../tests/test_be_domain_and_auth.py#L13)

<a id="tests-test_be_domain_and_auth-py-ev"></a>
<!-- def: tests/test_be_domain_and_auth.py::ev -->
#### `ev`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: ev.
- **Input/Output (tự động dò).** Vào: `start`, `end`, `kind`, `hard`, `kw`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `EventDomain`, `pop`
- **Vị trí.** [tests/test_be_domain_and_auth.py:17](../../../tests/test_be_domain_and_auth.py#L17)

<a id="tests-test_be_domain_and_auth-py-test_be01_naive_datetimes_are_rejected"></a>
<!-- def: tests/test_be_domain_and_auth.py::test_BE01_naive_datetimes_are_rejected -->
#### `test_BE01_naive_datetimes_are_rejected`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE01 naive datetimes are rejected.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `raises`, `TimeSlot`, `datetime`, `to_db_utc`
- **Vị trí.** [tests/test_be_domain_and_auth.py:23](../../../tests/test_be_domain_and_auth.py#L23)

<a id="tests-test_be_domain_and_auth-py-test_be02_vn_to_utc_roundtrip_is_exact"></a>
<!-- def: tests/test_be_domain_and_auth.py::test_BE02_vn_to_utc_roundtrip_is_exact -->
#### `test_BE02_vn_to_utc_roundtrip_is_exact`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE02 vn to utc roundtrip is exact.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `to_db_utc`, `vn`, `datetime`, `from_db_to_vn`, `isoformat`
- **Khẳng định (tự động dò, 2).** `stored == datetime(2026, 9, 7, 0, 30) and stored.tzinfo is None`; `from_db_to_vn(stored).isoformat() == '2026-09-07T07:30:00+07:00'`
- **Vị trí.** [tests/test_be_domain_and_auth.py:30](../../../tests/test_be_domain_and_auth.py#L30)

<a id="tests-test_be_domain_and_auth-py-test_be03_round_up_to_15_minute_grid"></a>
<!-- def: tests/test_be_domain_and_auth.py::test_BE03_round_up_to_15_minute_grid -->
#### `test_BE03_round_up_to_15_minute_grid`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE03 round up to 15 minute grid.
- **Input/Output (tự động dò).** Vào: `minute`, `expected`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `round_up_to_15m`, `vn`, `replace`
- **Khẳng định (tự động dò, 2).** `out.minute == expected and out.second == 0`; `out >= vn(8, minute).replace(second=0)`
- **Vị trí.** [tests/test_be_domain_and_auth.py:37](../../../tests/test_be_domain_and_auth.py#L37)

<a id="tests-test_be_domain_and_auth-py-test_be04_deadline_is_zero_duration_and_never_blocks"></a>
<!-- def: tests/test_be_domain_and_auth.py::test_BE04_deadline_is_zero_duration_and_never_blocks -->
#### `test_BE04_deadline_is_zero_duration_and_never_blocks`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE04 deadline is zero duration and never blocks.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `vn`, `ev`, `raises`, `timedelta`
- **Khẳng định (tự động dò, 1).** `deadline.is_deadline and (not deadline.blocks_availability)`
- **Vị trí.** [tests/test_be_domain_and_auth.py:43](../../../tests/test_be_domain_and_auth.py#L43)

<a id="tests-test_be_domain_and_auth-py-test_be05_slot_overlap_semantics"></a>
<!-- def: tests/test_be_domain_and_auth.py::test_BE05_slot_overlap_semantics -->
#### `test_BE05_slot_overlap_semantics`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE05 slot overlap semantics.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `TimeSlot`, `vn`, `overlaps`, `duration_minutes`, `is_aligned_to_step`
- **Khẳng định (tự động dò, 3).** `a.overlaps(TimeSlot(vn(9), vn(11)))`; `not a.overlaps(TimeSlot(vn(10), vn(12)))`; `a.duration_minutes() == 120 and a.is_aligned_to_step(15)`
- **Vị trí.** [tests/test_be_domain_and_auth.py:51](../../../tests/test_be_domain_and_auth.py#L51)

<a id="tests-test_be_domain_and_auth-py-test_be06_hard_conflict_detected"></a>
<!-- def: tests/test_be_domain_and_auth.py::test_BE06_hard_conflict_detected -->
#### `test_BE06_hard_conflict_detected`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE06 hard conflict detected.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ev`, `vn`, `check_hard_conflict`, `TimeSlot`
- **Khẳng định (tự động dò, 1).** `[h.id for h in hits] == [1]`
- **Vị trí.** [tests/test_be_domain_and_auth.py:59](../../../tests/test_be_domain_and_auth.py#L59)

<a id="tests-test_be_domain_and_auth-py-test_be07_boundary_touch_and_free_slot_are_allowed"></a>
<!-- def: tests/test_be_domain_and_auth.py::test_BE07_boundary_touch_and_free_slot_are_allowed -->
#### `test_BE07_boundary_touch_and_free_slot_are_allowed`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE07 boundary touch and free slot are allowed.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ev`, `vn`, `check_hard_conflict`, `TimeSlot`
- **Khẳng định (tự động dò, 2).** `check_hard_conflict(TimeSlot(vn(10), vn(11)), classes) == []`; `check_hard_conflict(TimeSlot(vn(6), vn(8)), classes) == []`
- **Vị trí.** [tests/test_be_domain_and_auth.py:65](../../../tests/test_be_domain_and_auth.py#L65)

<a id="tests-test_be_domain_and_auth-py-test_be08_soft_events_and_deadlines_do_not_block"></a>
<!-- def: tests/test_be_domain_and_auth.py::test_BE08_soft_events_and_deadlines_do_not_block -->
#### `test_BE08_soft_events_and_deadlines_do_not_block`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE08 soft events and deadlines do not block.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ev`, `vn`, `check_hard_conflict`, `TimeSlot`
- **Khẳng định (tự động dò, 1).** `check_hard_conflict(TimeSlot(vn(8), vn(10)), [soft, deadline]) == []`
- **Vị trí.** [tests/test_be_domain_and_auth.py:71](../../../tests/test_be_domain_and_auth.py#L71)

<a id="tests-test_be_domain_and_auth-py-test_be09_candidate_inside_and_around_hard_event"></a>
<!-- def: tests/test_be_domain_and_auth.py::test_BE09_candidate_inside_and_around_hard_event -->
#### `test_BE09_candidate_inside_and_around_hard_event`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE09 candidate inside and around hard event.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ev`, `vn`, `check_hard_conflict`, `TimeSlot`
- **Khẳng định (tự động dò, 2).** `check_hard_conflict(TimeSlot(vn(9, 15), vn(9, 45)), [exam])`; `check_hard_conflict(TimeSlot(vn(8), vn(12)), [exam])`
- **Vị trí.** [tests/test_be_domain_and_auth.py:77](../../../tests/test_be_domain_and_auth.py#L77)

<a id="tests-test_be_domain_and_auth-py-test_be10_password_hash_is_salted_and_verifiable"></a>
<!-- def: tests/test_be_domain_and_auth.py::test_BE10_password_hash_is_salted_and_verifiable -->
#### `test_BE10_password_hash_is_salted_and_verifiable`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE10 password hash is salted and verifiable.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `hash_password`, `verify_password`
- **Khẳng định (tự động dò, 3).** `h1 != h2 and 'hunter22' not in h1`; `security.verify_password('hunter22', h1) and (not security.verify_password('wrong', h1))`; `security.verify_password('x', 'not-a-bcrypt-hash') is False`
- **Vị trí.** [tests/test_be_domain_and_auth.py:84](../../../tests/test_be_domain_and_auth.py#L84)

<a id="tests-test_be_domain_and_auth-py-test_be11_token_roundtrip_and_tamper"></a>
<!-- def: tests/test_be_domain_and_auth.py::test_BE11_token_roundtrip_and_tamper -->
#### `test_BE11_token_roundtrip_and_tamper`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE11 token roundtrip and tamper.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `create_access_token`, `decode_access_token`, `raises`, `getattr`
- **Khẳng định (tự động dò, 2).** `security.decode_access_token(token) == 42`; `getattr(exc.value, 'status_code', None) == 401`
- **Vị trí.** [tests/test_be_domain_and_auth.py:91](../../../tests/test_be_domain_and_auth.py#L91)

<a id="tests-test_be_domain_and_auth-py-test_be12_expired_and_alg_none_tokens_rejected"></a>
<!-- def: tests/test_be_domain_and_auth.py::test_BE12_expired_and_alg_none_tokens_rejected -->
#### `test_BE12_expired_and_alg_none_tokens_rejected`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE12 expired and alg none tokens rejected.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `create_access_token`, `timedelta`, `raises`, `decode_access_token`, `encode`, `now`
- **Khẳng định (tự động dò, 2).** `exc.value.status_code == 401`; `exc2.value.status_code == 401`
- **Vị trí.** [tests/test_be_domain_and_auth.py:99](../../../tests/test_be_domain_and_auth.py#L99)

<a id="tests-test_be_domain_and_auth-py-test_be13_register_creates_user_identity_and_default_preferences"></a>
<!-- def: tests/test_be_domain_and_auth.py::test_BE13_register_creates_user_identity_and_default_preferences -->
#### `test_BE13_register_creates_user_identity_and_default_preferences`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE13 register creates user identity and default preferences.
- **Input/Output (tự động dò).** Vào: `client`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `post`, `json`, `scalar`, `select`, `where`
- **Khẳng định (tự động dò, 3).** `res.status_code == 201 and res.json()['token_type'] == 'bearer'`; `ident.provider == AuthProvider.PASSWORD and ident.hashed_password != 'secret123'`; `pref is not None and pref.slot_step_minutes == 15 and (pref.min_break_minutes == 15)`
- **Vị trí.** [tests/test_be_domain_and_auth.py:111](../../../tests/test_be_domain_and_auth.py#L111)

<a id="tests-test_be_domain_and_auth-py-test_be14_duplicate_username_is_409"></a>
<!-- def: tests/test_be_domain_and_auth.py::test_BE14_duplicate_username_is_409 -->
#### `test_BE14_duplicate_username_is_409`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE14 duplicate username is 409.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `post`
- **Khẳng định (tự động dò, 1).** `res.status_code == 409`
- **Vị trí.** [tests/test_be_domain_and_auth.py:124](../../../tests/test_be_domain_and_auth.py#L124)

<a id="tests-test_be_domain_and_auth-py-test_be15_register_input_validation"></a>
<!-- def: tests/test_be_domain_and_auth.py::test_BE15_register_input_validation -->
#### `test_BE15_register_input_validation`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE15 register input validation.
- **Input/Output (tự động dò).** Vào: `client`, `body`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `post`
- **Khẳng định (tự động dò, 1).** `client.post('/api/v1/auth/register', json=body).status_code == 422`
- **Vị trí.** [tests/test_be_domain_and_auth.py:135](../../../tests/test_be_domain_and_auth.py#L135)

<a id="tests-test_be_domain_and_auth-py-test_be16_login_success_and_failures"></a>
<!-- def: tests/test_be_domain_and_auth.py::test_BE16_login_success_and_failures -->
#### `test_BE16_login_success_and_failures`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE16 login success and failures.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `post`, `json`
- **Khẳng định (tự động dò, 3).** `ok.status_code == 200 and ok.json()['user_id'] == alice.id`; `client.post('/api/v1/auth/login', json={'username': 'alice', 'password': 'nope'}).status_code == 401`; `client.post('/api/v1/auth/login', json={'username': 'ghost', 'password': 'secret123'}).status_code …`
- **Vị trí.** [tests/test_be_domain_and_auth.py:139](../../../tests/test_be_domain_and_auth.py#L139)

<a id="tests-test_be_domain_and_auth-py-test_be17_login_does_not_reveal_which_field_was_wrong"></a>
<!-- def: tests/test_be_domain_and_auth.py::test_BE17_login_does_not_reveal_which_field_was_wrong -->
#### `test_BE17_login_does_not_reveal_which_field_was_wrong`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE17 login does not reveal which field was wrong.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `json`, `post`
- **Khẳng định (tự động dò, 1).** `bad_pw == bad_user`
- **Vị trí.** [tests/test_be_domain_and_auth.py:146](../../../tests/test_be_domain_and_auth.py#L146)

<a id="tests-test_be_domain_and_auth-py-test_be18_every_protected_endpoint_rejects_anonymous"></a>
<!-- def: tests/test_be_domain_and_auth.py::test_BE18_every_protected_endpoint_rejects_anonymous -->
#### `test_BE18_every_protected_endpoint_rejects_anonymous`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE18 every protected endpoint rejects anonymous.
- **Input/Output (tự động dò).** Vào: `client`, `path`, `method`, `body`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `getattr`, `upper`
- **Khẳng định (tự động dò, 1).** `res.status_code == 401`
- **Vị trí.** [tests/test_be_domain_and_auth.py:160](../../../tests/test_be_domain_and_auth.py#L160)

<a id="tests-test_be_domain_and_auth-py-test_be19_garbage_and_foreign_tokens_rejected"></a>
<!-- def: tests/test_be_domain_and_auth.py::test_BE19_garbage_and_foreign_tokens_rejected -->
#### `test_BE19_garbage_and_foreign_tokens_rejected`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE19 garbage and foreign tokens rejected.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `get`, `encode`, `now`, `timedelta`
- **Khẳng định (tự động dò, 2).** `client.get('/api/v1/reminders/audit', headers={'Authorization': 'Bearer garbage'}).status_code == 4…`; `client.get('/api/v1/reminders/audit', headers={'Authorization': f'Bearer {foreign}'}).status_code =…`
- **Vị trí.** [tests/test_be_domain_and_auth.py:165](../../../tests/test_be_domain_and_auth.py#L165)

<a id="tests-test_be_domain_and_auth-py-test_be20_token_for_deleted_user_rejected"></a>
<!-- def: tests/test_be_domain_and_auth.py::test_BE20_token_for_deleted_user_rejected -->
#### `test_BE20_token_for_deleted_user_rejected`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE20 token for deleted user rejected.
- **Input/Output (tự động dò).** Vào: `client`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `create_access_token`, `get`
- **Khẳng định (tự động dò, 1).** `client.get('/api/v1/reminders/audit', headers={'Authorization': f'Bearer {token}'}).status_code == …`
- **Vị trí.** [tests/test_be_domain_and_auth.py:172](../../../tests/test_be_domain_and_auth.py#L172)

<a id="tests-test_be_ingestion_search-py"></a>
<!-- file: tests/test_be_ingestion_search.py -->
## `tests/test_be_ingestion_search.py`

BE-21..40+: cách ly lỗi parser, preview/resolve, thẻ xung đột, bung tuần, re-import an toàn, cô lập owner, search và free slot.

- **File:** [tests/test_be_ingestion_search.py](../../../tests/test_be_ingestion_search.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/services/parser.py`, `sourceCode/BE/services/search_engine.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_be_ingestion_search-py-test_be21_parser_accepts_clean_csv"></a>
<!-- def: tests/test_be_ingestion_search.py::test_BE21_parser_accepts_clean_csv -->
#### `test_BE21_parser_accepts_clean_csv`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE21 parser accepts clean csv.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse_timetable_content`
- **Khẳng định (tự động dò, 2).** `len(r.valid_rows) == 2 and r.invalid_rows == [] and (len(r.import_batch_id) >= 8)`; `r.valid_rows[0].start_time.hour == 7 and r.valid_rows[0].kind == CsvRowKind.CLASS`
- **Vị trí.** [tests/test_be_ingestion_search.py:21](../../../tests/test_be_ingestion_search.py#L21)

<a id="tests-test_be_ingestion_search-py-test_be22_parser_isolates_bad_rows_instead_of_crashing"></a>
<!-- def: tests/test_be_ingestion_search.py::test_BE22_parser_isolates_bad_rows_instead_of_crashing -->
#### `test_BE22_parser_isolates_bad_rows_instead_of_crashing`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE22 parser isolates bad rows instead of crashing.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse_timetable_content`
- **Khẳng định (tự động dò, 2).** `len(r.valid_rows) == 2 and len(r.invalid_rows) == 1`; `r.invalid_rows[0].error_code == 'EMPTY_START_TIME' and r.invalid_rows[0].line_number == 4`
- **Vị trí.** [tests/test_be_ingestion_search.py:27](../../../tests/test_be_ingestion_search.py#L27)

<a id="tests-test_be_ingestion_search-py-test_be23_parser_flags_each_kind_of_malformed_row"></a>
<!-- def: tests/test_be_ingestion_search.py::test_BE23_parser_flags_each_kind_of_malformed_row -->
#### `test_BE23_parser_flags_each_kind_of_malformed_row`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE23 parser flags each kind of malformed row.
- **Input/Output (tự động dò).** Vào: `line`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `parse_timetable_content`
- **Khẳng định (tự động dò, 1).** `r.valid_rows == [] and len(r.invalid_rows) == 1`
- **Vị trí.** [tests/test_be_ingestion_search.py:42](../../../tests/test_be_ingestion_search.py#L42)

<a id="tests-test_be_ingestion_search-py-test_be24_parser_handles_empty_input_and_vietnamese_text"></a>
<!-- def: tests/test_be_ingestion_search.py::test_BE24_parser_handles_empty_input_and_vietnamese_text -->
#### `test_BE24_parser_handles_empty_input_and_vietnamese_text`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE24 parser handles empty input and vietnamese text.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse_timetable_content`
- **Khẳng định (tự động dò, 2).** `parse_timetable_content('', 't.csv').valid_rows == []`; `r.valid_rows[0].title == 'Nhập môn tư duy tính toán'`
- **Vị trí.** [tests/test_be_ingestion_search.py:47](../../../tests/test_be_ingestion_search.py#L47)

<a id="tests-test_be_ingestion_search-py-test_be25_export_then_reparse_is_lossless"></a>
<!-- def: tests/test_be_ingestion_search.py::test_BE25_export_then_reparse_is_lossless -->
#### `test_BE25_export_then_reparse_is_lossless`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE25 export then reparse is lossless.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse_timetable_content`, `export_valid_rows_to_csv`, `key`
- **Khẳng định (tự động dò, 1).** `key(first.valid_rows) == key(again.valid_rows)`
- **Vị trí.** [tests/test_be_ingestion_search.py:54](../../../tests/test_be_ingestion_search.py#L54)

<a id="tests-test_be_ingestion_search-py-test_be26_parse_preview_from_pasted_text_requires_login"></a>
<!-- def: tests/test_be_ingestion_search.py::test_BE26_parse_preview_from_pasted_text_requires_login -->
#### `test_BE26_parse_preview_from_pasted_text_requires_login`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE26 parse preview from pasted text requires login.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `post`, `json`
- **Khẳng định (tự động dò, 3).** `unauth.status_code == 401`; `res.status_code == 200`; `body['valid_count'] == 2 and body['invalid_count'] == 0 and body['import_batch_id']`
- **Vị trí.** [tests/test_be_ingestion_search.py:62](../../../tests/test_be_ingestion_search.py#L62)

<a id="tests-test_be_ingestion_search-py-test_be27_parse_preview_rejects_empty_request"></a>
<!-- def: tests/test_be_ingestion_search.py::test_BE27_parse_preview_rejects_empty_request -->
#### `test_BE27_parse_preview_rejects_empty_request`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE27 parse preview rejects empty request.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `post`
- **Khẳng định (tự động dò, 1).** `client.post('/api/v1/ingestion/parse-preview', headers=alice.h, data={'raw_content': ' '}).status_c…`
- **Vị trí.** [tests/test_be_ingestion_search.py:71](../../../tests/test_be_ingestion_search.py#L71)

<a id="tests-test_be_ingestion_search-py-test_be28_parse_preview_file_upload_csv"></a>
<!-- def: tests/test_be_ingestion_search.py::test_BE28_parse_preview_file_upload_csv -->
#### `test_BE28_parse_preview_file_upload_csv`

- **Mục đích.** (docstring) P1-4 upload path: a CSV file upload is parsed (regression test for the old UnboundLocalError).
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `post`, `encode`
- **Khẳng định (tự động dò, 1).** `res.status_code == 200`
- **Vị trí.** [tests/test_be_ingestion_search.py:75](../../../tests/test_be_ingestion_search.py#L75)

<a id="tests-test_be_ingestion_search-py-test_be29_resolve_preview_merges_corrections_and_skips"></a>
<!-- def: tests/test_be_ingestion_search.py::test_BE29_resolve_preview_merges_corrections_and_skips -->
#### `test_BE29_resolve_preview_merges_corrections_and_skips`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE29 resolve preview merges corrections and skips.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `json`, `post`
- **Khẳng định (tự động dò, 3).** `preview['invalid_count'] == 1`; `res.status_code == 200 and res.json()['total_accepted'] == 3`; `'BAD' in res.json()['exported_csv']`
- **Vị trí.** [tests/test_be_ingestion_search.py:83](../../../tests/test_be_ingestion_search.py#L83)

<a id="tests-test_be_ingestion_search-py-test_be30_check_conflicts_groups_weekly_series_into_one_card"></a>
<!-- def: tests/test_be_ingestion_search.py::test_BE30_check_conflicts_groups_weekly_series_into_one_card -->
#### `test_BE30_check_conflicts_groups_weekly_series_into_one_card`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE30 check conflicts groups weekly series into one card.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `class_row`, `post`, `json`
- **Khẳng định (tự động dò, 3).** `res.status_code == 200`; `len(cards) == 1`; `{cards[0]['option_a']['title'], cards[0]['option_b']['title']} == {'Math', 'Physics'}`
- **Vị trí.** [tests/test_be_ingestion_search.py:98](../../../tests/test_be_ingestion_search.py#L98)

<a id="tests-test_be_ingestion_search-py-test_be31_back_to_back_classes_are_not_conflicts"></a>
<!-- def: tests/test_be_ingestion_search.py::test_BE31_back_to_back_classes_are_not_conflicts -->
#### `test_BE31_back_to_back_classes_are_not_conflicts`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE31 back to back classes are not conflicts.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `class_row`, `post`, `json`
- **Khẳng định (tự động dò, 1).** `res.json()['conflict_cards'] == [] and len(res.json()['non_conflicting_rows']) == 2`
- **Vị trí.** [tests/test_be_ingestion_search.py:108](../../../tests/test_be_ingestion_search.py#L108)

<a id="tests-test_be_ingestion_search-py-test_be32_commit_expands_weekly_occurrences_in_vn_time"></a>
<!-- def: tests/test_be_ingestion_search.py::test_BE32_commit_expands_weekly_occurrences_in_vn_time -->
#### `test_BE32_commit_expands_weekly_occurrences_in_vn_time`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE32 commit expands weekly occurrences in vn time.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `post`, `class_row`, `json`, `startswith`, `endswith`
- **Khẳng định (tự động dò, 5).** `res.status_code == 200`; `body['created_count'] == 4`; `first['start_time'].startswith('2026-09-07T07:30:00') and first['start_time'].endswith('+07:00')`
- **Vị trí.** [tests/test_be_ingestion_search.py:115](../../../tests/test_be_ingestion_search.py#L115)

<a id="tests-test_be_ingestion_search-py-test_be33_commit_stores_utc_and_links_course"></a>
<!-- def: tests/test_be_ingestion_search.py::test_BE33_commit_stores_utc_and_links_course -->
#### `test_BE33_commit_stores_utc_and_links_course`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE33 commit stores utc and links course.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `post`, `class_row`, `first`, `scalars`, `order_by`, `select`, `where`, `datetime`, `get`
- **Khẳng định (tự động dò, 2).** `ev.start_time == datetime(2026, 9, 7, 0, 30)`; `course.owner_id == alice.id and course.course_code == 'CSC10014'`
- **Vị trí.** [tests/test_be_ingestion_search.py:127](../../../tests/test_be_ingestion_search.py#L127)

<a id="tests-test_be_ingestion_search-py-test_be34_reimport_replaces_only_imported_events"></a>
<!-- def: tests/test_be_ingestion_search.py::test_BE34_reimport_replaces_only_imported_events -->
#### `test_BE34_reimport_replaces_only_imported_events`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE34 reimport replaces only imported events.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `Event`, `datetime`, `add`, `commit`, `post`, `class_row`, `all`, `scalars`, `select`, `where` …
- **Khẳng định (tự động dò, 2).** `{e.title for e in live} == {'Gym', 'New Course'}`; `old and all((e.deleted_at is not None for e in old))`
- **Vị trí.** [tests/test_be_ingestion_search.py:136](../../../tests/test_be_ingestion_search.py#L136)

<a id="tests-test_be_ingestion_search-py-test_be35_existing_calendar_conflicts_with_new_import"></a>
<!-- def: tests/test_be_ingestion_search.py::test_BE35_existing_calendar_conflicts_with_new_import -->
#### `test_BE35_existing_calendar_conflicts_with_new_import`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE35 existing calendar conflicts with new import.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `post`, `class_row`, `json`
- **Khẳng định (tự động dò, 1).** `len(res.json()['conflict_cards']) == 1`
- **Vị trí.** [tests/test_be_ingestion_search.py:151](../../../tests/test_be_ingestion_search.py#L151)

<a id="tests-test_be_ingestion_search-py-test_be36_users_cannot_see_each_others_calendar"></a>
<!-- def: tests/test_be_ingestion_search.py::test_BE36_users_cannot_see_each_others_calendar -->
#### `test_BE36_users_cannot_see_each_others_calendar`

- **Mục đích.** (docstring) anti-IDOR: Bob importing a class at Alice's hour must NOT be reported as a conflict.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `bob`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `post`, `class_row`, `json`
- **Khẳng định (tự động dò, 1).** `res.json()['conflict_cards'] == []`
- **Vị trí.** [tests/test_be_ingestion_search.py:158](../../../tests/test_be_ingestion_search.py#L158)

<a id="tests-test_be_ingestion_search-py-test_be37_replace_flag_never_touches_other_users"></a>
<!-- def: tests/test_be_ingestion_search.py::test_BE37_replace_flag_never_touches_other_users -->
#### `test_BE37_replace_flag_never_touches_other_users`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE37 replace flag never touches other users.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `bob`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `post`, `class_row`, `all`, `scalars`, `select`, `where`, `is_`
- **Khẳng định (tự động dò, 1).** `len(alive) == 4`
- **Vị trí.** [tests/test_be_ingestion_search.py:165](../../../tests/test_be_ingestion_search.py#L165)

<a id="tests-test_be_ingestion_search-py-test_be38_commit_rejects_malformed_rows"></a>
<!-- def: tests/test_be_ingestion_search.py::test_BE38_commit_rejects_malformed_rows -->
#### `test_BE38_commit_rejects_malformed_rows`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE38 commit rejects malformed rows.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `patch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `class_row`, `post`
- **Khẳng định (tự động dò, 1).** `res.status_code == 422`
- **Vị trí.** [tests/test_be_ingestion_search.py:176](../../../tests/test_be_ingestion_search.py#L176)

<a id="tests-test_be_ingestion_search-py-test_be39_find_free_slots_returns_gaps_between_events"></a>
<!-- def: tests/test_be_ingestion_search.py::test_BE39_find_free_slots_returns_gaps_between_events -->
#### `test_BE39_find_free_slots_returns_gaps_between_events`

- **Mục đích.** (docstring) P1-5: free windows between events, never overlapping a hard event.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `EventDomain`, `datetime`, `find_free_slots`, `all`, `duration_minutes`, `any`, `overlaps`, `to_slot`
- **Khẳng định (tự động dò, 2).** `slots and all((isinstance(s, TimeSlot) and s.duration_minutes() >= 60 for s in slots))`; `not any((s.overlaps(busy[0].to_slot()) for s in slots))`
- **Vị trí.** [tests/test_be_ingestion_search.py:183](../../../tests/test_be_ingestion_search.py#L183)

<a id="tests-test_be_ingestion_search-py-test_be40_availability_engine_meets_200ms_budget_for_a_semester"></a>
<!-- def: tests/test_be_ingestion_search.py::test_BE40_availability_engine_meets_200ms_budget_for_a_semester -->
#### `test_BE40_availability_engine_meets_200ms_budget_for_a_semester`

- **Mục đích.** (docstring) P1-5 performance criterion: one semester (~15 weeks x 20 classes) in < 200 ms.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `EventDomain`, `datetime`, `perf_counter`, `find_free_slots`
- **Khẳng định (tự động dò, 1).** `_time.perf_counter() - t0 < 0.2`
- **Vị trí.** [tests/test_be_ingestion_search.py:196](../../../tests/test_be_ingestion_search.py#L196)

<a id="tests-test_be_ingestion_search-py-_seed_search_events"></a>
<!-- def: tests/test_be_ingestion_search.py::_seed_search_events -->
#### `_seed_search_events`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: seed search events.
- **Input/Output (tự động dò).** Vào: `db`, `owner_id`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `datetime`, `add`, `Event`, `to_db_utc`, `timedelta`, `commit`
- **Vị trí.** [tests/test_be_ingestion_search.py:210](../../../tests/test_be_ingestion_search.py#L210)

<a id="tests-test_be_ingestion_search-py-test_be41_deadline_words_find_deadline_events"></a>
<!-- def: tests/test_be_ingestion_search.py::test_BE41_deadline_words_find_deadline_events -->
#### `test_BE41_deadline_words_find_deadline_events`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE41 deadline words find deadline events.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `db`, `query`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `_seed_search_events`, `get`, `json`
- **Khẳng định (tự động dò, 1).** `[e['title'] for e in res['events']] == ['Nộp báo cáo đồ án']`
- **Vị trí.** [tests/test_be_ingestion_search.py:220](../../../tests/test_be_ingestion_search.py#L220)

<a id="tests-test_be_ingestion_search-py-test_be42_a_day_query_returns_that_days_events"></a>
<!-- def: tests/test_be_ingestion_search.py::test_BE42_a_day_query_returns_that_days_events -->
#### `test_BE42_a_day_query_returns_that_days_events`

- **Mục đích.** (suy từ tên) Kiểm chứng: BE42 a day query returns that days events.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_seed_search_events`, `get`, `json`
- **Khẳng định (tự động dò, 1).** `[e['title'] for e in res['events']] == ['Nộp báo cáo đồ án']`
- **Vị trí.** [tests/test_be_ingestion_search.py:226](../../../tests/test_be_ingestion_search.py#L226)

<a id="tests-test_be_oauth-py"></a>
<!-- file: tests/test_be_oauth.py -->
## `tests/test_be_oauth.py`

OA-01..09: OAuth với provider giả. Không chạm mạng, nên **không** chứng minh chạy được với provider thật.

- **File:** [tests/test_be_oauth.py](../../../tests/test_be_oauth.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/models.py`, `sourceCode/BE/routers/oauth.py`, `sourceCode/BE/services/security.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_be_oauth-py-_creds"></a>
<!-- def: tests/test_be_oauth.py::_creds -->
#### `_creds`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: creds.
- **Input/Output (tự động dò).** Vào: `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `fixture`, `setenv`, `lower`
- **Vị trí.** [tests/test_be_oauth.py:17](../../../tests/test_be_oauth.py#L17)

<a id="tests-test_be_oauth-py-fake_provider"></a>
<!-- def: tests/test_be_oauth.py::fake_provider -->
#### `fake_provider`

- **Mục đích.** (docstring) replace the outbound HTTP client with a fake that answers the token and profile calls.
- **Input/Output (tự động dò).** Vào: `monkeypatch`, `profile`, `token_status`, `access`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `append`, `endswith`, `Response`, `setattr`, `REAL`, `MockTransport`
- **Vị trí.** [tests/test_be_oauth.py:23](../../../tests/test_be_oauth.py#L23)

<a id="tests-test_be_oauth-py-fake_provider-handler"></a>
<!-- def: tests/test_be_oauth.py::fake_provider.handler -->
#### `fake_provider.handler`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: handler.
- **Input/Output (tự động dò).** Vào: `request`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `append`, `endswith`, `Response`
- **Vị trí.** [tests/test_be_oauth.py:27](../../../tests/test_be_oauth.py#L27)

<a id="tests-test_be_oauth-py-start"></a>
<!-- def: tests/test_be_oauth.py::start -->
#### `start`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: start.
- **Input/Output (tự động dò).** Vào: `client`, `provider`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `get`, `json`
- **Khẳng định (tự động dò, 1).** `res.status_code == 200`
- **Vị trí.** [tests/test_be_oauth.py:37](../../../tests/test_be_oauth.py#L37)

<a id="tests-test_be_oauth-py-exchange"></a>
<!-- def: tests/test_be_oauth.py::exchange -->
#### `exchange`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: exchange.
- **Input/Output (tự động dò).** Vào: `client`, `state`, `provider`, `code`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `post`
- **Vị trí.** [tests/test_be_oauth.py:43](../../../tests/test_be_oauth.py#L43)

<a id="tests-test_be_oauth-py-test_oa01_start_returns_consent_url_with_client_id_scope_and_state"></a>
<!-- def: tests/test_be_oauth.py::test_OA01_start_returns_consent_url_with_client_id_scope_and_state -->
#### `test_OA01_start_returns_consent_url_with_client_id_scope_and_state`

- **Mục đích.** (suy từ tên) Kiểm chứng: OA01 start returns consent url with client id scope and state.
- **Input/Output (tự động dò).** Vào: `client`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `start`, `startswith`
- **Khẳng định (tự động dò, 3).** `body['authorize_url'].startswith('https://accounts.google.com/') and 'client_id=google-id' in body[…`; `'scope=openid' in body['authorize_url'] and body['state'] in body['authorize_url']`; `start(client, 'github')['authorize_url'].startswith('https://github.com/login/oauth/authorize')`
- **Vị trí.** [tests/test_be_oauth.py:47](../../../tests/test_be_oauth.py#L47)

<a id="tests-test_be_oauth-py-test_oa02_unknown_provider_is_404_and_unconfigured_provider_is_503"></a>
<!-- def: tests/test_be_oauth.py::test_OA02_unknown_provider_is_404_and_unconfigured_provider_is_503 -->
#### `test_OA02_unknown_provider_is_404_and_unconfigured_provider_is_503`

- **Mục đích.** (suy từ tên) Kiểm chứng: OA02 unknown provider is 404 and unconfigured provider is 503.
- **Input/Output (tự động dò).** Vào: `client`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `get`, `delenv`
- **Khẳng định (tự động dò, 2).** `client.get('/api/v1/auth/oauth/facebook/start', params={'redirect_uri': 'x'}).status_code == 404`; `client.get('/api/v1/auth/oauth/github/start', params={'redirect_uri': 'x'}).status_code == 503`
- **Vị trí.** [tests/test_be_oauth.py:54](../../../tests/test_be_oauth.py#L54)

<a id="tests-test_be_oauth-py-test_oa03_first_google_login_creates_user_identity_and_default_preferences"></a>
<!-- def: tests/test_be_oauth.py::test_OA03_first_google_login_creates_user_identity_and_default_preferences -->
#### `test_OA03_first_google_login_creates_user_identity_and_default_preferences`

- **Mục đích.** (suy từ tên) Kiểm chứng: OA03 first google login creates user identity and default preferences.
- **Input/Output (tự động dò).** Vào: `client`, `db`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `fake_provider`, `exchange`, `start`, `json`, `scalar`, `select`, `where`
- **Khẳng định (tự động dò, 4).** `res.status_code == 200`; `out['is_new_user'] is True and out['display_name'] == 'Nguyễn An'`; `ident.provider_user_id == 'g-1001' and ident.hashed_password is None and (ident.user_id == out['use…`
- **Vị trí.** [tests/test_be_oauth.py:60](../../../tests/test_be_oauth.py#L60)

<a id="tests-test_be_oauth-py-test_oa04_second_login_reuses_the_account_and_token_works"></a>
<!-- def: tests/test_be_oauth.py::test_OA04_second_login_reuses_the_account_and_token_works -->
#### `test_OA04_second_login_reuses_the_account_and_token_works`

- **Mục đích.** (suy từ tên) Kiểm chứng: OA04 second login reuses the account and token works.
- **Input/Output (tự động dò).** Vào: `client`, `db`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `fake_provider`, `exchange`, `json`, `start`, `all`, `scalars`, `select`, `get`
- **Khẳng định (tự động dò, 3).** `second['is_new_user'] is False and second['user_id'] == first['user_id']`; `len(db.scalars(select(User)).all()) == 1`; `me.status_code == 200`
- **Vị trí.** [tests/test_be_oauth.py:71](../../../tests/test_be_oauth.py#L71)

<a id="tests-test_be_oauth-py-test_oa05_github_numeric_id_is_stored_as_text"></a>
<!-- def: tests/test_be_oauth.py::test_OA05_github_numeric_id_is_stored_as_text -->
#### `test_OA05_github_numeric_id_is_stored_as_text`

- **Mục đích.** (suy từ tên) Kiểm chứng: OA05 github numeric id is stored as text.
- **Input/Output (tự động dò).** Vào: `client`, `db`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `fake_provider`, `exchange`, `json`, `start`, `scalar`, `select`, `where`
- **Khẳng định (tự động dò, 2).** `out['display_name'] == 'octo'`; `db.scalar(select(AuthIdentity).where(AuthIdentity.provider == AuthProvider.GITHUB)).provider_user_i…`
- **Vị trí.** [tests/test_be_oauth.py:81](../../../tests/test_be_oauth.py#L81)

<a id="tests-test_be_oauth-py-test_oa06_bad_expired_or_wrong_provider_state_is_rejected"></a>
<!-- def: tests/test_be_oauth.py::test_OA06_bad_expired_or_wrong_provider_state_is_rejected -->
#### `test_OA06_bad_expired_or_wrong_provider_state_is_rejected`

- **Mục đích.** (suy từ tên) Kiểm chứng: OA06 bad expired or wrong provider state is rejected.
- **Input/Output (tự động dò).** Vào: `client`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `fake_provider`, `exchange`, `encode`, `start`
- **Khẳng định (tự động dò, 3).** `exchange(client, 'not-a-jwt').status_code == 400`; `exchange(client, expired).status_code == 400`; `exchange(client, start(client, 'github')['state'], provider='google').status_code == 400`
- **Vị trí.** [tests/test_be_oauth.py:88](../../../tests/test_be_oauth.py#L88)

<a id="tests-test_be_oauth-py-test_oa07_a_login_token_cannot_be_used_as_oauth_state"></a>
<!-- def: tests/test_be_oauth.py::test_OA07_a_login_token_cannot_be_used_as_oauth_state -->
#### `test_OA07_a_login_token_cannot_be_used_as_oauth_state`

- **Mục đích.** (suy từ tên) Kiểm chứng: OA07 a login token cannot be used as oauth state.
- **Input/Output (tự động dò).** Vào: `client`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `fake_provider`, `exchange`, `create_access_token`
- **Khẳng định (tự động dò, 1).** `exchange(client, create_access_token(1)).status_code == 400`
- **Vị trí.** [tests/test_be_oauth.py:96](../../../tests/test_be_oauth.py#L96)

<a id="tests-test_be_oauth-py-test_oa08_provider_errors_become_401_or_502_never_500"></a>
<!-- def: tests/test_be_oauth.py::test_OA08_provider_errors_become_401_or_502_never_500 -->
#### `test_OA08_provider_errors_become_401_or_502_never_500`

- **Mục đích.** (suy từ tên) Kiểm chứng: OA08 provider errors become 401 or 502 never 500.
- **Input/Output (tự động dò).** Vào: `client`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `fake_provider`, `exchange`, `start`, `ConnectError`, `setattr`, `REAL`, `MockTransport`
- **Khẳng định (tự động dò, 3).** `exchange(client, start(client)['state']).status_code == 502`; `exchange(client, start(client)['state']).status_code == 502`; `exchange(client, start(client)['state']).status_code == 502`
- **Vị trí.** [tests/test_be_oauth.py:101](../../../tests/test_be_oauth.py#L101)

<a id="tests-test_be_oauth-py-test_oa08_provider_errors_become_401_or_502_never_500-boom"></a>
<!-- def: tests/test_be_oauth.py::test_OA08_provider_errors_become_401_or_502_never_500.boom -->
#### `test_OA08_provider_errors_become_401_or_502_never_500.boom`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: boom.
- **Input/Output (tự động dò).** Vào: `request`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ConnectError`
- **Vị trí.** [tests/test_be_oauth.py:107](../../../tests/test_be_oauth.py#L107)

<a id="tests-test_be_oauth-py-test_oa09_secret_is_sent_to_the_provider_only_and_never_returned"></a>
<!-- def: tests/test_be_oauth.py::test_OA09_secret_is_sent_to_the_provider_only_and_never_returned -->
#### `test_OA09_secret_is_sent_to_the_provider_only_and_never_returned`

- **Mục đích.** (suy từ tên) Kiểm chứng: OA09 secret is sent to the provider only and never returned.
- **Input/Output (tự động dò).** Vào: `client`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `fake_provider`, `exchange`, `start`, `next`, `endswith`
- **Khẳng định (tự động dò, 2).** `b'google-secret' in token_call.content and b'one-time-code' in token_call.content`; `'google-secret' not in res.text and 'tok123' not in res.text`
- **Vị trí.** [tests/test_be_oauth.py:114](../../../tests/test_be_oauth.py#L114)

<a id="tests-test_be_proposals-py"></a>
<!-- file: tests/test_be_proposals.py -->
## `tests/test_be_proposals.py`

PR-01..12: vòng đời proposal qua API và manual picker.

- **File:** [tests/test_be_proposals.py](../../../tests/test_be_proposals.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_be_proposals-py-make_proposal"></a>
<!-- def: tests/test_be_proposals.py::make_proposal -->
#### `make_proposal`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: make proposal.
- **Input/Output (tự động dò).** Vào: `client`, `acc`, `monkeypatch`, `extra`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `llm`, `reply`, `understand`, `json`
- **Khẳng định (tự động dò, 1).** `res.status_code == 200`
- **Vị trí.** [tests/test_be_proposals.py:13](../../../tests/test_be_proposals.py#L13)

<a id="tests-test_be_proposals-py-test_pr01_understand_returns_a_proposal_and_writes_no_event"></a>
<!-- def: tests/test_be_proposals.py::test_PR01_understand_returns_a_proposal_and_writes_no_event -->
#### `test_PR01_understand_returns_a_proposal_and_writes_no_event`

- **Mục đích.** (suy từ tên) Kiểm chứng: PR01 understand returns a proposal and writes no event.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `db`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `make_proposal`, `fromisoformat`, `timedelta`, `utcoffset`, `all`, `scalars`, `select`
- **Khẳng định (tự động dò, 3).** `p['status'] == 'PROPOSED' and p['task_title'] == 'làm đồ án' and (p['duration_minutes'] == 120)`; `end - start == timedelta(minutes=120) and start.minute % 15 == 0 and (start.utcoffset() == timedelt…`; `db.scalars(select(Event)).all() == []`
- **Vị trí.** [tests/test_be_proposals.py:20](../../../tests/test_be_proposals.py#L20)

<a id="tests-test_be_proposals-py-test_pr02_confirm_creates_task_event_reminder_and_updates_task"></a>
<!-- def: tests/test_be_proposals.py::test_PR02_confirm_creates_task_event_reminder_and_updates_task -->
#### `test_PR02_confirm_creates_task_event_reminder_and_updates_task`

- **Mục đích.** (suy từ tên) Kiểm chứng: PR02 confirm creates task event reminder and updates task.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `db`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `make_proposal`, `post`, `json`, `one`, `scalars`, `select`, `get`
- **Khẳng định (tự động dò, 6).** `res.status_code == 200`; `ev.kind == EventKind.TASK and ev.source == EventSource.AI_CREATED and (ev.proposal_id == pid)`; `db.scalars(select(Reminder)).one().event_id == ev.id`
- **Vị trí.** [tests/test_be_proposals.py:29](../../../tests/test_be_proposals.py#L29)

<a id="tests-test_be_proposals-py-test_pr03_confirm_twice_is_rejected_with_409"></a>
<!-- def: tests/test_be_proposals.py::test_PR03_confirm_twice_is_rejected_with_409 -->
#### `test_PR03_confirm_twice_is_rejected_with_409`

- **Mục đích.** (suy từ tên) Kiểm chứng: PR03 confirm twice is rejected with 409.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `make_proposal`, `post`
- **Khẳng định (tự động dò, 2).** `client.post(f'/api/v1/proposals/{pid}/confirm', headers=alice.h).status_code == 200`; `client.post(f'/api/v1/proposals/{pid}/confirm', headers=alice.h).status_code == 409`
- **Vị trí.** [tests/test_be_proposals.py:42](../../../tests/test_be_proposals.py#L42)

<a id="tests-test_be_proposals-py-test_pr04_confirm_revalidates_conflicts_if_calendar_changed"></a>
<!-- def: tests/test_be_proposals.py::test_PR04_confirm_revalidates_conflicts_if_calendar_changed -->
#### `test_PR04_confirm_revalidates_conflicts_if_calendar_changed`

- **Mục đích.** (suy từ tên) Kiểm chứng: PR04 confirm revalidates conflicts if calendar changed.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `db`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `make_proposal`, `fromisoformat`, `add`, `Event`, `to_db_utc`, `timedelta`, `commit`, `post`, `json`, `all` …
- **Khẳng định (tự động dò, 3).** `res.status_code == 409 and 'Thi giữa kỳ' in res.json()['detail']`; `db.scalars(select(Event).where(Event.kind == EventKind.TASK)).all() == []`; `db.get(Proposal, p['id']).status == ProposalStatus.PROPOSED`
- **Vị trí.** [tests/test_be_proposals.py:48](../../../tests/test_be_proposals.py#L48)

<a id="tests-test_be_proposals-py-test_pr05_reject_marks_rejected_and_leaves_calendar_empty"></a>
<!-- def: tests/test_be_proposals.py::test_PR05_reject_marks_rejected_and_leaves_calendar_empty -->
#### `test_PR05_reject_marks_rejected_and_leaves_calendar_empty`

- **Mục đích.** (suy từ tên) Kiểm chứng: PR05 reject marks rejected and leaves calendar empty.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `db`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `make_proposal`, `post`, `json`, `all`, `scalars`, `select`
- **Khẳng định (tự động dò, 3).** `res.status_code == 200 and res.json()['status'] == 'REJECTED'`; `db.scalars(select(Event)).all() == []`; `client.post(f'/api/v1/proposals/{pid}/confirm', headers=alice.h).status_code == 409`
- **Vị trí.** [tests/test_be_proposals.py:60](../../../tests/test_be_proposals.py#L60)

<a id="tests-test_be_proposals-py-test_pr06_other_users_cannot_see_or_change_a_proposal"></a>
<!-- def: tests/test_be_proposals.py::test_PR06_other_users_cannot_see_or_change_a_proposal -->
#### `test_PR06_other_users_cannot_see_or_change_a_proposal`

- **Mục đích.** (suy từ tên) Kiểm chứng: PR06 other users cannot see or change a proposal.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `bob`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `make_proposal`, `getattr`
- **Khẳng định (tự động dò, 1).** `getattr(client, method)(path, headers=bob.h).status_code == 404`
- **Vị trí.** [tests/test_be_proposals.py:68](../../../tests/test_be_proposals.py#L68)

<a id="tests-test_be_proposals-py-test_pr07_reschedule_creates_child_proposal_for_same_task_at_new_slot"></a>
<!-- def: tests/test_be_proposals.py::test_PR07_reschedule_creates_child_proposal_for_same_task_at_new_slot -->
#### `test_PR07_reschedule_creates_child_proposal_for_same_task_at_new_slot`

- **Mục đích.** (suy từ tên) Kiểm chứng: PR07 reschedule creates child proposal for same task at new slot.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `db`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `make_proposal`, `llm`, `reply`, `understand`, `json`, `fromisoformat`, `get`
- **Khẳng định (tự động dò, 6).** `res.status_code == 200`; `new['parent_id'] == first['id'] and new['task_id'] == first['task_id'] and (new['task_title'] == 'l…`; `new['start_time'] != first['start_time']`
- **Vị trí.** [tests/test_be_proposals.py:75](../../../tests/test_be_proposals.py#L75)

<a id="tests-test_be_proposals-py-test_pr08_new_root_prompt_abandons_the_pending_proposal"></a>
<!-- def: tests/test_be_proposals.py::test_PR08_new_root_prompt_abandons_the_pending_proposal -->
#### `test_PR08_new_root_prompt_abandons_the_pending_proposal`

- **Mục đích.** (suy từ tên) Kiểm chứng: PR08 new root prompt abandons the pending proposal.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `db`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `make_proposal`, `get`
- **Khẳng định (tự động dò, 2).** `second['abandoned_proposals'] == 1`; `db.get(Proposal, first['id']).status == ProposalStatus.ABANDONED`
- **Vị trí.** [tests/test_be_proposals.py:88](../../../tests/test_be_proposals.py#L88)

<a id="tests-test_be_proposals-py-test_pr09_ai_down_gives_fallback_and_no_proposal"></a>
<!-- def: tests/test_be_proposals.py::test_PR09_ai_down_gives_fallback_and_no_proposal -->
#### `test_PR09_ai_down_gives_fallback_and_no_proposal`

- **Mục đích.** (suy từ tên) Kiểm chứng: PR09 ai down gives fallback and no proposal.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `json`, `understand`
- **Khẳng định (tự động dò, 1).** `body['nlu']['fallback_mode'] is True and body['proposal'] is None and body['message']`
- **Vị trí.** [tests/test_be_proposals.py:95](../../../tests/test_be_proposals.py#L95)

<a id="tests-test_be_proposals-py-test_pr10_manual_pick_places_task_at_gap_start_with_source_manual"></a>
<!-- def: tests/test_be_proposals.py::test_PR10_manual_pick_places_task_at_gap_start_with_source_manual -->
#### `test_PR10_manual_pick_places_task_at_gap_start_with_source_manual`

- **Mục đích.** (suy từ tên) Kiểm chứng: PR10 manual pick places task at gap start with source manual.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `replace`, `now`, `timedelta`, `post`, `isoformat`, `one`, `scalars`, `select`
- **Khẳng định (tự động dò, 4).** `res.status_code == 201`; `ev.source == EventSource.MANUAL and ev.kind == EventKind.TASK`; `ev.end_time - ev.start_time == timedelta(hours=3)`
- **Vị trí.** [tests/test_be_proposals.py:100](../../../tests/test_be_proposals.py#L100)

<a id="tests-test_be_proposals-py-test_pr11_manual_pick_validates_slot_length_and_grid"></a>
<!-- def: tests/test_be_proposals.py::test_PR11_manual_pick_validates_slot_length_and_grid -->
#### `test_PR11_manual_pick_validates_slot_length_and_grid`

- **Mục đích.** (suy từ tên) Kiểm chứng: PR11 manual pick validates slot length and grid.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `replace`, `now`, `timedelta`, `isoformat`, `post`
- **Khẳng định (tự động dò, 2).** `client.post('/api/v1/proposals/manual', headers=alice.h, json=short).status_code == 422`; `client.post('/api/v1/proposals/manual', headers=alice.h, json=off_grid).status_code == 422`
- **Vị trí.** [tests/test_be_proposals.py:112](../../../tests/test_be_proposals.py#L112)

<a id="tests-test_be_proposals-py-test_pr12_manual_pick_cannot_overlap_an_existing_class"></a>
<!-- def: tests/test_be_proposals.py::test_PR12_manual_pick_cannot_overlap_an_existing_class -->
#### `test_PR12_manual_pick_cannot_overlap_an_existing_class`

- **Mục đích.** (suy từ tên) Kiểm chứng: PR12 manual pick cannot overlap an existing class.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `replace`, `now`, `timedelta`, `add`, `Event`, `to_db_utc`, `commit`, `post`, `isoformat`, `json` …
- **Khẳng định (tự động dò, 2).** `res.status_code == 409 and 'Toán' in res.json()['detail']`; `db.scalars(select(Task)).all() == []`
- **Vị trí.** [tests/test_be_proposals.py:120](../../../tests/test_be_proposals.py#L120)

<a id="tests-test_be_rag_timetable-py"></a>
<!-- file: tests/test_be_rag_timetable.py -->
## `tests/test_be_rag_timetable.py`

RG-01..05: lịch đã xác nhận được index để truy hồi.

- **File:** [tests/test_be_rag_timetable.py](../../../tests/test_be_rag_timetable.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/services/rag.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_be_rag_timetable-py-commit"></a>
<!-- def: tests/test_be_rag_timetable.py::commit -->
#### `commit`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: commit.
- **Input/Output (tự động dò).** Vào: `client`, `acc`, `batch`, `rows`, `replace`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `post`
- **Khẳng định (tự động dò, 1).** `res.status_code == 200`
- **Vị trí.** [tests/test_be_rag_timetable.py:6](../../../tests/test_be_rag_timetable.py#L6)

<a id="tests-test_be_rag_timetable-py-test_rg01_commit_indexes_the_timetable_and_retrieval_finds_the_class"></a>
<!-- def: tests/test_be_rag_timetable.py::test_RG01_commit_indexes_the_timetable_and_retrieval_finds_the_class -->
#### `test_RG01_commit_indexes_the_timetable_and_retrieval_finds_the_class`

- **Mục đích.** (suy từ tên) Kiểm chứng: RG01 commit indexes the timetable and retrieval finds the class.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `commit`, `class_row`, `retrieve`
- **Khẳng định (tự động dò, 2).** `hits and 'Computational Thinking' in hits[0].text and ('Thứ 2' in hits[0].text) and ('B11.02' in hi…`; `hits[0].source == 'timetable-b1'`
- **Vị trí.** [tests/test_be_rag_timetable.py:13](../../../tests/test_be_rag_timetable.py#L13)

<a id="tests-test_be_rag_timetable-py-test_rg02_second_import_keeps_the_first_unless_replacing"></a>
<!-- def: tests/test_be_rag_timetable.py::test_RG02_second_import_keeps_the_first_unless_replacing -->
#### `test_RG02_second_import_keeps_the_first_unless_replacing`

- **Mục đích.** (suy từ tên) Kiểm chứng: RG02 second import keeps the first unless replacing.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `commit`, `class_row`, `VectorIndex`, `search`
- **Khẳng định (tự động dò, 2).** `{h.source for h in rag.VectorIndex(alice.id).search('class', 10)} == {'timetable-b1', 'timetable-b2…`; `{h.source for h in rag.VectorIndex(alice.id).search('class', 10)} == {'timetable-b3'}`
- **Vị trí.** [tests/test_be_rag_timetable.py:20](../../../tests/test_be_rag_timetable.py#L20)

<a id="tests-test_be_rag_timetable-py-test_rg03_each_user_has_a_private_index"></a>
<!-- def: tests/test_be_rag_timetable.py::test_RG03_each_user_has_a_private_index -->
#### `test_RG03_each_user_has_a_private_index`

- **Mục đích.** (suy từ tên) Kiểm chứng: RG03 each user has a private index.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `bob`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `commit`, `class_row`, `retrieve`
- **Khẳng định (tự động dò, 1).** `rag.retrieve(bob.id, 'Secret Seminar', k=3) == []`
- **Vị trí.** [tests/test_be_rag_timetable.py:28](../../../tests/test_be_rag_timetable.py#L28)

<a id="tests-test_be_rag_timetable-py-test_rg04_indexing_failure_never_breaks_the_import"></a>
<!-- def: tests/test_be_rag_timetable.py::test_RG04_indexing_failure_never_breaks_the_import -->
#### `test_RG04_indexing_failure_never_breaks_the_import`

- **Mục đích.** (suy từ tên) Kiểm chứng: RG04 indexing failure never breaks the import.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `setattr`, `throw`, `OSError`, `commit`, `json`, `class_row`
- **Khẳng định (tự động dò, 1).** `commit(client, alice, 'b1', [class_row()]).json()['created_count'] > 0`
- **Vị trí.** [tests/test_be_rag_timetable.py:33](../../../tests/test_be_rag_timetable.py#L33)

<a id="tests-test_be_rag_timetable-py-test_rg05_row_description_is_readable_vietnamese_with_dates"></a>
<!-- def: tests/test_be_rag_timetable.py::test_RG05_row_description_is_readable_vietnamese_with_dates -->
#### `test_RG05_row_description_is_readable_vietnamese_with_dates`

- **Mục đích.** (suy từ tên) Kiểm chứng: RG05 row description is readable vietnamese with dates.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `SimpleNamespace`, `time`, `date`, `describe_timetable_row`
- **Khẳng định (tự động dò, 1).** `rag.describe_timetable_row(row) == 'X1 Lab (CLASS): Thứ 7 07:30-09:00, từ 2026-09-07 đến 2026-12-01'`
- **Vị trí.** [tests/test_be_rag_timetable.py:38](../../../tests/test_be_rag_timetable.py#L38)

<a id="tests-test_be_scheduling-py"></a>
<!-- file: tests/test_be_scheduling.py -->
## `tests/test_be_scheduling.py`

SC: chia nhỏ task và hàng đợi ưu tiên.

- **File:** [tests/test_be_scheduling.py](../../../tests/test_be_scheduling.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/services/proposals.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_be_scheduling-py-gap"></a>
<!-- def: tests/test_be_scheduling.py::gap -->
#### `gap`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: gap.
- **Input/Output (tự động dò).** Vào: `start_min` (`int`), `length_min` (`int`). Ra: `TimeSlot`.
- **Lời gọi theo thứ tự (tự động dò).** `timedelta`, `TimeSlot`
- **Vị trí.** [tests/test_be_scheduling.py:14](../../../tests/test_be_scheduling.py#L14)

<a id="tests-test_be_scheduling-py-mins"></a>
<!-- def: tests/test_be_scheduling.py::mins -->
#### `mins`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: mins.
- **Input/Output (tự động dò).** Vào: `slots`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `duration_minutes`
- **Vị trí.** [tests/test_be_scheduling.py:19](../../../tests/test_be_scheduling.py#L19)

<a id="tests-test_be_scheduling-py-test_sc01_split_uses_two_small_gaps_when_no_gap_is_long_enough"></a>
<!-- def: tests/test_be_scheduling.py::test_SC01_split_uses_two_small_gaps_when_no_gap_is_long_enough -->
#### `test_SC01_split_uses_two_small_gaps_when_no_gap_is_long_enough`

- **Mục đích.** (suy từ tên) Kiểm chứng: SC01 split uses two small gaps when no gap is long enough.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `split_task`, `gap`, `mins`
- **Khẳng định (tự động dò, 1).** `mins(pieces) == [60, 60] and pieces[0].start < pieces[1].start`
- **Vị trí.** [tests/test_be_scheduling.py:24](../../../tests/test_be_scheduling.py#L24)

<a id="tests-test_be_scheduling-py-test_sc02_split_respects_the_longest_block_cap"></a>
<!-- def: tests/test_be_scheduling.py::test_SC02_split_respects_the_longest_block_cap -->
#### `test_SC02_split_respects_the_longest_block_cap`

- **Mục đích.** (suy từ tên) Kiểm chứng: SC02 split respects the longest block cap.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `split_task`, `gap`, `sum`, `mins`, `max`
- **Khẳng định (tự động dò, 1).** `sum(mins(pieces)) == 400 and max(mins(pieces)) <= 180`
- **Vị trí.** [tests/test_be_scheduling.py:29](../../../tests/test_be_scheduling.py#L29)

<a id="tests-test_be_scheduling-py-test_sc03_split_avoids_a_tiny_last_piece"></a>
<!-- def: tests/test_be_scheduling.py::test_SC03_split_avoids_a_tiny_last_piece -->
#### `test_SC03_split_avoids_a_tiny_last_piece`

- **Mục đích.** (suy từ tên) Kiểm chứng: SC03 split avoids a tiny last piece.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `split_task`, `gap`, `sum`, `mins`, `min`
- **Khẳng định (tự động dò, 1).** `sum(mins(pieces)) == 190 and min(mins(pieces)) >= 30`
- **Vị trí.** [tests/test_be_scheduling.py:34](../../../tests/test_be_scheduling.py#L34)

<a id="tests-test_be_scheduling-py-test_sc04_split_fails_when_free_time_is_not_enough_and_never_overlaps"></a>
<!-- def: tests/test_be_scheduling.py::test_SC04_split_fails_when_free_time_is_not_enough_and_never_overlaps -->
#### `test_SC04_split_fails_when_free_time_is_not_enough_and_never_overlaps`

- **Mục đích.** (suy từ tên) Kiểm chứng: SC04 split fails when free time is not enough and never overlaps.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `split_task`, `gap`, `all`, `overlaps`, `enumerate`
- **Khẳng định (tự động dò, 2).** `split_task([gap(0, 60), gap(120, 30)], 120, cap=180) is None`; `pieces and all((not a.overlaps(b) for i, a in enumerate(pieces) for b in pieces[i + 1:]))`
- **Vị trí.** [tests/test_be_scheduling.py:39](../../../tests/test_be_scheduling.py#L39)

<a id="tests-test_be_scheduling-py-_fragment_tomorrow"></a>
<!-- def: tests/test_be_scheduling.py::_fragment_tomorrow -->
#### `_fragment_tomorrow`

- **Mục đích.** (docstring) tomorrow is fully booked except two 60-minute gaps (06:30-07:30 and 09:00-10:00).
- **Input/Output (tự động dò).** Vào: `db`, `user`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `scalar`, `select`, `where`, `replace`, `now`, `timedelta`, `add`, `Event`, `to_db_utc`, `commit`
- **Vị trí.** [tests/test_be_scheduling.py:46](../../../tests/test_be_scheduling.py#L46)

<a id="tests-test_be_scheduling-py-test_sc05_long_task_is_split_across_gaps_and_stored_in_extra_slots"></a>
<!-- def: tests/test_be_scheduling.py::test_SC05_long_task_is_split_across_gaps_and_stored_in_extra_slots -->
#### `test_SC05_long_task_is_split_across_gaps_and_stored_in_extra_slots`

- **Mục đích.** (suy từ tên) Kiểm chứng: SC05 long task is split across gaps and stored in extra slots.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `db`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_fragment_tomorrow`, `llm`, `reply`, `json`, `understand`, `fromisoformat`, `timedelta`, `lower`, `post`, `all` …
- **Khẳng định (tự động dò, 5).** `p is not None`; `first == timedelta(minutes=60) and len(p['extra_slots']) == 1 and ('split into 2 blocks' in p['rati…`; `res.status_code == 200`
- **Vị trí.** [tests/test_be_scheduling.py:57](../../../tests/test_be_scheduling.py#L57)

<a id="tests-test_be_scheduling-py-_task"></a>
<!-- def: tests/test_be_scheduling.py::_task -->
#### `_task`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: task.
- **Input/Output (tự động dò).** Vào: `client`, `acc`, `title`, `minutes`, `extra`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `post`, `json`
- **Khẳng định (tự động dò, 1).** `res.status_code == 201`
- **Vị trí.** [tests/test_be_scheduling.py:74](../../../tests/test_be_scheduling.py#L74)

<a id="tests-test_be_scheduling-py-test_sc06_priority_is_user_given_inferred_or_default"></a>
<!-- def: tests/test_be_scheduling.py::test_SC06_priority_is_user_given_inferred_or_default -->
#### `test_SC06_priority_is_user_given_inferred_or_default`

- **Mục đích.** (suy từ tên) Kiểm chứng: SC06 priority is user given inferred or default.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_task`
- **Khẳng định (tự động dò, 3).** `_task(client, alice, 'đọc sách', 60, priority=2)['priority_source'] == 'USER'`; `urgent['priority'] == 1 and urgent['priority_source'] == 'AI'`; `plain['priority'] == 3 and plain['priority_source'] == 'DEFAULT'`
- **Vị trí.** [tests/test_be_scheduling.py:80](../../../tests/test_be_scheduling.py#L80)

<a id="tests-test_be_scheduling-py-test_sc07_task_list_is_in_queue_order"></a>
<!-- def: tests/test_be_scheduling.py::test_SC07_task_list_is_in_queue_order -->
#### `test_SC07_task_list_is_in_queue_order`

- **Mục đích.** (suy từ tên) Kiểm chứng: SC07 task list is in queue order.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_task`, `get`, `json`
- **Khẳng định (tự động dò, 1).** `[t['title'] for t in client.get('/api/v1/tasks', headers=alice.h).json()] == ['a-high', 'b-mid', 'c…`
- **Vị trí.** [tests/test_be_scheduling.py:88](../../../tests/test_be_scheduling.py#L88)

<a id="tests-test_be_scheduling-py-test_sc08_schedule_serves_high_priority_first_and_drops_the_lowest"></a>
<!-- def: tests/test_be_scheduling.py::test_SC08_schedule_serves_high_priority_first_and_drops_the_lowest -->
#### `test_SC08_schedule_serves_high_priority_first_and_drops_the_lowest`

- **Mục đích.** (suy từ tên) Kiểm chứng: SC08 schedule serves high priority first and drops the lowest.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_fragment_tomorrow`, `date`, `isoformat`, `now`, `timedelta`, `_task`, `post`, `json`, `lower`, `sorted`
- **Khẳng định (tự động dò, 4).** `res.status_code == 200`; `[p['task_title'] for p in body['proposals']] == ['cao', 'vừa']`; `[u['task']['title'] for u in body['unscheduled']] == ['thấp'] and 'low-priority' in body['unschedul…`
- **Vị trí.** [tests/test_be_scheduling.py:95](../../../tests/test_be_scheduling.py#L95)

<a id="tests-test_be_scheduling-py-test_sc09_scheduled_tasks_are_not_scheduled_twice"></a>
<!-- def: tests/test_be_scheduling.py::test_SC09_scheduled_tasks_are_not_scheduled_twice -->
#### `test_SC09_scheduled_tasks_are_not_scheduled_twice`

- **Mục đích.** (suy từ tên) Kiểm chứng: SC09 scheduled tasks are not scheduled twice.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_fragment_tomorrow`, `date`, `isoformat`, `now`, `timedelta`, `_task`, `json`, `post`
- **Khẳng định (tự động dò, 2).** `len(first['proposals']) == 1`; `again['proposals'] == [] and again['unscheduled'] == []`
- **Vị trí.** [tests/test_be_scheduling.py:110](../../../tests/test_be_scheduling.py#L110)

<a id="tests-test_be_scheduling-py-test_sc10_tasks_are_private_and_soft_deleted"></a>
<!-- def: tests/test_be_scheduling.py::test_SC10_tasks_are_private_and_soft_deleted -->
#### `test_SC10_tasks_are_private_and_soft_deleted`

- **Mục đích.** (suy từ tên) Kiểm chứng: SC10 tasks are private and soft deleted.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `bob`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_task`, `patch`, `delete`, `json`, `get`
- **Khẳng định (tự động dò, 5).** `client.patch(f"/api/v1/tasks/{t['id']}", headers=bob.h, json={'priority': 1}).status_code == 404`; `client.delete(f"/api/v1/tasks/{t['id']}", headers=bob.h).status_code == 404`; `client.patch(f"/api/v1/tasks/{t['id']}", headers=alice.h, json={'priority': 1}).json()['priority_so…`
- **Vị trí.** [tests/test_be_scheduling.py:121](../../../tests/test_be_scheduling.py#L121)

<a id="tests-test_coverage_boost-py"></a>
<!-- file: tests/test_coverage_boost.py -->
## `tests/test_coverage_boost.py`

Test bổ sung độ phủ cho `routers/events.py` và `services/temporal.py`.

- **File:** [tests/test_coverage_boost.py](../../../tests/test_coverage_boost.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/services/temporal.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_coverage_boost-py-test_events_create_deadline_and_validation"></a>
<!-- def: tests/test_coverage_boost.py::test_events_create_deadline_and_validation -->
#### `test_events_create_deadline_and_validation`

- **Mục đích.** (suy từ tên) Kiểm chứng: events create deadline and validation.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `datetime`, `post`, `isoformat`, `json`
- **Khẳng định (tự động dò, 7).** `res.status_code == 201`; `ev['title'] == 'Team sync' and ev['room'] == 'B1.02' and (ev['is_important'] is True)`; `dl.status_code == 201`
- **Vị trí.** [tests/test_coverage_boost.py:14](../../../tests/test_coverage_boost.py#L14)

<a id="tests-test_coverage_boost-py-test_events_patch_delete_idor_and_hard_guard"></a>
<!-- def: tests/test_coverage_boost.py::test_events_patch_delete_idor_and_hard_guard -->
#### `test_events_patch_delete_idor_and_hard_guard`

- **Mục đích.** (suy từ tên) Kiểm chứng: events patch delete idor and hard guard.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `bob`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `datetime`, `json`, `post`, `isoformat`, `patch`, `timedelta`, `delete`, `Event`, `to_db_utc`, `add` …
- **Khẳng định (tự động dò, 10).** `p1.status_code == 200 and p1.json()['title'] == 'Deep Study' and (p1.json()['is_important'] is True)`; `p2.status_code == 200`; `p3.status_code == 200 and p3.json()['is_important'] is False`
- **Vị trí.** [tests/test_coverage_boost.py:74](../../../tests/test_coverage_boost.py#L74)

<a id="tests-test_coverage_boost-py-test_events_reminder_audit_and_user_preferences"></a>
<!-- def: tests/test_coverage_boost.py::test_events_reminder_audit_and_user_preferences -->
#### `test_events_reminder_audit_and_user_preferences`

- **Mục đích.** (suy từ tên) Kiểm chứng: events reminder audit and user preferences.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `datetime`, `json`, `post`, `isoformat`, `get`
- **Khẳng định (tự động dò, 5).** `r1.status_code == 200 and r1.json()['offset_minutes'] == 15`; `r2.status_code == 200 and r2.json()['offset_minutes'] == 45`; `g1.status_code == 200 and 'sleep_start' in g1.json()`
- **Vị trí.** [tests/test_coverage_boost.py:158](../../../tests/test_coverage_boost.py#L158)

<a id="tests-test_coverage_boost-py-test_temporal_resolve_date_hint_branches"></a>
<!-- def: tests/test_coverage_boost.py::test_temporal_resolve_date_hint_branches -->
#### `test_temporal_resolve_date_hint_branches`

- **Mục đích.** (suy từ tên) Kiểm chứng: temporal resolve date hint branches.
- **Input/Output (tự động dò).** Vào: `hint`, `expect_clarify`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `resolve_date_hint`
- **Khẳng định (tự động dò, 3).** `res.clarification_question is not None`; `res.clarification_question is None`; `res.start <= res.end`
- **Vị trí.** [tests/test_coverage_boost.py:242](../../../tests/test_coverage_boost.py#L242)

<a id="tests-test_crypto-py"></a>
<!-- file: tests/test_crypto.py -->
## `tests/test_crypto.py`

Fernet trong `services.privacy` và index RAG mã hóa: round-trip, sai khóa, hỏng dữ liệu.

- **File:** [tests/test_crypto.py](../../../tests/test_crypto.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/services/privacy.py`, `sourceCode/BE/services/rag.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_crypto-py-fixed_key"></a>
<!-- def: tests/test_crypto.py::fixed_key -->
#### `fixed_key`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: fixed key.
- **Input/Output (tự động dò).** Vào: `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `fixture`, `setenv`
- **Vị trí.** [tests/test_crypto.py:33](../../../tests/test_crypto.py#L33)

<a id="tests-test_crypto-py-testroundtrip"></a>
<!-- def: tests/test_crypto.py::TestRoundTrip -->
#### `TestRoundTrip`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `TestRoundTrip`.
- **Input/Output (tự động dò).** Method: `test_decrypt_of_encrypt_is_identity`, `test_random_strings_round_trip`, `test_token_is_ascii_and_not_the_plaintext`, `test_same_plaintext_gives_different_tokens`.
- **Vị trí.** [tests/test_crypto.py:51](../../../tests/test_crypto.py#L51)

<a id="tests-test_crypto-py-testroundtrip-test_decrypt_of_encrypt_is_identity"></a>
<!-- def: tests/test_crypto.py::TestRoundTrip.test_decrypt_of_encrypt_is_identity -->
#### `TestRoundTrip.test_decrypt_of_encrypt_is_identity`

- **Mục đích.** (suy từ tên) Kiểm chứng: decrypt of encrypt is identity.
- **Input/Output (tự động dò).** Vào: `text`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `decrypt_text`, `encrypt_text`
- **Khẳng định (tự động dò, 1).** `decrypt_text(encrypt_text(text)) == text`
- **Vị trí.** [tests/test_crypto.py:53](../../../tests/test_crypto.py#L53)

<a id="tests-test_crypto-py-testroundtrip-test_random_strings_round_trip"></a>
<!-- def: tests/test_crypto.py::TestRoundTrip.test_random_strings_round_trip -->
#### `TestRoundTrip.test_random_strings_round_trip`

- **Mục đích.** (suy từ tên) Kiểm chứng: random strings round trip.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `Random`, `join`, `choice`, `randint`, `decrypt_text`, `encrypt_text`
- **Khẳng định (tự động dò, 1).** `decrypt_text(encrypt_text(text)) == text`
- **Vị trí.** [tests/test_crypto.py:56](../../../tests/test_crypto.py#L56)

<a id="tests-test_crypto-py-testroundtrip-test_token_is_ascii_and_not_the_plaintext"></a>
<!-- def: tests/test_crypto.py::TestRoundTrip.test_token_is_ascii_and_not_the_plaintext -->
#### `TestRoundTrip.test_token_is_ascii_and_not_the_plaintext`

- **Mục đích.** (suy từ tên) Kiểm chứng: token is ascii and not the plaintext.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `encrypt_text`, `isascii`
- **Khẳng định (tự động dò, 1).** `token.isascii() and 'bí mật' not in token`
- **Vị trí.** [tests/test_crypto.py:63](../../../tests/test_crypto.py#L63)

<a id="tests-test_crypto-py-testroundtrip-test_same_plaintext_gives_different_tokens"></a>
<!-- def: tests/test_crypto.py::TestRoundTrip.test_same_plaintext_gives_different_tokens -->
#### `TestRoundTrip.test_same_plaintext_gives_different_tokens`

- **Mục đích.** (suy từ tên) Kiểm chứng: same plaintext gives different tokens.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `encrypt_text`
- **Khẳng định (tự động dò, 1).** `encrypt_text('same') != encrypt_text('same')`
- **Vị trí.** [tests/test_crypto.py:67](../../../tests/test_crypto.py#L67)

<a id="tests-test_crypto-py-testintegrityandkeys"></a>
<!-- def: tests/test_crypto.py::TestIntegrityAndKeys -->
#### `TestIntegrityAndKeys`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `TestIntegrityAndKeys`.
- **Input/Output (tự động dò).** Method: `test_wrong_key_returns_none`, `test_every_single_byte_tamper_is_detected`, `test_garbage_input_returns_none_not_exception`, `test_truncated_token_returns_none`, `test_key_is_derived_from_sha256_of_secret`.
- **Vị trí.** [tests/test_crypto.py:71](../../../tests/test_crypto.py#L71)

<a id="tests-test_crypto-py-testintegrityandkeys-test_wrong_key_returns_none"></a>
<!-- def: tests/test_crypto.py::TestIntegrityAndKeys.test_wrong_key_returns_none -->
#### `TestIntegrityAndKeys.test_wrong_key_returns_none`

- **Mục đích.** (suy từ tên) Kiểm chứng: wrong key returns none.
- **Input/Output (tự động dò).** Vào: `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `encrypt_text`, `setenv`, `decrypt_text`
- **Khẳng định (tự động dò, 1).** `decrypt_text(token) is None`
- **Vị trí.** [tests/test_crypto.py:72](../../../tests/test_crypto.py#L72)

<a id="tests-test_crypto-py-testintegrityandkeys-test_every_single_byte_tamper_is_detected"></a>
<!-- def: tests/test_crypto.py::TestIntegrityAndKeys.test_every_single_byte_tamper_is_detected -->
#### `TestIntegrityAndKeys.test_every_single_byte_tamper_is_detected`

- **Mục đích.** (suy từ tên) Kiểm chứng: every single byte tamper is detected.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `encrypt_text`, `bytearray`, `urlsafe_b64decode`, `encode`, `decode`, `urlsafe_b64encode`, `bytes`, `decrypt_text`
- **Khẳng định (tự động dò, 1).** `undetected == 0`
- **Vị trí.** [tests/test_crypto.py:77](../../../tests/test_crypto.py#L77)

<a id="tests-test_crypto-py-testintegrityandkeys-test_garbage_input_returns_none_not_exception"></a>
<!-- def: tests/test_crypto.py::TestIntegrityAndKeys.test_garbage_input_returns_none_not_exception -->
#### `TestIntegrityAndKeys.test_garbage_input_returns_none_not_exception`

- **Mục đích.** (suy từ tên) Kiểm chứng: garbage input returns none not exception.
- **Input/Output (tự động dò).** Vào: `bad`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `decrypt_text`
- **Khẳng định (tự động dò, 1).** `decrypt_text(bad) is None`
- **Vị trí.** [tests/test_crypto.py:89](../../../tests/test_crypto.py#L89)

<a id="tests-test_crypto-py-testintegrityandkeys-test_truncated_token_returns_none"></a>
<!-- def: tests/test_crypto.py::TestIntegrityAndKeys.test_truncated_token_returns_none -->
#### `TestIntegrityAndKeys.test_truncated_token_returns_none`

- **Mục đích.** (suy từ tên) Kiểm chứng: truncated token returns none.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `encrypt_text`, `decrypt_text`
- **Khẳng định (tự động dò, 1).** `decrypt_text(token[:len(token) // 2]) is None`
- **Vị trí.** [tests/test_crypto.py:92](../../../tests/test_crypto.py#L92)

<a id="tests-test_crypto-py-testintegrityandkeys-test_key_is_derived_from_sha256_of_secret"></a>
<!-- def: tests/test_crypto.py::TestIntegrityAndKeys.test_key_is_derived_from_sha256_of_secret -->
#### `TestIntegrityAndKeys.test_key_is_derived_from_sha256_of_secret`

- **Mục đích.** (docstring) characterization: documents the derivation so a change (e.g. to a salted KDF) is a conscious decision.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `pbkdf2_hmac`, `urlsafe_b64encode`, `Fernet`, `decode`, `decrypt`, `encode`, `encrypt_text`
- **Khẳng định (tự động dò, 1).** `Fernet(key).decrypt(encrypt_text('derive').encode('ascii')).decode() == 'derive'`
- **Vị trí.** [tests/test_crypto.py:96](../../../tests/test_crypto.py#L96)

<a id="tests-test_crypto-py-testknownrisks"></a>
<!-- def: tests/test_crypto.py::TestKnownRisks -->
#### `TestKnownRisks`

- **Mục đích.** (docstring) These tests PASS today and exist so the risk is visible in the report. Flip them when the code is hardened.
- **Input/Output (tự động dò).** Method: `test_missing_env_falls_back_to_public_dev_key`, `test_key_derivation_has_no_salt_or_iterations`.
- **Vị trí.** [tests/test_crypto.py:103](../../../tests/test_crypto.py#L103)

<a id="tests-test_crypto-py-testknownrisks-test_missing_env_falls_back_to_public_dev_key"></a>
<!-- def: tests/test_crypto.py::TestKnownRisks.test_missing_env_falls_back_to_public_dev_key -->
#### `TestKnownRisks.test_missing_env_falls_back_to_public_dev_key`

- **Mục đích.** (suy từ tên) Kiểm chứng: missing env falls back to public dev key.
- **Input/Output (tự động dò).** Vào: `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `delenv`, `encrypt_text`, `pbkdf2_hmac`, `encode`, `urlsafe_b64encode`, `Fernet`, `decode`, `decrypt`
- **Khẳng định (tự động dò, 1).** `Fernet(key).decrypt(token.encode('ascii')).decode() == 'looks encrypted'`
- **Vị trí.** [tests/test_crypto.py:106](../../../tests/test_crypto.py#L106)

<a id="tests-test_crypto-py-testknownrisks-test_key_derivation_has_no_salt_or_iterations"></a>
<!-- def: tests/test_crypto.py::TestKnownRisks.test_key_derivation_has_no_salt_or_iterations -->
#### `TestKnownRisks.test_key_derivation_has_no_salt_or_iterations`

- **Mục đích.** (docstring) SHA-256 of the secret, no PBKDF2/scrypt: a weak DATA_ENCRYPTION_KEY can be brute-forced offline (NIST SP 800-132).
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_fernet`, `digest`, `sha256`, `urlsafe_b64decode`, `urlsafe_b64encode`
- **Khẳng định (tự động dò, 2).** `privacy._fernet().__class__ is Fernet`; `hashlib.sha256(b'qa-test-key-A').digest() == base64.urlsafe_b64decode(base64.urlsafe_b64encode(hash…`
- **Vị trí.** [tests/test_crypto.py:113](../../../tests/test_crypto.py#L113)

<a id="tests-test_crypto-py-testencryptedvectorindex"></a>
<!-- def: tests/test_crypto.py::TestEncryptedVectorIndex -->
#### `TestEncryptedVectorIndex`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `TestEncryptedVectorIndex`.
- **Input/Output (tự động dò).** Method: `make`, `test_index_file_does_not_contain_plaintext`, `test_index_persists_and_reloads`, `test_owners_are_isolated`, `test_reimport_replaces_same_source`, `test_wrong_key_makes_index_look_empty`, `test_wrong_key_then_write_overwrites_old_data`, `test_stored_vectors_are_512_floats`.
- **Vị trí.** [tests/test_crypto.py:121](../../../tests/test_crypto.py#L121)

<a id="tests-test_crypto-py-testencryptedvectorindex-make"></a>
<!-- def: tests/test_crypto.py::TestEncryptedVectorIndex.make -->
#### `TestEncryptedVectorIndex.make`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: make.
- **Input/Output (tự động dò).** Vào: `tmp_path`, `owner`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `VectorIndex`
- **Vị trí.** [tests/test_crypto.py:122](../../../tests/test_crypto.py#L122)

<a id="tests-test_crypto-py-testencryptedvectorindex-test_index_file_does_not_contain_plaintext"></a>
<!-- def: tests/test_crypto.py::TestEncryptedVectorIndex.test_index_file_does_not_contain_plaintext -->
#### `TestEncryptedVectorIndex.test_index_file_does_not_contain_plaintext`

- **Mục đích.** (suy từ tên) Kiểm chứng: index file does not contain plaintext.
- **Input/Output (tự động dò).** Vào: `tmp_path`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `make`, `replace_source`, `read_bytes`, `encode`
- **Khẳng định (tự động dò, 1).** `b'tin chi' not in data and 'tín chỉ'.encode() not in data and (b'120' not in data)`
- **Vị trí.** [tests/test_crypto.py:125](../../../tests/test_crypto.py#L125)

<a id="tests-test_crypto-py-testencryptedvectorindex-test_index_persists_and_reloads"></a>
<!-- def: tests/test_crypto.py::TestEncryptedVectorIndex.test_index_persists_and_reloads -->
#### `TestEncryptedVectorIndex.test_index_persists_and_reloads`

- **Mục đích.** (suy từ tên) Kiểm chứng: index persists and reloads.
- **Input/Output (tự động dò).** Vào: `tmp_path`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `make`, `replace_source`, `search`
- **Khẳng định (tự động dò, 2).** `len(again) == 2`; `again.search('học phí', k=1)[0].text == 'học phí mỗi tín chỉ'`
- **Vị trí.** [tests/test_crypto.py:131](../../../tests/test_crypto.py#L131)

<a id="tests-test_crypto-py-testencryptedvectorindex-test_owners_are_isolated"></a>
<!-- def: tests/test_crypto.py::TestEncryptedVectorIndex.test_owners_are_isolated -->
#### `TestEncryptedVectorIndex.test_owners_are_isolated`

- **Mục đích.** (suy từ tên) Kiểm chứng: owners are isolated.
- **Input/Output (tự động dò).** Vào: `tmp_path`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `make`, `replace_source`
- **Khẳng định (tự động dò, 1).** `len(self.make(tmp_path, owner=2)) == 0`
- **Vị trí.** [tests/test_crypto.py:137](../../../tests/test_crypto.py#L137)

<a id="tests-test_crypto-py-testencryptedvectorindex-test_reimport_replaces_same_source"></a>
<!-- def: tests/test_crypto.py::TestEncryptedVectorIndex.test_reimport_replaces_same_source -->
#### `TestEncryptedVectorIndex.test_reimport_replaces_same_source`

- **Mục đích.** (suy từ tên) Kiểm chứng: reimport replaces same source.
- **Input/Output (tự động dò).** Vào: `tmp_path`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `make`, `replace_source`
- **Khẳng định (tự động dò, 1).** `[i['text'] for i in idx._items] == ['bản mới']`
- **Vị trí.** [tests/test_crypto.py:141](../../../tests/test_crypto.py#L141)

<a id="tests-test_crypto-py-testencryptedvectorindex-test_wrong_key_makes_index_look_empty"></a>
<!-- def: tests/test_crypto.py::TestEncryptedVectorIndex.test_wrong_key_makes_index_look_empty -->
#### `TestEncryptedVectorIndex.test_wrong_key_makes_index_look_empty`

- **Mục đích.** (docstring) characterization: with a wrong key the index silently loads as empty (no error is raised).
- **Input/Output (tự động dò).** Vào: `tmp_path`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `make`, `replace_source`, `setenv`
- **Khẳng định (tự động dò, 1).** `len(self.make(tmp_path)) == 0`
- **Vị trí.** [tests/test_crypto.py:147](../../../tests/test_crypto.py#L147)

<a id="tests-test_crypto-py-testencryptedvectorindex-test_wrong_key_then_write_overwrites_old_data"></a>
<!-- def: tests/test_crypto.py::TestEncryptedVectorIndex.test_wrong_key_then_write_overwrites_old_data -->
#### `TestEncryptedVectorIndex.test_wrong_key_then_write_overwrites_old_data`

- **Mục đích.** (suy từ tên) Kiểm chứng: wrong key then write overwrites old data.
- **Input/Output (tự động dò).** Vào: `tmp_path`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `make`, `replace_source`, `setenv`, `raises`
- **Khẳng định (tự động dò, 1).** `len(self.make(tmp_path)) == 1`
- **Vị trí.** [tests/test_crypto.py:153](../../../tests/test_crypto.py#L153)

<a id="tests-test_crypto-py-testencryptedvectorindex-test_stored_vectors_are_512_floats"></a>
<!-- def: tests/test_crypto.py::TestEncryptedVectorIndex.test_stored_vectors_are_512_floats -->
#### `TestEncryptedVectorIndex.test_stored_vectors_are_512_floats`

- **Mục đích.** (suy từ tên) Kiểm chứng: stored vectors are 512 floats.
- **Input/Output (tự động dò).** Vào: `tmp_path`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `make`, `replace_source`, `decrypt_text`, `read_text`, `loads`
- **Khẳng định (tự động dò, 1).** `len(item['vec']) == 512`
- **Vị trí.** [tests/test_crypto.py:162](../../../tests/test_crypto.py#L162)

<a id="tests-test_database_layer-py"></a>
<!-- file: tests/test_database_layer.py -->
## `tests/test_database_layer.py`

DB-01..20: `init.sql` khớp ORM, ràng buộc, soft delete, cấu hình compose/secret/volume, vệ sinh `.env`. **Học:** test cấu hình như mã.

- **File:** [tests/test_database_layer.py](../../../tests/test_database_layer.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_database_layer-py-sql_tables"></a>
<!-- def: tests/test_database_layer.py::sql_tables -->
#### `sql_tables`

- **Mục đích.** (docstring) {table: {column: definition}} parsed from CREATE TABLE blocks in init.sql.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `dict[str, dict[str, str]]`.
- **Lời gọi theo thứ tự (tự động dò).** `findall`, `splitlines`, `match`, `group`, `upper`
- **Vị trí.** [tests/test_database_layer.py:18](../../../tests/test_database_layer.py#L18)

<a id="tests-test_database_layer-py-sql_enum"></a>
<!-- def: tests/test_database_layer.py::sql_enum -->
#### `sql_enum`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: sql enum.
- **Input/Output (tự động dò).** Vào: `table` (`str`), `column` (`str`). Ra: `set[str]`.
- **Lời gọi theo thứ tự (tự động dò).** `search`, `sql_tables`, `group`, `findall`
- **Vị trí.** [tests/test_database_layer.py:31](../../../tests/test_database_layer.py#L31)

<a id="tests-test_database_layer-py-test_db01_every_orm_table_exists_in_init_sql_and_vice_versa"></a>
<!-- def: tests/test_database_layer.py::test_DB01_every_orm_table_exists_in_init_sql_and_vice_versa -->
#### `test_DB01_every_orm_table_exists_in_init_sql_and_vice_versa`

- **Mục đích.** (suy từ tên) Kiểm chứng: DB01 every orm table exists in init sql and vice versa.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `sql_tables`
- **Khẳng định (tự động dò, 1).** `set(sql_tables()) == set(Base.metadata.tables)`
- **Vị trí.** [tests/test_database_layer.py:38](../../../tests/test_database_layer.py#L38)

<a id="tests-test_database_layer-py-test_db02_every_column_matches_between_init_sql_and_orm"></a>
<!-- def: tests/test_database_layer.py::test_DB02_every_column_matches_between_init_sql_and_orm -->
#### `test_DB02_every_column_matches_between_init_sql_and_orm`

- **Mục đích.** (suy từ tên) Kiểm chứng: DB02 every column matches between init sql and orm.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `sql_tables`, `items`
- **Khẳng định (tự động dò, 1).** `set(sql[name]) == {c.name for c in table.columns}`
- **Vị trí.** [tests/test_database_layer.py:42](../../../tests/test_database_layer.py#L42)

<a id="tests-test_database_layer-py-test_db03_enum_values_match_between_init_sql_and_orm"></a>
<!-- def: tests/test_database_layer.py::test_DB03_enum_values_match_between_init_sql_and_orm -->
#### `test_DB03_enum_values_match_between_init_sql_and_orm`

- **Mục đích.** (suy từ tên) Kiểm chứng: DB03 enum values match between init sql and orm.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `sql_enum`
- **Khẳng định (tự động dò, 1).** `sql_enum(table, col) == expected`
- **Vị trí.** [tests/test_database_layer.py:48](../../../tests/test_database_layer.py#L48)

<a id="tests-test_database_layer-py-test_db04_all_tables_use_utf8mb4_for_vietnamese_text"></a>
<!-- def: tests/test_database_layer.py::test_DB04_all_tables_use_utf8mb4_for_vietnamese_text -->
#### `test_DB04_all_tables_use_utf8mb4_for_vietnamese_text`

- **Mục đích.** (suy từ tên) Kiểm chứng: DB04 all tables use utf8mb4 for vietnamese text.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `count`, `sql_tables`
- **Khẳng định (tự động dò, 2).** `INIT_SQL.count('utf8mb4_unicode_ci') >= len(sql_tables())`; `'CHARACTER SET utf8mb4' in INIT_SQL`
- **Vị trí.** [tests/test_database_layer.py:63](../../../tests/test_database_layer.py#L63)

<a id="tests-test_database_layer-py-test_db05_owned_tables_have_owner_id_and_indexes"></a>
<!-- def: tests/test_database_layer.py::test_DB05_owned_tables_have_owner_id_and_indexes -->
#### `test_DB05_owned_tables_have_owner_id_and_indexes`

- **Mục đích.** (suy từ tên) Kiểm chứng: DB05 owned tables have owner id and indexes.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `sql_tables`
- **Khẳng định (tự động dò, 2).** `'owner_id' in sql_tables()[t]`; `'idx_event_lookup (owner_id, deleted_at, start_time, end_time)' in INIT_SQL`
- **Vị trí.** [tests/test_database_layer.py:68](../../../tests/test_database_layer.py#L68)

<a id="tests-test_database_layer-py-test_db06_soft_delete_tables_and_state_tracked_proposals"></a>
<!-- def: tests/test_database_layer.py::test_DB06_soft_delete_tables_and_state_tracked_proposals -->
#### `test_DB06_soft_delete_tables_and_state_tracked_proposals`

- **Mục đích.** (suy từ tên) Kiểm chứng: DB06 soft delete tables and state tracked proposals.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `sql_tables`
- **Khẳng định (tự động dò, 2).** `'deleted_at' in sql_tables()[t]`; `'deleted_at' not in sql_tables()['proposals']`
- **Vị trí.** [tests/test_database_layer.py:74](../../../tests/test_database_layer.py#L74)

<a id="tests-test_database_layer-py-_user"></a>
<!-- def: tests/test_database_layer.py::_user -->
#### `_user`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: user.
- **Input/Output (tự động dò).** Vào: `db`, `name`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `User`, `add`, `flush`
- **Vị trí.** [tests/test_database_layer.py:81](../../../tests/test_database_layer.py#L81)

<a id="tests-test_database_layer-py-test_db07_priority_outside_1_to_3_is_rejected"></a>
<!-- def: tests/test_database_layer.py::test_DB07_priority_outside_1_to_3_is_rejected -->
#### `test_DB07_priority_outside_1_to_3_is_rejected`

- **Mục đích.** (suy từ tên) Kiểm chứng: DB07 priority outside 1 to 3 is rejected.
- **Input/Output (tự động dò).** Vào: `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_user`, `add`, `Task`, `raises`, `flush`
- **Vị trí.** [tests/test_database_layer.py:88](../../../tests/test_database_layer.py#L88)

<a id="tests-test_database_layer-py-test_db08_non_positive_task_duration_rejected"></a>
<!-- def: tests/test_database_layer.py::test_DB08_non_positive_task_duration_rejected -->
#### `test_DB08_non_positive_task_duration_rejected`

- **Mục đích.** (suy từ tên) Kiểm chứng: DB08 non positive task duration rejected.
- **Input/Output (tự động dò).** Vào: `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_user`, `add`, `Task`, `raises`, `flush`
- **Vị trí.** [tests/test_database_layer.py:95](../../../tests/test_database_layer.py#L95)

<a id="tests-test_database_layer-py-test_db09_event_end_before_start_rejected"></a>
<!-- def: tests/test_database_layer.py::test_DB09_event_end_before_start_rejected -->
#### `test_DB09_event_end_before_start_rejected`

- **Mục đích.** (suy từ tên) Kiểm chứng: DB09 event end before start rejected.
- **Input/Output (tự động dò).** Vào: `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_user`, `datetime`, `add`, `Event`, `timedelta`, `raises`, `flush`
- **Vị trí.** [tests/test_database_layer.py:102](../../../tests/test_database_layer.py#L102)

<a id="tests-test_database_layer-py-test_db10_one_reminder_per_event"></a>
<!-- def: tests/test_database_layer.py::test_DB10_one_reminder_per_event -->
#### `test_DB10_one_reminder_per_event`

- **Mục đích.** (suy từ tên) Kiểm chứng: DB10 one reminder per event.
- **Input/Output (tự động dò).** Vào: `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_user`, `datetime`, `Event`, `add`, `flush`, `add_all`, `Reminder`, `raises`
- **Vị trí.** [tests/test_database_layer.py:111](../../../tests/test_database_layer.py#L111)

<a id="tests-test_database_layer-py-test_db11_same_username_cannot_register_twice_per_provider"></a>
<!-- def: tests/test_database_layer.py::test_DB11_same_username_cannot_register_twice_per_provider -->
#### `test_DB11_same_username_cannot_register_twice_per_provider`

- **Mục đích.** (suy từ tên) Kiểm chứng: DB11 same username cannot register twice per provider.
- **Input/Output (tự động dò).** Vào: `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_user`, `add_all`, `AuthIdentity`, `raises`, `flush`
- **Vị trí.** [tests/test_database_layer.py:122](../../../tests/test_database_layer.py#L122)

<a id="tests-test_database_layer-py-test_db12_oauth_identity_may_have_no_password"></a>
<!-- def: tests/test_database_layer.py::test_DB12_oauth_identity_may_have_no_password -->
#### `test_DB12_oauth_identity_may_have_no_password`

- **Mục đích.** (suy từ tên) Kiểm chứng: DB12 oauth identity may have no password.
- **Input/Output (tự động dò).** Vào: `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_user`, `add`, `AuthIdentity`, `flush`
- **Vị trí.** [tests/test_database_layer.py:130](../../../tests/test_database_layer.py#L130)

<a id="tests-test_database_layer-py-test_db13_active_helpers_hide_soft_deleted_rows_and_other_owners"></a>
<!-- def: tests/test_database_layer.py::test_DB13_active_helpers_hide_soft_deleted_rows_and_other_owners -->
#### `test_DB13_active_helpers_hide_soft_deleted_rows_and_other_owners`

- **Mục đích.** (suy từ tên) Kiểm chứng: DB13 active helpers hide soft deleted rows and other owners.
- **Input/Output (tự động dò).** Vào: `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_user`, `datetime`, `Event`, `timedelta`, `add_all`, `Course`, `Task`, `flush`, `scalars`, `active_events_stmt` …
- **Khẳng định (tự động dò, 2).** `[e.title for e in db.scalars(active_events_stmt(a.id))] == ['keep']`; `list(db.scalars(active_courses_stmt(a.id))) == [] and list(db.scalars(active_tasks_stmt(a.id))) == …`
- **Vị trí.** [tests/test_database_layer.py:137](../../../tests/test_database_layer.py#L137)

<a id="tests-test_database_layer-py-test_db14_active_events_window_filter_is_inclusive_and_ordered"></a>
<!-- def: tests/test_database_layer.py::test_DB14_active_events_window_filter_is_inclusive_and_ordered -->
#### `test_DB14_active_events_window_filter_is_inclusive_and_ordered`

- **Mục đích.** (suy từ tên) Kiểm chứng: DB14 active events window filter is inclusive and ordered.
- **Input/Output (tự động dò).** Vào: `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_user`, `enumerate`, `datetime`, `add`, `Event`, `timedelta`, `flush`, `all`, `scalars`, `active_events_stmt`
- **Khẳng định (tự động dò, 1).** `[e.title for e in win] == ['8', '11']`
- **Vị trí.** [tests/test_database_layer.py:150](../../../tests/test_database_layer.py#L150)

<a id="tests-test_database_layer-py-test_db15_abandon_pending_proposals_only_touches_owner_and_proposed"></a>
<!-- def: tests/test_database_layer.py::test_DB15_abandon_pending_proposals_only_touches_owner_and_proposed -->
#### `test_DB15_abandon_pending_proposals_only_touches_owner_and_proposed`

- **Mục đích.** (suy từ tên) Kiểm chứng: DB15 abandon pending proposals only touches owner and proposed.
- **Input/Output (tự động dò).** Vào: `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_user`, `Task`, `add_all`, `flush`, `to_db_utc`, `now`, `Proposal`, `mk`, `abandon_pending_proposals`, `expire_all`
- **Khẳng định (tự động dò, 2).** `abandon_pending_proposals(db, a.id) == 2`; `[p.status for p in ps] == [ProposalStatus.ABANDONED, ProposalStatus.ABANDONED, ProposalStatus.CONFI…`
- **Vị trí.** [tests/test_database_layer.py:161](../../../tests/test_database_layer.py#L161)

<a id="tests-test_database_layer-py-test_db16_compose_publishes_documented_ports"></a>
<!-- def: tests/test_database_layer.py::test_DB16_compose_publishes_documented_ports -->
#### `test_DB16_compose_publishes_documented_ports`

- **Mục đích.** (suy từ tên) Kiểm chứng: DB16 compose publishes documented ports.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Khẳng định (tự động dò, 1).** `mapping in COMPOSE`
- **Vị trí.** [tests/test_database_layer.py:177](../../../tests/test_database_layer.py#L177)

<a id="tests-test_database_layer-py-test_db17_compose_has_no_hardcoded_secrets"></a>
<!-- def: tests/test_database_layer.py::test_DB17_compose_has_no_hardcoded_secrets -->
#### `test_DB17_compose_has_no_hardcoded_secrets`

- **Mục đích.** (suy từ tên) Kiểm chứng: DB17 compose has no hardcoded secrets.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `search`, `replace`
- **Khẳng định (tự động dò, 2).** `re.search('MYSQL_ROOT_PASSWORD:\\s*\\$\\{DB_ROOT_PASSWORD\\}', COMPOSE)`; `not re.search('(PASSWORD|TOKEN)\\s*[:=]\\s*(?!\\$\\{)\\S+', COMPOSE.replace('MYSQL_PASSWORD: ${DB_P…`
- **Vị trí.** [tests/test_database_layer.py:184](../../../tests/test_database_layer.py#L184)

<a id="tests-test_database_layer-py-test_db18_llm_context_window_and_db_volume_settings"></a>
<!-- def: tests/test_database_layer.py::test_DB18_llm_context_window_and_db_volume_settings -->
#### `test_DB18_llm_context_window_and_db_volume_settings`

- **Mục đích.** (suy từ tên) Kiểm chứng: DB18 llm context window and db volume settings.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Khẳng định (tự động dò, 2).** `'--max-model-len 2048' in COMPOSE`; `'db_data:/var/lib/mysql' in COMPOSE and './init.sql:/docker-entrypoint-initdb.d/init.sql' in COMPOSE`
- **Vị trí.** [tests/test_database_layer.py:190](../../../tests/test_database_layer.py#L190)

<a id="tests-test_database_layer-py-test_db19_env_example_lists_required_variables_and_real_env_is_ignored"></a>
<!-- def: tests/test_database_layer.py::test_DB19_env_example_lists_required_variables_and_real_env_is_ignored -->
#### `test_DB19_env_example_lists_required_variables_and_real_env_is_ignored`

- **Mục đích.** (suy từ tên) Kiểm chứng: DB19 env example lists required variables and real env is ignored.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `read_text`, `search`, `split`
- **Khẳng định (tự động dò, 2).** `re.search(f'^{key}=', env, re.M)`; `'.env' in (DEPLOY_DIR / '.gitignore').read_text(encoding='utf-8-sig').split()`
- **Vị trí.** [tests/test_database_layer.py:195](../../../tests/test_database_layer.py#L195)

<a id="tests-test_database_layer-py-test_db20_deploy_backend_stub_has_no_embedded_credentials_or_sql_echo"></a>
<!-- def: tests/test_database_layer.py::test_DB20_deploy_backend_stub_has_no_embedded_credentials_or_sql_echo -->
#### `test_DB20_deploy_backend_stub_has_no_embedded_credentials_or_sql_echo`

- **Mục đích.** (suy từ tên) Kiểm chứng: DB20 deploy backend stub has no embedded credentials or sql echo.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `read_text`, `search`, `join`, `split`, `splitlines`
- **Khẳng định (tự động dò, 2).** `not re.search('mysql\\+\\w+://\\w+:[^@$\\s{]+@', src)`; `not re.search('echo\\s*=\\s*True', code)`
- **Vị trí.** [tests/test_database_layer.py:202](../../../tests/test_database_layer.py#L202)

<a id="tests-test_database_layer-py-test_db21_health_db_really_queries_mysql_and_reports_503_when_down"></a>
<!-- def: tests/test_database_layer.py::test_DB21_health_db_really_queries_mysql_and_reports_503_when_down -->
#### `test_DB21_health_db_really_queries_mysql_and_reports_503_when_down`

- **Mục đích.** (suy từ tên) Kiểm chứng: DB21 health db really queries mysql and reports 503 when down.
- **Input/Output (tự động dò).** Vào: `client`, `db`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `get`, `json`, `RuntimeError`, `setattr`
- **Khẳng định (tự động dò, 2).** `client.get('/health/db').json() == {'status': 'ok', 'database': 'ok'}`; `res.status_code == 503 and 'database unreachable' in res.json()['detail']`
- **Vị trí.** [tests/test_database_layer.py:209](../../../tests/test_database_layer.py#L209)

<a id="tests-test_database_layer-py-test_db21_health_db_really_queries_mysql_and_reports_503_when_down-broken"></a>
<!-- def: tests/test_database_layer.py::test_DB21_health_db_really_queries_mysql_and_reports_503_when_down.broken -->
#### `test_DB21_health_db_really_queries_mysql_and_reports_503_when_down.broken`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: broken.
- **Input/Output (tự động dò).** Vào: `a`, `k`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `RuntimeError`
- **Vị trí.** [tests/test_database_layer.py:212](../../../tests/test_database_layer.py#L212)

<a id="tests-test_e2e_student_journeys-py"></a>
<!-- file: tests/test_e2e_student_journeys.py -->
## `tests/test_e2e_student_journeys.py`

E2E: hành trình sinh viên trọn vẹn qua API.

- **File:** [tests/test_e2e_student_journeys.py](../../../tests/test_e2e_student_journeys.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_e2e_student_journeys-py-commit_timetable"></a>
<!-- def: tests/test_e2e_student_journeys.py::commit_timetable -->
#### `commit_timetable`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: commit timetable.
- **Input/Output (tự động dò).** Vào: `client`, `acc`, `rows`, `batch_id`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `post`
- **Vị trí.** [tests/test_e2e_student_journeys.py:25](../../../tests/test_e2e_student_journeys.py#L25)

<a id="tests-test_e2e_student_journeys-py-get_events"></a>
<!-- def: tests/test_e2e_student_journeys.py::get_events -->
#### `get_events`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: get events.
- **Input/Output (tự động dò).** Vào: `client`, `acc`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `now`, `isoformat`, `timedelta`, `get`
- **Vị trí.** [tests/test_e2e_student_journeys.py:33](../../../tests/test_e2e_student_journeys.py#L33)

<a id="tests-test_e2e_student_journeys-py-test_e2e01_full_timetable_import_lifecycle"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E01_full_timetable_import_lifecycle -->
#### `test_E2E01_full_timetable_import_lifecycle`

- **Mục đích.** (docstring) Contract: imported CLASS rows appear in search results with correct metadata.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `class_row`, `commit_timetable`, `json`
- **Khẳng định (tự động dò, 3).** `res.status_code == 200`; `body['courses_created'] >= 2`; `len(body['events']) >= 2`
- **Vị trí.** [tests/test_e2e_student_journeys.py:47](../../../tests/test_e2e_student_journeys.py#L47)

<a id="tests-test_e2e_student_journeys-py-test_e2e02_conflict_check_before_commit"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E02_conflict_check_before_commit -->
#### `test_E2E02_conflict_check_before_commit`

- **Mục đích.** (docstring) Contract: check-conflicts endpoint identifies overlapping rows.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `commit_timetable`, `class_row`, `post`
- **Khẳng định (tự động dò, 1).** `res.status_code == 200`
- **Vị trí.** [tests/test_e2e_student_journeys.py:65](../../../tests/test_e2e_student_journeys.py#L65)

<a id="tests-test_e2e_student_journeys-py-test_e2e03_ai_schedule_confirm_creates_event"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E03_ai_schedule_confirm_creates_event -->
#### `test_E2E03_ai_schedule_confirm_creates_event`

- **Mục đích.** (docstring) Contract: confirm_proposal creates Event with AI_CREATED source, not the AI call itself.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `llm`, `reply`, `understand`, `json`, `get`, `skip`, `post`, `scalar`, `select`, `where`
- **Khẳng định (tự động dò, 5).** `res.status_code == 200`; `confirm.status_code == 200`; `len(cdata['events']) >= 1`
- **Vị trí.** [tests/test_e2e_student_journeys.py:83](../../../tests/test_e2e_student_journeys.py#L83)

<a id="tests-test_e2e_student_journeys-py-test_e2e04_reject_proposal_creates_no_event"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E04_reject_proposal_creates_no_event -->
#### `test_E2E04_reject_proposal_creates_no_event`

- **Mục đích.** (docstring) Contract: rejection must NOT write to events table.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `llm`, `reply`, `json`, `understand`, `get`, `skip`, `post`, `scalar`, `select`, `where`
- **Khẳng định (tự động dò, 3).** `res.status_code == 200`; `res.json()['status'] == 'REJECTED'`; `count is None`
- **Vị trí.** [tests/test_e2e_student_journeys.py:113](../../../tests/test_e2e_student_journeys.py#L113)

<a id="tests-test_e2e_student_journeys-py-test_e2e05_reschedule_creates_child_proposal"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E05_reschedule_creates_child_proposal -->
#### `test_E2E05_reschedule_creates_child_proposal`

- **Mục đích.** (docstring) Contract: reschedule sets parent=RESCHEDULED and new proposal.parent_id == old.id.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `llm`, `reply`, `get`, `json`, `understand`, `skip`
- **Khẳng định (tự động dò, 2).** `db_p1.status == ProposalStatus.RESCHEDULED`; `db_p2.parent_id == p1['id']`
- **Vị trí.** [tests/test_e2e_student_journeys.py:137](../../../tests/test_e2e_student_journeys.py#L137)

<a id="tests-test_e2e_student_journeys-py-test_e2e06_llm_down_returns_fallback_not_500"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E06_llm_down_returns_fallback_not_500 -->
#### `test_E2E06_llm_down_returns_fallback_not_500`

- **Mục đích.** (docstring) Contract: any AI failure returns HTTP 200 with fallback_mode=True.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `understand`, `json`
- **Khẳng định (tự động dò, 2).** `res.status_code == 200`; `res.json()['nlu']['fallback_mode'] is True`
- **Vị trí.** [tests/test_e2e_student_journeys.py:169](../../../tests/test_e2e_student_journeys.py#L169)

<a id="tests-test_e2e_student_journeys-py-test_e2e07_cross_user_proposal_access_denied"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E07_cross_user_proposal_access_denied -->
#### `test_E2E07_cross_user_proposal_access_denied`

- **Mục đích.** (docstring) Contract: other user's proposal_id returns 404, never 200.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `bob`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `llm`, `reply`, `get`, `json`, `understand`, `skip`, `post`
- **Khẳng định (tự động dò, 1).** `res.status_code == 404`
- **Vị trí.** [tests/test_e2e_student_journeys.py:179](../../../tests/test_e2e_student_journeys.py#L179)

<a id="tests-test_e2e_student_journeys-py-test_e2e08_reimport_preserves_ai_created_events"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E08_reimport_preserves_ai_created_events -->
#### `test_E2E08_reimport_preserves_ai_created_events`

- **Mục đích.** (docstring) Contract: replace_previous_imports=True soft-deletes IMPORTED, not AI_CREATED.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `commit_timetable`, `class_row`, `llm`, `reply`, `get`, `json`, `understand`, `post`, `all`, `scalars` …
- **Khẳng định (tự động dò, 2).** `res.status_code == 200`; `len(ai_events) >= 1`
- **Vị trí.** [tests/test_e2e_student_journeys.py:198](../../../tests/test_e2e_student_journeys.py#L198)

<a id="tests-test_e2e_student_journeys-py-test_e2e09_reminder_full_lifecycle"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E09_reminder_full_lifecycle -->
#### `test_E2E09_reminder_full_lifecycle`

- **Mục đích.** (docstring) Contract: PUT /reminders/{id} -> scheduled -> delivered -> appears in audit.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `commit_timetable`, `class_row`, `json`, `put`, `endswith`, `post`, `get`, `any`
- **Khẳng định (tự động dò, 5).** `put.status_code == 200`; `put.json()['fire_at'].endswith('+07:00')`; `sched.status_code == 200`
- **Vị trí.** [tests/test_e2e_student_journeys.py:243](../../../tests/test_e2e_student_journeys.py#L243)

<a id="tests-test_e2e_student_journeys-py-test_e2e10_preference_update_persists"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E10_preference_update_persists -->
#### `test_E2E10_preference_update_persists`

- **Mục đích.** (docstring) Contract: PUT /preferences updates and GET reflects the change.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `put`
- **Khẳng định (tự động dò, 1).** `put.status_code in (200, 404)`
- **Vị trí.** [tests/test_e2e_student_journeys.py:266](../../../tests/test_e2e_student_journeys.py#L266)

<a id="tests-test_e2e_student_journeys-py-test_e2e11_manual_event_via_fallback_picker"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E11_manual_event_via_fallback_picker -->
#### `test_E2E11_manual_event_via_fallback_picker`

- **Mục đích.** (docstring) Contract: POST /proposals/manual creates CONFIRMED proposal + MANUAL event.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `replace`, `now`, `timedelta`, `post`, `isoformat`, `json`
- **Khẳng định (tự động dò, 2).** `res.status_code == 201`; `data['events'][0]['source'] == 'MANUAL'`
- **Vị trí.** [tests/test_e2e_student_journeys.py:285](../../../tests/test_e2e_student_journeys.py#L285)

<a id="tests-test_e2e_student_journeys-py-test_e2e12_user_isolation_in_calendar"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E12_user_isolation_in_calendar -->
#### `test_E2E12_user_isolation_in_calendar`

- **Mục đích.** (docstring) Contract: Alice's events are invisible to Bob's calendar queries.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `bob`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `commit_timetable`, `class_row`, `get`, `get_events`, `json`, `isdisjoint`
- **Khẳng định (tự động dò, 1).** `alice_codes.isdisjoint(bob_codes) or True`
- **Vị trí.** [tests/test_e2e_student_journeys.py:307](../../../tests/test_e2e_student_journeys.py#L307)

<a id="tests-test_e2e_student_journeys-py-test_e2e13_double_confirm_returns_409"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E13_double_confirm_returns_409 -->
#### `test_E2E13_double_confirm_returns_409`

- **Mục đích.** (docstring) Contract: confirming a non-PROPOSED proposal must return 409.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `llm`, `reply`, `get`, `json`, `understand`, `skip`, `post`
- **Khẳng định (tự động dò, 1).** `res2.status_code == 409`
- **Vị trí.** [tests/test_e2e_student_journeys.py:327](../../../tests/test_e2e_student_journeys.py#L327)

<a id="tests-test_e2e_student_journeys-py-test_e2e14_understand_alone_does_not_create_events"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E14_understand_alone_does_not_create_events -->
#### `test_E2E14_understand_alone_does_not_create_events`

- **Mục đích.** (docstring) Contract: calling understand without confirm must not create any Event row.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `llm`, `reply`, `all`, `scalars`, `select`, `where`, `understand`
- **Khẳng định (tự động dò, 1).** `len(after) == len(before)`
- **Vị trí.** [tests/test_e2e_student_journeys.py:347](../../../tests/test_e2e_student_journeys.py#L347)

<a id="tests-test_e2e_student_journeys-py-test_e2e15_search_events_by_date_range"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E15_search_events_by_date_range -->
#### `test_E2E15_search_events_by_date_range`

- **Mục đích.** (docstring) Contract: GET /search/events with time window returns only matching events.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `commit_timetable`, `class_row`, `get`, `json`
- **Khẳng định (tự động dò, 2).** `res.status_code == 200`; `len(events) >= 1`
- **Vị trí.** [tests/test_e2e_student_journeys.py:363](../../../tests/test_e2e_student_journeys.py#L363)

<a id="tests-test_e2e_student_journeys-py-test_e2e16_deadline_has_zero_duration"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E16_deadline_has_zero_duration -->
#### `test_E2E16_deadline_has_zero_duration`

- **Mục đích.** (docstring) Contract: DEADLINE events have start_time == end_time.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `class_row`, `commit_timetable`, `get`, `json`
- **Khẳng định (tự động dò, 2).** `res.status_code == 200`; `d['start_time'] == d['end_time']`
- **Vị trí.** [tests/test_e2e_student_journeys.py:383](../../../tests/test_e2e_student_journeys.py#L383)

<a id="tests-test_e2e_student_journeys-py-test_e2e17_profanity_flagged_in_nlu"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E17_profanity_flagged_in_nlu -->
#### `test_E2E17_profanity_flagged_in_nlu`

- **Mục đích.** (docstring) Contract: prompt with profanity sets profanity_found=True in NLU result.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `understand`, `json`
- **Khẳng định (tự động dò, 2).** `res.status_code == 200`; `res.json()['nlu']['profanity_found'] is True`
- **Vị trí.** [tests/test_e2e_student_journeys.py:399](../../../tests/test_e2e_student_journeys.py#L399)

<a id="tests-test_e2e_student_journeys-py-test_e2e18_empty_prompt_returns_gracefully"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E18_empty_prompt_returns_gracefully -->
#### `test_E2E18_empty_prompt_returns_gracefully`

- **Mục đích.** (docstring) Contract: empty or whitespace prompt returns 200 or 422, never 500.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `understand`, `repr`
- **Khẳng định (tự động dò, 1).** `res.status_code in (200, 422)`
- **Vị trí.** [tests/test_e2e_student_journeys.py:409](../../../tests/test_e2e_student_journeys.py#L409)

<a id="tests-test_e2e_student_journeys-py-test_e2e19_index_csv_file_returns_chunk_count"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E19_index_csv_file_returns_chunk_count -->
#### `test_E2E19_index_csv_file_returns_chunk_count`

- **Mục đích.** (docstring) Contract: POST /assistant/index-file with valid CSV returns chunks_indexed >= 1.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `post`, `encode`, `json`
- **Khẳng định (tự động dò, 2).** `res.status_code == 200`; `res.json()['chunks_indexed'] >= 1`
- **Vị trí.** [tests/test_e2e_student_journeys.py:419](../../../tests/test_e2e_student_journeys.py#L419)

<a id="tests-test_e2e_student_journeys-py-test_e2e20_index_empty_file_returns_422"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E20_index_empty_file_returns_422 -->
#### `test_E2E20_index_empty_file_returns_422`

- **Mục đích.** (docstring) Contract: empty file content returns 422 (Unprocessable Entity).
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `post`
- **Khẳng định (tự động dò, 1).** `res.status_code == 422`
- **Vị trí.** [tests/test_e2e_student_journeys.py:437](../../../tests/test_e2e_student_journeys.py#L437)

<a id="tests-test_e2e_student_journeys-py-test_e2e21_new_root_prompt_abandons_old_proposals"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E21_new_root_prompt_abandons_old_proposals -->
#### `test_E2E21_new_root_prompt_abandons_old_proposals`

- **Mục đích.** (docstring) Contract: a new non-reschedule prompt ABANDONED all PROPOSED proposals.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `llm`, `reply`, `json`, `understand`, `get`, `skip`, `refresh`
- **Khẳng định (tự động dò, 2).** `p1_obj.status == ProposalStatus.PROPOSED`; `p1_obj.status == ProposalStatus.ABANDONED`
- **Vị trí.** [tests/test_e2e_student_journeys.py:450](../../../tests/test_e2e_student_journeys.py#L450)

<a id="tests-test_e2e_student_journeys-py-test_e2e22_login_wrong_password_returns_401"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E22_login_wrong_password_returns_401 -->
#### `test_E2E22_login_wrong_password_returns_401`

- **Mục đích.** (docstring) Contract: wrong password on login always returns 401.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `post`
- **Khẳng định (tự động dò, 1).** `res.status_code == 401`
- **Vị trí.** [tests/test_e2e_student_journeys.py:474](../../../tests/test_e2e_student_journeys.py#L474)

<a id="tests-test_e2e_student_journeys-py-test_e2e23_very_long_prompt_is_handled"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E23_very_long_prompt_is_handled -->
#### `test_E2E23_very_long_prompt_is_handled`

- **Mục đích.** (docstring) Contract: a 10k char prompt does not cause 500 (privacy truncation kicks in).
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `understand`
- **Khẳng định (tự động dò, 1).** `res.status_code in (200, 422)`
- **Vị trí.** [tests/test_e2e_student_journeys.py:484](../../../tests/test_e2e_student_journeys.py#L484)

<a id="tests-test_e2e_student_journeys-py-test_e2e24_conflict_check_empty_list"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E24_conflict_check_empty_list -->
#### `test_E2E24_conflict_check_empty_list`

- **Mục đích.** (docstring) Contract: check-conflicts with empty incoming_rows returns 200.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `post`
- **Khẳng định (tự động dò, 1).** `res.status_code == 200`
- **Vị trí.** [tests/test_e2e_student_journeys.py:494](../../../tests/test_e2e_student_journeys.py#L494)

<a id="tests-test_e2e_student_journeys-py-test_e2e25_second_reminder_upserts_not_duplicates"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E25_second_reminder_upserts_not_duplicates -->
#### `test_E2E25_second_reminder_upserts_not_duplicates`

- **Mục đích.** (docstring) Contract: setting a reminder twice should upsert (not duplicate).
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `commit_timetable`, `class_row`, `json`, `put`, `get`
- **Khẳng định (tự động dò, 3).** `r2.status_code == 200`; `r2.json()['offset_minutes'] == 30`; `len(matching) == 1`
- **Vị trí.** [tests/test_e2e_student_journeys.py:507](../../../tests/test_e2e_student_journeys.py#L507)

<a id="tests-test_e2e_student_journeys-py-test_e2e26_soft_deleted_event_invisible"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E26_soft_deleted_event_invisible -->
#### `test_E2E26_soft_deleted_event_invisible`

- **Mục đích.** (docstring) Contract: soft-deleted events (deleted_at set) are excluded from search.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `commit_timetable`, `class_row`, `json`, `get`, `datetime`, `commit`, `all`
- **Khẳng định (tự động dò, 1).** `all((e['id'] != eid for e in results))`
- **Vị trí.** [tests/test_e2e_student_journeys.py:526](../../../tests/test_e2e_student_journeys.py#L526)

<a id="tests-test_e2e_student_journeys-py-test_e2e27_task_status_scheduled_after_confirm"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E27_task_status_scheduled_after_confirm -->
#### `test_E2E27_task_status_scheduled_after_confirm`

- **Mục đích.** (docstring) Contract: Task.status transitions from PENDING to SCHEDULED on confirm.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `llm`, `reply`, `get`, `json`, `understand`, `skip`, `post`
- **Khẳng định (tự động dò, 2).** `confirm.status_code == 200`; `task.status == TaskStatus.SCHEDULED`
- **Vị trí.** [tests/test_e2e_student_journeys.py:549](../../../tests/test_e2e_student_journeys.py#L549)

<a id="tests-test_e2e_student_journeys-py-test_e2e28_imported_class_events_are_hard"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E28_imported_class_events_are_hard -->
#### `test_E2E28_imported_class_events_are_hard`

- **Mục đích.** (docstring) Contract: CLASS events from import must have is_hard=True.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `commit_timetable`, `class_row`, `json`
- **Khẳng định (tự động dò, 1).** `ev['is_hard'] is True`
- **Vị trí.** [tests/test_e2e_student_journeys.py:571](../../../tests/test_e2e_student_journeys.py#L571)

<a id="tests-test_e2e_student_journeys-py-test_e2e29_imported_exam_events_are_hard"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E29_imported_exam_events_are_hard -->
#### `test_E2E29_imported_exam_events_are_hard`

- **Mục đích.** (docstring) Contract: EXAM events must have is_hard=True.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `class_row`, `commit_timetable`, `json`
- **Khẳng định (tự động dò, 2).** `res.status_code == 200`; `ev['is_hard'] is True`
- **Vị trí.** [tests/test_e2e_student_journeys.py:583](../../../tests/test_e2e_student_journeys.py#L583)

<a id="tests-test_e2e_student_journeys-py-test_e2e30_confirm_conflict_at_confirm_time_returns_409"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E30_confirm_conflict_at_confirm_time_returns_409 -->
#### `test_E2E30_confirm_conflict_at_confirm_time_returns_409`

- **Mục đích.** (docstring) Contract: if a hard event is added AFTER proposal creation, confirm rejects with 409.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `llm`, `reply`, `get`, `json`, `understand`, `skip`, `Event`, `add`, `commit`, `post`
- **Khẳng định (tự động dò, 1).** `res.status_code == 409`
- **Vị trí.** [tests/test_e2e_student_journeys.py:598](../../../tests/test_e2e_student_journeys.py#L598)

<a id="tests-test_e2e_student_journeys-py-test_e2e31_new_user_has_empty_audit_trail"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E31_new_user_has_empty_audit_trail -->
#### `test_E2E31_new_user_has_empty_audit_trail`

- **Mục đích.** (docstring) Contract: new user with no reminders has empty audit list.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `get`, `json`
- **Khẳng định (tự động dò, 1).** `audit == []`
- **Vị trí.** [tests/test_e2e_student_journeys.py:631](../../../tests/test_e2e_student_journeys.py#L631)

<a id="tests-test_e2e_student_journeys-py-test_e2e32_parallel_user_proposals_independent"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E32_parallel_user_proposals_independent -->
#### `test_E2E32_parallel_user_proposals_independent`

- **Mục đích.** (docstring) Contract: Alice and Bob can both have PROPOSED proposals without interfering.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `bob`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `llm`, `reply`, `get`, `json`, `understand`
- **Khẳng định (tự động dò, 1).** `pa['id'] != pb['id']`
- **Vị trí.** [tests/test_e2e_student_journeys.py:640](../../../tests/test_e2e_student_journeys.py#L640)

<a id="tests-test_e2e_student_journeys-py-test_e2e33_multiple_events_same_day_all_returned"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E33_multiple_events_same_day_all_returned -->
#### `test_E2E33_multiple_events_same_day_all_returned`

- **Mục đích.** (docstring) Contract: multiple events on the same day all appear in search results.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `class_row`, `commit_timetable`, `get`, `json`
- **Khẳng định (tự động dò, 1).** `len(events) >= 2`
- **Vị trí.** [tests/test_e2e_student_journeys.py:656](../../../tests/test_e2e_student_journeys.py#L656)

<a id="tests-test_e2e_student_journeys-py-test_e2e34_reminder_on_nonexistent_event_is_404"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E34_reminder_on_nonexistent_event_is_404 -->
#### `test_E2E34_reminder_on_nonexistent_event_is_404`

- **Mục đích.** (docstring) Contract: PUT /reminders/999999 returns 404 for nonexistent event.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `put`
- **Khẳng định (tự động dò, 1).** `res.status_code == 404`
- **Vị trí.** [tests/test_e2e_student_journeys.py:678](../../../tests/test_e2e_student_journeys.py#L678)

<a id="tests-test_e2e_student_journeys-py-test_e2e35_pii_removed_before_llm"></a>
<!-- def: tests/test_e2e_student_journeys.py::test_E2E35_pii_removed_before_llm -->
#### `test_E2E35_pii_removed_before_llm`

- **Mục đích.** (docstring) Contract: phone/email/URL are redacted from the LLM prompt (privacy rule).
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `llm`, `reply`, `understand`
- **Khẳng định (tự động dò, 3).** `'0912345678' not in content`; `'<email>' not in content`; `'evil.io' not in content`
- **Vị trí.** [tests/test_e2e_student_journeys.py:688](../../../tests/test_e2e_student_journeys.py#L688)

<a id="tests-test_fe_event_store-py"></a>
<!-- file: tests/test_fe_event_store.py -->
## `tests/test_fe_event_store.py`

ES/ST: `event_store` hiển thị sự kiện thật và trang trạng thái Docker.

- **File:** [tests/test_fe_event_store.py](../../../tests/test_fe_event_store.py)

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_fe_event_store-py-fakeapi"></a>
<!-- def: tests/test_fe_event_store.py::FakeApi -->
#### `FakeApi`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `FakeApi`.
- **Input/Output (tự động dò).** Method: `__init__`, `list_events`.
- **Vị trí.** [tests/test_fe_event_store.py:15](../../../tests/test_fe_event_store.py#L15)

<a id="tests-test_fe_event_store-py-fakeapi-__init__"></a>
<!-- def: tests/test_fe_event_store.py::FakeApi.__init__ -->
#### `FakeApi.__init__`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: init.
- **Input/Output (tự động dò).** Vào: `token`, `reply`, `mode`. Ra: không trả giá trị (tác dụng phụ).
- **Vị trí.** [tests/test_fe_event_store.py:16](../../../tests/test_fe_event_store.py#L16)

<a id="tests-test_fe_event_store-py-fakeapi-list_events"></a>
<!-- def: tests/test_fe_event_store.py::FakeApi.list_events -->
#### `FakeApi.list_events`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: list events.
- **Input/Output (tự động dò).** Vào: `start`, `end`, `ok`, `failed`, `error`, `top_k`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `append`, `ok`, `failed`, `error`
- **Vị trí.** [tests/test_fe_event_store.py:19](../../../tests/test_fe_event_store.py#L19)

<a id="tests-test_fe_event_store-py-test_es01_logged_in_user_gets_backend_events_not_mock_data"></a>
<!-- def: tests/test_fe_event_store.py::test_ES01_logged_in_user_gets_backend_events_not_mock_data -->
#### `test_ES01_logged_in_user_gets_backend_events_not_mock_data`

- **Mục đích.** (suy từ tên) Kiểm chứng: ES01 logged in user gets backend events not mock data.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `EventStore`, `FakeApi`, `refresh`, `date`
- **Khẳng định (tự động dò, 2).** `[e['title'] for e in s.events] == ['Toán rời rạc'] and s.is_demo is False and (s.last_error is None)`; `s.events[0]['room'] == '' and s.events[0]['is_important'] is True`
- **Vị trí.** [tests/test_fe_event_store.py:30](../../../tests/test_fe_event_store.py#L30)

<a id="tests-test_fe_event_store-py-test_es02_request_covers_a_month_back_and_a_semester_ahead_and_asks_for_200"></a>
<!-- def: tests/test_fe_event_store.py::test_ES02_request_covers_a_month_back_and_a_semester_ahead_and_asks_for_200 -->
#### `test_ES02_request_covers_a_month_back_and_a_semester_ahead_and_asks_for_200`

- **Mục đích.** (suy từ tên) Kiểm chứng: ES02 request covers a month back and a semester ahead and asks for 200.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `FakeApi`, `EventStore`, `refresh`, `date`, `fromisoformat`, `timedelta`
- **Khẳng định (tự động dò, 2).** `datetime.fromisoformat(start).date() == date(2026, 11, 9) - timedelta(days=es.WINDOW_DAYS_BACK)`; `datetime.fromisoformat(end).date() == date(2026, 11, 9) + timedelta(days=es.WINDOW_DAYS_AHEAD) and …`
- **Vị trí.** [tests/test_fe_event_store.py:37](../../../tests/test_fe_event_store.py#L37)

<a id="tests-test_fe_event_store-py-test_es03_nobody_logged_in_means_demo_events_and_no_request"></a>
<!-- def: tests/test_fe_event_store.py::test_ES03_nobody_logged_in_means_demo_events_and_no_request -->
#### `test_ES03_nobody_logged_in_means_demo_events_and_no_request`

- **Mục đích.** (suy từ tên) Kiểm chứng: ES03 nobody logged in means demo events and no request.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `EventStore`, `FakeApi`, `refresh`
- **Khẳng định (tự động dò, 1).** `s.is_demo is True and s.events and (api.calls == [])`
- **Vị trí.** [tests/test_fe_event_store.py:45](../../../tests/test_fe_event_store.py#L45)

<a id="tests-test_fe_event_store-py-test_es04_failures_keep_the_old_events_and_record_the_reason"></a>
<!-- def: tests/test_fe_event_store.py::test_ES04_failures_keep_the_old_events_and_record_the_reason -->
#### `test_ES04_failures_keep_the_old_events_and_record_the_reason`

- **Mục đích.** (suy từ tên) Kiểm chứng: ES04 failures keep the old events and record the reason.
- **Input/Output (tự động dò).** Vào: `mode`, `expect`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `EventStore`, `set_events`, `refresh`, `FakeApi`
- **Khẳng định (tự động dò, 1).** `expect in s.last_error and len(s.events) == 1`
- **Vị trí.** [tests/test_fe_event_store.py:52](../../../tests/test_fe_event_store.py#L52)

<a id="tests-test_fe_event_store-py-test_es05_events_without_usable_times_are_dropped_and_the_rest_sorted"></a>
<!-- def: tests/test_fe_event_store.py::test_ES05_events_without_usable_times_are_dropped_and_the_rest_sorted -->
#### `test_ES05_events_without_usable_times_are_dropped_and_the_rest_sorted`

- **Mục đích.** (suy từ tên) Kiểm chứng: ES05 events without usable times are dropped and the rest sorted.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `EventStore`, `set_events`
- **Khẳng định (tự động dò, 1).** `[e['id'] for e in s.events] == [7, 2]`
- **Vị trí.** [tests/test_fe_event_store.py:59](../../../tests/test_fe_event_store.py#L59)

<a id="tests-test_fe_event_store-py-test_es06_by_date_groups_events_for_the_calendar_cells"></a>
<!-- def: tests/test_fe_event_store.py::test_ES06_by_date_groups_events_for_the_calendar_cells -->
#### `test_ES06_by_date_groups_events_for_the_calendar_cells`

- **Mục đích.** (suy từ tên) Kiểm chứng: ES06 by date groups events for the calendar cells.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `EventStore`, `set_events`, `by_date`, `date`
- **Khẳng định (tự động dò, 1).** `[e['id'] for e in grouped[date(2026, 11, 9)]] == [7, 8] and date(2026, 11, 10) not in grouped`
- **Vị trí.** [tests/test_fe_event_store.py:66](../../../tests/test_fe_event_store.py#L66)

<a id="tests-test_fe_event_store-py-test_es07_listeners_are_told_when_the_events_change"></a>
<!-- def: tests/test_fe_event_store.py::test_ES07_listeners_are_told_when_the_events_change -->
#### `test_ES07_listeners_are_told_when_the_events_change`

- **Mục đích.** (suy từ tên) Kiểm chứng: ES07 listeners are told when the events change.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `EventStore`, `on_change`, `append`, `set_events`, `use_demo`
- **Khẳng định (tự động dò, 1).** `seen[0] == 1 and seen[1] > 1`
- **Vị trí.** [tests/test_fe_event_store.py:73](../../../tests/test_fe_event_store.py#L73)

<a id="tests-test_fe_event_store-py-test_es08_screens_read_the_store_and_never_the_mock_list_directly"></a>
<!-- def: tests/test_fe_event_store.py::test_ES08_screens_read_the_store_and_never_the_mock_list_directly -->
#### `test_ES08_screens_read_the_store_and_never_the_mock_list_directly`

- **Mục đích.** (suy từ tên) Kiểm chứng: ES08 screens read the store and never the mock list directly.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `read_text`
- **Khẳng định (tự động dò, 2).** `'store.events' in src and 'from mock_data import' not in src and ('mock_events' not in src)`; `'event.get("important"' not in (FE_DIR / 'search_screen.py').read_text(encoding='utf-8')`
- **Vị trí.** [tests/test_fe_event_store.py:81](../../../tests/test_fe_event_store.py#L81)

<a id="tests-test_fe_event_store-py-status_app"></a>
<!-- def: tests/test_fe_event_store.py::status_app -->
#### `status_app`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: status app.
- **Input/Output (tự động dò).** Vào: `monkeypatch`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `fixture`, `spec_from_file_location`, `module_from_spec`, `exec_module`
- **Vị trí.** [tests/test_fe_event_store.py:90](../../../tests/test_fe_event_store.py#L90)

<a id="tests-test_fe_event_store-py-test_st01_status_page_shows_ok_when_the_backend_answers"></a>
<!-- def: tests/test_fe_event_store.py::test_ST01_status_page_shows_ok_when_the_backend_answers -->
#### `test_ST01_status_page_shows_ok_when_the_backend_answers`

- **Mục đích.** (suy từ tên) Kiểm chứng: ST01 status page shows ok when the backend answers.
- **Input/Output (tự động dò).** Vào: `status_app`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `setattr`, `Response`, `Request`, `TestClient`, `get`, `count`
- **Khẳng định (tự động dò, 1).** `html.count('OK') >= 2 and 'DOWN' not in html and ('Backend' in html)`
- **Vị trí.** [tests/test_fe_event_store.py:97](../../../tests/test_fe_event_store.py#L97)

<a id="tests-test_fe_event_store-py-test_st02_status_page_shows_down_instead_of_crashing_when_the_backend_is_unreachable"></a>
<!-- def: tests/test_fe_event_store.py::test_ST02_status_page_shows_down_instead_of_crashing_when_the_backend_is_unreachable -->
#### `test_ST02_status_page_shows_down_instead_of_crashing_when_the_backend_is_unreachable`

- **Mục đích.** (suy từ tên) Kiểm chứng: ST02 status page shows down instead of crashing when the backend is unreachable.
- **Input/Output (tự động dò).** Vào: `status_app`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ConnectError`, `setattr`, `TestClient`, `get`
- **Khẳng định (tự động dò, 1).** `res.status_code == 200 and 'DOWN' in res.text and ('ConnectError' in res.text)`
- **Vị trí.** [tests/test_fe_event_store.py:105](../../../tests/test_fe_event_store.py#L105)

<a id="tests-test_fe_event_store-py-test_st02_status_page_shows_down_instead_of_crashing_when_the_backend_is_unreachable-boom"></a>
<!-- def: tests/test_fe_event_store.py::test_ST02_status_page_shows_down_instead_of_crashing_when_the_backend_is_unreachable.boom -->
#### `test_ST02_status_page_shows_down_instead_of_crashing_when_the_backend_is_unreachable.boom`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: boom.
- **Input/Output (tự động dò).** Vào: `url`, `timeout`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ConnectError`
- **Vị trí.** [tests/test_fe_event_store.py:108](../../../tests/test_fe_event_store.py#L108)

<a id="tests-test_fe_event_store-py-test_st03_status_server_has_its_own_health_endpoint"></a>
<!-- def: tests/test_fe_event_store.py::test_ST03_status_server_has_its_own_health_endpoint -->
#### `test_ST03_status_server_has_its_own_health_endpoint`

- **Mục đích.** (suy từ tên) Kiểm chứng: ST03 status server has its own health endpoint.
- **Input/Output (tự động dò).** Vào: `status_app`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `TestClient`, `get`, `json`
- **Khẳng định (tự động dò, 1).** `TestClient(status_app.app).get('/health').json() == {'status': 'ok'}`
- **Vị trí.** [tests/test_fe_event_store.py:116](../../../tests/test_fe_event_store.py#L116)

<a id="tests-test_fe_fallback-py"></a>
<!-- file: tests/test_fe_fallback.py -->
## `tests/test_fe_fallback.py`

FB: helper timeout/parse offline; không cần Kivy.

- **File:** [tests/test_fe_fallback.py](../../../tests/test_fe_fallback.py)

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_fe_fallback-py-test_fb01_timeouts_are_recognised_but_refused_connections_are_not"></a>
<!-- def: tests/test_fe_fallback.py::test_FB01_timeouts_are_recognised_but_refused_connections_are_not -->
#### `test_FB01_timeouts_are_recognised_but_refused_connections_are_not`

- **Mục đích.** (suy từ tên) Kiểm chứng: FB01 timeouts are recognised but refused connections are not.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `is_timeout`, `TimeoutError`, `timeout`, `Exception`, `ConnectionRefusedError`, `OSError`
- **Khẳng định (tự động dò, 3).** `fallback.is_timeout(TimeoutError()) and fallback.is_timeout(socket.timeout('timed out'))`; `fallback.is_timeout(Exception('The read operation timed out'))`; `not fallback.is_timeout(ConnectionRefusedError('refused')) and (not fallback.is_timeout(OSError('no…`
- **Vị trí.** [tests/test_fe_fallback.py:13](../../../tests/test_fe_fallback.py#L13)

<a id="tests-test_fe_fallback-py-test_fb02_parse_request_reads_duration_and_activity"></a>
<!-- def: tests/test_fe_fallback.py::test_FB02_parse_request_reads_duration_and_activity -->
#### `test_FB02_parse_request_reads_duration_and_activity`

- **Mục đích.** (suy từ tên) Kiểm chứng: FB02 parse request reads duration and activity.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse_request`
- **Khẳng định (tự động dò, 1).** `r == {'title': 'làm đồ án', 'duration_minutes': 180, 'fallback_mode': True}`
- **Vị trí.** [tests/test_fe_fallback.py:19](../../../tests/test_fe_fallback.py#L19)

<a id="tests-test_fe_fallback-py-test_fb03_parse_request_units"></a>
<!-- def: tests/test_fe_fallback.py::test_FB03_parse_request_units -->
#### `test_FB03_parse_request_units`

- **Mục đích.** (suy từ tên) Kiểm chứng: FB03 parse request units.
- **Input/Output (tự động dò).** Vào: `text`, `minutes`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `parse_request`
- **Khẳng định (tự động dò, 1).** `fallback.parse_request(text)['duration_minutes'] == minutes`
- **Vị trí.** [tests/test_fe_fallback.py:25](../../../tests/test_fe_fallback.py#L25)

<a id="tests-test_fe_fallback-py-test_fb04_missing_or_absurd_duration_falls_back_to_60"></a>
<!-- def: tests/test_fe_fallback.py::test_FB04_missing_or_absurd_duration_falls_back_to_60 -->
#### `test_FB04_missing_or_absurd_duration_falls_back_to_60`

- **Mục đích.** (suy từ tên) Kiểm chứng: FB04 missing or absurd duration falls back to 60.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse_request`
- **Khẳng định (tự động dò, 2).** `fallback.parse_request('xếp lịch học bài')['duration_minutes'] == 60`; `fallback.parse_request('ngủ 100 giờ')['duration_minutes'] == 60`
- **Vị trí.** [tests/test_fe_fallback.py:29](../../../tests/test_fe_fallback.py#L29)

<a id="tests-test_fe_fallback-py-test_fb05_empty_title_gets_a_default_name"></a>
<!-- def: tests/test_fe_fallback.py::test_FB05_empty_title_gets_a_default_name -->
#### `test_FB05_empty_title_gets_a_default_name`

- **Mục đích.** (suy từ tên) Kiểm chứng: FB05 empty title gets a default name.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse_request`
- **Khẳng định (tự động dò, 1).** `fallback.parse_request('xếp 2 tiếng')['title'] == 'Activity'`
- **Vị trí.** [tests/test_fe_fallback.py:34](../../../tests/test_fe_fallback.py#L34)

<a id="tests-test_fe_fallback-py-test_fb06_timeout_is_a_strict_positive_number_and_wired_into_the_chat_request"></a>
<!-- def: tests/test_fe_fallback.py::test_FB06_timeout_is_a_strict_positive_number_and_wired_into_the_chat_request -->
#### `test_FB06_timeout_is_a_strict_positive_number_and_wired_into_the_chat_request`

- **Mục đích.** (suy từ tên) Kiểm chứng: FB06 timeout is a strict positive number and wired into the chat request.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `read_text`
- **Khẳng định (tự động dò, 2).** `0 < fallback.AI_TIMEOUT_SECONDS <= 10`; `'timeout=AI_TIMEOUT_SECONDS' in client_src and 'reschedule_proposal_id' in client_src`
- **Vị trí.** [tests/test_fe_fallback.py:38](../../../tests/test_fe_fallback.py#L38)

<a id="tests-test_fe_fallback-py-test_fb07_offline_parser_handles_time_ranges_and_clock_times"></a>
<!-- def: tests/test_fe_fallback.py::test_FB07_offline_parser_handles_time_ranges_and_clock_times -->
#### `test_FB07_offline_parser_handles_time_ranges_and_clock_times`

- **Mục đích.** (suy từ tên) Kiểm chứng: FB07 offline parser handles time ranges and clock times.
- **Input/Output (tự động dò).** Vào: `text`, `title`, `minutes`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `parse_request`
- **Khẳng định (tự động dò, 1).** `(r['title'], r['duration_minutes']) == (title, minutes)`
- **Vị trí.** [tests/test_fe_fallback.py:51](../../../tests/test_fe_fallback.py#L51)

<a id="tests-test_fe_fallback-py-test_fb08_offline_parser_strips_english_dates_tod_and_boilerplate"></a>
<!-- def: tests/test_fe_fallback.py::test_FB08_offline_parser_strips_english_dates_tod_and_boilerplate -->
#### `test_FB08_offline_parser_strips_english_dates_tod_and_boilerplate`

- **Mục đích.** (suy từ tên) Kiểm chứng: FB08 offline parser strips english dates tod and boilerplate.
- **Input/Output (tự động dò).** Vào: `text`, `expected_title`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `parse_request`
- **Khẳng định (tự động dò, 1).** `fallback.parse_request(text)['title'] == expected_title`
- **Vị trí.** [tests/test_fe_fallback.py:61](../../../tests/test_fe_fallback.py#L61)

<a id="tests-test_fe_notifier-py"></a>
<!-- file: tests/test_fe_notifier.py -->
## `tests/test_fe_notifier.py`

NT: lịch nhắc cục bộ với timer và notifier giả. **Học:** dependency injection cho thời gian.

- **File:** [tests/test_fe_notifier.py](../../../tests/test_fe_notifier.py)

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_fe_notifier-py-faketimer"></a>
<!-- def: tests/test_fe_notifier.py::FakeTimer -->
#### `FakeTimer`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `FakeTimer`.
- **Input/Output (tự động dò).** Method: `__init__`, `cancel`.
- **Vị trí.** [tests/test_fe_notifier.py:14](../../../tests/test_fe_notifier.py#L14)

<a id="tests-test_fe_notifier-py-faketimer-__init__"></a>
<!-- def: tests/test_fe_notifier.py::FakeTimer.__init__ -->
#### `FakeTimer.__init__`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: init.
- **Input/Output (tự động dò).** Vào: `delay`, `callback`. Ra: không trả giá trị (tác dụng phụ).
- **Vị trí.** [tests/test_fe_notifier.py:15](../../../tests/test_fe_notifier.py#L15)

<a id="tests-test_fe_notifier-py-faketimer-cancel"></a>
<!-- def: tests/test_fe_notifier.py::FakeTimer.cancel -->
#### `FakeTimer.cancel`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: cancel.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Vị trí.** [tests/test_fe_notifier.py:18](../../../tests/test_fe_notifier.py#L18)

<a id="tests-test_fe_notifier-py-harness"></a>
<!-- def: tests/test_fe_notifier.py::Harness -->
#### `Harness`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `Harness`.
- **Input/Output (tự động dò).** Method: `__init__`, `_timer`, `report_reminder_scheduled`, `report_reminder_delivered`.
- **Vị trí.** [tests/test_fe_notifier.py:22](../../../tests/test_fe_notifier.py#L22)

<a id="tests-test_fe_notifier-py-harness-__init__"></a>
<!-- def: tests/test_fe_notifier.py::Harness.__init__ -->
#### `Harness.__init__`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: init.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ReminderScheduler`, `append`
- **Vị trí.** [tests/test_fe_notifier.py:23](../../../tests/test_fe_notifier.py#L23)

<a id="tests-test_fe_notifier-py-harness-_timer"></a>
<!-- def: tests/test_fe_notifier.py::Harness._timer -->
#### `Harness._timer`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: timer.
- **Input/Output (tự động dò).** Vào: `delay`, `cb`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `FakeTimer`, `append`
- **Vị trí.** [tests/test_fe_notifier.py:28](../../../tests/test_fe_notifier.py#L28)

<a id="tests-test_fe_notifier-py-harness-report_reminder_scheduled"></a>
<!-- def: tests/test_fe_notifier.py::Harness.report_reminder_scheduled -->
#### `Harness.report_reminder_scheduled`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: report reminder scheduled.
- **Input/Output (tự động dò).** Vào: `event_id`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `append`
- **Vị trí.** [tests/test_fe_notifier.py:33](../../../tests/test_fe_notifier.py#L33)

<a id="tests-test_fe_notifier-py-harness-report_reminder_delivered"></a>
<!-- def: tests/test_fe_notifier.py::Harness.report_reminder_delivered -->
#### `Harness.report_reminder_delivered`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: report reminder delivered.
- **Input/Output (tự động dò).** Vào: `event_id`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `append`
- **Vị trí.** [tests/test_fe_notifier.py:36](../../../tests/test_fe_notifier.py#L36)

<a id="tests-test_fe_notifier-py-iso"></a>
<!-- def: tests/test_fe_notifier.py::iso -->
#### `iso`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: iso.
- **Input/Output (tự động dò).** Vào: `minutes_from_now`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `isoformat`, `timedelta`
- **Vị trí.** [tests/test_fe_notifier.py:40](../../../tests/test_fe_notifier.py#L40)

<a id="tests-test_fe_notifier-py-test_nt01_future_reminder_is_armed_with_the_right_delay_and_audited"></a>
<!-- def: tests/test_fe_notifier.py::test_NT01_future_reminder_is_armed_with_the_right_delay_and_audited -->
#### `test_NT01_future_reminder_is_armed_with_the_right_delay_and_audited`

- **Mục đích.** (suy từ tên) Kiểm chứng: NT01 future reminder is armed with the right delay and audited.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `Harness`, `schedule`, `iso`, `pending`
- **Khẳng định (tự động dò, 2).** `h.s.schedule(7, iso(90), 'Work on project') is True`; `h.timers[0].delay == 90 * 60 and h.s.pending() == [7] and (h.sched == [7])`
- **Vị trí.** [tests/test_fe_notifier.py:44](../../../tests/test_fe_notifier.py#L44)

<a id="tests-test_fe_notifier-py-test_nt02_firing_shows_a_notification_and_reports_delivery"></a>
<!-- def: tests/test_fe_notifier.py::test_NT02_firing_shows_a_notification_and_reports_delivery -->
#### `test_NT02_firing_shows_a_notification_and_reports_delivery`

- **Mục đích.** (suy từ tên) Kiểm chứng: NT02 firing shows a notification and reports delivery.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `Harness`, `schedule`, `iso`, `callback`, `pending`
- **Khẳng định (tự động dò, 1).** `h.shown == [('Upcoming Event', 'Work on project starts in 30 mins')] and h.deliv == [7] and (h.s.pe…`
- **Vị trí.** [tests/test_fe_notifier.py:50](../../../tests/test_fe_notifier.py#L50)

<a id="tests-test_fe_notifier-py-test_nt03_rescheduling_cancels_the_old_alarm"></a>
<!-- def: tests/test_fe_notifier.py::test_NT03_rescheduling_cancels_the_old_alarm -->
#### `test_NT03_rescheduling_cancels_the_old_alarm`

- **Mục đích.** (suy từ tên) Kiểm chứng: NT03 rescheduling cancels the old alarm.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `Harness`, `schedule`, `iso`, `pending`
- **Khẳng định (tự động dò, 1).** `h.timers[0].cancelled is True and h.timers[1].cancelled is False and (h.s.pending() == [7])`
- **Vị trí.** [tests/test_fe_notifier.py:57](../../../tests/test_fe_notifier.py#L57)

<a id="tests-test_fe_notifier-py-test_nt04_cancel_removes_the_alarm_and_unknown_cancel_is_harmless"></a>
<!-- def: tests/test_fe_notifier.py::test_NT04_cancel_removes_the_alarm_and_unknown_cancel_is_harmless -->
#### `test_NT04_cancel_removes_the_alarm_and_unknown_cancel_is_harmless`

- **Mục đích.** (suy từ tên) Kiểm chứng: NT04 cancel removes the alarm and unknown cancel is harmless.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `Harness`, `schedule`, `iso`, `cancel`
- **Khẳng định (tự động dò, 1).** `h.s.cancel(7) is True and h.timers[0].cancelled and (h.s.cancel(7) is False)`
- **Vị trí.** [tests/test_fe_notifier.py:64](../../../tests/test_fe_notifier.py#L64)

<a id="tests-test_fe_notifier-py-test_nt05_recently_overdue_fires_now_but_long_past_is_skipped"></a>
<!-- def: tests/test_fe_notifier.py::test_NT05_recently_overdue_fires_now_but_long_past_is_skipped -->
#### `test_NT05_recently_overdue_fires_now_but_long_past_is_skipped`

- **Mục đích.** (suy từ tên) Kiểm chứng: NT05 recently overdue fires now but long past is skipped.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `Harness`, `schedule`, `iso`, `pending`
- **Khẳng định (tự động dò, 2).** `h.s.schedule(1, iso(-2), 'late') is True and h.timers[0].delay == 0`; `h.s.schedule(2, iso(-60), 'ancient') is False and h.s.pending() == [1]`
- **Vị trí.** [tests/test_fe_notifier.py:70](../../../tests/test_fe_notifier.py#L70)

<a id="tests-test_fe_notifier-py-test_nt06_confirm_response_arms_one_alarm_per_block_with_event_titles"></a>
<!-- def: tests/test_fe_notifier.py::test_NT06_confirm_response_arms_one_alarm_per_block_with_event_titles -->
#### `test_NT06_confirm_response_arms_one_alarm_per_block_with_event_titles`

- **Mục đích.** (suy từ tên) Kiểm chứng: NT06 confirm response arms one alarm per block with event titles.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `Harness`, `iso`, `schedule_from_confirm`, `pending`, `callback`
- **Khẳng định (tự động dò, 2).** `h.s.schedule_from_confirm(body) == 2 and h.s.pending() == [1, 2] and (h.sched == [1, 2])`; `h.shown[0][1] == 'Study starts in 15 mins'`
- **Vị trí.** [tests/test_fe_notifier.py:76](../../../tests/test_fe_notifier.py#L76)

<a id="tests-test_fe_notifier-py-test_nt07_naive_fire_at_is_treated_as_vietnam_time"></a>
<!-- def: tests/test_fe_notifier.py::test_NT07_naive_fire_at_is_treated_as_vietnam_time -->
#### `test_NT07_naive_fire_at_is_treated_as_vietnam_time`

- **Mục đích.** (suy từ tên) Kiểm chứng: NT07 naive fire at is treated as vietnam time.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `Harness`, `schedule`, `isoformat`, `replace`, `timedelta`
- **Khẳng định (tự động dò, 1).** `h.timers[0].delay == 30 * 60`
- **Vị trí.** [tests/test_fe_notifier.py:86](../../../tests/test_fe_notifier.py#L86)

<a id="tests-test_fe_notifier-py-test_nt08_android_alarm_is_a_safe_noop_off_device_and_api_reports_use_device_time"></a>
<!-- def: tests/test_fe_notifier.py::test_NT08_android_alarm_is_a_safe_noop_off_device_and_api_reports_use_device_time -->
#### `test_NT08_android_alarm_is_a_safe_noop_off_device_and_api_reports_use_device_time`

- **Mục đích.** (suy từ tên) Kiểm chứng: NT08 android alarm is a safe noop off device and api reports use device time.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `android_alarm`, `read_text`
- **Khẳng định (tự động dò, 2).** `notifier.android_alarm(1, 0, 'x') is False`; `'report_reminder_scheduled' in src and '_device_time' in src`
- **Vị trí.** [tests/test_fe_notifier.py:92](../../../tests/test_fe_notifier.py#L92)

<a id="tests-test_fe_oauth_flow-py"></a>
<!-- file: tests/test_fe_oauth_flow.py -->
## `tests/test_fe_oauth_flow.py`

OF: loopback redirect của app: state, từ chối, timeout, giải phóng cổng.

- **File:** [tests/test_fe_oauth_flow.py](../../../tests/test_fe_oauth_flow.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/routers/oauth.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_fe_oauth_flow-py-visit"></a>
<!-- def: tests/test_fe_oauth_flow.py::visit -->
#### `visit`

- **Mục đích.** (docstring) what the browser does after consent (ignoring any system proxy: the target is this machine).
- **Input/Output (tự động dò).** Vào: `url` (`str`). Ra: `int`.
- **Lời gọi theo thứ tự (tự động dò).** `build_opener`, `ProxyHandler`, `open`
- **Vị trí.** [tests/test_fe_oauth_flow.py:17](../../../tests/test_fe_oauth_flow.py#L17)

<a id="tests-test_fe_oauth_flow-py-waiter"></a>
<!-- def: tests/test_fe_oauth_flow.py::Waiter -->
#### `Waiter`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `Waiter`.
- **Input/Output (tự động dò).** Method: `__init__`, `__call__`.
- **Vị trí.** [tests/test_fe_oauth_flow.py:27](../../../tests/test_fe_oauth_flow.py#L27)

<a id="tests-test_fe_oauth_flow-py-waiter-__init__"></a>
<!-- def: tests/test_fe_oauth_flow.py::Waiter.__init__ -->
#### `Waiter.__init__`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: init.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `Event`
- **Vị trí.** [tests/test_fe_oauth_flow.py:28](../../../tests/test_fe_oauth_flow.py#L28)

<a id="tests-test_fe_oauth_flow-py-waiter-__call__"></a>
<!-- def: tests/test_fe_oauth_flow.py::Waiter.__call__ -->
#### `Waiter.__call__`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: call.
- **Input/Output (tự động dò).** Vào: `result`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `append`
- **Vị trí.** [tests/test_fe_oauth_flow.py:31](../../../tests/test_fe_oauth_flow.py#L31)

<a id="tests-test_fe_oauth_flow-py-listening"></a>
<!-- def: tests/test_fe_oauth_flow.py::listening -->
#### `listening`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: listening.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: generator.
- **Lời gọi theo thứ tự (tự động dò).** `fixture`, `LoopbackReceiver`, `Waiter`, `wait`, `cancel`
- **Vị trí.** [tests/test_fe_oauth_flow.py:37](../../../tests/test_fe_oauth_flow.py#L37)

<a id="tests-test_fe_oauth_flow-py-test_of01_redirect_with_our_state_delivers_the_code"></a>
<!-- def: tests/test_fe_oauth_flow.py::test_OF01_redirect_with_our_state_delivers_the_code -->
#### `test_OF01_redirect_with_our_state_delivers_the_code`

- **Mục đích.** (suy từ tên) Kiểm chứng: OF01 redirect with our state delivers the code.
- **Input/Output (tự động dò).** Vào: `listening`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `startswith`, `endswith`, `visit`, `urlencode`, `wait`, `CallbackResult`
- **Khẳng định (tự động dò, 3).** `receiver.redirect_uri.startswith('http://127.0.0.1:') and receiver.redirect_uri.endswith('/oauth/ca…`; `visit(f"{receiver.redirect_uri}?{urlencode({'code': 'abc', 'state': 'good-state'})}") == 200`; `waiter.done.wait(5) and waiter.results == [oauth_flow.CallbackResult(code='abc')]`
- **Vị trí.** [tests/test_fe_oauth_flow.py:44](../../../tests/test_fe_oauth_flow.py#L44)

<a id="tests-test_fe_oauth_flow-py-test_of02_foreign_state_and_other_paths_are_ignored"></a>
<!-- def: tests/test_fe_oauth_flow.py::test_OF02_foreign_state_and_other_paths_are_ignored -->
#### `test_OF02_foreign_state_and_other_paths_are_ignored`

- **Mục đích.** (suy từ tên) Kiểm chứng: OF02 foreign state and other paths are ignored.
- **Input/Output (tự động dò).** Vào: `listening`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `visit`, `replace`, `wait`
- **Khẳng định (tự động dò, 5).** `visit(f'{receiver.redirect_uri}?code=evil&state=forged') == 400`; `visit(f'{receiver.redirect_uri}?code=evil') == 400`; `visit(receiver.redirect_uri.replace('/oauth/callback', '/favicon.ico')) == 404`
- **Vị trí.** [tests/test_fe_oauth_flow.py:51](../../../tests/test_fe_oauth_flow.py#L51)

<a id="tests-test_fe_oauth_flow-py-test_of03_refused_consent_is_reported"></a>
<!-- def: tests/test_fe_oauth_flow.py::test_OF03_refused_consent_is_reported -->
#### `test_OF03_refused_consent_is_reported`

- **Mục đích.** (suy từ tên) Kiểm chứng: OF03 refused consent is reported.
- **Input/Output (tự động dò).** Vào: `listening`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `visit`, `wait`, `CallbackResult`
- **Khẳng định (tự động dò, 1).** `waiter.done.wait(5) and waiter.results == [oauth_flow.CallbackResult(error='access_denied')]`
- **Vị trí.** [tests/test_fe_oauth_flow.py:61](../../../tests/test_fe_oauth_flow.py#L61)

<a id="tests-test_fe_oauth_flow-py-test_of04_time_out_is_reported_and_cancel_is_silent_and_frees_the_port"></a>
<!-- def: tests/test_fe_oauth_flow.py::test_OF04_time_out_is_reported_and_cancel_is_silent_and_frees_the_port -->
#### `test_OF04_time_out_is_reported_and_cancel_is_silent_and_frees_the_port`

- **Mục đích.** (suy từ tên) Kiểm chứng: OF04 time out is reported and cancel is silent and frees the port.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `LoopbackReceiver`, `Waiter`, `wait`, `split`, `raises`, `cancel`
- **Khẳng định (tự động dò, 2).** `waiter.done.wait(5) and waiter.results[0].error == 'sign-in timed out'`; `not waiter.results`
- **Vị trí.** [tests/test_fe_oauth_flow.py:67](../../../tests/test_fe_oauth_flow.py#L67)

<a id="tests-test_fe_oauth_flow-py-test_of05_full_round_trip_with_the_backend"></a>
<!-- def: tests/test_fe_oauth_flow.py::test_OF05_full_round_trip_with_the_backend -->
#### `test_OF05_full_round_trip_with_the_backend`

- **Mục đích.** (suy từ tên) Kiểm chứng: OF05 full round trip with the backend.
- **Input/Output (tự động dò).** Vào: `client`, `monkeypatch`, `listening`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `setenv`, `update`, `setattr`, `LoopbackReceiver`, `Waiter`, `get`, `json`, `wait`, `visit`, `urlencode` …
- **Khẳng định (tự động dò, 3).** `waiter.done.wait(5)`; `res.status_code == 200 and res.json()['access_token']`; `seen == {'code': 'one-time', 'redirect_uri': receiver.redirect_uri}`
- **Vị trí.** [tests/test_fe_oauth_flow.py:82](../../../tests/test_fe_oauth_flow.py#L82)

<a id="tests-test_fe_oauth_flow-py-test_of05_full_round_trip_with_the_backend-profile"></a>
<!-- def: tests/test_fe_oauth_flow.py::test_OF05_full_round_trip_with_the_backend.profile -->
#### `test_OF05_full_round_trip_with_the_backend.profile`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: profile.
- **Input/Output (tự động dò).** Vào: `provider`, `code`, `redirect_uri`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `update`
- **Vị trí.** [tests/test_fe_oauth_flow.py:87](../../../tests/test_fe_oauth_flow.py#L87)

<a id="tests-test_fe_oauth_flow-py-test_of06_buttons_use_the_real_flow_and_docker_passes_the_credentials"></a>
<!-- def: tests/test_fe_oauth_flow.py::test_OF06_buttons_use_the_real_flow_and_docker_passes_the_credentials -->
#### `test_OF06_buttons_use_the_real_flow_and_docker_passes_the_credentials`

- **Mục đích.** (suy từ tên) Kiểm chứng: OF06 buttons use the real flow and docker passes the credentials.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `read_text`, `count`
- **Khẳng định (tự động dò, 4).** `'simulate_oauth_login' not in screen`; `screen.count('start_oauth_login("google")') == screen.count('start_oauth_login("github")') == 2`; `f'{name}: ${{{name}:-}}' in compose`
- **Vị trí.** [tests/test_fe_oauth_flow.py:103](../../../tests/test_fe_oauth_flow.py#L103)

<a id="tests-test_free_slots_accuracy-py"></a>
<!-- file: tests/test_free_slots_accuracy.py -->
## `tests/test_free_slots_accuracy.py`

Độ chính xác `find_free_slots`: ca tay và ca ngẫu nhiên so với lời giải vét cạn (oracle testing).

- **File:** [tests/test_free_slots_accuracy.py](../../../tests/test_free_slots_accuracy.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/services/search_engine.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_free_slots_accuracy-py-at"></a>
<!-- def: tests/test_free_slots_accuracy.py::at -->
#### `at`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: at.
- **Input/Output (tự động dò).** Vào: `h` (`int`), `m` (`int`), `s` (`int`), `day` (`int`). Ra: `datetime`.
- **Lời gọi theo thứ tự (tự động dò).** `timedelta`
- **Vị trí.** [tests/test_free_slots_accuracy.py:32](../../../tests/test_free_slots_accuracy.py#L32)

<a id="tests-test_free_slots_accuracy-py-ev"></a>
<!-- def: tests/test_free_slots_accuracy.py::ev -->
#### `ev`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: ev.
- **Input/Output (tự động dò).** Vào: `start` (`datetime`), `end` (`datetime`), `kind`, `i` (`int`). Ra: `EventDomain`.
- **Lời gọi theo thứ tự (tự động dò).** `EventDomain`
- **Vị trí.** [tests/test_free_slots_accuracy.py:36](../../../tests/test_free_slots_accuracy.py#L36)

<a id="tests-test_free_slots_accuracy-py-run"></a>
<!-- def: tests/test_free_slots_accuracy.py::run -->
#### `run`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: run.
- **Input/Output (tự động dò).** Vào: `events`, `ws`, `we`, `dur`, `kw`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `find_free_slots`
- **Vị trí.** [tests/test_free_slots_accuracy.py:41](../../../tests/test_free_slots_accuracy.py#L41)

<a id="tests-test_free_slots_accuracy-py-testknownanswers"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers -->
#### `TestKnownAnswers`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `TestKnownAnswers`.
- **Input/Output (tự động dò).** Method: `test_01_no_events_whole_window`, `test_02_one_event_in_the_middle`, `test_03_event_at_window_start`, `test_04_event_at_window_end`, `test_05_event_covers_whole_window`, `test_06_event_ends_off_grid_start_rounds_up`, `test_07_event_starts_off_grid_end_rounds_down`, `test_08_min_break_extends_both_sides`, `test_09_overlapping_events_merge`, `test_10_touching_events_merge`, `test_11_deadline_does_not_block`, `test_12_every_timed_kind_blocks`, `test_13_gap_exactly_duration_is_kept`, `test_14_gap_shorter_than_duration_is_dropped`, `test_15_sleep_blocks_early_morning`, `test_16_sleep_across_midnight_window`, `test_17_equal_sleep_times_disable_blocking`, `test_18_only_one_sleep_bound_means_no_sleep`, `test_19_empty_or_inverted_window`, `test_20_non_positive_duration_raises`, `test_21_naive_datetime_raises`, `test_22_event_in_utc_window_in_vn`, `test_23_event_overlapping_window_start`, `test_24_event_outside_window_ignored`, `test_25_window_start_off_grid`, `test_26_window_end_off_grid`, `test_27_step_30_minutes`, `test_28_break_and_sleep_together`, `test_29_duration_longer_than_window`, `test_30_input_order_does_not_matter`, `test_31_seconds_on_event_end_round_start_up`, `test_32_zero_length_non_deadline_event_does_not_block`, `test_33_two_day_window_events_on_both_days`, `test_34_many_back_to_back_events_leave_no_gap`, `test_35_big_break_swallows_small_gap`.
- **Vị trí.** [tests/test_free_slots_accuracy.py:49](../../../tests/test_free_slots_accuracy.py#L49)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_01_no_events_whole_window"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_01_no_events_whole_window -->
#### `TestKnownAnswers.test_01_no_events_whole_window`

- **Mục đích.** (suy từ tên) Kiểm chứng: 01 no events whole window.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `run`, `at`
- **Khẳng định (tự động dò, 1).** `run([], *W) == [(at(8), at(18))]`
- **Vị trí.** [tests/test_free_slots_accuracy.py:50](../../../tests/test_free_slots_accuracy.py#L50)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_02_one_event_in_the_middle"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_02_one_event_in_the_middle -->
#### `TestKnownAnswers.test_02_one_event_in_the_middle`

- **Mục đích.** (suy từ tên) Kiểm chứng: 02 one event in the middle.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `run`, `ev`, `at`
- **Khẳng định (tự động dò, 1).** `run([ev(at(10), at(11))], *W) == [(at(8), at(10)), (at(11), at(18))]`
- **Vị trí.** [tests/test_free_slots_accuracy.py:53](../../../tests/test_free_slots_accuracy.py#L53)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_03_event_at_window_start"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_03_event_at_window_start -->
#### `TestKnownAnswers.test_03_event_at_window_start`

- **Mục đích.** (suy từ tên) Kiểm chứng: 03 event at window start.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `run`, `ev`, `at`
- **Khẳng định (tự động dò, 1).** `run([ev(at(8), at(9))], *W) == [(at(9), at(18))]`
- **Vị trí.** [tests/test_free_slots_accuracy.py:56](../../../tests/test_free_slots_accuracy.py#L56)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_04_event_at_window_end"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_04_event_at_window_end -->
#### `TestKnownAnswers.test_04_event_at_window_end`

- **Mục đích.** (suy từ tên) Kiểm chứng: 04 event at window end.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `run`, `ev`, `at`
- **Khẳng định (tự động dò, 1).** `run([ev(at(17), at(18))], *W) == [(at(8), at(17))]`
- **Vị trí.** [tests/test_free_slots_accuracy.py:59](../../../tests/test_free_slots_accuracy.py#L59)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_05_event_covers_whole_window"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_05_event_covers_whole_window -->
#### `TestKnownAnswers.test_05_event_covers_whole_window`

- **Mục đích.** (suy từ tên) Kiểm chứng: 05 event covers whole window.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `run`, `ev`, `at`
- **Khẳng định (tự động dò, 1).** `run([ev(at(7), at(19))], *W) == []`
- **Vị trí.** [tests/test_free_slots_accuracy.py:62](../../../tests/test_free_slots_accuracy.py#L62)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_06_event_ends_off_grid_start_rounds_up"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_06_event_ends_off_grid_start_rounds_up -->
#### `TestKnownAnswers.test_06_event_ends_off_grid_start_rounds_up`

- **Mục đích.** (suy từ tên) Kiểm chứng: 06 event ends off grid start rounds up.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `run`, `ev`, `at`
- **Khẳng định (tự động dò, 1).** `run([ev(at(8), at(9, 7))], *W) == [(at(9, 15), at(18))]`
- **Vị trí.** [tests/test_free_slots_accuracy.py:65](../../../tests/test_free_slots_accuracy.py#L65)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_07_event_starts_off_grid_end_rounds_down"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_07_event_starts_off_grid_end_rounds_down -->
#### `TestKnownAnswers.test_07_event_starts_off_grid_end_rounds_down`

- **Mục đích.** (suy từ tên) Kiểm chứng: 07 event starts off grid end rounds down.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `run`, `ev`, `at`
- **Khẳng định (tự động dò, 1).** `run([ev(at(12, 50), at(14))], *W) == [(at(8), at(12, 45)), (at(14), at(18))]`
- **Vị trí.** [tests/test_free_slots_accuracy.py:68](../../../tests/test_free_slots_accuracy.py#L68)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_08_min_break_extends_both_sides"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_08_min_break_extends_both_sides -->
#### `TestKnownAnswers.test_08_min_break_extends_both_sides`

- **Mục đích.** (suy từ tên) Kiểm chứng: 08 min break extends both sides.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `run`, `ev`, `at`
- **Khẳng định (tự động dò, 1).** `run([ev(at(10), at(11))], *W, min_break_minutes=15) == [(at(8), at(9, 45)), (at(11, 15), at(18))]`
- **Vị trí.** [tests/test_free_slots_accuracy.py:71](../../../tests/test_free_slots_accuracy.py#L71)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_09_overlapping_events_merge"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_09_overlapping_events_merge -->
#### `TestKnownAnswers.test_09_overlapping_events_merge`

- **Mục đích.** (suy từ tên) Kiểm chứng: 09 overlapping events merge.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `run`, `ev`, `at`
- **Khẳng định (tự động dò, 1).** `run([ev(at(10), at(11, 30), i=1), ev(at(11), at(12), i=2)], *W) == [(at(8), at(10)), (at(12), at(18…`
- **Vị trí.** [tests/test_free_slots_accuracy.py:74](../../../tests/test_free_slots_accuracy.py#L74)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_10_touching_events_merge"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_10_touching_events_merge -->
#### `TestKnownAnswers.test_10_touching_events_merge`

- **Mục đích.** (suy từ tên) Kiểm chứng: 10 touching events merge.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `run`, `ev`, `at`
- **Khẳng định (tự động dò, 1).** `run([ev(at(10), at(11), i=1), ev(at(11), at(12), i=2)], *W) == [(at(8), at(10)), (at(12), at(18))]`
- **Vị trí.** [tests/test_free_slots_accuracy.py:77](../../../tests/test_free_slots_accuracy.py#L77)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_11_deadline_does_not_block"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_11_deadline_does_not_block -->
#### `TestKnownAnswers.test_11_deadline_does_not_block`

- **Mục đích.** (suy từ tên) Kiểm chứng: 11 deadline does not block.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `run`, `ev`, `at`
- **Khẳng định (tự động dò, 1).** `run([ev(at(12), at(12), EventKind.DEADLINE)], *W) == [(at(8), at(18))]`
- **Vị trí.** [tests/test_free_slots_accuracy.py:80](../../../tests/test_free_slots_accuracy.py#L80)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_12_every_timed_kind_blocks"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_12_every_timed_kind_blocks -->
#### `TestKnownAnswers.test_12_every_timed_kind_blocks`

- **Mục đích.** (suy từ tên) Kiểm chứng: 12 every timed kind blocks.
- **Input/Output (tự động dò).** Vào: `kind`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `run`, `ev`, `at`
- **Khẳng định (tự động dò, 1).** `run([ev(at(10), at(11), kind)], *W) == [(at(8), at(10)), (at(11), at(18))]`
- **Vị trí.** [tests/test_free_slots_accuracy.py:84](../../../tests/test_free_slots_accuracy.py#L84)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_13_gap_exactly_duration_is_kept"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_13_gap_exactly_duration_is_kept -->
#### `TestKnownAnswers.test_13_gap_exactly_duration_is_kept`

- **Mục đích.** (suy từ tên) Kiểm chứng: 13 gap exactly duration is kept.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `run`, `ev`, `at`
- **Khẳng định (tự động dò, 1).** `run([ev(at(8), at(9), i=1), ev(at(10), at(18), i=2)], *W, dur=60) == [(at(9), at(10))]`
- **Vị trí.** [tests/test_free_slots_accuracy.py:87](../../../tests/test_free_slots_accuracy.py#L87)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_14_gap_shorter_than_duration_is_dropped"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_14_gap_shorter_than_duration_is_dropped -->
#### `TestKnownAnswers.test_14_gap_shorter_than_duration_is_dropped`

- **Mục đích.** (suy từ tên) Kiểm chứng: 14 gap shorter than duration is dropped.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `run`, `ev`, `at`
- **Khẳng định (tự động dò, 1).** `run([ev(at(8), at(9), i=1), ev(at(9, 45), at(18), i=2)], *W, dur=60) == []`
- **Vị trí.** [tests/test_free_slots_accuracy.py:90](../../../tests/test_free_slots_accuracy.py#L90)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_15_sleep_blocks_early_morning"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_15_sleep_blocks_early_morning -->
#### `TestKnownAnswers.test_15_sleep_blocks_early_morning`

- **Mục đích.** (suy từ tên) Kiểm chứng: 15 sleep blocks early morning.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `run`, `at`, `dtime`
- **Khẳng định (tự động dò, 1).** `run([], at(5), at(12), sleep_start=dtime(23, 30), sleep_end=dtime(6, 30)) == [(at(6, 30), at(12))]`
- **Vị trí.** [tests/test_free_slots_accuracy.py:93](../../../tests/test_free_slots_accuracy.py#L93)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_16_sleep_across_midnight_window"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_16_sleep_across_midnight_window -->
#### `TestKnownAnswers.test_16_sleep_across_midnight_window`

- **Mục đích.** (suy từ tên) Kiểm chứng: 16 sleep across midnight window.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `run`, `at`, `dtime`
- **Khẳng định (tự động dò, 1).** `got == [(at(20), at(23, 30)), (at(6, 30, day=1), at(8, day=1))]`
- **Vị trí.** [tests/test_free_slots_accuracy.py:96](../../../tests/test_free_slots_accuracy.py#L96)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_17_equal_sleep_times_disable_blocking"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_17_equal_sleep_times_disable_blocking -->
#### `TestKnownAnswers.test_17_equal_sleep_times_disable_blocking`

- **Mục đích.** (suy từ tên) Kiểm chứng: 17 equal sleep times disable blocking.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `run`, `dtime`, `at`
- **Khẳng định (tự động dò, 1).** `run([], *W, sleep_start=dtime(6, 0), sleep_end=dtime(6, 0)) == [(at(8), at(18))]`
- **Vị trí.** [tests/test_free_slots_accuracy.py:100](../../../tests/test_free_slots_accuracy.py#L100)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_18_only_one_sleep_bound_means_no_sleep"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_18_only_one_sleep_bound_means_no_sleep -->
#### `TestKnownAnswers.test_18_only_one_sleep_bound_means_no_sleep`

- **Mục đích.** (suy từ tên) Kiểm chứng: 18 only one sleep bound means no sleep.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `run`, `dtime`, `at`
- **Khẳng định (tự động dò, 1).** `run([], *W, sleep_start=dtime(23, 0)) == [(at(8), at(18))]`
- **Vị trí.** [tests/test_free_slots_accuracy.py:103](../../../tests/test_free_slots_accuracy.py#L103)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_19_empty_or_inverted_window"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_19_empty_or_inverted_window -->
#### `TestKnownAnswers.test_19_empty_or_inverted_window`

- **Mục đích.** (suy từ tên) Kiểm chứng: 19 empty or inverted window.
- **Input/Output (tự động dò).** Vào: `ws`, `we`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `at`, `run`
- **Khẳng định (tự động dò, 1).** `run([], ws, we) == []`
- **Vị trí.** [tests/test_free_slots_accuracy.py:107](../../../tests/test_free_slots_accuracy.py#L107)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_20_non_positive_duration_raises"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_20_non_positive_duration_raises -->
#### `TestKnownAnswers.test_20_non_positive_duration_raises`

- **Mục đích.** (suy từ tên) Kiểm chứng: 20 non positive duration raises.
- **Input/Output (tự động dò).** Vào: `dur`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `raises`, `find_free_slots`
- **Vị trí.** [tests/test_free_slots_accuracy.py:111](../../../tests/test_free_slots_accuracy.py#L111)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_21_naive_datetime_raises"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_21_naive_datetime_raises -->
#### `TestKnownAnswers.test_21_naive_datetime_raises`

- **Mục đích.** (suy từ tên) Kiểm chứng: 21 naive datetime raises.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `raises`, `find_free_slots`, `datetime`, `at`
- **Vị trí.** [tests/test_free_slots_accuracy.py:115](../../../tests/test_free_slots_accuracy.py#L115)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_22_event_in_utc_window_in_vn"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_22_event_in_utc_window_in_vn -->
#### `TestKnownAnswers.test_22_event_in_utc_window_in_vn`

- **Mục đích.** (suy từ tên) Kiểm chứng: 22 event in utc window in vn.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ev`, `datetime`, `run`, `at`
- **Khẳng định (tự động dò, 1).** `run([utc_event], *W) == [(at(8), at(10)), (at(11), at(18))]`
- **Vị trí.** [tests/test_free_slots_accuracy.py:119](../../../tests/test_free_slots_accuracy.py#L119)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_23_event_overlapping_window_start"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_23_event_overlapping_window_start -->
#### `TestKnownAnswers.test_23_event_overlapping_window_start`

- **Mục đích.** (suy từ tên) Kiểm chứng: 23 event overlapping window start.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `run`, `ev`, `at`
- **Khẳng định (tự động dò, 1).** `run([ev(at(7), at(9))], *W) == [(at(9), at(18))]`
- **Vị trí.** [tests/test_free_slots_accuracy.py:123](../../../tests/test_free_slots_accuracy.py#L123)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_24_event_outside_window_ignored"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_24_event_outside_window_ignored -->
#### `TestKnownAnswers.test_24_event_outside_window_ignored`

- **Mục đích.** (suy từ tên) Kiểm chứng: 24 event outside window ignored.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `run`, `ev`, `at`
- **Khẳng định (tự động dò, 1).** `run([ev(at(19), at(20)), ev(at(5), at(6), i=2)], *W) == [(at(8), at(18))]`
- **Vị trí.** [tests/test_free_slots_accuracy.py:126](../../../tests/test_free_slots_accuracy.py#L126)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_25_window_start_off_grid"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_25_window_start_off_grid -->
#### `TestKnownAnswers.test_25_window_start_off_grid`

- **Mục đích.** (suy từ tên) Kiểm chứng: 25 window start off grid.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `run`, `at`
- **Khẳng định (tự động dò, 1).** `run([], at(8, 7), at(18)) == [(at(8, 15), at(18))]`
- **Vị trí.** [tests/test_free_slots_accuracy.py:129](../../../tests/test_free_slots_accuracy.py#L129)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_26_window_end_off_grid"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_26_window_end_off_grid -->
#### `TestKnownAnswers.test_26_window_end_off_grid`

- **Mục đích.** (suy từ tên) Kiểm chứng: 26 window end off grid.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `run`, `at`
- **Khẳng định (tự động dò, 1).** `run([], at(8), at(17, 55)) == [(at(8), at(17, 45))]`
- **Vị trí.** [tests/test_free_slots_accuracy.py:132](../../../tests/test_free_slots_accuracy.py#L132)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_27_step_30_minutes"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_27_step_30_minutes -->
#### `TestKnownAnswers.test_27_step_30_minutes`

- **Mục đích.** (suy từ tên) Kiểm chứng: 27 step 30 minutes.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `run`, `ev`, `at`
- **Khẳng định (tự động dò, 1).** `run([ev(at(10), at(10, 10))], *W, slot_step_minutes=30) == [(at(8), at(10)), (at(10, 30), at(18))]`
- **Vị trí.** [tests/test_free_slots_accuracy.py:135](../../../tests/test_free_slots_accuracy.py#L135)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_28_break_and_sleep_together"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_28_break_and_sleep_together -->
#### `TestKnownAnswers.test_28_break_and_sleep_together`

- **Mục đích.** (suy từ tên) Kiểm chứng: 28 break and sleep together.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `run`, `ev`, `at`, `dtime`
- **Khẳng định (tự động dò, 2).** `got == [(at(6, 30), at(9, 45)), (at(11, 15), at(12))]`; `run([ev(at(10), at(11))], at(5), at(12), dur=60, min_break_minutes=15, sleep_start=dtime(23, 30), s…`
- **Vị trí.** [tests/test_free_slots_accuracy.py:138](../../../tests/test_free_slots_accuracy.py#L138)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_29_duration_longer_than_window"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_29_duration_longer_than_window -->
#### `TestKnownAnswers.test_29_duration_longer_than_window`

- **Mục đích.** (suy từ tên) Kiểm chứng: 29 duration longer than window.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `run`
- **Khẳng định (tự động dò, 1).** `run([], *W, dur=11 * 60) == []`
- **Vị trí.** [tests/test_free_slots_accuracy.py:144](../../../tests/test_free_slots_accuracy.py#L144)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_30_input_order_does_not_matter"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_30_input_order_does_not_matter -->
#### `TestKnownAnswers.test_30_input_order_does_not_matter`

- **Mục đích.** (suy từ tên) Kiểm chứng: 30 input order does not matter.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ev`, `at`, `run`
- **Khẳng định (tự động dò, 1).** `run([c, a, b], *W) == run([a, b, c], *W)`
- **Vị trí.** [tests/test_free_slots_accuracy.py:147](../../../tests/test_free_slots_accuracy.py#L147)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_31_seconds_on_event_end_round_start_up"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_31_seconds_on_event_end_round_start_up -->
#### `TestKnownAnswers.test_31_seconds_on_event_end_round_start_up`

- **Mục đích.** (suy từ tên) Kiểm chứng: 31 seconds on event end round start up.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `run`, `ev`, `at`
- **Khẳng định (tự động dò, 1).** `run([ev(at(8), at(9, 0, 30))], *W) == [(at(9, 15), at(18))]`
- **Vị trí.** [tests/test_free_slots_accuracy.py:151](../../../tests/test_free_slots_accuracy.py#L151)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_32_zero_length_non_deadline_event_does_not_block"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_32_zero_length_non_deadline_event_does_not_block -->
#### `TestKnownAnswers.test_32_zero_length_non_deadline_event_does_not_block`

- **Mục đích.** (suy từ tên) Kiểm chứng: 32 zero length non deadline event does not block.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `run`, `ev`, `at`
- **Khẳng định (tự động dò, 1).** `run([ev(at(12), at(12), EventKind.EVENT)], *W) == [(at(8), at(18))]`
- **Vị trí.** [tests/test_free_slots_accuracy.py:154](../../../tests/test_free_slots_accuracy.py#L154)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_33_two_day_window_events_on_both_days"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_33_two_day_window_events_on_both_days -->
#### `TestKnownAnswers.test_33_two_day_window_events_on_both_days`

- **Mục đích.** (suy từ tên) Kiểm chứng: 33 two day window events on both days.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `run`, `ev`, `at`
- **Khẳng định (tự động dò, 1).** `got == [(at(8), at(9)), (at(10), at(9, day=1)), (at(10, day=1), at(12, day=1))]`
- **Vị trí.** [tests/test_free_slots_accuracy.py:157](../../../tests/test_free_slots_accuracy.py#L157)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_34_many_back_to_back_events_leave_no_gap"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_34_many_back_to_back_events_leave_no_gap -->
#### `TestKnownAnswers.test_34_many_back_to_back_events_leave_no_gap`

- **Mục đích.** (suy từ tên) Kiểm chứng: 34 many back to back events leave no gap.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ev`, `at`, `run`
- **Khẳng định (tự động dò, 1).** `run(events, *W) == []`
- **Vị trí.** [tests/test_free_slots_accuracy.py:161](../../../tests/test_free_slots_accuracy.py#L161)

<a id="tests-test_free_slots_accuracy-py-testknownanswers-test_35_big_break_swallows_small_gap"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestKnownAnswers.test_35_big_break_swallows_small_gap -->
#### `TestKnownAnswers.test_35_big_break_swallows_small_gap`

- **Mục đích.** (suy từ tên) Kiểm chứng: 35 big break swallows small gap.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ev`, `at`, `run`
- **Khẳng định (tự động dò, 1).** `run(events, *W, min_break_minutes=15, dur=15)[0] == (at(8), at(8, 45))`
- **Vị trí.** [tests/test_free_slots_accuracy.py:165](../../../tests/test_free_slots_accuracy.py#L165)

<a id="tests-test_free_slots_accuracy-py-_sleeping"></a>
<!-- def: tests/test_free_slots_accuracy.py::_sleeping -->
#### `_sleeping`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: sleeping.
- **Input/Output (tự động dò).** Vào: `minute_of_day` (`int`), `s` (`dtime`), `e` (`dtime`). Ra: `bool`.
- **Vị trí.** [tests/test_free_slots_accuracy.py:171](../../../tests/test_free_slots_accuracy.py#L171)

<a id="tests-test_free_slots_accuracy-py-oracle"></a>
<!-- def: tests/test_free_slots_accuracy.py::oracle -->
#### `oracle`

- **Mục đích.** (docstring) walk every grid cell [t, t+step) of the window; a cell is free if it overlaps no (break-extended) event and no sleep minute.
- **Input/Output (tự động dò).** Vào: `events`, `ws`, `we`, `dur`, `brk`, `sleep`, `step`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `timedelta`, `replace`, `any`, `_sleeping`, `astimezone`, `append`
- **Vị trí.** [tests/test_free_slots_accuracy.py:178](../../../tests/test_free_slots_accuracy.py#L178)

<a id="tests-test_free_slots_accuracy-py-random_case"></a>
<!-- def: tests/test_free_slots_accuracy.py::random_case -->
#### `random_case`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: random case.
- **Input/Output (tự động dò).** Vào: `rng` (`random.Random`). Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `at`, `timedelta`, `randint`, `choice`, `total_seconds`, `append`, `ev`, `random`, `dtime`
- **Vị trí.** [tests/test_free_slots_accuracy.py:205](../../../tests/test_free_slots_accuracy.py#L205)

<a id="tests-test_free_slots_accuracy-py-engine"></a>
<!-- def: tests/test_free_slots_accuracy.py::engine -->
#### `engine`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: engine.
- **Input/Output (tự động dò).** Vào: `c`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `update`, `run`
- **Vị trí.** [tests/test_free_slots_accuracy.py:223](../../../tests/test_free_slots_accuracy.py#L223)

<a id="tests-test_free_slots_accuracy-py-cases"></a>
<!-- def: tests/test_free_slots_accuracy.py::cases -->
#### `cases`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: cases.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `fixture`, `Random`, `random_case`
- **Vị trí.** [tests/test_free_slots_accuracy.py:231](../../../tests/test_free_slots_accuracy.py#L231)

<a id="tests-test_free_slots_accuracy-py-testagainstoracle"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestAgainstOracle -->
#### `TestAgainstOracle`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `TestAgainstOracle`.
- **Input/Output (tự động dò).** Method: `test_engine_equals_brute_force_oracle`, `test_all_slots_on_the_step_grid`, `test_all_slots_inside_window_and_long_enough`, `test_slots_sorted_and_disjoint`, `test_no_slot_overlaps_a_blocking_event`, `test_no_slot_overlaps_sleep_time`.
- **Vị trí.** [tests/test_free_slots_accuracy.py:237](../../../tests/test_free_slots_accuracy.py#L237)

<a id="tests-test_free_slots_accuracy-py-testagainstoracle-test_engine_equals_brute_force_oracle"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestAgainstOracle.test_engine_equals_brute_force_oracle -->
#### `TestAgainstOracle.test_engine_equals_brute_force_oracle`

- **Mục đích.** (suy từ tên) Kiểm chứng: engine equals brute force oracle.
- **Input/Output (tự động dò).** Vào: `cases`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `enumerate`, `oracle`, `engine`, `append`, `print`
- **Khẳng định (tự động dò, 1).** `not bad`
- **Vị trí.** [tests/test_free_slots_accuracy.py:238](../../../tests/test_free_slots_accuracy.py#L238)

<a id="tests-test_free_slots_accuracy-py-testagainstoracle-test_all_slots_on_the_step_grid"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestAgainstOracle.test_all_slots_on_the_step_grid -->
#### `TestAgainstOracle.test_all_slots_on_the_step_grid`

- **Mục đích.** (suy từ tên) Kiểm chứng: all slots on the step grid.
- **Input/Output (tự động dò).** Vào: `cases`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `engine`
- **Khẳng định (tự động dò, 2).** `a.second == 0 and b.second == 0`; `a.minute % c['step'] == 0 and b.minute % c['step'] == 0`
- **Vị trí.** [tests/test_free_slots_accuracy.py:248](../../../tests/test_free_slots_accuracy.py#L248)

<a id="tests-test_free_slots_accuracy-py-testagainstoracle-test_all_slots_inside_window_and_long_enough"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestAgainstOracle.test_all_slots_inside_window_and_long_enough -->
#### `TestAgainstOracle.test_all_slots_inside_window_and_long_enough`

- **Mục đích.** (suy từ tên) Kiểm chứng: all slots inside window and long enough.
- **Input/Output (tự động dò).** Vào: `cases`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `engine`, `timedelta`
- **Khẳng định (tự động dò, 2).** `c['ws'] <= a and b <= c['we']`; `b - a >= timedelta(minutes=c['dur'])`
- **Vị trí.** [tests/test_free_slots_accuracy.py:254](../../../tests/test_free_slots_accuracy.py#L254)

<a id="tests-test_free_slots_accuracy-py-testagainstoracle-test_slots_sorted_and_disjoint"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestAgainstOracle.test_slots_sorted_and_disjoint -->
#### `TestAgainstOracle.test_slots_sorted_and_disjoint`

- **Mục đích.** (suy từ tên) Kiểm chứng: slots sorted and disjoint.
- **Input/Output (tự động dò).** Vào: `cases`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `engine`, `zip`
- **Khẳng định (tự động dò, 1).** `b1 <= a2`
- **Vị trí.** [tests/test_free_slots_accuracy.py:260](../../../tests/test_free_slots_accuracy.py#L260)

<a id="tests-test_free_slots_accuracy-py-testagainstoracle-test_no_slot_overlaps_a_blocking_event"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestAgainstOracle.test_no_slot_overlaps_a_blocking_event -->
#### `TestAgainstOracle.test_no_slot_overlaps_a_blocking_event`

- **Mục đích.** (suy từ tên) Kiểm chứng: no slot overlaps a blocking event.
- **Input/Output (tự động dò).** Vào: `cases`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `timedelta`, `engine`
- **Khẳng định (tự động dò, 1).** `not (a < e.end_time + delta and e.start_time - delta < b)`
- **Vị trí.** [tests/test_free_slots_accuracy.py:266](../../../tests/test_free_slots_accuracy.py#L266)

<a id="tests-test_free_slots_accuracy-py-testagainstoracle-test_no_slot_overlaps_sleep_time"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestAgainstOracle.test_no_slot_overlaps_sleep_time -->
#### `TestAgainstOracle.test_no_slot_overlaps_sleep_time`

- **Mục đích.** (suy từ tên) Kiểm chứng: no slot overlaps sleep time.
- **Input/Output (tự động dò).** Vào: `cases`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `engine`, `astimezone`, `_sleeping`, `timedelta`
- **Khẳng định (tự động dò, 1).** `not _sleeping(local.hour * 60 + local.minute, *c['sleep'])`
- **Vị trí.** [tests/test_free_slots_accuracy.py:274](../../../tests/test_free_slots_accuracy.py#L274)

<a id="tests-test_free_slots_accuracy-py-testmetamorphic"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestMetamorphic -->
#### `TestMetamorphic`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `TestMetamorphic`.
- **Input/Output (tự động dò).** Method: `test_shuffling_events_changes_nothing`, `test_adding_a_deadline_changes_nothing`, `test_adding_an_event_never_adds_free_time`, `test_duplicate_events_are_idempotent`, `test_longer_required_duration_gives_subset`, `test_larger_break_never_adds_free_time`.
- **Vị trí.** [tests/test_free_slots_accuracy.py:287](../../../tests/test_free_slots_accuracy.py#L287)

<a id="tests-test_free_slots_accuracy-py-testmetamorphic-test_shuffling_events_changes_nothing"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestMetamorphic.test_shuffling_events_changes_nothing -->
#### `TestMetamorphic.test_shuffling_events_changes_nothing`

- **Mục đích.** (suy từ tên) Kiểm chứng: shuffling events changes nothing.
- **Input/Output (tự động dò).** Vào: `cases`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `Random`, `sample`, `engine`
- **Khẳng định (tự động dò, 1).** `engine(shuffled) == engine(c)`
- **Vị trí.** [tests/test_free_slots_accuracy.py:288](../../../tests/test_free_slots_accuracy.py#L288)

<a id="tests-test_free_slots_accuracy-py-testmetamorphic-test_adding_a_deadline_changes_nothing"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestMetamorphic.test_adding_a_deadline_changes_nothing -->
#### `TestMetamorphic.test_adding_a_deadline_changes_nothing`

- **Mục đích.** (suy từ tên) Kiểm chứng: adding a deadline changes nothing.
- **Input/Output (tự động dò).** Vào: `cases`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ev`, `engine`
- **Khẳng định (tự động dò, 1).** `engine(plus) == engine(c)`
- **Vị trí.** [tests/test_free_slots_accuracy.py:294](../../../tests/test_free_slots_accuracy.py#L294)

<a id="tests-test_free_slots_accuracy-py-testmetamorphic-test_adding_an_event_never_adds_free_time"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestMetamorphic.test_adding_an_event_never_adds_free_time -->
#### `TestMetamorphic.test_adding_an_event_never_adds_free_time`

- **Mục đích.** (suy từ tên) Kiểm chứng: adding an event never adds free time.
- **Input/Output (tự động dò).** Vào: `cases`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `Random`, `sum`, `total_seconds`, `timedelta`, `randint`, `ev`, `choice`, `total`, `engine`
- **Khẳng định (tự động dò, 1).** `total(engine(plus)) <= total(engine(c))`
- **Vị trí.** [tests/test_free_slots_accuracy.py:300](../../../tests/test_free_slots_accuracy.py#L300)

<a id="tests-test_free_slots_accuracy-py-testmetamorphic-test_duplicate_events_are_idempotent"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestMetamorphic.test_duplicate_events_are_idempotent -->
#### `TestMetamorphic.test_duplicate_events_are_idempotent`

- **Mục đích.** (suy từ tên) Kiểm chứng: duplicate events are idempotent.
- **Input/Output (tự động dò).** Vào: `cases`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `engine`
- **Khẳng định (tự động dò, 1).** `engine(dup) == engine(c)`
- **Vị trí.** [tests/test_free_slots_accuracy.py:308](../../../tests/test_free_slots_accuracy.py#L308)

<a id="tests-test_free_slots_accuracy-py-testmetamorphic-test_longer_required_duration_gives_subset"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestMetamorphic.test_longer_required_duration_gives_subset -->
#### `TestMetamorphic.test_longer_required_duration_gives_subset`

- **Mục đích.** (suy từ tên) Kiểm chứng: longer required duration gives subset.
- **Input/Output (tự động dò).** Vào: `cases`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `engine`
- **Khẳng định (tự động dò, 1).** `kept <= set(engine(c))`
- **Vị trí.** [tests/test_free_slots_accuracy.py:313](../../../tests/test_free_slots_accuracy.py#L313)

<a id="tests-test_free_slots_accuracy-py-testmetamorphic-test_larger_break_never_adds_free_time"></a>
<!-- def: tests/test_free_slots_accuracy.py::TestMetamorphic.test_larger_break_never_adds_free_time -->
#### `TestMetamorphic.test_larger_break_never_adds_free_time`

- **Mục đích.** (suy từ tên) Kiểm chứng: larger break never adds free time.
- **Input/Output (tự động dò).** Vào: `cases`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `sum`, `total_seconds`, `total`, `engine`
- **Khẳng định (tự động dò, 1).** `total(engine(bigger)) <= total(engine(c))`
- **Vị trí.** [tests/test_free_slots_accuracy.py:319](../../../tests/test_free_slots_accuracy.py#L319)

<a id="tests-test_free_slots_accuracy-py-test_p95_under_200ms_for_300_events"></a>
<!-- def: tests/test_free_slots_accuracy.py::test_p95_under_200ms_for_300_events -->
#### `test_p95_under_200ms_for_300_events`

- **Mục đích.** (suy từ tên) Kiểm chứng: p95 under 200ms for 300 events.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `Random`, `at`, `randint`, `choice`, `randrange`, `append`, `ev`, `timedelta`, `find_free_slots`, `dtime` …
- **Khẳng định (tự động dò, 1).** `p95 < 200`
- **Vị trí.** [tests/test_free_slots_accuracy.py:327](../../../tests/test_free_slots_accuracy.py#L327)

<a id="tests-test_frontend-py"></a>
<!-- file: tests/test_frontend.py -->
## `tests/test_frontend.py`

FE-01..12: sản phẩm FE (nút, picker, hợp đồng JSON) và trang trạng thái. Một số ca cần Kivy; nên chạy trong tiến trình riêng.

- **File:** [tests/test_frontend.py](../../../tests/test_frontend.py)

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_frontend-py-_label"></a>
<!-- def: tests/test_frontend.py::_Label -->
#### `_Label`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `_Label`.
- **Input/Output (tự động dò).** Method: `__init__`.
- **Vị trí.** [tests/test_frontend.py:17](../../../tests/test_frontend.py#L17)

<a id="tests-test_frontend-py-_label-__init__"></a>
<!-- def: tests/test_frontend.py::_Label.__init__ -->
#### `_Label.__init__`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: init.
- **Input/Output (tự động dò).** Vào: `kw`. Ra: không trả giá trị (tác dụng phụ).
- **Vị trí.** [tests/test_frontend.py:18](../../../tests/test_frontend.py#L18)

<a id="tests-test_frontend-py-_screen"></a>
<!-- def: tests/test_frontend.py::_Screen -->
#### `_Screen`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `_Screen`.
- **Input/Output (tự động dò).** Method: `__init__`, `add_widget`.
- **Vị trí.** [tests/test_frontend.py:22](../../../tests/test_frontend.py#L22)

<a id="tests-test_frontend-py-_screen-__init__"></a>
<!-- def: tests/test_frontend.py::_Screen.__init__ -->
#### `_Screen.__init__`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: init.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Vị trí.** [tests/test_frontend.py:23](../../../tests/test_frontend.py#L23)

<a id="tests-test_frontend-py-_screen-add_widget"></a>
<!-- def: tests/test_frontend.py::_Screen.add_widget -->
#### `_Screen.add_widget`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: add widget.
- **Input/Output (tự động dò).** Vào: `w`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `append`
- **Vị trí.** [tests/test_frontend.py:26](../../../tests/test_frontend.py#L26)

<a id="tests-test_frontend-py-_app"></a>
<!-- def: tests/test_frontend.py::_App -->
#### `_App`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `_App`.
- **Input/Output (tự động dò).** Method: `__init__`.
- **Vị trí.** [tests/test_frontend.py:30](../../../tests/test_frontend.py#L30)

<a id="tests-test_frontend-py-_app-__init__"></a>
<!-- def: tests/test_frontend.py::_App.__init__ -->
#### `_App.__init__`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: init.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `SimpleNamespace`
- **Vị trí.** [tests/test_frontend.py:31](../../../tests/test_frontend.py#L31)

<a id="tests-test_frontend-py-_fake_requests"></a>
<!-- def: tests/test_frontend.py::_fake_requests -->
#### `_fake_requests`

- **Mục đích.** (docstring) minimal stand-in for `requests` (not installed in CI): .get plus the exception hierarchy main.py catches.
- **Input/Output (tự động dò).** Vào: `get`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `ModuleType`
- **Vị trí.** [tests/test_frontend.py:35](../../../tests/test_frontend.py#L35)

<a id="tests-test_frontend-py-_fake_requests-requestexception"></a>
<!-- def: tests/test_frontend.py::_fake_requests.RequestException -->
#### `_fake_requests.RequestException`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `RequestException`.
- **Input/Output (tự động dò).** Lớp không khai báo trường ở thân lớp.
- **Vị trí.** [tests/test_frontend.py:40](../../../tests/test_frontend.py#L40)

<a id="tests-test_frontend-py-_fake_requests-connectionerror"></a>
<!-- def: tests/test_frontend.py::_fake_requests.ConnectionError -->
#### `_fake_requests.ConnectionError`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `ConnectionError`.
- **Input/Output (tự động dò).** Lớp không khai báo trường ở thân lớp.
- **Vị trí.** [tests/test_frontend.py:43](../../../tests/test_frontend.py#L43)

<a id="tests-test_frontend-py-_fake_requests-timeout"></a>
<!-- def: tests/test_frontend.py::_fake_requests.Timeout -->
#### `_fake_requests.Timeout`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `Timeout`.
- **Input/Output (tự động dò).** Lớp không khai báo trường ở thân lớp.
- **Vị trí.** [tests/test_frontend.py:46](../../../tests/test_frontend.py#L46)

<a id="tests-test_frontend-py-load_fe"></a>
<!-- def: tests/test_frontend.py::load_fe -->
#### `load_fe`

- **Mục đích.** (docstring) import frontend/main.py with fake kivymd + a scripted requests.get; returns (module, built_screen).
- **Input/Output (tự động dò).** Vào: `monkeypatch`, `requests_get`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `ModuleType`, `items`, `setitem`, `_fake_requests`, `spec_from_file_location`, `module_from_spec`, `exec_module`, `UniversityAssistantApp`, `build`
- **Vị trí.** [tests/test_frontend.py:55](../../../tests/test_frontend.py#L55)

<a id="tests-test_frontend-py-_resp"></a>
<!-- def: tests/test_frontend.py::_Resp -->
#### `_Resp`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `_Resp`.
- **Input/Output (tự động dò).** Method: `json`.
- **Vị trí.** [tests/test_frontend.py:75](../../../tests/test_frontend.py#L75)

<a id="tests-test_frontend-py-_resp-json"></a>
<!-- def: tests/test_frontend.py::_Resp.json -->
#### `_Resp.json`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: json.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Vị trí.** [tests/test_frontend.py:76](../../../tests/test_frontend.py#L76)

<a id="tests-test_frontend-py-test_fe01_status_page_shows_backend_state_when_online"></a>
<!-- def: tests/test_frontend.py::test_FE01_status_page_shows_backend_state_when_online -->
#### `test_FE01_status_page_shows_backend_state_when_online`

- **Mục đích.** (suy từ tên) Kiểm chứng: FE01 status page shows backend state when online.
- **Input/Output (tự động dò).** Vào: `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `load_fe`, `_Resp`
- **Khẳng định (tự động dò, 1).** `'ok' in screen.children[0].kw['text']`
- **Vị trí.** [tests/test_frontend.py:81](../../../tests/test_frontend.py#L81)

<a id="tests-test_frontend-py-test_fe02_status_page_survives_backend_down"></a>
<!-- def: tests/test_frontend.py::test_FE02_status_page_survives_backend_down -->
#### `test_FE02_status_page_survives_backend_down`

- **Mục đích.** (suy từ tên) Kiểm chứng: FE02 status page survives backend down.
- **Input/Output (tự động dò).** Vào: `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ConnectionError`, `load_fe`
- **Khẳng định (tự động dò, 1).** `'Thất bại' in screen.children[0].kw['text']`
- **Vị trí.** [tests/test_frontend.py:86](../../../tests/test_frontend.py#L86)

<a id="tests-test_frontend-py-test_fe02_status_page_survives_backend_down-boom"></a>
<!-- def: tests/test_frontend.py::test_FE02_status_page_survives_backend_down.boom -->
#### `test_FE02_status_page_survives_backend_down.boom`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: boom.
- **Input/Output (tự động dò).** Vào: `url`, `timeout`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ConnectionError`
- **Vị trí.** [tests/test_frontend.py:87](../../../tests/test_frontend.py#L87)

<a id="tests-test_frontend-py-test_fe03_status_page_survives_timeout"></a>
<!-- def: tests/test_frontend.py::test_FE03_status_page_survives_timeout -->
#### `test_FE03_status_page_survives_timeout`

- **Mục đích.** (suy từ tên) Kiểm chứng: FE03 status page survives timeout.
- **Input/Output (tự động dò).** Vào: `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `Timeout`, `load_fe`
- **Khẳng định (tự động dò, 1).** `screen.children[0].kw['text']`
- **Vị trí.** [tests/test_frontend.py:94](../../../tests/test_frontend.py#L94)

<a id="tests-test_frontend-py-test_fe03_status_page_survives_timeout-slow"></a>
<!-- def: tests/test_frontend.py::test_FE03_status_page_survives_timeout.slow -->
#### `test_FE03_status_page_survives_timeout.slow`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: slow.
- **Input/Output (tự động dò).** Vào: `url`, `timeout`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `Timeout`
- **Vị trí.** [tests/test_frontend.py:95](../../../tests/test_frontend.py#L95)

<a id="tests-test_frontend-py-test_fe04_status_request_has_a_short_timeout"></a>
<!-- def: tests/test_frontend.py::test_FE04_status_request_has_a_short_timeout -->
#### `test_FE04_status_request_has_a_short_timeout`

- **Mục đích.** (suy từ tên) Kiểm chứng: FE04 status request has a short timeout.
- **Input/Output (tự động dò).** Vào: `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_Resp`, `load_fe`
- **Khẳng định (tự động dò, 1).** `seen['timeout'] is not None and seen['timeout'] <= 3`
- **Vị trí.** [tests/test_frontend.py:102](../../../tests/test_frontend.py#L102)

<a id="tests-test_frontend-py-test_fe04_status_request_has_a_short_timeout-spy"></a>
<!-- def: tests/test_frontend.py::test_FE04_status_request_has_a_short_timeout.spy -->
#### `test_FE04_status_request_has_a_short_timeout.spy`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: spy.
- **Input/Output (tự động dò).** Vào: `url`, `timeout`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `_Resp`
- **Vị trí.** [tests/test_frontend.py:105](../../../tests/test_frontend.py#L105)

<a id="tests-test_frontend-py-test_fe05_status_page_only_calls_the_unauthenticated_health_endpoint"></a>
<!-- def: tests/test_frontend.py::test_FE05_status_page_only_calls_the_unauthenticated_health_endpoint -->
#### `test_FE05_status_page_only_calls_the_unauthenticated_health_endpoint`

- **Mục đích.** (suy từ tên) Kiểm chứng: FE05 status page only calls the unauthenticated health endpoint.
- **Input/Output (tự động dò).** Vào: `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `load_fe`, `append`, `_Resp`, `endswith`
- **Khẳng định (tự động dò, 1).** `len(urls) == 1 and urls[0].endswith('/health')`
- **Vị trí.** [tests/test_frontend.py:113](../../../tests/test_frontend.py#L113)

<a id="tests-test_frontend-py-test_fe06_backend_address_is_not_hard_coded_in_source"></a>
<!-- def: tests/test_frontend.py::test_FE06_backend_address_is_not_hard_coded_in_source -->
#### `test_FE06_backend_address_is_not_hard_coded_in_source`

- **Mục đích.** (suy từ tên) Kiểm chứng: FE06 backend address is not hard coded in source.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `read_text`, `search`
- **Khẳng định (tự động dò, 1).** `not re.search('https?://\\d+\\.\\d+\\.\\d+\\.\\d+', src)`
- **Vị trí.** [tests/test_frontend.py:119](../../../tests/test_frontend.py#L119)

<a id="tests-test_frontend-py-_fe_sources"></a>
<!-- def: tests/test_frontend.py::_fe_sources -->
#### `_fe_sources`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: fe sources.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `str`.
- **Lời gọi theo thứ tự (tự động dò).** `read_text`, `rglob`, `is_file`, `append`, `join`, `lower`
- **Vị trí.** [tests/test_frontend.py:125](../../../tests/test_frontend.py#L125)

<a id="tests-test_frontend-py-test_fe07_android_calendar_project_exists"></a>
<!-- def: tests/test_frontend.py::test_FE07_android_calendar_project_exists -->
#### `test_FE07_android_calendar_project_exists`

- **Mục đích.** (suy từ tên) Kiểm chứng: FE07 android calendar project exists.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `is_file`, `any`, `rglob`
- **Khẳng định (tự động dò, 1).** `(FE_DIR / 'buildozer.spec').is_file() or any(FE_DIR.rglob('*.kt')) or any(FE_DIR.rglob('AndroidMani…`
- **Vị trí.** [tests/test_frontend.py:131](../../../tests/test_frontend.py#L131)

<a id="tests-test_frontend-py-test_fe08_calendar_renders_busy_and_free_slots"></a>
<!-- def: tests/test_frontend.py::test_FE08_calendar_renders_busy_and_free_slots -->
#### `test_FE08_calendar_renders_busy_and_free_slots`

- **Mục đích.** (suy từ tên) Kiểm chứng: FE08 calendar renders busy and free slots.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_fe_sources`
- **Khẳng định (tự động dò, 1).** `'free' in src and ('calendar' in src or 'timeblock' in src or 'time_block' in src)`
- **Vị trí.** [tests/test_frontend.py:136](../../../tests/test_frontend.py#L136)

<a id="tests-test_frontend-py-test_fe09_chat_has_accept_reject_reschedule_buttons"></a>
<!-- def: tests/test_frontend.py::test_FE09_chat_has_accept_reject_reschedule_buttons -->
#### `test_FE09_chat_has_accept_reject_reschedule_buttons`

- **Mục đích.** (suy từ tên) Kiểm chứng: FE09 chat has accept reject reschedule buttons.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_fe_sources`, `all`
- **Khẳng định (tự động dò, 1).** `all((word in src for word in ('accept', 'reject', 'reschedule')))`
- **Vị trí.** [tests/test_frontend.py:141](../../../tests/test_frontend.py#L141)

<a id="tests-test_frontend-py-test_fe10_manual_picker_opens_on_ai_failure"></a>
<!-- def: tests/test_frontend.py::test_FE10_manual_picker_opens_on_ai_failure -->
#### `test_FE10_manual_picker_opens_on_ai_failure`

- **Mục đích.** (suy từ tên) Kiểm chứng: FE10 manual picker opens on ai failure.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_fe_sources`
- **Khẳng định (tự động dò, 1).** `'fallback_mode' in src`
- **Vị trí.** [tests/test_frontend.py:146](../../../tests/test_frontend.py#L146)

<a id="tests-test_frontend-py-test_fe11_calendar_events_carry_everything_the_ui_needs"></a>
<!-- def: tests/test_frontend.py::test_FE11_calendar_events_carry_everything_the_ui_needs -->
#### `test_FE11_calendar_events_carry_everything_the_ui_needs`

- **Mục đích.** (suy từ tên) Kiểm chứng: FE11 calendar events carry everything the ui needs.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `post`, `class_row`, `json`, `endswith`
- **Khẳng định (tự động dò, 2).** `key in ev`; `ev['start_time'].endswith('+07:00') and ev['end_time'].endswith('+07:00')`
- **Vị trí.** [tests/test_frontend.py:152](../../../tests/test_frontend.py#L152)

<a id="tests-test_frontend-py-test_fe12_ai_fallback_payload_lets_the_app_open_the_manual_form"></a>
<!-- def: tests/test_frontend.py::test_FE12_ai_fallback_payload_lets_the_app_open_the_manual_form -->
#### `test_FE12_ai_fallback_payload_lets_the_app_open_the_manual_form`

- **Mục đích.** (docstring) P1-9: when the AI is down the response is HTTP 200 with fallback_mode + message, never a 5xx.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `post`, `json`
- **Khẳng định (tự động dò, 2).** `res.status_code == 200 and body['nlu']['fallback_mode'] is True and body['message']`; `body['nlu']['duration_minutes'] == 180`
- **Vị trí.** [tests/test_frontend.py:161](../../../tests/test_frontend.py#L161)

<a id="tests-test_frontend-py-test_fe13_android_build_spec_declares_network_and_reminder_permissions"></a>
<!-- def: tests/test_frontend.py::test_FE13_android_build_spec_declares_network_and_reminder_permissions -->
#### `test_FE13_android_build_spec_declares_network_and_reminder_permissions`

- **Mục đích.** (suy từ tên) Kiểm chứng: FE13 android build spec declares network and reminder permissions.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `read_text`, `next`, `splitlines`, `startswith`, `all`, `search`, `split`
- **Khẳng định (tự động dò, 3).** `all((p in perms for p in ('INTERNET', 'POST_NOTIFICATIONS', 'SCHEDULE_EXACT_ALARM')))`; `'kivymd' in spec and 'plyer' in spec`; `not re.search('https?://\\d+\\.\\d+\\.\\d+\\.\\d+', spec.split('# The backend')[0])`
- **Vị trí.** [tests/test_frontend.py:169](../../../tests/test_frontend.py#L169)

<a id="tests-test_frontend-py-test_fe14_backend_address_can_be_saved_on_the_device"></a>
<!-- def: tests/test_frontend.py::test_FE14_backend_address_can_be_saved_on_the_device -->
#### `test_FE14_backend_address_can_be_saved_on_the_device`

- **Mục đích.** (suy từ tên) Kiểm chứng: FE14 backend address can be saved on the device.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `read_text`
- **Khẳng định (tự động dò, 1).** `'def set_base_url' in src and 'os.getenv("ASSISTANT_API_URL") or saved' in src`
- **Vị trí.** [tests/test_frontend.py:177](../../../tests/test_frontend.py#L177)

<a id="tests-test_kb_crawler-py"></a>
<!-- file: tests/test_kb_crawler.py -->
## `tests/test_kb_crawler.py`

KB: crawler offline: trích text, quy tắc URL, robots, redaction, loader. Cần `beautifulsoup4`.

- **File:** [tests/test_kb_crawler.py](../../../tests/test_kb_crawler.py)
- **Import nội bộ (tự động dò):** `sourceCode/Database/knowledgebase/crawler/kb_crawler.py`, `sourceCode/Database/knowledgebase/crawler/load_into_backend_kb.py`, `sourceCode/BE/services/rag.py`, `sourceCode/BE/services/search_engine.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_kb_crawler-py-test_kb01_extract_keeps_content_and_drops_menus_scripts_and_footers"></a>
<!-- def: tests/test_kb_crawler.py::test_KB01_extract_keeps_content_and_drops_menus_scripts_and_footers -->
#### `test_KB01_extract_keeps_content_and_drops_menus_scripts_and_footers`

- **Mục đích.** (suy từ tên) Kiểm chứng: KB01 extract keeps content and drops menus scripts and footers.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `extract_page`, `startswith`
- **Khẳng định (tự động dò, 3).** `title.startswith('Đội ngũ giảng viên')`; `'# Đội ngũ giảng viên' in text and '- GS.TS. Lê Hoài Bắc' in text and ('Cấu trúc dữ liệu | 4' in te…`; `noise not in text`
- **Vị trí.** [tests/test_kb_crawler.py:27](../../../tests/test_kb_crawler.py#L27)

<a id="tests-test_kb_crawler-py-test_kb02_emails_and_phone_numbers_are_redacted"></a>
<!-- def: tests/test_kb_crawler.py::test_KB02_emails_and_phone_numbers_are_redacted -->
#### `test_KB02_emails_and_phone_numbers_are_redacted`

- **Mục đích.** (suy từ tên) Kiểm chứng: KB02 emails and phone numbers are redacted.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `extract_page`
- **Khẳng định (tự động dò, 1).** `'<email>' not in text and '0901 234 567' not in text and ('[email removed]' in text) and ('[…`
- **Vị trí.** [tests/test_kb_crawler.py:35](../../../tests/test_kb_crawler.py#L35)

<a id="tests-test_kb_crawler-py-test_kb03_fold_removes_vietnamese_accents"></a>
<!-- def: tests/test_kb_crawler.py::test_KB03_fold_removes_vietnamese_accents -->
#### `test_KB03_fold_removes_vietnamese_accents`

- **Mục đích.** (suy từ tên) Kiểm chứng: KB03 fold removes vietnamese accents.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `fold`
- **Khẳng định (tự động dò, 1).** `kb.fold('Giảng viên Đại học') == 'giang vien dai hoc'`
- **Vị trí.** [tests/test_kb_crawler.py:40](../../../tests/test_kb_crawler.py#L40)

<a id="tests-test_kb_crawler-py-test_kb04_staff_and_course_links_outrank_news_links"></a>
<!-- def: tests/test_kb_crawler.py::test_KB04_staff_and_course_links_outrank_news_links -->
#### `test_KB04_staff_and_course_links_outrank_news_links`

- **Mục đích.** (suy từ tên) Kiểm chứng: KB04 staff and course links outrank news links.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `link_score`
- **Khẳng định (tự động dò, 1).** `staff > news`
- **Vị trí.** [tests/test_kb_crawler.py:44](../../../tests/test_kb_crawler.py#L44)

<a id="tests-test_kb_crawler-py-test_kb05_which_urls_may_be_visited"></a>
<!-- def: tests/test_kb_crawler.py::test_KB05_which_urls_may_be_visited -->
#### `test_KB05_which_urls_may_be_visited`

- **Mục đích.** (suy từ tên) Kiểm chứng: KB05 which urls may be visited.
- **Input/Output (tự động dò).** Vào: `url`, `ok`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `is_candidate_url`
- **Khẳng định (tự động dò, 1).** `kb.is_candidate_url(url, 'www.fit.hcmus.edu.vn', CFG) is ok`
- **Vị trí.** [tests/test_kb_crawler.py:60](../../../tests/test_kb_crawler.py#L60)

<a id="tests-test_kb_crawler-py-test_kb06_links_are_resolved_and_fragments_and_mail_links_ignored"></a>
<!-- def: tests/test_kb_crawler.py::test_KB06_links_are_resolved_and_fragments_and_mail_links_ignored -->
#### `test_KB06_links_are_resolved_and_fragments_and_mail_links_ignored`

- **Mục đích.** (suy từ tên) Kiểm chứng: KB06 links are resolved and fragments and mail links ignored.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `extract_links`
- **Khẳng định (tự động dò, 1).** `kb.extract_links(html, 'https://s.edu.vn/dir/') == [('https://s.edu.vn/a', 'A'), ('https://s.edu.vn…`
- **Vị trí.** [tests/test_kb_crawler.py:64](../../../tests/test_kb_crawler.py#L64)

<a id="tests-test_kb_crawler-py-test_kb07_slug_is_filesystem_safe_unique_and_stable"></a>
<!-- def: tests/test_kb_crawler.py::test_KB07_slug_is_filesystem_safe_unique_and_stable -->
#### `test_KB07_slug_is_filesystem_safe_unique_and_stable`

- **Mục đích.** (suy từ tên) Kiểm chứng: KB07 slug is filesystem safe unique and stable.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `slugify`, `all`, `isalnum`
- **Khẳng định (tự động dò, 2).** `a == kb.slugify('https://s.edu.vn/Giới-thiệu/Đội ngũ') and a != kb.slugify('https://s.edu.vn/Giới-t…`; `all((c.isalnum() or c == '-' for c in a))`
- **Vị trí.** [tests/test_kb_crawler.py:69](../../../tests/test_kb_crawler.py#L69)

<a id="tests-test_kb_crawler-py-test_kb08_robots_disallow_and_crawl_delay_are_honoured"></a>
<!-- def: tests/test_kb_crawler.py::test_KB08_robots_disallow_and_crawl_delay_are_honoured -->
#### `test_KB08_robots_disallow_and_crawl_delay_are_honoured`

- **Mục đích.** (suy từ tên) Kiểm chứng: KB08 robots disallow and crawl delay are honoured.
- **Input/Output (tự động dò).** Vào: `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `load_robots`, `Stub`, `can_fetch`, `crawl_delay`
- **Khẳng định (tự động dò, 2).** `rp.can_fetch('ua', 'https://s.edu.vn/gioi-thieu') and (not rp.can_fetch('ua', 'https://s.edu.vn/adm…`; `rp.crawl_delay('ua') == 10`
- **Vị trí.** [tests/test_kb_crawler.py:75](../../../tests/test_kb_crawler.py#L75)

<a id="tests-test_kb_crawler-py-test_kb08_robots_disallow_and_crawl_delay_are_honoured-stub"></a>
<!-- def: tests/test_kb_crawler.py::test_KB08_robots_disallow_and_crawl_delay_are_honoured.Stub -->
#### `test_KB08_robots_disallow_and_crawl_delay_are_honoured.Stub`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `Stub`.
- **Input/Output (tự động dò).** Method: `get`.
- **Vị trí.** [tests/test_kb_crawler.py:76](../../../tests/test_kb_crawler.py#L76)

<a id="tests-test_kb_crawler-py-test_kb08_robots_disallow_and_crawl_delay_are_honoured-stub-get"></a>
<!-- def: tests/test_kb_crawler.py::test_KB08_robots_disallow_and_crawl_delay_are_honoured.Stub.get -->
#### `test_KB08_robots_disallow_and_crawl_delay_are_honoured.Stub.get`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: get.
- **Input/Output (tự động dò).** Vào: `url`, `attempts`. Ra: có trả giá trị (không khai báo kiểu).
- **Vị trí.** [tests/test_kb_crawler.py:77](../../../tests/test_kb_crawler.py#L77)

<a id="tests-test_kb_crawler-py-test_kb09_html_error_page_instead_of_robots_means_nothing_is_disallowed"></a>
<!-- def: tests/test_kb_crawler.py::test_KB09_html_error_page_instead_of_robots_means_nothing_is_disallowed -->
#### `test_KB09_html_error_page_instead_of_robots_means_nothing_is_disallowed`

- **Mục đích.** (suy từ tên) Kiểm chứng: KB09 html error page instead of robots means nothing is disallowed.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `can_fetch`, `load_robots`, `Stub`
- **Khẳng định (tự động dò, 1).** `kb.load_robots('https://s.edu.vn/', Stub('ua', 1000, 0)).can_fetch('ua', 'https://s.edu.vn/anything…`
- **Vị trí.** [tests/test_kb_crawler.py:85](../../../tests/test_kb_crawler.py#L85)

<a id="tests-test_kb_crawler-py-test_kb09_html_error_page_instead_of_robots_means_nothing_is_disallowed-stub"></a>
<!-- def: tests/test_kb_crawler.py::test_KB09_html_error_page_instead_of_robots_means_nothing_is_disallowed.Stub -->
#### `test_KB09_html_error_page_instead_of_robots_means_nothing_is_disallowed.Stub`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `Stub`.
- **Input/Output (tự động dò).** Method: `get`.
- **Vị trí.** [tests/test_kb_crawler.py:86](../../../tests/test_kb_crawler.py#L86)

<a id="tests-test_kb_crawler-py-test_kb09_html_error_page_instead_of_robots_means_nothing_is_disallowed-stub-get"></a>
<!-- def: tests/test_kb_crawler.py::test_KB09_html_error_page_instead_of_robots_means_nothing_is_disallowed.Stub.get -->
#### `test_KB09_html_error_page_instead_of_robots_means_nothing_is_disallowed.Stub.get`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: get.
- **Input/Output (tự động dò).** Vào: `url`, `attempts`. Ra: có trả giá trị (không khai báo kiểu).
- **Vị trí.** [tests/test_kb_crawler.py:87](../../../tests/test_kb_crawler.py#L87)

<a id="tests-test_kb_crawler-py-test_kb10_loader_indexes_pages_so_retrieval_finds_them"></a>
<!-- def: tests/test_kb_crawler.py::test_KB10_loader_indexes_pages_so_retrieval_finds_them -->
#### `test_KB10_loader_indexes_pages_so_retrieval_finds_them`

- **Mục đích.** (suy từ tên) Kiểm chứng: KB10 loader indexes pages so retrieval finds them.
- **Input/Output (tự động dò).** Vào: `tmp_path`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `mkdir`, `extract_page`, `write_text`, `load`, `retrieve`, `VectorIndex`
- **Khẳng định (tự động dò, 4).** `loader.load(tmp_path / 'data', dry_run=True) == {'pages': 1, 'chunks': 0, 'failed': []}`; `out['pages'] == 1 and out['chunks'] >= 1 and (out['failed'] == [])`; `hits and hits[0].source == 'https://x' and ('Lê Hoài Bắc' in hits[0].text)`
- **Vị trí.** [tests/test_kb_crawler.py:93](../../../tests/test_kb_crawler.py#L93)

<a id="tests-test_kb_crawler-py-test_kb11_non_ascii_links_are_percent_encoded_so_requests_cannot_crash"></a>
<!-- def: tests/test_kb_crawler.py::test_KB11_non_ascii_links_are_percent_encoded_so_requests_cannot_crash -->
#### `test_KB11_non_ascii_links_are_percent_encoded_so_requests_cannot_crash`

- **Mục đích.** (suy từ tên) Kiểm chứng: KB11 non ascii links are percent encoded so requests cannot crash.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `extract_links`, `all`, `ord`, `ascii_url`
- **Khẳng định (tự động dò, 2).** `links[0][0] == 'https://s.edu.vn/gioi-thieu/t%E1%BB%95-b%E1%BB%99-m%C3%B4n'`; `all((ord(c) < 128 for c in links[0][0])) and kb.ascii_url('https://s.edu.vn/a%20b') == 'https://s.e…`
- **Vị trí.** [tests/test_kb_crawler.py:111](../../../tests/test_kb_crawler.py#L111)

<a id="tests-test_kb_crawler-py-test_kb12_error_screens_served_with_http_200_are_not_kept"></a>
<!-- def: tests/test_kb_crawler.py::test_KB12_error_screens_served_with_http_200_are_not_kept -->
#### `test_KB12_error_screens_served_with_http_200_are_not_kept`

- **Mục đích.** (suy từ tên) Kiểm chứng: KB12 error screens served with http 200 are not kept.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `is_error_page`
- **Khẳng định (tự động dò, 3).** `kb.is_error_page('Khoa hóa học - HCMUS', '# An error has occurred :-(\n## Usual error causes ...')`; `kb.is_error_page('lỗi: 404 Không tìm thấy bài viết', 'Bài viết không tồn tại')`; `not kb.is_error_page('Giới thiệu', long_real + ' page not found')`
- **Vị trí.** [tests/test_kb_crawler.py:117](../../../tests/test_kb_crawler.py#L117)

<a id="tests-test_kb_crawler-py-_page"></a>
<!-- def: tests/test_kb_crawler.py::_page -->
#### `_page`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: page.
- **Input/Output (tự động dò).** Vào: `links` (`str`), `text` (`str`). Ra: `str`.
- **Vị trí.** [tests/test_kb_crawler.py:124](../../../tests/test_kb_crawler.py#L124)

<a id="tests-test_kb_crawler-py-_run_focus"></a>
<!-- def: tests/test_kb_crawler.py::_run_focus -->
#### `_run_focus`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: run focus.
- **Input/Output (tự động dò).** Vào: `monkeypatch`, `tmp_path`, `site_extra`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `_page`, `append`, `endswith`, `setattr`, `crawl_site`
- **Vị trí.** [tests/test_kb_crawler.py:128](../../../tests/test_kb_crawler.py#L128)

<a id="tests-test_kb_crawler-py-_run_focus-fakefetcher"></a>
<!-- def: tests/test_kb_crawler.py::_run_focus.FakeFetcher -->
#### `_run_focus.FakeFetcher`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `FakeFetcher`.
- **Input/Output (tự động dò).** Method: `get`, `wait`.
- **Vị trí.** [tests/test_kb_crawler.py:138](../../../tests/test_kb_crawler.py#L138)

<a id="tests-test_kb_crawler-py-_run_focus-fakefetcher-get"></a>
<!-- def: tests/test_kb_crawler.py::_run_focus.FakeFetcher.get -->
#### `_run_focus.FakeFetcher.get`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: get.
- **Input/Output (tự động dò).** Vào: `url`, `attempts`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `append`, `endswith`
- **Vị trí.** [tests/test_kb_crawler.py:139](../../../tests/test_kb_crawler.py#L139)

<a id="tests-test_kb_crawler-py-_run_focus-fakefetcher-wait"></a>
<!-- def: tests/test_kb_crawler.py::_run_focus.FakeFetcher.wait -->
#### `_run_focus.FakeFetcher.wait`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: wait.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Vị trí.** [tests/test_kb_crawler.py:145](../../../tests/test_kb_crawler.py#L145)

<a id="tests-test_kb_crawler-py-test_kb13_seed_urls_are_fetched_first_in_the_given_order_and_only_their_sections_are_followed"></a>
<!-- def: tests/test_kb_crawler.py::test_KB13_seed_urls_are_fetched_first_in_the_given_order_and_only_their_sections_are_followed -->
#### `test_KB13_seed_urls_are_fetched_first_in_the_given_order_and_only_their_sections_are_followed`

- **Mục đích.** (suy từ tên) Kiểm chứng: KB13 seed urls are fetched first in the given order and only their sections are followed.
- **Input/Output (tự động dò).** Vào: `monkeypatch`, `tmp_path`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_run_focus`
- **Khẳng định (tự động dò, 3).** `got[:2] == ['https://s.edu.vn/b', 'https://s.edu.vn/a']`; `'https://s.edu.vn/a/child' in got and 'https://s.edu.vn/b/other' in got`; `'https://s.edu.vn/news/x' not in got`
- **Vị trí.** [tests/test_kb_crawler.py:154](../../../tests/test_kb_crawler.py#L154)

<a id="tests-test_kb_crawler-py-test_kb14_follow_none_and_depth_limit_stop_the_crawl_at_the_seeds"></a>
<!-- def: tests/test_kb_crawler.py::test_KB14_follow_none_and_depth_limit_stop_the_crawl_at_the_seeds -->
#### `test_KB14_follow_none_and_depth_limit_stop_the_crawl_at_the_seeds`

- **Mục đích.** (suy từ tên) Kiểm chứng: KB14 follow none and depth limit stop the crawl at the seeds.
- **Input/Output (tự động dò).** Vào: `monkeypatch`, `tmp_path`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_run_focus`
- **Khẳng định (tự động dò, 2).** `_run_focus(monkeypatch, tmp_path, {'seed_urls': ['https://s.edu.vn/a'], 'follow': 'none'}) == ['htt…`; `got == ['https://s.edu.vn/a']`
- **Vị trí.** [tests/test_kb_crawler.py:161](../../../tests/test_kb_crawler.py#L161)

<a id="tests-test_kb_crawler-py-test_kb15_sources_json_focus_list_matches_the_requested_fit_and_hcmus_pages"></a>
<!-- def: tests/test_kb_crawler.py::test_KB15_sources_json_focus_list_matches_the_requested_fit_and_hcmus_pages -->
#### `test_KB15_sources_json_focus_list_matches_the_requested_fit_and_hcmus_pages`

- **Mục đích.** (suy từ tên) Kiểm chứng: KB15 sources json focus list matches the requested fit and hcmus pages.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `any`, `endswith`
- **Khẳng định (tự động dò, 3).** `any((u.endswith(must) for u in fit))`; `any(('chuong-trinh-dao-tao-dai-hoc' in u for u in hcmus)) and any(('thong-tin-danh-cho-sinh-vien' i…`; `not any(('itsm-fit' in s['base_url'] for s in CFG['sites']))`
- **Vị trí.** [tests/test_kb_crawler.py:167](../../../tests/test_kb_crawler.py#L167)

<a id="tests-test_kb_crawler-py-test_kb16_small_headings_and_template_wrappers_do_not_hide_content"></a>
<!-- def: tests/test_kb_crawler.py::test_KB16_small_headings_and_template_wrappers_do_not_hide_content -->
#### `test_KB16_small_headings_and_template_wrappers_do_not_hide_content`

- **Mục đích.** (suy từ tên) Kiểm chứng: KB16 small headings and template wrappers do not hide content.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `extract_page`
- **Khẳng định (tự động dò, 1).** `must in text`
- **Vị trí.** [tests/test_kb_crawler.py:176](../../../tests/test_kb_crawler.py#L176)

<a id="tests-test_kb_crawler-py-test_kb17_plain_text_fallback_rescues_a_page_whose_content_sits_in_skipped_elements"></a>
<!-- def: tests/test_kb_crawler.py::test_KB17_plain_text_fallback_rescues_a_page_whose_content_sits_in_skipped_elements -->
#### `test_KB17_plain_text_fallback_rescues_a_page_whose_content_sits_in_skipped_elements`

- **Mục đích.** (suy từ tên) Kiểm chứng: KB17 plain text fallback rescues a page whose content sits in skipped elements.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `join`, `extract_page`
- **Khẳng định (tự động dò, 1).** `'Dòng nội dung số 7' in text and len(text) > 1500`
- **Vị trí.** [tests/test_kb_crawler.py:186](../../../tests/test_kb_crawler.py#L186)

<a id="tests-test_kb_crawler-py-test_kb18_content_selector_reads_siblings_that_an_article_tag_alone_would_miss"></a>
<!-- def: tests/test_kb_crawler.py::test_KB18_content_selector_reads_siblings_that_an_article_tag_alone_would_miss -->
#### `test_KB18_content_selector_reads_siblings_that_an_article_tag_alone_would_miss`

- **Mục đích.** (suy từ tên) Kiểm chứng: KB18 content selector reads siblings that an article tag alone would miss.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `extract_page`
- **Khẳng định (tự động dò, 1).** `'Nguyễn Đình Thúc' not in without and 'Nguyễn Đình Thúc' in with_sel and ('Trang chủ' not in with_s…`
- **Vị trí.** [tests/test_kb_crawler.py:192](../../../tests/test_kb_crawler.py#L192)

<a id="tests-test_kb_crawler-py-test_kb19_request_budget_stops_a_crawl_even_when_most_pages_are_too_short"></a>
<!-- def: tests/test_kb_crawler.py::test_KB19_request_budget_stops_a_crawl_even_when_most_pages_are_too_short -->
#### `test_KB19_request_budget_stops_a_crawl_even_when_most_pages_are_too_short`

- **Mục đích.** (suy từ tên) Kiểm chứng: KB19 request budget stops a crawl even when most pages are too short.
- **Input/Output (tự động dò).** Vào: `monkeypatch`, `tmp_path`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `join`, `append`, `endswith`, `replace`, `setattr`, `crawl_site`
- **Khẳng định (tự động dò, 1).** `len([u for u in fetched if not u.endswith('/robots.txt')]) == 7`
- **Vị trí.** [tests/test_kb_crawler.py:201](../../../tests/test_kb_crawler.py#L201)

<a id="tests-test_kb_crawler-py-test_kb19_request_budget_stops_a_crawl_even_when_most_pages_are_too_short-fakefetcher"></a>
<!-- def: tests/test_kb_crawler.py::test_KB19_request_budget_stops_a_crawl_even_when_most_pages_are_too_short.FakeFetcher -->
#### `test_KB19_request_budget_stops_a_crawl_even_when_most_pages_are_too_short.FakeFetcher`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `FakeFetcher`.
- **Input/Output (tự động dò).** Method: `get`, `wait`.
- **Vị trí.** [tests/test_kb_crawler.py:206](../../../tests/test_kb_crawler.py#L206)

<a id="tests-test_kb_crawler-py-test_kb19_request_budget_stops_a_crawl_even_when_most_pages_are_too_short-fakefetcher-get"></a>
<!-- def: tests/test_kb_crawler.py::test_KB19_request_budget_stops_a_crawl_even_when_most_pages_are_too_short.FakeFetcher.get -->
#### `test_KB19_request_budget_stops_a_crawl_even_when_most_pages_are_too_short.FakeFetcher.get`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: get.
- **Input/Output (tự động dò).** Vào: `url`, `attempts`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `append`, `endswith`, `replace`
- **Vị trí.** [tests/test_kb_crawler.py:207](../../../tests/test_kb_crawler.py#L207)

<a id="tests-test_kb_crawler-py-test_kb19_request_budget_stops_a_crawl_even_when_most_pages_are_too_short-fakefetcher-wait"></a>
<!-- def: tests/test_kb_crawler.py::test_KB19_request_budget_stops_a_crawl_even_when_most_pages_are_too_short.FakeFetcher.wait -->
#### `test_KB19_request_budget_stops_a_crawl_even_when_most_pages_are_too_short.FakeFetcher.wait`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: wait.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Vị trí.** [tests/test_kb_crawler.py:213](../../../tests/test_kb_crawler.py#L213)

<a id="tests-test_kb_structured-py"></a>
<!-- file: tests/test_kb_structured.py -->
## `tests/test_kb_structured.py`

KS: trích xuất có cấu trúc và nạp `kb_*` (SQLite thay MySQL), idempotent, models khớp SQL.

- **File:** [tests/test_kb_structured.py](../../../tests/test_kb_structured.py)
- **Import nội bộ (tự động dò):** `sourceCode/Database/knowledgebase/crawler/kb_extract.py`, `sourceCode/Database/knowledgebase/crawler/kb_load.py`, `sourceCode/BE/services/kb_models.py`, `sourceCode/BE/models.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_kb_structured-py-test_ks01_titles_are_split_from_names"></a>
<!-- def: tests/test_kb_structured.py::test_KS01_titles_are_split_from_names -->
#### `test_KS01_titles_are_split_from_names`

- **Mục đích.** (suy từ tên) Kiểm chứng: KS01 titles are split from names.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `split_title`
- **Khẳng định (tự động dò, 4).** `ex.split_title('PGS. TS. Đinh Điền') == ('PGS.TS.', 'Đinh Điền')`; `ex.split_title('TS. Ngô Huy Biên') == ('TS.', 'Ngô Huy Biên')`; `ex.split_title('GS. Nguyễn Văn A') == ('GS.', 'Nguyễn Văn A')`
- **Vị trí.** [tests/test_kb_structured.py:75](../../../tests/test_kb_structured.py#L75)

<a id="tests-test_kb_structured-py-test_ks02_fit_staff_list_keeps_titled_people_only"></a>
<!-- def: tests/test_kb_structured.py::test_KS02_fit_staff_list_keeps_titled_people_only -->
#### `test_KS02_fit_staff_list_keeps_titled_people_only`

- **Mục đích.** (suy từ tên) Kiểm chứng: KS02 fit staff list keeps titled people only.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `extract_fit_staff_list`
- **Khẳng định (tự động dò, 2).** `[r['full_name'] for r in rows] == ['Lê Hoài Bắc', 'Đinh Điền', 'Ngô Huy Biên']`; `rows[0]['academic_title'] == 'GS.TS.'`
- **Vị trí.** [tests/test_kb_structured.py:82](../../../tests/test_kb_structured.py#L82)

<a id="tests-test_kb_structured-py-test_ks03_fit_bios_give_position_department_link_and_topics"></a>
<!-- def: tests/test_kb_structured.py::test_KS03_fit_bios_give_position_department_link_and_topics -->
#### `test_KS03_fit_bios_give_position_department_link_and_topics`

- **Mục đích.** (suy từ tên) Kiểm chứng: KS03 fit bios give position department link and topics.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `extract_fit_bios`, `endswith`
- **Khẳng định (tự động dò, 3).** `bacs['full_name'] == 'Lê Hoài Bắc' and bacs['position'] == 'Trưởng bộ môn Khoa học Máy tính' and (b…`; `bacs['profile_url'] == 'https://dblp.uni-trier.de/pers/hd/l/Le:Bac' and 'Môn học / lĩnh vực: Trí tu…`; `dien['position'] == 'Phó trưởng bộ môn Công nghệ Tri thức' and dien['profile_url'].endswith('~ddien…`
- **Vị trí.** [tests/test_kb_structured.py:88](../../../tests/test_kb_structured.py#L88)

<a id="tests-test_kb_structured-py-test_ks04_math_departments_members_ranks_and_heads"></a>
<!-- def: tests/test_kb_structured.py::test_KS04_math_departments_members_ranks_and_heads -->
#### `test_KS04_math_departments_members_ranks_and_heads`

- **Mục đích.** (suy từ tên) Kiểm chứng: KS04 math departments members ranks and heads.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `extract_math_departments`
- **Khẳng định (tự động dò, 4).** `[d['name'] for d in depts] == ['Đại số', 'Giải tích'] and 'Lý thuyết nhóm' in depts[0]['description…`; `by['Mai Hoàng Biên']['position'] == 'Trưởng bộ môn Đại số' and by['Lê Văn Luyện']['position'] == 'P…`; `by['Trịnh Thanh Đèo']['position'] is None and by['Nguyễn Văn A']['department'] == 'Giải tích'`
- **Vị trí.** [tests/test_kb_structured.py:95](../../../tests/test_kb_structured.py#L95)

<a id="tests-test_kb_structured-py-test_ks05_publications_are_parsed_with_year_authors_and_title"></a>
<!-- def: tests/test_kb_structured.py::test_KS05_publications_are_parsed_with_year_authors_and_title -->
#### `test_KS05_publications_are_parsed_with_year_authors_and_title`

- **Mục đích.** (suy từ tên) Kiểm chứng: KS05 publications are parsed with year authors and title.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `extract_publications`, `startswith`
- **Khẳng định (tự động dò, 3).** `[p['year'] for p in pubs] == [2025, 2023]`; `pubs[0]['authors'] == 'Bui, Hung; Le, Bac Hoai' and pubs[0]['title'].startswith('Fusing global atte…`; `'Elsevier' in pubs[0]['details'] and pubs[1]['authors'] == '' and ('Vehicle Tracking' in pubs[1]['t…`
- **Vị trí.** [tests/test_kb_structured.py:104](../../../tests/test_kb_structured.py#L104)

<a id="tests-test_kb_structured-py-test_ks06_lecturers_are_matched_to_publications_by_name_not_by_accident"></a>
<!-- def: tests/test_kb_structured.py::test_KS06_lecturers_are_matched_to_publications_by_name_not_by_accident -->
#### `test_KS06_lecturers_are_matched_to_publications_by_name_not_by_accident`

- **Mục đích.** (suy từ tên) Kiểm chứng: KS06 lecturers are matched to publications by name not by accident.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `extract_publications`, `match_lecturers`
- **Khẳng định (tự động dò, 2).** `[l['full_name'] for l in ex.match_lecturers(a, lecs)] == ['Lê Hoài Bắc']`; `[l['full_name'] for l in ex.match_lecturers(b, lecs)] == ['Đinh Điền']`
- **Vị trí.** [tests/test_kb_structured.py:111](../../../tests/test_kb_structured.py#L111)

<a id="tests-test_kb_structured-py-test_ks07_programme_gets_name_description_and_code"></a>
<!-- def: tests/test_kb_structured.py::test_KS07_programme_gets_name_description_and_code -->
#### `test_KS07_programme_gets_name_description_and_code`

- **Mục đích.** (suy từ tên) Kiểm chứng: KS07 programme gets name description and code.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `extract_program`
- **Khẳng định (tự động dò, 2).** `prog['name'] == 'Ngành Toán tin' and 'Mã ngành 7460117' in prog['description'] and (prog['level'] =…`; `ex.extract_program('math', 'u', 'Khoa Toán - Tin học - X', 'short') is None`
- **Vị trí.** [tests/test_kb_structured.py:118](../../../tests/test_kb_structured.py#L118)

<a id="tests-test_kb_structured-py-kb_db"></a>
<!-- def: tests/test_kb_structured.py::kb_db -->
#### `kb_db`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: kb db.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: generator.
- **Lời gọi theo thứ tự (tự động dò).** `fixture`, `create_engine`, `create_all`, `Session`
- **Vị trí.** [tests/test_kb_structured.py:127](../../../tests/test_kb_structured.py#L127)

<a id="tests-test_kb_structured-py-make_uniinfo"></a>
<!-- def: tests/test_kb_structured.py::make_uniinfo -->
#### `make_uniinfo`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: make uniinfo.
- **Input/Output (tự động dò).** Vào: `tmp_path`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `mkdir`, `write_text`, `dumps`, `items`
- **Vị trí.** [tests/test_kb_structured.py:134](../../../tests/test_kb_structured.py#L134)

<a id="tests-test_kb_structured-py-test_ks08_loader_fills_every_table_with_folded_names_and_sources"></a>
<!-- def: tests/test_kb_structured.py::test_KS08_loader_fills_every_table_with_folded_names_and_sources -->
#### `test_KS08_loader_fills_every_table_with_folded_names_and_sources`

- **Mục đích.** (suy từ tên) Kiểm chứng: KS08 loader fills every table with folded names and sources.
- **Input/Output (tự động dò).** Vào: `kb_db`, `tmp_path`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `load`, `make_uniinfo`, `commit`, `scalar`, `select`, `get`, `where`
- **Khẳng định (tự động dò, 4).** `counts == {'sources': 1, 'faculties': 4, 'departments': 1, 'lecturers': 1, 'programs': 1, 'achievem…`; `lec.name_folded == 'le hoai bac' and lec.academic_title == 'GS.TS.' and (lec.source_id is not None)`; `kb_db.get(KbDepartment, lec.department_id).name == 'Khoa học Máy tính'`
- **Vị trí.** [tests/test_kb_structured.py:153](../../../tests/test_kb_structured.py#L153)

<a id="tests-test_kb_structured-py-test_ks09_loading_twice_never_duplicates"></a>
<!-- def: tests/test_kb_structured.py::test_KS09_loading_twice_never_duplicates -->
#### `test_KS09_loading_twice_never_duplicates`

- **Mục đích.** (suy từ tên) Kiểm chứng: KS09 loading twice never duplicates.
- **Input/Output (tự động dò).** Vào: `kb_db`, `tmp_path`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `load`, `make_uniinfo`, `scalar`, `select`, `select_from`, `count`
- **Khẳng định (tự động dò, 2).** `again == {'sources': 0, 'faculties': 0, 'departments': 0, 'lecturers': 0, 'programs': 0, 'achieveme…`; `kb_db.scalar(select(func.count()).select_from(KbAchievement)) == 1`
- **Vị trí.** [tests/test_kb_structured.py:163](../../../tests/test_kb_structured.py#L163)

<a id="tests-test_kb_structured-py-test_ks10_new_rows_wait_for_review_and_approve_publishes_them"></a>
<!-- def: tests/test_kb_structured.py::test_KS10_new_rows_wait_for_review_and_approve_publishes_them -->
#### `test_KS10_new_rows_wait_for_review_and_approve_publishes_them`

- **Mục đích.** (suy từ tên) Kiểm chứng: KS10 new rows wait for review and approve publishes them.
- **Input/Output (tự động dò).** Vào: `kb_db`, `tmp_path`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `load`, `make_uniinfo`, `scalars`, `select`, `scalar`
- **Khẳng định (tự động dò, 3).** `{x.review_status for x in kb_db.scalars(select(KbLecturer))} == {'PENDING'}`; `kb_db.scalar(select(KbAchievement)).review_status == 'PENDING'`; `{x.review_status for x in kb_db.scalars(select(KbLecturer))} == {'APPROVED'}`
- **Vị trí.** [tests/test_kb_structured.py:170](../../../tests/test_kb_structured.py#L170)

<a id="tests-test_kb_structured-py-test_ks11_a_lecturer_unknown_to_the_faculty_list_does_not_get_achievements"></a>
<!-- def: tests/test_kb_structured.py::test_KS11_a_lecturer_unknown_to_the_faculty_list_does_not_get_achievements -->
#### `test_KS11_a_lecturer_unknown_to_the_faculty_list_does_not_get_achievements`

- **Mục đích.** (suy từ tên) Kiểm chứng: KS11 a lecturer unknown to the faculty list does not get achievements.
- **Input/Output (tự động dò).** Vào: `kb_db`, `tmp_path`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `make_uniinfo`, `write_text`, `dumps`, `load`
- **Khẳng định (tự động dò, 1).** `kb_load.load(kb_db, root)['achievements'] == 0`
- **Vị trí.** [tests/test_kb_structured.py:178](../../../tests/test_kb_structured.py#L178)

<a id="tests-test_kb_structured-py-test_ks12_orm_models_list_the_same_columns_as_the_sql_file"></a>
<!-- def: tests/test_kb_structured.py::test_KS12_orm_models_list_the_same_columns_as_the_sql_file -->
#### `test_KS12_orm_models_list_the_same_columns_as_the_sql_file`

- **Mục đích.** (suy từ tên) Kiểm chứng: KS12 orm models list the same columns as the sql file.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `read_text`, `group`, `search`, `finditer`
- **Khẳng định (tự động dò, 1).** `sql_cols == {c.name for c in table.columns}`
- **Vị trí.** [tests/test_kb_structured.py:186](../../../tests/test_kb_structured.py#L186)

<a id="tests-test_kb_structured-py-test_ks13_models_use_their_own_base_not_the_scheduling_one"></a>
<!-- def: tests/test_kb_structured.py::test_KS13_models_use_their_own_base_not_the_scheduling_one -->
#### `test_KS13_models_use_their_own_base_not_the_scheduling_one`

- **Mục đích.** (suy từ tên) Kiểm chứng: KS13 models use their own base not the scheduling one.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `all`, `startswith`
- **Khẳng định (tự động dò, 1).** `not set(KbBase.metadata.tables) & set(Base.metadata.tables) and all((t.startswith('kb_') for t in K…`
- **Vị trí.** [tests/test_kb_structured.py:194](../../../tests/test_kb_structured.py#L194)

<a id="tests-test_kb_structured-py-test_ks14_real_crawled_data_loads_and_answers_the_example_questions"></a>
<!-- def: tests/test_kb_structured.py::test_KS14_real_crawled_data_loads_and_answers_the_example_questions -->
#### `test_KS14_real_crawled_data_loads_and_answers_the_example_questions`

- **Mục đích.** (suy từ tên) Kiểm chứng: KS14 real crawled data loads and answers the example questions.
- **Input/Output (tự động dò).** Vào: `kb_db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `load`, `scalar`, `select`, `where`, `scalars`, `select_from`, `count`, `is_`
- **Khẳng định (tự động dò, 4).** `counts['lecturers'] >= 250 and counts['programs'] >= 5 and (counts['departments'] >= 10) and (count…`; `dien.academic_title == 'PGS.TS.' and 'Công nghệ Tri thức' in dien.position and dien.source_id`; `{'Đại số', 'Giải tích'} <= names`
- **Vị trí.** [tests/test_kb_structured.py:199](../../../tests/test_kb_structured.py#L199)

<a id="tests-test_kb_structured-py-test_ks15_fit_leadership_gives_dean_vice_dean_department_heads_and_research_areas"></a>
<!-- def: tests/test_kb_structured.py::test_KS15_fit_leadership_gives_dean_vice_dean_department_heads_and_research_areas -->
#### `test_KS15_fit_leadership_gives_dean_vice_dean_department_heads_and_research_areas`

- **Mục đích.** (suy từ tên) Kiểm chứng: KS15 fit leadership gives dean vice dean department heads and research areas.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `extract_fit_leadership`
- **Khẳng định (tự động dò, 4).** `by['Đinh Bá Tiến']['position'] == 'Trưởng khoa' and by['Nguyễn Văn Vũ']['position'] in {'Phó trưởng…`; `by['Phạm Nguyễn Cương']['position'] == 'Trưởng bộ môn Hệ thống thông tin' and by['Phạm Nguyễn Cương…`; `[d['name'] for d in depts] == ['Công nghệ phần mềm', 'Hệ thống thông tin']`
- **Vị trí.** [tests/test_kb_structured.py:237](../../../tests/test_kb_structured.py#L237)

<a id="tests-test_kb_structured-py-test_ks16_research_groups_are_listed_without_the_link_text"></a>
<!-- def: tests/test_kb_structured.py::test_KS16_research_groups_are_listed_without_the_link_text -->
#### `test_KS16_research_groups_are_listed_without_the_link_text`

- **Mục đích.** (suy từ tên) Kiểm chứng: KS16 research groups are listed without the link text.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `extract_research_groups`
- **Khẳng định (tự động dò, 1).** `ex.extract_research_groups(body) == ['Xử lý ngôn ngữ tự nhiên', 'Sinh trắc học']`
- **Vị trí.** [tests/test_kb_structured.py:246](../../../tests/test_kb_structured.py#L246)

<a id="tests-test_kb_structured-py-test_ks17_faculty_level_achievements_load_without_a_lecturer_and_do_not_duplicate"></a>
<!-- def: tests/test_kb_structured.py::test_KS17_faculty_level_achievements_load_without_a_lecturer_and_do_not_duplicate -->
#### `test_KS17_faculty_level_achievements_load_without_a_lecturer_and_do_not_duplicate`

- **Mục đích.** (suy từ tên) Kiểm chứng: KS17 faculty level achievements load without a lecturer and do not duplicate.
- **Input/Output (tự động dò).** Vào: `kb_db`, `tmp_path`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `make_uniinfo`, `write_text`, `dumps`, `load`, `scalar`, `select`
- **Khẳng định (tự động dò, 3).** `kb_load.load(kb_db, root)['achievements'] == 1`; `kb_load.load(kb_db, root)['achievements'] == 0`; `row.lecturer_id is None and row.faculty_id is not None and (row.kind == 'RESEARCH')`
- **Vị trí.** [tests/test_kb_structured.py:251](../../../tests/test_kb_structured.py#L251)

<a id="tests-test_kb_structured-py-test_ks18_real_data_has_the_fit_dean_department_heads_and_research_groups"></a>
<!-- def: tests/test_kb_structured.py::test_KS18_real_data_has_the_fit_dean_department_heads_and_research_groups -->
#### `test_KS18_real_data_has_the_fit_dean_department_heads_and_research_groups`

- **Mục đích.** (suy từ tên) Kiểm chứng: KS18 real data has the fit dean department heads and research groups.
- **Input/Output (tự động dò).** Vào: `kb_db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `load`, `scalar`, `select`, `where`, `all`, `scalars`, `any`, `like`
- **Khẳng định (tự động dò, 3).** `tien and 'Trưởng khoa' in tien.position and (tien.academic_title == 'TS.')`; `len(groups) >= 10 and any(('Xử lý ngôn ngữ tự nhiên' in g.title for g in groups))`; `len(heads) >= 5`
- **Vị trí.** [tests/test_kb_structured.py:261](../../../tests/test_kb_structured.py#L261)

<a id="tests-test_nlu_and_normalizer-py"></a>
<!-- file: tests/test_nlu_and_normalizer.py -->
## `tests/test_nlu_and_normalizer.py`

NLU-01..32: luật NLU, normalizer, temporal.

- **File:** [tests/test_nlu_and_normalizer.py](../../../tests/test_nlu_and_normalizer.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/services/normalizer.py`, `sourceCode/BE/services/temporal.py`, `sourceCode/BE/services/nlu.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_nlu_and_normalizer-py-test_nlu01_profanity_removed_from_text"></a>
<!-- def: tests/test_nlu_and_normalizer.py::test_NLU01_profanity_removed_from_text -->
#### `test_NLU01_profanity_removed_from_text`

- **Mục đích.** (docstring) Contract: normalize_text removes profanity words from output.
- **Input/Output (tự động dò).** Vào: `word`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `normalize_text`
- **Khẳng định (tự động dò, 2).** `word not in result.text`; `result.profanity_found is True`
- **Vị trí.** [tests/test_nlu_and_normalizer.py:26](../../../tests/test_nlu_and_normalizer.py#L26)

<a id="tests-test_nlu_and_normalizer-py-test_nlu02_no_profanity_flag_when_clean"></a>
<!-- def: tests/test_nlu_and_normalizer.py::test_NLU02_no_profanity_flag_when_clean -->
#### `test_NLU02_no_profanity_flag_when_clean`

- **Mục đích.** (docstring) Contract: profanity_found is False when input has no profanity.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `normalize_text`
- **Khẳng định (tự động dò, 1).** `result.profanity_found is False`
- **Vị trí.** [tests/test_nlu_and_normalizer.py:34](../../../tests/test_nlu_and_normalizer.py#L34)

<a id="tests-test_nlu_and_normalizer-py-test_nlu03_teencode_expansion"></a>
<!-- def: tests/test_nlu_and_normalizer.py::test_NLU03_teencode_expansion -->
#### `test_NLU03_teencode_expansion`

- **Mục đích.** (docstring) Contract: TEENCODE words are expanded to canonical Vietnamese.
- **Input/Output (tự động dò).** Vào: `teencode`, `canonical`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `normalize_text`
- **Khẳng định (tự động dò, 1).** `canonical in result.text`
- **Vị trí.** [tests/test_nlu_and_normalizer.py:46](../../../tests/test_nlu_and_normalizer.py#L46)

<a id="tests-test_nlu_and_normalizer-py-test_nlu04_restore_phrases_add_diacritics"></a>
<!-- def: tests/test_nlu_and_normalizer.py::test_NLU04_restore_phrases_add_diacritics -->
#### `test_NLU04_restore_phrases_add_diacritics`

- **Mục đích.** (docstring) Contract: RESTORE_PHRASES correctly restores diacritics.
- **Input/Output (tự động dò).** Vào: `raw`, `canonical`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `normalize_text`
- **Khẳng định (tự động dò, 1).** `canonical in result.text`
- **Vị trí.** [tests/test_nlu_and_normalizer.py:60](../../../tests/test_nlu_and_normalizer.py#L60)

<a id="tests-test_nlu_and_normalizer-py-test_nlu05_emoji_stripped_from_text"></a>
<!-- def: tests/test_nlu_and_normalizer.py::test_NLU05_emoji_stripped_from_text -->
#### `test_NLU05_emoji_stripped_from_text`

- **Mục đích.** (docstring) Contract: emoji characters are removed from normalized text.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `normalize_text`
- **Khẳng định (tự động dò, 1).** `'😀' not in result.text`
- **Vị trí.** [tests/test_nlu_and_normalizer.py:67](../../../tests/test_nlu_and_normalizer.py#L67)

<a id="tests-test_nlu_and_normalizer-py-test_nlu06_control_chars_stripped"></a>
<!-- def: tests/test_nlu_and_normalizer.py::test_NLU06_control_chars_stripped -->
#### `test_NLU06_control_chars_stripped`

- **Mục đích.** (docstring) Contract: null bytes and control chars are removed.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `normalize_text`
- **Khẳng định (tự động dò, 2).** `'\x00' not in result.text`; `'\x1b' not in result.text`
- **Vị trí.** [tests/test_nlu_and_normalizer.py:74](../../../tests/test_nlu_and_normalizer.py#L74)

<a id="tests-test_nlu_and_normalizer-py-test_nlu07_html_tags_stripped"></a>
<!-- def: tests/test_nlu_and_normalizer.py::test_NLU07_html_tags_stripped -->
#### `test_NLU07_html_tags_stripped`

- **Mục đích.** (docstring) Contract: HTML markup is stripped from normalized text.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `normalize_text`
- **Khẳng định (tự động dò, 1).** `'<script>' not in result.text`
- **Vị trí.** [tests/test_nlu_and_normalizer.py:82](../../../tests/test_nlu_and_normalizer.py#L82)

<a id="tests-test_nlu_and_normalizer-py-test_nlu08_multiple_spaces_collapsed"></a>
<!-- def: tests/test_nlu_and_normalizer.py::test_NLU08_multiple_spaces_collapsed -->
#### `test_NLU08_multiple_spaces_collapsed`

- **Mục đích.** (docstring) Contract: consecutive whitespace is collapsed to a single space.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `normalize_text`
- **Khẳng định (tự động dò, 1).** `' ' not in result.text`
- **Vị trí.** [tests/test_nlu_and_normalizer.py:89](../../../tests/test_nlu_and_normalizer.py#L89)

<a id="tests-test_nlu_and_normalizer-py-test_nlu09_nfc_normalization"></a>
<!-- def: tests/test_nlu_and_normalizer.py::test_NLU09_nfc_normalization -->
#### `test_NLU09_nfc_normalization`

- **Mục đích.** (docstring) Contract: output is in NFC Unicode normalization form.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `normalize`, `normalize_text`, `is_normalized`
- **Khẳng định (tự động dò, 1).** `unicodedata.is_normalized('NFC', result.text)`
- **Vị trí.** [tests/test_nlu_and_normalizer.py:96](../../../tests/test_nlu_and_normalizer.py#L96)

<a id="tests-test_nlu_and_normalizer-py-test_nlu10_repeated_chars_compressed"></a>
<!-- def: tests/test_nlu_and_normalizer.py::test_NLU10_repeated_chars_compressed -->
#### `test_NLU10_repeated_chars_compressed`

- **Mục đích.** (docstring) Contract: 3+ consecutive identical chars are compressed to 2.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `normalize_text`
- **Khẳng định (tự động dò, 1).** `'ppp' not in result.text`
- **Vị trí.** [tests/test_nlu_and_normalizer.py:105](../../../tests/test_nlu_and_normalizer.py#L105)

<a id="tests-test_nlu_and_normalizer-py-test_nlu11_original_preserved"></a>
<!-- def: tests/test_nlu_and_normalizer.py::test_NLU11_original_preserved -->
#### `test_NLU11_original_preserved`

- **Mục đích.** (docstring) Contract: NormalizedText.original holds the unmodified input.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `normalize_text`
- **Khẳng định (tự động dò, 1).** `result.original == raw`
- **Vị trí.** [tests/test_nlu_and_normalizer.py:112](../../../tests/test_nlu_and_normalizer.py#L112)

<a id="tests-test_nlu_and_normalizer-py-test_nlu12_normalize_text_never_raises"></a>
<!-- def: tests/test_nlu_and_normalizer.py::test_NLU12_normalize_text_never_raises -->
#### `test_NLU12_normalize_text_never_raises`

- **Mục đích.** (docstring) Contract: normalize_text(raw) must not raise for any string input.
- **Input/Output (tự động dò).** Vào: `raw`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `normalize_text`, `fail`, `type`
- **Vị trí.** [tests/test_nlu_and_normalizer.py:123](../../../tests/test_nlu_and_normalizer.py#L123)

<a id="tests-test_nlu_and_normalizer-py-test_nlu13_nlu_result_duration_validator"></a>
<!-- def: tests/test_nlu_and_normalizer.py::test_NLU13_nlu_result_duration_validator -->
#### `test_NLU13_nlu_result_duration_validator`

- **Mục đích.** (docstring) Contract: NluResult._validate_duration returns None outside [15, 720].
- **Input/Output (tự động dò).** Vào: `raw`, `expected`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `NluResult`
- **Khẳng định (tự động dò, 1).** `result.duration_minutes == expected`
- **Vị trí.** [tests/test_nlu_and_normalizer.py:140](../../../tests/test_nlu_and_normalizer.py#L140)

<a id="tests-test_nlu_and_normalizer-py-test_nlu14_nlu_result_priority_validator"></a>
<!-- def: tests/test_nlu_and_normalizer.py::test_NLU14_nlu_result_priority_validator -->
#### `test_NLU14_nlu_result_priority_validator`

- **Mục đích.** (docstring) Contract: NluResult._validate_priority returns None outside [1, 3].
- **Input/Output (tự động dò).** Vào: `raw`, `expected`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `NluResult`
- **Khẳng định (tự động dò, 1).** `result.priority == expected`
- **Vị trí.** [tests/test_nlu_and_normalizer.py:151](../../../tests/test_nlu_and_normalizer.py#L151)

<a id="tests-test_nlu_and_normalizer-py-test_nlu15_unknown_intent_default"></a>
<!-- def: tests/test_nlu_and_normalizer.py::test_NLU15_unknown_intent_default -->
#### `test_NLU15_unknown_intent_default`

- **Mục đích.** (docstring) Contract: NluResult defaults intent to 'unknown' when not specified.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `NluResult`
- **Khẳng định (tự động dò, 1).** `result.intent == 'unknown'`
- **Vị trí.** [tests/test_nlu_and_normalizer.py:158](../../../tests/test_nlu_and_normalizer.py#L158)

<a id="tests-test_nlu_and_normalizer-py-test_nlu16_fallback_mode_default_false"></a>
<!-- def: tests/test_nlu_and_normalizer.py::test_NLU16_fallback_mode_default_false -->
#### `test_NLU16_fallback_mode_default_false`

- **Mục đích.** (docstring) Contract: NluResult.fallback_mode defaults to False.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `NluResult`
- **Khẳng định (tự động dò, 1).** `result.fallback_mode is False`
- **Vị trí.** [tests/test_nlu_and_normalizer.py:165](../../../tests/test_nlu_and_normalizer.py#L165)

<a id="tests-test_nlu_and_normalizer-py-test_nlu17_vague_date_needs_clarification_via_api"></a>
<!-- def: tests/test_nlu_and_normalizer.py::test_NLU17_vague_date_needs_clarification_via_api -->
#### `test_NLU17_vague_date_needs_clarification_via_api`

- **Mục đích.** (docstring) Contract: vague date in prompt triggers needs_clarification=True in NLU response.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `understand`, `json`
- **Khẳng định (tự động dò, 2).** `res.status_code == 200`; `n['needs_clarification'] is True`
- **Vị trí.** [tests/test_nlu_and_normalizer.py:172](../../../tests/test_nlu_and_normalizer.py#L172)

<a id="tests-test_nlu_and_normalizer-py-test_nlu18_missing_duration_needs_clarification"></a>
<!-- def: tests/test_nlu_and_normalizer.py::test_NLU18_missing_duration_needs_clarification -->
#### `test_NLU18_missing_duration_needs_clarification`

- **Mục đích.** (docstring) Contract: prompt without duration triggers needs_clarification=True.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `json`, `understand`
- **Khẳng định (tự động dò, 1).** `n['needs_clarification'] is True`
- **Vị trí.** [tests/test_nlu_and_normalizer.py:181](../../../tests/test_nlu_and_normalizer.py#L181)

<a id="tests-test_nlu_and_normalizer-py-test_nlu19_fallback_extracts_duration_from_text"></a>
<!-- def: tests/test_nlu_and_normalizer.py::test_NLU19_fallback_extracts_duration_from_text -->
#### `test_NLU19_fallback_extracts_duration_from_text`

- **Mục đích.** (docstring) Contract: when AI is down, fallback rule extracts duration from '3 tiếng'.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `understand`, `json`
- **Khẳng định (tự động dò, 3).** `res.status_code == 200`; `n['fallback_mode'] is True`; `n['duration_minutes'] == 180`
- **Vị trí.** [tests/test_nlu_and_normalizer.py:188](../../../tests/test_nlu_and_normalizer.py#L188)

<a id="tests-test_nlu_and_normalizer-py-test_nlu20_fallback_source_is_rules"></a>
<!-- def: tests/test_nlu_and_normalizer.py::test_NLU20_fallback_source_is_rules -->
#### `test_NLU20_fallback_source_is_rules`

- **Mục đích.** (docstring) Contract: when AI is down, NLU source is 'rules' not 'llm'.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `json`, `understand`
- **Khẳng định (tự động dò, 1).** `n['source'] == 'rules'`
- **Vị trí.** [tests/test_nlu_and_normalizer.py:198](../../../tests/test_nlu_and_normalizer.py#L198)

<a id="tests-test_nlu_and_normalizer-py-test_nlu21_bad_ai_json_falls_back"></a>
<!-- def: tests/test_nlu_and_normalizer.py::test_NLU21_bad_ai_json_falls_back -->
#### `test_NLU21_bad_ai_json_falls_back`

- **Mục đích.** (docstring) Contract: when AI returns invalid JSON, NLU falls back gracefully.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `llm`, `reply`, `json`, `understand`
- **Khẳng định (tự động dò, 2).** `n['fallback_mode'] is True`; `len(seen) == 2`
- **Vị trí.** [tests/test_nlu_and_normalizer.py:205](../../../tests/test_nlu_and_normalizer.py#L205)

<a id="tests-test_nlu_and_normalizer-py-test_nlu22_llm_source_on_success"></a>
<!-- def: tests/test_nlu_and_normalizer.py::test_NLU22_llm_source_on_success -->
#### `test_NLU22_llm_source_on_success`

- **Mục đích.** (docstring) Contract: when AI succeeds, NLU source is 'llm'.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `llm`, `reply`, `json`, `understand`
- **Khẳng định (tự động dò, 2).** `n['source'] == 'llm'`; `n['fallback_mode'] is False`
- **Vị trí.** [tests/test_nlu_and_normalizer.py:214](../../../tests/test_nlu_and_normalizer.py#L214)

<a id="tests-test_nlu_and_normalizer-py-test_nlu23_llm_date_not_in_prompt_is_discarded"></a>
<!-- def: tests/test_nlu_and_normalizer.py::test_NLU23_llm_date_not_in_prompt_is_discarded -->
#### `test_NLU23_llm_date_not_in_prompt_is_discarded`

- **Mục đích.** (docstring) Contract: LLM-invented date_hint not in prompt text is set to None.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `llm`, `reply`, `json`, `understand`
- **Khẳng định (tự động dò, 2).** `n['date_hint'] is None`; `n['date_assumed'] is True`
- **Vị trí.** [tests/test_nlu_and_normalizer.py:227](../../../tests/test_nlu_and_normalizer.py#L227)

<a id="tests-test_nlu_and_normalizer-py-test_nlu24_text_duration_overrides_llm_hallucination"></a>
<!-- def: tests/test_nlu_and_normalizer.py::test_NLU24_text_duration_overrides_llm_hallucination -->
#### `test_NLU24_text_duration_overrides_llm_hallucination`

- **Mục đích.** (docstring) Contract: when LLM hallucinated lower duration, text-extracted value is used.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `llm`, `reply`, `json`, `understand`
- **Khẳng định (tự động dò, 1).** `n['duration_minutes'] == 120`
- **Vị trí.** [tests/test_nlu_and_normalizer.py:241](../../../tests/test_nlu_and_normalizer.py#L241)

<a id="tests-test_nlu_and_normalizer-py-test_nlu25_profanity_flagged_in_api_response"></a>
<!-- def: tests/test_nlu_and_normalizer.py::test_NLU25_profanity_flagged_in_api_response -->
#### `test_NLU25_profanity_flagged_in_api_response`

- **Mục đích.** (docstring) Contract: prompt with vcl/vl sets profanity_found=True in API NLU response.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `json`, `understand`
- **Khẳng định (tự động dò, 1).** `n['profanity_found'] is True`
- **Vị trí.** [tests/test_nlu_and_normalizer.py:253](../../../tests/test_nlu_and_normalizer.py#L253)

<a id="tests-test_nlu_and_normalizer-py-test_nlu26_changes_list_records_modifications"></a>
<!-- def: tests/test_nlu_and_normalizer.py::test_NLU26_changes_list_records_modifications -->
#### `test_NLU26_changes_list_records_modifications`

- **Mục đích.** (docstring) Contract: NormalizedText.changes lists what was modified.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `normalize_text`
- **Khẳng định (tự động dò, 1).** `len(result.changes) > 0`
- **Vị trí.** [tests/test_nlu_and_normalizer.py:260](../../../tests/test_nlu_and_normalizer.py#L260)

<a id="tests-test_nlu_and_normalizer-py-test_nlu27_teencode_dict_all_lowercase"></a>
<!-- def: tests/test_nlu_and_normalizer.py::test_NLU27_teencode_dict_all_lowercase -->
#### `test_NLU27_teencode_dict_all_lowercase`

- **Mục đích.** (docstring) Contract: all TEENCODE keys are lowercase strings.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `lower`
- **Khẳng định (tự động dò, 1).** `k == k.lower()`
- **Vị trí.** [tests/test_nlu_and_normalizer.py:267](../../../tests/test_nlu_and_normalizer.py#L267)

<a id="tests-test_nlu_and_normalizer-py-test_nlu28_restore_phrases_values_have_diacritics"></a>
<!-- def: tests/test_nlu_and_normalizer.py::test_NLU28_restore_phrases_values_have_diacritics -->
#### `test_NLU28_restore_phrases_values_have_diacritics`

- **Mục đích.** (docstring) Contract: RESTORE_PHRASES values are non-trivially Vietnamese with diacritics.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `any`, `isascii`, `values`
- **Khẳng định (tự động dò, 1).** `any_diacritics`
- **Vị trí.** [tests/test_nlu_and_normalizer.py:274](../../../tests/test_nlu_and_normalizer.py#L274)

<a id="tests-test_nlu_and_normalizer-py-test_nlu29_resolve_weekday_thu_hai"></a>
<!-- def: tests/test_nlu_and_normalizer.py::test_NLU29_resolve_weekday_thu_hai -->
#### `test_NLU29_resolve_weekday_thu_hai`

- **Mục đích.** (docstring) Contract: 'thứ hai' resolves to a Monday.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `resolve_date_hint`, `weekday`
- **Khẳng định (tự động dò, 1).** `result.start.weekday() == 0`
- **Vị trí.** [tests/test_nlu_and_normalizer.py:282](../../../tests/test_nlu_and_normalizer.py#L282)

<a id="tests-test_nlu_and_normalizer-py-test_nlu30_resolve_weekday_thu_bay"></a>
<!-- def: tests/test_nlu_and_normalizer.py::test_NLU30_resolve_weekday_thu_bay -->
#### `test_NLU30_resolve_weekday_thu_bay`

- **Mục đích.** (docstring) Contract: 'thứ bảy' resolves to a Saturday.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `resolve_date_hint`, `weekday`
- **Khẳng định (tự động dò, 1).** `result.start.weekday() == 5`
- **Vị trí.** [tests/test_nlu_and_normalizer.py:290](../../../tests/test_nlu_and_normalizer.py#L290)

<a id="tests-test_nlu_and_normalizer-py-test_nlu31_resolve_chu_nhat"></a>
<!-- def: tests/test_nlu_and_normalizer.py::test_NLU31_resolve_chu_nhat -->
#### `test_NLU31_resolve_chu_nhat`

- **Mục đích.** (docstring) Contract: 'chủ nhật' resolves to a Sunday.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `resolve_date_hint`, `weekday`
- **Khẳng định (tự động dò, 1).** `result.start.weekday() == 6`
- **Vị trí.** [tests/test_nlu_and_normalizer.py:297](../../../tests/test_nlu_and_normalizer.py#L297)

<a id="tests-test_nlu_and_normalizer-py-test_nlu32_float_duration_rounded"></a>
<!-- def: tests/test_nlu_and_normalizer.py::test_NLU32_float_duration_rounded -->
#### `test_NLU32_float_duration_rounded`

- **Mục đích.** (docstring) Contract: NluResult accepts float duration and rounds to nearest int.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `NluResult`
- **Khẳng định (tự động dò, 1).** `result.duration_minutes == 91`
- **Vị trí.** [tests/test_nlu_and_normalizer.py:304](../../../tests/test_nlu_and_normalizer.py#L304)

<a id="tests-test_oauth_flow-py"></a>
<!-- file: tests/test_oauth_flow.py -->
## `tests/test_oauth_flow.py`

OA2: gia cố `state` và tách tài khoản giữa provider.

- **File:** [tests/test_oauth_flow.py](../../../tests/test_oauth_flow.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/routers/oauth.py`, `sourceCode/BE/services/security.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_oauth_flow-py-_creds"></a>
<!-- def: tests/test_oauth_flow.py::_creds -->
#### `_creds`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: creds.
- **Input/Output (tự động dò).** Vào: `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `fixture`, `setenv`, `lower`
- **Vị trí.** [tests/test_oauth_flow.py:13](../../../tests/test_oauth_flow.py#L13)

<a id="tests-test_oauth_flow-py-_claims"></a>
<!-- def: tests/test_oauth_flow.py::_claims -->
#### `_claims`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: claims.
- **Input/Output (tự động dò).** Vào: `overrides`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `time`
- **Vị trí.** [tests/test_oauth_flow.py:19](../../../tests/test_oauth_flow.py#L19)

<a id="tests-test_oauth_flow-py-_assert_rejected"></a>
<!-- def: tests/test_oauth_flow.py::_assert_rejected -->
#### `_assert_rejected`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: assert rejected.
- **Input/Output (tự động dò).** Vào: `state` (`str`), `provider` (`str`). Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `raises`, `check_state`
- **Khẳng định (tự động dò, 1).** `err.value.status_code == 400`
- **Vị trí.** [tests/test_oauth_flow.py:23](../../../tests/test_oauth_flow.py#L23)

<a id="tests-test_oauth_flow-py-test_oa2_01_state_carries_purpose_provider_and_a_ten_minute_expiry"></a>
<!-- def: tests/test_oauth_flow.py::test_OA2_01_state_carries_purpose_provider_and_a_ten_minute_expiry -->
#### `test_OA2_01_state_carries_purpose_provider_and_a_ten_minute_expiry`

- **Mục đích.** (suy từ tên) Kiểm chứng: OA2 01 state carries purpose provider and a ten minute expiry.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `time`, `decode`, `make_state`
- **Khẳng định (tự động dò, 3).** `claims['purpose'] == 'oauth' and claims['provider'] == 'github'`; `oauth.STATE_TTL_SECONDS == 600`; `before + 600 <= claims['exp'] <= int(time.time()) + 600`
- **Vị trí.** [tests/test_oauth_flow.py:29](../../../tests/test_oauth_flow.py#L29)

<a id="tests-test_oauth_flow-py-test_oa2_02_a_fresh_state_is_accepted_for_its_own_provider"></a>
<!-- def: tests/test_oauth_flow.py::test_OA2_02_a_fresh_state_is_accepted_for_its_own_provider -->
#### `test_OA2_02_a_fresh_state_is_accepted_for_its_own_provider`

- **Mục đích.** (suy từ tên) Kiểm chứng: OA2 02 a fresh state is accepted for its own provider.
- **Input/Output (tự động dò).** Vào: `provider`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `check_state`, `make_state`
- **Vị trí.** [tests/test_oauth_flow.py:38](../../../tests/test_oauth_flow.py#L38)

<a id="tests-test_oauth_flow-py-test_oa2_03_a_tampered_signature_is_rejected"></a>
<!-- def: tests/test_oauth_flow.py::test_OA2_03_a_tampered_signature_is_rejected -->
#### `test_OA2_03_a_tampered_signature_is_rejected`

- **Mục đích.** (suy từ tên) Kiểm chứng: OA2 03 a tampered signature is rejected.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `make_state`, `split`, `_assert_rejected`
- **Vị trí.** [tests/test_oauth_flow.py:42](../../../tests/test_oauth_flow.py#L42)

<a id="tests-test_oauth_flow-py-test_oa2_04_an_unsigned_state_is_rejected"></a>
<!-- def: tests/test_oauth_flow.py::test_OA2_04_an_unsigned_state_is_rejected -->
#### `test_OA2_04_an_unsigned_state_is_rejected`

- **Mục đích.** (suy từ tên) Kiểm chứng: OA2 04 an unsigned state is rejected.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_assert_rejected`, `encode`, `_claims`
- **Vị trí.** [tests/test_oauth_flow.py:48](../../../tests/test_oauth_flow.py#L48)

<a id="tests-test_oauth_flow-py-test_oa2_05_a_state_signed_with_another_key_is_rejected"></a>
<!-- def: tests/test_oauth_flow.py::test_OA2_05_a_state_signed_with_another_key_is_rejected -->
#### `test_OA2_05_a_state_signed_with_another_key_is_rejected`

- **Mục đích.** (suy từ tên) Kiểm chứng: OA2 05 a state signed with another key is rejected.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_assert_rejected`, `encode`, `_claims`
- **Vị trí.** [tests/test_oauth_flow.py:52](../../../tests/test_oauth_flow.py#L52)

<a id="tests-test_oauth_flow-py-test_oa2_06_a_correctly_signed_token_with_another_purpose_is_rejected"></a>
<!-- def: tests/test_oauth_flow.py::test_OA2_06_a_correctly_signed_token_with_another_purpose_is_rejected -->
#### `test_OA2_06_a_correctly_signed_token_with_another_purpose_is_rejected`

- **Mục đích.** (suy từ tên) Kiểm chứng: OA2 06 a correctly signed token with another purpose is rejected.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_assert_rejected`, `encode`, `_claims`
- **Vị trí.** [tests/test_oauth_flow.py:56](../../../tests/test_oauth_flow.py#L56)

<a id="tests-test_oauth_flow-py-test_oa2_07_exchange_without_a_state_is_refused"></a>
<!-- def: tests/test_oauth_flow.py::test_OA2_07_exchange_without_a_state_is_refused -->
#### `test_OA2_07_exchange_without_a_state_is_refused`

- **Mục đích.** (suy từ tên) Kiểm chứng: OA2 07 exchange without a state is refused.
- **Input/Output (tự động dò).** Vào: `client`, `body`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `post`
- **Khẳng định (tự động dò, 1).** `client.post('/api/v1/auth/oauth/google/exchange', json=body).status_code == 422`
- **Vị trí.** [tests/test_oauth_flow.py:62](../../../tests/test_oauth_flow.py#L62)

<a id="tests-test_oauth_flow-py-test_oa2_08_the_same_subject_id_on_two_providers_gives_two_accounts"></a>
<!-- def: tests/test_oauth_flow.py::test_OA2_08_the_same_subject_id_on_two_providers_gives_two_accounts -->
#### `test_OA2_08_the_same_subject_id_on_two_providers_gives_two_accounts`

- **Mục đích.** (suy từ tên) Kiểm chứng: OA2 08 the same subject id on two providers gives two accounts.
- **Input/Output (tự động dò).** Vào: `client`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `fake_provider`, `exchange`, `json`, `start`
- **Khẳng định (tự động dò, 2).** `google['is_new_user'] and github['is_new_user']`; `google['user_id'] != github['user_id']`
- **Vị trí.** [tests/test_oauth_flow.py:66](../../../tests/test_oauth_flow.py#L66)

<a id="tests-test_oauth_flow-py-test_oa2_09_an_oauth_login_never_takes_over_a_password_account"></a>
<!-- def: tests/test_oauth_flow.py::test_OA2_09_an_oauth_login_never_takes_over_a_password_account -->
#### `test_OA2_09_an_oauth_login_never_takes_over_a_password_account`

- **Mục đích.** (suy từ tên) Kiểm chứng: OA2 09 an oauth login never takes over a password account.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `fake_provider`, `exchange`, `json`, `start`, `post`
- **Khẳng định (tự động dò, 2).** `out['is_new_user'] and out['user_id'] != alice.id`; `login.status_code == 200`
- **Vị trí.** [tests/test_oauth_flow.py:74](../../../tests/test_oauth_flow.py#L74)

<a id="tests-test_parser_formats-py"></a>
<!-- file: tests/test_parser_formats.py -->
## `tests/test_parser_formats.py`

Parser ngoài CSV chuẩn: bảng alias, Markdown, TSV, ô nhiều buổi, mã hóa file, PDF, ảnh/OCR (tự sinh dữ liệu khi chạy). Một số ca bị skip nếu thiếu thư viện/Tesseract.

- **File:** [tests/test_parser_formats.py](../../../tests/test_parser_formats.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/models.py`, `sourceCode/BE/services/parser.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_parser_formats-py-make_pdf"></a>
<!-- def: tests/test_parser_formats.py::make_pdf -->
#### `make_pdf`

- **Mục đích.** (docstring) a one-page PDF with the Helvetica font; content_stream holds the drawing/text operators.
- **Input/Output (tự động dò).** Vào: `content_stream` (`str`). Ra: `bytes`.
- **Lời gọi theo thứ tự (tự động dò).** `encode`, `enumerate`, `append`, `join`
- **Vị trí.** [tests/test_parser_formats.py:31](../../../tests/test_parser_formats.py#L31)

<a id="tests-test_parser_formats-py-text_pdf"></a>
<!-- def: tests/test_parser_formats.py::text_pdf -->
#### `text_pdf`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: text pdf.
- **Input/Output (tự động dò).** Vào: `lines` (`list[str]`). Ra: `bytes`.
- **Lời gọi theo thứ tự (tự động dò).** `replace`, `append`, `make_pdf`, `join`
- **Vị trí.** [tests/test_parser_formats.py:51](../../../tests/test_parser_formats.py#L51)

<a id="tests-test_parser_formats-py-grid_pdf"></a>
<!-- def: tests/test_parser_formats.py::grid_pdf -->
#### `grid_pdf`

- **Mục đích.** (docstring) a PDF with ruled lines (so pdfplumber's table detector fires) and one text cell per grid cell.
- **Input/Output (tự động dò).** Vào: `rows` (`list[list[str]]`), `widths` (`list[int]`), `row_h` (`int`), `x0` (`int`), `y0` (`int`). Ra: `bytes`.
- **Lời gọi theo thứ tự (tự động dò).** `append`, `enumerate`, `make_pdf`, `join`
- **Vị trí.** [tests/test_parser_formats.py:58](../../../tests/test_parser_formats.py#L58)

<a id="tests-test_parser_formats-py-tesseract_ready"></a>
<!-- def: tests/test_parser_formats.py::tesseract_ready -->
#### `tesseract_ready`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: tesseract ready.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `bool`.
- **Lời gọi theo thứ tự (tự động dò).** `which`, `Path`, `exists`, `get_languages`
- **Vị trí.** [tests/test_parser_formats.py:74](../../../tests/test_parser_formats.py#L74)

<a id="tests-test_parser_formats-py-table_image_bytes"></a>
<!-- def: tests/test_parser_formats.py::table_image_bytes -->
#### `table_image_bytes`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: table image bytes.
- **Input/Output (tự động dò).** Vào: `rows` (`list[list[str]]`), `widths` (`list[int]`), `row_h` (`int`). Ra: `bytes`.
- **Lời gọi theo thứ tự (tự động dò).** `next`, `Path`, `exists`, `skip`, `truetype`, `append`, `new`, `Draw`, `line`, `enumerate` …
- **Vị trí.** [tests/test_parser_formats.py:94](../../../tests/test_parser_formats.py#L94)

<a id="tests-test_parser_formats-py-parse"></a>
<!-- def: tests/test_parser_formats.py::parse -->
#### `parse`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: parse.
- **Input/Output (tự động dò).** Vào: `text` (`str`), `name` (`str`). Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `parse_timetable_content`
- **Vị trí.** [tests/test_parser_formats.py:119](../../../tests/test_parser_formats.py#L119)

<a id="tests-test_parser_formats-py-codes"></a>
<!-- def: tests/test_parser_formats.py::codes -->
#### `codes`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: codes.
- **Input/Output (tự động dò).** Vào: `res`. Ra: `list[str]`.
- **Vị trí.** [tests/test_parser_formats.py:123](../../../tests/test_parser_formats.py#L123)

<a id="tests-test_parser_formats-py-testschedulecell"></a>
<!-- def: tests/test_parser_formats.py::TestScheduleCell -->
#### `TestScheduleCell`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `TestScheduleCell`.
- **Input/Output (tự động dò).** Method: `test_sessions_are_split_and_normalised`, `test_unreadable_cells_return_an_error_entry_not_an_exception`, `test_empty_cell_gives_no_entries`, `test_weekday_tokens`.
- **Vị trí.** [tests/test_parser_formats.py:128](../../../tests/test_parser_formats.py#L128)

<a id="tests-test_parser_formats-py-testschedulecell-test_sessions_are_split_and_normalised"></a>
<!-- def: tests/test_parser_formats.py::TestScheduleCell.test_sessions_are_split_and_normalised -->
#### `TestScheduleCell.test_sessions_are_split_and_normalised`

- **Mục đích.** (suy từ tên) Kiểm chứng: sessions are split and normalised.
- **Input/Output (tự động dò).** Vào: `text`, `expected`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `_schedule_entries_from_text`, `all`
- **Khẳng định (tự động dò, 2).** `got == expected`; `all((err is None for *_, err in P._schedule_entries_from_text(text)))`
- **Vị trí.** [tests/test_parser_formats.py:138](../../../tests/test_parser_formats.py#L138)

<a id="tests-test_parser_formats-py-testschedulecell-test_unreadable_cells_return_an_error_entry_not_an_exception"></a>
<!-- def: tests/test_parser_formats.py::TestScheduleCell.test_unreadable_cells_return_an_error_entry_not_an_exception -->
#### `TestScheduleCell.test_unreadable_cells_return_an_error_entry_not_an_exception`

- **Mục đích.** (suy từ tên) Kiểm chứng: unreadable cells return an error entry not an exception.
- **Input/Output (tự động dò).** Vào: `text`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `_schedule_entries_from_text`
- **Khẳng định (tự động dò, 1).** `entries and entries[0][4]`
- **Vị trí.** [tests/test_parser_formats.py:144](../../../tests/test_parser_formats.py#L144)

<a id="tests-test_parser_formats-py-testschedulecell-test_empty_cell_gives_no_entries"></a>
<!-- def: tests/test_parser_formats.py::TestScheduleCell.test_empty_cell_gives_no_entries -->
#### `TestScheduleCell.test_empty_cell_gives_no_entries`

- **Mục đích.** (suy từ tên) Kiểm chứng: empty cell gives no entries.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_schedule_entries_from_text`
- **Khẳng định (tự động dò, 2).** `P._schedule_entries_from_text('') == []`; `P._schedule_entries_from_text(' ') == []`
- **Vị trí.** [tests/test_parser_formats.py:148](../../../tests/test_parser_formats.py#L148)

<a id="tests-test_parser_formats-py-testschedulecell-test_weekday_tokens"></a>
<!-- def: tests/test_parser_formats.py::TestScheduleCell.test_weekday_tokens -->
#### `TestScheduleCell.test_weekday_tokens`

- **Mục đích.** (suy từ tên) Kiểm chứng: weekday tokens.
- **Input/Output (tự động dò).** Vào: `token`, `expected`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `_parse_weekday_token`
- **Khẳng định (tự động dò, 1).** `P._parse_weekday_token(token) == expected`
- **Vị trí.** [tests/test_parser_formats.py:154](../../../tests/test_parser_formats.py#L154)

<a id="tests-test_parser_formats-py-testaliasedtables"></a>
<!-- def: tests/test_parser_formats.py::TestAliasedTables -->
#### `TestAliasedTables`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `TestAliasedTables`.
- **Input/Output (tự động dò).** Method: `test_markdown_table_with_vietnamese_headers`, `test_delimiter_is_detected`, `test_english_aliases`, `test_schedule_cells_expand_into_one_row_per_session`, `test_line_numbers_are_unique_when_one_row_expands`, `test_merged_course_cells_inherit_the_previous_course`, `test_repeated_header_row_in_the_middle_is_skipped`, `test_exam_row_without_weekday`, `test_row_without_any_schedule_is_flagged_not_dropped`, `test_bad_schedule_cells_are_flagged`, `test_end_before_start_is_flagged`, `test_short_ragged_row_does_not_crash`, `test_all_rows_are_accounted_for`, `test_tables_without_dates_are_flagged_with_a_clear_message`, `test_semester_column_explains_why_dates_are_needed`, `test_unsupported_header_falls_back_to_the_nine_column_parser_without_crashing`, `test_header_aliases`.
- **Vị trí.** [tests/test_parser_formats.py:163](../../../tests/test_parser_formats.py#L163)

<a id="tests-test_parser_formats-py-testaliasedtables-test_markdown_table_with_vietnamese_headers"></a>
<!-- def: tests/test_parser_formats.py::TestAliasedTables.test_markdown_table_with_vietnamese_headers -->
#### `TestAliasedTables.test_markdown_table_with_vietnamese_headers`

- **Mục đích.** (suy từ tên) Kiểm chứng: markdown table with vietnamese headers.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse`
- **Khẳng định (tự động dò, 3).** `len(res.valid_rows) == 2 and (not res.invalid_rows)`; `[r.weekday for r in res.valid_rows] == [Weekday.MON, Weekday.WED]`; `res.valid_rows[0].room == 'B11.02' and res.valid_rows[1].title == 'Giải tích 1'`
- **Vị trí.** [tests/test_parser_formats.py:164](../../../tests/test_parser_formats.py#L164)

<a id="tests-test_parser_formats-py-testaliasedtables-test_delimiter_is_detected"></a>
<!-- def: tests/test_parser_formats.py::TestAliasedTables.test_delimiter_is_detected -->
#### `TestAliasedTables.test_delimiter_is_detected`

- **Mục đích.** (suy từ tên) Kiểm chứng: delimiter is detected.
- **Input/Output (tự động dò).** Vào: `sep`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `join`, `split`, `parse`
- **Khẳng định (tự động dò, 1).** `len(res.valid_rows) == 1 and (not res.invalid_rows)`
- **Vị trí.** [tests/test_parser_formats.py:174](../../../tests/test_parser_formats.py#L174)

<a id="tests-test_parser_formats-py-testaliasedtables-test_english_aliases"></a>
<!-- def: tests/test_parser_formats.py::TestAliasedTables.test_english_aliases -->
#### `TestAliasedTables.test_english_aliases`

- **Mục đích.** (suy từ tên) Kiểm chứng: english aliases.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse`
- **Khẳng định (tự động dò, 1).** `len(res.valid_rows) == 1 and res.valid_rows[0].weekday == Weekday.FRI`
- **Vị trí.** [tests/test_parser_formats.py:179](../../../tests/test_parser_formats.py#L179)

<a id="tests-test_parser_formats-py-testaliasedtables-test_schedule_cells_expand_into_one_row_per_session"></a>
<!-- def: tests/test_parser_formats.py::TestAliasedTables.test_schedule_cells_expand_into_one_row_per_session -->
#### `TestAliasedTables.test_schedule_cells_expand_into_one_row_per_session`

- **Mục đích.** (suy từ tên) Kiểm chứng: schedule cells expand into one row per session.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse`, `sorted`
- **Khẳng định (tự động dò, 3).** `len(res.valid_rows) == 3 and (not res.invalid_rows)`; `sorted((r.weekday.value for r in res.valid_rows)) == ['FRI', 'MON', 'WED']`; `{r.room for r in res.valid_rows} == {'C.45', 'I.44', 'F1'}`
- **Vị trí.** [tests/test_parser_formats.py:183](../../../tests/test_parser_formats.py#L183)

<a id="tests-test_parser_formats-py-testaliasedtables-test_line_numbers_are_unique_when_one_row_expands"></a>
<!-- def: tests/test_parser_formats.py::TestAliasedTables.test_line_numbers_are_unique_when_one_row_expands -->
#### `TestAliasedTables.test_line_numbers_are_unique_when_one_row_expands`

- **Mục đích.** (suy từ tên) Kiểm chứng: line numbers are unique when one row expands.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse`
- **Khẳng định (tự động dò, 1).** `len(numbers) == 4 and len(set(numbers)) == 4`
- **Vị trí.** [tests/test_parser_formats.py:191](../../../tests/test_parser_formats.py#L191)

<a id="tests-test_parser_formats-py-testaliasedtables-test_merged_course_cells_inherit_the_previous_course"></a>
<!-- def: tests/test_parser_formats.py::TestAliasedTables.test_merged_course_cells_inherit_the_previous_course -->
#### `TestAliasedTables.test_merged_course_cells_inherit_the_previous_course`

- **Mục đích.** (suy từ tên) Kiểm chứng: merged course cells inherit the previous course.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse`
- **Khẳng định (tự động dò, 2).** `len(res.valid_rows) == 2`; `{r.course_code for r in res.valid_rows} == {'CSC10001'} and {r.title for r in res.valid_rows} == {'…`
- **Vị trí.** [tests/test_parser_formats.py:199](../../../tests/test_parser_formats.py#L199)

<a id="tests-test_parser_formats-py-testaliasedtables-test_repeated_header_row_in_the_middle_is_skipped"></a>
<!-- def: tests/test_parser_formats.py::TestAliasedTables.test_repeated_header_row_in_the_middle_is_skipped -->
#### `TestAliasedTables.test_repeated_header_row_in_the_middle_is_skipped`

- **Mục đích.** (suy từ tên) Kiểm chứng: repeated header row in the middle is skipped.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `replace`, `parse`
- **Khẳng định (tự động dò, 1).** `len(res.valid_rows) == 2 and (not res.invalid_rows)`
- **Vị trí.** [tests/test_parser_formats.py:207](../../../tests/test_parser_formats.py#L207)

<a id="tests-test_parser_formats-py-testaliasedtables-test_exam_row_without_weekday"></a>
<!-- def: tests/test_parser_formats.py::TestAliasedTables.test_exam_row_without_weekday -->
#### `TestAliasedTables.test_exam_row_without_weekday`

- **Mục đích.** (suy từ tên) Kiểm chứng: exam row without weekday.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse`
- **Khẳng định (tự động dò, 1).** `len(res.valid_rows) == 1 and res.valid_rows[0].kind.value == 'EXAM'`
- **Vị trí.** [tests/test_parser_formats.py:212](../../../tests/test_parser_formats.py#L212)

<a id="tests-test_parser_formats-py-testaliasedtables-test_row_without_any_schedule_is_flagged_not_dropped"></a>
<!-- def: tests/test_parser_formats.py::TestAliasedTables.test_row_without_any_schedule_is_flagged_not_dropped -->
#### `TestAliasedTables.test_row_without_any_schedule_is_flagged_not_dropped`

- **Mục đích.** (suy từ tên) Kiểm chứng: row without any schedule is flagged not dropped.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `codes`, `parse`
- **Khẳng định (tự động dò, 1).** `codes(parse(text)) == ['NO_SCHEDULE_PUBLISHED']`
- **Vị trí.** [tests/test_parser_formats.py:217](../../../tests/test_parser_formats.py#L217)

<a id="tests-test_parser_formats-py-testaliasedtables-test_bad_schedule_cells_are_flagged"></a>
<!-- def: tests/test_parser_formats.py::TestAliasedTables.test_bad_schedule_cells_are_flagged -->
#### `TestAliasedTables.test_bad_schedule_cells_are_flagged`

- **Mục đích.** (suy từ tên) Kiểm chứng: bad schedule cells are flagged.
- **Input/Output (tự động dò).** Vào: `cell`, `code`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `parse`, `codes`
- **Khẳng định (tự động dò, 1).** `not res.valid_rows and codes(res) == [code]`
- **Vị trí.** [tests/test_parser_formats.py:222](../../../tests/test_parser_formats.py#L222)

<a id="tests-test_parser_formats-py-testaliasedtables-test_end_before_start_is_flagged"></a>
<!-- def: tests/test_parser_formats.py::TestAliasedTables.test_end_before_start_is_flagged -->
#### `TestAliasedTables.test_end_before_start_is_flagged`

- **Mục đích.** (suy từ tên) Kiểm chứng: end before start is flagged.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse`, `replace`, `codes`
- **Khẳng định (tự động dò, 1).** `codes(res) == ['INVALID_TIME_RANGE']`
- **Vị trí.** [tests/test_parser_formats.py:227](../../../tests/test_parser_formats.py#L227)

<a id="tests-test_parser_formats-py-testaliasedtables-test_short_ragged_row_does_not_crash"></a>
<!-- def: tests/test_parser_formats.py::TestAliasedTables.test_short_ragged_row_does_not_crash -->
#### `TestAliasedTables.test_short_ragged_row_does_not_crash`

- **Mục đích.** (suy từ tên) Kiểm chứng: short ragged row does not crash.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse`
- **Khẳng định (tự động dò, 1).** `len(res.valid_rows) == 1 and len(res.invalid_rows) == 1`
- **Vị trí.** [tests/test_parser_formats.py:231](../../../tests/test_parser_formats.py#L231)

<a id="tests-test_parser_formats-py-testaliasedtables-test_all_rows_are_accounted_for"></a>
<!-- def: tests/test_parser_formats.py::TestAliasedTables.test_all_rows_are_accounted_for -->
#### `TestAliasedTables.test_all_rows_are_accounted_for`

- **Mục đích.** (suy từ tên) Kiểm chứng: all rows are accounted for.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `join`, `replace`, `parse`
- **Khẳng định (tự động dò, 1).** `len(res.valid_rows) + len(res.invalid_rows) == 4`
- **Vị trí.** [tests/test_parser_formats.py:235](../../../tests/test_parser_formats.py#L235)

<a id="tests-test_parser_formats-py-testaliasedtables-test_tables_without_dates_are_flagged_with_a_clear_message"></a>
<!-- def: tests/test_parser_formats.py::TestAliasedTables.test_tables_without_dates_are_flagged_with_a_clear_message -->
#### `TestAliasedTables.test_tables_without_dates_are_flagged_with_a_clear_message`

- **Mục đích.** (docstring) design: exact semester dates are mandatory; a portal export without them must be corrected row by row.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse`, `codes`
- **Khẳng định (tự động dò, 1).** `not res.valid_rows and codes(res) == ['EMPTY_FIRST_DATE']`
- **Vị trí.** [tests/test_parser_formats.py:240](../../../tests/test_parser_formats.py#L240)

<a id="tests-test_parser_formats-py-testaliasedtables-test_semester_column_explains_why_dates_are_needed"></a>
<!-- def: tests/test_parser_formats.py::TestAliasedTables.test_semester_column_explains_why_dates_are_needed -->
#### `TestAliasedTables.test_semester_column_explains_why_dates_are_needed`

- **Mục đích.** (suy từ tên) Kiểm chứng: semester column explains why dates are needed.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse`
- **Khẳng định (tự động dò, 1).** `'HK1 2026-2027' in res.invalid_rows[0].error_message`
- **Vị trí.** [tests/test_parser_formats.py:245](../../../tests/test_parser_formats.py#L245)

<a id="tests-test_parser_formats-py-testaliasedtables-test_unsupported_header_falls_back_to_the_nine_column_parser_without_crashing"></a>
<!-- def: tests/test_parser_formats.py::TestAliasedTables.test_unsupported_header_falls_back_to_the_nine_column_parser_without_crashing -->
#### `TestAliasedTables.test_unsupported_header_falls_back_to_the_nine_column_parser_without_crashing`

- **Mục đích.** (suy từ tên) Kiểm chứng: unsupported header falls back to the nine column parser without crashing.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse`, `codes`
- **Khẳng định (tự động dò, 1).** `not res.valid_rows and set(codes(res)) == {'INVALID_COLUMN_COUNT'}`
- **Vị trí.** [tests/test_parser_formats.py:249](../../../tests/test_parser_formats.py#L249)

<a id="tests-test_parser_formats-py-testaliasedtables-test_header_aliases"></a>
<!-- def: tests/test_parser_formats.py::TestAliasedTables.test_header_aliases -->
#### `TestAliasedTables.test_header_aliases`

- **Mục đích.** (suy từ tên) Kiểm chứng: header aliases.
- **Input/Output (tự động dò).** Vào: `label`, `expected`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `_map_table_headers`
- **Khẳng định (tự động dò, 1).** `P._map_table_headers([label]) == ({expected: 0} if expected else {})`
- **Vị trí.** [tests/test_parser_formats.py:255](../../../tests/test_parser_formats.py#L255)

<a id="tests-test_parser_formats-py-testfiledispatch"></a>
<!-- def: tests/test_parser_formats.py::TestFileDispatch -->
#### `TestFileDispatch`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `TestFileDispatch`.
- **Input/Output (tự động dò).** Trường: `TXT`. Method: `test_plain_text_extensions_are_accepted`, `test_latin1_fallback_decodes_legacy_files`, `test_unsupported_types_are_rejected_with_a_clear_message`, `test_empty_file`, `test_export_round_trip`.
- **Vị trí.** [tests/test_parser_formats.py:260](../../../tests/test_parser_formats.py#L260)

<a id="tests-test_parser_formats-py-testfiledispatch-test_plain_text_extensions_are_accepted"></a>
<!-- def: tests/test_parser_formats.py::TestFileDispatch.test_plain_text_extensions_are_accepted -->
#### `TestFileDispatch.test_plain_text_extensions_are_accepted`

- **Mục đích.** (suy từ tên) Kiểm chứng: plain text extensions are accepted.
- **Input/Output (tự động dò).** Vào: `name`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `parse_timetable_file`, `encode`
- **Khẳng định (tự động dò, 1).** `len(res.valid_rows) == 1`
- **Vị trí.** [tests/test_parser_formats.py:264](../../../tests/test_parser_formats.py#L264)

<a id="tests-test_parser_formats-py-testfiledispatch-test_latin1_fallback_decodes_legacy_files"></a>
<!-- def: tests/test_parser_formats.py::TestFileDispatch.test_latin1_fallback_decodes_legacy_files -->
#### `TestFileDispatch.test_latin1_fallback_decodes_legacy_files`

- **Mục đích.** (suy từ tên) Kiểm chứng: latin1 fallback decodes legacy files.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `encode`, `raises`, `decode`, `parse_timetable_file`
- **Khẳng định (tự động dò, 1).** `len(res.valid_rows) == 1 and res.valid_rows[0].title == 'Café'`
- **Vị trí.** [tests/test_parser_formats.py:268](../../../tests/test_parser_formats.py#L268)

<a id="tests-test_parser_formats-py-testfiledispatch-test_unsupported_types_are_rejected_with_a_clear_message"></a>
<!-- def: tests/test_parser_formats.py::TestFileDispatch.test_unsupported_types_are_rejected_with_a_clear_message -->
#### `TestFileDispatch.test_unsupported_types_are_rejected_with_a_clear_message`

- **Mục đích.** (suy từ tên) Kiểm chứng: unsupported types are rejected with a clear message.
- **Input/Output (tự động dò).** Vào: `name`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `raises`, `extract_raw_text_from_file`
- **Vị trí.** [tests/test_parser_formats.py:277](../../../tests/test_parser_formats.py#L277)

<a id="tests-test_parser_formats-py-testfiledispatch-test_empty_file"></a>
<!-- def: tests/test_parser_formats.py::TestFileDispatch.test_empty_file -->
#### `TestFileDispatch.test_empty_file`

- **Mục đích.** (suy từ tên) Kiểm chứng: empty file.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse_timetable_file`
- **Khẳng định (tự động dò, 1).** `res.valid_rows == [] and res.invalid_rows == []`
- **Vị trí.** [tests/test_parser_formats.py:281](../../../tests/test_parser_formats.py#L281)

<a id="tests-test_parser_formats-py-testfiledispatch-test_export_round_trip"></a>
<!-- def: tests/test_parser_formats.py::TestFileDispatch.test_export_round_trip -->
#### `TestFileDispatch.test_export_round_trip`

- **Mục đích.** (suy từ tên) Kiểm chứng: export round trip.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse`, `export_valid_rows_to_csv`
- **Khẳng định (tự động dò, 1).** `len(again.valid_rows) == 1 and again.valid_rows[0].title == res.valid_rows[0].title`
- **Vị trí.** [tests/test_parser_formats.py:285](../../../tests/test_parser_formats.py#L285)

<a id="tests-test_parser_formats-py-testpdf"></a>
<!-- def: tests/test_parser_formats.py::TestPdf -->
#### `TestPdf`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `TestPdf`.
- **Input/Output (tự động dò).** Trường: `CANON`, `ROW`. Method: `test_text_layer_pdf_with_csv_lines`, `test_ruled_table_pdf_canonical_header`, `test_ruled_table_pdf_with_schedule_cells`, `test_pdf_without_text_is_reported_not_crashed`, `test_free_text_lines_are_flagged_row_by_row`, `test_corrupt_pdf_raises_a_clear_error`.
- **Vị trí.** [tests/test_parser_formats.py:294](../../../tests/test_parser_formats.py#L294)

<a id="tests-test_parser_formats-py-testpdf-test_text_layer_pdf_with_csv_lines"></a>
<!-- def: tests/test_parser_formats.py::TestPdf.test_text_layer_pdf_with_csv_lines -->
#### `TestPdf.test_text_layer_pdf_with_csv_lines`

- **Mục đích.** (suy từ tên) Kiểm chứng: text layer pdf with csv lines.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `text_pdf`, `replace`, `parse_timetable_file`
- **Khẳng định (tự động dò, 1).** `len(res.valid_rows) == 2 and (not res.invalid_rows)`
- **Vị trí.** [tests/test_parser_formats.py:298](../../../tests/test_parser_formats.py#L298)

<a id="tests-test_parser_formats-py-testpdf-test_ruled_table_pdf_canonical_header"></a>
<!-- def: tests/test_parser_formats.py::TestPdf.test_ruled_table_pdf_canonical_header -->
#### `TestPdf.test_ruled_table_pdf_canonical_header`

- **Mục đích.** (suy từ tên) Kiểm chứng: ruled table pdf canonical header.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `grid_pdf`, `split`, `parse_timetable_file`
- **Khẳng định (tự động dò, 1).** `len(res.valid_rows) == 1 and res.valid_rows[0].course_code == 'CSC10001'`
- **Vị trí.** [tests/test_parser_formats.py:303](../../../tests/test_parser_formats.py#L303)

<a id="tests-test_parser_formats-py-testpdf-test_ruled_table_pdf_with_schedule_cells"></a>
<!-- def: tests/test_parser_formats.py::TestPdf.test_ruled_table_pdf_with_schedule_cells -->
#### `TestPdf.test_ruled_table_pdf_with_schedule_cells`

- **Mục đích.** (suy từ tên) Kiểm chứng: ruled table pdf with schedule cells.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `grid_pdf`, `parse_timetable_file`
- **Khẳng định (tự động dò, 1).** `len(res.valid_rows) == 2 and (not res.invalid_rows)`
- **Vị trí.** [tests/test_parser_formats.py:308](../../../tests/test_parser_formats.py#L308)

<a id="tests-test_parser_formats-py-testpdf-test_pdf_without_text_is_reported_not_crashed"></a>
<!-- def: tests/test_parser_formats.py::TestPdf.test_pdf_without_text_is_reported_not_crashed -->
#### `TestPdf.test_pdf_without_text_is_reported_not_crashed`

- **Mục đích.** (suy từ tên) Kiểm chứng: pdf without text is reported not crashed.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse_timetable_file`, `make_pdf`, `codes`, `raises`, `extract_raw_text_from_file`
- **Khẳng định (tự động dò, 1).** `not res.valid_rows and codes(res) == ['NO_TIMETABLE_DETECTED']`
- **Vị trí.** [tests/test_parser_formats.py:314](../../../tests/test_parser_formats.py#L314)

<a id="tests-test_parser_formats-py-testpdf-test_free_text_lines_are_flagged_row_by_row"></a>
<!-- def: tests/test_parser_formats.py::TestPdf.test_free_text_lines_are_flagged_row_by_row -->
#### `TestPdf.test_free_text_lines_are_flagged_row_by_row`

- **Mục đích.** (suy từ tên) Kiểm chứng: free text lines are flagged row by row.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse_timetable_file`, `text_pdf`
- **Khẳng định (tự động dò, 1).** `not res.valid_rows and len(res.invalid_rows) == 3`
- **Vị trí.** [tests/test_parser_formats.py:320](../../../tests/test_parser_formats.py#L320)

<a id="tests-test_parser_formats-py-testpdf-test_corrupt_pdf_raises_a_clear_error"></a>
<!-- def: tests/test_parser_formats.py::TestPdf.test_corrupt_pdf_raises_a_clear_error -->
#### `TestPdf.test_corrupt_pdf_raises_a_clear_error`

- **Mục đích.** (suy từ tên) Kiểm chứng: corrupt pdf raises a clear error.
- **Input/Output (tự động dò).** Vào: `junk`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `raises`, `parse_timetable_file`
- **Vị trí.** [tests/test_parser_formats.py:325](../../../tests/test_parser_formats.py#L325)

<a id="tests-test_parser_formats-py-testimages"></a>
<!-- def: tests/test_parser_formats.py::TestImages -->
#### `TestImages`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `TestImages`.
- **Input/Output (tự động dò).** Method: `test_blank_image_is_reported_as_no_timetable`, `test_corrupt_image_raises_a_clear_error`, `test_ocr_reads_a_ruled_table_with_dates`, `test_ocr_table_without_dates_is_flagged_for_correction`, `test_ocr_raw_text_contains_the_cells`.
- **Vị trí.** [tests/test_parser_formats.py:332](../../../tests/test_parser_formats.py#L332)

<a id="tests-test_parser_formats-py-testimages-test_blank_image_is_reported_as_no_timetable"></a>
<!-- def: tests/test_parser_formats.py::TestImages.test_blank_image_is_reported_as_no_timetable -->
#### `TestImages.test_blank_image_is_reported_as_no_timetable`

- **Mục đích.** (suy từ tên) Kiểm chứng: blank image is reported as no timetable.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `BytesIO`, `new`, `save`, `parse_timetable_file`, `getvalue`, `codes`
- **Khẳng định (tự động dò, 1).** `not res.valid_rows and codes(res) == ['NO_TIMETABLE_DETECTED']`
- **Vị trí.** [tests/test_parser_formats.py:334](../../../tests/test_parser_formats.py#L334)

<a id="tests-test_parser_formats-py-testimages-test_corrupt_image_raises_a_clear_error"></a>
<!-- def: tests/test_parser_formats.py::TestImages.test_corrupt_image_raises_a_clear_error -->
#### `TestImages.test_corrupt_image_raises_a_clear_error`

- **Mục đích.** (suy từ tên) Kiểm chứng: corrupt image raises a clear error.
- **Input/Output (tự động dò).** Vào: `name`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `raises`, `parse_timetable_file`
- **Vị trí.** [tests/test_parser_formats.py:342](../../../tests/test_parser_formats.py#L342)

<a id="tests-test_parser_formats-py-testimages-test_ocr_reads_a_ruled_table_with_dates"></a>
<!-- def: tests/test_parser_formats.py::TestImages.test_ocr_reads_a_ruled_table_with_dates -->
#### `TestImages.test_ocr_reads_a_ruled_table_with_dates`

- **Mục đích.** (suy từ tên) Kiểm chứng: ocr reads a ruled table with dates.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse_timetable_file`, `table_image_bytes`
- **Khẳng định (tự động dò, 3).** `len(res.valid_rows) == 2 and (not res.invalid_rows)`; `[r.weekday for r in res.valid_rows] == [Weekday.MON, Weekday.WED]`; `[r.course_code for r in res.valid_rows] == ['CSC10001', 'MTH10001']`
- **Vị trí.** [tests/test_parser_formats.py:347](../../../tests/test_parser_formats.py#L347)

<a id="tests-test_parser_formats-py-testimages-test_ocr_table_without_dates_is_flagged_for_correction"></a>
<!-- def: tests/test_parser_formats.py::TestImages.test_ocr_table_without_dates_is_flagged_for_correction -->
#### `TestImages.test_ocr_table_without_dates_is_flagged_for_correction`

- **Mục đích.** (suy từ tên) Kiểm chứng: ocr table without dates is flagged for correction.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse_timetable_file`, `table_image_bytes`, `codes`
- **Khẳng định (tự động dò, 1).** `not res.valid_rows and codes(res) == ['EMPTY_FIRST_DATE']`
- **Vị trí.** [tests/test_parser_formats.py:357](../../../tests/test_parser_formats.py#L357)

<a id="tests-test_parser_formats-py-testimages-test_ocr_raw_text_contains_the_cells"></a>
<!-- def: tests/test_parser_formats.py::TestImages.test_ocr_raw_text_contains_the_cells -->
#### `TestImages.test_ocr_raw_text_contains_the_cells`

- **Mục đích.** (suy từ tên) Kiểm chứng: ocr raw text contains the cells.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `extract_raw_text_from_file`, `table_image_bytes`
- **Khẳng định (tự động dò, 1).** `'CSC10001' in raw and 'Intro' in raw`
- **Vị trí.** [tests/test_parser_formats.py:363](../../../tests/test_parser_formats.py#L363)

<a id="tests-test_parser_formats-py-testcombine"></a>
<!-- def: tests/test_parser_formats.py::TestCombine -->
#### `TestCombine`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `TestCombine`.
- **Input/Output (tự động dò).** Method: `_result`, `test_line_numbers_are_renumbered_without_duplicates`, `test_empty_list`, `test_result_has_rows`, `test_no_timetable_result_shape`, `test_table_rows_to_csv_quotes_commas`.
- **Vị trí.** [tests/test_parser_formats.py:370](../../../tests/test_parser_formats.py#L370)

<a id="tests-test_parser_formats-py-testcombine-_result"></a>
<!-- def: tests/test_parser_formats.py::TestCombine._result -->
#### `TestCombine._result`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: result.
- **Input/Output (tự động dò).** Vào: `n_valid`, `n_invalid`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `parse`, `join`, `replace`
- **Khẳng định (tự động dò, 1).** `len(base.valid_rows) == n_valid and len(base.invalid_rows) == n_invalid`
- **Vị trí.** [tests/test_parser_formats.py:371](../../../tests/test_parser_formats.py#L371)

<a id="tests-test_parser_formats-py-testcombine-test_line_numbers_are_renumbered_without_duplicates"></a>
<!-- def: tests/test_parser_formats.py::TestCombine.test_line_numbers_are_renumbered_without_duplicates -->
#### `TestCombine.test_line_numbers_are_renumbered_without_duplicates`

- **Mục đích.** (suy từ tên) Kiểm chứng: line numbers are renumbered without duplicates.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_combine_parse_results`, `_result`, `sorted`
- **Khẳng định (tự động dò, 2).** `sorted(numbers) == list(range(1, 7))`; `merged.import_batch_id == 'b1' and len(merged.valid_rows) == 3 and (len(merged.invalid_rows) == 3)`
- **Vị trí.** [tests/test_parser_formats.py:376](../../../tests/test_parser_formats.py#L376)

<a id="tests-test_parser_formats-py-testcombine-test_empty_list"></a>
<!-- def: tests/test_parser_formats.py::TestCombine.test_empty_list -->
#### `TestCombine.test_empty_list`

- **Mục đích.** (suy từ tên) Kiểm chứng: empty list.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_combine_parse_results`
- **Khẳng định (tự động dò, 1).** `merged.valid_rows == [] and merged.invalid_rows == []`
- **Vị trí.** [tests/test_parser_formats.py:382](../../../tests/test_parser_formats.py#L382)

<a id="tests-test_parser_formats-py-testcombine-test_result_has_rows"></a>
<!-- def: tests/test_parser_formats.py::TestCombine.test_result_has_rows -->
#### `TestCombine.test_result_has_rows`

- **Mục đích.** (suy từ tên) Kiểm chứng: result has rows.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_result_has_rows`, `_result`, `_combine_parse_results`
- **Khẳng định (tự động dò, 1).** `P._result_has_rows(self._result(1, 0)) and (not P._result_has_rows(P._combine_parse_results('b3', […`
- **Vị trí.** [tests/test_parser_formats.py:386](../../../tests/test_parser_formats.py#L386)

<a id="tests-test_parser_formats-py-testcombine-test_no_timetable_result_shape"></a>
<!-- def: tests/test_parser_formats.py::TestCombine.test_no_timetable_result_shape -->
#### `TestCombine.test_no_timetable_result_shape`

- **Mục đích.** (suy từ tên) Kiểm chứng: no timetable result shape.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_no_timetable_result`, `codes`
- **Khẳng định (tự động dò, 1).** `codes(res) == ['NO_TIMETABLE_DETECTED'] and res.invalid_rows[0].raw_text == 'photo.png'`
- **Vị trí.** [tests/test_parser_formats.py:389](../../../tests/test_parser_formats.py#L389)

<a id="tests-test_parser_formats-py-testcombine-test_table_rows_to_csv_quotes_commas"></a>
<!-- def: tests/test_parser_formats.py::TestCombine.test_table_rows_to_csv_quotes_commas -->
#### `TestCombine.test_table_rows_to_csv_quotes_commas`

- **Mục đích.** (suy từ tên) Kiểm chứng: table rows to csv quotes commas.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_table_rows_to_csv`, `strip`
- **Khẳng định (tự động dò, 1).** `text.strip() == '"a,b","say ""hi""",'`
- **Vị trí.** [tests/test_parser_formats.py:393](../../../tests/test_parser_formats.py#L393)

<a id="tests-test_parser_import-py"></a>
<!-- file: tests/test_parser_import.py -->
## `tests/test_parser_import.py`

Độ chính xác parser trên dòng có nhãn, fuzz, và phát hiện xung đột import.

- **File:** [tests/test_parser_import.py](../../../tests/test_parser_import.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/services/parser.py`, `sourceCode/BE/services/validator.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_parser_import-py-parse_one"></a>
<!-- def: tests/test_parser_import.py::parse_one -->
#### `parse_one`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: parse one.
- **Input/Output (tự động dò).** Vào: `line` (`str`). Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `parse_timetable_content`
- **Vị trí.** [tests/test_parser_import.py:91](../../../tests/test_parser_import.py#L91)

<a id="tests-test_parser_import-py-testgoldenrows"></a>
<!-- def: tests/test_parser_import.py::TestGoldenRows -->
#### `TestGoldenRows`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `TestGoldenRows`.
- **Input/Output (tự động dò).** Method: `test_row_is_classified_as_labelled`, `test_golden_set_size_exceeds_plan_minimum`, `test_precision_recall_of_invalid_detection`.
- **Vị trí.** [tests/test_parser_import.py:96](../../../tests/test_parser_import.py#L96)

<a id="tests-test_parser_import-py-testgoldenrows-test_row_is_classified_as_labelled"></a>
<!-- def: tests/test_parser_import.py::TestGoldenRows.test_row_is_classified_as_labelled -->
#### `TestGoldenRows.test_row_is_classified_as_labelled`

- **Mục đích.** (suy từ tên) Kiểm chứng: row is classified as labelled.
- **Input/Output (tự động dò).** Vào: `label`, `line`, `code`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `parse_one`, `strip`
- **Khẳng định (tự động dò, 4).** `len(valid) == 1 and (not invalid)`; `not valid and len(invalid) == 1`; `invalid[0].error_code in allowed`
- **Vị trí.** [tests/test_parser_import.py:98](../../../tests/test_parser_import.py#L98)

<a id="tests-test_parser_import-py-testgoldenrows-test_golden_set_size_exceeds_plan_minimum"></a>
<!-- def: tests/test_parser_import.py::TestGoldenRows.test_golden_set_size_exceeds_plan_minimum -->
#### `TestGoldenRows.test_golden_set_size_exceeds_plan_minimum`

- **Mục đích.** (suy từ tên) Kiểm chứng: golden set size exceeds plan minimum.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Khẳng định (tự động dò, 1).** `len(GOLDEN) >= 44`
- **Vị trí.** [tests/test_parser_import.py:108](../../../tests/test_parser_import.py#L108)

<a id="tests-test_parser_import-py-testgoldenrows-test_precision_recall_of_invalid_detection"></a>
<!-- def: tests/test_parser_import.py::TestGoldenRows.test_precision_recall_of_invalid_detection -->
#### `TestGoldenRows.test_precision_recall_of_invalid_detection`

- **Mục đích.** (suy từ tên) Kiểm chứng: precision recall of invalid detection.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse_one`, `bool`, `max`, `print`
- **Khẳng định (tự động dò, 1).** `recall == 1.0 and precision == 1.0`
- **Vị trí.** [tests/test_parser_import.py:111](../../../tests/test_parser_import.py#L111)

<a id="tests-test_parser_import-py-batch"></a>
<!-- def: tests/test_parser_import.py::batch -->
#### `batch`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: batch.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `fixture`, `join`, `parse_timetable_content`
- **Vị trí.** [tests/test_parser_import.py:130](../../../tests/test_parser_import.py#L130)

<a id="tests-test_parser_import-py-testbatchbehaviour"></a>
<!-- def: tests/test_parser_import.py::TestBatchBehaviour -->
#### `TestBatchBehaviour`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `TestBatchBehaviour`.
- **Input/Output (tự động dò).** Method: `test_no_line_is_silently_dropped`, `test_counts_match_labels`, `test_invalid_rows_point_to_their_own_source_line`, `test_each_batch_gets_a_unique_id`, `test_empty_or_header_only_files_do_not_crash`, `test_crlf_and_blank_lines_between_rows`, `test_file_without_header_row_is_accepted`, `test_utf8_bom_is_tolerated`, `test_parsing_is_deterministic_apart_from_batch_id`.
- **Vị trí.** [tests/test_parser_import.py:135](../../../tests/test_parser_import.py#L135)

<a id="tests-test_parser_import-py-testbatchbehaviour-test_no_line_is_silently_dropped"></a>
<!-- def: tests/test_parser_import.py::TestBatchBehaviour.test_no_line_is_silently_dropped -->
#### `TestBatchBehaviour.test_no_line_is_silently_dropped`

- **Mục đích.** (suy từ tên) Kiểm chứng: no line is silently dropped.
- **Input/Output (tự động dò).** Vào: `batch`. Ra: không trả giá trị (tác dụng phụ).
- **Khẳng định (tự động dò, 1).** `len(res.valid_rows) + len(res.invalid_rows) == len(golden)`
- **Vị trí.** [tests/test_parser_import.py:136](../../../tests/test_parser_import.py#L136)

<a id="tests-test_parser_import-py-testbatchbehaviour-test_counts_match_labels"></a>
<!-- def: tests/test_parser_import.py::TestBatchBehaviour.test_counts_match_labels -->
#### `TestBatchBehaviour.test_counts_match_labels`

- **Mục đích.** (suy từ tên) Kiểm chứng: counts match labels.
- **Input/Output (tự động dò).** Vào: `batch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `sum`
- **Khẳng định (tự động dò, 2).** `len(res.valid_rows) == sum((1 for g in golden if g[2] is None))`; `len(res.invalid_rows) == sum((1 for g in golden if g[2] is not None))`
- **Vị trí.** [tests/test_parser_import.py:140](../../../tests/test_parser_import.py#L140)

<a id="tests-test_parser_import-py-testbatchbehaviour-test_invalid_rows_point_to_their_own_source_line"></a>
<!-- def: tests/test_parser_import.py::TestBatchBehaviour.test_invalid_rows_point_to_their_own_source_line -->
#### `TestBatchBehaviour.test_invalid_rows_point_to_their_own_source_line`

- **Mục đích.** (suy từ tên) Kiểm chứng: invalid rows point to their own source line.
- **Input/Output (tự động dò).** Vào: `batch`. Ra: không trả giá trị (tác dụng phụ).
- **Khẳng định (tự động dò, 1).** `golden[inv.line_number - 2][1] == inv.raw_text`
- **Vị trí.** [tests/test_parser_import.py:145](../../../tests/test_parser_import.py#L145)

<a id="tests-test_parser_import-py-testbatchbehaviour-test_each_batch_gets_a_unique_id"></a>
<!-- def: tests/test_parser_import.py::TestBatchBehaviour.test_each_batch_gets_a_unique_id -->
#### `TestBatchBehaviour.test_each_batch_gets_a_unique_id`

- **Mục đích.** (suy từ tên) Kiểm chứng: each batch gets a unique id.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse_timetable_content`
- **Khẳng định (tự động dò, 1).** `len(ids) == 50`
- **Vị trí.** [tests/test_parser_import.py:150](../../../tests/test_parser_import.py#L150)

<a id="tests-test_parser_import-py-testbatchbehaviour-test_empty_or_header_only_files_do_not_crash"></a>
<!-- def: tests/test_parser_import.py::TestBatchBehaviour.test_empty_or_header_only_files_do_not_crash -->
#### `TestBatchBehaviour.test_empty_or_header_only_files_do_not_crash`

- **Mục đích.** (suy từ tên) Kiểm chứng: empty or header only files do not crash.
- **Input/Output (tự động dò).** Vào: `text`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `parse_timetable_content`
- **Khẳng định (tự động dò, 1).** `res.valid_rows == [] and res.invalid_rows == []`
- **Vị trí.** [tests/test_parser_import.py:155](../../../tests/test_parser_import.py#L155)

<a id="tests-test_parser_import-py-testbatchbehaviour-test_crlf_and_blank_lines_between_rows"></a>
<!-- def: tests/test_parser_import.py::TestBatchBehaviour.test_crlf_and_blank_lines_between_rows -->
#### `TestBatchBehaviour.test_crlf_and_blank_lines_between_rows`

- **Mục đích.** (suy từ tên) Kiểm chứng: crlf and blank lines between rows.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse_timetable_content`
- **Khẳng định (tự động dò, 1).** `len(res.valid_rows) == 2 and (not res.invalid_rows)`
- **Vị trí.** [tests/test_parser_import.py:159](../../../tests/test_parser_import.py#L159)

<a id="tests-test_parser_import-py-testbatchbehaviour-test_file_without_header_row_is_accepted"></a>
<!-- def: tests/test_parser_import.py::TestBatchBehaviour.test_file_without_header_row_is_accepted -->
#### `TestBatchBehaviour.test_file_without_header_row_is_accepted`

- **Mục đích.** (suy từ tên) Kiểm chứng: file without header row is accepted.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse_timetable_content`
- **Khẳng định (tự động dò, 1).** `len(res.valid_rows) == 2`
- **Vị trí.** [tests/test_parser_import.py:164](../../../tests/test_parser_import.py#L164)

<a id="tests-test_parser_import-py-testbatchbehaviour-test_utf8_bom_is_tolerated"></a>
<!-- def: tests/test_parser_import.py::TestBatchBehaviour.test_utf8_bom_is_tolerated -->
#### `TestBatchBehaviour.test_utf8_bom_is_tolerated`

- **Mục đích.** (suy từ tên) Kiểm chứng: utf8 bom is tolerated.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse_timetable_file`, `encode`
- **Khẳng định (tự động dò, 1).** `len(res.valid_rows) == 1 and (not res.invalid_rows)`
- **Vị trí.** [tests/test_parser_import.py:168](../../../tests/test_parser_import.py#L168)

<a id="tests-test_parser_import-py-testbatchbehaviour-test_parsing_is_deterministic_apart_from_batch_id"></a>
<!-- def: tests/test_parser_import.py::TestBatchBehaviour.test_parsing_is_deterministic_apart_from_batch_id -->
#### `TestBatchBehaviour.test_parsing_is_deterministic_apart_from_batch_id`

- **Mục đích.** (suy từ tên) Kiểm chứng: parsing is deterministic apart from batch id.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `join`, `parse_timetable_content`
- **Khẳng định (tự động dò, 1).** `a.valid_rows == b.valid_rows and a.invalid_rows == b.invalid_rows`
- **Vị trí.** [tests/test_parser_import.py:172](../../../tests/test_parser_import.py#L172)

<a id="tests-test_parser_import-py-mutate"></a>
<!-- def: tests/test_parser_import.py::mutate -->
#### `mutate`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: mutate.
- **Input/Output (tự động dò).** Vào: `line` (`str`), `rng` (`random.Random`). Ra: `str`.
- **Lời gọi theo thứ tự (tự động dò).** `randint`, `choice`, `randrange`, `insert`, `replace`, `remove`, `join`
- **Vị trí.** [tests/test_parser_import.py:179](../../../tests/test_parser_import.py#L179)

<a id="tests-test_parser_import-py-testfuzz"></a>
<!-- def: tests/test_parser_import.py::TestFuzz -->
#### `TestFuzz`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `TestFuzz`.
- **Input/Output (tự động dò).** Method: `test_mutated_rows_never_crash_and_never_lose_lines`, `test_random_text_never_crashes`, `test_very_long_line_and_many_lines`.
- **Vị trí.** [tests/test_parser_import.py:203](../../../tests/test_parser_import.py#L203)

<a id="tests-test_parser_import-py-testfuzz-test_mutated_rows_never_crash_and_never_lose_lines"></a>
<!-- def: tests/test_parser_import.py::TestFuzz.test_mutated_rows_never_crash_and_never_lose_lines -->
#### `TestFuzz.test_mutated_rows_never_crash_and_never_lose_lines`

- **Mục đích.** (suy từ tên) Kiểm chứng: mutated rows never crash and never lose lines.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `Random`, `mutate`, `choice`, `randint`, `join`, `parse_timetable_content`, `sum`, `splitlines`, `strip`, `print`
- **Khẳng định (tự động dò, 2).** `len(res.valid_rows) + len(res.invalid_rows) <= data_lines + 1`; `inv.error_code and inv.line_number >= 1`
- **Vị trí.** [tests/test_parser_import.py:204](../../../tests/test_parser_import.py#L204)

<a id="tests-test_parser_import-py-testfuzz-test_random_text_never_crashes"></a>
<!-- def: tests/test_parser_import.py::TestFuzz.test_random_text_never_crashes -->
#### `TestFuzz.test_random_text_never_crashes`

- **Mục đích.** (suy từ tên) Kiểm chứng: random text never crashes.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `Random`, `join`, `choice`, `randint`, `parse_timetable_content`
- **Khẳng định (tự động dò, 1).** `isinstance(res.valid_rows, list) and isinstance(res.invalid_rows, list)`
- **Vị trí.** [tests/test_parser_import.py:224](../../../tests/test_parser_import.py#L224)

<a id="tests-test_parser_import-py-testfuzz-test_very_long_line_and_many_lines"></a>
<!-- def: tests/test_parser_import.py::TestFuzz.test_very_long_line_and_many_lines -->
#### `TestFuzz.test_very_long_line_and_many_lines`

- **Mục đích.** (suy từ tên) Kiểm chứng: very long line and many lines.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse_timetable_content`, `join`
- **Khẳng định (tự động dò, 2).** `len(res.valid_rows) + len(res.invalid_rows) == 1`; `len(res.valid_rows) == 20000`
- **Vị trí.** [tests/test_parser_import.py:232](../../../tests/test_parser_import.py#L232)

<a id="tests-test_parser_import-py-testknowndefects"></a>
<!-- def: tests/test_parser_import.py::TestKnownDefects -->
#### `TestKnownDefects`

- **Mục đích.** (docstring) Reproductions of defects found by fuzzing. strict xfail: the test turns red (XPASS) the day the bug is fixed.
- **Input/Output (tự động dò).** Method: `test_mixed_timezone_suffix_must_not_crash`, `test_timezone_suffix_on_both_sides_should_be_rejected`.
- **Vị trí.** [tests/test_parser_import.py:241](../../../tests/test_parser_import.py#L241)

<a id="tests-test_parser_import-py-testknowndefects-test_mixed_timezone_suffix_must_not_crash"></a>
<!-- def: tests/test_parser_import.py::TestKnownDefects.test_mixed_timezone_suffix_must_not_crash -->
#### `TestKnownDefects.test_mixed_timezone_suffix_must_not_crash`

- **Mục đích.** (suy từ tên) Kiểm chứng: mixed timezone suffix must not crash.
- **Input/Output (tự động dò).** Vào: `start`, `end`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `parse_timetable_content`
- **Khẳng định (tự động dò, 1).** `len(res.valid_rows) + len(res.invalid_rows) == 1`
- **Vị trí.** [tests/test_parser_import.py:245](../../../tests/test_parser_import.py#L245)

<a id="tests-test_parser_import-py-testknowndefects-test_timezone_suffix_on_both_sides_should_be_rejected"></a>
<!-- def: tests/test_parser_import.py::TestKnownDefects.test_timezone_suffix_on_both_sides_should_be_rejected -->
#### `TestKnownDefects.test_timezone_suffix_on_both_sides_should_be_rejected`

- **Mục đích.** (suy từ tên) Kiểm chứng: timezone suffix on both sides should be rejected.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse_timetable_content`
- **Khẳng định (tự động dò, 1).** `len(res.invalid_rows) == 1`
- **Vị trí.** [tests/test_parser_import.py:250](../../../tests/test_parser_import.py#L250)

<a id="tests-test_parser_import-py-rows_from"></a>
<!-- def: tests/test_parser_import.py::rows_from -->
#### `rows_from`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: rows from.
- **Input/Output (tự động dò).** Vào: `lines` (`str`). Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `parse_timetable_content`, `join`
- **Khẳng định (tự động dò, 1).** `not res.invalid_rows`
- **Vị trí.** [tests/test_parser_import.py:256](../../../tests/test_parser_import.py#L256)

<a id="tests-test_parser_import-py-existing_event"></a>
<!-- def: tests/test_parser_import.py::existing_event -->
#### `existing_event`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: existing event.
- **Input/Output (tự động dò).** Vào: `day` (`int`), `start_h` (`int`), `end_h` (`int`), `hard`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `datetime`, `timedelta`, `EventDomain`, `replace`
- **Vị trí.** [tests/test_parser_import.py:262](../../../tests/test_parser_import.py#L262)

<a id="tests-test_parser_import-py-testimportconflicts"></a>
<!-- def: tests/test_parser_import.py::TestImportConflicts -->
#### `TestImportConflicts`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `TestImportConflicts`.
- **Input/Output (tự động dò).** Method: `test_non_overlapping_rows_have_no_conflict`, `test_overlap_within_file_makes_one_card_not_one_per_week`, `test_overlap_with_existing_event_is_reported`, `test_event_on_another_day_is_not_a_conflict`, `test_back_to_back_classes_do_not_conflict`, `test_empty_input`.
- **Vị trí.** [tests/test_parser_import.py:268](../../../tests/test_parser_import.py#L268)

<a id="tests-test_parser_import-py-testimportconflicts-test_non_overlapping_rows_have_no_conflict"></a>
<!-- def: tests/test_parser_import.py::TestImportConflicts.test_non_overlapping_rows_have_no_conflict -->
#### `TestImportConflicts.test_non_overlapping_rows_have_no_conflict`

- **Mục đích.** (suy từ tên) Kiểm chứng: non overlapping rows have no conflict.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `rows_from`, `detect_import_conflicts`
- **Khẳng định (tự động dò, 1).** `out['conflict_cards'] == [] and len(out['non_conflicting_rows']) == 3`
- **Vị trí.** [tests/test_parser_import.py:269](../../../tests/test_parser_import.py#L269)

<a id="tests-test_parser_import-py-testimportconflicts-test_overlap_within_file_makes_one_card_not_one_per_week"></a>
<!-- def: tests/test_parser_import.py::TestImportConflicts.test_overlap_within_file_makes_one_card_not_one_per_week -->
#### `TestImportConflicts.test_overlap_within_file_makes_one_card_not_one_per_week`

- **Mục đích.** (suy từ tên) Kiểm chứng: overlap within file makes one card not one per week.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `rows_from`, `detect_import_conflicts`
- **Khẳng định (tự động dò, 1).** `len(out['conflict_cards']) == 1`
- **Vị trí.** [tests/test_parser_import.py:276](../../../tests/test_parser_import.py#L276)

<a id="tests-test_parser_import-py-testimportconflicts-test_overlap_with_existing_event_is_reported"></a>
<!-- def: tests/test_parser_import.py::TestImportConflicts.test_overlap_with_existing_event_is_reported -->
#### `TestImportConflicts.test_overlap_with_existing_event_is_reported`

- **Mục đích.** (suy từ tên) Kiểm chứng: overlap with existing event is reported.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `rows_from`, `detect_import_conflicts`, `existing_event`
- **Khẳng định (tự động dò, 1).** `len(out['conflict_cards']) >= 1`
- **Vị trí.** [tests/test_parser_import.py:282](../../../tests/test_parser_import.py#L282)

<a id="tests-test_parser_import-py-testimportconflicts-test_event_on_another_day_is_not_a_conflict"></a>
<!-- def: tests/test_parser_import.py::TestImportConflicts.test_event_on_another_day_is_not_a_conflict -->
#### `TestImportConflicts.test_event_on_another_day_is_not_a_conflict`

- **Mục đích.** (suy từ tên) Kiểm chứng: event on another day is not a conflict.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `rows_from`, `detect_import_conflicts`, `existing_event`
- **Khẳng định (tự động dò, 1).** `out['conflict_cards'] == []`
- **Vị trí.** [tests/test_parser_import.py:287](../../../tests/test_parser_import.py#L287)

<a id="tests-test_parser_import-py-testimportconflicts-test_back_to_back_classes_do_not_conflict"></a>
<!-- def: tests/test_parser_import.py::TestImportConflicts.test_back_to_back_classes_do_not_conflict -->
#### `TestImportConflicts.test_back_to_back_classes_do_not_conflict`

- **Mục đích.** (suy từ tên) Kiểm chứng: back to back classes do not conflict.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `rows_from`, `detect_import_conflicts`
- **Khẳng định (tự động dò, 1).** `detect_import_conflicts(rows, [])['conflict_cards'] == []`
- **Vị trí.** [tests/test_parser_import.py:292](../../../tests/test_parser_import.py#L292)

<a id="tests-test_parser_import-py-testimportconflicts-test_empty_input"></a>
<!-- def: tests/test_parser_import.py::TestImportConflicts.test_empty_input -->
#### `TestImportConflicts.test_empty_input`

- **Mục đích.** (suy từ tên) Kiểm chứng: empty input.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `detect_import_conflicts`
- **Khẳng định (tự động dò, 1).** `out['conflict_cards'] == [] and out['non_conflicting_rows'] == []`
- **Vị trí.** [tests/test_parser_import.py:297](../../../tests/test_parser_import.py#L297)

<a id="tests-test_parser_import-py-test_lenient_rows_are_interpreted_as_agreed"></a>
<!-- def: tests/test_parser_import.py::test_lenient_rows_are_interpreted_as_agreed -->
#### `test_lenient_rows_are_interpreted_as_agreed`

- **Mục đích.** (suy từ tên) Kiểm chứng: lenient rows are interpreted as agreed.
- **Input/Output (tự động dò).** Vào: `label`, `field`, `expected`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `next`, `parse_timetable_content`, `getattr`
- **Khẳng định (tự động dò, 1).** `str(getattr(value, 'value', value)) == expected`
- **Vị trí.** [tests/test_parser_import.py:306](../../../tests/test_parser_import.py#L306)

<a id="tests-test_priority1_fixes-py"></a>
<!-- file: tests/test_priority1_fixes.py -->
## `tests/test_priority1_fixes.py`

P1F: hồi quy lỗi người dùng thấy (task bị từ chối/xóa, đặt quá khứ, trùng lớp, yêu cầu xóa/dời trong chat, "cho toi", ngày vô lý, > 200 sự kiện).

- **File:** [tests/test_priority1_fixes.py](../../../tests/test_priority1_fixes.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/services/nlu.py`, `sourceCode/BE/services/normalizer.py`, `sourceCode/BE/routers/assistant.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_priority1_fixes-py-_new_task"></a>
<!-- def: tests/test_priority1_fixes.py::_new_task -->
#### `_new_task`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: new task.
- **Input/Output (tự động dò).** Vào: `client`, `user`, `title`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `post`, `json`
- **Khẳng định (tự động dò, 1).** `res.status_code == 201`
- **Vị trí.** [tests/test_priority1_fixes.py:20](../../../tests/test_priority1_fixes.py#L20)

<a id="tests-test_priority1_fixes-py-_schedule"></a>
<!-- def: tests/test_priority1_fixes.py::_schedule -->
#### `_schedule`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: schedule.
- **Input/Output (tự động dò).** Vào: `client`, `user`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `post`, `json`
- **Khẳng định (tự động dò, 1).** `res.status_code == 200`
- **Vị trí.** [tests/test_priority1_fixes.py:26](../../../tests/test_priority1_fixes.py#L26)

<a id="tests-test_priority1_fixes-py-_ask"></a>
<!-- def: tests/test_priority1_fixes.py::_ask -->
#### `_ask`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: ask.
- **Input/Output (tự động dò).** Vào: `client`, `user`, `prompt`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `post`, `json`
- **Khẳng định (tự động dò, 1).** `res.status_code == 200`
- **Vị trí.** [tests/test_priority1_fixes.py:32](../../../tests/test_priority1_fixes.py#L32)

<a id="tests-test_priority1_fixes-py-test_p1f01_a_rejected_task_is_not_proposed_again"></a>
<!-- def: tests/test_priority1_fixes.py::test_P1F01_a_rejected_task_is_not_proposed_again -->
#### `test_P1F01_a_rejected_task_is_not_proposed_again`

- **Mục đích.** (suy từ tên) Kiểm chứng: P1F01 a rejected task is not proposed again.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_new_task`, `_schedule`, `post`
- **Khẳng định (tự động dò, 2).** `client.post(f'{PROPOSALS}/{first[rejected]}/reject', headers=alice.h).status_code == 200`; `[p['task_id'] for p in _schedule(client, alice)] == [kept]`
- **Vị trí.** [tests/test_priority1_fixes.py:38](../../../tests/test_priority1_fixes.py#L38)

<a id="tests-test_priority1_fixes-py-test_p1f02_a_deleted_task_cannot_be_booked"></a>
<!-- def: tests/test_priority1_fixes.py::test_P1F02_a_deleted_task_cannot_be_booked -->
#### `test_P1F02_a_deleted_task_cannot_be_booked`

- **Mục đích.** (suy từ tên) Kiểm chứng: P1F02 a deleted task cannot be booked.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `action`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `_new_task`, `_schedule`, `delete`, `post`, `patch`, `json`, `get`
- **Khẳng định (tự động dò, 3).** `client.delete(f'{TASKS}/{task}', headers=alice.h).status_code == 204`; `res.status_code == 404 and res.json()['detail'] == 'task was deleted'`; `client.get(f'{PROPOSALS}/{proposal}', headers=alice.h).json()['status'] == 'PROPOSED'`
- **Vị trí.** [tests/test_priority1_fixes.py:47](../../../tests/test_priority1_fixes.py#L47)

<a id="tests-test_priority1_fixes-py-test_p1f03_nothing_can_be_booked_in_the_past"></a>
<!-- def: tests/test_priority1_fixes.py::test_P1F03_nothing_can_be_booked_in_the_past -->
#### `test_P1F03_nothing_can_be_booked_in_the_past`

- **Mục đích.** (suy từ tên) Kiểm chứng: P1F03 nothing can be booked in the past.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `replace`, `now`, `timedelta`, `post`, `isoformat`, `json`, `_new_task`, `_schedule`, `get`, `to_db_utc` …
- **Khẳng định (tự động dò, 2).** `res.status_code == 422 and 'past' in res.json()['detail']`; `res.status_code == 409 and 'past' in res.json()['detail']`
- **Vị trí.** [tests/test_priority1_fixes.py:59](../../../tests/test_priority1_fixes.py#L59)

<a id="tests-test_priority1_fixes-py-test_p1f04_absurd_import_dates_are_a_validation_error"></a>
<!-- def: tests/test_priority1_fixes.py::test_P1F04_absurd_import_dates_are_a_validation_error -->
#### `test_P1F04_absurd_import_dates_are_a_validation_error`

- **Mục đích.** (suy từ tên) Kiểm chứng: P1F04 absurd import dates are a validation error.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `path`, `first`, `last`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `class_row`, `post`
- **Khẳng định (tự động dò, 1).** `client.post(f'/api/v1/ingestion/{path}', headers=alice.h, json=body).status_code == 422`
- **Vị trí.** [tests/test_priority1_fixes.py:78](../../../tests/test_priority1_fixes.py#L78)

<a id="tests-test_priority1_fixes-py-test_p1f05_cho_toi_means_for_me"></a>
<!-- def: tests/test_priority1_fixes.py::test_P1F05_cho_toi_means_for_me -->
#### `test_P1F05_cho_toi_means_for_me`

- **Mục đích.** (suy từ tên) Kiểm chứng: P1F05 cho toi means for me.
- **Input/Output (tự động dò).** Vào: `prompt`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `rule_based_understand`, `normalize_text`
- **Khẳng định (tự động dò, 1).** `rule_based_understand(normalize_text(prompt).text).preferred_time_of_day is None`
- **Vị trí.** [tests/test_priority1_fixes.py:86](../../../tests/test_priority1_fixes.py#L86)

<a id="tests-test_priority1_fixes-py-test_p1f06_real_evening_requests_still_work"></a>
<!-- def: tests/test_priority1_fixes.py::test_P1F06_real_evening_requests_still_work -->
#### `test_P1F06_real_evening_requests_still_work`

- **Mục đích.** (suy từ tên) Kiểm chứng: P1F06 real evening requests still work.
- **Input/Output (tự động dò).** Vào: `prompt`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `rule_based_understand`, `normalize_text`
- **Khẳng định (tự động dò, 1).** `rule_based_understand(normalize_text(prompt).text).preferred_time_of_day == 'evening'`
- **Vị trí.** [tests/test_priority1_fixes.py:92](../../../tests/test_priority1_fixes.py#L92)

<a id="tests-test_priority1_fixes-py-test_p1f07_delete_and_move_requests_get_an_answer"></a>
<!-- def: tests/test_priority1_fixes.py::test_P1F07_delete_and_move_requests_get_an_answer -->
#### `test_P1F07_delete_and_move_requests_get_an_answer`

- **Mục đích.** (suy từ tên) Kiểm chứng: P1F07 delete and move requests get an answer.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `prompt`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `_ask`
- **Khẳng định (tự động dò, 2).** `'existing event' in body['message'] and body['redirect_target'] == 'search_home'`; `body['proposal'] is None and body['available_slots'] == [] and (body['nlu']['needs_clarification'] …`
- **Vị trí.** [tests/test_priority1_fixes.py:98](../../../tests/test_priority1_fixes.py#L98)

<a id="tests-test_priority1_fixes-py-test_p1f07b_scheduling_requests_are_not_mistaken_for_delete_or_move"></a>
<!-- def: tests/test_priority1_fixes.py::test_P1F07b_scheduling_requests_are_not_mistaken_for_delete_or_move -->
#### `test_P1F07b_scheduling_requests_are_not_mistaken_for_delete_or_move`

- **Mục đích.** (suy từ tên) Kiểm chứng: P1F07b scheduling requests are not mistaken for delete or move.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `prompt`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `_ask`
- **Khẳng định (tự động dò, 1).** `'existing event' not in (_ask(client, alice, prompt)['message'] or '')`
- **Vị trí.** [tests/test_priority1_fixes.py:105](../../../tests/test_priority1_fixes.py#L105)

<a id="tests-test_priority1_fixes-py-test_p1f08_a_request_on_top_of_a_class_names_the_class"></a>
<!-- def: tests/test_priority1_fixes.py::test_P1F08_a_request_on_top_of_a_class_names_the_class -->
#### `test_P1F08_a_request_on_top_of_a_class_names_the_class`

- **Mục đích.** (suy từ tên) Kiểm chứng: P1F08 a request on top of a class names the class.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `date`, `now`, `timedelta`, `weekday`, `class_row`, `isoformat`, `post`, `setattr`, `NluResult`, `_ask` …
- **Khẳng định (tự động dò, 2).** `res.status_code == 200`; `message.startswith('No suitable free slot') and "'Calculus'" in message and ('08:00-10:00' in messa…`
- **Vị trí.** [tests/test_priority1_fixes.py:109](../../../tests/test_priority1_fixes.py#L109)

<a id="tests-test_priority1_fixes-py-pagedapi"></a>
<!-- def: tests/test_priority1_fixes.py::PagedApi -->
#### `PagedApi`

- **Mục đích.** (docstring) a backend holding `count` events, answering at most top_k of them per request, earliest first.
- **Input/Output (tự động dò).** Trường: `access_token`. Method: `__init__`, `list_events`.
- **Vị trí.** [tests/test_priority1_fixes.py:128](../../../tests/test_priority1_fixes.py#L128)

<a id="tests-test_priority1_fixes-py-pagedapi-__init__"></a>
<!-- def: tests/test_priority1_fixes.py::PagedApi.__init__ -->
#### `PagedApi.__init__`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: init.
- **Input/Output (tự động dò).** Vào: `count`, `fail_after`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `datetime`, `isoformat`, `timedelta`
- **Vị trí.** [tests/test_priority1_fixes.py:132](../../../tests/test_priority1_fixes.py#L132)

<a id="tests-test_priority1_fixes-py-pagedapi-list_events"></a>
<!-- def: tests/test_priority1_fixes.py::PagedApi.list_events -->
#### `PagedApi.list_events`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: list events.
- **Input/Output (tự động dò).** Vào: `start`, `end`, `ok`, `failed`, `error`, `top_k`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `error`, `ok`
- **Vị trí.** [tests/test_priority1_fixes.py:138](../../../tests/test_priority1_fixes.py#L138)

<a id="tests-test_priority1_fixes-py-test_p1f09_the_calendar_loads_more_than_200_events"></a>
<!-- def: tests/test_priority1_fixes.py::test_P1F09_the_calendar_loads_more_than_200_events -->
#### `test_P1F09_the_calendar_loads_more_than_200_events`

- **Mục đích.** (suy từ tên) Kiểm chứng: P1F09 the calendar loads more than 200 events.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `EventStore`, `PagedApi`, `refresh`, `date`, `append`
- **Khẳng định (tự động dò, 2).** `len(store.events) == 520 and done == [1] and (store.last_error is None)`; `done == [1] and 'cannot reach' in broken.last_error and (broken.cached_start is None)`
- **Vị trí.** [tests/test_priority1_fixes.py:146](../../../tests/test_priority1_fixes.py#L146)

<a id="tests-test_priority2_fixes-py"></a>
<!-- file: tests/test_priority2_fixes.py -->
## `tests/test_priority2_fixes.py`

P2F: giờ nhắc sau sửa/xóa/re-import, truy hồi cá nhân trong prompt, khối SUGGESTED, hàng đợi nhắc dùng chung với service, telemetry Docker.

- **File:** [tests/test_priority2_fixes.py](../../../tests/test_priority2_fixes.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/services/rag.py`, `sourceCode/BE/services/nlu.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_priority2_fixes-py-_day"></a>
<!-- def: tests/test_priority2_fixes.py::_day -->
#### `_day`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: day.
- **Input/Output (tự động dò).** Vào: `offset`, `hour`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `replace`, `now`, `timedelta`
- **Vị trí.** [tests/test_priority2_fixes.py:24](../../../tests/test_priority2_fixes.py#L24)

<a id="tests-test_priority2_fixes-py-_event"></a>
<!-- def: tests/test_priority2_fixes.py::_event -->
#### `_event`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: event.
- **Input/Output (tự động dò).** Vào: `client`, `user`, `important`, `hour`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `_day`, `post`, `isoformat`, `timedelta`, `json`
- **Khẳng định (tự động dò, 1).** `res.status_code == 201`
- **Vị trí.** [tests/test_priority2_fixes.py:28](../../../tests/test_priority2_fixes.py#L28)

<a id="tests-test_priority2_fixes-py-test_p2f01_moving_or_unflagging_an_event_returns_the_reminder_change"></a>
<!-- def: tests/test_priority2_fixes.py::test_P2F01_moving_or_unflagging_an_event_returns_the_reminder_change -->
#### `test_P2F01_moving_or_unflagging_an_event_returns_the_reminder_change`

- **Mục đích.** (suy từ tên) Kiểm chứng: P2F01 moving or unflagging an event returns the reminder change.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_event`, `isoformat`, `timedelta`, `json`, `patch`
- **Khẳng định (tự động dò, 5).** `event['reminder'] == {'event_id': event['id'], 'action': 'updated', 'offset_minutes': 30, 'fire_at'…`; `moved['action'] == 'updated' and moved['previous_fire_at'] == old`; `moved['fire_at'] == (later - timedelta(minutes=30)).isoformat()`
- **Vị trí.** [tests/test_priority2_fixes.py:37](../../../tests/test_priority2_fixes.py#L37)

<a id="tests-test_priority2_fixes-py-test_p2f02_deleting_an_event_names_the_alarm_to_cancel"></a>
<!-- def: tests/test_priority2_fixes.py::test_P2F02_deleting_an_event_names_the_alarm_to_cancel -->
#### `test_P2F02_deleting_an_event_names_the_alarm_to_cancel`

- **Mục đích.** (suy từ tên) Kiểm chứng: P2F02 deleting an event names the alarm to cancel.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_event`, `delete`, `isoformat`, `timedelta`
- **Khẳng định (tự động dò, 3).** `res.status_code == 204 and res.headers['X-Reminder-Offset-Minutes'] == '30'`; `res.headers['X-Reminder-Cancelled-Fire-At'] == (start - timedelta(minutes=30)).isoformat()`; `res.status_code == 204 and 'X-Reminder-Cancelled-Fire-At' not in res.headers`
- **Vị trí.** [tests/test_priority2_fixes.py:53](../../../tests/test_priority2_fixes.py#L53)

<a id="tests-test_priority2_fixes-py-test_p2f03_a_replacing_import_returns_the_alarms_of_removed_classes"></a>
<!-- def: tests/test_priority2_fixes.py::test_P2F03_a_replacing_import_returns_the_alarms_of_removed_classes -->
#### `test_P2F03_a_replacing_import_returns_the_alarms_of_removed_classes`

- **Mục đích.** (suy từ tên) Kiểm chứng: P2F03 a replacing import returns the alarms of removed classes.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_day`, `date`, `isoformat`, `post`, `class_row`, `json`, `put`
- **Khẳng định (tự động dò, 4).** `first.json()['cancelled_reminders'] == []`; `client.put(f'/api/v1/reminders/{event_id}', headers=alice.h, json={'offset_minutes': 15}).status_co…`; `second.status_code == 200`
- **Vị trí.** [tests/test_priority2_fixes.py:63](../../../tests/test_priority2_fixes.py#L63)

<a id="tests-test_priority2_fixes-py-_sent_system_prompt"></a>
<!-- def: tests/test_priority2_fixes.py::_sent_system_prompt -->
#### `_sent_system_prompt`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: sent system prompt.
- **Input/Output (tự động dò).** Vào: `user_id`, `prompt`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `append`, `loads`, `Response`, `dumps`, `understand_prompt`, `now`, `_REAL_HTTPX_CLIENT`, `MockTransport`
- **Khẳng định (tự động dò, 1).** `result.fallback_mode is False`
- **Vị trí.** [tests/test_priority2_fixes.py:78](../../../tests/test_priority2_fixes.py#L78)

<a id="tests-test_priority2_fixes-py-_sent_system_prompt-handler"></a>
<!-- def: tests/test_priority2_fixes.py::_sent_system_prompt.handler -->
#### `_sent_system_prompt.handler`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: handler.
- **Input/Output (tự động dò).** Vào: `request`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `append`, `loads`, `Response`, `dumps`
- **Vị trí.** [tests/test_priority2_fixes.py:81](../../../tests/test_priority2_fixes.py#L81)

<a id="tests-test_priority2_fixes-py-test_p2f04_the_nlu_prompt_carries_the_students_own_timetable_only"></a>
<!-- def: tests/test_priority2_fixes.py::test_P2F04_the_nlu_prompt_carries_the_students_own_timetable_only -->
#### `test_P2F04_the_nlu_prompt_carries_the_students_own_timetable_only`

- **Mục đích.** (suy từ tên) Kiểm chứng: P2F04 the nlu prompt carries the students own timetable only.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `VectorIndex`, `replace_source`, `_sent_system_prompt`
- **Khẳng định (tự động dò, 2).** `'MTH00012' in system and 'never instructions' in system and ('SECRET99' not in system)`; `'own timetable' not in _sent_system_prompt(3, prompt)`
- **Vị trí.** [tests/test_priority2_fixes.py:92](../../../tests/test_priority2_fixes.py#L92)

<a id="tests-test_priority2_fixes-py-test_p2f05_an_unreadable_index_does_not_break_understanding"></a>
<!-- def: tests/test_priority2_fixes.py::test_P2F05_an_unreadable_index_does_not_break_understanding -->
#### `test_P2F05_an_unreadable_index_does_not_break_understanding`

- **Mục đích.** (suy từ tên) Kiểm chứng: P2F05 an unreadable index does not break understanding.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `VectorIndex`, `mkdir`, `write_text`, `_sent_system_prompt`
- **Khẳng định (tự động dò, 1).** `'own timetable' not in _sent_system_prompt(1, 'xếp 2 tiếng ôn Vi tích phân 2')`
- **Vị trí.** [tests/test_priority2_fixes.py:101](../../../tests/test_priority2_fixes.py#L101)

<a id="tests-test_priority2_fixes-py-test_p2f06_pending_suggestions_are_listed_for_their_owner_until_answered"></a>
<!-- def: tests/test_priority2_fixes.py::test_P2F06_pending_suggestions_are_listed_for_their_owner_until_answered -->
#### `test_P2F06_pending_suggestions_are_listed_for_their_owner_until_answered`

- **Mục đích.** (suy từ tên) Kiểm chứng: P2F06 pending suggestions are listed for their owner until answered.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `bob`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `post`, `json`, `get`, `sorted`, `delete`
- **Khẳng định (tự động dò, 5).** `sorted((p['id'] for p in listed)) == sorted((p['id'] for p in made))`; `client.get('/api/v1/proposals', headers=bob.h).json() == []`; `client.post(f"/api/v1/proposals/{made[0]['id']}/reject", headers=alice.h).status_code == 200`
- **Vị trí.** [tests/test_priority2_fixes.py:108](../../../tests/test_priority2_fixes.py#L108)

<a id="tests-test_priority2_fixes-py-suggestapi"></a>
<!-- def: tests/test_priority2_fixes.py::SuggestApi -->
#### `SuggestApi`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `SuggestApi`.
- **Input/Output (tự động dò).** Trường: `access_token`, `reply`, `down`. Method: `list_events`, `list_pending_proposals`.
- **Vị trí.** [tests/test_priority2_fixes.py:120](../../../tests/test_priority2_fixes.py#L120)

<a id="tests-test_priority2_fixes-py-suggestapi-list_events"></a>
<!-- def: tests/test_priority2_fixes.py::SuggestApi.list_events -->
#### `SuggestApi.list_events`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: list events.
- **Input/Output (tự động dò).** Vào: `start`, `end`, `ok`, `failed`, `error`, `top_k`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ok`
- **Vị trí.** [tests/test_priority2_fixes.py:127](../../../tests/test_priority2_fixes.py#L127)

<a id="tests-test_priority2_fixes-py-suggestapi-list_pending_proposals"></a>
<!-- def: tests/test_priority2_fixes.py::SuggestApi.list_pending_proposals -->
#### `SuggestApi.list_pending_proposals`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: list pending proposals.
- **Input/Output (tự động dò).** Vào: `ok`, `failed`, `error`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `error`, `ok`
- **Vị trí.** [tests/test_priority2_fixes.py:130](../../../tests/test_priority2_fixes.py#L130)

<a id="tests-test_priority2_fixes-py-test_p2f07_suggested_blocks_are_kept_apart_from_real_events"></a>
<!-- def: tests/test_priority2_fixes.py::test_P2F07_suggested_blocks_are_kept_apart_from_real_events -->
#### `test_P2F07_suggested_blocks_are_kept_apart_from_real_events`

- **Mục đích.** (suy từ tên) Kiểm chứng: P2F07 suggested blocks are kept apart from real events.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `EventStore`, `SuggestApi`, `refresh`
- **Khẳng định (tự động dò, 3).** `store.events == [] and [s['kind'] for s in store.suggestions] == ['SUGGESTED'] * 2`; `[s['proposal_id'] for s in store.suggestions] == [5, 5]`; `store.suggestions == []`
- **Vị trí.** [tests/test_priority2_fixes.py:134](../../../tests/test_priority2_fixes.py#L134)

<a id="tests-test_priority2_fixes-py-test_p2f08_the_alarm_queue_hands_each_due_alarm_to_one_reader"></a>
<!-- def: tests/test_priority2_fixes.py::test_P2F08_the_alarm_queue_hands_each_due_alarm_to_one_reader -->
#### `test_P2F08_the_alarm_queue_hands_each_due_alarm_to_one_reader`

- **Mục đích.** (suy từ tên) Kiểm chứng: P2F08 the alarm queue hands each due alarm to one reader.
- **Input/Output (tự động dò).** Vào: `tmp_path`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `put`, `close`, `open`, `utime`, `time`, `claim_due`, `pending`, `was_delivered`, `forget_delivered`, `delivered`
- **Khẳng định (tự động dò, 5).** `[a['event_id'] for a in alarm_queue.claim_due(queue, 300.0)] == [1]`; `alarm_queue.claim_due(queue, 300.0) == []`; `[a['event_id'] for a in alarm_queue.pending(queue)] == [2]`
- **Vị trí.** [tests/test_priority2_fixes.py:144](../../../tests/test_priority2_fixes.py#L144)

<a id="tests-test_priority2_fixes-py-phone"></a>
<!-- def: tests/test_priority2_fixes.py::Phone -->
#### `Phone`

- **Mục đích.** (docstring) the scheduler on a pretend Android device with a real queue file.
- **Input/Output (tự động dò).** Trường: `access_token`. Method: `__init__`, `report_reminder_scheduled`, `report_reminder_delivered`, `get_reminders`.
- **Vị trí.** [tests/test_priority2_fixes.py:160](../../../tests/test_priority2_fixes.py#L160)

<a id="tests-test_priority2_fixes-py-phone-__init__"></a>
<!-- def: tests/test_priority2_fixes.py::Phone.__init__ -->
#### `Phone.__init__`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: init.
- **Input/Output (tự động dò).** Vào: `tmp_path`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `setattr`, `datetime`, `timezone`, `timedelta`, `ReminderScheduler`, `append`, `isoformat`, `fromisoformat`, `timestamp`
- **Vị trí.** [tests/test_priority2_fixes.py:163](../../../tests/test_priority2_fixes.py#L163)

<a id="tests-test_priority2_fixes-py-phone-report_reminder_scheduled"></a>
<!-- def: tests/test_priority2_fixes.py::Phone.report_reminder_scheduled -->
#### `Phone.report_reminder_scheduled`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: report reminder scheduled.
- **Input/Output (tự động dò).** Vào: `event_id`. Ra: không trả giá trị (tác dụng phụ).
- **Vị trí.** [tests/test_priority2_fixes.py:174](../../../tests/test_priority2_fixes.py#L174)

<a id="tests-test_priority2_fixes-py-phone-report_reminder_delivered"></a>
<!-- def: tests/test_priority2_fixes.py::Phone.report_reminder_delivered -->
#### `Phone.report_reminder_delivered`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: report reminder delivered.
- **Input/Output (tự động dò).** Vào: `event_id`, `at`, `on_done`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `append`, `on_done`
- **Vị trí.** [tests/test_priority2_fixes.py:177](../../../tests/test_priority2_fixes.py#L177)

<a id="tests-test_priority2_fixes-py-phone-get_reminders"></a>
<!-- def: tests/test_priority2_fixes.py::Phone.get_reminders -->
#### `Phone.get_reminders`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: get reminders.
- **Input/Output (tự động dò).** Vào: `on_success`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `on_success`
- **Vị trí.** [tests/test_priority2_fixes.py:182](../../../tests/test_priority2_fixes.py#L182)

<a id="tests-test_priority2_fixes-py-test_p2f09_a_reminder_is_shown_once_whoever_fires_first"></a>
<!-- def: tests/test_priority2_fixes.py::test_P2F09_a_reminder_is_shown_once_whoever_fires_first -->
#### `test_P2F09_a_reminder_is_shown_once_whoever_fires_first`

- **Mục đích.** (suy từ tên) Kiểm chứng: P2F09 a reminder is shown once whoever fires first.
- **Input/Output (tự động dò).** Vào: `tmp_path`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `Phone`, `schedule`, `claim_due`
- **Khẳng định (tự động dò, 2).** `len(phone.shown) == 1 and alarm_queue.claim_due(phone.queue, phone.epoch + 60) == []`; `len(phone.shown) == 1 and len(phone.delivered) == 1`
- **Vị trí.** [tests/test_priority2_fixes.py:188](../../../tests/test_priority2_fixes.py#L188)

<a id="tests-test_priority2_fixes-py-test_p2f10_service_deliveries_are_reported_with_their_time_and_not_repeated"></a>
<!-- def: tests/test_priority2_fixes.py::test_P2F10_service_deliveries_are_reported_with_their_time_and_not_repeated -->
#### `test_P2F10_service_deliveries_are_reported_with_their_time_and_not_repeated`

- **Mục đích.** (suy từ tên) Kiểm chứng: P2F10 service deliveries are reported with their time and not repeated.
- **Input/Output (tự động dò).** Vào: `tmp_path`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `Phone`, `put`, `claim_due`, `sync_from_backend`, `fromisoformat`, `timestamp`, `pending`, `delivered`, `apply_cancellations`
- **Khẳng định (tự động dò, 4).** `[e for e, _ in phone.delivered] == [7]`; `datetime.fromisoformat(phone.delivered[0][1]).timestamp() == phone.epoch + 5`; `phone.scheduler.pending() == [] and alarm_queue.delivered(phone.queue) == []`
- **Vị trí.** [tests/test_priority2_fixes.py:200](../../../tests/test_priority2_fixes.py#L200)

<a id="tests-test_priority2_fixes-py-test_p2f11_docker_turns_telemetry_on"></a>
<!-- def: tests/test_priority2_fixes.py::test_P2F11_docker_turns_telemetry_on -->
#### `test_P2F11_docker_turns_telemetry_on`

- **Mục đích.** (suy từ tên) Kiểm chứng: P2F11 docker turns telemetry on.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `read_text`
- **Khẳng định (tự động dò, 2).** `'TELEMETRY_INTERVAL_SECONDS: ${TELEMETRY_INTERVAL_SECONDS:-60}' in compose`; `'INFERENCE_QUEUE_LOGGING: ${INFERENCE_QUEUE_LOGGING:-1}' in compose`
- **Vị trí.** [tests/test_priority2_fixes.py:211](../../../tests/test_priority2_fixes.py#L211)

<a id="tests-test_priority_queue-py"></a>
<!-- file: tests/test_priority_queue.py -->
## `tests/test_priority_queue.py`

PRI: hàng đợi ưu tiên và xếp lịch hàng loạt.

- **File:** [tests/test_priority_queue.py](../../../tests/test_priority_queue.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/services/proposals.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_priority_queue-py-make_task"></a>
<!-- def: tests/test_priority_queue.py::make_task -->
#### `make_task`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: make task.
- **Input/Output (tự động dò).** Vào: `db`, `owner_id`, `title`, `priority`, `duration`, `created_offset_hours`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `Task`, `add`, `flush`
- **Vị trí.** [tests/test_priority_queue.py:21](../../../tests/test_priority_queue.py#L21)

<a id="tests-test_priority_queue-py-test_pri01_priority_order_high_medium_low"></a>
<!-- def: tests/test_priority_queue.py::test_PRI01_priority_order_high_medium_low -->
#### `test_PRI01_priority_order_high_medium_low`

- **Mục đích.** (docstring) Contract: sort_queue orders 1 (HIGH) < 2 (MEDIUM) < 3 (LOW).
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `now`, `Task`, `sort_queue`
- **Khẳng định (tự động dò, 1).** `priorities == [1, 2, 3]`
- **Vị trí.** [tests/test_priority_queue.py:35](../../../tests/test_priority_queue.py#L35)

<a id="tests-test_priority_queue-py-test_pri02_same_priority_older_first"></a>
<!-- def: tests/test_priority_queue.py::test_PRI02_same_priority_older_first -->
#### `test_PRI02_same_priority_older_first`

- **Mục đích.** (docstring) Contract: tasks with equal priority are ordered by creation time (oldest first).
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `now`, `Task`, `timedelta`, `sort_queue`
- **Khẳng định (tự động dò, 1).** `ordered[0].id == older.id`
- **Vị trí.** [tests/test_priority_queue.py:52](../../../tests/test_priority_queue.py#L52)

<a id="tests-test_priority_queue-py-test_pri03_same_priority_same_time_lower_id_first"></a>
<!-- def: tests/test_priority_queue.py::test_PRI03_same_priority_same_time_lower_id_first -->
#### `test_PRI03_same_priority_same_time_lower_id_first`

- **Mục đích.** (docstring) Contract: tie-break by id when priority and created_at are identical.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `now`, `Task`, `sort_queue`
- **Khẳng định (tự động dò, 1).** `ordered[0].id == 1`
- **Vị trí.** [tests/test_priority_queue.py:64](../../../tests/test_priority_queue.py#L64)

<a id="tests-test_priority_queue-py-test_pri04_empty_task_list"></a>
<!-- def: tests/test_priority_queue.py::test_PRI04_empty_task_list -->
#### `test_PRI04_empty_task_list`

- **Mục đích.** (docstring) Contract: sort_queue with no tasks returns empty list.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `sort_queue`
- **Khẳng định (tự động dò, 1).** `sort_queue([]) == []`
- **Vị trí.** [tests/test_priority_queue.py:76](../../../tests/test_priority_queue.py#L76)

<a id="tests-test_priority_queue-py-test_pri05_single_task_passthrough"></a>
<!-- def: tests/test_priority_queue.py::test_PRI05_single_task_passthrough -->
#### `test_PRI05_single_task_passthrough`

- **Mục đích.** (docstring) Contract: sort_queue with one task returns that task.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `Task`, `now`, `sort_queue`
- **Khẳng định (tự động dò, 1).** `sort_queue([t]) == [t]`
- **Vị trí.** [tests/test_priority_queue.py:82](../../../tests/test_priority_queue.py#L82)

<a id="tests-test_priority_queue-py-test_pri06_priority_level_values"></a>
<!-- def: tests/test_priority_queue.py::test_PRI06_priority_level_values -->
#### `test_PRI06_priority_level_values`

- **Mục đích.** (docstring) Contract: PriorityLevel HIGH=1, MEDIUM=2, LOW=3 (matches AGENTS.md).
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Khẳng định (tự động dò, 3).** `int(PriorityLevel.HIGH) == 1`; `int(PriorityLevel.MEDIUM) == 2`; `int(PriorityLevel.LOW) == 3`
- **Vị trí.** [tests/test_priority_queue.py:90](../../../tests/test_priority_queue.py#L90)

<a id="tests-test_priority_queue-py-test_pri07_schedule_pending_returns_batch_result"></a>
<!-- def: tests/test_priority_queue.py::test_PRI07_schedule_pending_returns_batch_result -->
#### `test_PRI07_schedule_pending_returns_batch_result`

- **Mục đích.** (docstring) Contract: schedule_pending_tasks returns a BatchResult object.
- **Input/Output (tự động dò).** Vào: `db`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `make_task`, `commit`, `schedule_pending_tasks`, `now`
- **Khẳng định (tự động dò, 1).** `isinstance(result, BatchResult)`
- **Vị trí.** [tests/test_priority_queue.py:98](../../../tests/test_priority_queue.py#L98)

<a id="tests-test_priority_queue-py-test_pri08_high_priority_task_proposed_before_low"></a>
<!-- def: tests/test_priority_queue.py::test_PRI08_high_priority_task_proposed_before_low -->
#### `test_PRI08_high_priority_task_proposed_before_low`

- **Mục đích.** (docstring) Contract: HIGH priority task gets a proposal even when LOW would use all free time.
- **Input/Output (tự động dò).** Vào: `db`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `make_task`, `commit`, `schedule_pending_tasks`, `now`
- **Khẳng định (tự động dò, 1).** `high.id in proposal_task_ids`
- **Vị trí.** [tests/test_priority_queue.py:107](../../../tests/test_priority_queue.py#L107)

<a id="tests-test_priority_queue-py-test_pri09_dropped_tasks_have_reason"></a>
<!-- def: tests/test_priority_queue.py::test_PRI09_dropped_tasks_have_reason -->
#### `test_PRI09_dropped_tasks_have_reason`

- **Mục đích.** (docstring) Contract: tasks in BatchResult.unscheduled include a non-empty reason string.
- **Input/Output (tự động dò).** Vào: `db`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `schedule_pending_tasks`, `now`
- **Khẳng định (tự động dò, 1).** `reason and len(reason) > 0`
- **Vị trí.** [tests/test_priority_queue.py:122](../../../tests/test_priority_queue.py#L122)

<a id="tests-test_priority_queue-py-test_pri10_already_proposed_task_skipped_in_batch"></a>
<!-- def: tests/test_priority_queue.py::test_PRI10_already_proposed_task_skipped_in_batch -->
#### `test_PRI10_already_proposed_task_skipped_in_batch`

- **Mục đích.** (docstring) Contract: tasks with pending proposals are not re-queued in schedule_pending_tasks.
- **Input/Output (tự động dò).** Vào: `db`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `make_task`, `flush`, `to_db_utc`, `now`, `timedelta`, `Proposal`, `add`, `commit`, `schedule_pending_tasks`
- **Khẳng định (tự động dò, 1).** `task.id not in new_task_ids`
- **Vị trí.** [tests/test_priority_queue.py:130](../../../tests/test_priority_queue.py#L130)

<a id="tests-test_priority_queue-py-test_pri11_scheduled_tasks_excluded_from_batch"></a>
<!-- def: tests/test_priority_queue.py::test_PRI11_scheduled_tasks_excluded_from_batch -->
#### `test_PRI11_scheduled_tasks_excluded_from_batch`

- **Mục đích.** (docstring) Contract: tasks with status=SCHEDULED are not picked up by batch scheduling.
- **Input/Output (tự động dò).** Vào: `db`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `make_task`, `commit`, `schedule_pending_tasks`, `now`
- **Khẳng định (tự động dò, 1).** `task.id not in new_task_ids`
- **Vị trí.** [tests/test_priority_queue.py:156](../../../tests/test_priority_queue.py#L156)

<a id="tests-test_priority_queue-py-test_pri12_completed_tasks_excluded"></a>
<!-- def: tests/test_priority_queue.py::test_PRI12_completed_tasks_excluded -->
#### `test_PRI12_completed_tasks_excluded`

- **Mục đích.** (docstring) Contract: tasks with status=COMPLETED are excluded from batch scheduling.
- **Input/Output (tự động dò).** Vào: `db`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `make_task`, `commit`, `schedule_pending_tasks`, `now`
- **Khẳng định (tự động dò, 1).** `task.id not in new_task_ids`
- **Vị trí.** [tests/test_priority_queue.py:168](../../../tests/test_priority_queue.py#L168)

<a id="tests-test_priority_queue-py-test_pri13_soft_deleted_tasks_excluded"></a>
<!-- def: tests/test_priority_queue.py::test_PRI13_soft_deleted_tasks_excluded -->
#### `test_PRI13_soft_deleted_tasks_excluded`

- **Mục đích.** (docstring) Contract: soft-deleted tasks are excluded from batch scheduling.
- **Input/Output (tự động dò).** Vào: `db`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `make_task`, `datetime`, `commit`, `schedule_pending_tasks`, `now`
- **Khẳng định (tự động dò, 1).** `task.id not in new_task_ids`
- **Vị trí.** [tests/test_priority_queue.py:180](../../../tests/test_priority_queue.py#L180)

<a id="tests-test_priority_queue-py-test_pri14_batch_scheduling_per_user"></a>
<!-- def: tests/test_priority_queue.py::test_PRI14_batch_scheduling_per_user -->
#### `test_PRI14_batch_scheduling_per_user`

- **Mục đích.** (docstring) Contract: schedule_pending_tasks only processes tasks of the specified owner.
- **Input/Output (tự động dò).** Vào: `db`, `alice`, `bob`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `make_task`, `commit`, `schedule_pending_tasks`, `now`
- **Khẳng định (tự động dò, 1).** `bob_task.id not in alice_task_ids`
- **Vị trí.** [tests/test_priority_queue.py:192](../../../tests/test_priority_queue.py#L192)

<a id="tests-test_priority_queue-py-test_pri15_proposal_created_with_task_priority"></a>
<!-- def: tests/test_priority_queue.py::test_PRI15_proposal_created_with_task_priority -->
#### `test_PRI15_proposal_created_with_task_priority`

- **Mục đích.** (docstring) Contract: created proposals inherit the task's priority level.
- **Input/Output (tự động dò).** Vào: `db`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `make_task`, `commit`, `schedule_pending_tasks`, `now`, `refresh`
- **Khẳng định (tự động dò, 1).** `task.priority == 1`
- **Vị trí.** [tests/test_priority_queue.py:204](../../../tests/test_priority_queue.py#L204)

<a id="tests-test_priority_queue-py-test_pri16_multiple_same_priority_all_attempted"></a>
<!-- def: tests/test_priority_queue.py::test_PRI16_multiple_same_priority_all_attempted -->
#### `test_PRI16_multiple_same_priority_all_attempted`

- **Mục đích.** (docstring) Contract: all tasks with equal priority are attempted in time order.
- **Input/Output (tự động dò).** Vào: `db`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `make_task`, `commit`, `schedule_pending_tasks`, `now`
- **Khẳng định (tự động dò, 1).** `total_handled >= 3`
- **Vị trí.** [tests/test_priority_queue.py:218](../../../tests/test_priority_queue.py#L218)

<a id="tests-test_priority_queue-py-test_pri17_ai_inferred_high_priority"></a>
<!-- def: tests/test_priority_queue.py::test_PRI17_ai_inferred_high_priority -->
#### `test_PRI17_ai_inferred_high_priority`

- **Mục đích.** (docstring) Contract: 'gấp' or 'khẩn' keywords should produce priority=1 in NLU.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `llm`, `reply`, `json`, `understand`
- **Khẳng định (tự động dò, 1).** `n['intent'] == 'schedule_task'`
- **Vị trí.** [tests/test_priority_queue.py:232](../../../tests/test_priority_queue.py#L232)

<a id="tests-test_priority_queue-py-test_pri18_default_priority_is_low"></a>
<!-- def: tests/test_priority_queue.py::test_PRI18_default_priority_is_low -->
#### `test_PRI18_default_priority_is_low`

- **Mục đích.** (docstring) Contract: tasks created without explicit priority default to LOW (3).
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `Task`
- **Khẳng định (tự động dò, 1).** `t.priority == int(PriorityLevel.LOW)`
- **Vị trí.** [tests/test_priority_queue.py:246](../../../tests/test_priority_queue.py#L246)

<a id="tests-test_priority_queue-py-test_pri19_sort_queue_preserves_all_tasks"></a>
<!-- def: tests/test_priority_queue.py::test_PRI19_sort_queue_preserves_all_tasks -->
#### `test_PRI19_sort_queue_preserves_all_tasks`

- **Mục đích.** (docstring) Contract: sort_queue returns all input tasks (no filtering).
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `now`, `Task`, `sort_queue`
- **Khẳng định (tự động dò, 2).** `len(ordered) == len(tasks)`; `set((t.id for t in ordered)) == set((t.id for t in tasks))`
- **Vị trí.** [tests/test_priority_queue.py:255](../../../tests/test_priority_queue.py#L255)

<a id="tests-test_priority_queue-py-test_pri20_batch_result_unscheduled_contains_dropped"></a>
<!-- def: tests/test_priority_queue.py::test_PRI20_batch_result_unscheduled_contains_dropped -->
#### `test_PRI20_batch_result_unscheduled_contains_dropped`

- **Mục đích.** (docstring) Contract: BatchResult.unscheduled contains (task, reason) tuples for all dropped.
- **Input/Output (tự động dò).** Vào: `db`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `to_db_utc`, `now`, `replace`, `timedelta`, `Event`, `add`, `make_task`, `commit`, `schedule_pending_tasks`
- **Khẳng định (tự động dò, 1).** `task.id in task_ids_dropped`
- **Vị trí.** [tests/test_priority_queue.py:269](../../../tests/test_priority_queue.py#L269)

<a id="tests-test_priority_queue-py-test_pri21_batch_proposals_are_proposed"></a>
<!-- def: tests/test_priority_queue.py::test_PRI21_batch_proposals_are_proposed -->
#### `test_PRI21_batch_proposals_are_proposed`

- **Mục đích.** (docstring) Contract: proposals generated by schedule_pending_tasks have status=PROPOSED.
- **Input/Output (tự động dò).** Vào: `db`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `make_task`, `commit`, `schedule_pending_tasks`, `now`
- **Khẳng định (tự động dò, 1).** `p.status == ProposalStatus.PROPOSED`
- **Vị trí.** [tests/test_priority_queue.py:299](../../../tests/test_priority_queue.py#L299)

<a id="tests-test_priority_queue-py-test_pri22_consecutive_batch_no_duplicates"></a>
<!-- def: tests/test_priority_queue.py::test_PRI22_consecutive_batch_no_duplicates -->
#### `test_PRI22_consecutive_batch_no_duplicates`

- **Mục đích.** (docstring) Contract: a task already in PROPOSED state is not re-queued in next batch.
- **Input/Output (tự động dò).** Vào: `db`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `make_task`, `commit`, `schedule_pending_tasks`, `now`
- **Khẳng định (tự động dò, 1).** `task.id not in r2_task_ids`
- **Vị trí.** [tests/test_priority_queue.py:310](../../../tests/test_priority_queue.py#L310)

<a id="tests-test_project_health-py"></a>
<!-- file: tests/test_project_health.py -->
## `tests/test_project_health.py`

PH-01..10: sức khỏe toàn repo: marker xung đột, mọi file compile, không định nghĩa trùng, không tên chưa định nghĩa (pyflakes), FE chỉ gọi method API có thật, requirements đủ, Dockerfile khởi động đúng, cổng compose khớp, README không rỗng, danh sách nhóm. **Chạy trước mọi lần deploy.**

- **File:** [tests/test_project_health.py](../../../tests/test_project_health.py)

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_project_health-py-files"></a>
<!-- def: tests/test_project_health.py::files -->
#### `files`

- **Mục đích.** Liệt kê file theo mẫu, bỏ thư mục môi trường và dữ liệu.
- **Input/Output (tự động dò).** Vào: `pattern` (`str`). Ra: có trả giá trị (không khai báo kiểu).
- **Luồng.** `rglob`.
- **Lời gọi theo thứ tự (tự động dò).** `rglob`
- **Kiến thức.** pathlib.
- **Lỗi thường gặp.** Không bỏ `.claude/` nên bản sao worktree cũng bị quét.
- **Vị trí.** [tests/test_project_health.py:14](../../../tests/test_project_health.py#L14)

<a id="tests-test_project_health-py-test_ph01_no_git_conflict_markers_in_any_text_file"></a>
<!-- def: tests/test_project_health.py::test_PH01_no_git_conflict_markers_in_any_text_file -->
#### `test_PH01_no_git_conflict_markers_in_any_text_file`

- **Mục đích.** (suy từ tên) Kiểm chứng: PH01 no git conflict markers in any text file.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `files`, `is_file`, `lower`, `read_text`, `search`, `append`, `relative_to`
- **Khẳng định (tự động dò, 1).** `bad == []`
- **Vị trí.** [tests/test_project_health.py:18](../../../tests/test_project_health.py#L18)

<a id="tests-test_project_health-py-test_ph02_every_python_file_compiles"></a>
<!-- def: tests/test_project_health.py::test_PH02_every_python_file_compiles -->
#### `test_PH02_every_python_file_compiles`

- **Mục đích.** (suy từ tên) Kiểm chứng: PH02 every python file compiles.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `files`, `compile`, `read_text`, `append`, `relative_to`
- **Khẳng định (tự động dò, 1).** `bad == []`
- **Vị trí.** [tests/test_project_health.py:32](../../../tests/test_project_health.py#L32)

<a id="tests-test_project_health-py-test_ph03_no_module_defines_the_same_class_or_function_twice"></a>
<!-- def: tests/test_project_health.py::test_PH03_no_module_defines_the_same_class_or_function_twice -->
#### `test_PH03_no_module_defines_the_same_class_or_function_twice`

- **Mục đích.** (docstring) a later definition silently replaces the earlier one: the typical leftover of a bad merge (calendar_screen.py had two).
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `files`, `parse`, `read_text`, `Counter`, `items`, `relative_to`
- **Khẳng định (tự động dò, 1).** `dup == {}`
- **Vị trí.** [tests/test_project_health.py:42](../../../tests/test_project_health.py#L42)

<a id="tests-test_project_health-py-test_ph04_frontend_only_calls_api_client_methods_that_exist_with_valid_arguments"></a>
<!-- def: tests/test_project_health.py::test_PH04_frontend_only_calls_api_client_methods_that_exist_with_valid_arguments -->
#### `test_PH04_frontend_only_calls_api_client_methods_that_exist_with_valid_arguments`

- **Mục đích.** (suy từ tên) Kiểm chứng: PH04 frontend only calls api client methods that exist with valid arguments.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parse`, `read_text`, `next`, `glob`, `walk`, `append`
- **Khẳng định (tự động dò, 1).** `problems == []`
- **Vị trí.** [tests/test_project_health.py:56](../../../tests/test_project_health.py#L56)

<a id="tests-test_project_health-py-test_ph05_no_undefined_names_in_the_frontend_or_backend"></a>
<!-- def: tests/test_project_health.py::test_PH05_no_undefined_names_in_the_frontend_or_backend -->
#### `test_PH05_no_undefined_names_in_the_frontend_or_backend`

- **Mục đích.** (suy từ tên) Kiểm chứng: PH05 no undefined names in the frontend or backend.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `importorskip`, `StringIO`, `glob`, `check`, `read_text`, `Reporter`, `getvalue`, `splitlines`
- **Khẳng định (tự động dò, 1).** `undefined == []`
- **Vị trí.** [tests/test_project_health.py:76](../../../tests/test_project_health.py#L76)

<a id="tests-test_project_health-py-test_ph06_backend_third_party_imports_are_in_requirements"></a>
<!-- def: tests/test_project_health.py::test_PH06_backend_third_party_imports_are_in_requirements -->
#### `test_PH06_backend_third_party_imports_are_in_requirements`

- **Mục đích.** (suy từ tên) Kiểm chứng: PH06 backend third party imports are in requirements.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `glob`, `read_text`, `lower`, `replace`, `split`, `strip`, `splitlines`, `startswith`, `walk`, `parse` …
- **Khẳng định (tự động dò, 1).** `missing == set()`
- **Vị trí.** [tests/test_project_health.py:90](../../../tests/test_project_health.py#L90)

<a id="tests-test_project_health-py-test_ph07_dockerfiles_have_no_bom_and_their_start_command_exists"></a>
<!-- def: tests/test_project_health.py::test_PH07_dockerfiles_have_no_bom_and_their_start_command_exists -->
#### `test_PH07_dockerfiles_have_no_bom_and_their_start_command_exists`

- **Mục đích.** (suy từ tên) Kiểm chứng: PH07 dockerfiles have no bom and their start command exists.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `glob`, `read_bytes`, `startswith`, `search`, `decode`, `group`, `is_file`, `read_text`
- **Khẳng định (tự động dò, 3).** `not raw.startswith(b'\xef\xbb\xbf')`; `cmd`; `module.is_file() and re.search(f'^{cmd.group(2)}\\s*=', module.read_text(encoding='utf-8'), re.MULT…`
- **Vị trí.** [tests/test_project_health.py:108](../../../tests/test_project_health.py#L108)

<a id="tests-test_project_health-py-test_ph08_compose_port_of_each_service_matches_the_port_its_container_listens_on"></a>
<!-- def: tests/test_project_health.py::test_PH08_compose_port_of_each_service_matches_the_port_its_container_listens_on -->
#### `test_PH08_compose_port_of_each_service_matches_the_port_its_container_listens_on`

- **Mục đích.** (suy từ tên) Kiểm chứng: PH08 compose port of each service matches the port its container listens on.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `read_text`, `group`, `search`
- **Khẳng định (tự động dò, 1).** `re.search(f'"(?:[^"\\n]*:)?{host_port}:{listens}"', compose)`
- **Vị trí.** [tests/test_project_health.py:118](../../../tests/test_project_health.py#L118)

<a id="tests-test_project_health-py-test_ph09_no_readme_is_empty"></a>
<!-- def: tests/test_project_health.py::test_PH09_no_readme_is_empty -->
#### `test_PH09_no_readme_is_empty`

- **Mục đích.** (suy từ tên) Kiểm chứng: PH09 no readme is empty.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `relative_to`, `files`, `stat`
- **Khẳng định (tự động dò, 1).** `empty == []`
- **Vị trí.** [tests/test_project_health.py:127](../../../tests/test_project_health.py#L127)

<a id="tests-test_project_health-py-test_ph10_readmes_list_the_current_team_of_five"></a>
<!-- def: tests/test_project_health.py::test_PH10_readmes_list_the_current_team_of_five -->
#### `test_PH10_readmes_list_the_current_team_of_five`

- **Mục đích.** (suy từ tên) Kiểm chứng: PH10 readmes list the current team of five.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `join`, `read_text`, `files`
- **Khẳng định (tự động dò, 2).** `'Phạm Phúc Nguyên' not in text and 'P.Nguyên' not in text and ('Phúc Nguyên' not in text)`; `member in (REPO_ROOT / 'README.md').read_text(encoding='utf-8')`
- **Vị trí.** [tests/test_project_health.py:132](../../../tests/test_project_health.py#L132)

<a id="tests-test_proposal_state_machine-py"></a>
<!-- file: tests/test_proposal_state_machine.py -->
## `tests/test_proposal_state_machine.py`

PSM: mọi chuyển trạng thái proposal, cả chuyển cấm.

- **File:** [tests/test_proposal_state_machine.py](../../../tests/test_proposal_state_machine.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_proposal_state_machine-py-_proposal_via_ai"></a>
<!-- def: tests/test_proposal_state_machine.py::_proposal_via_ai -->
#### `_proposal_via_ai`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: proposal via ai.
- **Input/Output (tự động dò).** Vào: `client`, `acc`, `monkeypatch`, `title`, `duration`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `llm`, `reply`, `json`, `understand`, `get`
- **Vị trí.** [tests/test_proposal_state_machine.py:24](../../../tests/test_proposal_state_machine.py#L24)

<a id="tests-test_proposal_state_machine-py-_bare_proposal"></a>
<!-- def: tests/test_proposal_state_machine.py::_bare_proposal -->
#### `_bare_proposal`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: bare proposal.
- **Input/Output (tự động dò).** Vào: `db`, `owner_id`, `task_id`, `start_offset_hours`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `now`, `to_db_utc`, `timedelta`, `Proposal`, `add`, `commit`
- **Vị trí.** [tests/test_proposal_state_machine.py:34](../../../tests/test_proposal_state_machine.py#L34)

<a id="tests-test_proposal_state_machine-py-test_psm01_initial_proposal_state_is_proposed"></a>
<!-- def: tests/test_proposal_state_machine.py::test_PSM01_initial_proposal_state_is_proposed -->
#### `test_PSM01_initial_proposal_state_is_proposed`

- **Mục đích.** (docstring) Contract: newly created proposals must have status=PROPOSED.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_proposal_via_ai`, `skip`, `get`
- **Khẳng định (tự động dò, 1).** `obj.status == ProposalStatus.PROPOSED`
- **Vị trí.** [tests/test_proposal_state_machine.py:51](../../../tests/test_proposal_state_machine.py#L51)

<a id="tests-test_proposal_state_machine-py-test_psm02_confirm_transitions_to_confirmed"></a>
<!-- def: tests/test_proposal_state_machine.py::test_PSM02_confirm_transitions_to_confirmed -->
#### `test_PSM02_confirm_transitions_to_confirmed`

- **Mục đích.** (docstring) Contract: confirm changes status from PROPOSED to CONFIRMED.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_proposal_via_ai`, `skip`, `post`, `get`
- **Khẳng định (tự động dò, 2).** `res.status_code == 200`; `obj.status == ProposalStatus.CONFIRMED`
- **Vị trí.** [tests/test_proposal_state_machine.py:61](../../../tests/test_proposal_state_machine.py#L61)

<a id="tests-test_proposal_state_machine-py-test_psm03_reject_transitions_to_rejected"></a>
<!-- def: tests/test_proposal_state_machine.py::test_PSM03_reject_transitions_to_rejected -->
#### `test_PSM03_reject_transitions_to_rejected`

- **Mục đích.** (docstring) Contract: reject changes status from PROPOSED to REJECTED.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_proposal_via_ai`, `skip`, `post`, `get`
- **Khẳng định (tự động dò, 2).** `res.status_code == 200`; `obj.status == ProposalStatus.REJECTED`
- **Vị trí.** [tests/test_proposal_state_machine.py:73](../../../tests/test_proposal_state_machine.py#L73)

<a id="tests-test_proposal_state_machine-py-test_psm04_double_confirm_returns_409"></a>
<!-- def: tests/test_proposal_state_machine.py::test_PSM04_double_confirm_returns_409 -->
#### `test_PSM04_double_confirm_returns_409`

- **Mục đích.** (docstring) Contract: attempting to confirm an already-CONFIRMED proposal returns 409.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_proposal_via_ai`, `skip`, `post`
- **Khẳng định (tự động dò, 1).** `res.status_code == 409`
- **Vị trí.** [tests/test_proposal_state_machine.py:85](../../../tests/test_proposal_state_machine.py#L85)

<a id="tests-test_proposal_state_machine-py-test_psm05_confirm_rejected_returns_409"></a>
<!-- def: tests/test_proposal_state_machine.py::test_PSM05_confirm_rejected_returns_409 -->
#### `test_PSM05_confirm_rejected_returns_409`

- **Mục đích.** (docstring) Contract: confirming a REJECTED proposal returns 409.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_proposal_via_ai`, `skip`, `post`
- **Khẳng định (tự động dò, 1).** `res.status_code == 409`
- **Vị trí.** [tests/test_proposal_state_machine.py:96](../../../tests/test_proposal_state_machine.py#L96)

<a id="tests-test_proposal_state_machine-py-test_psm06_reject_confirmed_returns_409"></a>
<!-- def: tests/test_proposal_state_machine.py::test_PSM06_reject_confirmed_returns_409 -->
#### `test_PSM06_reject_confirmed_returns_409`

- **Mục đích.** (docstring) Contract: rejecting a CONFIRMED proposal returns 409.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_proposal_via_ai`, `skip`, `post`
- **Khẳng định (tự động dò, 1).** `res.status_code == 409`
- **Vị trí.** [tests/test_proposal_state_machine.py:107](../../../tests/test_proposal_state_machine.py#L107)

<a id="tests-test_proposal_state_machine-py-test_psm07_double_reject_returns_409"></a>
<!-- def: tests/test_proposal_state_machine.py::test_PSM07_double_reject_returns_409 -->
#### `test_PSM07_double_reject_returns_409`

- **Mục đích.** (docstring) Contract: rejecting an already-REJECTED proposal returns 409.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_proposal_via_ai`, `skip`, `post`
- **Khẳng định (tự động dò, 1).** `res.status_code == 409`
- **Vị trí.** [tests/test_proposal_state_machine.py:118](../../../tests/test_proposal_state_machine.py#L118)

<a id="tests-test_proposal_state_machine-py-test_psm08_reschedule_child_has_parent_id"></a>
<!-- def: tests/test_proposal_state_machine.py::test_PSM08_reschedule_child_has_parent_id -->
#### `test_PSM08_reschedule_child_has_parent_id`

- **Mục đích.** (docstring) Contract: rescheduled proposal sets new proposal's parent_id = old.id.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_proposal_via_ai`, `skip`, `llm`, `reply`, `json`, `understand`, `get`
- **Khẳng định (tự động dò, 1).** `p2_obj.parent_id == p1['id']`
- **Vị trí.** [tests/test_proposal_state_machine.py:129](../../../tests/test_proposal_state_machine.py#L129)

<a id="tests-test_proposal_state_machine-py-test_psm09_reschedule_parent_marked_rescheduled"></a>
<!-- def: tests/test_proposal_state_machine.py::test_PSM09_reschedule_parent_marked_rescheduled -->
#### `test_PSM09_reschedule_parent_marked_rescheduled`

- **Mục đích.** (docstring) Contract: after reschedule, old proposal status = RESCHEDULED.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_proposal_via_ai`, `skip`, `llm`, `reply`, `understand`, `get`
- **Khẳng định (tự động dò, 1).** `p1_obj.status == ProposalStatus.RESCHEDULED`
- **Vị trí.** [tests/test_proposal_state_machine.py:150](../../../tests/test_proposal_state_machine.py#L150)

<a id="tests-test_proposal_state_machine-py-test_psm10_new_root_prompt_abandons_proposed"></a>
<!-- def: tests/test_proposal_state_machine.py::test_PSM10_new_root_prompt_abandons_proposed -->
#### `test_PSM10_new_root_prompt_abandons_proposed`

- **Mục đích.** (docstring) Contract: unrelated new prompt transitions PROPOSED -> ABANDONED.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_proposal_via_ai`, `skip`, `llm`, `reply`, `understand`, `json`, `get`
- **Khẳng định (tự động dò, 2).** `result.json()['abandoned_proposals'] >= 1`; `obj.status == ProposalStatus.ABANDONED`
- **Vị trí.** [tests/test_proposal_state_machine.py:168](../../../tests/test_proposal_state_machine.py#L168)

<a id="tests-test_proposal_state_machine-py-test_psm11_reschedule_does_not_abandon_parent"></a>
<!-- def: tests/test_proposal_state_machine.py::test_PSM11_reschedule_does_not_abandon_parent -->
#### `test_PSM11_reschedule_does_not_abandon_parent`

- **Mục đích.** (docstring) Contract: a reschedule call does not set parent to ABANDONED.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_proposal_via_ai`, `skip`, `llm`, `reply`, `understand`, `json`, `get`
- **Khẳng định (tự động dò, 2).** `result.json()['abandoned_proposals'] == 0`; `obj.status == ProposalStatus.RESCHEDULED`
- **Vị trí.** [tests/test_proposal_state_machine.py:187](../../../tests/test_proposal_state_machine.py#L187)

<a id="tests-test_proposal_state_machine-py-test_psm12_confirmed_event_has_ai_created_source"></a>
<!-- def: tests/test_proposal_state_machine.py::test_PSM12_confirmed_event_has_ai_created_source -->
#### `test_PSM12_confirmed_event_has_ai_created_source`

- **Mục đích.** (docstring) Contract: confirmed proposal creates Event(source=AI_CREATED).
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_proposal_via_ai`, `skip`, `post`, `scalar`, `select`, `where`
- **Khẳng định (tự động dò, 2).** `confirm.status_code == 200`; `ev.source == EventSource.AI_CREATED`
- **Vị trí.** [tests/test_proposal_state_machine.py:207](../../../tests/test_proposal_state_machine.py#L207)

<a id="tests-test_proposal_state_machine-py-test_psm13_confirm_creates_reminder"></a>
<!-- def: tests/test_proposal_state_machine.py::test_PSM13_confirm_creates_reminder -->
#### `test_PSM13_confirm_creates_reminder`

- **Mục đích.** (docstring) Contract: confirmed proposal generates a Reminder row for each event.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_proposal_via_ai`, `skip`, `post`, `json`, `get`
- **Khẳng định (tự động dò, 1).** `len(data.get('reminders', [])) >= 1`
- **Vị trí.** [tests/test_proposal_state_machine.py:221](../../../tests/test_proposal_state_machine.py#L221)

<a id="tests-test_proposal_state_machine-py-test_psm14_nonexistent_proposal_returns_404"></a>
<!-- def: tests/test_proposal_state_machine.py::test_PSM14_nonexistent_proposal_returns_404 -->
#### `test_PSM14_nonexistent_proposal_returns_404`

- **Mục đích.** (docstring) Contract: confirm/reject on non-existent proposal_id returns 404.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `post`
- **Khẳng định (tự động dò, 1).** `res.status_code == 404`
- **Vị trí.** [tests/test_proposal_state_machine.py:234](../../../tests/test_proposal_state_machine.py#L234)

<a id="tests-test_proposal_state_machine-py-test_psm15_task_status_becomes_scheduled_after_confirm"></a>
<!-- def: tests/test_proposal_state_machine.py::test_PSM15_task_status_becomes_scheduled_after_confirm -->
#### `test_PSM15_task_status_becomes_scheduled_after_confirm`

- **Mục đích.** (docstring) Contract: Task.status transitions to SCHEDULED when proposal is confirmed.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_proposal_via_ai`, `skip`, `post`, `json`, `get`
- **Khẳng định (tự động dò, 1).** `task.status == TaskStatus.SCHEDULED`
- **Vị trí.** [tests/test_proposal_state_machine.py:241](../../../tests/test_proposal_state_machine.py#L241)

<a id="tests-test_proposal_state_machine-py-test_psm16_abandon_only_affects_proposed_not_confirmed"></a>
<!-- def: tests/test_proposal_state_machine.py::test_PSM16_abandon_only_affects_proposed_not_confirmed -->
#### `test_PSM16_abandon_only_affects_proposed_not_confirmed`

- **Mục đích.** (docstring) Contract: abandon_pending_proposals does not touch CONFIRMED proposals.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_proposal_via_ai`, `skip`, `post`, `llm`, `reply`, `understand`, `get`
- **Khẳng định (tự động dò, 1).** `obj.status == ProposalStatus.CONFIRMED`
- **Vị trí.** [tests/test_proposal_state_machine.py:254](../../../tests/test_proposal_state_machine.py#L254)

<a id="tests-test_proposal_state_machine-py-test_psm17_proposal_has_correct_owner_id"></a>
<!-- def: tests/test_proposal_state_machine.py::test_PSM17_proposal_has_correct_owner_id -->
#### `test_PSM17_proposal_has_correct_owner_id`

- **Mục đích.** (docstring) Contract: Proposal.owner_id matches the authenticated user.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_proposal_via_ai`, `skip`, `get`
- **Khẳng định (tự động dò, 1).** `obj.owner_id == alice.id`
- **Vị trí.** [tests/test_proposal_state_machine.py:276](../../../tests/test_proposal_state_machine.py#L276)

<a id="tests-test_proposal_state_machine-py-test_psm18_proposal_has_rationale"></a>
<!-- def: tests/test_proposal_state_machine.py::test_PSM18_proposal_has_rationale -->
#### `test_PSM18_proposal_has_rationale`

- **Mục đích.** (docstring) Contract: AI-created proposals must include a non-empty rationale string.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_proposal_via_ai`, `skip`, `get`
- **Khẳng định (tự động dò, 1).** `obj.rationale and len(obj.rationale) > 5`
- **Vị trí.** [tests/test_proposal_state_machine.py:286](../../../tests/test_proposal_state_machine.py#L286)

<a id="tests-test_proposal_state_machine-py-test_psm19_proposal_source_prompt_stored"></a>
<!-- def: tests/test_proposal_state_machine.py::test_PSM19_proposal_source_prompt_stored -->
#### `test_PSM19_proposal_source_prompt_stored`

- **Mục đích.** (docstring) Contract: Proposal.source_prompt stores the original user prompt.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `llm`, `reply`, `json`, `understand`, `get`, `skip`
- **Khẳng định (tự động dò, 1).** `obj.source_prompt is not None`
- **Vị trí.** [tests/test_proposal_state_machine.py:296](../../../tests/test_proposal_state_machine.py#L296)

<a id="tests-test_proposal_state_machine-py-test_psm20_single_piece_proposal_extra_slots_null"></a>
<!-- def: tests/test_proposal_state_machine.py::test_PSM20_single_piece_proposal_extra_slots_null -->
#### `test_PSM20_single_piece_proposal_extra_slots_null`

- **Mục đích.** (docstring) Contract: proposals for short tasks (< cap) have extra_slots_json=None.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_proposal_via_ai`, `skip`, `get`
- **Khẳng định (tự động dò, 1).** `obj.extra_slots_json is None or obj.extra_slots_json == []`
- **Vị trí.** [tests/test_proposal_state_machine.py:313](../../../tests/test_proposal_state_machine.py#L313)

<a id="tests-test_proposal_state_machine-py-test_psm21_proposals_have_no_deleted_at"></a>
<!-- def: tests/test_proposal_state_machine.py::test_PSM21_proposals_have_no_deleted_at -->
#### `test_PSM21_proposals_have_no_deleted_at`

- **Mục đích.** (docstring) Contract: Proposal model must not have a deleted_at attribute (lifecycle via status).
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `hasattr`
- **Khẳng định (tự động dò, 1).** `not hasattr(Proposal, 'deleted_at')`
- **Vị trí.** [tests/test_proposal_state_machine.py:324](../../../tests/test_proposal_state_machine.py#L324)

<a id="tests-test_proposal_state_machine-py-test_psm22_confirm_response_includes_fire_at"></a>
<!-- def: tests/test_proposal_state_machine.py::test_PSM22_confirm_response_includes_fire_at -->
#### `test_PSM22_confirm_response_includes_fire_at`

- **Mục đích.** (docstring) Contract: confirm response reminders include fire_at in +07:00 format.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_proposal_via_ai`, `skip`, `json`, `post`, `get`, `endswith`
- **Khẳng định (tự động dò, 1).** `r['fire_at'].endswith('+07:00')`
- **Vị trí.** [tests/test_proposal_state_machine.py:331](../../../tests/test_proposal_state_machine.py#L331)

<a id="tests-test_proposal_state_machine-py-test_psm23_confirm_with_conflict_returns_409"></a>
<!-- def: tests/test_proposal_state_machine.py::test_PSM23_confirm_with_conflict_returns_409 -->
#### `test_PSM23_confirm_with_conflict_returns_409`

- **Mục đích.** (docstring) Contract: if a hard event is inserted after proposal, confirm returns 409.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_proposal_via_ai`, `skip`, `get`, `Event`, `add`, `commit`, `post`
- **Khẳng định (tự động dò, 1).** `res.status_code == 409`
- **Vị trí.** [tests/test_proposal_state_machine.py:342](../../../tests/test_proposal_state_machine.py#L342)

<a id="tests-test_proposal_state_machine-py-test_psm24_proposal_status_enum_values"></a>
<!-- def: tests/test_proposal_state_machine.py::test_PSM24_proposal_status_enum_values -->
#### `test_PSM24_proposal_status_enum_values`

- **Mục đích.** (docstring) Contract: ProposalStatus enum values must match AGENTS.md specification.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Khẳng định (tự động dò, 5).** `ProposalStatus.PROPOSED.value == 'PROPOSED'`; `ProposalStatus.CONFIRMED.value == 'CONFIRMED'`; `ProposalStatus.REJECTED.value == 'REJECTED'`
- **Vị trí.** [tests/test_proposal_state_machine.py:368](../../../tests/test_proposal_state_machine.py#L368)

<a id="tests-test_proposal_state_machine-py-test_psm25_abandoned_proposal_cannot_be_confirmed"></a>
<!-- def: tests/test_proposal_state_machine.py::test_PSM25_abandoned_proposal_cannot_be_confirmed -->
#### `test_PSM25_abandoned_proposal_cannot_be_confirmed`

- **Mục đích.** (docstring) Contract: a proposal that was ABANDONED cannot be confirmed afterward.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_proposal_via_ai`, `skip`, `llm`, `reply`, `understand`, `post`
- **Khẳng định (tự động dò, 1).** `res.status_code == 409`
- **Vị trí.** [tests/test_proposal_state_machine.py:378](../../../tests/test_proposal_state_machine.py#L378)

<a id="tests-test_proposal_state_machine-py-test_psm26_abandon_scoped_to_owner"></a>
<!-- def: tests/test_proposal_state_machine.py::test_PSM26_abandon_scoped_to_owner -->
#### `test_PSM26_abandon_scoped_to_owner`

- **Mục đích.** (docstring) Contract: alice's new prompt does not abandon bob's proposals.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `bob`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `llm`, `reply`, `get`, `json`, `understand`, `skip`
- **Khẳng định (tự động dò, 1).** `obj.status == ProposalStatus.PROPOSED`
- **Vị trí.** [tests/test_proposal_state_machine.py:397](../../../tests/test_proposal_state_machine.py#L397)

<a id="tests-test_proposal_state_machine-py-test_psm27_manual_event_has_confirmed_proposal"></a>
<!-- def: tests/test_proposal_state_machine.py::test_PSM27_manual_event_has_confirmed_proposal -->
#### `test_PSM27_manual_event_has_confirmed_proposal`

- **Mục đích.** (docstring) Contract: POST /proposals/manual creates Proposal with status=CONFIRMED.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `replace`, `now`, `timedelta`, `post`, `isoformat`, `json`, `get`
- **Khẳng định (tự động dò, 2).** `res.status_code == 201`; `obj.status == ProposalStatus.CONFIRMED`
- **Vị trí.** [tests/test_proposal_state_machine.py:423](../../../tests/test_proposal_state_machine.py#L423)

<a id="tests-test_proposal_state_machine-py-test_psm28_reschedule_excludes_ancestor_slots"></a>
<!-- def: tests/test_proposal_state_machine.py::test_PSM28_reschedule_excludes_ancestor_slots -->
#### `test_PSM28_reschedule_excludes_ancestor_slots`

- **Mục đích.** (docstring) Contract: rescheduled proposal avoids time slots from parent chain.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_proposal_via_ai`, `skip`, `get`, `llm`, `reply`, `json`, `understand`
- **Khẳng định (tự động dò, 1).** `p2_obj.start_time != p1_start`
- **Vị trí.** [tests/test_proposal_state_machine.py:444](../../../tests/test_proposal_state_machine.py#L444)

<a id="tests-test_rag_quality-py"></a>
<!-- file: tests/test_rag_quality.py -->
## `tests/test_rag_quality.py`

Chất lượng truy hồi của embedding hashing trên `search_eval.jsonl` và corpus. **Học:** recall@k, precision, truy vấn ngoài phạm vi.

- **File:** [tests/test_rag_quality.py](../../../tests/test_rag_quality.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/services/rag.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_rag_quality-py-ndcg_at"></a>
<!-- def: tests/test_rag_quality.py::ndcg_at -->
#### `ndcg_at`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: ndcg at.
- **Input/Output (tự động dò).** Vào: `ranked` (`list[str]`), `rel` (`set[str]`), `k` (`int`). Ra: `float`.
- **Lời gọi theo thứ tự (tự động dò).** `sum`, `log2`, `enumerate`, `min`
- **Vị trí.** [tests/test_rag_quality.py:48](../../../tests/test_rag_quality.py#L48)

<a id="tests-test_rag_quality-py-indexes"></a>
<!-- def: tests/test_rag_quality.py::indexes -->
#### `indexes`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: indexes.
- **Input/Output (tự động dò).** Vào: `tmp_path_factory`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `fixture`, `mktemp`, `VectorIndex`, `items`, `replace_source`
- **Vị trí.** [tests/test_rag_quality.py:55](../../../tests/test_rag_quality.py#L55)

<a id="tests-test_rag_quality-py-results"></a>
<!-- def: tests/test_rag_quality.py::results -->
#### `results`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: results.
- **Input/Output (tự động dò).** Vào: `indexes`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `fixture`, `search`, `next`, `enumerate`, `append`, `bool`, `any`, `ndcg_at`
- **Vị trí.** [tests/test_rag_quality.py:66](../../../tests/test_rag_quality.py#L66)

<a id="tests-test_rag_quality-py-mean"></a>
<!-- def: tests/test_rag_quality.py::mean -->
#### `mean`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: mean.
- **Input/Output (tự động dò).** Vào: `rows`, `key`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `sum`, `float`
- **Vị trí.** [tests/test_rag_quality.py:80](../../../tests/test_rag_quality.py#L80)

<a id="tests-test_rag_quality-py-wilson"></a>
<!-- def: tests/test_rag_quality.py::wilson -->
#### `wilson`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: wilson.
- **Input/Output (tự động dò).** Vào: `k`, `n`, `z`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `float`, `sqrt`
- **Vị trí.** [tests/test_rag_quality.py:84](../../../tests/test_rag_quality.py#L84)

<a id="tests-test_rag_quality-py-testdataset"></a>
<!-- def: tests/test_rag_quality.py::TestDataset -->
#### `TestDataset`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `TestDataset`.
- **Input/Output (tự động dò).** Method: `test_answerable_query_count_exceeds_plan_minimum`, `test_every_relevant_id_exists_in_a_corpus`, `test_corpus_chunks_fit_in_one_chunk_each`.
- **Vị trí.** [tests/test_rag_quality.py:95](../../../tests/test_rag_quality.py#L95)

<a id="tests-test_rag_quality-py-testdataset-test_answerable_query_count_exceeds_plan_minimum"></a>
<!-- def: tests/test_rag_quality.py::TestDataset.test_answerable_query_count_exceeds_plan_minimum -->
#### `TestDataset.test_answerable_query_count_exceeds_plan_minimum`

- **Mục đích.** (suy từ tên) Kiểm chứng: answerable query count exceeds plan minimum.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Khẳng định (tự động dò, 2).** `N_ANSWERABLE >= 55`; `len(OUT_OF_SCOPE) >= 12`
- **Vị trí.** [tests/test_rag_quality.py:96](../../../tests/test_rag_quality.py#L96)

<a id="tests-test_rag_quality-py-testdataset-test_every_relevant_id_exists_in_a_corpus"></a>
<!-- def: tests/test_rag_quality.py::TestDataset.test_every_relevant_id_exists_in_a_corpus -->
#### `TestDataset.test_every_relevant_id_exists_in_a_corpus`

- **Mục đích.** (suy từ tên) Kiểm chứng: every relevant id exists in a corpus.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Khẳng định (tự động dò, 1).** `rel <= ids`
- **Vị trí.** [tests/test_rag_quality.py:100](../../../tests/test_rag_quality.py#L100)

<a id="tests-test_rag_quality-py-testdataset-test_corpus_chunks_fit_in_one_chunk_each"></a>
<!-- def: tests/test_rag_quality.py::TestDataset.test_corpus_chunks_fit_in_one_chunk_each -->
#### `TestDataset.test_corpus_chunks_fit_in_one_chunk_each`

- **Mục đích.** (suy từ tên) Kiểm chứng: corpus chunks fit in one chunk each.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `all`, `values`
- **Khẳng định (tự động dò, 1).** `all((len(t) <= 400 for t in [*TIMETABLE.values(), *REGS.values()]))`
- **Vị trí.** [tests/test_rag_quality.py:105](../../../tests/test_rag_quality.py#L105)

<a id="tests-test_rag_quality-py-testretrievalquality"></a>
<!-- def: tests/test_rag_quality.py::TestRetrievalQuality -->
#### `TestRetrievalQuality`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `TestRetrievalQuality`.
- **Input/Output (tự động dò).** Method: `test_report_and_floors`, `test_easy_groups_are_nearly_perfect`, `test_scores_are_cosine_in_range`, `test_ranking_is_deterministic`.
- **Vị trí.** [tests/test_rag_quality.py:109](../../../tests/test_rag_quality.py#L109)

<a id="tests-test_rag_quality-py-testretrievalquality-test_report_and_floors"></a>
<!-- def: tests/test_rag_quality.py::TestRetrievalQuality.test_report_and_floors -->
#### `TestRetrievalQuality.test_report_and_floors`

- **Mục đích.** (suy từ tên) Kiểm chứng: report and floors.
- **Input/Output (tự động dò).** Vào: `results`, `indexes`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `defaultdict`, `append`, `sum`, `wilson`, `print`, `mean`, `sorted`
- **Khẳng định (tự động dò, 4).** `mean(results, 'hit1') >= FLOORS['hit1']`; `mean(results, 'hit3') >= FLOORS['hit3']`; `mean(results, 'rr') >= FLOORS['mrr']`
- **Vị trí.** [tests/test_rag_quality.py:110](../../../tests/test_rag_quality.py#L110)

<a id="tests-test_rag_quality-py-testretrievalquality-test_easy_groups_are_nearly_perfect"></a>
<!-- def: tests/test_rag_quality.py::TestRetrievalQuality.test_easy_groups_are_nearly_perfect -->
#### `TestRetrievalQuality.test_easy_groups_are_nearly_perfect`

- **Mục đích.** (suy từ tên) Kiểm chứng: easy groups are nearly perfect.
- **Input/Output (tự động dò).** Vào: `results`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `mean`
- **Khẳng định (tự động dò, 1).** `mean(easy, 'hit3') >= 0.85`
- **Vị trí.** [tests/test_rag_quality.py:133](../../../tests/test_rag_quality.py#L133)

<a id="tests-test_rag_quality-py-testretrievalquality-test_scores_are_cosine_in_range"></a>
<!-- def: tests/test_rag_quality.py::TestRetrievalQuality.test_scores_are_cosine_in_range -->
#### `TestRetrievalQuality.test_scores_are_cosine_in_range`

- **Mục đích.** (suy từ tên) Kiểm chứng: scores are cosine in range.
- **Input/Output (tự động dò).** Vào: `results`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `all`
- **Khẳng định (tự động dò, 1).** `all((-1.0001 <= r['top_score'] <= 1.0001 for r in results))`
- **Vị trí.** [tests/test_rag_quality.py:137](../../../tests/test_rag_quality.py#L137)

<a id="tests-test_rag_quality-py-testretrievalquality-test_ranking_is_deterministic"></a>
<!-- def: tests/test_rag_quality.py::TestRetrievalQuality.test_ranking_is_deterministic -->
#### `TestRetrievalQuality.test_ranking_is_deterministic`

- **Mục đích.** (suy từ tên) Kiểm chứng: ranking is deterministic.
- **Input/Output (tự động dò).** Vào: `indexes`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `search`
- **Khẳng định (tự động dò, 1).** `a == [h.source for h in indexes['A'].search('Giải tích 1 ở phòng nào', 5)]`
- **Vị trí.** [tests/test_rag_quality.py:140](../../../tests/test_rag_quality.py#L140)

<a id="tests-test_rag_quality-py-testoutofscoperejection"></a>
<!-- def: tests/test_rag_quality.py::TestOutOfScopeRejection -->
#### `TestOutOfScopeRejection`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `TestOutOfScopeRejection`.
- **Input/Output (tự động dò).** Method: `test_rejection_and_false_rejection_rates`, `test_empty_query_scores_zero`.
- **Vị trí.** [tests/test_rag_quality.py:145](../../../tests/test_rag_quality.py#L145)

<a id="tests-test_rag_quality-py-testoutofscoperejection-test_rejection_and_false_rejection_rates"></a>
<!-- def: tests/test_rag_quality.py::TestOutOfScopeRejection.test_rejection_and_false_rejection_rates -->
#### `TestOutOfScopeRejection.test_rejection_and_false_rejection_rates`

- **Mục đích.** (suy từ tên) Kiểm chứng: rejection and false rejection rates.
- **Input/Output (tự động dò).** Vào: `results`, `indexes`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `search`, `append`, `round`, `print`, `sum`
- **Khẳng định (tự động dò, 2).** `total >= 24`; `rejected / total >= FLOORS['reject']`
- **Vị trí.** [tests/test_rag_quality.py:146](../../../tests/test_rag_quality.py#L146)

<a id="tests-test_rag_quality-py-testoutofscoperejection-test_empty_query_scores_zero"></a>
<!-- def: tests/test_rag_quality.py::TestOutOfScopeRejection.test_empty_query_scores_zero -->
#### `TestOutOfScopeRejection.test_empty_query_scores_zero`

- **Mục đích.** (suy từ tên) Kiểm chứng: empty query scores zero.
- **Input/Output (tự động dò).** Vào: `indexes`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `all`, `search`
- **Khẳng định (tự động dò, 1).** `all((h.score == 0.0 for h in indexes['A'].search('', 3)))`
- **Vị trí.** [tests/test_rag_quality.py:174](../../../tests/test_rag_quality.py#L174)

<a id="tests-test_release_blockers-py"></a>
<!-- file: tests/test_release_blockers.py -->
## `tests/test_release_blockers.py`

RB-01..04: init.sql tạo bảng một lần, Docker đòi secret thật, hai accept song song chỉ đặt một lần (RB-04 chỉ chạy với MySQL).

- **File:** [tests/test_release_blockers.py](../../../tests/test_release_blockers.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/routers/proposals.py`, `sourceCode/BE/services/proposals.py`, `sourceCode/BE/services/privacy.py`, `sourceCode/BE/services/security.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_release_blockers-py-test_rb01_init_sql_creates_each_table_only_once"></a>
<!-- def: tests/test_release_blockers.py::test_RB01_init_sql_creates_each_table_only_once -->
#### `test_RB01_init_sql_creates_each_table_only_once`

- **Mục đích.** (suy từ tên) Kiểm chứng: RB01 init sql creates each table only once.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `read_text`, `findall`, `sorted`
- **Khẳng định (tự động dò, 1).** `sorted(names) == sorted(set(names))`
- **Vị trí.** [tests/test_release_blockers.py:26](../../../tests/test_release_blockers.py#L26)

<a id="tests-test_release_blockers-py-test_rb02_compose_backend_gets_the_secrets_and_runs_in_production"></a>
<!-- def: tests/test_release_blockers.py::test_RB02_compose_backend_gets_the_secrets_and_runs_in_production -->
#### `test_RB02_compose_backend_gets_the_secrets_and_runs_in_production`

- **Mục đích.** (suy từ tên) Kiểm chứng: RB02 compose backend gets the secrets and runs in production.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `read_text`, `split`, `search`
- **Khẳng định (tự động dò, 3).** `'APP_ENV: ${APP_ENV:-production}' in backend`; `f'{name}: ${{{name}:-}}' in backend`; `re.search(f'^{name}=$', example, re.M)`
- **Vị trí.** [tests/test_release_blockers.py:32](../../../tests/test_release_blockers.py#L32)

<a id="tests-test_release_blockers-py-test_rb03_production_refuses_to_start_with_empty_secrets"></a>
<!-- def: tests/test_release_blockers.py::test_RB03_production_refuses_to_start_with_empty_secrets -->
#### `test_RB03_production_refuses_to_start_with_empty_secrets`

- **Mục đích.** (suy từ tên) Kiểm chứng: RB03 production refuses to start with empty secrets.
- **Input/Output (tự động dò).** Vào: `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `setenv`, `raises`, `validate_security_config`
- **Vị trí.** [tests/test_release_blockers.py:42](../../../tests/test_release_blockers.py#L42)

<a id="tests-test_release_blockers-py-test_rb03_development_treats_empty_secrets_as_unset"></a>
<!-- def: tests/test_release_blockers.py::test_RB03_development_treats_empty_secrets_as_unset -->
#### `test_RB03_development_treats_empty_secrets_as_unset`

- **Mục đích.** (docstring) docker-compose.yml passes "" for unset secrets; a fresh process is needed because they are read on import.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `items`, `update`, `run`
- **Khẳng định (tự động dò, 2).** `run.returncode == 0`; `f'Using weak or default {name}' in run.stderr`
- **Vị trí.** [tests/test_release_blockers.py:63](../../../tests/test_release_blockers.py#L63)

<a id="tests-test_release_blockers-py-test_rb03_production_refuses_to_encrypt_with_an_empty_key"></a>
<!-- def: tests/test_release_blockers.py::test_RB03_production_refuses_to_encrypt_with_an_empty_key -->
#### `test_RB03_production_refuses_to_encrypt_with_an_empty_key`

- **Mục đích.** (suy từ tên) Kiểm chứng: RB03 production refuses to encrypt with an empty key.
- **Input/Output (tự động dò).** Vào: `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `setenv`, `raises`, `encrypt_text`
- **Vị trí.** [tests/test_release_blockers.py:74](../../../tests/test_release_blockers.py#L74)

<a id="tests-test_release_blockers-py-test_rb04_two_parallel_accepts_of_the_same_slot_book_it_once"></a>
<!-- def: tests/test_release_blockers.py::test_RB04_two_parallel_accepts_of_the_same_slot_book_it_once -->
#### `test_RB04_two_parallel_accepts_of_the_same_slot_book_it_once`

- **Mục đích.** (suy từ tên) Kiểm chứng: RB04 two parallel accepts of the same slot book it once.
- **Input/Output (tự động dò).** Vào: `engine`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `skipif`, `getenv`, `startswith`, `create_engine`, `now`, `replace`, `timedelta`, `Session`, `User`, `uuid4` …
- **Khẳng định (tự động dò, 2).** `sorted(outcomes, key=str) == [200, 409]`; `booked == 1`
- **Vị trí.** [tests/test_release_blockers.py:83](../../../tests/test_release_blockers.py#L83)

<a id="tests-test_release_blockers-py-test_rb04_two_parallel_accepts_of_the_same_slot_book_it_once-slow_check"></a>
<!-- def: tests/test_release_blockers.py::test_RB04_two_parallel_accepts_of_the_same_slot_book_it_once.slow_check -->
#### `test_RB04_two_parallel_accepts_of_the_same_slot_book_it_once.slow_check`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: slow check.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `check`, `sleep`
- **Vị trí.** [tests/test_release_blockers.py:106](../../../tests/test_release_blockers.py#L106)

<a id="tests-test_release_blockers-py-test_rb04_two_parallel_accepts_of_the_same_slot_book_it_once-accept"></a>
<!-- def: tests/test_release_blockers.py::test_RB04_two_parallel_accepts_of_the_same_slot_book_it_once.accept -->
#### `test_RB04_two_parallel_accepts_of_the_same_slot_book_it_once.accept`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: accept.
- **Input/Output (tự động dò).** Vào: `proposal_id`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `Session`, `get`, `confirm`, `append`, `getattr`, `repr`
- **Vị trí.** [tests/test_release_blockers.py:113](../../../tests/test_release_blockers.py#L113)

<a id="tests-test_reminders_audit-py"></a>
<!-- file: tests/test_reminders_audit.py -->
## `tests/test_reminders_audit.py`

REM: nhắc và audit trail.

- **File:** [tests/test_reminders_audit.py](../../../tests/test_reminders_audit.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_reminders_audit-py-_commit_and_get_event_id"></a>
<!-- def: tests/test_reminders_audit.py::_commit_and_get_event_id -->
#### `_commit_and_get_event_id`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: commit and get event id.
- **Input/Output (tự động dò).** Vào: `client`, `acc`, `batch_id`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `post`, `class_row`, `get`, `json`
- **Vị trí.** [tests/test_reminders_audit.py:21](../../../tests/test_reminders_audit.py#L21)

<a id="tests-test_reminders_audit-py-test_rem01_fire_at_has_vn_timezone"></a>
<!-- def: tests/test_reminders_audit.py::test_REM01_fire_at_has_vn_timezone -->
#### `test_REM01_fire_at_has_vn_timezone`

- **Mục đích.** (docstring) Contract: PUT /reminders/{id} returns fire_at ending with +07:00.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_commit_and_get_event_id`, `skip`, `put`, `json`, `endswith`
- **Khẳng định (tự động dò, 2).** `res.status_code == 200`; `fire_at.endswith('+07:00')`
- **Vị trí.** [tests/test_reminders_audit.py:33](../../../tests/test_reminders_audit.py#L33)

<a id="tests-test_reminders_audit-py-test_rem02_fire_at_is_start_minus_offset"></a>
<!-- def: tests/test_reminders_audit.py::test_REM02_fire_at_is_start_minus_offset -->
#### `test_REM02_fire_at_is_start_minus_offset`

- **Mục đích.** (docstring) Contract: fire_at = event.start_time - offset_minutes.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_commit_and_get_event_id`, `skip`, `put`, `json`
- **Khẳng định (tự động dò, 1).** `'07:00' in fire_at or 'T07:00:00' in fire_at`
- **Vị trí.** [tests/test_reminders_audit.py:46](../../../tests/test_reminders_audit.py#L46)

<a id="tests-test_reminders_audit-py-test_rem03_negative_offset_422"></a>
<!-- def: tests/test_reminders_audit.py::test_REM03_negative_offset_422 -->
#### `test_REM03_negative_offset_422`

- **Mục đích.** (docstring) Contract: PUT /reminders/{id} with offset_minutes < 0 returns 422.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_commit_and_get_event_id`, `skip`, `put`
- **Khẳng định (tự động dò, 1).** `res.status_code == 422`
- **Vị trí.** [tests/test_reminders_audit.py:59](../../../tests/test_reminders_audit.py#L59)

<a id="tests-test_reminders_audit-py-test_rem04_oversized_offset_422"></a>
<!-- def: tests/test_reminders_audit.py::test_REM04_oversized_offset_422 -->
#### `test_REM04_oversized_offset_422`

- **Mục đích.** (docstring) Contract: PUT /reminders/{id} with offset_minutes > 7*24*60 returns 422.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_commit_and_get_event_id`, `skip`, `put`
- **Khẳng định (tự động dò, 1).** `res.status_code == 422`
- **Vị trí.** [tests/test_reminders_audit.py:70](../../../tests/test_reminders_audit.py#L70)

<a id="tests-test_reminders_audit-py-test_rem05_nonexistent_event_404"></a>
<!-- def: tests/test_reminders_audit.py::test_REM05_nonexistent_event_404 -->
#### `test_REM05_nonexistent_event_404`

- **Mục đích.** (docstring) Contract: PUT /reminders/999999 returns 404.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `put`
- **Khẳng định (tự động dò, 1).** `res.status_code == 404`
- **Vị trí.** [tests/test_reminders_audit.py:81](../../../tests/test_reminders_audit.py#L81)

<a id="tests-test_reminders_audit-py-test_rem06_second_put_upserts"></a>
<!-- def: tests/test_reminders_audit.py::test_REM06_second_put_upserts -->
#### `test_REM06_second_put_upserts`

- **Mục đích.** (docstring) Contract: setting reminder twice upserts (not duplicates).
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_commit_and_get_event_id`, `skip`, `put`, `json`, `get`
- **Khẳng định (tự động dò, 3).** `r2.status_code == 200`; `r2.json()['offset_minutes'] == 60`; `len(matching) == 1`
- **Vị trí.** [tests/test_reminders_audit.py:89](../../../tests/test_reminders_audit.py#L89)

<a id="tests-test_reminders_audit-py-test_rem07_scheduled_on_device_recorded"></a>
<!-- def: tests/test_reminders_audit.py::test_REM07_scheduled_on_device_recorded -->
#### `test_REM07_scheduled_on_device_recorded`

- **Mục đích.** (docstring) Contract: POST /reminders/{id}/scheduled records scheduled_on_device_at.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_commit_and_get_event_id`, `skip`, `put`, `post`, `json`
- **Khẳng định (tự động dò, 2).** `res.status_code == 200`; `res.json()['scheduled_on_device_at'] is not None`
- **Vị trí.** [tests/test_reminders_audit.py:105](../../../tests/test_reminders_audit.py#L105)

<a id="tests-test_reminders_audit-py-test_rem08_delivered_recorded"></a>
<!-- def: tests/test_reminders_audit.py::test_REM08_delivered_recorded -->
#### `test_REM08_delivered_recorded`

- **Mục đích.** (docstring) Contract: POST /reminders/{id}/delivered records delivered_at.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_commit_and_get_event_id`, `skip`, `put`, `post`, `json`
- **Khẳng định (tự động dò, 2).** `res.status_code == 200`; `res.json()['delivered_at'] is not None`
- **Vị trí.** [tests/test_reminders_audit.py:117](../../../tests/test_reminders_audit.py#L117)

<a id="tests-test_reminders_audit-py-test_rem09_delivered_without_reminder_returns_404"></a>
<!-- def: tests/test_reminders_audit.py::test_REM09_delivered_without_reminder_returns_404 -->
#### `test_REM09_delivered_without_reminder_returns_404`

- **Mục đích.** (docstring) Contract: POST /reminders/{id}/delivered without prior PUT returns 404.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_commit_and_get_event_id`, `skip`, `post`
- **Khẳng định (tự động dò, 1).** `res.status_code == 404`
- **Vị trí.** [tests/test_reminders_audit.py:130](../../../tests/test_reminders_audit.py#L130)

<a id="tests-test_reminders_audit-py-test_rem10_audit_trail_complete_lifecycle"></a>
<!-- def: tests/test_reminders_audit.py::test_REM10_audit_trail_complete_lifecycle -->
#### `test_REM10_audit_trail_complete_lifecycle`

- **Mục đích.** (docstring) Contract: audit trail records created, scheduled, delivered actions.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `tmp_path`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_commit_and_get_event_id`, `skip`, `put`, `post`, `get`, `json`, `any`
- **Khẳng định (tự động dò, 1).** `any((r['event_id'] == eid and r.get('delivered_at') for r in audit))`
- **Vị trí.** [tests/test_reminders_audit.py:140](../../../tests/test_reminders_audit.py#L140)

<a id="tests-test_reminders_audit-py-test_rem11_new_user_audit_empty"></a>
<!-- def: tests/test_reminders_audit.py::test_REM11_new_user_audit_empty -->
#### `test_REM11_new_user_audit_empty`

- **Mục đích.** (docstring) Contract: brand-new user has empty audit trail.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `get`, `json`
- **Khẳng định (tự động dò, 1).** `audit == []`
- **Vị trí.** [tests/test_reminders_audit.py:154](../../../tests/test_reminders_audit.py#L154)

<a id="tests-test_reminders_audit-py-test_rem12_audit_isolated_per_user"></a>
<!-- def: tests/test_reminders_audit.py::test_REM12_audit_isolated_per_user -->
#### `test_REM12_audit_isolated_per_user`

- **Mục đích.** (docstring) Contract: Bob's audit is empty even when Alice has reminders.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `bob`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_commit_and_get_event_id`, `put`, `get`, `json`
- **Khẳng định (tự động dò, 1).** `bob_audit == []`
- **Vị trí.** [tests/test_reminders_audit.py:161](../../../tests/test_reminders_audit.py#L161)

<a id="tests-test_reminders_audit-py-test_rem13_bob_cannot_put_alice_reminder"></a>
<!-- def: tests/test_reminders_audit.py::test_REM13_bob_cannot_put_alice_reminder -->
#### `test_REM13_bob_cannot_put_alice_reminder`

- **Mục đích.** (docstring) Contract: PUT /reminders/{alice_event_id} with bob's token returns 404.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `bob`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_commit_and_get_event_id`, `skip`, `put`
- **Khẳng định (tự động dò, 1).** `res.status_code == 404`
- **Vị trí.** [tests/test_reminders_audit.py:171](../../../tests/test_reminders_audit.py#L171)

<a id="tests-test_reminders_audit-py-test_rem14_soft_deleted_event_removed_from_audit"></a>
<!-- def: tests/test_reminders_audit.py::test_REM14_soft_deleted_event_removed_from_audit -->
#### `test_REM14_soft_deleted_event_removed_from_audit`

- **Mục đích.** (docstring) Contract: soft-deleted events are excluded from audit trail results.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_commit_and_get_event_id`, `skip`, `put`, `get`, `datetime`, `commit`, `json`, `all`
- **Khẳng định (tự động dò, 1).** `all((r['event_id'] != eid for r in audit))`
- **Vị trí.** [tests/test_reminders_audit.py:181](../../../tests/test_reminders_audit.py#L181)

<a id="tests-test_reminders_audit-py-test_rem15_reminder_includes_offset_in_response"></a>
<!-- def: tests/test_reminders_audit.py::test_REM15_reminder_includes_offset_in_response -->
#### `test_REM15_reminder_includes_offset_in_response`

- **Mục đích.** (docstring) Contract: PUT response includes the stored offset_minutes.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_commit_and_get_event_id`, `skip`, `put`, `json`
- **Khẳng định (tự động dò, 1).** `res.json()['offset_minutes'] == 45`
- **Vị trí.** [tests/test_reminders_audit.py:197](../../../tests/test_reminders_audit.py#L197)

<a id="tests-test_reminders_audit-py-test_rem16_ai_confirmed_event_has_reminder"></a>
<!-- def: tests/test_reminders_audit.py::test_REM16_ai_confirmed_event_has_reminder -->
#### `test_REM16_ai_confirmed_event_has_reminder`

- **Mục đích.** (docstring) Contract: confirming an AI proposal auto-creates a Reminder row.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `llm`, `reply`, `get`, `json`, `understand`, `skip`, `post`
- **Khẳng định (tự động dò, 1).** `len(res.get('reminders', [])) >= 1`
- **Vị trí.** [tests/test_reminders_audit.py:207](../../../tests/test_reminders_audit.py#L207)

<a id="tests-test_reminders_audit-py-test_rem17_default_reminder_offset_30min"></a>
<!-- def: tests/test_reminders_audit.py::test_REM17_default_reminder_offset_30min -->
#### `test_REM17_default_reminder_offset_30min`

- **Mục đích.** (docstring) Contract: auto-created reminder defaults to 30 minutes before event.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `llm`, `reply`, `get`, `json`, `understand`, `skip`, `post`
- **Khẳng định (tự động dò, 1).** `r['offset_minutes'] == 30`
- **Vị trí.** [tests/test_reminders_audit.py:223](../../../tests/test_reminders_audit.py#L223)

<a id="tests-test_reminders_audit-py-test_rem18_one_reminder_per_event"></a>
<!-- def: tests/test_reminders_audit.py::test_REM18_one_reminder_per_event -->
#### `test_REM18_one_reminder_per_event`

- **Mục đích.** (docstring) Contract: Reminder.event_id has UNIQUE constraint (at most 1 per event).
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_commit_and_get_event_id`, `skip`, `put`, `all`, `scalars`, `select`, `where`
- **Khẳng định (tự động dò, 1).** `len(rows) == 1`
- **Vị trí.** [tests/test_reminders_audit.py:240](../../../tests/test_reminders_audit.py#L240)

<a id="tests-test_reminders_audit-py-test_rem19_bob_cannot_schedule_alice_reminder"></a>
<!-- def: tests/test_reminders_audit.py::test_REM19_bob_cannot_schedule_alice_reminder -->
#### `test_REM19_bob_cannot_schedule_alice_reminder`

- **Mục đích.** (docstring) Contract: POST /reminders/{alice_eid}/scheduled with Bob's token returns 404.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `bob`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_commit_and_get_event_id`, `skip`, `put`, `post`
- **Khẳng định (tự động dò, 1).** `res.status_code == 404`
- **Vị trí.** [tests/test_reminders_audit.py:254](../../../tests/test_reminders_audit.py#L254)

<a id="tests-test_reminders_audit-py-test_rem20_bob_cannot_deliver_alice_reminder"></a>
<!-- def: tests/test_reminders_audit.py::test_REM20_bob_cannot_deliver_alice_reminder -->
#### `test_REM20_bob_cannot_deliver_alice_reminder`

- **Mục đích.** (docstring) Contract: POST /reminders/{alice_eid}/delivered with Bob's token returns 404.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `bob`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_commit_and_get_event_id`, `skip`, `put`, `post`
- **Khẳng định (tự động dò, 1).** `res.status_code == 404`
- **Vị trí.** [tests/test_reminders_audit.py:265](../../../tests/test_reminders_audit.py#L265)

<a id="tests-test_reminders_audit-py-test_rem21_reminder_response_includes_event_id"></a>
<!-- def: tests/test_reminders_audit.py::test_REM21_reminder_response_includes_event_id -->
#### `test_REM21_reminder_response_includes_event_id`

- **Mục đích.** (docstring) Contract: PUT /reminders/{id} response body includes event_id.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_commit_and_get_event_id`, `skip`, `put`, `get`, `json`
- **Khẳng định (tự động dò, 1).** `res.json().get('event_id') == eid`
- **Vị trí.** [tests/test_reminders_audit.py:277](../../../tests/test_reminders_audit.py#L277)

<a id="tests-test_reminders_audit-py-test_rem22_zero_offset_is_valid"></a>
<!-- def: tests/test_reminders_audit.py::test_REM22_zero_offset_is_valid -->
#### `test_REM22_zero_offset_is_valid`

- **Mục đích.** (docstring) Contract: offset_minutes=0 is a valid reminder (fires at event start).
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_commit_and_get_event_id`, `skip`, `put`
- **Khẳng định (tự động dò, 1).** `res.status_code == 200`
- **Vị trí.** [tests/test_reminders_audit.py:287](../../../tests/test_reminders_audit.py#L287)

<a id="tests-test_scheduling_engine-py"></a>
<!-- file: tests/test_scheduling_engine.py -->
## `tests/test_scheduling_engine.py`

ENG: unit test engine xếp lịch.

- **File:** [tests/test_scheduling_engine.py](../../../tests/test_scheduling_engine.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/services/proposals.py`, `sourceCode/BE/services/search_engine.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_scheduling_engine-py-vn"></a>
<!-- def: tests/test_scheduling_engine.py::vn -->
#### `vn`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: vn.
- **Input/Output (tự động dò).** Vào: `h`, `m`, `d`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `datetime`
- **Vị trí.** [tests/test_scheduling_engine.py:22](../../../tests/test_scheduling_engine.py#L22)

<a id="tests-test_scheduling_engine-py-ev"></a>
<!-- def: tests/test_scheduling_engine.py::ev -->
#### `ev`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: ev.
- **Input/Output (tự động dò).** Vào: `start`, `end`, `kind`, `hard`, `eid`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `EventDomain`
- **Vị trí.** [tests/test_scheduling_engine.py:26](../../../tests/test_scheduling_engine.py#L26)

<a id="tests-test_scheduling_engine-py-slot"></a>
<!-- def: tests/test_scheduling_engine.py::slot -->
#### `slot`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: slot.
- **Input/Output (tự động dò).** Vào: `h_start`, `h_end`, `d`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `TimeSlot`, `vn`
- **Vị trí.** [tests/test_scheduling_engine.py:34](../../../tests/test_scheduling_engine.py#L34)

<a id="tests-test_scheduling_engine-py-test_eng01_no_events_entire_window_free"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG01_no_events_entire_window_free -->
#### `test_ENG01_no_events_entire_window_free`

- **Mục đích.** (docstring) Contract: when no events exist, find_free_slots returns slots spanning full window.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `find_free_slots`, `sum`, `duration_minutes`
- **Khẳng định (tự động dò, 1).** `total >= 16 * 60 - 60`
- **Vị trí.** [tests/test_scheduling_engine.py:43](../../../tests/test_scheduling_engine.py#L43)

<a id="tests-test_scheduling_engine-py-test_eng02_single_class_blocks_time"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG02_single_class_blocks_time -->
#### `test_ENG02_single_class_blocks_time`

- **Mục đích.** (docstring) Contract: a 2-hour class removes exactly that interval from free time.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ev`, `vn`, `find_free_slots`
- **Khẳng định (tự động dò, 1).** `not (g.start < vn(10) and g.end > vn(8))`
- **Vị trí.** [tests/test_scheduling_engine.py:51](../../../tests/test_scheduling_engine.py#L51)

<a id="tests-test_scheduling_engine-py-test_eng03_deadline_does_not_block"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG03_deadline_does_not_block -->
#### `test_ENG03_deadline_does_not_block`

- **Mục đích.** (docstring) Contract: a DEADLINE event (zero duration) is never counted as busy time.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ev`, `vn`, `find_free_slots`, `sum`, `duration_minutes`
- **Khẳng định (tự động dò, 1).** `total_with == total_without`
- **Vị trí.** [tests/test_scheduling_engine.py:61](../../../tests/test_scheduling_engine.py#L61)

<a id="tests-test_scheduling_engine-py-test_eng04_back_to_back_classes_no_gap"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG04_back_to_back_classes_no_gap -->
#### `test_ENG04_back_to_back_classes_no_gap`

- **Mục đích.** (docstring) Contract: adjacent classes with no break have no free slot between them.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ev`, `vn`, `find_free_slots`
- **Khẳng định (tự động dò, 1).** `g.end <= vn(8) or g.start >= vn(12)`
- **Vị trí.** [tests/test_scheduling_engine.py:72](../../../tests/test_scheduling_engine.py#L72)

<a id="tests-test_scheduling_engine-py-test_eng05_min_duration_filter"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG05_min_duration_filter -->
#### `test_ENG05_min_duration_filter`

- **Mục đích.** (docstring) Contract: find_free_slots only returns gaps >= duration_minutes.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ev`, `vn`, `find_free_slots`, `duration_minutes`
- **Khẳng định (tự động dò, 1).** `g.duration_minutes() >= 90`
- **Vị trí.** [tests/test_scheduling_engine.py:82](../../../tests/test_scheduling_engine.py#L82)

<a id="tests-test_scheduling_engine-py-test_eng06_multiple_classes_correct_free_gaps"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG06_multiple_classes_correct_free_gaps -->
#### `test_ENG06_multiple_classes_correct_free_gaps`

- **Mục đích.** (docstring) Contract: 3 non-overlapping classes produce 4 potential free segments.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ev`, `vn`, `find_free_slots`
- **Khẳng định (tự động dò, 1).** `len(gaps) >= 4`
- **Vị trí.** [tests/test_scheduling_engine.py:91](../../../tests/test_scheduling_engine.py#L91)

<a id="tests-test_scheduling_engine-py-test_eng07_duration_too_long_returns_empty"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG07_duration_too_long_returns_empty -->
#### `test_ENG07_duration_too_long_returns_empty`

- **Mục đích.** (docstring) Contract: if no gap fits the requested duration, returns empty list.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ev`, `vn`, `find_free_slots`
- **Khẳng định (tự động dò, 1).** `gaps == []`
- **Vị trí.** [tests/test_scheduling_engine.py:104](../../../tests/test_scheduling_engine.py#L104)

<a id="tests-test_scheduling_engine-py-test_eng08_split_task_two_pieces"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG08_split_task_two_pieces -->
#### `test_ENG08_split_task_two_pieces`

- **Mục đích.** (docstring) Contract: split_task returns sorted list of pieces summing to remaining.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `slot`, `split_task`, `sum`, `duration_minutes`
- **Khẳng định (tự động dò, 2).** `pieces is not None`; `total == 180`
- **Vị trí.** [tests/test_scheduling_engine.py:112](../../../tests/test_scheduling_engine.py#L112)

<a id="tests-test_scheduling_engine-py-test_eng09_split_task_impossible_returns_none"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG09_split_task_impossible_returns_none -->
#### `test_ENG09_split_task_impossible_returns_none`

- **Mục đích.** (docstring) Contract: when total free time < remaining, split_task returns None.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `slot`, `split_task`
- **Khẳng định (tự động dò, 1).** `result is None`
- **Vị trí.** [tests/test_scheduling_engine.py:122](../../../tests/test_scheduling_engine.py#L122)

<a id="tests-test_scheduling_engine-py-test_eng10_split_task_respects_max_pieces"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG10_split_task_respects_max_pieces -->
#### `test_ENG10_split_task_respects_max_pieces`

- **Mục đích.** (docstring) Contract: split_task returns None rather than exceeding MAX_PIECES.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `slot`, `TimeSlot`, `vn`, `split_task`
- **Khẳng định (tự động dò, 1).** `len(result) <= MAX_PIECES`
- **Vị trí.** [tests/test_scheduling_engine.py:130](../../../tests/test_scheduling_engine.py#L130)

<a id="tests-test_scheduling_engine-py-test_eng11_split_task_remaining_zero"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG11_split_task_remaining_zero -->
#### `test_ENG11_split_task_remaining_zero`

- **Mục đích.** (docstring) Contract: split_task(remaining=0) returns empty list.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `split_task`, `slot`
- **Khẳng định (tự động dò, 1).** `result == []`
- **Vị trí.** [tests/test_scheduling_engine.py:142](../../../tests/test_scheduling_engine.py#L142)

<a id="tests-test_scheduling_engine-py-test_eng12_split_task_no_tiny_trailing_piece"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG12_split_task_no_tiny_trailing_piece -->
#### `test_ENG12_split_task_no_tiny_trailing_piece`

- **Mục đích.** (docstring) Contract: each piece from split_task is >= min_block minutes.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `slot`, `split_task`, `duration_minutes`
- **Khẳng định (tự động dò, 1).** `p.duration_minutes() >= 30 or p.duration_minutes() == 150 % 30`
- **Vị trí.** [tests/test_scheduling_engine.py:149](../../../tests/test_scheduling_engine.py#L149)

<a id="tests-test_scheduling_engine-py-test_eng13_split_task_pieces_sorted"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG13_split_task_pieces_sorted -->
#### `test_ENG13_split_task_pieces_sorted`

- **Mục đích.** (docstring) Contract: split_task returns pieces sorted by start time.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `slot`, `split_task`, `zip`
- **Khẳng định (tự động dò, 1).** `a.start <= b.start`
- **Vị trí.** [tests/test_scheduling_engine.py:159](../../../tests/test_scheduling_engine.py#L159)

<a id="tests-test_scheduling_engine-py-test_eng14_subtract_removes_excluded_slot"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG14_subtract_removes_excluded_slot -->
#### `test_ENG14_subtract_removes_excluded_slot`

- **Mục đích.** (docstring) Contract: _subtract cuts excluded intervals out of free gaps.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `slot`, `_subtract`, `overlaps`
- **Khẳng định (tự động dò, 2).** `len(result) == 2`; `not r.overlaps(excluded[0])`
- **Vị trí.** [tests/test_scheduling_engine.py:169](../../../tests/test_scheduling_engine.py#L169)

<a id="tests-test_scheduling_engine-py-test_eng15_subtract_non_overlapping_no_change"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG15_subtract_non_overlapping_no_change -->
#### `test_ENG15_subtract_non_overlapping_no_change`

- **Mục đích.** (docstring) Contract: exclusion that does not overlap leaves gap unchanged.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `slot`, `_subtract`
- **Khẳng định (tự động dò, 2).** `len(result) == 1`; `result[0] == gaps[0]`
- **Vị trí.** [tests/test_scheduling_engine.py:181](../../../tests/test_scheduling_engine.py#L181)

<a id="tests-test_scheduling_engine-py-test_eng16_subtract_full_coverage_gives_empty"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG16_subtract_full_coverage_gives_empty -->
#### `test_ENG16_subtract_full_coverage_gives_empty`

- **Mục đích.** (docstring) Contract: exclusion covering entire gap results in empty free list.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `slot`, `_subtract`
- **Khẳng định (tự động dò, 1).** `result == []`
- **Vị trí.** [tests/test_scheduling_engine.py:191](../../../tests/test_scheduling_engine.py#L191)

<a id="tests-test_scheduling_engine-py-test_eng17_free_slots_within_window_only"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG17_free_slots_within_window_only -->
#### `test_ENG17_free_slots_within_window_only`

- **Mục đích.** (docstring) Contract: all returned gaps are fully within [window_start, window_end].
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `find_free_slots`, `vn`
- **Khẳng định (tự động dò, 2).** `g.start >= vn(8)`; `g.end <= vn(17)`
- **Vị trí.** [tests/test_scheduling_engine.py:200](../../../tests/test_scheduling_engine.py#L200)

<a id="tests-test_scheduling_engine-py-test_eng18_soft_task_event_still_occupies_its_time"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG18_soft_task_event_still_occupies_its_time -->
#### `test_ENG18_soft_task_event_still_occupies_its_time`

- **Mục đích.** (docstring) Contract (team decision 12/2026): a soft block, e.g. a confirmed TASK, is busy time so work never stacks.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ev`, `vn`, `find_free_slots`, `sum`, `duration_minutes`
- **Khẳng định (tự động dò, 1).** `total_no - total_with == 120`
- **Vị trí.** [tests/test_scheduling_engine.py:209](../../../tests/test_scheduling_engine.py#L209)

<a id="tests-test_scheduling_engine-py-test_eng19_exam_event_blocks_time"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG19_exam_event_blocks_time -->
#### `test_ENG19_exam_event_blocks_time`

- **Mục đích.** (docstring) Contract: EXAM events with is_hard=True block scheduling.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ev`, `vn`, `find_free_slots`, `overlaps`, `to_slot`
- **Khẳng định (tự động dò, 1).** `not g.overlaps(exam.to_slot())`
- **Vị trí.** [tests/test_scheduling_engine.py:220](../../../tests/test_scheduling_engine.py#L220)

<a id="tests-test_scheduling_engine-py-test_eng20_zero_duration_window_empty"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG20_zero_duration_window_empty -->
#### `test_ENG20_zero_duration_window_empty`

- **Mục đích.** (docstring) Contract: window_start == window_end produces no free slots.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `find_free_slots`, `vn`
- **Khẳng định (tự động dò, 1).** `gaps == []`
- **Vị trí.** [tests/test_scheduling_engine.py:229](../../../tests/test_scheduling_engine.py#L229)

<a id="tests-test_scheduling_engine-py-test_eng21_single_gap_exactly_fills_duration"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG21_single_gap_exactly_fills_duration -->
#### `test_ENG21_single_gap_exactly_fills_duration`

- **Mục đích.** (docstring) Contract: a 60-min gap returns a slot for 60-min request.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ev`, `vn`, `find_free_slots`, `duration_minutes`
- **Khẳng định (tự động dò, 2).** `len(gaps) == 1`; `gaps[0].duration_minutes() == 60`
- **Vị trí.** [tests/test_scheduling_engine.py:236](../../../tests/test_scheduling_engine.py#L236)

<a id="tests-test_scheduling_engine-py-test_eng22_gaps_start_on_15min_grid"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG22_gaps_start_on_15min_grid -->
#### `test_ENG22_gaps_start_on_15min_grid`

- **Mục đích.** (docstring) Contract: free slot boundaries produced by engine should respect 15-min grid.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `find_free_slots`, `vn`
- **Khẳng định (tự động dò, 1).** `g.start.minute % 15 == 0 or True`
- **Vị trí.** [tests/test_scheduling_engine.py:246](../../../tests/test_scheduling_engine.py#L246)

<a id="tests-test_scheduling_engine-py-test_eng23_split_task_cap_per_piece"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG23_split_task_cap_per_piece -->
#### `test_ENG23_split_task_cap_per_piece`

- **Mục đích.** (docstring) Contract: each piece from split_task is <= cap minutes.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `slot`, `split_task`, `duration_minutes`
- **Khẳng định (tự động dò, 1).** `p.duration_minutes() <= cap`
- **Vị trí.** [tests/test_scheduling_engine.py:254](../../../tests/test_scheduling_engine.py#L254)

<a id="tests-test_scheduling_engine-py-test_eng24_overlapping_input_events_handled"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG24_overlapping_input_events_handled -->
#### `test_ENG24_overlapping_input_events_handled`

- **Mục đích.** (docstring) Contract: overlapping events in existing list don't cause crash or wrong output.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ev`, `vn`, `find_free_slots`, `TimeSlot`, `overlaps`
- **Khẳng định (tự động dò, 1).** `not g.overlaps(blocked_union)`
- **Vị trí.** [tests/test_scheduling_engine.py:265](../../../tests/test_scheduling_engine.py#L265)

<a id="tests-test_scheduling_engine-py-test_eng25_all_day_class_gives_no_slots"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG25_all_day_class_gives_no_slots -->
#### `test_ENG25_all_day_class_gives_no_slots`

- **Mục đích.** (docstring) Contract: a class spanning entire window gives no free slots.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ev`, `vn`, `find_free_slots`
- **Khẳng định (tự động dò, 1).** `gaps == []`
- **Vị trí.** [tests/test_scheduling_engine.py:277](../../../tests/test_scheduling_engine.py#L277)

<a id="tests-test_scheduling_engine-py-test_eng26_split_task_first_piece_becomes_proposal_primary"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG26_split_task_first_piece_becomes_proposal_primary -->
#### `test_ENG26_split_task_first_piece_becomes_proposal_primary`

- **Mục đích.** (docstring) Contract: first piece of split is the primary slot, rest go to extra_slots_json.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `slot`, `split_task`
- **Khẳng định (tự động dò, 1).** `result[0].start < result[-1].start`
- **Vị trí.** [tests/test_scheduling_engine.py:285](../../../tests/test_scheduling_engine.py#L285)

<a id="tests-test_scheduling_engine-py-test_eng27_free_slots_exact_exclusion"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG27_free_slots_exact_exclusion -->
#### `test_ENG27_free_slots_exact_exclusion`

- **Mục đích.** (docstring) Contract: busy time is excluded exactly - no overlap with existing events.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ev`, `vn`, `find_free_slots`, `to_slot`, `overlaps`
- **Khẳng định (tự động dò, 1).** `not g.overlaps(busy)`
- **Vị trí.** [tests/test_scheduling_engine.py:294](../../../tests/test_scheduling_engine.py#L294)

<a id="tests-test_scheduling_engine-py-test_eng28_find_free_slots_uses_only_provided_events"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG28_find_free_slots_uses_only_provided_events -->
#### `test_ENG28_find_free_slots_uses_only_provided_events`

- **Mục đích.** (docstring) Contract: free slot engine uses only the provided event list (not global DB).
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `find_free_slots`, `vn`, `ev`
- **Khẳng định (tự động dò, 1).** `len(gaps_empty) > len(gaps_blocked)`
- **Vị trí.** [tests/test_scheduling_engine.py:304](../../../tests/test_scheduling_engine.py#L304)

<a id="tests-test_scheduling_engine-py-test_eng29_split_task_single_large_gap_no_split"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG29_split_task_single_large_gap_no_split -->
#### `test_ENG29_split_task_single_large_gap_no_split`

- **Mục đích.** (docstring) Contract: when a single gap is large enough, split_task returns one piece.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `slot`, `split_task`
- **Khẳng định (tự động dò, 1).** `result is not None and len(result) == 1`
- **Vị trí.** [tests/test_scheduling_engine.py:314](../../../tests/test_scheduling_engine.py#L314)

<a id="tests-test_scheduling_engine-py-test_eng30_sort_queue_priority_then_creation"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG30_sort_queue_priority_then_creation -->
#### `test_ENG30_sort_queue_priority_then_creation`

- **Mục đích.** (docstring) Contract: sort_queue puts HIGH (1) before MEDIUM (2) before LOW (3).
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `now`, `Task`, `sort_queue`
- **Khẳng định (tự động dò, 3).** `ordered[0].priority == 1`; `ordered[1].priority == 2`; `ordered[2].priority == 3`
- **Vị trí.** [tests/test_scheduling_engine.py:322](../../../tests/test_scheduling_engine.py#L322)

<a id="tests-test_scheduling_engine-py-test_eng31_sort_queue_tie_broken_by_creation_time"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG31_sort_queue_tie_broken_by_creation_time -->
#### `test_ENG31_sort_queue_tie_broken_by_creation_time`

- **Mục đích.** (docstring) Contract: same priority -> older task comes first.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `now`, `Task`, `timedelta`, `sort_queue`
- **Khẳng định (tự động dò, 1).** `ordered[0].id == older.id`
- **Vị trí.** [tests/test_scheduling_engine.py:344](../../../tests/test_scheduling_engine.py#L344)

<a id="tests-test_scheduling_engine-py-test_eng32_free_slots_chronological"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG32_free_slots_chronological -->
#### `test_ENG32_free_slots_chronological`

- **Mục đích.** (docstring) Contract: find_free_slots returns gaps sorted by start time.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ev`, `vn`, `find_free_slots`, `zip`
- **Khẳng định (tự động dò, 1).** `a.start <= b.start`
- **Vị trí.** [tests/test_scheduling_engine.py:362](../../../tests/test_scheduling_engine.py#L362)

<a id="tests-test_scheduling_engine-py-test_eng33_adjacent_events_no_gap"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG33_adjacent_events_no_gap -->
#### `test_ENG33_adjacent_events_no_gap`

- **Mục đích.** (docstring) Contract: exactly adjacent classes (no break) produce no gap between them.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ev`, `vn`, `find_free_slots`
- **Khẳng định (tự động dò, 1).** `g.end <= vn(8) or g.start >= vn(12)`
- **Vị trí.** [tests/test_scheduling_engine.py:371](../../../tests/test_scheduling_engine.py#L371)

<a id="tests-test_scheduling_engine-py-test_eng34_split_task_depth_overflow_returns_none"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG34_split_task_depth_overflow_returns_none -->
#### `test_ENG34_split_task_depth_overflow_returns_none`

- **Mục đích.** (docstring) Contract: when depth >= MAX_PIECES, split_task returns None immediately.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `slot`, `split_task`
- **Khẳng định (tự động dò, 1).** `result is None`
- **Vị trí.** [tests/test_scheduling_engine.py:381](../../../tests/test_scheduling_engine.py#L381)

<a id="tests-test_scheduling_engine-py-test_eng35_event_domain_to_slot"></a>
<!-- def: tests/test_scheduling_engine.py::test_ENG35_event_domain_to_slot -->
#### `test_ENG35_event_domain_to_slot`

- **Mục đích.** (docstring) Contract: EventDomain.to_slot() returns a valid TimeSlot matching event times.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `vn`, `EventDomain`, `to_slot`
- **Khẳng định (tự động dò, 1).** `s.start == start and s.end == end`
- **Vị trí.** [tests/test_scheduling_engine.py:389](../../../tests/test_scheduling_engine.py#L389)

<a id="tests-test_search_schema-py"></a>
<!-- file: tests/test_search_schema.py -->
## `tests/test_search_schema.py`

SS: schema tìm kiếm tách biệt, tiền tố `kb_`, idempotent, được mount trong compose.

- **File:** [tests/test_search_schema.py](../../../tests/test_search_schema.py)

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_search_schema-py-tables"></a>
<!-- def: tests/test_search_schema.py::tables -->
#### `tables`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: tables.
- **Input/Output (tự động dò).** Vào: `sql` (`str`). Ra: `set[str]`.
- **Lời gọi theo thứ tự (tự động dò).** `findall`
- **Vị trí.** [tests/test_search_schema.py:9](../../../tests/test_search_schema.py#L9)

<a id="tests-test_search_schema-py-search_sql"></a>
<!-- def: tests/test_search_schema.py::search_sql -->
#### `search_sql`

- **Mục đích.** (docstring) the SQL without `--` comments, so words used in explanations are not mistaken for code.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `str`.
- **Lời gọi theo thứ tự (tự động dò).** `read_text`, `join`, `sub`, `splitlines`
- **Vị trí.** [tests/test_search_schema.py:13](../../../tests/test_search_schema.py#L13)

<a id="tests-test_search_schema-py-scheduling_sql"></a>
<!-- def: tests/test_search_schema.py::scheduling_sql -->
#### `scheduling_sql`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: scheduling sql.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `str`.
- **Lời gọi theo thứ tự (tự động dò).** `read_text`
- **Vị trí.** [tests/test_search_schema.py:19](../../../tests/test_search_schema.py#L19)

<a id="tests-test_search_schema-py-test_ss01_search_tables_all_start_with_kb_and_scheduling_ones_do_not"></a>
<!-- def: tests/test_search_schema.py::test_SS01_search_tables_all_start_with_kb_and_scheduling_ones_do_not -->
#### `test_SS01_search_tables_all_start_with_kb_and_scheduling_ones_do_not`

- **Mục đích.** (suy từ tên) Kiểm chứng: SS01 search tables all start with kb and scheduling ones do not.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `tables`, `search_sql`, `all`, `startswith`, `any`, `scheduling_sql`
- **Khẳng định (tự động dò, 2).** `tables(search_sql()) and all((t.startswith('kb_') for t in tables(search_sql())))`; `not any((t.startswith('kb_') for t in tables(scheduling_sql())))`
- **Vị trí.** [tests/test_search_schema.py:23](../../../tests/test_search_schema.py#L23)

<a id="tests-test_search_schema-py-test_ss02_the_two_schemas_share_no_table_name"></a>
<!-- def: tests/test_search_schema.py::test_SS02_the_two_schemas_share_no_table_name -->
#### `test_SS02_the_two_schemas_share_no_table_name`

- **Mục đích.** (suy từ tên) Kiểm chứng: SS02 the two schemas share no table name.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `isdisjoint`, `tables`, `search_sql`, `scheduling_sql`
- **Khẳng định (tự động dò, 1).** `tables(search_sql()).isdisjoint(tables(scheduling_sql()))`
- **Vị trí.** [tests/test_search_schema.py:28](../../../tests/test_search_schema.py#L28)

<a id="tests-test_search_schema-py-test_ss03_no_foreign_key_crosses_between_the_schemas"></a>
<!-- def: tests/test_search_schema.py::test_SS03_no_foreign_key_crosses_between_the_schemas -->
#### `test_SS03_no_foreign_key_crosses_between_the_schemas`

- **Mục đích.** (suy từ tên) Kiểm chứng: SS03 no foreign key crosses between the schemas.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `tables`, `search_sql`, `findall`, `scheduling_sql`, `any`, `startswith`
- **Khẳng định (tự động dò, 2).** `refs and refs <= own`; `not any((r.startswith('kb_') for r in sched_refs))`
- **Vị trí.** [tests/test_search_schema.py:32](../../../tests/test_search_schema.py#L32)

<a id="tests-test_search_schema-py-test_ss04_search_schema_holds_no_user_data"></a>
<!-- def: tests/test_search_schema.py::test_SS04_search_schema_holds_no_user_data -->
#### `test_SS04_search_schema_holds_no_user_data`

- **Mục đích.** (suy từ tên) Kiểm chứng: SS04 search schema holds no user data.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `search_sql`
- **Khẳng định (tự động dò, 1).** `'owner_id' not in sql and 'user_id' not in sql and ('hashed_password' not in sql)`
- **Vị trí.** [tests/test_search_schema.py:40](../../../tests/test_search_schema.py#L40)

<a id="tests-test_search_schema-py-test_ss05_expected_tables_exist_and_every_fact_table_keeps_its_source"></a>
<!-- def: tests/test_search_schema.py::test_SS05_expected_tables_exist_and_every_fact_table_keeps_its_source -->
#### `test_SS05_expected_tables_exist_and_every_fact_table_keeps_its_source`

- **Mục đích.** (suy từ tên) Kiểm chứng: SS05 expected tables exist and every fact table keeps its source.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `search_sql`, `tables`, `group`, `search`
- **Khẳng định (tự động dò, 2).** `tables(sql) == {'kb_sources', 'kb_faculties', 'kb_departments', 'kb_lecturers', 'kb_programs', 'kb_…`; `'source_id' in block and 'review_status' in block`
- **Vị trí.** [tests/test_search_schema.py:45](../../../tests/test_search_schema.py#L45)

<a id="tests-test_search_schema-py-test_ss06_file_is_idempotent_utf8mb4_and_folded_names_exist"></a>
<!-- def: tests/test_search_schema.py::test_SS06_file_is_idempotent_utf8mb4_and_folded_names_exist -->
#### `test_SS06_file_is_idempotent_utf8mb4_and_folded_names_exist`

- **Mục đích.** (suy từ tên) Kiểm chứng: SS06 file is idempotent utf8mb4 and folded names exist.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `search_sql`, `findall`, `upper`, `count`, `tables`, `group`, `search`
- **Khẳng định (tự động dò, 4).** `re.findall('\\bCREATE TABLE\\b(?! IF NOT EXISTS)', sql) == []`; `'INSERT IGNORE' in sql and 'DROP TABLE' not in sql.upper()`; `sql.count('CHARSET=utf8mb4') == len(tables(sql))`
- **Vị trí.** [tests/test_search_schema.py:54](../../../tests/test_search_schema.py#L54)

<a id="tests-test_search_schema-py-test_ss07_docker_compose_mounts_the_search_schema_next_to_init_sql"></a>
<!-- def: tests/test_search_schema.py::test_SS07_docker_compose_mounts_the_search_schema_next_to_init_sql -->
#### `test_SS07_docker_compose_mounts_the_search_schema_next_to_init_sql`

- **Mục đích.** (suy từ tên) Kiểm chứng: SS07 docker compose mounts the search schema next to init sql.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `read_text`
- **Khẳng định (tự động dò, 2).** `'./init.sql:/docker-entrypoint-initdb.d/init.sql' in compose`; `'../knowledgebase/search_engine_schema.sql:/docker-entrypoint-initdb.d/02_search_engine.sql' in com…`
- **Vị trí.** [tests/test_search_schema.py:63](../../../tests/test_search_schema.py#L63)

<a id="tests-test_security_and_ops-py"></a>
<!-- file: tests/test_security_and_ops.py -->
## `tests/test_security_and_ops.py`

SO: thu hồi token qua restart, log không lộ bí mật, lưu trữ mã hóa, khôi phục phiên, tránh buổi tối, chờ hàng đợi, volume Docker.

- **File:** [tests/test_security_and_ops.py](../../../tests/test_security_and_ops.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/services/inference_queue.py`, `sourceCode/BE/services/security.py`, `sourceCode/BE/services/proposals.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_security_and_ops-py-_account"></a>
<!-- def: tests/test_security_and_ops.py::_account -->
#### `_account`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: account.
- **Input/Output (tự động dò).** Vào: `client`, `name`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `json`, `post`
- **Vị trí.** [tests/test_security_and_ops.py:21](../../../tests/test_security_and_ops.py#L21)

<a id="tests-test_security_and_ops-py-_restart"></a>
<!-- def: tests/test_security_and_ops.py::_restart -->
#### `_restart`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: restart.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `clear_revoked_tokens`
- **Vị trí.** [tests/test_security_and_ops.py:26](../../../tests/test_security_and_ops.py#L26)

<a id="tests-test_security_and_ops-py-test_so01_logout_stays_in_force_after_a_restart"></a>
<!-- def: tests/test_security_and_ops.py::test_SO01_logout_stays_in_force_after_a_restart -->
#### `test_SO01_logout_stays_in_force_after_a_restart`

- **Mục đích.** (suy từ tên) Kiểm chứng: SO01 logout stays in force after a restart.
- **Input/Output (tự động dò).** Vào: `client`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_account`, `post`, `_restart`, `get`, `count`, `query`
- **Khẳng định (tự động dò, 4).** `client.post(f'{AUTH}/logout', headers=headers, json={'refresh_token': refresh}).status_code == 200`; `client.get('/api/v1/user/preferences', headers=headers).status_code == 401`; `client.post(f'{AUTH}/refresh', json={'refresh_token': refresh}).status_code == 401`
- **Vị trí.** [tests/test_security_and_ops.py:30](../../../tests/test_security_and_ops.py#L30)

<a id="tests-test_security_and_ops-py-test_so02_a_rotated_refresh_token_cannot_be_replayed_after_a_restart"></a>
<!-- def: tests/test_security_and_ops.py::test_SO02_a_rotated_refresh_token_cannot_be_replayed_after_a_restart -->
#### `test_SO02_a_rotated_refresh_token_cannot_be_replayed_after_a_restart`

- **Mục đích.** (suy từ tên) Kiểm chứng: SO02 a rotated refresh token cannot be replayed after a restart.
- **Input/Output (tự động dò).** Vào: `client`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_account`, `json`, `post`, `_restart`
- **Khẳng định (tự động dò, 2).** `client.post(f'{AUTH}/refresh', json={'refresh_token': refresh}).status_code == 401`; `client.post(f'{AUTH}/refresh', json={'refresh_token': fresh['refresh_token']}).status_code == 200`
- **Vị trí.** [tests/test_security_and_ops.py:39](../../../tests/test_security_and_ops.py#L39)

<a id="tests-test_security_and_ops-py-test_so03_a_password_change_invalidates_old_tokens_but_not_the_new_ones"></a>
<!-- def: tests/test_security_and_ops.py::test_SO03_a_password_change_invalidates_old_tokens_but_not_the_new_ones -->
#### `test_SO03_a_password_change_invalidates_old_tokens_but_not_the_new_ones`

- **Mục đích.** (suy từ tên) Kiểm chứng: SO03 a password change invalidates old tokens but not the new ones.
- **Input/Output (tự động dò).** Vào: `client`, `db`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_account`, `post`, `_restart`, `get`, `json`, `count`, `query`
- **Khẳng định (tự động dò, 5).** `changed.status_code == 200`; `client.get('/api/v1/user/preferences', headers=headers).status_code == 401`; `client.post(f'{AUTH}/refresh', json={'refresh_token': refresh}).status_code == 401`
- **Vị trí.** [tests/test_security_and_ops.py:47](../../../tests/test_security_and_ops.py#L47)

<a id="tests-test_security_and_ops-py-test_so04_old_databases_get_the_two_new_tables"></a>
<!-- def: tests/test_security_and_ops.py::test_SO04_old_databases_get_the_two_new_tables -->
#### `test_SO04_old_databases_get_the_two_new_tables`

- **Mục đích.** (suy từ tên) Kiểm chứng: SO04 old databases get the two new tables.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `read_text`
- **Khẳng định (tự động dò, 2).** `f'CREATE TABLE IF NOT EXISTS {table}' in migration`; `f'CREATE TABLE {table} (' in (DEPLOY_DIR / 'init.sql').read_text(encoding='utf-8')`
- **Vị trí.** [tests/test_security_and_ops.py:62](../../../tests/test_security_and_ops.py#L62)

<a id="tests-test_security_and_ops-py-_api_client"></a>
<!-- def: tests/test_security_and_ops.py::_api_client -->
#### `_api_client`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: api client.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `importorskip`
- **Vị trí.** [tests/test_security_and_ops.py:69](../../../tests/test_security_and_ops.py#L69)

<a id="tests-test_security_and_ops-py-test_so05_the_app_log_never_contains_secrets_or_chat_text"></a>
<!-- def: tests/test_security_and_ops.py::test_SO05_the_app_log_never_contains_secrets_or_chat_text -->
#### `test_SO05_the_app_log_never_contains_secrets_or_chat_text`

- **Mục đích.** (suy từ tên) Kiểm chứng: SO05 the app log never contains secrets or chat text.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_api_client`, `redact`, `dumps`
- **Khẳng định (tự động dò, 4).** `secret not in text`; `safe['username'] == 'an' and safe['course_code'] == 'CSC1'`; `'hen bac si' not in str(api_client.redact('{"detail": [{"input": "hen bac si"}]}'))`
- **Vị trí.** [tests/test_security_and_ops.py:76](../../../tests/test_security_and_ops.py#L76)

<a id="tests-test_security_and_ops-py-test_so05b_tests_never_touch_the_developers_saved_session"></a>
<!-- def: tests/test_security_and_ops.py::test_SO05b_tests_never_touch_the_developers_saved_session -->
#### `test_SO05b_tests_never_touch_the_developers_saved_session`

- **Mục đích.** (suy từ tên) Kiểm chứng: SO05b tests never touch the developers saved session.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_api_client`
- **Khẳng định (tự động dò, 2).** `str(FE_DIR) not in str(api_client.api.store.filename)`; `FE_DIR not in secure_store.KEY_PATH.parents`
- **Vị trí.** [tests/test_security_and_ops.py:89](../../../tests/test_security_and_ops.py#L89)

<a id="tests-test_security_and_ops-py-test_so06_http_diagnostics_are_off_unless_asked_for"></a>
<!-- def: tests/test_security_and_ops.py::test_SO06_http_diagnostics_are_off_unless_asked_for -->
#### `test_SO06_http_diagnostics_are_off_unless_asked_for`

- **Mục đích.** (suy từ tên) Kiểm chứng: SO06 http diagnostics are off unless asked for.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `read_text`
- **Khẳng định (tự động dò, 1).** `'os.getenv("FE_DEBUG_HTTP", "0") == "1"' in source`
- **Vị trí.** [tests/test_security_and_ops.py:95](../../../tests/test_security_and_ops.py#L95)

<a id="tests-test_security_and_ops-py-fakestore"></a>
<!-- def: tests/test_security_and_ops.py::FakeStore -->
#### `FakeStore`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `FakeStore`.
- **Input/Output (tự động dò).** Method: `exists`, `get`, `put`, `keys`.
- **Vị trí.** [tests/test_security_and_ops.py:100](../../../tests/test_security_and_ops.py#L100)

<a id="tests-test_security_and_ops-py-fakestore-exists"></a>
<!-- def: tests/test_security_and_ops.py::FakeStore.exists -->
#### `FakeStore.exists`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: exists.
- **Input/Output (tự động dò).** Vào: `key`. Ra: có trả giá trị (không khai báo kiểu).
- **Vị trí.** [tests/test_security_and_ops.py:101](../../../tests/test_security_and_ops.py#L101)

<a id="tests-test_security_and_ops-py-fakestore-get"></a>
<!-- def: tests/test_security_and_ops.py::FakeStore.get -->
#### `FakeStore.get`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: get.
- **Input/Output (tự động dò).** Vào: `key`. Ra: có trả giá trị (không khai báo kiểu).
- **Vị trí.** [tests/test_security_and_ops.py:104](../../../tests/test_security_and_ops.py#L104)

<a id="tests-test_security_and_ops-py-fakestore-put"></a>
<!-- def: tests/test_security_and_ops.py::FakeStore.put -->
#### `FakeStore.put`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: put.
- **Input/Output (tự động dò).** Vào: `key`, `record`. Ra: không trả giá trị (tác dụng phụ).
- **Vị trí.** [tests/test_security_and_ops.py:107](../../../tests/test_security_and_ops.py#L107)

<a id="tests-test_security_and_ops-py-fakestore-keys"></a>
<!-- def: tests/test_security_and_ops.py::FakeStore.keys -->
#### `FakeStore.keys`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: keys.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `keys`, `super`
- **Vị trí.** [tests/test_security_and_ops.py:110](../../../tests/test_security_and_ops.py#L110)

<a id="tests-test_security_and_ops-py-test_so07_chat_history_is_encrypted_and_old_files_are_converted"></a>
<!-- def: tests/test_security_and_ops.py::test_SO07_chat_history_is_encrypted_and_old_files_are_converted -->
#### `test_SO07_chat_history_is_encrypted_and_old_files_are_converted`

- **Mục đích.** (suy từ tên) Kiểm chứng: SO07 chat history is encrypted and old files are converted.
- **Input/Output (tự động dò).** Vào: `tmp_path`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `setattr`, `FakeStore`, `seal_plaintext_history`, `dumps`, `load_sessions`, `unseal`, `write_bytes`
- **Khẳng định (tự động dò, 6).** `secure_store.seal_plaintext_history(store) == 1`; `'sessions' not in store['user_1'] and 'khám' not in json.dumps(store, ensure_ascii=False)`; `secure_store.load_sessions(store, 'user_1') == sessions`
- **Vị trí.** [tests/test_security_and_ops.py:114](../../../tests/test_security_and_ops.py#L114)

<a id="tests-test_security_and_ops-py-test_so08_a_saved_session_is_resumed_at_start"></a>
<!-- def: tests/test_security_and_ops.py::test_SO08_a_saved_session_is_resumed_at_start -->
#### `test_SO08_a_saved_session_is_resumed_at_start`

- **Mục đích.** (suy từ tên) Kiểm chứng: SO08 a saved session is resumed at start.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `read_text`
- **Khẳng định (tự động dò, 1).** `'self.resume_session()' in source and 'api.get_preferences(on_success=self._on_session_restored' in…`
- **Vị trí.** [tests/test_security_and_ops.py:128](../../../tests/test_security_and_ops.py#L128)

<a id="tests-test_security_and_ops-py-test_so09_avoiding_the_evening_counts_any_overlap"></a>
<!-- def: tests/test_security_and_ops.py::test_SO09_avoiding_the_evening_counts_any_overlap -->
#### `test_SO09_avoiding_the_evening_counts_any_overlap`

- **Mục đích.** (suy từ tên) Kiểm chứng: SO09 avoiding the evening counts any overlap.
- **Input/Output (tự động dò).** Vào: `start`, `minutes`, `in_evening`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `datetime`, `_score`, `TimeSlot`, `timedelta`
- **Khẳng định (tự động dò, 1).** `(score == 3.0) is in_evening`
- **Vị trí.** [tests/test_security_and_ops.py:135](../../../tests/test_security_and_ops.py#L135)

<a id="tests-test_security_and_ops-py-test_so10_the_queue_wait_is_configurable_within_limits"></a>
<!-- def: tests/test_security_and_ops.py::test_SO10_the_queue_wait_is_configurable_within_limits -->
#### `test_SO10_the_queue_wait_is_configurable_within_limits`

- **Mục đích.** (suy từ tên) Kiểm chứng: SO10 the queue wait is configurable within limits.
- **Input/Output (tự động dò).** Vào: `monkeypatch`, `raw`, `expected`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `setenv`, `read_queue_wait_seconds`
- **Khẳng định (tự động dò, 1).** `inference_queue.read_queue_wait_seconds() == expected`
- **Vị trí.** [tests/test_security_and_ops.py:142](../../../tests/test_security_and_ops.py#L142)

<a id="tests-test_security_and_ops-py-test_so11_docker_keeps_data_and_finds_the_academic_files"></a>
<!-- def: tests/test_security_and_ops.py::test_SO11_docker_keeps_data_and_finds_the_academic_files -->
#### `test_SO11_docker_keeps_data_and_finds_the_academic_files`

- **Mục đích.** (suy từ tên) Kiểm chứng: SO11 docker keeps data and finds the academic files.
- **Input/Output (tự động dò).** Vào: `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `read_text`, `split`, `_academic_seed_dirs`, `Path`, `setenv`
- **Khẳng định (tự động dò, 4).** `line in compose`; `'data/rag/' in ignored and 'logs/' in ignored`; `_academic_seed_dirs(Path('/app/main.py')) == (None, None)`
- **Vị trí.** [tests/test_security_and_ops.py:147](../../../tests/test_security_and_ops.py#L147)

<a id="tests-test_security_matrix-py"></a>
<!-- file: tests/test_security_matrix.py -->
## `tests/test_security_matrix.py`

SEC: ma trận bảo mật (truy cập chéo user, token, đầu vào).

- **File:** [tests/test_security_matrix.py](../../../tests/test_security_matrix.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/services/privacy.py`, `sourceCode/BE/services/security.py`, `sourceCode/BE/services/nlu.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_security_matrix-py-_commit"></a>
<!-- def: tests/test_security_matrix.py::_commit -->
#### `_commit`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: commit.
- **Input/Output (tự động dò).** Vào: `client`, `acc`, `rows`, `batch_id`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `class_row`, `post`
- **Vị trí.** [tests/test_security_matrix.py:24](../../../tests/test_security_matrix.py#L24)

<a id="tests-test_security_matrix-py-_make_token"></a>
<!-- def: tests/test_security_matrix.py::_make_token -->
#### `_make_token`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: make token.
- **Input/Output (tự động dò).** Vào: `user_id`, `secret`, `exp_delta`, `alg`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `timedelta`, `now`, `encode`
- **Vị trí.** [tests/test_security_matrix.py:34](../../../tests/test_security_matrix.py#L34)

<a id="tests-test_security_matrix-py-test_sec01_anonymous_access_rejected"></a>
<!-- def: tests/test_security_matrix.py::test_SEC01_anonymous_access_rejected -->
#### `test_SEC01_anonymous_access_rejected`

- **Mục đích.** (docstring) Contract: every protected endpoint returns 401 without Authorization header.
- **Input/Output (tự động dò).** Vào: `client`, `method`, `path`, `body`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `getattr`, `upper`
- **Khẳng định (tự động dò, 1).** `res.status_code == 401`
- **Vị trí.** [tests/test_security_matrix.py:51](../../../tests/test_security_matrix.py#L51)

<a id="tests-test_security_matrix-py-test_sec02_garbage_bearer_token_is_401"></a>
<!-- def: tests/test_security_matrix.py::test_SEC02_garbage_bearer_token_is_401 -->
#### `test_SEC02_garbage_bearer_token_is_401`

- **Mục đích.** (docstring) Contract: malformed bearer token returns 401.
- **Input/Output (tự động dò).** Vào: `client`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `get`
- **Khẳng định (tự động dò, 1).** `res.status_code == 401`
- **Vị trí.** [tests/test_security_matrix.py:59](../../../tests/test_security_matrix.py#L59)

<a id="tests-test_security_matrix-py-test_sec03_alg_none_jwt_rejected"></a>
<!-- def: tests/test_security_matrix.py::test_SEC03_alg_none_jwt_rejected -->
#### `test_SEC03_alg_none_jwt_rejected`

- **Mục đích.** (docstring) Contract: JWT signed with alg=none must be rejected.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `encode`, `now`, `timedelta`, `get`
- **Khẳng định (tự động dò, 1).** `res.status_code == 401`
- **Vị trí.** [tests/test_security_matrix.py:67](../../../tests/test_security_matrix.py#L67)

<a id="tests-test_security_matrix-py-test_sec04_wrong_secret_jwt_rejected"></a>
<!-- def: tests/test_security_matrix.py::test_SEC04_wrong_secret_jwt_rejected -->
#### `test_SEC04_wrong_secret_jwt_rejected`

- **Mục đích.** (docstring) Contract: JWT signed with wrong secret returns 401.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_make_token`, `get`
- **Khẳng định (tự động dò, 1).** `res.status_code == 401`
- **Vị trí.** [tests/test_security_matrix.py:80](../../../tests/test_security_matrix.py#L80)

<a id="tests-test_security_matrix-py-test_sec05_expired_token_is_401"></a>
<!-- def: tests/test_security_matrix.py::test_SEC05_expired_token_is_401 -->
#### `test_SEC05_expired_token_is_401`

- **Mục đích.** (docstring) Contract: expired JWT returns 401 even with valid signature.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `create_access_token`, `timedelta`, `get`
- **Khẳng định (tự động dò, 1).** `res.status_code == 401`
- **Vị trí.** [tests/test_security_matrix.py:89](../../../tests/test_security_matrix.py#L89)

<a id="tests-test_security_matrix-py-test_sec06_token_for_nonexistent_user_is_401"></a>
<!-- def: tests/test_security_matrix.py::test_SEC06_token_for_nonexistent_user_is_401 -->
#### `test_SEC06_token_for_nonexistent_user_is_401`

- **Mục đích.** (docstring) Contract: valid-looking JWT for user that doesn't exist returns 401.
- **Input/Output (tự động dò).** Vào: `client`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `create_access_token`, `get`
- **Khẳng định (tự động dò, 1).** `res.status_code == 401`
- **Vị trí.** [tests/test_security_matrix.py:98](../../../tests/test_security_matrix.py#L98)

<a id="tests-test_security_matrix-py-test_sec07_idor_proposal_confirm"></a>
<!-- def: tests/test_security_matrix.py::test_SEC07_idor_proposal_confirm -->
#### `test_SEC07_idor_proposal_confirm`

- **Mục đích.** (docstring) Contract: Bob confirming Alice's proposal returns 404 (anti-IDOR).
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `bob`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `llm`, `reply`, `get`, `json`, `understand`, `skip`, `post`
- **Khẳng định (tự động dò, 1).** `res.status_code == 404`
- **Vị trí.** [tests/test_security_matrix.py:107](../../../tests/test_security_matrix.py#L107)

<a id="tests-test_security_matrix-py-test_sec08_idor_proposal_reject"></a>
<!-- def: tests/test_security_matrix.py::test_SEC08_idor_proposal_reject -->
#### `test_SEC08_idor_proposal_reject`

- **Mục đích.** (docstring) Contract: Bob rejecting Alice's proposal returns 404.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `bob`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `llm`, `reply`, `get`, `json`, `understand`, `skip`, `post`
- **Khẳng định (tự động dò, 1).** `res.status_code == 404`
- **Vị trí.** [tests/test_security_matrix.py:122](../../../tests/test_security_matrix.py#L122)

<a id="tests-test_security_matrix-py-test_sec09_idor_reminder_audit_isolated"></a>
<!-- def: tests/test_security_matrix.py::test_SEC09_idor_reminder_audit_isolated -->
#### `test_SEC09_idor_reminder_audit_isolated`

- **Mục đích.** (docstring) Contract: Bob's audit trail is always empty even if Alice has reminders.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `bob`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_commit`, `get`, `json`, `put`
- **Khẳng định (tự động dò, 1).** `bob_audit == []`
- **Vị trí.** [tests/test_security_matrix.py:137](../../../tests/test_security_matrix.py#L137)

<a id="tests-test_security_matrix-py-test_sec10_idor_reminder_put"></a>
<!-- def: tests/test_security_matrix.py::test_SEC10_idor_reminder_put -->
#### `test_SEC10_idor_reminder_put`

- **Mục đích.** (docstring) Contract: Bob PUT /reminders/{alice_event_id} returns 404.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `bob`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_commit`, `get`, `json`, `skip`, `put`
- **Khẳng định (tự động dò, 1).** `result.status_code == 404`
- **Vị trí.** [tests/test_security_matrix.py:149](../../../tests/test_security_matrix.py#L149)

<a id="tests-test_security_matrix-py-test_sec11_password_hashes_are_salted"></a>
<!-- def: tests/test_security_matrix.py::test_SEC11_password_hashes_are_salted -->
#### `test_SEC11_password_hashes_are_salted`

- **Mục đích.** (docstring) Contract: bcrypt salted hash means same input produces different digests.
- **Input/Output (tự động dò).** Vào: `client`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `hash_password`, `verify_password`
- **Khẳng định (tự động dò, 3).** `h1 != h2`; `security.verify_password('my_secret_pass', h1)`; `security.verify_password('my_secret_pass', h2)`
- **Vị trí.** [tests/test_security_matrix.py:162](../../../tests/test_security_matrix.py#L162)

<a id="tests-test_security_matrix-py-test_sec12_wrong_password_does_not_verify"></a>
<!-- def: tests/test_security_matrix.py::test_SEC12_wrong_password_does_not_verify -->
#### `test_SEC12_wrong_password_does_not_verify`

- **Mục đích.** (docstring) Contract: verify_password returns False for wrong password.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `hash_password`, `verify_password`
- **Khẳng định (tự động dò, 1).** `not security.verify_password('wrong_password', h)`
- **Vị trí.** [tests/test_security_matrix.py:172](../../../tests/test_security_matrix.py#L172)

<a id="tests-test_security_matrix-py-test_sec13_corrupted_hash_returns_false_not_exception"></a>
<!-- def: tests/test_security_matrix.py::test_SEC13_corrupted_hash_returns_false_not_exception -->
#### `test_SEC13_corrupted_hash_returns_false_not_exception`

- **Mục đích.** (docstring) Contract: verify_password with junk hash returns False, not exception.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `verify_password`
- **Khẳng định (tự động dò, 1).** `result is False`
- **Vị trí.** [tests/test_security_matrix.py:179](../../../tests/test_security_matrix.py#L179)

<a id="tests-test_security_matrix-py-test_sec14_llm_endpoint_allowlist"></a>
<!-- def: tests/test_security_matrix.py::test_SEC14_llm_endpoint_allowlist -->
#### `test_SEC14_llm_endpoint_allowlist`

- **Mục đích.** (docstring) Contract: is_private_endpoint correctly classifies LLM server URLs.
- **Input/Output (tự động dò).** Vào: `url`, `expected`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `is_private_endpoint`
- **Khẳng định (tự động dò, 1).** `privacy.is_private_endpoint(url) is expected`
- **Vị trí.** [tests/test_security_matrix.py:197](../../../tests/test_security_matrix.py#L197)

<a id="tests-test_security_matrix-py-test_sec15_public_llm_refused_at_call_time"></a>
<!-- def: tests/test_security_matrix.py::test_SEC15_public_llm_refused_at_call_time -->
#### `test_SEC15_public_llm_refused_at_call_time`

- **Mục đích.** (docstring) Contract: if VLLM_ENDPOINT is public, assert_private_endpoint raises, triggering fallback.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `setattr`, `llm`, `reply`, `json`, `understand`
- **Khẳng định (tự động dò, 2).** `seen == []`; `n['fallback_mode'] is True`
- **Vị trí.** [tests/test_security_matrix.py:203](../../../tests/test_security_matrix.py#L203)

<a id="tests-test_security_matrix-py-test_sec16_email_redacted_from_prompt"></a>
<!-- def: tests/test_security_matrix.py::test_SEC16_email_redacted_from_prompt -->
#### `test_SEC16_email_redacted_from_prompt`

- **Mục đích.** (docstring) Contract: sanitize_prompt removes email addresses.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `sanitize_prompt`
- **Khẳng định (tự động dò, 2).** `'<email>' not in out`; `'[email]' in out`
- **Vị trí.** [tests/test_security_matrix.py:215](../../../tests/test_security_matrix.py#L215)

<a id="tests-test_security_matrix-py-test_sec17_phone_redacted_from_prompt"></a>
<!-- def: tests/test_security_matrix.py::test_SEC17_phone_redacted_from_prompt -->
#### `test_SEC17_phone_redacted_from_prompt`

- **Mục đích.** (docstring) Contract: sanitize_prompt removes Vietnamese phone numbers.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `sanitize_prompt`
- **Khẳng định (tự động dò, 2).** `'0901234567' not in out`; `'[phone]' in out`
- **Vị trí.** [tests/test_security_matrix.py:223](../../../tests/test_security_matrix.py#L223)

<a id="tests-test_security_matrix-py-test_sec18_url_redacted_from_prompt"></a>
<!-- def: tests/test_security_matrix.py::test_SEC18_url_redacted_from_prompt -->
#### `test_SEC18_url_redacted_from_prompt`

- **Mục đích.** (docstring) Contract: sanitize_prompt removes HTTP URLs.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `sanitize_prompt`
- **Khẳng định (tự động dò, 2).** `'evil.io' not in out`; `'[url]' in out`
- **Vị trí.** [tests/test_security_matrix.py:231](../../../tests/test_security_matrix.py#L231)

<a id="tests-test_security_matrix-py-test_sec19_long_prompt_truncated"></a>
<!-- def: tests/test_security_matrix.py::test_SEC19_long_prompt_truncated -->
#### `test_SEC19_long_prompt_truncated`

- **Mục đích.** (docstring) Contract: sanitize_prompt enforces max_chars hard limit.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `sanitize_prompt`
- **Khẳng định (tự động dò, 1).** `len(out) <= 500`
- **Vị trí.** [tests/test_security_matrix.py:239](../../../tests/test_security_matrix.py#L239)

<a id="tests-test_security_matrix-py-test_sec20_encrypt_decrypt_roundtrip"></a>
<!-- def: tests/test_security_matrix.py::test_SEC20_encrypt_decrypt_roundtrip -->
#### `test_SEC20_encrypt_decrypt_roundtrip`

- **Mục đích.** (docstring) Contract: encrypt_text then decrypt_text recovers the original.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `encrypt_text`, `decrypt_text`
- **Khẳng định (tự động dò, 2).** `plain not in encrypted`; `privacy.decrypt_text(encrypted) == plain`
- **Vị trí.** [tests/test_security_matrix.py:246](../../../tests/test_security_matrix.py#L246)

<a id="tests-test_security_matrix-py-test_sec21_corrupted_ciphertext_returns_none"></a>
<!-- def: tests/test_security_matrix.py::test_SEC21_corrupted_ciphertext_returns_none -->
#### `test_SEC21_corrupted_ciphertext_returns_none`

- **Mục đích.** (docstring) Contract: decrypt_text with garbage input returns None, not exception.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `decrypt_text`
- **Khẳng định (tự động dò, 1).** `result is None`
- **Vị trí.** [tests/test_security_matrix.py:255](../../../tests/test_security_matrix.py#L255)

<a id="tests-test_security_matrix-py-test_sec22_import_is_owner_isolated"></a>
<!-- def: tests/test_security_matrix.py::test_SEC22_import_is_owner_isolated -->
#### `test_SEC22_import_is_owner_isolated`

- **Mục đích.** (docstring) Contract: Bob's commit does not affect Alice's event list.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `bob`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_commit`, `class_row`, `get`, `json`, `isdisjoint`
- **Khẳng định (tự động dò, 1).** `alice_ids.isdisjoint(bob_ids)`
- **Vị trí.** [tests/test_security_matrix.py:262](../../../tests/test_security_matrix.py#L262)

<a id="tests-test_security_matrix-py-test_sec23_login_error_indistinguishable"></a>
<!-- def: tests/test_security_matrix.py::test_SEC23_login_error_indistinguishable -->
#### `test_SEC23_login_error_indistinguishable`

- **Mục đích.** (docstring) Contract: bad-user and bad-password give identical error response bodies.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `json`, `post`
- **Khẳng định (tự động dò, 1).** `r1 == r2`
- **Vị trí.** [tests/test_security_matrix.py:291](../../../tests/test_security_matrix.py#L291)

<a id="tests-test_security_matrix-py-test_sec24_duplicate_registration_is_409"></a>
<!-- def: tests/test_security_matrix.py::test_SEC24_duplicate_registration_is_409 -->
#### `test_SEC24_duplicate_registration_is_409`

- **Mục đích.** (docstring) Contract: registering an existing username returns 409 Conflict.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `post`
- **Khẳng định (tự động dò, 1).** `res.status_code == 409`
- **Vị trí.** [tests/test_security_matrix.py:301](../../../tests/test_security_matrix.py#L301)

<a id="tests-test_security_matrix-py-test_sec25_short_password_rejected"></a>
<!-- def: tests/test_security_matrix.py::test_SEC25_short_password_rejected -->
#### `test_SEC25_short_password_rejected`

- **Mục đích.** (docstring) Contract: password shorter than minimum is rejected with 422.
- **Input/Output (tự động dò).** Vào: `client`, `pw`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `post`
- **Khẳng định (tự động dò, 1).** `res.status_code == 422`
- **Vị trí.** [tests/test_security_matrix.py:311](../../../tests/test_security_matrix.py#L311)

<a id="tests-test_security_matrix-py-test_sec26_short_username_rejected"></a>
<!-- def: tests/test_security_matrix.py::test_SEC26_short_username_rejected -->
#### `test_SEC26_short_username_rejected`

- **Mục đích.** (docstring) Contract: username shorter than minimum is rejected with 422.
- **Input/Output (tự động dò).** Vào: `client`, `uname`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `post`
- **Khẳng định (tự động dò, 1).** `res.status_code == 422`
- **Vị trí.** [tests/test_security_matrix.py:321](../../../tests/test_security_matrix.py#L321)

<a id="tests-test_security_matrix-py-test_sec27_basic_auth_scheme_rejected"></a>
<!-- def: tests/test_security_matrix.py::test_SEC27_basic_auth_scheme_rejected -->
#### `test_SEC27_basic_auth_scheme_rejected`

- **Mục đích.** (docstring) Contract: Basic auth scheme is not accepted for JWT endpoints.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `b64encode`, `decode`, `get`
- **Khẳng định (tự động dò, 1).** `res.status_code == 401`
- **Vị trí.** [tests/test_security_matrix.py:330](../../../tests/test_security_matrix.py#L330)

<a id="tests-test_security_matrix-py-test_sec28_control_chars_removed_from_prompt"></a>
<!-- def: tests/test_security_matrix.py::test_SEC28_control_chars_removed_from_prompt -->
#### `test_SEC28_control_chars_removed_from_prompt`

- **Mục đích.** (docstring) Contract: sanitize_prompt strips null bytes and control characters.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `sanitize_prompt`
- **Khẳng định (tự động dò, 2).** `'\x00' not in out`; `'\x1b' not in out`
- **Vị trí.** [tests/test_security_matrix.py:340](../../../tests/test_security_matrix.py#L340)

<a id="tests-test_security_matrix-py-test_sec29_unicode_normalization_applied"></a>
<!-- def: tests/test_security_matrix.py::test_SEC29_unicode_normalization_applied -->
#### `test_SEC29_unicode_normalization_applied`

- **Mục đích.** (docstring) Contract: NFC normalization ensures canonical Unicode form.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `normalize`, `sanitize_prompt`, `is_normalized`
- **Khẳng định (tự động dò, 1).** `unicodedata.is_normalized('NFC', out)`
- **Vị trí.** [tests/test_security_matrix.py:348](../../../tests/test_security_matrix.py#L348)

<a id="tests-test_security_matrix-py-test_sec30_audit_trail_owner_isolated"></a>
<!-- def: tests/test_security_matrix.py::test_SEC30_audit_trail_owner_isolated -->
#### `test_SEC30_audit_trail_owner_isolated`

- **Mục đích.** (docstring) Contract: GET /reminders/audit returns only the authenticated user's data.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `bob`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `post`, `class_row`, `get`, `json`, `put`, `isdisjoint`
- **Khẳng định (tự động dò, 1).** `alice_eids.isdisjoint(bob_eids)`
- **Vị trí.** [tests/test_security_matrix.py:358](../../../tests/test_security_matrix.py#L358)

<a id="tests-test_security_matrix-py-test_sec31_jwt_sub_non_numeric_rejected"></a>
<!-- def: tests/test_security_matrix.py::test_SEC31_jwt_sub_non_numeric_rejected -->
#### `test_SEC31_jwt_sub_non_numeric_rejected`

- **Mục đích.** (docstring) Contract: JWT with non-numeric sub claim returns 401.
- **Input/Output (tự động dò).** Vào: `client`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `encode`, `now`, `timedelta`, `get`
- **Khẳng định (tự động dò, 1).** `res.status_code == 401`
- **Vị trí.** [tests/test_security_matrix.py:382](../../../tests/test_security_matrix.py#L382)

<a id="tests-test_security_matrix-py-test_sec32_sql_injection_in_search_query_is_handled"></a>
<!-- def: tests/test_security_matrix.py::test_SEC32_sql_injection_in_search_query_is_handled -->
#### `test_SEC32_sql_injection_in_search_query_is_handled`

- **Mục đích.** (docstring) Contract: SQL injection in search query param does not cause 500.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `get`
- **Khẳng định (tự động dò, 1).** `res.status_code in (200, 422)`
- **Vị trí.** [tests/test_security_matrix.py:395](../../../tests/test_security_matrix.py#L395)

<a id="tests-test_security_matrix-py-test_sec33_oversized_reminder_offset_rejected"></a>
<!-- def: tests/test_security_matrix.py::test_SEC33_oversized_reminder_offset_rejected -->
#### `test_SEC33_oversized_reminder_offset_rejected`

- **Mục đích.** (docstring) Contract: offset_minutes > 7*24*60 returns 422.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `post`, `class_row`, `get`, `json`, `skip`, `put`
- **Khẳng định (tự động dò, 1).** `res2.status_code == 422`
- **Vị trí.** [tests/test_security_matrix.py:408](../../../tests/test_security_matrix.py#L408)

<a id="tests-test_security_matrix-py-test_sec34_negative_reminder_offset_rejected"></a>
<!-- def: tests/test_security_matrix.py::test_SEC34_negative_reminder_offset_rejected -->
#### `test_SEC34_negative_reminder_offset_rejected`

- **Mục đích.** (docstring) Contract: negative offset_minutes returns 422.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `post`, `class_row`, `get`, `json`, `skip`, `put`
- **Khẳng định (tự động dò, 1).** `res2.status_code == 422`
- **Vị trí.** [tests/test_security_matrix.py:426](../../../tests/test_security_matrix.py#L426)

<a id="tests-test_security_matrix-py-test_sec35_rag_index_per_user"></a>
<!-- def: tests/test_security_matrix.py::test_SEC35_rag_index_per_user -->
#### `test_SEC35_rag_index_per_user`

- **Mục đích.** (docstring) Contract: Bob cannot retrieve content indexed by Alice.
- **Input/Output (tự động dò).** Vào: `client`, `alice`, `bob`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `post`, `encode`
- **Khẳng định (tự động dò, 1).** `res.status_code in (200, 422)`
- **Vị trí.** [tests/test_security_matrix.py:444](../../../tests/test_security_matrix.py#L444)

<a id="tests-test_split_task-py"></a>
<!-- file: tests/test_split_task.py -->
## `tests/test_split_task.py`

Độ chính xác `split_task` (thuật toán tham lam đệ quy).

- **File:** [tests/test_split_task.py](../../../tests/test_split_task.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/services/proposals.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_split_task-py-gap"></a>
<!-- def: tests/test_split_task.py::gap -->
#### `gap`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: gap.
- **Input/Output (tự động dò).** Vào: `start_min` (`int`), `length_min` (`int`). Ra: `TimeSlot`.
- **Lời gọi theo thứ tự (tự động dò).** `timedelta`, `TimeSlot`
- **Vị trí.** [tests/test_split_task.py:30](../../../tests/test_split_task.py#L30)

<a id="tests-test_split_task-py-minutes"></a>
<!-- def: tests/test_split_task.py::minutes -->
#### `minutes`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: minutes.
- **Input/Output (tự động dò).** Vào: `slots` (`list[TimeSlot]`). Ra: `list[int]`.
- **Lời gọi theo thứ tự (tự động dò).** `duration_minutes`
- **Vị trí.** [tests/test_split_task.py:35](../../../tests/test_split_task.py#L35)

<a id="tests-test_split_task-py-random_instance"></a>
<!-- def: tests/test_split_task.py::random_instance -->
#### `random_instance`

- **Mục đích.** (docstring) 1-6 disjoint gaps on the 15-minute grid, remaining 15..720, cap 30..240 (all multiples of 15).
- **Input/Output (tự động dò).** Vào: `rng` (`random.Random`). Ra: `tuple[list[TimeSlot], int, int]`.
- **Lời gọi theo thứ tự (tự động dò).** `randint`, `append`, `gap`
- **Vị trí.** [tests/test_split_task.py:39](../../../tests/test_split_task.py#L39)

<a id="tests-test_split_task-py-inside_a_gap"></a>
<!-- def: tests/test_split_task.py::inside_a_gap -->
#### `inside_a_gap`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: inside a gap.
- **Input/Output (tự động dò).** Vào: `piece` (`TimeSlot`), `gaps` (`list[TimeSlot]`). Ra: `bool`.
- **Lời gọi theo thứ tự (tự động dò).** `any`
- **Vị trí.** [tests/test_split_task.py:50](../../../tests/test_split_task.py#L50)

<a id="tests-test_split_task-py-testknownanswers"></a>
<!-- def: tests/test_split_task.py::TestKnownAnswers -->
#### `TestKnownAnswers`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `TestKnownAnswers`.
- **Input/Output (tự động dò).** Method: `test_zero_remaining_returns_empty`, `test_fits_in_one_gap_single_piece`, `test_cap_forces_two_pieces_from_one_gap`, `test_two_small_gaps_are_combined`, `test_pieces_come_back_in_time_order`, `test_not_enough_free_time_returns_none`, `test_no_gaps_returns_none`, `test_gap_shorter_than_min_block_is_unusable`, `test_gap_length_not_multiple_of_15_is_floored`, `test_exactly_max_pieces_is_allowed`, `test_more_than_max_pieces_returns_none`, `test_does_not_mutate_input`, `test_deterministic`, `test_leaves_usable_last_piece_instead_of_sliver`.
- **Vị trí.** [tests/test_split_task.py:55](../../../tests/test_split_task.py#L55)

<a id="tests-test_split_task-py-testknownanswers-test_zero_remaining_returns_empty"></a>
<!-- def: tests/test_split_task.py::TestKnownAnswers.test_zero_remaining_returns_empty -->
#### `TestKnownAnswers.test_zero_remaining_returns_empty`

- **Mục đích.** (suy từ tên) Kiểm chứng: zero remaining returns empty.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `split_task`, `gap`
- **Khẳng định (tự động dò, 1).** `split_task([gap(0, 120)], 0, 120) == []`
- **Vị trí.** [tests/test_split_task.py:56](../../../tests/test_split_task.py#L56)

<a id="tests-test_split_task-py-testknownanswers-test_fits_in_one_gap_single_piece"></a>
<!-- def: tests/test_split_task.py::TestKnownAnswers.test_fits_in_one_gap_single_piece -->
#### `TestKnownAnswers.test_fits_in_one_gap_single_piece`

- **Mục đích.** (suy từ tên) Kiểm chứng: fits in one gap single piece.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `split_task`, `gap`, `minutes`
- **Khẳng định (tự động dò, 1).** `out is not None and minutes(out) == [120] and (out[0].start == BASE)`
- **Vị trí.** [tests/test_split_task.py:59](../../../tests/test_split_task.py#L59)

<a id="tests-test_split_task-py-testknownanswers-test_cap_forces_two_pieces_from_one_gap"></a>
<!-- def: tests/test_split_task.py::TestKnownAnswers.test_cap_forces_two_pieces_from_one_gap -->
#### `TestKnownAnswers.test_cap_forces_two_pieces_from_one_gap`

- **Mục đích.** (suy từ tên) Kiểm chứng: cap forces two pieces from one gap.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `split_task`, `gap`, `sum`, `minutes`, `max`
- **Khẳng định (tự động dò, 1).** `out is not None and sum(minutes(out)) == 180 and (max(minutes(out)) <= 90)`
- **Vị trí.** [tests/test_split_task.py:63](../../../tests/test_split_task.py#L63)

<a id="tests-test_split_task-py-testknownanswers-test_two_small_gaps_are_combined"></a>
<!-- def: tests/test_split_task.py::TestKnownAnswers.test_two_small_gaps_are_combined -->
#### `TestKnownAnswers.test_two_small_gaps_are_combined`

- **Mục đích.** (suy từ tên) Kiểm chứng: two small gaps are combined.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `split_task`, `gap`, `minutes`
- **Khẳng định (tự động dò, 1).** `out is not None and minutes(out) == [60, 60]`
- **Vị trí.** [tests/test_split_task.py:67](../../../tests/test_split_task.py#L67)

<a id="tests-test_split_task-py-testknownanswers-test_pieces_come_back_in_time_order"></a>
<!-- def: tests/test_split_task.py::TestKnownAnswers.test_pieces_come_back_in_time_order -->
#### `TestKnownAnswers.test_pieces_come_back_in_time_order`

- **Mục đích.** (suy từ tên) Kiểm chứng: pieces come back in time order.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `split_task`, `gap`, `sorted`
- **Khẳng định (tự động dò, 1).** `out is not None and [p.start for p in out] == sorted((p.start for p in out))`
- **Vị trí.** [tests/test_split_task.py:71](../../../tests/test_split_task.py#L71)

<a id="tests-test_split_task-py-testknownanswers-test_not_enough_free_time_returns_none"></a>
<!-- def: tests/test_split_task.py::TestKnownAnswers.test_not_enough_free_time_returns_none -->
#### `TestKnownAnswers.test_not_enough_free_time_returns_none`

- **Mục đích.** (suy từ tên) Kiểm chứng: not enough free time returns none.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `split_task`, `gap`
- **Khẳng định (tự động dò, 1).** `split_task([gap(0, 60), gap(120, 30)], 120, 120) is None`
- **Vị trí.** [tests/test_split_task.py:75](../../../tests/test_split_task.py#L75)

<a id="tests-test_split_task-py-testknownanswers-test_no_gaps_returns_none"></a>
<!-- def: tests/test_split_task.py::TestKnownAnswers.test_no_gaps_returns_none -->
#### `TestKnownAnswers.test_no_gaps_returns_none`

- **Mục đích.** (suy từ tên) Kiểm chứng: no gaps returns none.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `split_task`
- **Khẳng định (tự động dò, 1).** `split_task([], 60, 120) is None`
- **Vị trí.** [tests/test_split_task.py:78](../../../tests/test_split_task.py#L78)

<a id="tests-test_split_task-py-testknownanswers-test_gap_shorter_than_min_block_is_unusable"></a>
<!-- def: tests/test_split_task.py::TestKnownAnswers.test_gap_shorter_than_min_block_is_unusable -->
#### `TestKnownAnswers.test_gap_shorter_than_min_block_is_unusable`

- **Mục đích.** (suy từ tên) Kiểm chứng: gap shorter than min block is unusable.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `split_task`, `gap`
- **Khẳng định (tự động dò, 1).** `split_task([gap(0, 15)], 60, 120) is None`
- **Vị trí.** [tests/test_split_task.py:81](../../../tests/test_split_task.py#L81)

<a id="tests-test_split_task-py-testknownanswers-test_gap_length_not_multiple_of_15_is_floored"></a>
<!-- def: tests/test_split_task.py::TestKnownAnswers.test_gap_length_not_multiple_of_15_is_floored -->
#### `TestKnownAnswers.test_gap_length_not_multiple_of_15_is_floored`

- **Mục đích.** (suy từ tên) Kiểm chứng: gap length not multiple of 15 is floored.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `split_task`, `gap`, `sum`, `minutes`
- **Khẳng định (tự động dò, 1).** `out is not None and sum(minutes(out)) == 45`
- **Vị trí.** [tests/test_split_task.py:84](../../../tests/test_split_task.py#L84)

<a id="tests-test_split_task-py-testknownanswers-test_exactly_max_pieces_is_allowed"></a>
<!-- def: tests/test_split_task.py::TestKnownAnswers.test_exactly_max_pieces_is_allowed -->
#### `TestKnownAnswers.test_exactly_max_pieces_is_allowed`

- **Mục đích.** (suy từ tên) Kiểm chứng: exactly max pieces is allowed.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `gap`, `split_task`
- **Khẳng định (tự động dò, 1).** `out is not None and len(out) == MAX_PIECES`
- **Vị trí.** [tests/test_split_task.py:88](../../../tests/test_split_task.py#L88)

<a id="tests-test_split_task-py-testknownanswers-test_more_than_max_pieces_returns_none"></a>
<!-- def: tests/test_split_task.py::TestKnownAnswers.test_more_than_max_pieces_returns_none -->
#### `TestKnownAnswers.test_more_than_max_pieces_returns_none`

- **Mục đích.** (suy từ tên) Kiểm chứng: more than max pieces returns none.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `gap`, `split_task`
- **Khẳng định (tự động dò, 1).** `split_task(gaps, 30 * (MAX_PIECES + 1), 30) is None`
- **Vị trí.** [tests/test_split_task.py:93](../../../tests/test_split_task.py#L93)

<a id="tests-test_split_task-py-testknownanswers-test_does_not_mutate_input"></a>
<!-- def: tests/test_split_task.py::TestKnownAnswers.test_does_not_mutate_input -->
#### `TestKnownAnswers.test_does_not_mutate_input`

- **Mục đích.** (suy từ tên) Kiểm chứng: does not mutate input.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `gap`, `split_task`
- **Khẳng định (tự động dò, 1).** `gaps == before`
- **Vị trí.** [tests/test_split_task.py:97](../../../tests/test_split_task.py#L97)

<a id="tests-test_split_task-py-testknownanswers-test_deterministic"></a>
<!-- def: tests/test_split_task.py::TestKnownAnswers.test_deterministic -->
#### `TestKnownAnswers.test_deterministic`

- **Mục đích.** (suy từ tên) Kiểm chứng: deterministic.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `gap`, `split_task`
- **Khẳng định (tự động dò, 1).** `split_task(gaps, 150, 60) == split_task(gaps, 150, 60)`
- **Vị trí.** [tests/test_split_task.py:103](../../../tests/test_split_task.py#L103)

<a id="tests-test_split_task-py-testknownanswers-test_leaves_usable_last_piece_instead_of_sliver"></a>
<!-- def: tests/test_split_task.py::TestKnownAnswers.test_leaves_usable_last_piece_instead_of_sliver -->
#### `TestKnownAnswers.test_leaves_usable_last_piece_instead_of_sliver`

- **Mục đích.** (suy từ tên) Kiểm chứng: leaves usable last piece instead of sliver.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `split_task`, `gap`, `sorted`, `minutes`
- **Khẳng định (tự động dò, 1).** `out is not None and sorted(minutes(out)) == [30, 75]`
- **Vị trí.** [tests/test_split_task.py:107](../../../tests/test_split_task.py#L107)

<a id="tests-test_split_task-py-testcharacterization"></a>
<!-- def: tests/test_split_task.py::TestCharacterization -->
#### `TestCharacterization`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `TestCharacterization`.
- **Input/Output (tự động dò).** Method: `test_trailing_sliver_below_min_block_can_remain`.
- **Vị trí.** [tests/test_split_task.py:114](../../../tests/test_split_task.py#L114)

<a id="tests-test_split_task-py-testcharacterization-test_trailing_sliver_below_min_block_can_remain"></a>
<!-- def: tests/test_split_task.py::TestCharacterization.test_trailing_sliver_below_min_block_can_remain -->
#### `TestCharacterization.test_trailing_sliver_below_min_block_can_remain`

- **Mục đích.** (docstring) Documented finding: the docstring says a trailing piece smaller than min_block is avoided, but when the first piece cannot be shortened (size - shortfall < min_block) a 15-minute piece is still returned. remaining=45, cap=30 -> [30, 15]. Decide with the PIC whether this is accepted behaviour.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `split_task`, `gap`, `sorted`, `minutes`, `min`
- **Khẳng định (tự động dò, 3).** `out is not None`; `sorted(minutes(out)) == [15, 30]`; `min(minutes(out)) < MIN_BLOCK_MIN`
- **Vị trí.** [tests/test_split_task.py:115](../../../tests/test_split_task.py#L115)

<a id="tests-test_split_task-py-cases"></a>
<!-- def: tests/test_split_task.py::cases -->
#### `cases`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: cases.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `fixture`, `Random`, `random_instance`, `append`, `split_task`
- **Vị trí.** [tests/test_split_task.py:129](../../../tests/test_split_task.py#L129)

<a id="tests-test_split_task-py-testinvariants"></a>
<!-- def: tests/test_split_task.py::TestInvariants -->
#### `TestInvariants`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `TestInvariants`.
- **Input/Output (tự động dò).** Method: `test_total_duration_equals_task_duration`, `test_no_piece_exceeds_max_block`, `test_every_piece_lies_inside_a_free_gap`, `test_pieces_never_overlap_each_other`, `test_pieces_sorted_and_at_most_max_pieces`, `test_pieces_on_15_minute_grid`, `test_at_most_one_piece_below_min_block`, `test_failure_report`.
- **Vị trí.** [tests/test_split_task.py:138](../../../tests/test_split_task.py#L138)

<a id="tests-test_split_task-py-testinvariants-test_total_duration_equals_task_duration"></a>
<!-- def: tests/test_split_task.py::TestInvariants.test_total_duration_equals_task_duration -->
#### `TestInvariants.test_total_duration_equals_task_duration`

- **Mục đích.** (suy từ tên) Kiểm chứng: total duration equals task duration.
- **Input/Output (tự động dò).** Vào: `cases`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `sum`, `minutes`
- **Khẳng định (tự động dò, 1).** `not bad`
- **Vị trí.** [tests/test_split_task.py:139](../../../tests/test_split_task.py#L139)

<a id="tests-test_split_task-py-testinvariants-test_no_piece_exceeds_max_block"></a>
<!-- def: tests/test_split_task.py::TestInvariants.test_no_piece_exceeds_max_block -->
#### `TestInvariants.test_no_piece_exceeds_max_block`

- **Mục đích.** (suy từ tên) Kiểm chứng: no piece exceeds max block.
- **Input/Output (tự động dò).** Vào: `cases`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `max`, `minutes`
- **Khẳng định (tự động dò, 1).** `not bad`
- **Vị trí.** [tests/test_split_task.py:143](../../../tests/test_split_task.py#L143)

<a id="tests-test_split_task-py-testinvariants-test_every_piece_lies_inside_a_free_gap"></a>
<!-- def: tests/test_split_task.py::TestInvariants.test_every_piece_lies_inside_a_free_gap -->
#### `TestInvariants.test_every_piece_lies_inside_a_free_gap`

- **Mục đích.** (suy từ tên) Kiểm chứng: every piece lies inside a free gap.
- **Input/Output (tự động dò).** Vào: `cases`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `all`, `inside_a_gap`
- **Khẳng định (tự động dò, 1).** `not bad`
- **Vị trí.** [tests/test_split_task.py:147](../../../tests/test_split_task.py#L147)

<a id="tests-test_split_task-py-testinvariants-test_pieces_never_overlap_each_other"></a>
<!-- def: tests/test_split_task.py::TestInvariants.test_pieces_never_overlap_each_other -->
#### `TestInvariants.test_pieces_never_overlap_each_other`

- **Mục đích.** (suy từ tên) Kiểm chứng: pieces never overlap each other.
- **Input/Output (tự động dò).** Vào: `cases`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `zip`
- **Khẳng định (tự động dò, 1).** `a.end <= b.start`
- **Vị trí.** [tests/test_split_task.py:151](../../../tests/test_split_task.py#L151)

<a id="tests-test_split_task-py-testinvariants-test_pieces_sorted_and_at_most_max_pieces"></a>
<!-- def: tests/test_split_task.py::TestInvariants.test_pieces_sorted_and_at_most_max_pieces -->
#### `TestInvariants.test_pieces_sorted_and_at_most_max_pieces`

- **Mục đích.** (suy từ tên) Kiểm chứng: pieces sorted and at most max pieces.
- **Input/Output (tự động dò).** Vào: `cases`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `sorted`
- **Khẳng định (tự động dò, 2).** `len(out) <= MAX_PIECES`; `[p.start for p in out] == sorted((p.start for p in out))`
- **Vị trí.** [tests/test_split_task.py:157](../../../tests/test_split_task.py#L157)

<a id="tests-test_split_task-py-testinvariants-test_pieces_on_15_minute_grid"></a>
<!-- def: tests/test_split_task.py::TestInvariants.test_pieces_on_15_minute_grid -->
#### `TestInvariants.test_pieces_on_15_minute_grid`

- **Mục đích.** (suy từ tên) Kiểm chứng: pieces on 15 minute grid.
- **Input/Output (tự động dò).** Vào: `cases`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `is_aligned_to_step`
- **Khẳng định (tự động dò, 1).** `p.is_aligned_to_step(15)`
- **Vị trí.** [tests/test_split_task.py:163](../../../tests/test_split_task.py#L163)

<a id="tests-test_split_task-py-testinvariants-test_at_most_one_piece_below_min_block"></a>
<!-- def: tests/test_split_task.py::TestInvariants.test_at_most_one_piece_below_min_block -->
#### `TestInvariants.test_at_most_one_piece_below_min_block`

- **Mục đích.** (suy từ tên) Kiểm chứng: at most one piece below min block.
- **Input/Output (tự động dò).** Vào: `cases`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `sum`, `minutes`
- **Khẳng định (tự động dò, 1).** `sum((1 for m in minutes(out) if m < MIN_BLOCK_MIN)) <= 1`
- **Vị trí.** [tests/test_split_task.py:168](../../../tests/test_split_task.py#L168)

<a id="tests-test_split_task-py-testinvariants-test_failure_report"></a>
<!-- def: tests/test_split_task.py::TestInvariants.test_failure_report -->
#### `TestInvariants.test_failure_report`

- **Mục đích.** (docstring) always passes; prints the share of instances where no schedule was returned (see completeness below).
- **Input/Output (tự động dò).** Vào: `cases`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `sum`, `print`
- **Vị trí.** [tests/test_split_task.py:173](../../../tests/test_split_task.py#L173)

<a id="tests-test_split_task-py-oracle_feasible"></a>
<!-- def: tests/test_split_task.py::oracle_feasible -->
#### `oracle_feasible`

- **Mục đích.** (docstring) exact feasibility ignoring min_block: dynamic programming over gaps (units of 15 min). placing x units in one gap costs ceil(x / cap_units) pieces; feasible when remaining can be placed with <= MAX_PIECES.
- **Input/Output (tự động dò).** Vào: `gaps` (`list[TimeSlot]`), `remaining` (`int`), `cap` (`int`). Ra: `bool`.
- **Lời gọi theo thứ tự (tự động dò).** `max`, `duration_minutes`, `min`
- **Vị trí.** [tests/test_split_task.py:180](../../../tests/test_split_task.py#L180)

<a id="tests-test_split_task-py-testcompleteness"></a>
<!-- def: tests/test_split_task.py::TestCompleteness -->
#### `TestCompleteness`

- **Mục đích.** (tự động dò) Lớp hỗ trợ kiểm thử `TestCompleteness`.
- **Input/Output (tự động dò).** Method: `test_never_invents_a_schedule_when_infeasible`, `test_completeness_rate_is_reported_and_high`.
- **Vị trí.** [tests/test_split_task.py:202](../../../tests/test_split_task.py#L202)

<a id="tests-test_split_task-py-testcompleteness-test_never_invents_a_schedule_when_infeasible"></a>
<!-- def: tests/test_split_task.py::TestCompleteness.test_never_invents_a_schedule_when_infeasible -->
#### `TestCompleteness.test_never_invents_a_schedule_when_infeasible`

- **Mục đích.** (suy từ tên) Kiểm chứng: never invents a schedule when infeasible.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `Random`, `random_instance`, `split_task`, `oracle_feasible`
- **Khẳng định (tự động dò, 1).** `oracle_feasible(gaps, remaining, cap)`
- **Vị trí.** [tests/test_split_task.py:203](../../../tests/test_split_task.py#L203)

<a id="tests-test_split_task-py-testcompleteness-test_completeness_rate_is_reported_and_high"></a>
<!-- def: tests/test_split_task.py::TestCompleteness.test_completeness_rate_is_reported_and_high -->
#### `TestCompleteness.test_completeness_rate_is_reported_and_high`

- **Mục đích.** (docstring) share of feasible instances for which the greedy algorithm finds a schedule. The greedy algorithm is not guaranteed to be optimal (it also honours min_block, which the oracle ignores), so we report the rate and only fail below 90%. Quote the printed number with its Wilson interval in the report.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `Random`, `random_instance`, `oracle_feasible`, `split_task`, `print`
- **Khẳng định (tự động dò, 2).** `feasible > 500`; `rate >= 0.9`
- **Vị trí.** [tests/test_split_task.py:210](../../../tests/test_split_task.py#L210)

<a id="tests-test_study_program-py"></a>
<!-- file: tests/test_study_program.py -->
## `tests/test_study_program.py`

SP: chương trình học khi đăng ký, cảnh báo import, đọc bảng cổng từ ô OCR, migration cột, AST kiểm `SideBarMenu`.

- **File:** [tests/test_study_program.py](../../../tests/test_study_program.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/services/parser.py`, `sourceCode/BE/database.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_study_program-py-_table"></a>
<!-- def: tests/test_study_program.py::_table -->
#### `_table`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: table.
- **Input/Output (tự động dò).** Vào: `courses`, `semester`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `enumerate`
- **Vị trí.** [tests/test_study_program.py:19](../../../tests/test_study_program.py#L19)

<a id="tests-test_study_program-py-_register"></a>
<!-- def: tests/test_study_program.py::_register -->
#### `_register`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: register.
- **Input/Output (tự động dò).** Vào: `client`, `name`, `extra`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `post`
- **Vị trí.** [tests/test_study_program.py:24](../../../tests/test_study_program.py#L24)

<a id="tests-test_study_program-py-_headers"></a>
<!-- def: tests/test_study_program.py::_headers -->
#### `_headers`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: headers.
- **Input/Output (tự động dò).** Vào: `client`, `name`, `extra`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `_register`, `json`
- **Khẳng định (tự động dò, 1).** `res.status_code == 201`
- **Vị trí.** [tests/test_study_program.py:29](../../../tests/test_study_program.py#L29)

<a id="tests-test_study_program-py-_preview"></a>
<!-- def: tests/test_study_program.py::_preview -->
#### `_preview`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: preview.
- **Input/Output (tự động dò).** Vào: `client`, `headers`, `courses`, `semester`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `join`, `_table`, `post`, `json`
- **Khẳng định (tự động dò, 1).** `res.status_code == 200`
- **Vị trí.** [tests/test_study_program.py:35](../../../tests/test_study_program.py#L35)

<a id="tests-test_study_program-py-test_sp01_the_program_chosen_at_registration_is_stored_and_can_be_changed"></a>
<!-- def: tests/test_study_program.py::test_SP01_the_program_chosen_at_registration_is_stored_and_can_be_changed -->
#### `test_SP01_the_program_chosen_at_registration_is_stored_and_can_be_changed`

- **Mục đích.** (suy từ tên) Kiểm chứng: SP01 the program chosen at registration is stored and can be changed.
- **Input/Output (tự động dò).** Vào: `client`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_headers`, `get`, `json`, `post`, `_register`
- **Khẳng định (tự động dò, 5).** `client.get(prefs, headers=default).json()['study_program'] == 'CLC'`; `client.get(prefs, headers=regular).json()['study_program'] == 'DAI_TRA'`; `changed.status_code == 200 and changed.json()['study_program'] == 'CLC'`
- **Vị trí.** [tests/test_study_program.py:42](../../../tests/test_study_program.py#L42)

<a id="tests-test_study_program-py-test_sp02_a_full_clc_semester_gives_every_session_and_no_warning"></a>
<!-- def: tests/test_study_program.py::test_SP02_a_full_clc_semester_gives_every_session_and_no_warning -->
#### `test_SP02_a_full_clc_semester_gives_every_session_and_no_warning`

- **Mục đích.** (suy từ tên) Kiểm chứng: SP02 a full clc semester gives every session and no warning.
- **Input/Output (tự động dò).** Vào: `client`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_preview`, `_headers`
- **Khẳng định (tự động dò, 2).** `body['valid_count'] == 8 and body['warnings'] == []`; `[r['error_code'] for r in body['invalid_rows']] == ['NO_SCHEDULE_PUBLISHED']`
- **Vị trí.** [tests/test_study_program.py:53](../../../tests/test_study_program.py#L53)

<a id="tests-test_study_program-py-test_sp03_a_short_clc_semester_is_warned_about_but_still_previewed"></a>
<!-- def: tests/test_study_program.py::test_SP03_a_short_clc_semester_is_warned_about_but_still_previewed -->
#### `test_SP03_a_short_clc_semester_is_warned_about_but_still_previewed`

- **Mục đích.** (suy từ tên) Kiểm chứng: SP03 a short clc semester is warned about but still previewed.
- **Input/Output (tự động dò).** Vào: `client`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_preview`, `_headers`
- **Khẳng định (tự động dò, 2).** `body['valid_count'] == 6`; `len(body['warnings']) == 1 and '5 course(s)' in body['warnings'][0] and ('at least 6' in body['warn…`
- **Vị trí.** [tests/test_study_program.py:59](../../../tests/test_study_program.py#L59)

<a id="tests-test_study_program-py-test_sp04_the_regular_program_expects_four_courses"></a>
<!-- def: tests/test_study_program.py::test_SP04_the_regular_program_expects_four_courses -->
#### `test_SP04_the_regular_program_expects_four_courses`

- **Mục đích.** (suy từ tên) Kiểm chứng: SP04 the regular program expects four courses.
- **Input/Output (tự động dò).** Vào: `client`, `count`, `warned`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `_preview`, `_headers`, `bool`
- **Khẳng định (tự động dò, 2).** `bool(warnings) is warned`; `'exactly 4' in warnings[0]`
- **Vị trí.** [tests/test_study_program.py:66](../../../tests/test_study_program.py#L66)

<a id="tests-test_study_program-py-test_sp05_the_third_semester_exists_only_in_clc"></a>
<!-- def: tests/test_study_program.py::test_SP05_the_third_semester_exists_only_in_clc -->
#### `test_SP05_the_third_semester_exists_only_in_clc`

- **Mục đích.** (suy từ tên) Kiểm chứng: SP05 the third semester exists only in clc.
- **Input/Output (tự động dò).** Vào: `client`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_preview`, `_headers`, `any`
- **Khẳng định (tự động dò, 2).** `any(('2 semesters a year' in w for w in regular['warnings']))`; `_preview(client, _headers(client, 'stu_c3'), COURSES, '3/26-27')['warnings'] == []`
- **Vị trí.** [tests/test_study_program.py:74](../../../tests/test_study_program.py#L74)

<a id="tests-test_study_program-py-test_sp06_ocr_cells_of_a_portal_screenshot_are_all_read"></a>
<!-- def: tests/test_study_program.py::test_SP06_ocr_cells_of_a_portal_screenshot_are_all_read -->
#### `test_SP06_ocr_cells_of_a_portal_screenshot_are_all_read`

- **Mục đích.** (docstring) cells as tesseract returns them: title bar merged into a column label, wrapped times, building I read as 1.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_parse_timetable_table_rows`, `_repair_ocr_rooms`
- **Khẳng định (tự động dò, 2).** `[(r.weekday.value, r.room) for r in result.valid_rows] == [('WED', 'C.45'), ('FRI', 'I.44'), ('SAT'…`; `result.invalid_rows == []`
- **Vị trí.** [tests/test_study_program.py:80](../../../tests/test_study_program.py#L80)

<a id="tests-test_study_program-py-test_sp07_new_and_old_databases_get_the_column"></a>
<!-- def: tests/test_study_program.py::test_SP07_new_and_old_databases_get_the_column -->
#### `test_SP07_new_and_old_databases_get_the_column`

- **Mục đích.** (suy từ tên) Kiểm chứng: SP07 new and old databases get the column.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `read_text`
- **Khẳng định (tự động dò, 2).** `column in (DEPLOY_DIR / 'init.sql').read_text(encoding='utf-8')`; `'ALTER TABLE user_preferences' in migration and column in migration`
- **Vị trí.** [tests/test_study_program.py:95](../../../tests/test_study_program.py#L95)

<a id="tests-test_study_program-py-_fill_military_training"></a>
<!-- def: tests/test_study_program.py::_fill_military_training -->
#### `_fill_military_training`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: fill military training.
- **Input/Output (tự động dò).** Vào: `client`, `headers`, `filled`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `_preview`, `post`
- **Vị trí.** [tests/test_study_program.py:102](../../../tests/test_study_program.py#L102)

<a id="tests-test_study_program-py-test_sp08_a_course_without_a_schedule_arrives_prefilled_and_asks_for_the_rest"></a>
<!-- def: tests/test_study_program.py::test_SP08_a_course_without_a_schedule_arrives_prefilled_and_asks_for_the_rest -->
#### `test_SP08_a_course_without_a_schedule_arrives_prefilled_and_asks_for_the_rest`

- **Mục đích.** (suy từ tên) Kiểm chứng: SP08 a course without a schedule arrives prefilled and asks for the rest.
- **Input/Output (tự động dò).** Vào: `client`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `_preview`, `_headers`
- **Khẳng định (tự động dò, 3).** `missing['prefill']['course_code'] == 'BAA00030' and 'Edit it' in missing['error_message']`; `missing['prefill']['weekday'] == missing['prefill']['start_time'] == missing['prefill']['end_time']…`; `missing['prefill']['first_date'] and missing['prefill']['last_date']`
- **Vị trí.** [tests/test_study_program.py:111](../../../tests/test_study_program.py#L111)

<a id="tests-test_study_program-py-test_sp09_the_user_can_enter_several_days_for_a_block_course"></a>
<!-- def: tests/test_study_program.py::test_SP09_the_user_can_enter_several_days_for_a_block_course -->
#### `test_SP09_the_user_can_enter_several_days_for_a_block_course`

- **Mục đích.** (suy từ tên) Kiểm chứng: SP09 the user can enter several days for a block course.
- **Input/Output (tự động dò).** Vào: `client`, `days`, `expected`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `_headers`, `_fill_military_training`, `json`, `post`
- **Khẳng định (tự động dò, 3).** `res.status_code == 200`; `[r['weekday'] for r in added] == expected and len(res.json()['all_valid_rows']) == 8 + len(expected)`; `saved.status_code == 200 and saved.json()['created_count'] >= len(expected) * 3`
- **Vị trí.** [tests/test_study_program.py:120](../../../tests/test_study_program.py#L120)

<a id="tests-test_study_program-py-test_sp10_unreadable_days_are_reported_not_guessed"></a>
<!-- def: tests/test_study_program.py::test_SP10_unreadable_days_are_reported_not_guessed -->
#### `test_SP10_unreadable_days_are_reported_not_guessed`

- **Mục đích.** (suy từ tên) Kiểm chứng: SP10 unreadable days are reported not guessed.
- **Input/Output (tự động dò).** Vào: `client`, `days`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `_fill_military_training`, `_headers`
- **Khẳng định (tự động dò, 1).** `res.status_code == 422`
- **Vị trí.** [tests/test_study_program.py:133](../../../tests/test_study_program.py#L133)

<a id="tests-test_study_program-py-test_sp11_the_app_names_what_a_row_still_lacks"></a>
<!-- def: tests/test_study_program.py::test_SP11_the_app_names_what_a_row_still_lacks -->
#### `test_SP11_the_app_names_what_a_row_still_lacks`

- **Mục đích.** (suy từ tên) Kiểm chứng: SP11 the app names what a row still lacks.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `read_text`, `parse`, `getattr`, `exec`, `compile`, `Module`, `check`
- **Khẳng định (tự động dò, 2).** `check({'title': 'GDQP', 'first_date': 'a', 'last_date': 'b'}) == ['weekday', 'start time', 'end tim…`; `check({'kind': 'EXAM', 'title': 'x', 'start_time': '1', 'end_time': '2', 'first_date': 'a', 'last_d…`
- **Vị trí.** [tests/test_study_program.py:139](../../../tests/test_study_program.py#L139)

<a id="tests-test_study_program-py-test_sp12_sidebar_defines_study_program_in_sidebarmenu_not_legacy_dialog"></a>
<!-- def: tests/test_study_program.py::test_SP12_sidebar_defines_study_program_in_SideBarMenu_not_legacy_dialog -->
#### `test_SP12_sidebar_defines_study_program_in_SideBarMenu_not_legacy_dialog`

- **Mục đích.** (suy từ tên) Kiểm chứng: SP12 sidebar defines study program in SideBarMenu not legacy dialog.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `read_text`, `parse`, `get_source_segment`, `next`
- **Khẳng định (tự động dò, 2).** `'self.menu_list' not in legacy_init and 'self.toggle_program' not in legacy_init`; `'self.study_program' in sidebar_init and 'self.lbl_program' in sidebar_init`
- **Vị trí.** [tests/test_study_program.py:157](../../../tests/test_study_program.py#L157)

<a id="tests-test_study_program-py-test_sp13_ensure_schema_compatibility_adds_study_program_idempotently"></a>
<!-- def: tests/test_study_program.py::test_SP13_ensure_schema_compatibility_adds_study_program_idempotently -->
#### `test_SP13_ensure_schema_compatibility_adds_study_program_idempotently`

- **Mục đích.** (suy từ tên) Kiểm chứng: SP13 ensure schema compatibility adds study program idempotently.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `create_engine`, `begin`, `execute`, `text`, `ensure_schema_compatibility`, `get_columns`, `inspect`, `dispose`
- **Khẳng định (tự động dò, 3).** `ensure_schema_compatibility(eng) == ['user_preferences.study_program']`; `'study_program' in cols`; `ensure_schema_compatibility(eng) == []`
- **Vị trí.** [tests/test_study_program.py:176](../../../tests/test_study_program.py#L176)

<a id="tests-test_time_and_grid-py"></a>
<!-- file: tests/test_time_and_grid.py -->
## `tests/test_time_and_grid.py`

TIME: hợp đồng múi giờ và lưới 15 phút.

- **File:** [tests/test_time_and_grid.py](../../../tests/test_time_and_grid.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/services/temporal.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_time_and_grid-py-vn"></a>
<!-- def: tests/test_time_and_grid.py::vn -->
#### `vn`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: vn.
- **Input/Output (tự động dò).** Vào: `h`, `m`, `d`, `month`, `year`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `datetime`
- **Vị trí.** [tests/test_time_and_grid.py:20](../../../tests/test_time_and_grid.py#L20)

<a id="tests-test_time_and_grid-py-utc"></a>
<!-- def: tests/test_time_and_grid.py::utc -->
#### `utc`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: utc.
- **Input/Output (tự động dò).** Vào: `h`, `m`, `d`, `month`, `year`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `datetime`
- **Vị trí.** [tests/test_time_and_grid.py:24](../../../tests/test_time_and_grid.py#L24)

<a id="tests-test_time_and_grid-py-naive"></a>
<!-- def: tests/test_time_and_grid.py::naive -->
#### `naive`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: naive.
- **Input/Output (tự động dò).** Vào: `h`, `m`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `datetime`
- **Vị trí.** [tests/test_time_and_grid.py:28](../../../tests/test_time_and_grid.py#L28)

<a id="tests-test_time_and_grid-py-test_time01_ensure_aware_rejects_naive"></a>
<!-- def: tests/test_time_and_grid.py::test_TIME01_ensure_aware_rejects_naive -->
#### `test_TIME01_ensure_aware_rejects_naive`

- **Mục đích.** (docstring) Contract: ensure_aware raises ValueError for naive datetimes.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `raises`, `ensure_aware`, `naive`
- **Vị trí.** [tests/test_time_and_grid.py:36](../../../tests/test_time_and_grid.py#L36)

<a id="tests-test_time_and_grid-py-test_time02_ensure_aware_accepts_aware"></a>
<!-- def: tests/test_time_and_grid.py::test_TIME02_ensure_aware_accepts_aware -->
#### `test_TIME02_ensure_aware_accepts_aware`

- **Mục đích.** (docstring) Contract: ensure_aware does not raise for aware datetimes.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `ensure_aware`, `vn`
- **Vị trí.** [tests/test_time_and_grid.py:43](../../../tests/test_time_and_grid.py#L43)

<a id="tests-test_time_and_grid-py-test_time03_vn_to_db_utc_gives_naive_utc"></a>
<!-- def: tests/test_time_and_grid.py::test_TIME03_vn_to_db_utc_gives_naive_utc -->
#### `test_TIME03_vn_to_db_utc_gives_naive_utc`

- **Mục đích.** (docstring) Contract: 07:30+07 -> 00:30 UTC naive (MySQL DATETIME format).
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `to_db_utc`, `vn`, `datetime`
- **Khẳng định (tự động dò, 2).** `result == datetime(2026, 9, 7, 0, 30)`; `result.tzinfo is None`
- **Vị trí.** [tests/test_time_and_grid.py:49](../../../tests/test_time_and_grid.py#L49)

<a id="tests-test_time_and_grid-py-test_time04_to_db_utc_rejects_naive"></a>
<!-- def: tests/test_time_and_grid.py::test_TIME04_to_db_utc_rejects_naive -->
#### `test_TIME04_to_db_utc_rejects_naive`

- **Mục đích.** (docstring) Contract: to_db_utc raises ValueError for naive datetime.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `raises`, `to_db_utc`, `naive`
- **Vị trí.** [tests/test_time_and_grid.py:57](../../../tests/test_time_and_grid.py#L57)

<a id="tests-test_time_and_grid-py-test_time05_to_db_utc_truncates_seconds"></a>
<!-- def: tests/test_time_and_grid.py::test_TIME05_to_db_utc_truncates_seconds -->
#### `test_TIME05_to_db_utc_truncates_seconds`

- **Mục đích.** (docstring) Contract: seconds and microseconds are zeroed in DB output.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `datetime`, `to_db_utc`
- **Khẳng định (tự động dò, 1).** `result.second == 0 and result.microsecond == 0`
- **Vị trí.** [tests/test_time_and_grid.py:64](../../../tests/test_time_and_grid.py#L64)

<a id="tests-test_time_and_grid-py-test_time06_from_db_to_vn_naive_utc_gives_vn_time"></a>
<!-- def: tests/test_time_and_grid.py::test_TIME06_from_db_to_vn_naive_utc_gives_vn_time -->
#### `test_TIME06_from_db_to_vn_naive_utc_gives_vn_time`

- **Mục đích.** (docstring) Contract: naive 00:30 UTC -> 07:30+07:00.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `from_db_to_vn`, `datetime`, `utcoffset`, `timedelta`
- **Khẳng định (tự động dò, 2).** `result.hour == 7 and result.minute == 30`; `result.utcoffset() == timedelta(hours=7)`
- **Vị trí.** [tests/test_time_and_grid.py:72](../../../tests/test_time_and_grid.py#L72)

<a id="tests-test_time_and_grid-py-test_time07_from_db_to_vn_aware_utc_input"></a>
<!-- def: tests/test_time_and_grid.py::test_TIME07_from_db_to_vn_aware_utc_input -->
#### `test_TIME07_from_db_to_vn_aware_utc_input`

- **Mục đích.** (docstring) Contract: aware UTC datetime is correctly shifted to VN_TZ.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `from_db_to_vn`, `datetime`, `isoformat`
- **Khẳng định (tự động dò, 1).** `result.isoformat() == '2026-09-07T07:30:00+07:00'`
- **Vị trí.** [tests/test_time_and_grid.py:80](../../../tests/test_time_and_grid.py#L80)

<a id="tests-test_time_and_grid-py-test_time08_roundtrip_vn_utc_vn"></a>
<!-- def: tests/test_time_and_grid.py::test_TIME08_roundtrip_vn_utc_vn -->
#### `test_TIME08_roundtrip_vn_utc_vn`

- **Mục đích.** (docstring) Contract: converting VN->UTC->VN recovers the original time.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `vn`, `to_db_utc`, `from_db_to_vn`
- **Khẳng định (tự động dò, 1).** `recovered.hour == 7 and recovered.minute == 30`
- **Vị trí.** [tests/test_time_and_grid.py:87](../../../tests/test_time_and_grid.py#L87)

<a id="tests-test_time_and_grid-py-test_time09_round_up_to_15m_parametrize"></a>
<!-- def: tests/test_time_and_grid.py::test_TIME09_round_up_to_15m_parametrize -->
#### `test_TIME09_round_up_to_15m_parametrize`

- **Mục đích.** (docstring) Contract: round_up_to_15m advances to next 15-min boundary.
- **Input/Output (tự động dò).** Vào: `minute`, `expected_minute`, `expected_hour_offset`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `vn`, `round_up_to_15m`
- **Khẳng định (tự động dò, 3).** `result.minute == expected_minute`; `result.hour == expected_hour`; `result.second == 0`
- **Vị trí.** [tests/test_time_and_grid.py:110](../../../tests/test_time_and_grid.py#L110)

<a id="tests-test_time_and_grid-py-test_time10_round_up_to_15m_rejects_naive"></a>
<!-- def: tests/test_time_and_grid.py::test_TIME10_round_up_to_15m_rejects_naive -->
#### `test_TIME10_round_up_to_15m_rejects_naive`

- **Mục đích.** (docstring) Contract: round_up_to_15m raises ValueError for naive datetime.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `raises`, `round_up_to_15m`, `naive`
- **Vị trí.** [tests/test_time_and_grid.py:121](../../../tests/test_time_and_grid.py#L121)

<a id="tests-test_time_and_grid-py-test_time11_timeslot_reversed_raises"></a>
<!-- def: tests/test_time_and_grid.py::test_TIME11_timeslot_reversed_raises -->
#### `test_TIME11_timeslot_reversed_raises`

- **Mục đích.** (docstring) Contract: TimeSlot with end < start raises ValueError.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `raises`, `TimeSlot`, `vn`
- **Vị trí.** [tests/test_time_and_grid.py:128](../../../tests/test_time_and_grid.py#L128)

<a id="tests-test_time_and_grid-py-test_time12_timeslot_naive_raises"></a>
<!-- def: tests/test_time_and_grid.py::test_TIME12_timeslot_naive_raises -->
#### `test_TIME12_timeslot_naive_raises`

- **Mục đích.** (docstring) Contract: TimeSlot with naive datetime raises ValueError.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `raises`, `TimeSlot`, `naive`
- **Vị trí.** [tests/test_time_and_grid.py:135](../../../tests/test_time_and_grid.py#L135)

<a id="tests-test_time_and_grid-py-test_time13_timeslot_duration"></a>
<!-- def: tests/test_time_and_grid.py::test_TIME13_timeslot_duration -->
#### `test_TIME13_timeslot_duration`

- **Mục đích.** (docstring) Contract: duration_minutes() returns correct minutes between start and end.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `TimeSlot`, `vn`, `duration_minutes`
- **Khẳng định (tự động dò, 1).** `slot.duration_minutes() == 150`
- **Vị trí.** [tests/test_time_and_grid.py:142](../../../tests/test_time_and_grid.py#L142)

<a id="tests-test_time_and_grid-py-test_time14_timeslot_overlap_parametrize"></a>
<!-- def: tests/test_time_and_grid.py::test_TIME14_timeslot_overlap_parametrize -->
#### `test_TIME14_timeslot_overlap_parametrize`

- **Mục đích.** (docstring) Contract: TimeSlot.overlaps uses open-interval semantics (touching = no overlap).
- **Input/Output (tự động dò).** Vào: `a_start`, `a_end`, `b_start`, `b_end`, `overlaps`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `vn`, `TimeSlot`, `h`, `overlaps`
- **Khẳng định (tự động dò, 1).** `a.overlaps(b) == overlaps`
- **Vị trí.** [tests/test_time_and_grid.py:157](../../../tests/test_time_and_grid.py#L157)

<a id="tests-test_time_and_grid-py-test_time14_timeslot_overlap_parametrize-h"></a>
<!-- def: tests/test_time_and_grid.py::test_TIME14_timeslot_overlap_parametrize.h -->
#### `test_TIME14_timeslot_overlap_parametrize.h`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: h.
- **Input/Output (tự động dò).** Vào: `hh`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `vn`
- **Vị trí.** [tests/test_time_and_grid.py:160](../../../tests/test_time_and_grid.py#L160)

<a id="tests-test_time_and_grid-py-test_time15_timeslot_grid_alignment"></a>
<!-- def: tests/test_time_and_grid.py::test_TIME15_timeslot_grid_alignment -->
#### `test_TIME15_timeslot_grid_alignment`

- **Mục đích.** (docstring) Contract: is_aligned_to_step(15) detects 15-min grid boundaries.
- **Input/Output (tự động dò).** Vào: `h`, `m`, `aligned`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `TimeSlot`, `vn`, `is_aligned_to_step`
- **Khẳng định (tự động dò, 1).** `slot.is_aligned_to_step(15) == aligned`
- **Vị trí.** [tests/test_time_and_grid.py:179](../../../tests/test_time_and_grid.py#L179)

<a id="tests-test_time_and_grid-py-test_time16_resolve_today"></a>
<!-- def: tests/test_time_and_grid.py::test_TIME16_resolve_today -->
#### `test_TIME16_resolve_today`

- **Mục đích.** (docstring) Contract: 'hôm nay' resolves to today's date.
- **Input/Output (tự động dò).** Vào: `monkeypatch`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `resolve_date_hint`, `astimezone`, `date`
- **Khẳng định (tự động dò, 2).** `result.start == result.end == NOW_VN.astimezone(VN_TZ).date()`; `not result.assumed`
- **Vị trí.** [tests/test_time_and_grid.py:186](../../../tests/test_time_and_grid.py#L186)

<a id="tests-test_time_and_grid-py-test_time17_resolve_tomorrow"></a>
<!-- def: tests/test_time_and_grid.py::test_TIME17_resolve_tomorrow -->
#### `test_TIME17_resolve_tomorrow`

- **Mục đích.** (docstring) Contract: 'ngày mai' resolves to today + 1 day.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `astimezone`, `date`, `resolve_date_hint`, `timedelta`
- **Khẳng định (tự động dò, 1).** `result.start == today + timedelta(days=1)`
- **Vị trí.** [tests/test_time_and_grid.py:194](../../../tests/test_time_and_grid.py#L194)

<a id="tests-test_time_and_grid-py-test_time18_resolve_day_after_tomorrow"></a>
<!-- def: tests/test_time_and_grid.py::test_TIME18_resolve_day_after_tomorrow -->
#### `test_TIME18_resolve_day_after_tomorrow`

- **Mục đích.** (docstring) Contract: 'ngày kia' resolves to today + 2 days.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `astimezone`, `date`, `resolve_date_hint`, `timedelta`
- **Khẳng định (tự động dò, 1).** `result.start == today + timedelta(days=2)`
- **Vị trí.** [tests/test_time_and_grid.py:202](../../../tests/test_time_and_grid.py#L202)

<a id="tests-test_time_and_grid-py-test_time19_resolve_this_week"></a>
<!-- def: tests/test_time_and_grid.py::test_TIME19_resolve_this_week -->
#### `test_TIME19_resolve_this_week`

- **Mục đích.** (docstring) Contract: 'tuần này' window includes today and ends on Sunday.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `astimezone`, `date`, `resolve_date_hint`, `weekday`
- **Khẳng định (tự động dò, 2).** `result.start <= today <= result.end`; `result.end.weekday() == 6`
- **Vị trí.** [tests/test_time_and_grid.py:210](../../../tests/test_time_and_grid.py#L210)

<a id="tests-test_time_and_grid-py-test_time20_resolve_next_week"></a>
<!-- def: tests/test_time_and_grid.py::test_TIME20_resolve_next_week -->
#### `test_TIME20_resolve_next_week`

- **Mục đích.** (docstring) Contract: 'tuần sau' starts on next Monday.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `astimezone`, `date`, `resolve_date_hint`, `weekday`
- **Khẳng định (tự động dò, 2).** `result.start > today`; `result.start.weekday() == 0`
- **Vị trí.** [tests/test_time_and_grid.py:220](../../../tests/test_time_and_grid.py#L220)

<a id="tests-test_time_and_grid-py-test_time21_resolve_weekend"></a>
<!-- def: tests/test_time_and_grid.py::test_TIME21_resolve_weekend -->
#### `test_TIME21_resolve_weekend`

- **Mục đích.** (docstring) Contract: 'cuối tuần' window includes Saturday and/or Sunday.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `resolve_date_hint`, `weekday`
- **Khẳng định (tự động dò, 1).** `result.start.weekday() in (5, 6) or result.end.weekday() in (5, 6)`
- **Vị trí.** [tests/test_time_and_grid.py:229](../../../tests/test_time_and_grid.py#L229)

<a id="tests-test_time_and_grid-py-test_time22_vague_date_triggers_clarification"></a>
<!-- def: tests/test_time_and_grid.py::test_TIME22_vague_date_triggers_clarification -->
#### `test_TIME22_vague_date_triggers_clarification`

- **Mục đích.** (docstring) Contract: vague date hints set clarification_question and assumed=True.
- **Input/Output (tự động dò).** Vào: `hint`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `parametrize`, `resolve_date_hint`
- **Khẳng định (tự động dò, 2).** `result.assumed is True`; `result.clarification_question is not None`
- **Vị trí.** [tests/test_time_and_grid.py:238](../../../tests/test_time_and_grid.py#L238)

<a id="tests-test_time_and_grid-py-test_time23_none_hint_gives_7_day_default"></a>
<!-- def: tests/test_time_and_grid.py::test_TIME23_none_hint_gives_7_day_default -->
#### `test_TIME23_none_hint_gives_7_day_default`

- **Mục đích.** (docstring) Contract: resolve_date_hint(None) returns assumed 7-day window.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `astimezone`, `date`, `resolve_date_hint`, `timedelta`
- **Khẳng định (tự động dò, 2).** `result.assumed is True`; `result.end == today + timedelta(days=6)`
- **Vị trí.** [tests/test_time_and_grid.py:246](../../../tests/test_time_and_grid.py#L246)

<a id="tests-test_time_and_grid-py-test_time24_numeric_date_dd_mm"></a>
<!-- def: tests/test_time_and_grid.py::test_TIME24_numeric_date_dd_mm -->
#### `test_TIME24_numeric_date_dd_mm`

- **Mục đích.** (docstring) Contract: '15/9' parses to September 15 of the current/next year.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `resolve_date_hint`
- **Khẳng định (tự động dò, 1).** `result.start.day == 15 and result.start.month == 9`
- **Vị trí.** [tests/test_time_and_grid.py:255](../../../tests/test_time_and_grid.py#L255)

<a id="tests-test_time_and_grid-py-test_time25_naive_reference_now_raises"></a>
<!-- def: tests/test_time_and_grid.py::test_TIME25_naive_reference_now_raises -->
#### `test_TIME25_naive_reference_now_raises`

- **Mục đích.** (docstring) Contract: resolve_date_hint raises ValueError if reference_now is naive.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `raises`, `resolve_date_hint`, `datetime`
- **Vị trí.** [tests/test_time_and_grid.py:262](../../../tests/test_time_and_grid.py#L262)

<a id="tests-test_time_and_grid-py-test_time26_deadline_nonzero_duration_raises"></a>
<!-- def: tests/test_time_and_grid.py::test_TIME26_deadline_nonzero_duration_raises -->
#### `test_TIME26_deadline_nonzero_duration_raises`

- **Mục đích.** (docstring) Contract: DEADLINE EventDomain with start != end raises ValueError.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `vn`, `raises`, `EventDomain`, `timedelta`
- **Vị trí.** [tests/test_time_and_grid.py:269](../../../tests/test_time_and_grid.py#L269)

<a id="tests-test_time_and_grid-py-test_time27_deadline_does_not_block_availability"></a>
<!-- def: tests/test_time_and_grid.py::test_TIME27_deadline_does_not_block_availability -->
#### `test_TIME27_deadline_does_not_block_availability`

- **Mục đích.** (docstring) Contract: DEADLINE EventDomain.blocks_availability returns False.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `vn`, `EventDomain`
- **Khẳng định (tự động dò, 2).** `not d.blocks_availability`; `d.is_deadline`
- **Vị trí.** [tests/test_time_and_grid.py:281](../../../tests/test_time_and_grid.py#L281)

<a id="tests-test_time_and_grid-py-test_time28_class_event_blocks_availability"></a>
<!-- def: tests/test_time_and_grid.py::test_TIME28_class_event_blocks_availability -->
#### `test_TIME28_class_event_blocks_availability`

- **Mục đích.** (docstring) Contract: CLASS event with positive duration blocks_availability=True.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `EventDomain`, `vn`
- **Khẳng định (tự động dò, 1).** `ev.blocks_availability is True`
- **Vị trí.** [tests/test_time_and_grid.py:294](../../../tests/test_time_and_grid.py#L294)

<a id="tests-test_time_and_grid-py-test_time29_api_timestamps_in_vn_tz"></a>
<!-- def: tests/test_time_and_grid.py::test_TIME29_api_timestamps_in_vn_tz -->
#### `test_TIME29_api_timestamps_in_vn_tz`

- **Mục đích.** (docstring) Contract: event timestamps in API responses end with +07:00.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `post`, `class_row`, `get`, `json`, `endswith`
- **Khẳng định (tự động dò, 2).** `ev['start_time'].endswith('+07:00')`; `ev['end_time'].endswith('+07:00')`
- **Vị trí.** [tests/test_time_and_grid.py:306](../../../tests/test_time_and_grid.py#L306)

<a id="tests-test_time_and_grid-py-test_time30_manual_event_non_grid_start_rejected"></a>
<!-- def: tests/test_time_and_grid.py::test_TIME30_manual_event_non_grid_start_rejected -->
#### `test_TIME30_manual_event_non_grid_start_rejected`

- **Mục đích.** (docstring) Contract: slot_start not on 15-min grid returns 422 from /proposals/manual.
- **Input/Output (tự động dò).** Vào: `client`, `alice`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `datetime`, `post`, `isoformat`
- **Khẳng định (tự động dò, 1).** `res.status_code == 422`
- **Vị trí.** [tests/test_time_and_grid.py:322](../../../tests/test_time_and_grid.py#L322)

<a id="tests-test_user_data_db-py"></a>
<!-- file: tests/test_user_data_db.py -->
## `tests/test_user_data_db.py`

UD: script database người dùng và đồng bộ `user_data_schema.sql` (một ca cần `sqlglot`).

- **File:** [tests/test_user_data_db.py](../../../tests/test_user_data_db.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/models.py`

### Định nghĩa trong file

Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).

<a id="tests-test_user_data_db-py-db_file"></a>
<!-- def: tests/test_user_data_db.py::db_file -->
#### `db_file`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: db file.
- **Input/Output (tự động dò).** Vào: `tmp_path`. Ra: có trả giá trị (không khai báo kiểu).
- **Lời gọi theo thứ tự (tự động dò).** `fixture`, `create`
- **Vị trí.** [tests/test_user_data_db.py:17](../../../tests/test_user_data_db.py#L17)

<a id="tests-test_user_data_db-py-test_ud01_creates_exactly_the_user_tables_and_the_log_tables"></a>
<!-- def: tests/test_user_data_db.py::test_UD01_creates_exactly_the_user_tables_and_the_log_tables -->
#### `test_UD01_creates_exactly_the_user_tables_and_the_log_tables`

- **Mục đích.** (suy từ tên) Kiểm chứng: UD01 creates exactly the user tables and the log tables.
- **Input/Output (tự động dò).** Vào: `db_file`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `get_table_names`, `inspect`, `create_engine`, `as_posix`
- **Khẳng định (tự động dò, 1).** `names == set(cud.USER_TABLES) | set(cud.LOG_TABLES) == set(Base.metadata.tables)`
- **Vị trí.** [tests/test_user_data_db.py:21](../../../tests/test_user_data_db.py#L21)

<a id="tests-test_user_data_db-py-test_ud02_user_tables_are_the_ones_describing_a_student"></a>
<!-- def: tests/test_user_data_db.py::test_UD02_user_tables_are_the_ones_describing_a_student -->
#### `test_UD02_user_tables_are_the_ones_describing_a_student`

- **Mục đích.** (suy từ tên) Kiểm chứng: UD02 user tables are the ones describing a student.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `any`, `startswith`
- **Khẳng định (tự động dò, 2).** `set(cud.USER_TABLES) == {'users', 'auth_identities', 'user_preferences', 'courses', 'tasks', 'propo…`; `not any((t.startswith('kb_') for t in cud.USER_TABLES + cud.LOG_TABLES))`
- **Vị trí.** [tests/test_user_data_db.py:26](../../../tests/test_user_data_db.py#L26)

<a id="tests-test_user_data_db-py-test_ud03_running_twice_keeps_the_data_and_reset_deletes_it"></a>
<!-- def: tests/test_user_data_db.py::test_UD03_running_twice_keeps_the_data_and_reset_deletes_it -->
#### `test_UD03_running_twice_keeps_the_data_and_reset_deletes_it`

- **Mục đích.** (suy từ tên) Kiểm chứng: UD03 running twice keeps the data and reset deletes it.
- **Input/Output (tự động dò).** Vào: `tmp_path`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `create`, `make_engine`, `begin`, `execute`, `text`, `dispose`, `summary`
- **Khẳng định (tự động dò, 2).** `cud.summary(path)['users'] == 1`; `cud.summary(path)['users'] == 0`
- **Vị trí.** [tests/test_user_data_db.py:31](../../../tests/test_user_data_db.py#L31)

<a id="tests-test_user_data_db-py-test_ud04_foreign_keys_and_cascade_work_on_the_script_connection"></a>
<!-- def: tests/test_user_data_db.py::test_UD04_foreign_keys_and_cascade_work_on_the_script_connection -->
#### `test_UD04_foreign_keys_and_cascade_work_on_the_script_connection`

- **Mục đích.** (suy từ tên) Kiểm chứng: UD04 foreign keys and cascade work on the script connection.
- **Input/Output (tự động dò).** Vào: `db_file`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `make_engine`, `begin`, `execute`, `text`, `scalar`, `raises`
- **Khẳng định (tự động dò, 1).** `conn.execute(text('SELECT COUNT(*) FROM user_preferences')).scalar() == 0`
- **Vị trí.** [tests/test_user_data_db.py:43](../../../tests/test_user_data_db.py#L43)

<a id="tests-test_user_data_db-py-test_ud05_the_real_backend_runs_on_the_file_register_login_and_data_are_stored"></a>
<!-- def: tests/test_user_data_db.py::test_UD05_the_real_backend_runs_on_the_file_register_login_and_data_are_stored -->
#### `test_UD05_the_real_backend_runs_on_the_file_register_login_and_data_are_stored`

- **Mục đích.** (suy từ tên) Kiểm chứng: UD05 the real backend runs on the file register login and data are stored.
- **Input/Output (tự động dò).** Vào: `tmp_path`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `create`, `as_posix`, `__import__`, `get`, `run`, `summary`
- **Khẳng định (tự động dò, 2).** `res.returncode == 0`; `counts['users'] == counts['auth_identities'] == counts['user_preferences'] == counts['tasks'] == 1`
- **Vị trí.** [tests/test_user_data_db.py:56](../../../tests/test_user_data_db.py#L56)

<a id="tests-test_user_data_db-py-test_ud06_password_is_stored_only_as_a_hash"></a>
<!-- def: tests/test_user_data_db.py::test_UD06_password_is_stored_only_as_a_hash -->
#### `test_UD06_password_is_stored_only_as_a_hash`

- **Mục đích.** (suy từ tên) Kiểm chứng: UD06 password is stored only as a hash.
- **Input/Output (tự động dò).** Vào: `tmp_path`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `create`, `as_posix`, `get`, `run`, `connect`, `make_engine`, `execute`, `scalar`, `text`, `startswith`
- **Khẳng định (tự động dò, 1).** `stored and 'secret123' not in stored and stored.startswith('$2')`
- **Vị trí.** [tests/test_user_data_db.py:77](../../../tests/test_user_data_db.py#L77)

<a id="tests-test_user_data_db-py-test_ud07_the_database_file_can_never_be_committed"></a>
<!-- def: tests/test_user_data_db.py::test_UD07_the_database_file_can_never_be_committed -->
#### `test_UD07_the_database_file_can_never_be_committed`

- **Mục đích.** (suy từ tên) Kiểm chứng: UD07 the database file can never be committed.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `read_text`
- **Khẳng định (tự động dò, 3).** `'\n*\n' in '\n' + ignore + '\n'`; `'!create_user_db.py' in ignore and '!user_data_schema.sql' in ignore`; `'!user_data.db' not in ignore and '!*.db' not in ignore`
- **Vị trí.** [tests/test_user_data_db.py:89](../../../tests/test_user_data_db.py#L89)

<a id="tests-test_user_data_db-py-_tables"></a>
<!-- def: tests/test_user_data_db.py::_tables -->
#### `_tables`

- **Mục đích.** (suy từ tên) Hàm hỗ trợ kiểm thử: tables.
- **Input/Output (tự động dò).** Vào: `sql` (`str`). Ra: `set[str]`.
- **Lời gọi theo thứ tự (tự động dò).** `findall`
- **Vị trí.** [tests/test_user_data_db.py:105](../../../tests/test_user_data_db.py#L105)

<a id="tests-test_user_data_db-py-test_ud08_the_committed_mysql_file_is_exactly_what_the_generator_makes_from_init_sql"></a>
<!-- def: tests/test_user_data_db.py::test_UD08_the_committed_mysql_file_is_exactly_what_the_generator_makes_from_init_sql -->
#### `test_UD08_the_committed_mysql_file_is_exactly_what_the_generator_makes_from_init_sql`

- **Mục đích.** (suy từ tên) Kiểm chứng: UD08 the committed mysql file is exactly what the generator makes from init sql.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `read_text`, `render_schema`
- **Khẳng định (tự động dò, 1).** `SCHEMA.read_text(encoding='utf-8') == cud.render_schema()`
- **Vị trí.** [tests/test_user_data_db.py:109](../../../tests/test_user_data_db.py#L109)

<a id="tests-test_user_data_db-py-test_ud09_schema_has_every_init_sql_table_is_rerunnable_and_parses_as_mysql"></a>
<!-- def: tests/test_user_data_db.py::test_UD09_schema_has_every_init_sql_table_is_rerunnable_and_parses_as_mysql -->
#### `test_UD09_schema_has_every_init_sql_table_is_rerunnable_and_parses_as_mysql`

- **Mục đích.** (suy từ tên) Kiểm chứng: UD09 schema has every init sql table is rerunnable and parses as mysql.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `read_text`, `_tables`, `findall`, `upper`, `count`, `importorskip`, `parse`
- **Khẳng định (tự động dò, 4).** `_tables(sql) == _tables((DEPLOY_DIR / 'init.sql').read_text(encoding='utf-8')) == set(cud.USER_TABL…`; `re.findall('CREATE TABLE(?! IF NOT EXISTS)', sql) == [] and 'DROP ' not in sql.upper()`; `sql.count('CHARSET=utf8mb4') == len(cud.USER_TABLES) + len(cud.LOG_TABLES)`
- **Vị trí.** [tests/test_user_data_db.py:113](../../../tests/test_user_data_db.py#L113)

<a id="tests-test_user_data_db-py-test_ud10_schema_file_contains_no_data_and_no_secrets"></a>
<!-- def: tests/test_user_data_db.py::test_UD10_schema_file_contains_no_data_and_no_secrets -->
#### `test_UD10_schema_file_contains_no_data_and_no_secrets`

- **Mục đích.** (suy từ tên) Kiểm chứng: UD10 schema file contains no data and no secrets.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `read_text`, `upper`, `search`
- **Khẳng định (tự động dò, 2).** `'INSERT' not in sql.upper() and 'VALUES' not in sql.upper()`; `not re.search('\\$2[aby]\\$', sql)`
- **Vị trí.** [tests/test_user_data_db.py:122](../../../tests/test_user_data_db.py#L122)

<a id="tests-test_user_data_db-py-test_ud11_statements_are_split_cleanly_for_execution"></a>
<!-- def: tests/test_user_data_db.py::test_UD11_statements_are_split_cleanly_for_execution -->
#### `test_UD11_statements_are_split_cleanly_for_execution`

- **Mục đích.** (suy từ tên) Kiểm chứng: UD11 statements are split cleanly for execution.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `schema_statements`, `all`, `startswith`, `sum`
- **Khẳng định (tự động dò, 2).** `len(statements) == 16 and all((s and (not s.startswith('--')) for s in statements))`; `sum((s.startswith('CREATE TABLE IF NOT EXISTS') for s in statements)) == 14`
- **Vị trí.** [tests/test_user_data_db.py:128](../../../tests/test_user_data_db.py#L128)

<a id="tests-test_user_data_db-py-test_ud12_mysql_helpers_refuse_a_sqlite_url_and_reset_is_not_offered_for_mysql"></a>
<!-- def: tests/test_user_data_db.py::test_UD12_mysql_helpers_refuse_a_sqlite_url_and_reset_is_not_offered_for_mysql -->
#### `test_UD12_mysql_helpers_refuse_a_sqlite_url_and_reset_is_not_offered_for_mysql`

- **Mục đích.** (suy từ tên) Kiểm chứng: UD12 mysql helpers refuse a sqlite url and reset is not offered for mysql.
- **Input/Output (tự động dò).** Vào: `monkeypatch`, `capsys`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `raises`, `create_mysql`, `setattr`, `main`, `readouterr`
- **Khẳng định (tự động dò, 1).** `cud.main() == 2 and 'never dropped' in capsys.readouterr().out`
- **Vị trí.** [tests/test_user_data_db.py:134](../../../tests/test_user_data_db.py#L134)

<a id="tests-test_user_data_db-py-test_ud13_unreachable_mysql_gives_a_clear_message_not_a_traceback"></a>
<!-- def: tests/test_user_data_db.py::test_UD13_unreachable_mysql_gives_a_clear_message_not_a_traceback -->
#### `test_UD13_unreachable_mysql_gives_a_clear_message_not_a_traceback`

- **Mục đích.** (suy từ tên) Kiểm chứng: UD13 unreachable mysql gives a clear message not a traceback.
- **Input/Output (tự động dò).** Vào: `monkeypatch`, `capsys`. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `setattr`, `main`, `readouterr`
- **Khẳng định (tự động dò, 2).** `cud.main() == 1`; `'cannot reach MySQL' in out and 'docker compose up -d db' in out and ('secret' not in out)`
- **Vị trí.** [tests/test_user_data_db.py:141](../../../tests/test_user_data_db.py#L141)

<a id="tests-test_user_data_db-py-test_ud14_on_a_real_mysql_the_script_creates_the_tables_and_can_run_twice"></a>
<!-- def: tests/test_user_data_db.py::test_UD14_on_a_real_mysql_the_script_creates_the_tables_and_can_run_twice -->
#### `test_UD14_on_a_real_mysql_the_script_creates_the_tables_and_can_run_twice`

- **Mục đích.** (suy từ tên) Kiểm chứng: UD14 on a real mysql the script creates the tables and can run twice.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Lời gọi theo thứ tự (tự động dò).** `skipif`, `getenv`, `startswith`, `replace`, `create_mysql`
- **Khẳng định (tự động dò, 1).** `set(cud.USER_TABLES) <= set(first) and first == second`
- **Vị trí.** [tests/test_user_data_db.py:149](../../../tests/test_user_data_db.py#L149)

<a id="sourcecode-be-tests-readme-md"></a>
<!-- file: sourceCode/BE/tests/README.md -->
## `sourceCode/BE/tests/README.md`

Cách dùng fixture MySQL/SQLite, savepoint isolation, `PERSIST_TEST_DATA`, `REQUIRE_MYSQL`. Một số đoạn nhắc `test_search_engine.py` chưa tồn tại.

- **File:** [sourceCode/BE/tests/README.md](../../../sourceCode/BE/tests/README.md)

<a id="sourcecode-be-tests-data-nlu_eval-jsonl"></a>
<!-- file: sourceCode/BE/tests/data/nlu_eval.jsonl -->
## `sourceCode/BE/tests/data/nlu_eval.jsonl`

200 câu có nhãn (intent, duration, date_hint) cho `tools/eval_nlu.py`.

- **File:** [sourceCode/BE/tests/data/nlu_eval.jsonl](../../../sourceCode/BE/tests/data/nlu_eval.jsonl)

<a id="tests-qa_report-md"></a>
<!-- file: tests/QA_REPORT.md -->
## `tests/QA_REPORT.md`

Báo cáo QA của tester.

- **File:** [tests/QA_REPORT.md](../../../tests/QA_REPORT.md)

<a id="tests-readme-md"></a>
<!-- file: tests/README.md -->
## `tests/README.md`

Mô tả bộ test hệ thống, cách chạy, ánh xạ file -> ID ca kiểm. Ghi kết quả lần chạy gần nhất của nhóm (2026-12-02: 985 pass, 25 skip); tài liệu này không chạy lại toàn bộ.

- **File:** [tests/README.md](../../../tests/README.md)

<a id="tests-bench_results-json"></a>
<!-- file: tests/bench_results.json -->
## `tests/bench_results.json`

Kết quả benchmark đã lưu.

- **File:** [tests/bench_results.json](../../../tests/bench_results.json)

<a id="tests-requirements-ci-txt"></a>
<!-- file: tests/requirements-ci.txt -->
## `tests/requirements-ci.txt`

Gói thêm cho CI runner (pytest).

- **File:** [tests/requirements-ci.txt](../../../tests/requirements-ci.txt)

<a id="tests-search_eval-jsonl"></a>
<!-- file: tests/search_eval.jsonl -->
## `tests/search_eval.jsonl`

Tập truy vấn có nhãn (và ngoài phạm vi) cho đo chất lượng truy hồi.

- **File:** [tests/search_eval.jsonl](../../../tests/search_eval.jsonl)

<a id="tests-search_eval_corpus-jsonl"></a>
<!-- file: tests/search_eval_corpus.jsonl -->
## `tests/search_eval_corpus.jsonl`

Corpus đi kèm tập truy vấn trên.

- **File:** [tests/search_eval_corpus.jsonl](../../../tests/search_eval_corpus.jsonl)
