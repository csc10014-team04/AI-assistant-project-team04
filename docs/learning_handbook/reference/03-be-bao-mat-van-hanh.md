# Backend services: bảo mật, cấu hình, vận hành

[Về mục lục](../README.md) · [Bảng đối chiếu](../90-doi-chieu.md)

> Phần ghi **(tự động dò)** do script sinh từ mã bằng `ast`; phần còn lại viết tay sau khi đọc mã. Sinh lại: `python docs/learning_handbook/tools/build.py`.

## Mục lục trang

- [`sourceCode/BE/services/__init__.py`](#sourcecode-be-services-__init__-py)
- [`sourceCode/BE/services/ai_logging.py`](#sourcecode-be-services-ai_logging-py) (7 định nghĩa)
- [`sourceCode/BE/services/inference_queue.py`](#sourcecode-be-services-inference_queue-py) (8 định nghĩa)
- [`sourceCode/BE/services/llm_config.py`](#sourcecode-be-services-llm_config-py) (9 định nghĩa)
- [`sourceCode/BE/services/privacy.py`](#sourcecode-be-services-privacy-py) (7 định nghĩa)
- [`sourceCode/BE/services/security.py`](#sourcecode-be-services-security-py) (15 định nghĩa)
- [`sourceCode/BE/services/telemetry.py`](#sourcecode-be-services-telemetry-py) (11 định nghĩa)

<a id="sourcecode-be-services-__init__-py"></a>
<!-- file: sourceCode/BE/services/__init__.py -->
## `sourceCode/BE/services/__init__.py`

Đánh dấu `services` là package. **Kiến thức:** tách tầng service (nghiệp vụ) khỏi router (HTTP).

- **File:** [sourceCode/BE/services/__init__.py](../../../sourceCode/BE/services/__init__.py)

<a id="sourcecode-be-services-ai_logging-py"></a>
<!-- file: sourceCode/BE/services/ai_logging.py -->
## `sourceCode/BE/services/ai_logging.py`

**Vai trò.** Ghi nhật ký AI dạng JSONL: lỗi (`ai_errors.jsonl`) và mọi lời gọi (`ai_calls.jsonl`), che PII, xóa log của user khi xóa tài khoản. PIC: lam.

**Phụ thuộc:** `services.privacy.sanitize_prompt`, `services.llm_config.sanitize_endpoint_url`, `models.AiErrorType`. **Được dùng bởi:** `services/nlu.py`, `services/search_engine.py`, `main.py`, `routers/auth.py`.

**Biến môi trường:** `AI_ERROR_LOG_PATH`, `AI_CALL_LOG_PATH`.

**Kiến thức (DE):** structured logging, JSON Lines, taxonomy hai tầng (chi tiết ở file, thô ở DB vì `models.py` bị khóa), ghi file nguyên tử, redaction, lineage cho lời gọi model (latency, usage token).

**Đọc log (PowerShell):** `Get-Content sourceCode\BE\logs\ai_calls.jsonl -Tail 5 | ForEach-Object { $_ | ConvertFrom-Json }`.

- **File:** [sourceCode/BE/services/ai_logging.py](../../../sourceCode/BE/services/ai_logging.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/services/llm_config.py`, `sourceCode/BE/services/privacy.py`
- **Được import bởi (tự động dò):** `sourceCode/BE/main.py`, `sourceCode/BE/routers/auth.py`, `sourceCode/BE/services/nlu.py`, `sourceCode/BE/services/rag.py`, `sourceCode/BE/services/search_engine.py`, `sourceCode/BE/tests/conftest.py`, `sourceCode/BE/tests/test_ai_endpoints_audit.py`, `sourceCode/BE/tests/test_assistant_reminders_api.py`, `sourceCode/BE/tests/test_audit_fixes.py`, `sourceCode/BE/tests/test_p2_ai.py`, `tests/conftest.py`

<a id="sourcecode-be-services-ai_logging-py-log_ai_failure"></a>
<!-- def: sourceCode/BE/services/ai_logging.py::log_ai_failure -->
### `log_ai_failure`

`def log_ai_failure(category: str, prompt: str, reason: str, *, retrieved_context: list[str] | None=None, raw_output: str | None=None, user_id: int | None=None, retry_count: int=0) -> dict`

- **Mục đích.** Ghi một lỗi AI vào file.
- **Input/Output (tự động dò).** Vào: `category` (`str`), `prompt` (`str`), `reason` (`str`), `retrieved_context` (`list[str] | None`), `raw_output` (`str | None`), `user_id` (`int | None`), `retry_count` (`int`). Ra: `dict`.
- **Luồng xử lý.** Category phải thuộc `CATEGORY_TO_DB` (nếu không `ValueError`); che và cắt prompt, ngữ cảnh, output, lý do; append dưới lock; lỗi ghi không lan ra. Trả record. Hàm **không** ghi bảng `ai_error_logs`.
- **Kiến thức cần học.** Phân loại lỗi; ánh xạ category sang enum DB.
- **Lỗi thường gặp.** Thêm category mới ở nơi gọi mà quên khai báo gây `ValueError` đúng lúc đang xử lý lỗi.
- **Gọi tới trong repo (tự động dò theo tên).** `sanitize_prompt`
- **Ném lỗi (tự động dò).** `ValueError(f'unknown ai error category: {category}')`
- **Test liên quan (tự động dò, 3).** `sourceCode/BE/tests/test_audit_fixes.py::test_a1_a2_debug_endpoint_gated_and_500_sanitized`, `sourceCode/BE/tests/test_audit_fixes.py::test_a6_a7_a10_auth_422_admin_kb_guard_and_delete_scrub`, `sourceCode/BE/tests/test_p2_ai.py::test_unknown_log_category_rejected`
- **Vị trí.** [sourceCode/BE/services/ai_logging.py:35](../../../sourceCode/BE/services/ai_logging.py#L35)

<a id="sourcecode-be-services-ai_logging-py-get_call_log_path"></a>
<!-- def: sourceCode/BE/services/ai_logging.py::get_call_log_path -->
### `get_call_log_path`

`def get_call_log_path() -> Path`

- **Mục đích.** Chọn đường dẫn file log lời gọi.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `Path`.
- **Luồng xử lý.** `CALL_LOG_PATH` (lúc import) > env `AI_CALL_LOG_PATH` > cạnh `LOG_PATH`.
- **Kiến thức cần học.** Hằng đọc lúc import và env đọc lúc chạy.
- **Lỗi thường gặp.** Đổi env sau khi import không đổi `CALL_LOG_PATH` đã đặt.
- **Test liên quan (tự động dò, 4).** `sourceCode/BE/tests/test_ai_endpoints_audit.py::test_feature2_tc01_to_tc11_and_edge_cases_invoke_llm_and_write_audit_log`, `sourceCode/BE/tests/test_ai_endpoints_audit.py::test_feature2_tc12_llm_down_logs_fallback_and_returns_slots`, `sourceCode/BE/tests/test_ai_endpoints_audit.py::test_feature1_academic_rag_structured_vector_redirect_empty_and_fallback`, `sourceCode/BE/tests/test_audit_fixes.py::test_a6_a7_a10_auth_422_admin_kb_guard_and_delete_scrub`
- **Vị trí.** [sourceCode/BE/services/ai_logging.py:73](../../../sourceCode/BE/services/ai_logging.py#L73)

<a id="sourcecode-be-services-ai_logging-py-_sanitize_usage"></a>
<!-- def: sourceCode/BE/services/ai_logging.py::_sanitize_usage -->
### `_sanitize_usage`

`def _sanitize_usage(usage: dict | None) -> dict[str, int] | None`

- **Mục đích.** Chỉ giữ bộ đếm token nguyên.
- **Input/Output (tự động dò).** Vào: `usage` (`dict | None`). Ra: `dict[str, int] | None`.
- **Luồng xử lý.** Lọc 3 khóa, loại bool (vì `bool` là lớp con của `int`).
- **Kiến thức cần học.** Allow-list dữ liệu từ dịch vụ ngoài.
- **Lỗi thường gặp.** Token trả dạng chuỗi bị bỏ.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/ai_logging.py:87](../../../sourceCode/BE/services/ai_logging.py#L87)

<a id="sourcecode-be-services-ai_logging-py-log_ai_call"></a>
<!-- def: sourceCode/BE/services/ai_logging.py::log_ai_call -->
### `log_ai_call`

`def log_ai_call(feature: str, status: str, endpoint: str, model: str, prompt: str, *, http_status: int | None=None, latency_ms: float | None=None, raw_output: str | None=None, usage: dict | None=None, user_id: int | None=None, source: str='llm', fallback_reason: str | None=None) -> dict`

- **Mục đích.** Ghi bằng chứng một lần gọi AI (OK hoặc FALLBACK).
- **Input/Output (tự động dò).** Vào: `feature` (`str`), `status` (`str`), `endpoint` (`str`), `model` (`str`), `prompt` (`str`), `http_status` (`int | None`), `latency_ms` (`float | None`), `raw_output` (`str | None`), `usage` (`dict | None`), `user_id` (`int | None`), `source` (`str`), `fallback_reason` (`str | None`). Ra: `dict`.
- **Luồng xử lý.** Làm sạch endpoint, prompt, output, lý do; append JSONL; thêm một dòng `logger.info`.
- **Kiến thức cần học.** Observability: latency, HTTP status, model, nguồn (llm/rules).
- **Lỗi thường gặp.** Mức log INFO không hiện nếu chưa cấu hình logging.
- **Gọi tới trong repo (tự động dò theo tên).** `sanitize_endpoint_url`, `sanitize_prompt`, `_sanitize_usage`, `get_call_log_path`
- **Test liên quan (tự động dò, 2).** `sourceCode/BE/tests/test_audit_fixes.py::test_a1_a2_debug_endpoint_gated_and_500_sanitized`, `sourceCode/BE/tests/test_audit_fixes.py::test_a6_a7_a10_auth_422_admin_kb_guard_and_delete_scrub`
- **Vị trí.** [sourceCode/BE/services/ai_logging.py:99](../../../sourceCode/BE/services/ai_logging.py#L99)

<a id="sourcecode-be-services-ai_logging-py-read_recent_ai_calls"></a>
<!-- def: sourceCode/BE/services/ai_logging.py::read_recent_ai_calls -->
### `read_recent_ai_calls`

`def read_recent_ai_calls(limit: int=30) -> list[dict]`

- **Mục đích.** Đọc N lời gọi gần nhất.
- **Input/Output (tự động dò).** Vào: `limit` (`int`). Ra: `list[dict]`.
- **Luồng xử lý.** `limit<=0` trả rỗng; đọc đuôi file; mới nhất trước.
- **Kiến thức cần học.** Tail file.
- **Lỗi thường gặp.** Đọc toàn file vào RAM.
- **Gọi tới trong repo (tự động dò theo tên).** `get_call_log_path`, `exists`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/ai_logging.py:157](../../../sourceCode/BE/services/ai_logging.py#L157)

<a id="sourcecode-be-services-ai_logging-py-_scrub_jsonl_file"></a>
<!-- def: sourceCode/BE/services/ai_logging.py::_scrub_jsonl_file -->
### `_scrub_jsonl_file`

`def _scrub_jsonl_file(path: Path, user_id: int) -> int`

- **Mục đích.** Xóa dòng log của một user và ghi lại file nguyên tử.
- **Input/Output (tự động dò).** Vào: `path` (`Path`), `user_id` (`int`). Ra: `int`.
- **Luồng xử lý.** Giữ dòng không parse được; file tạm, `fsync`, `os.replace`.
- **Kiến thức cần học.** Atomic rewrite.
- **Lỗi thường gặp.** Dòng hỏng có thể vẫn chứa dữ liệu user.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/ai_logging.py:180](../../../sourceCode/BE/services/ai_logging.py#L180)

<a id="sourcecode-be-services-ai_logging-py-scrub_user_ai_logs"></a>
<!-- def: sourceCode/BE/services/ai_logging.py::scrub_user_ai_logs -->
### `scrub_user_ai_logs`

`def scrub_user_ai_logs(user_id: int) -> int`

- **Mục đích.** Xóa log AI của user ở cả hai file.
- **Input/Output (tự động dò).** Vào: `user_id` (`int`). Ra: `int`.
- **Luồng xử lý.** Giữ `_lock` rồi gọi `_scrub_jsonl_file` hai lần.
- **Kiến thức cần học.** Right to erasure.
- **Lỗi thường gặp.** Log do process khác đang ghi không được khóa.
- **Gọi tới trong repo (tự động dò theo tên).** `_scrub_jsonl_file`, `get_call_log_path`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/ai_logging.py:219](../../../sourceCode/BE/services/ai_logging.py#L219)

<a id="sourcecode-be-services-inference_queue-py"></a>
<!-- file: sourceCode/BE/services/inference_queue.py -->
## `sourceCode/BE/services/inference_queue.py`

**Vai trò.** Cổng FIFO: mỗi lúc chỉ một lời gọi model, request khác xếp hàng tối đa `INFERENCE_QUEUE_MAX_WAIT_SECONDS` (mặc định 1 s) để tổng độ trễ NLU tối đa khoảng 4 s. PIC: lam.

**Phụ thuộc:** `threading`, `models.InferenceQueueLog`. **Được dùng bởi:** `services/nlu.py`, `services/search_engine.py`.

**Biến môi trường:** `INFERENCE_QUEUE_MAX_WAIT_SECONDS`, `INFERENCE_QUEUE_LOGGING=1` (ghi DB).

**Kiến thức:** concurrency, `threading.Condition` (wait/notify_all), công bằng FIFO, backpressure, latency budget, generic `TypeVar`. Giới hạn: broker theo process; chạy nhiều worker uvicorn thì mỗi worker một hàng đợi.

**Test:** `tests/test_priority_queue.py`, `tests/test_ai_layer.py`.

- **File:** [sourceCode/BE/services/inference_queue.py](../../../sourceCode/BE/services/inference_queue.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`
- **Được import bởi (tự động dò):** `sourceCode/BE/services/nlu.py`, `sourceCode/BE/services/search_engine.py`, `sourceCode/BE/services/telemetry.py`, `sourceCode/BE/tests/test_p2_ai.py`, `tests/test_security_and_ops.py`

<a id="sourcecode-be-services-inference_queue-py-read_queue_wait_seconds"></a>
<!-- def: sourceCode/BE/services/inference_queue.py::read_queue_wait_seconds -->
### `read_queue_wait_seconds`

`def read_queue_wait_seconds() -> float`

- **Mục đích.** Đọc thời gian chờ tối đa an toàn.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `float`.
- **Luồng xử lý.** Không đọc được, vô hạn/NaN hoặc ngoài 0..30 thì 1.0.
- **Kiến thức cần học.** Phòng thủ cấu hình; `math.isfinite`.
- **Lỗi thường gặp.** Đặt quá lớn làm client timeout trước server.
- **Test liên quan (tự động dò, 1).** `tests/test_security_and_ops.py::test_SO10_the_queue_wait_is_configurable_within_limits`
- **Vị trí.** [sourceCode/BE/services/inference_queue.py:22](../../../sourceCode/BE/services/inference_queue.py#L22)

<a id="sourcecode-be-services-inference_queue-py-queuewaittimeout"></a>
<!-- def: sourceCode/BE/services/inference_queue.py::QueueWaitTimeout -->
### `QueueWaitTimeout`

`class QueueWaitTimeout(Exception)`

- **Mục đích.** Exception khi chờ quá hạn.
- **Input/Output (tự động dò).** Lớp không khai báo trường ở thân lớp.
- **Luồng xử lý.** Caller chuyển sang fallback.
- **Kiến thức cần học.** Exception chuyên biệt.
- **Lỗi thường gặp.** Bắt chung `Exception` làm mất phân biệt "bận" và "hỏng".
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_p2_ai.py::test_broker_wait_timeout_and_records`
- **Vị trí.** [sourceCode/BE/services/inference_queue.py:35](../../../sourceCode/BE/services/inference_queue.py#L35)

<a id="sourcecode-be-services-inference_queue-py-inferencebroker"></a>
<!-- def: sourceCode/BE/services/inference_queue.py::InferenceBroker -->
### `InferenceBroker`

`class InferenceBroker`

- **Mục đích.** Hàng đợi ticket + condition variable.
- **Input/Output (tự động dò).** Method: `__init__`, `depth`, `run`, `_record`.
- **Luồng xử lý.** Giữ deque ticket, ticket đang chạy, recorder tùy chọn, bộ đếm.
- **Kiến thức cần học.** Vì `Lock` thường không bảo đảm thứ tự.
- **Lỗi thường gặp.** Gọi `run` lồng trong `run` sẽ tự chờ chính mình đến timeout.
- **Test liên quan (tự động dò, 2).** `sourceCode/BE/tests/test_p2_ai.py::test_broker_is_fifo_and_serial`, `sourceCode/BE/tests/test_p2_ai.py::test_broker_wait_timeout_and_records`
- **Vị trí.** [sourceCode/BE/services/inference_queue.py:39](../../../sourceCode/BE/services/inference_queue.py#L39)

<a id="sourcecode-be-services-inference_queue-py-inferencebroker-__init__"></a>
<!-- def: sourceCode/BE/services/inference_queue.py::InferenceBroker.__init__ -->
### `InferenceBroker.__init__`

`def __init__(self, recorder: Callable[[dict], None] | None=None) -> None`

- **Mục đích.** Khởi tạo trạng thái.
- **Input/Output (tự động dò).** Vào: `recorder` (`Callable[[dict], None] | None`). Ra: `None`.
- **Luồng xử lý.** `Condition`, `deque`, `_running=None`.
- **Kiến thức cần học.** Dependency injection (recorder) để test.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/inference_queue.py:45](../../../sourceCode/BE/services/inference_queue.py#L45)

<a id="sourcecode-be-services-inference_queue-py-inferencebroker-depth"></a>
<!-- def: sourceCode/BE/services/inference_queue.py::InferenceBroker.depth -->
### `InferenceBroker.depth`

`def depth(self) -> int`

- **Mục đích.** Số yêu cầu đang chờ + đang chạy.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `int`.
- **Luồng xử lý.** Đọc dưới condition.
- **Kiến thức cần học.** Metric queue depth.
- **Lỗi thường gặp.** Giá trị chỉ là ảnh chụp tức thời.
- **Test liên quan (tự động dò, 2).** `sourceCode/BE/tests/test_p2_ai.py::test_broker_is_fifo_and_serial`, `sourceCode/BE/tests/test_p2_ai.py::test_broker_wait_timeout_and_records`
- **Vị trí.** [sourceCode/BE/services/inference_queue.py:53](../../../sourceCode/BE/services/inference_queue.py#L53)

<a id="sourcecode-be-services-inference_queue-py-inferencebroker-run"></a>
<!-- def: sourceCode/BE/services/inference_queue.py::InferenceBroker.run -->
### `InferenceBroker.run`

`def run(self, fn: Callable[[], T], *, user_id: int | None=None, max_wait: float=QUEUE_MAX_WAIT_SECONDS) -> T`

- **Mục đích.** Chạy `fn` theo thứ tự đến.
- **Input/Output (tự động dò).** Vào: `fn` (`Callable[[], T]`), `user_id` (`int | None`), `max_wait` (`float`). Ra: `T`.
- **Luồng xử lý.** Kiểm `max_wait`; thêm ticket; chờ đến khi đứng đầu và model rảnh; hết hạn thì rút ticket, ghi TIMEOUT, ném `QueueWaitTimeout`; chạy `fn` ngoài khóa; `finally` giải phóng, notify, ghi COMPLETED/FAILED.
- **Kiến thức cần học.** `time.monotonic` cho deadline; spurious wakeup nên dùng vòng `while`.
- **Lỗi thường gặp.** Quên giải phóng trong `finally` làm kẹt vĩnh viễn; ghi DB trong khóa làm nghẽn.
- **Gọi tới trong repo (tự động dò theo tên).** `remove`, `wait`, `_record`, `QueueWaitTimeout`, `fn`
- **Ném lỗi (tự động dò).** `QueueWaitTimeout(f'waited more than {max_wait}s for the model')`; `ValueError('max_wait must be a finite, non-negative number of seconds…`
- **Test liên quan (tự động dò, 2).** `sourceCode/BE/tests/test_p2_ai.py::test_broker_is_fifo_and_serial`, `sourceCode/BE/tests/test_p2_ai.py::test_broker_wait_timeout_and_records`
- **Vị trí.** [sourceCode/BE/services/inference_queue.py:58](../../../sourceCode/BE/services/inference_queue.py#L58)

<a id="sourcecode-be-services-inference_queue-py-inferencebroker-_record"></a>
<!-- def: sourceCode/BE/services/inference_queue.py::InferenceBroker._record -->
### `InferenceBroker._record`

`def _record(self, ticket: str, user_id: int | None, enq: datetime, start: datetime | None, end: datetime, status: QueueStatus) -> None`

- **Mục đích.** Gửi bản ghi cho recorder, không làm hỏng request.
- **Input/Output (tự động dò).** Vào: `ticket` (`str`), `user_id` (`int | None`), `enq` (`datetime`), `start` (`datetime | None`), `end` (`datetime`), `status` (`QueueStatus`). Ra: `None`.
- **Luồng xử lý.** Bỏ qua nếu không có; bắt mọi lỗi và cảnh báo.
- **Kiến thức cần học.** Telemetry best effort.
- **Lỗi thường gặp.** Lỗi DB chỉ thấy trong log cảnh báo.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/inference_queue.py:104](../../../sourceCode/BE/services/inference_queue.py#L104)

<a id="sourcecode-be-services-inference_queue-py-db_recorder"></a>
<!-- def: sourceCode/BE/services/inference_queue.py::db_recorder -->
### `db_recorder`

`def db_recorder(entry: dict) -> None`

- **Mục đích.** Lưu một `InferenceQueueLog`.
- **Input/Output (tự động dò).** Vào: `entry` (`dict`). Ra: `None`.
- **Luồng xử lý.** Mở session riêng ngắn; bỏ tzinfo; commit.
- **Kiến thức cần học.** Session tách khỏi transaction của request.
- **Lỗi thường gặp.** `import os` lần hai ở cuối module là thừa (vô hại).
- **Gọi tới trong repo (tự động dò theo tên).** `InferenceQueueLog`, `commit`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/inference_queue.py:115](../../../sourceCode/BE/services/inference_queue.py#L115)

<a id="sourcecode-be-services-llm_config-py"></a>
<!-- file: sourceCode/BE/services/llm_config.py -->
## `sourceCode/BE/services/llm_config.py`

**Vai trò.** Nguồn cấu hình duy nhất cho LLM: nạp dotenv, chuẩn hóa endpoint OpenAI-compatible, model, API key, timeout; mô tả cấu hình không chứa bí mật. PIC: khoi.

**Biến môi trường:** `VLLM_ENDPOINT`, `LLAMA_API_URL`, `LLM_MODEL`, `LLM_API_KEY`/`VLLM_API_KEY`, `LLM_TIMEOUT_SECONDS`, `ACADEMIC_LLM_TIMEOUT_SECONDS`, `LLM_ALLOWED_HOSTS`.

**Lưu ý cổng:** endpoint mặc định là cổng 8000 trên localhost; nếu cũng chạy uvicorn backend ở 8000 trên cùng máy thì dò cổng có thể trỏ nhầm vào chính backend. Hãy đặt `VLLM_ENDPOINT` tường minh.

**Kiến thức:** OpenAI-compatible API, URL parsing, TCP connect probe, thứ tự ưu tiên cấu hình.

- **File:** [sourceCode/BE/services/llm_config.py](../../../sourceCode/BE/services/llm_config.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/services/privacy.py`
- **Được import bởi (tự động dò):** `sourceCode/BE/main.py`, `sourceCode/BE/services/ai_logging.py`, `sourceCode/BE/services/nlu.py`, `sourceCode/BE/services/privacy.py`, `sourceCode/BE/services/search_engine.py`, `sourceCode/BE/tests/test_ai_endpoints_audit.py`, `sourceCode/BE/tests/test_privacy_nlu.py`

<a id="sourcecode-be-services-llm_config-py-load_be_dotenv"></a>
<!-- def: sourceCode/BE/services/llm_config.py::load_be_dotenv -->
### `load_be_dotenv`

`def load_be_dotenv(force: bool=False) -> dict[str, str]`

- **Mục đích.** Nạp `.env` vào `os.environ` mà không đè biến đã có.
- **Input/Output (tự động dò).** Vào: `force` (`bool`). Ra: `dict[str, str]`.
- **Luồng xử lý.** Gộp deploy và BE `.env`; đã nạp và không `force` thì chỉ trả dict; `setdefault` cho giá trị khác rỗng.
- **Kiến thức cần học.** `os.environ.setdefault`.
- **Lỗi thường gặp.** Sửa `.env` khi server đang chạy không có tác dụng: phải restart.
- **Gọi tới trong repo (tự động dò theo tên).** `_read_dotenv_file`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_ai_endpoints_audit.py::test_llm_config_dotenv_precedence_normalization_and_timeouts`
- **Vị trí.** [sourceCode/BE/services/llm_config.py:18](../../../sourceCode/BE/services/llm_config.py#L18)

<a id="sourcecode-be-services-llm_config-py-normalize_chat_completions_url"></a>
<!-- def: sourceCode/BE/services/llm_config.py::normalize_chat_completions_url -->
### `normalize_chat_completions_url`

`def normalize_chat_completions_url(raw_url: str) -> str`

- **Mục đích.** Chấp nhận URL gốc, `/v1` hoặc đầy đủ.
- **Input/Output (tự động dò).** Vào: `raw_url` (`str`). Ra: `str`.
- **Luồng xử lý.** Bỏ `/` cuối và thêm phần thiếu.
- **Kiến thức cần học.** Chuẩn đường dẫn `/v1/chat/completions`.
- **Lỗi thường gặp.** URL có đường dẫn lạ vẫn bị nối thêm.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/llm_config.py:41](../../../sourceCode/BE/services/llm_config.py#L41)

<a id="sourcecode-be-services-llm_config-py-sanitize_endpoint_url"></a>
<!-- def: sourceCode/BE/services/llm_config.py::sanitize_endpoint_url -->
### `sanitize_endpoint_url`

`def sanitize_endpoint_url(url: str) -> str`

- **Mục đích.** Bỏ credential, query, fragment trước khi log.
- **Input/Output (tự động dò).** Vào: `url` (`str`). Ra: `str`.
- **Luồng xử lý.** Dựng lại netloc từ hostname/port, hỗ trợ IPv6.
- **Kiến thức cần học.** URL có thể chứa user:password.
- **Lỗi thường gặp.** URL thiếu scheme được trả nguyên.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/llm_config.py:57](../../../sourceCode/BE/services/llm_config.py#L57)

<a id="sourcecode-be-services-llm_config-py-resolve_vllm_endpoint"></a>
<!-- def: sourceCode/BE/services/llm_config.py::resolve_vllm_endpoint -->
### `resolve_vllm_endpoint`

`def resolve_vllm_endpoint(explicit_override: str | None=None) -> str`

- **Mục đích.** Quyết định endpoint LLM.
- **Input/Output (tự động dò).** Vào: `explicit_override` (`str | None`). Ra: `str`.
- **Luồng xử lý.** override > `VLLM_ENDPOINT` > `LLAMA_API_URL` > dò cổng 8000 (vLLM) rồi 11434 (Ollama) > mặc định.
- **Kiến thức cần học.** Socket `connect_ex`, timeout 0.1 s.
- **Lỗi thường gặp.** Cổng mở chưa chắc là LLM (xem lưu ý cổng).
- **Gọi tới trong repo (tự động dò theo tên).** `normalize_chat_completions_url`, `load_be_dotenv`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_ai_endpoints_audit.py::test_llm_config_dotenv_precedence_normalization_and_timeouts`
- **Vị trí.** [sourceCode/BE/services/llm_config.py:73](../../../sourceCode/BE/services/llm_config.py#L73)

<a id="sourcecode-be-services-llm_config-py-resolve_llm_model"></a>
<!-- def: sourceCode/BE/services/llm_config.py::resolve_llm_model -->
### `resolve_llm_model`

`def resolve_llm_model(explicit_override: str | None=None) -> str`

- **Mục đích.** Tên model gửi trong request.
- **Input/Output (tự động dò).** Vào: `explicit_override` (`str | None`). Ra: `str`.
- **Luồng xử lý.** override > `LLM_MODEL` > mặc định Llama 3.1 8B AWQ INT4.
- **Kiến thức cần học.** Tên model phải trùng `--served-model-name`/repo mà vLLM đang phục vụ.
- **Lỗi thường gặp.** Sai tên nhận 404 từ vLLM.
- **Gọi tới trong repo (tự động dò theo tên).** `load_be_dotenv`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_ai_endpoints_audit.py::test_llm_config_dotenv_precedence_normalization_and_timeouts`
- **Vị trí.** [sourceCode/BE/services/llm_config.py:99](../../../sourceCode/BE/services/llm_config.py#L99)

<a id="sourcecode-be-services-llm_config-py-resolve_llm_api_key"></a>
<!-- def: sourceCode/BE/services/llm_config.py::resolve_llm_api_key -->
### `resolve_llm_api_key`

`def resolve_llm_api_key(explicit_override: str | None=None) -> str`

- **Mục đích.** Lấy khóa bearer tùy chọn.
- **Input/Output (tự động dò).** Vào: `explicit_override` (`str | None`). Ra: `str`.
- **Luồng xử lý.** override > `LLM_API_KEY` > `VLLM_API_KEY`.
- **Kiến thức cần học.** `vllm serve --api-key`.
- **Lỗi thường gặp.** In khóa ra log.
- **Gọi tới trong repo (tự động dò theo tên).** `load_be_dotenv`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/llm_config.py:110](../../../sourceCode/BE/services/llm_config.py#L110)

<a id="sourcecode-be-services-llm_config-py-build_llm_headers"></a>
<!-- def: sourceCode/BE/services/llm_config.py::build_llm_headers -->
### `build_llm_headers`

`def build_llm_headers(api_key: str | None=None) -> dict[str, str]`

- **Mục đích.** Header Authorization nếu có khóa.
- **Input/Output (tự động dò).** Vào: `api_key` (`str | None`). Ra: `dict[str, str]`.
- **Luồng xử lý.** Trả dict hoặc `{}`.
- **Kiến thức cần học.** Bearer auth.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `resolve_llm_api_key`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_privacy_nlu.py::test_long_prompt_header_auth_and_oauth_email_masking`
- **Vị trí.** [sourceCode/BE/services/llm_config.py:116](../../../sourceCode/BE/services/llm_config.py#L116)

<a id="sourcecode-be-services-llm_config-py-resolve_llm_timeout"></a>
<!-- def: sourceCode/BE/services/llm_config.py::resolve_llm_timeout -->
### `resolve_llm_timeout`

`def resolve_llm_timeout(feature: str='nlu', explicit_override: float | None=None) -> float`

- **Mục đích.** Timeout theo tính năng (nlu 3 s, academic 8 s).
- **Input/Output (tự động dò).** Vào: `feature` (`str`), `explicit_override` (`float | None`). Ra: `float`.
- **Luồng xử lý.** override dương hữu hạn; nếu không thì env riêng rồi env chung; sai thì mặc định.
- **Kiến thức cần học.** Latency budget.
- **Lỗi thường gặp.** `LLM_TIMEOUT_SECONDS` chung cũng ảnh hưởng RAG khi không đặt biến riêng.
- **Gọi tới trong repo (tự động dò theo tên).** `load_be_dotenv`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_ai_endpoints_audit.py::test_llm_config_dotenv_precedence_normalization_and_timeouts`
- **Vị trí.** [sourceCode/BE/services/llm_config.py:122](../../../sourceCode/BE/services/llm_config.py#L122)

<a id="sourcecode-be-services-llm_config-py-describe_runtime_ai_config"></a>
<!-- def: sourceCode/BE/services/llm_config.py::describe_runtime_ai_config -->
### `describe_runtime_ai_config`

`def describe_runtime_ai_config() -> dict`

- **Mục đích.** Tóm tắt cấu hình cho debug.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `dict`.
- **Luồng xử lý.** Endpoint đã làm sạch, model, timeout, endpoint có được phép không, có allow-list không.
- **Kiến thức cần học.** Diagnostics an toàn.
- **Lỗi thường gặp.** Việc dò cổng chạy mỗi lần gọi.
- **Gọi tới trong repo (tự động dò theo tên).** `resolve_vllm_endpoint`, `sanitize_endpoint_url`, `resolve_llm_model`, `resolve_llm_timeout`, `is_private_endpoint`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/llm_config.py:153](../../../sourceCode/BE/services/llm_config.py#L153)

<a id="sourcecode-be-services-privacy-py"></a>
<!-- file: sourceCode/BE/services/privacy.py -->
## `sourceCode/BE/services/privacy.py`

**Vai trò.** Bảo vệ dữ liệu: che PII trước khi vào prompt/log, chỉ cho gửi dữ liệu tới host riêng tư, mã hóa Fernet cho dữ liệu lưu trữ (vector index). PIC: khoi.

**Biến môi trường:** `LLM_ALLOWED_HOSTS` (host hoặc CIDR), `DATA_ENCRYPTION_KEY`, `APP_ENV`, `ALLOW_LEGACY_SHA256_DECRYPT`.

**Kiến thức (bảo mật, mạng):** PII redaction, RFC1918, loopback, link-local, CGNAT `100.64.0.0/10` (Tailscale), CIDR, SSRF/data exfiltration, KDF PBKDF2, salt, Fernet (AES-128-CBC + HMAC), xoay khóa.

**Test:** `tests/test_crypto.py`, `sourceCode/BE/tests/test_privacy_nlu.py`.

- **File:** [sourceCode/BE/services/privacy.py](../../../sourceCode/BE/services/privacy.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/services/llm_config.py`
- **Được import bởi (tự động dò):** `sourceCode/BE/services/ai_logging.py`, `sourceCode/BE/services/llm_config.py`, `sourceCode/BE/services/nlu.py`, `sourceCode/BE/services/rag.py`, `sourceCode/BE/services/search_engine.py`, `sourceCode/BE/services/security.py`, `sourceCode/BE/tests/test_events_and_search_coverage.py`, `sourceCode/BE/tests/test_privacy_nlu.py`, `tests/bench_pure.py`, `tests/test_ai_layer.py`, `tests/test_crypto.py`, `tests/test_release_blockers.py`, `tests/test_security_matrix.py`

<a id="sourcecode-be-services-privacy-py-sanitize_prompt"></a>
<!-- def: sourceCode/BE/services/privacy.py::sanitize_prompt -->
### `sanitize_prompt`

`def sanitize_prompt(text: str, max_chars: int=MAX_PROMPT_CHARS) -> str`

- **Mục đích.** Làm sạch văn bản người dùng.
- **Input/Output (tự động dò).** Vào: `text` (`str`), `max_chars` (`int`). Ra: `str`.
- **Luồng xử lý.** NFC, bỏ ký tự điều khiển, che email, token, URL, thẻ, số điện thoại, 12 chữ số; gộp trắng; cắt `max_chars`.
- **Kiến thức cần học.** Regex redaction; thứ tự che.
- **Lỗi thường gặp.** Redaction bằng regex không đầy đủ (tên, địa chỉ vẫn lọt); chuỗi số dài vô hại có thể bị che nhầm.
- **Gọi tới trong repo (tự động dò theo tên).** `normalize`
- **Test liên quan (tự động dò, 8).** `sourceCode/BE/tests/test_privacy_nlu.py::test_sanitize_redacts_pii_and_control_chars`, `sourceCode/BE/tests/test_privacy_nlu.py::test_sanitize_truncates`, `tests/test_security_matrix.py::test_SEC16_email_redacted_from_prompt`, `tests/test_security_matrix.py::test_SEC17_phone_redacted_from_prompt`, `tests/test_security_matrix.py::test_SEC18_url_redacted_from_prompt`, `tests/test_security_matrix.py::test_SEC19_long_prompt_truncated` …
- **Vị trí.** [sourceCode/BE/services/privacy.py:38](../../../sourceCode/BE/services/privacy.py#L38)

<a id="sourcecode-be-services-privacy-py-is_private_endpoint"></a>
<!-- def: sourceCode/BE/services/privacy.py::is_private_endpoint -->
### `is_private_endpoint`

`def is_private_endpoint(url: str) -> bool`

- **Mục đích.** URL có trỏ tới mạng riêng không.
- **Input/Output (tự động dò).** Vào: `url` (`str`). Ra: `bool`.
- **Luồng xử lý.** Tên dịch vụ Docker/localhost, hậu tố `.local/.internal/.lan`, allow-list host; nếu là IP: CGNAT, CIDR allow-list, private/loopback/link-local; tên DNS khác thì từ chối.
- **Kiến thức cần học.** `ipaddress`; không resolve DNS.
- **Lỗi thường gặp.** Dùng Radmin VPN (26.x) phải khai trong `LLM_ALLOWED_HOSTS`.
- **Test liên quan (tự động dò, 4).** `sourceCode/BE/tests/test_privacy_nlu.py::test_private_endpoint`, `sourceCode/BE/tests/test_privacy_nlu.py::test_private_endpoint_allowlist_and_tailscale`, `tests/test_ai_layer.py::test_AI14_llm_calls_are_only_allowed_to_private_hosts`, `tests/test_security_matrix.py::test_SEC14_llm_endpoint_allowlist`
- **Vị trí.** [sourceCode/BE/services/privacy.py:57](../../../sourceCode/BE/services/privacy.py#L57)

<a id="sourcecode-be-services-privacy-py-assert_private_endpoint"></a>
<!-- def: sourceCode/BE/services/privacy.py::assert_private_endpoint -->
### `assert_private_endpoint`

`def assert_private_endpoint(url: str) -> str`

- **Mục đích.** Chặn cứng.
- **Input/Output (tự động dò).** Vào: `url` (`str`). Ra: `str`.
- **Luồng xử lý.** Không riêng tư thì `ValueError`.
- **Kiến thức cần học.** Fail closed.
- **Lỗi thường gặp.** NLU bắt `ValueError` thành `INFRA_CRASH`: nhìn như LLM chết, hãy đọc `fallback_reason`.
- **Gọi tới trong repo (tự động dò theo tên).** `is_private_endpoint`
- **Ném lỗi (tự động dò).** `ValueError(f'refusing to send schedule data to non-private endpoint: …`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/privacy.py:84](../../../sourceCode/BE/services/privacy.py#L84)

<a id="sourcecode-be-services-privacy-py-_derive_fernet_key"></a>
<!-- def: sourceCode/BE/services/privacy.py::_derive_fernet_key -->
### `_derive_fernet_key`

`def _derive_fernet_key(secret: str) -> bytes`

- **Mục đích.** Dẫn xuất khóa 32 byte từ secret.
- **Input/Output (tự động dò).** Vào: `secret` (`str`). Ra: `bytes`.
- **Luồng xử lý.** PBKDF2-HMAC-SHA256 310000 vòng, salt cố định, base64 urlsafe; cache LRU.
- **Kiến thức cần học.** Key derivation; chi phí tính toán.
- **Lỗi thường gặp.** Salt cố định nên an toàn phụ thuộc độ mạnh của secret.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/privacy.py:96](../../../sourceCode/BE/services/privacy.py#L96)

<a id="sourcecode-be-services-privacy-py-_fernet"></a>
<!-- def: sourceCode/BE/services/privacy.py::_fernet -->
### `_fernet`

`def _fernet() -> Fernet`

- **Mục đích.** Tạo đối tượng Fernet theo cấu hình.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `Fernet`.
- **Luồng xử lý.** Môi trường strict bắt khóa mạnh; dev cảnh báo một lần.
- **Kiến thức cần học.** Cấu hình theo môi trường.
- **Lỗi thường gặp.** Đổi khóa làm dữ liệu cũ không giải mã được.
- **Gọi tới trong repo (tự động dò theo tên).** `_derive_fernet_key`
- **Ném lỗi (tự động dò).** `RuntimeError('DATA_ENCRYPTION_KEY must be set to a non-default secret…`
- **Test liên quan (tự động dò, 1).** `tests/test_crypto.py::TestKnownRisks.test_key_derivation_has_no_salt_or_iterations`
- **Vị trí.** [sourceCode/BE/services/privacy.py:108](../../../sourceCode/BE/services/privacy.py#L108)

<a id="sourcecode-be-services-privacy-py-encrypt_text"></a>
<!-- def: sourceCode/BE/services/privacy.py::encrypt_text -->
### `encrypt_text`

`def encrypt_text(plain: str) -> str`

- **Mục đích.** Mã hóa chuỗi.
- **Input/Output (tự động dò).** Vào: `plain` (`str`). Ra: `str`.
- **Luồng xử lý.** `encrypt` rồi decode ASCII.
- **Kiến thức cần học.** Authenticated encryption.
- **Lỗi thường gặp.** Cột lưu phải đủ lớn (token dài hơn bản rõ).
- **Gọi tới trong repo (tự động dò theo tên).** `_fernet`
- **Test liên quan (tự động dò, 13).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_b08_b09_b12_b15_security_rag_and_deadlock_fixes`, `sourceCode/BE/tests/test_privacy_nlu.py::test_encrypt_roundtrip_and_tamper`, `tests/test_crypto.py::TestRoundTrip.test_decrypt_of_encrypt_is_identity`, `tests/test_crypto.py::TestRoundTrip.test_random_strings_round_trip`, `tests/test_crypto.py::TestRoundTrip.test_token_is_ascii_and_not_the_plaintext`, `tests/test_crypto.py::TestRoundTrip.test_same_plaintext_gives_different_tokens` …
- **Vị trí.** [sourceCode/BE/services/privacy.py:125](../../../sourceCode/BE/services/privacy.py#L125)

<a id="sourcecode-be-services-privacy-py-decrypt_text"></a>
<!-- def: sourceCode/BE/services/privacy.py::decrypt_text -->
### `decrypt_text`

`def decrypt_text(token: str) -> str | None`

- **Mục đích.** Giải mã, trả `None` khi sai khóa/hỏng.
- **Input/Output (tự động dò).** Vào: `token` (`str`). Ra: `str | None`.
- **Luồng xử lý.** Bắt `InvalidToken`; tùy chọn thử khóa kiểu cũ SHA-256.
- **Kiến thức cần học.** Tương thích ngược có cờ.
- **Lỗi thường gặp.** Coi `None` là chuỗi rỗng rồi ghi đè làm mất dữ liệu.
- **Gọi tới trong repo (tự động dò theo tên).** `_fernet`
- **Test liên quan (tự động dò, 11).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_b08_b09_b12_b15_security_rag_and_deadlock_fixes`, `sourceCode/BE/tests/test_privacy_nlu.py::test_encrypt_roundtrip_and_tamper`, `tests/test_crypto.py::TestRoundTrip.test_decrypt_of_encrypt_is_identity`, `tests/test_crypto.py::TestRoundTrip.test_random_strings_round_trip`, `tests/test_crypto.py::TestIntegrityAndKeys.test_wrong_key_returns_none`, `tests/test_crypto.py::TestIntegrityAndKeys.test_every_single_byte_tamper_is_detected` …
- **Vị trí.** [sourceCode/BE/services/privacy.py:133](../../../sourceCode/BE/services/privacy.py#L133)

<a id="sourcecode-be-services-security-py"></a>
<!-- file: sourceCode/BE/services/security.py -->
## `sourceCode/BE/services/security.py`

**Vai trò.** Toàn bộ phần mật mã xác thực: băm mật khẩu bcrypt, phát/kiểm JWT (access + refresh), thu hồi token, guard `get_current_user`, kiểm tra cấu hình bí mật khi khởi động. PIC: khoi.

**Phụ thuộc:** `bcrypt`, `pyjwt`, FastAPI security, `database`, `models.RevokedToken/UserTokenState/User`, `services.privacy`. **Được dùng bởi:** mọi router cần đăng nhập (`Depends(get_current_user)`), `routers/auth.py`, `routers/oauth.py`, `main.lifespan`.

**Biến môi trường:** `JWT_SECRET_KEY`, `DATA_ENCRYPTION_KEY`, `APP_ENV`, `ACCESS_TOKEN_EXPIRE_MINUTES` (30), `REFRESH_TOKEN_EXPIRE_MINUTES` (10080). Lưu ý `JWT_SECRET_KEY` và thời hạn token được đọc **lúc import module**.

**Kiến thức:** hash khác encryption; salt; bcrypt giới hạn 72 byte; cấu trúc JWT (header.payload.signature), HS256, claim `sub/exp/iat/jti`; OAuth2 password bearer; thu hồi token; timing attack.

**Test:** `sourceCode/BE/tests/test_auth.py`, `tests/test_security_matrix.py`, `tests/test_security_and_ops.py`, `tests/test_release_blockers.py`.

- **File:** [sourceCode/BE/services/security.py](../../../sourceCode/BE/services/security.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/services/privacy.py`
- **Được import bởi (tự động dò):** `sourceCode/BE/main.py`, `sourceCode/BE/routers/assistant.py`, `sourceCode/BE/routers/auth.py`, `sourceCode/BE/routers/events.py`, `sourceCode/BE/routers/ingestion.py`, `sourceCode/BE/routers/oauth.py`, `sourceCode/BE/routers/proposals.py`, `sourceCode/BE/routers/reminders.py`, `sourceCode/BE/routers/search.py`, `sourceCode/BE/routers/tasks.py`, `sourceCode/BE/tests/test_audit_fixes.py`, `sourceCode/BE/tests/test_auth.py`, `sourceCode/BE/tests/test_events_and_search_coverage.py`, `tests/test_be_domain_and_auth.py` và 5 file khác

<a id="sourcecode-be-services-security-py-validate_security_config"></a>
<!-- def: sourceCode/BE/services/security.py::validate_security_config -->
### `validate_security_config`

`def validate_security_config() -> None`

- **Mục đích.** Không cho chạy production với bí mật mặc định/yếu.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `None`.
- **Luồng xử lý.** Xác định môi trường: "strict" khi `APP_ENV` là production/prod/staging hoặc giá trị lạ ngoài test. `APP_ENV` rỗng được coi là dev. Strict thì yêu cầu `JWT_SECRET_KEY` và `DATA_ENCRYPTION_KEY` khác mặc định và dài >= 32, không đạt thì `RuntimeError`; dev thì chỉ cảnh báo một lần.
- **Kiến thức cần học.** Fail fast; quản lý secret; sinh khóa bằng `secrets.token_urlsafe(48)`.
- **Lỗi thường gặp.** Container thoát ngay khi `up` vì thiếu 2 biến này. Chạy uvicorn trực tiếp mà không đặt `APP_ENV` sẽ là chế độ dev (nới lỏng).
- **Ném lỗi (tự động dò).** `RuntimeError(f'DATA_ENCRYPTION_KEY must be set to a non-default secre…`; `RuntimeError(f'JWT_SECRET_KEY must be set to a non-default secret (>=…`
- **Test liên quan (tự động dò, 2).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_b08_b09_b12_b15_security_rag_and_deadlock_fixes`, `tests/test_release_blockers.py::test_RB03_production_refuses_to_start_with_empty_secrets`
- **Vị trí.** [sourceCode/BE/services/security.py:38](../../../sourceCode/BE/services/security.py#L38)

<a id="sourcecode-be-services-security-py-hash_password"></a>
<!-- def: sourceCode/BE/services/security.py::hash_password -->
### `hash_password`

`def hash_password(plain_password: str) -> str`

- **Mục đích.** Băm mật khẩu để lưu DB.
- **Input/Output (tự động dò).** Vào: `plain_password` (`str`). Ra: `str`.
- **Luồng xử lý.** Encode UTF-8; quá 72 byte thì `ValueError`; `gensalt` rồi `hashpw`; trả chuỗi.
- **Kiến thức cần học.** bcrypt, work factor, rainbow table.
- **Lỗi thường gặp.** Đếm ký tự thay vì byte (tiếng Việt có dấu tốn 2-3 byte/ký tự).
- **Ném lỗi (tự động dò).** `ValueError('password must not exceed 72 UTF-8 bytes')`
- **Test liên quan (tự động dò, 4).** `sourceCode/BE/tests/test_auth.py::test_password_hashing_and_verification`, `tests/test_be_domain_and_auth.py::test_BE10_password_hash_is_salted_and_verifiable`, `tests/test_security_matrix.py::test_SEC11_password_hashes_are_salted`, `tests/test_security_matrix.py::test_SEC12_wrong_password_does_not_verify`
- **Vị trí.** [sourceCode/BE/services/security.py:65](../../../sourceCode/BE/services/security.py#L65)

<a id="sourcecode-be-services-security-py-verify_password"></a>
<!-- def: sourceCode/BE/services/security.py::verify_password -->
### `verify_password`

`def verify_password(plain_password: str, hashed_password: str) -> bool`

- **Mục đích.** So mật khẩu với hash.
- **Input/Output (tự động dò).** Vào: `plain_password` (`str`), `hashed_password` (`str`). Ra: `bool`.
- **Luồng xử lý.** Quá 72 byte trả `False`; `bcrypt.checkpw`; hash hỏng (`ValueError`) trả `False`.
- **Kiến thức cần học.** So sánh constant-time.
- **Lỗi thường gặp.** So bằng `==` hai chuỗi hash mới băm (salt khác nên luôn sai).
- **Test liên quan (tự động dò, 5).** `sourceCode/BE/tests/test_auth.py::test_password_hashing_and_verification`, `tests/test_be_domain_and_auth.py::test_BE10_password_hash_is_salted_and_verifiable`, `tests/test_security_matrix.py::test_SEC11_password_hashes_are_salted`, `tests/test_security_matrix.py::test_SEC12_wrong_password_does_not_verify`, `tests/test_security_matrix.py::test_SEC13_corrupted_hash_returns_false_not_exception`
- **Vị trí.** [sourceCode/BE/services/security.py:80](../../../sourceCode/BE/services/security.py#L80)

<a id="sourcecode-be-services-security-py-_utc_naive"></a>
<!-- def: sourceCode/BE/services/security.py::_utc_naive -->
### `_utc_naive`

`def _utc_naive(timestamp: float) -> datetime`

- **Mục đích.** Đổi Unix timestamp thành datetime UTC naive để ghi cột `DATETIME`.
- **Input/Output (tự động dò).** Vào: `timestamp` (`float`). Ra: `datetime`.
- **Luồng xử lý.** `fromtimestamp(ts, UTC_TZ).replace(tzinfo=None)`.
- **Kiến thức cần học.** Epoch time.
- **Lỗi thường gặp.** Dùng `fromtimestamp` không truyền tz sẽ ra giờ máy.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/security.py:96](../../../sourceCode/BE/services/security.py#L96)

<a id="sourcecode-be-services-security-py-revoke_token"></a>
<!-- def: sourceCode/BE/services/security.py::revoke_token -->
### `revoke_token`

`def revoke_token(jti: str, exp_timestamp: float | None=None, db: Session | None=None) -> None`

- **Mục đích.** Thu hồi một token theo `jti`.
- **Input/Output (tự động dò).** Vào: `jti` (`str`), `exp_timestamp` (`float | None`), `db` (`Session | None`). Ra: `None`.
- **Luồng xử lý.** Bỏ qua jti rỗng; dọn mục hết hạn trong dict bộ nhớ; thêm mục mới; nếu có `db`: xóa bản ghi hết hạn, thêm `RevokedToken`, commit; `IntegrityError` (request song song) thì rollback.
- **Kiến thức cần học.** Race condition, ràng buộc khóa chính làm trọng tài, denylist.
- **Lỗi thường gặp.** Không truyền `db` thì thu hồi mất sau khi restart. Hàm commit session của caller nên object ORM bị expire.
- **Gọi tới trong repo (tự động dò theo tên).** `_utc_naive`, `RevokedToken`, `commit`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/security.py:100](../../../sourceCode/BE/services/security.py#L100)

<a id="sourcecode-be-services-security-py-_current_generation"></a>
<!-- def: sourceCode/BE/services/security.py::_current_generation -->
### `_current_generation`

`def _current_generation(user_id: int, db: Session | None) -> int`

- **Mục đích.** Lấy thế hệ token hiện hành của user.
- **Input/Output (tự động dò).** Vào: `user_id` (`int`), `db` (`Session | None`). Ra: `int`.
- **Luồng xử lý.** Max giữa giá trị bộ nhớ và `user_token_state.generation`.
- **Kiến thức cần học.** Cache và nguồn sự thật; nhiều worker.
- **Lỗi thường gặp.** Bỏ qua DB làm worker khác chấp nhận token đã vô hiệu.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/security.py:125](../../../sourceCode/BE/services/security.py#L125)

<a id="sourcecode-be-services-security-py-revoke_user_tokens"></a>
<!-- def: sourceCode/BE/services/security.py::revoke_user_tokens -->
### `revoke_user_tokens`

`def revoke_user_tokens(user_id: int, db: Session | None=None) -> int`

- **Mục đích.** Vô hiệu mọi token đã phát cho user.
- **Input/Output (tự động dò).** Vào: `user_id` (`int`), `db` (`Session | None`). Ra: `int`.
- **Luồng xử lý.** Tăng generation, ghi bộ nhớ và DB (insert hoặc update), commit.
- **Kiến thức cần học.** Token versioning; đọc-sửa-ghi không khóa.
- **Lỗi thường gặp.** Gọi trước khi phát token mới là đúng thứ tự; ngược lại token mới cũng bị vô hiệu.
- **Gọi tới trong repo (tự động dò theo tên).** `_current_generation`, `UserTokenState`, `commit`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/security.py:134](../../../sourceCode/BE/services/security.py#L134)

<a id="sourcecode-be-services-security-py-clear_revoked_tokens"></a>
<!-- def: sourceCode/BE/services/security.py::clear_revoked_tokens -->
### `clear_revoked_tokens`

`def clear_revoked_tokens() -> None`

- **Mục đích.** Reset trạng thái bộ nhớ giữa các test.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `None`.
- **Luồng xử lý.** Xóa hai dict dưới khóa.
- **Kiến thức cần học.** Test isolation với global state.
- **Lỗi thường gặp.** Gọi trong production sẽ "hồi sinh" token (nếu không có bản ghi DB).
- **Gọi tới trong repo (tự động dò theo tên).** `clear`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_auth.py::test_security_password_policy_lockout_refresh_logout_and_change_password`
- **Vị trí.** [sourceCode/BE/services/security.py:149](../../../sourceCode/BE/services/security.py#L149)

<a id="sourcecode-be-services-security-py-_is_token_revoked"></a>
<!-- def: sourceCode/BE/services/security.py::_is_token_revoked -->
### `_is_token_revoked`

`def _is_token_revoked(user_id: int, jti: str | None, gen: int, db: Session | None=None) -> bool`

- **Mục đích.** Quyết định token có bị từ chối không.
- **Input/Output (tự động dò).** Vào: `user_id` (`int`), `jti` (`str | None`), `gen` (`int`), `db` (`Session | None`). Ra: `bool`.
- **Luồng xử lý.** jti nằm trong denylist bộ nhớ; hoặc `gen` cũ hơn hiện hành; hoặc có trong bảng `revoked_tokens`.
- **Kiến thức cần học.** Mỗi request có thêm 1-2 truy vấn: đánh đổi giữa stateless và khả năng thu hồi.
- **Lỗi thường gặp.** DB chết thì xác thực cũng lỗi.
- **Gọi tới trong repo (tự động dò theo tên).** `_current_generation`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/security.py:156](../../../sourceCode/BE/services/security.py#L156)

<a id="sourcecode-be-services-security-py-create_access_token"></a>
<!-- def: sourceCode/BE/services/security.py::create_access_token -->
### `create_access_token`

`def create_access_token(user_id: int, expires_delta: timedelta | None=None, db: Session | None=None) -> str`

- **Mục đích.** Tạo JWT ngắn hạn.
- **Input/Output (tự động dò).** Vào: `user_id` (`int`), `expires_delta` (`timedelta | None`), `db` (`Session | None`). Ra: `str`.
- **Luồng xử lý.** Claims `sub` (chuỗi), `type=access`, `jti` ngẫu nhiên, `gen`, `iat`, `exp`; ký HS256.
- **Kiến thức cần học.** JWT chỉ được ký, không mã hóa: ai cũng đọc được payload.
- **Lỗi thường gặp.** Nhét dữ liệu nhạy cảm vào payload; `sub` để dạng int bị PyJWT mới từ chối.
- **Gọi tới trong repo (tự động dò theo tên).** `_current_generation`
- **Test liên quan (tự động dò, 8).** `sourceCode/BE/tests/test_auth.py::test_jwt_lifecycle_and_current_user_guard`, `sourceCode/BE/tests/test_auth.py::test_delete_account_hard_deletes_all_user_data_and_revokes_tokens`, `tests/test_be_domain_and_auth.py::test_BE11_token_roundtrip_and_tamper`, `tests/test_be_domain_and_auth.py::test_BE12_expired_and_alg_none_tokens_rejected`, `tests/test_be_domain_and_auth.py::test_BE20_token_for_deleted_user_rejected`, `tests/test_be_oauth.py::test_OA07_a_login_token_cannot_be_used_as_oauth_state` …
- **Vị trí.** [sourceCode/BE/services/security.py:168](../../../sourceCode/BE/services/security.py#L168)

<a id="sourcecode-be-services-security-py-create_refresh_token"></a>
<!-- def: sourceCode/BE/services/security.py::create_refresh_token -->
### `create_refresh_token`

`def create_refresh_token(user_id: int, expires_delta: timedelta | None=None, db: Session | None=None) -> str`

- **Mục đích.** Tạo JWT dài hạn để xin access token mới.
- **Input/Output (tự động dò).** Vào: `user_id` (`int`), `expires_delta` (`timedelta | None`), `db` (`Session | None`). Ra: `str`.
- **Luồng xử lý.** Như trên với `type=refresh` và hạn 7 ngày mặc định.
- **Kiến thức cần học.** Refresh token rotation.
- **Lỗi thường gặp.** Lưu refresh token ở client dạng plaintext (xem `FE/secure_store.py`).
- **Gọi tới trong repo (tự động dò theo tên).** `_current_generation`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/security.py:193](../../../sourceCode/BE/services/security.py#L193)

<a id="sourcecode-be-services-security-py-decode_access_token_claims"></a>
<!-- def: sourceCode/BE/services/security.py::decode_access_token_claims -->
### `decode_access_token_claims`

`def decode_access_token_claims(token: str, db: Session | None=None) -> dict`

- **Mục đích.** Xác minh access token và trả claims.
- **Input/Output (tự động dò).** Vào: `token` (`str`), `db` (`Session | None`). Ra: `dict`.
- **Luồng xử lý.** `jwt.decode` với danh sách thuật toán cố định; yêu cầu `sub`; từ chối `type` khác access; kiểm thu hồi; mọi lỗi quy về 401 kèm `WWW-Authenticate`.
- **Kiến thức cần học.** Tấn công `alg=none`, nhầm loại token.
- **Lỗi thường gặp.** Không truyền `algorithms` khi decode.
- **Gọi tới trong repo (tự động dò theo tên).** `_is_token_revoked`
- **Ném lỗi (tự động dò).** `credentials_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/security.py:213](../../../sourceCode/BE/services/security.py#L213)

<a id="sourcecode-be-services-security-py-decode_access_token"></a>
<!-- def: sourceCode/BE/services/security.py::decode_access_token -->
### `decode_access_token`

`def decode_access_token(token: str, db: Session | None=None) -> int`

- **Mục đích.** Trả `user_id` từ access token.
- **Input/Output (tự động dò).** Vào: `token` (`str`), `db` (`Session | None`). Ra: `int`.
- **Luồng xử lý.** Gọi hàm claims rồi `int(sub)`.
- **Kiến thức cần học.** Như trên.
- **Lỗi thường gặp.** Gọi không kèm `db` làm bỏ qua thu hồi đã lưu DB.
- **Gọi tới trong repo (tự động dò theo tên).** `decode_access_token_claims`
- **Test liên quan (tự động dò, 4).** `sourceCode/BE/tests/test_auth.py::test_jwt_lifecycle_and_current_user_guard`, `sourceCode/BE/tests/test_auth.py::test_register_login_and_mysql_three_table_atomicity`, `tests/test_be_domain_and_auth.py::test_BE11_token_roundtrip_and_tamper`, `tests/test_be_domain_and_auth.py::test_BE12_expired_and_alg_none_tokens_rejected`
- **Vị trí.** [sourceCode/BE/services/security.py:240](../../../sourceCode/BE/services/security.py#L240)

<a id="sourcecode-be-services-security-py-decode_refresh_token"></a>
<!-- def: sourceCode/BE/services/security.py::decode_refresh_token -->
### `decode_refresh_token`

`def decode_refresh_token(token: str, db: Session | None=None) -> tuple[int, str, float]`

- **Mục đích.** Xác minh refresh token.
- **Input/Output (tự động dò).** Vào: `token` (`str`), `db` (`Session | None`). Ra: `tuple[int, str, float]`.
- **Luồng xử lý.** Bắt buộc `type=refresh` và có `jti`; kiểm thu hồi; trả `(user_id, jti, exp)`.
- **Kiến thức cần học.** Chống replay.
- **Lỗi thường gặp.** Dùng access token ở endpoint refresh nhận 401.
- **Gọi tới trong repo (tự động dò theo tên).** `_is_token_revoked`
- **Ném lỗi (tự động dò).** `credentials_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/security.py:250](../../../sourceCode/BE/services/security.py#L250)

<a id="sourcecode-be-services-security-py-get_current_user"></a>
<!-- def: sourceCode/BE/services/security.py::get_current_user -->
### `get_current_user`

`def get_current_user(db: Session=Depends(get_db), token: str=Depends(oauth2_scheme)) -> User`

- **Mục đích.** Dependency xác thực cho endpoint bảo vệ.
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `token` (`str`). Ra: `User`.
- **Luồng xử lý.** Lấy bearer token qua `oauth2_scheme`, decode, truy vấn `User`; không có thì 401.
- **Kiến thức cần học.** Dependency injection của FastAPI; authentication khác authorization.
- **Lỗi thường gặp.** Chỉ dùng guard này mà không lọc `owner_id` trong truy vấn: vẫn dính IDOR.
- **Gọi tới trong repo (tự động dò theo tên).** `decode_access_token`
- **Ném lỗi (tự động dò).** `HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='user …`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_auth.py::test_jwt_lifecycle_and_current_user_guard`
- **Vị trí.** [sourceCode/BE/services/security.py:276](../../../sourceCode/BE/services/security.py#L276)

<a id="sourcecode-be-services-telemetry-py"></a>
<!-- file: sourceCode/BE/services/telemetry.py -->
## `sourceCode/BE/services/telemetry.py`

**Vai trò.** Lấy mẫu độ sâu hàng đợi, RAM, VRAM, latency p50/p95 và ghi `telemetry_metric_logs` bằng thread nền. PIC: lam.

**Biến môi trường:** `TELEMETRY_INTERVAL_SECONDS` (0 = tắt). **Phụ thuộc tùy chọn:** `psutil`, `nvidia-smi`.

**Kiến thức (DE/ops):** metric, percentile, sampling interval, daemon thread, `Event.wait`, subprocess có timeout.

**SQL xem số liệu:** `SELECT metric_name, AVG(metric_value) FROM telemetry_metric_logs WHERE recorded_at > UTC_TIMESTAMP() - INTERVAL 1 HOUR GROUP BY metric_name;`

- **File:** [sourceCode/BE/services/telemetry.py](../../../sourceCode/BE/services/telemetry.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/services/inference_queue.py`, `sourceCode/BE/database.py`, `sourceCode/BE/models.py`
- **Được import bởi (tự động dò):** `sourceCode/BE/main.py`, `sourceCode/BE/services/nlu.py`, `sourceCode/BE/services/search_engine.py`, `sourceCode/BE/tests/test_p2_ai.py`

<a id="sourcecode-be-services-telemetry-py-record_latency_ms"></a>
<!-- def: sourceCode/BE/services/telemetry.py::record_latency_ms -->
### `record_latency_ms`

`def record_latency_ms(ms: float) -> None`

- **Mục đích.** Lưu một mẫu latency.
- **Input/Output (tự động dò).** Vào: `ms` (`float`). Ra: `None`.
- **Luồng xử lý.** Bỏ giá trị âm/vô hạn; deque 500 mẫu dưới lock.
- **Kiến thức cần học.** Ring buffer.
- **Lỗi thường gặp.** Mất khi restart.
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_p2_ai.py::test_telemetry_sample_and_collector`
- **Vị trí.** [sourceCode/BE/services/telemetry.py:25](../../../sourceCode/BE/services/telemetry.py#L25)

<a id="sourcecode-be-services-telemetry-py-_percentile"></a>
<!-- def: sourceCode/BE/services/telemetry.py::_percentile -->
### `_percentile`

`def _percentile(values: list[float], pct: float) -> float`

- **Mục đích.** Percentile kiểu nearest-rank.
- **Input/Output (tự động dò).** Vào: `values` (`list[float]`), `pct` (`float`). Ra: `float`.
- **Luồng xử lý.** Sắp xếp, kẹp pct, lấy chỉ số làm tròn.
- **Kiến thức cần học.** p50/p95.
- **Lỗi thường gặp.** Ít mẫu thì p95 không đáng tin.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/telemetry.py:34](../../../sourceCode/BE/services/telemetry.py#L34)

<a id="sourcecode-be-services-telemetry-py-_gpu_memory_mb"></a>
<!-- def: sourceCode/BE/services/telemetry.py::_gpu_memory_mb -->
### `_gpu_memory_mb`

`def _gpu_memory_mb() -> tuple[float, float] | None`

- **Mục đích.** Đọc VRAM qua `nvidia-smi`.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `tuple[float, float] | None`.
- **Luồng xử lý.** Không có tool thì `None`; timeout 2 s; chỉ lấy GPU đầu.
- **Kiến thức cần học.** `subprocess.run` an toàn (list args).
- **Lỗi thường gặp.** Backend trong container không GPU sẽ không có số VRAM dù vLLM chạy ở máy khác.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/telemetry.py:43](../../../sourceCode/BE/services/telemetry.py#L43)

<a id="sourcecode-be-services-telemetry-py-collect_sample"></a>
<!-- def: sourceCode/BE/services/telemetry.py::collect_sample -->
### `collect_sample`

`def collect_sample() -> list[tuple[str, float, dict | None]]`

- **Mục đích.** Thu một loạt metric tức thời.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `list[tuple[str, float, dict | None]]`.
- **Luồng xử lý.** queue_depth; RAM nếu có psutil; VRAM; percentile latency.
- **Kiến thức cần học.** Metric tuỳ chọn.
- **Lỗi thường gặp.** Dashboard phải chịu được thiếu metric.
- **Gọi tới trong repo (tự động dò theo tên).** `_gpu_memory_mb`, `_percentile`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_p2_ai.py::test_telemetry_sample_and_collector`
- **Vị trí.** [sourceCode/BE/services/telemetry.py:60](../../../sourceCode/BE/services/telemetry.py#L60)

<a id="sourcecode-be-services-telemetry-py-write_sample_to_db"></a>
<!-- def: sourceCode/BE/services/telemetry.py::write_sample_to_db -->
### `write_sample_to_db`

`def write_sample_to_db() -> int`

- **Mục đích.** Ghi mẫu vào DB.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `int`.
- **Luồng xử lý.** Session riêng, `add_all`, commit; trả số dòng.
- **Kiến thức cần học.** Batch insert.
- **Lỗi thường gặp.** DB chết: lỗi được `_loop` bắt.
- **Gọi tới trong repo (tự động dò theo tên).** `collect_sample`, `TelemetryMetricLog`, `commit`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/telemetry.py:84](../../../sourceCode/BE/services/telemetry.py#L84)

<a id="sourcecode-be-services-telemetry-py-telemetrycollector"></a>
<!-- def: sourceCode/BE/services/telemetry.py::TelemetryCollector -->
### `TelemetryCollector`

`class TelemetryCollector`

- **Mục đích.** Thread nền lấy mẫu định kỳ.
- **Input/Output (tự động dò).** Method: `__init__`, `start`, `stop`, `_loop`.
- **Luồng xử lý.** `start/stop` idempotent.
- **Kiến thức cần học.** Vòng đời thread gắn lifespan.
- **Lỗi thường gặp.** Nhiều worker thì ghi trùng.
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_p2_ai.py::test_telemetry_sample_and_collector`
- **Vị trí.** [sourceCode/BE/services/telemetry.py:96](../../../sourceCode/BE/services/telemetry.py#L96)

<a id="sourcecode-be-services-telemetry-py-telemetrycollector-__init__"></a>
<!-- def: sourceCode/BE/services/telemetry.py::TelemetryCollector.__init__ -->
### `TelemetryCollector.__init__`

`def __init__(self, interval_seconds: float, writer: Callable[[], int]=write_sample_to_db) -> None`

- **Mục đích.** Khởi tạo.
- **Input/Output (tự động dò).** Vào: `interval_seconds` (`float`), `writer` (`Callable[[], int]`). Ra: `None`.
- **Luồng xử lý.** Chu kỳ không hợp lệ thành 0 (tắt); nhận `writer` để test.
- **Kiến thức cần học.** Dependency injection.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `Event`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/telemetry.py:99](../../../sourceCode/BE/services/telemetry.py#L99)

<a id="sourcecode-be-services-telemetry-py-telemetrycollector-start"></a>
<!-- def: sourceCode/BE/services/telemetry.py::TelemetryCollector.start -->
### `TelemetryCollector.start`

`def start(self) -> None`

- **Mục đích.** Bật thread.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `None`.
- **Luồng xử lý.** Bỏ qua nếu tắt hoặc đang chạy.
- **Kiến thức cần học.** `threading.Thread(daemon=True)`.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `clear`
- **Test liên quan (tự động dò, 7).** `sourceCode/BE/tests/test_p2_ai.py::test_resolve_ordinal_dates`, `sourceCode/BE/tests/test_p2_ai.py::test_resolve_dates`, `sourceCode/BE/tests/test_p2_ai.py::test_resolve_default_and_vague`, `sourceCode/BE/tests/test_p2_ai.py::test_resolve_today_weekday_flagged`, `sourceCode/BE/tests/test_p2_ai.py::test_broker_is_fifo_and_serial`, `sourceCode/BE/tests/test_p2_ai.py::test_broker_wait_timeout_and_records` …
- **Vị trí.** [sourceCode/BE/services/telemetry.py:105](../../../sourceCode/BE/services/telemetry.py#L105)

<a id="sourcecode-be-services-telemetry-py-telemetrycollector-stop"></a>
<!-- def: sourceCode/BE/services/telemetry.py::TelemetryCollector.stop -->
### `TelemetryCollector.stop`

`def stop(self) -> None`

- **Mục đích.** Dừng.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `None`.
- **Luồng xử lý.** `set` event, `join` 2 s.
- **Kiến thức cần học.** Shutdown mềm.
- **Lỗi thường gặp.** Writer treo lâu hơn 2 s thì thread bị bỏ lại.
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_p2_ai.py::test_telemetry_sample_and_collector`
- **Vị trí.** [sourceCode/BE/services/telemetry.py:112](../../../sourceCode/BE/services/telemetry.py#L112)

<a id="sourcecode-be-services-telemetry-py-telemetrycollector-_loop"></a>
<!-- def: sourceCode/BE/services/telemetry.py::TelemetryCollector._loop -->
### `TelemetryCollector._loop`

`def _loop(self) -> None`

- **Mục đích.** Vòng lấy mẫu.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `None`.
- **Luồng xử lý.** Gọi writer, nuốt và log lỗi, `wait(interval)`.
- **Kiến thức cần học.** Chờ có thể ngắt.
- **Lỗi thường gặp.** Dùng `time.sleep` sẽ không dừng ngay.
- **Gọi tới trong repo (tự động dò theo tên).** `wait`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/telemetry.py:117](../../../sourceCode/BE/services/telemetry.py#L117)

<a id="sourcecode-be-services-telemetry-py-_read_interval_seconds"></a>
<!-- def: sourceCode/BE/services/telemetry.py::_read_interval_seconds -->
### `_read_interval_seconds`

`def _read_interval_seconds() -> float`

- **Mục đích.** Đọc chu kỳ từ env.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `float`.
- **Luồng xử lý.** Sai/không hữu hạn thì 0.
- **Kiến thức cần học.** Cấu hình an toàn.
- **Lỗi thường gặp.** Quên đặt biến nên bảng metric trống.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/telemetry.py:126](../../../sourceCode/BE/services/telemetry.py#L126)
