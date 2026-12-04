# Backend: hợp đồng dùng chung và điểm khởi động

[Về mục lục](../README.md) · [Bảng đối chiếu](../90-doi-chieu.md)

> Phần ghi **(tự động dò)** do script sinh từ mã bằng `ast`; phần còn lại viết tay sau khi đọc mã. Sinh lại: `python docs/learning_handbook/tools/build.py`.

## Mục lục trang

- [`sourceCode/BE/database.py`](#sourcecode-be-database-py) (11 định nghĩa)
- [`sourceCode/BE/main.py`](#sourcecode-be-main-py) (14 định nghĩa)
- [`sourceCode/BE/models.py`](#sourcecode-be-models-py) (43 định nghĩa)

<a id="sourcecode-be-database-py"></a>
<!-- file: sourceCode/BE/database.py -->
## `sourceCode/BE/database.py`

**Vai trò.** Hợp đồng khóa: tạo engine/session MySQL, tiện ích múi giờ và lưới 15 phút, helper truy vấn an toàn (cô lập theo `owner_id` + soft delete), migration cột idempotent.

**Phụ thuộc:** `sqlalchemy`, driver `pymysql`, `models`. **Nối với:** `main.py` (lifespan, `/health/db`), mọi router qua `Depends(get_db)`, script crawler, test.

**Cấu hình đọc theo thứ tự ưu tiên (sau đè trước):** `sourceCode/Database/assistant_deploy/.env` < `sourceCode/BE/.env` < biến môi trường. Không commit file `.env`.

**Lưu ý khi import:** module tạo `engine` ngay lúc import (chưa mở kết nối thật); test thay thế engine/dependency trong `conftest.py`.

**Kiến thức:** connection string, URL-encoding mật khẩu, connection pool, `wait_timeout` của MySQL, unit of work/session, transaction.

- **File:** [sourceCode/BE/database.py](../../../sourceCode/BE/database.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/models.py`
- **Được import bởi (tự động dò):** `QA  docs/db_checks.py`, `sourceCode/BE/main.py`, `sourceCode/BE/routers/assistant.py`, `sourceCode/BE/routers/auth.py`, `sourceCode/BE/routers/events.py`, `sourceCode/BE/routers/ingestion.py`, `sourceCode/BE/routers/oauth.py`, `sourceCode/BE/routers/proposals.py`, `sourceCode/BE/routers/reminders.py`, `sourceCode/BE/routers/search.py`, `sourceCode/BE/routers/tasks.py`, `sourceCode/BE/services/ai_logging.py`, `sourceCode/BE/services/inference_queue.py`, `sourceCode/BE/services/llm_config.py` và 44 file khác

<a id="sourcecode-be-database-py-_read_dotenv_file"></a>
<!-- def: sourceCode/BE/database.py::_read_dotenv_file -->
### `_read_dotenv_file`

`def _read_dotenv_file(env_path: Path) -> dict[str, str]`

- **Mục đích.** Đọc file `.env` đơn giản mà không cần thư viện.
- **Input/Output (tự động dò).** Vào: `env_path` (`Path`). Ra: `dict[str, str]`.
- **Luồng xử lý.** Không có file thì trả `{}`; bỏ dòng trống/comment/không có `=`; tách tại dấu `=` đầu tiên; bỏ nháy bao ngoài.
- **Kiến thức cần học.** Định dạng dotenv, `pathlib`.
- **Lỗi thường gặp.** Không hỗ trợ `export KEY=`, giá trị nhiều dòng hay comment cuối dòng (comment sẽ dính vào giá trị).
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/database.py:23](../../../sourceCode/BE/database.py#L23)

<a id="sourcecode-be-database-py-resolve_database_url"></a>
<!-- def: sourceCode/BE/database.py::resolve_database_url -->
### `resolve_database_url`

`def resolve_database_url() -> str`

- **Mục đích.** Xác định URL kết nối MySQL.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `str`.
- **Luồng xử lý.** Gộp 3 nguồn cấu hình; nếu có `DATABASE_URL` thì ép driver đồng bộ `pymysql` và thêm `charset=utf8mb4`; nếu không thì dựng từ `DB_USER/DB_PASSWORD/DB_HOST/DB_PORT/DB_NAME` với cổng mặc định 3307.
- **Kiến thức cần học.** `utf8mb4` (tiếng Việt, emoji); `quote_plus`; ánh xạ cổng Docker 3307 -> 3306.
- **Lỗi thường gặp.** Cổng 3306 so với 3307; mật khẩu có ký tự `@`/`#` đặt trực tiếp trong `DATABASE_URL` mà không encode.
- **Gọi tới trong repo (tự động dò theo tên).** `_read_dotenv_file`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/database.py:42](../../../sourceCode/BE/database.py#L42)

<a id="sourcecode-be-database-py-get_db"></a>
<!-- def: sourceCode/BE/database.py::get_db -->
### `get_db`

`def get_db() -> Generator[Session, None, None]`

- **Mục đích.** Dependency của FastAPI cấp một session cho mỗi request.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `Generator[Session, None, None]`.
- **Luồng xử lý.** Mở `SessionLocal()`, `yield`, đóng trong `finally`.
- **Kiến thức cần học.** Generator dependency, vòng đời request.
- **Lỗi thường gặp.** Quên `commit()` (autocommit tắt) nên dữ liệu không được lưu; giữ session qua thread khác.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/database.py:84](../../../sourceCode/BE/database.py#L84)

<a id="sourcecode-be-database-py-ensure_schema_compatibility"></a>
<!-- def: sourceCode/BE/database.py::ensure_schema_compatibility -->
### `ensure_schema_compatibility`

`def ensure_schema_compatibility(bind_engine: Engine | None=None) -> list[str]`

- **Mục đích.** "Migration" nhẹ, chạy lặp lại an toàn, cho volume MySQL cũ.
- **Input/Output (tự động dò).** Vào: `bind_engine` (`Engine | None`). Ra: `list[str]`.
- **Luồng xử lý.** Inspect bảng `user_preferences`; thiếu cột `study_program` thì `ALTER TABLE` (DDL khác nhau cho MySQL và SQLite); trả danh sách migration đã áp dụng.
- **Kiến thức cần học.** Idempotency, schema introspection, vì sao `init.sql` không chạy lại khi volume đã tồn tại.
- **Lỗi thường gặp.** Thêm cột mới vào model mà quên guard ở đây gây lỗi `Unknown column` trên máy đã deploy.
- **Test liên quan (tự động dò, 1).** `tests/test_study_program.py::test_SP13_ensure_schema_compatibility_adds_study_program_idempotently`
- **Vị trí.** [sourceCode/BE/database.py:98](../../../sourceCode/BE/database.py#L98)

<a id="sourcecode-be-database-py-to_db_utc"></a>
<!-- def: sourceCode/BE/database.py::to_db_utc -->
### `to_db_utc`

`def to_db_utc(dt: datetime) -> datetime`

- **Mục đích.** Chuẩn hóa datetime trước khi ghi MySQL.
- **Input/Output (tự động dò).** Vào: `dt` (`datetime`). Ra: `datetime`.
- **Luồng xử lý.** Từ chối naive; đổi sang UTC; bỏ giây/microgiây; bỏ `tzinfo`.
- **Kiến thức cần học.** UTC làm chuẩn lưu trữ; MySQL `DATETIME` không lưu múi giờ.
- **Lỗi thường gặp.** Gọi hai lần: lần hai nhận naive và ném `ValueError`.
- **Ném lỗi (tự động dò).** `ValueError('refusing naive datetime; all timestamps must be timezone-…`
- **Test liên quan (tự động dò, 21).** `sourceCode/BE/tests/test_assistant_reminders_api.py::test_understand_falls_back_logs_and_abandons`, `sourceCode/BE/tests/test_assistant_reminders_api.py::test_reschedule_prompt_does_not_abandon`, `sourceCode/BE/tests/test_assistant_reminders_api.py::test_reschedule_inherits_parent_duration_without_clarification`, `sourceCode/BE/tests/test_auth.py::test_mysql_utc_roundtrip_check_constraints_and_owner_isolation`, `sourceCode/BE/tests/test_validator.py::test_commit_import_endpoint_and_safe_reimport_on_mysql`, `tests/test_ai_layer.py::test_AI12_new_root_prompt_abandons_pending_proposals_but_reschedule_does_not` …
- **Vị trí.** [sourceCode/BE/database.py:131](../../../sourceCode/BE/database.py#L131)

<a id="sourcecode-be-database-py-from_db_to_vn"></a>
<!-- def: sourceCode/BE/database.py::from_db_to_vn -->
### `from_db_to_vn`

`def from_db_to_vn(dt: datetime) -> datetime`

- **Mục đích.** Đổi giá trị đọc từ DB sang giờ Việt Nam để trả JSON.
- **Input/Output (tự động dò).** Vào: `dt` (`datetime`). Ra: `datetime`.
- **Luồng xử lý.** Naive được coi là UTC; `astimezone(VN_TZ)`.
- **Kiến thức cần học.** ISO 8601 với offset `+07:00`.
- **Lỗi thường gặp.** Đưa naive giờ VN vào sẽ bị cộng thêm 7 giờ.
- **Test liên quan (tự động dò, 6).** `sourceCode/BE/tests/test_assistant_reminders_api.py::test_split_task_and_batch_respect_min_break_between_max_blocks`, `sourceCode/BE/tests/test_auth.py::test_mysql_utc_roundtrip_check_constraints_and_owner_isolation`, `tests/test_be_domain_and_auth.py::test_BE02_vn_to_utc_roundtrip_is_exact`, `tests/test_time_and_grid.py::test_TIME06_from_db_to_vn_naive_utc_gives_vn_time`, `tests/test_time_and_grid.py::test_TIME07_from_db_to_vn_aware_utc_input`, `tests/test_time_and_grid.py::test_TIME08_roundtrip_vn_utc_vn`
- **Vị trí.** [sourceCode/BE/database.py:143](../../../sourceCode/BE/database.py#L143)

<a id="sourcecode-be-database-py-round_up_to_15m"></a>
<!-- def: sourceCode/BE/database.py::round_up_to_15m -->
### `round_up_to_15m`

`def round_up_to_15m(dt: datetime) -> datetime`

- **Mục đích.** Làm tròn lên mốc 15 phút.
- **Input/Output (tự động dò).** Vào: `dt` (`datetime`). Ra: `datetime`.
- **Luồng xử lý.** Cắt giây rồi cộng phần thiếu đến bội của 15. Lưu ý: 08:00:30 thành 08:00 (cắt giây trước), không lên 08:15.
- **Kiến thức cần học.** Số học modulo trên thời gian.
- **Lỗi thường gặp.** Truyền naive; giả định giây khác 0 sẽ làm tròn lên.
- **Ném lỗi (tự động dò).** `ValueError('datetime must be timezone-aware')`
- **Test liên quan (tự động dò, 3).** `tests/test_be_domain_and_auth.py::test_BE03_round_up_to_15_minute_grid`, `tests/test_time_and_grid.py::test_TIME09_round_up_to_15m_parametrize`, `tests/test_time_and_grid.py::test_TIME10_round_up_to_15m_rejects_naive`
- **Vị trí.** [sourceCode/BE/database.py:154](../../../sourceCode/BE/database.py#L154)

<a id="sourcecode-be-database-py-active_events_stmt"></a>
<!-- def: sourceCode/BE/database.py::active_events_stmt -->
### `active_events_stmt`

`def active_events_stmt(owner_id: int, start_from: Optional[datetime]=None, end_until: Optional[datetime]=None) -> Select[Event]`

- **Mục đích.** Câu SELECT chuẩn cho sự kiện còn hiệu lực của một user, tùy chọn lọc theo cửa sổ.
- **Input/Output (tự động dò).** Vào: `owner_id` (`int`), `start_from` (`Optional[datetime]`), `end_until` (`Optional[datetime]`). Ra: `Select[Event]`.
- **Luồng xử lý.** Lọc `owner_id`, `deleted_at IS NULL`; `end_time >= start_from` và `start_time <= end_until` (bao gồm cả chạm biên); sắp tăng dần.
- **Kiến thức cần học.** Chống IDOR; SQL range overlap; SQLAlchemy `select()`.
- **Lỗi thường gặp.** Lọc cửa sổ ở đây là bao hàm biên, khác `TimeSlot.overlaps` (nghiêm ngặt); đừng dùng kết quả này để kết luận trùng lịch.
- **Gọi tới trong repo (tự động dò theo tên).** `to_db_utc`
- **Test liên quan (tự động dò, 6).** `sourceCode/BE/tests/test_auth.py::test_mysql_utc_roundtrip_check_constraints_and_owner_isolation`, `sourceCode/BE/tests/test_validator.py::test_commit_import_endpoint_and_safe_reimport_on_mysql`, `sourceCode/BE/tests/test_validator.py::test_smart_diff_partial_update_and_part_time_import`, `tests/test_database_layer.py::test_DB13_active_helpers_hide_soft_deleted_rows_and_other_owners`, `tests/test_database_layer.py::test_DB14_active_events_window_filter_is_inclusive_and_ordered`, `tests/test_release_blockers.py::test_RB04_two_parallel_accepts_of_the_same_slot_book_it_once`
- **Vị trí.** [sourceCode/BE/database.py:175](../../../sourceCode/BE/database.py#L175)

<a id="sourcecode-be-database-py-active_courses_stmt"></a>
<!-- def: sourceCode/BE/database.py::active_courses_stmt -->
### `active_courses_stmt`

`def active_courses_stmt(owner_id: int) -> Select[Course]`

- **Mục đích.** SELECT môn học còn hiệu lực của owner.
- **Input/Output (tự động dò).** Vào: `owner_id` (`int`). Ra: `Select[Course]`.
- **Luồng xử lý.** Trả `Select`; caller chạy bằng `db.scalars(stmt)`.
- **Kiến thức cần học.** Query builder trả về đối tượng, chưa thực thi.
- **Lỗi thường gặp.** Dùng `db.get(Course, id)` bỏ qua cả hai điều kiện.
- **Test liên quan (tự động dò, 2).** `sourceCode/BE/tests/test_validator.py::test_commit_import_endpoint_and_safe_reimport_on_mysql`, `tests/test_database_layer.py::test_DB13_active_helpers_hide_soft_deleted_rows_and_other_owners`
- **Vị trí.** [sourceCode/BE/database.py:197](../../../sourceCode/BE/database.py#L197)

<a id="sourcecode-be-database-py-active_tasks_stmt"></a>
<!-- def: sourceCode/BE/database.py::active_tasks_stmt -->
### `active_tasks_stmt`

`def active_tasks_stmt(owner_id: int) -> Select[Task]`

- **Mục đích.** SELECT task còn hiệu lực của owner.
- **Input/Output (tự động dò).** Vào: `owner_id` (`int`). Ra: `Select[Task]`.
- **Luồng xử lý.** Như trên cho `Task`.
- **Kiến thức cần học.** Như trên.
- **Lỗi thường gặp.** Như trên.
- **Test liên quan (tự động dò, 1).** `tests/test_database_layer.py::test_DB13_active_helpers_hide_soft_deleted_rows_and_other_owners`
- **Vị trí.** [sourceCode/BE/database.py:210](../../../sourceCode/BE/database.py#L210)

<a id="sourcecode-be-database-py-abandon_pending_proposals"></a>
<!-- def: sourceCode/BE/database.py::abandon_pending_proposals -->
### `abandon_pending_proposals`

`def abandon_pending_proposals(db: Session, owner_id: int) -> int`

- **Mục đích.** Đóng mọi đề xuất `PROPOSED` khi người dùng mở chủ đề mới.
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `owner_id` (`int`). Ra: `int`.
- **Luồng xử lý.** Bulk `UPDATE` theo owner; trả `rowcount`. Không tự commit.
- **Kiến thức cần học.** Bulk update trong SQLAlchemy 2.0; transaction do caller quản lý.
- **Lỗi thường gặp.** Quên commit; hoặc tin object đã nạp trong session tự đồng bộ mà không refresh.
- **Test liên quan (tự động dò, 1).** `tests/test_database_layer.py::test_DB15_abandon_pending_proposals_only_touches_owner_and_proposed`
- **Vị trí.** [sourceCode/BE/database.py:223](../../../sourceCode/BE/database.py#L223)

<a id="sourcecode-be-main-py"></a>
<!-- file: sourceCode/BE/main.py -->
## `sourceCode/BE/main.py`

**Vai trò.** Điểm vào FastAPI (`uvicorn main:app`): nạp `.env`, đăng ký router, CORS, middleware chẩn đoán, health check, endpoint debug, và khởi động (tạo bảng, migration, seed knowledge base ở thread nền, telemetry). PIC: lam.

**Phụ thuộc:** `database`, `models`, `services.kb_models`, `services.llm_config`, `services.security`, `services.ai_logging`, `services.telemetry`, toàn bộ `routers`. Thứ tự import quan trọng: `load_be_dotenv()` chạy trước khi import router.

**Chạy:** trong `sourceCode/BE`: `..\..\.venv\Scripts\python.exe -m uvicorn main:app --reload --port 8000`; tài liệu API tự sinh ở `/docs`. Docker: xem `Dockerfile` và compose (cổng 8080).

**Biến môi trường dùng ở đây:** `CORS_ORIGINS`, `BE_HTTP_ERROR_LOG_PATH`, `ACADEMIC_KB_DATA_DIR`, `ACADEMIC_KB_CRAWLER_DIR`, `AUTO_SEED_ACADEMIC_KB`, `ENABLE_DEBUG_API`, `DEBUG_API_KEY`.

**Kiến thức:** ASGI, uvicorn, lifespan, middleware, CORS, mã trạng thái HTTP, structured logging JSONL, thread daemon.

- **File:** [sourceCode/BE/main.py](../../../sourceCode/BE/main.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/services/kb_models.py`, `sourceCode/BE/services/llm_config.py`, `sourceCode/BE/routers/assistant.py`, `sourceCode/BE/routers/auth.py`, `sourceCode/BE/routers/events.py`, `sourceCode/BE/routers/ingestion.py`, `sourceCode/BE/routers/oauth.py`, `sourceCode/BE/routers/proposals.py`, `sourceCode/BE/routers/reminders.py`, `sourceCode/BE/routers/search.py`, `sourceCode/BE/routers/tasks.py`, `sourceCode/BE/services/ai_logging.py` và 4 file khác

<a id="sourcecode-be-main-py-_classify_error_source"></a>
<!-- def: sourceCode/BE/main.py::_classify_error_source -->
### `_classify_error_source`

`def _classify_error_source(status_code: int, payload: object) -> str`

- **Mục đích.** Gắn nhãn tầng gây lỗi cho một response HTTP.
- **Input/Output (tự động dò).** Vào: `status_code` (`int`), `payload` (`object`). Ra: `str`.
- **Luồng xử lý.** 404 với `detail == "Not Found"` là sai URL; 422 là lỗi validate; 401/403 là auth; >=500 là lỗi server; còn lại là quy tắc nghiệp vụ.
- **Kiến thức cần học.** Ý nghĩa mã HTTP; FastAPI trả 422 cho lỗi Pydantic.
- **Lỗi thường gặp.** Endpoint tự trả 404 với đúng chuỗi "Not Found" sẽ bị phân loại nhầm là sai URL.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/main.py:48](../../../sourceCode/BE/main.py#L48)

<a id="sourcecode-be-main-py-_record_be_error"></a>
<!-- def: sourceCode/BE/main.py::_record_be_error -->
### `_record_be_error`

`def _record_be_error(entry: dict) -> None`

- **Mục đích.** Lưu lỗi vào bộ đệm vòng và file JSONL.
- **Input/Output (tự động dò).** Vào: `entry` (`dict`). Ra: `None`.
- **Luồng xử lý.** Giữ khóa; `deque(maxlen=100)` tự bỏ phần tử cũ; tạo thư mục và append một dòng JSON; lỗi đĩa bị bỏ qua.
- **Kiến thức cần học.** Thread safety (`threading.Lock`), JSON Lines.
- **Lỗi thường gặp.** Chạy nhiều worker thì mỗi process có bộ đệm riêng; file log không tự xoay vòng.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/main.py:61](../../../sourceCode/BE/main.py#L61)

<a id="sourcecode-be-main-py-_read_recent_ai_errors"></a>
<!-- def: sourceCode/BE/main.py::_read_recent_ai_errors -->
### `_read_recent_ai_errors`

`def _read_recent_ai_errors(limit: int) -> list[dict]`

- **Mục đích.** Đọc N lỗi AI mới nhất.
- **Input/Output (tự động dò).** Vào: `limit` (`int`). Ra: `list[dict]`.
- **Luồng xử lý.** Đọc toàn file, lấy N dòng cuối, parse từng dòng (hỏng thì giữ `raw_line`), đảo để mới nhất đứng đầu.
- **Kiến thức cần học.** JSONL, xử lý dữ liệu bẩn.
- **Lỗi thường gặp.** Đọc cả file vào RAM, chậm khi log lớn.
- **Gọi tới trong repo (tự động dò theo tên).** `exists`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/main.py:73](../../../sourceCode/BE/main.py#L73)

<a id="sourcecode-be-main-py-_extract_be_origin"></a>
<!-- def: sourceCode/BE/main.py::_extract_be_origin -->
### `_extract_be_origin`

`def _extract_be_origin(exc: Exception) -> str`

- **Mục đích.** Tìm frame sâu nhất thuộc mã BE trong traceback.
- **Input/Output (tự động dò).** Vào: `exc` (`Exception`). Ra: `str`.
- **Luồng xử lý.** Duyệt ngược `extract_tb`; nếu không có frame BE thì lấy frame cuối.
- **Kiến thức cần học.** Traceback, module `traceback`.
- **Lỗi thường gặp.** So khớp theo tiền tố đường dẫn: thư viện cài bên trong thư mục BE (venv) cũng sẽ khớp.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/main.py:94](../../../sourceCode/BE/main.py#L94)

<a id="sourcecode-be-main-py-_academic_seed_dirs"></a>
<!-- def: sourceCode/BE/main.py::_academic_seed_dirs -->
### `_academic_seed_dirs`

`def _academic_seed_dirs(main_file: Path) -> tuple[Path | None, Path | None]`

- **Mục đích.** Xác định thư mục dữ liệu UniInfo và thư mục script crawler.
- **Input/Output (tự động dò).** Vào: `main_file` (`Path`). Ra: `tuple[Path | None, Path | None]`.
- **Luồng xử lý.** Biến môi trường được ưu tiên (Docker mount); nếu không thì suy từ gốc repo (`parents[2]`); không suy được thì `None`.
- **Kiến thức cần học.** `Path.parents`; khác biệt bố cục thư mục giữa host và container.
- **Lỗi thường gặp.** Trong container `/app` không đủ cấp thư mục, phải đặt biến môi trường.
- **Test liên quan (tự động dò, 1).** `tests/test_security_and_ops.py::test_SO11_docker_keeps_data_and_finds_the_academic_files`
- **Vị trí.** [sourceCode/BE/main.py:106](../../../sourceCode/BE/main.py#L106)

<a id="sourcecode-be-main-py-_bootstrap_academic_kb_if_empty"></a>
<!-- def: sourceCode/BE/main.py::_bootstrap_academic_kb_if_empty -->
### `_bootstrap_academic_kb_if_empty`

`def _bootstrap_academic_kb_if_empty() -> None`

- **Mục đích.** Tự nạp knowledge base học vụ lần chạy đầu.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `None`.
- **Luồng xử lý.** Bỏ qua khi chạy pytest hoặc `AUTO_SEED_ACADEMIC_KB=0`; kiểm tra thư mục; (1) tạo bảng `kb_*`, nếu `KbLecturer` rỗng thì chạy `kb_load.load(..., approve=True)`; (2) nếu thiếu file index vector hoặc index còn nguồn kiểu đường dẫn `.md` cũ thì dựng lại bằng `load_into_backend_kb.load(rebuild=True)`. Mỗi bước bắt lỗi riêng và chỉ in cảnh báo.
- **Kiến thức cần học.** Bootstrap idempotent, import module động bằng `importlib.util`, vector index.
- **Lỗi thường gặp.** Lỗi seed không làm server chết nên dễ không để ý: đọc log `[ACADEMIC KB BOOTSTRAP]`. Trong lúc seed, tìm kiếm có thể trả rỗng.
- **Gọi tới trong repo (tự động dò theo tên).** `_academic_seed_dirs`, `_load_script`, `commit`, `_get_academic_kb_dir`, `VectorIndex`, `has_sources_matching`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/main.py:122](../../../sourceCode/BE/main.py#L122)

<a id="sourcecode-be-main-py-_bootstrap_academic_kb_if_empty-_load_script"></a>
<!-- def: sourceCode/BE/main.py::_bootstrap_academic_kb_if_empty._load_script -->
### `_bootstrap_academic_kb_if_empty._load_script`

`def _load_script(script_name: str)`

- **Mục đích.** Import một script crawler theo đường dẫn file.
- **Input/Output (tự động dò).** Vào: `script_name` (`str`). Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** `spec_from_file_location` + `exec_module`; trả `None` nếu không tạo được spec.
- **Kiến thức cần học.** Cơ chế import của Python.
- **Lỗi thường gặp.** Script dùng import tương đối cần `sys.path` phù hợp.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/main.py:133](../../../sourceCode/BE/main.py#L133)

<a id="sourcecode-be-main-py-lifespan"></a>
<!-- def: sourceCode/BE/main.py::lifespan -->
### `lifespan`

`async def lifespan(_: FastAPI)`

- **Mục đích.** Quản lý khởi động và tắt ứng dụng.
- **Input/Output (tự động dò).** Vào: `_` (`FastAPI`). Ra: generator.
- **Luồng xử lý.** Kiểm tra cấu hình bảo mật (có thể dừng khởi động); `create_all`; `ensure_schema_compatibility`; seed KB ở thread daemon (trừ khi pytest); `collector.start()`; khi tắt gọi `collector.stop()`.
- **Kiến thức cần học.** `asynccontextmanager`, lifespan của ASGI.
- **Lỗi thường gặp.** `create_all` bị bọc `except: pass`: DB chết vẫn khởi động, `/health` vẫn 200; phải kiểm tra `/health/db`.
- **Gọi tới trong repo (tự động dò theo tên).** `validate_security_config`, `ensure_schema_compatibility`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/main.py:178](../../../sourceCode/BE/main.py#L178)

<a id="sourcecode-be-main-py-diagnostic_error_middleware"></a>
<!-- def: sourceCode/BE/main.py::diagnostic_error_middleware -->
### `diagnostic_error_middleware`

`async def diagnostic_error_middleware(request: Request, call_next)`

- **Mục đích.** Thêm `X-Request-ID`, thời gian xử lý, phân loại và ghi mọi lỗi 4xx/5xx.
- **Input/Output (tự động dò).** Vào: `request` (`Request`), `call_next`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Gọi `call_next`; exception thì log traceback và trả 500 JSON không lộ chi tiết; response >=400 (trừ endpoint debug) thì đọc hết `body_iterator`, parse, ghi log, rồi dựng lại `Response` với header mới.
- **Kiến thức cần học.** Middleware HTTP, streaming response, correlation id.
- **Lỗi thường gặp.** Đã đọc `body_iterator` thì phải dựng response mới, nếu không client nhận body rỗng. `detail` lỗi 422 có thể chứa dữ liệu người dùng và được ghi xuống file.
- **Gọi tới trong repo (tự động dò theo tên).** `_extract_be_origin`, `_classify_error_source`, `_record_be_error`, `error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/main.py:220](../../../sourceCode/BE/main.py#L220)

<a id="sourcecode-be-main-py-health_check"></a>
<!-- def: sourceCode/BE/main.py::health_check -->
### `health_check`

`def health_check() -> dict[str, str]`

- **Mục đích.** Liveness: process còn phục vụ.
- **Route (tự động dò).** `GET /health`
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `dict[str, str]`.
- **Luồng xử lý.** Trả `{"status": "ok"}`, không đụng DB.
- **Kiến thức cần học.** Liveness và readiness.
- **Lỗi thường gặp.** Dùng làm bằng chứng DB ổn là sai.
- **Test liên quan (tự động dò, 2).** `sourceCode/BE/tests/test_assistant_reminders_api.py::test_x_process_time_ms_header`, `tests/test_fe_event_store.py::test_ST03_status_server_has_its_own_health_endpoint`
- **Vị trí.** [sourceCode/BE/main.py:326](../../../sourceCode/BE/main.py#L326)

<a id="sourcecode-be-main-py-health_db"></a>
<!-- def: sourceCode/BE/main.py::health_db -->
### `health_db`

`def health_db(db: Session=Depends(get_db)) -> dict[str, str]`

- **Mục đích.** Readiness có chạm MySQL.
- **Route (tự động dò).** `GET /health/db`
- **Input/Output (tự động dò).** Vào: `db` (`Session`). Ra: `dict[str, str]`.
- **Luồng xử lý.** `SELECT 1`; lỗi thì 503 kèm tên lớp exception.
- **Kiến thức cần học.** Healthcheck cho Docker/giám sát.
- **Lỗi thường gặp.** Trả thêm chuỗi lỗi đầy đủ có thể lộ host/user DB; mã hiện chỉ trả tên lớp.
- **Ném lỗi (tự động dò).** `HTTPException(503, f'database unreachable: {type(exc).__name__}')`
- **Test liên quan (tự động dò, 1).** `tests/test_database_layer.py::test_DB21_health_db_really_queries_mysql_and_reports_503_when_down`
- **Vị trí.** [sourceCode/BE/main.py:331](../../../sourceCode/BE/main.py#L331)

<a id="sourcecode-be-main-py-_sanitize_debug_http_entry"></a>
<!-- def: sourceCode/BE/main.py::_sanitize_debug_http_entry -->
### `_sanitize_debug_http_entry`

`def _sanitize_debug_http_entry(entry: dict) -> dict`

- **Mục đích.** Bỏ traceback trước khi trả qua API.
- **Input/Output (tự động dò).** Vào: `entry` (`dict`). Ra: `dict`.
- **Luồng xử lý.** Copy dict và `pop("traceback")`.
- **Kiến thức cần học.** Giảm lộ thông tin nội bộ.
- **Lỗi thường gặp.** Trường `detail`/`query` vẫn được trả; không đưa bí mật vào query string.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/main.py:340](../../../sourceCode/BE/main.py#L340)

<a id="sourcecode-be-main-py-_sanitize_debug_ai_entry"></a>
<!-- def: sourceCode/BE/main.py::_sanitize_debug_ai_entry -->
### `_sanitize_debug_ai_entry`

`def _sanitize_debug_ai_entry(entry: dict) -> dict`

- **Mục đích.** Che dữ liệu nhạy cảm trong log AI.
- **Input/Output (tự động dò).** Vào: `entry` (`dict`). Ra: `dict`.
- **Luồng xử lý.** `user_id` thành "redacted"; `prompt`, `raw_output`, `retrieved_context`, `raw_line` thành "[redacted]".
- **Kiến thức cần học.** Data minimization, PII.
- **Lỗi thường gặp.** Thêm trường log mới chứa nội dung người dùng mà quên bổ sung vào danh sách che.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/main.py:346](../../../sourceCode/BE/main.py#L346)

<a id="sourcecode-be-main-py-get_diagnostic_logs"></a>
<!-- def: sourceCode/BE/main.py::get_diagnostic_logs -->
### `get_diagnostic_logs`

`def get_diagnostic_logs(limit: int=Query(default=30, ge=1, le=100, description='maximum number of recent error records to return'), x_debug_key: str | None=Header(default=None, alias='X-Debug-Key')) -> dict`

- **Mục đích.** `GET /api/v1/debug/logs` tự chẩn đoán.
- **Route (tự động dò).** `GET /api/v1/debug/logs`
- **Input/Output (tự động dò).** Vào: `limit` (`int`), `x_debug_key` (`str | None`). Ra: `dict`.
- **Luồng xử lý.** Chỉ bật khi `ENABLE_DEBUG_API=1` (nếu không trả 404 như không tồn tại); so khóa `X-Debug-Key` bằng `secrets.compare_digest`; trả lỗi HTTP, lỗi AI, lời gọi AI gần đây và cấu hình AI runtime.
- **Kiến thức cần học.** Feature flag, timing-safe comparison.
- **Lỗi thường gặp.** Bật trên môi trường công khai với khóa yếu; quên header nhận 403.
- **Gọi tới trong repo (tự động dò theo tên).** `_sanitize_debug_http_entry`, `_sanitize_debug_ai_entry`, `_read_recent_ai_errors`, `read_recent_ai_calls`, `describe_runtime_ai_config`
- **Ném lỗi (tự động dò).** `HTTPException(status_code=403, detail='Forbidden')`; `HTTPException(status_code=404, detail='Not Found')`
- **Test liên quan (tự động dò, 3).** `sourceCode/BE/tests/test_ai_endpoints_audit.py::test_feature2_tc01_to_tc11_and_edge_cases_invoke_llm_and_write_audit_log`, `sourceCode/BE/tests/test_ai_endpoints_audit.py::test_feature2_tc12_llm_down_logs_fallback_and_returns_slots`, `sourceCode/BE/tests/test_audit_fixes.py::test_a1_a2_debug_endpoint_gated_and_500_sanitized`
- **Vị trí.** [sourceCode/BE/main.py:357](../../../sourceCode/BE/main.py#L357)

<a id="sourcecode-be-models-py"></a>
<!-- file: sourceCode/BE/models.py -->
## `sourceCode/BE/models.py`

**Vai trò.** "Hợp đồng dùng chung" bị khóa (xem `AGENTS.md` mục 1): định nghĩa toàn bộ Enum, dataclass miền nghiệp vụ và ORM model. Mọi router/service import từ đây, không được định nghĩa lại.

**Cấu trúc 4 phần:** (1) Enum chuẩn hóa; (2) dataclass thuần Python cho parser/engine/validator (không phụ thuộc DB nên test nhanh); (3) ORM SQLAlchemy 2.0 ánh xạ bảng MySQL; (4) bảng log vận hành.

**Phụ thuộc:** chỉ `sqlalchemy` và thư viện chuẩn (`dataclasses`, `enum`, `datetime`). **Được dùng bởi:** `database.py`, `main.py`, mọi file trong `routers/`, `services/`, và test.

**Kiến thức cần học:** `Enum`/`IntEnum`, kế thừa `str, Enum` để serialize JSON; `@dataclass`, `frozen=True`, `__post_init__`; kiểu `Mapped[...]` và `mapped_column` của SQLAlchemy 2.0; khóa chính/ngoại, `ON DELETE CASCADE` và `SET NULL`; ràng buộc `UNIQUE`, `CHECK`, index nhiều cột; khác biệt giữa domain object và ORM object; datetime "aware" và "naive".

**Cách kiểm tra:** `.venv\Scripts\python.exe -m pytest tests/test_database_layer.py sourceCode/BE/tests/test_validator.py -q`. Mọi thay đổi schema phải đồng bộ `schema.sql`/`init.sql` và guard trong `database.ensure_schema_compatibility` (AGENTS.md mục 10.1).

- **File:** [sourceCode/BE/models.py](../../../sourceCode/BE/models.py)
- **Được import bởi (tự động dò):** `QA  docs/db_checks.py`, `sourceCode/BE/database.py`, `sourceCode/BE/main.py`, `sourceCode/BE/routers/assistant.py`, `sourceCode/BE/routers/auth.py`, `sourceCode/BE/routers/events.py`, `sourceCode/BE/routers/ingestion.py`, `sourceCode/BE/routers/oauth.py`, `sourceCode/BE/routers/proposals.py`, `sourceCode/BE/routers/reminders.py`, `sourceCode/BE/routers/search.py`, `sourceCode/BE/routers/tasks.py`, `sourceCode/BE/services/ai_logging.py`, `sourceCode/BE/services/inference_queue.py` và 44 file khác

<a id="sourcecode-be-models-py-authprovider"></a>
<!-- def: sourceCode/BE/models.py::AuthProvider -->
### `AuthProvider`

`class AuthProvider(str, Enum)`

- **Mục đích.** Liệt kê cách đăng nhập: `PASSWORD`, `GOOGLE`, `GITHUB`.
- **Input/Output (tự động dò).** Trường: `PASSWORD`, `GOOGLE`, `GITHUB`.
- **Luồng xử lý.** Giá trị chữ thường được lưu vào cột `auth_identities.provider` nhờ `values_callable` ở `AuthIdentity.provider`.
- **Kiến thức cần học.** `str` Enum; Enum của MySQL; khái niệm identity provider, OAuth2.
- **Lỗi thường gặp.** SQLAlchemy mặc định lưu *tên* thành viên (`PASSWORD`) chứ không phải giá trị (`password`); quên `values_callable` sẽ lệch với schema.
- **Test liên quan (tự động dò, 8).** `sourceCode/BE/tests/test_auth.py::test_register_login_and_mysql_three_table_atomicity`, `sourceCode/BE/tests/test_auth.py::test_delete_account_hard_deletes_all_user_data_and_revokes_tokens`, `tests/test_be_domain_and_auth.py::test_BE13_register_creates_user_identity_and_default_preferences`, `tests/test_be_oauth.py::test_OA03_first_google_login_creates_user_identity_and_default_preferences`, `tests/test_be_oauth.py::test_OA05_github_numeric_id_is_stored_as_text`, `tests/test_database_layer.py::test_DB03_enum_values_match_between_init_sql_and_orm` …
- **Vị trí.** [sourceCode/BE/models.py:33](../../../sourceCode/BE/models.py#L33)

<a id="sourcecode-be-models-py-eventkind"></a>
<!-- def: sourceCode/BE/models.py::EventKind -->
### `EventKind`

`class EventKind(str, Enum)`

- **Mục đích.** Phân loại mọi mục lịch trong bảng hợp nhất `events`: `CLASS`, `EXAM`, `DEADLINE`, `EVENT`, `TASK`.
- **Input/Output (tự động dò).** Trường: `CLASS`, `EXAM`, `DEADLINE`, `EVENT`, `TASK`.
- **Luồng xử lý.** Quyết định hành vi: `DEADLINE` có thời lượng 0 và không chặn khung giờ; `TASK` sinh ra khi xác nhận Proposal; `CLASS` gắn `course_id`.
- **Kiến thức cần học.** Mô hình "single table" với cột phân loại (discriminator).
- **Lỗi thường gặp.** Tạo `DEADLINE` có `start != end` bị `EventDomain.__post_init__` từ chối.
- **Test liên quan (tự động dò, 37).** `sourceCode/BE/tests/test_auth.py::test_mysql_utc_roundtrip_check_constraints_and_owner_isolation`, `sourceCode/BE/tests/test_auth.py::test_delete_account_hard_deletes_all_user_data_and_revokes_tokens`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_search_events_filters_semantic_and_b16_redirect`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_b07_validator_sweep_line_equivalence_and_speed`, `sourceCode/BE/tests/test_validator.py::test_check_hard_conflict_boundary_cases`, `sourceCode/BE/tests/test_validator.py::test_commit_import_endpoint_and_safe_reimport_on_mysql` …
- **Vị trí.** [sourceCode/BE/models.py:39](../../../sourceCode/BE/models.py#L39)

<a id="sourcecode-be-models-py-csvrowkind"></a>
<!-- def: sourceCode/BE/models.py::CsvRowKind -->
### `CsvRowKind`

`class CsvRowKind(str, Enum)`

- **Mục đích.** Giá trị hợp lệ của cột `kind` trong CSV trung gian của parser (không có `TASK` vì task không đến từ file).
- **Input/Output (tự động dò).** Trường: `CLASS`, `EXAM`, `DEADLINE`, `EVENT`.
- **Luồng xử lý.** Parser chuyển chuỗi trong file thành thành viên enum; ingestion ánh xạ sang `EventKind`.
- **Kiến thức cần học.** Tách schema đầu vào khỏi schema lưu trữ.
- **Lỗi thường gặp.** Dùng lẫn `CsvRowKind` và `EventKind` (hai enum khác nhau dù trùng tên giá trị).
- **Test liên quan (tự động dò, 4).** `sourceCode/BE/tests/test_academic_profile.py::test_validator_skips_tet_and_thpt_break_weeks_for_semester_windows`, `sourceCode/BE/tests/test_academic_profile.py::test_custom_short_class_range_does_not_hit_semester_exclusions`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_b07_validator_sweep_line_equivalence_and_speed`, `tests/test_be_ingestion_search.py::test_BE21_parser_accepts_clean_csv`
- **Vị trí.** [sourceCode/BE/models.py:47](../../../sourceCode/BE/models.py#L47)

<a id="sourcecode-be-models-py-weekday"></a>
<!-- def: sourceCode/BE/models.py::Weekday -->
### `Weekday`

`class Weekday(str, Enum)`

- **Mục đích.** Thứ trong tuần dạng `MON`..`SUN`.
- **Input/Output (tự động dò).** Trường: `MON`, `TUE`, `WED`, `THU`, `FRI`, `SAT`, `SUN`.
- **Luồng xử lý.** Parser nhận diện thứ tiếng Việt/Anh rồi trả về enum; ingestion dùng để bung lịch lặp hàng tuần.
- **Kiến thức cần học.** `date.weekday()` của Python trả 0 cho thứ Hai.
- **Lỗi thường gặp.** Nhầm quy ước Việt Nam ("Thứ 2" là thứ Hai) với chỉ số 0-based.
- **Test liên quan (tự động dò, 8).** `sourceCode/BE/tests/test_academic_profile.py::test_validator_skips_tet_and_thpt_break_weeks_for_semester_windows`, `sourceCode/BE/tests/test_academic_profile.py::test_custom_short_class_range_does_not_hit_semester_exclusions`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_b07_validator_sweep_line_equivalence_and_speed`, `tests/test_parser_formats.py::TestScheduleCell.test_sessions_are_split_and_normalised`, `tests/test_parser_formats.py::TestScheduleCell.test_weekday_tokens`, `tests/test_parser_formats.py::TestAliasedTables.test_markdown_table_with_vietnamese_headers` …
- **Vị trí.** [sourceCode/BE/models.py:54](../../../sourceCode/BE/models.py#L54)

<a id="sourcecode-be-models-py-eventsource"></a>
<!-- def: sourceCode/BE/models.py::EventSource -->
### `EventSource`

`class EventSource(str, Enum)`

- **Mục đích.** Nguồn gốc sự kiện: `IMPORTED`, `AI_CREATED`, `MANUAL`.
- **Input/Output (tự động dò).** Trường: `IMPORTED`, `AI_CREATED`, `MANUAL`.
- **Luồng xử lý.** Re-import thời khóa biểu chỉ soft delete `IMPORTED`, giữ nguyên hai loại còn lại.
- **Kiến thức cần học.** Lineage dữ liệu (DE): luôn ghi nguồn để nạp lại an toàn, idempotent.
- **Lỗi thường gặp.** Gán sai source khiến dữ liệu người dùng tự tạo bị xóa khi nạp lại file.
- **Test liên quan (tự động dò, 28).** `sourceCode/BE/tests/test_auth.py::test_mysql_utc_roundtrip_check_constraints_and_owner_isolation`, `sourceCode/BE/tests/test_auth.py::test_delete_account_hard_deletes_all_user_data_and_revokes_tokens`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_b07_validator_sweep_line_equivalence_and_speed`, `sourceCode/BE/tests/test_validator.py::test_check_hard_conflict_boundary_cases`, `sourceCode/BE/tests/test_validator.py::test_commit_import_endpoint_and_safe_reimport_on_mysql`, `tests/test_be_ingestion_search.py::test_BE34_reimport_replaces_only_imported_events` …
- **Vị trí.** [sourceCode/BE/models.py:64](../../../sourceCode/BE/models.py#L64)

<a id="sourcecode-be-models-py-proposalstatus"></a>
<!-- def: sourceCode/BE/models.py::ProposalStatus -->
### `ProposalStatus`

`class ProposalStatus(str, Enum)`

- **Mục đích.** Trạng thái của đề xuất AI: `PROPOSED`, `CONFIRMED`, `REJECTED`, `RESCHEDULED`, `ABANDONED`.
- **Input/Output (tự động dò).** Trường: `PROPOSED`, `CONFIRMED`, `REJECTED`, `RESCHEDULED`, `ABANDONED`.
- **Luồng xử lý.** `PROPOSED` là trạng thái duy nhất còn thao tác được; các trạng thái khác là kết thúc.
- **Kiến thức cần học.** Máy trạng thái hữu hạn (finite state machine).
- **Lỗi thường gặp.** Xác nhận hai lần cùng một proposal; phải kiểm tra trạng thái trước khi chuyển.
- **Test liên quan (tự động dò, 29).** `sourceCode/BE/tests/test_assistant_reminders_api.py::test_understand_falls_back_logs_and_abandons`, `sourceCode/BE/tests/test_assistant_reminders_api.py::test_reschedule_prompt_does_not_abandon`, `sourceCode/BE/tests/test_assistant_reminders_api.py::test_reschedule_inherits_parent_duration_without_clarification`, `sourceCode/BE/tests/test_audit_fixes.py::test_b1_b2_b3_b4_events_conflicts_atomic_confirm_and_nl_prefs`, `sourceCode/BE/tests/test_auth.py::test_delete_account_hard_deletes_all_user_data_and_revokes_tokens`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_reschedule_afternoon_not_redirected_and_query_does_not_mutate_parent` …
- **Vị trí.** [sourceCode/BE/models.py:70](../../../sourceCode/BE/models.py#L70)

<a id="sourcecode-be-models-py-studyprogram"></a>
<!-- def: sourceCode/BE/models.py::StudyProgram -->
### `StudyProgram`

`class StudyProgram(str, Enum)`

- **Mục đích.** Chương trình học: `CLC` (chất lượng cao) hoặc `DAI_TRA` (đại trà), ảnh hưởng cách suy ra học kỳ.
- **Input/Output (tự động dò).** Trường: `CLC`, `DAI_TRA`.
- **Luồng xử lý.** Lưu trong `user_preferences.study_program`, đọc bởi `services/study_program.py`.
- **Kiến thức cần học.** Giá trị mặc định phía ORM (`default`) khác phía DB (`server_default`).
- **Lỗi thường gặp.** Cơ sở dữ liệu cũ thiếu cột này; xử lý bằng `ensure_schema_compatibility`.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/models.py:78](../../../sourceCode/BE/models.py#L78)

<a id="sourcecode-be-models-py-taskstatus"></a>
<!-- def: sourceCode/BE/models.py::TaskStatus -->
### `TaskStatus`

`class TaskStatus(str, Enum)`

- **Mục đích.** `PENDING` (chưa xếp lịch), `SCHEDULED` (đã xác nhận), `COMPLETED`.
- **Input/Output (tự động dò).** Trường: `PENDING`, `SCHEDULED`, `COMPLETED`.
- **Luồng xử lý.** Xác nhận proposal chuyển task sang `SCHEDULED`.
- **Kiến thức cần học.** Vòng đời thực thể.
- **Lỗi thường gặp.** Quên cập nhật status khi xóa các event của task.
- **Test liên quan (tự động dò, 15).** `sourceCode/BE/tests/test_audit_fixes.py::test_b1_b2_b3_b4_events_conflicts_atomic_confirm_and_nl_prefs`, `sourceCode/BE/tests/test_auth.py::test_delete_account_hard_deletes_all_user_data_and_revokes_tokens`, `tests/test_be_proposals.py::test_PR02_confirm_creates_task_event_reminder_and_updates_task`, `tests/test_database_layer.py::test_DB03_enum_values_match_between_init_sql_and_orm`, `tests/test_e2e_student_journeys.py::test_E2E27_task_status_scheduled_after_confirm`, `tests/test_priority_queue.py::test_PRI01_priority_order_high_medium_low` …
- **Vị trí.** [sourceCode/BE/models.py:83](../../../sourceCode/BE/models.py#L83)

<a id="sourcecode-be-models-py-prioritylevel"></a>
<!-- def: sourceCode/BE/models.py::PriorityLevel -->
### `PriorityLevel`

`class PriorityLevel(IntEnum)`

- **Mục đích.** Mức ưu tiên số 1 (cao) đến 3 (thấp, mặc định).
- **Input/Output (tự động dò).** Trường: `HIGH`, `MEDIUM`, `LOW`.
- **Luồng xử lý.** `IntEnum` nên so sánh được như số; sắp hàng đợi theo số nhỏ trước.
- **Kiến thức cần học.** `IntEnum`; thuật toán sắp xếp theo khóa ghép.
- **Lỗi thường gặp.** Nghĩ "số lớn là quan trọng hơn"; quy ước ở đây ngược lại.
- **Test liên quan (tự động dò, 4).** `sourceCode/BE/tests/test_auth.py::test_mysql_utc_roundtrip_check_constraints_and_owner_isolation`, `sourceCode/BE/tests/test_validator.py::test_commit_import_endpoint_and_safe_reimport_on_mysql`, `tests/test_priority_queue.py::test_PRI06_priority_level_values`, `tests/test_priority_queue.py::test_PRI18_default_priority_is_low`
- **Vị trí.** [sourceCode/BE/models.py:89](../../../sourceCode/BE/models.py#L89)

<a id="sourcecode-be-models-py-prioritysource"></a>
<!-- def: sourceCode/BE/models.py::PrioritySource -->
### `PrioritySource`

`class PrioritySource(str, Enum)`

- **Mục đích.** Ai quyết định mức ưu tiên: `USER`, `AI`, `DEFAULT`.
- **Input/Output (tự động dò).** Trường: `USER`, `AI`, `DEFAULT`.
- **Luồng xử lý.** Giúp không để suy đoán của AI đè lên lựa chọn của người dùng.
- **Kiến thức cần học.** Provenance của trường dữ liệu.
- **Lỗi thường gặp.** Ghi `AI` cho giá trị người dùng nhập tay.
- **Test liên quan (tự động dò, 1).** `tests/test_database_layer.py::test_DB03_enum_values_match_between_init_sql_and_orm`
- **Vị trí.** [sourceCode/BE/models.py:95](../../../sourceCode/BE/models.py#L95)

<a id="sourcecode-be-models-py-aierrortype"></a>
<!-- def: sourceCode/BE/models.py::AiErrorType -->
### `AiErrorType`

`class AiErrorType(str, Enum)`

- **Mục đích.** 4 loại lỗi AI dẫn tới fallback: `TIMEOUT`, `INFRA_CRASH`, `SCHEMA_VALIDATION`, `SEMANTIC_FAILURE`.
- **Input/Output (tự động dò).** Trường: `TIMEOUT`, `INFRA_CRASH`, `SCHEMA_VALIDATION`, `SEMANTIC_FAILURE`.
- **Luồng xử lý.** `services/ai_logging.py` ghi `AiErrorLog` theo enum này.
- **Kiến thức cần học.** Phân loại lỗi cho observability; graceful degradation.
- **Lỗi thường gặp.** Gom mọi lỗi vào một loại làm mất khả năng chẩn đoán.
- **Test liên quan (tự động dò, 2).** `sourceCode/BE/tests/test_auth.py::test_delete_account_hard_deletes_all_user_data_and_revokes_tokens`, `tests/test_database_layer.py::test_DB03_enum_values_match_between_init_sql_and_orm`
- **Vị trí.** [sourceCode/BE/models.py:101](../../../sourceCode/BE/models.py#L101)

<a id="sourcecode-be-models-py-queuestatus"></a>
<!-- def: sourceCode/BE/models.py::QueueStatus -->
### `QueueStatus`

`class QueueStatus(str, Enum)`

- **Mục đích.** Trạng thái một yêu cầu trong hàng đợi suy luận.
- **Input/Output (tự động dò).** Trường: `QUEUED`, `PROCESSING`, `COMPLETED`, `TIMEOUT`, `FAILED`.
- **Luồng xử lý.** Ghi vào `inference_queue_logs`.
- **Kiến thức cần học.** Hàng đợi công việc, đo thời gian chờ và xử lý.
- **Lỗi thường gặp.** Không ghi `completed_at` khi lỗi/timeout làm số liệu sai.
- **Test liên quan (tự động dò, 1).** `tests/test_database_layer.py::test_DB03_enum_values_match_between_init_sql_and_orm`
- **Vị trí.** [sourceCode/BE/models.py:108](../../../sourceCode/BE/models.py#L108)

<a id="sourcecode-be-models-py-ensure_aware"></a>
<!-- def: sourceCode/BE/models.py::ensure_aware -->
### `ensure_aware`

`def ensure_aware(dt: datetime, field_name: str='datetime') -> None`

- **Mục đích.** Chặn datetime không có múi giờ ngay tại biên của lớp miền.
- **Input/Output (tự động dò).** Vào: `dt` (`datetime`), `field_name` (`str`). Ra: `None`.
- **Luồng xử lý.** Kiểm tra `tzinfo` và `utcoffset()`; nếu thiếu thì ném `ValueError` kèm tên trường.
- **Kiến thức cần học.** Datetime aware/naive, `zoneinfo`/`timezone`.
- **Lỗi thường gặp.** Truyền `datetime.now()` hoặc `datetime.utcnow()` (naive).
- **Ném lỗi (tự động dò).** `ValueError(f'{field_name} must be timezone-aware')`
- **Test liên quan (tự động dò, 2).** `tests/test_time_and_grid.py::test_TIME01_ensure_aware_rejects_naive`, `tests/test_time_and_grid.py::test_TIME02_ensure_aware_accepts_aware`
- **Vị trí.** [sourceCode/BE/models.py:121](../../../sourceCode/BE/models.py#L121)

<a id="sourcecode-be-models-py-timeslot"></a>
<!-- def: sourceCode/BE/models.py::TimeSlot -->
### `TimeSlot`

`class TimeSlot`

- **Mục đích.** Khoảng thời gian bất biến dùng cho tìm giờ trống và kiểm tra trùng.
- **Input/Output (tự động dò).** Trường: `start: datetime`, `end: datetime`. Method: `__post_init__`, `duration_minutes`, `overlaps`, `is_aligned_to_step`.
- **Luồng xử lý.** Gồm `start`, `end`; được kiểm tra trong `__post_init__`.
- **Kiến thức cần học.** Value object; `frozen=True` giúp dùng làm khóa set/dict.
- **Lỗi thường gặp.** Cố gán lại thuộc tính gây `FrozenInstanceError`.
- **Test liên quan (tự động dò, 17).** `sourceCode/BE/tests/test_assistant_reminders_api.py::test_split_task_and_batch_respect_min_break_between_max_blocks`, `sourceCode/BE/tests/test_validator.py::test_check_hard_conflict_boundary_cases`, `tests/test_be_domain_and_auth.py::test_BE01_naive_datetimes_are_rejected`, `tests/test_be_domain_and_auth.py::test_BE05_slot_overlap_semantics`, `tests/test_be_domain_and_auth.py::test_BE06_hard_conflict_detected`, `tests/test_be_domain_and_auth.py::test_BE07_boundary_touch_and_free_slot_are_allowed` …
- **Vị trí.** [sourceCode/BE/models.py:128](../../../sourceCode/BE/models.py#L128)

<a id="sourcecode-be-models-py-timeslot-__post_init__"></a>
<!-- def: sourceCode/BE/models.py::TimeSlot.__post_init__ -->
### `TimeSlot.__post_init__`

`def __post_init__(self) -> None`

- **Mục đích.** Kiểm tra bất biến sau khi dataclass khởi tạo.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `None`.
- **Luồng xử lý.** Cả hai đầu phải aware; `end >= start` (cho phép bằng nhau).
- **Kiến thức cần học.** Hook `__post_init__` của dataclass.
- **Lỗi thường gặp.** `end` qua nửa đêm nhưng quên cộng 1 ngày.
- **Gọi tới trong repo (tự động dò theo tên).** `ensure_aware`
- **Ném lỗi (tự động dò).** `ValueError('end time must be greater than or equal to start time')`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/models.py:133](../../../sourceCode/BE/models.py#L133)

<a id="sourcecode-be-models-py-timeslot-duration_minutes"></a>
<!-- def: sourceCode/BE/models.py::TimeSlot.duration_minutes -->
### `TimeSlot.duration_minutes`

`def duration_minutes(self) -> int`

- **Mục đích.** Số phút của khoảng.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `int`.
- **Luồng xử lý.** `(end - start).total_seconds() // 60`.
- **Kiến thức cần học.** `timedelta`.
- **Lỗi thường gặp.** Dùng `.seconds` thay `total_seconds()` sẽ sai khi dài hơn 1 ngày.
- **Test liên quan (tự động dò, 12).** `sourceCode/BE/tests/test_assistant_reminders_api.py::test_split_task_and_batch_respect_min_break_between_max_blocks`, `tests/test_be_domain_and_auth.py::test_BE05_slot_overlap_semantics`, `tests/test_be_ingestion_search.py::test_BE39_find_free_slots_returns_gaps_between_events`, `tests/test_scheduling_engine.py::test_ENG01_no_events_entire_window_free`, `tests/test_scheduling_engine.py::test_ENG03_deadline_does_not_block`, `tests/test_scheduling_engine.py::test_ENG05_min_duration_filter` …
- **Vị trí.** [sourceCode/BE/models.py:139](../../../sourceCode/BE/models.py#L139)

<a id="sourcecode-be-models-py-timeslot-overlaps"></a>
<!-- def: sourceCode/BE/models.py::TimeSlot.overlaps -->
### `TimeSlot.overlaps`

`def overlaps(self, other: TimeSlot) -> bool`

- **Mục đích.** Hai khoảng có giao nhau thật sự không.
- **Input/Output (tự động dò).** Vào: `other` (`TimeSlot`). Ra: `bool`.
- **Luồng xử lý.** `self.start < other.end and other.start < self.end`; chạm đầu-cuối không tính là trùng.
- **Kiến thức cần học.** Interval overlap, khoảng nửa mở `[start, end)`. Cần hiểu để viết được câu SQL tương đương.
- **Lỗi thường gặp.** Dùng `<=` làm hai lớp liền kề bị coi là trùng.
- **Test liên quan (tự động dò, 8).** `tests/test_be_domain_and_auth.py::test_BE05_slot_overlap_semantics`, `tests/test_be_ingestion_search.py::test_BE39_find_free_slots_returns_gaps_between_events`, `tests/test_be_scheduling.py::test_SC04_split_fails_when_free_time_is_not_enough_and_never_overlaps`, `tests/test_scheduling_engine.py::test_ENG14_subtract_removes_excluded_slot`, `tests/test_scheduling_engine.py::test_ENG19_exam_event_blocks_time`, `tests/test_scheduling_engine.py::test_ENG24_overlapping_input_events_handled` …
- **Vị trí.** [sourceCode/BE/models.py:142](../../../sourceCode/BE/models.py#L142)

<a id="sourcecode-be-models-py-timeslot-is_aligned_to_step"></a>
<!-- def: sourceCode/BE/models.py::TimeSlot.is_aligned_to_step -->
### `TimeSlot.is_aligned_to_step`

`def is_aligned_to_step(self, step_minutes: int=15) -> bool`

- **Mục đích.** Kiểm tra khoảng có nằm đúng lưới (mặc định 15 phút).
- **Input/Output (tự động dò).** Vào: `step_minutes` (`int`). Ra: `bool`.
- **Luồng xử lý.** Phút của cả hai đầu chia hết cho bước và giây bằng 0.
- **Kiến thức cần học.** Phép chia lấy dư.
- **Lỗi thường gặp.** Bước không phải ước của 60 sẽ cho lưới lệch theo từng giờ.
- **Test liên quan (tự động dò, 3).** `tests/test_be_domain_and_auth.py::test_BE05_slot_overlap_semantics`, `tests/test_split_task.py::TestInvariants.test_pieces_on_15_minute_grid`, `tests/test_time_and_grid.py::test_TIME15_timeslot_grid_alignment`
- **Vị trí.** [sourceCode/BE/models.py:146](../../../sourceCode/BE/models.py#L146)

<a id="sourcecode-be-models-py-eventdomain"></a>
<!-- def: sourceCode/BE/models.py::EventDomain -->
### `EventDomain`

`class EventDomain`

- **Mục đích.** Biểu diễn thuần Python của một mục lịch cho engine/validator.
- **Input/Output (tự động dò).** Trường: `id: Optional[int]`, `owner_id: int`, `title: str`, `start_time: datetime`, `end_time: datetime`, `kind: EventKind`, `source: EventSource`, `is_hard: bool`, `priority: int`, `room: Optional[str]`, `course_id: Optional[int]`, `task_id: Optional[int]`, `proposal_id: Optional[int]`, `import_batch_id: Optional[str]`, `is_important: bool`. Method: `__post_init__`, `is_deadline`, `blocks_availability`, `to_slot`.
- **Luồng xử lý.** Tách logic xếp lịch khỏi SQLAlchemy để test không cần DB.
- **Kiến thức cần học.** Kiến trúc phân lớp (domain model và persistence model).
- **Lỗi thường gặp.** Sửa `EventDomain` và tưởng DB đã đổi; nó chỉ là bản sao.
- **Test liên quan (tự động dò, 8).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_b07_validator_sweep_line_equivalence_and_speed`, `sourceCode/BE/tests/test_validator.py::test_check_hard_conflict_boundary_cases`, `tests/test_be_ingestion_search.py::test_BE39_find_free_slots_returns_gaps_between_events`, `tests/test_be_ingestion_search.py::test_BE40_availability_engine_meets_200ms_budget_for_a_semester`, `tests/test_scheduling_engine.py::test_ENG35_event_domain_to_slot`, `tests/test_time_and_grid.py::test_TIME26_deadline_nonzero_duration_raises` …
- **Vị trí.** [sourceCode/BE/models.py:157](../../../sourceCode/BE/models.py#L157)

<a id="sourcecode-be-models-py-eventdomain-__post_init__"></a>
<!-- def: sourceCode/BE/models.py::EventDomain.__post_init__ -->
### `EventDomain.__post_init__`

`def __post_init__(self) -> None`

- **Mục đích.** Bảo vệ bất biến của sự kiện.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `None`.
- **Luồng xử lý.** Kiểm tra aware, `end >= start`, và `DEADLINE` phải `start == end`.
- **Kiến thức cần học.** Fail fast.
- **Lỗi thường gặp.** Dữ liệu cũ trong DB vi phạm sẽ ném lỗi khi `to_domain`.
- **Gọi tới trong repo (tự động dò theo tên).** `ensure_aware`
- **Ném lỗi (tự động dò).** `ValueError('DEADLINE event must have start_time == end_time (zero dur…`; `ValueError('end_time cannot be earlier than start_time')`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/models.py:175](../../../sourceCode/BE/models.py#L175)

<a id="sourcecode-be-models-py-eventdomain-is_deadline"></a>
<!-- def: sourceCode/BE/models.py::EventDomain.is_deadline -->
### `EventDomain.is_deadline`

`def is_deadline(self) -> bool`

- **Mục đích.** Cho biết mục này là mốc nộp.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `bool`.
- **Luồng xử lý.** `kind == DEADLINE` hoặc thời lượng bằng 0.
- **Kiến thức cần học.** `@property`.
- **Lỗi thường gặp.** Quên rằng sự kiện bất kỳ có thời lượng 0 cũng bị coi là deadline.
- **Test liên quan (tự động dò, 2).** `tests/test_be_domain_and_auth.py::test_BE04_deadline_is_zero_duration_and_never_blocks`, `tests/test_time_and_grid.py::test_TIME27_deadline_does_not_block_availability`
- **Vị trí.** [sourceCode/BE/models.py:184](../../../sourceCode/BE/models.py#L184)

<a id="sourcecode-be-models-py-eventdomain-blocks_availability"></a>
<!-- def: sourceCode/BE/models.py::EventDomain.blocks_availability -->
### `EventDomain.blocks_availability`

`def blocks_availability(self) -> bool`

- **Mục đích.** Sự kiện có chiếm giờ không.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `bool`.
- **Luồng xử lý.** Không phải deadline và `end > start`.
- **Kiến thức cần học.** Quy tắc nghiệp vụ cốt lõi của bộ xếp lịch.
- **Lỗi thường gặp.** Tính deadline là bận làm mất khung trống.
- **Test liên quan (tự động dò, 4).** `tests/test_be_domain_and_auth.py::test_BE04_deadline_is_zero_duration_and_never_blocks`, `tests/test_free_slots_accuracy.py::TestAgainstOracle.test_no_slot_overlaps_a_blocking_event`, `tests/test_time_and_grid.py::test_TIME27_deadline_does_not_block_availability`, `tests/test_time_and_grid.py::test_TIME28_class_event_blocks_availability`
- **Vị trí.** [sourceCode/BE/models.py:188](../../../sourceCode/BE/models.py#L188)

<a id="sourcecode-be-models-py-eventdomain-to_slot"></a>
<!-- def: sourceCode/BE/models.py::EventDomain.to_slot -->
### `EventDomain.to_slot`

`def to_slot(self) -> TimeSlot`

- **Mục đích.** Chuyển sang `TimeSlot` để so trùng.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `TimeSlot`.
- **Luồng xử lý.** Tạo `TimeSlot(start_time, end_time)`.
- **Kiến thức cần học.** Adapter nhỏ.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `TimeSlot`
- **Test liên quan (tự động dò, 4).** `tests/test_be_ingestion_search.py::test_BE39_find_free_slots_returns_gaps_between_events`, `tests/test_scheduling_engine.py::test_ENG19_exam_event_blocks_time`, `tests/test_scheduling_engine.py::test_ENG27_free_slots_exact_exclusion`, `tests/test_scheduling_engine.py::test_ENG35_event_domain_to_slot`
- **Vị trí.** [sourceCode/BE/models.py:192](../../../sourceCode/BE/models.py#L192)

<a id="sourcecode-be-models-py-parsedcsvrow"></a>
<!-- def: sourceCode/BE/models.py::ParsedCsvRow -->
### `ParsedCsvRow`

`class ParsedCsvRow`

- **Mục đích.** Một dòng thời khóa biểu đã hợp lệ.
- **Input/Output (tự động dò).** Trường: `line_number: int`, `title: str`, `kind: CsvRowKind`, `start_time: time`, `end_time: time`, `first_date: date`, `last_date: date`, `course_code: Optional[str]`, `weekday: Optional[Weekday]`, `room: Optional[str]`.
- **Luồng xử lý.** Parser tạo; `routers/ingestion.py` dùng để preview và ghi DB.
- **Kiến thức cần học.** Dataclass làm hợp đồng giữa hai module (data contract).
- **Lỗi thường gặp.** `weekday=None` hợp lệ cho sự kiện một lần; code bung lịch phải xử lý.
- **Test liên quan (tự động dò, 3).** `sourceCode/BE/tests/test_academic_profile.py::test_validator_skips_tet_and_thpt_break_weeks_for_semester_windows`, `sourceCode/BE/tests/test_academic_profile.py::test_custom_short_class_range_does_not_hit_semester_exclusions`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_b07_validator_sweep_line_equivalence_and_speed`
- **Vị trí.** [sourceCode/BE/models.py:197](../../../sourceCode/BE/models.py#L197)

<a id="sourcecode-be-models-py-invalidcsvrow"></a>
<!-- def: sourceCode/BE/models.py::InvalidCsvRow -->
### `InvalidCsvRow`

`class InvalidCsvRow`

- **Mục đích.** Dòng lỗi được cách ly để người dùng sửa.
- **Input/Output (tự động dò).** Trường: `line_number: int`, `raw_text: str`, `error_code: str`, `error_message: str`, `prefill: Optional[dict[str, str]]`.
- **Luồng xử lý.** Lưu số dòng, nội dung gốc, mã lỗi, thông báo, `prefill` (giá trị đoán được để điền sẵn form).
- **Kiến thức cần học.** Dead-letter/quarantine trong pipeline dữ liệu.
- **Lỗi thường gặp.** Nuốt lỗi im lặng: bị cấm bởi AGENTS.md mục 5.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/models.py:212](../../../sourceCode/BE/models.py#L212)

<a id="sourcecode-be-models-py-parsebatchresult"></a>
<!-- def: sourceCode/BE/models.py::ParseBatchResult -->
### `ParseBatchResult`

`class ParseBatchResult`

- **Mục đích.** Đầu ra đầy đủ của một lần parse.
- **Input/Output (tự động dò).** Trường: `import_batch_id: str`, `valid_rows: list[ParsedCsvRow]`, `invalid_rows: list[InvalidCsvRow]`.
- **Luồng xử lý.** `import_batch_id` + `valid_rows` + `invalid_rows`; `field(default_factory=list)` để mỗi instance có list riêng.
- **Kiến thức cần học.** Mutable default trong Python; batch id cho idempotency.
- **Lỗi thường gặp.** Viết `valid_rows: list = []` (dùng chung list giữa các instance).
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/models.py:222](../../../sourceCode/BE/models.py#L222)

<a id="sourcecode-be-models-py-base"></a>
<!-- def: sourceCode/BE/models.py::Base -->
### `Base`

`class Base(DeclarativeBase)`

- **Mục đích.** Lớp gốc ORM; `Base.metadata` giữ định nghĩa mọi bảng.
- **Input/Output (tự động dò).** Lớp không khai báo trường ở thân lớp.
- **Luồng xử lý.** `main.lifespan` gọi `create_all(checkfirst=True)` trên metadata này.
- **Kiến thức cần học.** Declarative mapping.
- **Lỗi thường gặp.** `create_all` chỉ tạo bảng thiếu, **không** thêm cột vào bảng đã có.
- **Test liên quan (tự động dò, 4).** `tests/test_database_layer.py::test_DB01_every_orm_table_exists_in_init_sql_and_vice_versa`, `tests/test_database_layer.py::test_DB02_every_column_matches_between_init_sql_and_orm`, `tests/test_kb_structured.py::test_KS13_models_use_their_own_base_not_the_scheduling_one`, `tests/test_user_data_db.py::test_UD01_creates_exactly_the_user_tables_and_the_log_tables`
- **Vị trí.** [sourceCode/BE/models.py:234](../../../sourceCode/BE/models.py#L234)

<a id="sourcecode-be-models-py-user"></a>
<!-- def: sourceCode/BE/models.py::User -->
### `User`

`class User(Base)`

- **Mục đích.** Bảng `users`: định danh và tên hiển thị.
- **Input/Output (tự động dò).** Trường: `__tablename__`, `id: Mapped[int]`, `display_name: Mapped[str]`, `created_at: Mapped[datetime]`, `identities: Mapped[list[AuthIdentity]]`, `preference: Mapped[Optional[UserPreference]]`, `courses: Mapped[list[Course]]`, `tasks: Mapped[list[Task]]`, `proposals: Mapped[list[Proposal]]`, `events: Mapped[list[Event]]`.
- **Luồng xử lý.** Quan hệ tới identities, preference, courses, tasks, proposals, events với `cascade="all, delete-orphan"`.
- **Kiến thức cần học.** One-to-many, one-to-one (`uselist=False`), cascade.
- **Lỗi thường gặp.** Xóa user mà không hiểu cascade sẽ xóa toàn bộ dữ liệu con.
- **Test liên quan (tự động dò, 6).** `sourceCode/BE/tests/test_auth.py::test_jwt_lifecycle_and_current_user_guard`, `sourceCode/BE/tests/test_auth.py::test_register_login_and_mysql_three_table_atomicity`, `sourceCode/BE/tests/test_auth.py::test_mysql_utc_roundtrip_check_constraints_and_owner_isolation`, `sourceCode/BE/tests/test_auth.py::test_delete_account_hard_deletes_all_user_data_and_revokes_tokens`, `tests/test_be_oauth.py::test_OA04_second_login_reuses_the_account_and_token_works`, `tests/test_release_blockers.py::test_RB04_two_parallel_accepts_of_the_same_slot_book_it_once`
- **Vị trí.** [sourceCode/BE/models.py:238](../../../sourceCode/BE/models.py#L238)

<a id="sourcecode-be-models-py-authidentity"></a>
<!-- def: sourceCode/BE/models.py::AuthIdentity -->
### `AuthIdentity`

`class AuthIdentity(Base)`

- **Mục đích.** Bảng `auth_identities`: thông tin xác thực tách khỏi hồ sơ.
- **Input/Output (tự động dò).** Trường: `__tablename__`, `__table_args__`, `id: Mapped[int]`, `user_id: Mapped[int]`, `provider: Mapped[AuthProvider]`, `provider_user_id: Mapped[str]`, `hashed_password: Mapped[Optional[str]]`, `created_at: Mapped[datetime]`, `user: Mapped[User]`.
- **Luồng xử lý.** `UNIQUE(provider, provider_user_id)`; mật khẩu chỉ lưu dạng băm; đăng nhập thường dùng username làm `provider_user_id`.
- **Kiến thức cần học.** Băm mật khẩu (xem `services/security.py`), account linking.
- **Lỗi thường gặp.** Gộp tài khoản chỉ theo email trùng có thể bị chiếm tài khoản.
- **Test liên quan (tự động dò, 8).** `sourceCode/BE/tests/test_auth.py::test_register_login_and_mysql_three_table_atomicity`, `sourceCode/BE/tests/test_auth.py::test_update_username_and_uniqueness`, `sourceCode/BE/tests/test_auth.py::test_delete_account_hard_deletes_all_user_data_and_revokes_tokens`, `tests/test_be_domain_and_auth.py::test_BE13_register_creates_user_identity_and_default_preferences`, `tests/test_be_oauth.py::test_OA03_first_google_login_creates_user_identity_and_default_preferences`, `tests/test_be_oauth.py::test_OA05_github_numeric_id_is_stored_as_text` …
- **Vị trí.** [sourceCode/BE/models.py:267](../../../sourceCode/BE/models.py#L267)

<a id="sourcecode-be-models-py-revokedtoken"></a>
<!-- def: sourceCode/BE/models.py::RevokedToken -->
### `RevokedToken`

`class RevokedToken(Base)`

- **Mục đích.** Danh sách đen JWT đã logout/xoay vòng.
- **Input/Output (tự động dò).** Trường: `__tablename__`, `jti: Mapped[str]`, `expires_at: Mapped[datetime]`.
- **Luồng xử lý.** Khóa chính `jti`; `expires_at` có index để dọn bản ghi hết hạn.
- **Kiến thức cần học.** JWT vốn stateless nên cần bảng thu hồi; claim `jti`, `exp`.
- **Lỗi thường gặp.** Không dọn bản ghi hết hạn làm bảng phình.
- **Test liên quan (tự động dò, 1).** `tests/test_security_and_ops.py::test_SO01_logout_stays_in_force_after_a_restart`
- **Vị trí.** [sourceCode/BE/models.py:290](../../../sourceCode/BE/models.py#L290)

<a id="sourcecode-be-models-py-usertokenstate"></a>
<!-- def: sourceCode/BE/models.py::UserTokenState -->
### `UserTokenState`

`class UserTokenState(Base)`

- **Mục đích.** "Thế hệ token" của mỗi user để vô hiệu hóa hàng loạt.
- **Input/Output (tự động dò).** Trường: `__tablename__`, `user_id: Mapped[int]`, `generation: Mapped[int]`.
- **Luồng xử lý.** Token có `generation` nhỏ hơn giá trị lưu ở đây bị từ chối (đổi mật khẩu, xóa tài khoản). Cố ý không có khóa ngoại.
- **Kiến thức cần học.** Token versioning.
- **Lỗi thường gặp.** Thêm FK cascade sẽ làm token của tài khoản đã xóa có thể hợp lệ trở lại.
- **Test liên quan (tự động dò, 1).** `tests/test_security_and_ops.py::test_SO03_a_password_change_invalidates_old_tokens_but_not_the_new_ones`
- **Vị trí.** [sourceCode/BE/models.py:299](../../../sourceCode/BE/models.py#L299)

<a id="sourcecode-be-models-py-pendingclarification"></a>
<!-- def: sourceCode/BE/models.py::PendingClarification -->
### `PendingClarification`

`class PendingClarification(Base)`

- **Mục đích.** Lưu ngữ cảnh câu hỏi làm rõ đang chờ trả lời, tối đa 1 bản ghi/user.
- **Input/Output (tự động dò).** Trường: `__tablename__`, `user_id: Mapped[int]`, `context_json: Mapped[dict[str, Any]]`, `created_at: Mapped[datetime]`, `updated_at: Mapped[datetime]`.
- **Luồng xử lý.** `user_id` là khóa chính; `context_json` là JSON.
- **Kiến thức cần học.** Hội thoại nhiều lượt (multi-turn) khi server stateless; kiểu `JSON` của MySQL.
- **Lỗi thường gặp.** Ngữ cảnh cũ kẹt lại gây vòng lặp hỏi (xem `QA  docs/repro_clarification_deadlock.py`).
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_auth.py::test_delete_account_hard_deletes_all_user_data_and_revokes_tokens`
- **Vị trí.** [sourceCode/BE/models.py:309](../../../sourceCode/BE/models.py#L309)

<a id="sourcecode-be-models-py-userpreference"></a>
<!-- def: sourceCode/BE/models.py::UserPreference -->
### `UserPreference`

`class UserPreference(Base)`

- **Mục đích.** Ràng buộc xếp lịch của người dùng: giờ ngủ, nghỉ tối thiểu, khối tối đa, bước lưới, chương trình học.
- **Input/Output (tự động dò).** Trường: `__tablename__`, `user_id: Mapped[int]`, `sleep_start: Mapped[time]`, `sleep_end: Mapped[time]`, `min_break_minutes: Mapped[int]`, `max_block_minutes: Mapped[int]`, `slot_step_minutes: Mapped[int]`, `study_program: Mapped[StudyProgram]`, `updated_at: Mapped[datetime]`, `user: Mapped[User]`.
- **Luồng xử lý.** Tạo mặc định khi đăng ký (bắt buộc theo AGENTS.md mục 2).
- **Kiến thức cần học.** Kiểu `TIME`; khoảng qua nửa đêm (23:30 đến 06:30).
- **Lỗi thường gặp.** Giờ ngủ là giờ địa phương VN, không phải UTC; đừng chuyển đổi nhầm.
- **Test liên quan (tự động dò, 6).** `sourceCode/BE/tests/test_assistant_reminders_api.py::test_split_task_and_batch_respect_min_break_between_max_blocks`, `sourceCode/BE/tests/test_auth.py::test_register_login_and_mysql_three_table_atomicity`, `sourceCode/BE/tests/test_auth.py::test_delete_account_hard_deletes_all_user_data_and_revokes_tokens`, `tests/test_be_domain_and_auth.py::test_BE13_register_creates_user_identity_and_default_preferences`, `tests/test_be_oauth.py::test_OA03_first_google_login_creates_user_identity_and_default_preferences`, `tests/test_release_blockers.py::test_RB04_two_parallel_accepts_of_the_same_slot_book_it_once`
- **Vị trí.** [sourceCode/BE/models.py:324](../../../sourceCode/BE/models.py#L324)

<a id="sourcecode-be-models-py-course"></a>
<!-- def: sourceCode/BE/models.py::Course -->
### `Course`

`class Course(Base)`

- **Mục đích.** Bảng `courses`: môn học được import.
- **Input/Output (tự động dò).** Trường: `__tablename__`, `__table_args__`, `id: Mapped[int]`, `owner_id: Mapped[int]`, `course_code: Mapped[str]`, `title: Mapped[str]`, `default_room: Mapped[Optional[str]]`, `import_batch_id: Mapped[Optional[str]]`, `created_at: Mapped[datetime]`, `deleted_at: Mapped[Optional[datetime]]`, `owner: Mapped[User]`, `events: Mapped[list[Event]]`.
- **Luồng xử lý.** Có `import_batch_id` để thay thế theo lô; soft delete bằng `deleted_at`.
- **Kiến thức cần học.** Soft delete; index `(owner_id, deleted_at)`.
- **Lỗi thường gặp.** SELECT quên `deleted_at IS NULL`: dùng `active_courses_stmt`.
- **Test liên quan (tự động dò, 3).** `sourceCode/BE/tests/test_auth.py::test_delete_account_hard_deletes_all_user_data_and_revokes_tokens`, `tests/test_be_ingestion_search.py::test_BE33_commit_stores_utc_and_links_course`, `tests/test_database_layer.py::test_DB13_active_helpers_hide_soft_deleted_rows_and_other_owners`
- **Vị trí.** [sourceCode/BE/models.py:349](../../../sourceCode/BE/models.py#L349)

<a id="sourcecode-be-models-py-task"></a>
<!-- def: sourceCode/BE/models.py::Task -->
### `Task`

`class Task(Base)`

- **Mục đích.** Bảng `tasks`: việc linh hoạt chưa có giờ cố định.
- **Input/Output (tự động dò).** Trường: `__tablename__`, `__table_args__`, `id: Mapped[int]`, `owner_id: Mapped[int]`, `title: Mapped[str]`, `description: Mapped[Optional[str]]`, `duration_minutes: Mapped[int]`, `priority: Mapped[int]`, `priority_source: Mapped[PrioritySource]`, `status: Mapped[TaskStatus]`, `created_at: Mapped[datetime]`, `deleted_at: Mapped[Optional[datetime]]`, `owner: Mapped[User]`, `proposals: Mapped[list[Proposal]]`, `events: Mapped[list[Event]]`. Method: `__init__`.
- **Luồng xử lý.** `CHECK` priority 1..3 và duration > 0.
- **Kiến thức cần học.** CHECK constraint (MySQL 8.0.16+ mới thực thi).
- **Lỗi thường gặp.** Chèn `duration_minutes=0`.
- **Test liên quan (tự động dò, 25).** `sourceCode/BE/tests/test_assistant_reminders_api.py::test_understand_falls_back_logs_and_abandons`, `sourceCode/BE/tests/test_assistant_reminders_api.py::test_reschedule_prompt_does_not_abandon`, `sourceCode/BE/tests/test_assistant_reminders_api.py::test_reschedule_inherits_parent_duration_without_clarification`, `sourceCode/BE/tests/test_assistant_reminders_api.py::test_split_task_and_batch_respect_min_break_between_max_blocks`, `sourceCode/BE/tests/test_audit_fixes.py::test_b1_b2_b3_b4_events_conflicts_atomic_confirm_and_nl_prefs`, `sourceCode/BE/tests/test_auth.py::test_delete_account_hard_deletes_all_user_data_and_revokes_tokens` …
- **Vị trí.** [sourceCode/BE/models.py:373](../../../sourceCode/BE/models.py#L373)

<a id="sourcecode-be-models-py-task-__init__"></a>
<!-- def: sourceCode/BE/models.py::Task.__init__ -->
### `Task.__init__`

`def __init__(self, **kw: Any) -> None`

- **Mục đích.** Đặt giá trị mặc định ngay khi tạo object.
- **Input/Output (tự động dò).** Vào: `kw` (`Any`). Ra: `None`.
- **Luồng xử lý.** `kw.setdefault` cho priority, priority_source, status rồi gọi `super().__init__`.
- **Kiến thức cần học.** Column `default` chỉ áp dụng lúc INSERT, nên object chưa flush sẽ là `None` nếu không có hàm này.
- **Lỗi thường gặp.** Xóa hàm này làm `sort_queue` so sánh `None` với `int`.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/models.py:402](../../../sourceCode/BE/models.py#L402)

<a id="sourcecode-be-models-py-proposal"></a>
<!-- def: sourceCode/BE/models.py::Proposal -->
### `Proposal`

`class Proposal(Base)`

- **Mục đích.** Bảng `proposals`: đề xuất lịch chờ người dùng duyệt. Không có `deleted_at`.
- **Input/Output (tự động dò).** Trường: `__tablename__`, `__table_args__`, `id: Mapped[int]`, `owner_id: Mapped[int]`, `task_id: Mapped[int]`, `parent_id: Mapped[Optional[int]]`, `start_time: Mapped[datetime]`, `end_time: Mapped[datetime]`, `extra_slots_json: Mapped[Optional[list[dict[str, Any]]]]`, `rationale: Mapped[Optional[str]]`, `source_prompt: Mapped[Optional[str]]`, `status: Mapped[ProposalStatus]`, `created_at: Mapped[datetime]`, `updated_at: Mapped[datetime]`, `owner: Mapped[User]`, `task: Mapped[Task]`, `parent: Mapped[Optional[Proposal]]`, `events: Mapped[list[Event]]`.
- **Luồng xử lý.** `parent_id` nối chuỗi reschedule; `extra_slots_json` lưu các khối còn lại khi chia nhỏ task.
- **Kiến thức cần học.** Self-referential relationship (`remote_side`); human-in-the-loop.
- **Lỗi thường gặp.** Quên đọc `extra_slots_json` khiến task chia khối chỉ hiện khối đầu.
- **Test liên quan (tự động dò, 37).** `sourceCode/BE/tests/test_assistant_reminders_api.py::test_understand_falls_back_logs_and_abandons`, `sourceCode/BE/tests/test_assistant_reminders_api.py::test_reschedule_prompt_does_not_abandon`, `sourceCode/BE/tests/test_assistant_reminders_api.py::test_reschedule_inherits_parent_duration_without_clarification`, `sourceCode/BE/tests/test_audit_fixes.py::test_b1_b2_b3_b4_events_conflicts_atomic_confirm_and_nl_prefs`, `sourceCode/BE/tests/test_auth.py::test_delete_account_hard_deletes_all_user_data_and_revokes_tokens`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_reschedule_afternoon_not_redirected_and_query_does_not_mutate_parent` …
- **Vị trí.** [sourceCode/BE/models.py:416](../../../sourceCode/BE/models.py#L416)

<a id="sourcecode-be-models-py-event"></a>
<!-- def: sourceCode/BE/models.py::Event -->
### `Event`

`class Event(Base)`

- **Mục đích.** Bảng lịch hợp nhất.
- **Input/Output (tự động dò).** Trường: `__tablename__`, `__table_args__`, `id: Mapped[int]`, `owner_id: Mapped[int]`, `course_id: Mapped[Optional[int]]`, `task_id: Mapped[Optional[int]]`, `proposal_id: Mapped[Optional[int]]`, `title: Mapped[str]`, `room: Mapped[Optional[str]]`, `kind: Mapped[EventKind]`, `source: Mapped[EventSource]`, `import_batch_id: Mapped[Optional[str]]`, `start_time: Mapped[datetime]`, `end_time: Mapped[datetime]`, `is_hard: Mapped[bool]`, `priority: Mapped[int]`, `is_important: Mapped[bool]`, `created_at: Mapped[datetime]`, `deleted_at: Mapped[Optional[datetime]]`, `owner: Mapped[User]`, `course: Mapped[Optional[Course]]`, `task: Mapped[Optional[Task]]`, `proposal: Mapped[Optional[Proposal]]`, `reminder: Mapped[Optional[Reminder]]`. Method: `to_domain`.
- **Luồng xử lý.** `title` và `room` lưu ngay trên dòng để không cần JOIN; các FK `SET NULL`; index `idx_event_lookup` phục vụ truy vấn theo khoảng thời gian.
- **Kiến thức cần học.** Phi chuẩn hóa có chủ đích (denormalization), composite index, quy tắc leftmost prefix.
- **Lỗi thường gặp.** Đổi tên Course mà không cập nhật `title` trên các Event.
- **Test liên quan (tự động dò, 30).** `sourceCode/BE/tests/test_auth.py::test_mysql_utc_roundtrip_check_constraints_and_owner_isolation`, `sourceCode/BE/tests/test_auth.py::test_delete_account_hard_deletes_all_user_data_and_revokes_tokens`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_event_patch_atomic_deadline_and_reminder_cleanup`, `sourceCode/BE/tests/test_validator.py::test_commit_import_endpoint_and_safe_reimport_on_mysql`, `tests/test_ai_layer.py::test_AI20_deleted_event_disappears_from_reminder_audit`, `tests/test_be_ingestion_search.py::test_BE33_commit_stores_utc_and_links_course` …
- **Vị trí.** [sourceCode/BE/models.py:458](../../../sourceCode/BE/models.py#L458)

<a id="sourcecode-be-models-py-event-to_domain"></a>
<!-- def: sourceCode/BE/models.py::Event.to_domain -->
### `Event.to_domain`

`def to_domain(self) -> EventDomain`

- **Mục đích.** Chuyển dòng ORM thành `EventDomain` aware.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `EventDomain`.
- **Luồng xử lý.** Giá trị naive từ MySQL được gắn UTC rồi copy mọi trường.
- **Kiến thức cần học.** Ranh giới chuyển đổi múi giờ.
- **Lỗi thường gặp.** Gắn nhầm VN_TZ cho dữ liệu UTC làm lệch 7 giờ.
- **Gọi tới trong repo (tự động dò theo tên).** `EventDomain`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/models.py:507](../../../sourceCode/BE/models.py#L507)

<a id="sourcecode-be-models-py-reminder"></a>
<!-- def: sourceCode/BE/models.py::Reminder -->
### `Reminder`

`class Reminder(Base)`

- **Mục đích.** Bảng `reminders`: tối đa 1 nhắc/sự kiện (`event_id` UNIQUE).
- **Input/Output (tự động dò).** Trường: `__tablename__`, `id: Mapped[int]`, `owner_id: Mapped[int]`, `event_id: Mapped[int]`, `offset_minutes: Mapped[int]`, `scheduled_on_device_at: Mapped[Optional[datetime]]`, `delivered_at: Mapped[Optional[datetime]]`, `created_at: Mapped[datetime]`, `updated_at: Mapped[datetime]`, `event: Mapped[Event]`.
- **Luồng xử lý.** `offset_minutes` mặc định 30; `scheduled_on_device_at`, `delivered_at` theo dõi thiết bị.
- **Kiến thức cần học.** Quan hệ 1-1 ép bằng UNIQUE; local notification.
- **Lỗi thường gặp.** Chèn nhắc thứ hai gây `IntegrityError`; phải update.
- **Test liên quan (tự động dò, 7).** `sourceCode/BE/tests/test_assistant_reminders_api.py::test_events_create_patch_delete_and_audit`, `sourceCode/BE/tests/test_auth.py::test_delete_account_hard_deletes_all_user_data_and_revokes_tokens`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_event_patch_atomic_deadline_and_reminder_cleanup`, `tests/test_be_proposals.py::test_PR02_confirm_creates_task_event_reminder_and_updates_task`, `tests/test_be_proposals.py::test_PR10_manual_pick_places_task_at_gap_start_with_source_manual`, `tests/test_database_layer.py::test_DB10_one_reminder_per_event` …
- **Vị trí.** [sourceCode/BE/models.py:538](../../../sourceCode/BE/models.py#L538)

<a id="sourcecode-be-models-py-telemetrymetriclog"></a>
<!-- def: sourceCode/BE/models.py::TelemetryMetricLog -->
### `TelemetryMetricLog`

`class TelemetryMetricLog(Base)`

- **Mục đích.** Bảng chỉ ghi thêm cho số đo hệ thống.
- **Input/Output (tự động dò).** Trường: `__tablename__`, `__table_args__`, `id: Mapped[int]`, `recorded_at: Mapped[datetime]`, `metric_name: Mapped[str]`, `metric_value: Mapped[float]`, `metadata_json: Mapped[Optional[dict[str, Any]]]`.
- **Luồng xử lý.** `metric_name`, `metric_value`, `metadata_json`; index theo tên và thời gian.
- **Kiến thức cần học.** Time series đơn giản, BIGINT cho bảng log.
- **Lỗi thường gặp.** Không có chính sách retention.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/models.py:569](../../../sourceCode/BE/models.py#L569)

<a id="sourcecode-be-models-py-aierrorlog"></a>
<!-- def: sourceCode/BE/models.py::AiErrorLog -->
### `AiErrorLog`

`class AiErrorLog(Base)`

- **Mục đích.** Nhật ký lỗi AI để phân tích fallback.
- **Input/Output (tự động dò).** Trường: `__tablename__`, `__table_args__`, `id: Mapped[int]`, `occurred_at: Mapped[datetime]`, `user_id: Mapped[Optional[int]]`, `prompt_text: Mapped[str]`, `raw_output: Mapped[Optional[str]]`, `error_type: Mapped[AiErrorType]`, `retry_count: Mapped[int]`, `triggered_fallback: Mapped[bool]`.
- **Luồng xử lý.** Lưu prompt, output thô, loại lỗi, số lần thử lại.
- **Kiến thức cần học.** Observability cho LLM; PII trong log.
- **Lỗi thường gặp.** Prompt có dữ liệu cá nhân: cần redact khi xuất ra ngoài (xem `main._sanitize_debug_ai_entry`).
- **Test liên quan (tự động dò, 6).** `sourceCode/BE/tests/test_ai_endpoints_audit.py::test_feature2_tc12_llm_down_logs_fallback_and_returns_slots`, `sourceCode/BE/tests/test_ai_endpoints_audit.py::test_feature1_academic_rag_structured_vector_redirect_empty_and_fallback`, `sourceCode/BE/tests/test_assistant_reminders_api.py::test_understand_falls_back_logs_and_abandons`, `sourceCode/BE/tests/test_auth.py::test_delete_account_hard_deletes_all_user_data_and_revokes_tokens`, `tests/test_ai_layer.py::test_AI04_malformed_json_is_retried_once_then_falls_back`, `tests/test_ai_layer.py::test_AI06_every_failure_is_logged_in_db_and_in_taxonomy_file`
- **Vị trí.** [sourceCode/BE/models.py:582](../../../sourceCode/BE/models.py#L582)

<a id="sourcecode-be-models-py-inferencequeuelog"></a>
<!-- def: sourceCode/BE/models.py::InferenceQueueLog -->
### `InferenceQueueLog`

`class InferenceQueueLog(Base)`

- **Mục đích.** Nhật ký vòng đời yêu cầu suy luận.
- **Input/Output (tự động dò).** Trường: `__tablename__`, `__table_args__`, `id: Mapped[int]`, `request_id: Mapped[str]`, `user_id: Mapped[Optional[int]]`, `enqueued_at: Mapped[datetime]`, `started_at: Mapped[Optional[datetime]]`, `completed_at: Mapped[Optional[datetime]]`, `status: Mapped[QueueStatus]`.
- **Luồng xử lý.** Mốc enqueued/started/completed và status.
- **Kiến thức cần học.** Tính queue time = started − enqueued; latency percentile.
- **Lỗi thường gặp.** Trộn múi giờ giữa các mốc.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/models.py:598](../../../sourceCode/BE/models.py#L598)
