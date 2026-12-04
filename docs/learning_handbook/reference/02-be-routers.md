# Backend: routers (HTTP API)

[Về mục lục](../README.md) · [Bảng đối chiếu](../90-doi-chieu.md)

> Phần ghi **(tự động dò)** do script sinh từ mã bằng `ast`; phần còn lại viết tay sau khi đọc mã. Sinh lại: `python docs/learning_handbook/tools/build.py`.

## Mục lục trang

- [`sourceCode/BE/routers/__init__.py`](#sourcecode-be-routers-__init__-py)
- [`sourceCode/BE/routers/assistant.py`](#sourcecode-be-routers-assistant-py) (8 định nghĩa)
- [`sourceCode/BE/routers/auth.py`](#sourcecode-be-routers-auth-py) (23 định nghĩa)
- [`sourceCode/BE/routers/events.py`](#sourcecode-be-routers-events-py) (19 định nghĩa)
- [`sourceCode/BE/routers/ingestion.py`](#sourcecode-be-routers-ingestion-py) (25 định nghĩa)
- [`sourceCode/BE/routers/oauth.py`](#sourcecode-be-routers-oauth-py) (10 định nghĩa)
- [`sourceCode/BE/routers/proposals.py`](#sourcecode-be-routers-proposals-py) (19 định nghĩa)
- [`sourceCode/BE/routers/reminders.py`](#sourcecode-be-routers-reminders-py) (16 định nghĩa)
- [`sourceCode/BE/routers/search.py`](#sourcecode-be-routers-search-py) (14 định nghĩa)
- [`sourceCode/BE/routers/tasks.py`](#sourcecode-be-routers-tasks-py) (14 định nghĩa)

<a id="sourcecode-be-routers-__init__-py"></a>
<!-- file: sourceCode/BE/routers/__init__.py -->
## `sourceCode/BE/routers/__init__.py`

Đánh dấu thư mục `routers` là package Python; chỉ chứa comment. **Kiến thức:** package và import tuyệt đối khi chạy từ `sourceCode/BE`.

- **File:** [sourceCode/BE/routers/__init__.py](../../../sourceCode/BE/routers/__init__.py)

<a id="sourcecode-be-routers-assistant-py"></a>
<!-- file: sourceCode/BE/routers/assistant.py -->
## `sourceCode/BE/routers/assistant.py`

**Vai trò.** `/api/v1/assistant`: cửa vào hội thoại xếp lịch (`/understand`), reset ngữ cảnh, và đánh chỉ mục file cá nhân (`/index-file`). PIC: khoi.

**Phụ thuộc:** `services.nlu`, `services.proposals`, `services.temporal`, `services.search_engine.find_user_free_slots`, `services.validator`, `services.rag`, `routers.proposals`. **Client:** `FE/chat_screen.py` qua `FE/api_client.py`.

**Luồng tổng:** prompt -> khôi phục ngữ cảnh làm rõ (TTL 10 phút) -> phát hiện hủy/chủ đề mới -> NLU (LLM hoặc luật) -> quyết định: tạo proposal / hỏi lại / fallback chọn tay / chuyển tab Search.

**Kiến thức:** hội thoại nhiều lượt trên server stateless, slot filling, heuristic bằng regex, graceful degradation, `run_in_threadpool` để không chặn event loop, upload multipart.

**Test:** `sourceCode/BE/tests/test_assistant_reminders_api.py`, `test_ai_endpoints_audit.py`, `test_p2_ai.py`, `tests/test_ai_layer.py`.

- **File:** [sourceCode/BE/routers/assistant.py](../../../sourceCode/BE/routers/assistant.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/routers/proposals.py`, `sourceCode/BE/services/proposals.py`, `sourceCode/BE/services/rag.py`, `sourceCode/BE/services/nlu.py`, `sourceCode/BE/services/search_engine.py`, `sourceCode/BE/services/security.py`, `sourceCode/BE/services/temporal.py`, `sourceCode/BE/services/validator.py`
- **Được import bởi (tự động dò):** `sourceCode/BE/main.py`, `sourceCode/BE/tests/test_events_and_search_coverage.py`, `tests/test_priority1_fixes.py`

<a id="sourcecode-be-routers-assistant-py-understandrequest"></a>
<!-- def: sourceCode/BE/routers/assistant.py::UnderstandRequest -->
### `UnderstandRequest`

`class UnderstandRequest(BaseModel)`

- **Mục đích.** Body `/understand`.
- **Input/Output (tự động dò).** Trường: `prompt: str`, `reschedule_proposal_id: int | None`, `reset_context: bool`.
- **Luồng xử lý.** `prompt` 1..2000 ký tự, `reschedule_proposal_id` (khi bấm Reschedule), `reset_context` (khi mở chat mới).
- **Kiến thức cần học.** Giới hạn input cho LLM.
- **Lỗi thường gặp.** Không gửi `reset_context` khi đổi thread làm ngữ cảnh cũ lẫn sang.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/assistant.py:37](../../../sourceCode/BE/routers/assistant.py#L37)

<a id="sourcecode-be-routers-assistant-py-fallbackslotout"></a>
<!-- def: sourceCode/BE/routers/assistant.py::FallbackSlotOut -->
### `FallbackSlotOut`

`class FallbackSlotOut(BaseModel)`

- **Mục đích.** Khung giờ gợi ý để chọn tay.
- **Input/Output (tự động dò).** Trường: `start_time: str`, `end_time: str`, `duration_minutes: int`.
- **Luồng xử lý.** Giờ ISO và thời lượng.
- **Kiến thức cần học.** DTO.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/assistant.py:43](../../../sourceCode/BE/routers/assistant.py#L43)

<a id="sourcecode-be-routers-assistant-py-_slice_fallback_slots"></a>
<!-- def: sourceCode/BE/routers/assistant.py::_slice_fallback_slots -->
### `_slice_fallback_slots`

`def _slice_fallback_slots(raw_slots, duration_minutes: int, requested_start: str | None=None, requested_end: str | None=None, limit: int=20) -> list[FallbackSlotOut]`

- **Mục đích.** Cắt khoảng trống dài thành khối đúng thời lượng.
- **Input/Output (tự động dò).** Vào: `raw_slots`, `duration_minutes` (`int`), `requested_start` (`str | None`), `requested_end` (`str | None`), `limit` (`int`). Ra: `list[FallbackSlotOut]`.
- **Luồng xử lý.** Nếu người dùng nêu khoảng giờ: giao khoảng trống với khung giờ đó (căn lưới 15 phút, hỗ trợ qua đêm); không ra kết quả thì cắt trên toàn khoảng trống; tối đa `limit`.
- **Kiến thức cần học.** Giao khoảng (interval intersection), lưới thời gian.
- **Lỗi thường gặp.** Chuỗi giờ sai định dạng rơi về nhánh toàn khoảng trống, người dùng thấy giờ ngoài yêu cầu.
- **Gọi tới trong repo (tự động dò theo tên).** `from_db_to_vn`, `FallbackSlotOut`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/assistant.py:49](../../../sourceCode/BE/routers/assistant.py#L49)

<a id="sourcecode-be-routers-assistant-py-_describe_clashes"></a>
<!-- def: sourceCode/BE/routers/assistant.py::_describe_clashes -->
### `_describe_clashes`

`def _describe_clashes(db: Session, owner_id: int, nlu: NluResult, now: datetime) -> str`

- **Mục đích.** Tạo câu liệt kê sự kiện đang chiếm khung giờ được yêu cầu.
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `owner_id` (`int`), `nlu` (`NluResult`), `now` (`datetime`). Ra: `str`.
- **Luồng xử lý.** Chỉ chạy khi có `requested_start/end`; duyệt tối đa 14 ngày, bỏ khung đã qua; `find_conflicting_events`; nêu tối đa 3 tên.
- **Kiến thức cần học.** Giải thích được (explainability) cho kết quả âm.
- **Lỗi thường gặp.** Trả chuỗi rỗng khi lý do thật là giờ ngủ chứ không phải trùng sự kiện.
- **Gọi tới trong repo (tự động dò theo tên).** `TimeSlot`, `find_conflicting_events`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/assistant.py:110](../../../sourceCode/BE/routers/assistant.py#L110)

<a id="sourcecode-be-routers-assistant-py-understandresponse"></a>
<!-- def: sourceCode/BE/routers/assistant.py::UnderstandResponse -->
### `UnderstandResponse`

`class UnderstandResponse(BaseModel)`

- **Mục đích.** Kết quả `/understand`.
- **Input/Output (tự động dò).** Trường: `nlu: NluResult`, `abandoned_proposals: int`, `message: str | None`, `proposal: ProposalOut | None`, `available_slots: list[FallbackSlotOut]`, `redirect_target: str | None`, `redirect_button_label: str | None`.
- **Luồng xử lý.** `nlu`, `abandoned_proposals`, `message`, `proposal`, `available_slots`, `redirect_target`, `redirect_button_label`.
- **Kiến thức cần học.** Server-driven UI metadata.
- **Lỗi thường gặp.** FE chỉ đọc `message` bỏ qua `available_slots`.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/assistant.py:139](../../../sourceCode/BE/routers/assistant.py#L139)

<a id="sourcecode-be-routers-assistant-py-understand"></a>
<!-- def: sourceCode/BE/routers/assistant.py::understand -->
### `understand`

`def understand(body: UnderstandRequest, db: Session=Depends(get_db), current_user: User=Depends(get_current_user)) -> UnderstandResponse`

- **Mục đích.** `POST /understand`: điều phối toàn bộ một lượt hội thoại.
- **Route (tự động dò).** `POST /api/v1/assistant/understand`
- **Input/Output (tự động dò).** Vào: `body` (`UnderstandRequest`), `db` (`Session`), `current_user` (`User`). Ra: `UnderstandResponse`.
- **Luồng xử lý.** (1) nạp `PendingClarification` (quá 10 phút thì xóa); (2) xử lý `reset_context`, lệnh hủy, chủ đề mới bằng regex; (3) reschedule: kiểm proposal còn PROPOSED (404/409); (4) nếu đang chờ làm rõ: ghép prompt gốc + câu trả lời, gọi NLU rồi vá các trường còn thiếu từ ngữ cảnh; ngược lại là chủ đề mới và `abandon_pending_proposals`; (5) chat này không xóa/dời sự kiện có sẵn -> hướng sang Search/Calendar; (6) lưu hoặc xóa ngữ cảnh làm rõ; (7) với reschedule mơ hồ thì suy intent và cửa sổ ngày; (8) fallback: tính `available_slots`; đủ thông tin thì `create_proposal`, đánh dấu parent `RESCHEDULED`; (9) commit; câu hỏi tra cứu thì trả `redirect_target=search_home`.
- **Kiến thức cần học.** State machine hội thoại; thứ tự ưu tiên giữa luật và kết quả LLM; một commit cuối đảm bảo nhất quán; `db.get` theo khóa chính.
- **Lỗi thường gặp.** Đây là hàm dài nhất và dễ hồi quy nhất: sửa một regex có thể gây vòng lặp hỏi lại (xem `QA  docs/repro_clarification_deadlock.py`). Hàm đồng bộ gọi LLM nên chiếm một thread của threadpool trong lúc chờ.
- **Gọi tới trong repo (tự động dò theo tên).** `get_proposal`, `understand_prompt`, `abandon_pending_proposals`, `NluResult`, `_has_scheduling_verb`, `PendingClarification`, `resolve_date_hint`, `find_user_free_slots`, `_slice_fallback_slots`, `create_proposal`, `_describe_clashes`, `proposal_out`, `commit`, `UnderstandResponse`
- **Ném lỗi (tự động dò).** `HTTPException(409, f'proposal is already {parent.status.value}')`; `HTTPException(exc.status_code, exc.detail)`
- **Test liên quan (tự động dò, 48).** `sourceCode/BE/tests/test_ai_endpoints_audit.py::test_feature2_tc01_to_tc11_and_edge_cases_invoke_llm_and_write_audit_log`, `sourceCode/BE/tests/test_ai_endpoints_audit.py::test_feature2_tc12_llm_down_logs_fallback_and_returns_slots`, `sourceCode/BE/tests/test_assistant_reminders_api.py::test_understand_requires_auth`, `sourceCode/BE/tests/test_assistant_reminders_api.py::test_understand_falls_back_logs_and_abandons`, `sourceCode/BE/tests/test_assistant_reminders_api.py::test_reschedule_prompt_does_not_abandon`, `sourceCode/BE/tests/test_assistant_reminders_api.py::test_reschedule_of_an_unknown_or_foreign_proposal_is_404` …
- **Vị trí.** [sourceCode/BE/routers/assistant.py:152](../../../sourceCode/BE/routers/assistant.py#L152)

<a id="sourcecode-be-routers-assistant-py-reset_assistant_context"></a>
<!-- def: sourceCode/BE/routers/assistant.py::reset_assistant_context -->
### `reset_assistant_context`

`def reset_assistant_context(db: Session=Depends(get_db), current_user: User=Depends(get_current_user)) -> dict[str, int | str]`

- **Mục đích.** `POST /reset` khi mở chat mới.
- **Route (tự động dò).** `POST /api/v1/assistant/reset`
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `current_user` (`User`). Ra: `dict[str, int | str]`.
- **Luồng xử lý.** Xóa ngữ cảnh làm rõ, abandon proposal chờ, commit.
- **Kiến thức cần học.** Idempotent reset.
- **Lỗi thường gặp.** FE không refresh khối SUGGESTED sau đó.
- **Gọi tới trong repo (tự động dò theo tên).** `abandon_pending_proposals`, `commit`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_assistant_reset_wide_window_english_dates_and_normalizer`
- **Vị trí.** [sourceCode/BE/routers/assistant.py:527](../../../sourceCode/BE/routers/assistant.py#L527)

<a id="sourcecode-be-routers-assistant-py-index_file"></a>
<!-- def: sourceCode/BE/routers/assistant.py::index_file -->
### `index_file`

`async def index_file(file: UploadFile=File(...), current_user: User=Depends(get_current_user)) -> dict[str, int | str]`

- **Mục đích.** `POST /index-file`: đưa file của user vào vector index riêng.
- **Route (tự động dò).** `POST /api/v1/assistant/index-file`
- **Input/Output (tự động dò).** Vào: `file` (`UploadFile`), `current_user` (`User`). Ra: `dict[str, int | str]`.
- **Luồng xử lý.** Đọc tối đa 10 MB + 1 byte để phát hiện quá cỡ (413); chạy `rag.ingest_file` trong threadpool; `ValueError` thành 422.
- **Kiến thức cần học.** Giới hạn upload, CPU-bound trong async, cô lập dữ liệu theo user.
- **Lỗi thường gặp.** Không đọc giới hạn trước khi `read` làm tràn RAM; re-upload cùng tên là thay thế.
- **Ném lỗi (tự động dò).** `HTTPException(422, str(exc))`; `HTTPException(413, 'file too large (max 10 MB)')`
- **Test liên quan (tự động dò, 4).** `tests/test_ai_layer.py::test_AI16_rag_index_is_per_user_and_encrypted_on_disk`, `tests/test_e2e_student_journeys.py::test_E2E19_index_csv_file_returns_chunk_count`, `tests/test_e2e_student_journeys.py::test_E2E20_index_empty_file_returns_422`, `tests/test_security_matrix.py::test_SEC35_rag_index_per_user`
- **Vị trí.** [sourceCode/BE/routers/assistant.py:544](../../../sourceCode/BE/routers/assistant.py#L544)

<a id="sourcecode-be-routers-auth-py"></a>
<!-- file: sourceCode/BE/routers/auth.py -->
## `sourceCode/BE/routers/auth.py`

**Vai trò.** API `/api/v1/auth`: đăng ký, đăng nhập (có khóa tạm), refresh, logout, đổi mật khẩu, đổi username, xóa tài khoản. PIC: khoi.

**Phụ thuộc:** `services.security`, `services.rag`, `services.ai_logging.scrub_user_ai_logs`, `routers.reminders.scrub_user_reminder_audit`, `models`. **Client:** `sourceCode/FE/api_client.py` và `auth_screen.py`.

**Biến môi trường:** `LOGIN_MAX_ATTEMPTS`, `LOGIN_WINDOW_SECONDS`, `LOGIN_LOCKOUT_SECONDS`.

**Thử nhanh (PowerShell):** `Invoke-RestMethod -Method Post http://127.0.0.1:8000/api/v1/auth/register -ContentType application/json -Body (@{username='demo_user';password='<mat-khau-thu>';display_name='Demo'}|ConvertTo-Json)`.

**Kiến thức:** REST, Pydantic v2 `Field`/`field_validator`, 201/401/409/422/429, rate limiting, user enumeration, transaction, hard delete và quyền xóa dữ liệu.

- **File:** [sourceCode/BE/routers/auth.py](../../../sourceCode/BE/routers/auth.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/services/rag.py`, `sourceCode/BE/services/ai_logging.py`, `sourceCode/BE/routers/reminders.py`, `sourceCode/BE/services/security.py`
- **Được import bởi (tự động dò):** `sourceCode/BE/main.py`, `sourceCode/BE/tests/test_audit_fixes.py`, `sourceCode/BE/tests/test_auth.py`

<a id="sourcecode-be-routers-auth-py-reset_login_rate_limiter"></a>
<!-- def: sourceCode/BE/routers/auth.py::reset_login_rate_limiter -->
### `reset_login_rate_limiter`

`def reset_login_rate_limiter() -> None`

- **Mục đích.** Xóa bộ đếm đăng nhập sai (cho test).
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `None`.
- **Luồng xử lý.** Clear hai dict dưới `_LOGIN_LOCK`.
- **Kiến thức cần học.** Global state trong test.
- **Lỗi thường gặp.** Quên gọi giữa các test gây 429 ngẫu nhiên.
- **Gọi tới trong repo (tự động dò theo tên).** `clear`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_auth.py::test_security_password_policy_lockout_refresh_logout_and_change_password`
- **Vị trí.** [sourceCode/BE/routers/auth.py:60](../../../sourceCode/BE/routers/auth.py#L60)

<a id="sourcecode-be-routers-auth-py-_login_rate_limit_config"></a>
<!-- def: sourceCode/BE/routers/auth.py::_login_rate_limit_config -->
### `_login_rate_limit_config`

`def _login_rate_limit_config() -> tuple[int, float, float]`

- **Mục đích.** Đọc cấu hình khóa đăng nhập mỗi lần gọi.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `tuple[int, float, float]`.
- **Luồng xử lý.** Trả `(max_attempts>=1, window>=1s, lockout>=1s)` từ biến môi trường, mặc định 5/300/300.
- **Kiến thức cần học.** Cấu hình 12-factor, kẹp giá trị.
- **Lỗi thường gặp.** Giá trị không phải số làm `ValueError` và login trả 500.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/auth.py:67](../../../sourceCode/BE/routers/auth.py#L67)

<a id="sourcecode-be-routers-auth-py-_validate_password_strength"></a>
<!-- def: sourceCode/BE/routers/auth.py::_validate_password_strength -->
### `_validate_password_strength`

`def _validate_password_strength(password: str, username: str | None=None) -> str`

- **Mục đích.** Chính sách mật khẩu.
- **Input/Output (tự động dò).** Vào: `password` (`str`), `username` (`str | None`). Ra: `str`.
- **Luồng xử lý.** >= 8 ký tự, <= 72 byte, không thuộc danh sách phổ biến, >= 3 ký tự khác nhau, khác username, >= 2 loại ký tự.
- **Kiến thức cần học.** Chính sách mật khẩu, UTF-8.
- **Lỗi thường gặp.** Ký tự có dấu không được tính vào lớp a-z/A-Z vì so theo khoảng ASCII.
- **Ném lỗi (tự động dò).** `ValueError('Password must combine at least two character types (lette…`; `ValueError('Password must not be the same as the username.')`; `ValueError('Password is too repetitive; please use more distinct char…`; `ValueError('Password is too common; please choose a stronger password…`; `ValueError(f'Password must not exceed {MAX_BCRYPT_PASSWORD_BYTES} UTF…`; `ValueError('Password must be at least 8 characters long.')`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/auth.py:74](../../../sourceCode/BE/routers/auth.py#L74)

<a id="sourcecode-be-routers-auth-py-registerrequest"></a>
<!-- def: sourceCode/BE/routers/auth.py::RegisterRequest -->
### `RegisterRequest`

`class RegisterRequest(BaseModel)`

- **Mục đích.** Schema body đăng ký.
- **Input/Output (tự động dò).** Trường: `username: str`, `password: str`, `display_name: str`, `study_program: StudyProgram`. Method: `_check_password`.
- **Luồng xử lý.** `username` 3-255, `password` 8-128, `display_name` 1-100, `study_program` mặc định CLC.
- **Kiến thức cần học.** Pydantic model là hợp đồng API.
- **Lỗi thường gặp.** Username không được strip/chuẩn hóa chữ hoa thường trong schema.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/auth.py:98](../../../sourceCode/BE/routers/auth.py#L98)

<a id="sourcecode-be-routers-auth-py-registerrequest-_check_password"></a>
<!-- def: sourceCode/BE/routers/auth.py::RegisterRequest._check_password -->
### `RegisterRequest._check_password`

`def _check_password(cls, value: str) -> str`

- **Mục đích.** Validator trường `password`.
- **Input/Output (tự động dò).** Vào: `value` (`str`). Ra: `str`.
- **Luồng xử lý.** Gọi `_validate_password_strength`; `ValueError` thành 422.
- **Kiến thức cần học.** `@field_validator` + `@classmethod`.
- **Lỗi thường gặp.** Quên `return value`.
- **Gọi tới trong repo (tự động dò theo tên).** `_validate_password_strength`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/auth.py:106](../../../sourceCode/BE/routers/auth.py#L106)

<a id="sourcecode-be-routers-auth-py-registerresponse"></a>
<!-- def: sourceCode/BE/routers/auth.py::RegisterResponse -->
### `RegisterResponse`

`class RegisterResponse(BaseModel)`

- **Mục đích.** Body trả về khi đăng ký thành công.
- **Input/Output (tự động dò).** Trường: `user_id: int`, `username: str`, `display_name: str`, `access_token: str`, `refresh_token: str | None`, `token_type: str`.
- **Luồng xử lý.** Gồm user và cặp token.
- **Kiến thức cần học.** `response_model` lọc trường thừa.
- **Lỗi thường gặp.** Trả thẳng ORM object có thể lộ trường nhạy cảm.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/auth.py:110](../../../sourceCode/BE/routers/auth.py#L110)

<a id="sourcecode-be-routers-auth-py-loginrequest"></a>
<!-- def: sourceCode/BE/routers/auth.py::LoginRequest -->
### `LoginRequest`

`class LoginRequest(BaseModel)`

- **Mục đích.** Body đăng nhập.
- **Input/Output (tự động dò).** Trường: `username: str`, `password: str`.
- **Luồng xử lý.** Giới hạn độ dài để tránh payload lớn.
- **Kiến thức cần học.** Input validation.
- **Lỗi thường gặp.** Áp chính sách mạnh khi login sẽ khóa tài khoản cũ; ở đây cố ý không áp.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/auth.py:119](../../../sourceCode/BE/routers/auth.py#L119)

<a id="sourcecode-be-routers-auth-py-tokenresponse"></a>
<!-- def: sourceCode/BE/routers/auth.py::TokenResponse -->
### `TokenResponse`

`class TokenResponse(BaseModel)`

- **Mục đích.** Body trả token.
- **Input/Output (tự động dò).** Trường: `access_token: str`, `refresh_token: str | None`, `token_type: str`, `user_id: int`, `username: str | None`, `display_name: str | None`.
- **Luồng xử lý.** `access_token`, `refresh_token`, `user_id`, `username`, `display_name`.
- **Kiến thức cần học.** Chuẩn `token_type: bearer`.
- **Lỗi thường gặp.** Client quên lưu refresh token mới sau rotation.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/auth.py:124](../../../sourceCode/BE/routers/auth.py#L124)

<a id="sourcecode-be-routers-auth-py-refreshtokenrequest"></a>
<!-- def: sourceCode/BE/routers/auth.py::RefreshTokenRequest -->
### `RefreshTokenRequest`

`class RefreshTokenRequest(BaseModel)`

- **Mục đích.** Body `/refresh`.
- **Input/Output (tự động dò).** Trường: `refresh_token: str`.
- **Luồng xử lý.** Một chuỗi token <= 2048.
- **Kiến thức cần học.** Gửi token trong body, không trong URL.
- **Lỗi thường gặp.** Gửi nhầm access token.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/auth.py:133](../../../sourceCode/BE/routers/auth.py#L133)

<a id="sourcecode-be-routers-auth-py-logoutrequest"></a>
<!-- def: sourceCode/BE/routers/auth.py::LogoutRequest -->
### `LogoutRequest`

`class LogoutRequest(BaseModel)`

- **Mục đích.** Body tùy chọn của `/logout`.
- **Input/Output (tự động dò).** Trường: `refresh_token: str | None`.
- **Luồng xử lý.** Có thể kèm refresh token.
- **Kiến thức cần học.** Optional body.
- **Lỗi thường gặp.** Không gửi refresh token thì nó vẫn sống tới khi hết hạn.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/auth.py:137](../../../sourceCode/BE/routers/auth.py#L137)

<a id="sourcecode-be-routers-auth-py-updateusernamerequest"></a>
<!-- def: sourceCode/BE/routers/auth.py::UpdateUsernameRequest -->
### `UpdateUsernameRequest`

`class UpdateUsernameRequest(BaseModel)`

- **Mục đích.** Body đổi username.
- **Input/Output (tự động dò).** Trường: `new_username: str`, `current_password: str`.
- **Luồng xử lý.** Cần `current_password` để xác nhận lại.
- **Kiến thức cần học.** Re-authentication cho thao tác nhạy cảm.
- **Lỗi thường gặp.** Tài khoản chỉ OAuth không có password identity (404).
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/auth.py:141](../../../sourceCode/BE/routers/auth.py#L141)

<a id="sourcecode-be-routers-auth-py-updateusernameresponse"></a>
<!-- def: sourceCode/BE/routers/auth.py::UpdateUsernameResponse -->
### `UpdateUsernameResponse`

`class UpdateUsernameResponse(BaseModel)`

- **Mục đích.** Phản hồi đổi username.
- **Input/Output (tự động dò).** Trường: `user_id: int`, `username: str`, `message: str`.
- **Luồng xử lý.** `user_id`, `username`, `message`.
- **Kiến thức cần học.** Response schema.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/auth.py:146](../../../sourceCode/BE/routers/auth.py#L146)

<a id="sourcecode-be-routers-auth-py-changepasswordrequest"></a>
<!-- def: sourceCode/BE/routers/auth.py::ChangePasswordRequest -->
### `ChangePasswordRequest`

`class ChangePasswordRequest(BaseModel)`

- **Mục đích.** Body đổi mật khẩu.
- **Input/Output (tự động dò).** Trường: `current_password: str`, `new_password: str`. Method: `_check_new_password`.
- **Luồng xử lý.** Mật khẩu cũ + mới.
- **Kiến thức cần học.** Như trên.
- **Lỗi thường gặp.** Mới trùng cũ bị 400.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/auth.py:152](../../../sourceCode/BE/routers/auth.py#L152)

<a id="sourcecode-be-routers-auth-py-changepasswordrequest-_check_new_password"></a>
<!-- def: sourceCode/BE/routers/auth.py::ChangePasswordRequest._check_new_password -->
### `ChangePasswordRequest._check_new_password`

`def _check_new_password(cls, value: str) -> str`

- **Mục đích.** Validator mật khẩu mới.
- **Input/Output (tự động dò).** Vào: `value` (`str`). Ra: `str`.
- **Luồng xử lý.** Gọi hàm kiểm độ mạnh (chưa biết username; router kiểm lại).
- **Kiến thức cần học.** Validation hai tầng.
- **Lỗi thường gặp.** Chỉ dựa vào validator sẽ lọt trường hợp trùng username.
- **Gọi tới trong repo (tự động dò theo tên).** `_validate_password_strength`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/auth.py:158](../../../sourceCode/BE/routers/auth.py#L158)

<a id="sourcecode-be-routers-auth-py-deleteaccountrequest"></a>
<!-- def: sourceCode/BE/routers/auth.py::DeleteAccountRequest -->
### `DeleteAccountRequest`

`class DeleteAccountRequest(BaseModel)`

- **Mục đích.** Body xóa tài khoản.
- **Input/Output (tự động dò).** Trường: `current_password: str | None`, `confirm: bool`.
- **Luồng xử lý.** Mật khẩu, hoặc `confirm=true` cho tài khoản OAuth.
- **Kiến thức cần học.** Xác nhận hành động không đảo ngược.
- **Lỗi thường gặp.** Dùng `DELETE` kèm body: một số HTTP client không gửi body nếu không dùng `request()`.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/auth.py:162](../../../sourceCode/BE/routers/auth.py#L162)

<a id="sourcecode-be-routers-auth-py-deleteaccountresponse"></a>
<!-- def: sourceCode/BE/routers/auth.py::DeleteAccountResponse -->
### `DeleteAccountResponse`

`class DeleteAccountResponse(BaseModel)`

- **Mục đích.** Phản hồi xóa tài khoản.
- **Input/Output (tự động dò).** Trường: `user_id: int`, `status: str`, `message: str`.
- **Luồng xử lý.** `user_id`, `status=deleted`.
- **Kiến thức cần học.** Response schema.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/auth.py:167](../../../sourceCode/BE/routers/auth.py#L167)

<a id="sourcecode-be-routers-auth-py-register_user"></a>
<!-- def: sourceCode/BE/routers/auth.py::register_user -->
### `register_user`

`def register_user(payload: RegisterRequest, db: Session=Depends(get_db)) -> RegisterResponse`

- **Mục đích.** `POST /register`.
- **Route (tự động dò).** `POST /api/v1/auth/register`
- **Input/Output (tự động dò).** Vào: `payload` (`RegisterRequest`), `db` (`Session`). Ra: `RegisterResponse`.
- **Luồng xử lý.** Chặn mật khẩu trùng username (422); kiểm username tồn tại (409); thêm `User`, `flush` lấy id; thêm `AuthIdentity` (bcrypt) và `UserPreference`; commit; phát token (201).
- **Kiến thức cần học.** `flush` khác `commit`; tính nguyên tử của transaction.
- **Lỗi thường gặp.** Hai request cùng username đồng thời: `UNIQUE(provider, provider_user_id)` sẽ ném `IntegrityError` (500) vì chưa bắt.
- **Gọi tới trong repo (tự động dò theo tên).** `User`, `AuthIdentity`, `hash_password`, `UserPreference`, `commit`, `refresh`, `create_access_token`, `create_refresh_token`, `RegisterResponse`
- **Ném lỗi (tự động dò).** `HTTPException(status_code=status.HTTP_409_CONFLICT, detail='username …`; `HTTPException(status_code=_HTTP_422_UNPROCESSABLE, detail='Password m…`
- **Test liên quan (tự động dò, 12).** `sourceCode/BE/tests/test_assistant_reminders_api.py::test_x_process_time_ms_header`, `sourceCode/BE/tests/test_audit_fixes.py::test_a6_a7_a10_auth_422_admin_kb_guard_and_delete_scrub`, `sourceCode/BE/tests/test_auth.py::test_register_login_and_mysql_three_table_atomicity`, `sourceCode/BE/tests/test_auth.py::test_update_username_and_uniqueness`, `sourceCode/BE/tests/test_auth.py::test_security_password_policy_lockout_refresh_logout_and_change_password`, `sourceCode/BE/tests/test_auth.py::test_delete_account_hard_deletes_all_user_data_and_revokes_tokens` …
- **Vị trí.** [sourceCode/BE/routers/auth.py:178](../../../sourceCode/BE/routers/auth.py#L178)

<a id="sourcecode-be-routers-auth-py-login_user"></a>
<!-- def: sourceCode/BE/routers/auth.py::login_user -->
### `login_user`

`def login_user(payload: LoginRequest, request: Request, db: Session=Depends(get_db)) -> TokenResponse`

- **Mục đích.** `POST /login` có chống dò mật khẩu.
- **Route (tự động dò).** `POST /api/v1/auth/login`
- **Input/Output (tự động dò).** Vào: `payload` (`LoginRequest`), `request` (`Request`), `db` (`Session`). Ra: `TokenResponse`.
- **Luồng xử lý.** Khóa theo `username|IP`; đang khóa trả 429 + `Retry-After`; tìm identity; luôn chạy bcrypt (hash giả nếu không có user); sai thì ghi vào cửa sổ trượt, đủ ngưỡng thì khóa; đúng thì xóa bộ đếm và phát token.
- **Kiến thức cần học.** Sliding window rate limit, `time.monotonic`, chống user enumeration theo thời gian.
- **Lỗi thường gặp.** Bộ đếm nằm trong RAM: restart là mất, nhiều worker đếm riêng; sau reverse proxy mọi client có cùng IP.
- **Gọi tới trong repo (tự động dò theo tên).** `_login_rate_limit_config`, `verify_password`, `create_access_token`, `create_refresh_token`, `TokenResponse`
- **Ném lỗi (tự động dò).** `HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='inval…`; `HTTPException(status_code=status.HTTP_429_TOO_MANY_REQUESTS, detail='…`
- **Test liên quan (tự động dò, 7).** `sourceCode/BE/tests/test_auth.py::test_register_login_and_mysql_three_table_atomicity`, `sourceCode/BE/tests/test_auth.py::test_security_password_policy_lockout_refresh_logout_and_change_password`, `tests/test_be_domain_and_auth.py::test_BE16_login_success_and_failures`, `tests/test_be_domain_and_auth.py::test_BE17_login_does_not_reveal_which_field_was_wrong`, `tests/test_e2e_student_journeys.py::test_E2E22_login_wrong_password_returns_401`, `tests/test_oauth_flow.py::test_OA2_09_an_oauth_login_never_takes_over_a_password_account` …
- **Vị trí.** [sourceCode/BE/routers/auth.py:235](../../../sourceCode/BE/routers/auth.py#L235)

<a id="sourcecode-be-routers-auth-py-refresh_session_token"></a>
<!-- def: sourceCode/BE/routers/auth.py::refresh_session_token -->
### `refresh_session_token`

`def refresh_session_token(payload: RefreshTokenRequest, db: Session=Depends(get_db)) -> TokenResponse`

- **Mục đích.** `POST /refresh` đổi cặp token.
- **Route (tự động dò).** `POST /api/v1/auth/refresh`
- **Input/Output (tự động dò).** Vào: `payload` (`RefreshTokenRequest`), `db` (`Session`). Ra: `TokenResponse`.
- **Luồng xử lý.** Decode refresh; kiểm user còn; thu hồi jti cũ; trả cặp mới.
- **Kiến thức cần học.** Rotation.
- **Lỗi thường gặp.** Client gọi refresh song song: lần sau nhận 401.
- **Gọi tới trong repo (tự động dò theo tên).** `decode_refresh_token`, `revoke_token`, `TokenResponse`, `create_access_token`, `create_refresh_token`
- **Ném lỗi (tự động dò).** `HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='user …`
- **Test liên quan (tự động dò, 2).** `sourceCode/BE/tests/test_auth.py::test_security_password_policy_lockout_refresh_logout_and_change_password`, `sourceCode/BE/tests/test_auth.py::test_delete_account_hard_deletes_all_user_data_and_revokes_tokens`
- **Vị trí.** [sourceCode/BE/routers/auth.py:303](../../../sourceCode/BE/routers/auth.py#L303)

<a id="sourcecode-be-routers-auth-py-logout_user"></a>
<!-- def: sourceCode/BE/routers/auth.py::logout_user -->
### `logout_user`

`def logout_user(payload: LogoutRequest | None=None, token: str=Depends(oauth2_scheme), current_user: User=Depends(get_current_user), db: Session=Depends(get_db)) -> dict[str, str]`

- **Mục đích.** `POST /logout`.
- **Route (tự động dò).** `POST /api/v1/auth/logout`
- **Input/Output (tự động dò).** Vào: `payload` (`LogoutRequest | None`), `token` (`str`), `current_user` (`User`), `db` (`Session`). Ra: `dict[str, str]`.
- **Luồng xử lý.** Đọc `user_id` trước (tránh object expire sau commit); thu hồi access jti; nếu có refresh token cùng user thì thu hồi; lỗi refresh bị bỏ qua.
- **Kiến thức cần học.** Idempotent logout; expire-on-commit của SQLAlchemy.
- **Lỗi thường gặp.** Chỉ xóa token phía client mà không gọi API.
- **Gọi tới trong repo (tự động dò theo tên).** `decode_access_token_claims`, `revoke_token`, `decode_refresh_token`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_auth.py::test_security_password_policy_lockout_refresh_logout_and_change_password`
- **Vị trí.** [sourceCode/BE/routers/auth.py:334](../../../sourceCode/BE/routers/auth.py#L334)

<a id="sourcecode-be-routers-auth-py-change_password"></a>
<!-- def: sourceCode/BE/routers/auth.py::change_password -->
### `change_password`

`def change_password(payload: ChangePasswordRequest, db: Session=Depends(get_db), current_user: User=Depends(get_current_user)) -> TokenResponse`

- **Mục đích.** `POST /change-password`.
- **Route (tự động dò).** `POST /api/v1/auth/change-password`
- **Input/Output (tự động dò).** Vào: `payload` (`ChangePasswordRequest`), `db` (`Session`), `current_user` (`User`). Ra: `TokenResponse`.
- **Luồng xử lý.** Cần password identity (404); mật khẩu cũ đúng (401); mới khác cũ (400); kiểm mạnh có username (422); cập nhật hash; commit; thu hồi mọi token; phát cặp mới.
- **Kiến thức cần học.** Session invalidation sau đổi mật khẩu.
- **Lỗi thường gặp.** Client không thay token mới sẽ bị đăng xuất.
- **Gọi tới trong repo (tự động dò theo tên).** `verify_password`, `_validate_password_strength`, `hash_password`, `commit`, `revoke_user_tokens`, `TokenResponse`, `create_access_token`, `create_refresh_token`
- **Ném lỗi (tự động dò).** `HTTPException(status_code=_HTTP_422_UNPROCESSABLE, detail=str(exc))`; `HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='new pa…`; `HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='curre…`; `HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='password…`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_auth.py::test_security_password_policy_lockout_refresh_logout_and_change_password`
- **Vị trí.** [sourceCode/BE/routers/auth.py:355](../../../sourceCode/BE/routers/auth.py#L355)

<a id="sourcecode-be-routers-auth-py-update_username"></a>
<!-- def: sourceCode/BE/routers/auth.py::update_username -->
### `update_username`

`def update_username(payload: UpdateUsernameRequest, db: Session=Depends(get_db), current_user: User=Depends(get_current_user)) -> UpdateUsernameResponse`

- **Mục đích.** `PATCH /username`.
- **Route (tự động dò).** `PATCH /api/v1/auth/username`
- **Input/Output (tự động dò).** Vào: `payload` (`UpdateUsernameRequest`), `db` (`Session`), `current_user` (`User`). Ra: `UpdateUsernameResponse`.
- **Luồng xử lý.** Kiểm mật khẩu; kiểm trùng với user khác (409); cập nhật `provider_user_id`.
- **Kiến thức cần học.** Ràng buộc unique, kiểm trước và vẫn có race.
- **Lỗi thường gặp.** Nhầm với đổi `display_name`.
- **Gọi tới trong repo (tự động dò theo tên).** `verify_password`, `commit`, `refresh`, `UpdateUsernameResponse`
- **Ném lỗi (tự động dò).** `HTTPException(status_code=status.HTTP_409_CONFLICT, detail='username …`; `HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='curre…`; `HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='password…`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_auth.py::test_update_username_and_uniqueness`
- **Vị trí.** [sourceCode/BE/routers/auth.py:401](../../../sourceCode/BE/routers/auth.py#L401)

<a id="sourcecode-be-routers-auth-py-delete_account"></a>
<!-- def: sourceCode/BE/routers/auth.py::delete_account -->
### `delete_account`

`def delete_account(payload: DeleteAccountRequest, db: Session=Depends(get_db), current_user: User=Depends(get_current_user)) -> DeleteAccountResponse`

- **Mục đích.** `DELETE /me` xóa vĩnh viễn tài khoản.
- **Route (tự động dò).** `DELETE /api/v1/auth/me`
- **Input/Output (tự động dò).** Vào: `payload` (`DeleteAccountRequest`), `db` (`Session`), `current_user` (`User`). Ra: `DeleteAccountResponse`.
- **Luồng xử lý.** Xác minh mật khẩu (hoặc `confirm`); xóa lần lượt Reminder, Event, gỡ `parent_id`, Proposal, Task, Course, PendingClarification, UserPreference, AuthIdentity, log AI/queue, User trong một commit; sau đó thu hồi token, xóa vector index cá nhân, scrub log file.
- **Kiến thức cần học.** Thứ tự xóa theo khóa ngoại; xóa dữ liệu ngoài DB (file index, JSONL) không nằm trong transaction.
- **Lỗi thường gặp.** Thêm bảng mới có `owner_id` mà quên thêm vào đây. Xóa index lỗi bị bỏ qua nên cần kiểm tra thủ công.
- **Gọi tới trong repo (tự động dò theo tên).** `verify_password`, `commit`, `revoke_user_tokens`, `VectorIndex`, `clear`, `scrub_user_ai_logs`, `scrub_user_reminder_audit`, `DeleteAccountResponse`
- **Ném lỗi (tự động dò).** `HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='set co…`; `HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='curre…`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/auth.py:454](../../../sourceCode/BE/routers/auth.py#L454)

<a id="sourcecode-be-routers-events-py"></a>
<!-- file: sourceCode/BE/routers/events.py -->
## `sourceCode/BE/routers/events.py`

**Vai trò.** `/api/v1/events` (tạo thủ công, sửa, soft delete, audit nhắc) và `/api/v1/user/preferences` (đọc/lưu ràng buộc, gồm phân tích câu tiếng Việt/Anh bằng regex). PIC: lam.

**Phụ thuộc:** `database`, `routers.reminders` (`ReminderChange`, `_audit`, `fire_time`), `services.validator` (`find_conflicting_events`, `lock_user_calendar`). **Client:** `FE/api_client.py`, `calendar_screen.py`, `event_modals.py`, `side_bar_menu.py`.

**Quy tắc:** mọi thời gian không có offset được hiểu là +07:00; `DEADLINE` luôn thời lượng 0; sự kiện cứng (CLASS/EXAM) cần `allow_hard_edit` mới đổi giờ; trùng lịch trả 409 trừ khi `allow_conflict`.

**Test:** `sourceCode/BE/tests/test_events_and_search_coverage.py`, `test_assistant_reminders_api.py`, `tests/test_priority2_fixes.py`.

**Kiến thức:** REST PATCH (cập nhật từng phần), khóa lịch chống ghi đè song song (`SELECT ... FOR UPDATE`), savepoint, regex có nhóm và cờ `IGNORECASE`, HTTP header tùy biến.

- **File:** [sourceCode/BE/routers/events.py](../../../sourceCode/BE/routers/events.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/routers/reminders.py`, `sourceCode/BE/services/security.py`, `sourceCode/BE/services/validator.py`
- **Được import bởi (tự động dò):** `sourceCode/BE/main.py`

<a id="sourcecode-be-routers-events-py-createeventrequest"></a>
<!-- def: sourceCode/BE/routers/events.py::CreateEventRequest -->
### `CreateEventRequest`

`class CreateEventRequest(BaseModel)`

- **Mục đích.** Body tạo sự kiện thủ công.
- **Input/Output (tự động dò).** Trường: `title: str`, `kind: EventKind`, `start_time: datetime`, `end_time: datetime`, `room: str | None`, `is_important: bool`, `allow_conflict: bool`, `priority: int | None`, `is_hard: bool | None`, `recurrence_rule: str | None`, `description: str | None`.
- **Luồng xử lý.** `title`, `kind` (mặc định TASK), `start_time`, `end_time`, tùy chọn `room`, `is_important`, `allow_conflict`, `priority`, `is_hard`; có khai báo `recurrence_rule`, `description` nhưng bị từ chối.
- **Kiến thức cần học.** Pydantic `Field` constraints.
- **Lỗi thường gặp.** Gửi `recurrence_rule` tưởng được lặp: nhận 422.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/events.py:23](../../../sourceCode/BE/routers/events.py#L23)

<a id="sourcecode-be-routers-events-py-eventpatchrequest"></a>
<!-- def: sourceCode/BE/routers/events.py::EventPatchRequest -->
### `EventPatchRequest`

`class EventPatchRequest(BaseModel)`

- **Mục đích.** Body sửa một phần.
- **Input/Output (tự động dò).** Trường: `start_time: str | None`, `end_time: str | None`, `is_important: bool | None`, `allow_conflict: bool | None`, `title: str | None`, `room: str | None`, `priority: int | None`, `is_hard: bool | None`, `allow_hard_edit: bool`.
- **Luồng xử lý.** Mọi trường optional; thời gian là chuỗi ISO 8601.
- **Kiến thức cần học.** Ngữ nghĩa PATCH: `None` là "không đổi".
- **Lỗi thường gặp.** Muốn xóa `room` phải gửi chuỗi rỗng, không phải null.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/events.py:37](../../../sourceCode/BE/routers/events.py#L37)

<a id="sourcecode-be-routers-events-py-reminderauditrequest"></a>
<!-- def: sourceCode/BE/routers/events.py::ReminderAuditRequest -->
### `ReminderAuditRequest`

`class ReminderAuditRequest(BaseModel)`

- **Mục đích.** Body ghi nhận máy đã đặt nhắc.
- **Input/Output (tự động dò).** Trường: `offset_minutes: int`, `scheduled_on_device_at: datetime | None`.
- **Luồng xử lý.** `offset_minutes` 0..10080, `scheduled_on_device_at` tùy chọn.
- **Kiến thức cần học.** Giới hạn đầu vào.
- **Lỗi thường gặp.** Offset âm bị 422.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/events.py:49](../../../sourceCode/BE/routers/events.py#L49)

<a id="sourcecode-be-routers-events-py-eventout"></a>
<!-- def: sourceCode/BE/routers/events.py::EventOut -->
### `EventOut`

`class EventOut(BaseModel)`

- **Mục đích.** Hình dạng sự kiện trả cho app.
- **Input/Output (tự động dò).** Trường: `id: int`, `title: str`, `room: str | None`, `kind: str`, `start_time: str`, `end_time: str`, `is_hard: bool`, `is_important: bool`, `priority: int`, `source: str`, `reminder: ReminderChange | None`.
- **Luồng xử lý.** Thời gian là chuỗi `+07:00`; `reminder` chỉ có khi máy cần đặt/chuyển/hủy báo.
- **Kiến thức cần học.** Contract API giữa BE và FE.
- **Lỗi thường gặp.** Đổi tên trường làm vỡ FE.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/events.py:54](../../../sourceCode/BE/routers/events.py#L54)

<a id="sourcecode-be-routers-events-py-_reminder_state"></a>
<!-- def: sourceCode/BE/routers/events.py::_reminder_state -->
### `_reminder_state`

`def _reminder_state(db: Session, owner_id: int, event: Event) -> tuple[int, str] | None`

- **Mục đích.** Chụp trạng thái nhắc `(offset, fire_at)` của sự kiện.
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `owner_id` (`int`), `event` (`Event`). Ra: `tuple[int, str] | None`.
- **Luồng xử lý.** Truy vấn offset theo `event_id` và `owner_id`; tính `fire_time`.
- **Kiến thức cần học.** So trạng thái trước/sau.
- **Lỗi thường gặp.** Quên lọc owner.
- **Gọi tới trong repo (tự động dò theo tên).** `fire_time`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/events.py:68](../../../sourceCode/BE/routers/events.py#L68)

<a id="sourcecode-be-routers-events-py-_reminder_change"></a>
<!-- def: sourceCode/BE/routers/events.py::_reminder_change -->
### `_reminder_change`

`def _reminder_change(event_id: int, before: tuple[int, str] | None, after: tuple[int, str] | None) -> ReminderChange | None`

- **Mục đích.** Sinh chỉ thị cho điện thoại từ chênh lệch trước/sau.
- **Input/Output (tự động dò).** Vào: `event_id` (`int`), `before` (`tuple[int, str] | None`), `after` (`tuple[int, str] | None`). Ra: `ReminderChange | None`.
- **Luồng xử lý.** Giống nhau thì `None`; mất nhắc thì `cancelled`; còn lại `updated` kèm `previous_fire_at`.
- **Kiến thức cần học.** Delta/sync protocol.
- **Lỗi thường gặp.** Client bỏ qua trường này sẽ báo chuông sai giờ.
- **Gọi tới trong repo (tự động dò theo tên).** `ReminderChange`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/events.py:76](../../../sourceCode/BE/routers/events.py#L76)

<a id="sourcecode-be-routers-events-py-_event_out"></a>
<!-- def: sourceCode/BE/routers/events.py::_event_out -->
### `_event_out`

`def _event_out(e: Event) -> EventOut`

- **Mục đích.** Chuyển ORM `Event` sang `EventOut`.
- **Input/Output (tự động dò).** Vào: `e` (`Event`). Ra: `EventOut`.
- **Luồng xử lý.** Đổi giờ UTC sang VN, lấy `.value` của enum.
- **Kiến thức cần học.** Serialization.
- **Lỗi thường gặp.** Gọi trước khi `refresh` có thể thiếu giá trị mặc định từ DB.
- **Gọi tới trong repo (tự động dò theo tên).** `EventOut`, `from_db_to_vn`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/events.py:89](../../../sourceCode/BE/routers/events.py#L89)

<a id="sourcecode-be-routers-events-py-_get_event"></a>
<!-- def: sourceCode/BE/routers/events.py::_get_event -->
### `_get_event`

`def _get_event(db: Session, owner_id: int, event_id: int) -> Event`

- **Mục đích.** Lấy sự kiện còn sống của đúng owner, không có thì 404.
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `owner_id` (`int`), `event_id` (`int`). Ra: `Event`.
- **Luồng xử lý.** `active_events_stmt(owner).where(id)`.
- **Kiến thức cần học.** Anti-IDOR: trả 404 thay vì 403 để không lộ sự tồn tại.
- **Lỗi thường gặp.** Dùng `db.get`.
- **Gọi tới trong repo (tự động dò theo tên).** `active_events_stmt`
- **Ném lỗi (tự động dò).** `HTTPException(status.HTTP_404_NOT_FOUND, 'event not found')`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/events.py:104](../../../sourceCode/BE/routers/events.py#L104)

<a id="sourcecode-be-routers-events-py-_parse_aware_dt"></a>
<!-- def: sourceCode/BE/routers/events.py::_parse_aware_dt -->
### `_parse_aware_dt`

`def _parse_aware_dt(raw: datetime | str) -> datetime`

- **Mục đích.** Đổi chuỗi/datetime thành aware.
- **Input/Output (tự động dò).** Vào: `raw` (`datetime | str`). Ra: `datetime`.
- **Luồng xử lý.** `fromisoformat`; sai thì 422; naive thì gắn `VN_TZ`.
- **Kiến thức cần học.** ISO 8601.
- **Lỗi thường gặp.** Client gửi giờ UTC nhưng thiếu `Z` sẽ bị hiểu là giờ VN.
- **Ném lỗi (tự động dò).** `HTTPException(422, f'invalid datetime: {raw}')`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/events.py:111](../../../sourceCode/BE/routers/events.py#L111)

<a id="sourcecode-be-routers-events-py-create_event"></a>
<!-- def: sourceCode/BE/routers/events.py::create_event -->
### `create_event`

`def create_event(body: CreateEventRequest, db: Session=Depends(get_db), current_user: User=Depends(get_current_user)) -> EventOut`

- **Mục đích.** `POST /api/v1/events`.
- **Route (tự động dò).** `POST /api/v1/events`
- **Input/Output (tự động dò).** Vào: `body` (`CreateEventRequest`), `db` (`Session`), `current_user` (`User`). Ra: `EventOut`.
- **Luồng xử lý.** Strip title; từ chối recurrence/description; parse giờ; khóa lịch user; DEADLINE ép end=start, loại khác phải end>start và kiểm trùng; suy priority (EXAM/DEADLINE=1, CLASS=2, còn lại 3) và `is_hard` (CLASS/EXAM); lưu; nếu quan trọng thì thêm Reminder 30 phút; trả kèm chỉ thị nhắc.
- **Kiến thức cần học.** Check-then-insert phải nằm sau khóa; `flush` để lấy id.
- **Lỗi thường gặp.** Bỏ `lock_user_calendar` làm hai request cùng tạo trùng giờ.
- **Gọi tới trong repo (tự động dò theo tên).** `_parse_aware_dt`, `lock_user_calendar`, `find_conflicting_events`, `TimeSlot`, `Event`, `to_db_utc`, `Reminder`, `commit`, `refresh`, `_event_out`, `_reminder_change`, `_reminder_state`
- **Ném lỗi (tự động dò).** `HTTPException(status.HTTP_409_CONFLICT, f"time slot conflicts with: {…`; `HTTPException(_HTTP_422_UNPROCESSABLE, 'end_time must be strictly aft…`; `HTTPException(_HTTP_422_UNPROCESSABLE, 'recurrence_rule and descripti…`; `HTTPException(_HTTP_422_UNPROCESSABLE, 'title must not be empty')`
- **Test liên quan (tự động dò, 13).** `sourceCode/BE/tests/test_assistant_reminders_api.py::test_events_create_patch_delete_and_audit`, `sourceCode/BE/tests/test_audit_fixes.py::test_a6_a7_a10_auth_422_admin_kb_guard_and_delete_scrub`, `sourceCode/BE/tests/test_audit_fixes.py::test_b1_b2_b3_b4_events_conflicts_atomic_confirm_and_nl_prefs`, `sourceCode/BE/tests/test_audit_fixes.py::test_b5_b6_c1_c2_normalizer_search_rag_and_nlu_budget`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_events_edge_cases_and_preferences_bounds`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_search_events_filters_semantic_and_b16_redirect` …
- **Vị trí.** [sourceCode/BE/routers/events.py:123](../../../sourceCode/BE/routers/events.py#L123)

<a id="sourcecode-be-routers-events-py-patch_event"></a>
<!-- def: sourceCode/BE/routers/events.py::patch_event -->
### `patch_event`

`def patch_event(event_id: int, body: EventPatchRequest, db: Session=Depends(get_db), current_user: User=Depends(get_current_user)) -> EventOut`

- **Mục đích.** `PATCH /api/v1/events/{id}`.
- **Route (tự động dò).** `PATCH /api/v1/events/{event_id}`
- **Input/Output (tự động dò).** Vào: `event_id` (`int`), `body` (`EventPatchRequest`), `db` (`Session`), `current_user` (`User`). Ra: `EventOut`.
- **Luồng xử lý.** Khóa lịch; lấy event; chặn đổi giờ sự kiện cứng; giữ bất biến deadline; kiểm trùng loại trừ chính nó; bật/tắt `is_important` đồng nghĩa tạo/xóa Reminder (savepoint chống trùng); đổi giờ thì reset `scheduled_on_device_at/delivered_at`; cập nhật title/room/priority/is_hard.
- **Kiến thức cần học.** `db.begin_nested()` (SAVEPOINT), exclude self khi kiểm trùng.
- **Lỗi thường gặp.** Gửi `is_hard=false` cùng giờ mới sẽ vượt được chốt sự kiện cứng (theo điều kiện hiện tại).
- **Gọi tới trong repo (tự động dò theo tên).** `lock_user_calendar`, `_get_event`, `_reminder_state`, `to_db_utc`, `_parse_aware_dt`, `find_conflicting_events`, `TimeSlot`, `from_db_to_vn`, `Reminder`, `commit`, `refresh`, `_event_out`, `_reminder_change`
- **Ném lỗi (tự động dò).** `HTTPException(status.HTTP_409_CONFLICT, f"time slot conflicts with: {…`; `HTTPException(status.HTTP_400_BAD_REQUEST, 'end_time must be strictly…`; `HTTPException(status.HTTP_400_BAD_REQUEST, 'cannot edit time of hard …`
- **Test liên quan (tự động dò, 6).** `sourceCode/BE/tests/test_assistant_reminders_api.py::test_events_create_patch_delete_and_audit`, `sourceCode/BE/tests/test_audit_fixes.py::test_b1_b2_b3_b4_events_conflicts_atomic_confirm_and_nl_prefs`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_events_edge_cases_and_preferences_bounds`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_event_patch_atomic_deadline_and_reminder_cleanup`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_event_priority_is_hard_and_allow_hard_edit_contract`, `tests/test_coverage_boost.py::test_events_patch_delete_idor_and_hard_guard`
- **Vị trí.** [sourceCode/BE/routers/events.py:183](../../../sourceCode/BE/routers/events.py#L183)

<a id="sourcecode-be-routers-events-py-delete_event"></a>
<!-- def: sourceCode/BE/routers/events.py::delete_event -->
### `delete_event`

`def delete_event(event_id: int, response: Response, db: Session=Depends(get_db), current_user: User=Depends(get_current_user))`

- **Mục đích.** `DELETE /api/v1/events/{id}` soft delete.
- **Route (tự động dò).** `DELETE /api/v1/events/{event_id}`
- **Input/Output (tự động dò).** Vào: `event_id` (`int`), `response` (`Response`), `db` (`Session`), `current_user` (`User`). Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Đặt `deleted_at` UTC naive; nếu có nhắc trả 2 header `X-Reminder-*` để máy hủy báo.
- **Kiến thức cần học.** 204 không có body nên dùng header.
- **Lỗi thường gặp.** Hàm này không gọi `lock_user_calendar`; client web cần CORS expose header nếu muốn đọc.
- **Gọi tới trong repo (tự động dò theo tên).** `_get_event`, `_reminder_state`, `commit`
- **Test liên quan (tự động dò, 2).** `sourceCode/BE/tests/test_assistant_reminders_api.py::test_events_create_patch_delete_and_audit`, `tests/test_coverage_boost.py::test_events_patch_delete_idor_and_hard_guard`
- **Vị trí.** [sourceCode/BE/routers/events.py:268](../../../sourceCode/BE/routers/events.py#L268)

<a id="sourcecode-be-routers-events-py-reminder_audit"></a>
<!-- def: sourceCode/BE/routers/events.py::reminder_audit -->
### `reminder_audit`

`def reminder_audit(event_id: int, body: ReminderAuditRequest, db: Session=Depends(get_db), current_user: User=Depends(get_current_user))`

- **Mục đích.** `POST /{event_id}/reminder-audit`: máy báo đã đặt nhắc.
- **Route (tự động dò).** `POST /api/v1/events/{event_id}/reminder-audit`
- **Input/Output (tự động dò).** Vào: `event_id` (`int`), `body` (`ReminderAuditRequest`), `db` (`Session`), `current_user` (`User`). Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Đánh dấu sự kiện quan trọng; upsert Reminder (savepoint, xử lý `IntegrityError`); ghi audit; trả `fire_at`.
- **Kiến thức cần học.** Upsert an toàn khi đua.
- **Lỗi thường gặp.** Gọi endpoint này làm đổi `is_important` (tác dụng phụ).
- **Gọi tới trong repo (tự động dò theo tên).** `_get_event`, `to_db_utc`, `_parse_aware_dt`, `Reminder`, `commit`, `refresh`, `_audit`, `from_db_to_vn`
- **Ném lỗi (tự động dò).** `HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, deta…`
- **Test liên quan (tự động dò, 5).** `sourceCode/BE/tests/test_assistant_reminders_api.py::test_events_create_patch_delete_and_audit`, `sourceCode/BE/tests/test_audit_fixes.py::test_a6_a7_a10_auth_422_admin_kb_guard_and_delete_scrub`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_events_edge_cases_and_preferences_bounds`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_event_patch_atomic_deadline_and_reminder_cleanup`, `tests/test_coverage_boost.py::test_events_reminder_audit_and_user_preferences`
- **Vị trí.** [sourceCode/BE/routers/events.py:285](../../../sourceCode/BE/routers/events.py#L285)

<a id="sourcecode-be-routers-events-py-userpreferencespayload"></a>
<!-- def: sourceCode/BE/routers/events.py::UserPreferencesPayload -->
### `UserPreferencesPayload`

`class UserPreferencesPayload(BaseModel)`

- **Mục đích.** Body lưu tùy chọn, chấp nhận nhiều dạng.
- **Input/Output (tự động dò).** Trường: `sleep_schedule: str | None`, `sleep_start: str | None`, `sleep_end: str | None`, `min_break_minutes: int | str | None`, `max_continuous_minutes: int | str | None`, `max_block_minutes: int | str | None`, `natural_language_preference: str | None`, `study_program: StudyProgram | None`.
- **Luồng xử lý.** `sleep_schedule` dạng chuỗi hoặc `sleep_start/end`; số phút có thể là chuỗi; câu tự nhiên; `study_program`.
- **Kiến thức cần học.** Tolerant reader.
- **Lỗi thường gặp.** Giá trị rác bị bỏ qua im lặng.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/events.py:332](../../../sourceCode/BE/routers/events.py#L332)

<a id="sourcecode-be-routers-events-py-_parse_time_str"></a>
<!-- def: sourceCode/BE/routers/events.py::_parse_time_str -->
### `_parse_time_str`

`def _parse_time_str(val: str) -> time | None`

- **Mục đích.** Lấy `HH:MM` đầu tiên trong chuỗi.
- **Input/Output (tự động dò).** Vào: `val` (`str`). Ra: `time | None`.
- **Luồng xử lý.** Regex, kiểm khoảng giờ/phút.
- **Kiến thức cần học.** Regex `\d{1,2}:\d{2}`.
- **Lỗi thường gặp.** "23h30" không khớp.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/events.py:343](../../../sourceCode/BE/routers/events.py#L343)

<a id="sourcecode-be-routers-events-py-_match_to_time"></a>
<!-- def: sourceCode/BE/routers/events.py::_match_to_time -->
### `_match_to_time`

`def _match_to_time(hour_raw: str, min_raw: str | None, meridiem: str | None) -> time | None`

- **Mục đích.** Đổi nhóm regex (giờ, phút, am/pm) thành `time`.
- **Input/Output (tự động dò).** Vào: `hour_raw` (`str`), `min_raw` (`str | None`), `meridiem` (`str | None`). Ra: `time | None`.
- **Luồng xử lý.** Chỉnh 12h/24h; `24:00` thành 23:59; ngoài khoảng trả `None`.
- **Kiến thức cần học.** Quy ước AM/PM.
- **Lỗi thường gặp.** "12am" là 00:00.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/events.py:382](../../../sourceCode/BE/routers/events.py#L382)

<a id="sourcecode-be-routers-events-py-_parse_natural_language_preference"></a>
<!-- def: sourceCode/BE/routers/events.py::_parse_natural_language_preference -->
### `_parse_natural_language_preference`

`def _parse_natural_language_preference(text: str, pref: UserPreference) -> list[str]`

- **Mục đích.** Rút ràng buộc từ câu tiếng Việt/Anh, không dùng LLM.
- **Input/Output (tự động dò).** Vào: `text` (`str`), `pref` (`UserPreference`). Ra: `list[str]`.
- **Luồng xử lý.** Lần lượt khớp 4 regex (giờ ngủ, giờ dậy, nghỉ, khối tối đa), kẹp giá trị, trả danh sách trường đã áp dụng.
- **Kiến thức cần học.** Walrus `:=`, biểu thức chính quy có/không dấu.
- **Lỗi thường gặp.** Mẫu `nghỉ\s*(\d+)\s*...m` rộng, câu khác có thể bị bắt nhầm; Unicode tổ hợp (NFD) không khớp.
- **Gọi tới trong repo (tự động dò theo tên).** `_match_to_time`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/events.py:398](../../../sourceCode/BE/routers/events.py#L398)

<a id="sourcecode-be-routers-events-py-get_user_preferences"></a>
<!-- def: sourceCode/BE/routers/events.py::get_user_preferences -->
### `get_user_preferences`

`def get_user_preferences(db: Session=Depends(get_db), current_user: User=Depends(get_current_user))`

- **Mục đích.** `GET /api/v1/user/preferences`.
- **Route (tự động dò).** `GET /api/v1/user/preferences`
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `current_user` (`User`). Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Chưa có thì tạo mặc định rồi trả.
- **Kiến thức cần học.** Lazy initialization trong GET (có ghi).
- **Lỗi thường gặp.** Không idempotent tuyệt đối khi gọi song song lần đầu.
- **Gọi tới trong repo (tự động dò theo tên).** `UserPreference`, `commit`, `refresh`
- **Test liên quan (tự động dò, 4).** `sourceCode/BE/tests/test_assistant_reminders_api.py::test_user_preferences_get_and_post`, `tests/test_coverage_boost.py::test_events_reminder_audit_and_user_preferences`, `tests/test_security_and_ops.py::test_SO01_logout_stays_in_force_after_a_restart`, `tests/test_security_and_ops.py::test_SO03_a_password_change_invalidates_old_tokens_but_not_the_new_ones`
- **Vị trí.** [sourceCode/BE/routers/events.py:424](../../../sourceCode/BE/routers/events.py#L424)

<a id="sourcecode-be-routers-events-py-save_user_preferences"></a>
<!-- def: sourceCode/BE/routers/events.py::save_user_preferences -->
### `save_user_preferences`

`def save_user_preferences(body: UserPreferencesPayload, db: Session=Depends(get_db), current_user: User=Depends(get_current_user))`

- **Mục đích.** `POST /api/v1/user/preferences`.
- **Route (tự động dò).** `POST /api/v1/user/preferences`
- **Input/Output (tự động dò).** Vào: `body` (`UserPreferencesPayload`), `db` (`Session`), `current_user` (`User`). Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Áp dụng lần lượt các nguồn: program, `sleep_schedule`, `sleep_start/end` (đè), số phút (kẹp), câu tự nhiên (đè cuối); câu không hiểu và không có trường cấu trúc thì 422.
- **Kiến thức cần học.** Thứ tự ưu tiên khi hợp nhất cấu hình.
- **Lỗi thường gặp.** `0` phút trong `max_block_minutes` là falsy nên chuyển sang `max_continuous_minutes`.
- **Gọi tới trong repo (tự động dò theo tên).** `UserPreference`, `_parse_time_str`, `_parse_natural_language_preference`, `commit`, `refresh`
- **Ném lỗi (tự động dò).** `HTTPException(_HTTP_422_UNPROCESSABLE, "Could not interpret natural_l…`
- **Test liên quan (tự động dò, 4).** `sourceCode/BE/tests/test_assistant_reminders_api.py::test_user_preferences_get_and_post`, `sourceCode/BE/tests/test_audit_fixes.py::test_b1_b2_b3_b4_events_conflicts_atomic_confirm_and_nl_prefs`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_events_edge_cases_and_preferences_bounds`, `tests/test_coverage_boost.py::test_events_reminder_audit_and_user_preferences`
- **Vị trí.** [sourceCode/BE/routers/events.py:446](../../../sourceCode/BE/routers/events.py#L446)

<a id="sourcecode-be-routers-ingestion-py"></a>
<!-- file: sourceCode/BE/routers/ingestion.py -->
## `sourceCode/BE/routers/ingestion.py`

**Vai trò.** Pipeline nhập thời khóa biểu 4 bước dạng human-in-the-loop: `parse-preview` -> `resolve-preview` -> `check-conflicts` -> `commit`. PIC chia: lam (bước 1-2), khoi (bước 3-4).

**Phụ thuộc:** `services.parser`, `services.validator`, `services.study_program`, `services.rag`, `routers.reminders`. **Client:** `FE/event_modals.py`, `FE/side_bar_menu.py` qua `FE/api_client.py`.

**Giới hạn:** file 10 MB, text 2 MB, năm 2000-2100, chuỗi ngày <= 731, <= 500 dòng mỗi lần resolve.

**Góc nhìn Data Engineering:** đây là một pipeline ETL thu nhỏ: extract (PDF/OCR/CSV) -> validate và cách ly dòng lỗi (quarantine) -> người dùng sửa -> kiểm xung đột -> load có `import_batch_id` để nạp lại idempotent.

**Thử:** `curl.exe -H "Authorization: Bearer $token" -F "file=@database/user_data/samples/timetable_sample.csv" http://127.0.0.1:8000/api/v1/ingestion/parse-preview`.

**Test:** `tests/test_parser_import.py`, `tests/test_be_ingestion_search.py`, `sourceCode/BE/tests/test_audit_fixes.py`, `sourceCode/BE/tests/ingestion_test.py` (script).

**Kiến thức:** multipart/form-data, Pydantic schema và domain dataclass, mã 413/415/422/503/409, khóa lịch, transaction, CSV quoting.

- **File:** [sourceCode/BE/routers/ingestion.py](../../../sourceCode/BE/routers/ingestion.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/routers/reminders.py`, `sourceCode/BE/services/rag.py`, `sourceCode/BE/services/parser.py`, `sourceCode/BE/services/security.py`, `sourceCode/BE/services/study_program.py`, `sourceCode/BE/services/validator.py`
- **Được import bởi (tự động dò):** `sourceCode/BE/main.py`, `sourceCode/BE/tests/ingestion_test.py`

<a id="sourcecode-be-routers-ingestion-py-parsedcsvrowschema"></a>
<!-- def: sourceCode/BE/routers/ingestion.py::ParsedCsvRowSchema -->
### `ParsedCsvRowSchema`

`class ParsedCsvRowSchema(BaseModel)`

- **Mục đích.** Dạng JSON của một dòng hợp lệ (ngày giờ là chuỗi).
- **Input/Output (tự động dò).** Trường: `line_number: int`, `course_code: str`, `title: str`, `kind: str`, `start_time: str`, `end_time: str`, `first_date: str`, `last_date: str`, `weekday: Optional[str]`, `room: Optional[str]`.
- **Luồng xử lý.** Có giới hạn độ dài từng trường.
- **Kiến thức cần học.** Biên API dùng chuỗi, miền dùng kiểu mạnh.
- **Lỗi thường gặp.** Client sửa dữ liệu rồi gửi lại như "valid": server phải parse lại (`_schema_to_domain`).
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/ingestion.py:76](../../../sourceCode/BE/routers/ingestion.py#L76)

<a id="sourcecode-be-routers-ingestion-py-invalidcsvrowschema"></a>
<!-- def: sourceCode/BE/routers/ingestion.py::InvalidCsvRowSchema -->
### `InvalidCsvRowSchema`

`class InvalidCsvRowSchema(BaseModel)`

- **Mục đích.** Dòng lỗi trả cho UI.
- **Input/Output (tự động dò).** Trường: `line_number: int`, `raw_text: str`, `error_code: str`, `error_message: str`, `prefill: Optional[dict[str, str]]`.
- **Luồng xử lý.** `line_number`, `error_code`, `error_message`, `prefill`.
- **Kiến thức cần học.** Mã lỗi cho máy, thông báo cho người.
- **Lỗi thường gặp.** So khớp theo `error_message` thay vì `error_code`.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/ingestion.py:94](../../../sourceCode/BE/routers/ingestion.py#L94)

<a id="sourcecode-be-routers-ingestion-py-parsepreviewtextrequest"></a>
<!-- def: sourceCode/BE/routers/ingestion.py::ParsePreviewTextRequest -->
### `ParsePreviewTextRequest`

`class ParsePreviewTextRequest(BaseModel)`

- **Mục đích.** Body JSON thay thế cho upload.
- **Input/Output (tự động dò).** Trường: `raw_content: str`, `filename: str`.
- **Luồng xử lý.** `raw_content`, `filename`. Lưu ý: endpoint hiện nhận form field, không dùng class này.
- **Kiến thức cần học.** Nhận biết mã không còn dùng (dead schema), cần xác nhận trước khi xóa.
- **Lỗi thường gặp.** Gửi JSON theo schema này vào `/parse-preview` sẽ bị 422.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/ingestion.py:107](../../../sourceCode/BE/routers/ingestion.py#L107)

<a id="sourcecode-be-routers-ingestion-py-parsepreviewresponse"></a>
<!-- def: sourceCode/BE/routers/ingestion.py::ParsePreviewResponse -->
### `ParsePreviewResponse`

`class ParsePreviewResponse(BaseModel)`

- **Mục đích.** Kết quả xem trước.
- **Input/Output (tự động dò).** Trường: `import_batch_id: str`, `valid_count: int`, `invalid_count: int`, `valid_rows: list[ParsedCsvRowSchema]`, `invalid_rows: list[InvalidCsvRowSchema]`, `warnings: list[str]`.
- **Luồng xử lý.** `import_batch_id`, số lượng, hai danh sách, `warnings` (không chặn lưu).
- **Kiến thức cần học.** Preview trước khi ghi.
- **Lỗi thường gặp.** Làm mất `import_batch_id` giữa các bước.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/ingestion.py:116](../../../sourceCode/BE/routers/ingestion.py#L116)

<a id="sourcecode-be-routers-ingestion-py-correctedrowpayload"></a>
<!-- def: sourceCode/BE/routers/ingestion.py::CorrectedRowPayload -->
### `CorrectedRowPayload`

`class CorrectedRowPayload(BaseModel)`

- **Mục đích.** Dòng người dùng đã sửa, toàn chuỗi để kiểm lại.
- **Input/Output (tự động dò).** Trường: `line_number: int`, `course_code: str`, `title: str`, `kind: str`, `start_time: str`, `end_time: str`, `first_date: str`, `last_date: str`, `weekday: Optional[str]`, `room: Optional[str]`.
- **Luồng xử lý.** `weekday` được phép là danh sách/khoảng như `MON-SAT`.
- **Kiến thức cần học.** Không tin dữ liệu client.
- **Lỗi thường gặp.** Đổi `line_number` làm lệch việc ghép.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/ingestion.py:129](../../../sourceCode/BE/routers/ingestion.py#L129)

<a id="sourcecode-be-routers-ingestion-py-resolvepreviewrequest"></a>
<!-- def: sourceCode/BE/routers/ingestion.py::ResolvePreviewRequest -->
### `ResolvePreviewRequest`

`class ResolvePreviewRequest(BaseModel)`

- **Mục đích.** Body bước 2.
- **Input/Output (tự động dò).** Trường: `import_batch_id: str`, `valid_rows: list[ParsedCsvRowSchema]`, `corrected_rows: list[CorrectedRowPayload]`, `skipped_line_numbers: list[int]`.
- **Luồng xử lý.** Batch id, dòng giữ nguyên, dòng sửa, số dòng bỏ.
- **Kiến thức cần học.** Giới hạn `max_length` cho list chống payload khổng lồ.
- **Lỗi thường gặp.** Gửi một dòng ở cả valid và corrected: bản corrected thắng.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/ingestion.py:148](../../../sourceCode/BE/routers/ingestion.py#L148)

<a id="sourcecode-be-routers-ingestion-py-resolvepreviewresponse"></a>
<!-- def: sourceCode/BE/routers/ingestion.py::ResolvePreviewResponse -->
### `ResolvePreviewResponse`

`class ResolvePreviewResponse(BaseModel)`

- **Mục đích.** Danh sách sạch và CSV chuẩn hóa.
- **Input/Output (tự động dò).** Trường: `import_batch_id: str`, `total_accepted: int`, `all_valid_rows: list[ParsedCsvRowSchema]`, `exported_csv: str`.
- **Luồng xử lý.** `all_valid_rows`, `exported_csv`.
- **Kiến thức cần học.** Định dạng trung gian chuẩn.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/ingestion.py:171](../../../sourceCode/BE/routers/ingestion.py#L171)

<a id="sourcecode-be-routers-ingestion-py-csvrowpayload"></a>
<!-- def: sourceCode/BE/routers/ingestion.py::CsvRowPayload -->
### `CsvRowPayload`

`class CsvRowPayload(BaseModel)`

- **Mục đích.** Dòng đã kiểu hóa cho bước 3-4.
- **Input/Output (tự động dò).** Trường: `line_number: int`, `course_code: str`, `title: str`, `kind: CsvRowKind`, `start_time: time`, `end_time: time`, `first_date: date`, `last_date: date`, `weekday: Weekday | None`, `room: str | None`. Method: `validate_date_range`, `to_domain`.
- **Luồng xử lý.** Pydantic ép kiểu `time/date/Enum`.
- **Kiến thức cần học.** Coercion của Pydantic v2.
- **Lỗi thường gặp.** Chuỗi sai định dạng bị 422 trước khi vào hàm.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/ingestion.py:190](../../../sourceCode/BE/routers/ingestion.py#L190)

<a id="sourcecode-be-routers-ingestion-py-csvrowpayload-validate_date_range"></a>
<!-- def: sourceCode/BE/routers/ingestion.py::CsvRowPayload.validate_date_range -->
### `CsvRowPayload.validate_date_range`

`def validate_date_range(self) -> 'CsvRowPayload'`

- **Mục đích.** Chặn năm vô lý và khoảng quá dài.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `'CsvRowPayload'`.
- **Luồng xử lý.** Năm 2000..2100; span <= 731 ngày.
- **Kiến thức cần học.** Chống bùng nổ dữ liệu (một dòng sinh hàng chục nghìn event).
- **Lỗi thường gặp.** Không kiểm `first_date <= last_date` ở đây; phải xử lý ở tầng sau.
- **Ném lỗi (tự động dò).** `ValueError(f'first_date to last_date must not exceed {MAX_IMPORT_SPAN…`; `ValueError(f'dates must be between {MIN_IMPORT_YEAR} and {MAX_IMPORT_…`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/ingestion.py:203](../../../sourceCode/BE/routers/ingestion.py#L203)

<a id="sourcecode-be-routers-ingestion-py-csvrowpayload-to_domain"></a>
<!-- def: sourceCode/BE/routers/ingestion.py::CsvRowPayload.to_domain -->
### `CsvRowPayload.to_domain`

`def to_domain(self) -> ParsedCsvRow`

- **Mục đích.** Sang `ParsedCsvRow`.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `ParsedCsvRow`.
- **Luồng xử lý.** Gán từng trường.
- **Kiến thức cần học.** Anti-corruption layer.
- **Lỗi thường gặp.** Thêm trường vào dataclass phải cập nhật ánh xạ.
- **Gọi tới trong repo (tự động dò theo tên).** `ParsedCsvRow`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/ingestion.py:212](../../../sourceCode/BE/routers/ingestion.py#L212)

<a id="sourcecode-be-routers-ingestion-py-checkconflictsrequest"></a>
<!-- def: sourceCode/BE/routers/ingestion.py::CheckConflictsRequest -->
### `CheckConflictsRequest`

`class CheckConflictsRequest(BaseModel)`

- **Mục đích.** Body bước 3.
- **Input/Output (tự động dò).** Trường: `incoming_rows: list[CsvRowPayload]`, `replace_previous_imports: bool`.
- **Luồng xử lý.** Dòng mới và cờ thay thế import cũ.
- **Kiến thức cần học.** Dry run.
- **Lỗi thường gặp.** Cờ khác nhau giữa bước 3 và 4 cho kết quả khác nhau.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/ingestion.py:233](../../../sourceCode/BE/routers/ingestion.py#L233)

<a id="sourcecode-be-routers-ingestion-py-commitimportrequest"></a>
<!-- def: sourceCode/BE/routers/ingestion.py::CommitImportRequest -->
### `CommitImportRequest`

`class CommitImportRequest(BaseModel)`

- **Mục đích.** Body bước 4.
- **Input/Output (tự động dò).** Trường: `import_batch_id: str`, `resolved_rows: list[CsvRowPayload]`, `replace_previous_imports: bool`, `allow_conflicts: bool`.
- **Luồng xử lý.** Batch id, dòng, `replace_previous_imports`, `allow_conflicts`.
- **Kiến thức cần học.** Cờ phá hủy phải tường minh.
- **Lỗi thường gặp.** Bật `replace_previous_imports` ngoài ý muốn soft delete lịch import cũ.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/ingestion.py:238](../../../sourceCode/BE/routers/ingestion.py#L238)

<a id="sourcecode-be-routers-ingestion-py-eventresponseitem"></a>
<!-- def: sourceCode/BE/routers/ingestion.py::EventResponseItem -->
### `EventResponseItem`

`class EventResponseItem(BaseModel)`

- **Mục đích.** Event vừa tạo.
- **Input/Output (tự động dò).** Trường: `id: int | None`, `owner_id: int`, `title: str`, `start_time: datetime`, `end_time: datetime`, `kind: EventKind`, `source: EventSource`, `is_hard: bool`, `priority: int`, `room: str | None`, `course_id: int | None`, `task_id: int | None`, `proposal_id: int | None`, `import_batch_id: str | None`, `is_important: bool`.
- **Luồng xử lý.** Datetime đã đổi sang VN.
- **Kiến thức cần học.** Pydantic serialize datetime kèm offset.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/ingestion.py:245](../../../sourceCode/BE/routers/ingestion.py#L245)

<a id="sourcecode-be-routers-ingestion-py-commitimportresponse"></a>
<!-- def: sourceCode/BE/routers/ingestion.py::CommitImportResponse -->
### `CommitImportResponse`

`class CommitImportResponse(BaseModel)`

- **Mục đích.** Kết quả commit.
- **Input/Output (tự động dò).** Trường: `import_batch_id: str`, `created_count: int`, `courses_created: int`, `events: list[EventResponseItem]`, `cancelled_reminders: list[ReminderChange]`.
- **Luồng xử lý.** Số event, số course, danh sách, nhắc bị hủy.
- **Kiến thức cần học.** Trả hiệu ứng phụ cho client đồng bộ.
- **Lỗi thường gặp.** Bỏ qua `cancelled_reminders`.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/ingestion.py:263](../../../sourceCode/BE/routers/ingestion.py#L263)

<a id="sourcecode-be-routers-ingestion-py-_domain_to_schema"></a>
<!-- def: sourceCode/BE/routers/ingestion.py::_domain_to_schema -->
### `_domain_to_schema`

`def _domain_to_schema(row: ParsedCsvRow) -> ParsedCsvRowSchema`

- **Mục đích.** `ParsedCsvRow` sang schema JSON.
- **Input/Output (tự động dò).** Vào: `row` (`ParsedCsvRow`). Ra: `ParsedCsvRowSchema`.
- **Luồng xử lý.** Format giờ `HH:MM`, ngày ISO, enum `.value`.
- **Kiến thức cần học.** `strftime`, `isoformat`.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `ParsedCsvRowSchema`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/ingestion.py:277](../../../sourceCode/BE/routers/ingestion.py#L277)

<a id="sourcecode-be-routers-ingestion-py-_invalid_to_schema"></a>
<!-- def: sourceCode/BE/routers/ingestion.py::_invalid_to_schema -->
### `_invalid_to_schema`

`def _invalid_to_schema(row: InvalidCsvRow) -> InvalidCsvRowSchema`

- **Mục đích.** `InvalidCsvRow` sang schema.
- **Input/Output (tự động dò).** Vào: `row` (`InvalidCsvRow`). Ra: `InvalidCsvRowSchema`.
- **Luồng xử lý.** Copy trường.
- **Kiến thức cần học.** Mapping.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `InvalidCsvRowSchema`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/ingestion.py:300](../../../sourceCode/BE/routers/ingestion.py#L300)

<a id="sourcecode-be-routers-ingestion-py-_corrected_payload_to_csv_line"></a>
<!-- def: sourceCode/BE/routers/ingestion.py::_corrected_payload_to_csv_line -->
### `_corrected_payload_to_csv_line`

`def _corrected_payload_to_csv_line(payload: CorrectedRowPayload) -> str`

- **Mục đích.** Dựng lại dòng CSV 9 cột từ dữ liệu sửa để đi qua đúng bộ kiểm của parser.
- **Input/Output (tự động dò).** Vào: `payload` (`CorrectedRowPayload`). Ra: `str`.
- **Luồng xử lý.** `csv.writer` vào `StringIO`.
- **Kiến thức cần học.** Tái sử dụng validation, quoting CSV.
- **Lỗi thường gặp.** Nối chuỗi bằng dấu phẩy sẽ vỡ khi tiêu đề có dấu phẩy.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/ingestion.py:317](../../../sourceCode/BE/routers/ingestion.py#L317)

<a id="sourcecode-be-routers-ingestion-py-_expand_weekdays"></a>
<!-- def: sourceCode/BE/routers/ingestion.py::_expand_weekdays -->
### `_expand_weekdays`

`def _expand_weekdays(row: CorrectedRowPayload) -> list[CorrectedRowPayload]`

- **Mục đích.** Tách "MON,WED" hoặc "MON-SAT" thành nhiều dòng (chỉ cho CLASS).
- **Input/Output (tự động dò).** Vào: `row` (`CorrectedRowPayload`). Ra: `list[CorrectedRowPayload]`.
- **Luồng xử lý.** Tách theo `, ; / +`, mỗi phần là một ngày hoặc khoảng tăng dần; không đọc được thì trả nguyên dòng; `model_copy(update=...)`.
- **Kiến thức cần học.** Parsing khoảng, bất biến của Pydantic model.
- **Lỗi thường gặp.** Khoảng ngược "SAT-MON" không được hỗ trợ.
- **Gọi tới trong repo (tự động dò theo tên).** `_parse_weekday_token`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/ingestion.py:344](../../../sourceCode/BE/routers/ingestion.py#L344)

<a id="sourcecode-be-routers-ingestion-py-_revalidate_corrected_rows"></a>
<!-- def: sourceCode/BE/routers/ingestion.py::_revalidate_corrected_rows -->
### `_revalidate_corrected_rows`

`def _revalidate_corrected_rows(corrected_rows: list[CorrectedRowPayload]) -> tuple[list[ParsedCsvRow], list[InvalidCsvRowSchema]]`

- **Mục đích.** Kiểm lại các dòng người dùng sửa.
- **Input/Output (tự động dò).** Vào: `corrected_rows` (`list[CorrectedRowPayload]`). Ra: `tuple[list[ParsedCsvRow], list[InvalidCsvRowSchema]]`.
- **Luồng xử lý.** Bung ngày; dựng CSV; tách ô; `_parse_and_validate_row`; gom hợp lệ và còn lỗi.
- **Kiến thức cần học.** Gọi hàm private của module khác tạo ràng buộc chặt (coupling).
- **Lỗi thường gặp.** Nhiều dòng sau bung có cùng `line_number`.
- **Gọi tới trong repo (tự động dò theo tên).** `_expand_weekdays`, `_corrected_payload_to_csv_line`, `_split_line_into_cells`, `InvalidCsvRowSchema`, `_parse_and_validate_row`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/ingestion.py:370](../../../sourceCode/BE/routers/ingestion.py#L370)

<a id="sourcecode-be-routers-ingestion-py-_schema_to_domain"></a>
<!-- def: sourceCode/BE/routers/ingestion.py::_schema_to_domain -->
### `_schema_to_domain`

`def _schema_to_domain(schema: ParsedCsvRowSchema) -> ParsedCsvRow`

- **Mục đích.** Parse lại dòng "hợp lệ" do client gửi về.
- **Input/Output (tự động dò).** Vào: `schema` (`ParsedCsvRowSchema`). Ra: `ParsedCsvRow`.
- **Luồng xử lý.** `fromisoformat` và enum; sai thì 422 "Tampered or invalid".
- **Kiến thức cần học.** Zero trust với client.
- **Lỗi thường gặp.** Không kiểm `start < end` hay khoảng ngày ở đây.
- **Gọi tới trong repo (tự động dò theo tên).** `CsvRowKind`, `Weekday`, `ParsedCsvRow`
- **Ném lỗi (tự động dò).** `HTTPException(status_code=_HTTP_422_UNPROCESSABLE, detail=f"Invalid w…`; `HTTPException(status_code=_HTTP_422_UNPROCESSABLE, detail=f'Tampered …`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/ingestion.py:422](../../../sourceCode/BE/routers/ingestion.py#L422)

<a id="sourcecode-be-routers-ingestion-py-_serialize_conflict_option"></a>
<!-- def: sourceCode/BE/routers/ingestion.py::_serialize_conflict_option -->
### `_serialize_conflict_option`

`def _serialize_conflict_option(option: ParsedCsvRow | EventDomain) -> dict[str, Any]`

- **Mục đích.** Chuẩn bị một phía của thẻ xung đột cho JSON.
- **Input/Output (tự động dò).** Vào: `option` (`ParsedCsvRow | EventDomain`). Ra: `dict[str, Any]`.
- **Luồng xử lý.** Dòng mới thì `asdict` gắn `option_type=incoming_row`; event cũ thì dict giờ +07:00.
- **Kiến thức cần học.** `dataclasses.asdict`.
- **Lỗi thường gặp.** FE phải phân nhánh theo `option_type` vì hai hình dạng khác nhau.
- **Gọi tới trong repo (tự động dò theo tên).** `from_db_to_vn`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/ingestion.py:466](../../../sourceCode/BE/routers/ingestion.py#L466)

<a id="sourcecode-be-routers-ingestion-py-parse_preview"></a>
<!-- def: sourceCode/BE/routers/ingestion.py::parse_preview -->
### `parse_preview`

`async def parse_preview(file: Optional[UploadFile]=File(default=None, description='Upload one .csv, .txt, .md, .pdf, .png, .jpg, .jpeg, .webp, .bmp, .tiff, or .tif timetable file'), raw_content: Optional[str]=Form(default=None, description='Alternative: paste raw timetable text'), default_first_date: Optional[str]=Form(default=None), default_last_date: Optional[str]=Form(default=None), current_user: User=Depends(get_current_user), db: Session=Depends(get_db)) -> ParsePreviewResponse`

- **Mục đích.** `POST /parse-preview`.
- **Route (tự động dò).** `POST /api/v1/ingestion/parse-preview`
- **Input/Output (tự động dò).** Vào: `file` (`Optional[UploadFile]`), `raw_content` (`Optional[str]`), `default_first_date` (`Optional[str]`), `default_last_date` (`Optional[str]`), `current_user` (`User`), `db` (`Session`). Ra: `ParsePreviewResponse`.
- **Luồng xử lý.** Lấy chương trình học; hai ngày mặc định phải cùng có hoặc cùng trống; ưu tiên file hơn text; giới hạn kích thước; parse trong threadpool; `ValueError` thành 415, `ImportError` (thiếu OCR/PDF lib) thành 503; toàn file không phải thời khóa biểu thì 422 `NO_TIMETABLE_DETECTED`; kèm cảnh báo theo chương trình.
- **Kiến thức cần học.** CPU-bound trong async, phân loại lỗi.
- **Lỗi thường gặp.** Máy thiếu Tesseract làm ảnh không đọc được (503).
- **Gọi tới trong repo (tự động dò theo tên).** `_parse_date_cell`, `_domain_to_schema`, `_invalid_to_schema`, `ParsePreviewResponse`, `import_warnings`
- **Ném lỗi (tự động dò).** `HTTPException(status_code=_HTTP_422_UNPROCESSABLE, detail={'code': 'N…`; `HTTPException(status_code=_HTTP_422_UNPROCESSABLE, detail="No timetab…`; `HTTPException(status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE, d…`; `HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail…`; `HTTPException(status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE, det…`; `HTTPException(status_code=_HTTP_422_UNPROCESSABLE, detail='default_fi…`
- **Test liên quan (tự động dò, 6).** `sourceCode/BE/tests/test_audit_fixes.py::test_a4_a5_ingestion_auth_limits_and_magic_bytes`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_parse_preview_prefill_and_resolve_preview_batch_dates`, `tests/test_be_ingestion_search.py::test_BE26_parse_preview_from_pasted_text_requires_login`, `tests/test_be_ingestion_search.py::test_BE27_parse_preview_rejects_empty_request`, `tests/test_be_ingestion_search.py::test_BE28_parse_preview_file_upload_csv`, `tests/test_be_ingestion_search.py::test_BE29_resolve_preview_merges_corrections_and_skips`
- **Vị trí.** [sourceCode/BE/routers/ingestion.py:509](../../../sourceCode/BE/routers/ingestion.py#L509)

<a id="sourcecode-be-routers-ingestion-py-resolve_preview"></a>
<!-- def: sourceCode/BE/routers/ingestion.py::resolve_preview -->
### `resolve_preview`

`async def resolve_preview(body: ResolvePreviewRequest, current_user: User=Depends(get_current_user)) -> ResolvePreviewResponse`

- **Mục đích.** `POST /resolve-preview`.
- **Route (tự động dò).** `POST /api/v1/ingestion/resolve-preview`
- **Input/Output (tự động dò).** Vào: `body` (`ResolvePreviewRequest`), `current_user` (`User`). Ra: `ResolvePreviewResponse`.
- **Luồng xử lý.** Bỏ dòng skip; kiểm dòng sửa (còn lỗi thì 422 kèm chi tiết); lấy dòng gốc không bị sửa; hợp nhất, sắp theo số dòng; xuất CSV.
- **Kiến thức cần học.** Hàm thuần, không đụng DB.
- **Lỗi thường gặp.** Server không lưu trạng thái batch nên không xác minh `import_batch_id`.
- **Gọi tới trong repo (tự động dò theo tên).** `_revalidate_corrected_rows`, `_schema_to_domain`, `export_valid_rows_to_csv`, `_domain_to_schema`, `ResolvePreviewResponse`
- **Ném lỗi (tự động dò).** `HTTPException(status_code=_HTTP_422_UNPROCESSABLE, detail={'message':…`
- **Test liên quan (tự động dò, 3).** `sourceCode/BE/tests/test_audit_fixes.py::test_a4_a5_ingestion_auth_limits_and_magic_bytes`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_parse_preview_prefill_and_resolve_preview_batch_dates`, `tests/test_be_ingestion_search.py::test_BE29_resolve_preview_merges_corrections_and_skips`
- **Vị trí.** [sourceCode/BE/routers/ingestion.py:641](../../../sourceCode/BE/routers/ingestion.py#L641)

<a id="sourcecode-be-routers-ingestion-py-check_conflicts_endpoint"></a>
<!-- def: sourceCode/BE/routers/ingestion.py::check_conflicts_endpoint -->
### `check_conflicts_endpoint`

`def check_conflicts_endpoint(payload: CheckConflictsRequest, db: Session=Depends(get_db), current_user: User=Depends(get_current_user)) -> dict[str, Any]`

- **Mục đích.** `POST /check-conflicts`.
- **Route (tự động dò).** `POST /api/v1/ingestion/check-conflicts`
- **Input/Output (tự động dò).** Vào: `payload` (`CheckConflictsRequest`), `db` (`Session`), `current_user` (`User`). Ra: `dict[str, Any]`.
- **Luồng xử lý.** Nạp event của user; loại lịch sắp bị thay; `detect_import_conflicts`; serialize thẻ.
- **Kiến thức cần học.** So trùng theo chuỗi lặp hàng tuần.
- **Lỗi thường gặp.** Không khóa lịch (chỉ đọc), kết quả có thể cũ khi commit.
- **Gọi tới trong repo (tự động dò theo tên).** `active_events_stmt`, `to_domain`, `filter_existing_for_conflict_check`, `detect_import_conflicts`, `_serialize_conflict_option`
- **Test liên quan (tự động dò, 9).** `sourceCode/BE/tests/test_validator.py::test_detect_import_conflicts_series_grouping_and_api`, `sourceCode/BE/tests/test_validator.py::test_smart_diff_partial_update_and_part_time_import`, `tests/test_be_ingestion_search.py::test_BE30_check_conflicts_groups_weekly_series_into_one_card`, `tests/test_be_ingestion_search.py::test_BE31_back_to_back_classes_are_not_conflicts`, `tests/test_be_ingestion_search.py::test_BE35_existing_calendar_conflicts_with_new_import`, `tests/test_be_ingestion_search.py::test_BE36_users_cannot_see_each_others_calendar` …
- **Vị trí.** [sourceCode/BE/routers/ingestion.py:698](../../../sourceCode/BE/routers/ingestion.py#L698)

<a id="sourcecode-be-routers-ingestion-py-commit_import_endpoint"></a>
<!-- def: sourceCode/BE/routers/ingestion.py::commit_import_endpoint -->
### `commit_import_endpoint`

`def commit_import_endpoint(payload: CommitImportRequest, db: Session=Depends(get_db), current_user: User=Depends(get_current_user)) -> CommitImportResponse`

- **Mục đích.** `POST /commit` ghi MySQL.
- **Route (tự động dò).** `POST /api/v1/ingestion/commit`
- **Input/Output (tự động dò).** Vào: `payload` (`CommitImportRequest`), `db` (`Session`), `current_user` (`User`). Ra: `CommitImportResponse`.
- **Luồng xử lý.** Khóa lịch; nếu không `allow_conflicts` thì kiểm lại (409); chụp danh sách nhắc; `commit_resolved_import`; index RAG (lỗi chỉ cảnh báo); tính nhắc bị hủy do event bị thay; trả kết quả.
- **Kiến thức cần học.** Transaction và tác dụng phụ ngoài transaction; best effort indexing; diff trước/sau.
- **Lỗi thường gặp.** Index RAG lỗi nhưng import vẫn thành công: Q&A cá nhân sẽ thiếu dữ liệu.
- **Gọi tới trong repo (tự động dò theo tên).** `to_domain`, `lock_user_calendar`, `active_events_stmt`, `filter_existing_for_conflict_check`, `detect_import_conflicts`, `commit_resolved_import`, `index_timetable_rows`, `ReminderChange`, `fire_time`, `EventResponseItem`, `from_db_to_vn`, `CommitImportResponse`
- **Ném lỗi (tự động dò).** `HTTPException(status_code=status.HTTP_409_CONFLICT, detail={'message'…`
- **Test liên quan (tự động dò, 19).** `sourceCode/BE/tests/test_audit_fixes.py::test_b1_b2_b3_b4_events_conflicts_atomic_confirm_and_nl_prefs`, `sourceCode/BE/tests/test_validator.py::test_commit_import_endpoint_and_safe_reimport_on_mysql`, `sourceCode/BE/tests/test_validator.py::test_smart_diff_partial_update_and_part_time_import`, `sourceCode/BE/tests/test_validator.py::test_multi_interval_recurrence_biweekly_3weekly_and_monthly`, `tests/test_be_ingestion_search.py::test_BE32_commit_expands_weekly_occurrences_in_vn_time`, `tests/test_be_ingestion_search.py::test_BE33_commit_stores_utc_and_links_course` …
- **Vị trí.** [sourceCode/BE/routers/ingestion.py:739](../../../sourceCode/BE/routers/ingestion.py#L739)

<a id="sourcecode-be-routers-oauth-py"></a>
<!-- file: sourceCode/BE/routers/oauth.py -->
## `sourceCode/BE/routers/oauth.py`

**Vai trò.** Đăng nhập Google/GitHub theo Authorization Code flow, gồm 2 endpoint: `GET /api/v1/auth/oauth/{provider}/start` và `POST /{provider}/exchange`. PIC: khoi.

**Phụ thuộc:** `httpx`, `jwt`, `services.security`. **Client:** `FE/oauth_flow.py` (mở trình duyệt, nhận callback) và `FE/auth_screen.py`.

**Biến môi trường:** `GOOGLE_CLIENT_ID/SECRET`, `GITHUB_CLIENT_ID/SECRET` (chỉ đặt ở server, không đưa vào repo).

**Tình trạng:** theo bàn giao, OAuth **chưa được chạy thử với provider thật**; test dùng giả lập (`tests/test_be_oauth.py`, `tests/test_oauth_flow.py`).

**Kiến thức:** OAuth2 authorization code, redirect URI phải khớp tuyệt đối, tham số `state` chống CSRF, scope, OpenID Connect `sub`, timeout khi gọi dịch vụ ngoài, PKCE (mã này không dùng PKCE, nên đọc thêm).

- **File:** [sourceCode/BE/routers/oauth.py](../../../sourceCode/BE/routers/oauth.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/services/security.py`
- **Được import bởi (tự động dò):** `sourceCode/BE/main.py`, `sourceCode/BE/tests/test_privacy_nlu.py`, `tests/test_be_oauth.py`, `tests/test_fe_oauth_flow.py`, `tests/test_oauth_flow.py`

<a id="sourcecode-be-routers-oauth-py-startresponse"></a>
<!-- def: sourceCode/BE/routers/oauth.py::StartResponse -->
### `StartResponse`

`class StartResponse(BaseModel)`

- **Mục đích.** Trả URL màn hình đồng ý và `state`.
- **Input/Output (tự động dò).** Trường: `authorize_url: str`, `state: str`.
- **Luồng xử lý.** Hai chuỗi.
- **Kiến thức cần học.** Response schema.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/oauth.py:47](../../../sourceCode/BE/routers/oauth.py#L47)

<a id="sourcecode-be-routers-oauth-py-exchangerequest"></a>
<!-- def: sourceCode/BE/routers/oauth.py::ExchangeRequest -->
### `ExchangeRequest`

`class ExchangeRequest(BaseModel)`

- **Mục đích.** Body đổi `code`.
- **Input/Output (tự động dò).** Trường: `code: str`, `redirect_uri: str`, `state: str`.
- **Luồng xử lý.** `code`, `redirect_uri`, `state`.
- **Kiến thức cần học.** Code dùng một lần, hạn ngắn.
- **Lỗi thường gặp.** `redirect_uri` khác lúc `start` bị provider từ chối.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/oauth.py:52](../../../sourceCode/BE/routers/oauth.py#L52)

<a id="sourcecode-be-routers-oauth-py-oauthtokenresponse"></a>
<!-- def: sourceCode/BE/routers/oauth.py::OAuthTokenResponse -->
### `OAuthTokenResponse`

`class OAuthTokenResponse(BaseModel)`

- **Mục đích.** Token của hệ thống sau OAuth, kèm `is_new_user`.
- **Input/Output (tự động dò).** Trường: `access_token: str`, `refresh_token: str | None`, `token_type: str`, `user_id: int`, `display_name: str`, `is_new_user: bool`.
- **Luồng xử lý.** Không trả token của provider.
- **Kiến thức cần học.** Tách phiên nội bộ khỏi token bên thứ ba.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/oauth.py:58](../../../sourceCode/BE/routers/oauth.py#L58)

<a id="sourcecode-be-routers-oauth-py-_provider"></a>
<!-- def: sourceCode/BE/routers/oauth.py::_provider -->
### `_provider`

`def _provider(name: str) -> dict[str, str]`

- **Mục đích.** Tra cấu hình provider.
- **Input/Output (tự động dò).** Vào: `name` (`str`). Ra: `dict[str, str]`.
- **Luồng xử lý.** Không có thì 404.
- **Kiến thức cần học.** Allow-list.
- **Lỗi thường gặp.** Thêm provider mà quên thêm vào `AuthProvider`.
- **Ném lỗi (tự động dò).** `HTTPException(404, 'unknown oauth provider')`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/oauth.py:67](../../../sourceCode/BE/routers/oauth.py#L67)

<a id="sourcecode-be-routers-oauth-py-_credentials"></a>
<!-- def: sourceCode/BE/routers/oauth.py::_credentials -->
### `_credentials`

`def _credentials(name: str) -> tuple[str, str]`

- **Mục đích.** Lấy client id/secret từ môi trường.
- **Input/Output (tự động dò).** Vào: `name` (`str`). Ra: `tuple[str, str]`.
- **Luồng xử lý.** Thiếu thì 503 "not configured".
- **Kiến thức cần học.** Secret chỉ ở server.
- **Lỗi thường gặp.** Quên truyền biến vào container qua compose.
- **Ném lỗi (tự động dò).** `HTTPException(503, f'{name} sign-in is not configured on this server')`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/oauth.py:74](../../../sourceCode/BE/routers/oauth.py#L74)

<a id="sourcecode-be-routers-oauth-py-make_state"></a>
<!-- def: sourceCode/BE/routers/oauth.py::make_state -->
### `make_state`

`def make_state(provider: str) -> str`

- **Mục đích.** Tạo `state` đã ký.
- **Input/Output (tự động dò).** Vào: `provider` (`str`). Ra: `str`.
- **Luồng xử lý.** JWT với `purpose`, `provider`, hạn 10 phút.
- **Kiến thức cần học.** CSRF trong OAuth.
- **Lỗi thường gặp.** `state` không gắn với phiên client cụ thể và không dùng một lần; đây là giới hạn cần biết.
- **Test liên quan (tự động dò, 3).** `tests/test_oauth_flow.py::test_OA2_01_state_carries_purpose_provider_and_a_ten_minute_expiry`, `tests/test_oauth_flow.py::test_OA2_02_a_fresh_state_is_accepted_for_its_own_provider`, `tests/test_oauth_flow.py::test_OA2_03_a_tampered_signature_is_rejected`
- **Vị trí.** [sourceCode/BE/routers/oauth.py:82](../../../sourceCode/BE/routers/oauth.py#L82)

<a id="sourcecode-be-routers-oauth-py-check_state"></a>
<!-- def: sourceCode/BE/routers/oauth.py::check_state -->
### `check_state`

`def check_state(state: str, provider: str) -> None`

- **Mục đích.** Kiểm `state`.
- **Input/Output (tự động dò).** Vào: `state` (`str`), `provider` (`str`). Ra: `None`.
- **Luồng xử lý.** Chữ ký/hạn sai hoặc sai provider thì 400.
- **Kiến thức cần học.** Như trên.
- **Lỗi thường gặp.** Đổi `JWT_SECRET_KEY` hoặc nhiều server khác khóa làm state không hợp lệ.
- **Ném lỗi (tự động dò).** `HTTPException(400, 'oauth state does not match this provider')`; `HTTPException(400, 'invalid or expired oauth state')`
- **Test liên quan (tự động dò, 1).** `tests/test_oauth_flow.py::test_OA2_02_a_fresh_state_is_accepted_for_its_own_provider`
- **Vị trí.** [sourceCode/BE/routers/oauth.py:88](../../../sourceCode/BE/routers/oauth.py#L88)

<a id="sourcecode-be-routers-oauth-py-start"></a>
<!-- def: sourceCode/BE/routers/oauth.py::start -->
### `start`

`def start(provider: str, redirect_uri: str=Query(min_length=1, max_length=512))`

- **Mục đích.** Bước 1 của flow.
- **Route (tự động dò).** `GET /api/v1/auth/oauth/{provider}/start`
- **Input/Output (tự động dò).** Vào: `provider` (`str`), `redirect_uri` (`str`). Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Kiểm provider và cấu hình; tạo state; dựng URL bằng `urlencode`.
- **Kiến thức cần học.** Query string encoding.
- **Lỗi thường gặp.** `redirect_uri` do client gửi, server không tự allow-list; phải cấu hình chặt ở console provider.
- **Gọi tới trong repo (tự động dò theo tên).** `_provider`, `_credentials`, `make_state`, `StartResponse`
- **Test liên quan (tự động dò, 12).** `tests/test_be_oauth.py::test_OA01_start_returns_consent_url_with_client_id_scope_and_state`, `tests/test_be_oauth.py::test_OA02_unknown_provider_is_404_and_unconfigured_provider_is_503`, `tests/test_be_oauth.py::test_OA03_first_google_login_creates_user_identity_and_default_preferences`, `tests/test_be_oauth.py::test_OA04_second_login_reuses_the_account_and_token_works`, `tests/test_be_oauth.py::test_OA05_github_numeric_id_is_stored_as_text`, `tests/test_be_oauth.py::test_OA06_bad_expired_or_wrong_provider_state_is_rejected` …
- **Vị trí.** [sourceCode/BE/routers/oauth.py:98](../../../sourceCode/BE/routers/oauth.py#L98)

<a id="sourcecode-be-routers-oauth-py-fetch_profile"></a>
<!-- def: sourceCode/BE/routers/oauth.py::fetch_profile -->
### `fetch_profile`

`def fetch_profile(provider: str, code: str, redirect_uri: str) -> tuple[str, str]`

- **Mục đích.** Đổi code lấy access token provider rồi lấy hồ sơ.
- **Input/Output (tự động dò).** Vào: `provider` (`str`), `code` (`str`), `redirect_uri` (`str`). Ra: `tuple[str, str]`.
- **Luồng xử lý.** POST token endpoint; không có token thì 401; GET profile; lỗi mạng/JSON thì 502; lấy `sub`/`id`; chọn tên hiển thị theo name, login, phần trước @ của email.
- **Kiến thức cần học.** `httpx.Client`, `raise_for_status`, mapping lỗi upstream.
- **Lỗi thường gặp.** GitHub trả JSON chỉ khi có header `Accept`; code đã dùng rồi sẽ thất bại.
- **Gọi tới trong repo (tự động dò theo tên).** `_provider`, `_credentials`, `Client`, `raise_for_status`, `json`
- **Ném lỗi (tự động dò).** `HTTPException(502, 'provider returned no user id')`; `HTTPException(502, 'could not reach the sign-in provider')`; `HTTPException(401, 'provider refused the authorization code')`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_privacy_nlu.py::test_long_prompt_header_auth_and_oauth_email_masking`
- **Vị trí.** [sourceCode/BE/routers/oauth.py:108](../../../sourceCode/BE/routers/oauth.py#L108)

<a id="sourcecode-be-routers-oauth-py-exchange"></a>
<!-- def: sourceCode/BE/routers/oauth.py::exchange -->
### `exchange`

`def exchange(provider: str, body: ExchangeRequest, db: Session=Depends(get_db))`

- **Mục đích.** Bước 2: đăng nhập hoặc tạo tài khoản.
- **Route (tự động dò).** `POST /api/v1/auth/oauth/{provider}/exchange`
- **Input/Output (tự động dò).** Vào: `provider` (`str`), `body` (`ExchangeRequest`), `db` (`Session`). Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Kiểm state; lấy `(subject, name)`; tìm identity theo `(provider, subject)`; chưa có thì tạo User + AuthIdentity (không mật khẩu) + UserPreference; trả token.
- **Kiến thức cần học.** Định danh bằng id ổn định của provider, không bằng email.
- **Lỗi thường gặp.** Hai request đầu tiên song song có thể gây `IntegrityError`.
- **Gọi tới trong repo (tự động dò theo tên).** `_provider`, `check_state`, `fetch_profile`, `AuthProvider`, `User`, `AuthIdentity`, `UserPreference`, `commit`, `OAuthTokenResponse`, `create_access_token`, `create_refresh_token`
- **Ném lỗi (tự động dò).** `HTTPException(status_code=404, detail='user not found')`
- **Test liên quan (tự động dò, 11).** `tests/test_be_oauth.py::test_OA03_first_google_login_creates_user_identity_and_default_preferences`, `tests/test_be_oauth.py::test_OA04_second_login_reuses_the_account_and_token_works`, `tests/test_be_oauth.py::test_OA05_github_numeric_id_is_stored_as_text`, `tests/test_be_oauth.py::test_OA06_bad_expired_or_wrong_provider_state_is_rejected`, `tests/test_be_oauth.py::test_OA07_a_login_token_cannot_be_used_as_oauth_state`, `tests/test_be_oauth.py::test_OA08_provider_errors_become_401_or_502_never_500` …
- **Vị trí.** [sourceCode/BE/routers/oauth.py:138](../../../sourceCode/BE/routers/oauth.py#L138)

<a id="sourcecode-be-routers-proposals-py"></a>
<!-- file: sourceCode/BE/routers/proposals.py -->
## `sourceCode/BE/routers/proposals.py`

**Vai trò.** `/api/v1/proposals`: xem, sửa trực tiếp, xin khung giờ khác, confirm, reject, tạo thủ công (khi AI lỗi). Lớp router mỏng, nghiệp vụ nằm ở `services/proposals.py`. PIC: lam.

**Phụ thuộc:** `services.proposals`, `services.validator.lock_user_calendar`. **Client:** `FE/chat_screen.py`, `calendar_screen.py`.

**Kiến thức:** state machine qua endpoint hành động, mapping exception nghiệp vụ sang HTTP, transaction.

**Test:** `tests/test_proposal_state_machine.py`, `tests/test_be_proposals.py`, `tests/test_free_slots_accuracy.py`.

- **File:** [sourceCode/BE/routers/proposals.py](../../../sourceCode/BE/routers/proposals.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/services/proposals.py`, `sourceCode/BE/services/security.py`, `sourceCode/BE/services/validator.py`
- **Được import bởi (tự động dò):** `sourceCode/BE/main.py`, `sourceCode/BE/routers/assistant.py`, `sourceCode/BE/routers/tasks.py`, `tests/test_release_blockers.py`

<a id="sourcecode-be-routers-proposals-py-proposalout"></a>
<!-- def: sourceCode/BE/routers/proposals.py::ProposalOut -->
### `ProposalOut`

`class ProposalOut(BaseModel)`

- **Mục đích.** Đề xuất trả về app.
- **Input/Output (tự động dò).** Trường: `id: int`, `task_id: int`, `parent_id: int | None`, `task_title: str`, `duration_minutes: int`, `start_time: str`, `end_time: str`, `rationale: str | None`, `status: str`, `extra_slots: list[dict[str, str]]`.
- **Luồng xử lý.** Gồm `task_title`, thời lượng, giờ +07:00, `extra_slots`.
- **Kiến thức cần học.** DTO tổng hợp nhiều bảng (proposal + task).
- **Lỗi thường gặp.** Truy cập `p.task` gây lazy load; khi liệt kê nhiều bản ghi có thể thành N+1.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/proposals.py:18](../../../sourceCode/BE/routers/proposals.py#L18)

<a id="sourcecode-be-routers-proposals-py-eventout"></a>
<!-- def: sourceCode/BE/routers/proposals.py::EventOut -->
### `EventOut`

`class EventOut(BaseModel)`

- **Mục đích.** Sự kiện sinh ra khi confirm.
- **Input/Output (tự động dò).** Trường: `event_id: int`, `title: str`, `start_time: str`, `end_time: str`, `source: str | None`, `task_id: int | None`, `room: str | None`.
- **Luồng xử lý.** Dùng `event_id` (khác `EventOut.id` ở `routers/events.py`).
- **Kiến thức cần học.** Hai DTO cùng tên khác hình dạng.
- **Lỗi thường gặp.** FE nhầm `id` và `event_id`.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/proposals.py:31](../../../sourceCode/BE/routers/proposals.py#L31)

<a id="sourcecode-be-routers-proposals-py-reminderout"></a>
<!-- def: sourceCode/BE/routers/proposals.py::ReminderOut -->
### `ReminderOut`

`class ReminderOut(BaseModel)`

- **Mục đích.** Nhắc mặc định để máy đặt báo.
- **Input/Output (tự động dò).** Trường: `event_id: int`, `offset_minutes: int`, `fire_at: str`.
- **Luồng xử lý.** `event_id`, `offset_minutes`, `fire_at`.
- **Kiến thức cần học.** Local notification.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/proposals.py:41](../../../sourceCode/BE/routers/proposals.py#L41)

<a id="sourcecode-be-routers-proposals-py-confirmresponse"></a>
<!-- def: sourceCode/BE/routers/proposals.py::ConfirmResponse -->
### `ConfirmResponse`

`class ConfirmResponse(BaseModel)`

- **Mục đích.** Kết quả confirm.
- **Input/Output (tự động dò).** Trường: `proposal: ProposalOut`, `events: list[EventOut]`, `reminders: list[ReminderOut]`.
- **Luồng xử lý.** proposal + events + reminders.
- **Kiến thức cần học.** Trả đủ để client cập nhật mà không phải gọi lại.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/proposals.py:47](../../../sourceCode/BE/routers/proposals.py#L47)

<a id="sourcecode-be-routers-proposals-py-manualeventrequest"></a>
<!-- def: sourceCode/BE/routers/proposals.py::ManualEventRequest -->
### `ManualEventRequest`

`class ManualEventRequest(BaseModel)`

- **Mục đích.** Body chọn giờ thủ công.
- **Input/Output (tự động dò).** Trường: `title: str`, `duration_minutes: int`, `slot_start: datetime`, `slot_end: datetime`.
- **Luồng xử lý.** Tiêu đề, thời lượng, khoảng trống đã chọn.
- **Kiến thức cần học.** Fallback UI.
- **Lỗi thường gặp.** Khoảng chọn ngắn hơn thời lượng bị service từ chối.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/proposals.py:53](../../../sourceCode/BE/routers/proposals.py#L53)

<a id="sourcecode-be-routers-proposals-py-updateproposalrequest"></a>
<!-- def: sourceCode/BE/routers/proposals.py::UpdateProposalRequest -->
### `UpdateProposalRequest`

`class UpdateProposalRequest(BaseModel)`

- **Mục đích.** Sửa proposal đang chờ.
- **Input/Output (tự động dò).** Trường: `title: str | None`, `duration_minutes: int | None`, `start_time: datetime | None`, `end_time: datetime | None`.
- **Luồng xử lý.** Mọi trường optional.
- **Kiến thức cần học.** PATCH.
- **Lỗi thường gặp.** Đổi giờ vẫn phải qua kiểm trùng ở service.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/proposals.py:60](../../../sourceCode/BE/routers/proposals.py#L60)

<a id="sourcecode-be-routers-proposals-py-requestproposalslotrequest"></a>
<!-- def: sourceCode/BE/routers/proposals.py::RequestProposalSlotRequest -->
### `RequestProposalSlotRequest`

`class RequestProposalSlotRequest(BaseModel)`

- **Mục đích.** Xin khung giờ thay thế do người dùng chỉ định.
- **Input/Output (tự động dò).** Trường: `title: str | None`, `start_time: datetime`, `end_time: datetime`.
- **Luồng xử lý.** `start_time`, `end_time`, tiêu đề tùy chọn.
- **Kiến thức cần học.** Reschedule không dùng LLM.
- **Lỗi thường gặp.** Giờ trong giờ ngủ bị từ chối.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/proposals.py:67](../../../sourceCode/BE/routers/proposals.py#L67)

<a id="sourcecode-be-routers-proposals-py-proposal_out"></a>
<!-- def: sourceCode/BE/routers/proposals.py::proposal_out -->
### `proposal_out`

`def proposal_out(p: Proposal) -> ProposalOut`

- **Mục đích.** ORM sang `ProposalOut`.
- **Input/Output (tự động dò).** Vào: `p` (`Proposal`). Ra: `ProposalOut`.
- **Luồng xử lý.** Đổi giờ sang VN; `extra_slots_json or []`.
- **Kiến thức cần học.** Serialization.
- **Lỗi thường gặp.** `extra_slots_json` đã là chuỗi ISO sẵn, không đổi múi giờ lại.
- **Gọi tới trong repo (tự động dò theo tên).** `ProposalOut`, `from_db_to_vn`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/proposals.py:73](../../../sourceCode/BE/routers/proposals.py#L73)

<a id="sourcecode-be-routers-proposals-py-_confirm_out"></a>
<!-- def: sourceCode/BE/routers/proposals.py::_confirm_out -->
### `_confirm_out`

`def _confirm_out(result: svc.ConfirmResult) -> ConfirmResponse`

- **Mục đích.** Ghép `ConfirmResult` thành response.
- **Input/Output (tự động dò).** Vào: `result` (`svc.ConfirmResult`). Ra: `ConfirmResponse`.
- **Luồng xử lý.** Map event; map reminder bằng `zip(reminders, events)`.
- **Kiến thức cần học.** `zip` dựa trên thứ tự.
- **Lỗi thường gặp.** Nếu số reminder khác số event hoặc lệch thứ tự thì ghép sai.
- **Gọi tới trong repo (tự động dò theo tên).** `EventOut`, `from_db_to_vn`, `ReminderOut`, `ConfirmResponse`, `proposal_out`, `ev`, `rem`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/proposals.py:83](../../../sourceCode/BE/routers/proposals.py#L83)

<a id="sourcecode-be-routers-proposals-py-_confirm_out-ev"></a>
<!-- def: sourceCode/BE/routers/proposals.py::_confirm_out.ev -->
### `_confirm_out.ev`

`def ev(e: Event) -> EventOut`

- **Mục đích.** Map một `Event` sang DTO.
- **Input/Output (tự động dò).** Vào: `e` (`Event`). Ra: `EventOut`.
- **Luồng xử lý.** Giờ VN, source dạng chuỗi.
- **Kiến thức cần học.** Hàm lồng.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `EventOut`, `from_db_to_vn`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/proposals.py:84](../../../sourceCode/BE/routers/proposals.py#L84)

<a id="sourcecode-be-routers-proposals-py-_confirm_out-rem"></a>
<!-- def: sourceCode/BE/routers/proposals.py::_confirm_out.rem -->
### `_confirm_out.rem`

`def rem(r: Reminder, e: Event) -> ReminderOut`

- **Mục đích.** Tính `fire_at` của một reminder.
- **Input/Output (tự động dò).** Vào: `r` (`Reminder`), `e` (`Event`). Ra: `ReminderOut`.
- **Luồng xử lý.** Giờ bắt đầu trừ offset.
- **Kiến thức cần học.** `timedelta`.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `from_db_to_vn`, `ReminderOut`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/proposals.py:95](../../../sourceCode/BE/routers/proposals.py#L95)

<a id="sourcecode-be-routers-proposals-py-_run"></a>
<!-- def: sourceCode/BE/routers/proposals.py::_run -->
### `_run`

`def _run(db: Session, fn, *args)`

- **Mục đích.** Khuôn chung gọi service.
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `fn`, `args`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Gọi `fn(db, *args)`, commit; `ProposalError` thì rollback và đổi thành `HTTPException`.
- **Kiến thức cần học.** Unit of work, higher-order function.
- **Lỗi thường gặp.** Exception loại khác không rollback tường minh (session đóng sẽ hủy transaction).
- **Gọi tới trong repo (tự động dò theo tên).** `fn`, `commit`
- **Ném lỗi (tự động dò).** `HTTPException(exc.status_code, exc.detail)`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/proposals.py:106](../../../sourceCode/BE/routers/proposals.py#L106)

<a id="sourcecode-be-routers-proposals-py-list_pending"></a>
<!-- def: sourceCode/BE/routers/proposals.py::list_pending -->
### `list_pending`

`def list_pending(db: Session=Depends(get_db), user: User=Depends(get_current_user))`

- **Mục đích.** `GET /api/v1/proposals`.
- **Route (tự động dò).** `GET /api/v1/proposals`
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `user` (`User`). Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Danh sách proposal đang `PROPOSED`.
- **Kiến thức cần học.** Calendar vẽ khối SUGGESTED từ đây.
- **Lỗi thường gặp.** FE quên refresh sau thao tác (AGENTS.md mục 10.3).
- **Gọi tới trong repo (tự động dò theo tên).** `proposal_out`, `list_pending_proposals`
- **Test liên quan (tự động dò, 1).** `tests/test_priority2_fixes.py::test_P2F06_pending_suggestions_are_listed_for_their_owner_until_answered`
- **Vị trí.** [sourceCode/BE/routers/proposals.py:118](../../../sourceCode/BE/routers/proposals.py#L118)

<a id="sourcecode-be-routers-proposals-py-read_proposal"></a>
<!-- def: sourceCode/BE/routers/proposals.py::read_proposal -->
### `read_proposal`

`def read_proposal(proposal_id: int, db: Session=Depends(get_db), user: User=Depends(get_current_user))`

- **Mục đích.** `GET /{id}`.
- **Route (tự động dò).** `GET /api/v1/proposals/{proposal_id}`
- **Input/Output (tự động dò).** Vào: `proposal_id` (`int`), `db` (`Session`), `user` (`User`). Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Qua `_run(get_proposal)`.
- **Kiến thức cần học.** Ownership ở service.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `proposal_out`, `_run`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_reschedule_title_change_and_patch_proposal`
- **Vị trí.** [sourceCode/BE/routers/proposals.py:124](../../../sourceCode/BE/routers/proposals.py#L124)

<a id="sourcecode-be-routers-proposals-py-patch_proposal"></a>
<!-- def: sourceCode/BE/routers/proposals.py::patch_proposal -->
### `patch_proposal`

`def patch_proposal(proposal_id: int, body: UpdateProposalRequest, db: Session=Depends(get_db), user: User=Depends(get_current_user))`

- **Mục đích.** `PATCH /{id}` sửa không qua AI.
- **Route (tự động dò).** `PATCH /api/v1/proposals/{proposal_id}`
- **Input/Output (tự động dò).** Vào: `proposal_id` (`int`), `body` (`UpdateProposalRequest`), `db` (`Session`), `user` (`User`). Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Chuyển các trường cho `update_proposal`.
- **Kiến thức cần học.** Truyền tham số vị trí.
- **Lỗi thường gặp.** Đổi thứ tự tham số service mà quên router.
- **Gọi tới trong repo (tự động dò theo tên).** `proposal_out`, `_run`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_reschedule_title_change_and_patch_proposal`
- **Vị trí.** [sourceCode/BE/routers/proposals.py:129](../../../sourceCode/BE/routers/proposals.py#L129)

<a id="sourcecode-be-routers-proposals-py-request_slot"></a>
<!-- def: sourceCode/BE/routers/proposals.py::request_slot -->
### `request_slot`

`def request_slot(proposal_id: int, body: RequestProposalSlotRequest, db: Session=Depends(get_db), user: User=Depends(get_current_user))`

- **Mục đích.** `POST /{id}/request-slot` tạo proposal mới tại giờ yêu cầu.
- **Route (tự động dò).** `POST /api/v1/proposals/{proposal_id}/request-slot`
- **Input/Output (tự động dò).** Vào: `proposal_id` (`int`), `body` (`RequestProposalSlotRequest`), `db` (`Session`), `user` (`User`). Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Gọi `request_proposal_slot`.
- **Kiến thức cần học.** Chuỗi proposal qua `parent_id`.
- **Lỗi thường gặp.** Gọi với proposal đã đóng.
- **Gọi tới trong repo (tự động dò theo tên).** `proposal_out`, `_run`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_reschedule_title_change_and_patch_proposal`
- **Vị trí.** [sourceCode/BE/routers/proposals.py:151](../../../sourceCode/BE/routers/proposals.py#L151)

<a id="sourcecode-be-routers-proposals-py-confirm"></a>
<!-- def: sourceCode/BE/routers/proposals.py::confirm -->
### `confirm`

`def confirm(proposal_id: int, db: Session=Depends(get_db), user: User=Depends(get_current_user))`

- **Mục đích.** `POST /{id}/confirm`.
- **Route (tự động dò).** `POST /api/v1/proposals/{proposal_id}/confirm`
- **Input/Output (tự động dò).** Vào: `proposal_id` (`int`), `db` (`Session`), `user` (`User`). Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Khóa lịch user rồi `confirm_proposal` (kiểm trùng lại), trả events + reminders; trùng thì 409.
- **Kiến thức cần học.** TOCTOU: dữ liệu có thể đổi từ lúc đề xuất tới lúc xác nhận.
- **Lỗi thường gặp.** Client không xử lý 409.
- **Gọi tới trong repo (tự động dò theo tên).** `lock_user_calendar`, `_confirm_out`, `_run`
- **Test liên quan (tự động dò, 29).** `sourceCode/BE/tests/test_audit_fixes.py::test_b1_b2_b3_b4_events_conflicts_atomic_confirm_and_nl_prefs`, `tests/test_be_proposals.py::test_PR02_confirm_creates_task_event_reminder_and_updates_task`, `tests/test_be_proposals.py::test_PR03_confirm_twice_is_rejected_with_409`, `tests/test_be_proposals.py::test_PR04_confirm_revalidates_conflicts_if_calendar_changed`, `tests/test_be_proposals.py::test_PR05_reject_marks_rejected_and_leaves_calendar_empty`, `tests/test_be_scheduling.py::test_SC05_long_task_is_split_across_gaps_and_stored_in_extra_slots` …
- **Vị trí.** [sourceCode/BE/routers/proposals.py:172](../../../sourceCode/BE/routers/proposals.py#L172)

<a id="sourcecode-be-routers-proposals-py-reject"></a>
<!-- def: sourceCode/BE/routers/proposals.py::reject -->
### `reject`

`def reject(proposal_id: int, db: Session=Depends(get_db), user: User=Depends(get_current_user))`

- **Mục đích.** `POST /{id}/reject`.
- **Route (tự động dò).** `POST /api/v1/proposals/{proposal_id}/reject`
- **Input/Output (tự động dò).** Vào: `proposal_id` (`int`), `db` (`Session`), `user` (`User`). Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Chuyển `REJECTED`.
- **Kiến thức cần học.** State transition.
- **Lỗi thường gặp.** Reject hai lần bị từ chối.
- **Gọi tới trong repo (tự động dò theo tên).** `proposal_out`, `_run`
- **Test liên quan (tự động dò, 8).** `tests/test_be_proposals.py::test_PR05_reject_marks_rejected_and_leaves_calendar_empty`, `tests/test_e2e_student_journeys.py::test_E2E04_reject_proposal_creates_no_event`, `tests/test_priority2_fixes.py::test_P2F06_pending_suggestions_are_listed_for_their_owner_until_answered`, `tests/test_proposal_state_machine.py::test_PSM03_reject_transitions_to_rejected`, `tests/test_proposal_state_machine.py::test_PSM05_confirm_rejected_returns_409`, `tests/test_proposal_state_machine.py::test_PSM06_reject_confirmed_returns_409` …
- **Vị trí.** [sourceCode/BE/routers/proposals.py:179](../../../sourceCode/BE/routers/proposals.py#L179)

<a id="sourcecode-be-routers-proposals-py-manual"></a>
<!-- def: sourceCode/BE/routers/proposals.py::manual -->
### `manual`

`def manual(body: ManualEventRequest, db: Session=Depends(get_db), user: User=Depends(get_current_user))`

- **Mục đích.** `POST /manual` đặt task thủ công.
- **Route (tự động dò).** `POST /api/v1/proposals/manual`
- **Input/Output (tự động dò).** Vào: `body` (`ManualEventRequest`), `db` (`Session`), `user` (`User`). Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Khóa lịch, `create_manual_event`, trả 201.
- **Kiến thức cần học.** Graceful degradation.
- **Lỗi thường gặp.** Bỏ qua kiểm lưới 15 phút ở client.
- **Gọi tới trong repo (tự động dò theo tên).** `lock_user_calendar`, `_confirm_out`, `_run`
- **Test liên quan (tự động dò, 6).** `tests/test_be_proposals.py::test_PR10_manual_pick_places_task_at_gap_start_with_source_manual`, `tests/test_be_proposals.py::test_PR11_manual_pick_validates_slot_length_and_grid`, `tests/test_be_proposals.py::test_PR12_manual_pick_cannot_overlap_an_existing_class`, `tests/test_e2e_student_journeys.py::test_E2E11_manual_event_via_fallback_picker`, `tests/test_proposal_state_machine.py::test_PSM27_manual_event_has_confirmed_proposal`, `tests/test_time_and_grid.py::test_TIME30_manual_event_non_grid_start_rejected`
- **Vị trí.** [sourceCode/BE/routers/proposals.py:185](../../../sourceCode/BE/routers/proposals.py#L185)

<a id="sourcecode-be-routers-reminders-py"></a>
<!-- file: sourceCode/BE/routers/reminders.py -->
## `sourceCode/BE/routers/reminders.py`

**Vai trò.** `/api/v1/reminders`: đặt/đổi nhắc, máy báo "đã đặt"/"đã hiện", xem dấu vết; kèm audit file JSONL. PIC: lam.

**Phụ thuộc:** `database`, `models`, `services.security`. **Được dùng bởi:** `routers/events.py`, `routers/auth.py` (scrub), `FE/notifier.py`, `FE/service/main.py`.

**Biến môi trường:** `REMINDER_AUDIT_LOG_PATH`.

**Test:** `tests/test_reminders_audit.py`, `sourceCode/BE/tests/test_assistant_reminders_api.py`.

**Kiến thức:** upsert, SAVEPOINT, ghi file nguyên tử (tmp + `fsync` + `os.replace`), SQL JOIN.

- **File:** [sourceCode/BE/routers/reminders.py](../../../sourceCode/BE/routers/reminders.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/services/security.py`
- **Được import bởi (tự động dò):** `sourceCode/BE/main.py`, `sourceCode/BE/routers/auth.py`, `sourceCode/BE/routers/events.py`, `sourceCode/BE/routers/ingestion.py`, `sourceCode/BE/tests/conftest.py`, `sourceCode/BE/tests/test_assistant_reminders_api.py`, `sourceCode/BE/tests/test_audit_fixes.py`, `tests/conftest.py`

<a id="sourcecode-be-routers-reminders-py-reminderupsert"></a>
<!-- def: sourceCode/BE/routers/reminders.py::ReminderUpsert -->
### `ReminderUpsert`

`class ReminderUpsert(BaseModel)`

- **Mục đích.** Body đặt offset.
- **Input/Output (tự động dò).** Trường: `offset_minutes: int`.
- **Luồng xử lý.** 0..7 ngày.
- **Kiến thức cần học.** Validation.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/reminders.py:28](../../../sourceCode/BE/routers/reminders.py#L28)

<a id="sourcecode-be-routers-reminders-py-devicereport"></a>
<!-- def: sourceCode/BE/routers/reminders.py::DeviceReport -->
### `DeviceReport`

`class DeviceReport(BaseModel)`

- **Mục đích.** Báo cáo từ thiết bị.
- **Input/Output (tự động dò).** Trường: `at: datetime | None`. Method: `require_aware_timestamp`.
- **Luồng xử lý.** `at` tùy chọn.
- **Kiến thức cần học.** Đồng hồ thiết bị khác đồng hồ server.
- **Lỗi thường gặp.** Thời gian thiếu offset bị 422.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/reminders.py:32](../../../sourceCode/BE/routers/reminders.py#L32)

<a id="sourcecode-be-routers-reminders-py-devicereport-require_aware_timestamp"></a>
<!-- def: sourceCode/BE/routers/reminders.py::DeviceReport.require_aware_timestamp -->
### `DeviceReport.require_aware_timestamp`

`def require_aware_timestamp(cls, value: datetime | None) -> datetime | None`

- **Mục đích.** Bắt buộc `at` có múi giờ.
- **Input/Output (tự động dò).** Vào: `value` (`datetime | None`). Ra: `datetime | None`.
- **Luồng xử lý.** Validator.
- **Kiến thức cần học.** Aware datetime.
- **Lỗi thường gặp.** Gửi `2026-01-01T08:00:00` không offset.
- **Ném lỗi (tự động dò).** `ValueError('at must include a timezone offset')`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/reminders.py:37](../../../sourceCode/BE/routers/reminders.py#L37)

<a id="sourcecode-be-routers-reminders-py-reminderout"></a>
<!-- def: sourceCode/BE/routers/reminders.py::ReminderOut -->
### `ReminderOut`

`class ReminderOut(BaseModel)`

- **Mục đích.** Trạng thái nhắc.
- **Input/Output (tự động dò).** Trường: `reminder_id: int`, `event_id: int`, `offset_minutes: int`, `fire_at: str`, `scheduled_on_device_at: str | None`, `delivered_at: str | None`.
- **Luồng xử lý.** `fire_at` và 2 mốc thiết bị.
- **Kiến thức cần học.** DTO.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/reminders.py:44](../../../sourceCode/BE/routers/reminders.py#L44)

<a id="sourcecode-be-routers-reminders-py-reminderchange"></a>
<!-- def: sourceCode/BE/routers/reminders.py::ReminderChange -->
### `ReminderChange`

`class ReminderChange(BaseModel)`

- **Mục đích.** Chỉ thị cho điện thoại cập nhật/hủy báo cục bộ.
- **Input/Output (tự động dò).** Trường: `event_id: int`, `action: Literal['updated', 'cancelled']`, `offset_minutes: int`, `fire_at: str | None`, `previous_fire_at: str | None`.
- **Luồng xử lý.** `action` là `Literal["updated","cancelled"]`.
- **Kiến thức cần học.** `typing.Literal`.
- **Lỗi thường gặp.** Bỏ qua `previous_fire_at` khiến báo cũ còn sống.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/reminders.py:53](../../../sourceCode/BE/routers/reminders.py#L53)

<a id="sourcecode-be-routers-reminders-py-fire_time"></a>
<!-- def: sourceCode/BE/routers/reminders.py::fire_time -->
### `fire_time`

`def fire_time(start_utc: datetime, offset_minutes: int) -> str`

- **Mục đích.** Tính giờ báo từ giờ bắt đầu UTC naive.
- **Input/Output (tự động dò).** Vào: `start_utc` (`datetime`), `offset_minutes` (`int`). Ra: `str`.
- **Luồng xử lý.** Đổi sang VN rồi trừ offset, trả ISO.
- **Kiến thức cần học.** Datetime arithmetic.
- **Lỗi thường gặp.** Truyền giờ VN naive.
- **Gọi tới trong repo (tự động dò theo tên).** `from_db_to_vn`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/reminders.py:62](../../../sourceCode/BE/routers/reminders.py#L62)

<a id="sourcecode-be-routers-reminders-py-_audit"></a>
<!-- def: sourceCode/BE/routers/reminders.py::_audit -->
### `_audit`

`def _audit(action: str, reminder: Reminder, owner_id: int) -> None`

- **Mục đích.** Ghi một dòng audit.
- **Input/Output (tự động dò).** Vào: `action` (`str`), `reminder` (`Reminder`), `owner_id` (`int`). Ra: `None`.
- **Luồng xử lý.** Dưới lock, append JSON; lỗi đĩa chỉ cảnh báo.
- **Kiến thức cần học.** Append-only log.
- **Lỗi thường gặp.** Lock chỉ trong một process.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/reminders.py:67](../../../sourceCode/BE/routers/reminders.py#L67)

<a id="sourcecode-be-routers-reminders-py-scrub_user_reminder_audit"></a>
<!-- def: sourceCode/BE/routers/reminders.py::scrub_user_reminder_audit -->
### `scrub_user_reminder_audit`

`def scrub_user_reminder_audit(owner_id: int) -> int`

- **Mục đích.** Xóa bản ghi audit của một user (khi xóa tài khoản).
- **Input/Output (tự động dò).** Vào: `owner_id` (`int`). Ra: `int`.
- **Luồng xử lý.** Đọc, lọc theo `owner_id`, giữ dòng hỏng; ghi file tạm, `fsync`, `os.replace`; trả số dòng xóa.
- **Kiến thức cần học.** Atomic file replace; right to erasure.
- **Lỗi thường gặp.** Windows có thể từ chối `replace` khi file đang mở bởi chương trình khác.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/reminders.py:80](../../../sourceCode/BE/routers/reminders.py#L80)

<a id="sourcecode-be-routers-reminders-py-_get_event"></a>
<!-- def: sourceCode/BE/routers/reminders.py::_get_event -->
### `_get_event`

`def _get_event(db: Session, owner_id: int, event_id: int) -> Event`

- **Mục đích.** Event còn sống của owner hoặc 404.
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `owner_id` (`int`), `event_id` (`int`). Ra: `Event`.
- **Luồng xử lý.** Như ở router events.
- **Kiến thức cần học.** Anti-IDOR.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `active_events_stmt`
- **Ném lỗi (tự động dò).** `HTTPException(status.HTTP_404_NOT_FOUND, 'event not found')`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/reminders.py:120](../../../sourceCode/BE/routers/reminders.py#L120)

<a id="sourcecode-be-routers-reminders-py-_get_reminder"></a>
<!-- def: sourceCode/BE/routers/reminders.py::_get_reminder -->
### `_get_reminder`

`def _get_reminder(db: Session, owner_id: int, event_id: int) -> Reminder`

- **Mục đích.** Nhắc của event hoặc 404.
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `owner_id` (`int`), `event_id` (`int`). Ra: `Reminder`.
- **Luồng xử lý.** Kiểm event trước rồi tìm reminder theo owner.
- **Kiến thức cần học.** Kiểm sở hữu hai tầng.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_get_event`
- **Ném lỗi (tự động dò).** `HTTPException(status.HTTP_404_NOT_FOUND, 'reminder not found')`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/reminders.py:127](../../../sourceCode/BE/routers/reminders.py#L127)

<a id="sourcecode-be-routers-reminders-py-_out"></a>
<!-- def: sourceCode/BE/routers/reminders.py::_out -->
### `_out`

`def _out(reminder: Reminder, event: Event) -> ReminderOut`

- **Mục đích.** Ghép reminder + event thành DTO.
- **Input/Output (tự động dò).** Vào: `reminder` (`Reminder`), `event` (`Event`). Ra: `ReminderOut`.
- **Luồng xử lý.** Tính `fire_at`, đổi múi giờ các mốc.
- **Kiến thức cần học.** Serialization.
- **Lỗi thường gặp.** Mốc `None` phải được giữ `None`.
- **Gọi tới trong repo (tự động dò theo tên).** `from_db_to_vn`, `ReminderOut`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/reminders.py:135](../../../sourceCode/BE/routers/reminders.py#L135)

<a id="sourcecode-be-routers-reminders-py-upsert_reminder"></a>
<!-- def: sourceCode/BE/routers/reminders.py::upsert_reminder -->
### `upsert_reminder`

`def upsert_reminder(event_id: int, body: ReminderUpsert, db: Session=Depends(get_db), current_user: User=Depends(get_current_user)) -> ReminderOut`

- **Mục đích.** `PUT /{event_id}`.
- **Route (tự động dò).** `PUT /api/v1/reminders/{event_id}`
- **Input/Output (tự động dò).** Vào: `event_id` (`int`), `body` (`ReminderUpsert`), `db` (`Session`), `current_user` (`User`). Ra: `ReminderOut`.
- **Luồng xử lý.** Tạo hoặc sửa nhắc duy nhất; reset mốc thiết bị; xử lý đua bằng savepoint + `IntegrityError`; commit; audit.
- **Kiến thức cần học.** Idempotent PUT.
- **Lỗi thường gặp.** Quên reset mốc khiến báo cáo cũ che nhắc mới.
- **Gọi tới trong repo (tự động dò theo tên).** `_get_event`, `Reminder`, `commit`, `refresh`, `_audit`, `_out`
- **Test liên quan (tự động dò, 33).** `sourceCode/BE/tests/test_assistant_reminders_api.py::test_reminder_lifecycle_and_audit`, `sourceCode/BE/tests/test_assistant_reminders_api.py::test_reminder_idor_blocked`, `tests/test_ai_layer.py::test_AI17_reminder_lifecycle_is_audited`, `tests/test_ai_layer.py::test_AI18_reminders_are_owner_isolated`, `tests/test_ai_layer.py::test_AI19_reminder_offset_limits_and_missing_event`, `tests/test_ai_layer.py::test_AI20_deleted_event_disappears_from_reminder_audit` …
- **Vị trí.** [sourceCode/BE/routers/reminders.py:146](../../../sourceCode/BE/routers/reminders.py#L146)

<a id="sourcecode-be-routers-reminders-py-_report"></a>
<!-- def: sourceCode/BE/routers/reminders.py::_report -->
### `_report`

`def _report(field: str, action: str, event_id: int, body: DeviceReport, db: Session, user: User) -> ReminderOut`

- **Mục đích.** Dùng chung cho `scheduled` và `delivered`.
- **Input/Output (tự động dò).** Vào: `field` (`str`), `action` (`str`), `event_id` (`int`), `body` (`DeviceReport`), `db` (`Session`), `user` (`User`). Ra: `ReminderOut`.
- **Luồng xử lý.** `scheduled` được tự tạo nhắc 30 phút nếu chưa có; `delivered` yêu cầu nhắc tồn tại; `setattr` mốc thời gian; commit; audit.
- **Kiến thức cần học.** `setattr` theo tên cột.
- **Lỗi thường gặp.** Sai tên field chỉ tạo thuộc tính Python, không ghi DB.
- **Gọi tới trong repo (tự động dò theo tên).** `_get_event`, `Reminder`, `_get_reminder`, `to_db_utc`, `commit`, `refresh`, `_audit`, `_out`
- **Ném lỗi (tự động dò).** `HTTPException(status.HTTP_404_NOT_FOUND, 'reminder not found')`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/reminders.py:175](../../../sourceCode/BE/routers/reminders.py#L175)

<a id="sourcecode-be-routers-reminders-py-report_scheduled"></a>
<!-- def: sourceCode/BE/routers/reminders.py::report_scheduled -->
### `report_scheduled`

`def report_scheduled(event_id: int, body: DeviceReport, db: Session=Depends(get_db), current_user: User=Depends(get_current_user)) -> ReminderOut`

- **Mục đích.** `POST /{event_id}/scheduled`.
- **Route (tự động dò).** `POST /api/v1/reminders/{event_id}/scheduled`
- **Input/Output (tự động dò).** Vào: `event_id` (`int`), `body` (`DeviceReport`), `db` (`Session`), `current_user` (`User`). Ra: `ReminderOut`.
- **Luồng xử lý.** Gọi `_report` với `scheduled_on_device_at`.
- **Kiến thức cần học.** Ack từ thiết bị.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_report`
- **Test liên quan (tự động dò, 9).** `sourceCode/BE/tests/test_assistant_reminders_api.py::test_reminder_lifecycle_and_audit`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_reminder_scheduled_auto_creates_missing_and_preserves_idor`, `tests/test_ai_layer.py::test_AI17_reminder_lifecycle_is_audited`, `tests/test_e2e_student_journeys.py::test_E2E09_reminder_full_lifecycle`, `tests/test_reminders_audit.py::test_REM07_scheduled_on_device_recorded`, `tests/test_reminders_audit.py::test_REM08_delivered_recorded` …
- **Vị trí.** [sourceCode/BE/routers/reminders.py:199](../../../sourceCode/BE/routers/reminders.py#L199)

<a id="sourcecode-be-routers-reminders-py-report_delivered"></a>
<!-- def: sourceCode/BE/routers/reminders.py::report_delivered -->
### `report_delivered`

`def report_delivered(event_id: int, body: DeviceReport, db: Session=Depends(get_db), current_user: User=Depends(get_current_user)) -> ReminderOut`

- **Mục đích.** `POST /{event_id}/delivered`.
- **Route (tự động dò).** `POST /api/v1/reminders/{event_id}/delivered`
- **Input/Output (tự động dò).** Vào: `event_id` (`int`), `body` (`DeviceReport`), `db` (`Session`), `current_user` (`User`). Ra: `ReminderOut`.
- **Luồng xử lý.** Gọi `_report` với `delivered_at`.
- **Kiến thức cần học.** Ack hiển thị.
- **Lỗi thường gặp.** Gọi cho event không có nhắc nhận 404.
- **Gọi tới trong repo (tự động dò theo tên).** `_report`
- **Test liên quan (tự động dò, 12).** `sourceCode/BE/tests/test_assistant_reminders_api.py::test_reminder_lifecycle_and_audit`, `sourceCode/BE/tests/test_assistant_reminders_api.py::test_reminder_idor_blocked`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_event_patch_atomic_deadline_and_reminder_cleanup`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_reminder_scheduled_auto_creates_missing_and_preserves_idor`, `tests/test_ai_layer.py::test_AI17_reminder_lifecycle_is_audited`, `tests/test_ai_layer.py::test_AI18_reminders_are_owner_isolated` …
- **Vị trí.** [sourceCode/BE/routers/reminders.py:206](../../../sourceCode/BE/routers/reminders.py#L206)

<a id="sourcecode-be-routers-reminders-py-audit_trail"></a>
<!-- def: sourceCode/BE/routers/reminders.py::audit_trail -->
### `audit_trail`

`def audit_trail(db: Session=Depends(get_db), current_user: User=Depends(get_current_user)) -> list[ReminderOut]`

- **Mục đích.** `GET /audit`: danh sách nhắc của user kèm mốc.
- **Route (tự động dò).** `GET /api/v1/reminders/audit`
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `current_user` (`User`). Ra: `list[ReminderOut]`.
- **Luồng xử lý.** `JOIN` reminders với events, lọc owner cả hai bảng và `deleted_at`.
- **Kiến thức cần học.** SQL JOIN, ORDER BY.
- **Lỗi thường gặp.** Route tĩnh `/audit` không đụng `/{event_id}` vì khác method; nếu thêm `GET /{event_id}` phải để `/audit` khai báo trước.
- **Gọi tới trong repo (tự động dò theo tên).** `_out`
- **Test liên quan (tự động dò, 26).** `sourceCode/BE/tests/test_assistant_reminders_api.py::test_reminder_lifecycle_and_audit`, `sourceCode/BE/tests/test_assistant_reminders_api.py::test_reminder_idor_blocked`, `sourceCode/BE/tests/test_auth.py::test_security_password_policy_lockout_refresh_logout_and_change_password`, `sourceCode/BE/tests/test_auth.py::test_delete_account_hard_deletes_all_user_data_and_revokes_tokens`, `tests/test_ai_layer.py::test_AI17_reminder_lifecycle_is_audited`, `tests/test_ai_layer.py::test_AI18_reminders_are_owner_isolated` …
- **Vị trí.** [sourceCode/BE/routers/reminders.py:213](../../../sourceCode/BE/routers/reminders.py#L213)

<a id="sourcecode-be-routers-search-py"></a>
<!-- file: sourceCode/BE/routers/search.py -->
## `sourceCode/BE/routers/search.py`

**Vai trò.** `/api/v1/search`: tìm lịch (SQL + vector, không LLM), Q&A học vụ bằng RAG, upload tài liệu học vụ (admin), và tìm khung giờ trống. PIC chia: khoi (tìm kiếm), lam (free-slots).

**Phụ thuộc:** `services.search_engine`. **Client:** `FE/search_screen.py`.

**Biến môi trường:** `ENABLE_ACADEMIC_UPLOAD_API`, `ACADEMIC_KB_ADMIN_KEY`.

**Test:** `tests/test_be_ingestion_search.py`, `sourceCode/BE/tests/test_events_and_search_coverage.py`, `tests/test_search_schema.py`, `tests/test_free_slots_accuracy.py`.

**Kiến thức:** query string, hybrid search, RAG, citation, phân quyền admin bằng khóa header.

- **File:** [sourceCode/BE/routers/search.py](../../../sourceCode/BE/routers/search.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/services/search_engine.py`, `sourceCode/BE/services/security.py`
- **Được import bởi (tự động dò):** `sourceCode/BE/main.py`

<a id="sourcecode-be-routers-search-py-_coerce_vn_aware"></a>
<!-- def: sourceCode/BE/routers/search.py::_coerce_vn_aware -->
### `_coerce_vn_aware`

`def _coerce_vn_aware(dt: datetime | None) -> datetime | None`

- **Mục đích.** Chuẩn hóa datetime đầu vào về +07:00.
- **Input/Output (tự động dò).** Vào: `dt` (`datetime | None`). Ra: `datetime | None`.
- **Luồng xử lý.** `None` giữ nguyên; naive gắn VN; aware thì đổi múi.
- **Kiến thức cần học.** Dấu `+` trong query string phải encode `%2B`.
- **Lỗi thường gặp.** Offset `+07:00` không encode bị đọc thành khoảng trắng.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/search.py:33](../../../sourceCode/BE/routers/search.py#L33)

<a id="sourcecode-be-routers-search-py-schedulesearcheventout"></a>
<!-- def: sourceCode/BE/routers/search.py::ScheduleSearchEventOut -->
### `ScheduleSearchEventOut`

`class ScheduleSearchEventOut(BaseModel)`

- **Mục đích.** Một sự kiện trong kết quả tìm.
- **Input/Output (tự động dò).** Trường: `id: int | None`, `owner_id: int`, `course_id: int | None`, `task_id: int | None`, `proposal_id: int | None`, `title: str`, `room: str | None`, `kind: str`, `source: str`, `start_time: str`, `end_time: str`, `is_hard: bool`, `priority: int`, `is_important: bool`, `similarity_score: float`.
- **Luồng xử lý.** Đủ trường lịch và `similarity_score`.
- **Kiến thức cần học.** DTO có điểm xếp hạng.
- **Lỗi thường gặp.** `id` có thể `None` theo schema.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/search.py:55](../../../sourceCode/BE/routers/search.py#L55)

<a id="sourcecode-be-routers-search-py-schedulesearchresponse"></a>
<!-- def: sourceCode/BE/routers/search.py::ScheduleSearchResponse -->
### `ScheduleSearchResponse`

`class ScheduleSearchResponse(BaseModel)`

- **Mục đích.** Kết quả tìm lịch.
- **Input/Output (tự động dò).** Trường: `query: str`, `normalized_query: str`, `keywords: str`, `total: int`, `events: list[ScheduleSearchEventOut]`, `message: str | None`, `redirect_target: str | None`, `redirect_button_label: str | None`.
- **Luồng xử lý.** Truy vấn gốc, chuẩn hóa, từ khóa, danh sách, gợi ý chuyển tab.
- **Kiến thức cần học.** Trả cả dạng chuẩn hóa để debug.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/search.py:73](../../../sourceCode/BE/routers/search.py#L73)

<a id="sourcecode-be-routers-search-py-academicdocumentindexresponse"></a>
<!-- def: sourceCode/BE/routers/search.py::AcademicDocumentIndexResponse -->
### `AcademicDocumentIndexResponse`

`class AcademicDocumentIndexResponse(BaseModel)`

- **Mục đích.** Kết quả đánh chỉ mục tài liệu.
- **Input/Output (tự động dò).** Trường: `filename: str`, `chunks_indexed: int`.
- **Luồng xử lý.** `filename`, `chunks_indexed`.
- **Kiến thức cần học.** DTO.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/search.py:85](../../../sourceCode/BE/routers/search.py#L85)

<a id="sourcecode-be-routers-search-py-academicragrequest"></a>
<!-- def: sourceCode/BE/routers/search.py::AcademicRagRequest -->
### `AcademicRagRequest`

`class AcademicRagRequest(BaseModel)`

- **Mục đích.** Câu hỏi học vụ.
- **Input/Output (tự động dò).** Trường: `query: str`, `top_k: int`.
- **Luồng xử lý.** `query` <= 1000, `top_k` 1..10.
- **Kiến thức cần học.** top-k retrieval.
- **Lỗi thường gặp.** top_k lớn làm prompt dài hơn context của model.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/search.py:90](../../../sourceCode/BE/routers/search.py#L90)

<a id="sourcecode-be-routers-search-py-academiccitationout"></a>
<!-- def: sourceCode/BE/routers/search.py::AcademicCitationOut -->
### `AcademicCitationOut`

`class AcademicCitationOut(BaseModel)`

- **Mục đích.** Một trích dẫn nguồn.
- **Input/Output (tự động dò).** Trường: `source: str`, `text: str`, `score: float`.
- **Luồng xử lý.** `source`, `text`, `score`.
- **Kiến thức cần học.** Grounding.
- **Lỗi thường gặp.** UI không hiển thị nguồn làm mất khả năng kiểm chứng.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/search.py:95](../../../sourceCode/BE/routers/search.py#L95)

<a id="sourcecode-be-routers-search-py-academicragresponse"></a>
<!-- def: sourceCode/BE/routers/search.py::AcademicRagResponse -->
### `AcademicRagResponse`

`class AcademicRagResponse(BaseModel)`

- **Mục đích.** Câu trả lời RAG.
- **Input/Output (tự động dò).** Trường: `query: str`, `normalized_query: str`, `answer: str`, `message: str | None`, `citations: list[AcademicCitationOut]`, `fallback_mode: bool`, `redirect_target: str | None`, `redirect_button_label: str | None`.
- **Luồng xử lý.** `answer`, `citations`, `fallback_mode`, điều hướng.
- **Kiến thức cần học.** Phân biệt câu trả lời sinh ra và trích đoạn fallback.
- **Lỗi thường gặp.** Coi fallback như câu trả lời của LLM.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/search.py:101](../../../sourceCode/BE/routers/search.py#L101)

<a id="sourcecode-be-routers-search-py-search_schedule_events"></a>
<!-- def: sourceCode/BE/routers/search.py::search_schedule_events -->
### `search_schedule_events`

`def search_schedule_events(q: str=Query(default='', max_length=500, description="search query (e.g. 'toán', 'xstk ngày mai')"), kind: EventKind | None=Query(default=None, description='optional exact EventKind filter'), start_from: datetime | None=Query(default=None, description='optional start bound in iso8601'), end_until: datetime | None=Query(default=None, description='optional end bound in iso8601'), room: str | None=Query(default=None, max_length=100, description='optional room substring filter'), top_k: int=Query(default=50, ge=1, le=200, description='maximum number of matching events'), db: Session=Depends(get_db), current_user: User=Depends(get_current_user)) -> ScheduleSearchResponse`

- **Mục đích.** `GET /events` tìm lịch.
- **Route (tự động dò).** `GET /api/v1/search/events`
- **Input/Output (tự động dò).** Vào: `q` (`str`), `kind` (`EventKind | None`), `start_from` (`datetime | None`), `end_until` (`datetime | None`), `room` (`str | None`), `top_k` (`int`), `db` (`Session`), `current_user` (`User`). Ra: `ScheduleSearchResponse`.
- **Luồng xử lý.** Kiểm cửa sổ; `optimize_search_query`; nếu là lệnh xếp lịch thì trả redirect `chat_home`; tham số tường minh đè filter suy ra; `execute_local_search` rồi `verify_and_format_search_results`.
- **Kiến thức cần học.** Query understanding, lọc theo owner.
- **Lỗi thường gặp.** `kind` tường minh luôn thắng suy luận.
- **Gọi tới trong repo (tự động dò theo tên).** `_coerce_vn_aware`, `optimize_search_query`, `is_scheduling_command`, `ScheduleSearchResponse`, `execute_local_search`, `verify_and_format_search_results`, `ScheduleSearchEventOut`
- **Ném lỗi (tự động dò).** `HTTPException(status_code=_HTTP_422_UNPROCESSABLE, detail='end_until …`
- **Test liên quan (tự động dò, 10).** `sourceCode/BE/tests/test_audit_fixes.py::test_a1_a2_debug_endpoint_gated_and_500_sanitized`, `sourceCode/BE/tests/test_audit_fixes.py::test_b5_b6_c1_c2_normalizer_search_rag_and_nlu_budget`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_search_events_filters_semantic_and_b16_redirect`, `tests/test_be_ingestion_search.py::test_BE41_deadline_words_find_deadline_events`, `tests/test_be_ingestion_search.py::test_BE42_a_day_query_returns_that_days_events`, `tests/test_e2e_student_journeys.py::test_E2E15_search_events_by_date_range` …
- **Vị trí.** [sourceCode/BE/routers/search.py:113](../../../sourceCode/BE/routers/search.py#L113)

<a id="sourcecode-be-routers-search-py-upload_academic_document"></a>
<!-- def: sourceCode/BE/routers/search.py::upload_academic_document -->
### `upload_academic_document`

`async def upload_academic_document(file: UploadFile=File(..., description='academic pdf, markdown, text, or image file'), x_admin_key: str | None=Header(default=None, alias='X-Admin-Key'), current_user: User=Depends(get_current_user)) -> AcademicDocumentIndexResponse`

- **Mục đích.** `POST /academic/documents` (chỉ admin).
- **Route (tự động dò).** `POST /api/v1/search/academic/documents`
- **Input/Output (tự động dò).** Vào: `file` (`UploadFile`), `x_admin_key` (`str | None`), `current_user` (`User`). Ra: `AcademicDocumentIndexResponse`.
- **Luồng xử lý.** Cần user đăng nhập **và** header `X-Admin-Key` khớp (so constant-time); tắt được bằng env; giới hạn 10 MB; nạp trong threadpool; `ValueError` thành 422.
- **Kiến thức cần học.** Shared knowledge base là mục tiêu poisoning nên phải khóa.
- **Lỗi thường gặp.** Chưa đặt `ACADEMIC_KB_ADMIN_KEY` thì luôn 403 (mặc định an toàn).
- **Gọi tới trong repo (tự động dò theo tên).** `AcademicDocumentIndexResponse`
- **Ném lỗi (tự động dò).** `HTTPException(status_code=_HTTP_422_UNPROCESSABLE, detail=str(exc))`; `HTTPException(status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE, d…`; `HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail='admin pr…`
- **Test liên quan (tự động dò, 4).** `sourceCode/BE/tests/test_ai_endpoints_audit.py::test_feature1_academic_rag_structured_vector_redirect_empty_and_fallback`, `sourceCode/BE/tests/test_audit_fixes.py::test_a6_a7_a10_auth_422_admin_kb_guard_and_delete_scrub`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_academic_rag_b17_refusal_clears_citations_and_upload_validation`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_academic_rag_vietnamese_vs_english_bilingual_policy`
- **Vị trí.** [sourceCode/BE/routers/search.py:177](../../../sourceCode/BE/routers/search.py#L177)

<a id="sourcecode-be-routers-search-py-ask_academic_kb_endpoint"></a>
<!-- def: sourceCode/BE/routers/search.py::ask_academic_kb_endpoint -->
### `ask_academic_kb_endpoint`

`def ask_academic_kb_endpoint(body: AcademicRagRequest, db: Session=Depends(get_db), current_user: User=Depends(get_current_user)) -> AcademicRagResponse`

- **Mục đích.** `POST /academic/ask` hỏi đáp RAG.
- **Route (tự động dò).** `POST /api/v1/search/academic/ask`
- **Input/Output (tự động dò).** Vào: `body` (`AcademicRagRequest`), `db` (`Session`), `current_user` (`User`). Ra: `AcademicRagResponse`.
- **Luồng xử lý.** Gọi `ask_academic_knowledge_base`; nếu fallback thì commit để lưu `ai_error_logs`.
- **Kiến thức cần học.** Transaction chỉ commit khi cần ghi log.
- **Lỗi thường gặp.** Bỏ commit làm mất log lỗi.
- **Gọi tới trong repo (tự động dò theo tên).** `ask_academic_knowledge_base`, `commit`, `AcademicRagResponse`
- **Test liên quan (tự động dò, 3).** `sourceCode/BE/tests/test_ai_endpoints_audit.py::test_feature1_academic_rag_structured_vector_redirect_empty_and_fallback`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_academic_rag_b17_refusal_clears_citations_and_upload_validation`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_academic_rag_vietnamese_vs_english_bilingual_policy`
- **Vị trí.** [sourceCode/BE/routers/search.py:219](../../../sourceCode/BE/routers/search.py#L219)

<a id="sourcecode-be-routers-search-py-freeslotsrequest"></a>
<!-- def: sourceCode/BE/routers/search.py::FreeSlotsRequest -->
### `FreeSlotsRequest`

`class FreeSlotsRequest(BaseModel)`

- **Mục đích.** Yêu cầu tìm giờ trống.
- **Input/Output (tự động dò).** Trường: `window_start: datetime`, `window_end: datetime`, `duration_minutes: int`, `respect_preferences: bool`.
- **Luồng xử lý.** Cửa sổ, thời lượng 15..720, có tôn trọng tùy chọn người dùng.
- **Kiến thức cần học.** Validation.
- **Lỗi thường gặp.** Cửa sổ quá rộng tạo nhiều kết quả.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/search.py:247](../../../sourceCode/BE/routers/search.py#L247)

<a id="sourcecode-be-routers-search-py-timeslotout"></a>
<!-- def: sourceCode/BE/routers/search.py::TimeSlotOut -->
### `TimeSlotOut`

`class TimeSlotOut(BaseModel)`

- **Mục đích.** Khung trống.
- **Input/Output (tự động dò).** Trường: `start_time: str`, `end_time: str`, `duration_minutes: int`.
- **Luồng xử lý.** Giờ ISO và số phút.
- **Kiến thức cần học.** DTO.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/search.py:254](../../../sourceCode/BE/routers/search.py#L254)

<a id="sourcecode-be-routers-search-py-freeslotsresponse"></a>
<!-- def: sourceCode/BE/routers/search.py::FreeSlotsResponse -->
### `FreeSlotsResponse`

`class FreeSlotsResponse(BaseModel)`

- **Mục đích.** Danh sách khung trống.
- **Input/Output (tự động dò).** Trường: `total: int`, `available_slots: list[TimeSlotOut]`.
- **Luồng xử lý.** `total`, `available_slots`.
- **Kiến thức cần học.** DTO.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/search.py:260](../../../sourceCode/BE/routers/search.py#L260)

<a id="sourcecode-be-routers-search-py-search_free_time_slots"></a>
<!-- def: sourceCode/BE/routers/search.py::search_free_time_slots -->
### `search_free_time_slots`

`def search_free_time_slots(body: FreeSlotsRequest, db: Session=Depends(get_db), current_user: User=Depends(get_current_user)) -> FreeSlotsResponse`

- **Mục đích.** `POST /free-slots`.
- **Route (tự động dò).** `POST /api/v1/search/free-slots`
- **Input/Output (tự động dò).** Vào: `body` (`FreeSlotsRequest`), `db` (`Session`), `current_user` (`User`). Ra: `FreeSlotsResponse`.
- **Luồng xử lý.** Chuẩn hóa giờ; `end > start` (422); gọi engine; trả giờ VN.
- **Kiến thức cần học.** Thuật toán sort-and-sweep (xem `services/validator.py`).
- **Lỗi thường gặp.** Nhầm `duration_minutes` của kết quả (độ dài cả khoảng) với thời lượng yêu cầu.
- **Gọi tới trong repo (tự động dò theo tên).** `_coerce_vn_aware`, `find_user_free_slots`, `TimeSlotOut`, `from_db_to_vn`, `duration_minutes`, `FreeSlotsResponse`
- **Ném lỗi (tự động dò).** `HTTPException(status_code=_HTTP_422_UNPROCESSABLE, detail='window_end…`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_search_events_filters_semantic_and_b16_redirect`
- **Vị trí.** [sourceCode/BE/routers/search.py:266](../../../sourceCode/BE/routers/search.py#L266)

<a id="sourcecode-be-routers-tasks-py"></a>
<!-- file: sourceCode/BE/routers/tasks.py -->
## `sourceCode/BE/routers/tasks.py`

**Vai trò.** `/api/v1/tasks`: tạo task linh hoạt, liệt kê theo hàng đợi ưu tiên, đổi ưu tiên, soft delete, xếp lịch hàng loạt. PIC: lam.

**Phụ thuộc:** `services.proposals` (`sort_queue`, `schedule_pending_tasks`), `services.nlu.rule_based_understand`, `routers.proposals`. **Test:** `tests/test_priority_queue.py`, `tests/test_split_task.py`.

**Kiến thức:** priority queue, soft delete, response lồng nhau.

- **File:** [sourceCode/BE/routers/tasks.py](../../../sourceCode/BE/routers/tasks.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/routers/proposals.py`, `sourceCode/BE/services/proposals.py`, `sourceCode/BE/services/nlu.py`, `sourceCode/BE/services/security.py`
- **Được import bởi (tự động dò):** `sourceCode/BE/main.py`

<a id="sourcecode-be-routers-tasks-py-taskcreate"></a>
<!-- def: sourceCode/BE/routers/tasks.py::TaskCreate -->
### `TaskCreate`

`class TaskCreate(BaseModel)`

- **Mục đích.** Body tạo task.
- **Input/Output (tự động dò).** Trường: `title: str`, `duration_minutes: int`, `priority: int | None`, `description: str | None`.
- **Luồng xử lý.** `duration_minutes` 15..720; priority tùy chọn.
- **Kiến thức cần học.** Ràng buộc phía API chặt hơn DB.
- **Lỗi thường gặp.** Thời lượng không chia hết 15 vẫn qua schema.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/tasks.py:19](../../../sourceCode/BE/routers/tasks.py#L19)

<a id="sourcecode-be-routers-tasks-py-priorityupdate"></a>
<!-- def: sourceCode/BE/routers/tasks.py::PriorityUpdate -->
### `PriorityUpdate`

`class PriorityUpdate(BaseModel)`

- **Mục đích.** Body đổi ưu tiên.
- **Input/Output (tự động dò).** Trường: `priority: int`.
- **Luồng xử lý.** 1..3.
- **Kiến thức cần học.** Validation.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/tasks.py:26](../../../sourceCode/BE/routers/tasks.py#L26)

<a id="sourcecode-be-routers-tasks-py-taskout"></a>
<!-- def: sourceCode/BE/routers/tasks.py::TaskOut -->
### `TaskOut`

`class TaskOut(BaseModel)`

- **Mục đích.** Task trả về client.
- **Input/Output (tự động dò).** Trường: `id: int`, `title: str`, `duration_minutes: int`, `priority: int`, `priority_source: str`, `status: str`.
- **Luồng xử lý.** Enum được đổi thành chuỗi.
- **Kiến thức cần học.** DTO.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/tasks.py:30](../../../sourceCode/BE/routers/tasks.py#L30)

<a id="sourcecode-be-routers-tasks-py-schedulerequest"></a>
<!-- def: sourceCode/BE/routers/tasks.py::ScheduleRequest -->
### `ScheduleRequest`

`class ScheduleRequest(BaseModel)`

- **Mục đích.** Cửa sổ ngày cần xếp (tùy chọn).
- **Input/Output (tự động dò).** Trường: `window_start: date | None`, `window_end: date | None`. Method: `validate_window_order`.
- **Luồng xử lý.** Hai `date`.
- **Kiến thức cần học.** `model_validator(mode="after")`.
- **Lỗi thường gặp.** Hiểu `window_end` là loại trừ trong khi mô tả là bao gồm.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/tasks.py:39](../../../sourceCode/BE/routers/tasks.py#L39)

<a id="sourcecode-be-routers-tasks-py-schedulerequest-validate_window_order"></a>
<!-- def: sourceCode/BE/routers/tasks.py::ScheduleRequest.validate_window_order -->
### `ScheduleRequest.validate_window_order`

`def validate_window_order(self) -> 'ScheduleRequest'`

- **Mục đích.** Chặn `window_end < window_start`.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `'ScheduleRequest'`.
- **Luồng xử lý.** Ném `ValueError` thành 422.
- **Kiến thức cần học.** Cross-field validation.
- **Lỗi thường gặp.** Quên `return self`.
- **Ném lỗi (tự động dò).** `ValueError('window_end must not be earlier than window_start')`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/tasks.py:44](../../../sourceCode/BE/routers/tasks.py#L44)

<a id="sourcecode-be-routers-tasks-py-unscheduledout"></a>
<!-- def: sourceCode/BE/routers/tasks.py::UnscheduledOut -->
### `UnscheduledOut`

`class UnscheduledOut(BaseModel)`

- **Mục đích.** Task không xếp được kèm lý do.
- **Input/Output (tự động dò).** Trường: `task: TaskOut`, `reason: str`.
- **Luồng xử lý.** `task`, `reason`.
- **Kiến thức cần học.** Báo lỗi từng phần (partial success).
- **Lỗi thường gặp.** UI bỏ qua danh sách này khiến người dùng tưởng đã xếp hết.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/tasks.py:51](../../../sourceCode/BE/routers/tasks.py#L51)

<a id="sourcecode-be-routers-tasks-py-scheduleresponse"></a>
<!-- def: sourceCode/BE/routers/tasks.py::ScheduleResponse -->
### `ScheduleResponse`

`class ScheduleResponse(BaseModel)`

- **Mục đích.** Kết quả xếp lịch hàng loạt.
- **Input/Output (tự động dò).** Trường: `proposals: list[ProposalOut]`, `unscheduled: list[UnscheduledOut]`.
- **Luồng xử lý.** `proposals` theo thứ tự ưu tiên và `unscheduled`.
- **Kiến thức cần học.** Response tổng hợp.
- **Lỗi thường gặp.** Như trên.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/tasks.py:56](../../../sourceCode/BE/routers/tasks.py#L56)

<a id="sourcecode-be-routers-tasks-py-task_out"></a>
<!-- def: sourceCode/BE/routers/tasks.py::task_out -->
### `task_out`

`def task_out(t: Task) -> TaskOut`

- **Mục đích.** ORM sang DTO.
- **Input/Output (tự động dò).** Vào: `t` (`Task`). Ra: `TaskOut`.
- **Luồng xử lý.** Copy trường.
- **Kiến thức cần học.** Mapping.
- **Lỗi thường gặp.** Task chưa flush có `id=None`.
- **Gọi tới trong repo (tự động dò theo tên).** `TaskOut`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/tasks.py:61](../../../sourceCode/BE/routers/tasks.py#L61)

<a id="sourcecode-be-routers-tasks-py-_own_task"></a>
<!-- def: sourceCode/BE/routers/tasks.py::_own_task -->
### `_own_task`

`def _own_task(db: Session, user_id: int, task_id: int) -> Task`

- **Mục đích.** Lấy task của owner hoặc 404.
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `user_id` (`int`), `task_id` (`int`). Ra: `Task`.
- **Luồng xử lý.** `active_tasks_stmt(...).where(id)`.
- **Kiến thức cần học.** Anti-IDOR.
- **Lỗi thường gặp.** Như `_get_event`.
- **Gọi tới trong repo (tự động dò theo tên).** `active_tasks_stmt`
- **Ném lỗi (tự động dò).** `HTTPException(404, 'task not found')`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/routers/tasks.py:66](../../../sourceCode/BE/routers/tasks.py#L66)

<a id="sourcecode-be-routers-tasks-py-create_task"></a>
<!-- def: sourceCode/BE/routers/tasks.py::create_task -->
### `create_task`

`def create_task(body: TaskCreate, db: Session=Depends(get_db), user: User=Depends(get_current_user))`

- **Mục đích.** `POST /api/v1/tasks`.
- **Route (tự động dò).** `POST /api/v1/tasks`
- **Input/Output (tự động dò).** Vào: `body` (`TaskCreate`), `db` (`Session`), `user` (`User`). Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Priority người dùng, nếu không thì suy từ tiêu đề bằng luật (nguồn AI), cuối cùng 3 (DEFAULT).
- **Kiến thức cần học.** Rule-based NLU, provenance.
- **Lỗi thường gặp.** Tiêu đề toàn khoảng trắng qua `min_length` rồi bị strip thành rỗng.
- **Gọi tới trong repo (tự động dò theo tên).** `rule_based_understand`, `Task`, `commit`, `task_out`
- **Test liên quan (tự động dò, 1).** `tests/test_priority2_fixes.py::test_P2F06_pending_suggestions_are_listed_for_their_owner_until_answered`
- **Vị trí.** [sourceCode/BE/routers/tasks.py:74](../../../sourceCode/BE/routers/tasks.py#L74)

<a id="sourcecode-be-routers-tasks-py-list_tasks"></a>
<!-- def: sourceCode/BE/routers/tasks.py::list_tasks -->
### `list_tasks`

`def list_tasks(db: Session=Depends(get_db), user: User=Depends(get_current_user))`

- **Mục đích.** `GET /api/v1/tasks`.
- **Route (tự động dò).** `GET /api/v1/tasks`
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `user` (`User`). Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Lấy hết task còn sống rồi `sort_queue`.
- **Kiến thức cần học.** Sắp xếp ở ứng dụng thay vì SQL.
- **Lỗi thường gặp.** Không phân trang.
- **Gọi tới trong repo (tự động dò theo tên).** `task_out`, `sort_queue`, `active_tasks_stmt`
- **Test liên quan (tự động dò, 3).** `tests/test_be_oauth.py::test_OA04_second_login_reuses_the_account_and_token_works`, `tests/test_be_scheduling.py::test_SC07_task_list_is_in_queue_order`, `tests/test_be_scheduling.py::test_SC10_tasks_are_private_and_soft_deleted`
- **Vị trí.** [sourceCode/BE/routers/tasks.py:90](../../../sourceCode/BE/routers/tasks.py#L90)

<a id="sourcecode-be-routers-tasks-py-set_priority"></a>
<!-- def: sourceCode/BE/routers/tasks.py::set_priority -->
### `set_priority`

`def set_priority(task_id: int, body: PriorityUpdate, db: Session=Depends(get_db), user: User=Depends(get_current_user))`

- **Mục đích.** `PATCH /{id}`.
- **Route (tự động dò).** `PATCH /api/v1/tasks/{task_id}`
- **Input/Output (tự động dò).** Vào: `task_id` (`int`), `body` (`PriorityUpdate`), `db` (`Session`), `user` (`User`). Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Ghi priority, `priority_source=USER`.
- **Kiến thức cần học.** Người dùng đè AI.
- **Lỗi thường gặp.** Proposal đã tạo không tự xếp lại.
- **Gọi tới trong repo (tự động dò theo tên).** `_own_task`, `commit`, `task_out`
- **Test liên quan (tự động dò, 1).** `tests/test_be_scheduling.py::test_SC10_tasks_are_private_and_soft_deleted`
- **Vị trí.** [sourceCode/BE/routers/tasks.py:96](../../../sourceCode/BE/routers/tasks.py#L96)

<a id="sourcecode-be-routers-tasks-py-delete_task"></a>
<!-- def: sourceCode/BE/routers/tasks.py::delete_task -->
### `delete_task`

`def delete_task(task_id: int, db: Session=Depends(get_db), user: User=Depends(get_current_user))`

- **Mục đích.** `DELETE /{id}` soft delete.
- **Route (tự động dò).** `DELETE /api/v1/tasks/{task_id}`
- **Input/Output (tự động dò).** Vào: `task_id` (`int`), `db` (`Session`), `user` (`User`). Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Đặt `deleted_at`.
- **Kiến thức cần học.** Soft delete.
- **Lỗi thường gặp.** Không tự đụng tới event/proposal liên quan.
- **Gọi tới trong repo (tự động dò theo tên).** `_own_task`, `commit`
- **Test liên quan (tự động dò, 2).** `tests/test_be_scheduling.py::test_SC10_tasks_are_private_and_soft_deleted`, `tests/test_priority2_fixes.py::test_P2F06_pending_suggestions_are_listed_for_their_owner_until_answered`
- **Vị trí.** [sourceCode/BE/routers/tasks.py:104](../../../sourceCode/BE/routers/tasks.py#L104)

<a id="sourcecode-be-routers-tasks-py-schedule"></a>
<!-- def: sourceCode/BE/routers/tasks.py::schedule -->
### `schedule`

`def schedule(body: ScheduleRequest, db: Session=Depends(get_db), user: User=Depends(get_current_user))`

- **Mục đích.** `POST /schedule` xếp mọi task pending.
- **Route (tự động dò).** `POST /api/v1/tasks/schedule`
- **Input/Output (tự động dò).** Vào: `body` (`ScheduleRequest`), `db` (`Session`), `user` (`User`). Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Abandon proposal đang chờ; gọi service với `now` UTC và cửa sổ; commit; trả đề xuất và task trượt.
- **Kiến thức cần học.** Orchestration mỏng, logic ở service.
- **Lỗi thường gặp.** Người dùng mất đề xuất cũ khi gọi.
- **Gọi tới trong repo (tự động dò theo tên).** `abandon_pending_proposals`, `schedule_pending_tasks`, `commit`, `ScheduleResponse`, `proposal_out`, `UnscheduledOut`, `task_out`
- **Test liên quan (tự động dò, 4).** `tests/test_be_scheduling.py::test_SC08_schedule_serves_high_priority_first_and_drops_the_lowest`, `tests/test_be_scheduling.py::test_SC09_scheduled_tasks_are_not_scheduled_twice`, `tests/test_priority2_fixes.py::test_P2F06_pending_suggestions_are_listed_for_their_owner_until_answered`, `tests/test_priority2_fixes.py::test_P2F09_a_reminder_is_shown_once_whoever_fires_first`
- **Vị trí.** [sourceCode/BE/routers/tasks.py:112](../../../sourceCode/BE/routers/tasks.py#L112)
