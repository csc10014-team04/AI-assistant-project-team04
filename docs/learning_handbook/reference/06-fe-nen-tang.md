# Frontend: khởi động, API client, lưu trữ, nhắc lịch

[Về mục lục](../README.md) · [Bảng đối chiếu](../90-doi-chieu.md)

> Phần ghi **(tự động dò)** do script sinh từ mã bằng `ast`; phần còn lại viết tay sau khi đọc mã. Sinh lại: `python docs/learning_handbook/tools/build.py`.

## Mục lục trang

- [`sourceCode/FE/alarm_queue.py`](#sourcecode-fe-alarm_queue-py) (12 định nghĩa)
- [`sourceCode/FE/api_client.py`](#sourcecode-fe-api_client-py) (78 định nghĩa)
- [`sourceCode/FE/event_store.py`](#sourcecode-fe-event_store-py) (20 định nghĩa)
- [`sourceCode/FE/fallback.py`](#sourcecode-fe-fallback-py) (13 định nghĩa)
- [`sourceCode/FE/main.py`](#sourcecode-fe-main-py) (5 định nghĩa)
- [`sourceCode/FE/mock_data.py`](#sourcecode-fe-mock_data-py)
- [`sourceCode/FE/notifier.py`](#sourcecode-fe-notifier-py) (33 định nghĩa)
- [`sourceCode/FE/oauth_flow.py`](#sourcecode-fe-oauth_flow-py) (12 định nghĩa)
- [`sourceCode/FE/screen_manager.py`](#sourcecode-fe-screen_manager-py) (3 định nghĩa)
- [`sourceCode/FE/secure_store.py`](#sourcecode-fe-secure_store-py) (8 định nghĩa)
- [`sourceCode/FE/service/main.py`](#sourcecode-fe-service-main-py) (4 định nghĩa)

<a id="sourcecode-fe-alarm_queue-py"></a>
<!-- file: sourceCode/FE/alarm_queue.py -->
## `sourceCode/FE/alarm_queue.py`

**Vai trò.** Hàng đợi báo thức dạng 2 file JSON (`alarm_queue.json`, `alarm_delivered.json`) dùng chung giữa tiến trình app và Android service, có lockfile. Thuần Python.

**Được dùng bởi:** `notifier.py`, `service/main.py`. **Test:** `tests/test_fe_notifier.py`.

**Kiến thức:** IPC qua file, khóa bằng `O_CREAT|O_EXCL`, stale lock, ghi nguyên tử, at-most-once delivery, epoch time.

- **File:** [sourceCode/FE/alarm_queue.py](../../../sourceCode/FE/alarm_queue.py)
- **Được import bởi (tự động dò):** `sourceCode/FE/notifier.py`, `sourceCode/FE/service/main.py`

<a id="sourcecode-fe-alarm_queue-py-_locked"></a>
<!-- def: sourceCode/FE/alarm_queue.py::_locked -->
### `_locked`

`def _locked(queue_path: str)`

- **Mục đích.** Khóa liên tiến trình.
- **Input/Output (tự động dò).** Vào: `queue_path` (`str`). Ra: generator.
- **Luồng xử lý.** Tạo file lock độc quyền; lock cũ quá 5 s bị xóa; chờ tối đa 2 s rồi `TimeoutError`; luôn giải phóng.
- **Kiến thức cần học.** Mutex bằng filesystem.
- **Lỗi thường gặp.** Tiến trình chậm hơn 5 s có thể bị cướp khóa.
- **Gọi tới trong repo (tự động dò theo tên).** `remove`
- **Ném lỗi (tự động dò).** `TimeoutError(f'alarm queue is locked: {lock}')`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/alarm_queue.py:24](../../../sourceCode/FE/alarm_queue.py#L24)

<a id="sourcecode-fe-alarm_queue-py-_delivered_path"></a>
<!-- def: sourceCode/FE/alarm_queue.py::_delivered_path -->
### `_delivered_path`

`def _delivered_path(queue_path: str) -> str`

- **Mục đích.** Đường dẫn file đã giao.
- **Input/Output (tự động dò).** Vào: `queue_path` (`str`). Ra: `str`.
- **Luồng xử lý.** Cùng thư mục queue.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/alarm_queue.py:51](../../../sourceCode/FE/alarm_queue.py#L51)

<a id="sourcecode-fe-alarm_queue-py-_read"></a>
<!-- def: sourceCode/FE/alarm_queue.py::_read -->
### `_read`

`def _read(path: str) -> list[dict]`

- **Mục đích.** Đọc danh sách dict.
- **Input/Output (tự động dò).** Vào: `path` (`str`). Ra: `list[dict]`.
- **Luồng xử lý.** Lỗi/không phải list thì rỗng.
- **Kiến thức cần học.** Phòng thủ.
- **Lỗi thường gặp.** File hỏng bị coi rỗng và lần ghi sau đè mất.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/alarm_queue.py:55](../../../sourceCode/FE/alarm_queue.py#L55)

<a id="sourcecode-fe-alarm_queue-py-_write"></a>
<!-- def: sourceCode/FE/alarm_queue.py::_write -->
### `_write`

`def _write(path: str, items: list[dict]) -> None`

- **Mục đích.** Ghi nguyên tử.
- **Input/Output (tự động dò).** Vào: `path` (`str`), `items` (`list[dict]`). Ra: `None`.
- **Luồng xử lý.** File tạm theo pid, `os.replace`.
- **Kiến thức cần học.** Atomic rename.
- **Lỗi thường gặp.** Không `fsync`.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/alarm_queue.py:64](../../../sourceCode/FE/alarm_queue.py#L64)

<a id="sourcecode-fe-alarm_queue-py-_same"></a>
<!-- def: sourceCode/FE/alarm_queue.py::_same -->
### `_same`

`def _same(item: dict, event_id: int, fire_at_epoch: float) -> bool`

- **Mục đích.** Hai bản ghi cùng một lần báo.
- **Input/Output (tự động dò).** Vào: `item` (`dict`), `event_id` (`int`), `fire_at_epoch` (`float`). Ra: `bool`.
- **Luồng xử lý.** Cùng event và epoch lệch < 1 s.
- **Kiến thức cần học.** So float có dung sai.
- **Lỗi thường gặp.** So `==` float.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/alarm_queue.py:71](../../../sourceCode/FE/alarm_queue.py#L71)

<a id="sourcecode-fe-alarm_queue-py-pending"></a>
<!-- def: sourceCode/FE/alarm_queue.py::pending -->
### `pending`

`def pending(queue_path: str) -> list[dict]`

- **Mục đích.** Danh sách đang chờ.
- **Input/Output (tự động dò).** Vào: `queue_path` (`str`). Ra: `list[dict]`.
- **Luồng xử lý.** Đọc không khóa.
- **Kiến thức cần học.** Đọc nhờ ghi nguyên tử.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_read`
- **Test liên quan (tự động dò, 2).** `tests/test_priority2_fixes.py::test_P2F08_the_alarm_queue_hands_each_due_alarm_to_one_reader`, `tests/test_priority2_fixes.py::test_P2F10_service_deliveries_are_reported_with_their_time_and_not_repeated`
- **Vị trí.** [sourceCode/FE/alarm_queue.py:75](../../../sourceCode/FE/alarm_queue.py#L75)

<a id="sourcecode-fe-alarm_queue-py-put"></a>
<!-- def: sourceCode/FE/alarm_queue.py::put -->
### `put`

`def put(queue_path: str, alarm: dict) -> None`

- **Mục đích.** Thêm/thay báo của một event.
- **Input/Output (tự động dò).** Vào: `queue_path` (`str`), `alarm` (`dict`). Ra: `None`.
- **Luồng xử lý.** Khóa, lọc, thêm.
- **Kiến thức cần học.** Upsert.
- **Lỗi thường gặp.** Một event chỉ một báo.
- **Gọi tới trong repo (tự động dò theo tên).** `_locked`, `_read`, `_write`
- **Test liên quan (tự động dò, 3).** `tests/test_priority2_fixes.py::test_P2F03_a_replacing_import_returns_the_alarms_of_removed_classes`, `tests/test_priority2_fixes.py::test_P2F08_the_alarm_queue_hands_each_due_alarm_to_one_reader`, `tests/test_priority2_fixes.py::test_P2F10_service_deliveries_are_reported_with_their_time_and_not_repeated`
- **Vị trí.** [sourceCode/FE/alarm_queue.py:79](../../../sourceCode/FE/alarm_queue.py#L79)

<a id="sourcecode-fe-alarm_queue-py-remove"></a>
<!-- def: sourceCode/FE/alarm_queue.py::remove -->
### `remove`

`def remove(queue_path: str, event_id: int) -> bool`

- **Mục đích.** Xóa báo.
- **Input/Output (tự động dò).** Vào: `queue_path` (`str`), `event_id` (`int`). Ra: `bool`.
- **Luồng xử lý.** Trả `True` nếu có xóa.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_locked`, `_read`, `_write`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/alarm_queue.py:86](../../../sourceCode/FE/alarm_queue.py#L86)

<a id="sourcecode-fe-alarm_queue-py-claim_due"></a>
<!-- def: sourceCode/FE/alarm_queue.py::claim_due -->
### `claim_due`

`def claim_due(queue_path: str, now_epoch: float) -> list[dict]`

- **Mục đích.** Lấy các báo đến hạn và ghi nhận đã giao trong cùng khóa.
- **Input/Output (tự động dò).** Vào: `queue_path` (`str`), `now_epoch` (`float`). Ra: `list[dict]`.
- **Luồng xử lý.** Lọc theo epoch; ghi lại queue; log tối đa 100.
- **Kiến thức cần học.** Claim để tránh hiển thị trùng.
- **Lỗi thường gặp.** Crash sau claim trước khi hiện thì mất báo, trừ khi gọi `forget_delivered`.
- **Gọi tới trong repo (tự động dò theo tên).** `_locked`, `_read`, `_write`, `_delivered_path`
- **Test liên quan (tự động dò, 3).** `tests/test_priority2_fixes.py::test_P2F08_the_alarm_queue_hands_each_due_alarm_to_one_reader`, `tests/test_priority2_fixes.py::test_P2F09_a_reminder_is_shown_once_whoever_fires_first`, `tests/test_priority2_fixes.py::test_P2F10_service_deliveries_are_reported_with_their_time_and_not_repeated`
- **Vị trí.** [sourceCode/FE/alarm_queue.py:96](../../../sourceCode/FE/alarm_queue.py#L96)

<a id="sourcecode-fe-alarm_queue-py-delivered"></a>
<!-- def: sourceCode/FE/alarm_queue.py::delivered -->
### `delivered`

`def delivered(queue_path: str) -> list[dict]`

- **Mục đích.** Báo đã hiện chưa báo cáo backend.
- **Input/Output (tự động dò).** Vào: `queue_path` (`str`). Ra: `list[dict]`.
- **Luồng xử lý.** Đọc file.
- **Kiến thức cần học.** Outbox pattern.
- **Lỗi thường gặp.** Quá 100 bị cắt.
- **Gọi tới trong repo (tự động dò theo tên).** `_read`, `_delivered_path`
- **Test liên quan (tự động dò, 3).** `tests/test_priority2_fixes.py::test_P2F08_the_alarm_queue_hands_each_due_alarm_to_one_reader`, `tests/test_priority2_fixes.py::test_P2F09_a_reminder_is_shown_once_whoever_fires_first`, `tests/test_priority2_fixes.py::test_P2F10_service_deliveries_are_reported_with_their_time_and_not_repeated`
- **Vị trí.** [sourceCode/FE/alarm_queue.py:115](../../../sourceCode/FE/alarm_queue.py#L115)

<a id="sourcecode-fe-alarm_queue-py-was_delivered"></a>
<!-- def: sourceCode/FE/alarm_queue.py::was_delivered -->
### `was_delivered`

`def was_delivered(queue_path: str, event_id: int, fire_at_epoch: float) -> bool`

- **Mục đích.** Đã giao chưa.
- **Input/Output (tự động dò).** Vào: `queue_path` (`str`), `event_id` (`int`), `fire_at_epoch` (`float`). Ra: `bool`.
- **Luồng xử lý.** `any(_same)`.
- **Kiến thức cần học.** Dedup.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_same`, `delivered`
- **Test liên quan (tự động dò, 1).** `tests/test_priority2_fixes.py::test_P2F08_the_alarm_queue_hands_each_due_alarm_to_one_reader`
- **Vị trí.** [sourceCode/FE/alarm_queue.py:120](../../../sourceCode/FE/alarm_queue.py#L120)

<a id="sourcecode-fe-alarm_queue-py-forget_delivered"></a>
<!-- def: sourceCode/FE/alarm_queue.py::forget_delivered -->
### `forget_delivered`

`def forget_delivered(queue_path: str, event_id: int, fire_at_epoch: float) -> None`

- **Mục đích.** Xóa bản ghi đã giao.
- **Input/Output (tự động dò).** Vào: `queue_path` (`str`), `event_id` (`int`), `fire_at_epoch` (`float`). Ra: `None`.
- **Luồng xử lý.** Khóa và lọc.
- **Kiến thức cần học.** Ack.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_locked`, `_delivered_path`, `_write`, `_read`, `_same`
- **Test liên quan (tự động dò, 1).** `tests/test_priority2_fixes.py::test_P2F08_the_alarm_queue_hands_each_due_alarm_to_one_reader`
- **Vị trí.** [sourceCode/FE/alarm_queue.py:124](../../../sourceCode/FE/alarm_queue.py#L124)

<a id="sourcecode-fe-api_client-py"></a>
<!-- file: sourceCode/FE/api_client.py -->
## `sourceCode/FE/api_client.py`

**Vai trò.** Cầu nối duy nhất giữa UI và backend: phiên đăng nhập, header, refresh token tự động, mọi endpoint, nhật ký chẩn đoán có che bí mật. Singleton `api` tạo ở cuối file.

**Phụ thuộc:** `kivy.UrlRequest`, `JsonStore`, `requests` (upload multipart), `secure_store`, `fallback.AI_TIMEOUT_SECONDS`.

**Cấu hình:** `ASSISTANT_API_URL` (ưu tiên) > địa chỉ lưu trong app > `http://127.0.0.1:8080`; `FE_SESSION_FILE`; `FE_DEBUG_HTTP=1` bật log `fe_http_debug.log`.

**Lưu ý cổng:** mặc định 8080 là backend chạy bằng Docker; chạy uvicorn thủ công ở cổng khác thì đặt `ASSISTANT_API_URL`.

**Kiến thức:** HTTP bất đồng bộ, callback, threading và `Clock.schedule_once` để về UI thread, multipart, URL encoding, bearer token, refresh-and-replay.

**Test:** `tests/test_security_and_ops.py`, `tests/test_frontend.py`, `tests/test_project_health.py::test_PH04...` (kiểm chữ ký lời gọi `api.*`). Chú ý: không đọc/không commit `auth_session.json`.

- **File:** [sourceCode/FE/api_client.py](../../../sourceCode/FE/api_client.py)
- **Import nội bộ (tự động dò):** `sourceCode/FE/secure_store.py`, `sourceCode/FE/fallback.py`
- **Được import bởi (tự động dò):** `sourceCode/FE/auth_screen.py`, `sourceCode/FE/calendar_screen.py`, `sourceCode/FE/chat_screen.py`, `sourceCode/FE/event_modals.py`, `sourceCode/FE/notifier.py`, `sourceCode/FE/screen_manager.py`, `sourceCode/FE/search_screen.py`, `sourceCode/FE/side_bar_menu.py`

<a id="sourcecode-fe-api_client-py-redact"></a>
<!-- def: sourceCode/FE/api_client.py::redact -->
### `redact`

`def redact(value)`

- **Mục đích.** Bản sao dữ liệu an toàn để log.
- **Input/Output (tự động dò).** Vào: `value`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Đệ quy dict/list; khóa nhạy cảm thành `***`; chuỗi JSON được parse; chuỗi dài không phải JSON bị thay bằng độ dài.
- **Kiến thức cần học.** Log redaction theo deny-list.
- **Lỗi thường gặp.** Khóa mới chứa bí mật mà chưa thêm vào `_SENSITIVE_KEYS`.
- **Test liên quan (tự động dò, 1).** `tests/test_security_and_ops.py::test_SO05_the_app_log_never_contains_secrets_or_chat_text`
- **Vị trí.** [sourceCode/FE/api_client.py:25](../../../sourceCode/FE/api_client.py#L25)

<a id="sourcecode-fe-api_client-py-format_api_error"></a>
<!-- def: sourceCode/FE/api_client.py::format_api_error -->
### `format_api_error`

`def format_api_error(res, fallback='Request failed.')`

- **Mục đích.** Thông báo lỗi đọc được từ mọi dạng `detail`.
- **Input/Output (tự động dò).** Vào: `res`, `fallback`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Xử lý chuỗi, list 422, dict (message + conflicts).
- **Kiến thức cần học.** Hợp đồng lỗi FastAPI.
- **Lỗi thường gặp.** Hiện nguyên object cho người dùng.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:41](../../../sourceCode/FE/api_client.py#L41)

<a id="sourcecode-fe-api_client-py-apiclient"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient -->
### `APIClient`

`class APIClient`

- **Mục đích.** Client API.
- **Input/Output (tự động dò).** Trường: `BASE_URL`, `_TOKEN_ENC_PREFIX`, `_UNREFRESHED_AUTH_PATHS`. Method: `__init__`, `token`, `set_base_url`, `_derive_token_key`, `_xor_keystream`, `_encrypt_token`, `_decrypt_token`, `_load_session`, `save_session`, `clear_session`, `get_headers`, `_header_ci`, `_infer_http_error_source`, `_safe_payload_preview`, `_emit_diagnostic_block`, `_print_http_failure`, `_print_network_error`, `_refresh_and_replay`, `_request`, `logout`, `check_health`, `get_debug_logs`, `change_password`, `update_username`, `delete_account`, `register`, `login`, `oauth_start`, `oauth_exchange`, `upload_timetable_file`, `parse_preview`, `resolve_preview`, `check_conflicts`, `commit_import`, `commit_events`, `list_events`, `search_events`, `search_events_query`, `ask_academic_kb`, `understand`, `reset_assistant_context`, `get_preferences`, `save_preferences`, `get_free_slots`, `create_event`, `patch_event`, `delete_event`, `upsert_reminder`, `get_reminders`, `audit_reminder`, `_device_time`, `report_reminder_scheduled`, `report_reminder_delivered`, `list_pending_proposals`, `get_proposal`, `confirm_proposal`, `reject_proposal`, `update_proposal`, `request_proposal_slot`, `create_manual_event`, `list_tasks`, `create_task`, `update_task_priority`, `delete_task`, `schedule_tasks`.
- **Luồng xử lý.** Giữ phiên và gửi request.
- **Kiến thức cần học.** Singleton ở mức module.
- **Lỗi thường gặp.** Tạo instance thứ hai không đồng bộ phiên.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:87](../../../sourceCode/FE/api_client.py#L87)

<a id="sourcecode-fe-api_client-py-apiclient-__init__"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.__init__ -->
### `APIClient.__init__`

`def __init__(self)`

- **Mục đích.** Khởi tạo store, base URL, phiên.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Chọn URL theo thứ tự env > đã lưu > mặc định; nạp session.
- **Kiến thức cần học.** Cấu hình desktop và mobile.
- **Lỗi thường gặp.** Điện thoại để 127.0.0.1 trỏ về chính nó.
- **Gọi tới trong repo (tự động dò theo tên).** `exists`, `_load_session`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:91](../../../sourceCode/FE/api_client.py#L91)

<a id="sourcecode-fe-api_client-py-apiclient-token"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.token -->
### `APIClient.token`

`def token(self)`

- **Mục đích.** Alias của `access_token`.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Property chỉ đọc.
- **Kiến thức cần học.** Backward compatibility.
- **Lỗi thường gặp.** Gán `api.token = ...` lỗi.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:111](../../../sourceCode/FE/api_client.py#L111)

<a id="sourcecode-fe-api_client-py-apiclient-set_base_url"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.set_base_url -->
### `APIClient.set_base_url`

`def set_base_url(self, url)`

- **Mục đích.** Lưu địa chỉ server.
- **Input/Output (tự động dò).** Vào: `url`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Strip, bỏ `/` cuối, ghi store.
- **Kiến thức cần học.** Persisted setting.
- **Lỗi thường gặp.** Thiếu `http://` làm request lỗi.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:115](../../../sourceCode/FE/api_client.py#L115)

<a id="sourcecode-fe-api_client-py-apiclient-_derive_token_key"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient._derive_token_key -->
### `APIClient._derive_token_key`

`def _derive_token_key() -> bytes`

- **Mục đích.** Khóa kiểu cũ gắn thiết bị (chỉ để đọc dữ liệu cũ).
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `bytes`.
- **Luồng xử lý.** SHA-256 của salt + `uuid.getnode()`.
- **Kiến thức cần học.** Vì sao định danh phần cứng không phải bí mật.
- **Lỗi thường gặp.** `getnode` có thể đổi giữa lần chạy trên một số máy.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:124](../../../sourceCode/FE/api_client.py#L124)

<a id="sourcecode-fe-api_client-py-apiclient-_xor_keystream"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient._xor_keystream -->
### `APIClient._xor_keystream`

`def _xor_keystream(cls, data: bytes, key: bytes) -> bytes`

- **Mục đích.** Giải mã định dạng `enc:v1:`.
- **Input/Output (tự động dò).** Vào: `data` (`bytes`), `key` (`bytes`). Ra: `bytes`.
- **Luồng xử lý.** XOR theo khối 32 byte.
- **Kiến thức cần học.** Stream cipher không xác thực.
- **Lỗi thường gặp.** Không phát hiện sửa đổi.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:135](../../../sourceCode/FE/api_client.py#L135)

<a id="sourcecode-fe-api_client-py-apiclient-_encrypt_token"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient._encrypt_token -->
### `APIClient._encrypt_token`

`def _encrypt_token(cls, token: str | None) -> str | None`

- **Mục đích.** Mã hóa token trước khi lưu.
- **Input/Output (tự động dò).** Vào: `token` (`str | None`). Ra: `str | None`.
- **Luồng xử lý.** `secure_store.seal`.
- **Kiến thức cần học.** Encryption at rest.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `seal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:152](../../../sourceCode/FE/api_client.py#L152)

<a id="sourcecode-fe-api_client-py-apiclient-_decrypt_token"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient._decrypt_token -->
### `APIClient._decrypt_token`

`def _decrypt_token(cls, stored_value: str | None) -> tuple[str | None, bool]`

- **Mục đích.** Đọc token đã lưu; trả `(token, cần_nâng_cấp)`.
- **Input/Output (tự động dò).** Vào: `stored_value` (`str | None`). Ra: `tuple[str | None, bool]`.
- **Luồng xử lý.** Định dạng mới, plaintext cũ, hoặc `enc:v1:`.
- **Kiến thức cần học.** Migration định dạng.
- **Lỗi thường gặp.** Mất `.device_key` thì phải đăng nhập lại.
- **Gọi tới trong repo (tự động dò theo tên).** `unseal`, `_xor_keystream`, `_derive_token_key`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:157](../../../sourceCode/FE/api_client.py#L157)

<a id="sourcecode-fe-api_client-py-apiclient-_load_session"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient._load_session -->
### `APIClient._load_session`

`def _load_session(self)`

- **Mục đích.** Khôi phục phiên.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Đọc store, giải mã, nâng cấp nếu cần.
- **Kiến thức cần học.** Startup restore.
- **Lỗi thường gặp.** Token hết hạn chỉ phát hiện ở request đầu.
- **Gọi tới trong repo (tự động dò theo tên).** `exists`, `_decrypt_token`, `_encrypt_token`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:178](../../../sourceCode/FE/api_client.py#L178)

<a id="sourcecode-fe-api_client-py-apiclient-save_session"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.save_session -->
### `APIClient.save_session`

`def save_session(self, token, user_id, display_name, username=None, refresh_token=None)`

- **Mục đích.** Lưu phiên sau đăng nhập/refresh.
- **Input/Output (tự động dò).** Vào: `token`, `user_id`, `display_name`, `username`, `refresh_token`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Cập nhật thuộc tính; giữ refresh cũ nếu không truyền.
- **Kiến thức cần học.** Token rotation.
- **Lỗi thường gặp.** Truyền thiếu `username` ghi đè `None`.
- **Gọi tới trong repo (tự động dò theo tên).** `_encrypt_token`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:202](../../../sourceCode/FE/api_client.py#L202)

<a id="sourcecode-fe-api_client-py-apiclient-clear_session"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.clear_session -->
### `APIClient.clear_session`

`def clear_session(self)`

- **Mục đích.** Xóa phiên cục bộ.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Reset và xóa khóa `auth`.
- **Kiến thức cần học.** Logout phía client.
- **Lỗi thường gặp.** Không thu hồi trên server.
- **Gọi tới trong repo (tự động dò theo tên).** `exists`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:219](../../../sourceCode/FE/api_client.py#L219)

<a id="sourcecode-fe-api_client-py-apiclient-get_headers"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.get_headers -->
### `APIClient.get_headers`

`def get_headers(self)`

- **Mục đích.** Header chuẩn.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** JSON + bearer.
- **Kiến thức cần học.** HTTP headers.
- **Lỗi thường gặp.** Dùng `Content-Type: application/json` cho multipart.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:229](../../../sourceCode/FE/api_client.py#L229)

<a id="sourcecode-fe-api_client-py-apiclient-_header_ci"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient._header_ci -->
### `APIClient._header_ci`

`def _header_ci(headers, target_name)`

- **Mục đích.** Đọc header không phân biệt hoa thường.
- **Input/Output (tự động dò).** Vào: `headers`, `target_name`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Duyệt dict.
- **Kiến thức cần học.** HTTP header case-insensitive.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:240](../../../sourceCode/FE/api_client.py#L240)

<a id="sourcecode-fe-api_client-py-apiclient-_infer_http_error_source"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient._infer_http_error_source -->
### `APIClient._infer_http_error_source`

`def _infer_http_error_source(status_code, result, header_source)`

- **Mục đích.** Nhãn nguồn lỗi.
- **Input/Output (tự động dò).** Vào: `status_code`, `result`, `header_source`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Ưu tiên `X-Error-Source`, nếu không suy từ status.
- **Kiến thức cần học.** Đối xứng với `main._classify_error_source`.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:251](../../../sourceCode/FE/api_client.py#L251)

<a id="sourcecode-fe-api_client-py-apiclient-_safe_payload_preview"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient._safe_payload_preview -->
### `APIClient._safe_payload_preview`

`def _safe_payload_preview(payload)`

- **Mục đích.** Chuỗi payload đã che.
- **Input/Output (tự động dò).** Vào: `payload`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** `json.dumps(redact(...))`.
- **Kiến thức cần học.** Safe logging.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `redact`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:266](../../../sourceCode/FE/api_client.py#L266)

<a id="sourcecode-fe-api_client-py-apiclient-_emit_diagnostic_block"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient._emit_diagnostic_block -->
### `APIClient._emit_diagnostic_block`

`def _emit_diagnostic_block(self, block)`

- **Mục đích.** In và ghi log, xoay vòng 1 MB.
- **Input/Output (tự động dò).** Vào: `block`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** `os.replace` sang `.old.log`.
- **Kiến thức cần học.** Log rotation thủ công.
- **Lỗi thường gặp.** Android: thư mục app có thể chỉ đọc ở một số cách đóng gói.
- **Gọi tới trong repo (tự động dò theo tên).** `exists`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:272](../../../sourceCode/FE/api_client.py#L272)

<a id="sourcecode-fe-api_client-py-apiclient-_print_http_failure"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient._print_http_failure -->
### `APIClient._print_http_failure`

`def _print_http_failure(self, method, url, payload=None, req=None, result=None, status_code=None, resp_headers=None, raw_body=None)`

- **Mục đích.** Khối chẩn đoán 4xx/5xx.
- **Input/Output (tự động dò).** Vào: `method`, `url`, `payload`, `req`, `result`, `status_code`, `resp_headers`, `raw_body`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Chỉ khi `debug_http`; bỏ query string; che body; lấy `X-Request-ID`.
- **Kiến thức cần học.** Correlation id để đối chiếu log server.
- **Lỗi thường gặp.** Không bật cờ nên không có log.
- **Gọi tới trong repo (tự động dò theo tên).** `redact`, `_header_ci`, `_infer_http_error_source`, `_safe_payload_preview`, `_emit_diagnostic_block`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:283](../../../sourceCode/FE/api_client.py#L283)

<a id="sourcecode-fe-api_client-py-apiclient-_print_network_error"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient._print_network_error -->
### `APIClient._print_network_error`

`def _print_network_error(self, method, url, payload=None, error=None, exc=None)`

- **Mục đích.** Khối chẩn đoán lỗi mạng.
- **Input/Output (tự động dò).** Vào: `method`, `url`, `payload`, `error`, `exc`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Tương tự cho lỗi không tới server.
- **Kiến thức cần học.** Phân biệt lỗi mạng và lỗi HTTP.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_safe_payload_preview`, `_emit_diagnostic_block`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:325](../../../sourceCode/FE/api_client.py#L325)

<a id="sourcecode-fe-api_client-py-apiclient-_refresh_and_replay"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient._refresh_and_replay -->
### `APIClient._refresh_and_replay`

`def _refresh_and_replay(self, endpoint, method, payload, on_success, on_failure, on_error, timeout, orig_req, orig_result)`

- **Mục đích.** Gặp 401 thì refresh một lần rồi gửi lại.
- **Input/Output (tự động dò).** Vào: `endpoint`, `method`, `payload`, `on_success`, `on_failure`, `on_error`, `timeout`, `orig_req`, `orig_result`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Gom waiter; chỉ một refresh chạy; thành công replay tất cả với `_retried_auth`, thất bại gọi `on_failure`.
- **Kiến thức cần học.** Single-flight refresh.
- **Lỗi thường gặp.** Vòng lặp vô hạn nếu quên cờ.
- **Gọi tới trong repo (tự động dò theo tên).** `clear`, `_request`, `save_session`, `_drain`, `clear_session`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:356](../../../sourceCode/FE/api_client.py#L356)

<a id="sourcecode-fe-api_client-py-apiclient-_refresh_and_replay-_drain"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient._refresh_and_replay._drain -->
### `APIClient._refresh_and_replay._drain`

`def _drain(refreshed_ok, req_err=None, err_body=None)`

- **Mục đích.** Giải phóng hàng chờ.
- **Input/Output (tự động dò).** Vào: `refreshed_ok`, `req_err`, `err_body`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Copy, clear, replay hoặc fail.
- **Kiến thức cần học.** Closure.
- **Lỗi thường gặp.** Waiter không có `on_failure` bị bỏ im.
- **Gọi tới trong repo (tự động dò theo tên).** `clear`, `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:375](../../../sourceCode/FE/api_client.py#L375)

<a id="sourcecode-fe-api_client-py-apiclient-_refresh_and_replay-_after_refresh"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient._refresh_and_replay._after_refresh -->
### `APIClient._refresh_and_replay._after_refresh`

`def _after_refresh(_req, res)`

- **Mục đích.** Xử lý refresh thành công.
- **Input/Output (tự động dò).** Vào: `_req`, `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Lưu token mới; thiếu token thì xóa phiên.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `save_session`, `_drain`, `clear_session`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:388](../../../sourceCode/FE/api_client.py#L388)

<a id="sourcecode-fe-api_client-py-apiclient-_refresh_and_replay-_refresh_failed"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient._refresh_and_replay._refresh_failed -->
### `APIClient._refresh_and_replay._refresh_failed`

`def _refresh_failed(req, err)`

- **Mục đích.** Xử lý refresh lỗi.
- **Input/Output (tự động dò).** Vào: `req`, `err`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Chỉ xóa phiên khi 401/403 (lỗi mạng giữ phiên).
- **Kiến thức cần học.** Phân biệt lỗi tạm thời.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `clear_session`, `_drain`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:402](../../../sourceCode/FE/api_client.py#L402)

<a id="sourcecode-fe-api_client-py-apiclient-_request"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient._request -->
### `APIClient._request`

`def _request(self, endpoint, method='GET', payload=None, on_success=None, on_failure=None, on_error=None, timeout=None, _retried_auth=False)`

- **Mục đích.** Hàm HTTP lõi.
- **Input/Output (tự động dò).** Vào: `endpoint`, `method`, `payload`, `on_success`, `on_failure`, `on_error`, `timeout`, `_retried_auth`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Dựng URL, body, header; bọc callback; trả `UrlRequest`.
- **Kiến thức cần học.** Async I/O của Kivy: callback chạy trên main loop.
- **Lỗi thường gặp.** Quên `on_error` làm UI treo trạng thái tải.
- **Gọi tới trong repo (tự động dò theo tên).** `get_headers`, `_refresh_and_replay`, `_print_http_failure`, `on_failure`, `_print_network_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:418](../../../sourceCode/FE/api_client.py#L418)

<a id="sourcecode-fe-api_client-py-apiclient-_request-default_cb"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient._request.default_cb -->
### `APIClient._request.default_cb`

`def default_cb(req, result)`

- **Mục đích.** Callback rỗng.
- **Input/Output (tự động dò).** Vào: `req`, `result`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Không làm gì.
- **Kiến thức cần học.** Null object.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:427](../../../sourceCode/FE/api_client.py#L427)

<a id="sourcecode-fe-api_client-py-apiclient-_request-wrapped_failure"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient._request.wrapped_failure -->
### `APIClient._request.wrapped_failure`

`def wrapped_failure(req, result)`

- **Mục đích.** Xử lý HTTP lỗi.
- **Input/Output (tự động dò).** Vào: `req`, `result`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Thử refresh nếu 401 hợp lệ; log; gọi callback.
- **Kiến thức cần học.** Interceptor.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_refresh_and_replay`, `_print_http_failure`, `on_failure`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:430](../../../sourceCode/FE/api_client.py#L430)

<a id="sourcecode-fe-api_client-py-apiclient-_request-wrapped_error"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient._request.wrapped_error -->
### `APIClient._request.wrapped_error`

`def wrapped_error(req, error)`

- **Mục đích.** Xử lý lỗi mạng/timeout.
- **Input/Output (tự động dò).** Vào: `req`, `error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Log rồi gọi `on_error`.
- **Kiến thức cần học.** Interceptor.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_print_network_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:445](../../../sourceCode/FE/api_client.py#L445)

<a id="sourcecode-fe-api_client-py-apiclient-logout"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.logout -->
### `APIClient.logout`

`def logout(self, on_done=None)`

- **Mục đích.** Thu hồi token ở server rồi xóa phiên.
- **Input/Output (tự động dò).** Vào: `on_done`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Gửi request (nếu có token) với timeout 5 s, xóa cục bộ ngay.
- **Kiến thức cần học.** Fire-and-forget; header đã chụp trước khi xóa.
- **Lỗi thường gặp.** Server không tới được thì token còn sống đến hết hạn.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`, `clear_session`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:461](../../../sourceCode/FE/api_client.py#L461)

<a id="sourcecode-fe-api_client-py-apiclient-check_health"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.check_health -->
### `APIClient.check_health`

`def check_health(self, on_success, on_failure=None, on_error=None, timeout=4, base_url=None)`

- **Mục đích.** Kiểm `/health` (có thể với URL chưa lưu).
- **Input/Output (tự động dò).** Vào: `on_success`, `on_failure`, `on_error`, `timeout`, `base_url`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Nhánh URL tùy chọn hoặc `_request`.
- **Kiến thức cần học.** Test connection.
- **Lỗi thường gặp.** `/health` không chứng minh DB sống.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:480](../../../sourceCode/FE/api_client.py#L480)

<a id="sourcecode-fe-api_client-py-apiclient-get_debug_logs"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.get_debug_logs -->
### `APIClient.get_debug_logs`

`def get_debug_logs(self, on_success, on_failure=None, on_error=None, limit=30, debug_key=None)`

- **Mục đích.** Lấy log chẩn đoán BE.
- **Input/Output (tự động dò).** Vào: `on_success`, `on_failure`, `on_error`, `limit`, `debug_key`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Thêm `X-Debug-Key`.
- **Kiến thức cần học.** Self-service debug.
- **Lỗi thường gặp.** BE tắt trả 404.
- **Gọi tới trong repo (tự động dò theo tên).** `get_headers`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:502](../../../sourceCode/FE/api_client.py#L502)

<a id="sourcecode-fe-api_client-py-apiclient-change_password"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.change_password -->
### `APIClient.change_password`

`def change_password(self, current_password, new_password, on_success, on_failure, on_error)`

- **Mục đích.** Đổi mật khẩu.
- **Input/Output (tự động dò).** Vào: `current_password`, `new_password`, `on_success`, `on_failure`, `on_error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** POST.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Phải lưu token mới ở `on_success`.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:521](../../../sourceCode/FE/api_client.py#L521)

<a id="sourcecode-fe-api_client-py-apiclient-update_username"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.update_username -->
### `APIClient.update_username`

`def update_username(self, new_username, current_password, on_success, on_failure, on_error)`

- **Mục đích.** Đổi username.
- **Input/Output (tự động dò).** Vào: `new_username`, `current_password`, `on_success`, `on_failure`, `on_error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** PATCH.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:533](../../../sourceCode/FE/api_client.py#L533)

<a id="sourcecode-fe-api_client-py-apiclient-delete_account"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.delete_account -->
### `APIClient.delete_account`

`def delete_account(self, current_password=None, confirm=False, on_success=None, on_failure=None, on_error=None)`

- **Mục đích.** Xóa tài khoản.
- **Input/Output (tự động dò).** Vào: `current_password`, `confirm`, `on_success`, `on_failure`, `on_error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** DELETE kèm body.
- **Kiến thức cần học.** Hành động phá hủy cần xác nhận UI.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:545](../../../sourceCode/FE/api_client.py#L545)

<a id="sourcecode-fe-api_client-py-apiclient-register"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.register -->
### `APIClient.register`

`def register(self, username, display_name, password, on_success, on_failure, on_error, study_program='CLC')`

- **Mục đích.** Đăng ký.
- **Input/Output (tự động dò).** Vào: `username`, `display_name`, `password`, `on_success`, `on_failure`, `on_error`, `study_program`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** POST kèm `study_program`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** 422 do chính sách mật khẩu.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:556](../../../sourceCode/FE/api_client.py#L556)

<a id="sourcecode-fe-api_client-py-apiclient-login"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.login -->
### `APIClient.login`

`def login(self, username, password, on_success, on_failure, on_error)`

- **Mục đích.** Đăng nhập.
- **Input/Output (tự động dò).** Vào: `username`, `password`, `on_success`, `on_failure`, `on_error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** POST.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** 429 cần hiện thời gian chờ.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:567](../../../sourceCode/FE/api_client.py#L567)

<a id="sourcecode-fe-api_client-py-apiclient-oauth_start"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.oauth_start -->
### `APIClient.oauth_start`

`def oauth_start(self, provider, redirect_uri, on_success, on_failure, on_error)`

- **Mục đích.** Xin URL đồng ý.
- **Input/Output (tự động dò).** Vào: `provider`, `redirect_uri`, `on_success`, `on_failure`, `on_error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Encode `redirect_uri` toàn bộ.
- **Kiến thức cần học.** `quote(safe='')`.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:572](../../../sourceCode/FE/api_client.py#L572)

<a id="sourcecode-fe-api_client-py-apiclient-oauth_exchange"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.oauth_exchange -->
### `APIClient.oauth_exchange`

`def oauth_exchange(self, provider, code, redirect_uri, state, on_success, on_failure, on_error)`

- **Mục đích.** Đổi code.
- **Input/Output (tự động dò).** Vào: `provider`, `code`, `redirect_uri`, `state`, `on_success`, `on_failure`, `on_error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** POST.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Gọi hai lần với cùng code.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:578](../../../sourceCode/FE/api_client.py#L578)

<a id="sourcecode-fe-api_client-py-apiclient-upload_timetable_file"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.upload_timetable_file -->
### `APIClient.upload_timetable_file`

`def upload_timetable_file(self, file_path, on_success=None, on_failure=None, on_error=None, default_first_date=None, default_last_date=None)`

- **Mục đích.** Upload file bất đồng bộ.
- **Input/Output (tự động dò).** Vào: `file_path`, `on_success`, `on_failure`, `on_error`, `default_first_date`, `default_last_date`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Chạy `_worker` trong thread daemon.
- **Kiến thức cần học.** `requests` multipart vì `UrlRequest` bất tiện cho multipart.
- **Lỗi thường gặp.** Cập nhật UI ngoài main thread.
- **Gọi tới trong repo (tự động dò theo tên).** `json`, `on_success`, `_print_http_failure`, `on_failure`, `_print_network_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:587](../../../sourceCode/FE/api_client.py#L587)

<a id="sourcecode-fe-api_client-py-apiclient-upload_timetable_file-_worker"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.upload_timetable_file._worker -->
### `APIClient.upload_timetable_file._worker`

`def _worker()`

- **Mục đích.** Đọc file, đoán MIME, POST, chuyển kết quả về UI.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Timeout (10, 30); phân loại timeout/connection/khác; `Clock.schedule_once`.
- **Kiến thức cần học.** Closure và biến exception bị xóa sau `except`.
- **Lỗi thường gặp.** File lớn đọc hết vào RAM.
- **Gọi tới trong repo (tự động dò theo tên).** `json`, `on_success`, `_print_http_failure`, `on_failure`, `_print_network_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:594](../../../sourceCode/FE/api_client.py#L594)

<a id="sourcecode-fe-api_client-py-apiclient-parse_preview"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.parse_preview -->
### `APIClient.parse_preview`

`def parse_preview(self, text_data=None, file_path=None, on_success=None, on_failure=None, on_error=None, default_first_date=None, default_last_date=None)`

- **Mục đích.** Xem trước từ file hoặc text.
- **Input/Output (tự động dò).** Vào: `text_data`, `file_path`, `on_success`, `on_failure`, `on_error`, `default_first_date`, `default_last_date`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Có `file_path` thì upload; ngược lại thread gửi `raw_content`.
- **Kiến thức cần học.** Overload bằng tham số.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `upload_timetable_file`, `json`, `on_success`, `_print_http_failure`, `on_failure`, `_print_network_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:665](../../../sourceCode/FE/api_client.py#L665)

<a id="sourcecode-fe-api_client-py-apiclient-parse_preview-_worker"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.parse_preview._worker -->
### `APIClient.parse_preview._worker`

`def _worker()`

- **Mục đích.** Gửi text.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** POST form, timeout 30.
- **Kiến thức cần học.** `application/x-www-form-urlencoded`.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `json`, `on_success`, `_print_http_failure`, `on_failure`, `_print_network_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:681](../../../sourceCode/FE/api_client.py#L681)

<a id="sourcecode-fe-api_client-py-apiclient-resolve_preview"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.resolve_preview -->
### `APIClient.resolve_preview`

`def resolve_preview(self, import_batch_id, valid_rows, corrected_rows, skipped_line_numbers, on_success=None, on_failure=None, on_error=None)`

- **Mục đích.** Bước 2 import.
- **Input/Output (tự động dò).** Vào: `import_batch_id`, `valid_rows`, `corrected_rows`, `skipped_line_numbers`, `on_success`, `on_failure`, `on_error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** POST.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:729](../../../sourceCode/FE/api_client.py#L729)

<a id="sourcecode-fe-api_client-py-apiclient-check_conflicts"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.check_conflicts -->
### `APIClient.check_conflicts`

`def check_conflicts(self, incoming_rows, on_success=None, on_failure=None, on_error=None, replace_previous_imports=False)`

- **Mục đích.** Bước 3.
- **Input/Output (tự động dò).** Vào: `incoming_rows`, `on_success`, `on_failure`, `on_error`, `replace_previous_imports`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** POST.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:746](../../../sourceCode/FE/api_client.py#L746)

<a id="sourcecode-fe-api_client-py-apiclient-commit_import"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.commit_import -->
### `APIClient.commit_import`

`def commit_import(self, import_batch_id, resolved_rows, on_success=None, on_failure=None, on_error=None, replace_previous_imports=False, allow_conflicts=False)`

- **Mục đích.** Bước 4.
- **Input/Output (tự động dò).** Vào: `import_batch_id`, `resolved_rows`, `on_success`, `on_failure`, `on_error`, `replace_previous_imports`, `allow_conflicts`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Chỉ gửi `allow_conflicts` khi bật.
- **Kiến thức cần học.** Mặc định an toàn.
- **Lỗi thường gặp.** Không xử lý 409.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:761](../../../sourceCode/FE/api_client.py#L761)

<a id="sourcecode-fe-api_client-py-apiclient-commit_events"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.commit_events -->
### `APIClient.commit_events`

`def commit_events(self, events=None, on_success=None, on_failure=None, on_error=None, import_batch_id=None)`

- **Mục đích.** Wrapper tương thích cũ.
- **Input/Output (tự động dò).** Vào: `events`, `on_success`, `on_failure`, `on_error`, `import_batch_id`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Gọi `commit_import`.
- **Kiến thức cần học.** Deprecation.
- **Lỗi thường gặp.** `import_batch_id` rỗng bị server từ chối.
- **Gọi tới trong repo (tự động dò theo tên).** `commit_import`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:779](../../../sourceCode/FE/api_client.py#L779)

<a id="sourcecode-fe-api_client-py-apiclient-list_events"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.list_events -->
### `APIClient.list_events`

`def list_events(self, start_from, end_until, on_success, on_failure, on_error, top_k=200)`

- **Mục đích.** Mọi sự kiện trong khoảng.
- **Input/Output (tự động dò).** Vào: `start_from`, `end_until`, `on_success`, `on_failure`, `on_error`, `top_k`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** GET search với `q` rỗng, `top_k=200`.
- **Kiến thức cần học.** Encode `+07:00`.
- **Lỗi thường gặp.** Vượt 200 bị cắt.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:794](../../../sourceCode/FE/api_client.py#L794)

<a id="sourcecode-fe-api_client-py-apiclient-search_events"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.search_events -->
### `APIClient.search_events`

`def search_events(self, query, start_date, end_date, on_success, on_failure, on_error)`

- **Mục đích.** Tìm theo từ khóa và ngày.
- **Input/Output (tự động dò).** Vào: `query`, `start_date`, `end_date`, `on_success`, `on_failure`, `on_error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** `urlencode`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:801](../../../sourceCode/FE/api_client.py#L801)

<a id="sourcecode-fe-api_client-py-apiclient-search_events_query"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.search_events_query -->
### `APIClient.search_events_query`

`def search_events_query(self, query_text, on_success, on_failure=None, on_error=None, top_k=50, kind=None, room=None, start_from=None, end_until=None)`

- **Mục đích.** Tìm hybrid với bộ lọc.
- **Input/Output (tự động dò).** Vào: `query_text`, `on_success`, `on_failure`, `on_error`, `top_k`, `kind`, `room`, `start_from`, `end_until`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Thêm tham số tùy chọn.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:816](../../../sourceCode/FE/api_client.py#L816)

<a id="sourcecode-fe-api_client-py-apiclient-ask_academic_kb"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.ask_academic_kb -->
### `APIClient.ask_academic_kb`

`def ask_academic_kb(self, query_text, on_success, on_failure=None, on_error=None, top_k=3)`

- **Mục đích.** Hỏi đáp học vụ.
- **Input/Output (tự động dò).** Vào: `query_text`, `on_success`, `on_failure`, `on_error`, `top_k`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** POST với timeout >= 20 s.
- **Kiến thức cần học.** Timeout theo tính năng.
- **Lỗi thường gặp.** Timeout client ngắn hơn server.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:837](../../../sourceCode/FE/api_client.py#L837)

<a id="sourcecode-fe-api_client-py-apiclient-understand"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.understand -->
### `APIClient.understand`

`def understand(self, prompt, on_success, on_failure, on_error, reschedule_proposal_id=None, reset_context=False)`

- **Mục đích.** Gửi prompt xếp lịch.
- **Input/Output (tự động dò).** Vào: `prompt`, `on_success`, `on_failure`, `on_error`, `reschedule_proposal_id`, `reset_context`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** POST với `AI_TIMEOUT_SECONDS`.
- **Kiến thức cần học.** Client timeout kích hoạt fallback.
- **Lỗi thường gặp.** Server vẫn có thể đã tạo proposal sau khi client bỏ cuộc.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:852](../../../sourceCode/FE/api_client.py#L852)

<a id="sourcecode-fe-api_client-py-apiclient-reset_assistant_context"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.reset_assistant_context -->
### `APIClient.reset_assistant_context`

`def reset_assistant_context(self, on_success=None, on_failure=None, on_error=None)`

- **Mục đích.** Reset ngữ cảnh chat.
- **Input/Output (tự động dò).** Vào: `on_success`, `on_failure`, `on_error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** POST rỗng.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:862](../../../sourceCode/FE/api_client.py#L862)

<a id="sourcecode-fe-api_client-py-apiclient-get_preferences"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.get_preferences -->
### `APIClient.get_preferences`

`def get_preferences(self, on_success=None, on_failure=None, on_error=None)`

- **Mục đích.** Đọc tùy chọn.
- **Input/Output (tự động dò).** Vào: `on_success`, `on_failure`, `on_error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** GET.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:867](../../../sourceCode/FE/api_client.py#L867)

<a id="sourcecode-fe-api_client-py-apiclient-save_preferences"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.save_preferences -->
### `APIClient.save_preferences`

`def save_preferences(self, payload, on_success=None, on_failure=None, on_error=None)`

- **Mục đích.** Lưu tùy chọn.
- **Input/Output (tự động dò).** Vào: `payload`, `on_success`, `on_failure`, `on_error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** POST payload.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** 422 khi câu tự nhiên không hiểu.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:871](../../../sourceCode/FE/api_client.py#L871)

<a id="sourcecode-fe-api_client-py-apiclient-get_free_slots"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.get_free_slots -->
### `APIClient.get_free_slots`

`def get_free_slots(self, window_start, window_end, duration_minutes, on_success, on_failure, on_error, respect_preferences=True)`

- **Mục đích.** Tìm giờ trống.
- **Input/Output (tự động dò).** Vào: `window_start`, `window_end`, `duration_minutes`, `on_success`, `on_failure`, `on_error`, `respect_preferences`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** POST.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Gửi giờ thiếu offset.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:874](../../../sourceCode/FE/api_client.py#L874)

<a id="sourcecode-fe-api_client-py-apiclient-create_event"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.create_event -->
### `APIClient.create_event`

`def create_event(self, title, start_time, end_time, kind='TASK', room=None, is_important=False, priority=None, is_hard=None, allow_conflict=False, on_success=None, on_failure=None, on_error=None)`

- **Mục đích.** Tạo sự kiện thủ công.
- **Input/Output (tự động dò).** Vào: `title`, `start_time`, `end_time`, `kind`, `room`, `is_important`, `priority`, `is_hard`, `allow_conflict`, `on_success`, `on_failure`, `on_error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Chỉ gửi trường tùy chọn khi có.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** 409 trùng lịch.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:881](../../../sourceCode/FE/api_client.py#L881)

<a id="sourcecode-fe-api_client-py-apiclient-patch_event"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.patch_event -->
### `APIClient.patch_event`

`def patch_event(self, event_id, payload, on_success=None, on_failure=None, on_error=None)`

- **Mục đích.** Sửa sự kiện.
- **Input/Output (tự động dò).** Vào: `event_id`, `payload`, `on_success`, `on_failure`, `on_error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** PATCH.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:900](../../../sourceCode/FE/api_client.py#L900)

<a id="sourcecode-fe-api_client-py-apiclient-delete_event"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.delete_event -->
### `APIClient.delete_event`

`def delete_event(self, event_id, on_success=None, on_failure=None, on_error=None)`

- **Mục đích.** Xóa mềm.
- **Input/Output (tự động dò).** Vào: `event_id`, `on_success`, `on_failure`, `on_error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** DELETE; 204 và header nhắc.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không đọc header `X-Reminder-*` để hủy báo.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:905](../../../sourceCode/FE/api_client.py#L905)

<a id="sourcecode-fe-api_client-py-apiclient-upsert_reminder"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.upsert_reminder -->
### `APIClient.upsert_reminder`

`def upsert_reminder(self, event_id, offset_minutes, on_success=None, on_failure=None, on_error=None)`

- **Mục đích.** Đặt nhắc.
- **Input/Output (tự động dò).** Vào: `event_id`, `offset_minutes`, `on_success`, `on_failure`, `on_error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** PUT.
- **Kiến thức cần học.** Idempotent.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:910](../../../sourceCode/FE/api_client.py#L910)

<a id="sourcecode-fe-api_client-py-apiclient-get_reminders"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.get_reminders -->
### `APIClient.get_reminders`

`def get_reminders(self, on_success, on_failure=None, on_error=None)`

- **Mục đích.** Danh sách nhắc.
- **Input/Output (tự động dò).** Vào: `on_success`, `on_failure`, `on_error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** GET audit.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:916](../../../sourceCode/FE/api_client.py#L916)

<a id="sourcecode-fe-api_client-py-apiclient-audit_reminder"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.audit_reminder -->
### `APIClient.audit_reminder`

`def audit_reminder(self, event_id, offset_minutes=30, scheduled_on_device_at=None, on_success=None, on_failure=None, on_error=None)`

- **Mục đích.** Ghi audit nhắc.
- **Input/Output (tự động dò).** Vào: `event_id`, `offset_minutes`, `scheduled_on_device_at`, `on_success`, `on_failure`, `on_error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** POST vào router events.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Làm event thành quan trọng.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:921](../../../sourceCode/FE/api_client.py#L921)

<a id="sourcecode-fe-api_client-py-apiclient-_device_time"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient._device_time -->
### `APIClient._device_time`

`def _device_time()`

- **Mục đích.** Giờ thiết bị có offset.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** `datetime.now().astimezone()`.
- **Kiến thức cần học.** Aware datetime.
- **Lỗi thường gặp.** Đồng hồ máy sai.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:934](../../../sourceCode/FE/api_client.py#L934)

<a id="sourcecode-fe-api_client-py-apiclient-report_reminder_scheduled"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.report_reminder_scheduled -->
### `APIClient.report_reminder_scheduled`

`def report_reminder_scheduled(self, event_id)`

- **Mục đích.** Báo đã đặt.
- **Input/Output (tự động dò).** Vào: `event_id`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** POST.
- **Kiến thức cần học.** Ack.
- **Lỗi thường gặp.** Lỗi bị bỏ qua.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`, `_device_time`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:939](../../../sourceCode/FE/api_client.py#L939)

<a id="sourcecode-fe-api_client-py-apiclient-report_reminder_delivered"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.report_reminder_delivered -->
### `APIClient.report_reminder_delivered`

`def report_reminder_delivered(self, event_id, at=None, on_done=None)`

- **Mục đích.** Báo đã hiện.
- **Input/Output (tự động dò).** Vào: `event_id`, `at`, `on_done`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** POST; `on_done` khi thành công hoặc 404.
- **Kiến thức cần học.** Retry-until-ack.
- **Lỗi thường gặp.** Lỗi khác 404 giữ lại để gửi sau.
- **Gọi tới trong repo (tự động dò theo tên).** `_device_time`, `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:942](../../../sourceCode/FE/api_client.py#L942)

<a id="sourcecode-fe-api_client-py-apiclient-report_reminder_delivered-on_success"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.report_reminder_delivered.on_success -->
### `APIClient.report_reminder_delivered.on_success`

`def on_success(_req, _res)`

- **Mục đích.** Callback thành công.
- **Input/Output (tự động dò).** Vào: `_req`, `_res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Gọi `on_done`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:947](../../../sourceCode/FE/api_client.py#L947)

<a id="sourcecode-fe-api_client-py-apiclient-report_reminder_delivered-on_failure"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.report_reminder_delivered.on_failure -->
### `APIClient.report_reminder_delivered.on_failure`

`def on_failure(req, _res)`

- **Mục đích.** Callback lỗi.
- **Input/Output (tự động dò).** Vào: `req`, `_res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** 404 thì coi như xong.
- **Kiến thức cần học.** Permanent vs transient error.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:950](../../../sourceCode/FE/api_client.py#L950)

<a id="sourcecode-fe-api_client-py-apiclient-list_pending_proposals"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.list_pending_proposals -->
### `APIClient.list_pending_proposals`

`def list_pending_proposals(self, on_success, on_failure=None, on_error=None)`

- **Mục đích.** Proposal đang chờ.
- **Input/Output (tự động dò).** Vào: `on_success`, `on_failure`, `on_error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** GET.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:960](../../../sourceCode/FE/api_client.py#L960)

<a id="sourcecode-fe-api_client-py-apiclient-get_proposal"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.get_proposal -->
### `APIClient.get_proposal`

`def get_proposal(self, proposal_id, on_success, on_failure=None, on_error=None)`

- **Mục đích.** Một proposal.
- **Input/Output (tự động dò).** Vào: `proposal_id`, `on_success`, `on_failure`, `on_error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** GET.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** 404.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:965](../../../sourceCode/FE/api_client.py#L965)

<a id="sourcecode-fe-api_client-py-apiclient-confirm_proposal"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.confirm_proposal -->
### `APIClient.confirm_proposal`

`def confirm_proposal(self, proposal_id, on_success, on_failure, on_error)`

- **Mục đích.** Accept.
- **Input/Output (tự động dò).** Vào: `proposal_id`, `on_success`, `on_failure`, `on_error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** POST.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** 409 khi đã xử lý hoặc trùng.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:969](../../../sourceCode/FE/api_client.py#L969)

<a id="sourcecode-fe-api_client-py-apiclient-reject_proposal"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.reject_proposal -->
### `APIClient.reject_proposal`

`def reject_proposal(self, proposal_id, on_success, on_failure, on_error)`

- **Mục đích.** Reject.
- **Input/Output (tự động dò).** Vào: `proposal_id`, `on_success`, `on_failure`, `on_error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** POST.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:973](../../../sourceCode/FE/api_client.py#L973)

<a id="sourcecode-fe-api_client-py-apiclient-update_proposal"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.update_proposal -->
### `APIClient.update_proposal`

`def update_proposal(self, proposal_id, payload, on_success, on_failure, on_error)`

- **Mục đích.** Sửa proposal.
- **Input/Output (tự động dò).** Vào: `proposal_id`, `payload`, `on_success`, `on_failure`, `on_error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** PATCH.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:977](../../../sourceCode/FE/api_client.py#L977)

<a id="sourcecode-fe-api_client-py-apiclient-request_proposal_slot"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.request_proposal_slot -->
### `APIClient.request_proposal_slot`

`def request_proposal_slot(self, proposal_id, payload, on_success, on_failure, on_error)`

- **Mục đích.** Xin giờ khác.
- **Input/Output (tự động dò).** Vào: `proposal_id`, `payload`, `on_success`, `on_failure`, `on_error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** POST.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:981](../../../sourceCode/FE/api_client.py#L981)

<a id="sourcecode-fe-api_client-py-apiclient-create_manual_event"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.create_manual_event -->
### `APIClient.create_manual_event`

`def create_manual_event(self, title, duration_minutes, slot_start, slot_end, on_success, on_failure, on_error)`

- **Mục đích.** Đặt thủ công.
- **Input/Output (tự động dò).** Vào: `title`, `duration_minutes`, `slot_start`, `slot_end`, `on_success`, `on_failure`, `on_error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** POST manual.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Lệch lưới 15 phút.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:985](../../../sourceCode/FE/api_client.py#L985)

<a id="sourcecode-fe-api_client-py-apiclient-list_tasks"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.list_tasks -->
### `APIClient.list_tasks`

`def list_tasks(self, on_success, on_failure=None, on_error=None)`

- **Mục đích.** Danh sách task.
- **Input/Output (tự động dò).** Vào: `on_success`, `on_failure`, `on_error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** GET.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:994](../../../sourceCode/FE/api_client.py#L994)

<a id="sourcecode-fe-api_client-py-apiclient-create_task"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.create_task -->
### `APIClient.create_task`

`def create_task(self, title, duration_minutes, priority=None, description=None, on_success=None, on_failure=None, on_error=None)`

- **Mục đích.** Tạo task.
- **Input/Output (tự động dò).** Vào: `title`, `duration_minutes`, `priority`, `description`, `on_success`, `on_failure`, `on_error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** POST.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:998](../../../sourceCode/FE/api_client.py#L998)

<a id="sourcecode-fe-api_client-py-apiclient-update_task_priority"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.update_task_priority -->
### `APIClient.update_task_priority`

`def update_task_priority(self, task_id, priority, on_success=None, on_failure=None, on_error=None)`

- **Mục đích.** Đổi ưu tiên.
- **Input/Output (tự động dò).** Vào: `task_id`, `priority`, `on_success`, `on_failure`, `on_error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** PATCH.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:1007](../../../sourceCode/FE/api_client.py#L1007)

<a id="sourcecode-fe-api_client-py-apiclient-delete_task"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.delete_task -->
### `APIClient.delete_task`

`def delete_task(self, task_id, on_success=None, on_failure=None, on_error=None)`

- **Mục đích.** Xóa task.
- **Input/Output (tự động dò).** Vào: `task_id`, `on_success`, `on_failure`, `on_error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** DELETE.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:1011](../../../sourceCode/FE/api_client.py#L1011)

<a id="sourcecode-fe-api_client-py-apiclient-schedule_tasks"></a>
<!-- def: sourceCode/FE/api_client.py::APIClient.schedule_tasks -->
### `APIClient.schedule_tasks`

`def schedule_tasks(self, window_start=None, window_end=None, on_success=None, on_failure=None, on_error=None)`

- **Mục đích.** Xếp lịch hàng loạt.
- **Input/Output (tự động dò).** Vào: `window_start`, `window_end`, `on_success`, `on_failure`, `on_error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** POST.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Phải hiện danh sách `unscheduled`.
- **Gọi tới trong repo (tự động dò theo tên).** `_request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/api_client.py:1015](../../../sourceCode/FE/api_client.py#L1015)

<a id="sourcecode-fe-event_store-py"></a>
<!-- file: sourceCode/FE/event_store.py -->
## `sourceCode/FE/event_store.py`

**Vai trò.** Kho sự kiện phía client (thuần Python): khi đăng nhập lấy từ backend, khi chưa thì dùng dữ liệu demo; giữ thêm `suggestions` (khối đề xuất chưa trả lời) và thông báo cho màn hình qua listener. Singleton `store`.

**Được dùng bởi:** `calendar_screen.py`, `search_screen.py`, `chat_screen.py`, `auth_screen.py`. **Test:** `tests/test_fe_event_store.py`.

**Kiến thức:** observer pattern, cache theo cửa sổ thời gian, chia đôi khoảng khi chạm trần phân trang (kỹ thuật DE), khử trùng bản ghi, xử lý bất đồng bộ bằng bộ đếm pending.

- **File:** [sourceCode/FE/event_store.py](../../../sourceCode/FE/event_store.py)
- **Import nội bộ (tự động dò):** `sourceCode/FE/mock_data.py`
- **Được import bởi (tự động dò):** `sourceCode/FE/auth_screen.py`, `sourceCode/FE/calendar_screen.py`, `sourceCode/FE/chat_screen.py`, `sourceCode/FE/event_modals.py`, `sourceCode/FE/notifier.py`, `sourceCode/FE/search_screen.py`, `sourceCode/FE/side_bar_menu.py`

<a id="sourcecode-fe-event_store-py-normalize"></a>
<!-- def: sourceCode/FE/event_store.py::normalize -->
### `normalize`

`def normalize(raw: dict) -> dict | None`

- **Mục đích.** Đưa event backend/mock về một hình dạng.
- **Input/Output (tự động dò).** Vào: `raw` (`dict`). Ra: `dict | None`.
- **Luồng xử lý.** Bỏ bản ghi thiếu giờ hợp lệ; suy `is_hard`, kẹp priority.
- **Kiến thức cần học.** Schema normalization.
- **Lỗi thường gặp.** Thêm trường mới ở BE mà không thêm ở đây thì UI không thấy.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_store.py:24](../../../sourceCode/FE/event_store.py#L24)

<a id="sourcecode-fe-event_store-py-eventstore"></a>
<!-- def: sourceCode/FE/event_store.py::EventStore -->
### `EventStore`

`class EventStore`

- **Mục đích.** Trạng thái dữ liệu lịch.
- **Input/Output (tự động dò).** Method: `__init__`, `set_events`, `use_demo`, `by_date`, `on_change`, `refresh`, `refresh_suggestions`, `_fetch_range`, `ensure_date_loaded`.
- **Luồng xử lý.** events, suggestions, cờ demo, lỗi, cửa sổ cache, listener.
- **Kiến thức cần học.** Single source of truth.
- **Lỗi thường gặp.** Sửa trực tiếp list mà không báo listener.
- **Test liên quan (tự động dò, 9).** `tests/test_fe_event_store.py::test_ES01_logged_in_user_gets_backend_events_not_mock_data`, `tests/test_fe_event_store.py::test_ES02_request_covers_a_month_back_and_a_semester_ahead_and_asks_for_200`, `tests/test_fe_event_store.py::test_ES03_nobody_logged_in_means_demo_events_and_no_request`, `tests/test_fe_event_store.py::test_ES04_failures_keep_the_old_events_and_record_the_reason`, `tests/test_fe_event_store.py::test_ES05_events_without_usable_times_are_dropped_and_the_rest_sorted`, `tests/test_fe_event_store.py::test_ES06_by_date_groups_events_for_the_calendar_cells` …
- **Vị trí.** [sourceCode/FE/event_store.py:57](../../../sourceCode/FE/event_store.py#L57)

<a id="sourcecode-fe-event_store-py-eventstore-__init__"></a>
<!-- def: sourceCode/FE/event_store.py::EventStore.__init__ -->
### `EventStore.__init__`

`def __init__(self) -> None`

- **Mục đích.** Khởi tạo rỗng.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `None`.
- **Luồng xử lý.** `is_demo=True`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_store.py:58](../../../sourceCode/FE/event_store.py#L58)

<a id="sourcecode-fe-event_store-py-eventstore-set_events"></a>
<!-- def: sourceCode/FE/event_store.py::EventStore.set_events -->
### `EventStore.set_events`

`def set_events(self, raw_events: list[dict], demo: bool=False) -> None`

- **Mục đích.** Thay danh sách và báo thay đổi.
- **Input/Output (tự động dò).** Vào: `raw_events` (`list[dict]`), `demo` (`bool`). Ra: `None`.
- **Luồng xử lý.** normalize, sắp theo chuỗi ISO, gọi listener.
- **Kiến thức cần học.** Sắp chuỗi ISO chỉ đúng khi cùng offset/định dạng.
- **Lỗi thường gặp.** Trộn offset khác nhau làm sai thứ tự.
- **Gọi tới trong repo (tự động dò theo tên).** `normalize`
- **Test liên quan (tự động dò, 4).** `tests/test_fe_event_store.py::test_ES04_failures_keep_the_old_events_and_record_the_reason`, `tests/test_fe_event_store.py::test_ES05_events_without_usable_times_are_dropped_and_the_rest_sorted`, `tests/test_fe_event_store.py::test_ES06_by_date_groups_events_for_the_calendar_cells`, `tests/test_fe_event_store.py::test_ES07_listeners_are_told_when_the_events_change`
- **Vị trí.** [sourceCode/FE/event_store.py:68](../../../sourceCode/FE/event_store.py#L68)

<a id="sourcecode-fe-event_store-py-eventstore-use_demo"></a>
<!-- def: sourceCode/FE/event_store.py::EventStore.use_demo -->
### `EventStore.use_demo`

`def use_demo(self) -> None`

- **Mục đích.** Nạp dữ liệu giả.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `None`.
- **Luồng xử lý.** Import trễ `mock_data`, xóa cache và suggestions.
- **Kiến thức cần học.** Demo mode phải gắn nhãn rõ.
- **Lỗi thường gặp.** Người dùng tưởng dữ liệu thật.
- **Gọi tới trong repo (tự động dò theo tên).** `set_events`
- **Test liên quan (tự động dò, 1).** `tests/test_fe_event_store.py::test_ES07_listeners_are_told_when_the_events_change`
- **Vị trí.** [sourceCode/FE/event_store.py:75](../../../sourceCode/FE/event_store.py#L75)

<a id="sourcecode-fe-event_store-py-eventstore-by_date"></a>
<!-- def: sourceCode/FE/event_store.py::EventStore.by_date -->
### `EventStore.by_date`

`def by_date(self) -> dict[date, list[dict]]`

- **Mục đích.** Nhóm theo ngày bắt đầu.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `dict[date, list[dict]]`.
- **Luồng xử lý.** `defaultdict(list)`.
- **Kiến thức cần học.** Index trong bộ nhớ.
- **Lỗi thường gặp.** Sự kiện qua nửa đêm chỉ hiện ở ngày đầu.
- **Test liên quan (tự động dò, 1).** `tests/test_fe_event_store.py::test_ES06_by_date_groups_events_for_the_calendar_cells`
- **Vị trí.** [sourceCode/FE/event_store.py:83](../../../sourceCode/FE/event_store.py#L83)

<a id="sourcecode-fe-event_store-py-eventstore-on_change"></a>
<!-- def: sourceCode/FE/event_store.py::EventStore.on_change -->
### `EventStore.on_change`

`def on_change(self, callback) -> None`

- **Mục đích.** Đăng ký listener.
- **Input/Output (tự động dò).** Vào: `callback`. Ra: `None`.
- **Luồng xử lý.** Không thêm trùng.
- **Kiến thức cần học.** Observer.
- **Lỗi thường gặp.** Không có hủy đăng ký.
- **Test liên quan (tự động dò, 1).** `tests/test_fe_event_store.py::test_ES07_listeners_are_told_when_the_events_change`
- **Vị trí.** [sourceCode/FE/event_store.py:90](../../../sourceCode/FE/event_store.py#L90)

<a id="sourcecode-fe-event_store-py-eventstore-refresh"></a>
<!-- def: sourceCode/FE/event_store.py::EventStore.refresh -->
### `EventStore.refresh`

`def refresh(self, api, today: date | None=None, on_done=None) -> None`

- **Mục đích.** Tải lại quanh hôm nay (-31/+150 ngày).
- **Input/Output (tự động dò).** Vào: `api`, `today` (`date | None`), `on_done`. Ra: `None`.
- **Luồng xử lý.** Chưa đăng nhập thì demo; gọi `_fetch_range`, rồi `refresh_suggestions`.
- **Kiến thức cần học.** Windowed sync.
- **Lỗi thường gặp.** `start/end` gửi không offset, server hiểu là +07:00.
- **Gọi tới trong repo (tự động dò theo tên).** `use_demo`, `set_events`, `_fetch_range`, `refresh_suggestions`
- **Test liên quan (tự động dò, 6).** `tests/test_fe_event_store.py::test_ES01_logged_in_user_gets_backend_events_not_mock_data`, `tests/test_fe_event_store.py::test_ES02_request_covers_a_month_back_and_a_semester_ahead_and_asks_for_200`, `tests/test_fe_event_store.py::test_ES03_nobody_logged_in_means_demo_events_and_no_request`, `tests/test_fe_event_store.py::test_ES04_failures_keep_the_old_events_and_record_the_reason`, `tests/test_priority1_fixes.py::test_P1F09_the_calendar_loads_more_than_200_events`, `tests/test_priority2_fixes.py::test_P2F07_suggested_blocks_are_kept_apart_from_real_events`
- **Vị trí.** [sourceCode/FE/event_store.py:96](../../../sourceCode/FE/event_store.py#L96)

<a id="sourcecode-fe-event_store-py-eventstore-refresh-ok"></a>
<!-- def: sourceCode/FE/event_store.py::EventStore.refresh.ok -->
### `EventStore.refresh.ok`

`def ok(events)`

- **Mục đích.** Nhận dữ liệu.
- **Input/Output (tự động dò).** Vào: `events`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Cập nhật cache và events.
- **Kiến thức cần học.** Callback.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `set_events`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_store.py:112](../../../sourceCode/FE/event_store.py#L112)

<a id="sourcecode-fe-event_store-py-eventstore-refresh-fail"></a>
<!-- def: sourceCode/FE/event_store.py::EventStore.refresh.fail -->
### `EventStore.refresh.fail`

`def fail(message)`

- **Mục đích.** Ghi lỗi.
- **Input/Output (tự động dò).** Vào: `message`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Giữ dữ liệu cũ.
- **Kiến thức cần học.** Stale data khi lỗi.
- **Lỗi thường gặp.** UI không hiện `last_error`.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_store.py:120](../../../sourceCode/FE/event_store.py#L120)

<a id="sourcecode-fe-event_store-py-eventstore-refresh_suggestions"></a>
<!-- def: sourceCode/FE/event_store.py::EventStore.refresh_suggestions -->
### `EventStore.refresh_suggestions`

`def refresh_suggestions(self, api) -> None`

- **Mục đích.** Tải proposal đang chờ thành khối SUGGESTED.
- **Input/Output (tự động dò).** Vào: `api`. Ra: `None`.
- **Luồng xử lý.** Bung khối chính và `extra_slots`; lỗi thì xóa hết.
- **Kiến thức cần học.** Đồng bộ trạng thái (AGENTS.md 10.3).
- **Lỗi thường gặp.** Quên gọi sau thao tác proposal.
- **Gọi tới trong repo (tự động dò theo tên).** `normalize`, `apply`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_store.py:128](../../../sourceCode/FE/event_store.py#L128)

<a id="sourcecode-fe-event_store-py-eventstore-refresh_suggestions-apply"></a>
<!-- def: sourceCode/FE/event_store.py::EventStore.refresh_suggestions.apply -->
### `EventStore.refresh_suggestions.apply`

`def apply(items: list[dict]) -> None`

- **Mục đích.** Gán và báo listener.
- **Input/Output (tự động dò).** Vào: `items` (`list[dict]`). Ra: `None`.
- **Luồng xử lý.** Như trên.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_store.py:134](../../../sourceCode/FE/event_store.py#L134)

<a id="sourcecode-fe-event_store-py-eventstore-refresh_suggestions-ok"></a>
<!-- def: sourceCode/FE/event_store.py::EventStore.refresh_suggestions.ok -->
### `EventStore.refresh_suggestions.ok`

`def ok(_req, result)`

- **Mục đích.** Chuyển proposal thành block.
- **Input/Output (tự động dò).** Vào: `_req`, `result`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Dùng `normalize` với kind SUGGESTED.
- **Kiến thức cần học.** Mapping.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `normalize`, `apply`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_store.py:139](../../../sourceCode/FE/event_store.py#L139)

<a id="sourcecode-fe-event_store-py-eventstore-_fetch_range"></a>
<!-- def: sourceCode/FE/event_store.py::EventStore._fetch_range -->
### `EventStore._fetch_range`

`def _fetch_range(api, start: datetime, end: datetime, on_complete, on_fail) -> None`

- **Mục đích.** Lấy đủ mọi event trong khoảng.
- **Input/Output (tự động dò).** Vào: `api`, `start` (`datetime`), `end` (`datetime`), `on_complete`, `on_fail`. Ra: `None`.
- **Luồng xử lý.** Nếu trả đủ 200 thì chia đôi và hỏi lại; khử trùng theo id; gọi đúng một callback.
- **Kiến thức cần học.** Recursive partitioning, fan-out/fan-in bất đồng bộ.
- **Lỗi thường gặp.** Hơn 200 event trong một ngày vẫn bị cắt.
- **Gọi tới trong repo (tự động dò theo tên).** `request`, `on_fail`, `abort`, `list_events`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_store.py:153](../../../sourceCode/FE/event_store.py#L153)

<a id="sourcecode-fe-event_store-py-eventstore-_fetch_range-request"></a>
<!-- def: sourceCode/FE/event_store.py::EventStore._fetch_range.request -->
### `EventStore._fetch_range.request`

`def request(lo: datetime, hi: datetime) -> None`

- **Mục đích.** Gửi một yêu cầu con.
- **Input/Output (tự động dò).** Vào: `lo` (`datetime`), `hi` (`datetime`). Ra: `None`.
- **Luồng xử lý.** Tăng `pending`, gọi API.
- **Kiến thức cần học.** Đếm in-flight.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `on_fail`, `abort`, `list_events`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_store.py:161](../../../sourceCode/FE/event_store.py#L161)

<a id="sourcecode-fe-event_store-py-eventstore-_fetch_range-request-ok"></a>
<!-- def: sourceCode/FE/event_store.py::EventStore._fetch_range.request.ok -->
### `EventStore._fetch_range.request.ok`

`def ok(_req, result)`

- **Mục đích.** Xử lý trang.
- **Input/Output (tự động dò).** Vào: `_req`, `result`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Chia hoặc gom; khi `pending=0` thì hoàn tất.
- **Kiến thức cần học.** Thứ tự: tạo con trước khi giảm pending.
- **Lỗi thường gặp.** Giảm trước khi tạo con sẽ hoàn tất sớm.
- **Gọi tới trong repo (tự động dò theo tên).** `request`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_store.py:164](../../../sourceCode/FE/event_store.py#L164)

<a id="sourcecode-fe-event_store-py-eventstore-_fetch_range-request-abort"></a>
<!-- def: sourceCode/FE/event_store.py::EventStore._fetch_range.request.abort -->
### `EventStore._fetch_range.request.abort`

`def abort(message)`

- **Mục đích.** Dừng một lần duy nhất.
- **Input/Output (tự động dò).** Vào: `message`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Cờ `failed`.
- **Kiến thức cần học.** Idempotent failure.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `on_fail`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_store.py:182](../../../sourceCode/FE/event_store.py#L182)

<a id="sourcecode-fe-event_store-py-eventstore-_fetch_range-request-failed"></a>
<!-- def: sourceCode/FE/event_store.py::EventStore._fetch_range.request.failed -->
### `EventStore._fetch_range.request.failed`

`def failed(_req, result)`

- **Mục đích.** Server từ chối.
- **Input/Output (tự động dò).** Vào: `_req`, `result`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Lấy `detail`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `abort`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_store.py:187](../../../sourceCode/FE/event_store.py#L187)

<a id="sourcecode-fe-event_store-py-eventstore-_fetch_range-request-error"></a>
<!-- def: sourceCode/FE/event_store.py::EventStore._fetch_range.request.error -->
### `EventStore._fetch_range.request.error`

`def error(_req, err)`

- **Mục đích.** Lỗi mạng.
- **Input/Output (tự động dò).** Vào: `_req`, `err`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Gọi abort.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `abort`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_store.py:191](../../../sourceCode/FE/event_store.py#L191)

<a id="sourcecode-fe-event_store-py-eventstore-ensure_date_loaded"></a>
<!-- def: sourceCode/FE/event_store.py::EventStore.ensure_date_loaded -->
### `EventStore.ensure_date_loaded`

`def ensure_date_loaded(self, api, target_date: date, on_done=None) -> None`

- **Mục đích.** Tải thêm khi xem ngoài cửa sổ.
- **Input/Output (tự động dò).** Vào: `api`, `target_date` (`date`), `on_done`. Ra: `None`.
- **Luồng xử lý.** Trong cache thì thôi.
- **Kiến thức cần học.** Cache hit.
- **Lỗi thường gặp.** Trong lúc đang tải có thể gọi trùng.
- **Gọi tới trong repo (tự động dò theo tên).** `refresh`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_store.py:198](../../../sourceCode/FE/event_store.py#L198)

<a id="sourcecode-fe-fallback-py"></a>
<!-- file: sourceCode/FE/fallback.py -->
## `sourceCode/FE/fallback.py`

**Vai trò.** Dự phòng phía client khi AI quá chậm/mất mạng (P1-9): giới hạn thời gian, parser offline tối giản, cắt khung trống theo thời lượng. Thuần Python.

**Biến môi trường:** `ASSISTANT_AI_TIMEOUT` (mặc định 9 s). **Được dùng bởi:** `api_client.py`, `chat_screen.py`, `event_modals.py`. **Test:** `tests/test_fe_fallback.py`, `tests/test_frontend.py`.

**Kiến thức:** defense in depth (client và server đều có timeout), trùng lặp có chủ ý với `services/nlu.py` (nguy cơ lệch hành vi).

- **File:** [sourceCode/FE/fallback.py](../../../sourceCode/FE/fallback.py)
- **Được import bởi (tự động dò):** `sourceCode/FE/api_client.py`, `sourceCode/FE/chat_screen.py`

<a id="sourcecode-fe-fallback-py-_has_clock_marker"></a>
<!-- def: sourceCode/FE/fallback.py::_has_clock_marker -->
### `_has_clock_marker`

`def _has_clock_marker(match) -> bool`

- **Mục đích.** Khớp có dấu hiệu giờ thật không.
- **Input/Output (tự động dò).** Vào: `match`. Ra: `bool`.
- **Luồng xử lý.** Có buổi hoặc `h/giờ/:`.
- **Kiến thức cần học.** Phân biệt "5 đến 6 tiếng" và "5h đến 6h".
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/fallback.py:94](../../../sourceCode/FE/fallback.py#L94)

<a id="sourcecode-fe-fallback-py-_strip_clock"></a>
<!-- def: sourceCode/FE/fallback.py::_strip_clock -->
### `_strip_clock`

`def _strip_clock(text: str) -> str`

- **Mục đích.** Che giờ.
- **Input/Output (tự động dò).** Vào: `text` (`str`). Ra: `str`.
- **Luồng xử lý.** Thay khoảng và mốc.
- **Kiến thức cần học.** Như NLU server.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_has_clock_marker`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/fallback.py:101](../../../sourceCode/FE/fallback.py#L101)

<a id="sourcecode-fe-fallback-py-_hour24"></a>
<!-- def: sourceCode/FE/fallback.py::_hour24 -->
### `_hour24`

`def _hour24(hour: int, period: str | None) -> int`

- **Mục đích.** Sang 24h.
- **Input/Output (tự động dò).** Vào: `hour` (`int`), `period` (`str | None`). Ra: `int`.
- **Luồng xử lý.** Quy tắc am/pm/buổi.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Khác nhẹ bản server ở "12 pm".
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/fallback.py:107](../../../sourceCode/FE/fallback.py#L107)

<a id="sourcecode-fe-fallback-py-parse_clock_window"></a>
<!-- def: sourceCode/FE/fallback.py::parse_clock_window -->
### `parse_clock_window`

`def parse_clock_window(text: str) -> tuple[int, int] | None`

- **Mục đích.** Khoảng giờ ra phút.
- **Input/Output (tự động dò).** Vào: `text` (`str`). Ra: `tuple[int, int] | None`.
- **Luồng xử lý.** Duyệt mọi khớp có marker, suy chiều.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Giờ 24 được chấp nhận ở đầu cuối.
- **Gọi tới trong repo (tự động dò theo tên).** `_has_clock_marker`, `_hour24`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_privacy_nlu.py::test_clock_range_vs_duration_range_disambiguation`
- **Vị trí.** [sourceCode/FE/fallback.py:118](../../../sourceCode/FE/fallback.py#L118)

<a id="sourcecode-fe-fallback-py-parse_clock_constraint"></a>
<!-- def: sourceCode/FE/fallback.py::parse_clock_constraint -->
### `parse_clock_constraint`

`def parse_clock_constraint(text: str) -> tuple[int, int] | None`

- **Mục đích.** Thêm mốc một phía.
- **Input/Output (tự động dò).** Vào: `text` (`str`). Ra: `tuple[int, int] | None`.
- **Luồng xử lý.** Như server.
- **Kiến thức cần học.** Parity test.
- **Lỗi thường gặp.** Sửa một bên quên bên kia.
- **Gọi tới trong repo (tự động dò theo tên).** `parse_clock_window`, `_hour24`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_casual_durations_and_one_sided_clock_bounds`
- **Vị trí.** [sourceCode/FE/fallback.py:136](../../../sourceCode/FE/fallback.py#L136)

<a id="sourcecode-fe-fallback-py-_ceil_15m"></a>
<!-- def: sourceCode/FE/fallback.py::_ceil_15m -->
### `_ceil_15m`

`def _ceil_15m(dt)`

- **Mục đích.** Làm tròn lên lưới.
- **Input/Output (tự động dò).** Vào: `dt`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Có giây thì lên phút kế.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/fallback.py:162](../../../sourceCode/FE/fallback.py#L162)

<a id="sourcecode-fe-fallback-py-_range_minutes"></a>
<!-- def: sourceCode/FE/fallback.py::_range_minutes -->
### `_range_minutes`

`def _range_minutes(text: str) -> int | None`

- **Mục đích.** Độ dài khoảng.
- **Input/Output (tự động dò).** Vào: `text` (`str`). Ra: `int | None`.
- **Luồng xử lý.** Hiệu hai đầu.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `parse_clock_window`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/fallback.py:175](../../../sourceCode/FE/fallback.py#L175)

<a id="sourcecode-fe-fallback-py-clip_slot_to_window"></a>
<!-- def: sourceCode/FE/fallback.py::clip_slot_to_window -->
### `clip_slot_to_window`

`def clip_slot_to_window(slot_start: str, slot_end: str, window: tuple[str, str] | None, duration_minutes: int | None=None) -> tuple[str, str]`

- **Mục đích.** Đặt task đúng khung giờ yêu cầu trong khoảng trống đã chọn.
- **Input/Output (tự động dò).** Vào: `slot_start` (`str`), `slot_end` (`str`), `window` (`tuple[str, str] | None`), `duration_minutes` (`int | None`). Ra: `tuple[str, str]`.
- **Luồng xử lý.** Khung nằm trọn thì cắt; làm tròn; giới hạn theo thời lượng.
- **Kiến thức cần học.** Interval clipping.
- **Lỗi thường gặp.** Không đủ chỗ thì trả khoảng ngắn hơn thời lượng.
- **Gọi tới trong repo (tự động dò theo tên).** `_ceil_15m`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_assistant_reminders_api.py::test_fe_fallback_slot_slicing_and_clip_duration`
- **Vị trí.** [sourceCode/FE/fallback.py:180](../../../sourceCode/FE/fallback.py#L180)

<a id="sourcecode-fe-fallback-py-slice_slots_to_duration"></a>
<!-- def: sourceCode/FE/fallback.py::slice_slots_to_duration -->
### `slice_slots_to_duration`

`def slice_slots_to_duration(slots: list[dict], duration_minutes: int, requested_window: tuple[str, str] | None=None, max_slots: int=12) -> list[dict]`

- **Mục đích.** Cắt khoảng rộng thành khối.
- **Input/Output (tự động dò).** Vào: `slots` (`list[dict]`), `duration_minutes` (`int`), `requested_window` (`tuple[str, str] | None`), `max_slots` (`int`). Ra: `list[dict]`.
- **Luồng xử lý.** Ưu tiên trong khung yêu cầu, không có thì toàn khoảng; tối đa 12.
- **Kiến thức cần học.** Tương tự `_slice_fallback_slots` ở server.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_ceil_15m`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_assistant_reminders_api.py::test_fe_fallback_slot_slicing_and_clip_duration`
- **Vị trí.** [sourceCode/FE/fallback.py:219](../../../sourceCode/FE/fallback.py#L219)

<a id="sourcecode-fe-fallback-py-is_timeout"></a>
<!-- def: sourceCode/FE/fallback.py::is_timeout -->
### `is_timeout`

`def is_timeout(error) -> bool`

- **Mục đích.** Phân biệt timeout và không kết nối.
- **Input/Output (tự động dò).** Vào: `error`. Ra: `bool`.
- **Luồng xử lý.** Kiểm kiểu và chuỗi.
- **Kiến thức cần học.** Phân loại lỗi mạng.
- **Lỗi thường gặp.** Thông báo bản địa hóa không chứa "timeout".
- **Test liên quan (tự động dò, 1).** `tests/test_fe_fallback.py::test_FB01_timeouts_are_recognised_but_refused_connections_are_not`
- **Vị trí.** [sourceCode/FE/fallback.py:276](../../../sourceCode/FE/fallback.py#L276)

<a id="sourcecode-fe-fallback-py-_word_to_int"></a>
<!-- def: sourceCode/FE/fallback.py::_word_to_int -->
### `_word_to_int`

`def _word_to_int(raw: str) -> int | None`

- **Mục đích.** Số bằng lời.
- **Input/Output (tự động dò).** Vào: `raw` (`str`). Ra: `int | None`.
- **Luồng xử lý.** Tra bảng.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/fallback.py:283](../../../sourceCode/FE/fallback.py#L283)

<a id="sourcecode-fe-fallback-py-_extract_casual_duration"></a>
<!-- def: sourceCode/FE/fallback.py::_extract_casual_duration -->
### `_extract_casual_duration`

`def _extract_casual_duration(text: str) -> int | None`

- **Mục đích.** Thời lượng thông tục.
- **Input/Output (tự động dò).** Vào: `text` (`str`). Ra: `int | None`.
- **Luồng xử lý.** Như server.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_word_to_int`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/fallback.py:298](../../../sourceCode/FE/fallback.py#L298)

<a id="sourcecode-fe-fallback-py-parse_request"></a>
<!-- def: sourceCode/FE/fallback.py::parse_request -->
### `parse_request`

`def parse_request(text: str, default_minutes: int=60) -> dict`

- **Mục đích.** Parser offline cho picker thủ công.
- **Input/Output (tự động dò).** Vào: `text` (`str`), `default_minutes` (`int`). Ra: `dict`.
- **Luồng xử lý.** Trích thời lượng (mặc định 60), làm sạch tiêu đề, thêm khung giờ; `fallback_mode=True`.
- **Kiến thức cần học.** Best-effort extraction.
- **Lỗi thường gặp.** Tiêu đề rỗng thành "Activity".
- **Gọi tới trong repo (tự động dò theo tên).** `_strip_clock`, `_extract_casual_duration`, `_range_minutes`, `parse_clock_constraint`
- **Test liên quan (tự động dò, 6).** `tests/test_fe_fallback.py::test_FB02_parse_request_reads_duration_and_activity`, `tests/test_fe_fallback.py::test_FB03_parse_request_units`, `tests/test_fe_fallback.py::test_FB04_missing_or_absurd_duration_falls_back_to_60`, `tests/test_fe_fallback.py::test_FB05_empty_title_gets_a_default_name`, `tests/test_fe_fallback.py::test_FB07_offline_parser_handles_time_ranges_and_clock_times`, `tests/test_fe_fallback.py::test_FB08_offline_parser_strips_english_dates_tod_and_boilerplate`
- **Vị trí.** [sourceCode/FE/fallback.py:328](../../../sourceCode/FE/fallback.py#L328)

<a id="sourcecode-fe-main-py"></a>
<!-- file: sourceCode/FE/main.py -->
## `sourceCode/FE/main.py`

**Vai trò.** Điểm vào app Kivy/KivyMD (`MainApp`). Trên Android vô hiệu ripple FBO của KivyMD (tránh crash driver Adreno theo ghi chú trong mã), xin quyền thông báo, xử lý nút Back/Esc.

**Phụ thuộc:** `kivy`, `kivymd`, `notifier`, `screen_manager`. **Chạy (PC):** `py -3.12 -m pip install -r requirements-endUser.txt` rồi trong `sourceCode/FE`: `..\..\.venv\Scripts\python.exe main.py`. Cần backend đang chạy.

**Android:** buildozer dùng chính file này; `service/main.py` là foreground service nhắc lịch.

**Kiến thức:** vòng đời app Kivy (`build`, `run`), event binding, `Clock`, canvas instructions, monkey patching, phát hiện nền tảng.

- **File:** [sourceCode/FE/main.py](../../../sourceCode/FE/main.py)
- **Import nội bộ (tự động dò):** `sourceCode/FE/notifier.py`, `sourceCode/FE/screen_manager.py`

<a id="sourcecode-fe-main-py-mainapp"></a>
<!-- def: sourceCode/FE/main.py::MainApp -->
### `MainApp`

`class MainApp(MDApp)`

- **Mục đích.** Lớp ứng dụng chính, kế thừa `MDApp`.
- **Input/Output (tự động dò).** Method: `build`, `_on_keyboard`, `_show_exit_toast`, `_hide_exit_toast`.
- **Luồng xử lý.** `build` trả widget gốc.
- **Kiến thức cần học.** Kivy App.
- **Lỗi thường gặp.** Tạo widget trước khi `build` (chưa có theme).
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/main.py:32](../../../sourceCode/FE/main.py#L32)

<a id="sourcecode-fe-main-py-mainapp-build"></a>
<!-- def: sourceCode/FE/main.py::MainApp.build -->
### `MainApp.build`

`def build(self)`

- **Mục đích.** Khởi tạo theme, trạng thái back, quyền Android, `AppScreenManager`, bắt phím.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Trả `self.sm`.
- **Kiến thức cần học.** `Window.softinput_mode`.
- **Lỗi thường gặp.** Quên `return` cho màn hình đen.
- **Gọi tới trong repo (tự động dò theo tên).** `request_android_notification_permission`, `AppScreenManager`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/main.py:35](../../../sourceCode/FE/main.py#L35)

<a id="sourcecode-fe-main-py-mainapp-_on_keyboard"></a>
<!-- def: sourceCode/FE/main.py::MainApp._on_keyboard -->
### `MainApp._on_keyboard`

`def _on_keyboard(self, window, key: int, scancode: int, codepoint: str, modifier: list) -> bool`

- **Mục đích.** Xử lý phím 27.
- **Input/Output (tự động dò).** Vào: `window`, `key` (`int`), `scancode` (`int`), `codepoint` (`str`), `modifier` (`list`). Ra: `bool`.
- **Luồng xử lý.** Ưu tiên đóng modal/lùi màn; ở màn gốc yêu cầu nhấn 2 lần trong 2 s.
- **Kiến thức cần học.** Trả `True` để chặn hành vi mặc định.
- **Lỗi thường gặp.** Dùng `time.time` bị ảnh hưởng chỉnh giờ; ở đây dùng `monotonic`.
- **Gọi tới trong repo (tự động dò theo tên).** `handle_back_button`, `_hide_exit_toast`, `_show_exit_toast`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/main.py:58](../../../sourceCode/FE/main.py#L58)

<a id="sourcecode-fe-main-py-mainapp-_show_exit_toast"></a>
<!-- def: sourceCode/FE/main.py::MainApp._show_exit_toast -->
### `MainApp._show_exit_toast`

`def _show_exit_toast(self) -> None`

- **Mục đích.** Hiện thông báo thoát.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `None`.
- **Luồng xử lý.** Tạo Label, vẽ nền bo góc, bind pos/size, thêm vào Window, hẹn ẩn.
- **Kiến thức cần học.** `canvas.before`.
- **Lỗi thường gặp.** Không cập nhật hình nền khi layout đổi nếu quên bind.
- **Gọi tới trong repo (tự động dò theo tên).** `_hide_exit_toast`, `add_widget`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/main.py:82](../../../sourceCode/FE/main.py#L82)

<a id="sourcecode-fe-main-py-mainapp-_hide_exit_toast"></a>
<!-- def: sourceCode/FE/main.py::MainApp._hide_exit_toast -->
### `MainApp._hide_exit_toast`

`def _hide_exit_toast(self) -> None`

- **Mục đích.** Gỡ toast.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `None`.
- **Luồng xử lý.** Kiểm `parent` rồi remove.
- **Kiến thức cần học.** Idempotent cleanup.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/main.py:111](../../../sourceCode/FE/main.py#L111)

<a id="sourcecode-fe-mock_data-py"></a>
<!-- file: sourceCode/FE/mock_data.py -->
## `sourceCode/FE/mock_data.py`

**Vai trò.** Danh sách `mock_events` giả cho chế độ demo khi chưa đăng nhập. Không có hàm. **Dùng bởi:** `event_store.use_demo`. **Cần học:** fixture/demo data; tuyệt đối không trộn với dữ liệu thật.

- **File:** [sourceCode/FE/mock_data.py](../../../sourceCode/FE/mock_data.py)
- **Được import bởi (tự động dò):** `sourceCode/FE/event_store.py`

<a id="sourcecode-fe-notifier-py"></a>
<!-- file: sourceCode/FE/notifier.py -->
## `sourceCode/FE/notifier.py`

**Vai trò.** Nhắc lịch cục bộ trên thiết bị (P2-9): hẹn timer, thông báo hệ thống, popup xác nhận/báo lại, báo audit về server, phối hợp với Android service qua `alarm_queue`.

**Phụ thuộc:** `alarm_queue`; tùy chọn Kivy, `jnius`, `plyer`, `android.permissions`. **Test:** `tests/test_fe_notifier.py`.

**Tình trạng:** phần Android (jnius, `AndroidService`) ghi rõ **chưa chạy trên máy thật**.

**Kiến thức:** local notification so với push, Android NotificationChannel (API 26+), quyền POST_NOTIFICATIONS (API 33+), PendingIntent immutable, foreground service, dependency injection để test thời gian.

- **File:** [sourceCode/FE/notifier.py](../../../sourceCode/FE/notifier.py)
- **Import nội bộ (tự động dò):** `sourceCode/FE/alarm_queue.py`, `sourceCode/FE/api_client.py`, `sourceCode/FE/event_store.py`
- **Được import bởi (tự động dò):** `sourceCode/FE/auth_screen.py`, `sourceCode/FE/chat_screen.py`, `sourceCode/FE/event_modals.py`, `sourceCode/FE/main.py`, `sourceCode/FE/side_bar_menu.py`

<a id="sourcecode-fe-notifier-py-get_snooze_interval"></a>
<!-- def: sourceCode/FE/notifier.py::get_snooze_interval -->
### `get_snooze_interval`

`def get_snooze_interval() -> int`

- **Mục đích.** Đọc phút báo lại.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `int`.
- **Luồng xử lý.** Biến module.
- **Kiến thức cần học.** Global setting.
- **Lỗi thường gặp.** Không lưu qua lần mở app (tại module này).
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/notifier.py:43](../../../sourceCode/FE/notifier.py#L43)

<a id="sourcecode-fe-notifier-py-set_snooze_interval"></a>
<!-- def: sourceCode/FE/notifier.py::set_snooze_interval -->
### `set_snooze_interval`

`def set_snooze_interval(minutes: int) -> None`

- **Mục đích.** Đặt phút báo lại.
- **Input/Output (tự động dò).** Vào: `minutes` (`int`). Ra: `None`.
- **Luồng xử lý.** Tối thiểu 1.
- **Kiến thức cần học.** `global`.
- **Lỗi thường gặp.** Chuỗi không phải số ném `ValueError`.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/notifier.py:48](../../../sourceCode/FE/notifier.py#L48)

<a id="sourcecode-fe-notifier-py-devicenotificationmodal"></a>
<!-- def: sourceCode/FE/notifier.py::DeviceNotificationModal -->
### `DeviceNotificationModal`

`class DeviceNotificationModal(ModalView)`

- **Mục đích.** Popup nhắc với Confirm/Snooze, tự snooze sau 60 s.
- **Input/Output (tự động dò).** Method: `__init__`, `_tick`, `confirm_action`, `snooze_action`.
- **Luồng xử lý.** ModalView.
- **Kiến thức cần học.** Kivy widget tree.
- **Lỗi thường gặp.** Không có Kivy thì lớp nền là `object`.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/notifier.py:54](../../../sourceCode/FE/notifier.py#L54)

<a id="sourcecode-fe-notifier-py-devicenotificationmodal-__init__"></a>
<!-- def: sourceCode/FE/notifier.py::DeviceNotificationModal.__init__ -->
### `DeviceNotificationModal.__init__`

`def __init__(self, event_id, title, room='', start_time_str='', offset_minutes=30, on_confirm=None, on_snooze=None, **kwargs)`

- **Mục đích.** Dựng UI và đồng hồ đếm.
- **Input/Output (tự động dò).** Vào: `event_id`, `title`, `room`, `start_time_str`, `offset_minutes`, `on_confirm`, `on_snooze`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Nhãn, nút, `Clock.schedule_interval`.
- **Kiến thức cần học.** KivyMD 2.0 API.
- **Lỗi thường gặp.** Quên hủy interval khi đóng.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/notifier.py:63](../../../sourceCode/FE/notifier.py#L63)

<a id="sourcecode-fe-notifier-py-devicenotificationmodal-_tick"></a>
<!-- def: sourceCode/FE/notifier.py::DeviceNotificationModal._tick -->
### `DeviceNotificationModal._tick`

`def _tick(self, dt)`

- **Mục đích.** Đếm ngược.
- **Input/Output (tự động dò).** Vào: `dt`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Hết giờ gọi snooze.
- **Kiến thức cần học.** Timer.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `cancel`, `snooze_action`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/notifier.py:157](../../../sourceCode/FE/notifier.py#L157)

<a id="sourcecode-fe-notifier-py-devicenotificationmodal-confirm_action"></a>
<!-- def: sourceCode/FE/notifier.py::DeviceNotificationModal.confirm_action -->
### `DeviceNotificationModal.confirm_action`

`def confirm_action(self, instance=None)`

- **Mục đích.** Xác nhận.
- **Input/Output (tự động dò).** Vào: `instance`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Hủy đếm, đóng, callback.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `cancel`, `on_confirm`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/notifier.py:167](../../../sourceCode/FE/notifier.py#L167)

<a id="sourcecode-fe-notifier-py-devicenotificationmodal-snooze_action"></a>
<!-- def: sourceCode/FE/notifier.py::DeviceNotificationModal.snooze_action -->
### `DeviceNotificationModal.snooze_action`

`def snooze_action(self, instance=None)`

- **Mục đích.** Báo lại.
- **Input/Output (tự động dò).** Vào: `instance`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Tương tự, gọi `on_snooze`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `cancel`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/notifier.py:175](../../../sourceCode/FE/notifier.py#L175)

<a id="sourcecode-fe-notifier-py-_default_timer"></a>
<!-- def: sourceCode/FE/notifier.py::_default_timer -->
### `_default_timer`

`def _default_timer(delay_seconds, callback)`

- **Mục đích.** Hẹn giờ.
- **Input/Output (tự động dò).** Vào: `delay_seconds`, `callback`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** `Clock.schedule_once` hoặc `threading.Timer`.
- **Kiến thức cần học.** UI thread và thread nền.
- **Lỗi thường gặp.** Timer chết cùng process.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/notifier.py:184](../../../sourceCode/FE/notifier.py#L184)

<a id="sourcecode-fe-notifier-py-_android_notify"></a>
<!-- def: sourceCode/FE/notifier.py::_android_notify -->
### `_android_notify`

`def _android_notify(title: str, message: str) -> bool`

- **Mục đích.** Thông báo native.
- **Input/Output (tự động dò).** Vào: `title` (`str`), `message` (`str`). Ra: `bool`.
- **Luồng xử lý.** jnius tạo channel, builder, PendingIntent.
- **Kiến thức cần học.** Pyjnius autoclass.
- **Lỗi thường gặp.** Chỉ chạy trong build Android.
- **Gọi tới trong repo (tự động dò theo tên).** `build`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/notifier.py:198](../../../sourceCode/FE/notifier.py#L198)

<a id="sourcecode-fe-notifier-py-_default_notify"></a>
<!-- def: sourceCode/FE/notifier.py::_default_notify -->
### `_default_notify`

`def _default_notify(title: str, message: str) -> None`

- **Mục đích.** Thông báo theo nền tảng.
- **Input/Output (tự động dò).** Vào: `title` (`str`), `message` (`str`). Ra: `None`.
- **Luồng xử lý.** Android native, rồi plyer, rồi print.
- **Kiến thức cần học.** Fallback chain.
- **Lỗi thường gặp.** plyer im lặng trên một số máy.
- **Gọi tới trong repo (tự động dò theo tên).** `_android_notify`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/notifier.py:266](../../../sourceCode/FE/notifier.py#L266)

<a id="sourcecode-fe-notifier-py-reminderscheduler"></a>
<!-- def: sourceCode/FE/notifier.py::ReminderScheduler -->
### `ReminderScheduler`

`class ReminderScheduler`

- **Mục đích.** Quản lý timer theo event.
- **Input/Output (tự động dò).** Method: `__init__`, `schedule`, `_is_valid_event_id`, `schedule_snooze`, `_format_start_time`, `schedule_from_confirm`, `cancel`, `cancel_all`, `sync_from_backend`, `pending`, `_fire`, `_take_over_from_service`, `report_service_deliveries`, `apply_cancellations`, `_on_confirmed`, `_on_snoozed`.
- **Luồng xử lý.** Dependency inject reporter/notify/timer/now.
- **Kiến thức cần học.** Testability.
- **Lỗi thường gặp.** Một timer mỗi event.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/notifier.py:282](../../../sourceCode/FE/notifier.py#L282)

<a id="sourcecode-fe-notifier-py-reminderscheduler-__init__"></a>
<!-- def: sourceCode/FE/notifier.py::ReminderScheduler.__init__ -->
### `ReminderScheduler.__init__`

`def __init__(self, reporter=None, notify=_default_notify, timer=_default_timer, now=None)`

- **Mục đích.** Khởi tạo trạng thái.
- **Input/Output (tự động dò).** Vào: `reporter`, `notify`, `timer`, `now`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** dict armed, epoch, set đã báo.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/notifier.py:283](../../../sourceCode/FE/notifier.py#L283)

<a id="sourcecode-fe-notifier-py-reminderscheduler-schedule"></a>
<!-- def: sourceCode/FE/notifier.py::ReminderScheduler.schedule -->
### `ReminderScheduler.schedule`

`def schedule(self, event_id: int, fire_at: str, title: str, room: str='', start_time_str: str='', offset_minutes: int=30, report_scheduled: bool=True) -> bool`

- **Mục đích.** Đặt báo.
- **Input/Output (tự động dò).** Vào: `event_id` (`int`), `fire_at` (`str`), `title` (`str`), `room` (`str`), `start_time_str` (`str`), `offset_minutes` (`int`), `report_scheduled` (`bool`). Ra: `bool`.
- **Luồng xử lý.** Hủy cũ; naive coi VN; quá 5 phút thì bỏ; hẹn timer; đăng ký Android; báo `scheduled`.
- **Kiến thức cần học.** Grace period.
- **Lỗi thường gặp.** Hai thiết bị cùng báo.
- **Gọi tới trong repo (tự động dò theo tên).** `cancel`, `_fire`, `android_alarm`, `_is_valid_event_id`, `report_reminder_scheduled`
- **Test liên quan (tự động dò, 7).** `tests/test_fe_notifier.py::test_NT01_future_reminder_is_armed_with_the_right_delay_and_audited`, `tests/test_fe_notifier.py::test_NT02_firing_shows_a_notification_and_reports_delivery`, `tests/test_fe_notifier.py::test_NT03_rescheduling_cancels_the_old_alarm`, `tests/test_fe_notifier.py::test_NT04_cancel_removes_the_alarm_and_unknown_cancel_is_harmless`, `tests/test_fe_notifier.py::test_NT05_recently_overdue_fires_now_but_long_past_is_skipped`, `tests/test_fe_notifier.py::test_NT07_naive_fire_at_is_treated_as_vietnam_time` …
- **Vị trí.** [sourceCode/FE/notifier.py:293](../../../sourceCode/FE/notifier.py#L293)

<a id="sourcecode-fe-notifier-py-reminderscheduler-_is_valid_event_id"></a>
<!-- def: sourceCode/FE/notifier.py::ReminderScheduler._is_valid_event_id -->
### `ReminderScheduler._is_valid_event_id`

`def _is_valid_event_id(event_id) -> bool`

- **Mục đích.** id hợp lệ để gọi API.
- **Input/Output (tự động dò).** Vào: `event_id`. Ra: `bool`.
- **Luồng xử lý.** Số nguyên dương, không phải bool.
- **Kiến thức cần học.** Chặn id demo.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/notifier.py:325](../../../sourceCode/FE/notifier.py#L325)

<a id="sourcecode-fe-notifier-py-reminderscheduler-schedule_snooze"></a>
<!-- def: sourceCode/FE/notifier.py::ReminderScheduler.schedule_snooze -->
### `ReminderScheduler.schedule_snooze`

`def schedule_snooze(self, event_id: int, title: str, room: str='', start_time_str: str='', snooze_minutes: int | None=None) -> None`

- **Mục đích.** Báo lại.
- **Input/Output (tự động dò).** Vào: `event_id` (`int`), `title` (`str`), `room` (`str`), `start_time_str` (`str`), `snooze_minutes` (`int | None`). Ra: `None`.
- **Luồng xử lý.** Tính delay, hẹn, đăng ký Android.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không cập nhật `fire_at` trên server.
- **Gọi tới trong repo (tự động dò theo tên).** `get_snooze_interval`, `cancel`, `_fire`, `android_alarm`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/notifier.py:331](../../../sourceCode/FE/notifier.py#L331)

<a id="sourcecode-fe-notifier-py-reminderscheduler-_format_start_time"></a>
<!-- def: sourceCode/FE/notifier.py::ReminderScheduler._format_start_time -->
### `ReminderScheduler._format_start_time`

`def _format_start_time(raw_start: str | None) -> str`

- **Mục đích.** Hiển thị "HH:MM (dd/mm)".
- **Input/Output (tự động dò).** Vào: `raw_start` (`str | None`). Ra: `str`.
- **Luồng xử lý.** Đổi `Z`, sang VN.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Lỗi trả rỗng.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/notifier.py:344](../../../sourceCode/FE/notifier.py#L344)

<a id="sourcecode-fe-notifier-py-reminderscheduler-schedule_from_confirm"></a>
<!-- def: sourceCode/FE/notifier.py::ReminderScheduler.schedule_from_confirm -->
### `ReminderScheduler.schedule_from_confirm`

`def schedule_from_confirm(self, response: dict) -> int`

- **Mục đích.** Đặt báo từ response confirm.
- **Input/Output (tự động dò).** Vào: `response` (`dict`). Ra: `int`.
- **Luồng xử lý.** Ghép reminder với event theo id.
- **Kiến thức cần học.** Hợp đồng API.
- **Lỗi thường gặp.** Đổi tên `event_id` ở BE.
- **Gọi tới trong repo (tự động dò theo tên).** `schedule`, `_format_start_time`
- **Test liên quan (tự động dò, 1).** `tests/test_fe_notifier.py::test_NT06_confirm_response_arms_one_alarm_per_block_with_event_titles`
- **Vị trí.** [sourceCode/FE/notifier.py:355](../../../sourceCode/FE/notifier.py#L355)

<a id="sourcecode-fe-notifier-py-reminderscheduler-cancel"></a>
<!-- def: sourceCode/FE/notifier.py::ReminderScheduler.cancel -->
### `ReminderScheduler.cancel`

`def cancel(self, event_id: int) -> bool`

- **Mục đích.** Hủy báo.
- **Input/Output (tự động dò).** Vào: `event_id` (`int`). Ra: `bool`.
- **Luồng xử lý.** Bỏ timer và bản ghi queue.
- **Kiến thức cần học.** Hai nơi lưu phải đồng bộ.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `cancel_android_alarm`
- **Test liên quan (tự động dò, 1).** `tests/test_fe_notifier.py::test_NT04_cancel_removes_the_alarm_and_unknown_cancel_is_harmless`
- **Vị trí.** [sourceCode/FE/notifier.py:371](../../../sourceCode/FE/notifier.py#L371)

<a id="sourcecode-fe-notifier-py-reminderscheduler-cancel_all"></a>
<!-- def: sourceCode/FE/notifier.py::ReminderScheduler.cancel_all -->
### `ReminderScheduler.cancel_all`

`def cancel_all(self) -> int`

- **Mục đích.** Hủy tất cả.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `int`.
- **Luồng xử lý.** Lặp.
- **Kiến thức cần học.** Logout.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `cancel`, `clear`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/notifier.py:381](../../../sourceCode/FE/notifier.py#L381)

<a id="sourcecode-fe-notifier-py-reminderscheduler-sync_from_backend"></a>
<!-- def: sourceCode/FE/notifier.py::ReminderScheduler.sync_from_backend -->
### `ReminderScheduler.sync_from_backend`

`def sync_from_backend(self, api_client, store_events: list[dict] | None=None) -> None`

- **Mục đích.** Đồng bộ báo từ server.
- **Input/Output (tự động dò).** Vào: `api_client`, `store_events` (`list[dict] | None`). Ra: `None`.
- **Luồng xử lý.** Báo cáo giao của service trước; lấy audit; hủy hết; đặt lại các nhắc chưa giao.
- **Kiến thức cần học.** Reconciliation.
- **Lỗi thường gặp.** Lỗi mạng bị nuốt.
- **Gọi tới trong repo (tự động dò theo tên).** `report_service_deliveries`, `cancel_all`, `schedule`, `_format_start_time`, `get_reminders`
- **Test liên quan (tự động dò, 1).** `tests/test_priority2_fixes.py::test_P2F10_service_deliveries_are_reported_with_their_time_and_not_repeated`
- **Vị trí.** [sourceCode/FE/notifier.py:390](../../../sourceCode/FE/notifier.py#L390)

<a id="sourcecode-fe-notifier-py-reminderscheduler-sync_from_backend-_on_ok"></a>
<!-- def: sourceCode/FE/notifier.py::ReminderScheduler.sync_from_backend._on_ok -->
### `ReminderScheduler.sync_from_backend._on_ok`

`def _on_ok(req, res)`

- **Mục đích.** Xử lý danh sách.
- **Input/Output (tự động dò).** Vào: `req`, `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Bỏ đã giao hoặc service đã hiện; schedule.
- **Kiến thức cần học.** Dedup theo (id, epoch).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `cancel_all`, `schedule`, `_format_start_time`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/notifier.py:397](../../../sourceCode/FE/notifier.py#L397)

<a id="sourcecode-fe-notifier-py-reminderscheduler-pending"></a>
<!-- def: sourceCode/FE/notifier.py::ReminderScheduler.pending -->
### `ReminderScheduler.pending`

`def pending(self) -> list[int]`

- **Mục đích.** Id đang hẹn.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `list[int]`.
- **Luồng xử lý.** Sắp.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò, 7).** `tests/test_fe_notifier.py::test_NT01_future_reminder_is_armed_with_the_right_delay_and_audited`, `tests/test_fe_notifier.py::test_NT02_firing_shows_a_notification_and_reports_delivery`, `tests/test_fe_notifier.py::test_NT03_rescheduling_cancels_the_old_alarm`, `tests/test_fe_notifier.py::test_NT05_recently_overdue_fires_now_but_long_past_is_skipped`, `tests/test_fe_notifier.py::test_NT06_confirm_response_arms_one_alarm_per_block_with_event_titles`, `tests/test_priority2_fixes.py::test_P2F08_the_alarm_queue_hands_each_due_alarm_to_one_reader` …
- **Vị trí.** [sourceCode/FE/notifier.py:434](../../../sourceCode/FE/notifier.py#L434)

<a id="sourcecode-fe-notifier-py-reminderscheduler-_fire"></a>
<!-- def: sourceCode/FE/notifier.py::ReminderScheduler._fire -->
### `ReminderScheduler._fire`

`def _fire(self, event_id: int, title: str, room: str, start_time_str: str, offset_minutes: int) -> None`

- **Mục đích.** Đến giờ.
- **Input/Output (tự động dò).** Vào: `event_id` (`int`), `title` (`str`), `room` (`str`), `start_time_str` (`str`), `offset_minutes` (`int`). Ra: `None`.
- **Luồng xử lý.** Giành từ service; thông báo; báo delivered; mở popup trên UI thread.
- **Kiến thức cần học.** Exactly-once ở mức ứng dụng chỉ gần đúng.
- **Lỗi thường gặp.** Nội dung system notification chỉ gồm tiêu đề và số phút.
- **Gọi tới trong repo (tự động dò theo tên).** `_take_over_from_service`, `_is_valid_event_id`, `report_reminder_delivered`, `DeviceNotificationModal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/notifier.py:437](../../../sourceCode/FE/notifier.py#L437)

<a id="sourcecode-fe-notifier-py-reminderscheduler-_take_over_from_service"></a>
<!-- def: sourceCode/FE/notifier.py::ReminderScheduler._take_over_from_service -->
### `ReminderScheduler._take_over_from_service`

`def _take_over_from_service(self, event_id: int) -> bool`

- **Mục đích.** Tránh hiện hai lần.
- **Input/Output (tự động dò).** Vào: `event_id` (`int`). Ra: `bool`.
- **Luồng xử lý.** Xóa khỏi queue, kiểm đã giao.
- **Kiến thức cần học.** Coordination qua file.
- **Lỗi thường gặp.** Race được giảm bởi `claim_due`.
- **Gọi tới trong repo (tự động dò theo tên).** `_device_queue`, `remove`, `was_delivered`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/notifier.py:473](../../../sourceCode/FE/notifier.py#L473)

<a id="sourcecode-fe-notifier-py-reminderscheduler-report_service_deliveries"></a>
<!-- def: sourceCode/FE/notifier.py::ReminderScheduler.report_service_deliveries -->
### `ReminderScheduler.report_service_deliveries`

`def report_service_deliveries(self) -> list[tuple[int, float]]`

- **Mục đích.** Báo server các nhắc service đã hiện.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `list[tuple[int, float]]`.
- **Luồng xử lý.** Đọc delivered; gửi kèm giờ; chỉ xóa khi server ack.
- **Kiến thức cần học.** Outbox/at-least-once.
- **Lỗi thường gặp.** Không đăng nhập thì giữ lại.
- **Gọi tới trong repo (tự động dò theo tên).** `_device_queue`, `delivered`, `_is_valid_event_id`, `report_reminder_delivered`, `forget_delivered`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/notifier.py:489](../../../sourceCode/FE/notifier.py#L489)

<a id="sourcecode-fe-notifier-py-reminderscheduler-apply_cancellations"></a>
<!-- def: sourceCode/FE/notifier.py::ReminderScheduler.apply_cancellations -->
### `ReminderScheduler.apply_cancellations`

`def apply_cancellations(self, response: dict | None) -> int`

- **Mục đích.** Hủy theo `cancelled_reminders`.
- **Input/Output (tự động dò).** Vào: `response` (`dict | None`). Ra: `int`.
- **Luồng xử lý.** Lặp.
- **Kiến thức cần học.** Server-driven invalidation.
- **Lỗi thường gặp.** Không gọi sau re-import thì báo cũ còn.
- **Gọi tới trong repo (tự động dò theo tên).** `cancel`
- **Test liên quan (tự động dò, 1).** `tests/test_priority2_fixes.py::test_P2F10_service_deliveries_are_reported_with_their_time_and_not_repeated`
- **Vị trí.** [sourceCode/FE/notifier.py:513](../../../sourceCode/FE/notifier.py#L513)

<a id="sourcecode-fe-notifier-py-reminderscheduler-_on_confirmed"></a>
<!-- def: sourceCode/FE/notifier.py::ReminderScheduler._on_confirmed -->
### `ReminderScheduler._on_confirmed`

`def _on_confirmed(self, event_id: int) -> None`

- **Mục đích.** Người dùng xác nhận.
- **Input/Output (tự động dò).** Vào: `event_id` (`int`). Ra: `None`.
- **Luồng xử lý.** Báo delivered một lần.
- **Kiến thức cần học.** Idempotence.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_is_valid_event_id`, `report_reminder_delivered`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/notifier.py:520](../../../sourceCode/FE/notifier.py#L520)

<a id="sourcecode-fe-notifier-py-reminderscheduler-_on_snoozed"></a>
<!-- def: sourceCode/FE/notifier.py::ReminderScheduler._on_snoozed -->
### `ReminderScheduler._on_snoozed`

`def _on_snoozed(self, event_id: int, title: str, room: str, start_time_str: str) -> None`

- **Mục đích.** Người dùng snooze.
- **Input/Output (tự động dò).** Vào: `event_id` (`int`), `title` (`str`), `room` (`str`), `start_time_str` (`str`). Ra: `None`.
- **Luồng xử lý.** `schedule_snooze`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `schedule_snooze`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/notifier.py:529](../../../sourceCode/FE/notifier.py#L529)

<a id="sourcecode-fe-notifier-py-request_android_notification_permission"></a>
<!-- def: sourceCode/FE/notifier.py::request_android_notification_permission -->
### `request_android_notification_permission`

`def request_android_notification_permission() -> bool`

- **Mục đích.** Xin quyền thông báo.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `bool`.
- **Luồng xử lý.** Chỉ trên Android; trả False trên PC.
- **Kiến thức cần học.** Runtime permission.
- **Lỗi thường gặp.** Người dùng từ chối.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/notifier.py:545](../../../sourceCode/FE/notifier.py#L545)

<a id="sourcecode-fe-notifier-py-_get_alarm_queue_path"></a>
<!-- def: sourceCode/FE/notifier.py::_get_alarm_queue_path -->
### `_get_alarm_queue_path`

`def _get_alarm_queue_path() -> str`

- **Mục đích.** Đường dẫn queue chung.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `str`.
- **Luồng xử lý.** `getFilesDir` qua activity hoặc service; fallback.
- **Kiến thức cần học.** Android app-private storage.
- **Lỗi thường gặp.** App và service ra hai đường khác nhau thì không thấy nhau.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/notifier.py:562](../../../sourceCode/FE/notifier.py#L562)

<a id="sourcecode-fe-notifier-py-_device_queue"></a>
<!-- def: sourceCode/FE/notifier.py::_device_queue -->
### `_device_queue`

`def _device_queue() -> str | None`

- **Mục đích.** Chỉ trả đường dẫn khi trên Android.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `str | None`.
- **Luồng xử lý.** Kiểm platform.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_get_alarm_queue_path`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/notifier.py:587](../../../sourceCode/FE/notifier.py#L587)

<a id="sourcecode-fe-notifier-py-android_alarm"></a>
<!-- def: sourceCode/FE/notifier.py::android_alarm -->
### `android_alarm`

`def android_alarm(event_id: int, fire_epoch_ms: int, title: str) -> bool`

- **Mục đích.** Ghi báo vào queue và khởi động service.
- **Input/Output (tự động dò).** Vào: `event_id` (`int`), `fire_epoch_ms` (`int`), `title` (`str`). Ra: `bool`.
- **Luồng xử lý.** `alarm_queue.put`; `AndroidService.start`.
- **Kiến thức cần học.** Tên gọi không phải `AlarmManager` thật.
- **Lỗi thường gặp.** Nhà sản xuất tắt service để tiết kiệm pin.
- **Gọi tới trong repo (tự động dò theo tên).** `_device_queue`
- **Test liên quan (tự động dò, 1).** `tests/test_fe_notifier.py::test_NT08_android_alarm_is_a_safe_noop_off_device_and_api_reports_use_device_time`
- **Vị trí.** [sourceCode/FE/notifier.py:598](../../../sourceCode/FE/notifier.py#L598)

<a id="sourcecode-fe-notifier-py-cancel_android_alarm"></a>
<!-- def: sourceCode/FE/notifier.py::cancel_android_alarm -->
### `cancel_android_alarm`

`def cancel_android_alarm(event_id: int) -> bool`

- **Mục đích.** Xóa khỏi queue.
- **Input/Output (tự động dò).** Vào: `event_id` (`int`). Ra: `bool`.
- **Luồng xử lý.** `alarm_queue.remove`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_device_queue`, `remove`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/notifier.py:630](../../../sourceCode/FE/notifier.py#L630)

<a id="sourcecode-fe-oauth_flow-py"></a>
<!-- file: sourceCode/FE/oauth_flow.py -->
## `sourceCode/FE/oauth_flow.py`

**Vai trò.** Phía app của OAuth: mở HTTP server loopback `127.0.0.1:8765/oauth/callback` nhận `code`. Thuần Python nên test được. PIC: khoi.

**Biến môi trường:** `OAUTH_REDIRECT_PORT`. Redirect URI này phải đăng ký đúng trong console Google/GitHub.

**Test:** `tests/test_fe_oauth_flow.py`, `tests/test_oauth_flow.py`. Theo bàn giao: **chưa chạy thử với provider thật**.

**Kiến thức:** loopback redirect cho native app (RFC 8252), `http.server`, thread, CSRF `state`, `SO_REUSEADDR` trên Windows.

- **File:** [sourceCode/FE/oauth_flow.py](../../../sourceCode/FE/oauth_flow.py)
- **Được import bởi (tự động dò):** `sourceCode/FE/auth_screen.py`

<a id="sourcecode-fe-oauth_flow-py-callbackresult"></a>
<!-- def: sourceCode/FE/oauth_flow.py::CallbackResult -->
### `CallbackResult`

`class CallbackResult`

- **Mục đích.** Kết quả nhận được.
- **Input/Output (tự động dò).** Trường: `code: str | None`, `error: str | None`.
- **Luồng xử lý.** `code` hoặc `error`.
- **Kiến thức cần học.** Frozen dataclass.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò, 2).** `tests/test_fe_oauth_flow.py::test_OF01_redirect_with_our_state_delivers_the_code`, `tests/test_fe_oauth_flow.py::test_OF03_refused_consent_is_reported`
- **Vị trí.** [sourceCode/FE/oauth_flow.py:28](../../../sourceCode/FE/oauth_flow.py#L28)

<a id="sourcecode-fe-oauth_flow-py-redirect_port"></a>
<!-- def: sourceCode/FE/oauth_flow.py::redirect_port -->
### `redirect_port`

`def redirect_port() -> int`

- **Mục đích.** Cổng redirect.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `int`.
- **Luồng xử lý.** Env hoặc 8765.
- **Kiến thức cần học.** Cấu hình.
- **Lỗi thường gặp.** Đổi cổng mà không đổi ở console.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/oauth_flow.py:33](../../../sourceCode/FE/oauth_flow.py#L33)

<a id="sourcecode-fe-oauth_flow-py-_server"></a>
<!-- def: sourceCode/FE/oauth_flow.py::_Server -->
### `_Server`

`class _Server(HTTPServer)`

- **Mục đích.** `HTTPServer` có `expected_state` và `result`.
- **Input/Output (tự động dò).** Trường: `allow_reuse_address`, `expected_state`, `result: CallbackResult | None`.
- **Luồng xử lý.** Tắt `allow_reuse_address` trên Windows.
- **Kiến thức cần học.** Port hijacking.
- **Lỗi thường gặp.** Cổng đang bận ném `OSError`.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/oauth_flow.py:41](../../../sourceCode/FE/oauth_flow.py#L41)

<a id="sourcecode-fe-oauth_flow-py-_handler"></a>
<!-- def: sourceCode/FE/oauth_flow.py::_Handler -->
### `_Handler`

`class _Handler(BaseHTTPRequestHandler)`

- **Mục đích.** Xử lý request callback.
- **Input/Output (tự động dò).** Trường: `timeout`. Method: `do_GET`, `_reply`, `log_message`.
- **Luồng xử lý.** `timeout=2`.
- **Kiến thức cần học.** `BaseHTTPRequestHandler`.
- **Lỗi thường gặp.** Pre-connection của trình duyệt.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/oauth_flow.py:48](../../../sourceCode/FE/oauth_flow.py#L48)

<a id="sourcecode-fe-oauth_flow-py-_handler-do_get"></a>
<!-- def: sourceCode/FE/oauth_flow.py::_Handler.do_GET -->
### `_Handler.do_GET`

`def do_GET(self) -> None`

- **Mục đích.** Nhận redirect.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `None`.
- **Luồng xử lý.** Sai path 404; sai state 400 và tiếp tục chờ; có code hoặc error thì lưu.
- **Kiến thức cần học.** Chống CSRF/injection code.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_reply`, `CallbackResult`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/oauth_flow.py:51](../../../sourceCode/FE/oauth_flow.py#L51)

<a id="sourcecode-fe-oauth_flow-py-_handler-_reply"></a>
<!-- def: sourceCode/FE/oauth_flow.py::_Handler._reply -->
### `_Handler._reply`

`def _reply(self, status: int, message: str) -> None`

- **Mục đích.** Trả trang HTML ngắn.
- **Input/Output (tự động dò).** Vào: `status` (`int`), `message` (`str`). Ra: `None`.
- **Luồng xử lý.** Header `Cache-Control: no-store`.
- **Kiến thức cần học.** HTTP response thủ công.
- **Lỗi thường gặp.** Chèn dữ liệu người dùng vào HTML (ở đây chỉ chuỗi cố định).
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/oauth_flow.py:68](../../../sourceCode/FE/oauth_flow.py#L68)

<a id="sourcecode-fe-oauth_flow-py-_handler-log_message"></a>
<!-- def: sourceCode/FE/oauth_flow.py::_Handler.log_message -->
### `_Handler.log_message`

`def log_message(self, format, *args) -> None`

- **Mục đích.** Tắt log.
- **Input/Output (tự động dò).** Vào: `format`, `args`. Ra: `None`.
- **Luồng xử lý.** Không làm gì.
- **Kiến thức cần học.** Không ghi authorization code vào log.
- **Lỗi thường gặp.** Bật lại log sẽ lộ code.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/oauth_flow.py:77](../../../sourceCode/FE/oauth_flow.py#L77)

<a id="sourcecode-fe-oauth_flow-py-loopbackreceiver"></a>
<!-- def: sourceCode/FE/oauth_flow.py::LoopbackReceiver -->
### `LoopbackReceiver`

`class LoopbackReceiver`

- **Mục đích.** Một lần thử đăng nhập.
- **Input/Output (tự động dò).** Method: `__init__`, `wait`, `_serve`, `cancel`.
- **Luồng xử lý.** Bind cổng, dựng `redirect_uri`.
- **Kiến thức cần học.** Resource lifecycle.
- **Lỗi thường gặp.** Không `cancel` giữ cổng.
- **Test liên quan (tự động dò, 2).** `tests/test_fe_oauth_flow.py::test_OF04_time_out_is_reported_and_cancel_is_silent_and_frees_the_port`, `tests/test_fe_oauth_flow.py::test_OF05_full_round_trip_with_the_backend`
- **Vị trí.** [sourceCode/FE/oauth_flow.py:81](../../../sourceCode/FE/oauth_flow.py#L81)

<a id="sourcecode-fe-oauth_flow-py-loopbackreceiver-__init__"></a>
<!-- def: sourceCode/FE/oauth_flow.py::LoopbackReceiver.__init__ -->
### `LoopbackReceiver.__init__`

`def __init__(self, port: int | None=None) -> None`

- **Mục đích.** Khởi tạo server.
- **Input/Output (tự động dò).** Vào: `port` (`int | None`). Ra: `None`.
- **Luồng xử lý.** Bind 127.0.0.1, timeout poll 0.25 s.
- **Kiến thức cần học.** Chỉ lắng nghe loopback.
- **Lỗi thường gặp.** Bind 0.0.0.0 sẽ lộ ra LAN.
- **Gọi tới trong repo (tự động dò theo tên).** `_Server`, `redirect_port`, `Event`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/oauth_flow.py:84](../../../sourceCode/FE/oauth_flow.py#L84)

<a id="sourcecode-fe-oauth_flow-py-loopbackreceiver-wait"></a>
<!-- def: sourceCode/FE/oauth_flow.py::LoopbackReceiver.wait -->
### `LoopbackReceiver.wait`

`def wait(self, expected_state: str, on_result, timeout: float=WAIT_SECONDS) -> None`

- **Mục đích.** Lắng nghe nền.
- **Input/Output (tự động dò).** Vào: `expected_state` (`str`), `on_result`, `timeout` (`float`). Ra: `None`.
- **Luồng xử lý.** Yêu cầu state; chạy thread.
- **Kiến thức cần học.** Callback từ thread khác: UI phải chuyển về main thread bằng `Clock`.
- **Lỗi thường gặp.** Cập nhật widget trực tiếp trong callback.
- **Ném lỗi (tự động dò).** `ValueError('expected_state must not be empty')`
- **Test liên quan (tự động dò, 5).** `tests/test_fe_oauth_flow.py::test_OF01_redirect_with_our_state_delivers_the_code`, `tests/test_fe_oauth_flow.py::test_OF02_foreign_state_and_other_paths_are_ignored`, `tests/test_fe_oauth_flow.py::test_OF03_refused_consent_is_reported`, `tests/test_fe_oauth_flow.py::test_OF04_time_out_is_reported_and_cancel_is_silent_and_frees_the_port`, `tests/test_fe_oauth_flow.py::test_OF05_full_round_trip_with_the_backend`
- **Vị trí.** [sourceCode/FE/oauth_flow.py:91](../../../sourceCode/FE/oauth_flow.py#L91)

<a id="sourcecode-fe-oauth_flow-py-loopbackreceiver-_serve"></a>
<!-- def: sourceCode/FE/oauth_flow.py::LoopbackReceiver._serve -->
### `LoopbackReceiver._serve`

`def _serve(self, on_result, timeout: float) -> None`

- **Mục đích.** Vòng lặp nhận.
- **Input/Output (tự động dò).** Vào: `on_result`, `timeout` (`float`). Ra: `None`.
- **Luồng xử lý.** Đến khi hủy, có kết quả hoặc hết 300 s; đóng server; gọi callback nếu chưa hủy.
- **Kiến thức cần học.** Cooperative cancellation.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `CallbackResult`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/oauth_flow.py:102](../../../sourceCode/FE/oauth_flow.py#L102)

<a id="sourcecode-fe-oauth_flow-py-loopbackreceiver-cancel"></a>
<!-- def: sourceCode/FE/oauth_flow.py::LoopbackReceiver.cancel -->
### `LoopbackReceiver.cancel`

`def cancel(self) -> None`

- **Mục đích.** Hủy và giải phóng cổng.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `None`.
- **Luồng xử lý.** Set event; join 3 s.
- **Kiến thức cần học.** Không join chính thread hiện tại.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò, 1).** `tests/test_fe_oauth_flow.py::test_OF04_time_out_is_reported_and_cancel_is_silent_and_frees_the_port`
- **Vị trí.** [sourceCode/FE/oauth_flow.py:112](../../../sourceCode/FE/oauth_flow.py#L112)

<a id="sourcecode-fe-screen_manager-py"></a>
<!-- file: sourceCode/FE/screen_manager.py -->
## `sourceCode/FE/screen_manager.py`

**Vai trò.** `AppScreenManager` giữ 4 màn: `auth_screen`, `calendar_home`, `search_home`, `chat_home`; điều hướng Back. **Phụ thuộc:** các file màn hình, `api_client.api`.

**Kiến thức:** `ScreenManager`, `NoTransition`, `ModalView`. Chuỗi `redirect_target` từ backend (`search_home`, `chat_home`) phải khớp đúng tên màn hình ở đây.

- **File:** [sourceCode/FE/screen_manager.py](../../../sourceCode/FE/screen_manager.py)
- **Import nội bộ (tự động dò):** `sourceCode/FE/api_client.py`, `sourceCode/FE/calendar_screen.py`, `sourceCode/FE/chat_screen.py`, `sourceCode/FE/search_screen.py`, `sourceCode/FE/auth_screen.py`
- **Được import bởi (tự động dò):** `sourceCode/FE/main.py`

<a id="sourcecode-fe-screen_manager-py-appscreenmanager"></a>
<!-- def: sourceCode/FE/screen_manager.py::AppScreenManager -->
### `AppScreenManager`

`class AppScreenManager(ScreenManager)`

- **Mục đích.** Bộ điều phối màn hình.
- **Input/Output (tự động dò).** Method: `__init__`, `handle_back_button`.
- **Luồng xử lý.** Kế thừa `ScreenManager`.
- **Kiến thức cần học.** Navigation.
- **Lỗi thường gặp.** Đổi tên screen làm vỡ redirect từ API.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/screen_manager.py:14](../../../sourceCode/FE/screen_manager.py#L14)

<a id="sourcecode-fe-screen_manager-py-appscreenmanager-__init__"></a>
<!-- def: sourceCode/FE/screen_manager.py::AppScreenManager.__init__ -->
### `AppScreenManager.__init__`

`def __init__(self, **kwargs)`

- **Mục đích.** Đăng ký màn hình và mở màn xác thực.
- **Input/Output (tự động dò).** Vào: `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Tắt animation, `add_widget` bốn màn.
- **Kiến thức cần học.** Khởi tạo eager mọi màn khi mở app.
- **Lỗi thường gặp.** Lỗi import ở một màn làm cả app không mở.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`, `AuthScreen`, `CalendarHomeScreen`, `SearchScreen`, `ChatAssistantScreen`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/screen_manager.py:17](../../../sourceCode/FE/screen_manager.py#L17)

<a id="sourcecode-fe-screen_manager-py-appscreenmanager-handle_back_button"></a>
<!-- def: sourceCode/FE/screen_manager.py::AppScreenManager.handle_back_button -->
### `AppScreenManager.handle_back_button`

`def handle_back_button(self) -> bool`

- **Mục đích.** Xử lý Back.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `bool`.
- **Luồng xử lý.** Đóng ModalView trên cùng; màn phụ về lịch; còn lại trả `False`.
- **Kiến thức cần học.** Back stack thủ công.
- **Lỗi thường gặp.** Popup không phải ModalView không được đóng.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/screen_manager.py:32](../../../sourceCode/FE/screen_manager.py#L32)

<a id="sourcecode-fe-secure_store-py"></a>
<!-- file: sourceCode/FE/secure_store.py -->
## `sourceCode/FE/secure_store.py`

**Vai trò.** Mã hóa có xác thực cho dữ liệu app ghi xuống đĩa (token, lịch sử chat), khóa ngẫu nhiên trong `.device_key`. Thuần Python để chạy trên Android.

**Được dùng bởi:** `api_client.py`, `chat_screen.py`/`chat_history_sidebar.py`. **Test:** `tests/test_crypto.py`, `tests/test_security_and_ops.py`.

**Giới hạn (ghi trong mã):** ai đọc được cả thư mục app thì giải mã được; bước tiếp theo là Android Keystore. Đây là mật mã tự dựng (SHA-256 counter mode + HMAC) để học nguyên lý; sản phẩm thật nên dùng thư viện đã kiểm chứng. **Không commit** `.device_key`, `auth_session.json`, `chat_history_db.json`.

**Kiến thức:** stream cipher, nonce, encrypt-then-MAC, tách khóa bằng HMAC, so sánh constant-time, quyền file `0o600`.

- **File:** [sourceCode/FE/secure_store.py](../../../sourceCode/FE/secure_store.py)
- **Được import bởi (tự động dò):** `sourceCode/FE/api_client.py`, `sourceCode/FE/chat_screen.py`

<a id="sourcecode-fe-secure_store-py-_device_key"></a>
<!-- def: sourceCode/FE/secure_store.py::_device_key -->
### `_device_key`

`def _device_key() -> bytes`

- **Mục đích.** Đọc hoặc tạo khóa 32 byte.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `bytes`.
- **Luồng xử lý.** Đọc file; thiếu/sai độ dài thì `urandom` và ghi quyền 0600.
- **Kiến thức cần học.** CSPRNG.
- **Lỗi thường gặp.** File khóa hỏng bị thay mới: dữ liệu cũ không giải mã được. Quyền POSIX ít tác dụng trên Windows.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/secure_store.py:25](../../../sourceCode/FE/secure_store.py#L25)

<a id="sourcecode-fe-secure_store-py-_keys"></a>
<!-- def: sourceCode/FE/secure_store.py::_keys -->
### `_keys`

`def _keys() -> tuple[bytes, bytes]`

- **Mục đích.** Hai khóa con cho mã hóa và MAC.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `tuple[bytes, bytes]`.
- **Luồng xử lý.** HMAC của master với nhãn.
- **Kiến thức cần học.** Key separation.
- **Lỗi thường gặp.** Dùng chung một khóa cho hai mục đích.
- **Gọi tới trong repo (tự động dò theo tên).** `_device_key`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/secure_store.py:42](../../../sourceCode/FE/secure_store.py#L42)

<a id="sourcecode-fe-secure_store-py-_xor"></a>
<!-- def: sourceCode/FE/secure_store.py::_xor -->
### `_xor`

`def _xor(data: bytes, key: bytes, nonce: bytes) -> bytes`

- **Mục đích.** XOR dữ liệu với keystream.
- **Input/Output (tự động dò).** Vào: `data` (`bytes`), `key` (`bytes`), `nonce` (`bytes`). Ra: `bytes`.
- **Luồng xử lý.** Keystream = SHA-256(key|nonce|counter); XOR qua số nguyên lớn.
- **Kiến thức cần học.** CTR mode.
- **Lỗi thường gặp.** Tái dùng nonce làm lộ dữ liệu.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/secure_store.py:48](../../../sourceCode/FE/secure_store.py#L48)

<a id="sourcecode-fe-secure_store-py-seal"></a>
<!-- def: sourceCode/FE/secure_store.py::seal -->
### `seal`

`def seal(text: str) -> str`

- **Mục đích.** Mã hóa chuỗi thành `sec:v1:...`.
- **Input/Output (tự động dò).** Vào: `text` (`str`). Ra: `str`.
- **Luồng xử lý.** nonce 16 byte, XOR, tag HMAC, base64.
- **Kiến thức cần học.** Có version prefix để nâng cấp.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_keys`, `_xor`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/secure_store.py:56](../../../sourceCode/FE/secure_store.py#L56)

<a id="sourcecode-fe-secure_store-py-unseal"></a>
<!-- def: sourceCode/FE/secure_store.py::unseal -->
### `unseal`

`def unseal(value: str) -> str | None`

- **Mục đích.** Giải mã, trả `None` nếu hỏng.
- **Input/Output (tự động dò).** Vào: `value` (`str`). Ra: `str | None`.
- **Luồng xử lý.** Kiểm prefix, tách tag, `compare_digest`, giải.
- **Kiến thức cần học.** Xác thực trước khi giải.
- **Lỗi thường gặp.** Coi `None` là rỗng rồi ghi đè.
- **Gọi tới trong repo (tự động dò theo tên).** `_keys`, `_xor`
- **Test liên quan (tự động dò, 1).** `tests/test_security_and_ops.py::test_SO07_chat_history_is_encrypted_and_old_files_are_converted`
- **Vị trí.** [sourceCode/FE/secure_store.py:64](../../../sourceCode/FE/secure_store.py#L64)

<a id="sourcecode-fe-secure_store-py-save_sessions"></a>
<!-- def: sourceCode/FE/secure_store.py::save_sessions -->
### `save_sessions`

`def save_sessions(store, key: str, sessions: list) -> None`

- **Mục đích.** Lưu lịch sử chat đã mã hóa.
- **Input/Output (tự động dò).** Vào: `store`, `key` (`str`), `sessions` (`list`). Ra: `None`.
- **Luồng xử lý.** JSON rồi `seal` vào JsonStore.
- **Kiến thức cần học.** Kivy `JsonStore`.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `seal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/secure_store.py:80](../../../sourceCode/FE/secure_store.py#L80)

<a id="sourcecode-fe-secure_store-py-load_sessions"></a>
<!-- def: sourceCode/FE/secure_store.py::load_sessions -->
### `load_sessions`

`def load_sessions(store, key: str) -> list`

- **Mục đích.** Đọc lịch sử.
- **Input/Output (tự động dò).** Vào: `store`, `key` (`str`). Ra: `list`.
- **Luồng xử lý.** Hỗ trợ bản ghi cũ dạng rõ; không giải được thì dời sang khóa `__unreadable` và trả rỗng.
- **Kiến thức cần học.** Không phá dữ liệu.
- **Lỗi thường gặp.** Người dùng thấy lịch sử trống sau khi mất `.device_key`.
- **Gọi tới trong repo (tự động dò theo tên).** `exists`, `unseal`
- **Test liên quan (tự động dò, 1).** `tests/test_security_and_ops.py::test_SO07_chat_history_is_encrypted_and_old_files_are_converted`
- **Vị trí.** [sourceCode/FE/secure_store.py:84](../../../sourceCode/FE/secure_store.py#L84)

<a id="sourcecode-fe-secure_store-py-seal_plaintext_history"></a>
<!-- def: sourceCode/FE/secure_store.py::seal_plaintext_history -->
### `seal_plaintext_history`

`def seal_plaintext_history(store) -> int`

- **Mục đích.** Migration mã hóa bản ghi rõ cũ.
- **Input/Output (tự động dò).** Vào: `store`. Ra: `int`.
- **Luồng xử lý.** Duyệt khóa, bản ghi có `sessions` thì lưu lại dạng seal.
- **Kiến thức cần học.** One-off data migration idempotent.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `keys`, `save_sessions`
- **Test liên quan (tự động dò, 1).** `tests/test_security_and_ops.py::test_SO07_chat_history_is_encrypted_and_old_files_are_converted`
- **Vị trí.** [sourceCode/FE/secure_store.py:104](../../../sourceCode/FE/secure_store.py#L104)

<a id="sourcecode-fe-service-main-py"></a>
<!-- file: sourceCode/FE/service/main.py -->
## `sourceCode/FE/service/main.py`

**Vai trò.** Foreground service Android: cứ 10 s đọc `alarm_queue.json` và hiện thông báo kể cả khi app đóng. Khai báo trong `buildozer.spec`. **Chưa được thử trên máy thật.**

**Kiến thức:** vòng đời Android service, battery optimization, polling, `sys.path` trong p4a.

- **File:** [sourceCode/FE/service/main.py](../../../sourceCode/FE/service/main.py)
- **Import nội bộ (tự động dò):** `sourceCode/FE/alarm_queue.py`

<a id="sourcecode-fe-service-main-py-_get_queue_path"></a>
<!-- def: sourceCode/FE/service/main.py::_get_queue_path -->
### `_get_queue_path`

`def _get_queue_path() -> str`

- **Mục đích.** Đường dẫn queue từ phía service.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `str`.
- **Luồng xử lý.** `mService` rồi `mActivity`, fallback.
- **Kiến thức cần học.** Phải trùng với `notifier._get_alarm_queue_path`.
- **Lỗi thường gặp.** Lệch đường dẫn.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/service/main.py:42](../../../sourceCode/FE/service/main.py#L42)

<a id="sourcecode-fe-service-main-py-_send_notification"></a>
<!-- def: sourceCode/FE/service/main.py::_send_notification -->
### `_send_notification`

`def _send_notification(title: str, message: str, notif_id: int) -> bool`

- **Mục đích.** Hiện thông báo.
- **Input/Output (tự động dò).** Vào: `title` (`str`), `message` (`str`), `notif_id` (`int`). Ra: `bool`.
- **Luồng xử lý.** Channel, builder, PendingIntent; trả bool.
- **Kiến thức cần học.** Notification id.
- **Lỗi thường gặp.** Thiếu quyền thông báo.
- **Gọi tới trong repo (tự động dò theo tên).** `build`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/service/main.py:64](../../../sourceCode/FE/service/main.py#L64)

<a id="sourcecode-fe-service-main-py-_fire_alarm"></a>
<!-- def: sourceCode/FE/service/main.py::_fire_alarm -->
### `_fire_alarm`

`def _fire_alarm(queue_path: str, alarm: dict) -> None`

- **Mục đích.** Xử lý một báo đã claim.
- **Input/Output (tự động dò).** Vào: `queue_path` (`str`), `alarm` (`dict`). Ra: `None`.
- **Luồng xử lý.** Gửi; thất bại thì bỏ đánh dấu delivered.
- **Kiến thức cần học.** Compensating action.
- **Lỗi thường gặp.** Báo thất bại không được xếp lại hàng.
- **Gọi tới trong repo (tự động dò theo tên).** `_send_notification`, `forget_delivered`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/service/main.py:125](../../../sourceCode/FE/service/main.py#L125)

<a id="sourcecode-fe-service-main-py-_run_loop"></a>
<!-- def: sourceCode/FE/service/main.py::_run_loop -->
### `_run_loop`

`def _run_loop() -> None`

- **Mục đích.** Vòng chính.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `None`.
- **Luồng xử lý.** Chờ 3 s; lặp claim và fire; bắt lỗi để không chết.
- **Kiến thức cần học.** Daemon loop.
- **Lỗi thường gặp.** Trễ tối đa khoảng 10 s.
- **Gọi tới trong repo (tự động dò theo tên).** `_get_queue_path`, `claim_due`, `_fire_alarm`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/service/main.py:140](../../../sourceCode/FE/service/main.py#L140)
