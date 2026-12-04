# Frontend: các màn hình

[Về mục lục](../README.md) · [Bảng đối chiếu](../90-doi-chieu.md)

> Phần ghi **(tự động dò)** do script sinh từ mã bằng `ast`; phần còn lại viết tay sau khi đọc mã. Sinh lại: `python docs/learning_handbook/tools/build.py`.

## Mục lục trang

- [`sourceCode/FE/auth_screen.py`](#sourcecode-fe-auth_screen-py) (52 định nghĩa)
- [`sourceCode/FE/calendar_screen.py`](#sourcecode-fe-calendar_screen-py) (69 định nghĩa)
- [`sourceCode/FE/chat_history_sidebar.py`](#sourcecode-fe-chat_history_sidebar-py) (20 định nghĩa)
- [`sourceCode/FE/chat_screen.py`](#sourcecode-fe-chat_screen-py) (103 định nghĩa)
- [`sourceCode/FE/search_screen.py`](#sourcecode-fe-search_screen-py) (53 định nghĩa)

<a id="sourcecode-fe-auth_screen-py"></a>
<!-- file: sourceCode/FE/auth_screen.py -->
## `sourceCode/FE/auth_screen.py`

**Vai trò.** Màn đăng nhập/đăng ký, cấu hình địa chỉ server, khôi phục phiên, đăng nhập Google/GitHub qua trình duyệt hệ thống.

**Phụ thuộc:** `api_client`, `event_store`, `notifier`, `oauth_flow`, KivyMD 2.0, `assets/logo.png`. **Biến môi trường:** `SHOW_SERVER_URL`.

**Chạy riêng:** `python auth_screen.py` trong `sourceCode/FE` (khối `__main__` với `TestApp`).

**Kiến thức:** layout Kivy (`AnchorLayout`, `BoxLayout`, `minimum_height`), touch event, `Clock.schedule_once` để dựng UI sau khi có kích thước, callback async, loại bỏ callback cũ bằng so danh tính đối tượng.

**Quan sát:** trong file không có lời gọi `switch_tab("oauth_tab", ...)`, nên tab "oauth" có vẻ không được mở trong luồng hiện tại, và `confirm_oauth_username` không gửi username lên server. Xác nhận với nhóm trước khi dựa vào.

**Test:** `tests/test_fe_oauth_flow.py`, `tests/test_frontend.py`, `tests/test_study_program.py`.

- **File:** [sourceCode/FE/auth_screen.py](../../../sourceCode/FE/auth_screen.py)
- **Import nội bộ (tự động dò):** `sourceCode/FE/api_client.py`, `sourceCode/FE/event_store.py`, `sourceCode/FE/notifier.py`, `sourceCode/FE/oauth_flow.py`
- **Được import bởi (tự động dò):** `sourceCode/FE/screen_manager.py`

<a id="sourcecode-fe-auth_screen-py-customtextfield"></a>
<!-- def: sourceCode/FE/auth_screen.py::CustomTextField -->
### `CustomTextField`

`class CustomTextField(MDTextField)`

- **Mục đích.** Ô nhập có viền và nút ẩn/hiện mật khẩu.
- **Input/Output (tự động dò).** Method: `__init__`, `on_touch_down`.
- **Luồng xử lý.** Kế thừa `MDTextField`.
- **Kiến thức cần học.** Subclass widget.
- **Lỗi thường gặp.** Phụ thuộc API KivyMD 2.0.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:58](../../../sourceCode/FE/auth_screen.py#L58)

<a id="sourcecode-fe-auth_screen-py-customtextfield-__init__"></a>
<!-- def: sourceCode/FE/auth_screen.py::CustomTextField.__init__ -->
### `CustomTextField.__init__`

`def __init__(self, hint='', is_password=False, **kwargs)`

- **Mục đích.** Cấu hình giao diện.
- **Input/Output (tự động dò).** Vào: `hint`, `is_password`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Mode outlined, hint, icon mắt nếu là mật khẩu.
- **Kiến thức cần học.** Child widget của text field.
- **Lỗi thường gặp.** Đổi phiên bản KivyMD.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:59](../../../sourceCode/FE/auth_screen.py#L59)

<a id="sourcecode-fe-auth_screen-py-customtextfield-on_touch_down"></a>
<!-- def: sourceCode/FE/auth_screen.py::CustomTextField.on_touch_down -->
### `CustomTextField.on_touch_down`

`def on_touch_down(self, touch)`

- **Mục đích.** Bật/tắt hiện mật khẩu.
- **Input/Output (tự động dò).** Vào: `touch`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Chạm trong 45dp bên phải thì đảo `password`; trả True.
- **Kiến thức cần học.** Hit testing thủ công.
- **Lỗi thường gặp.** Vùng chạm lệch khi RTL hoặc đổi padding.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:75](../../../sourceCode/FE/auth_screen.py#L75)

<a id="sourcecode-fe-auth_screen-py-custombutton"></a>
<!-- def: sourceCode/FE/auth_screen.py::CustomButton -->
### `CustomButton`

`class CustomButton(Button)`

- **Mục đích.** Nút tự vẽ từ `Button` gốc.
- **Input/Output (tự động dò).** Method: `__init__`, `update_border`.
- **Luồng xử lý.** Màu đặc hoặc viền.
- **Kiến thức cần học.** `background_normal=''`.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:85](../../../sourceCode/FE/auth_screen.py#L85)

<a id="sourcecode-fe-auth_screen-py-custombutton-__init__"></a>
<!-- def: sourceCode/FE/auth_screen.py::CustomButton.__init__ -->
### `CustomButton.__init__`

`def __init__(self, text='', bg_color=None, txt_color=None, is_outlined=False, **kwargs)`

- **Mục đích.** Khởi tạo.
- **Input/Output (tự động dò).** Vào: `text`, `bg_color`, `txt_color`, `is_outlined`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Vẽ `Line` nếu outlined, bind pos/size.
- **Kiến thức cần học.** Canvas instructions.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:86](../../../sourceCode/FE/auth_screen.py#L86)

<a id="sourcecode-fe-auth_screen-py-custombutton-update_border"></a>
<!-- def: sourceCode/FE/auth_screen.py::CustomButton.update_border -->
### `CustomButton.update_border`

`def update_border(self, *args)`

- **Mục đích.** Cập nhật viền.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** `rectangle=(x,y,w,h)`.
- **Kiến thức cần học.** Property binding.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:108](../../../sourceCode/FE/auth_screen.py#L108)

<a id="sourcecode-fe-auth_screen-py-serverconfigmodal"></a>
<!-- def: sourceCode/FE/auth_screen.py::ServerConfigModal -->
### `ServerConfigModal`

`class ServerConfigModal(ModalView)`

- **Mục đích.** Đổi URL backend trên thiết bị.
- **Input/Output (tự động dò).** Method: `__init__`, `_validate_url_text`, `_test_connection`, `_save_url`.
- **Luồng xử lý.** ModalView.
- **Kiến thức cần học.** Cấu hình runtime cho mobile.
- **Lỗi thường gặp.** Cho phép `http://` cleartext trong LAN; xem `network_security_config.xml`.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:112](../../../sourceCode/FE/auth_screen.py#L112)

<a id="sourcecode-fe-auth_screen-py-serverconfigmodal-__init__"></a>
<!-- def: sourceCode/FE/auth_screen.py::ServerConfigModal.__init__ -->
### `ServerConfigModal.__init__`

`def __init__(self, on_saved=None, **kwargs)`

- **Mục đích.** Dựng UI.
- **Input/Output (tự động dò).** Vào: `on_saved`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Gợi ý LAN và emulator `10.0.2.2`, nút test/save/cancel.
- **Kiến thức cần học.** Android emulator networking.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `CustomButton`, `add_widget`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:118](../../../sourceCode/FE/auth_screen.py#L118)

<a id="sourcecode-fe-auth_screen-py-serverconfigmodal-_validate_url_text"></a>
<!-- def: sourceCode/FE/auth_screen.py::ServerConfigModal._validate_url_text -->
### `ServerConfigModal._validate_url_text`

`def _validate_url_text(self)`

- **Mục đích.** Kiểm URL.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Phải bắt đầu `http(s)://`.
- **Kiến thức cần học.** Validation tối thiểu.
- **Lỗi thường gặp.** Không kiểm cổng/host.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:193](../../../sourceCode/FE/auth_screen.py#L193)

<a id="sourcecode-fe-auth_screen-py-serverconfigmodal-_test_connection"></a>
<!-- def: sourceCode/FE/auth_screen.py::ServerConfigModal._test_connection -->
### `ServerConfigModal._test_connection`

`def _test_connection(self, *args)`

- **Mục đích.** Gọi `/health`.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Ba callback cập nhật nhãn.
- **Kiến thức cần học.** Async feedback.
- **Lỗi thường gặp.** Chỉ kiểm tiến trình, không kiểm DB.
- **Gọi tới trong repo (tự động dò theo tên).** `_validate_url_text`, `format_api_error`, `check_health`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:201](../../../sourceCode/FE/auth_screen.py#L201)

<a id="sourcecode-fe-auth_screen-py-serverconfigmodal-_test_connection-_ok"></a>
<!-- def: sourceCode/FE/auth_screen.py::ServerConfigModal._test_connection._ok -->
### `ServerConfigModal._test_connection._ok`

`def _ok(req, res)`

- **Mục đích.** Thành công.
- **Input/Output (tự động dò).** Vào: `req`, `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Nhãn xanh.
- **Kiến thức cần học.** Callback.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:208](../../../sourceCode/FE/auth_screen.py#L208)

<a id="sourcecode-fe-auth_screen-py-serverconfigmodal-_test_connection-_fail"></a>
<!-- def: sourceCode/FE/auth_screen.py::ServerConfigModal._test_connection._fail -->
### `ServerConfigModal._test_connection._fail`

`def _fail(req, res)`

- **Mục đích.** HTTP lỗi.
- **Input/Output (tự động dò).** Vào: `req`, `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Hiện thông báo.
- **Kiến thức cần học.** Callback.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `format_api_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:212](../../../sourceCode/FE/auth_screen.py#L212)

<a id="sourcecode-fe-auth_screen-py-serverconfigmodal-_test_connection-_err"></a>
<!-- def: sourceCode/FE/auth_screen.py::ServerConfigModal._test_connection._err -->
### `ServerConfigModal._test_connection._err`

`def _err(req, err)`

- **Mục đích.** Lỗi mạng.
- **Input/Output (tự động dò).** Vào: `req`, `err`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** "Cannot reach server."
- **Kiến thức cần học.** Callback.
- **Lỗi thường gặp.** Firewall Windows chặn cổng.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:217](../../../sourceCode/FE/auth_screen.py#L217)

<a id="sourcecode-fe-auth_screen-py-serverconfigmodal-_save_url"></a>
<!-- def: sourceCode/FE/auth_screen.py::ServerConfigModal._save_url -->
### `ServerConfigModal._save_url`

`def _save_url(self, *args)`

- **Mục đích.** Lưu URL.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** `api.set_base_url`, callback, đóng.
- **Kiến thức cần học.** Persist.
- **Lỗi thường gặp.** Đổi server khi đang giữ token của server cũ.
- **Gọi tới trong repo (tự động dò theo tên).** `_validate_url_text`, `set_base_url`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:223](../../../sourceCode/FE/auth_screen.py#L223)

<a id="sourcecode-fe-auth_screen-py-authscreen"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen -->
### `AuthScreen`

`class AuthScreen(MDScreen)`

- **Mục đích.** Màn xác thực.
- **Input/Output (tự động dò).** Method: `__init__`, `build_ui`, `resume_session`, `_on_session_restored`, `_on_session_rejected`, `_on_session_unreachable`, `open_server_config`, `_on_server_saved`, `on_enter`, `_reset_inputs`, `setup_login_tab`, `setup_register_tab`, `select_program`, `setup_oauth_tab`, `update_main_container_width`, `update_sm_height`, `switch_tab`, `show_error`, `clear_error`, `start_oauth_login`, `_on_oauth_started`, `_on_oauth_callback`, `_on_oauth_success`, `_on_oauth_failure`, `_on_oauth_network_error`, `_cancel_oauth`, `on_leave`, `confirm_oauth_username`, `do_register`, `on_register_success`, `on_register_failure`, `do_login`, `on_login_success`, `on_login_failure`, `on_network_error`.
- **Luồng xử lý.** `MDScreen`.
- **Kiến thức cần học.** Screen lifecycle.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:237](../../../sourceCode/FE/auth_screen.py#L237)

<a id="sourcecode-fe-auth_screen-py-authscreen-__init__"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen.__init__ -->
### `AuthScreen.__init__`

`def __init__(self, **kwargs)`

- **Mục đích.** Khởi tạo, hoãn dựng UI.
- **Input/Output (tự động dò).** Vào: `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** `Clock.schedule_once`.
- **Kiến thức cần học.** Deferred layout.
- **Lỗi thường gặp.** Truy cập widget trước khi dựng.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:238](../../../sourceCode/FE/auth_screen.py#L238)

<a id="sourcecode-fe-auth_screen-py-authscreen-build_ui"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen.build_ui -->
### `AuthScreen.build_ui`

`def build_ui(self, dt)`

- **Mục đích.** Dựng toàn bộ giao diện và thử khôi phục phiên.
- **Input/Output (tự động dò).** Vào: `dt`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Logo, lỗi, ScreenManager con 3 tab, nút cấu hình server.
- **Kiến thức cần học.** Nested ScreenManager.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`, `setup_login_tab`, `setup_register_tab`, `setup_oauth_tab`, `update_main_container_width`, `resume_session`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:243](../../../sourceCode/FE/auth_screen.py#L243)

<a id="sourcecode-fe-auth_screen-py-authscreen-resume_session"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen.resume_session -->
### `AuthScreen.resume_session`

`def resume_session(self)`

- **Mục đích.** Bỏ qua form nếu phiên còn hợp lệ.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Gọi `get_preferences` làm phép thử (401 thì client tự refresh).
- **Kiến thức cần học.** Silent re-auth.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `show_error`, `get_preferences`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:300](../../../sourceCode/FE/auth_screen.py#L300)

<a id="sourcecode-fe-auth_screen-py-authscreen-_on_session_restored"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen._on_session_restored -->
### `AuthScreen._on_session_restored`

`def _on_session_restored(self, req, result)`

- **Mục đích.** Vào lịch.
- **Input/Output (tự động dò).** Vào: `req`, `result`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Bỏ qua nếu người dùng đã chọn cách khác; refresh store và nhắc.
- **Kiến thức cần học.** Stale callback guard.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `clear_error`, `set_events`, `refresh`, `sync_from_backend`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:310](../../../sourceCode/FE/auth_screen.py#L310)

<a id="sourcecode-fe-auth_screen-py-authscreen-_on_session_rejected"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen._on_session_rejected -->
### `AuthScreen._on_session_rejected`

`def _on_session_rejected(self, req, result)`

- **Mục đích.** Phiên bị từ chối.
- **Input/Output (tự động dò).** Vào: `req`, `result`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** 401/403 thì xóa.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `clear_session`, `show_error`, `format_api_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:321](../../../sourceCode/FE/auth_screen.py#L321)

<a id="sourcecode-fe-auth_screen-py-authscreen-_on_session_unreachable"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen._on_session_unreachable -->
### `AuthScreen._on_session_unreachable`

`def _on_session_unreachable(self, req, error)`

- **Mục đích.** Không tới server.
- **Input/Output (tự động dò).** Vào: `req`, `error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Giữ phiên, báo.
- **Kiến thức cần học.** Offline tolerance.
- **Lỗi thường gặp.** Không tự thử lại.
- **Gọi tới trong repo (tự động dò theo tên).** `show_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:331](../../../sourceCode/FE/auth_screen.py#L331)

<a id="sourcecode-fe-auth_screen-py-authscreen-open_server_config"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen.open_server_config -->
### `AuthScreen.open_server_config`

`def open_server_config(self, *args)`

- **Mục đích.** Mở modal.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Truyền callback.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `ServerConfigModal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:337](../../../sourceCode/FE/auth_screen.py#L337)

<a id="sourcecode-fe-auth_screen-py-authscreen-_on_server_saved"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen._on_server_saved -->
### `AuthScreen._on_server_saved`

`def _on_server_saved(self, new_url: str)`

- **Mục đích.** Cập nhật nhãn.
- **Input/Output (tự động dò).** Vào: `new_url` (`str`). Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Nếu nhãn tồn tại.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:341](../../../sourceCode/FE/auth_screen.py#L341)

<a id="sourcecode-fe-auth_screen-py-authscreen-on_enter"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen.on_enter -->
### `AuthScreen.on_enter`

`def on_enter(self, *args)`

- **Mục đích.** Mỗi lần vào màn: xóa lỗi và input.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Reset.
- **Kiến thức cần học.** Kivy screen event.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `clear_error`, `_reset_inputs`, `update_main_container_width`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:346](../../../sourceCode/FE/auth_screen.py#L346)

<a id="sourcecode-fe-auth_screen-py-authscreen-_reset_inputs"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen._reset_inputs -->
### `AuthScreen._reset_inputs`

`def _reset_inputs(self)`

- **Mục đích.** Xóa thông tin nhập, che lại mật khẩu.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Duyệt thuộc tính bằng `getattr`.
- **Kiến thức cần học.** Hygiene.
- **Lỗi thường gặp.** Thêm ô mới quên đưa vào danh sách.
- **Gọi tới trong repo (tự động dò theo tên).** `select_program`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:351](../../../sourceCode/FE/auth_screen.py#L351)

<a id="sourcecode-fe-auth_screen-py-authscreen-setup_login_tab"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen.setup_login_tab -->
### `AuthScreen.setup_login_tab`

`def setup_login_tab(self)`

- **Mục đích.** Dựng tab đăng nhập.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Ô, nút login/Google/GitHub/chuyển tab.
- **Kiến thức cần học.** Lambda binding.
- **Lỗi thường gặp.** Late binding trong lambda ở vòng lặp.
- **Gọi tới trong repo (tự động dò theo tên).** `CustomTextField`, `CustomButton`, `do_login`, `start_oauth_login`, `switch_tab`, `add_widget`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:366](../../../sourceCode/FE/auth_screen.py#L366)

<a id="sourcecode-fe-auth_screen-py-authscreen-setup_register_tab"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen.setup_register_tab -->
### `AuthScreen.setup_register_tab`

`def setup_register_tab(self)`

- **Mục đích.** Dựng tab đăng ký.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Thêm chọn chương trình học.
- **Kiến thức cần học.** `lambda v=value`.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `CustomTextField`, `CustomButton`, `select_program`, `add_widget`, `do_register`, `start_oauth_login`, `switch_tab`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:394](../../../sourceCode/FE/auth_screen.py#L394)

<a id="sourcecode-fe-auth_screen-py-authscreen-select_program"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen.select_program -->
### `AuthScreen.select_program`

`def select_program(self, value)`

- **Mục đích.** Chọn CLC/Regular.
- **Input/Output (tự động dò).** Vào: `value`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Lưu và tô màu.
- **Kiến thức cần học.** Toggle group thủ công.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:437](../../../sourceCode/FE/auth_screen.py#L437)

<a id="sourcecode-fe-auth_screen-py-authscreen-setup_oauth_tab"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen.setup_oauth_tab -->
### `AuthScreen.setup_oauth_tab`

`def setup_oauth_tab(self)`

- **Mục đích.** Dựng tab đặt username sau OAuth.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Ô và hai nút.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Xem quan sát ở đầu file.
- **Gọi tới trong repo (tự động dò theo tên).** `CustomTextField`, `CustomButton`, `switch_tab`, `add_widget`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:445](../../../sourceCode/FE/auth_screen.py#L445)

<a id="sourcecode-fe-auth_screen-py-authscreen-update_main_container_width"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen.update_main_container_width -->
### `AuthScreen.update_main_container_width`

`def update_main_container_width(self, *args)`

- **Mục đích.** Giới hạn bề rộng form 400dp.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** `min`.
- **Kiến thức cần học.** Responsive.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:470](../../../sourceCode/FE/auth_screen.py#L470)

<a id="sourcecode-fe-auth_screen-py-authscreen-update_sm_height"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen.update_sm_height -->
### `AuthScreen.update_sm_height`

`def update_sm_height(self, *args)`

- **Mục đích.** Chiều cao theo tab hiện tại.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** if theo tên.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Thêm tab quên cập nhật.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:476](../../../sourceCode/FE/auth_screen.py#L476)

<a id="sourcecode-fe-auth_screen-py-authscreen-switch_tab"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen.switch_tab -->
### `AuthScreen.switch_tab`

`def switch_tab(self, tab_name, direction)`

- **Mục đích.** Chuyển tab có hướng trượt.
- **Input/Output (tự động dò).** Vào: `tab_name`, `direction`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Xóa lỗi, set `current`.
- **Kiến thức cần học.** Transition.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `clear_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:481](../../../sourceCode/FE/auth_screen.py#L481)

<a id="sourcecode-fe-auth_screen-py-authscreen-show_error"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen.show_error -->
### `AuthScreen.show_error`

`def show_error(self, message)`

- **Mục đích.** Hiện thông báo.
- **Input/Output (tự động dò).** Vào: `message`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Tính chiều cao theo texture.
- **Kiến thức cần học.** `texture_update`.
- **Lỗi thường gặp.** Gọi trước `build_ui` được bỏ qua.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:486](../../../sourceCode/FE/auth_screen.py#L486)

<a id="sourcecode-fe-auth_screen-py-authscreen-clear_error"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen.clear_error -->
### `AuthScreen.clear_error`

`def clear_error(self)`

- **Mục đích.** Ẩn thông báo.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** height 0.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:494](../../../sourceCode/FE/auth_screen.py#L494)

<a id="sourcecode-fe-auth_screen-py-authscreen-start_oauth_login"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen.start_oauth_login -->
### `AuthScreen.start_oauth_login`

`def start_oauth_login(self, provider)`

- **Mục đích.** Bắt đầu OAuth.
- **Input/Output (tự động dò).** Vào: `provider`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Hủy lần trước; mở `LoopbackReceiver`; gọi `oauth_start`.
- **Kiến thức cần học.** Cổng bận thành thông báo.
- **Lỗi thường gặp.** Trên Android hành vi loopback và trình duyệt chưa được thử.
- **Gọi tới trong repo (tự động dò theo tên).** `clear_error`, `_cancel_oauth`, `LoopbackReceiver`, `show_error`, `oauth_start`, `_on_oauth_started`, `_on_oauth_failure`, `_on_oauth_network_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:502](../../../sourceCode/FE/auth_screen.py#L502)

<a id="sourcecode-fe-auth_screen-py-authscreen-_on_oauth_started"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen._on_oauth_started -->
### `AuthScreen._on_oauth_started`

`def _on_oauth_started(self, provider, receiver, result)`

- **Mục đích.** Nhận URL đồng ý.
- **Input/Output (tự động dò).** Vào: `provider`, `receiver`, `result`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Chỉ chấp nhận `https://` và có state; chờ callback; mở trình duyệt.
- **Kiến thức cần học.** Không mở URL lạ.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_cancel_oauth`, `show_error`, `wait`, `_on_oauth_callback`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:520](../../../sourceCode/FE/auth_screen.py#L520)

<a id="sourcecode-fe-auth_screen-py-authscreen-_on_oauth_callback"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen._on_oauth_callback -->
### `AuthScreen._on_oauth_callback`

`def _on_oauth_callback(self, provider, receiver, state, answer)`

- **Mục đích.** Nhận code.
- **Input/Output (tự động dò).** Vào: `provider`, `receiver`, `state`, `answer`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Đổi code lấy token.
- **Kiến thức cần học.** Chuyển thread qua Clock.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `show_error`, `oauth_exchange`, `_on_oauth_failure`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:541](../../../sourceCode/FE/auth_screen.py#L541)

<a id="sourcecode-fe-auth_screen-py-authscreen-_on_oauth_success"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen._on_oauth_success -->
### `AuthScreen._on_oauth_success`

`def _on_oauth_success(self, req, result)`

- **Mục đích.** Đăng nhập thành công.
- **Input/Output (tự động dò).** Vào: `req`, `result`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Quên username cũ rồi dùng `on_login_success`.
- **Kiến thức cần học.** Tránh gán nhầm tên.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `clear_error`, `on_login_success`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:556](../../../sourceCode/FE/auth_screen.py#L556)

<a id="sourcecode-fe-auth_screen-py-authscreen-_on_oauth_failure"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen._on_oauth_failure -->
### `AuthScreen._on_oauth_failure`

`def _on_oauth_failure(self, provider, receiver, req, result)`

- **Mục đích.** Lỗi OAuth.
- **Input/Output (tự động dò).** Vào: `provider`, `receiver`, `req`, `result`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** 503 thì báo chưa cấu hình.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_cancel_oauth`, `show_error`, `format_api_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:561](../../../sourceCode/FE/auth_screen.py#L561)

<a id="sourcecode-fe-auth_screen-py-authscreen-_on_oauth_network_error"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen._on_oauth_network_error -->
### `AuthScreen._on_oauth_network_error`

`def _on_oauth_network_error(self, receiver, req, error)`

- **Mục đích.** Lỗi mạng khi start.
- **Input/Output (tự động dò).** Vào: `receiver`, `req`, `error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Hủy và báo.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_cancel_oauth`, `on_network_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:571](../../../sourceCode/FE/auth_screen.py#L571)

<a id="sourcecode-fe-auth_screen-py-authscreen-_cancel_oauth"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen._cancel_oauth -->
### `AuthScreen._cancel_oauth`

`def _cancel_oauth(self)`

- **Mục đích.** Hủy receiver.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Swap với None rồi cancel.
- **Kiến thức cần học.** Idempotent.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `cancel`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:577](../../../sourceCode/FE/auth_screen.py#L577)

<a id="sourcecode-fe-auth_screen-py-authscreen-on_leave"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen.on_leave -->
### `AuthScreen.on_leave`

`def on_leave(self, *args)`

- **Mục đích.** Rời màn thì giải phóng cổng.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Hủy.
- **Kiến thức cần học.** Lifecycle.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_cancel_oauth`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:582](../../../sourceCode/FE/auth_screen.py#L582)

<a id="sourcecode-fe-auth_screen-py-authscreen-confirm_oauth_username"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen.confirm_oauth_username -->
### `AuthScreen.confirm_oauth_username`

`def confirm_oauth_username(self, instance)`

- **Mục đích.** Xác nhận username.
- **Input/Output (tự động dò).** Vào: `instance`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Cần token và username rồi chuyển lịch.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Username không được lưu lên server.
- **Gọi tới trong repo (tự động dò theo tên).** `show_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:585](../../../sourceCode/FE/auth_screen.py#L585)

<a id="sourcecode-fe-auth_screen-py-authscreen-do_register"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen.do_register -->
### `AuthScreen.do_register`

`def do_register(self, username, display_name, password)`

- **Mục đích.** Kiểm và đăng ký.
- **Input/Output (tự động dò).** Vào: `username`, `display_name`, `password`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Kiểm phía client (>=3, >=8) rồi gọi API.
- **Kiến thức cần học.** Client validation chỉ để UX.
- **Lỗi thường gặp.** Server có chính sách mạnh hơn.
- **Gọi tới trong repo (tự động dò theo tên).** `clear_error`, `_cancel_oauth`, `show_error`, `register`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:597](../../../sourceCode/FE/auth_screen.py#L597)

<a id="sourcecode-fe-auth_screen-py-authscreen-on_register_success"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen.on_register_success -->
### `AuthScreen.on_register_success`

`def on_register_success(self, req, result)`

- **Mục đích.** Sau đăng ký.
- **Input/Output (tự động dò).** Vào: `req`, `result`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Có token thì đăng nhập luôn.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `on_login_success`, `clear_error`, `_reset_inputs`, `switch_tab`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:620](../../../sourceCode/FE/auth_screen.py#L620)

<a id="sourcecode-fe-auth_screen-py-authscreen-on_register_failure"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen.on_register_failure -->
### `AuthScreen.on_register_failure`

`def on_register_failure(self, req, result)`

- **Mục đích.** Lỗi đăng ký.
- **Input/Output (tự động dò).** Vào: `req`, `result`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** 409/422/khác.
- **Kiến thức cần học.** Mapping lỗi.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `show_error`, `format_api_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:628](../../../sourceCode/FE/auth_screen.py#L628)

<a id="sourcecode-fe-auth_screen-py-authscreen-do_login"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen.do_login -->
### `AuthScreen.do_login`

`def do_login(self, username, password)`

- **Mục đích.** Đăng nhập.
- **Input/Output (tự động dò).** Vào: `username`, `password`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Kiểm rỗng, nhớ username, gọi API.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `clear_error`, `_cancel_oauth`, `show_error`, `login`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:636](../../../sourceCode/FE/auth_screen.py#L636)

<a id="sourcecode-fe-auth_screen-py-authscreen-on_login_success"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen.on_login_success -->
### `AuthScreen.on_login_success`

`def on_login_success(self, req, result)`

- **Mục đích.** Lưu phiên và vào lịch.
- **Input/Output (tự động dò).** Vào: `req`, `result`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Save session, refresh store và đồng bộ nhắc, chuyển màn.
- **Kiến thức cần học.** Post-login bootstrap.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `save_session`, `set_events`, `refresh`, `sync_from_backend`, `_reset_inputs`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:652](../../../sourceCode/FE/auth_screen.py#L652)

<a id="sourcecode-fe-auth_screen-py-authscreen-on_login_failure"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen.on_login_failure -->
### `AuthScreen.on_login_failure`

`def on_login_failure(self, req, result)`

- **Mục đích.** Lỗi đăng nhập.
- **Input/Output (tự động dò).** Vào: `req`, `result`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** 401, 429 kèm `Retry-After`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `show_error`, `format_api_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:670](../../../sourceCode/FE/auth_screen.py#L670)

<a id="sourcecode-fe-auth_screen-py-authscreen-on_network_error"></a>
<!-- def: sourceCode/FE/auth_screen.py::AuthScreen.on_network_error -->
### `AuthScreen.on_network_error`

`def on_network_error(self, req, error)`

- **Mục đích.** Lỗi mạng.
- **Input/Output (tự động dò).** Vào: `req`, `error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Thông báo chung.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `show_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:685](../../../sourceCode/FE/auth_screen.py#L685)

<a id="sourcecode-fe-auth_screen-py-testapp"></a>
<!-- def: sourceCode/FE/auth_screen.py::TestApp -->
### `TestApp`

`class TestApp(MDApp)`

- **Mục đích.** App thử riêng màn auth (chỉ khi chạy file trực tiếp).
- **Input/Output (tự động dò).** Method: `build`.
- **Luồng xử lý.** Khai báo trong khối `__main__`.
- **Kiến thức cần học.** Manual smoke harness.
- **Lỗi thường gặp.** Không có ScreenManager gốc nên chuyển màn không hoạt động.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:692](../../../sourceCode/FE/auth_screen.py#L692)

<a id="sourcecode-fe-auth_screen-py-testapp-build"></a>
<!-- def: sourceCode/FE/auth_screen.py::TestApp.build -->
### `TestApp.build`

`def build(self)`

- **Mục đích.** Trả `AuthScreen`.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Theme sáng.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `AuthScreen`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/auth_screen.py:693](../../../sourceCode/FE/auth_screen.py#L693)

<a id="sourcecode-fe-calendar_screen-py"></a>
<!-- file: sourceCode/FE/calendar_screen.py -->
## `sourceCode/FE/calendar_screen.py`

**Vai trò.** Màn Lịch chính: lưới tháng, timeline tuần (2dp mỗi phút), banner deadline, khối SUGGESTED, chọn nhanh tháng/năm, menu thêm sự kiện/import.

**Phụ thuộc:** `event_store.store`, `api_client`, `event_modals` (import trễ để tránh vòng), `side_bar_menu`.

**Chạy riêng:** `python calendar_screen.py`.

**Kiến thức:** custom widget, `FloatLayout` định vị tuyệt đối, hệ tọa độ Kivy (gốc dưới trái), `GridLayout`, `Clock.create_trigger`, observer `store.on_change`, `calendar.monthdatescalendar`.

**Test:** `tests/test_frontend.py`, `tests/test_project_health.py::test_PH03...` (trước đây file từng có định nghĩa trùng).

- **File:** [sourceCode/FE/calendar_screen.py](../../../sourceCode/FE/calendar_screen.py)
- **Import nội bộ (tự động dò):** `sourceCode/FE/event_modals.py`, `sourceCode/FE/api_client.py`, `sourceCode/FE/event_store.py`, `sourceCode/FE/side_bar_menu.py`
- **Được import bởi (tự động dò):** `sourceCode/FE/screen_manager.py`

<a id="sourcecode-fe-calendar_screen-py-eventindicatorline"></a>
<!-- def: sourceCode/FE/calendar_screen.py::EventIndicatorLine -->
### `EventIndicatorLine`

`class EventIndicatorLine(MDBoxLayout)`

- **Mục đích.** Vạch màu chỉ loại sự kiện trong ô ngày.
- **Input/Output (tự động dò).** Method: `__init__`, `update_canvas`.
- **Luồng xử lý.** Hình chữ nhật cố định.
- **Kiến thức cần học.** Canvas.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:84](../../../sourceCode/FE/calendar_screen.py#L84)

<a id="sourcecode-fe-calendar_screen-py-eventindicatorline-__init__"></a>
<!-- def: sourceCode/FE/calendar_screen.py::EventIndicatorLine.__init__ -->
### `EventIndicatorLine.__init__`

`def __init__(self, color, **kwargs)`

- **Mục đích.** Vẽ vạch.
- **Input/Output (tự động dò).** Vào: `color`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Màu truyền vào.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:86](../../../sourceCode/FE/calendar_screen.py#L86)

<a id="sourcecode-fe-calendar_screen-py-eventindicatorline-update_canvas"></a>
<!-- def: sourceCode/FE/calendar_screen.py::EventIndicatorLine.update_canvas -->
### `EventIndicatorLine.update_canvas`

`def update_canvas(self, *args)`

- **Mục đích.** Đồng bộ.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** pos/size.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:101](../../../sourceCode/FE/calendar_screen.py#L101)

<a id="sourcecode-fe-calendar_screen-py-hoverclicklabel"></a>
<!-- def: sourceCode/FE/calendar_screen.py::HoverClickLabel -->
### `HoverClickLabel`

`class HoverClickLabel(ButtonBehavior, MDBoxLayout)`

- **Mục đích.** Tiêu đề tháng/tuần bấm được, có hover.
- **Input/Output (tự động dò).** Method: `__init__`, `text`, `text`, `on_parent`, `_on_mouse_pos`.
- **Luồng xử lý.** `ButtonBehavior`.
- **Kiến thức cần học.** Mixin.
- **Lỗi thường gặp.** Hover chỉ có trên desktop.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:105](../../../sourceCode/FE/calendar_screen.py#L105)

<a id="sourcecode-fe-calendar_screen-py-hoverclicklabel-__init__"></a>
<!-- def: sourceCode/FE/calendar_screen.py::HoverClickLabel.__init__ -->
### `HoverClickLabel.__init__`

`def __init__(self, **kwargs)`

- **Mục đích.** Dựng nhãn.
- **Input/Output (tự động dò).** Vào: `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** `adaptive_size`.
- **Kiến thức cần học.** Auto sizing.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:112](../../../sourceCode/FE/calendar_screen.py#L112)

<a id="sourcecode-fe-calendar_screen-py-hoverclicklabel-text"></a>
<!-- def: sourceCode/FE/calendar_screen.py::HoverClickLabel.text -->
### `HoverClickLabel.text`

`def text(self)`

- **Mục đích.** Property đọc chuỗi hiển thị (getter).
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Trả `lbl.text`.
- **Kiến thức cần học.** `@property`.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:138](../../../sourceCode/FE/calendar_screen.py#L138)

<a id="sourcecode-fe-calendar_screen-py-hoverclicklabel-text-2"></a>
<!-- def: sourceCode/FE/calendar_screen.py::HoverClickLabel.text#2 -->
### `HoverClickLabel.text#2`

`def text(self, val)`

- **Mục đích.** Setter của `text`.
- **Input/Output (tự động dò).** Vào: `val`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Gán, `texture_update`, chỉnh size.
- **Kiến thức cần học.** `@text.setter`.
- **Lỗi thường gặp.** Quên cập nhật texture làm size sai.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:142](../../../sourceCode/FE/calendar_screen.py#L142)

<a id="sourcecode-fe-calendar_screen-py-hoverclicklabel-on_parent"></a>
<!-- def: sourceCode/FE/calendar_screen.py::HoverClickLabel.on_parent -->
### `HoverClickLabel.on_parent`

`def on_parent(self, widget, parent)`

- **Mục đích.** Bind/unbind chuột theo vòng đời.
- **Input/Output (tự động dò).** Vào: `widget`, `parent`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Cờ `_is_bound`.
- **Kiến thức cần học.** Tránh rò rỉ listener trên `Window`.
- **Lỗi thường gặp.** Không unbind gây memory leak.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:147](../../../sourceCode/FE/calendar_screen.py#L147)

<a id="sourcecode-fe-calendar_screen-py-hoverclicklabel-_on_mouse_pos"></a>
<!-- def: sourceCode/FE/calendar_screen.py::HoverClickLabel._on_mouse_pos -->
### `HoverClickLabel._on_mouse_pos`

`def _on_mouse_pos(self, window, pos)`

- **Mục đích.** Đổi màu khi hover.
- **Input/Output (tự động dò).** Vào: `window`, `pos`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** `collide_point`.
- **Kiến thức cần học.** Tọa độ cửa sổ so với widget.
- **Lỗi thường gặp.** Không đổi hệ tọa độ trong layout lồng.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:155](../../../sourceCode/FE/calendar_screen.py#L155)

<a id="sourcecode-fe-calendar_screen-py-navtab"></a>
<!-- def: sourceCode/FE/calendar_screen.py::NavTab -->
### `NavTab`

`class NavTab(ButtonBehavior, MDBoxLayout)`

- **Mục đích.** Tab đáy (bản riêng của màn lịch).
- **Input/Output (tự động dò).** Method: `__init__`, `update_canvas`, `on_release`.
- **Luồng xử lý.** Giống ở chat/search.
- **Kiến thức cần học.** Trùng mã giữa các màn: cơ hội refactor.
- **Lỗi thường gặp.** Sửa một nơi quên nơi khác.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:163](../../../sourceCode/FE/calendar_screen.py#L163)

<a id="sourcecode-fe-calendar_screen-py-navtab-__init__"></a>
<!-- def: sourceCode/FE/calendar_screen.py::NavTab.__init__ -->
### `NavTab.__init__`

`def __init__(self, text, target_screen, is_active=False, **kwargs)`

- **Mục đích.** Dựng tab.
- **Input/Output (tự động dò).** Vào: `text`, `target_screen`, `is_active`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Màu theo active.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:164](../../../sourceCode/FE/calendar_screen.py#L164)

<a id="sourcecode-fe-calendar_screen-py-navtab-update_canvas"></a>
<!-- def: sourceCode/FE/calendar_screen.py::NavTab.update_canvas -->
### `NavTab.update_canvas`

`def update_canvas(self, *args)`

- **Mục đích.** Đồng bộ.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** pos/size.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:192](../../../sourceCode/FE/calendar_screen.py#L192)

<a id="sourcecode-fe-calendar_screen-py-navtab-on_release"></a>
<!-- def: sourceCode/FE/calendar_screen.py::NavTab.on_release -->
### `NavTab.on_release`

`def on_release(self)`

- **Mục đích.** Chuyển màn.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Hướng theo chỉ số.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:197](../../../sourceCode/FE/calendar_screen.py#L197)

<a id="sourcecode-fe-calendar_screen-py-daynode"></a>
<!-- def: sourceCode/FE/calendar_screen.py::DayNode -->
### `DayNode`

`class DayNode(MDCard)`

- **Mục đích.** Một ô ngày trong lưới tháng.
- **Input/Output (tự động dò).** Method: `__init__`, `update_data`, `set_events`, `on_touch_down`, `on_touch_up`, `on_release`.
- **Luồng xử lý.** `MDCard`, được tái sử dụng khi đổi tháng.
- **Kiến thức cần học.** Widget recycling.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:210](../../../sourceCode/FE/calendar_screen.py#L210)

<a id="sourcecode-fe-calendar_screen-py-daynode-__init__"></a>
<!-- def: sourceCode/FE/calendar_screen.py::DayNode.__init__ -->
### `DayNode.__init__`

`def __init__(self, **kwargs)`

- **Mục đích.** Dựng ô và đăng ký sự kiện.
- **Input/Output (tự động dò).** Vào: `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** `register_event_type('on_release')`.
- **Kiến thức cần học.** Custom event.
- **Lỗi thường gặp.** Thiếu method `on_release` mặc định gây lỗi.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:211](../../../sourceCode/FE/calendar_screen.py#L211)

<a id="sourcecode-fe-calendar_screen-py-daynode-update_data"></a>
<!-- def: sourceCode/FE/calendar_screen.py::DayNode.update_data -->
### `DayNode.update_data`

`def update_data(self, day_date, is_current_month, is_today)`

- **Mục đích.** Gán ngày và style.
- **Input/Output (tự động dò).** Vào: `day_date`, `is_current_month`, `is_today`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Hôm nay, ngoài tháng.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:263](../../../sourceCode/FE/calendar_screen.py#L263)

<a id="sourcecode-fe-calendar_screen-py-daynode-set_events"></a>
<!-- def: sourceCode/FE/calendar_screen.py::DayNode.set_events -->
### `DayNode.set_events`

`def set_events(self, events_list)`

- **Mục đích.** Vẽ vạch theo loại và dấu "!".
- **Input/Output (tự động dò).** Vào: `events_list`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Loại duy nhất, sắp theo `KIND_ORDER`.
- **Kiến thức cần học.** Tổng hợp để hiển thị.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`, `EventIndicatorLine`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:277](../../../sourceCode/FE/calendar_screen.py#L277)

<a id="sourcecode-fe-calendar_screen-py-daynode-on_touch_down"></a>
<!-- def: sourceCode/FE/calendar_screen.py::DayNode.on_touch_down -->
### `DayNode.on_touch_down`

`def on_touch_down(self, touch)`

- **Mục đích.** Bắt đầu chạm.
- **Input/Output (tự động dò).** Vào: `touch`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Bỏ qua cuộn chuột; grab.
- **Kiến thức cần học.** Phân biệt tap/scroll.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:298](../../../sourceCode/FE/calendar_screen.py#L298)

<a id="sourcecode-fe-calendar_screen-py-daynode-on_touch_up"></a>
<!-- def: sourceCode/FE/calendar_screen.py::DayNode.on_touch_up -->
### `DayNode.on_touch_up`

`def on_touch_up(self, touch)`

- **Mục đích.** Nhận tap.
- **Input/Output (tự động dò).** Vào: `touch`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Dịch chuyển < 10dp thì dispatch.
- **Kiến thức cần học.** Touch slop.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `dispatch`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:307](../../../sourceCode/FE/calendar_screen.py#L307)

<a id="sourcecode-fe-calendar_screen-py-daynode-on_release"></a>
<!-- def: sourceCode/FE/calendar_screen.py::DayNode.on_release -->
### `DayNode.on_release`

`def on_release(self, *args)`

- **Mục đích.** Handler mặc định rỗng.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** pass.
- **Kiến thức cần học.** Kivy event.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:322](../../../sourceCode/FE/calendar_screen.py#L322)

<a id="sourcecode-fe-calendar_screen-py-monthitembutton"></a>
<!-- def: sourceCode/FE/calendar_screen.py::MonthItemButton -->
### `MonthItemButton`

`class MonthItemButton(ButtonBehavior, MDBoxLayout)`

- **Mục đích.** Nút tháng.
- **Input/Output (tự động dò).** Method: `__init__`, `update_canvas`.
- **Luồng xử lý.** Đánh dấu tháng đang xem.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:329](../../../sourceCode/FE/calendar_screen.py#L329)

<a id="sourcecode-fe-calendar_screen-py-monthitembutton-__init__"></a>
<!-- def: sourceCode/FE/calendar_screen.py::MonthItemButton.__init__ -->
### `MonthItemButton.__init__`

`def __init__(self, month_num, is_selected=False, **kwargs)`

- **Mục đích.** Dựng.
- **Input/Output (tự động dò).** Vào: `month_num`, `is_selected`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Màu, nhãn.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:336](../../../sourceCode/FE/calendar_screen.py#L336)

<a id="sourcecode-fe-calendar_screen-py-monthitembutton-update_canvas"></a>
<!-- def: sourceCode/FE/calendar_screen.py::MonthItemButton.update_canvas -->
### `MonthItemButton.update_canvas`

`def update_canvas(self, *args)`

- **Mục đích.** Đồng bộ.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** pos/size.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:366](../../../sourceCode/FE/calendar_screen.py#L366)

<a id="sourcecode-fe-calendar_screen-py-monthyearselectormodal"></a>
<!-- def: sourceCode/FE/calendar_screen.py::MonthYearSelectorModal -->
### `MonthYearSelectorModal`

`class MonthYearSelectorModal(ModalView)`

- **Mục đích.** Popup chọn tháng/năm.
- **Input/Output (tự động dò).** Method: `__init__`, `setup_ui`, `update_bg`, `change_year`, `select_month`.
- **Luồng xử lý.** Lưới 12 tháng responsive.
- **Kiến thức cần học.** Responsive.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:372](../../../sourceCode/FE/calendar_screen.py#L372)

<a id="sourcecode-fe-calendar_screen-py-monthyearselectormodal-__init__"></a>
<!-- def: sourceCode/FE/calendar_screen.py::MonthYearSelectorModal.__init__ -->
### `MonthYearSelectorModal.__init__`

`def __init__(self, start_year, on_month_selected, current_month=None, **kwargs)`

- **Mục đích.** Kích thước theo PC/mobile.
- **Input/Output (tự động dò).** Vào: `start_year`, `on_month_selected`, `current_month`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Gọi `setup_ui`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `setup_ui`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:379](../../../sourceCode/FE/calendar_screen.py#L379)

<a id="sourcecode-fe-calendar_screen-py-monthyearselectormodal-setup_ui"></a>
<!-- def: sourceCode/FE/calendar_screen.py::MonthYearSelectorModal.setup_ui -->
### `MonthYearSelectorModal.setup_ui`

`def setup_ui(self)`

- **Mục đích.** Dựng lại toàn bộ.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Header năm, lưới 3 hoặc 2 cột.
- **Kiến thức cần học.** Rebuild.
- **Lỗi thường gặp.** Lambda cần `m=m`.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`, `change_year`, `MonthItemButton`, `select_month`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:396](../../../sourceCode/FE/calendar_screen.py#L396)

<a id="sourcecode-fe-calendar_screen-py-monthyearselectormodal-update_bg"></a>
<!-- def: sourceCode/FE/calendar_screen.py::MonthYearSelectorModal.update_bg -->
### `MonthYearSelectorModal.update_bg`

`def update_bg(self, instance, val)`

- **Mục đích.** Nền.
- **Input/Output (tự động dò).** Vào: `instance`, `val`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** pos/size.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:451](../../../sourceCode/FE/calendar_screen.py#L451)

<a id="sourcecode-fe-calendar_screen-py-monthyearselectormodal-change_year"></a>
<!-- def: sourceCode/FE/calendar_screen.py::MonthYearSelectorModal.change_year -->
### `MonthYearSelectorModal.change_year`

`def change_year(self, delta)`

- **Mục đích.** Đổi năm.
- **Input/Output (tự động dò).** Vào: `delta`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Rebuild.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `setup_ui`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:455](../../../sourceCode/FE/calendar_screen.py#L455)

<a id="sourcecode-fe-calendar_screen-py-monthyearselectormodal-select_month"></a>
<!-- def: sourceCode/FE/calendar_screen.py::MonthYearSelectorModal.select_month -->
### `MonthYearSelectorModal.select_month`

`def select_month(self, month)`

- **Mục đích.** Chọn tháng.
- **Input/Output (tự động dò).** Vào: `month`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Callback, đóng.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:459](../../../sourceCode/FE/calendar_screen.py#L459)

<a id="sourcecode-fe-calendar_screen-py-weektimeslotrow"></a>
<!-- def: sourceCode/FE/calendar_screen.py::WeekTimeSlotRow -->
### `WeekTimeSlotRow`

`class WeekTimeSlotRow(MDBoxLayout)`

- **Mục đích.** Một hàng giờ trong timeline.
- **Input/Output (tự động dò).** Method: `__init__`, `_update_cell_lines`.
- **Luồng xử lý.** Cao 120dp.
- **Kiến thức cần học.** Thang thời gian.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:464](../../../sourceCode/FE/calendar_screen.py#L464)

<a id="sourcecode-fe-calendar_screen-py-weektimeslotrow-__init__"></a>
<!-- def: sourceCode/FE/calendar_screen.py::WeekTimeSlotRow.__init__ -->
### `WeekTimeSlotRow.__init__`

`def __init__(self, hour, minute=0, **kwargs)`

- **Mục đích.** Dựng hàng 7 cột có đường kẻ.
- **Input/Output (tự động dò).** Vào: `hour`, `minute`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Trigger cập nhật đường.
- **Kiến thức cần học.** Gom cập nhật.
- **Lỗi thường gặp.** Lambda cần `c=cell`.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`, `_update_cell_lines`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:466](../../../sourceCode/FE/calendar_screen.py#L466)

<a id="sourcecode-fe-calendar_screen-py-weektimeslotrow-_update_cell_lines"></a>
<!-- def: sourceCode/FE/calendar_screen.py::WeekTimeSlotRow._update_cell_lines -->
### `WeekTimeSlotRow._update_cell_lines`

`def _update_cell_lines(c)`

- **Mục đích.** Vẽ viền ô.
- **Input/Output (tự động dò).** Vào: `c`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Đặt `points`.
- **Kiến thức cần học.** Static method.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:500](../../../sourceCode/FE/calendar_screen.py#L500)

<a id="sourcecode-fe-calendar_screen-py-eventblock"></a>
<!-- def: sourceCode/FE/calendar_screen.py::EventBlock -->
### `EventBlock`

`class EventBlock(ButtonBehavior, FloatLayout)`

- **Mục đích.** Khối sự kiện trên timeline.
- **Input/Output (tự động dò).** Method: `__init__`, `update_canvas`, `on_release`.
- **Luồng xử lý.** Màu theo kind, SUGGESTED mờ và có "?".
- **Kiến thức cần học.** Mã hóa trực quan.
- **Lỗi thường gặp.** Sự kiện chồng nhau vẽ đè lên nhau.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:510](../../../sourceCode/FE/calendar_screen.py#L510)

<a id="sourcecode-fe-calendar_screen-py-eventblock-__init__"></a>
<!-- def: sourceCode/FE/calendar_screen.py::EventBlock.__init__ -->
### `EventBlock.__init__`

`def __init__(self, event_data, col_index, **kwargs)`

- **Mục đích.** Dựng khối.
- **Input/Output (tự động dò).** Vào: `event_data`, `col_index`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Tiêu đề kèm phòng, font theo bề rộng, dấu quan trọng.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Chữ dài bị cắt.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:520](../../../sourceCode/FE/calendar_screen.py#L520)

<a id="sourcecode-fe-calendar_screen-py-eventblock-update_canvas"></a>
<!-- def: sourceCode/FE/calendar_screen.py::EventBlock.update_canvas -->
### `EventBlock.update_canvas`

`def update_canvas(self, *args)`

- **Mục đích.** Vẽ bóng, nền, viền, vạch ngăn.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Tính lại `text_size`.
- **Kiến thức cần học.** Layout thủ công.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:614](../../../sourceCode/FE/calendar_screen.py#L614)

<a id="sourcecode-fe-calendar_screen-py-eventblock-on_release"></a>
<!-- def: sourceCode/FE/calendar_screen.py::EventBlock.on_release -->
### `EventBlock.on_release`

`def on_release(self)`

- **Mục đích.** Bấm khối.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** SUGGESTED chuyển sang chat; khác mở chi tiết.
- **Kiến thức cần học.** Import trễ tránh vòng import.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `EventDetailModal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:642](../../../sourceCode/FE/calendar_screen.py#L642)

<a id="sourcecode-fe-calendar_screen-py-deadlinelistmodal"></a>
<!-- def: sourceCode/FE/calendar_screen.py::DeadlineListModal -->
### `DeadlineListModal`

`class DeadlineListModal(ModalView)`

- **Mục đích.** Danh sách deadline cùng ngày.
- **Input/Output (tự động dò).** Method: `__init__`, `_open_detail`.
- **Luồng xử lý.** Modal.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:653](../../../sourceCode/FE/calendar_screen.py#L653)

<a id="sourcecode-fe-calendar_screen-py-deadlinelistmodal-__init__"></a>
<!-- def: sourceCode/FE/calendar_screen.py::DeadlineListModal.__init__ -->
### `DeadlineListModal.__init__`

`def __init__(self, deadlines, **kwargs)`

- **Mục đích.** Dựng danh sách.
- **Input/Output (tự động dò).** Vào: `deadlines`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Cao theo số mục, tối đa 400dp.
- **Kiến thức cần học.** ScrollView.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`, `_open_detail`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:658](../../../sourceCode/FE/calendar_screen.py#L658)

<a id="sourcecode-fe-calendar_screen-py-deadlinelistmodal-_open_detail"></a>
<!-- def: sourceCode/FE/calendar_screen.py::DeadlineListModal._open_detail -->
### `DeadlineListModal._open_detail`

`def _open_detail(self, event_data)`

- **Mục đích.** Mở chi tiết.
- **Input/Output (tự động dò).** Vào: `event_data`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Đóng rồi mở `EventDetailModal`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `EventDetailModal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:725](../../../sourceCode/FE/calendar_screen.py#L725)

<a id="sourcecode-fe-calendar_screen-py-deadlinebanner"></a>
<!-- def: sourceCode/FE/calendar_screen.py::DeadlineBanner -->
### `DeadlineBanner`

`class DeadlineBanner(ButtonBehavior, MDBoxLayout)`

- **Mục đích.** Banner deadline đầu cột.
- **Input/Output (tự động dò).** Method: `__init__`, `update_canvas`, `on_release`.
- **Luồng xử lý.** Một hoặc nhiều ("DLS:n").
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:731](../../../sourceCode/FE/calendar_screen.py#L731)

<a id="sourcecode-fe-calendar_screen-py-deadlinebanner-__init__"></a>
<!-- def: sourceCode/FE/calendar_screen.py::DeadlineBanner.__init__ -->
### `DeadlineBanner.__init__`

`def __init__(self, deadlines, **kwargs)`

- **Mục đích.** Dựng banner.
- **Input/Output (tự động dò).** Vào: `deadlines`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Rút gọn tiêu đề, dấu quan trọng.
- **Kiến thức cần học.** Truncation.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:739](../../../sourceCode/FE/calendar_screen.py#L739)

<a id="sourcecode-fe-calendar_screen-py-deadlinebanner-update_canvas"></a>
<!-- def: sourceCode/FE/calendar_screen.py::DeadlineBanner.update_canvas -->
### `DeadlineBanner.update_canvas`

`def update_canvas(self, *args)`

- **Mục đích.** Đồng bộ.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** pos/size.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:800](../../../sourceCode/FE/calendar_screen.py#L800)

<a id="sourcecode-fe-calendar_screen-py-deadlinebanner-on_release"></a>
<!-- def: sourceCode/FE/calendar_screen.py::DeadlineBanner.on_release -->
### `DeadlineBanner.on_release`

`def on_release(self)`

- **Mục đích.** Mở danh sách hoặc chi tiết.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Theo số lượng.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `DeadlineListModal`, `EventDetailModal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:805](../../../sourceCode/FE/calendar_screen.py#L805)

<a id="sourcecode-fe-calendar_screen-py-calendarhomescreen"></a>
<!-- def: sourceCode/FE/calendar_screen.py::CalendarHomeScreen -->
### `CalendarHomeScreen`

`class CalendarHomeScreen(MDScreen)`

- **Mục đích.** Màn lịch chính.
- **Input/Output (tự động dò).** Method: `__init__`, `build_ui`, `_update_top_menu_bg`, `update_add_btn_bg`, `open_add_menu`, `add_menu_callback`, `update_top_title`, `on_pre_enter`, `on_enter`, `_redraw_events`, `on_menu_or_back`, `on_day_selected`, `render_month_view`, `render_week_view`, `load_week_events`, `recalculate_event_positions`, `_ensure_loaded_for`, `change_time_period`, `shift_week_view_by_day`, `change_month`, `open_month_selector`, `on_month_selected_from_modal`, `reset_view`.
- **Luồng xử lý.** Quản lý tháng/tuần hiển thị.
- **Kiến thức cần học.** View controller.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:819](../../../sourceCode/FE/calendar_screen.py#L819)

<a id="sourcecode-fe-calendar_screen-py-calendarhomescreen-__init__"></a>
<!-- def: sourceCode/FE/calendar_screen.py::CalendarHomeScreen.__init__ -->
### `CalendarHomeScreen.__init__`

`def __init__(self, **kwargs)`

- **Mục đích.** Trạng thái ngày, đăng ký listener, hoãn dựng.
- **Input/Output (tự động dò).** Vào: `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** `store.on_change`.
- **Kiến thức cần học.** Observer.
- **Lỗi thường gặp.** Listener gọi trước khi UI dựng (đã guard).
- **Gọi tới trong repo (tự động dò theo tên).** `on_change`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:820](../../../sourceCode/FE/calendar_screen.py#L820)

<a id="sourcecode-fe-calendar_screen-py-calendarhomescreen-build_ui"></a>
<!-- def: sourceCode/FE/calendar_screen.py::CalendarHomeScreen.build_ui -->
### `CalendarHomeScreen.build_ui`

`def build_ui(self, dt)`

- **Mục đích.** Dựng khung.
- **Input/Output (tự động dò).** Vào: `dt`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Top bar, month view, week view, add menu, nav.
- **Kiến thức cần học.** Layout lớn.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `SideBarMenu`, `add_widget`, `change_time_period`, `HoverClickLabel`, `add_menu_callback`, `DayNode`, `shift_week_view_by_day`, `WeekTimeSlotRow`, `recalculate_event_positions`, `NavTab`, `render_month_view`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:832](../../../sourceCode/FE/calendar_screen.py#L832)

<a id="sourcecode-fe-calendar_screen-py-calendarhomescreen-_update_top_menu_bg"></a>
<!-- def: sourceCode/FE/calendar_screen.py::CalendarHomeScreen._update_top_menu_bg -->
### `CalendarHomeScreen._update_top_menu_bg`

`def _update_top_menu_bg(self, instance, val)`

- **Mục đích.** Nền top bar.
- **Input/Output (tự động dò).** Vào: `instance`, `val`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Guard `hasattr`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:1011](../../../sourceCode/FE/calendar_screen.py#L1011)

<a id="sourcecode-fe-calendar_screen-py-calendarhomescreen-update_add_btn_bg"></a>
<!-- def: sourceCode/FE/calendar_screen.py::CalendarHomeScreen.update_add_btn_bg -->
### `CalendarHomeScreen.update_add_btn_bg`

`def update_add_btn_bg(self, instance, val)`

- **Mục đích.** Nền nút thêm.
- **Input/Output (tự động dò).** Vào: `instance`, `val`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** pos/size.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:1016](../../../sourceCode/FE/calendar_screen.py#L1016)

<a id="sourcecode-fe-calendar_screen-py-calendarhomescreen-open_add_menu"></a>
<!-- def: sourceCode/FE/calendar_screen.py::CalendarHomeScreen.open_add_menu -->
### `CalendarHomeScreen.open_add_menu`

`def open_add_menu(self, *args)`

- **Mục đích.** Mở menu thêm.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** `open`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:1020](../../../sourceCode/FE/calendar_screen.py#L1020)

<a id="sourcecode-fe-calendar_screen-py-calendarhomescreen-add_menu_callback"></a>
<!-- def: sourceCode/FE/calendar_screen.py::CalendarHomeScreen.add_menu_callback -->
### `CalendarHomeScreen.add_menu_callback`

`def add_menu_callback(self, action)`

- **Mục đích.** Xử lý lựa chọn.
- **Input/Output (tự động dò).** Vào: `action`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Mở thêm sự kiện hoặc import; nhận nhãn Việt/Anh.
- **Kiến thức cần học.** So chuỗi nhãn.
- **Lỗi thường gặp.** Đổi nhãn quên cập nhật.
- **Gọi tới trong repo (tự động dò theo tên).** `AddEventModal`, `ImportStep1Modal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:1023](../../../sourceCode/FE/calendar_screen.py#L1023)

<a id="sourcecode-fe-calendar_screen-py-calendarhomescreen-update_top_title"></a>
<!-- def: sourceCode/FE/calendar_screen.py::CalendarHomeScreen.update_top_title -->
### `CalendarHomeScreen.update_top_title`

`def update_top_title(self)`

- **Mục đích.** Tiêu đề theo view.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Tháng hoặc khoảng tuần.
- **Kiến thức cần học.** Định dạng ngày.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:1030](../../../sourceCode/FE/calendar_screen.py#L1030)

<a id="sourcecode-fe-calendar_screen-py-calendarhomescreen-on_pre_enter"></a>
<!-- def: sourceCode/FE/calendar_screen.py::CalendarHomeScreen.on_pre_enter -->
### `CalendarHomeScreen.on_pre_enter`

`def on_pre_enter(self, *args)`

- **Mục đích.** Vẽ lại trước khi hiện.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Redraw.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_redraw_events`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:1042](../../../sourceCode/FE/calendar_screen.py#L1042)

<a id="sourcecode-fe-calendar_screen-py-calendarhomescreen-on_enter"></a>
<!-- def: sourceCode/FE/calendar_screen.py::CalendarHomeScreen.on_enter -->
### `CalendarHomeScreen.on_enter`

`def on_enter(self, *args)`

- **Mục đích.** Refresh dữ liệu.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Hoãn 50 ms.
- **Kiến thức cần học.** Fetch on focus.
- **Lỗi thường gặp.** Nhiều request khi chuyển tab liên tục.
- **Gọi tới trong repo (tự động dò theo tên).** `refresh`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:1046](../../../sourceCode/FE/calendar_screen.py#L1046)

<a id="sourcecode-fe-calendar_screen-py-calendarhomescreen-_redraw_events"></a>
<!-- def: sourceCode/FE/calendar_screen.py::CalendarHomeScreen._redraw_events -->
### `CalendarHomeScreen._redraw_events`

`def _redraw_events(self)`

- **Mục đích.** Vẽ lại view hiện tại.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Guard chưa dựng.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `render_week_view`, `render_month_view`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:1050](../../../sourceCode/FE/calendar_screen.py#L1050)

<a id="sourcecode-fe-calendar_screen-py-calendarhomescreen-on_menu_or_back"></a>
<!-- def: sourceCode/FE/calendar_screen.py::CalendarHomeScreen.on_menu_or_back -->
### `CalendarHomeScreen.on_menu_or_back`

`def on_menu_or_back(self, *args)`

- **Mục đích.** Nút trái: menu hoặc về tháng.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Theo view.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `render_month_view`, `refresh`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:1059](../../../sourceCode/FE/calendar_screen.py#L1059)

<a id="sourcecode-fe-calendar_screen-py-calendarhomescreen-on_day_selected"></a>
<!-- def: sourceCode/FE/calendar_screen.py::CalendarHomeScreen.on_day_selected -->
### `CalendarHomeScreen.on_day_selected`

`def on_day_selected(self, instance)`

- **Mục đích.** Mở tuần chứa ngày.
- **Input/Output (tự động dò).** Vào: `instance`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Tính thứ Hai.
- **Kiến thức cần học.** `weekday()`.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `render_week_view`, `refresh`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:1072](../../../sourceCode/FE/calendar_screen.py#L1072)

<a id="sourcecode-fe-calendar_screen-py-calendarhomescreen-render_month_view"></a>
<!-- def: sourceCode/FE/calendar_screen.py::CalendarHomeScreen.render_month_view -->
### `CalendarHomeScreen.render_month_view`

`def render_month_view(self)`

- **Mục đích.** Vẽ lưới tháng.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Gom event theo ngày; gán vào node; ẩn node thừa.
- **Kiến thức cần học.** Index theo ngày.
- **Lỗi thường gặp.** Tháng 6 tuần cần đủ 42 node.
- **Gọi tới trong repo (tự động dò theo tên).** `update_top_title`, `update_data`, `set_events`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:1081](../../../sourceCode/FE/calendar_screen.py#L1081)

<a id="sourcecode-fe-calendar_screen-py-calendarhomescreen-render_week_view"></a>
<!-- def: sourceCode/FE/calendar_screen.py::CalendarHomeScreen.render_week_view -->
### `CalendarHomeScreen.render_week_view`

`def render_week_view(self)`

- **Mục đích.** Vẽ tiêu đề tuần rồi nạp event.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Nhãn thứ, đậm hôm nay.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `update_top_title`, `load_week_events`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:1108](../../../sourceCode/FE/calendar_screen.py#L1108)

<a id="sourcecode-fe-calendar_screen-py-calendarhomescreen-load_week_events"></a>
<!-- def: sourceCode/FE/calendar_screen.py::CalendarHomeScreen.load_week_events -->
### `CalendarHomeScreen.load_week_events`

`def load_week_events(self)`

- **Mục đích.** Vẽ khối của tuần.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Lọc theo cột; deadline vào banner; còn lại `EventBlock`; hoãn tính vị trí.
- **Kiến thức cần học.** Mapping thời gian sang tọa độ.
- **Lỗi thường gặp.** Giờ dùng theo offset trong chuỗi, không đổi múi giờ máy.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`, `EventBlock`, `DeadlineBanner`, `recalculate_event_positions`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:1122](../../../sourceCode/FE/calendar_screen.py#L1122)

<a id="sourcecode-fe-calendar_screen-py-calendarhomescreen-recalculate_event_positions"></a>
<!-- def: sourceCode/FE/calendar_screen.py::CalendarHomeScreen.recalculate_event_positions -->
### `CalendarHomeScreen.recalculate_event_positions`

`def recalculate_event_positions(self, instance, size)`

- **Mục đích.** Tính x/y/size.
- **Input/Output (tự động dò).** Vào: `instance`, `size`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Cột = (rộng − 32dp)/7; y tính từ đỉnh vì gốc ở dưới.
- **Kiến thức cần học.** Hình học layout.
- **Lỗi thường gặp.** Chạy khi rộng chưa xác định (đã guard).
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:1173](../../../sourceCode/FE/calendar_screen.py#L1173)

<a id="sourcecode-fe-calendar_screen-py-calendarhomescreen-_ensure_loaded_for"></a>
<!-- def: sourceCode/FE/calendar_screen.py::CalendarHomeScreen._ensure_loaded_for -->
### `CalendarHomeScreen._ensure_loaded_for`

`def _ensure_loaded_for(self, target_val)`

- **Mục đích.** Đảm bảo có dữ liệu cho ngày.
- **Input/Output (tự động dò).** Vào: `target_val`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** `store.ensure_date_loaded`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `ensure_date_loaded`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:1195](../../../sourceCode/FE/calendar_screen.py#L1195)

<a id="sourcecode-fe-calendar_screen-py-calendarhomescreen-change_time_period"></a>
<!-- def: sourceCode/FE/calendar_screen.py::CalendarHomeScreen.change_time_period -->
### `CalendarHomeScreen.change_time_period`

`def change_time_period(self, delta)`

- **Mục đích.** Lùi/tiến tháng hoặc tuần.
- **Input/Output (tự động dò).** Vào: `delta`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Theo view.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `change_month`, `_ensure_loaded_for`, `render_week_view`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:1199](../../../sourceCode/FE/calendar_screen.py#L1199)

<a id="sourcecode-fe-calendar_screen-py-calendarhomescreen-shift_week_view_by_day"></a>
<!-- def: sourceCode/FE/calendar_screen.py::CalendarHomeScreen.shift_week_view_by_day -->
### `CalendarHomeScreen.shift_week_view_by_day`

`def shift_week_view_by_day(self, delta_days)`

- **Mục đích.** Dịch tuần theo ngày (vuốt).
- **Input/Output (tự động dò).** Vào: `delta_days`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Cộng delta.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Tuần có thể không bắt đầu thứ Hai.
- **Gọi tới trong repo (tự động dò theo tên).** `_ensure_loaded_for`, `render_week_view`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:1208](../../../sourceCode/FE/calendar_screen.py#L1208)

<a id="sourcecode-fe-calendar_screen-py-calendarhomescreen-change_month"></a>
<!-- def: sourceCode/FE/calendar_screen.py::CalendarHomeScreen.change_month -->
### `CalendarHomeScreen.change_month`

`def change_month(self, delta)`

- **Mục đích.** Đổi tháng, qua năm.
- **Input/Output (tự động dò).** Vào: `delta`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Kẹp 1..12.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_ensure_loaded_for`, `render_month_view`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:1214](../../../sourceCode/FE/calendar_screen.py#L1214)

<a id="sourcecode-fe-calendar_screen-py-calendarhomescreen-open_month_selector"></a>
<!-- def: sourceCode/FE/calendar_screen.py::CalendarHomeScreen.open_month_selector -->
### `CalendarHomeScreen.open_month_selector`

`def open_month_selector(self, *args)`

- **Mục đích.** Mở popup.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Truyền năm/tháng.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `MonthYearSelectorModal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:1225](../../../sourceCode/FE/calendar_screen.py#L1225)

<a id="sourcecode-fe-calendar_screen-py-calendarhomescreen-on_month_selected_from_modal"></a>
<!-- def: sourceCode/FE/calendar_screen.py::CalendarHomeScreen.on_month_selected_from_modal -->
### `CalendarHomeScreen.on_month_selected_from_modal`

`def on_month_selected_from_modal(self, selected_month, selected_year)`

- **Mục đích.** Áp lựa chọn.
- **Input/Output (tự động dò).** Vào: `selected_month`, `selected_year`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Tải và vẽ.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_ensure_loaded_for`, `render_month_view`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:1232](../../../sourceCode/FE/calendar_screen.py#L1232)

<a id="sourcecode-fe-calendar_screen-py-calendarhomescreen-reset_view"></a>
<!-- def: sourceCode/FE/calendar_screen.py::CalendarHomeScreen.reset_view -->
### `CalendarHomeScreen.reset_view`

`def reset_view(self)`

- **Mục đích.** Reset khi logout.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Về tháng hiện tại.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_redraw_events`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:1238](../../../sourceCode/FE/calendar_screen.py#L1238)

<a id="sourcecode-fe-calendar_screen-py-testapp"></a>
<!-- def: sourceCode/FE/calendar_screen.py::TestApp -->
### `TestApp`

`class TestApp(MDApp)`

- **Mục đích.** Harness chạy riêng.
- **Input/Output (tự động dò).** Method: `build`.
- **Luồng xử lý.** Khối `__main__`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:1253](../../../sourceCode/FE/calendar_screen.py#L1253)

<a id="sourcecode-fe-calendar_screen-py-testapp-build"></a>
<!-- def: sourceCode/FE/calendar_screen.py::TestApp.build -->
### `TestApp.build`

`def build(self)`

- **Mục đích.** Trả màn lịch.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Theme.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `CalendarHomeScreen`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/calendar_screen.py:1254](../../../sourceCode/FE/calendar_screen.py#L1254)

<a id="sourcecode-fe-chat_history_sidebar-py"></a>
<!-- file: sourceCode/FE/chat_history_sidebar.py -->
## `sourceCode/FE/chat_history_sidebar.py`

**Vai trò.** Ngăn kéo bên phải liệt kê các đoạn chat: chạm để mở, nhấn giữ để xóa. **Được dùng bởi:** `chat_screen.py`.

**Kiến thức:** touch grab/ungrab, long-press bằng `Clock`, `Animation`, `ModalView`, responsive theo bề rộng.

- **File:** [sourceCode/FE/chat_history_sidebar.py](../../../sourceCode/FE/chat_history_sidebar.py)
- **Được import bởi (tự động dò):** `sourceCode/FE/chat_screen.py`

<a id="sourcecode-fe-chat_history_sidebar-py-historyitem"></a>
<!-- def: sourceCode/FE/chat_history_sidebar.py::HistoryItem -->
### `HistoryItem`

`class HistoryItem(MDBoxLayout)`

- **Mục đích.** Một dòng lịch sử.
- **Input/Output (tự động dò).** Method: `__init__`, `update_canvas`, `_trigger_long_press`, `enable_delete_mode`, `disable_delete_mode`, `_on_delete_press`, `on_touch_down`, `on_touch_move`, `on_touch_up`, `_cancel_long_press`.
- **Luồng xử lý.** Quản lý tap và long press.
- **Kiến thức cần học.** Gesture recognition.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_history_sidebar.py:20](../../../sourceCode/FE/chat_history_sidebar.py#L20)

<a id="sourcecode-fe-chat_history_sidebar-py-historyitem-__init__"></a>
<!-- def: sourceCode/FE/chat_history_sidebar.py::HistoryItem.__init__ -->
### `HistoryItem.__init__`

`def __init__(self, text, index, callback, delete_callback=None, **kwargs)`

- **Mục đích.** Dựng dòng.
- **Input/Output (tự động dò).** Vào: `text`, `index`, `callback`, `delete_callback`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Nền, tiêu đề, nút xóa ẩn.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** `index` cũ sau khi list thay đổi.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_history_sidebar.py:28](../../../sourceCode/FE/chat_history_sidebar.py#L28)

<a id="sourcecode-fe-chat_history_sidebar-py-historyitem-update_canvas"></a>
<!-- def: sourceCode/FE/chat_history_sidebar.py::HistoryItem.update_canvas -->
### `HistoryItem.update_canvas`

`def update_canvas(self, *args)`

- **Mục đích.** Đồng bộ nền.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** pos/size.
- **Kiến thức cần học.** Canvas.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_history_sidebar.py:79](../../../sourceCode/FE/chat_history_sidebar.py#L79)

<a id="sourcecode-fe-chat_history_sidebar-py-historyitem-_trigger_long_press"></a>
<!-- def: sourceCode/FE/chat_history_sidebar.py::HistoryItem._trigger_long_press -->
### `HistoryItem._trigger_long_press`

`def _trigger_long_press(self, dt)`

- **Mục đích.** Đủ 0.5 s.
- **Input/Output (tự động dò).** Vào: `dt`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Bật chế độ xóa.
- **Kiến thức cần học.** Timer.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `enable_delete_mode`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_history_sidebar.py:84](../../../sourceCode/FE/chat_history_sidebar.py#L84)

<a id="sourcecode-fe-chat_history_sidebar-py-historyitem-enable_delete_mode"></a>
<!-- def: sourceCode/FE/chat_history_sidebar.py::HistoryItem.enable_delete_mode -->
### `HistoryItem.enable_delete_mode`

`def enable_delete_mode(self)`

- **Mục đích.** Hiện thùng rác.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Đổi màu, bật nút.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_history_sidebar.py:89](../../../sourceCode/FE/chat_history_sidebar.py#L89)

<a id="sourcecode-fe-chat_history_sidebar-py-historyitem-disable_delete_mode"></a>
<!-- def: sourceCode/FE/chat_history_sidebar.py::HistoryItem.disable_delete_mode -->
### `HistoryItem.disable_delete_mode`

`def disable_delete_mode(self)`

- **Mục đích.** Tắt chế độ xóa.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Đảo lại.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_history_sidebar.py:96](../../../sourceCode/FE/chat_history_sidebar.py#L96)

<a id="sourcecode-fe-chat_history_sidebar-py-historyitem-_on_delete_press"></a>
<!-- def: sourceCode/FE/chat_history_sidebar.py::HistoryItem._on_delete_press -->
### `HistoryItem._on_delete_press`

`def _on_delete_press(self, *args)`

- **Mục đích.** Gọi callback xóa.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Truyền index.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_history_sidebar.py:103](../../../sourceCode/FE/chat_history_sidebar.py#L103)

<a id="sourcecode-fe-chat_history_sidebar-py-historyitem-on_touch_down"></a>
<!-- def: sourceCode/FE/chat_history_sidebar.py::HistoryItem.on_touch_down -->
### `HistoryItem.on_touch_down`

`def on_touch_down(self, touch)`

- **Mục đích.** Bắt đầu chạm.
- **Input/Output (tự động dò).** Vào: `touch`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Ngoài vùng thì tắt xóa; trong vùng hẹn giờ và grab.
- **Kiến thức cần học.** Event propagation.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `disable_delete_mode`, `_cancel_long_press`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_history_sidebar.py:108](../../../sourceCode/FE/chat_history_sidebar.py#L108)

<a id="sourcecode-fe-chat_history_sidebar-py-historyitem-on_touch_move"></a>
<!-- def: sourceCode/FE/chat_history_sidebar.py::HistoryItem.on_touch_move -->
### `HistoryItem.on_touch_move`

`def on_touch_move(self, touch)`

- **Mục đích.** Kéo.
- **Input/Output (tự động dò).** Vào: `touch`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Quá 10dp thì hủy long press.
- **Kiến thức cần học.** Touch slop.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_cancel_long_press`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_history_sidebar.py:126](../../../sourceCode/FE/chat_history_sidebar.py#L126)

<a id="sourcecode-fe-chat_history_sidebar-py-historyitem-on_touch_up"></a>
<!-- def: sourceCode/FE/chat_history_sidebar.py::HistoryItem.on_touch_up -->
### `HistoryItem.on_touch_up`

`def on_touch_up(self, touch)`

- **Mục đích.** Nhả.
- **Input/Output (tự động dò).** Vào: `touch`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Ungrab; chạm ngắn thì mở.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_cancel_long_press`, `disable_delete_mode`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_history_sidebar.py:137](../../../sourceCode/FE/chat_history_sidebar.py#L137)

<a id="sourcecode-fe-chat_history_sidebar-py-historyitem-_cancel_long_press"></a>
<!-- def: sourceCode/FE/chat_history_sidebar.py::HistoryItem._cancel_long_press -->
### `HistoryItem._cancel_long_press`

`def _cancel_long_press(self)`

- **Mục đích.** Hủy timer.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** `Clock.unschedule`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_history_sidebar.py:155](../../../sourceCode/FE/chat_history_sidebar.py#L155)

<a id="sourcecode-fe-chat_history_sidebar-py-chathistorysidebar"></a>
<!-- def: sourceCode/FE/chat_history_sidebar.py::ChatHistorySideBar -->
### `ChatHistorySideBar`

`class ChatHistorySideBar(ModalView)`

- **Mục đích.** Panel lịch sử.
- **Input/Output (tự động dò).** Method: `__init__`, `update_canvas`, `_update_header_canvas`, `load_history`, `on_item_delete`, `on_item_select`, `open`, `animate_close`.
- **Luồng xử lý.** ModalView phủ mờ.
- **Kiến thức cần học.** Drawer pattern.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_history_sidebar.py:162](../../../sourceCode/FE/chat_history_sidebar.py#L162)

<a id="sourcecode-fe-chat_history_sidebar-py-chathistorysidebar-__init__"></a>
<!-- def: sourceCode/FE/chat_history_sidebar.py::ChatHistorySideBar.__init__ -->
### `ChatHistorySideBar.__init__`

`def __init__(self, **kwargs)`

- **Mục đích.** Dựng panel.
- **Input/Output (tự động dò).** Vào: `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Bề rộng 80% mobile hoặc 25% desktop; header; ScrollView.
- **Kiến thức cần học.** `bind(minimum_height=...)` để cuộn.
- **Lỗi thường gặp.** Bề rộng tính một lần, không đổi khi resize.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_history_sidebar.py:163](../../../sourceCode/FE/chat_history_sidebar.py#L163)

<a id="sourcecode-fe-chat_history_sidebar-py-chathistorysidebar-update_canvas"></a>
<!-- def: sourceCode/FE/chat_history_sidebar.py::ChatHistorySideBar.update_canvas -->
### `ChatHistorySideBar.update_canvas`

`def update_canvas(self, *args)`

- **Mục đích.** Nền panel.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** pos/size.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_history_sidebar.py:237](../../../sourceCode/FE/chat_history_sidebar.py#L237)

<a id="sourcecode-fe-chat_history_sidebar-py-chathistorysidebar-_update_header_canvas"></a>
<!-- def: sourceCode/FE/chat_history_sidebar.py::ChatHistorySideBar._update_header_canvas -->
### `ChatHistorySideBar._update_header_canvas`

`def _update_header_canvas(self, *args)`

- **Mục đích.** Nền header.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** pos/size.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_history_sidebar.py:241](../../../sourceCode/FE/chat_history_sidebar.py#L241)

<a id="sourcecode-fe-chat_history_sidebar-py-chathistorysidebar-load_history"></a>
<!-- def: sourceCode/FE/chat_history_sidebar.py::ChatHistorySideBar.load_history -->
### `ChatHistorySideBar.load_history`

`def load_history(self, sessions, callback=None, delete_callback=None)`

- **Mục đích.** Nạp danh sách.
- **Input/Output (tự động dò).** Vào: `sessions`, `callback`, `delete_callback`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Xóa, thêm item hoặc nhãn rỗng.
- **Kiến thức cần học.** Rebuild list.
- **Lỗi thường gặp.** Danh sách dài tạo nhiều widget (không recycle).
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`, `HistoryItem`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_history_sidebar.py:246](../../../sourceCode/FE/chat_history_sidebar.py#L246)

<a id="sourcecode-fe-chat_history_sidebar-py-chathistorysidebar-on_item_delete"></a>
<!-- def: sourceCode/FE/chat_history_sidebar.py::ChatHistorySideBar.on_item_delete -->
### `ChatHistorySideBar.on_item_delete`

`def on_item_delete(self, index)`

- **Mục đích.** Chuyển tiếp xóa.
- **Input/Output (tự động dò).** Vào: `index`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Callback.
- **Kiến thức cần học.** Delegation.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_history_sidebar.py:280](../../../sourceCode/FE/chat_history_sidebar.py#L280)

<a id="sourcecode-fe-chat_history_sidebar-py-chathistorysidebar-on_item_select"></a>
<!-- def: sourceCode/FE/chat_history_sidebar.py::ChatHistorySideBar.on_item_select -->
### `ChatHistorySideBar.on_item_select`

`def on_item_select(self, index)`

- **Mục đích.** Chọn đoạn chat.
- **Input/Output (tự động dò).** Vào: `index`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Callback rồi đóng.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_history_sidebar.py:285](../../../sourceCode/FE/chat_history_sidebar.py#L285)

<a id="sourcecode-fe-chat_history_sidebar-py-chathistorysidebar-open"></a>
<!-- def: sourceCode/FE/chat_history_sidebar.py::ChatHistorySideBar.open -->
### `ChatHistorySideBar.open`

`def open(self, *args, **kwargs)`

- **Mục đích.** Mở với hiệu ứng trượt.
- **Input/Output (tự động dò).** Vào: `args`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Đặt ngoài màn, animate.
- **Kiến thức cần học.** Easing.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_history_sidebar.py:290](../../../sourceCode/FE/chat_history_sidebar.py#L290)

<a id="sourcecode-fe-chat_history_sidebar-py-chathistorysidebar-animate_close"></a>
<!-- def: sourceCode/FE/chat_history_sidebar.py::ChatHistorySideBar.animate_close -->
### `ChatHistorySideBar.animate_close`

`def animate_close(self, instance)`

- **Mục đích.** Trượt ra khi đóng.
- **Input/Output (tự động dò).** Vào: `instance`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Cờ chống lặp; animate rồi dismiss.
- **Kiến thức cần học.** `on_pre_dismiss`.
- **Lỗi thường gặp.** Chưa xác minh trên máy thật rằng hiệu ứng đóng kịp hiển thị trước khi modal bị gỡ.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_history_sidebar.py:301](../../../sourceCode/FE/chat_history_sidebar.py#L301)

<a id="sourcecode-fe-chat_screen-py"></a>
<!-- file: sourceCode/FE/chat_screen.py -->
## `sourceCode/FE/chat_screen.py`

**Vai trò.** Tab "AI Assistant": hội thoại xếp lịch, thẻ đề xuất (Confirm/Reject/Reschedule), picker thủ công khi AI lỗi, lịch sử chat mã hóa theo từng user.

**Phụ thuộc:** `api_client`, `event_store`, `notifier`, `fallback`, `secure_store`, `chat_history_sidebar`, `side_bar_menu`, các picker trong `event_modals`. **Dữ liệu cục bộ:** `chat_history_db.json` (không commit, không chia sẻ).

**Quy tắc bắt buộc (AGENTS.md 10.3):** mọi thao tác đổi trạng thái proposal phải gọi `store.refresh_suggestions(api)` (hoặc `store.refresh`) để khối SUGGESTED trên lịch đồng bộ.

**Kiến thức:** UI hội thoại, trạng thái "in-flight" chống double click, callback async, `Clock.create_trigger` để debounce ghi đĩa, tách `TextInput` readonly cho phép bôi chọn.

**Test:** `tests/test_frontend.py`, `tests/test_release_blockers.py`, `tests/test_priority1_fixes.py`, `tests/test_priority2_fixes.py` (nhiều test đọc mã bằng AST).

- **File:** [sourceCode/FE/chat_screen.py](../../../sourceCode/FE/chat_screen.py)
- **Import nội bộ (tự động dò):** `sourceCode/FE/api_client.py`, `sourceCode/FE/fallback.py`, `sourceCode/FE/notifier.py`, `sourceCode/FE/event_store.py`, `sourceCode/FE/secure_store.py`, `sourceCode/FE/event_modals.py`, `sourceCode/FE/side_bar_menu.py`, `sourceCode/FE/chat_history_sidebar.py`
- **Được import bởi (tự động dò):** `sourceCode/FE/screen_manager.py`

<a id="sourcecode-fe-chat_screen-py-slotselectionitem"></a>
<!-- def: sourceCode/FE/chat_screen.py::SlotSelectionItem -->
### `SlotSelectionItem`

`class SlotSelectionItem(MDBoxLayout)`

- **Mục đích.** Một dòng khung giờ có checkbox.
- **Input/Output (tự động dò).** Method: `__init__`.
- **Luồng xử lý.** `MDBoxLayout`.
- **Kiến thức cần học.** Radio group bằng `group`.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:58](../../../sourceCode/FE/chat_screen.py#L58)

<a id="sourcecode-fe-chat_screen-py-slotselectionitem-__init__"></a>
<!-- def: sourceCode/FE/chat_screen.py::SlotSelectionItem.__init__ -->
### `SlotSelectionItem.__init__`

`def __init__(self, slot_data, group_name, **kwargs)`

- **Mục đích.** Dựng dòng.
- **Input/Output (tự động dò).** Vào: `slot_data`, `group_name`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Định dạng "Mon (d/m): HH:MM - HH:MM"; lỗi thì in dict.
- **Kiến thức cần học.** `fromisoformat`.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:60](../../../sourceCode/FE/chat_screen.py#L60)

<a id="sourcecode-fe-chat_screen-py-navtab"></a>
<!-- def: sourceCode/FE/chat_screen.py::NavTab -->
### `NavTab`

`class NavTab(ButtonBehavior, MDBoxLayout)`

- **Mục đích.** Nút tab đáy.
- **Input/Output (tự động dò).** Method: `__init__`, `update_canvas`, `on_release`.
- **Luồng xử lý.** `ButtonBehavior` + layout.
- **Kiến thức cần học.** Mixin của Kivy.
- **Lỗi thường gặp.** Thứ tự MRO.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:91](../../../sourceCode/FE/chat_screen.py#L91)

<a id="sourcecode-fe-chat_screen-py-navtab-__init__"></a>
<!-- def: sourceCode/FE/chat_screen.py::NavTab.__init__ -->
### `NavTab.__init__`

`def __init__(self, text, target_screen, is_active=False, **kwargs)`

- **Mục đích.** Dựng tab.
- **Input/Output (tự động dò).** Vào: `text`, `target_screen`, `is_active`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Màu theo `is_active`.
- **Kiến thức cần học.** Canvas.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:92](../../../sourceCode/FE/chat_screen.py#L92)

<a id="sourcecode-fe-chat_screen-py-navtab-update_canvas"></a>
<!-- def: sourceCode/FE/chat_screen.py::NavTab.update_canvas -->
### `NavTab.update_canvas`

`def update_canvas(self, *args)`

- **Mục đích.** Đồng bộ nền/viền.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** pos/size.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:120](../../../sourceCode/FE/chat_screen.py#L120)

<a id="sourcecode-fe-chat_screen-py-navtab-on_release"></a>
<!-- def: sourceCode/FE/chat_screen.py::NavTab.on_release -->
### `NavTab.on_release`

`def on_release(self)`

- **Mục đích.** Chuyển màn có hướng trượt.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** So chỉ số tab.
- **Kiến thức cần học.** Navigation.
- **Lỗi thường gặp.** Tên màn phải khớp `screen_manager`.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:125](../../../sourceCode/FE/chat_screen.py#L125)

<a id="sourcecode-fe-chat_screen-py-selectablechatlabel"></a>
<!-- def: sourceCode/FE/chat_screen.py::SelectableChatLabel -->
### `SelectableChatLabel`

`class SelectableChatLabel(TextInput)`

- **Mục đích.** Văn bản chat chọn/sao chép được.
- **Input/Output (tự động dò).** Method: `__init__`, `_on_min_height`, `_on_width_change`.
- **Luồng xử lý.** `TextInput` readonly nền trong suốt.
- **Kiến thức cần học.** Dùng widget nhập làm nhãn.
- **Lỗi thường gặp.** Chiều cao phải tự cập nhật.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:139](../../../sourceCode/FE/chat_screen.py#L139)

<a id="sourcecode-fe-chat_screen-py-selectablechatlabel-__init__"></a>
<!-- def: sourceCode/FE/chat_screen.py::SelectableChatLabel.__init__ -->
### `SelectableChatLabel.__init__`

`def __init__(self, text='', text_color=BLACK_COLOR, **kwargs)`

- **Mục đích.** Cấu hình.
- **Input/Output (tự động dò).** Vào: `text`, `text_color`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Tắt cuộn, bind chiều cao.
- **Kiến thức cần học.** `minimum_height`.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:147](../../../sourceCode/FE/chat_screen.py#L147)

<a id="sourcecode-fe-chat_screen-py-selectablechatlabel-_on_min_height"></a>
<!-- def: sourceCode/FE/chat_screen.py::SelectableChatLabel._on_min_height -->
### `SelectableChatLabel._on_min_height`

`def _on_min_height(self, instance, val)`

- **Mục đích.** Cập nhật chiều cao.
- **Input/Output (tự động dò).** Vào: `instance`, `val`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Tối thiểu 20dp.
- **Kiến thức cần học.** Binding.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:169](../../../sourceCode/FE/chat_screen.py#L169)

<a id="sourcecode-fe-chat_screen-py-selectablechatlabel-_on_width_change"></a>
<!-- def: sourceCode/FE/chat_screen.py::SelectableChatLabel._on_width_change -->
### `SelectableChatLabel._on_width_change`

`def _on_width_change(self, instance, val)`

- **Mục đích.** Tính lại khi đổi rộng.
- **Input/Output (tự động dò).** Vào: `instance`, `val`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Hoãn một frame.
- **Kiến thức cần học.** Layout pass.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:172](../../../sourceCode/FE/chat_screen.py#L172)

<a id="sourcecode-fe-chat_screen-py-chatbubble"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatBubble -->
### `ChatBubble`

`class ChatBubble(MDBoxLayout)`

- **Mục đích.** Bong bóng chat.
- **Input/Output (tự động dò).** Method: `__init__`, `update_height`, `update_canvas`.
- **Luồng xử lý.** Màu và góc bo theo người gửi.
- **Kiến thức cần học.** Layout.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:176](../../../sourceCode/FE/chat_screen.py#L176)

<a id="sourcecode-fe-chat_screen-py-chatbubble-__init__"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatBubble.__init__ -->
### `ChatBubble.__init__`

`def __init__(self, text, is_user=False, **kwargs)`

- **Mục đích.** Dựng bong bóng.
- **Input/Output (tự động dò).** Vào: `text`, `is_user`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Nền, viền, nhãn.
- **Kiến thức cần học.** Canvas.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `SelectableChatLabel`, `add_widget`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:178](../../../sourceCode/FE/chat_screen.py#L178)

<a id="sourcecode-fe-chat_screen-py-chatbubble-update_height"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatBubble.update_height -->
### `ChatBubble.update_height`

`def update_height(self, instance, height_val)`

- **Mục đích.** Cao theo nội dung.
- **Input/Output (tự động dò).** Vào: `instance`, `height_val`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** +20dp.
- **Kiến thức cần học.** Binding.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:208](../../../sourceCode/FE/chat_screen.py#L208)

<a id="sourcecode-fe-chat_screen-py-chatbubble-update_canvas"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatBubble.update_canvas -->
### `ChatBubble.update_canvas`

`def update_canvas(self, *args)`

- **Mục đích.** Đồng bộ nền.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** pos/size/viền.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:211](../../../sourceCode/FE/chat_screen.py#L211)

<a id="sourcecode-fe-chat_screen-py-chatinputfield"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatInputField -->
### `ChatInputField`

`class ChatInputField(TextInput)`

- **Mục đích.** Ô nhập: Enter gửi, Shift/CapsLock+Enter xuống dòng.
- **Input/Output (tự động dò).** Method: `__init__`, `keyboard_on_key_down`.
- **Luồng xử lý.** `TextInput`.
- **Kiến thức cần học.** Keyboard handling.
- **Lỗi thường gặp.** Bàn phím ảo Android có thể không gửi modifier.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:217](../../../sourceCode/FE/chat_screen.py#L217)

<a id="sourcecode-fe-chat_screen-py-chatinputfield-__init__"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatInputField.__init__ -->
### `ChatInputField.__init__`

`def __init__(self, on_send_callback=None, **kwargs)`

- **Mục đích.** Nhận callback gửi.
- **Input/Output (tự động dò).** Vào: `on_send_callback`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Lưu.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:223](../../../sourceCode/FE/chat_screen.py#L223)

<a id="sourcecode-fe-chat_screen-py-chatinputfield-keyboard_on_key_down"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatInputField.keyboard_on_key_down -->
### `ChatInputField.keyboard_on_key_down`

`def keyboard_on_key_down(self, window, keycode, text, modifiers)`

- **Mục đích.** Xử lý phím.
- **Input/Output (tự động dò).** Vào: `window`, `keycode`, `text`, `modifiers`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Phân biệt enter thường và numpad.
- **Kiến thức cần học.** Override sự kiện.
- **Lỗi thường gặp.** CapsLock bật làm Enter không gửi.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:227](../../../sourceCode/FE/chat_screen.py#L227)

<a id="sourcecode-fe-chat_screen-py-manualfallbackmodal"></a>
<!-- def: sourceCode/FE/chat_screen.py::ManualFallbackModal -->
### `ManualFallbackModal`

`class ManualFallbackModal(ModalView)`

- **Mục đích.** Picker thủ công.
- **Input/Output (tự động dò).** Method: `__init__`, `_populate_slots`, `_retry_ignoring_preferences`, `on_confirm`, `on_cancel_clicked`, `_show_error`.
- **Luồng xử lý.** Danh sách khung trống, đặt tên task.
- **Kiến thức cần học.** Graceful degradation phía UI.
- **Lỗi thường gặp.** `auto_dismiss=False` nên phải có nút hủy.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:248](../../../sourceCode/FE/chat_screen.py#L248)

<a id="sourcecode-fe-chat_screen-py-manualfallbackmodal-__init__"></a>
<!-- def: sourceCode/FE/chat_screen.py::ManualFallbackModal.__init__ -->
### `ManualFallbackModal.__init__`

`def __init__(self, task_title, duration, available_slots, ai_busy=False, requested_window=None, retry_window=None, on_scheduled=None, on_canceled=None, **kwargs)`

- **Mục đích.** Dựng modal.
- **Input/Output (tự động dò).** Vào: `task_title`, `duration`, `available_slots`, `ai_busy`, `requested_window`, `retry_window`, `on_scheduled`, `on_canceled`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Tiêu đề theo `ai_busy`, ô tên, danh sách, nút.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`, `_populate_slots`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:250](../../../sourceCode/FE/chat_screen.py#L250)

<a id="sourcecode-fe-chat_screen-py-manualfallbackmodal-_populate_slots"></a>
<!-- def: sourceCode/FE/chat_screen.py::ManualFallbackModal._populate_slots -->
### `ManualFallbackModal._populate_slots`

`def _populate_slots(self, slots)`

- **Mục đích.** Vẽ danh sách.
- **Input/Output (tự động dò).** Vào: `slots`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Chọn sẵn đầu tiên; rỗng thì gợi ý tìm lại bỏ qua tùy chọn.
- **Kiến thức cần học.** Empty state.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `SlotSelectionItem`, `add_widget`, `_retry_ignoring_preferences`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:323](../../../sourceCode/FE/chat_screen.py#L323)

<a id="sourcecode-fe-chat_screen-py-manualfallbackmodal-_retry_ignoring_preferences"></a>
<!-- def: sourceCode/FE/chat_screen.py::ManualFallbackModal._retry_ignoring_preferences -->
### `ManualFallbackModal._retry_ignoring_preferences`

`def _retry_ignoring_preferences(self, btn)`

- **Mục đích.** Tìm lại không tính giờ ngủ/nghỉ.
- **Input/Output (tự động dò).** Vào: `btn`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Gọi free-slots một lần.
- **Kiến thức cần học.** Relaxation có sự đồng ý người dùng.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `slice_slots_to_duration`, `_populate_slots`, `get_free_slots`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:352](../../../sourceCode/FE/chat_screen.py#L352)

<a id="sourcecode-fe-chat_screen-py-manualfallbackmodal-_retry_ignoring_preferences-_ok"></a>
<!-- def: sourceCode/FE/chat_screen.py::ManualFallbackModal._retry_ignoring_preferences._ok -->
### `ManualFallbackModal._retry_ignoring_preferences._ok`

`def _ok(req, res)`

- **Mục đích.** Nhận khung.
- **Input/Output (tự động dò).** Vào: `req`, `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Cắt theo thời lượng.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `slice_slots_to_duration`, `_populate_slots`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:360](../../../sourceCode/FE/chat_screen.py#L360)

<a id="sourcecode-fe-chat_screen-py-manualfallbackmodal-_retry_ignoring_preferences-_err"></a>
<!-- def: sourceCode/FE/chat_screen.py::ManualFallbackModal._retry_ignoring_preferences._err -->
### `ManualFallbackModal._retry_ignoring_preferences._err`

`def _err(req, err)`

- **Mục đích.** Lỗi.
- **Input/Output (tự động dò).** Vào: `req`, `err`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Danh sách rỗng.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_populate_slots`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:365](../../../sourceCode/FE/chat_screen.py#L365)

<a id="sourcecode-fe-chat_screen-py-manualfallbackmodal-on_confirm"></a>
<!-- def: sourceCode/FE/chat_screen.py::ManualFallbackModal.on_confirm -->
### `ManualFallbackModal.on_confirm`

`def on_confirm(self, instance)`

- **Mục đích.** Đặt khung đã chọn.
- **Input/Output (tự động dò).** Vào: `instance`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Cắt theo khung yêu cầu và thời lượng; gọi manual.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Khung ngắn hơn thời lượng bị server 422.
- **Gọi tới trong repo (tự động dò theo tên).** `clip_slot_to_window`, `schedule_from_confirm`, `refresh`, `on_scheduled`, `create_manual_event`, `_show_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:378](../../../sourceCode/FE/chat_screen.py#L378)

<a id="sourcecode-fe-chat_screen-py-manualfallbackmodal-on_confirm-_on_success"></a>
<!-- def: sourceCode/FE/chat_screen.py::ManualFallbackModal.on_confirm._on_success -->
### `ManualFallbackModal.on_confirm._on_success`

`def _on_success(req, res)`

- **Mục đích.** Thành công.
- **Input/Output (tự động dò).** Vào: `req`, `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Đặt nhắc, refresh store, callback.
- **Kiến thức cần học.** Side effects sau ghi.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `schedule_from_confirm`, `refresh`, `on_scheduled`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:396](../../../sourceCode/FE/chat_screen.py#L396)

<a id="sourcecode-fe-chat_screen-py-manualfallbackmodal-on_cancel_clicked"></a>
<!-- def: sourceCode/FE/chat_screen.py::ManualFallbackModal.on_cancel_clicked -->
### `ManualFallbackModal.on_cancel_clicked`

`def on_cancel_clicked(self, instance)`

- **Mục đích.** Hủy.
- **Input/Output (tự động dò).** Vào: `instance`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Đóng và callback.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `on_canceled`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:417](../../../sourceCode/FE/chat_screen.py#L417)

<a id="sourcecode-fe-chat_screen-py-manualfallbackmodal-_show_error"></a>
<!-- def: sourceCode/FE/chat_screen.py::ManualFallbackModal._show_error -->
### `ManualFallbackModal._show_error`

`def _show_error(self, res)`

- **Mục đích.** Hiện lỗi.
- **Input/Output (tự động dò).** Vào: `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Mở lại nút.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `format_api_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:422](../../../sourceCode/FE/chat_screen.py#L422)

<a id="sourcecode-fe-chat_screen-py-proposalcard"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard -->
### `ProposalCard`

`class ProposalCard(MDBoxLayout)`

- **Mục đích.** Thẻ đề xuất trong chat.
- **Input/Output (tự động dò).** Method: `__init__`, `_format_proposal_display`, `_build_info_ui`, `refresh_from_proposal`, `sync_status_from_server`, `_build_buttons_ui`, `update_canvas`, `_set_buttons_disabled`, `_clear_active_reschedule_ref`, `on_confirm`, `on_reject`, `_handle_action_error`, `_handle_action_failure`, `_failure_text`, `on_reschedule`, `_open_reschedule_modal`, `show_status`, `disable_card`.
- **Luồng xử lý.** Giữ proposal, nút, cờ `_in_flight`, `_permanently_disabled`.
- **Kiến thức cần học.** UI state machine phản ánh server.
- **Lỗi thường gặp.** Trạng thái cục bộ lệch server.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:428](../../../sourceCode/FE/chat_screen.py#L428)

<a id="sourcecode-fe-chat_screen-py-proposalcard-__init__"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard.__init__ -->
### `ProposalCard.__init__`

`def __init__(self, proposal_data, chat_screen, **kwargs)`

- **Mục đích.** Dựng thẻ.
- **Input/Output (tự động dò).** Vào: `proposal_data`, `chat_screen`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Info và buttons.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_build_info_ui`, `_build_buttons_ui`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:429](../../../sourceCode/FE/chat_screen.py#L429)

<a id="sourcecode-fe-chat_screen-py-proposalcard-_format_proposal_display"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard._format_proposal_display -->
### `ProposalCard._format_proposal_display`

`def _format_proposal_display(proposal_data)`

- **Mục đích.** Chuỗi hiển thị (kể cả nhiều khối).
- **Input/Output (tự động dò).** Vào: `proposal_data`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Trả title, giờ, nhãn lý do, rationale.
- **Kiến thức cần học.** Static method thuần.
- **Lỗi thường gặp.** In log debug dữ liệu proposal khi lỗi parse.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:455](../../../sourceCode/FE/chat_screen.py#L455)

<a id="sourcecode-fe-chat_screen-py-proposalcard-_build_info_ui"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard._build_info_ui -->
### `ProposalCard._build_info_ui`

`def _build_info_ui(self)`

- **Mục đích.** Nhãn thông tin.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** 4 nhãn.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_format_proposal_display`, `add_widget`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:483](../../../sourceCode/FE/chat_screen.py#L483)

<a id="sourcecode-fe-chat_screen-py-proposalcard-refresh_from_proposal"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard.refresh_from_proposal -->
### `ProposalCard.refresh_from_proposal`

`def refresh_from_proposal(self, updated_proposal)`

- **Mục đích.** Cập nhật sau khi sửa.
- **Input/Output (tự động dò).** Vào: `updated_proposal`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Vẽ lại và lưu phiên.
- **Kiến thức cần học.** Persist.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_format_proposal_display`, `save_current_session`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:496](../../../sourceCode/FE/chat_screen.py#L496)

<a id="sourcecode-fe-chat_screen-py-proposalcard-sync_status_from_server"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard.sync_status_from_server -->
### `ProposalCard.sync_status_from_server`

`def sync_status_from_server(self)`

- **Mục đích.** Đối chiếu trạng thái khi mở lại lịch sử.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** GET proposal.
- **Kiến thức cần học.** Reconciliation.
- **Lỗi thường gặp.** Offline thì giữ trạng thái cũ.
- **Gọi tới trong repo (tự động dò theo tên).** `refresh_from_proposal`, `disable_card`, `get_proposal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:506](../../../sourceCode/FE/chat_screen.py#L506)

<a id="sourcecode-fe-chat_screen-py-proposalcard-sync_status_from_server-_on_ok"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard.sync_status_from_server._on_ok -->
### `ProposalCard.sync_status_from_server._on_ok`

`def _on_ok(req, res)`

- **Mục đích.** Áp trạng thái.
- **Input/Output (tự động dò).** Vào: `req`, `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** PROPOSED thì cập nhật, khác thì khóa.
- **Kiến thức cần học.** Mapping enum.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `refresh_from_proposal`, `disable_card`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:514](../../../sourceCode/FE/chat_screen.py#L514)

<a id="sourcecode-fe-chat_screen-py-proposalcard-sync_status_from_server-_on_fail"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard.sync_status_from_server._on_fail -->
### `ProposalCard.sync_status_from_server._on_fail`

`def _on_fail(req, res)`

- **Mục đích.** 404 thì khóa.
- **Input/Output (tự động dò).** Vào: `req`, `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Như tên.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `disable_card`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:529](../../../sourceCode/FE/chat_screen.py#L529)

<a id="sourcecode-fe-chat_screen-py-proposalcard-_build_buttons_ui"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard._build_buttons_ui -->
### `ProposalCard._build_buttons_ui`

`def _build_buttons_ui(self)`

- **Mục đích.** Ba nút hành động.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Confirm/Reject/Reschedule và gợi ý.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:535](../../../sourceCode/FE/chat_screen.py#L535)

<a id="sourcecode-fe-chat_screen-py-proposalcard-update_canvas"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard.update_canvas -->
### `ProposalCard.update_canvas`

`def update_canvas(self, *args)`

- **Mục đích.** Nền.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** pos/size.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:582](../../../sourceCode/FE/chat_screen.py#L582)

<a id="sourcecode-fe-chat_screen-py-proposalcard-_set_buttons_disabled"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard._set_buttons_disabled -->
### `ProposalCard._set_buttons_disabled`

`def _set_buttons_disabled(self, disabled)`

- **Mục đích.** Bật/tắt nút.
- **Input/Output (tự động dò).** Vào: `disabled`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Lặp.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:587](../../../sourceCode/FE/chat_screen.py#L587)

<a id="sourcecode-fe-chat_screen-py-proposalcard-_clear_active_reschedule_ref"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard._clear_active_reschedule_ref -->
### `ProposalCard._clear_active_reschedule_ref`

`def _clear_active_reschedule_ref(self)`

- **Mục đích.** Gỡ banner nếu đang trỏ thẻ này.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** So identity.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_clear_reschedule_banner`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:591](../../../sourceCode/FE/chat_screen.py#L591)

<a id="sourcecode-fe-chat_screen-py-proposalcard-on_confirm"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard.on_confirm -->
### `ProposalCard.on_confirm`

`def on_confirm(self, instance)`

- **Mục đích.** Confirm.
- **Input/Output (tự động dò).** Vào: `instance`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Khóa nút; gọi API; thành công đặt nhắc, refresh store, khóa thẻ.
- **Kiến thức cần học.** Optimistic lock phía UI.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_set_buttons_disabled`, `_clear_active_reschedule_ref`, `show_status`, `confirm_proposal`, `schedule_from_confirm`, `refresh`, `disable_card`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:595](../../../sourceCode/FE/chat_screen.py#L595)

<a id="sourcecode-fe-chat_screen-py-proposalcard-on_reject"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard.on_reject -->
### `ProposalCard.on_reject`

`def on_reject(self, instance)`

- **Mục đích.** Reject.
- **Input/Output (tự động dò).** Vào: `instance`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Tương tự, refresh suggestions.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_set_buttons_disabled`, `_clear_active_reschedule_ref`, `show_status`, `reject_proposal`, `disable_card`, `refresh_suggestions`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:616](../../../sourceCode/FE/chat_screen.py#L616)

<a id="sourcecode-fe-chat_screen-py-proposalcard-_handle_action_error"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard._handle_action_error -->
### `ProposalCard._handle_action_error`

`def _handle_action_error(self, req, err)`

- **Mục đích.** Lỗi mạng.
- **Input/Output (tự động dò).** Vào: `req`, `err`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Mở lại nút.
- **Kiến thức cần học.** Retry được.
- **Lỗi thường gặp.** Request có thể đã tới server.
- **Gọi tới trong repo (tự động dò theo tên).** `_clear_active_reschedule_ref`, `_set_buttons_disabled`, `show_status`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:634](../../../sourceCode/FE/chat_screen.py#L634)

<a id="sourcecode-fe-chat_screen-py-proposalcard-_handle_action_failure"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard._handle_action_failure -->
### `ProposalCard._handle_action_failure`

`def _handle_action_failure(self, req, res)`

- **Mục đích.** Lỗi HTTP.
- **Input/Output (tự động dò).** Vào: `req`, `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** 404 hoặc "already" thì khóa vĩnh viễn; 401 và khác thì mở lại.
- **Kiến thức cần học.** Phân loại lỗi.
- **Lỗi thường gặp.** Phụ thuộc chuỗi `detail` tiếng Anh của BE.
- **Gọi tới trong repo (tự động dò theo tên).** `_clear_active_reschedule_ref`, `disable_card`, `_failure_text`, `_set_buttons_disabled`, `show_status`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:641](../../../sourceCode/FE/chat_screen.py#L641)

<a id="sourcecode-fe-chat_screen-py-proposalcard-_failure_text"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard._failure_text -->
### `ProposalCard._failure_text`

`def _failure_text(res)`

- **Mục đích.** Câu lỗi.
- **Input/Output (tự động dò).** Vào: `res`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Từ `detail`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:657](../../../sourceCode/FE/chat_screen.py#L657)

<a id="sourcecode-fe-chat_screen-py-proposalcard-on_reschedule"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard.on_reschedule -->
### `ProposalCard.on_reschedule`

`def on_reschedule(self, instance)`

- **Mục đích.** Mở modal sửa.
- **Input/Output (tự động dò).** Vào: `instance`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Chặn khi in-flight.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_open_reschedule_modal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:661](../../../sourceCode/FE/chat_screen.py#L661)

<a id="sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard._open_reschedule_modal -->
### `ProposalCard._open_reschedule_modal`

`def _open_reschedule_modal(self)`

- **Mục đích.** Modal sửa tiêu đề/ngày/giờ hoặc nhờ AI.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Đổi chỉ tiêu đề thì PATCH; đổi giờ thì request-slot; nút đổi nhãn theo thay đổi.
- **Kiến thức cần học.** Form state, closure lồng nhau.
- **Lỗi thường gặp.** Hàm rất dài (gần 300 dòng), nên tách khi bảo trì.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`, `ClickableTextField`, `_time_changed`, `_set_error`, `_ensure_end_after_start`, `_sync_primary_btn`, `DatePickerModal`, `Time30mPickerModal`, `disable_card`, `_failure_text`, `format_api_error`, `refresh_from_proposal`, `refresh_suggestions`, `show_status`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:666](../../../sourceCode/FE/chat_screen.py#L666)

<a id="sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal-_set_error"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard._open_reschedule_modal._set_error -->
### `ProposalCard._open_reschedule_modal._set_error`

`def _set_error(msg)`

- **Mục đích.** Hiện lỗi form.
- **Input/Output (tự động dò).** Vào: `msg`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Đổi nhãn/opacity.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:771](../../../sourceCode/FE/chat_screen.py#L771)

<a id="sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal-_time_changed"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard._open_reschedule_modal._time_changed -->
### `ProposalCard._open_reschedule_modal._time_changed`

`def _time_changed()`

- **Mục đích.** Người dùng đổi ngày giờ chưa.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** So tuple.
- **Kiến thức cần học.** Dirty checking.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:803](../../../sourceCode/FE/chat_screen.py#L803)

<a id="sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal-_sync_primary_btn"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard._open_reschedule_modal._sync_primary_btn -->
### `ProposalCard._open_reschedule_modal._sync_primary_btn`

`def _sync_primary_btn(*_)`

- **Mục đích.** Nhãn nút chính.
- **Input/Output (tự động dò).** Vào: `_`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** "Request Proposal" hoặc "Save Changes".
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_time_changed`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:806](../../../sourceCode/FE/chat_screen.py#L806)

<a id="sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal-_ensure_end_after_start"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard._open_reschedule_modal._ensure_end_after_start -->
### `ProposalCard._open_reschedule_modal._ensure_end_after_start`

`def _ensure_end_after_start(new_start_str)`

- **Mục đích.** Giữ end sau start.
- **Input/Output (tự động dò).** Vào: `new_start_str`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Dịch theo thời lượng cũ, trần 23:45.
- **Kiến thức cần học.** Constraint propagation.
- **Lỗi thường gặp.** So chuỗi HH:MM.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:809](../../../sourceCode/FE/chat_screen.py#L809)

<a id="sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal-_open_date_picker"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard._open_reschedule_modal._open_date_picker -->
### `ProposalCard._open_reschedule_modal._open_date_picker`

`def _open_date_picker()`

- **Mục đích.** Chọn ngày.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Không cho quá khứ.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_set_error`, `_ensure_end_after_start`, `_sync_primary_btn`, `DatePickerModal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:819](../../../sourceCode/FE/chat_screen.py#L819)

<a id="sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal-_open_date_picker-_picked"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard._open_reschedule_modal._open_date_picker._picked -->
### `ProposalCard._open_reschedule_modal._open_date_picker._picked`

`def _picked(iso_day)`

- **Mục đích.** Áp ngày.
- **Input/Output (tự động dò).** Vào: `iso_day`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Chỉnh giờ nếu là hôm nay.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_ensure_end_after_start`, `_sync_primary_btn`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:821](../../../sourceCode/FE/chat_screen.py#L821)

<a id="sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal-_open_start_picker"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard._open_reschedule_modal._open_start_picker -->
### `ProposalCard._open_reschedule_modal._open_start_picker`

`def _open_start_picker()`

- **Mục đích.** Chọn giờ bắt đầu.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Giới hạn tối thiểu hôm nay.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_set_error`, `_ensure_end_after_start`, `_sync_primary_btn`, `Time30mPickerModal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:835](../../../sourceCode/FE/chat_screen.py#L835)

<a id="sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal-_open_start_picker-_picked"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard._open_reschedule_modal._open_start_picker._picked -->
### `ProposalCard._open_reschedule_modal._open_start_picker._picked`

`def _picked(t_str)`

- **Mục đích.** Áp giờ.
- **Input/Output (tự động dò).** Vào: `t_str`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Đồng bộ end.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_ensure_end_after_start`, `_sync_primary_btn`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:839](../../../sourceCode/FE/chat_screen.py#L839)

<a id="sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal-_open_end_picker"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard._open_reschedule_modal._open_end_picker -->
### `ProposalCard._open_reschedule_modal._open_end_picker`

`def _open_end_picker()`

- **Mục đích.** Chọn giờ kết thúc.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Lớn hơn start.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_set_error`, `_sync_primary_btn`, `Time30mPickerModal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:852](../../../sourceCode/FE/chat_screen.py#L852)

<a id="sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal-_open_end_picker-_picked"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard._open_reschedule_modal._open_end_picker._picked -->
### `ProposalCard._open_reschedule_modal._open_end_picker._picked`

`def _picked(t_str)`

- **Mục đích.** Áp giờ.
- **Input/Output (tự động dò).** Vào: `t_str`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Gán.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_sync_primary_btn`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:854](../../../sourceCode/FE/chat_screen.py#L854)

<a id="sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal-_handle_primary"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard._open_reschedule_modal._handle_primary -->
### `ProposalCard._open_reschedule_modal._handle_primary`

`def _handle_primary(*_)`

- **Mục đích.** Lưu thay đổi.
- **Input/Output (tự động dò).** Vào: `_`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Kiểm tiêu đề, parse giờ VN, gọi API tương ứng.
- **Kiến thức cần học.** Client validation.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_set_error`, `disable_card`, `_failure_text`, `format_api_error`, `_time_changed`, `refresh_from_proposal`, `refresh_suggestions`, `show_status`, `update_proposal`, `append_proposal_card`, `request_proposal_slot`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:870](../../../sourceCode/FE/chat_screen.py#L870)

<a id="sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal-_handle_primary-_fail"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard._open_reschedule_modal._handle_primary._fail -->
### `ProposalCard._open_reschedule_modal._handle_primary._fail`

`def _fail(req, res)`

- **Mục đích.** Lỗi HTTP.
- **Input/Output (tự động dò).** Vào: `req`, `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Đã đóng thì khóa thẻ.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `disable_card`, `_failure_text`, `_set_error`, `format_api_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:879](../../../sourceCode/FE/chat_screen.py#L879)

<a id="sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal-_handle_primary-_err"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard._open_reschedule_modal._handle_primary._err -->
### `ProposalCard._open_reschedule_modal._handle_primary._err`

`def _err(req, err)`

- **Mục đích.** Lỗi mạng.
- **Input/Output (tự động dò).** Vào: `req`, `err`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Mở lại nút.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_set_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:889](../../../sourceCode/FE/chat_screen.py#L889)

<a id="sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal-_handle_primary-_ok_title"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard._open_reschedule_modal._handle_primary._ok_title -->
### `ProposalCard._open_reschedule_modal._handle_primary._ok_title`

`def _ok_title(req, res)`

- **Mục đích.** Đổi tên thành công.
- **Input/Output (tự động dò).** Vào: `req`, `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Refresh thẻ và suggestions.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `refresh_from_proposal`, `refresh_suggestions`, `show_status`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:894](../../../sourceCode/FE/chat_screen.py#L894)

<a id="sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal-_handle_primary-_ok_slot"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard._open_reschedule_modal._handle_primary._ok_slot -->
### `ProposalCard._open_reschedule_modal._handle_primary._ok_slot`

`def _ok_slot(req, res)`

- **Mục đích.** Có đề xuất mới.
- **Input/Output (tự động dò).** Vào: `req`, `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Khóa thẻ cũ, thêm thẻ mới.
- **Kiến thức cần học.** Chuỗi proposal.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `disable_card`, `append_proposal_card`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:930](../../../sourceCode/FE/chat_screen.py#L930)

<a id="sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal-_on_ask_ai"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard._open_reschedule_modal._on_ask_ai -->
### `ProposalCard._open_reschedule_modal._on_ask_ai`

`def _on_ask_ai(*_)`

- **Mục đích.** Chuyển sang reschedule bằng AI.
- **Input/Output (tự động dò).** Vào: `_`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Đóng modal, bật banner.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `trigger_reschedule_mode`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:947](../../../sourceCode/FE/chat_screen.py#L947)

<a id="sourcecode-fe-chat_screen-py-proposalcard-show_status"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard.show_status -->
### `ProposalCard.show_status`

`def show_status(self, status_msg)`

- **Mục đích.** Phản hồi tạm.
- **Input/Output (tự động dò).** Vào: `status_msg`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Lưu vào message.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `save_current_session`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:964](../../../sourceCode/FE/chat_screen.py#L964)

<a id="sourcecode-fe-chat_screen-py-proposalcard-disable_card"></a>
<!-- def: sourceCode/FE/chat_screen.py::ProposalCard.disable_card -->
### `ProposalCard.disable_card`

`def disable_card(self, status_msg, save=True)`

- **Mục đích.** Khóa vĩnh viễn.
- **Input/Output (tự động dò).** Vào: `status_msg`, `save`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Ẩn nút, bỏ khỏi `active_cards`, lưu.
- **Kiến thức cần học.** Terminal state.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_clear_active_reschedule_ref`, `_set_buttons_disabled`, `remove`, `save_current_session`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:972](../../../sourceCode/FE/chat_screen.py#L972)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen -->
### `ChatAssistantScreen`

`class ChatAssistantScreen(MDScreen)`

- **Mục đích.** Màn chat.
- **Input/Output (tự động dò).** Method: `__init__`, `_db_user_key`, `_load_chat_history_from_db`, `_save_chat_history_to_db`, `_do_save_chat_history_to_db`, `_reset_active_chat_ui`, `_sync_user_session_storage`, `reset_state`, `on_pre_enter`, `build_ui`, `_update_input_shape`, `auto_resize_input`, `scroll_to_bottom`, `trigger_reschedule_mode`, `_clear_reschedule_banner`, `_mark_reset_backend_context`, `cancel_reschedule`, `send_message`, `_redirect_to`, `_format_slot_vn`, `_trigger_fallback_ui`, `_disable_active_cards`, `append_proposal_card`, `on_api_success`, `_open_manual_picker`, `on_api_failure`, `on_api_error`, `append_ai_message`, `save_current_session`, `start_new_chat`, `load_chat_session`, `delete_chat_session`, `open_history`.
- **Luồng xử lý.** Quản lý phiên, thẻ, ngữ cảnh reschedule.
- **Kiến thức cần học.** Controller lớn.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:996](../../../sourceCode/FE/chat_screen.py#L996)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-__init__"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen.__init__ -->
### `ChatAssistantScreen.__init__`

`def __init__(self, **kwargs)`

- **Mục đích.** Khởi tạo store lịch sử, mã hóa dữ liệu cũ, trigger lưu.
- **Input/Output (tự động dò).** Vào: `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Hoãn dựng UI.
- **Kiến thức cần học.** Migration lúc khởi động.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `seal_plaintext_history`, `_db_user_key`, `_load_chat_history_from_db`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:997](../../../sourceCode/FE/chat_screen.py#L997)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-_db_user_key"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen._db_user_key -->
### `ChatAssistantScreen._db_user_key`

`def _db_user_key(self)`

- **Mục đích.** Khóa lưu theo user.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** `user_<id>` hoặc guest.
- **Kiến thức cần học.** Cô lập dữ liệu cục bộ.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1023](../../../sourceCode/FE/chat_screen.py#L1023)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-_load_chat_history_from_db"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen._load_chat_history_from_db -->
### `ChatAssistantScreen._load_chat_history_from_db`

`def _load_chat_history_from_db(self, user_key=None)`

- **Mục đích.** Đọc lịch sử.
- **Input/Output (tự động dò).** Vào: `user_key`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Lỗi thì rỗng.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_db_user_key`, `load_sessions`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1026](../../../sourceCode/FE/chat_screen.py#L1026)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-_save_chat_history_to_db"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen._save_chat_history_to_db -->
### `ChatAssistantScreen._save_chat_history_to_db`

`def _save_chat_history_to_db(self, immediate=False, user_key=None)`

- **Mục đích.** Lưu ngay hoặc debounce 2 s.
- **Input/Output (tự động dò).** Vào: `immediate`, `user_key`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Trigger.
- **Kiến thức cần học.** Debounce.
- **Lỗi thường gặp.** App bị kill trước khi trigger chạy mất tin nhắn cuối.
- **Gọi tới trong repo (tự động dò theo tên).** `_do_save_chat_history_to_db`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1034](../../../sourceCode/FE/chat_screen.py#L1034)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-_do_save_chat_history_to_db"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen._do_save_chat_history_to_db -->
### `ChatAssistantScreen._do_save_chat_history_to_db`

`def _do_save_chat_history_to_db(self, *args, user_key=None)`

- **Mục đích.** Ghi đĩa.
- **Input/Output (tự động dò).** Vào: `user_key`, `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** `secure_store.save_sessions`.
- **Kiến thức cần học.** Encryption at rest.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_db_user_key`, `save_sessions`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1040](../../../sourceCode/FE/chat_screen.py#L1040)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-_reset_active_chat_ui"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen._reset_active_chat_ui -->
### `ChatAssistantScreen._reset_active_chat_ui`

`def _reset_active_chat_ui(self, add_greeting=True)`

- **Mục đích.** Dọn thread hiện tại.
- **Input/Output (tự động dò).** Vào: `add_greeting`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Reset biến, widget, lời chào.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `append_ai_message`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1049](../../../sourceCode/FE/chat_screen.py#L1049)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-_sync_user_session_storage"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen._sync_user_session_storage -->
### `ChatAssistantScreen._sync_user_session_storage`

`def _sync_user_session_storage(self)`

- **Mục đích.** Đổi kho khi đổi user.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Lưu user cũ rồi nạp mới.
- **Kiến thức cần học.** Tránh rò dữ liệu giữa tài khoản.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_db_user_key`, `save_current_session`, `_do_save_chat_history_to_db`, `_load_chat_history_from_db`, `load_chat_session`, `_reset_active_chat_ui`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1067](../../../sourceCode/FE/chat_screen.py#L1067)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-reset_state"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen.reset_state -->
### `ChatAssistantScreen.reset_state`

`def reset_state(self, sync_server=False)`

- **Mục đích.** Khi logout.
- **Input/Output (tự động dò).** Vào: `sync_server`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Tùy chọn reset server, flush, xóa bộ nhớ.
- **Kiến thức cần học.** Cleanup.
- **Lỗi thường gặp.** Gọi `sync_server` sau khi đã xóa token thì không có tác dụng.
- **Gọi tới trong repo (tự động dò theo tên).** `reset_assistant_context`, `cancel`, `save_current_session`, `_do_save_chat_history_to_db`, `_reset_active_chat_ui`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1082](../../../sourceCode/FE/chat_screen.py#L1082)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-on_pre_enter"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen.on_pre_enter -->
### `ChatAssistantScreen.on_pre_enter`

`def on_pre_enter(self, *args)`

- **Mục đích.** Trước khi hiện.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Đồng bộ kho.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_sync_user_session_storage`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1102](../../../sourceCode/FE/chat_screen.py#L1102)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-build_ui"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen.build_ui -->
### `ChatAssistantScreen.build_ui`

`def build_ui(self, dt)`

- **Mục đích.** Dựng giao diện.
- **Input/Output (tự động dò).** Vào: `dt`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Top bar, lịch sử, banner, ô nhập, nav.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`, `SideBarMenu`, `ChatHistorySideBar`, `open_history`, `ChatInputField`, `NavTab`, `load_chat_session`, `append_ai_message`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1105](../../../sourceCode/FE/chat_screen.py#L1105)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-_update_input_shape"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen._update_input_shape -->
### `ChatAssistantScreen._update_input_shape`

`def _update_input_shape(self, *args)`

- **Mục đích.** Khung nhập bo tròn.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** radius = nửa cao.
- **Kiến thức cần học.** Canvas.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1205](../../../sourceCode/FE/chat_screen.py#L1205)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-auto_resize_input"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen.auto_resize_input -->
### `ChatAssistantScreen.auto_resize_input`

`def auto_resize_input(self, instance, min_height)`

- **Mục đích.** Giãn ô nhập 48..120dp.
- **Input/Output (tự động dò).** Vào: `instance`, `min_height`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Kẹp.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1217](../../../sourceCode/FE/chat_screen.py#L1217)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-scroll_to_bottom"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen.scroll_to_bottom -->
### `ChatAssistantScreen.scroll_to_bottom`

`def scroll_to_bottom(self, *args)`

- **Mục đích.** Cuộn cuối.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** `scroll_y=0`.
- **Kiến thức cần học.** Toạ độ Kivy gốc dưới.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1223](../../../sourceCode/FE/chat_screen.py#L1223)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-trigger_reschedule_mode"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen.trigger_reschedule_mode -->
### `ChatAssistantScreen.trigger_reschedule_mode`

`def trigger_reschedule_mode(self, card_instance)`

- **Mục đích.** Bật chế độ reschedule.
- **Input/Output (tự động dò).** Vào: `card_instance`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Banner và focus.
- **Kiến thức cần học.** Context carrying `reschedule_proposal_id`.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1226](../../../sourceCode/FE/chat_screen.py#L1226)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-_clear_reschedule_banner"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen._clear_reschedule_banner -->
### `ChatAssistantScreen._clear_reschedule_banner`

`def _clear_reschedule_banner(self)`

- **Mục đích.** Tắt.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Reset.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1234](../../../sourceCode/FE/chat_screen.py#L1234)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-_mark_reset_backend_context"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen._mark_reset_backend_context -->
### `ChatAssistantScreen._mark_reset_backend_context`

`def _mark_reset_backend_context(self)`

- **Mục đích.** Đánh dấu gửi `reset_context` ở prompt kế.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Cờ.
- **Kiến thức cần học.** Lazy reset.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1240](../../../sourceCode/FE/chat_screen.py#L1240)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-cancel_reschedule"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen.cancel_reschedule -->
### `ChatAssistantScreen.cancel_reschedule`

`def cancel_reschedule(self, *args)`

- **Mục đích.** Người dùng hủy.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Clear.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_clear_reschedule_banner`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1244](../../../sourceCode/FE/chat_screen.py#L1244)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-send_message"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen.send_message -->
### `ChatAssistantScreen.send_message`

`def send_message(self, *args)`

- **Mục đích.** Gửi prompt.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Thêm bong bóng; nếu đang reschedule thì gắn `reschedule_proposal_id` (và không gửi `reset_context`), nếu không thì khóa mọi thẻ đang mở với lý do đổi chủ đề; lưu `_last_text`; gọi `understand`.
- **Kiến thức cần học.** Đồng bộ với quy tắc abandon của server.
- **Lỗi thường gặp.** Nhánh khóa thẻ ở đây không gọi `store.refresh_suggestions` ngay (khác AGENTS.md 10.3); khối SUGGESTED có thể còn đến lần refresh sau. Gửi liên tiếp khi request trước chưa xong.
- **Gọi tới trong repo (tự động dò theo tên).** `_sync_user_session_storage`, `add_widget`, `ChatBubble`, `save_current_session`, `show_status`, `disable_card`, `understand`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1247](../../../sourceCode/FE/chat_screen.py#L1247)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-_redirect_to"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen._redirect_to -->
### `ChatAssistantScreen._redirect_to`

`def _redirect_to(self, target_screen)`

- **Mục đích.** Chuyển tab.
- **Input/Output (tự động dò).** Vào: `target_screen`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Đặt `current`.
- **Kiến thức cần học.** Server-driven navigation.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1291](../../../sourceCode/FE/chat_screen.py#L1291)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-_format_slot_vn"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen._format_slot_vn -->
### `ChatAssistantScreen._format_slot_vn`

`def _format_slot_vn(self, slot)`

- **Mục đích.** Chuỗi khung giờ.
- **Input/Output (tự động dò).** Vào: `slot`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Định dạng (nhãn thứ tiếng Anh).
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1296](../../../sourceCode/FE/chat_screen.py#L1296)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-_trigger_fallback_ui"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen._trigger_fallback_ui -->
### `ChatAssistantScreen._trigger_fallback_ui`

`def _trigger_fallback_ui(self, title, duration, slots, busy=True, window=None, retry_window=None)`

- **Mục đích.** Luồng chọn tay.
- **Input/Output (tự động dò).** Vào: `title`, `duration`, `slots`, `busy`, `window`, `retry_window`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Cắt slot, tin nhắn tóm tắt, mở modal.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `slice_slots_to_duration`, `append_ai_message`, `_format_slot_vn`, `ManualFallbackModal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1305](../../../sourceCode/FE/chat_screen.py#L1305)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-_trigger_fallback_ui-on_scheduled"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen._trigger_fallback_ui.on_scheduled -->
### `ChatAssistantScreen._trigger_fallback_ui.on_scheduled`

`def on_scheduled(selected_slot)`

- **Mục đích.** Đã đặt.
- **Input/Output (tự động dò).** Vào: `selected_slot`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Tin xác nhận.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `append_ai_message`, `_format_slot_vn`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1325](../../../sourceCode/FE/chat_screen.py#L1325)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-_trigger_fallback_ui-on_canceled"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen._trigger_fallback_ui.on_canceled -->
### `ChatAssistantScreen._trigger_fallback_ui.on_canceled`

`def on_canceled()`

- **Mục đích.** Đã hủy.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Tin hủy.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `append_ai_message`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1330](../../../sourceCode/FE/chat_screen.py#L1330)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-_disable_active_cards"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen._disable_active_cards -->
### `ChatAssistantScreen._disable_active_cards`

`def _disable_active_cards(self, status_msg)`

- **Mục đích.** Khóa mọi thẻ và đồng bộ.
- **Input/Output (tự động dò).** Vào: `status_msg`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Lặp.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `disable_card`, `refresh_suggestions`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1346](../../../sourceCode/FE/chat_screen.py#L1346)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-append_proposal_card"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen.append_proposal_card -->
### `ChatAssistantScreen.append_proposal_card`

`def append_proposal_card(self, proposal, message=None)`

- **Mục đích.** Thêm thẻ và lưu.
- **Input/Output (tự động dò).** Vào: `proposal`, `message`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Gắn `_session_msg`, refresh suggestions.
- **Kiến thức cần học.** UI và persistence cùng nguồn.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `append_ai_message`, `ProposalCard`, `add_widget`, `save_current_session`, `refresh_suggestions`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1352](../../../sourceCode/FE/chat_screen.py#L1352)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-on_api_success"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen.on_api_success -->
### `ChatAssistantScreen.on_api_success`

`def on_api_success(self, req, result)`

- **Mục đích.** Xử lý response `/understand`.
- **Input/Output (tự động dò).** Vào: `req`, `result`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Theo thứ tự: rỗng; `redirect_target` (thêm nút chuyển tab); nếu server báo đã abandon thì khóa thẻ cũ; có `proposal` thì thêm thẻ; `needs_clarification` thì hỏi lại (giữ chế độ reschedule); `fallback_mode` thì mở picker bằng `available_slots` hoặc tự lấy; còn lại hiện `message`.
- **Kiến thức cần học.** Đọc contract `UnderstandResponse`.
- **Lỗi thường gặp.** Thêm trường mới ở BE phải xử lý ở đây.
- **Gọi tới trong repo (tự động dò theo tên).** `append_ai_message`, `show_status`, `_clear_reschedule_banner`, `_redirect_to`, `add_widget`, `_disable_active_cards`, `disable_card`, `append_proposal_card`, `trigger_reschedule_mode`, `_trigger_fallback_ui`, `_open_manual_picker`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1366](../../../sourceCode/FE/chat_screen.py#L1366)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-_open_manual_picker"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen._open_manual_picker -->
### `ChatAssistantScreen._open_manual_picker`

`def _open_manual_picker(self, nlu)`

- **Mục đích.** Tự lấy giờ trống rồi mở picker.
- **Input/Output (tự động dò).** Vào: `nlu`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Suy cửa sổ từ nlu; gọi free-slots.
- **Kiến thức cần học.** Client-side fallback.
- **Lỗi thường gặp.** `window_start` sai định dạng ném lỗi.
- **Gọi tới trong repo (tự động dò theo tên).** `_trigger_fallback_ui`, `get_free_slots`, `show`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1455](../../../sourceCode/FE/chat_screen.py#L1455)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-_open_manual_picker-show"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen._open_manual_picker.show -->
### `ChatAssistantScreen._open_manual_picker.show`

`def show(slots)`

- **Mục đích.** Mở UI với slot.
- **Input/Output (tự động dò).** Vào: `slots`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Gọi `_trigger_fallback_ui`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_trigger_fallback_ui`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1471](../../../sourceCode/FE/chat_screen.py#L1471)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-on_api_failure"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen.on_api_failure -->
### `ChatAssistantScreen.on_api_failure`

`def on_api_failure(self, req, result)`

- **Mục đích.** Lỗi HTTP.
- **Input/Output (tự động dò).** Vào: `req`, `result`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Khôi phục thẻ đang reschedule; thông báo.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** In cả body lỗi ra console.
- **Gọi tới trong repo (tự động dò theo tên).** `disable_card`, `_failure_text`, `_clear_reschedule_banner`, `show_status`, `format_api_error`, `append_ai_message`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1481](../../../sourceCode/FE/chat_screen.py#L1481)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-on_api_error"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen.on_api_error -->
### `ChatAssistantScreen.on_api_error`

`def on_api_error(self, req, error)`

- **Mục đích.** Lỗi mạng/timeout.
- **Input/Output (tự động dò).** Vào: `req`, `error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Timeout thì parse offline và mở picker.
- **Kiến thức cần học.** `is_timeout`.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `show_status`, `is_timeout`, `_open_manual_picker`, `parse_request`, `append_ai_message`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1504](../../../sourceCode/FE/chat_screen.py#L1504)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-append_ai_message"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen.append_ai_message -->
### `ChatAssistantScreen.append_ai_message`

`def append_ai_message(self, text)`

- **Mục đích.** Tin của trợ lý.
- **Input/Output (tự động dò).** Vào: `text`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Thêm và lưu.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`, `ChatBubble`, `save_current_session`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1517](../../../sourceCode/FE/chat_screen.py#L1517)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-save_current_session"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen.save_current_session -->
### `ChatAssistantScreen.save_current_session`

`def save_current_session(self, immediate=False)`

- **Mục đích.** Upsert phiên.
- **Input/Output (tự động dò).** Vào: `immediate`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Chỉ lưu khi người dùng đã nhắn.
- **Kiến thức cần học.** Upsert theo id.
- **Lỗi thường gặp.** Không giới hạn số phiên.
- **Gọi tới trong repo (tự động dò theo tên).** `_db_user_key`, `_save_chat_history_to_db`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1522](../../../sourceCode/FE/chat_screen.py#L1522)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-start_new_chat"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen.start_new_chat -->
### `ChatAssistantScreen.start_new_chat`

`def start_new_chat(self, *args)`

- **Mục đích.** Chat mới.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Lưu, đánh dấu reset, dọn.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_sync_user_session_storage`, `save_current_session`, `_mark_reset_backend_context`, `_reset_active_chat_ui`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1544](../../../sourceCode/FE/chat_screen.py#L1544)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-load_chat_session"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen.load_chat_session -->
### `ChatAssistantScreen.load_chat_session`

`def load_chat_session(self, index)`

- **Mục đích.** Mở phiên cũ.
- **Input/Output (tự động dò).** Vào: `index`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Dựng lại bong bóng/thẻ; đồng bộ trạng thái thẻ; đưa phiên lên cuối.
- **Kiến thức cần học.** Rehydration.
- **Lỗi thường gặp.** Chỉ số đổi sau khi pop.
- **Gọi tới trong repo (tự động dò theo tên).** `_sync_user_session_storage`, `save_current_session`, `_clear_reschedule_banner`, `_mark_reset_backend_context`, `ProposalCard`, `add_widget`, `disable_card`, `show_status`, `sync_status_from_server`, `ChatBubble`, `_save_chat_history_to_db`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1550](../../../sourceCode/FE/chat_screen.py#L1550)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-delete_chat_session"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen.delete_chat_session -->
### `ChatAssistantScreen.delete_chat_session`

`def delete_chat_session(self, index)`

- **Mục đích.** Xóa phiên.
- **Input/Output (tự động dò).** Vào: `index`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Pop, lưu ngay, nạp lại sidebar.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_sync_user_session_storage`, `_save_chat_history_to_db`, `_mark_reset_backend_context`, `_reset_active_chat_ui`, `load_history`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1586](../../../sourceCode/FE/chat_screen.py#L1586)

<a id="sourcecode-fe-chat_screen-py-chatassistantscreen-open_history"></a>
<!-- def: sourceCode/FE/chat_screen.py::ChatAssistantScreen.open_history -->
### `ChatAssistantScreen.open_history`

`def open_history(self)`

- **Mục đích.** Mở sidebar lịch sử.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Lưu rồi nạp.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `save_current_session`, `load_history`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1610](../../../sourceCode/FE/chat_screen.py#L1610)

<a id="sourcecode-fe-chat_screen-py-testapp"></a>
<!-- def: sourceCode/FE/chat_screen.py::TestApp -->
### `TestApp`

`class TestApp(MDApp)`

- **Mục đích.** App thử riêng màn chat (khi chạy file trực tiếp).
- **Input/Output (tự động dò).** Method: `build`.
- **Luồng xử lý.** Khối `__main__`.
- **Kiến thức cần học.** Manual harness.
- **Lỗi thường gặp.** Không có screen manager nên chuyển tab không hoạt động.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1622](../../../sourceCode/FE/chat_screen.py#L1622)

<a id="sourcecode-fe-chat_screen-py-testapp-build"></a>
<!-- def: sourceCode/FE/chat_screen.py::TestApp.build -->
### `TestApp.build`

`def build(self)`

- **Mục đích.** Trả màn chat.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Theme sáng.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `ChatAssistantScreen`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/chat_screen.py:1623](../../../sourceCode/FE/chat_screen.py#L1623)

<a id="sourcecode-fe-search_screen-py"></a>
<!-- file: sourceCode/FE/search_screen.py -->
## `sourceCode/FE/search_screen.py`

**Vai trò.** Tab Search với hai chế độ: "My Schedule" (tìm lịch: server hybrid search, lọc cục bộ dự phòng) và "Academic Q&A" (RAG học vụ). Bộ lọc loại/quan trọng/phòng/ngày; vẽ kết quả dần theo mẻ.

**Phụ thuộc:** `api_client`, `event_store`, `event_modals` (`EventDetailModal`, `DatePickerModal`), `side_bar_menu`.

**Lỗi đã kiểm chứng (2026-12-03):** `open_filter_modal` chạy `from api_client import VN_TZ` nhưng `api_client.py` không định nghĩa `VN_TZ`; chạy lệnh import đó trong `.venv` cho `ImportError: cannot import name 'VN_TZ'`. Suy ra bấm nút lọc sẽ ném lỗi (chưa bấm thử trên GUI). Chưa sửa mã.

**Kiến thức:** debounce nhập liệu, chống kết quả cũ đè mới bằng số thứ tự request (`_search_seq`), progressive/infinite rendering, escape markup Kivy.

**Test:** `tests/test_frontend.py`, `tests/test_priority2_fixes.py`.

- **File:** [sourceCode/FE/search_screen.py](../../../sourceCode/FE/search_screen.py)
- **Import nội bộ (tự động dò):** `sourceCode/FE/api_client.py`, `sourceCode/FE/event_store.py`, `sourceCode/FE/event_modals.py`
- **Được import bởi (tự động dò):** `sourceCode/FE/screen_manager.py`

<a id="sourcecode-fe-search_screen-py-eventcard"></a>
<!-- def: sourceCode/FE/search_screen.py::EventCard -->
### `EventCard`

`class EventCard(ButtonBehavior, MDBoxLayout)`

- **Mục đích.** Thẻ một sự kiện trong kết quả.
- **Input/Output (tự động dò).** Method: `__init__`, `_priority_tag`, `_on_content_height`, `_update_important_badge`, `on_release`, `_on_event_updated`, `get_color`, `update_canvas`.
- **Luồng xử lý.** Bấm mở chi tiết.
- **Kiến thức cần học.** `ButtonBehavior`.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:52](../../../sourceCode/FE/search_screen.py#L52)

<a id="sourcecode-fe-search_screen-py-eventcard-__init__"></a>
<!-- def: sourceCode/FE/search_screen.py::EventCard.__init__ -->
### `EventCard.__init__`

`def __init__(self, event, **kwargs)`

- **Mục đích.** Dựng thẻ.
- **Input/Output (tự động dò).** Vào: `event`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Màu theo loại, badge quan trọng, nhãn markup.
- **Kiến thức cần học.** Kivy markup và escape.
- **Lỗi thường gặp.** Không escape tiêu đề làm vỡ markup.
- **Gọi tới trong repo (tự động dò theo tên).** `get_color`, `add_widget`, `_priority_tag`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:60](../../../sourceCode/FE/search_screen.py#L60)

<a id="sourcecode-fe-search_screen-py-eventcard-_priority_tag"></a>
<!-- def: sourceCode/FE/search_screen.py::EventCard._priority_tag -->
### `EventCard._priority_tag`

`def _priority_tag(ev)`

- **Mục đích.** Chuỗi " [Pn]".
- **Input/Output (tự động dò).** Vào: `ev`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Chỉ 1..3.
- **Kiến thức cần học.** Phòng thủ.
- **Lỗi thường gặp.** Dấu `[` trong markup cần chú ý.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:164](../../../sourceCode/FE/search_screen.py#L164)

<a id="sourcecode-fe-search_screen-py-eventcard-_on_content_height"></a>
<!-- def: sourceCode/FE/search_screen.py::EventCard._on_content_height -->
### `EventCard._on_content_height`

`def _on_content_height(self, instance, val)`

- **Mục đích.** Cao theo nội dung.
- **Input/Output (tự động dò).** Vào: `instance`, `val`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** +20dp.
- **Kiến thức cần học.** Binding.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:171](../../../sourceCode/FE/search_screen.py#L171)

<a id="sourcecode-fe-search_screen-py-eventcard-_update_important_badge"></a>
<!-- def: sourceCode/FE/search_screen.py::EventCard._update_important_badge -->
### `EventCard._update_important_badge`

`def _update_important_badge(self, is_important)`

- **Mục đích.** Thêm/gỡ dấu quan trọng.
- **Input/Output (tự động dò).** Vào: `is_important`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Quản lý `parent` và `index`.
- **Kiến thức cần học.** Thứ tự children của Kivy ngược.
- **Lỗi thường gặp.** Thêm hai lần ném lỗi widget đã có parent.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:174](../../../sourceCode/FE/search_screen.py#L174)

<a id="sourcecode-fe-search_screen-py-eventcard-on_release"></a>
<!-- def: sourceCode/FE/search_screen.py::EventCard.on_release -->
### `EventCard.on_release`

`def on_release(self)`

- **Mục đích.** Mở `EventDetailModal`.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Truyền callback cập nhật.
- **Kiến thức cần học.** Import trễ.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `EventDetailModal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:188](../../../sourceCode/FE/search_screen.py#L188)

<a id="sourcecode-fe-search_screen-py-eventcard-_on_event_updated"></a>
<!-- def: sourceCode/FE/search_screen.py::EventCard._on_event_updated -->
### `EventCard._on_event_updated`

`def _on_event_updated(self, updated_event)`

- **Mục đích.** Cập nhật thẻ sau khi sửa.
- **Input/Output (tự động dò).** Vào: `updated_event`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Vẽ lại thời gian, tiêu đề, badge.
- **Kiến thức cần học.** Local patch UI.
- **Lỗi thường gặp.** Event bị xóa cần được xử lý riêng.
- **Gọi tới trong repo (tự động dò theo tên).** `_update_important_badge`, `_priority_tag`, `add_widget`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:193](../../../sourceCode/FE/search_screen.py#L193)

<a id="sourcecode-fe-search_screen-py-eventcard-get_color"></a>
<!-- def: sourceCode/FE/search_screen.py::EventCard.get_color -->
### `EventCard.get_color`

`def get_color(self, kind)`

- **Mục đích.** Màu theo kind.
- **Input/Output (tự động dò).** Vào: `kind`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Bảng tra.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Kind mới ra màu xám.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:227](../../../sourceCode/FE/search_screen.py#L227)

<a id="sourcecode-fe-search_screen-py-eventcard-update_canvas"></a>
<!-- def: sourceCode/FE/search_screen.py::EventCard.update_canvas -->
### `EventCard.update_canvas`

`def update_canvas(self, *args)`

- **Mục đích.** Nền, bóng, viền.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** pos/size.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:237](../../../sourceCode/FE/search_screen.py#L237)

<a id="sourcecode-fe-search_screen-py-navtab"></a>
<!-- def: sourceCode/FE/search_screen.py::NavTab -->
### `NavTab`

`class NavTab(ButtonBehavior, MDBoxLayout)`

- **Mục đích.** Tab đáy.
- **Input/Output (tự động dò).** Method: `__init__`, `update_canvas`, `on_release`.
- **Luồng xử lý.** Như màn khác.
- **Kiến thức cần học.** Trùng mã.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:244](../../../sourceCode/FE/search_screen.py#L244)

<a id="sourcecode-fe-search_screen-py-navtab-__init__"></a>
<!-- def: sourceCode/FE/search_screen.py::NavTab.__init__ -->
### `NavTab.__init__`

`def __init__(self, text, target_screen, is_active=False, **kwargs)`

- **Mục đích.** Dựng.
- **Input/Output (tự động dò).** Vào: `text`, `target_screen`, `is_active`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Màu theo active.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:245](../../../sourceCode/FE/search_screen.py#L245)

<a id="sourcecode-fe-search_screen-py-navtab-update_canvas"></a>
<!-- def: sourceCode/FE/search_screen.py::NavTab.update_canvas -->
### `NavTab.update_canvas`

`def update_canvas(self, *args)`

- **Mục đích.** Đồng bộ.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** pos/size.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:273](../../../sourceCode/FE/search_screen.py#L273)

<a id="sourcecode-fe-search_screen-py-navtab-on_release"></a>
<!-- def: sourceCode/FE/search_screen.py::NavTab.on_release -->
### `NavTab.on_release`

`def on_release(self)`

- **Mục đích.** Chuyển màn.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Hướng trượt.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:278](../../../sourceCode/FE/search_screen.py#L278)

<a id="sourcecode-fe-search_screen-py-searchscreen"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen -->
### `SearchScreen`

`class SearchScreen(MDScreen)`

- **Mục đích.** Màn tìm kiếm.
- **Input/Output (tự động dò).** Method: `__init__`, `_on_store_changed`, `show_loading`, `hide_loading`, `_cancel_progressive_rendering`, `on_pre_enter`, `on_enter`, `on_leave`, `_on_store_refresh_done`, `build_ui`, `switch_mode`, `open_filter_modal`, `apply_filters`, `_on_scroll`, `_set_search_results`, `_render_next_batch`, `_step_render`, `on_text_change`, `_redirect_to`, `_show_redirect_banner`, `perform_search`, `_matches_schedule_filters`, `_perform_schedule_search`, `_on_schedule_search_ok`, `_local_schedule_filter`, `_perform_academic_search`, `_on_academic_ok`, `_on_academic_error`, `reset_state`.
- **Luồng xử lý.** Trạng thái chế độ, bộ lọc, hàng đợi vẽ.
- **Kiến thức cần học.** View state.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:293](../../../sourceCode/FE/search_screen.py#L293)

<a id="sourcecode-fe-search_screen-py-searchscreen-__init__"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen.__init__ -->
### `SearchScreen.__init__`

`def __init__(self, **kwargs)`

- **Mục đích.** Khởi tạo, đăng ký listener.
- **Input/Output (tự động dò).** Vào: `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Mẻ 15.
- **Kiến thức cần học.** Observer.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `on_change`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:294](../../../sourceCode/FE/search_screen.py#L294)

<a id="sourcecode-fe-search_screen-py-searchscreen-_on_store_changed"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen._on_store_changed -->
### `SearchScreen._on_store_changed`

`def _on_store_changed(self)`

- **Mục đích.** Dữ liệu đổi thì tìm lại.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Chỉ khi đang hiển thị, nếu không đánh dấu.
- **Kiến thức cần học.** Lazy refresh.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `perform_search`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:324](../../../sourceCode/FE/search_screen.py#L324)

<a id="sourcecode-fe-search_screen-py-searchscreen-show_loading"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen.show_loading -->
### `SearchScreen.show_loading`

`def show_loading(self)`

- **Mục đích.** Hiện spinner.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Hủy vẽ dở.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_cancel_progressive_rendering`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:332](../../../sourceCode/FE/search_screen.py#L332)

<a id="sourcecode-fe-search_screen-py-searchscreen-hide_loading"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen.hide_loading -->
### `SearchScreen.hide_loading`

`def hide_loading(self)`

- **Mục đích.** Ẩn spinner.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** opacity 0.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:345](../../../sourceCode/FE/search_screen.py#L345)

<a id="sourcecode-fe-search_screen-py-searchscreen-_cancel_progressive_rendering"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen._cancel_progressive_rendering -->
### `SearchScreen._cancel_progressive_rendering`

`def _cancel_progressive_rendering(self)`

- **Mục đích.** Hủy hàng đợi vẽ.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Cancel clock, clear.
- **Kiến thức cần học.** Cancellation.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `cancel`, `clear`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:352](../../../sourceCode/FE/search_screen.py#L352)

<a id="sourcecode-fe-search_screen-py-searchscreen-on_pre_enter"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen.on_pre_enter -->
### `SearchScreen.on_pre_enter`

`def on_pre_enter(self, *args)`

- **Mục đích.** Chuẩn bị trước chuyển màn.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Giữ câu trả lời học vụ đã cache.
- **Kiến thức cần học.** Cache UI.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `show_loading`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:360](../../../sourceCode/FE/search_screen.py#L360)

<a id="sourcecode-fe-search_screen-py-searchscreen-on_enter"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen.on_enter -->
### `SearchScreen.on_enter`

`def on_enter(self, *args)`

- **Mục đích.** Tìm ban đầu và đồng bộ nền.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Tìm; refresh store; nếu id đổi thì tìm lại.
- **Kiến thức cần học.** Stale-while-revalidate.
- **Lỗi thường gặp.** So id không phát hiện sửa giờ.
- **Gọi tới trong repo (tự động dò theo tên).** `perform_search`, `_on_store_refresh_done`, `refresh`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:368](../../../sourceCode/FE/search_screen.py#L368)

<a id="sourcecode-fe-search_screen-py-searchscreen-on_enter-_after_refresh"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen.on_enter._after_refresh -->
### `SearchScreen.on_enter._after_refresh`

`def _after_refresh()`

- **Mục đích.** So danh sách id.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Khác thì cập nhật.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_on_store_refresh_done`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:379](../../../sourceCode/FE/search_screen.py#L379)

<a id="sourcecode-fe-search_screen-py-searchscreen-on_leave"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen.on_leave -->
### `SearchScreen.on_leave`

`def on_leave(self, *args)`

- **Mục đích.** Dọn.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Hủy vẽ.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_cancel_progressive_rendering`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:386](../../../sourceCode/FE/search_screen.py#L386)

<a id="sourcecode-fe-search_screen-py-searchscreen-_on_store_refresh_done"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen._on_store_refresh_done -->
### `SearchScreen._on_store_refresh_done`

`def _on_store_refresh_done(self)`

- **Mục đích.** Tìm lại sau sync.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Nếu đang ở màn.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `perform_search`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:390](../../../sourceCode/FE/search_screen.py#L390)

<a id="sourcecode-fe-search_screen-py-searchscreen-build_ui"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen.build_ui -->
### `SearchScreen.build_ui`

`def build_ui(self, dt)`

- **Mục đích.** Dựng UI.
- **Input/Output (tự động dò).** Vào: `dt`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Thanh tìm, hai nút chế độ, kết quả cuộn, spinner, nav.
- **Kiến thức cần học.** Layout.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`, `switch_mode`, `NavTab`, `show_loading`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:396](../../../sourceCode/FE/search_screen.py#L396)

<a id="sourcecode-fe-search_screen-py-searchscreen-build_ui-update_input_border"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen.build_ui.update_input_border -->
### `SearchScreen.build_ui.update_input_border`

`def update_input_border(*args)`

- **Mục đích.** Viền ô tìm.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** pos/size.
- **Kiến thức cần học.** Closure.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:413](../../../sourceCode/FE/search_screen.py#L413)

<a id="sourcecode-fe-search_screen-py-searchscreen-switch_mode"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen.switch_mode -->
### `SearchScreen.switch_mode`

`def switch_mode(self, mode)`

- **Mục đích.** Đổi chế độ.
- **Input/Output (tự động dò).** Vào: `mode`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Style nút, hint, bật/tắt nút lọc, tìm lại.
- **Kiến thức cần học.** Mode state.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `perform_search`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:524](../../../sourceCode/FE/search_screen.py#L524)

<a id="sourcecode-fe-search_screen-py-searchscreen-open_filter_modal"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen.open_filter_modal -->
### `SearchScreen.open_filter_modal`

`def open_filter_modal(self, *args)`

- **Mục đích.** Hộp thoại lọc.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Checkbox loại, quan trọng, phòng, khoảng ngày, Clear/Apply.
- **Kiến thức cần học.** Form modal.
- **Lỗi thường gặp.** Lỗi `VN_TZ` nêu ở đầu file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`, `update_filter`, `DatePickerModal`, `_pick_bound`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:560](../../../sourceCode/FE/search_screen.py#L560)

<a id="sourcecode-fe-search_screen-py-searchscreen-open_filter_modal-update_modal_bg"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen.open_filter_modal.update_modal_bg -->
### `SearchScreen.open_filter_modal.update_modal_bg`

`def update_modal_bg(inst, val)`

- **Mục đích.** Nền modal.
- **Input/Output (tự động dò).** Vào: `inst`, `val`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** pos/size.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:584](../../../sourceCode/FE/search_screen.py#L584)

<a id="sourcecode-fe-search_screen-py-searchscreen-open_filter_modal-update_filter"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen.open_filter_modal.update_filter -->
### `SearchScreen.open_filter_modal.update_filter`

`def update_filter(key)`

- **Mục đích.** Tạo handler cho từng checkbox.
- **Input/Output (tự động dò).** Vào: `key`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Trả lambda cập nhật `active_filters`.
- **Kiến thức cần học.** Factory tránh late binding.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:605](../../../sourceCode/FE/search_screen.py#L605)

<a id="sourcecode-fe-search_screen-py-searchscreen-open_filter_modal-_pick_bound"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen.open_filter_modal._pick_bound -->
### `SearchScreen.open_filter_modal._pick_bound`

`def _pick_bound(attr_name, btn_widget, prefix, title_txt)`

- **Mục đích.** Chọn mốc ngày.
- **Input/Output (tự động dò).** Vào: `attr_name`, `btn_widget`, `prefix`, `title_txt`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Mở `DatePickerModal`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Dùng `VN_TZ`.
- **Gọi tới trong repo (tự động dò theo tên).** `DatePickerModal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:668](../../../sourceCode/FE/search_screen.py#L668)

<a id="sourcecode-fe-search_screen-py-searchscreen-open_filter_modal-_pick_bound-_picked"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen.open_filter_modal._pick_bound._picked -->
### `SearchScreen.open_filter_modal._pick_bound._picked`

`def _picked(d_obj)`

- **Mục đích.** Lưu ngày chọn.
- **Input/Output (tự động dò).** Vào: `d_obj`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** ISO vào thuộc tính và nút.
- **Kiến thức cần học.** `setattr`.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:670](../../../sourceCode/FE/search_screen.py#L670)

<a id="sourcecode-fe-search_screen-py-searchscreen-open_filter_modal-_clear_all"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen.open_filter_modal._clear_all -->
### `SearchScreen.open_filter_modal._clear_all`

`def _clear_all(*_)`

- **Mục đích.** Reset bộ lọc.
- **Input/Output (tự động dò).** Vào: `_`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Đặt mặc định.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:695](../../../sourceCode/FE/search_screen.py#L695)

<a id="sourcecode-fe-search_screen-py-searchscreen-open_filter_modal-update_btn_bg"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen.open_filter_modal.update_btn_bg -->
### `SearchScreen.open_filter_modal.update_btn_bg`

`def update_btn_bg(inst, val)`

- **Mục đích.** Nền nút.
- **Input/Output (tự động dò).** Vào: `inst`, `val`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** pos/size.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:718](../../../sourceCode/FE/search_screen.py#L718)

<a id="sourcecode-fe-search_screen-py-searchscreen-apply_filters"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen.apply_filters -->
### `SearchScreen.apply_filters`

`def apply_filters(self, *args)`

- **Mục đích.** Áp lọc.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Lấy phòng, đóng, tìm.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `perform_search`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:731](../../../sourceCode/FE/search_screen.py#L731)

<a id="sourcecode-fe-search_screen-py-searchscreen-_on_scroll"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen._on_scroll -->
### `SearchScreen._on_scroll`

`def _on_scroll(self, instance, scroll_y)`

- **Mục đích.** Gần đáy thì vẽ thêm.
- **Input/Output (tự động dò).** Vào: `instance`, `scroll_y`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** `scroll_y <= 0.15`.
- **Kiến thức cần học.** Infinite scroll.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_render_next_batch`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:737](../../../sourceCode/FE/search_screen.py#L737)

<a id="sourcecode-fe-search_screen-py-searchscreen-_set_search_results"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen._set_search_results -->
### `SearchScreen._set_search_results`

`def _set_search_results(self, matching_events)`

- **Mục đích.** Nhận kết quả mới.
- **Input/Output (tự động dò).** Vào: `matching_events`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Reset và vẽ mẻ đầu.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_cancel_progressive_rendering`, `hide_loading`, `add_widget`, `_render_next_batch`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:742](../../../sourceCode/FE/search_screen.py#L742)

<a id="sourcecode-fe-search_screen-py-searchscreen-_render_next_batch"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen._render_next_batch -->
### `SearchScreen._render_next_batch`

`def _render_next_batch(self)`

- **Mục đích.** Xếp 15 mục vào hàng.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Cờ chống chồng mẻ.
- **Kiến thức cần học.** Pagination phía client.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `hide_loading`, `_step_render`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:762](../../../sourceCode/FE/search_screen.py#L762)

<a id="sourcecode-fe-search_screen-py-searchscreen-_step_render"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen._step_render -->
### `SearchScreen._step_render`

`def _step_render(self, *args)`

- **Mục đích.** Vẽ 2 thẻ mỗi frame.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Lập lịch frame sau.
- **Kiến thức cần học.** Time slicing để UI không đơ.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `hide_loading`, `EventCard`, `add_widget`, `_render_next_batch`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:782](../../../sourceCode/FE/search_screen.py#L782)

<a id="sourcecode-fe-search_screen-py-searchscreen-on_text_change"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen.on_text_change -->
### `SearchScreen.on_text_change`

`def on_text_change(self, instance, value)`

- **Mục đích.** Debounce 0.4 s.
- **Input/Output (tự động dò).** Vào: `instance`, `value`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Chế độ học vụ không tự gửi khi gõ.
- **Kiến thức cần học.** Tiết kiệm lời gọi LLM.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `cancel`, `perform_search`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:813](../../../sourceCode/FE/search_screen.py#L813)

<a id="sourcecode-fe-search_screen-py-searchscreen-_redirect_to"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen._redirect_to -->
### `SearchScreen._redirect_to`

`def _redirect_to(self, target_screen)`

- **Mục đích.** Chuyển tab.
- **Input/Output (tự động dò).** Vào: `target_screen`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** `current`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:824](../../../sourceCode/FE/search_screen.py#L824)

<a id="sourcecode-fe-search_screen-py-searchscreen-_show_redirect_banner"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen._show_redirect_banner -->
### `SearchScreen._show_redirect_banner`

`def _show_redirect_banner(self, message, redirect_target, redirect_label)`

- **Mục đích.** Banner gợi ý chuyển tab.
- **Input/Output (tự động dò).** Vào: `message`, `redirect_target`, `redirect_label`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Thẻ kèm nút.
- **Kiến thức cần học.** Server-driven UI.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `hide_loading`, `add_widget`, `_redirect_to`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:829](../../../sourceCode/FE/search_screen.py#L829)

<a id="sourcecode-fe-search_screen-py-searchscreen-perform_search"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen.perform_search -->
### `SearchScreen.perform_search`

`def perform_search(self, *args)`

- **Mục đích.** Điểm vào tìm.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Tăng sequence; gọi theo chế độ.
- **Kiến thức cần học.** Last-write-wins.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `show_loading`, `_perform_academic_search`, `_perform_schedule_search`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:860](../../../sourceCode/FE/search_screen.py#L860)

<a id="sourcecode-fe-search_screen-py-searchscreen-_matches_schedule_filters"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen._matches_schedule_filters -->
### `SearchScreen._matches_schedule_filters`

`def _matches_schedule_filters(self, event)`

- **Mục đích.** Event qua bộ lọc cục bộ.
- **Input/Output (tự động dò).** Vào: `event`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Loại, quan trọng, phòng, ngày.
- **Kiến thức cần học.** Predicate.
- **Lỗi thường gặp.** Quy tắc có thể lệch server.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:870](../../../sourceCode/FE/search_screen.py#L870)

<a id="sourcecode-fe-search_screen-py-searchscreen-_perform_schedule_search"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen._perform_schedule_search -->
### `SearchScreen._perform_schedule_search`

`def _perform_schedule_search(self, query, req_seq=None)`

- **Mục đích.** Tìm lịch.
- **Input/Output (tự động dò).** Vào: `query`, `req_seq`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Có điều kiện và đăng nhập thì gọi server, nếu không lọc cục bộ; lỗi thì lọc cục bộ.
- **Kiến thức cần học.** Fallback offline.
- **Lỗi thường gặp.** Chọn nhiều kind thì không gửi kind lên server, lọc lại ở client.
- **Gọi tới trong repo (tự động dò theo tên).** `search_events_query`, `_on_schedule_search_ok`, `_local_schedule_filter`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:895](../../../sourceCode/FE/search_screen.py#L895)

<a id="sourcecode-fe-search_screen-py-searchscreen-_on_schedule_search_ok"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen._on_schedule_search_ok -->
### `SearchScreen._on_schedule_search_ok`

`def _on_schedule_search_ok(self, req, res, req_seq=None)`

- **Mục đích.** Nhận kết quả server.
- **Input/Output (tự động dò).** Vào: `req`, `res`, `req_seq`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Bỏ kết quả cũ; redirect; lọc thêm.
- **Kiến thức cần học.** Request sequencing.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_local_schedule_filter`, `_show_redirect_banner`, `_matches_schedule_filters`, `_set_search_results`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:919](../../../sourceCode/FE/search_screen.py#L919)

<a id="sourcecode-fe-search_screen-py-searchscreen-_local_schedule_filter"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen._local_schedule_filter -->
### `SearchScreen._local_schedule_filter`

`def _local_schedule_filter(self, query)`

- **Mục đích.** Lọc trong `store`.
- **Input/Output (tự động dò).** Vào: `query`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Ghép chuỗi tiêu đề/phòng/ngày và so.
- **Kiến thức cần học.** Client-side search.
- **Lỗi thường gặp.** Không bỏ dấu như server nên kết quả khác.
- **Gọi tới trong repo (tự động dò theo tên).** `_matches_schedule_filters`, `_set_search_results`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:941](../../../sourceCode/FE/search_screen.py#L941)

<a id="sourcecode-fe-search_screen-py-searchscreen-_perform_academic_search"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen._perform_academic_search -->
### `SearchScreen._perform_academic_search`

`def _perform_academic_search(self, query, req_seq=None)`

- **Mục đích.** Hỏi RAG.
- **Input/Output (tự động dò).** Vào: `query`, `req_seq`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Rỗng thì hiện hướng dẫn; gửi và cache.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Chưa đăng nhập thì server 401.
- **Gọi tới trong repo (tự động dò theo tên).** `hide_loading`, `add_widget`, `show_loading`, `ask_academic_kb`, `_on_academic_ok`, `_on_academic_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:969](../../../sourceCode/FE/search_screen.py#L969)

<a id="sourcecode-fe-search_screen-py-searchscreen-_on_academic_ok"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen._on_academic_ok -->
### `SearchScreen._on_academic_ok`

`def _on_academic_ok(self, req, res, query=None, req_seq=None)`

- **Mục đích.** Hiện câu trả lời và trích dẫn.
- **Input/Output (tự động dò).** Vào: `req`, `res`, `query`, `req_seq`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Redirect nếu có; vẽ answer, nguồn; đánh dấu fallback.
- **Kiến thức cần học.** Citation UI.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `hide_loading`, `add_widget`, `_show_redirect_banner`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:998](../../../sourceCode/FE/search_screen.py#L998)

<a id="sourcecode-fe-search_screen-py-searchscreen-_on_academic_error"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen._on_academic_error -->
### `SearchScreen._on_academic_error`

`def _on_academic_error(self, req, err, req_seq=None)`

- **Mục đích.** Lỗi.
- **Input/Output (tự động dò).** Vào: `req`, `err`, `req_seq`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Thông báo.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `hide_loading`, `add_widget`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:1108](../../../sourceCode/FE/search_screen.py#L1108)

<a id="sourcecode-fe-search_screen-py-searchscreen-reset_state"></a>
<!-- def: sourceCode/FE/search_screen.py::SearchScreen.reset_state -->
### `SearchScreen.reset_state`

`def reset_state(self)`

- **Mục đích.** Reset khi logout.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Xóa lọc, kết quả, tăng sequence.
- **Kiến thức cần học.** Cô lập tài khoản.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `cancel`, `_cancel_progressive_rendering`, `hide_loading`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:1127](../../../sourceCode/FE/search_screen.py#L1127)

<a id="sourcecode-fe-search_screen-py-testapp"></a>
<!-- def: sourceCode/FE/search_screen.py::TestApp -->
### `TestApp`

`class TestApp(MDApp)`

- **Mục đích.** Harness chạy riêng.
- **Input/Output (tự động dò).** Method: `build`.
- **Luồng xử lý.** Khối `__main__`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:1154](../../../sourceCode/FE/search_screen.py#L1154)

<a id="sourcecode-fe-search_screen-py-testapp-build"></a>
<!-- def: sourceCode/FE/search_screen.py::TestApp.build -->
### `TestApp.build`

`def build(self)`

- **Mục đích.** Trả màn search.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Theme.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `SearchScreen`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/search_screen.py:1155](../../../sourceCode/FE/search_screen.py#L1155)
