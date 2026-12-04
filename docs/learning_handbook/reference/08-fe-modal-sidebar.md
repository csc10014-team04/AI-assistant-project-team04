# Frontend: hộp thoại và sidebar

[Về mục lục](../README.md) · [Bảng đối chiếu](../90-doi-chieu.md)

> Phần ghi **(tự động dò)** do script sinh từ mã bằng `ast`; phần còn lại viết tay sau khi đọc mã. Sinh lại: `python docs/learning_handbook/tools/build.py`.

## Mục lục trang

- [`sourceCode/FE/event_modals.py`](#sourcecode-fe-event_modals-py) (157 định nghĩa)
- [`sourceCode/FE/side_bar_menu.py`](#sourcecode-fe-side_bar_menu-py) (85 định nghĩa)

<a id="sourcecode-fe-event_modals-py"></a>
<!-- file: sourceCode/FE/event_modals.py -->
## `sourceCode/FE/event_modals.py`

**Vai trò.** File FE lớn nhất: mọi hộp thoại sự kiện: chọn loại, wheel picker giờ/ngày, ưu tiên, offset nhắc, thêm/sửa/chi tiết sự kiện, import thời khóa biểu 3 bước (kèm sửa dòng lỗi), hàng đợi task.

**Phụ thuộc:** `api_client`, `event_store`, `notifier`; trên Android dùng `jnius`, `android.activity` (SAF file picker); desktop dùng file manager KivyMD/plyer.

**Luồng import:** `ImportStep1Modal` (chọn file, parse-preview) -> `ImportStep2Modal` (xem/sửa/bỏ dòng, resolve-preview, check-conflicts) -> `ImportStep3Modal` (xử lý xung đột, commit).

**Kiến thức:** form validation, ISO 8601 với `+07:00`, optimistic UI + rollback, Android Storage Access Framework và content URI, `onActivityResult`, chuyển thread qua `Clock`, tự viết wheel picker bằng `ScrollView` snapping.

**Test:** `tests/test_frontend.py`, `tests/test_priority1_fixes.py`, `tests/test_priority2_fixes.py`. **Chưa thử:** nhánh SAF trên thiết bị thật.

- **File:** [sourceCode/FE/event_modals.py](../../../sourceCode/FE/event_modals.py)
- **Import nội bộ (tự động dò):** `sourceCode/FE/api_client.py`, `sourceCode/FE/event_store.py`, `sourceCode/FE/notifier.py`
- **Được import bởi (tự động dò):** `sourceCode/FE/calendar_screen.py`, `sourceCode/FE/chat_screen.py`, `sourceCode/FE/search_screen.py`, `sourceCode/FE/side_bar_menu.py`

<a id="sourcecode-fe-event_modals-py-check_event_conflict"></a>
<!-- def: sourceCode/FE/event_modals.py::check_event_conflict -->
### `check_event_conflict`

`def check_event_conflict(new_start_dt, new_end_dt, exclude_event_id=None, exclude_event=None, is_deadline=False)`

- **Mục đích.** Kiểm trùng lịch ở client trước khi gửi.
- **Input/Output (tự động dò).** Vào: `new_start_dt`, `new_end_dt`, `exclude_event_id`, `exclude_event`, `is_deadline`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Deadline trả rỗng; bỏ event đang sửa và deadline; đồng bộ tzinfo; điều kiện `S1 < E2 and E1 > S2`.
- **Kiến thức cần học.** Cùng quy tắc overlap với `TimeSlot.overlaps`; client chỉ là UX, server quyết định.
- **Lỗi thường gặp.** Chỉ thấy event đã tải trong `store`; ghép tzinfo bằng `replace` không đổi múi.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:37](../../../sourceCode/FE/event_modals.py#L37)

<a id="sourcecode-fe-event_modals-py-clickabletextfield"></a>
<!-- def: sourceCode/FE/event_modals.py::ClickableTextField -->
### `ClickableTextField`

`class ClickableTextField(MDTextField)`

- **Mục đích.** Ô chỉ đọc mở popup khi chạm.
- **Input/Output (tự động dò).** Method: `__init__`, `on_touch_down`, `on_touch_up`.
- **Luồng xử lý.** `readonly`, `on_click`.
- **Kiến thức cần học.** Ngăn bàn phím ảo.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:76](../../../sourceCode/FE/event_modals.py#L76)

<a id="sourcecode-fe-event_modals-py-clickabletextfield-__init__"></a>
<!-- def: sourceCode/FE/event_modals.py::ClickableTextField.__init__ -->
### `ClickableTextField.__init__`

`def __init__(self, *args, on_click=None, **kwargs)`

- **Mục đích.** Khởi tạo.
- **Input/Output (tự động dò).** Vào: `on_click`, `args`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Lưu callback.
- **Kiến thức cần học.** `*args, **kwargs`.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:82](../../../sourceCode/FE/event_modals.py#L82)

<a id="sourcecode-fe-event_modals-py-clickabletextfield-on_touch_down"></a>
<!-- def: sourceCode/FE/event_modals.py::ClickableTextField.on_touch_down -->
### `ClickableTextField.on_touch_down`

`def on_touch_down(self, touch)`

- **Mục đích.** Ghi điểm chạm.
- **Input/Output (tự động dò).** Vào: `touch`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Bỏ qua cuộn; nhớ uid và vị trí.
- **Kiến thức cần học.** Multi-touch uid.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:89](../../../sourceCode/FE/event_modals.py#L89)

<a id="sourcecode-fe-event_modals-py-clickabletextfield-on_touch_up"></a>
<!-- def: sourceCode/FE/event_modals.py::ClickableTextField.on_touch_up -->
### `ClickableTextField.on_touch_up`

`def on_touch_up(self, touch)`

- **Mục đích.** Xác nhận tap.
- **Input/Output (tự động dò).** Vào: `touch`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Cùng uid và dịch ít thì gọi callback.
- **Kiến thức cần học.** Touch slop.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:98](../../../sourceCode/FE/event_modals.py#L98)

<a id="sourcecode-fe-event_modals-py-kindpickermodal"></a>
<!-- def: sourceCode/FE/event_modals.py::KindPickerModal -->
### `KindPickerModal`

`class KindPickerModal(ModalView)`

- **Mục đích.** Chọn 1 trong 5 loại.
- **Input/Output (tự động dò).** Method: `__init__`, `_choose`.
- **Luồng xử lý.** Danh sách nút.
- **Kiến thức cần học.** Enum phía UI phải khớp `EventKind`.
- **Lỗi thường gặp.** Thêm kind ở BE phải thêm ở đây.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:116](../../../sourceCode/FE/event_modals.py#L116)

<a id="sourcecode-fe-event_modals-py-kindpickermodal-__init__"></a>
<!-- def: sourceCode/FE/event_modals.py::KindPickerModal.__init__ -->
### `KindPickerModal.__init__`

`def __init__(self, current_kind='TASK', on_select=None, **kwargs)`

- **Mục đích.** Dựng.
- **Input/Output (tự động dò).** Vào: `current_kind`, `on_select`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Đánh dấu loại hiện tại.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`, `_choose`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:125](../../../sourceCode/FE/event_modals.py#L125)

<a id="sourcecode-fe-event_modals-py-kindpickermodal-_choose"></a>
<!-- def: sourceCode/FE/event_modals.py::KindPickerModal._choose -->
### `KindPickerModal._choose`

`def _choose(self, display_name, kind_code)`

- **Mục đích.** Trả lựa chọn.
- **Input/Output (tự động dò).** Vào: `display_name`, `kind_code`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** `(tên hiển thị, mã)`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:191](../../../sourceCode/FE/event_modals.py#L191)

<a id="sourcecode-fe-event_modals-py-_wheelcolumn"></a>
<!-- def: sourceCode/FE/event_modals.py::_WheelColumn -->
### `_WheelColumn`

`class _WheelColumn(ScrollView)`

- **Mục đích.** Cột cuộn kiểu bánh xe.
- **Input/Output (tự động dò).** Trường: `ROW_H`, `VISIBLE_ROWS`. Method: `__init__`, `set_items`, `refresh_styles`, `_rebuild_rows`, `_on_tap_row`, `scroll_to_index`, `_schedule_snap`, `_snap_to_nearest`.
- **Luồng xử lý.** Snap về dòng giữa; tap để chọn; vô hiệu mục.
- **Kiến thức cần học.** Tính `scroll_y` từ chỉ số.
- **Lỗi thường gặp.** `scroll_y` 1 là đỉnh.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:200](../../../sourceCode/FE/event_modals.py#L200)

<a id="sourcecode-fe-event_modals-py-_wheelcolumn-__init__"></a>
<!-- def: sourceCode/FE/event_modals.py::_WheelColumn.__init__ -->
### `_WheelColumn.__init__`

`def __init__(self, items, initial_index=0, on_index_change=None, is_disabled_fn=None, **kwargs)`

- **Mục đích.** Khởi tạo.
- **Input/Output (tự động dò).** Vào: `items`, `initial_index`, `on_index_change`, `is_disabled_fn`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Items, callback, hàm disable.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`, `_rebuild_rows`, `scroll_to_index`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:206](../../../sourceCode/FE/event_modals.py#L206)

<a id="sourcecode-fe-event_modals-py-_wheelcolumn-set_items"></a>
<!-- def: sourceCode/FE/event_modals.py::_WheelColumn.set_items -->
### `_WheelColumn.set_items`

`def set_items(self, items, selected_index=0)`

- **Mục đích.** Thay danh sách.
- **Input/Output (tự động dò).** Vào: `items`, `selected_index`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Kẹp chỉ số, dựng lại.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_rebuild_rows`, `scroll_to_index`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:231](../../../sourceCode/FE/event_modals.py#L231)

<a id="sourcecode-fe-event_modals-py-_wheelcolumn-refresh_styles"></a>
<!-- def: sourceCode/FE/event_modals.py::_WheelColumn.refresh_styles -->
### `_WheelColumn.refresh_styles`

`def refresh_styles(self)`

- **Mục đích.** Tô lại dòng chọn/vô hiệu.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Lặp nút.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:237](../../../sourceCode/FE/event_modals.py#L237)

<a id="sourcecode-fe-event_modals-py-_wheelcolumn-_rebuild_rows"></a>
<!-- def: sourceCode/FE/event_modals.py::_WheelColumn._rebuild_rows -->
### `_WheelColumn._rebuild_rows`

`def _rebuild_rows(self)`

- **Mục đích.** Dựng dòng kèm đệm đầu cuối.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Đệm `VISIBLE_ROWS // 2` để mục đầu/cuối vào giữa được.
- **Kiến thức cần học.** Padding trick.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`, `_on_tap_row`, `refresh_styles`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:250](../../../sourceCode/FE/event_modals.py#L250)

<a id="sourcecode-fe-event_modals-py-_wheelcolumn-_on_tap_row"></a>
<!-- def: sourceCode/FE/event_modals.py::_WheelColumn._on_tap_row -->
### `_WheelColumn._on_tap_row`

`def _on_tap_row(self, idx)`

- **Mục đích.** Chạm dòng.
- **Input/Output (tự động dò).** Vào: `idx`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Cuộn tới và thông báo.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `scroll_to_index`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:272](../../../sourceCode/FE/event_modals.py#L272)

<a id="sourcecode-fe-event_modals-py-_wheelcolumn-scroll_to_index"></a>
<!-- def: sourceCode/FE/event_modals.py::_WheelColumn.scroll_to_index -->
### `_WheelColumn.scroll_to_index`

`def scroll_to_index(self, idx, animate=True, notify=False)`

- **Mục đích.** Cuộn tới chỉ số.
- **Input/Output (tự động dò).** Vào: `idx`, `animate`, `notify`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Animation hoặc đặt thẳng.
- **Kiến thức cần học.** Cờ `_programmatic` chống vòng lặp.
- **Lỗi thường gặp.** Callback snap kích hoạt lặp.
- **Gọi tới trong repo (tự động dò theo tên).** `refresh_styles`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:277](../../../sourceCode/FE/event_modals.py#L277)

<a id="sourcecode-fe-event_modals-py-_wheelcolumn-_schedule_snap"></a>
<!-- def: sourceCode/FE/event_modals.py::_WheelColumn._schedule_snap -->
### `_WheelColumn._schedule_snap`

`def _schedule_snap(self, *args)`

- **Mục đích.** Hẹn snap khi người dùng cuộn.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Debounce.
- **Kiến thức cần học.** Debounce.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `cancel`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:291](../../../sourceCode/FE/event_modals.py#L291)

<a id="sourcecode-fe-event_modals-py-_wheelcolumn-_snap_to_nearest"></a>
<!-- def: sourceCode/FE/event_modals.py::_WheelColumn._snap_to_nearest -->
### `_WheelColumn._snap_to_nearest`

`def _snap_to_nearest(self, *args)`

- **Mục đích.** Snap.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Tính chỉ số gần nhất.
- **Kiến thức cần học.** Lượng tử hóa vị trí.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `scroll_to_index`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:298](../../../sourceCode/FE/event_modals.py#L298)

<a id="sourcecode-fe-event_modals-py-_attach_wheel_highlight"></a>
<!-- def: sourceCode/FE/event_modals.py::_attach_wheel_highlight -->
### `_attach_wheel_highlight`

`def _attach_wheel_highlight(container)`

- **Mục đích.** Vẽ vùng sáng giữa.
- **Input/Output (tự động dò).** Vào: `container`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Canvas và bind.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:312](../../../sourceCode/FE/event_modals.py#L312)

<a id="sourcecode-fe-event_modals-py-_attach_wheel_highlight-_sync"></a>
<!-- def: sourceCode/FE/event_modals.py::_attach_wheel_highlight._sync -->
### `_attach_wheel_highlight._sync`

`def _sync(*_)`

- **Mục đích.** Cập nhật vị trí vùng sáng.
- **Input/Output (tự động dò).** Vào: `_`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** pos/size.
- **Kiến thức cần học.** Closure.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:318](../../../sourceCode/FE/event_modals.py#L318)

<a id="sourcecode-fe-event_modals-py-time30mpickermodal"></a>
<!-- def: sourceCode/FE/event_modals.py::Time30mPickerModal -->
### `Time30mPickerModal`

`class Time30mPickerModal(ModalView)`

- **Mục đích.** Chọn giờ (giờ × phút bước 15; tên "30m" là lịch sử).
- **Input/Output (tự động dò).** Method: `__init__`, `_is_slot_disabled`, `_hour_has_valid_minute`, `_clamp_to_valid`, `_on_hour_change`, `_on_min_change`, `_choose`.
- **Luồng xử lý.** Hai wheel, `min_time`.
- **Kiến thức cần học.** Lưới 15 phút.
- **Lỗi thường gặp.** Tên gây hiểu nhầm.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:326](../../../sourceCode/FE/event_modals.py#L326)

<a id="sourcecode-fe-event_modals-py-time30mpickermodal-__init__"></a>
<!-- def: sourceCode/FE/event_modals.py::Time30mPickerModal.__init__ -->
### `Time30mPickerModal.__init__`

`def __init__(self, title='Select Time', current_time='08:00', on_select=None, min_time=None, min_exclusive=True, **kwargs)`

- **Mục đích.** Dựng.
- **Input/Output (tự động dò).** Vào: `title`, `current_time`, `on_select`, `min_time`, `min_exclusive`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Parse giờ hiện tại.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Giờ lệch lưới được kẹp.
- **Gọi tới trong repo (tự động dò theo tên).** `_clamp_to_valid`, `add_widget`, `_attach_wheel_highlight`, `_WheelColumn`, `_hour_has_valid_minute`, `_is_slot_disabled`, `_choose`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:329](../../../sourceCode/FE/event_modals.py#L329)

<a id="sourcecode-fe-event_modals-py-time30mpickermodal-_is_slot_disabled"></a>
<!-- def: sourceCode/FE/event_modals.py::Time30mPickerModal._is_slot_disabled -->
### `Time30mPickerModal._is_slot_disabled`

`def _is_slot_disabled(self, h, m)`

- **Mục đích.** Giờ có bị cấm.
- **Input/Output (tự động dò).** Vào: `h`, `m`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** So chuỗi với `min_time` (bao gồm hay loại trừ).
- **Kiến thức cần học.** So chuỗi HH:MM có đệm 0.
- **Lỗi thường gặp.** Không đệm 0 thì so sai.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:405](../../../sourceCode/FE/event_modals.py#L405)

<a id="sourcecode-fe-event_modals-py-time30mpickermodal-_hour_has_valid_minute"></a>
<!-- def: sourceCode/FE/event_modals.py::Time30mPickerModal._hour_has_valid_minute -->
### `Time30mPickerModal._hour_has_valid_minute`

`def _hour_has_valid_minute(self, h)`

- **Mục đích.** Giờ còn phút hợp lệ.
- **Input/Output (tự động dò).** Vào: `h`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** `any`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_is_slot_disabled`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:411](../../../sourceCode/FE/event_modals.py#L411)

<a id="sourcecode-fe-event_modals-py-time30mpickermodal-_clamp_to_valid"></a>
<!-- def: sourceCode/FE/event_modals.py::Time30mPickerModal._clamp_to_valid -->
### `Time30mPickerModal._clamp_to_valid`

`def _clamp_to_valid(self)`

- **Mục đích.** Đẩy lựa chọn về hợp lệ.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Tìm giờ/phút kế.
- **Kiến thức cần học.** Constraint.
- **Lỗi thường gặp.** Không còn giờ hợp lệ.
- **Gọi tới trong repo (tự động dò theo tên).** `_is_slot_disabled`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:414](../../../sourceCode/FE/event_modals.py#L414)

<a id="sourcecode-fe-event_modals-py-time30mpickermodal-_on_hour_change"></a>
<!-- def: sourceCode/FE/event_modals.py::Time30mPickerModal._on_hour_change -->
### `Time30mPickerModal._on_hour_change`

`def _on_hour_change(self, _, item)`

- **Mục đích.** Đổi giờ.
- **Input/Output (tự động dò).** Vào: `_`, `item`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Kẹp và đồng bộ cột phút.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_clamp_to_valid`, `scroll_to_index`, `refresh_styles`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:423](../../../sourceCode/FE/event_modals.py#L423)

<a id="sourcecode-fe-event_modals-py-time30mpickermodal-_on_min_change"></a>
<!-- def: sourceCode/FE/event_modals.py::Time30mPickerModal._on_min_change -->
### `Time30mPickerModal._on_min_change`

`def _on_min_change(self, _, item)`

- **Mục đích.** Đổi phút.
- **Input/Output (tự động dò).** Vào: `_`, `item`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Kẹp, cập nhật nhãn.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_clamp_to_valid`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:430](../../../sourceCode/FE/event_modals.py#L430)

<a id="sourcecode-fe-event_modals-py-time30mpickermodal-_choose"></a>
<!-- def: sourceCode/FE/event_modals.py::Time30mPickerModal._choose -->
### `Time30mPickerModal._choose`

`def _choose(self)`

- **Mục đích.** Trả "HH:MM".
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Callback.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:435](../../../sourceCode/FE/event_modals.py#L435)

<a id="sourcecode-fe-event_modals-py-datepickermodal"></a>
<!-- def: sourceCode/FE/event_modals.py::DatePickerModal -->
### `DatePickerModal`

`class DatePickerModal(ModalView)`

- **Mục đích.** Chọn ngày (ngày|tháng|năm) từ `min_date`.
- **Input/Output (tự động dò).** Trường: `_MONTHS`. Method: `__init__`, `_days_in_month`, `_is_month_disabled`, `_is_day_disabled`, `_clamp_date`, `_sync_after_ym`, `_on_year_change`, `_on_month_change`, `_on_day_change`, `_choose`.
- **Luồng xử lý.** Ba wheel.
- **Kiến thức cần học.** Ràng buộc phụ thuộc giữa cột.
- **Lỗi thường gặp.** `days_ahead` giới hạn năm.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:445](../../../sourceCode/FE/event_modals.py#L445)

<a id="sourcecode-fe-event_modals-py-datepickermodal-__init__"></a>
<!-- def: sourceCode/FE/event_modals.py::DatePickerModal.__init__ -->
### `DatePickerModal.__init__`

`def __init__(self, title='Select Date', current_date=None, min_date=None, days_ahead=365, on_select=None, **kwargs)`

- **Mục đích.** Dựng.
- **Input/Output (tự động dò).** Vào: `title`, `current_date`, `min_date`, `days_ahead`, `on_select`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Mặc định hôm nay giờ VN.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`, `_attach_wheel_highlight`, `_days_in_month`, `_WheelColumn`, `_is_day_disabled`, `_is_month_disabled`, `_choose`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:453](../../../sourceCode/FE/event_modals.py#L453)

<a id="sourcecode-fe-event_modals-py-datepickermodal-_days_in_month"></a>
<!-- def: sourceCode/FE/event_modals.py::DatePickerModal._days_in_month -->
### `DatePickerModal._days_in_month`

`def _days_in_month(y, m)`

- **Mục đích.** Số ngày của tháng.
- **Input/Output (tự động dò).** Vào: `y`, `m`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Ngày đầu tháng sau trừ 1.
- **Kiến thức cần học.** Năm nhuận.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:546](../../../sourceCode/FE/event_modals.py#L546)

<a id="sourcecode-fe-event_modals-py-datepickermodal-_is_month_disabled"></a>
<!-- def: sourceCode/FE/event_modals.py::DatePickerModal._is_month_disabled -->
### `DatePickerModal._is_month_disabled`

`def _is_month_disabled(self, y, m)`

- **Mục đích.** Tháng trước min.
- **Input/Output (tự động dò).** Vào: `y`, `m`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** So năm/tháng.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:551](../../../sourceCode/FE/event_modals.py#L551)

<a id="sourcecode-fe-event_modals-py-datepickermodal-_is_day_disabled"></a>
<!-- def: sourceCode/FE/event_modals.py::DatePickerModal._is_day_disabled -->
### `DatePickerModal._is_day_disabled`

`def _is_day_disabled(self, y, m, d)`

- **Mục đích.** Ngày trước min.
- **Input/Output (tự động dò).** Vào: `y`, `m`, `d`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** So.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:554](../../../sourceCode/FE/event_modals.py#L554)

<a id="sourcecode-fe-event_modals-py-datepickermodal-_clamp_date"></a>
<!-- def: sourceCode/FE/event_modals.py::DatePickerModal._clamp_date -->
### `DatePickerModal._clamp_date`

`def _clamp_date(self)`

- **Mục đích.** Giữ ngày hợp lệ.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Kẹp tháng, ngày.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** 31 sang tháng 30 ngày.
- **Gọi tới trong repo (tự động dò theo tên).** `_is_month_disabled`, `_days_in_month`, `_is_day_disabled`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:557](../../../sourceCode/FE/event_modals.py#L557)

<a id="sourcecode-fe-event_modals-py-datepickermodal-_sync_after_ym"></a>
<!-- def: sourceCode/FE/event_modals.py::DatePickerModal._sync_after_ym -->
### `DatePickerModal._sync_after_ym`

`def _sync_after_ym(self)`

- **Mục đích.** Dựng lại cột ngày.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Sau đổi tháng/năm.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_clamp_date`, `_days_in_month`, `set_items`, `scroll_to_index`, `refresh_styles`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:566](../../../sourceCode/FE/event_modals.py#L566)

<a id="sourcecode-fe-event_modals-py-datepickermodal-_on_year_change"></a>
<!-- def: sourceCode/FE/event_modals.py::DatePickerModal._on_year_change -->
### `DatePickerModal._on_year_change`

`def _on_year_change(self, _, item)`

- **Mục đích.** Đổi năm.
- **Input/Output (tự động dò).** Vào: `_`, `item`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Đồng bộ.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_sync_after_ym`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:575](../../../sourceCode/FE/event_modals.py#L575)

<a id="sourcecode-fe-event_modals-py-datepickermodal-_on_month_change"></a>
<!-- def: sourceCode/FE/event_modals.py::DatePickerModal._on_month_change -->
### `DatePickerModal._on_month_change`

`def _on_month_change(self, _, item)`

- **Mục đích.** Đổi tháng.
- **Input/Output (tự động dò).** Vào: `_`, `item`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Đồng bộ.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_sync_after_ym`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:579](../../../sourceCode/FE/event_modals.py#L579)

<a id="sourcecode-fe-event_modals-py-datepickermodal-_on_day_change"></a>
<!-- def: sourceCode/FE/event_modals.py::DatePickerModal._on_day_change -->
### `DatePickerModal._on_day_change`

`def _on_day_change(self, _, item)`

- **Mục đích.** Đổi ngày.
- **Input/Output (tự động dò).** Vào: `_`, `item`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Kẹp, nhãn.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_clamp_date`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:583](../../../sourceCode/FE/event_modals.py#L583)

<a id="sourcecode-fe-event_modals-py-datepickermodal-_choose"></a>
<!-- def: sourceCode/FE/event_modals.py::DatePickerModal._choose -->
### `DatePickerModal._choose`

`def _choose(self)`

- **Mục đích.** Trả ISO date.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Callback.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:588](../../../sourceCode/FE/event_modals.py#L588)

<a id="sourcecode-fe-event_modals-py-prioritypickermodal"></a>
<!-- def: sourceCode/FE/event_modals.py::PriorityPickerModal -->
### `PriorityPickerModal`

`class PriorityPickerModal(ModalView)`

- **Mục đích.** Chọn ưu tiên 1/2/3 hoặc tự động.
- **Input/Output (tự động dò).** Method: `__init__`, `_pick`.
- **Luồng xử lý.** Nút.
- **Kiến thức cần học.** `None` nghĩa để server suy.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:594](../../../sourceCode/FE/event_modals.py#L594)

<a id="sourcecode-fe-event_modals-py-prioritypickermodal-__init__"></a>
<!-- def: sourceCode/FE/event_modals.py::PriorityPickerModal.__init__ -->
### `PriorityPickerModal.__init__`

`def __init__(self, current_priority=3, allow_auto=False, on_select=None, **kwargs)`

- **Mục đích.** Dựng.
- **Input/Output (tự động dò).** Vào: `current_priority`, `allow_auto`, `on_select`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** `allow_auto`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`, `_pick`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:597](../../../sourceCode/FE/event_modals.py#L597)

<a id="sourcecode-fe-event_modals-py-prioritypickermodal-_pick"></a>
<!-- def: sourceCode/FE/event_modals.py::PriorityPickerModal._pick -->
### `PriorityPickerModal._pick`

`def _pick(self, val)`

- **Mục đích.** Trả giá trị.
- **Input/Output (tự động dò).** Vào: `val`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Callback, đóng.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:655](../../../sourceCode/FE/event_modals.py#L655)

<a id="sourcecode-fe-event_modals-py-offsetpickermodal"></a>
<!-- def: sourceCode/FE/event_modals.py::OffsetPickerModal -->
### `OffsetPickerModal`

`class OffsetPickerModal(ModalView)`

- **Mục đích.** Chọn thời gian báo trước (0..10080 phút).
- **Input/Output (tự động dò).** Method: `__init__`, `_choose`.
- **Luồng xử lý.** Lưới mốc.
- **Kiến thức cần học.** Khớp giới hạn BE.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:664](../../../sourceCode/FE/event_modals.py#L664)

<a id="sourcecode-fe-event_modals-py-offsetpickermodal-__init__"></a>
<!-- def: sourceCode/FE/event_modals.py::OffsetPickerModal.__init__ -->
### `OffsetPickerModal.__init__`

`def __init__(self, current_offset='00:30', on_select=None, **kwargs)`

- **Mục đích.** Dựng.
- **Input/Output (tự động dò).** Vào: `current_offset`, `on_select`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Danh sách mốc.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`, `_choose`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:669](../../../sourceCode/FE/event_modals.py#L669)

<a id="sourcecode-fe-event_modals-py-offsetpickermodal-_choose"></a>
<!-- def: sourceCode/FE/event_modals.py::OffsetPickerModal._choose -->
### `OffsetPickerModal._choose`

`def _choose(self, time_str, minutes)`

- **Mục đích.** Trả `(chuỗi, phút)`.
- **Input/Output (tự động dò).** Vào: `time_str`, `minutes`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Callback.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:738](../../../sourceCode/FE/event_modals.py#L738)

<a id="sourcecode-fe-event_modals-py-editeventtimemodal"></a>
<!-- def: sourceCode/FE/event_modals.py::EditEventTimeModal -->
### `EditEventTimeModal`

`class EditEventTimeModal(ModalView)`

- **Mục đích.** Sửa đầy đủ một sự kiện.
- **Input/Output (tự động dò).** Method: `__init__`, `open_date_picker`, `open_priority_picker`, `_on_priority_selected`, `open_deadline_picker`, `_on_deadline_selected`, `_set_conflict_text`, `open_start_picker`, `open_end_picker`, `confirm_save`.
- **Luồng xử lý.** Hỗ trợ DEADLINE và CLASS/EXAM (`allow_hard_edit`).
- **Kiến thức cần học.** Optimistic update.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:744](../../../sourceCode/FE/event_modals.py#L744)

<a id="sourcecode-fe-event_modals-py-editeventtimemodal-__init__"></a>
<!-- def: sourceCode/FE/event_modals.py::EditEventTimeModal.__init__ -->
### `EditEventTimeModal.__init__`

`def __init__(self, event, on_saved=None, offset_minutes=None, **kwargs)`

- **Mục đích.** Dựng form từ event.
- **Input/Output (tự động dò).** Vào: `event`, `on_saved`, `offset_minutes`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Lưu giá trị gốc để so thay đổi.
- **Kiến thức cần học.** Dirty tracking.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`, `ClickableTextField`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:749](../../../sourceCode/FE/event_modals.py#L749)

<a id="sourcecode-fe-event_modals-py-editeventtimemodal-open_date_picker"></a>
<!-- def: sourceCode/FE/event_modals.py::EditEventTimeModal.open_date_picker -->
### `EditEventTimeModal.open_date_picker`

`def open_date_picker(self)`

- **Mục đích.** Chọn ngày.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Mở picker.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_set_conflict_text`, `DatePickerModal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:936](../../../sourceCode/FE/event_modals.py#L936)

<a id="sourcecode-fe-event_modals-py-editeventtimemodal-open_priority_picker"></a>
<!-- def: sourceCode/FE/event_modals.py::EditEventTimeModal.open_priority_picker -->
### `EditEventTimeModal.open_priority_picker`

`def open_priority_picker(self)`

- **Mục đích.** Chọn ưu tiên.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Picker.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_set_conflict_text`, `PriorityPickerModal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:946](../../../sourceCode/FE/event_modals.py#L946)

<a id="sourcecode-fe-event_modals-py-editeventtimemodal-_on_priority_selected"></a>
<!-- def: sourceCode/FE/event_modals.py::EditEventTimeModal._on_priority_selected -->
### `EditEventTimeModal._on_priority_selected`

`def _on_priority_selected(self, val)`

- **Mục đích.** Lưu ưu tiên.
- **Input/Output (tự động dò).** Vào: `val`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Nhãn.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:954](../../../sourceCode/FE/event_modals.py#L954)

<a id="sourcecode-fe-event_modals-py-editeventtimemodal-open_deadline_picker"></a>
<!-- def: sourceCode/FE/event_modals.py::EditEventTimeModal.open_deadline_picker -->
### `EditEventTimeModal.open_deadline_picker`

`def open_deadline_picker(self)`

- **Mục đích.** Chọn giờ deadline.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Picker.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `Time30mPickerModal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:958](../../../sourceCode/FE/event_modals.py#L958)

<a id="sourcecode-fe-event_modals-py-editeventtimemodal-_on_deadline_selected"></a>
<!-- def: sourceCode/FE/event_modals.py::EditEventTimeModal._on_deadline_selected -->
### `EditEventTimeModal._on_deadline_selected`

`def _on_deadline_selected(self, t)`

- **Mục đích.** Đặt start=end.
- **Input/Output (tự động dò).** Vào: `t`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Bất biến deadline.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:965](../../../sourceCode/FE/event_modals.py#L965)

<a id="sourcecode-fe-event_modals-py-editeventtimemodal-_set_conflict_text"></a>
<!-- def: sourceCode/FE/event_modals.py::EditEventTimeModal._set_conflict_text -->
### `EditEventTimeModal._set_conflict_text`

`def _set_conflict_text(self, msg, is_error=True)`

- **Mục đích.** Hiện thông báo.
- **Input/Output (tự động dò).** Vào: `msg`, `is_error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Màu theo lỗi.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:970](../../../sourceCode/FE/event_modals.py#L970)

<a id="sourcecode-fe-event_modals-py-editeventtimemodal-open_start_picker"></a>
<!-- def: sourceCode/FE/event_modals.py::EditEventTimeModal.open_start_picker -->
### `EditEventTimeModal.open_start_picker`

`def open_start_picker(self)`

- **Mục đích.** Giờ bắt đầu.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Picker.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_set_conflict_text`, `Time30mPickerModal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:980](../../../sourceCode/FE/event_modals.py#L980)

<a id="sourcecode-fe-event_modals-py-editeventtimemodal-open_end_picker"></a>
<!-- def: sourceCode/FE/event_modals.py::EditEventTimeModal.open_end_picker -->
### `EditEventTimeModal.open_end_picker`

`def open_end_picker(self)`

- **Mục đích.** Giờ kết thúc.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** `min_time` = start.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_set_conflict_text`, `Time30mPickerModal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:988](../../../sourceCode/FE/event_modals.py#L988)

<a id="sourcecode-fe-event_modals-py-editeventtimemodal-confirm_save"></a>
<!-- def: sourceCode/FE/event_modals.py::EditEventTimeModal.confirm_save -->
### `EditEventTimeModal.confirm_save`

`def confirm_save(self, instance)`

- **Mục đích.** Lưu thay đổi.
- **Input/Output (tự động dò).** Vào: `instance`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Kiểm tiêu đề/giờ; kiểm trùng cục bộ; chụp snapshot; sửa lạc quan store; đặt lại báo; PATCH; lỗi thì rollback. Chưa đăng nhập thì chỉ cục bộ.
- **Kiến thức cần học.** Optimistic UI, compensating action.
- **Lỗi thường gặp.** So event cục bộ theo tiêu đề+giờ khi thiếu id có thể khớp nhầm.
- **Gọi tới trong repo (tự động dò theo tên).** `_set_conflict_text`, `check_event_conflict`, `set_events`, `_parse_vn`, `schedule`, `_rearm_local`, `cancel`, `refresh`, `format_api_error`, `_rollback_local`, `patch_event`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:998](../../../sourceCode/FE/event_modals.py#L998)

<a id="sourcecode-fe-event_modals-py-editeventtimemodal-confirm_save-_parse_vn"></a>
<!-- def: sourceCode/FE/event_modals.py::EditEventTimeModal.confirm_save._parse_vn -->
### `EditEventTimeModal.confirm_save._parse_vn`

`def _parse_vn(iso_str)`

- **Mục đích.** ISO ra giờ VN.
- **Input/Output (tự động dò).** Vào: `iso_str`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Xử lý `Z`, naive.
- **Kiến thức cần học.** Timezone.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1079](../../../sourceCode/FE/event_modals.py#L1079)

<a id="sourcecode-fe-event_modals-py-editeventtimemodal-confirm_save-_rearm_local"></a>
<!-- def: sourceCode/FE/event_modals.py::EditEventTimeModal.confirm_save._rearm_local -->
### `EditEventTimeModal.confirm_save._rearm_local`

`def _rearm_local(start_iso_val, start_hm)`

- **Mục đích.** Đặt lại báo cục bộ.
- **Input/Output (tự động dò).** Vào: `start_iso_val`, `start_hm`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Chỉ khi quan trọng.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Lỗi bị nuốt.
- **Gọi tới trong repo (tự động dò theo tên).** `_parse_vn`, `schedule`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1083](../../../sourceCode/FE/event_modals.py#L1083)

<a id="sourcecode-fe-event_modals-py-editeventtimemodal-confirm_save-_rollback_local"></a>
<!-- def: sourceCode/FE/event_modals.py::EditEventTimeModal.confirm_save._rollback_local -->
### `EditEventTimeModal.confirm_save._rollback_local`

`def _rollback_local()`

- **Mục đích.** Hoàn tác.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Khôi phục trường và báo.
- **Kiến thức cần học.** Rollback phía client.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `set_events`, `_parse_vn`, `_rearm_local`, `cancel`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1104](../../../sourceCode/FE/event_modals.py#L1104)

<a id="sourcecode-fe-event_modals-py-editeventtimemodal-confirm_save-on_patch_success"></a>
<!-- def: sourceCode/FE/event_modals.py::EditEventTimeModal.confirm_save.on_patch_success -->
### `EditEventTimeModal.confirm_save.on_patch_success`

`def on_patch_success(req, res)`

- **Mục đích.** Server nhận.
- **Input/Output (tự động dò).** Vào: `req`, `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Lấy giá trị server, refresh, đóng.
- **Kiến thức cần học.** Server authoritative.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `refresh`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1134](../../../sourceCode/FE/event_modals.py#L1134)

<a id="sourcecode-fe-event_modals-py-editeventtimemodal-confirm_save-on_patch_fail"></a>
<!-- def: sourceCode/FE/event_modals.py::EditEventTimeModal.confirm_save.on_patch_fail -->
### `EditEventTimeModal.confirm_save.on_patch_fail`

`def on_patch_fail(req, res)`

- **Mục đích.** Server từ chối.
- **Input/Output (tự động dò).** Vào: `req`, `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Rollback, báo.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** 409 trùng lịch.
- **Gọi tới trong repo (tự động dò theo tên).** `format_api_error`, `_rollback_local`, `_set_conflict_text`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1147](../../../sourceCode/FE/event_modals.py#L1147)

<a id="sourcecode-fe-event_modals-py-editeventtimemodal-confirm_save-on_patch_err"></a>
<!-- def: sourceCode/FE/event_modals.py::EditEventTimeModal.confirm_save.on_patch_err -->
### `EditEventTimeModal.confirm_save.on_patch_err`

`def on_patch_err(req, err)`

- **Mục đích.** Lỗi mạng.
- **Input/Output (tự động dò).** Vào: `req`, `err`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Rollback.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Server có thể đã ghi.
- **Gọi tới trong repo (tự động dò theo tên).** `_rollback_local`, `_set_conflict_text`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1152](../../../sourceCode/FE/event_modals.py#L1152)

<a id="sourcecode-fe-event_modals-py-addeventmodal"></a>
<!-- def: sourceCode/FE/event_modals.py::AddEventModal -->
### `AddEventModal`

`class AddEventModal(ModalView)`

- **Mục đích.** Thêm sự kiện thủ công.
- **Input/Output (tự động dò).** Method: `__init__`, `open_date_picker`, `open_priority_picker`, `_on_priority_selected`, `open_kind_picker`, `set_kind`, `open_start_picker`, `_on_start_selected`, `open_end_picker`, `save_event`, `_on_committed`, `_save_local_event`, `_set_error`.
- **Luồng xử lý.** Form 5 loại.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1184](../../../sourceCode/FE/event_modals.py#L1184)

<a id="sourcecode-fe-event_modals-py-addeventmodal-__init__"></a>
<!-- def: sourceCode/FE/event_modals.py::AddEventModal.__init__ -->
### `AddEventModal.__init__`

`def __init__(self, **kwargs)`

- **Mục đích.** Dựng form.
- **Input/Output (tự động dò).** Vào: `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Mặc định ngày giờ.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`, `ClickableTextField`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1185](../../../sourceCode/FE/event_modals.py#L1185)

<a id="sourcecode-fe-event_modals-py-addeventmodal-open_date_picker"></a>
<!-- def: sourceCode/FE/event_modals.py::AddEventModal.open_date_picker -->
### `AddEventModal.open_date_picker`

`def open_date_picker(self)`

- **Mục đích.** Chọn ngày.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Picker.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `DatePickerModal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1354](../../../sourceCode/FE/event_modals.py#L1354)

<a id="sourcecode-fe-event_modals-py-addeventmodal-open_priority_picker"></a>
<!-- def: sourceCode/FE/event_modals.py::AddEventModal.open_priority_picker -->
### `AddEventModal.open_priority_picker`

`def open_priority_picker(self)`

- **Mục đích.** Chọn ưu tiên.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Picker.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `PriorityPickerModal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1363](../../../sourceCode/FE/event_modals.py#L1363)

<a id="sourcecode-fe-event_modals-py-addeventmodal-_on_priority_selected"></a>
<!-- def: sourceCode/FE/event_modals.py::AddEventModal._on_priority_selected -->
### `AddEventModal._on_priority_selected`

`def _on_priority_selected(self, val)`

- **Mục đích.** Lưu.
- **Input/Output (tự động dò).** Vào: `val`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Nhãn.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1370](../../../sourceCode/FE/event_modals.py#L1370)

<a id="sourcecode-fe-event_modals-py-addeventmodal-open_kind_picker"></a>
<!-- def: sourceCode/FE/event_modals.py::AddEventModal.open_kind_picker -->
### `AddEventModal.open_kind_picker`

`def open_kind_picker(self)`

- **Mục đích.** Chọn loại.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Picker.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `KindPickerModal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1374](../../../sourceCode/FE/event_modals.py#L1374)

<a id="sourcecode-fe-event_modals-py-addeventmodal-set_kind"></a>
<!-- def: sourceCode/FE/event_modals.py::AddEventModal.set_kind -->
### `AddEventModal.set_kind`

`def set_kind(self, display_name, kind_val)`

- **Mục đích.** Áp loại.
- **Input/Output (tự động dò).** Vào: `display_name`, `kind_val`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Ưu tiên và `is_hard` mặc định; khóa ô end cho deadline.
- **Kiến thức cần học.** Default theo kind.
- **Lỗi thường gặp.** Phải khớp mặc định ở server.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1381](../../../sourceCode/FE/event_modals.py#L1381)

<a id="sourcecode-fe-event_modals-py-addeventmodal-open_start_picker"></a>
<!-- def: sourceCode/FE/event_modals.py::AddEventModal.open_start_picker -->
### `AddEventModal.open_start_picker`

`def open_start_picker(self)`

- **Mục đích.** Giờ bắt đầu/hạn.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Picker.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `Time30mPickerModal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1397](../../../sourceCode/FE/event_modals.py#L1397)

<a id="sourcecode-fe-event_modals-py-addeventmodal-_on_start_selected"></a>
<!-- def: sourceCode/FE/event_modals.py::AddEventModal._on_start_selected -->
### `AddEventModal._on_start_selected`

`def _on_start_selected(self, t)`

- **Mục đích.** Lưu giờ.
- **Input/Output (tự động dò).** Vào: `t`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Deadline thì copy sang end.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1406](../../../sourceCode/FE/event_modals.py#L1406)

<a id="sourcecode-fe-event_modals-py-addeventmodal-open_end_picker"></a>
<!-- def: sourceCode/FE/event_modals.py::AddEventModal.open_end_picker -->
### `AddEventModal.open_end_picker`

`def open_end_picker(self)`

- **Mục đích.** Giờ kết thúc.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Bỏ qua với deadline.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `Time30mPickerModal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1411](../../../sourceCode/FE/event_modals.py#L1411)

<a id="sourcecode-fe-event_modals-py-addeventmodal-save_event"></a>
<!-- def: sourceCode/FE/event_modals.py::AddEventModal.save_event -->
### `AddEventModal.save_event`

`def save_event(self, instance)`

- **Mục đích.** Kiểm và lưu.
- **Input/Output (tự động dò).** Vào: `instance`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Parse; thời lượng dương; kiểm trùng; gửi server hoặc lưu cục bộ.
- **Kiến thức cần học.** Client validation.
- **Lỗi thường gặp.** Client không gửi `allow_conflict`; 409 chỉ hiện lỗi.
- **Gọi tới trong repo (tự động dò theo tên).** `_set_error`, `check_event_conflict`, `format_api_error`, `create_event`, `_on_committed`, `_save_local_event`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1423](../../../sourceCode/FE/event_modals.py#L1423)

<a id="sourcecode-fe-event_modals-py-addeventmodal-save_event-on_create_fail"></a>
<!-- def: sourceCode/FE/event_modals.py::AddEventModal.save_event.on_create_fail -->
### `AddEventModal.save_event.on_create_fail`

`def on_create_fail(req, res)`

- **Mục đích.** Lỗi server.
- **Input/Output (tự động dò).** Vào: `req`, `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Hiện.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_set_error`, `format_api_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1481](../../../sourceCode/FE/event_modals.py#L1481)

<a id="sourcecode-fe-event_modals-py-addeventmodal-save_event-on_create_err"></a>
<!-- def: sourceCode/FE/event_modals.py::AddEventModal.save_event.on_create_err -->
### `AddEventModal.save_event.on_create_err`

`def on_create_err(req, err)`

- **Mục đích.** Lỗi mạng.
- **Input/Output (tự động dò).** Vào: `req`, `err`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Hiện.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Bấm lại có thể tạo trùng nếu lần trước đã ghi.
- **Gọi tới trong repo (tự động dò theo tên).** `_set_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1484](../../../sourceCode/FE/event_modals.py#L1484)

<a id="sourcecode-fe-event_modals-py-addeventmodal-_on_committed"></a>
<!-- def: sourceCode/FE/event_modals.py::AddEventModal._on_committed -->
### `AddEventModal._on_committed`

`def _on_committed(self, res, title, is_imp, date_str, start_str, room='')`

- **Mục đích.** Sau khi server tạo.
- **Input/Output (tự động dò).** Vào: `res`, `title`, `is_imp`, `date_str`, `start_str`, `room`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Nếu quan trọng đặt báo 30 phút và audit; refresh.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `schedule`, `audit_reminder`, `refresh`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1503](../../../sourceCode/FE/event_modals.py#L1503)

<a id="sourcecode-fe-event_modals-py-addeventmodal-_save_local_event"></a>
<!-- def: sourceCode/FE/event_modals.py::AddEventModal._save_local_event -->
### `AddEventModal._save_local_event`

`def _save_local_event(self, title, room, date_str, start_str, end_str, is_imp, duration, priority=3, is_hard=None)`

- **Mục đích.** Lưu demo/offline.
- **Input/Output (tự động dò).** Vào: `title`, `room`, `date_str`, `start_str`, `end_str`, `is_imp`, `duration`, `priority`, `is_hard`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** id từ timestamp; thêm vào store.
- **Kiến thức cần học.** Local-only data.
- **Lỗi thường gặp.** Mất khi refresh từ server; không đồng bộ sau.
- **Gọi tới trong repo (tự động dò theo tên).** `set_events`, `schedule`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1533](../../../sourceCode/FE/event_modals.py#L1533)

<a id="sourcecode-fe-event_modals-py-addeventmodal-_set_error"></a>
<!-- def: sourceCode/FE/event_modals.py::AddEventModal._set_error -->
### `AddEventModal._set_error`

`def _set_error(self, message)`

- **Mục đích.** Lỗi form.
- **Input/Output (tự động dò).** Vào: `message`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Nhãn.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1560](../../../sourceCode/FE/event_modals.py#L1560)

<a id="sourcecode-fe-event_modals-py-importstep1modal"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep1Modal -->
### `ImportStep1Modal`

`class ImportStep1Modal(ModalView)`

- **Mục đích.** Bước 1 import.
- **Input/Output (tự động dò).** Method: `__init__`, `_update_middle_border`, `open_file_manager`, `_open_android_saf_picker`, `_on_saf_result`, `_copy_uri_and_select`, `_on_plyer_file_selected`, `_on_android_file_selected`, `select_path`, `exit_manager`, `_set_loading`, `analyze_data`, `on_parse_success`, `on_parse_failure`, `on_parse_error`.
- **Luồng xử lý.** Chọn file và phân tích.
- **Kiến thức cần học.** File picking đa nền tảng.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1569](../../../sourceCode/FE/event_modals.py#L1569)

<a id="sourcecode-fe-event_modals-py-importstep1modal-__init__"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep1Modal.__init__ -->
### `ImportStep1Modal.__init__`

`def __init__(self, **kwargs)`

- **Mục đích.** Dựng.
- **Input/Output (tự động dò).** Vào: `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Layout PC/mobile, ngày mặc định.
- **Kiến thức cần học.** Responsive.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1581](../../../sourceCode/FE/event_modals.py#L1581)

<a id="sourcecode-fe-event_modals-py-importstep1modal-_update_middle_border"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep1Modal._update_middle_border -->
### `ImportStep1Modal._update_middle_border`

`def _update_middle_border(self, instance, value)`

- **Mục đích.** Viền.
- **Input/Output (tự động dò).** Vào: `instance`, `value`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** pos/size.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1762](../../../sourceCode/FE/event_modals.py#L1762)

<a id="sourcecode-fe-event_modals-py-importstep1modal-open_file_manager"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep1Modal.open_file_manager -->
### `ImportStep1Modal.open_file_manager`

`def open_file_manager(self, instance)`

- **Mục đích.** Mở trình chọn file.
- **Input/Output (tự động dò).** Vào: `instance`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Android: SAF; desktop: file manager.
- **Kiến thức cần học.** Phân nhánh nền tảng.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_open_android_saf_picker`, `exists`, `show`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1770](../../../sourceCode/FE/event_modals.py#L1770)

<a id="sourcecode-fe-event_modals-py-importstep1modal-_open_android_saf_picker"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep1Modal._open_android_saf_picker -->
### `ImportStep1Modal._open_android_saf_picker`

`def _open_android_saf_picker(self)`

- **Mục đích.** Intent `ACTION_OPEN_DOCUMENT` qua jnius.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Bind `on_activity_result`.
- **Kiến thức cần học.** SAF, MIME types.
- **Lỗi thường gặp.** Fallback plyer; chưa thử thiết bị.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1785](../../../sourceCode/FE/event_modals.py#L1785)

<a id="sourcecode-fe-event_modals-py-importstep1modal-_on_saf_result"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep1Modal._on_saf_result -->
### `ImportStep1Modal._on_saf_result`

`def _on_saf_result(self, requestCode, resultCode, data)`

- **Mục đích.** Nhận kết quả.
- **Input/Output (tự động dò).** Vào: `requestCode`, `resultCode`, `data`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Kiểm request/result code, unbind.
- **Kiến thức cần học.** Android activity result.
- **Lỗi thường gặp.** Không unbind gây gọi lặp.
- **Gọi tới trong repo (tự động dò theo tên).** `_copy_uri_and_select`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1830](../../../sourceCode/FE/event_modals.py#L1830)

<a id="sourcecode-fe-event_modals-py-importstep1modal-_copy_uri_and_select"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep1Modal._copy_uri_and_select -->
### `ImportStep1Modal._copy_uri_and_select`

`def _copy_uri_and_select(self, uri)`

- **Mục đích.** Copy content URI ra file tạm.
- **Input/Output (tự động dò).** Vào: `uri`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** ContentResolver đọc stream, ghi vào private dir.
- **Kiến thức cần học.** Content URI không phải đường dẫn file.
- **Lỗi thường gặp.** Đọc cả file vào RAM; tên file lấy từ provider được nối thẳng vào đường dẫn (nên lọc bằng `basename`); chưa thử trên thiết bị thật.
- **Gọi tới trong repo (tự động dò theo tên).** `select_path`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1846](../../../sourceCode/FE/event_modals.py#L1846)

<a id="sourcecode-fe-event_modals-py-importstep1modal-_on_plyer_file_selected"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep1Modal._on_plyer_file_selected -->
### `ImportStep1Modal._on_plyer_file_selected`

`def _on_plyer_file_selected(self, selection)`

- **Mục đích.** Callback plyer.
- **Input/Output (tự động dò).** Vào: `selection`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Về main thread.
- **Kiến thức cần học.** Thread safety.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `select_path`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1895](../../../sourceCode/FE/event_modals.py#L1895)

<a id="sourcecode-fe-event_modals-py-importstep1modal-_on_android_file_selected"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep1Modal._on_android_file_selected -->
### `ImportStep1Modal._on_android_file_selected`

`def _on_android_file_selected(self, selection)`

- **Mục đích.** Callback danh sách.
- **Input/Output (tự động dò).** Vào: `selection`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Lấy đầu tiên.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `select_path`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1900](../../../sourceCode/FE/event_modals.py#L1900)

<a id="sourcecode-fe-event_modals-py-importstep1modal-select_path"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep1Modal.select_path -->
### `ImportStep1Modal.select_path`

`def select_path(self, path: str)`

- **Mục đích.** Ghi nhận file.
- **Input/Output (tự động dò).** Vào: `path` (`str`). Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Bỏ thư mục; hiện tên.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `exit_manager`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1909](../../../sourceCode/FE/event_modals.py#L1909)

<a id="sourcecode-fe-event_modals-py-importstep1modal-exit_manager"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep1Modal.exit_manager -->
### `ImportStep1Modal.exit_manager`

`def exit_manager(self, *args)`

- **Mục đích.** Đóng file manager.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** `close`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1924](../../../sourceCode/FE/event_modals.py#L1924)

<a id="sourcecode-fe-event_modals-py-importstep1modal-_set_loading"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep1Modal._set_loading -->
### `ImportStep1Modal._set_loading`

`def _set_loading(self, is_loading)`

- **Mục đích.** Spinner.
- **Input/Output (tự động dò).** Vào: `is_loading`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Bật/tắt.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1927](../../../sourceCode/FE/event_modals.py#L1927)

<a id="sourcecode-fe-event_modals-py-importstep1modal-analyze_data"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep1Modal.analyze_data -->
### `ImportStep1Modal.analyze_data`

`def analyze_data(self, instance)`

- **Mục đích.** Gửi file.
- **Input/Output (tự động dò).** Vào: `instance`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Kiểm tồn tại; `api.parse_preview`.
- **Kiến thức cần học.** Upload async.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_set_loading`, `upload_timetable_file`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1934](../../../sourceCode/FE/event_modals.py#L1934)

<a id="sourcecode-fe-event_modals-py-importstep1modal-on_parse_success"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep1Modal.on_parse_success -->
### `ImportStep1Modal.on_parse_success`

`def on_parse_success(self, req, result)`

- **Mục đích.** Sang bước 2.
- **Input/Output (tự động dò).** Vào: `req`, `result`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Mở `ImportStep2Modal`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_set_loading`, `ImportStep2Modal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1953](../../../sourceCode/FE/event_modals.py#L1953)

<a id="sourcecode-fe-event_modals-py-importstep1modal-on_parse_failure"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep1Modal.on_parse_failure -->
### `ImportStep1Modal.on_parse_failure`

`def on_parse_failure(self, req, res)`

- **Mục đích.** Lỗi parse.
- **Input/Output (tự động dò).** Vào: `req`, `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Lấy `detail` (chuỗi hoặc `message`); lỗi thiếu Tesseract/Pillow được đổi thành lời khuyên dùng CSV/TXT.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_set_loading`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1964](../../../sourceCode/FE/event_modals.py#L1964)

<a id="sourcecode-fe-event_modals-py-importstep1modal-on_parse_error"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep1Modal.on_parse_error -->
### `ImportStep1Modal.on_parse_error`

`def on_parse_error(self, req, err)`

- **Mục đích.** Lỗi mạng.
- **Input/Output (tự động dò).** Vào: `req`, `err`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Báo.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_set_loading`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1989](../../../sourceCode/FE/event_modals.py#L1989)

<a id="sourcecode-fe-event_modals-py-_normalize_input_date"></a>
<!-- def: sourceCode/FE/event_modals.py::_normalize_input_date -->
### `_normalize_input_date`

`def _normalize_input_date(raw_text)`

- **Mục đích.** Ngày người dùng gõ ra ISO.
- **Input/Output (tự động dò).** Vào: `raw_text`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** 3 định dạng.
- **Kiến thức cần học.** Day-first.
- **Lỗi thường gặp.** Sai trả lỗi/None.
- **Ném lỗi (tự động dò).** `ValueError(f"Invalid date '{cleaned}'. Use YYYY-MM-DD or DD/MM/YYYY.")`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:1997](../../../sourceCode/FE/event_modals.py#L1997)

<a id="sourcecode-fe-event_modals-py-missing_import_fields"></a>
<!-- def: sourceCode/FE/event_modals.py::missing_import_fields -->
### `missing_import_fields`

`def missing_import_fields(row)`

- **Mục đích.** Trường bắt buộc còn thiếu.
- **Input/Output (tự động dò).** Vào: `row`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** `weekday` chỉ bắt buộc với CLASS.
- **Kiến thức cần học.** Conditional required.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2018](../../../sourceCode/FE/event_modals.py#L2018)

<a id="sourcecode-fe-event_modals-py-_default_row_fields"></a>
<!-- def: sourceCode/FE/event_modals.py::_default_row_fields -->
### `_default_row_fields`

`def _default_row_fields(invalid_row)`

- **Mục đích.** Dict 9 cột từ prefill.
- **Input/Output (tự động dò).** Vào: `invalid_row`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Mặc định an toàn.
- **Kiến thức cần học.** Prefill.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2025](../../../sourceCode/FE/event_modals.py#L2025)

<a id="sourcecode-fe-event_modals-py-editimportrowmodal"></a>
<!-- def: sourceCode/FE/event_modals.py::EditImportRowModal -->
### `EditImportRowModal`

`class EditImportRowModal(ModalView)`

- **Mục đích.** Sửa một dòng lỗi.
- **Input/Output (tự động dò).** Method: `__init__`, `_save`.
- **Luồng xử lý.** Form 9 trường.
- **Kiến thức cần học.** Human-in-the-loop.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2042](../../../sourceCode/FE/event_modals.py#L2042)

<a id="sourcecode-fe-event_modals-py-editimportrowmodal-__init__"></a>
<!-- def: sourceCode/FE/event_modals.py::EditImportRowModal.__init__ -->
### `EditImportRowModal.__init__`

`def __init__(self, initial_data, on_save=None, **kwargs)`

- **Mục đích.** Dựng form.
- **Input/Output (tự động dò).** Vào: `initial_data`, `on_save`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Từ dữ liệu ban đầu.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`, `missing_import_fields`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2045](../../../sourceCode/FE/event_modals.py#L2045)

<a id="sourcecode-fe-event_modals-py-editimportrowmodal-_save"></a>
<!-- def: sourceCode/FE/event_modals.py::EditImportRowModal._save -->
### `EditImportRowModal._save`

`def _save(self, *args)`

- **Mục đích.** Kiểm và trả payload.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Chuẩn hóa ngày; dựng payload 9 trường; DEADLINE tự chép giờ và ngày còn thiếu; thiếu trường bắt buộc thì báo; gọi `on_save`.
- **Kiến thức cần học.** Client validation trước khi server kiểm lại.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_normalize_input_date`, `missing_import_fields`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2140](../../../sourceCode/FE/event_modals.py#L2140)

<a id="sourcecode-fe-event_modals-py-importstep2modal"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep2Modal -->
### `ImportStep2Modal`

`class ImportStep2Modal(ModalView)`

- **Mục đích.** Xem trước, sửa, bỏ dòng.
- **Input/Output (tự động dò).** Method: `__init__`, `_sync_status_height`, `_unresolved_count`, `_refresh_summary_and_button`, `_update_invalid_card_visual`, `_open_edit_modal`, `_on_row_edited`, `_toggle_skip_line`, `_apply_batch_dates`, `check_conflicts`, `on_resolve_success`, `on_resolve_failure`, `_run_conflict_check`, `on_check_success`, `on_commit_success`, `on_check_failure`, `on_check_error`.
- **Luồng xử lý.** Giữ `valid_rows`, `corrected_rows`, `skipped_lines`.
- **Kiến thức cần học.** Trạng thái duyệt dữ liệu.
- **Lỗi thường gặp.** Đóng modal là mất chỉnh sửa.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2183](../../../sourceCode/FE/event_modals.py#L2183)

<a id="sourcecode-fe-event_modals-py-importstep2modal-__init__"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep2Modal.__init__ -->
### `ImportStep2Modal.__init__`

`def __init__(self, preview_data, **kwargs)`

- **Mục đích.** Dựng danh sách và cảnh báo.
- **Input/Output (tự động dò).** Vào: `preview_data`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Thẻ cho từng dòng lỗi.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`, `_open_edit_modal`, `_toggle_skip_line`, `_refresh_summary_and_button`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2184](../../../sourceCode/FE/event_modals.py#L2184)

<a id="sourcecode-fe-event_modals-py-importstep2modal-__init__-_sync_btn_box_layout"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep2Modal.__init__._sync_btn_box_layout -->
### `ImportStep2Modal.__init__._sync_btn_box_layout`

`def _sync_btn_box_layout(inst, width)`

- **Mục đích.** Nút dọc khi hẹp.
- **Input/Output (tự động dò).** Vào: `inst`, `width`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** < 340dp.
- **Kiến thức cần học.** Responsive.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2468](../../../sourceCode/FE/event_modals.py#L2468)

<a id="sourcecode-fe-event_modals-py-importstep2modal-_sync_status_height"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep2Modal._sync_status_height -->
### `ImportStep2Modal._sync_status_height`

`def _sync_status_height(self, instance, value)`

- **Mục đích.** Thu gọn nhãn trống.
- **Input/Output (tự động dò).** Vào: `instance`, `value`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** height 0.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2487](../../../sourceCode/FE/event_modals.py#L2487)

<a id="sourcecode-fe-event_modals-py-importstep2modal-_unresolved_count"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep2Modal._unresolved_count -->
### `ImportStep2Modal._unresolved_count`

`def _unresolved_count(self)`

- **Mục đích.** Dòng lỗi chưa xử lý.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Không sửa và không bỏ.
- **Kiến thức cần học.** Gate.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2497](../../../sourceCode/FE/event_modals.py#L2497)

<a id="sourcecode-fe-event_modals-py-importstep2modal-_refresh_summary_and_button"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep2Modal._refresh_summary_and_button -->
### `ImportStep2Modal._refresh_summary_and_button`

`def _refresh_summary_and_button(self)`

- **Mục đích.** Cập nhật tóm tắt.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Số hợp lệ/sửa/bỏ.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_unresolved_count`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2505](../../../sourceCode/FE/event_modals.py#L2505)

<a id="sourcecode-fe-event_modals-py-importstep2modal-_update_invalid_card_visual"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep2Modal._update_invalid_card_visual -->
### `ImportStep2Modal._update_invalid_card_visual`

`def _update_invalid_card_visual(self, line_no)`

- **Mục đích.** Đổi trạng thái thẻ.
- **Input/Output (tự động dò).** Vào: `line_no`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Theo line.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2516](../../../sourceCode/FE/event_modals.py#L2516)

<a id="sourcecode-fe-event_modals-py-importstep2modal-_open_edit_modal"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep2Modal._open_edit_modal -->
### `ImportStep2Modal._open_edit_modal`

`def _open_edit_modal(self, invalid_row)`

- **Mục đích.** Mở sửa.
- **Input/Output (tự động dò).** Vào: `invalid_row`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Dữ liệu đã sửa hoặc prefill.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_default_row_fields`, `EditImportRowModal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2544](../../../sourceCode/FE/event_modals.py#L2544)

<a id="sourcecode-fe-event_modals-py-importstep2modal-_on_row_edited"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep2Modal._on_row_edited -->
### `ImportStep2Modal._on_row_edited`

`def _on_row_edited(self, payload)`

- **Mục đích.** Nhận sửa.
- **Input/Output (tự động dò).** Vào: `payload`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Bỏ cờ skip.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_update_invalid_card_visual`, `_refresh_summary_and_button`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2549](../../../sourceCode/FE/event_modals.py#L2549)

<a id="sourcecode-fe-event_modals-py-importstep2modal-_toggle_skip_line"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep2Modal._toggle_skip_line -->
### `ImportStep2Modal._toggle_skip_line`

`def _toggle_skip_line(self, line_no)`

- **Mục đích.** Bỏ/khôi phục.
- **Input/Output (tự động dò).** Vào: `line_no`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Set.
- **Kiến thức cần học.** Skip tường minh.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `remove`, `_update_invalid_card_visual`, `_refresh_summary_and_button`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2557](../../../sourceCode/FE/event_modals.py#L2557)

<a id="sourcecode-fe-event_modals-py-importstep2modal-_apply_batch_dates"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep2Modal._apply_batch_dates -->
### `ImportStep2Modal._apply_batch_dates`

`def _apply_batch_dates(self, *args)`

- **Mục đích.** Áp ngày đầu/cuối của kỳ cho các dòng lỗi vì thiếu ngày.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Chuẩn hóa hai ngày; chỉ sửa dòng `EMPTY_FIRST_DATE`/`EMPTY_LAST_DATE` chưa bị bỏ; khoảng nhiều ngày không áp cho dòng khác CLASS; báo số dòng đã áp/bỏ qua.
- **Kiến thức cần học.** Batch correction.
- **Lỗi thường gặp.** Ngày sai định dạng.
- **Gọi tới trong repo (tự động dò theo tên).** `_normalize_input_date`, `_default_row_fields`, `_update_invalid_card_visual`, `_refresh_summary_and_button`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2567](../../../sourceCode/FE/event_modals.py#L2567)

<a id="sourcecode-fe-event_modals-py-importstep2modal-check_conflicts"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep2Modal.check_conflicts -->
### `ImportStep2Modal.check_conflicts`

`def check_conflicts(self, instance)`

- **Mục đích.** Kiểm xung đột cho các dòng đã duyệt.
- **Input/Output (tự động dò).** Vào: `instance`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Chặn khi còn dòng lỗi chưa xử lý hoặc không có gì để lưu; có dòng sửa/bỏ thì gọi `resolve-preview` trước, nếu không thì kiểm xung đột luôn.
- **Kiến thức cần học.** Pipeline bước 2-3.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_unresolved_count`, `_refresh_summary_and_button`, `resolve_preview`, `_run_conflict_check`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2616](../../../sourceCode/FE/event_modals.py#L2616)

<a id="sourcecode-fe-event_modals-py-importstep2modal-on_resolve_success"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep2Modal.on_resolve_success -->
### `ImportStep2Modal.on_resolve_success`

`def on_resolve_success(self, req, result)`

- **Mục đích.** Có danh sách sạch.
- **Input/Output (tự động dò).** Vào: `req`, `result`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Rỗng và không thay thế thì dừng; gọi kiểm.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_refresh_summary_and_button`, `_run_conflict_check`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2650](../../../sourceCode/FE/event_modals.py#L2650)

<a id="sourcecode-fe-event_modals-py-importstep2modal-on_resolve_failure"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep2Modal.on_resolve_failure -->
### `ImportStep2Modal.on_resolve_failure`

`def on_resolve_failure(self, req, res)`

- **Mục đích.** Còn dòng lỗi.
- **Input/Output (tự động dò).** Vào: `req`, `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Hiện chi tiết.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_refresh_summary_and_button`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2660](../../../sourceCode/FE/event_modals.py#L2660)

<a id="sourcecode-fe-event_modals-py-importstep2modal-_run_conflict_check"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep2Modal._run_conflict_check -->
### `ImportStep2Modal._run_conflict_check`

`def _run_conflict_check(self, rows_to_check)`

- **Mục đích.** Gửi kiểm.
- **Input/Output (tự động dò).** Vào: `rows_to_check`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Kèm cờ replace.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `check_conflicts`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2673](../../../sourceCode/FE/event_modals.py#L2673)

<a id="sourcecode-fe-event_modals-py-importstep2modal-on_check_success"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep2Modal.on_check_success -->
### `ImportStep2Modal.on_check_success`

`def on_check_success(self, req, result)`

- **Mục đích.** Kết quả.
- **Input/Output (tự động dò).** Vào: `req`, `result`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Không có thẻ xung đột thì commit ngay `non_conflicting_rows`; có thì đóng và mở `ImportStep3Modal`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `commit_import`, `ImportStep3Modal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2684](../../../sourceCode/FE/event_modals.py#L2684)

<a id="sourcecode-fe-event_modals-py-importstep2modal-on_commit_success"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep2Modal.on_commit_success -->
### `ImportStep2Modal.on_commit_success`

`def on_commit_success(self, req, res)`

- **Mục đích.** Xong.
- **Input/Output (tự động dò).** Vào: `req`, `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Hủy báo theo server, refresh, đóng.
- **Kiến thức cần học.** Sync.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `apply_cancellations`, `refresh`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2709](../../../sourceCode/FE/event_modals.py#L2709)

<a id="sourcecode-fe-event_modals-py-importstep2modal-on_check_failure"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep2Modal.on_check_failure -->
### `ImportStep2Modal.on_check_failure`

`def on_check_failure(self, req, res)`

- **Mục đích.** Lỗi.
- **Input/Output (tự động dò).** Vào: `req`, `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Báo.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_refresh_summary_and_button`, `format_api_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2714](../../../sourceCode/FE/event_modals.py#L2714)

<a id="sourcecode-fe-event_modals-py-importstep2modal-on_check_error"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep2Modal.on_check_error -->
### `ImportStep2Modal.on_check_error`

`def on_check_error(self, req, err)`

- **Mục đích.** Lỗi mạng.
- **Input/Output (tự động dò).** Vào: `req`, `err`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Báo.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_refresh_summary_and_button`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2721](../../../sourceCode/FE/event_modals.py#L2721)

<a id="sourcecode-fe-event_modals-py-importstep3modal"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep3Modal -->
### `ImportStep3Modal`

`class ImportStep3Modal(ModalView)`

- **Mục đích.** Giải quyết xung đột.
- **Input/Output (tự động dò).** Method: `__init__`, `commit_safe`, `commit_all`, `_do_commit`, `on_commit_success`, `on_commit_failure`, `on_commit_error`.
- **Luồng xử lý.** Thẻ so sánh, hai nút lưu.
- **Kiến thức cần học.** Conflict resolution UI.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2731](../../../sourceCode/FE/event_modals.py#L2731)

<a id="sourcecode-fe-event_modals-py-importstep3modal-__init__"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep3Modal.__init__ -->
### `ImportStep3Modal.__init__`

`def __init__(self, conflict_data, import_batch_id=None, replace_previous_imports=False, **kwargs)`

- **Mục đích.** Dựng thẻ.
- **Input/Output (tự động dò).** Vào: `conflict_data`, `import_batch_id`, `replace_previous_imports`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Từ `conflict_data`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2732](../../../sourceCode/FE/event_modals.py#L2732)

<a id="sourcecode-fe-event_modals-py-importstep3modal-commit_safe"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep3Modal.commit_safe -->
### `ImportStep3Modal.commit_safe`

`def commit_safe(self, instance)`

- **Mục đích.** Chỉ lưu dòng không xung đột.
- **Input/Output (tự động dò).** Vào: `instance`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** `allow_conflicts=False`.
- **Kiến thức cần học.** Safe default.
- **Lỗi thường gặp.** Với `replace_previous_imports`, dòng bị bỏ lại nghĩa là lịch cũ của chúng cũng mất.
- **Gọi tới trong repo (tự động dò theo tên).** `_do_commit`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2853](../../../sourceCode/FE/event_modals.py#L2853)

<a id="sourcecode-fe-event_modals-py-importstep3modal-commit_all"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep3Modal.commit_all -->
### `ImportStep3Modal.commit_all`

`def commit_all(self, instance)`

- **Mục đích.** Lưu tất cả.
- **Input/Output (tự động dò).** Vào: `instance`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Gom incoming trong thẻ, khử trùng theo line; cho phép xung đột.
- **Kiến thức cần học.** Dedup.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_do_commit`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2857](../../../sourceCode/FE/event_modals.py#L2857)

<a id="sourcecode-fe-event_modals-py-importstep3modal-_do_commit"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep3Modal._do_commit -->
### `ImportStep3Modal._do_commit`

`def _do_commit(self, rows, allow_conflicts=False)`

- **Mục đích.** Gửi commit.
- **Input/Output (tự động dò).** Vào: `rows`, `allow_conflicts`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Rỗng và không thay thế thì dừng.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `commit_import`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2874](../../../sourceCode/FE/event_modals.py#L2874)

<a id="sourcecode-fe-event_modals-py-importstep3modal-on_commit_success"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep3Modal.on_commit_success -->
### `ImportStep3Modal.on_commit_success`

`def on_commit_success(self, req, res)`

- **Mục đích.** Xong.
- **Input/Output (tự động dò).** Vào: `req`, `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Hủy báo, refresh, đóng.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `apply_cancellations`, `refresh`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2892](../../../sourceCode/FE/event_modals.py#L2892)

<a id="sourcecode-fe-event_modals-py-importstep3modal-on_commit_failure"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep3Modal.on_commit_failure -->
### `ImportStep3Modal.on_commit_failure`

`def on_commit_failure(self, req, res)`

- **Mục đích.** Lỗi.
- **Input/Output (tự động dò).** Vào: `req`, `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Báo.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** 409.
- **Gọi tới trong repo (tự động dò theo tên).** `format_api_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2897](../../../sourceCode/FE/event_modals.py#L2897)

<a id="sourcecode-fe-event_modals-py-importstep3modal-on_commit_error"></a>
<!-- def: sourceCode/FE/event_modals.py::ImportStep3Modal.on_commit_error -->
### `ImportStep3Modal.on_commit_error`

`def on_commit_error(self, req, err)`

- **Mục đích.** Lỗi mạng.
- **Input/Output (tự động dò).** Vào: `req`, `err`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Báo.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2903](../../../sourceCode/FE/event_modals.py#L2903)

<a id="sourcecode-fe-event_modals-py-eventdetailmodal"></a>
<!-- def: sourceCode/FE/event_modals.py::EventDetailModal -->
### `EventDetailModal`

`class EventDetailModal(ModalView)`

- **Mục đích.** Chi tiết sự kiện.
- **Input/Output (tự động dò).** Method: `__init__`, `_format_time_str`, `open_edit_time_picker`, `_on_time_saved`, `open_offset_picker`, `_on_offset_chosen`, `_arm_alarm`, `toggle_important`, `delete_event`, `_remove_from_local_store`.
- **Luồng xử lý.** Sửa, quan trọng, offset nhắc, xóa.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2911](../../../sourceCode/FE/event_modals.py#L2911)

<a id="sourcecode-fe-event_modals-py-eventdetailmodal-__init__"></a>
<!-- def: sourceCode/FE/event_modals.py::EventDetailModal.__init__ -->
### `EventDetailModal.__init__`

`def __init__(self, event, on_event_updated=None, **kwargs)`

- **Mục đích.** Dựng và tải offset nhắc hiện có.
- **Input/Output (tự động dò).** Vào: `event`, `on_event_updated`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Gọi `get_reminders`.
- **Kiến thức cần học.** Lazy load.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `get_reminders`, `add_widget`, `_format_time_str`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2920](../../../sourceCode/FE/event_modals.py#L2920)

<a id="sourcecode-fe-event_modals-py-eventdetailmodal-__init__-on_reminders_loaded"></a>
<!-- def: sourceCode/FE/event_modals.py::EventDetailModal.__init__.on_reminders_loaded -->
### `EventDetailModal.__init__.on_reminders_loaded`

`def on_reminders_loaded(req, res)`

- **Mục đích.** Áp offset từ server.
- **Input/Output (tự động dò).** Vào: `req`, `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Tìm theo `event_id`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:2941](../../../sourceCode/FE/event_modals.py#L2941)

<a id="sourcecode-fe-event_modals-py-eventdetailmodal-_format_time_str"></a>
<!-- def: sourceCode/FE/event_modals.py::EventDetailModal._format_time_str -->
### `EventDetailModal._format_time_str`

`def _format_time_str(self)`

- **Mục đích.** Chuỗi thời gian.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Deadline một mốc.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:3142](../../../sourceCode/FE/event_modals.py#L3142)

<a id="sourcecode-fe-event_modals-py-eventdetailmodal-open_edit_time_picker"></a>
<!-- def: sourceCode/FE/event_modals.py::EventDetailModal.open_edit_time_picker -->
### `EventDetailModal.open_edit_time_picker`

`def open_edit_time_picker(self, instance)`

- **Mục đích.** Mở modal sửa.
- **Input/Output (tự động dò).** Vào: `instance`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Truyền offset.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `EditEventTimeModal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:3155](../../../sourceCode/FE/event_modals.py#L3155)

<a id="sourcecode-fe-event_modals-py-eventdetailmodal-_on_time_saved"></a>
<!-- def: sourceCode/FE/event_modals.py::EventDetailModal._on_time_saved -->
### `EventDetailModal._on_time_saved`

`def _on_time_saved(self, updated_event)`

- **Mục đích.** Đồng bộ sau sửa.
- **Input/Output (tự động dò).** Vào: `updated_event`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Cập nhật nhãn, callback.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_format_time_str`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:3163](../../../sourceCode/FE/event_modals.py#L3163)

<a id="sourcecode-fe-event_modals-py-eventdetailmodal-open_offset_picker"></a>
<!-- def: sourceCode/FE/event_modals.py::EventDetailModal.open_offset_picker -->
### `EventDetailModal.open_offset_picker`

`def open_offset_picker(self, instance)`

- **Mục đích.** Chọn offset.
- **Input/Output (tự động dò).** Vào: `instance`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Picker.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `OffsetPickerModal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:3184](../../../sourceCode/FE/event_modals.py#L3184)

<a id="sourcecode-fe-event_modals-py-eventdetailmodal-_on_offset_chosen"></a>
<!-- def: sourceCode/FE/event_modals.py::EventDetailModal._on_offset_chosen -->
### `EventDetailModal._on_offset_chosen`

`def _on_offset_chosen(self, time_str, minutes)`

- **Mục đích.** Lưu offset.
- **Input/Output (tự động dò).** Vào: `time_str`, `minutes`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Chỉ gọi server khi đang bật quan trọng.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_arm_alarm`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:3191](../../../sourceCode/FE/event_modals.py#L3191)

<a id="sourcecode-fe-event_modals-py-eventdetailmodal-_arm_alarm"></a>
<!-- def: sourceCode/FE/event_modals.py::EventDetailModal._arm_alarm -->
### `EventDetailModal._arm_alarm`

`def _arm_alarm(self)`

- **Mục đích.** Đặt báo và audit.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** `fire = start - offset`; schedule cục bộ; một lời gọi audit.
- **Kiến thức cần học.** Một request thay vì hai.
- **Lỗi thường gặp.** Giờ parse lỗi thì dùng hiện tại.
- **Gọi tới trong repo (tự động dò theo tên).** `schedule`, `refresh`, `audit_reminder`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:3203](../../../sourceCode/FE/event_modals.py#L3203)

<a id="sourcecode-fe-event_modals-py-eventdetailmodal-_arm_alarm-on_audit_ok"></a>
<!-- def: sourceCode/FE/event_modals.py::EventDetailModal._arm_alarm.on_audit_ok -->
### `EventDetailModal._arm_alarm.on_audit_ok`

`def on_audit_ok(req, res)`

- **Mục đích.** Thành công.
- **Input/Output (tự động dò).** Vào: `req`, `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Refresh và báo.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `refresh`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:3231](../../../sourceCode/FE/event_modals.py#L3231)

<a id="sourcecode-fe-event_modals-py-eventdetailmodal-_arm_alarm-on_audit_fail_or_err"></a>
<!-- def: sourceCode/FE/event_modals.py::EventDetailModal._arm_alarm.on_audit_fail_or_err -->
### `EventDetailModal._arm_alarm.on_audit_fail_or_err`

`def on_audit_fail_or_err(req, res_or_err)`

- **Mục đích.** Server lỗi.
- **Input/Output (tự động dò).** Vào: `req`, `res_or_err`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Giữ báo cục bộ.
- **Kiến thức cần học.** Local-first.
- **Lỗi thường gặp.** Server và máy lệch.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:3235](../../../sourceCode/FE/event_modals.py#L3235)

<a id="sourcecode-fe-event_modals-py-eventdetailmodal-toggle_important"></a>
<!-- def: sourceCode/FE/event_modals.py::EventDetailModal.toggle_important -->
### `EventDetailModal.toggle_important`

`def toggle_important(self, instance)`

- **Mục đích.** Bật/tắt quan trọng.
- **Input/Output (tự động dò).** Vào: `instance`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Lạc quan; bật thì arm; tắt thì hủy và PATCH, lỗi thì revert.
- **Kiến thức cần học.** Optimistic UI.
- **Lỗi thường gặp.** Nhánh bật dựa vào audit để lưu cờ.
- **Gọi tới trong repo (tự động dò theo tên).** `set_events`, `_arm_alarm`, `cancel`, `patch_event`, `refresh`, `_revert_important`, `format_api_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:3249](../../../sourceCode/FE/event_modals.py#L3249)

<a id="sourcecode-fe-event_modals-py-eventdetailmodal-toggle_important-_revert_important"></a>
<!-- def: sourceCode/FE/event_modals.py::EventDetailModal.toggle_important._revert_important -->
### `EventDetailModal.toggle_important._revert_important`

`def _revert_important(err_text)`

- **Mục đích.** Hoàn tác tắt.
- **Input/Output (tự động dò).** Vào: `err_text`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Bật lại, arm lại.
- **Kiến thức cần học.** Rollback.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `set_events`, `_arm_alarm`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:3287](../../../sourceCode/FE/event_modals.py#L3287)

<a id="sourcecode-fe-event_modals-py-eventdetailmodal-delete_event"></a>
<!-- def: sourceCode/FE/event_modals.py::EventDetailModal.delete_event -->
### `EventDetailModal.delete_event`

`def delete_event(self, instance)`

- **Mục đích.** Xóa.
- **Input/Output (tự động dò).** Vào: `instance`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Hủy báo; DELETE; 404 vẫn xóa cục bộ; chưa đăng nhập thì chỉ cục bộ.
- **Kiến thức cần học.** Idempotent delete.
- **Lỗi thường gặp.** Xóa server thất bại nhưng báo cục bộ đã bị hủy và không được đặt lại ở đây.
- **Gọi tới trong repo (tự động dò theo tên).** `cancel`, `_remove_from_local_store`, `refresh`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:3317](../../../sourceCode/FE/event_modals.py#L3317)

<a id="sourcecode-fe-event_modals-py-eventdetailmodal-delete_event-on_del_ok"></a>
<!-- def: sourceCode/FE/event_modals.py::EventDetailModal.delete_event.on_del_ok -->
### `EventDetailModal.delete_event.on_del_ok`

`def on_del_ok(req, res)`

- **Mục đích.** Xong.
- **Input/Output (tự động dò).** Vào: `req`, `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Gỡ, refresh, đóng.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_remove_from_local_store`, `refresh`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:3327](../../../sourceCode/FE/event_modals.py#L3327)

<a id="sourcecode-fe-event_modals-py-eventdetailmodal-delete_event-on_del_fail"></a>
<!-- def: sourceCode/FE/event_modals.py::EventDetailModal.delete_event.on_del_fail -->
### `EventDetailModal.delete_event.on_del_fail`

`def on_del_fail(req, res)`

- **Mục đích.** Server từ chối.
- **Input/Output (tự động dò).** Vào: `req`, `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** 404 thì coi đã xóa.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** So chuỗi "Not Found".
- **Gọi tới trong repo (tự động dò theo tên).** `_remove_from_local_store`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:3332](../../../sourceCode/FE/event_modals.py#L3332)

<a id="sourcecode-fe-event_modals-py-eventdetailmodal-delete_event-on_del_err"></a>
<!-- def: sourceCode/FE/event_modals.py::EventDetailModal.delete_event.on_del_err -->
### `EventDetailModal.delete_event.on_del_err`

`def on_del_err(req, err)`

- **Mục đích.** Lỗi mạng.
- **Input/Output (tự động dò).** Vào: `req`, `err`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Cho thử lại.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:3343](../../../sourceCode/FE/event_modals.py#L3343)

<a id="sourcecode-fe-event_modals-py-eventdetailmodal-_remove_from_local_store"></a>
<!-- def: sourceCode/FE/event_modals.py::EventDetailModal._remove_from_local_store -->
### `EventDetailModal._remove_from_local_store`

`def _remove_from_local_store(self)`

- **Mục đích.** Gỡ khỏi store.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Lọc theo id.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `set_events`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:3360](../../../sourceCode/FE/event_modals.py#L3360)

<a id="sourcecode-fe-event_modals-py-tasksqueuemodal"></a>
<!-- def: sourceCode/FE/event_modals.py::TasksQueueModal -->
### `TasksQueueModal`

`class TasksQueueModal(ModalView)`

- **Mục đích.** Hàng đợi task và xếp lịch tự động.
- **Input/Output (tự động dò).** Method: `__init__`, `_set_status`, `open_add_priority_picker`, `_on_add_priority_chosen`, `load_tasks`, `_render_tasks`, `_pick_row_priority`, `_delete_task`, `add_task`, `schedule_all`, `_on_schedule_ok`.
- **Luồng xử lý.** CRUD task, nút Schedule.
- **Kiến thức cần học.** Priority queue UI.
- **Lỗi thường gặp.** Cần đăng nhập.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:3376](../../../sourceCode/FE/event_modals.py#L3376)

<a id="sourcecode-fe-event_modals-py-tasksqueuemodal-__init__"></a>
<!-- def: sourceCode/FE/event_modals.py::TasksQueueModal.__init__ -->
### `TasksQueueModal.__init__`

`def __init__(self, on_scheduled=None, **kwargs)`

- **Mục đích.** Dựng, tải task.
- **Input/Output (tự động dò).** Vào: `on_scheduled`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Form thêm và danh sách.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`, `ClickableTextField`, `load_tasks`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:3379](../../../sourceCode/FE/event_modals.py#L3379)

<a id="sourcecode-fe-event_modals-py-tasksqueuemodal-_set_status"></a>
<!-- def: sourceCode/FE/event_modals.py::TasksQueueModal._set_status -->
### `TasksQueueModal._set_status`

`def _set_status(self, msg, is_error=False)`

- **Mục đích.** Thông báo.
- **Input/Output (tự động dò).** Vào: `msg`, `is_error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Màu.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:3473](../../../sourceCode/FE/event_modals.py#L3473)

<a id="sourcecode-fe-event_modals-py-tasksqueuemodal-open_add_priority_picker"></a>
<!-- def: sourceCode/FE/event_modals.py::TasksQueueModal.open_add_priority_picker -->
### `TasksQueueModal.open_add_priority_picker`

`def open_add_priority_picker(self)`

- **Mục đích.** Ưu tiên cho task mới.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Cho phép Auto.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `PriorityPickerModal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:3477](../../../sourceCode/FE/event_modals.py#L3477)

<a id="sourcecode-fe-event_modals-py-tasksqueuemodal-_on_add_priority_chosen"></a>
<!-- def: sourceCode/FE/event_modals.py::TasksQueueModal._on_add_priority_chosen -->
### `TasksQueueModal._on_add_priority_chosen`

`def _on_add_priority_chosen(self, val)`

- **Mục đích.** Lưu.
- **Input/Output (tự động dò).** Vào: `val`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** "Auto (AI)".
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:3484](../../../sourceCode/FE/event_modals.py#L3484)

<a id="sourcecode-fe-event_modals-py-tasksqueuemodal-load_tasks"></a>
<!-- def: sourceCode/FE/event_modals.py::TasksQueueModal.load_tasks -->
### `TasksQueueModal.load_tasks`

`def load_tasks(self)`

- **Mục đích.** Tải danh sách.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** GET.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_set_status`, `list_tasks`, `_render_tasks`, `format_api_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:3488](../../../sourceCode/FE/event_modals.py#L3488)

<a id="sourcecode-fe-event_modals-py-tasksqueuemodal-_render_tasks"></a>
<!-- def: sourceCode/FE/event_modals.py::TasksQueueModal._render_tasks -->
### `TasksQueueModal._render_tasks`

`def _render_tasks(self, tasks)`

- **Mục đích.** Vẽ.
- **Input/Output (tự động dò).** Vào: `tasks`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Nút ưu tiên và xóa.
- **Kiến thức cần học.** Lambda capture id.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`, `_pick_row_priority`, `_delete_task`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:3499](../../../sourceCode/FE/event_modals.py#L3499)

<a id="sourcecode-fe-event_modals-py-tasksqueuemodal-_pick_row_priority"></a>
<!-- def: sourceCode/FE/event_modals.py::TasksQueueModal._pick_row_priority -->
### `TasksQueueModal._pick_row_priority`

`def _pick_row_priority(self, task_id, cur_p)`

- **Mục đích.** Đổi ưu tiên một task.
- **Input/Output (tự động dò).** Vào: `task_id`, `cur_p`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Picker.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `update_task_priority`, `load_tasks`, `_set_status`, `format_api_error`, `PriorityPickerModal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:3550](../../../sourceCode/FE/event_modals.py#L3550)

<a id="sourcecode-fe-event_modals-py-tasksqueuemodal-_pick_row_priority-_update"></a>
<!-- def: sourceCode/FE/event_modals.py::TasksQueueModal._pick_row_priority._update -->
### `TasksQueueModal._pick_row_priority._update`

`def _update(new_p)`

- **Mục đích.** Gửi cập nhật.
- **Input/Output (tự động dò).** Vào: `new_p`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** PATCH rồi tải lại.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `update_task_priority`, `load_tasks`, `_set_status`, `format_api_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:3551](../../../sourceCode/FE/event_modals.py#L3551)

<a id="sourcecode-fe-event_modals-py-tasksqueuemodal-_delete_task"></a>
<!-- def: sourceCode/FE/event_modals.py::TasksQueueModal._delete_task -->
### `TasksQueueModal._delete_task`

`def _delete_task(self, task_id)`

- **Mục đích.** Xóa.
- **Input/Output (tự động dò).** Vào: `task_id`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** DELETE rồi tải lại.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không xác nhận.
- **Gọi tới trong repo (tự động dò theo tên).** `delete_task`, `load_tasks`, `_set_status`, `format_api_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:3562](../../../sourceCode/FE/event_modals.py#L3562)

<a id="sourcecode-fe-event_modals-py-tasksqueuemodal-add_task"></a>
<!-- def: sourceCode/FE/event_modals.py::TasksQueueModal.add_task -->
### `TasksQueueModal.add_task`

`def add_task(self, *_args)`

- **Mục đích.** Thêm.
- **Input/Output (tự động dò).** Vào: `_args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Kiểm tiêu đề; thời lượng mặc định 60, phải là số nguyên 15..720; POST rồi tải lại.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không kiểm bội số 15.
- **Gọi tới trong repo (tự động dò theo tên).** `_set_status`, `create_task`, `load_tasks`, `format_api_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:3570](../../../sourceCode/FE/event_modals.py#L3570)

<a id="sourcecode-fe-event_modals-py-tasksqueuemodal-schedule_all"></a>
<!-- def: sourceCode/FE/event_modals.py::TasksQueueModal.schedule_all -->
### `TasksQueueModal.schedule_all`

`def schedule_all(self, *_args)`

- **Mục đích.** Xếp tất cả.
- **Input/Output (tự động dò).** Vào: `_args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** POST schedule.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Hủy đề xuất đang chờ.
- **Gọi tới trong repo (tự động dò theo tên).** `_set_status`, `schedule_tasks`, `format_api_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:3592](../../../sourceCode/FE/event_modals.py#L3592)

<a id="sourcecode-fe-event_modals-py-tasksqueuemodal-_on_schedule_ok"></a>
<!-- def: sourceCode/FE/event_modals.py::TasksQueueModal._on_schedule_ok -->
### `TasksQueueModal._on_schedule_ok`

`def _on_schedule_ok(self, _req, res)`

- **Mục đích.** Báo kết quả.
- **Input/Output (tự động dò).** Vào: `_req`, `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Báo số proposal và số task không xếp được; tải lại task; nếu có `on_scheduled` thì gọi và đóng.
- **Kiến thức cần học.** Partial success.
- **Lỗi thường gặp.** Hàm không gọi `store.refresh_suggestions`, và sidebar mở modal không truyền `on_scheduled`: khối SUGGESTED chỉ hiện sau lần refresh kế.
- **Gọi tới trong repo (tự động dò theo tên).** `_set_status`, `load_tasks`, `on_scheduled`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/event_modals.py:3603](../../../sourceCode/FE/event_modals.py#L3603)

<a id="sourcecode-fe-side_bar_menu-py"></a>
<!-- file: sourceCode/FE/side_bar_menu.py -->
## `sourceCode/FE/side_bar_menu.py`

**Vai trò.** Menu bên trái: tùy chọn xếp lịch (giờ ngủ/dậy, nghỉ, khối tối đa, chương trình học, snooze), mở hàng đợi task, tài khoản (đổi username/mật khẩu, xóa, đăng xuất).

**Cảnh báo bắt buộc (AGENTS.md 10.2):** `SideBarMenu` là lớp **đang chạy**; `SchedulePreferencesDialog` là lớp **cũ**. Sửa state/widget phải làm trong `SideBarMenu`. `SimpleTimePicker` không thấy được gọi từ file FE nào khác (tìm bằng grep).

**Phụ thuộc:** `api_client`, `event_store`, `notifier`, `event_modals` (import trễ). **Lưu cục bộ:** `api.store` khóa `user_preferences_<id>`, `snooze_settings`.

**Kiến thức:** drawer animation, local-first rồi đồng bộ server, proxy object tương thích ngược, `Spinner/DropDown`.

**Test:** `tests/test_study_program.py` (SP12 kiểm AST), `tests/test_frontend.py`.

- **File:** [sourceCode/FE/side_bar_menu.py](../../../sourceCode/FE/side_bar_menu.py)
- **Import nội bộ (tự động dò):** `sourceCode/FE/api_client.py`, `sourceCode/FE/event_store.py`, `sourceCode/FE/notifier.py`, `sourceCode/FE/event_modals.py`
- **Được import bởi (tự động dò):** `sourceCode/FE/calendar_screen.py`, `sourceCode/FE/chat_screen.py`

<a id="sourcecode-fe-side_bar_menu-py-_perform_local_signout"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::_perform_local_signout -->
### `_perform_local_signout`

`def _perform_local_signout(sidebar=None, call_logout_api=True)`

- **Mục đích.** Đăng xuất an toàn ở client.
- **Input/Output (tự động dò).** Vào: `sidebar`, `call_logout_api`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Đóng sidebar; hủy báo; reset các màn (chat không gọi reset server); logout hoặc xóa phiên; về demo; chuyển màn auth.
- **Kiến thức cần học.** Thứ tự cleanup để không đua request sau khi mất token.
- **Lỗi thường gặp.** Mọi lỗi bị nuốt; màn mới thêm cần bổ sung vào danh sách reset.
- **Gọi tới trong repo (tự động dò theo tên).** `cancel_all`, `logout`, `clear_session`, `use_demo`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:44](../../../sourceCode/FE/side_bar_menu.py#L44)

<a id="sourcecode-fe-side_bar_menu-py-accountsettingsmodal"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::AccountSettingsModal -->
### `AccountSettingsModal`

`class AccountSettingsModal(ModalView)`

- **Mục đích.** Modal quản lý tài khoản.
- **Input/Output (tự động dò).** Method: `__init__`, `_set_status`, `_do_update_username`, `_do_change_password`, `_do_delete_account`.
- **Luồng xử lý.** Ba khu: username, mật khẩu, xóa.
- **Kiến thức cần học.** Hành động nhạy cảm cần mật khẩu.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:77](../../../sourceCode/FE/side_bar_menu.py#L77)

<a id="sourcecode-fe-side_bar_menu-py-accountsettingsmodal-__init__"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::AccountSettingsModal.__init__ -->
### `AccountSettingsModal.__init__`

`def __init__(self, sidebar=None, **kwargs)`

- **Mục đích.** Dựng form.
- **Input/Output (tự động dò).** Vào: `sidebar`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Các TextField mật khẩu và nút.
- **Kiến thức cần học.** `password=True`.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:79](../../../sourceCode/FE/side_bar_menu.py#L79)

<a id="sourcecode-fe-side_bar_menu-py-accountsettingsmodal-_set_status"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::AccountSettingsModal._set_status -->
### `AccountSettingsModal._set_status`

`def _set_status(self, msg, is_error=True)`

- **Mục đích.** Thông báo.
- **Input/Output (tự động dò).** Vào: `msg`, `is_error`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Màu theo lỗi.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:204](../../../sourceCode/FE/side_bar_menu.py#L204)

<a id="sourcecode-fe-side_bar_menu-py-accountsettingsmodal-_do_update_username"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::AccountSettingsModal._do_update_username -->
### `AccountSettingsModal._do_update_username`

`def _do_update_username(self, *_)`

- **Mục đích.** Đổi username.
- **Input/Output (tự động dò).** Vào: `_`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Kiểm >=3; gọi API.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** 409 trùng.
- **Gọi tới trong repo (tự động dò theo tên).** `_set_status`, `save_session`, `update_username`, `format_api_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:208](../../../sourceCode/FE/side_bar_menu.py#L208)

<a id="sourcecode-fe-side_bar_menu-py-accountsettingsmodal-_do_update_username-_ok"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::AccountSettingsModal._do_update_username._ok -->
### `AccountSettingsModal._do_update_username._ok`

`def _ok(req, res)`

- **Mục đích.** Lưu username mới.
- **Input/Output (tự động dò).** Vào: `req`, `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** `save_session`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `save_session`, `_set_status`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:216](../../../sourceCode/FE/side_bar_menu.py#L216)

<a id="sourcecode-fe-side_bar_menu-py-accountsettingsmodal-_do_change_password"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::AccountSettingsModal._do_change_password -->
### `AccountSettingsModal._do_change_password`

`def _do_change_password(self, *_)`

- **Mục đích.** Đổi mật khẩu.
- **Input/Output (tự động dò).** Vào: `_`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Kiểm >=8; API.
- **Kiến thức cần học.** Token mới.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_set_status`, `save_session`, `change_password`, `format_api_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:238](../../../sourceCode/FE/side_bar_menu.py#L238)

<a id="sourcecode-fe-side_bar_menu-py-accountsettingsmodal-_do_change_password-_ok"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::AccountSettingsModal._do_change_password._ok -->
### `AccountSettingsModal._do_change_password._ok`

`def _ok(req, res)`

- **Mục đích.** Lưu token mới.
- **Input/Output (tự động dò).** Vào: `req`, `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** `save_session`.
- **Kiến thức cần học.** Rotation.
- **Lỗi thường gặp.** Không lưu thì phiên chết.
- **Gọi tới trong repo (tự động dò theo tên).** `save_session`, `_set_status`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:246](../../../sourceCode/FE/side_bar_menu.py#L246)

<a id="sourcecode-fe-side_bar_menu-py-accountsettingsmodal-_do_delete_account"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::AccountSettingsModal._do_delete_account -->
### `AccountSettingsModal._do_delete_account`

`def _do_delete_account(self, *_)`

- **Mục đích.** Xóa tài khoản.
- **Input/Output (tự động dò).** Vào: `_`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Gửi `confirm=True`.
- **Kiến thức cần học.** Không đảo ngược.
- **Lỗi thường gặp.** Chỉ một lần bấm, không có bước xác nhận thứ hai trong hàm này.
- **Gọi tới trong repo (tự động dò theo tên).** `_set_status`, `_perform_local_signout`, `delete_account`, `format_api_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:267](../../../sourceCode/FE/side_bar_menu.py#L267)

<a id="sourcecode-fe-side_bar_menu-py-accountsettingsmodal-_do_delete_account-_ok"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::AccountSettingsModal._do_delete_account._ok -->
### `AccountSettingsModal._do_delete_account._ok`

`def _ok(req, res)`

- **Mục đích.** Dọn cục bộ.
- **Input/Output (tự động dò).** Vào: `req`, `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Đóng và signout không gọi logout.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Lịch sử chat cục bộ của user vẫn còn trên máy.
- **Gọi tới trong repo (tự động dò theo tên).** `_perform_local_signout`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:271](../../../sourceCode/FE/side_bar_menu.py#L271)

<a id="sourcecode-fe-side_bar_menu-py-useraccountwidget"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::UserAccountWidget -->
### `UserAccountWidget`

`class UserAccountWidget(ButtonBehavior, MDBoxLayout)`

- **Mục đích.** Ô tài khoản cuối sidebar.
- **Input/Output (tự động dò).** Method: `__init__`, `_set_expanded`, `on_release`, `open_account_settings`, `do_logout`.
- **Luồng xử lý.** Bấm để mở rộng.
- **Kiến thức cần học.** Accordion.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:287](../../../sourceCode/FE/side_bar_menu.py#L287)

<a id="sourcecode-fe-side_bar_menu-py-useraccountwidget-__init__"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::UserAccountWidget.__init__ -->
### `UserAccountWidget.__init__`

`def __init__(self, sidebar=None, **kwargs)`

- **Mục đích.** Dựng.
- **Input/Output (tự động dò).** Vào: `sidebar`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Tên hiển thị, nút Account/Logout.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:288](../../../sourceCode/FE/side_bar_menu.py#L288)

<a id="sourcecode-fe-side_bar_menu-py-useraccountwidget-_set_expanded"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::UserAccountWidget._set_expanded -->
### `UserAccountWidget._set_expanded`

`def _set_expanded(self, expanded)`

- **Mục đích.** Mở/đóng.
- **Input/Output (tự động dò).** Vào: `expanded`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Chỉnh height/opacity/disabled.
- **Kiến thức cần học.** Ẩn mà vẫn nhận chạm nếu không disable.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:328](../../../sourceCode/FE/side_bar_menu.py#L328)

<a id="sourcecode-fe-side_bar_menu-py-useraccountwidget-on_release"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::UserAccountWidget.on_release -->
### `UserAccountWidget.on_release`

`def on_release(self)`

- **Mục đích.** Toggle.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Theo height.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_set_expanded`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:336](../../../sourceCode/FE/side_bar_menu.py#L336)

<a id="sourcecode-fe-side_bar_menu-py-useraccountwidget-open_account_settings"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::UserAccountWidget.open_account_settings -->
### `UserAccountWidget.open_account_settings`

`def open_account_settings(self, instance)`

- **Mục đích.** Mở modal.
- **Input/Output (tự động dò).** Vào: `instance`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Thu gọn trước.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_set_expanded`, `AccountSettingsModal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:340](../../../sourceCode/FE/side_bar_menu.py#L340)

<a id="sourcecode-fe-side_bar_menu-py-useraccountwidget-do_logout"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::UserAccountWidget.do_logout -->
### `UserAccountWidget.do_logout`

`def do_logout(self, instance)`

- **Mục đích.** Logout.
- **Input/Output (tự động dò).** Vào: `instance`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** `_perform_local_signout`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_perform_local_signout`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:344](../../../sourceCode/FE/side_bar_menu.py#L344)

<a id="sourcecode-fe-side_bar_menu-py-simpletimepicker"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SimpleTimePicker -->
### `SimpleTimePicker`

`class SimpleTimePicker(ModalView)`

- **Mục đích.** Lưới giờ 15 phút (4 cột).
- **Input/Output (tự động dò).** Method: `__init__`, `_choose`.
- **Luồng xử lý.** Modal.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Có vẻ không còn được dùng.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:352](../../../sourceCode/FE/side_bar_menu.py#L352)

<a id="sourcecode-fe-side_bar_menu-py-simpletimepicker-__init__"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SimpleTimePicker.__init__ -->
### `SimpleTimePicker.__init__`

`def __init__(self, mode='start', current_time='23:30', title=None, callback=None, **kwargs)`

- **Mục đích.** Dựng 96 nút.
- **Input/Output (tự động dò).** Vào: `mode`, `current_time`, `title`, `callback`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Responsive.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`, `_choose`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:361](../../../sourceCode/FE/side_bar_menu.py#L361)

<a id="sourcecode-fe-side_bar_menu-py-simpletimepicker-_choose"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SimpleTimePicker._choose -->
### `SimpleTimePicker._choose`

`def _choose(self, time_str)`

- **Mục đích.** Chọn giờ.
- **Input/Output (tự động dò).** Vào: `time_str`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Callback `(time, mode)`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Callback chữ ký khác được thử ở nhánh except.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:430](../../../sourceCode/FE/side_bar_menu.py#L430)

<a id="sourcecode-fe-side_bar_menu-py-downwarddropdown"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::DownwardDropDown -->
### `DownwardDropDown`

`class DownwardDropDown(DropDown)`

- **Mục đích.** DropDown luôn mở xuống.
- **Input/Output (tự động dò).** Method: `__init__`, `_reposition`.
- **Luồng xử lý.** Giới hạn cao 160dp.
- **Kiến thức cần học.** Override định vị.
- **Lỗi thường gặp.** Gần đáy màn hình bị che.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:448](../../../sourceCode/FE/side_bar_menu.py#L448)

<a id="sourcecode-fe-side_bar_menu-py-downwarddropdown-__init__"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::DownwardDropDown.__init__ -->
### `DownwardDropDown.__init__`

`def __init__(self, **kwargs)`

- **Mục đích.** Cấu hình.
- **Input/Output (tự động dò).** Vào: `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** max_height, auto_width.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:453](../../../sourceCode/FE/side_bar_menu.py#L453)

<a id="sourcecode-fe-side_bar_menu-py-downwarddropdown-_reposition"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::DownwardDropDown._reposition -->
### `DownwardDropDown._reposition`

`def _reposition(self, *args)`

- **Mục đích.** Đặt vị trí.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Tọa độ cửa sổ của widget.
- **Kiến thức cần học.** `to_window`.
- **Lỗi thường gặp.** Phụ thuộc method private của Kivy.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:458](../../../sourceCode/FE/side_bar_menu.py#L458)

<a id="sourcecode-fe-side_bar_menu-py-downwardspinneroption"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::DownwardSpinnerOption -->
### `DownwardSpinnerOption`

`class DownwardSpinnerOption(SpinnerOption)`

- **Mục đích.** Style mục chọn.
- **Input/Output (tự động dò).** Method: `__init__`.
- **Luồng xử lý.** Cao 38dp.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:469](../../../sourceCode/FE/side_bar_menu.py#L469)

<a id="sourcecode-fe-side_bar_menu-py-downwardspinneroption-__init__"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::DownwardSpinnerOption.__init__ -->
### `DownwardSpinnerOption.__init__`

`def __init__(self, **kwargs)`

- **Mục đích.** Style.
- **Input/Output (tự động dò).** Vào: `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Màu.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:475](../../../sourceCode/FE/side_bar_menu.py#L475)

<a id="sourcecode-fe-side_bar_menu-py-durationspinnermodal"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::DurationSpinnerModal -->
### `DurationSpinnerModal`

`class DurationSpinnerModal(ModalView)`

- **Mục đích.** Chọn số phút theo bước.
- **Input/Output (tự động dò).** Method: `__init__`, `_update_spinner_border`, `_decrement`, `_increment`, `_on_spinner_text`, `_confirm`.
- **Luồng xử lý.** Spinner và nút ±; alias `DurationGridPickerModal`.
- **Kiến thức cần học.** Alias tương thích.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:485](../../../sourceCode/FE/side_bar_menu.py#L485)

<a id="sourcecode-fe-side_bar_menu-py-durationspinnermodal-__init__"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::DurationSpinnerModal.__init__ -->
### `DurationSpinnerModal.__init__`

`def __init__(self, title='Select Duration', current_val=30, start_min=0, max_min=120, step_min=15, on_select=None, **kwargs)`

- **Mục đích.** Dựng với danh sách giá trị hợp lệ.
- **Input/Output (tự động dò).** Vào: `title`, `current_val`, `start_min`, `max_min`, `step_min`, `on_select`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Từ min đến max theo step.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Giá trị hiện tại ngoài danh sách.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:495](../../../sourceCode/FE/side_bar_menu.py#L495)

<a id="sourcecode-fe-side_bar_menu-py-durationspinnermodal-_update_spinner_border"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::DurationSpinnerModal._update_spinner_border -->
### `DurationSpinnerModal._update_spinner_border`

`def _update_spinner_border(self, *args)`

- **Mục đích.** Viền.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** pos/size.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:618](../../../sourceCode/FE/side_bar_menu.py#L618)

<a id="sourcecode-fe-side_bar_menu-py-durationspinnermodal-_decrement"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::DurationSpinnerModal._decrement -->
### `DurationSpinnerModal._decrement`

`def _decrement(self, *args)`

- **Mục đích.** Lùi một bước.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Chỉ số.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:623](../../../sourceCode/FE/side_bar_menu.py#L623)

<a id="sourcecode-fe-side_bar_menu-py-durationspinnermodal-_increment"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::DurationSpinnerModal._increment -->
### `DurationSpinnerModal._increment`

`def _increment(self, *args)`

- **Mục đích.** Tiến một bước.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Chỉ số.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:629](../../../sourceCode/FE/side_bar_menu.py#L629)

<a id="sourcecode-fe-side_bar_menu-py-durationspinnermodal-_on_spinner_text"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::DurationSpinnerModal._on_spinner_text -->
### `DurationSpinnerModal._on_spinner_text`

`def _on_spinner_text(self, instance, text)`

- **Mục đích.** Đồng bộ khi chọn từ dropdown.
- **Input/Output (tự động dò).** Vào: `instance`, `text`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Parse "n mins".
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:635](../../../sourceCode/FE/side_bar_menu.py#L635)

<a id="sourcecode-fe-side_bar_menu-py-durationspinnermodal-_confirm"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::DurationSpinnerModal._confirm -->
### `DurationSpinnerModal._confirm`

`def _confirm(self, *args)`

- **Mục đích.** Xác nhận.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Callback, đóng.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:643](../../../sourceCode/FE/side_bar_menu.py#L643)

<a id="sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SchedulePreferencesDialog -->
### `SchedulePreferencesDialog`

`class SchedulePreferencesDialog(ModalView)`

- **Mục đích.** (Cũ) hộp thoại tùy chọn.
- **Input/Output (tự động dò).** Method: `__init__`, `tf_break`, `tf_max_duration`, `show_time_picker`, `on_time_save`, `show_break_picker`, `on_break_save`, `show_max_duration_picker`, `on_max_duration_save`, `save_preferences`.
- **Luồng xử lý.** Không phải đường chạy chính.
- **Kiến thức cần học.** Dead/legacy code.
- **Lỗi thường gặp.** Sửa ở đây không có hiệu lực.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:656](../../../sourceCode/FE/side_bar_menu.py#L656)

<a id="sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-__init__"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SchedulePreferencesDialog.__init__ -->
### `SchedulePreferencesDialog.__init__`

`def __init__(self, **kwargs)`

- **Mục đích.** Dựng dialog cũ.
- **Input/Output (tự động dò).** Vào: `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Nút giờ, nghỉ, khối.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`, `show_time_picker`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:657](../../../sourceCode/FE/side_bar_menu.py#L657)

<a id="sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-tf_break"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SchedulePreferencesDialog.tf_break -->
### `SchedulePreferencesDialog.tf_break`

`def tf_break(self)`

- **Mục đích.** Proxy `.text` cho mã cũ.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Trả `_TfProxy`.
- **Kiến thức cần học.** Adapter.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_TfProxy`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:715](../../../sourceCode/FE/side_bar_menu.py#L715)

<a id="sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-tf_break-_tfproxy"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SchedulePreferencesDialog.tf_break._TfProxy -->
### `SchedulePreferencesDialog.tf_break._TfProxy`

`class _TfProxy`

- **Mục đích.** Đối tượng giả text field.
- **Input/Output (tự động dò).** Method: `__init__`, `text`, `text`.
- **Luồng xử lý.** Đọc/ghi `break_minutes`.
- **Kiến thức cần học.** Proxy.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:716](../../../sourceCode/FE/side_bar_menu.py#L716)

<a id="sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-tf_break-_tfproxy-__init__"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SchedulePreferencesDialog.tf_break._TfProxy.__init__ -->
### `SchedulePreferencesDialog.tf_break._TfProxy.__init__`

`def __init__(proxy_self, parent)`

- **Mục đích.** Giữ parent.
- **Input/Output (tự động dò).** Vào: `parent`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Gán.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:717](../../../sourceCode/FE/side_bar_menu.py#L717)

<a id="sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-tf_break-_tfproxy-text"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SchedulePreferencesDialog.tf_break._TfProxy.text -->
### `SchedulePreferencesDialog.tf_break._TfProxy.text`

`def text(proxy_self)`

- **Mục đích.** Getter.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Chuỗi số phút.
- **Kiến thức cần học.** property.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò, 2).** `tests/test_study_program.py::test_SP09_the_user_can_enter_several_days_for_a_block_course`, `tests/test_study_program.py::test_SP13_ensure_schema_compatibility_adds_study_program_idempotently`
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:720](../../../sourceCode/FE/side_bar_menu.py#L720)

<a id="sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-tf_break-_tfproxy-text-2"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SchedulePreferencesDialog.tf_break._TfProxy.text#2 -->
### `SchedulePreferencesDialog.tf_break._TfProxy.text#2`

`def text(proxy_self, val)`

- **Mục đích.** Setter.
- **Input/Output (tự động dò).** Vào: `val`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Ép int và cập nhật nhãn.
- **Kiến thức cần học.** property setter.
- **Lỗi thường gặp.** Giá trị sai bị bỏ qua.
- **Test liên quan (tự động dò, 2).** `tests/test_study_program.py::test_SP09_the_user_can_enter_several_days_for_a_block_course`, `tests/test_study_program.py::test_SP13_ensure_schema_compatibility_adds_study_program_idempotently`
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:723](../../../sourceCode/FE/side_bar_menu.py#L723)

<a id="sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-tf_max_duration"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SchedulePreferencesDialog.tf_max_duration -->
### `SchedulePreferencesDialog.tf_max_duration`

`def tf_max_duration(self)`

- **Mục đích.** Proxy cho khối tối đa.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Như trên.
- **Kiến thức cần học.** Adapter.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_TfProxy`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:733](../../../sourceCode/FE/side_bar_menu.py#L733)

<a id="sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-tf_max_duration-_tfproxy"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SchedulePreferencesDialog.tf_max_duration._TfProxy -->
### `SchedulePreferencesDialog.tf_max_duration._TfProxy`

`class _TfProxy`

- **Mục đích.** Lớp proxy.
- **Input/Output (tự động dò).** Method: `__init__`, `text`, `text`.
- **Luồng xử lý.** Như trên.
- **Kiến thức cần học.** Proxy.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:734](../../../sourceCode/FE/side_bar_menu.py#L734)

<a id="sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-tf_max_duration-_tfproxy-__init__"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SchedulePreferencesDialog.tf_max_duration._TfProxy.__init__ -->
### `SchedulePreferencesDialog.tf_max_duration._TfProxy.__init__`

`def __init__(proxy_self, parent)`

- **Mục đích.** Giữ parent.
- **Input/Output (tự động dò).** Vào: `parent`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Gán.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:735](../../../sourceCode/FE/side_bar_menu.py#L735)

<a id="sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-tf_max_duration-_tfproxy-text"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SchedulePreferencesDialog.tf_max_duration._TfProxy.text -->
### `SchedulePreferencesDialog.tf_max_duration._TfProxy.text`

`def text(proxy_self)`

- **Mục đích.** Getter.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Chuỗi.
- **Kiến thức cần học.** property.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò, 2).** `tests/test_study_program.py::test_SP09_the_user_can_enter_several_days_for_a_block_course`, `tests/test_study_program.py::test_SP13_ensure_schema_compatibility_adds_study_program_idempotently`
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:738](../../../sourceCode/FE/side_bar_menu.py#L738)

<a id="sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-tf_max_duration-_tfproxy-text-2"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SchedulePreferencesDialog.tf_max_duration._TfProxy.text#2 -->
### `SchedulePreferencesDialog.tf_max_duration._TfProxy.text#2`

`def text(proxy_self, val)`

- **Mục đích.** Setter.
- **Input/Output (tự động dò).** Vào: `val`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Ép int.
- **Kiến thức cần học.** property.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò, 2).** `tests/test_study_program.py::test_SP09_the_user_can_enter_several_days_for_a_block_course`, `tests/test_study_program.py::test_SP13_ensure_schema_compatibility_adds_study_program_idempotently`
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:741](../../../sourceCode/FE/side_bar_menu.py#L741)

<a id="sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-show_time_picker"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SchedulePreferencesDialog.show_time_picker -->
### `SchedulePreferencesDialog.show_time_picker`

`def show_time_picker(self, mode)`

- **Mục đích.** Chọn giờ ngủ/dậy.
- **Input/Output (tự động dò).** Vào: `mode`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** `Time30mPickerModal`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `Time30mPickerModal`, `on_time_save`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:750](../../../sourceCode/FE/side_bar_menu.py#L750)

<a id="sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-on_time_save"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SchedulePreferencesDialog.on_time_save -->
### `SchedulePreferencesDialog.on_time_save`

`def on_time_save(self, time_obj, mode)`

- **Mục đích.** Lưu giờ.
- **Input/Output (tự động dò).** Vào: `time_obj`, `mode`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Cập nhật nhãn.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:762](../../../sourceCode/FE/side_bar_menu.py#L762)

<a id="sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-show_break_picker"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SchedulePreferencesDialog.show_break_picker -->
### `SchedulePreferencesDialog.show_break_picker`

`def show_break_picker(self, instance)`

- **Mục đích.** Chọn nghỉ.
- **Input/Output (tự động dò).** Vào: `instance`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Picker 0..360.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:769](../../../sourceCode/FE/side_bar_menu.py#L769)

<a id="sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-on_break_save"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SchedulePreferencesDialog.on_break_save -->
### `SchedulePreferencesDialog.on_break_save`

`def on_break_save(self, val)`

- **Mục đích.** Lưu.
- **Input/Output (tự động dò).** Vào: `val`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Gán.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:780](../../../sourceCode/FE/side_bar_menu.py#L780)

<a id="sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-show_max_duration_picker"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SchedulePreferencesDialog.show_max_duration_picker -->
### `SchedulePreferencesDialog.show_max_duration_picker`

`def show_max_duration_picker(self, instance)`

- **Mục đích.** Chọn khối.
- **Input/Output (tự động dò).** Vào: `instance`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** 15..720.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:785](../../../sourceCode/FE/side_bar_menu.py#L785)

<a id="sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-on_max_duration_save"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SchedulePreferencesDialog.on_max_duration_save -->
### `SchedulePreferencesDialog.on_max_duration_save`

`def on_max_duration_save(self, val)`

- **Mục đích.** Lưu.
- **Input/Output (tự động dò).** Vào: `val`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Gán.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:796](../../../sourceCode/FE/side_bar_menu.py#L796)

<a id="sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-save_preferences"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SchedulePreferencesDialog.save_preferences -->
### `SchedulePreferencesDialog.save_preferences`

`def save_preferences(self, instance)`

- **Mục đích.** Gửi lên server.
- **Input/Output (tự động dò).** Vào: `instance`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Payload.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không gửi `study_program` ở bản cũ nếu không có.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:801](../../../sourceCode/FE/side_bar_menu.py#L801)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu -->
### `SideBarMenu`

`class SideBarMenu(ModalView)`

- **Mục đích.** Sidebar đang dùng.
- **Input/Output (tự động dò).** Method: `__init__`, `_update_header_canvas`, `_on_snooze_changed`, `tf_break`, `tf_max_duration`, `show_time_picker`, `on_time_save`, `set_program`, `toggle_program`, `_open_tasks_queue`, `show_break_picker`, `on_break_save`, `show_max_duration_picker`, `on_max_duration_save`, `save_preferences`, `load_preferences`, `update_canvas`, `open`, `animate_close`, `on_touch_down`.
- **Luồng xử lý.** ModalView trượt từ trái.
- **Kiến thức cần học.** Active runtime class.
- **Lỗi thường gặp.** Xem cảnh báo.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:825](../../../sourceCode/FE/side_bar_menu.py#L825)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu-__init__"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu.__init__ -->
### `SideBarMenu.__init__`

`def __init__(self, **kwargs)`

- **Mục đích.** Dựng toàn bộ sidebar.
- **Input/Output (tự động dò).** Vào: `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Header, tùy chọn, chương trình, snooze, tasks, tài khoản.
- **Kiến thức cần học.** Hàm dài; đọc theo khối.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `add_widget`, `show_time_picker`, `UserAccountWidget`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:826](../../../sourceCode/FE/side_bar_menu.py#L826)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu-_update_header_canvas"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu._update_header_canvas -->
### `SideBarMenu._update_header_canvas`

`def _update_header_canvas(self, *args)`

- **Mục đích.** Nền header.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** pos/size.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1064](../../../sourceCode/FE/side_bar_menu.py#L1064)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu-_on_snooze_changed"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu._on_snooze_changed -->
### `SideBarMenu._on_snooze_changed`

`def _on_snooze_changed(self, instance, value)`

- **Mục đích.** Đổi giờ/phút snooze.
- **Input/Output (tự động dò).** Vào: `instance`, `value`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Parse, tính phút, `set_snooze_interval`, lưu.
- **Kiến thức cần học.** Input sanitization.
- **Lỗi thường gặp.** Chuỗi rỗng coi 0, tối thiểu 1.
- **Gọi tới trong repo (tự động dò theo tên).** `set_snooze_interval`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1069](../../../sourceCode/FE/side_bar_menu.py#L1069)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu-tf_break"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu.tf_break -->
### `SideBarMenu.tf_break`

`def tf_break(self)`

- **Mục đích.** Proxy tương thích.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Như lớp cũ.
- **Kiến thức cần học.** Adapter.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_TfProxy`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1088](../../../sourceCode/FE/side_bar_menu.py#L1088)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu-tf_break-_tfproxy"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu.tf_break._TfProxy -->
### `SideBarMenu.tf_break._TfProxy`

`class _TfProxy`

- **Mục đích.** Lớp proxy.
- **Input/Output (tự động dò).** Method: `__init__`, `text`, `text`.
- **Luồng xử lý.** Đọc/ghi `break_minutes`.
- **Kiến thức cần học.** Proxy.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1090](../../../sourceCode/FE/side_bar_menu.py#L1090)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu-tf_break-_tfproxy-__init__"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu.tf_break._TfProxy.__init__ -->
### `SideBarMenu.tf_break._TfProxy.__init__`

`def __init__(proxy_self, parent)`

- **Mục đích.** Giữ parent.
- **Input/Output (tự động dò).** Vào: `parent`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Gán.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1091](../../../sourceCode/FE/side_bar_menu.py#L1091)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu-tf_break-_tfproxy-text"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu.tf_break._TfProxy.text -->
### `SideBarMenu.tf_break._TfProxy.text`

`def text(proxy_self)`

- **Mục đích.** Getter.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Chuỗi.
- **Kiến thức cần học.** property.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò, 2).** `tests/test_study_program.py::test_SP09_the_user_can_enter_several_days_for_a_block_course`, `tests/test_study_program.py::test_SP13_ensure_schema_compatibility_adds_study_program_idempotently`
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1094](../../../sourceCode/FE/side_bar_menu.py#L1094)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu-tf_break-_tfproxy-text-2"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu.tf_break._TfProxy.text#2 -->
### `SideBarMenu.tf_break._TfProxy.text#2`

`def text(proxy_self, val)`

- **Mục đích.** Setter.
- **Input/Output (tự động dò).** Vào: `val`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Cập nhật nút.
- **Kiến thức cần học.** property.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò, 2).** `tests/test_study_program.py::test_SP09_the_user_can_enter_several_days_for_a_block_course`, `tests/test_study_program.py::test_SP13_ensure_schema_compatibility_adds_study_program_idempotently`
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1097](../../../sourceCode/FE/side_bar_menu.py#L1097)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu-tf_max_duration"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu.tf_max_duration -->
### `SideBarMenu.tf_max_duration`

`def tf_max_duration(self)`

- **Mục đích.** Proxy khối tối đa.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Như trên.
- **Kiến thức cần học.** Adapter.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_TfProxy`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1107](../../../sourceCode/FE/side_bar_menu.py#L1107)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu-tf_max_duration-_tfproxy"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu.tf_max_duration._TfProxy -->
### `SideBarMenu.tf_max_duration._TfProxy`

`class _TfProxy`

- **Mục đích.** Lớp proxy.
- **Input/Output (tự động dò).** Method: `__init__`, `text`, `text`.
- **Luồng xử lý.** Như trên.
- **Kiến thức cần học.** Proxy.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1109](../../../sourceCode/FE/side_bar_menu.py#L1109)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu-tf_max_duration-_tfproxy-__init__"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu.tf_max_duration._TfProxy.__init__ -->
### `SideBarMenu.tf_max_duration._TfProxy.__init__`

`def __init__(proxy_self, parent)`

- **Mục đích.** Giữ parent.
- **Input/Output (tự động dò).** Vào: `parent`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Gán.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1110](../../../sourceCode/FE/side_bar_menu.py#L1110)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu-tf_max_duration-_tfproxy-text"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu.tf_max_duration._TfProxy.text -->
### `SideBarMenu.tf_max_duration._TfProxy.text`

`def text(proxy_self)`

- **Mục đích.** Getter.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Chuỗi.
- **Kiến thức cần học.** property.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò, 2).** `tests/test_study_program.py::test_SP09_the_user_can_enter_several_days_for_a_block_course`, `tests/test_study_program.py::test_SP13_ensure_schema_compatibility_adds_study_program_idempotently`
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1113](../../../sourceCode/FE/side_bar_menu.py#L1113)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu-tf_max_duration-_tfproxy-text-2"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu.tf_max_duration._TfProxy.text#2 -->
### `SideBarMenu.tf_max_duration._TfProxy.text#2`

`def text(proxy_self, val)`

- **Mục đích.** Setter.
- **Input/Output (tự động dò).** Vào: `val`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Cập nhật nút.
- **Kiến thức cần học.** property.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò, 2).** `tests/test_study_program.py::test_SP09_the_user_can_enter_several_days_for_a_block_course`, `tests/test_study_program.py::test_SP13_ensure_schema_compatibility_adds_study_program_idempotently`
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1116](../../../sourceCode/FE/side_bar_menu.py#L1116)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu-show_time_picker"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu.show_time_picker -->
### `SideBarMenu.show_time_picker`

`def show_time_picker(self, mode)`

- **Mục đích.** Chọn giờ.
- **Input/Output (tự động dò).** Vào: `mode`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Lấy giờ hiện tại từ nhãn nút rồi mở picker.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Đọc trạng thái từ chuỗi nhãn là mong manh.
- **Gọi tới trong repo (tự động dò theo tên).** `Time30mPickerModal`, `on_time_save`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1125](../../../sourceCode/FE/side_bar_menu.py#L1125)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu-on_time_save"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu.on_time_save -->
### `SideBarMenu.on_time_save`

`def on_time_save(self, time_obj, mode)`

- **Mục đích.** Nhận giờ.
- **Input/Output (tự động dò).** Vào: `time_obj`, `mode`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Cập nhật nhãn.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1138](../../../sourceCode/FE/side_bar_menu.py#L1138)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu-set_program"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu.set_program -->
### `SideBarMenu.set_program`

`def set_program(self, value)`

- **Mục đích.** Đặt chương trình học.
- **Input/Output (tự động dò).** Vào: `value`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Chỉ giá trị hợp lệ.
- **Kiến thức cần học.** Whitelist.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1146](../../../sourceCode/FE/side_bar_menu.py#L1146)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu-toggle_program"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu.toggle_program -->
### `SideBarMenu.toggle_program`

`def toggle_program(self, *args)`

- **Mục đích.** Đổi qua lại.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Hai giá trị.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Chỉ lưu server khi bấm Save.
- **Gọi tới trong repo (tự động dò theo tên).** `set_program`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1151](../../../sourceCode/FE/side_bar_menu.py#L1151)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu-_open_tasks_queue"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu._open_tasks_queue -->
### `SideBarMenu._open_tasks_queue`

`def _open_tasks_queue(self, *args)`

- **Mục đích.** Mở hàng đợi.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** `TasksQueueModal`.
- **Kiến thức cần học.** Import trễ.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `TasksQueueModal`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1155](../../../sourceCode/FE/side_bar_menu.py#L1155)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu-show_break_picker"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu.show_break_picker -->
### `SideBarMenu.show_break_picker`

`def show_break_picker(self, *args)`

- **Mục đích.** Picker nghỉ.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** 0..360 bước 15.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1161](../../../sourceCode/FE/side_bar_menu.py#L1161)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu-on_break_save"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu.on_break_save -->
### `SideBarMenu.on_break_save`

`def on_break_save(self, val)`

- **Mục đích.** Lưu giá trị.
- **Input/Output (tự động dò).** Vào: `val`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Nhãn.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1173](../../../sourceCode/FE/side_bar_menu.py#L1173)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu-show_max_duration_picker"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu.show_max_duration_picker -->
### `SideBarMenu.show_max_duration_picker`

`def show_max_duration_picker(self, *args)`

- **Mục đích.** Picker khối.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** 15..720.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1179](../../../sourceCode/FE/side_bar_menu.py#L1179)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu-on_max_duration_save"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu.on_max_duration_save -->
### `SideBarMenu.on_max_duration_save`

`def on_max_duration_save(self, val)`

- **Mục đích.** Lưu.
- **Input/Output (tự động dò).** Vào: `val`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Nhãn.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1191](../../../sourceCode/FE/side_bar_menu.py#L1191)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu-save_preferences"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu.save_preferences -->
### `SideBarMenu.save_preferences`

`def save_preferences(self, instance)`

- **Mục đích.** Lưu cục bộ rồi gửi server.
- **Input/Output (tự động dò).** Vào: `instance`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Parse nhãn; ghi store; POST nếu đăng nhập.
- **Kiến thức cần học.** Local-first.
- **Lỗi thường gặp.** Xung đột cục bộ/server: server thắng khi tải.
- **Gọi tới trong repo (tự động dò theo tên).** `set_program`, `format_api_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1197](../../../sourceCode/FE/side_bar_menu.py#L1197)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu-save_preferences-on_ok"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu.save_preferences.on_ok -->
### `SideBarMenu.save_preferences.on_ok`

`def on_ok(req, res)`

- **Mục đích.** Đồng bộ theo server.
- **Input/Output (tự động dò).** Vào: `req`, `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Cập nhật nhãn và thông báo.
- **Kiến thức cần học.** Reconcile.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `set_program`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1221](../../../sourceCode/FE/side_bar_menu.py#L1221)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu-save_preferences-on_fail"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu.save_preferences.on_fail -->
### `SideBarMenu.save_preferences.on_fail`

`def on_fail(req, res)`

- **Mục đích.** Server từ chối.
- **Input/Output (tự động dò).** Vào: `req`, `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Hiện lỗi 4 s.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `format_api_error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1242](../../../sourceCode/FE/side_bar_menu.py#L1242)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu-save_preferences-on_local_only"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu.save_preferences.on_local_only -->
### `SideBarMenu.save_preferences.on_local_only`

`def on_local_only(req, err)`

- **Mục đích.** Offline.
- **Input/Output (tự động dò).** Vào: `req`, `err`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Thông báo.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không tự đẩy lại sau.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1247](../../../sourceCode/FE/side_bar_menu.py#L1247)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu-load_preferences"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu.load_preferences -->
### `SideBarMenu.load_preferences`

`def load_preferences(self)`

- **Mục đích.** Nạp cục bộ rồi server.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Khóa theo user.
- **Kiến thức cần học.** Cache-then-network.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `exists`, `set_program`, `get_preferences`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1259](../../../sourceCode/FE/side_bar_menu.py#L1259)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu-load_preferences-on_server_pref"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu.load_preferences.on_server_pref -->
### `SideBarMenu.load_preferences.on_server_pref`

`def on_server_pref(req, res)`

- **Mục đích.** Áp tùy chọn server.
- **Input/Output (tự động dò).** Vào: `req`, `res`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Cập nhật UI và store.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `set_program`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1291](../../../sourceCode/FE/side_bar_menu.py#L1291)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu-update_canvas"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu.update_canvas -->
### `SideBarMenu.update_canvas`

`def update_canvas(self, *args)`

- **Mục đích.** Nền.
- **Input/Output (tự động dò).** Vào: `args`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** pos/size.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1316](../../../sourceCode/FE/side_bar_menu.py#L1316)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu-open"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu.open -->
### `SideBarMenu.open`

`def open(self, *args, **kwargs)`

- **Mục đích.** Mở có hiệu ứng, nạp tùy chọn và snooze.
- **Input/Output (tự động dò).** Vào: `args`, `kwargs`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Animate x.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `load_preferences`, `exists`, `_set_expanded`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1320](../../../sourceCode/FE/side_bar_menu.py#L1320)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu-animate_close"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu.animate_close -->
### `SideBarMenu.animate_close`

`def animate_close(self, instance)`

- **Mục đích.** Trượt ra.
- **Input/Output (tự động dò).** Vào: `instance`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Cờ chống lặp.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Như `ChatHistorySideBar.animate_close`.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1343](../../../sourceCode/FE/side_bar_menu.py#L1343)

<a id="sourcecode-fe-side_bar_menu-py-sidebarmenu-on_touch_down"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::SideBarMenu.on_touch_down -->
### `SideBarMenu.on_touch_down`

`def on_touch_down(self, touch)`

- **Mục đích.** Chạm ngoài ô tài khoản thì thu gọn.
- **Input/Output (tự động dò).** Vào: `touch`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Gọi super.
- **Kiến thức cần học.** Event bubbling.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_set_expanded`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1352](../../../sourceCode/FE/side_bar_menu.py#L1352)

<a id="sourcecode-fe-side_bar_menu-py-testapp"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::TestApp -->
### `TestApp`

`class TestApp(MDApp)`

- **Mục đích.** Harness mở sidebar.
- **Input/Output (tự động dò).** Method: `build`.
- **Luồng xử lý.** Khối `__main__`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1365](../../../sourceCode/FE/side_bar_menu.py#L1365)

<a id="sourcecode-fe-side_bar_menu-py-testapp-build"></a>
<!-- def: sourceCode/FE/side_bar_menu.py::TestApp.build -->
### `TestApp.build`

`def build(self)`

- **Mục đích.** Màn có một nút mở sidebar.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Trả screen.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `SideBarMenu`, `add_widget`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/FE/side_bar_menu.py:1366](../../../sourceCode/FE/side_bar_menu.py#L1366)
