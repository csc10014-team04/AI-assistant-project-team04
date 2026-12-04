# Backend services: xếp lịch, kiểm xung đột, parser

[Về mục lục](../README.md) · [Bảng đối chiếu](../90-doi-chieu.md)

> Phần ghi **(tự động dò)** do script sinh từ mã bằng `ast`; phần còn lại viết tay sau khi đọc mã. Sinh lại: `python docs/learning_handbook/tools/build.py`.

## Mục lục trang

- [`sourceCode/BE/services/academic_profile.py`](#sourcecode-be-services-academic_profile-py) (15 định nghĩa)
- [`sourceCode/BE/services/parser.py`](#sourcecode-be-services-parser-py) (45 định nghĩa)
- [`sourceCode/BE/services/proposals.py`](#sourcecode-be-services-proposals-py) (30 định nghĩa)
- [`sourceCode/BE/services/study_program.py`](#sourcecode-be-services-study_program-py) (5 định nghĩa)
- [`sourceCode/BE/services/validator.py`](#sourcecode-be-services-validator-py) (20 định nghĩa)
- [`sourceCode/BE/data/academic_profiles/hcmus_fit_2026_2027.json`](#sourcecode-be-data-academic_profiles-hcmus_fit_2026_2027-json)
- [`sourceCode/BE/data/academic_profiles/hcmus_fit_tcta.json`](#sourcecode-be-data-academic_profiles-hcmus_fit_tcta-json)

<a id="sourcecode-be-services-academic_profile-py"></a>
<!-- file: sourceCode/BE/services/academic_profile.py -->
## `sourceCode/BE/services/academic_profile.py`

**Vai trò.** Đọc hồ sơ học vụ và lịch năm học từ JSON (`sourceCode/BE/data/academic_profiles/`), giải học kỳ, kỳ nghỉ, tiết học thành giờ, và đọc lịch năm học từ PDF. PIC: khoi.

**Biến môi trường:** `ACADEMIC_PROFILES_DIR`. **Phụ thuộc tùy chọn:** `pdfplumber`. **Được dùng bởi:** `services/parser.py`, `validator.py`, `study_program.py`. **Test:** `sourceCode/BE/tests/test_academic_profile.py`.

**Kiến thức:** cấu hình dạng dữ liệu (config-as-data), cache theo process, trích bảng PDF, ô gộp.

- **File:** [sourceCode/BE/services/academic_profile.py](../../../sourceCode/BE/services/academic_profile.py)
- **Được import bởi (tự động dò):** `sourceCode/BE/services/parser.py`, `sourceCode/BE/services/study_program.py`, `sourceCode/BE/services/validator.py`, `sourceCode/BE/tests/test_academic_profile.py`

<a id="sourcecode-be-services-academic_profile-py-get_profiles_dir"></a>
<!-- def: sourceCode/BE/services/academic_profile.py::get_profiles_dir -->
### `get_profiles_dir`

`def get_profiles_dir() -> Path`

- **Mục đích.** Thư mục profile.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `Path`.
- **Luồng xử lý.** Env override hoặc mặc định.
- **Kiến thức cần học.** 12-factor.
- **Lỗi thường gặp.** Docker image phải có thư mục này; kiểm `.dockerignore` và Dockerfile.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/academic_profile.py:26](../../../sourceCode/BE/services/academic_profile.py#L26)

<a id="sourcecode-be-services-academic_profile-py-clear_cache"></a>
<!-- def: sourceCode/BE/services/academic_profile.py::clear_cache -->
### `clear_cache`

`def clear_cache() -> None`

- **Mục đích.** Xóa cache.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `None`.
- **Luồng xử lý.** `_CACHE.clear()`.
- **Kiến thức cần học.** Test isolation.
- **Lỗi thường gặp.** Sửa JSON khi server chạy không có hiệu lực đến khi restart.
- **Gọi tới trong repo (tự động dò theo tên).** `clear`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/academic_profile.py:34](../../../sourceCode/BE/services/academic_profile.py#L34)

<a id="sourcecode-be-services-academic_profile-py-_normalize_text"></a>
<!-- def: sourceCode/BE/services/academic_profile.py::_normalize_text -->
### `_normalize_text`

`def _normalize_text(value: str | None) -> str`

- **Mục đích.** Bỏ dấu, thường hóa.
- **Input/Output (tự động dò).** Vào: `value` (`str | None`). Ra: `str`.
- **Luồng xử lý.** NFKD.
- **Kiến thức cần học.** So khớp từ khóa.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `normalize`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/academic_profile.py:39](../../../sourceCode/BE/services/academic_profile.py#L39)

<a id="sourcecode-be-services-academic_profile-py-normalize_semester_code"></a>
<!-- def: sourceCode/BE/services/academic_profile.py::normalize_semester_code -->
### `normalize_semester_code`

`def normalize_semester_code(raw: str | None) -> str`

- **Mục đích.** Chuẩn mã học kỳ "1/26-27".
- **Input/Output (tự động dò).** Vào: `raw` (`str | None`). Ra: `str`.
- **Luồng xử lý.** Gộp trắng, bỏ trắng quanh `/` và `-`.
- **Kiến thức cần học.** Canonicalization.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/academic_profile.py:47](../../../sourceCode/BE/services/academic_profile.py#L47)

<a id="sourcecode-be-services-academic_profile-py-_load_bundle"></a>
<!-- def: sourceCode/BE/services/academic_profile.py::_load_bundle -->
### `_load_bundle`

`def _load_bundle() -> tuple[dict[str, dict[str, Any]], list[dict[str, Any]]]`

- **Mục đích.** Nạp và phân loại JSON.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `tuple[dict[str, dict[str, Any]], list[dict[str, Any]]]`.
- **Luồng xử lý.** Có `semesters` là calendar; có `profile_id` là profile; file hỏng bị bỏ qua; cache.
- **Kiến thức cần học.** Duck typing trên dữ liệu.
- **Lỗi thường gặp.** JSON sai cú pháp bị bỏ im lặng.
- **Gọi tới trong repo (tự động dò theo tên).** `get_profiles_dir`, `exists`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/academic_profile.py:53](../../../sourceCode/BE/services/academic_profile.py#L53)

<a id="sourcecode-be-services-academic_profile-py-load_profile"></a>
<!-- def: sourceCode/BE/services/academic_profile.py::load_profile -->
### `load_profile`

`def load_profile(profile_id: str='hcmus_fit_tcta') -> dict[str, Any] | None`

- **Mục đích.** Lấy profile theo id.
- **Input/Output (tự động dò).** Vào: `profile_id` (`str`). Ra: `dict[str, Any] | None`.
- **Luồng xử lý.** Mặc định `hcmus_fit_tcta`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Trả `None` khi thiếu.
- **Gọi tới trong repo (tự động dò theo tên).** `_load_bundle`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_academic_profile.py::test_resolve_period_to_clock_supports_integer_and_half_periods`
- **Vị trí.** [sourceCode/BE/services/academic_profile.py:78](../../../sourceCode/BE/services/academic_profile.py#L78)

<a id="sourcecode-be-services-academic_profile-py-load_calendars"></a>
<!-- def: sourceCode/BE/services/academic_profile.py::load_calendars -->
### `load_calendars`

`def load_calendars(profile_id: str | None=None) -> list[dict[str, Any]]`

- **Mục đích.** Danh sách calendar.
- **Input/Output (tự động dò).** Vào: `profile_id` (`str | None`). Ra: `list[dict[str, Any]]`.
- **Luồng xử lý.** Lọc theo profile nếu có.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_load_bundle`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/academic_profile.py:84](../../../sourceCode/BE/services/academic_profile.py#L84)

<a id="sourcecode-be-services-academic_profile-py-resolve_semester_dates"></a>
<!-- def: sourceCode/BE/services/academic_profile.py::resolve_semester_dates -->
### `resolve_semester_dates`

`def resolve_semester_dates(semester_code: str | None, profile_id: str | None=None) -> tuple[str, str] | None`

- **Mục đích.** Mã kỳ ra (bắt đầu, kết thúc dạy).
- **Input/Output (tự động dò).** Vào: `semester_code` (`str | None`), `profile_id` (`str | None`). Ra: `tuple[str, str] | None`.
- **Luồng xử lý.** Duyệt calendar tìm khớp.
- **Kiến thức cần học.** Lookup.
- **Lỗi thường gặp.** Kỳ chưa khai báo trả `None`.
- **Gọi tới trong repo (tự động dò theo tên).** `normalize_semester_code`, `load_calendars`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_academic_profile.py::test_resolve_semester_dates_exact_and_unlisted`
- **Vị trí.** [sourceCode/BE/services/academic_profile.py:92](../../../sourceCode/BE/services/academic_profile.py#L92)

<a id="sourcecode-be-services-academic_profile-py-get_excluded_ranges_for_dates"></a>
<!-- def: sourceCode/BE/services/academic_profile.py::get_excluded_ranges_for_dates -->
### `get_excluded_ranges_for_dates`

`def get_excluded_ranges_for_dates(first_date: date, last_date: date, profile_id: str | None=None) -> list[tuple[date, date]]`

- **Mục đích.** Kỳ nghỉ cần loại khi bung lịch.
- **Input/Output (tự động dò).** Vào: `first_date` (`date`), `last_date` (`date`), `profile_id` (`str | None`). Ra: `list[tuple[date, date]]`.
- **Luồng xử lý.** Khoảng ngắn hơn 28 ngày bỏ qua; chỉ lấy khi cả hai đầu nằm trong một học kỳ.
- **Kiến thức cần học.** Business calendar.
- **Lỗi thường gặp.** Lịch lệch vài ngày ra ngoài kỳ thì không loại ngày nghỉ (khác dung sai 7 ngày ở `study_program`).
- **Gọi tới trong repo (tự động dò theo tên).** `load_calendars`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_academic_profile.py::test_custom_short_class_range_does_not_hit_semester_exclusions`
- **Vị trí.** [sourceCode/BE/services/academic_profile.py:115](../../../sourceCode/BE/services/academic_profile.py#L115)

<a id="sourcecode-be-services-academic_profile-py-_add_minutes_to_hhmm"></a>
<!-- def: sourceCode/BE/services/academic_profile.py::_add_minutes_to_hhmm -->
### `_add_minutes_to_hhmm`

`def _add_minutes_to_hhmm(hhmm: str, delta_minutes: int) -> str`

- **Mục đích.** Cộng phút vào "HH:MM".
- **Input/Output (tự động dò).** Vào: `hhmm` (`str`), `delta_minutes` (`int`). Ra: `str`.
- **Luồng xử lý.** `strptime` + `timedelta`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Quá nửa đêm quay vòng.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/academic_profile.py:157](../../../sourceCode/BE/services/academic_profile.py#L157)

<a id="sourcecode-be-services-academic_profile-py-resolve_period_to_clock"></a>
<!-- def: sourceCode/BE/services/academic_profile.py::resolve_period_to_clock -->
### `resolve_period_to_clock`

`def resolve_period_to_clock(start_period: float, end_period: float, time_system: dict[str, Any]) -> tuple[str, str]`

- **Mục đích.** Tiết (có thể .5) ra giờ.
- **Input/Output (tự động dò).** Vào: `start_period` (`float`), `end_period` (`float`), `time_system` (`dict[str, Any]`). Ra: `tuple[str, str]`.
- **Luồng xử lý.** Kiểm cấu hình; tiết lẻ cộng một phần thời lượng tiết.
- **Kiến thức cần học.** Nội suy trên bảng tiết.
- **Lỗi thường gặp.** Tiết không khai báo ném `ValueError`.
- **Gọi tới trong repo (tự động dò theo tên).** `_add_minutes_to_hhmm`
- **Ném lỗi (tự động dò).** `ValueError(f'Period definition missing for range {start_period}-{end_…`; `ValueError('Fractional periods are disabled in this profile.')`; `ValueError('end_period must be >= start_period.')`; `ValueError('time_system.periods mapping is required for period resolu…`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_academic_profile.py::test_resolve_period_to_clock_supports_integer_and_half_periods`
- **Vị trí.** [sourceCode/BE/services/academic_profile.py:162](../../../sourceCode/BE/services/academic_profile.py#L162)

<a id="sourcecode-be-services-academic_profile-py-_parse_ddmmyyyy_iso"></a>
<!-- def: sourceCode/BE/services/academic_profile.py::_parse_ddmmyyyy_iso -->
### `_parse_ddmmyyyy_iso`

`def _parse_ddmmyyyy_iso(raw: str | None) -> str | None`

- **Mục đích.** `dd/mm/yyyy` ra ISO.
- **Input/Output (tự động dò).** Vào: `raw` (`str | None`). Ra: `str | None`.
- **Luồng xử lý.** Regex + `strptime`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Ngày không hợp lệ trả `None`.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/academic_profile.py:207](../../../sourceCode/BE/services/academic_profile.py#L207)

<a id="sourcecode-be-services-academic_profile-py-_row_note_texts"></a>
<!-- def: sourceCode/BE/services/academic_profile.py::_row_note_texts -->
### `_row_note_texts`

`def _row_note_texts(cohort_cells: list[str | None]) -> str`

- **Mục đích.** Gộp ghi chú một hàng đã bỏ dấu.
- **Input/Output (tự động dò).** Vào: `cohort_cells` (`list[str | None]`). Ra: `str`.
- **Luồng xử lý.** Join các ô.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_normalize_text`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/academic_profile.py:217](../../../sourceCode/BE/services/academic_profile.py#L217)

<a id="sourcecode-be-services-academic_profile-py-extract_semesters_from_calendar_rows"></a>
<!-- def: sourceCode/BE/services/academic_profile.py::extract_semesters_from_calendar_rows -->
### `extract_semesters_from_calendar_rows`

`def extract_semesters_from_calendar_rows(rows: list[list[str | None]], profile: dict[str, Any] | None=None) -> dict[str, dict[str, Any]]`

- **Mục đích.** Từ hàng bảng ra học kỳ, tuần dự trữ, thi, kỳ nghỉ.
- **Input/Output (tự động dò).** Vào: `rows` (`list[list[str | None]]`), `profile` (`dict[str, Any] | None`). Ra: `dict[str, dict[str, Any]]`.
- **Luồng xử lý.** Lọc hàng có ngày; gom theo mã kỳ; dải hàng không mã là nghỉ; tìm từ khóa; mở rộng kỳ thi qua ô gộp; giảng dạy dừng trước dự trữ/thi.
- **Kiến thức cần học.** Heuristic trích bảng bán cấu trúc (DE).
- **Lỗi thường gặp.** Đổi mẫu PDF làm sai ranh giới: luôn kiểm JSON đầu ra bằng mắt.
- **Gọi tới trong repo (tự động dò theo tên).** `load_profile`, `_normalize_text`, `normalize_semester_code`, `_parse_ddmmyyyy_iso`, `_row_note_texts`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_academic_profile.py::test_extract_semesters_from_calendar_rows_matches_2026_2027_json`
- **Vị trí.** [sourceCode/BE/services/academic_profile.py:221](../../../sourceCode/BE/services/academic_profile.py#L221)

<a id="sourcecode-be-services-academic_profile-py-parse_academic_calendar_pdf"></a>
<!-- def: sourceCode/BE/services/academic_profile.py::parse_academic_calendar_pdf -->
### `parse_academic_calendar_pdf`

`def parse_academic_calendar_pdf(file_bytes: bytes, profile: dict[str, Any] | None=None) -> dict[str, Any]`

- **Mục đích.** PDF lịch năm học ra JSON.
- **Input/Output (tự động dò).** Vào: `file_bytes` (`bytes`), `profile` (`dict[str, Any] | None`). Ra: `dict[str, Any]`.
- **Luồng xử lý.** Cần pdfplumber; gom mọi bảng mọi trang; gọi hàm trên.
- **Kiến thức cần học.** PDF table extraction.
- **Lỗi thường gặp.** PDF dạng ảnh không có bảng.
- **Gọi tới trong repo (tự động dò theo tên).** `load_profile`, `extract_semesters_from_calendar_rows`
- **Ném lỗi (tự động dò).** `RuntimeError('pdfplumber is required to parse academic calendar PDFs.…`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/academic_profile.py:349](../../../sourceCode/BE/services/academic_profile.py#L349)

<a id="sourcecode-be-services-parser-py"></a>
<!-- file: sourceCode/BE/services/parser.py -->
## `sourceCode/BE/services/parser.py`

**Vai trò.** Parser thời khóa biểu nhiều định dạng (CSV/TSV/TXT/Markdown, PDF, ảnh OCR) ra hợp đồng `ParseBatchResult`, cách ly dòng lỗi thay vì dừng cả lô. PIC: lam.

**Phụ thuộc:** `models`, `services.academic_profile.resolve_semester_dates`; tùy chọn `pdfplumber`, `Pillow`, `pytesseract` + binary Tesseract (gói ngôn ngữ `vie`, `eng`). **Được dùng bởi:** `routers/ingestion.py`, `services/rag.py`, `services/search_engine.py`.

**Biến môi trường:** `MAX_PDF_PAGES` (20), `OCR_TIMEOUT_SECONDS` (15), `TESSERACT_CMD`.

**Luồng:** `parse_timetable_file` chọn theo đuôi file. PDF: từng trang (bảng -> text -> OCR). Ảnh: dựng lại bảng từ lưới + tọa độ từ OCR, rồi các mức lùi. Văn bản: `parse_timetable_content` nhận diện header theo bí danh, nếu không thì đúng 9 cột. Mọi đường đều kết thúc ở `_parse_and_validate_row`.

**Kiến thức (DE là trọng tâm):** schema mapping theo header alias, data validation, error quarantine, encoding (UTF-8 BOM, latin-1), `csv.Sniffer`, regex thời gian, chuẩn hóa Unicode, magic bytes, xử lý ảnh (ngưỡng pixel, phát hiện lưới), OCR confidence, giới hạn tài nguyên chống file bom.

**Chạy thử:** trong `sourceCode/BE`: `..\..\.venv\Scripts\python.exe -c "from services.parser import parse_timetable_file as p; d=open(r'..\..\database\user_data\samples\timetable_sample.csv','rb').read(); r=p(d,'t.csv'); print(len(r.valid_rows), len(r.invalid_rows))"`.

**Test:** `tests/test_parser_formats.py`, `tests/test_parser_import.py`, `sourceCode/BE/tests/parser_test.py`, `test_audit_fixes.py`.

- **File:** [sourceCode/BE/services/parser.py](../../../sourceCode/BE/services/parser.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/models.py`, `sourceCode/BE/services/academic_profile.py`
- **Được import bởi (tự động dò):** `sourceCode/BE/routers/ingestion.py`, `sourceCode/BE/services/rag.py`, `sourceCode/BE/tests/ingestion_test.py`, `sourceCode/BE/tests/parser_test.py`, `sourceCode/BE/tests/test_academic_profile.py`, `sourceCode/BE/tests/test_audit_fixes.py`, `sourceCode/BE/tests/test_events_and_search_coverage.py`, `tests/bench_pure.py`, `tests/test_be_ingestion_search.py`, `tests/test_parser_formats.py`, `tests/test_parser_import.py`, `tests/test_study_program.py`

<a id="sourcecode-be-services-parser-py-_validate_file_magic_bytes"></a>
<!-- def: sourceCode/BE/services/parser.py::_validate_file_magic_bytes -->
### `_validate_file_magic_bytes`

`def _validate_file_magic_bytes(file_bytes: bytes, extension: str) -> None`

- **Mục đích.** File có đúng chữ ký theo đuôi không.
- **Input/Output (tự động dò).** Vào: `file_bytes` (`bytes`), `extension` (`str`). Ra: `None`.
- **Luồng xử lý.** So các byte đầu của PDF/PNG/JPEG/BMP/WEBP/TIFF; sai thì `ValueError`.
- **Kiến thức cần học.** Không tin tên file/MIME.
- **Lỗi thường gặp.** Đổi đuôi `.jpg` thành `.png` bị từ chối.
- **Ném lỗi (tự động dò).** `ValueError(f'Cannot read image file: invalid or mismatched {ext} sign…`; `ValueError('Failed to read PDF: invalid or mismatched PDF signature.')`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/parser.py:64](../../../sourceCode/BE/services/parser.py#L64)

<a id="sourcecode-be-services-parser-py-_split_line_into_cells"></a>
<!-- def: sourceCode/BE/services/parser.py::_split_line_into_cells -->
### `_split_line_into_cells`

`def _split_line_into_cells(raw_line: str) -> Optional[list[str]]`

- **Mục đích.** Một dòng text thành các ô.
- **Input/Output (tự động dò).** Vào: `raw_line` (`str`). Ra: `Optional[list[str]]`.
- **Luồng xử lý.** Dòng trống/kẻ bảng Markdown: `None`; Markdown theo `|`; tab; `;`; mặc định CSV; lỗi CSV thành `ValueError`.
- **Kiến thức cần học.** Phát hiện delimiter.
- **Lỗi thường gặp.** Dòng có cả `;` và `,` sẽ tách theo phẩy.
- **Ném lỗi (tự động dò).** `ValueError(f'Malformed CSV formatting: {str(csv_err)}')`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/parser.py:287](../../../sourceCode/BE/services/parser.py#L287)

<a id="sourcecode-be-services-parser-py-_is_header_row"></a>
<!-- def: sourceCode/BE/services/parser.py::_is_header_row -->
### `_is_header_row`

`def _is_header_row(cells: list[str]) -> bool`

- **Mục đích.** Có phải dòng header chuẩn.
- **Input/Output (tự động dò).** Vào: `cells` (`list[str]`). Ra: `bool`.
- **Luồng xử lý.** Ô đầu `course_code`, ô hai chứa `title`.
- **Kiến thức cần học.** Header detection.
- **Lỗi thường gặp.** Header tiếng Việt do đường khác xử lý.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/parser.py:345](../../../sourceCode/BE/services/parser.py#L345)

<a id="sourcecode-be-services-parser-py-_parse_time_cell"></a>
<!-- def: sourceCode/BE/services/parser.py::_parse_time_cell -->
### `_parse_time_cell`

`def _parse_time_cell(value: str) -> time`

- **Mục đích.** Chuỗi giờ ra `time`.
- **Input/Output (tự động dò).** Vào: `value` (`str`). Ra: `time`.
- **Luồng xử lý.** Cấm hậu tố múi giờ; AM/PM; `HH:MM`/`HH.MM`; `7h30`; cuối cùng `fromisoformat`.
- **Kiến thức cần học.** Chuẩn hóa định dạng.
- **Lỗi thường gặp.** "24:00" ném lỗi.
- **Ném lỗi (tự động dò).** `ValueError(f'Timezone suffix is not allowed in time cell: {value!r}')`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/parser.py:363](../../../sourceCode/BE/services/parser.py#L363)

<a id="sourcecode-be-services-parser-py-_parse_date_cell"></a>
<!-- def: sourceCode/BE/services/parser.py::_parse_date_cell -->
### `_parse_date_cell`

`def _parse_date_cell(value: str) -> date`

- **Mục đích.** Chuỗi ngày ra `date`.
- **Input/Output (tự động dò).** Vào: `value` (`str`). Ra: `date`.
- **Luồng xử lý.** `YYYY-MM-DD`/`YYYY/MM/DD` hoặc ngày trước `DD/MM/YYYY` (cả `.`, `-`).
- **Kiến thức cần học.** Quy ước day-first của Việt Nam.
- **Lỗi thường gặp.** Dữ liệu Mỹ `MM/DD` bị hiểu sai nhưng vẫn "hợp lệ".
- **Ném lỗi (tự động dò).** `ValueError('Unsupported date format')`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/parser.py:399](../../../sourceCode/BE/services/parser.py#L399)

<a id="sourcecode-be-services-parser-py-_parse_date_range_cell"></a>
<!-- def: sourceCode/BE/services/parser.py::_parse_date_range_cell -->
### `_parse_date_range_cell`

`def _parse_date_range_cell(value: str) -> tuple[date, date] | None`

- **Mục đích.** "ngày -> ngày" trong một ô.
- **Input/Output (tự động dò).** Vào: `value` (`str`). Ra: `tuple[date, date] | None`.
- **Luồng xử lý.** Tách theo `->`, gạch dài, " to ", " đến "; đảo lại nếu ngược.
- **Kiến thức cần học.** Parse khoảng.
- **Lỗi thường gặp.** Gạch nối không có khoảng trắng không được tách (tránh phá ISO date).
- **Gọi tới trong repo (tự động dò theo tên).** `_parse_date_cell`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/parser.py:419](../../../sourceCode/BE/services/parser.py#L419)

<a id="sourcecode-be-services-parser-py-_is_parseable_date_or_range"></a>
<!-- def: sourceCode/BE/services/parser.py::_is_parseable_date_or_range -->
### `_is_parseable_date_or_range`

`def _is_parseable_date_or_range(value: str) -> bool`

- **Mục đích.** Ô có phải ngày hoặc khoảng ngày.
- **Input/Output (tự động dò).** Vào: `value` (`str`). Ra: `bool`.
- **Luồng xử lý.** Kết hợp hai hàm.
- **Kiến thức cần học.** Predicate cho suy kiểu cột.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_parse_date_range_cell`, `_can_parse_date`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/parser.py:430](../../../sourceCode/BE/services/parser.py#L430)

<a id="sourcecode-be-services-parser-py-_normalize_room_cell"></a>
<!-- def: sourceCode/BE/services/parser.py::_normalize_room_cell -->
### `_normalize_room_cell`

`def _normalize_room_cell(value: str) -> str`

- **Mục đích.** Bỏ tiền tố "Phòng", "P.", "@".
- **Input/Output (tự động dò).** Vào: `value` (`str`). Ra: `str`.
- **Luồng xử lý.** Regex đầu chuỗi.
- **Kiến thức cần học.** Chuẩn hóa giá trị.
- **Lỗi thường gặp.** Tên phòng thật bắt đầu bằng "P." bị cắt.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/parser.py:434](../../../sourceCode/BE/services/parser.py#L434)

<a id="sourcecode-be-services-parser-py-_can_parse_date"></a>
<!-- def: sourceCode/BE/services/parser.py::_can_parse_date -->
### `_can_parse_date`

`def _can_parse_date(value: str) -> bool`

- **Mục đích.** Thử parse ngày.
- **Input/Output (tự động dò).** Vào: `value` (`str`). Ra: `bool`.
- **Luồng xử lý.** try/except.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_parse_date_cell`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/parser.py:445](../../../sourceCode/BE/services/parser.py#L445)

<a id="sourcecode-be-services-parser-py-_normalize_kind_token"></a>
<!-- def: sourceCode/BE/services/parser.py::_normalize_kind_token -->
### `_normalize_kind_token`

`def _normalize_kind_token(value: str) -> Optional[CsvRowKind]`

- **Mục đích.** Ánh xạ từ đồng nghĩa ra `CsvRowKind`.
- **Input/Output (tự động dò).** Vào: `value` (`str`). Ra: `Optional[CsvRowKind]`.
- **Luồng xử lý.** Chuẩn hóa nhãn rồi tra bảng.
- **Kiến thức cần học.** Controlled vocabulary.
- **Lỗi thường gặp.** Từ mới trả `None` -> `INVALID_KIND`.
- **Gọi tới trong repo (tự động dò theo tên).** `_normalize_header_label`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/parser.py:453](../../../sourceCode/BE/services/parser.py#L453)

<a id="sourcecode-be-services-parser-py-_parse_and_validate_row"></a>
<!-- def: sourceCode/BE/services/parser.py::_parse_and_validate_row -->
### `_parse_and_validate_row`

`def _parse_and_validate_row(line_number: int, raw_text: str, cells: list[str]) -> tuple[Optional[ParsedCsvRow], Optional[InvalidCsvRow]]`

- **Mục đích.** Cổng kiểm duy nhất cho một dòng 9 ô; trả đúng một trong hai (hợp lệ, lỗi).
- **Input/Output (tự động dò).** Vào: `line_number` (`int`), `raw_text` (`str`), `cells` (`list[str]`). Ra: `tuple[Optional[ParsedCsvRow], Optional[InvalidCsvRow]]`.
- **Luồng xử lý.** Kiểm số cột; chuẩn bị `prefill`; title; kind; weekday; luật deadline; giờ; ngày; suy kind khi trống; CLASS thiếu thứ thì suy; kiểm chéo theo kind.
- **Kiến thức cần học.** Row-level validation, semantic validation, error code.
- **Lỗi thường gặp.** Lớp qua nửa đêm bị coi `INVALID_TIME_RANGE`.
- **Gọi tới trong repo (tự động dò theo tên).** `InvalidCsvRow`, `_normalize_room_cell`, `_invalid`, `_normalize_kind_token`, `_parse_weekday_token`, `_parse_time_cell`, `_parse_date_cell`, `ParsedCsvRow`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/parser.py:476](../../../sourceCode/BE/services/parser.py#L476)

<a id="sourcecode-be-services-parser-py-_parse_and_validate_row-_invalid"></a>
<!-- def: sourceCode/BE/services/parser.py::_parse_and_validate_row._invalid -->
### `_parse_and_validate_row._invalid`

`def _invalid(error_code: str, error_message: str) -> tuple[None, InvalidCsvRow]`

- **Mục đích.** Tạo bản ghi lỗi kèm prefill.
- **Input/Output (tự động dò).** Vào: `error_code` (`str`), `error_message` (`str`). Ra: `tuple[None, InvalidCsvRow]`.
- **Luồng xử lý.** Copy prefill hiện tại.
- **Kiến thức cần học.** Closure.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `InvalidCsvRow`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/parser.py:532](../../../sourceCode/BE/services/parser.py#L532)

<a id="sourcecode-be-services-parser-py-_repair_ocr_rooms"></a>
<!-- def: sourceCode/BE/services/parser.py::_repair_ocr_rooms -->
### `_repair_ocr_rooms`

`def _repair_ocr_rooms(table_rows: list[list[str]]) -> list[list[str]]`

- **Mục đích.** Sửa "(1.23)" thành "(I.23)".
- **Input/Output (tự động dò).** Vào: `table_rows` (`list[list[str]]`). Ra: `list[list[str]]`.
- **Luồng xử lý.** Regex đặc thù phòng HCMUS.
- **Kiến thức cần học.** Post-correction theo miền.
- **Lỗi thường gặp.** Trường khác có tòa "1" thật sẽ bị đổi.
- **Test liên quan (tự động dò, 1).** `tests/test_study_program.py::test_SP06_ocr_cells_of_a_portal_screenshot_are_all_read`
- **Vị trí.** [sourceCode/BE/services/parser.py:714](../../../sourceCode/BE/services/parser.py#L714)

<a id="sourcecode-be-services-parser-py-_normalize_header_label"></a>
<!-- def: sourceCode/BE/services/parser.py::_normalize_header_label -->
### `_normalize_header_label`

`def _normalize_header_label(label: str) -> str`

- **Mục đích.** Chuẩn hóa tên cột.
- **Input/Output (tự động dò).** Vào: `label` (`str`). Ra: `str`.
- **Luồng xử lý.** Bỏ mã SV dính đầu, bỏ dấu, chỉ giữ chữ số; xử lý "lich lt/th" bị dính tiêu đề trang.
- **Kiến thức cần học.** Canonical header.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `normalize`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/parser.py:719](../../../sourceCode/BE/services/parser.py#L719)

<a id="sourcecode-be-services-parser-py-_map_table_headers"></a>
<!-- def: sourceCode/BE/services/parser.py::_map_table_headers -->
### `_map_table_headers`

`def _map_table_headers(header_cells: list[str]) -> dict[str, int]`

- **Mục đích.** Header ra ánh xạ trường -> vị trí.
- **Input/Output (tự động dò).** Vào: `header_cells` (`list[str]`). Ra: `dict[str, int]`.
- **Luồng xử lý.** Tra `_TABLE_HEADER_ALIASES`, giữ cột đầu khi trùng.
- **Kiến thức cần học.** Schema mapping.
- **Lỗi thường gặp.** Alias quá chung ("ten", "to") có thể khớp nhầm.
- **Gọi tới trong repo (tự động dò theo tên).** `_normalize_header_label`
- **Test liên quan (tự động dò, 1).** `tests/test_parser_formats.py::TestAliasedTables.test_header_aliases`
- **Vị trí.** [sourceCode/BE/services/parser.py:738](../../../sourceCode/BE/services/parser.py#L738)

<a id="sourcecode-be-services-parser-py-_is_canonical_nine_column_header"></a>
<!-- def: sourceCode/BE/services/parser.py::_is_canonical_nine_column_header -->
### `_is_canonical_nine_column_header`

`def _is_canonical_nine_column_header(header_cells: list[str]) -> bool`

- **Mục đích.** Đúng header chuẩn 9 cột không.
- **Input/Output (tự động dò).** Vào: `header_cells` (`list[str]`). Ra: `bool`.
- **Luồng xử lý.** So danh sách đã chuẩn hóa.
- **Kiến thức cần học.** Nhánh tương thích ngược.
- **Lỗi thường gặp.** Đảo thứ tự cột thì đi nhánh alias.
- **Gọi tới trong repo (tự động dò theo tên).** `_normalize_header_label`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/parser.py:754](../../../sourceCode/BE/services/parser.py#L754)

<a id="sourcecode-be-services-parser-py-_table_header_is_supported"></a>
<!-- def: sourceCode/BE/services/parser.py::_table_header_is_supported -->
### `_table_header_is_supported`

`def _table_header_is_supported(header_map: dict[str, int]) -> bool`

- **Mục đích.** Header đủ để mô tả lịch không.
- **Input/Output (tự động dò).** Vào: `header_map` (`dict[str, int]`). Ra: `bool`.
- **Luồng xử lý.** Cần title cộng (cột lịch hoặc thứ+giờ).
- **Kiến thức cần học.** Minimal required columns.
- **Lỗi thường gặp.** Bảng thiếu tên môn bị bỏ.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/parser.py:776](../../../sourceCode/BE/services/parser.py#L776)

<a id="sourcecode-be-services-parser-py-_table_cell"></a>
<!-- def: sourceCode/BE/services/parser.py::_table_cell -->
### `_table_cell`

`def _table_cell(row: list[str], header_map: dict[str, int], field_name: str) -> str`

- **Mục đích.** Đọc ô theo tên trường an toàn.
- **Input/Output (tự động dò).** Vào: `row` (`list[str]`), `header_map` (`dict[str, int]`), `field_name` (`str`). Ra: `str`.
- **Luồng xử lý.** Ngoài phạm vi trả rỗng.
- **Kiến thức cần học.** Ragged rows.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/parser.py:796](../../../sourceCode/BE/services/parser.py#L796)

<a id="sourcecode-be-services-parser-py-_parse_weekday_token"></a>
<!-- def: sourceCode/BE/services/parser.py::_parse_weekday_token -->
### `_parse_weekday_token`

`def _parse_weekday_token(token: str) -> Optional[Weekday]`

- **Mục đích.** Token ra `Weekday`.
- **Input/Output (tự động dò).** Vào: `token` (`str`). Ra: `Optional[Weekday]`.
- **Luồng xử lý.** "T 2" gộp; số 2..8 kiểu Việt (2 = thứ Hai, 8 = Chủ nhật); tra `WEEKDAY_LOOKUP`.
- **Kiến thức cần học.** Quy ước thứ tiếng Việt.
- **Lỗi thường gặp.** "THU" là Thursday còn "THU 2" là thứ Hai.
- **Test liên quan (tự động dò, 1).** `tests/test_parser_formats.py::TestScheduleCell.test_weekday_tokens`
- **Vị trí.** [sourceCode/BE/services/parser.py:809](../../../sourceCode/BE/services/parser.py#L809)

<a id="sourcecode-be-services-parser-py-_schedule_entries_from_text"></a>
<!-- def: sourceCode/BE/services/parser.py::_schedule_entries_from_text -->
### `_schedule_entries_from_text`

`def _schedule_entries_from_text(schedule_text: str) -> list[tuple[Optional[Weekday], str, str, Optional[str], Optional[str]]]`

- **Mục đích.** Tách ô lịch nhiều buổi.
- **Input/Output (tự động dò).** Vào: `schedule_text` (`str`). Ra: `list[tuple[Optional[Weekday], str, str, Optional[str], Optional[str]]]`.
- **Luồng xử lý.** Tìm mốc thứ, mỗi đoạn lấy khoảng giờ và phòng; lỗi ghi theo từng buổi.
- **Kiến thức cần học.** Tách một-thành-nhiều (explode).
- **Lỗi thường gặp.** Chữ "Thu" trong tên phòng có thể bị coi là mốc thứ.
- **Gọi tới trong repo (tự động dò theo tên).** `_parse_weekday_token`, `_parse_time_cell`
- **Test liên quan (tự động dò, 3).** `tests/test_parser_formats.py::TestScheduleCell.test_sessions_are_split_and_normalised`, `tests/test_parser_formats.py::TestScheduleCell.test_unreadable_cells_return_an_error_entry_not_an_exception`, `tests/test_parser_formats.py::TestScheduleCell.test_empty_cell_gives_no_entries`
- **Vị trí.** [sourceCode/BE/services/parser.py:833](../../../sourceCode/BE/services/parser.py#L833)

<a id="sourcecode-be-services-parser-py-_parse_timetable_table_rows"></a>
<!-- def: sourceCode/BE/services/parser.py::_parse_timetable_table_rows -->
### `_parse_timetable_table_rows`

`def _parse_timetable_table_rows(table_rows: list[list[str]], import_batch_id: str, line_number_start: int=1, low_confidence_cells: Optional[set[tuple[int, int]]]=None, default_first_date: str='', default_last_date: str='') -> Optional[ParseBatchResult]`

- **Mục đích.** Bảng có header bí danh ra kết quả parse.
- **Input/Output (tự động dò).** Vào: `table_rows` (`list[list[str]]`), `import_batch_id` (`str`), `line_number_start` (`int`), `low_confidence_cells` (`Optional[set[tuple[int, int]]]`), `default_first_date` (`str`), `default_last_date` (`str`). Ra: `Optional[ParseBatchResult]`.
- **Luồng xử lý.** Tìm header trong 6 dòng đầu; nhường đường chuẩn cho header 9 cột; suy cột ngày không nhãn (>= 80% giá trị là ngày); điền xuống ô gộp; bung buổi; giải ngày theo batch default hoặc mã học kỳ; ghi lỗi mơ hồ; kiểm từng buổi.
- **Kiến thức cần học.** Forward fill, type inference, explode, enrichment từ lịch học vụ.
- **Lỗi thường gặp.** Forward fill có thể gán nhầm tên môn khi ô trống thật.
- **Gọi tới trong repo (tự động dò theo tên).** `_map_table_headers`, `_table_header_is_supported`, `_is_canonical_nine_column_header`, `_normalize_header_label`, `_is_parseable_date_or_range`, `_table_cell`, `_schedule_entries_from_text`, `_parse_date_range_cell`, `InvalidCsvRow`, `_parse_date_cell`, `resolve_semester_dates`, `_parse_and_validate_row`, `ParseBatchResult`
- **Test liên quan (tự động dò, 1).** `tests/test_study_program.py::test_SP06_ocr_cells_of_a_portal_screenshot_are_all_read`
- **Vị trí.** [sourceCode/BE/services/parser.py:885](../../../sourceCode/BE/services/parser.py#L885)

<a id="sourcecode-be-services-parser-py-_table_rows_from_text"></a>
<!-- def: sourceCode/BE/services/parser.py::_table_rows_from_text -->
### `_table_rows_from_text`

`def _table_rows_from_text(raw_content: str) -> Optional[list[list[str]]]`

- **Mục đích.** Văn bản ra bảng.
- **Input/Output (tự động dò).** Vào: `raw_content` (`str`). Ra: `Optional[list[list[str]]]`.
- **Luồng xử lý.** Có Markdown thì tách từng dòng, nếu không `_read_delimited_table`.
- **Kiến thức cần học.** Hai chiến lược đọc.
- **Lỗi thường gặp.** Trả `None` để nhánh dòng-đơn xử lý.
- **Gọi tới trong repo (tự động dò theo tên).** `_read_delimited_table`, `_split_line_into_cells`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/parser.py:1178](../../../sourceCode/BE/services/parser.py#L1178)

<a id="sourcecode-be-services-parser-py-_parse_positional_table_rows"></a>
<!-- def: sourceCode/BE/services/parser.py::_parse_positional_table_rows -->
### `_parse_positional_table_rows`

`def _parse_positional_table_rows(table_rows: list[list[str]], import_batch_id: str, default_first_date: str='', default_last_date: str='') -> ParseBatchResult`

- **Mục đích.** Kiểm theo thứ tự 9 cột.
- **Input/Output (tự động dò).** Vào: `table_rows` (`list[list[str]]`), `import_batch_id` (`str`), `default_first_date` (`str`), `default_last_date` (`str`). Ra: `ParseBatchResult`.
- **Luồng xử lý.** Bỏ dòng trống/header; điền ngày mặc định; kiểm.
- **Kiến thức cần học.** Positional schema.
- **Lỗi thường gặp.** `line_number` là chỉ số hàng logic, không phải dòng vật lý khi ô nhiều dòng.
- **Gọi tới trong repo (tự động dò theo tên).** `_is_header_row`, `_table_rows_to_csv`, `_parse_and_validate_row`, `ParseBatchResult`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/parser.py:1203](../../../sourceCode/BE/services/parser.py#L1203)

<a id="sourcecode-be-services-parser-py-_parse_headered_text_table"></a>
<!-- def: sourceCode/BE/services/parser.py::_parse_headered_text_table -->
### `_parse_headered_text_table`

`def _parse_headered_text_table(raw_content: str, import_batch_id: str, default_first_date: str='', default_last_date: str='') -> Optional[ParseBatchResult]`

- **Mục đích.** Thử nhận diện bảng trước khi parse từng dòng.
- **Input/Output (tự động dò).** Vào: `raw_content` (`str`), `import_batch_id` (`str`), `default_first_date` (`str`), `default_last_date` (`str`). Ra: `Optional[ParseBatchResult]`.
- **Luồng xử lý.** Header chuẩn thì positional; header alias thì structured; còn lại positional.
- **Kiến thức cần học.** Strategy dispatch.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_table_rows_from_text`, `_is_canonical_nine_column_header`, `_parse_positional_table_rows`, `_parse_timetable_table_rows`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/parser.py:1246](../../../sourceCode/BE/services/parser.py#L1246)

<a id="sourcecode-be-services-parser-py-parse_timetable_content"></a>
<!-- def: sourceCode/BE/services/parser.py::parse_timetable_content -->
### `parse_timetable_content`

`def parse_timetable_content(raw_content: str, filename: str='', default_first_date: str='', default_last_date: str='') -> ParseBatchResult`

- **Mục đích.** Điểm vào cho text.
- **Input/Output (tự động dò).** Vào: `raw_content` (`str`), `filename` (`str`), `default_first_date` (`str`), `default_last_date` (`str`). Ra: `ParseBatchResult`.
- **Luồng xử lý.** Sinh batch id 16 hex; thử bảng; nếu không thì duyệt từng dòng, cách ly lỗi.
- **Kiến thức cần học.** Batch id, error isolation.
- **Lỗi thường gặp.** Mỗi lần parse sinh batch id mới dù cùng nội dung.
- **Gọi tới trong repo (tự động dò theo tên).** `_parse_headered_text_table`, `_split_line_into_cells`, `InvalidCsvRow`, `_is_header_row`, `_parse_and_validate_row`, `ParseBatchResult`
- **Test liên quan (tự động dò, 18).** `sourceCode/BE/tests/test_academic_profile.py::test_fit_csv_semester_auto_fills_teaching_dates`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_b02_b03_b04_parser_timezone_and_bom_regressions`, `tests/test_be_ingestion_search.py::test_BE21_parser_accepts_clean_csv`, `tests/test_be_ingestion_search.py::test_BE22_parser_isolates_bad_rows_instead_of_crashing`, `tests/test_be_ingestion_search.py::test_BE23_parser_flags_each_kind_of_malformed_row`, `tests/test_be_ingestion_search.py::test_BE24_parser_handles_empty_input_and_vietnamese_text` …
- **Vị trí.** [sourceCode/BE/services/parser.py:1283](../../../sourceCode/BE/services/parser.py#L1283)

<a id="sourcecode-be-services-parser-py-export_valid_rows_to_csv"></a>
<!-- def: sourceCode/BE/services/parser.py::export_valid_rows_to_csv -->
### `export_valid_rows_to_csv`

`def export_valid_rows_to_csv(rows: list[ParsedCsvRow]) -> str`

- **Mục đích.** Xuất CSV chuẩn 9 cột.
- **Input/Output (tự động dò).** Vào: `rows` (`list[ParsedCsvRow]`). Ra: `str`.
- **Luồng xử lý.** `csv.writer`, `lineterminator="\n"`.
- **Kiến thức cần học.** Round-trip.
- **Lỗi thường gặp.** Mở bằng Excel cần UTF-8 BOM để hiện tiếng Việt; hàm không thêm BOM. Ô bắt đầu bằng `=` có nguy cơ CSV injection khi mở trong bảng tính.
- **Test liên quan (tự động dò, 2).** `tests/test_be_ingestion_search.py::test_BE25_export_then_reparse_is_lossless`, `tests/test_parser_formats.py::TestFileDispatch.test_export_round_trip`
- **Vị trí.** [sourceCode/BE/services/parser.py:1362](../../../sourceCode/BE/services/parser.py#L1362)

<a id="sourcecode-be-services-parser-py-_extract_text_from_pdf"></a>
<!-- def: sourceCode/BE/services/parser.py::_extract_text_from_pdf -->
### `_extract_text_from_pdf`

`def _extract_text_from_pdf(file_bytes: bytes) -> str`

- **Mục đích.** PDF ra text.
- **Input/Output (tự động dò).** Vào: `file_bytes` (`bytes`). Ra: `str`.
- **Luồng xử lý.** Cần pdfplumber; kiểm chữ ký, số trang; bảng nối bằng dấu phẩy; phát hiện mật khẩu.
- **Kiến thức cần học.** PDF text layer.
- **Lỗi thường gặp.** Nối bằng `",".join` không quote nên ô có dấu phẩy làm lệch cột (đường này dùng cho RAG).
- **Gọi tới trong repo (tự động dò theo tên).** `_validate_file_magic_bytes`
- **Ném lỗi (tự động dò).** `ValueError('No readable text found in PDF. The file may be scanned or…`; `ValueError(f'Failed to read PDF: {exc_name}: {exc}')`; `ValueError('PDF is password-protected. Please remove the password and…`; `ValueError(f'PDF exceeds the maximum supported limit of {MAX_PDF_PAGE…`; `ImportError('pdfplumber is not installed on the server. Ask the admin…`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/parser.py:1413](../../../sourceCode/BE/services/parser.py#L1413)

<a id="sourcecode-be-services-parser-py-_ocr_with_lang_fallback"></a>
<!-- def: sourceCode/BE/services/parser.py::_ocr_with_lang_fallback -->
### `_ocr_with_lang_fallback`

`def _ocr_with_lang_fallback(ocr_fn: Any, image: Any, **kwargs: Any) -> Any`

- **Mục đích.** OCR thử `vie+eng`, rồi `eng`, rồi mặc định.
- **Input/Output (tự động dò).** Vào: `ocr_fn` (`Any`), `image` (`Any`), `kwargs` (`Any`). Ra: `Any`.
- **Luồng xử lý.** Đặt timeout; thiếu binary thì ném ngay.
- **Kiến thức cần học.** Fallback.
- **Lỗi thường gặp.** Thiếu gói `vie` cho chất lượng thấp mà không báo.
- **Ném lỗi (tự động dò).** `last_exc`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/parser.py:1480](../../../sourceCode/BE/services/parser.py#L1480)

<a id="sourcecode-be-services-parser-py-_prepare_ocr_image"></a>
<!-- def: sourceCode/BE/services/parser.py::_prepare_ocr_image -->
### `_prepare_ocr_image`

`def _prepare_ocr_image(image: Any) -> Any`

- **Mục đích.** Chuẩn bị ảnh.
- **Input/Output (tự động dò).** Vào: `image` (`Any`). Ra: `Any`.
- **Luồng xử lý.** RGB; phóng 2-3 lần ảnh nhỏ, tối đa 4000 px; LANCZOS.
- **Kiến thức cần học.** Tiền xử lý OCR.
- **Lỗi thường gặp.** Ảnh lớn tốn RAM.
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_ocr_line_band_sorting_and_image_upscaling`
- **Vị trí.** [sourceCode/BE/services/parser.py:1498](../../../sourceCode/BE/services/parser.py#L1498)

<a id="sourcecode-be-services-parser-py-_sort_cell_words_by_line"></a>
<!-- def: sourceCode/BE/services/parser.py::_sort_cell_words_by_line -->
### `_sort_cell_words_by_line`

`def _sort_cell_words_by_line(words_in_cell: list[tuple[int, int, int, str]]) -> str`

- **Mục đích.** Sắp từ trong ô đúng thứ tự đọc.
- **Input/Output (tự động dò).** Vào: `words_in_cell` (`list[tuple[int, int, int, str]]`). Ra: `str`.
- **Luồng xử lý.** Gom theo tâm dọc với dung sai theo chiều cao trung vị; trong dòng sắp trái sang phải.
- **Kiến thức cần học.** Layout analysis.
- **Lỗi thường gặp.** Chữ nghiêng/xoay.
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_ocr_line_band_sorting_and_image_upscaling`
- **Vị trí.** [sourceCode/BE/services/parser.py:1525](../../../sourceCode/BE/services/parser.py#L1525)

<a id="sourcecode-be-services-parser-py-_extract_text_from_image"></a>
<!-- def: sourceCode/BE/services/parser.py::_extract_text_from_image -->
### `_extract_text_from_image`

`def _extract_text_from_image(file_bytes: bytes, extension: str='') -> str`

- **Mục đích.** Ảnh ra text.
- **Input/Output (tự động dò).** Vào: `file_bytes` (`bytes`), `extension` (`str`). Ra: `str`.
- **Luồng xử lý.** Kiểm thư viện, chữ ký; OCR; sửa mã môn; rỗng thì đọc theo lưới; lỗi thiếu Tesseract thành `ValueError`.
- **Kiến thức cần học.** OCR pipeline.
- **Lỗi thường gặp.** Quên cài Tesseract (khác với `pip install pytesseract`).
- **Gọi tới trong repo (tự động dò theo tên).** `_validate_file_magic_bytes`, `_prepare_ocr_image`, `_fix_ocr_course_codes`, `_ocr_with_lang_fallback`, `_extract_image_table_rows`
- **Ném lỗi (tự động dò).** `ValueError(f'OCR failed on image: {type(exc).__name__}: {exc}')`; `ValueError('Tesseract OCR engine is not installed on this server. Con…`; `ValueError(f'Cannot read image file: {type(exc).__name__}: {exc}')`; `ImportError('Pillow and pytesseract are not installed on the server. …`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/parser.py:1557](../../../sourceCode/BE/services/parser.py#L1557)

<a id="sourcecode-be-services-parser-py-_grid_line_positions"></a>
<!-- def: sourceCode/BE/services/parser.py::_grid_line_positions -->
### `_grid_line_positions`

`def _grid_line_positions(image: Any, horizontal: bool) -> list[int]`

- **Mục đích.** Tìm đường kẻ bảng.
- **Input/Output (tự động dò).** Vào: `image` (`Any`), `horizontal` (`bool`). Ra: `list[int]`.
- **Luồng xử lý.** Đếm pixel tối trên mỗi hàng/cột, >= 72% chiều dài; gộp vị trí liền kề; thêm biên.
- **Kiến thức cần học.** Projection profile.
- **Lỗi thường gặp.** Vòng lặp Python từng pixel, chậm với ảnh lớn; bảng không kẻ thì thất bại.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/parser.py:1606](../../../sourceCode/BE/services/parser.py#L1606)

<a id="sourcecode-be-services-parser-py-_coordinate_band_index"></a>
<!-- def: sourceCode/BE/services/parser.py::_coordinate_band_index -->
### `_coordinate_band_index`

`def _coordinate_band_index(coordinate: float, boundaries: list[int]) -> Optional[int]`

- **Mục đích.** Tọa độ thuộc ô nào.
- **Input/Output (tự động dò).** Vào: `coordinate` (`float`), `boundaries` (`list[int]`). Ra: `Optional[int]`.
- **Luồng xử lý.** Quét khoảng nửa mở.
- **Kiến thức cần học.** Binning.
- **Lỗi thường gặp.** Ngoài lưới trả `None`.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/parser.py:1658](../../../sourceCode/BE/services/parser.py#L1658)

<a id="sourcecode-be-services-parser-py-_fix_ocr_course_codes"></a>
<!-- def: sourceCode/BE/services/parser.py::_fix_ocr_course_codes -->
### `_fix_ocr_course_codes`

`def _fix_ocr_course_codes(text: str) -> str`

- **Mục đích.** Viết hoa mã môn.
- **Input/Output (tự động dò).** Vào: `text` (`str`). Ra: `str`.
- **Luồng xử lý.** Regex `AA?1234`.
- **Kiến thức cần học.** Post-processing.
- **Lỗi thường gặp.** Chỉ sửa dạng 3 chữ cái + 4-5 số.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/parser.py:1678](../../../sourceCode/BE/services/parser.py#L1678)

<a id="sourcecode-be-services-parser-py-_repair_ocr_weekdays"></a>
<!-- def: sourceCode/BE/services/parser.py::_repair_ocr_weekdays -->
### `_repair_ocr_weekdays`

`def _repair_ocr_weekdays(rows: list[list[str]]) -> list[list[str]]`

- **Mục đích.** "12" trong cột thứ thành "T2".
- **Input/Output (tự động dò).** Vào: `rows` (`list[list[str]]`). Ra: `list[list[str]]`.
- **Luồng xử lý.** Theo dõi cột dưới header "thu/weekday"; sửa mẫu `1|l|I` + 2..7.
- **Kiến thức cần học.** Sửa theo ngữ cảnh cột.
- **Lỗi thường gặp.** Sửa in-place.
- **Gọi tới trong repo (tự động dò theo tên).** `_normalize_header_label`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/parser.py:1687](../../../sourceCode/BE/services/parser.py#L1687)

<a id="sourcecode-be-services-parser-py-_reread_empty_cells"></a>
<!-- def: sourceCode/BE/services/parser.py::_reread_empty_cells -->
### `_reread_empty_cells`

`def _reread_empty_cells(image: Any, rows: list[list[str]], horizontal: list[int], vertical: list[int]) -> None`

- **Mục đích.** OCR lại ô trống nhưng có mực.
- **Input/Output (tự động dò).** Vào: `image` (`Any`), `rows` (`list[list[str]]`), `horizontal` (`list[int]`), `vertical` (`list[int]`). Ra: `None`.
- **Luồng xử lý.** Cắt ô, đo tỉ lệ tối từ histogram, `--psm 7`, tối đa 60 lần.
- **Kiến thức cần học.** Targeted retry.
- **Lỗi thường gặp.** Tăng thời gian xử lý.
- **Gọi tới trong repo (tự động dò theo tên).** `_ocr_with_lang_fallback`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/parser.py:1704](../../../sourceCode/BE/services/parser.py#L1704)

<a id="sourcecode-be-services-parser-py-_extract_image_table_rows"></a>
<!-- def: sourceCode/BE/services/parser.py::_extract_image_table_rows -->
### `_extract_image_table_rows`

`def _extract_image_table_rows(image: Any) -> Optional[tuple[list[list[str]], set[tuple[int, int]]]]`

- **Mục đích.** Dựng bảng từ ảnh.
- **Input/Output (tự động dò).** Vào: `image` (`Any`). Ra: `Optional[tuple[list[list[str]], set[tuple[int, int]]]]`.
- **Luồng xử lý.** Chuẩn bị ảnh; tìm lưới; `image_to_data`; gán từ vào ô theo tâm; ghi ô tin cậy thấp; đọc lại ô trống; sửa lỗi OCR.
- **Kiến thức cần học.** Bounding box, confidence.
- **Lỗi thường gặp.** Không có lưới trả `None`.
- **Gọi tới trong repo (tự động dò theo tên).** `_prepare_ocr_image`, `_grid_line_positions`, `_ocr_with_lang_fallback`, `_coordinate_band_index`, `_sort_cell_words_by_line`, `_reread_empty_cells`, `_fix_ocr_course_codes`, `_repair_ocr_weekdays`
- **Ném lỗi (tự động dò).** `ValueError(f'OCR table extraction failed: {type(error).__name__}: {er…`; `ValueError('Tesseract OCR engine is not installed on this server.')`; `ImportError('Pillow and pytesseract are required to read timetable im…`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/parser.py:1731](../../../sourceCode/BE/services/parser.py#L1731)

<a id="sourcecode-be-services-parser-py-extract_raw_text_from_file"></a>
<!-- def: sourceCode/BE/services/parser.py::extract_raw_text_from_file -->
### `extract_raw_text_from_file`

`def extract_raw_text_from_file(file_bytes: bytes, filename: str) -> str`

- **Mục đích.** Dispatcher trích text thô theo đuôi.
- **Input/Output (tự động dò).** Vào: `file_bytes` (`bytes`), `filename` (`str`). Ra: `str`.
- **Luồng xử lý.** PDF, ảnh, text (UTF-8-sig rồi latin-1); khác thì `ValueError`.
- **Kiến thức cần học.** Encoding fallback.
- **Lỗi thường gặp.** latin-1 không bao giờ lỗi nên file nhị phân đuôi `.txt` ra rác.
- **Gọi tới trong repo (tự động dò theo tên).** `_extract_text_from_pdf`, `_extract_text_from_image`
- **Ném lỗi (tự động dò).** `ValueError(f"Unsupported file type '{ext}'. Accepted formats: .csv, .…`
- **Test liên quan (tự động dò, 3).** `tests/test_parser_formats.py::TestFileDispatch.test_unsupported_types_are_rejected_with_a_clear_message`, `tests/test_parser_formats.py::TestPdf.test_pdf_without_text_is_reported_not_crashed`, `tests/test_parser_formats.py::TestImages.test_ocr_raw_text_contains_the_cells`
- **Vị trí.** [sourceCode/BE/services/parser.py:1824](../../../sourceCode/BE/services/parser.py#L1824)

<a id="sourcecode-be-services-parser-py-_read_delimited_table"></a>
<!-- def: sourceCode/BE/services/parser.py::_read_delimited_table -->
### `_read_delimited_table`

`def _read_delimited_table(raw_content: str) -> list[list[str]]`

- **Mục đích.** Đọc cả tài liệu phân tách, chọn delimiter tốt nhất.
- **Input/Output (tự động dò).** Vào: `raw_content` (`str`). Ra: `list[list[str]]`.
- **Luồng xử lý.** `Sniffer` gợi ý; thử `, \t ;` ở chế độ strict; chấm điểm theo độ nhất quán số cột.
- **Kiến thức cần học.** Dialect detection.
- **Lỗi thường gặp.** File một cột.
- **Gọi tới trong repo (tự động dò theo tên).** `remove`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/parser.py:1868](../../../sourceCode/BE/services/parser.py#L1868)

<a id="sourcecode-be-services-parser-py-_table_rows_to_csv"></a>
<!-- def: sourceCode/BE/services/parser.py::_table_rows_to_csv -->
### `_table_rows_to_csv`

`def _table_rows_to_csv(table_rows: list[list[str]]) -> str`

- **Mục đích.** Bảng ra CSV có quote đúng.
- **Input/Output (tự động dò).** Vào: `table_rows` (`list[list[str]]`). Ra: `str`.
- **Luồng xử lý.** `writer.writerows`.
- **Kiến thức cần học.** Serialization.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò, 1).** `tests/test_parser_formats.py::TestCombine.test_table_rows_to_csv_quotes_commas`
- **Vị trí.** [sourceCode/BE/services/parser.py:1911](../../../sourceCode/BE/services/parser.py#L1911)

<a id="sourcecode-be-services-parser-py-_combine_parse_results"></a>
<!-- def: sourceCode/BE/services/parser.py::_combine_parse_results -->
### `_combine_parse_results`

`def _combine_parse_results(import_batch_id: str, results: list[ParseBatchResult]) -> ParseBatchResult`

- **Mục đích.** Gộp kết quả nhiều trang và đánh lại số dòng.
- **Input/Output (tự động dò).** Vào: `import_batch_id` (`str`), `results` (`list[ParseBatchResult]`). Ra: `ParseBatchResult`.
- **Luồng xử lý.** Sắp theo số dòng cũ, gán tuần tự.
- **Kiến thức cần học.** Merge, surrogate key.
- **Lỗi thường gặp.** Sửa trực tiếp object đầu vào.
- **Gọi tới trong repo (tự động dò theo tên).** `ParseBatchResult`
- **Test liên quan (tự động dò, 3).** `tests/test_parser_formats.py::TestCombine.test_line_numbers_are_renumbered_without_duplicates`, `tests/test_parser_formats.py::TestCombine.test_empty_list`, `tests/test_parser_formats.py::TestCombine.test_result_has_rows`
- **Vị trí.** [sourceCode/BE/services/parser.py:1924](../../../sourceCode/BE/services/parser.py#L1924)

<a id="sourcecode-be-services-parser-py-_result_has_rows"></a>
<!-- def: sourceCode/BE/services/parser.py::_result_has_rows -->
### `_result_has_rows`

`def _result_has_rows(result: ParseBatchResult) -> bool`

- **Mục đích.** Có dòng nào không.
- **Input/Output (tự động dò).** Vào: `result` (`ParseBatchResult`). Ra: `bool`.
- **Luồng xử lý.** bool.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò, 1).** `tests/test_parser_formats.py::TestCombine.test_result_has_rows`
- **Vị trí.** [sourceCode/BE/services/parser.py:1961](../../../sourceCode/BE/services/parser.py#L1961)

<a id="sourcecode-be-services-parser-py-_no_timetable_result"></a>
<!-- def: sourceCode/BE/services/parser.py::_no_timetable_result -->
### `_no_timetable_result`

`def _no_timetable_result(import_batch_id: str, filename: str) -> ParseBatchResult`

- **Mục đích.** Tạo lỗi tường minh khi không thấy lịch.
- **Input/Output (tự động dò).** Vào: `import_batch_id` (`str`), `filename` (`str`). Ra: `ParseBatchResult`.
- **Luồng xử lý.** Một invalid row `NO_TIMETABLE_DETECTED`.
- **Kiến thức cần học.** Không im lặng.
- **Lỗi thường gặp.** Router đổi thành 422.
- **Gọi tới trong repo (tự động dò theo tên).** `ParseBatchResult`, `InvalidCsvRow`
- **Test liên quan (tự động dò, 1).** `tests/test_parser_formats.py::TestCombine.test_no_timetable_result_shape`
- **Vị trí.** [sourceCode/BE/services/parser.py:1971](../../../sourceCode/BE/services/parser.py#L1971)

<a id="sourcecode-be-services-parser-py-_parse_pdf_timetable"></a>
<!-- def: sourceCode/BE/services/parser.py::_parse_pdf_timetable -->
### `_parse_pdf_timetable`

`def _parse_pdf_timetable(file_bytes: bytes, filename: str, default_first_date: str='', default_last_date: str='') -> ParseBatchResult`

- **Mục đích.** PDF ra lịch.
- **Input/Output (tự động dò).** Vào: `file_bytes` (`bytes`), `filename` (`str`), `default_first_date` (`str`), `default_last_date` (`str`). Ra: `ParseBatchResult`.
- **Luồng xử lý.** Mỗi trang: bảng (alias hoặc positional), text, hoặc render 220 dpi rồi OCR; lỗi theo trang thành invalid row; gộp; phát hiện tài liệu không phải lịch.
- **Kiến thức cần học.** Multi-page pipeline, partial failure.
- **Lỗi thường gặp.** Trang scan cần OCR.
- **Gọi tới trong repo (tự động dò theo tên).** `_validate_file_magic_bytes`, `ParseBatchResult`, `InvalidCsvRow`, `_parse_timetable_table_rows`, `_parse_positional_table_rows`, `parse_timetable_content`, `_extract_image_table_rows`, `_result_has_rows`, `_ocr_with_lang_fallback`, `_combine_parse_results`, `_no_timetable_result`
- **Ném lỗi (tự động dò).** `ValueError(f'Failed to read PDF: {type(error).__name__}: {error}')`; `ValueError('PDF is password-protected. Remove its password and upload…`; `ValueError(f'PDF exceeds the maximum supported limit of {MAX_PDF_PAGE…`; `ImportError('pdfplumber is not installed on the server. Install the b…`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_audit_fixes.py::test_a4_a5_ingestion_auth_limits_and_magic_bytes`
- **Vị trí.** [sourceCode/BE/services/parser.py:1993](../../../sourceCode/BE/services/parser.py#L1993)

<a id="sourcecode-be-services-parser-py-parse_timetable_file"></a>
<!-- def: sourceCode/BE/services/parser.py::parse_timetable_file -->
### `parse_timetable_file`

`def parse_timetable_file(file_bytes: bytes, filename: str, default_first_date: str='', default_last_date: str='') -> ParseBatchResult`

- **Mục đích.** Điểm vào cho file upload.
- **Input/Output (tự động dò).** Vào: `file_bytes` (`bytes`), `filename` (`str`), `default_first_date` (`str`), `default_last_date` (`str`). Ra: `ParseBatchResult`.
- **Luồng xử lý.** PDF; ảnh (lưới trước, text sau, kiểm có phải lịch); còn lại trích text rồi parse.
- **Kiến thức cần học.** Chuỗi fallback.
- **Lỗi thường gặp.** Đuôi `.xlsx` không được hỗ trợ dù profile có liệt kê.
- **Gọi tới trong repo (tự động dò theo tên).** `_parse_pdf_timetable`, `_validate_file_magic_bytes`, `_extract_image_table_rows`, `_repair_ocr_rooms`, `_parse_timetable_table_rows`, `_parse_positional_table_rows`, `_extract_text_from_image`, `parse_timetable_content`, `_no_timetable_result`, `extract_raw_text_from_file`
- **Ném lỗi (tự động dò).** `ValueError(f'Cannot read image file: {type(error).__name__}: {error}')`; `ImportError('Pillow and pytesseract are required to read timetable im…`
- **Test liên quan (tự động dò, 15).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_b02_b03_b04_parser_timezone_and_bom_regressions`, `tests/test_parser_formats.py::TestFileDispatch.test_plain_text_extensions_are_accepted`, `tests/test_parser_formats.py::TestFileDispatch.test_latin1_fallback_decodes_legacy_files`, `tests/test_parser_formats.py::TestFileDispatch.test_empty_file`, `tests/test_parser_formats.py::TestPdf.test_text_layer_pdf_with_csv_lines`, `tests/test_parser_formats.py::TestPdf.test_ruled_table_pdf_canonical_header` …
- **Vị trí.** [sourceCode/BE/services/parser.py:2159](../../../sourceCode/BE/services/parser.py#L2159)

<a id="sourcecode-be-services-proposals-py"></a>
<!-- file: sourceCode/BE/services/proposals.py -->
## `sourceCode/BE/services/proposals.py`

**Vai trò.** Trái tim nghiệp vụ xếp lịch: tìm và chấm điểm khung giờ, chia nhỏ task, vòng đời proposal, tạo event + reminder, hàng đợi ưu tiên cho xếp hàng loạt. PIC: lam.

**Phụ thuộc:** `services.search_engine` (`find_user_free_slots`, `_build_sleep_intervals`), `services.validator`, `database`, `models`. **Được dùng bởi:** `routers/proposals.py`, `routers/tasks.py`, `routers/assistant.py`.

**Quy ước:** service chỉ `flush`, router `commit`. Giữ tham số `now` tùy chọn để test xác định (AGENTS.md 10.6).

**Hằng số:** nhắc 30 phút; cửa sổ 7 ngày; bước 15 phút; khối tối thiểu 30; tối đa 6 mảnh; cho phép trễ 15 phút.

**Kiến thức (thuật toán):** quét lưới, khóa sắp xếp ghép, trừ khoảng (interval subtraction), đệ quy tham lam, optimistic concurrency bằng `UPDATE ... WHERE status=...` rồi đếm `rowcount`.

**Test:** `tests/test_proposal_state_machine.py`, `test_split_task.py`, `test_priority_queue.py`, `test_scheduling_engine.py`, `test_free_slots_accuracy.py`.

- **File:** [sourceCode/BE/services/proposals.py](../../../sourceCode/BE/services/proposals.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/services/nlu.py`, `sourceCode/BE/services/search_engine.py`, `sourceCode/BE/services/validator.py`
- **Được import bởi (tự động dò):** `sourceCode/BE/routers/assistant.py`, `sourceCode/BE/routers/proposals.py`, `sourceCode/BE/routers/tasks.py`, `sourceCode/BE/tests/test_assistant_reminders_api.py`, `sourceCode/BE/tests/test_audit_fixes.py`, `sourceCode/BE/tests/test_events_and_search_coverage.py`, `tests/test_be_scheduling.py`, `tests/test_priority_queue.py`, `tests/test_release_blockers.py`, `tests/test_scheduling_engine.py`, `tests/test_security_and_ops.py`, `tests/test_split_task.py`

<a id="sourcecode-be-services-proposals-py-proposalerror"></a>
<!-- def: sourceCode/BE/services/proposals.py::ProposalError -->
### `ProposalError`

`class ProposalError(Exception)`

- **Mục đích.** Lỗi nghiệp vụ mang mã HTTP.
- **Input/Output (tự động dò).** Method: `__init__`.
- **Luồng xử lý.** `status_code`, `detail`.
- **Kiến thức cần học.** Tách domain error khỏi framework.
- **Lỗi thường gặp.** Raise `HTTPException` trong service làm khó tái sử dụng.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/proposals.py:41](../../../sourceCode/BE/services/proposals.py#L41)

<a id="sourcecode-be-services-proposals-py-proposalerror-__init__"></a>
<!-- def: sourceCode/BE/services/proposals.py::ProposalError.__init__ -->
### `ProposalError.__init__`

`def __init__(self, status_code: int, detail: str)`

- **Mục đích.** Khởi tạo lỗi.
- **Input/Output (tự động dò).** Vào: `status_code` (`int`), `detail` (`str`). Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Gọi `super` với detail.
- **Kiến thức cần học.** Exception tùy biến.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/proposals.py:44](../../../sourceCode/BE/services/proposals.py#L44)

<a id="sourcecode-be-services-proposals-py-confirmresult"></a>
<!-- def: sourceCode/BE/services/proposals.py::ConfirmResult -->
### `ConfirmResult`

`class ConfirmResult`

- **Mục đích.** Gói kết quả xác nhận.
- **Input/Output (tự động dò).** Trường: `proposal: Proposal`, `events: list[Event]`, `reminders: list[Reminder]`.
- **Luồng xử lý.** proposal, events, reminders (cùng thứ tự).
- **Kiến thức cần học.** Dataclass kết quả.
- **Lỗi thường gặp.** Đảo thứ tự list làm router ghép sai.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/proposals.py:50](../../../sourceCode/BE/services/proposals.py#L50)

<a id="sourcecode-be-services-proposals-py-_slots_of"></a>
<!-- def: sourceCode/BE/services/proposals.py::_slots_of -->
### `_slots_of`

`def _slots_of(proposal: Proposal) -> list[TimeSlot]`

- **Mục đích.** Mọi khối giờ của proposal.
- **Input/Output (tự động dò).** Vào: `proposal` (`Proposal`). Ra: `list[TimeSlot]`.
- **Luồng xử lý.** Khối chính + `extra_slots_json`, giờ VN.
- **Kiến thức cần học.** Lưu cấu trúc phụ trong cột JSON.
- **Lỗi thường gặp.** Khối chính lưu UTC trong cột, còn JSON lưu ISO có offset: hai quy ước khác nhau.
- **Gọi tới trong repo (tự động dò theo tên).** `TimeSlot`, `from_db_to_vn`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/proposals.py:56](../../../sourceCode/BE/services/proposals.py#L56)

<a id="sourcecode-be-services-proposals-py-_search_window"></a>
<!-- def: sourceCode/BE/services/proposals.py::_search_window -->
### `_search_window`

`def _search_window(nlu: NluResult, now_vn: datetime, fallback_start: date | None=None) -> tuple[datetime, datetime]`

- **Mục đích.** Đổi cửa sổ ngày của NLU thành datetime.
- **Input/Output (tự động dò).** Vào: `nlu` (`NluResult`), `now_vn` (`datetime`), `fallback_start` (`date | None`). Ra: `tuple[datetime, datetime]`.
- **Luồng xử lý.** Khi ngày chỉ là mặc định và đang reschedule thì lấy từ ngày của đề xuất cũ; end loại trừ (0h hôm sau); start không ở quá khứ (làm tròn 15 phút).
- **Kiến thức cần học.** Khoảng nửa mở.
- **Lỗi thường gặp.** Cửa sổ hoàn toàn quá khứ cho `start > end`.
- **Gọi tới trong repo (tự động dò theo tên).** `round_up_to_15m`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/proposals.py:64](../../../sourceCode/BE/services/proposals.py#L64)

<a id="sourcecode-be-services-proposals-py-_score"></a>
<!-- def: sourceCode/BE/services/proposals.py::_score -->
### `_score`

`def _score(candidate: TimeSlot, prefer: str | None, avoid: str | None) -> float`

- **Mục đích.** Điểm một khung (thấp hơn là tốt).
- **Input/Output (tự động dò).** Vào: `candidate` (`TimeSlot`), `prefer` (`str | None`), `avoid` (`str | None`). Ra: `float`.
- **Luồng xử lý.** 0 buổi ưa thích (nằm trọn), 1 giờ 8-21h, 2 ngoài đó, 3 chạm buổi cần tránh.
- **Kiến thức cần học.** Hàm chi phí heuristic.
- **Lỗi thường gặp.** Đổi thang điểm ảnh hưởng thứ tự gợi ý và test.
- **Test liên quan (tự động dò, 1).** `tests/test_security_and_ops.py::test_SO09_avoiding_the_evening_counts_any_overlap`
- **Vị trí.** [sourceCode/BE/services/proposals.py:77](../../../sourceCode/BE/services/proposals.py#L77)

<a id="sourcecode-be-services-proposals-py-_parse_hhmm_minutes"></a>
<!-- def: sourceCode/BE/services/proposals.py::_parse_hhmm_minutes -->
### `_parse_hhmm_minutes`

`def _parse_hhmm_minutes(hhmm: str) -> int`

- **Mục đích.** "HH:MM" thành phút.
- **Input/Output (tự động dò).** Vào: `hhmm` (`str`). Ra: `int`.
- **Luồng xử lý.** Tách và tính.
- **Kiến thức cần học.** Biểu diễn giờ bằng số nguyên.
- **Lỗi thường gặp.** Chuỗi sai định dạng ném `ValueError`.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/proposals.py:94](../../../sourceCode/BE/services/proposals.py#L94)

<a id="sourcecode-be-services-proposals-py-_pick_slot"></a>
<!-- def: sourceCode/BE/services/proposals.py::_pick_slot -->
### `_pick_slot`

`def _pick_slot(gaps: list[TimeSlot], duration: int, prefer: str | None, avoid: str | None, excluded: list[TimeSlot], want_start: str | None=None, want_end: str | None=None) -> TimeSlot | None`

- **Mục đích.** Chọn một khối liên tục tốt nhất.
- **Input/Output (tự động dò).** Vào: `gaps` (`list[TimeSlot]`), `duration` (`int`), `prefer` (`str | None`), `avoid` (`str | None`), `excluded` (`list[TimeSlot]`), `want_start` (`str | None`), `want_end` (`str | None`). Ra: `TimeSlot | None`.
- **Luồng xử lý.** Trượt cửa sổ bước 15 phút trên mỗi khoảng trống; nếu có khung giờ yêu cầu thì bắt nằm trong (hoặc khớp đúng khi qua đêm) và ưu tiên khớp giờ bắt đầu; bỏ khối trùng `excluded`; so khóa `(điểm, start)`.
- **Kiến thức cần học.** Sliding window; tuple comparison.
- **Lỗi thường gặp.** Chỉ có một trong hai đầu khung giờ thì trả `None`.
- **Gọi tới trong repo (tự động dò theo tên).** `_parse_hhmm_minutes`, `TimeSlot`, `overlaps`, `_score`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/proposals.py:99](../../../sourceCode/BE/services/proposals.py#L99)

<a id="sourcecode-be-services-proposals-py-_clip_gaps_to_clock_window"></a>
<!-- def: sourceCode/BE/services/proposals.py::_clip_gaps_to_clock_window -->
### `_clip_gaps_to_clock_window`

`def _clip_gaps_to_clock_window(gaps: list[TimeSlot], want_start: str, want_end: str) -> list[TimeSlot]`

- **Mục đích.** Giao khoảng trống với khung giờ hằng ngày.
- **Input/Output (tự động dò).** Vào: `gaps` (`list[TimeSlot]`), `want_start` (`str`), `want_end` (`str`). Ra: `list[TimeSlot]`.
- **Luồng xử lý.** Duyệt từng ngày, hỗ trợ qua đêm.
- **Kiến thức cần học.** Interval intersection.
- **Lỗi thường gặp.** Phần qua đêm bắt đầu từ ngày trước khoảng trống không được xét.
- **Gọi tới trong repo (tự động dò theo tên).** `TimeSlot`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/proposals.py:152](../../../sourceCode/BE/services/proposals.py#L152)

<a id="sourcecode-be-services-proposals-py-_subtract"></a>
<!-- def: sourceCode/BE/services/proposals.py::_subtract -->
### `_subtract`

`def _subtract(gaps: list[TimeSlot], excluded: list[TimeSlot]) -> list[TimeSlot]`

- **Mục đích.** Trừ các khoảng bị loại khỏi khoảng trống.
- **Input/Output (tự động dò).** Vào: `gaps` (`list[TimeSlot]`), `excluded` (`list[TimeSlot]`). Ra: `list[TimeSlot]`.
- **Luồng xử lý.** Với mỗi excluded, cắt mỗi gap thành tối đa 2 mảnh.
- **Kiến thức cần học.** Interval subtraction O(n*m).
- **Lỗi thường gặp.** Mảnh sau cắt có thể lệch lưới hoặc quá ngắn.
- **Gọi tới trong repo (tự động dò theo tên).** `overlaps`, `TimeSlot`
- **Test liên quan (tự động dò, 3).** `tests/test_scheduling_engine.py::test_ENG14_subtract_removes_excluded_slot`, `tests/test_scheduling_engine.py::test_ENG15_subtract_non_overlapping_no_change`, `tests/test_scheduling_engine.py::test_ENG16_subtract_full_coverage_gives_empty`
- **Vị trí.** [sourceCode/BE/services/proposals.py:172](../../../sourceCode/BE/services/proposals.py#L172)

<a id="sourcecode-be-services-proposals-py-split_task"></a>
<!-- def: sourceCode/BE/services/proposals.py::split_task -->
### `split_task`

`def split_task(gaps: list[TimeSlot], remaining: int, cap: int, min_block: int=MIN_BLOCK_MIN, depth: int=0, *, min_break: int=0, slot_step: int=15) -> list[TimeSlot] | None`

- **Mục đích.** Chia task thành nhiều khối.
- **Input/Output (tự động dò).** Vào: `gaps` (`list[TimeSlot]`), `remaining` (`int`), `cap` (`int`), `min_block` (`int`), `depth` (`int`), `min_break` (`int`), `slot_step` (`int`). Ra: `list[TimeSlot] | None`.
- **Luồng xử lý.** Đệ quy: chọn mảnh lớn nhất (<= cap), tránh để đuôi < `min_block`; chừa giờ nghỉ quanh mảnh (làm tròn lên bội bước); quá 6 mảnh hoặc không đủ chỗ thì `None`.
- **Kiến thức cần học.** Greedy + đệ quy, không quay lui toàn phần nên có thể bỏ sót nghiệm.
- **Lỗi thường gặp.** Quên `min_break` tạo các khối dính nhau.
- **Gọi tới trong repo (tự động dò theo tên).** `duration_minutes`, `TimeSlot`, `_subtract`
- **Test liên quan (tự động dò, 32).** `sourceCode/BE/tests/test_assistant_reminders_api.py::test_split_task_and_batch_respect_min_break_between_max_blocks`, `tests/test_be_scheduling.py::test_SC01_split_uses_two_small_gaps_when_no_gap_is_long_enough`, `tests/test_be_scheduling.py::test_SC02_split_respects_the_longest_block_cap`, `tests/test_be_scheduling.py::test_SC03_split_avoids_a_tiny_last_piece`, `tests/test_be_scheduling.py::test_SC04_split_fails_when_free_time_is_not_enough_and_never_overlaps`, `tests/test_scheduling_engine.py::test_ENG08_split_task_two_pieces` …
- **Vị trí.** [sourceCode/BE/services/proposals.py:189](../../../sourceCode/BE/services/proposals.py#L189)

<a id="sourcecode-be-services-proposals-py-_ancestor_slots"></a>
<!-- def: sourceCode/BE/services/proposals.py::_ancestor_slots -->
### `_ancestor_slots`

`def _ancestor_slots(db: Session, owner_id: int, proposal: Proposal) -> list[TimeSlot]`

- **Mục đích.** Mọi khung đã đề xuất trong chuỗi reschedule.
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `owner_id` (`int`), `proposal` (`Proposal`). Ra: `list[TimeSlot]`.
- **Luồng xử lý.** Đi theo `parent_id`, lọc owner, chống vòng bằng `seen`.
- **Kiến thức cần học.** Duyệt danh sách liên kết trong DB.
- **Lỗi thường gặp.** Một truy vấn mỗi tổ tiên.
- **Gọi tới trong repo (tự động dò theo tên).** `_slots_of`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/proposals.py:236](../../../sourceCode/BE/services/proposals.py#L236)

<a id="sourcecode-be-services-proposals-py-get_proposal"></a>
<!-- def: sourceCode/BE/services/proposals.py::get_proposal -->
### `get_proposal`

`def get_proposal(db: Session, owner_id: int, proposal_id: int) -> Proposal`

- **Mục đích.** Lấy proposal theo owner.
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `owner_id` (`int`), `proposal_id` (`int`). Ra: `Proposal`.
- **Luồng xử lý.** Không có thì `ProposalError(404)`.
- **Kiến thức cần học.** Anti-IDOR.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `ProposalError`
- **Ném lỗi (tự động dò).** `ProposalError(404, 'proposal not found')`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/proposals.py:252](../../../sourceCode/BE/services/proposals.py#L252)

<a id="sourcecode-be-services-proposals-py-_require_live_task"></a>
<!-- def: sourceCode/BE/services/proposals.py::_require_live_task -->
### `_require_live_task`

`def _require_live_task(proposal: Proposal) -> None`

- **Mục đích.** Task đã soft delete thì cấm thao tác.
- **Input/Output (tự động dò).** Vào: `proposal` (`Proposal`). Ra: `None`.
- **Luồng xử lý.** Kiểm `deleted_at`.
- **Kiến thức cần học.** Toàn vẹn tham chiếu mềm.
- **Lỗi thường gặp.** Soft delete không kích hoạt cascade của DB.
- **Gọi tới trong repo (tự động dò theo tên).** `ProposalError`
- **Ném lỗi (tự động dò).** `ProposalError(404, 'task was deleted')`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/proposals.py:260](../../../sourceCode/BE/services/proposals.py#L260)

<a id="sourcecode-be-services-proposals-py-_is_past"></a>
<!-- def: sourceCode/BE/services/proposals.py::_is_past -->
### `_is_past`

`def _is_past(start: datetime, now: datetime | None=None) -> bool`

- **Mục đích.** Giờ bắt đầu đã qua quá dung sai chưa.
- **Input/Output (tự động dò).** Vào: `start` (`datetime`), `now` (`datetime | None`). Ra: `bool`.
- **Luồng xử lý.** So với `now` (hoặc hiện tại) trừ 15 phút.
- **Kiến thức cần học.** Time hook cho test.
- **Lỗi thường gặp.** Bỏ tham số `now` làm test phụ thuộc đồng hồ.
- **Gọi tới trong repo (tự động dò theo tên).** `_to_vn_aware`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/proposals.py:266](../../../sourceCode/BE/services/proposals.py#L266)

<a id="sourcecode-be-services-proposals-py-list_pending_proposals"></a>
<!-- def: sourceCode/BE/services/proposals.py::list_pending_proposals -->
### `list_pending_proposals`

`def list_pending_proposals(db: Session, owner_id: int) -> list[Proposal]`

- **Mục đích.** Đề xuất còn chờ.
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `owner_id` (`int`). Ra: `list[Proposal]`.
- **Luồng xử lý.** JOIN task, lọc owner hai phía, task còn sống, `PROPOSED`, chưa quá hạn; sắp theo giờ.
- **Kiến thức cần học.** SQLAlchemy join.
- **Lỗi thường gặp.** Bản ghi cũ vẫn giữ status PROPOSED trong DB.
- **Gọi tới trong repo (tự động dò theo tên).** `to_db_utc`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/proposals.py:272](../../../sourceCode/BE/services/proposals.py#L272)

<a id="sourcecode-be-services-proposals-py-create_proposal"></a>
<!-- def: sourceCode/BE/services/proposals.py::create_proposal -->
### `create_proposal`

`def create_proposal(db: Session, owner_id: int, nlu: NluResult, prompt: str, now: datetime, parent: Proposal | None=None, task: Task | None=None, extra_excluded: list[TimeSlot] | None=None) -> Proposal | None`

- **Mục đích.** Tạo đề xuất (AI không ghi events).
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `owner_id` (`int`), `nlu` (`NluResult`), `prompt` (`str`), `now` (`datetime`), `parent` (`Proposal | None`), `task` (`Task | None`), `extra_excluded` (`list[TimeSlot] | None`). Ra: `Proposal | None`.
- **Luồng xử lý.** Kế thừa ngữ cảnh khi reschedule (chỉ đổi tên thì giữ nguyên giờ; đổi tên/thời lượng thì task mới); loại khung tổ tiên và khung đã hứa; lấy khoảng trống; có khung giờ yêu cầu thì ép trong khung, nếu không thì chọn khối, không được thì chia; tạo Task khi cần; ghi rationale; `flush`. Không chỗ thì `None`.
- **Kiến thức cần học.** Điều phối nhiều quy tắc; JSON column.
- **Lỗi thường gặp.** Việc đánh dấu parent `RESCHEDULED` là trách nhiệm của caller (router assistant).
- **Gọi tới trong repo (tự động dò theo tên).** `ensure_aware`, `_require_live_task`, `Task`, `Proposal`, `_ancestor_slots`, `from_db_to_vn`, `ProposalError`, `_search_window`, `find_user_free_slots`, `_subtract`, `_pick_slot`, `_clip_gaps_to_clock_window`, `split_task`, `to_db_utc`
- **Ném lỗi (tự động dò).** `ProposalError(422, 'duration_minutes must be positive')`
- **Test liên quan (tự động dò, 2).** `sourceCode/BE/tests/test_assistant_reminders_api.py::test_split_task_and_batch_respect_min_break_between_max_blocks`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_reschedule_title_change_and_patch_proposal`
- **Vị trí.** [sourceCode/BE/services/proposals.py:288](../../../sourceCode/BE/services/proposals.py#L288)

<a id="sourcecode-be-services-proposals-py-_validate_slots_against_calendar"></a>
<!-- def: sourceCode/BE/services/proposals.py::_validate_slots_against_calendar -->
### `_validate_slots_against_calendar`

`def _validate_slots_against_calendar(db: Session, owner_id: int, slots: list[TimeSlot]) -> None`

- **Mục đích.** Ném 409 nếu trùng.
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `owner_id` (`int`), `slots` (`list[TimeSlot]`). Ra: `None`.
- **Luồng xử lý.** `find_conflicting_events`.
- **Kiến thức cần học.** Guard dùng chung.
- **Lỗi thường gặp.** Không tự khóa lịch.
- **Gọi tới trong repo (tự động dò theo tên).** `find_conflicting_events`, `ProposalError`
- **Ném lỗi (tự động dò).** `ProposalError(409, f"time slot conflicts with: {', '.join(sorted({e.t…`
- **Test liên quan (tự động dò, 1).** `tests/test_release_blockers.py::test_RB04_two_parallel_accepts_of_the_same_slot_book_it_once`
- **Vị trí.** [sourceCode/BE/services/proposals.py:462](../../../sourceCode/BE/services/proposals.py#L462)

<a id="sourcecode-be-services-proposals-py-_sanitize_proposal_title"></a>
<!-- def: sourceCode/BE/services/proposals.py::_sanitize_proposal_title -->
### `_sanitize_proposal_title`

`def _sanitize_proposal_title(title: str) -> str`

- **Mục đích.** Làm sạch tiêu đề.
- **Input/Output (tự động dò).** Vào: `title` (`str`). Ra: `str`.
- **Luồng xử lý.** Bỏ ký tự điều khiển; 1..255.
- **Kiến thức cần học.** Input sanitization.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `ProposalError`
- **Ném lỗi (tự động dò).** `ProposalError(422, 'title must be 1..255 characters')`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/proposals.py:469](../../../sourceCode/BE/services/proposals.py#L469)

<a id="sourcecode-be-services-proposals-py-_to_vn_aware"></a>
<!-- def: sourceCode/BE/services/proposals.py::_to_vn_aware -->
### `_to_vn_aware`

`def _to_vn_aware(dt: datetime) -> datetime`

- **Mục đích.** Chuẩn hóa múi giờ.
- **Input/Output (tự động dò).** Vào: `dt` (`datetime`). Ra: `datetime`.
- **Luồng xử lý.** Naive coi là VN.
- **Kiến thức cần học.** Quy ước đầu vào.
- **Lỗi thường gặp.** Nhầm với dữ liệu DB naive UTC.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/proposals.py:476](../../../sourceCode/BE/services/proposals.py#L476)

<a id="sourcecode-be-services-proposals-py-update_proposal"></a>
<!-- def: sourceCode/BE/services/proposals.py::update_proposal -->
### `update_proposal`

`def update_proposal(db: Session, owner_id: int, proposal_id: int, title: str | None=None, duration_minutes: int | None=None, start_time: datetime | None=None, end_time: datetime | None=None, now: datetime | None=None) -> Proposal`

- **Mục đích.** Sửa trực tiếp proposal đang chờ.
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `owner_id` (`int`), `proposal_id` (`int`), `title` (`str | None`), `duration_minutes` (`int | None`), `start_time` (`datetime | None`), `end_time` (`datetime | None`), `now` (`datetime | None`). Ra: `Proposal`.
- **Luồng xử lý.** Kiểm trạng thái; đổi title (sửa trên task); đổi giờ/thời lượng thì kiểm 15..720, không quá khứ, không trùng; xóa `extra_slots_json`.
- **Kiến thức cần học.** PATCH nghiệp vụ.
- **Lỗi thường gặp.** Sửa title của task dùng chung ảnh hưởng mọi proposal cùng task; sửa giờ làm mất các khối đã chia.
- **Gọi tới trong repo (tự động dò theo tên).** `get_proposal`, `ProposalError`, `_require_live_task`, `_sanitize_proposal_title`, `_to_vn_aware`, `from_db_to_vn`, `_is_past`, `_validate_slots_against_calendar`, `TimeSlot`, `to_db_utc`
- **Ném lỗi (tự động dò).** `ProposalError(422, 'start time must not be in the past')`; `ProposalError(422, 'invalid proposal time range (must be 15..720 minu…`; `ProposalError(409, f'proposal is already {proposal.status.value}')`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/proposals.py:480](../../../sourceCode/BE/services/proposals.py#L480)

<a id="sourcecode-be-services-proposals-py-request_proposal_slot"></a>
<!-- def: sourceCode/BE/services/proposals.py::request_proposal_slot -->
### `request_proposal_slot`

`def request_proposal_slot(db: Session, owner_id: int, proposal_id: int, start_time: datetime, end_time: datetime, title: str | None=None) -> Proposal`

- **Mục đích.** Tạo đề xuất con tại giờ người dùng yêu cầu.
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `owner_id` (`int`), `proposal_id` (`int`), `start_time` (`datetime`), `end_time` (`datetime`), `title` (`str | None`). Ra: `Proposal`.
- **Luồng xử lý.** Kiểm trạng thái, khoảng, quá khứ (dung sai 5 phút), trùng; task mới nếu đổi tên/thời lượng; trùng giờ ngủ chỉ ghi chú; parent thành `RESCHEDULED`.
- **Kiến thức cần học.** Chuỗi phiên bản đề xuất.
- **Lỗi thường gặp.** Dung sai quá khứ ở đây (5 phút) khác `PAST_TOLERANCE` (15).
- **Gọi tới trong repo (tự động dò theo tên).** `get_proposal`, `ProposalError`, `_require_live_task`, `_to_vn_aware`, `TimeSlot`, `_validate_slots_against_calendar`, `_sanitize_proposal_title`, `Task`, `_build_sleep_intervals`, `Proposal`, `to_db_utc`
- **Ném lỗi (tự động dò).** `ProposalError(422, 'start time must not be in the past')`; `ProposalError(422, 'invalid proposal time range (must be 15..720 minu…`; `ProposalError(409, f'proposal is already {parent.status.value}')`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/proposals.py:527](../../../sourceCode/BE/services/proposals.py#L527)

<a id="sourcecode-be-services-proposals-py-_create_events"></a>
<!-- def: sourceCode/BE/services/proposals.py::_create_events -->
### `_create_events`

`def _create_events(db: Session, owner_id: int, task: Task, slots: list[TimeSlot], source: EventSource, proposal_id: int | None) -> tuple[list[Event], list[Reminder]]`

- **Mục đích.** Kiểm trùng rồi chèn Event + Reminder.
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `owner_id` (`int`), `task` (`Task`), `slots` (`list[TimeSlot]`), `source` (`EventSource`), `proposal_id` (`int | None`). Ra: `tuple[list[Event], list[Reminder]]`.
- **Luồng xử lý.** Mỗi khối một event `TASK`, `is_hard=False`; flush lấy id.
- **Kiến thức cần học.** Giao dịch nhiều dòng.
- **Lỗi thường gặp.** Gọi ngoài khóa lịch có thể ghi trùng.
- **Gọi tới trong repo (tự động dò theo tên).** `_validate_slots_against_calendar`, `Event`, `to_db_utc`, `Reminder`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/proposals.py:607](../../../sourceCode/BE/services/proposals.py#L607)

<a id="sourcecode-be-services-proposals-py-confirm_proposal"></a>
<!-- def: sourceCode/BE/services/proposals.py::confirm_proposal -->
### `confirm_proposal`

`def confirm_proposal(db: Session, owner_id: int, proposal_id: int, now: datetime | None=None) -> ConfirmResult`

- **Mục đích.** PROPOSED -> CONFIRMED nguyên tử.
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `owner_id` (`int`), `proposal_id` (`int`), `now` (`datetime | None`). Ra: `ConfirmResult`.
- **Luồng xử lý.** `UPDATE ... WHERE status=PROPOSED`; `rowcount != 1` thì 409; kiểm task sống, quá khứ, trùng; tạo events; task `SCHEDULED`. Lỗi sau đó được router rollback cả "claim".
- **Kiến thức cần học.** Compare-and-set chống double click.
- **Lỗi thường gặp.** Gọi service mà không rollback khi lỗi sẽ giữ trạng thái CONFIRMED không có event.
- **Gọi tới trong repo (tự động dò theo tên).** `get_proposal`, `ProposalError`, `refresh`, `_require_live_task`, `_is_past`, `_slots_of`, `_create_events`, `ConfirmResult`
- **Ném lỗi (tự động dò).** `ProposalError(409, 'the proposed time is already in the past')`; `ProposalError(409, f'proposal is already {proposal.status.value}')`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/proposals.py:636](../../../sourceCode/BE/services/proposals.py#L636)

<a id="sourcecode-be-services-proposals-py-reject_proposal"></a>
<!-- def: sourceCode/BE/services/proposals.py::reject_proposal -->
### `reject_proposal`

`def reject_proposal(db: Session, owner_id: int, proposal_id: int) -> Proposal`

- **Mục đích.** PROPOSED -> REJECTED.
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `owner_id` (`int`), `proposal_id` (`int`). Ra: `Proposal`.
- **Luồng xử lý.** Cùng kỹ thuật claim.
- **Kiến thức cần học.** Idempotency lỗi 409.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `get_proposal`, `ProposalError`, `refresh`
- **Ném lỗi (tự động dò).** `ProposalError(409, f'proposal is already {proposal.status.value}')`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/proposals.py:665](../../../sourceCode/BE/services/proposals.py#L665)

<a id="sourcecode-be-services-proposals-py-create_manual_event"></a>
<!-- def: sourceCode/BE/services/proposals.py::create_manual_event -->
### `create_manual_event`

`def create_manual_event(db: Session, owner_id: int, title: str, duration_minutes: int, slot_start: datetime, slot_end: datetime, now: datetime | None=None) -> ConfirmResult`

- **Mục đích.** Đặt thủ công khi AI lỗi.
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `owner_id` (`int`), `title` (`str`), `duration_minutes` (`int`), `slot_start` (`datetime`), `slot_end` (`datetime`), `now` (`datetime | None`). Ra: `ConfirmResult`.
- **Luồng xử lý.** Yêu cầu aware, tiêu đề, lưới 15 phút, không quá khứ, vừa khoảng; tạo Task `SCHEDULED`, Proposal `CONFIRMED`, event `MANUAL`.
- **Kiến thức cần học.** Giữ nhất quán mô hình dữ liệu dù không qua AI.
- **Lỗi thường gặp.** Lưới được kiểm sau khi bỏ giây.
- **Gọi tới trong repo (tự động dò theo tên).** `ProposalError`, `_is_past`, `Task`, `Proposal`, `to_db_utc`, `_create_events`, `TimeSlot`, `ConfirmResult`
- **Ném lỗi (tự động dò).** `ProposalError(422, 'the chosen slot is shorter than the task duration…`; `ProposalError(422, 'slot_start must not be in the past')`; `ProposalError(422, 'slot_start must be on the 15-minute grid')`; `ProposalError(422, 'duration_minutes must be positive')`; `ProposalError(422, 'title must not be blank')`; `ProposalError(422, f'{label} must be timezone-aware')`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/proposals.py:687](../../../sourceCode/BE/services/proposals.py#L687)

<a id="sourcecode-be-services-proposals-py-sort_queue"></a>
<!-- def: sourceCode/BE/services/proposals.py::sort_queue -->
### `sort_queue`

`def sort_queue(tasks: list[Task]) -> list[Task]`

- **Mục đích.** Sắp task theo ưu tiên ổn định.
- **Input/Output (tự động dò).** Vào: `tasks` (`list[Task]`). Ra: `list[Task]`.
- **Luồng xử lý.** Khóa `(priority, thiếu created, created, id)`.
- **Kiến thức cần học.** Stable sort.
- **Lỗi thường gặp.** So naive với aware ném `TypeError` (đã chuẩn hóa).
- **Gọi tới trong repo (tự động dò theo tên).** `from_db_to_vn`
- **Test liên quan (tự động dò, 8).** `tests/test_priority_queue.py::test_PRI01_priority_order_high_medium_low`, `tests/test_priority_queue.py::test_PRI02_same_priority_older_first`, `tests/test_priority_queue.py::test_PRI03_same_priority_same_time_lower_id_first`, `tests/test_priority_queue.py::test_PRI04_empty_task_list`, `tests/test_priority_queue.py::test_PRI05_single_task_passthrough`, `tests/test_priority_queue.py::test_PRI19_sort_queue_preserves_all_tasks` …
- **Vị trí.** [sourceCode/BE/services/proposals.py:735](../../../sourceCode/BE/services/proposals.py#L735)

<a id="sourcecode-be-services-proposals-py-sort_queue-sort_key"></a>
<!-- def: sourceCode/BE/services/proposals.py::sort_queue.sort_key -->
### `sort_queue.sort_key`

`def sort_key(task: Task) -> tuple[int, bool, datetime, int]`

- **Mục đích.** Khóa so sánh một task.
- **Input/Output (tự động dò).** Vào: `task` (`Task`). Ra: `tuple[int, bool, datetime, int]`.
- **Luồng xử lý.** Đổi `created_at` sang VN, fallback `datetime.max`.
- **Kiến thức cần học.** Key function.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `from_db_to_vn`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/proposals.py:737](../../../sourceCode/BE/services/proposals.py#L737)

<a id="sourcecode-be-services-proposals-py-batchresult"></a>
<!-- def: sourceCode/BE/services/proposals.py::BatchResult -->
### `BatchResult`

`class BatchResult`

- **Mục đích.** Kết quả xếp hàng loạt.
- **Input/Output (tự động dò).** Trường: `proposals: list[Proposal]`, `unscheduled: list[tuple[Task, str]]`.
- **Luồng xử lý.** proposals và unscheduled kèm lý do.
- **Kiến thức cần học.** Partial success.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò, 1).** `tests/test_priority_queue.py::test_PRI07_schedule_pending_returns_batch_result`
- **Vị trí.** [sourceCode/BE/services/proposals.py:747](../../../sourceCode/BE/services/proposals.py#L747)

<a id="sourcecode-be-services-proposals-py-schedule_pending_tasks"></a>
<!-- def: sourceCode/BE/services/proposals.py::schedule_pending_tasks -->
### `schedule_pending_tasks`

`def schedule_pending_tasks(db: Session, owner_id: int, now: datetime, window_start: date | None=None, window_end: date | None=None) -> BatchResult`

- **Mục đích.** Cấp giờ cho mọi task pending, ưu tiên cao trước.
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `owner_id` (`int`), `now` (`datetime`), `window_start` (`date | None`), `window_end` (`date | None`). Ra: `BatchResult`.
- **Luồng xử lý.** Bỏ task đang chờ proposal hoặc có trạng thái cuối REJECTED/RESCHEDULED; sắp hàng; gọi `create_proposal` với khung đã hứa cộng đệm nghỉ; không chỗ thì ghi lý do.
- **Kiến thức cần học.** Greedy scheduling theo priority.
- **Lỗi thường gặp.** Greedy không tối ưu toàn cục; N task là N lần quét lịch.
- **Gọi tới trong repo (tự động dò theo tên).** `sort_queue`, `NluResult`, `create_proposal`, `_slots_of`, `TimeSlot`, `BatchResult`
- **Test liên quan (tự động dò, 14).** `sourceCode/BE/tests/test_assistant_reminders_api.py::test_split_task_and_batch_respect_min_break_between_max_blocks`, `tests/test_priority_queue.py::test_PRI07_schedule_pending_returns_batch_result`, `tests/test_priority_queue.py::test_PRI08_high_priority_task_proposed_before_low`, `tests/test_priority_queue.py::test_PRI09_dropped_tasks_have_reason`, `tests/test_priority_queue.py::test_PRI10_already_proposed_task_skipped_in_batch`, `tests/test_priority_queue.py::test_PRI11_scheduled_tasks_excluded_from_batch` …
- **Vị trí.** [sourceCode/BE/services/proposals.py:752](../../../sourceCode/BE/services/proposals.py#L752)

<a id="sourcecode-be-services-study_program-py"></a>
<!-- file: sourceCode/BE/services/study_program.py -->
## `sourceCode/BE/services/study_program.py`

**Vai trò.** Quy tắc theo chương trình học và cảnh báo khi xem trước thời khóa biểu (không chặn lưu). PIC: khoi. **Phụ thuộc:** `services.academic_profile`. **Test:** `tests/test_study_program.py`.

**Lưu ý:** quy tắc chương trình `DAI_TRA` là giá trị tạm của nhóm (ghi rõ trong mã), chưa có lịch chính thức để đối chiếu.

- **File:** [sourceCode/BE/services/study_program.py](../../../sourceCode/BE/services/study_program.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/models.py`, `sourceCode/BE/services/academic_profile.py`
- **Được import bởi (tự động dò):** `sourceCode/BE/routers/ingestion.py`

<a id="sourcecode-be-services-study_program-py-programrule"></a>
<!-- def: sourceCode/BE/services/study_program.py::ProgramRule -->
### `ProgramRule`

`class ProgramRule`

- **Mục đích.** Quy tắc một chương trình.
- **Input/Output (tự động dò).** Trường: `label: str`, `semesters_per_year: int`, `courses_per_semester: int`, `exact: bool`.
- **Luồng xử lý.** Nhãn, số học kỳ/năm, số môn/kỳ, `exact`.
- **Kiến thức cần học.** Dataclass bất biến làm bảng cấu hình.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/study_program.py:11](../../../sourceCode/BE/services/study_program.py#L11)

<a id="sourcecode-be-services-study_program-py-semester_of"></a>
<!-- def: sourceCode/BE/services/study_program.py::semester_of -->
### `semester_of`

`def semester_of(first: date, last: date) -> str | None`

- **Mục đích.** Tìm mã học kỳ chứa khoảng ngày.
- **Input/Output (tự động dò).** Vào: `first` (`date`), `last` (`date`). Ra: `str | None`.
- **Luồng xử lý.** Duyệt mọi calendar; dung sai 7 ngày hai đầu; trả mã chuẩn hóa hoặc `None`.
- **Kiến thức cần học.** Range containment với dung sai.
- **Lỗi thường gặp.** Thiếu file profile thì không có cảnh báo nào.
- **Gọi tới trong repo (tự động dò theo tên).** `load_calendars`, `normalize_semester_code`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/study_program.py:25](../../../sourceCode/BE/services/study_program.py#L25)

<a id="sourcecode-be-services-study_program-py-_course_key"></a>
<!-- def: sourceCode/BE/services/study_program.py::_course_key -->
### `_course_key`

`def _course_key(code: str | None, title: str) -> str`

- **Mục đích.** Khóa nhận diện môn.
- **Input/Output (tự động dò).** Vào: `code` (`str | None`), `title` (`str`). Ra: `str`.
- **Luồng xử lý.** Mã môn viết hoa, nếu trống thì tiêu đề gộp trắng viết thường.
- **Kiến thức cần học.** Natural key, chuẩn hóa để khử trùng.
- **Lỗi thường gặp.** Cùng môn khác cách viết tiêu đề bị đếm hai lần.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/study_program.py:40](../../../sourceCode/BE/services/study_program.py#L40)

<a id="sourcecode-be-services-study_program-py-_invalid_course"></a>
<!-- def: sourceCode/BE/services/study_program.py::_invalid_course -->
### `_invalid_course`

`def _invalid_course(row: InvalidCsvRow) -> tuple[str, str | None]`

- **Mục đích.** Suy khóa môn và học kỳ từ dòng lỗi.
- **Input/Output (tự động dò).** Vào: `row` (`InvalidCsvRow`). Ra: `tuple[str, str | None]`.
- **Luồng xử lý.** Đọc `prefill`.
- **Kiến thức cần học.** Tận dụng dữ liệu một phần.
- **Lỗi thường gặp.** `prefill=None`.
- **Gọi tới trong repo (tự động dò theo tên).** `_course_key`, `semester_of`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/study_program.py:44](../../../sourceCode/BE/services/study_program.py#L44)

<a id="sourcecode-be-services-study_program-py-import_warnings"></a>
<!-- def: sourceCode/BE/services/study_program.py::import_warnings -->
### `import_warnings`

`def import_warnings(program: StudyProgram, rows: list[ParsedCsvRow], invalid_rows: list[InvalidCsvRow]) -> list[str]`

- **Mục đích.** Sinh cảnh báo.
- **Input/Output (tự động dò).** Vào: `program` (`StudyProgram`), `rows` (`list[ParsedCsvRow]`), `invalid_rows` (`list[InvalidCsvRow]`). Ra: `list[str]`.
- **Luồng xử lý.** Gom môn CLASS theo học kỳ; thêm môn lỗi vào kỳ đã có; kiểm số kỳ và số môn.
- **Kiến thức cần học.** Data quality check dạng cảnh báo.
- **Lỗi thường gặp.** Giả định mã học kỳ dạng bắt đầu bằng số trước dấu `/`.
- **Gọi tới trong repo (tự động dò theo tên).** `semester_of`, `_course_key`, `_invalid_course`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/study_program.py:55](../../../sourceCode/BE/services/study_program.py#L55)

<a id="sourcecode-be-services-validator-py"></a>
<!-- file: sourceCode/BE/services/validator.py -->
## `sourceCode/BE/services/validator.py`

**Vai trò.** Bộ kiểm ràng buộc cứng và nạp thời khóa biểu: bung lịch lặp (tuần, k tuần, tháng, trừ kỳ nghỉ), phát hiện xung đột, khóa lịch chống ghi đè song song, và "smart diff" khi commit import. PIC: khoi.

**Phụ thuộc:** `database`, `models`, `services.academic_profile.get_excluded_ranges_for_dates`. **Được dùng bởi:** `routers/ingestion.py`, `events.py`, `proposals.py`, `assistant.py`, `services/proposals.py`.

**Kiến thức:** sweep line theo ngày, độ phức tạp, `SELECT ... FOR UPDATE`, mức cô lập REPEATABLE READ và snapshot, CDC/upsert theo chữ ký (DE), soft delete, regex chu kỳ lặp, `calendar.monthrange`.

**Ghi chú:** một số comment trỏ tới `sourceCode/BE/learning/*.txt`; thư mục này không nằm trong các file được git theo dõi.

**Test:** `sourceCode/BE/tests/test_validator.py`, `tests/test_parser_import.py`, `tests/test_scheduling_engine.py`, `tests/test_priority1_fixes.py`.

- **File:** [sourceCode/BE/services/validator.py](../../../sourceCode/BE/services/validator.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/services/academic_profile.py`
- **Được import bởi (tự động dò):** `sourceCode/BE/routers/assistant.py`, `sourceCode/BE/routers/events.py`, `sourceCode/BE/routers/ingestion.py`, `sourceCode/BE/routers/proposals.py`, `sourceCode/BE/services/proposals.py`, `sourceCode/BE/tests/test_academic_profile.py`, `sourceCode/BE/tests/test_events_and_search_coverage.py`, `sourceCode/BE/tests/test_validator.py`, `tests/bench_pure.py`, `tests/test_be_domain_and_auth.py`, `tests/test_parser_import.py`

<a id="sourcecode-be-services-validator-py-_resolve_row_weekday"></a>
<!-- def: sourceCode/BE/services/validator.py::_resolve_row_weekday -->
### `_resolve_row_weekday`

`def _resolve_row_weekday(row: ParsedCsvRow) -> Weekday`

- **Mục đích.** Xác định thứ của một dòng.
- **Input/Output (tự động dò).** Vào: `row` (`ParsedCsvRow`). Ra: `Weekday`.
- **Luồng xử lý.** Dùng `row.weekday`, nếu trống thì suy từ `first_date`.
- **Kiến thức cần học.** `date.weekday()`.
- **Lỗi thường gặp.** `weekday` mâu thuẫn `first_date` thì weekday thắng.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/validator.py:65](../../../sourceCode/BE/services/validator.py#L65)

<a id="sourcecode-be-services-validator-py-_parse_recurrence_spec"></a>
<!-- def: sourceCode/BE/services/validator.py::_parse_recurrence_spec -->
### `_parse_recurrence_spec`

`def _parse_recurrence_spec(row: ParsedCsvRow) -> tuple[str, int]`

- **Mục đích.** Nhận diện chu kỳ lặp ghi trong tiêu đề/phòng/mã môn.
- **Input/Output (tự động dò).** Vào: `row` (`ParsedCsvRow`). Ra: `tuple[str, int]`.
- **Luồng xử lý.** Thứ tự: n tháng, hàng tháng, n tuần, cách tuần; mặc định hàng tuần; trả `(mode, step)`.
- **Kiến thức cần học.** In-band metadata; regex nhiều nhóm.
- **Lỗi thường gặp.** Tiêu đề tình cờ chứa "[2w]" hay "mỗi tháng" làm đổi chu kỳ.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/validator.py:77](../../../sourceCode/BE/services/validator.py#L77)

<a id="sourcecode-be-services-validator-py-_nth_weekday_of_month"></a>
<!-- def: sourceCode/BE/services/validator.py::_nth_weekday_of_month -->
### `_nth_weekday_of_month`

`def _nth_weekday_of_month(year: int, month: int, target_weekday: int, nth: int) -> date`

- **Mục đích.** Ngày của thứ X lần thứ n trong tháng.
- **Input/Output (tự động dò).** Vào: `year` (`int`), `month` (`int`), `target_weekday` (`int`), `nth` (`int`). Ra: `date`.
- **Luồng xử lý.** Tính lệch từ ngày 1; vượt tháng thì lùi 7 ngày.
- **Kiến thức cần học.** Số học lịch.
- **Lỗi thường gặp.** nth=5 thành lần cuối, không bỏ qua tháng.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/validator.py:102](../../../sourceCode/BE/services/validator.py#L102)

<a id="sourcecode-be-services-validator-py-_iter_row_dates"></a>
<!-- def: sourceCode/BE/services/validator.py::_iter_row_dates -->
### `_iter_row_dates`

`def _iter_row_dates(row: ParsedCsvRow) -> list[date]`

- **Mục đích.** Liệt kê ngày diễn ra cụ thể của một dòng.
- **Input/Output (tự động dò).** Vào: `row` (`ParsedCsvRow`). Ra: `list[date]`.
- **Luồng xử lý.** CLASS: dời tới thứ đúng đầu tiên, theo tuần hoặc tháng, bỏ ngày trong kỳ nghỉ của lịch học vụ; loại khác chỉ `first_date`.
- **Kiến thức cần học.** Recurrence expansion (giống RRULE rút gọn).
- **Lỗi thường gặp.** Tuần bị loại không được bù ở cuối kỳ.
- **Gọi tới trong repo (tự động dò theo tên).** `_resolve_row_weekday`, `_parse_recurrence_spec`, `get_excluded_ranges_for_dates`, `_nth_weekday_of_month`, `_is_excluded`
- **Test liên quan (tự động dò, 2).** `sourceCode/BE/tests/test_academic_profile.py::test_validator_skips_tet_and_thpt_break_weeks_for_semester_windows`, `sourceCode/BE/tests/test_academic_profile.py::test_custom_short_class_range_does_not_hit_semester_exclusions`
- **Vị trí.** [sourceCode/BE/services/validator.py:119](../../../sourceCode/BE/services/validator.py#L119)

<a id="sourcecode-be-services-validator-py-_iter_row_dates-_is_excluded"></a>
<!-- def: sourceCode/BE/services/validator.py::_iter_row_dates._is_excluded -->
### `_iter_row_dates._is_excluded`

`def _is_excluded(occ_date: date) -> bool`

- **Mục đích.** Ngày có thuộc khoảng nghỉ không.
- **Input/Output (tự động dò).** Vào: `occ_date` (`date`). Ra: `bool`.
- **Luồng xử lý.** `any(start <= d <= end)`.
- **Kiến thức cần học.** Closure.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/validator.py:139](../../../sourceCode/BE/services/validator.py#L139)

<a id="sourcecode-be-services-validator-py-_expand_row_slots"></a>
<!-- def: sourceCode/BE/services/validator.py::_expand_row_slots -->
### `_expand_row_slots`

`def _expand_row_slots(row: ParsedCsvRow) -> list[TimeSlot]`

- **Mục đích.** Đổi dòng thành các `TimeSlot` để so trùng.
- **Input/Output (tự động dò).** Vào: `row` (`ParsedCsvRow`). Ra: `list[TimeSlot]`.
- **Luồng xử lý.** DEADLINE hoặc thời lượng 0 trả rỗng; ghép ngày và giờ VN; bỏ khoảng `end <= start`.
- **Kiến thức cần học.** `datetime.combine` với tzinfo.
- **Lỗi thường gặp.** Lớp qua nửa đêm bị bỏ khỏi kiểm xung đột.
- **Gọi tới trong repo (tự động dò theo tên).** `_iter_row_dates`, `TimeSlot`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/validator.py:169](../../../sourceCode/BE/services/validator.py#L169)

<a id="sourcecode-be-services-validator-py-_format_time_range"></a>
<!-- def: sourceCode/BE/services/validator.py::_format_time_range -->
### `_format_time_range`

`def _format_time_range(start_t: time, end_t: time) -> str`

- **Mục đích.** Chuỗi `HH:MM-HH:MM`.
- **Input/Output (tự động dò).** Vào: `start_t` (`time`), `end_t` (`time`). Ra: `str`.
- **Luồng xử lý.** `strftime`.
- **Kiến thức cần học.** Format.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/validator.py:187](../../../sourceCode/BE/services/validator.py#L187)

<a id="sourcecode-be-services-validator-py-check_hard_conflict"></a>
<!-- def: sourceCode/BE/services/validator.py::check_hard_conflict -->
### `check_hard_conflict`

`def check_hard_conflict(candidate_slot: TimeSlot, existing_events: list[EventDomain]) -> list[EventDomain]`

- **Mục đích.** Sự kiện cứng nào giao với khung ứng viên.
- **Input/Output (tự động dò).** Vào: `candidate_slot` (`TimeSlot`), `existing_events` (`list[EventDomain]`). Ra: `list[EventDomain]`.
- **Luồng xử lý.** Lọc `is_hard`, `blocks_availability`, `overlaps`.
- **Kiến thức cần học.** Hàm thuần, O(n).
- **Lỗi thường gặp.** TASK/EVENT mềm không được tính ở đây (khác `find_conflicting_events`).
- **Gọi tới trong repo (tự động dò theo tên).** `overlaps`, `to_slot`
- **Test liên quan (tự động dò, 5).** `sourceCode/BE/tests/test_validator.py::test_check_hard_conflict_boundary_cases`, `tests/test_be_domain_and_auth.py::test_BE06_hard_conflict_detected`, `tests/test_be_domain_and_auth.py::test_BE07_boundary_touch_and_free_slot_are_allowed`, `tests/test_be_domain_and_auth.py::test_BE08_soft_events_and_deadlines_do_not_block`, `tests/test_be_domain_and_auth.py::test_BE09_candidate_inside_and_around_hard_event`
- **Vị trí.** [sourceCode/BE/services/validator.py:197](../../../sourceCode/BE/services/validator.py#L197)

<a id="sourcecode-be-services-validator-py-lock_user_calendar"></a>
<!-- def: sourceCode/BE/services/validator.py::lock_user_calendar -->
### `lock_user_calendar`

`def lock_user_calendar(db: Session, owner_id: int) -> None`

- **Mục đích.** Tuần tự hóa "kiểm rồi ghi" theo từng user.
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `owner_id` (`int`). Ra: `None`.
- **Luồng xử lý.** `commit` để kết thúc snapshot cũ; `SELECT ... FOR UPDATE` dòng preference (không có thì dòng user); khóa nhả ở commit/rollback kế tiếp.
- **Kiến thức cần học.** InnoDB row lock, MVCC, critical section.
- **Lỗi thường gặp.** Gọi sau khi đã `add` thay đổi thì `commit` ghi luôn thay đổi đó. SQLite bỏ qua `FOR UPDATE` nên test không chứng minh được hành vi khóa.
- **Gọi tới trong repo (tự động dò theo tên).** `commit`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/validator.py:217](../../../sourceCode/BE/services/validator.py#L217)

<a id="sourcecode-be-services-validator-py-find_conflicting_events"></a>
<!-- def: sourceCode/BE/services/validator.py::find_conflicting_events -->
### `find_conflicting_events`

`def find_conflicting_events(db: Session, owner_id: int, slots: list[TimeSlot], *, exclude_event_ids: set[int] | None=None) -> list[EventDomain]`

- **Mục đích.** Sự kiện chặn lịch giao với bất kỳ slot nào.
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `owner_id` (`int`), `slots` (`list[TimeSlot]`), `exclude_event_ids` (`set[int] | None`). Ra: `list[EventDomain]`.
- **Luồng xử lý.** Truy vấn cửa sổ bao (đệm 1 giờ), loại id cho trước, so từng cặp, khử trùng.
- **Kiến thức cần học.** Lọc thô ở SQL, lọc tinh ở Python.
- **Lỗi thường gặp.** Cửa sổ rất rộng (cả học kỳ) nạp nhiều dòng; O(slots × events).
- **Gọi tới trong repo (tự động dò theo tên).** `to_domain`, `active_events_stmt`, `overlaps`, `to_slot`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/validator.py:235](../../../sourceCode/BE/services/validator.py#L235)

<a id="sourcecode-be-services-validator-py-_bucket_slots_by_vn_date"></a>
<!-- def: sourceCode/BE/services/validator.py::_bucket_slots_by_vn_date -->
### `_bucket_slots_by_vn_date`

`def _bucket_slots_by_vn_date(slot_groups: list[list[TimeSlot]]) -> dict[date, list[tuple[datetime, datetime, int]]]`

- **Mục đích.** Gom khoảng theo ngày VN để giảm số cặp so sánh.
- **Input/Output (tự động dò).** Vào: `slot_groups` (`list[list[TimeSlot]]`). Ra: `dict[date, list[tuple[datetime, datetime, int]]]`.
- **Luồng xử lý.** Một khoảng nhiều ngày được đưa vào mỗi ngày; sắp theo giờ.
- **Kiến thức cần học.** Bucketing/partitioning.
- **Lỗi thường gặp.** Cặp có thể xuất hiện ở nhiều bucket nên cần set khử trùng.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/validator.py:264](../../../sourceCode/BE/services/validator.py#L264)

<a id="sourcecode-be-services-validator-py-detect_import_conflicts"></a>
<!-- def: sourceCode/BE/services/validator.py::detect_import_conflicts -->
### `detect_import_conflicts`

`def detect_import_conflicts(incoming_rows: list[ParsedCsvRow], existing_events: list[EventDomain]) -> dict[str, Any]`

- **Mục đích.** Tìm xung đột trong file mới và giữa file mới với lịch cũ.
- **Input/Output (tự động dò).** Vào: `incoming_rows` (`list[ParsedCsvRow]`), `existing_events` (`list[EventDomain]`). Ra: `dict[str, Any]`.
- **Luồng xử lý.** Bung slot; bucket; quét cặp trong batch; mỗi cặp chuỗi chỉ sinh một thẻ; quét hai danh sách đã sắp với tập đang hoạt động; trả `non_conflicting_rows` và `conflict_cards`.
- **Kiến thức cần học.** Sweep line, deduplication theo series key.
- **Lỗi thường gặp.** `option_a/b` là object Python, router phải serialize.
- **Gọi tới trong repo (tự động dò theo tên).** `_expand_row_slots`, `_bucket_slots_by_vn_date`, `_resolve_row_weekday`, `_format_time_range`, `to_slot`
- **Test liên quan (tự động dò, 7).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_b07_validator_sweep_line_equivalence_and_speed`, `tests/test_parser_import.py::TestImportConflicts.test_non_overlapping_rows_have_no_conflict`, `tests/test_parser_import.py::TestImportConflicts.test_overlap_within_file_makes_one_card_not_one_per_week`, `tests/test_parser_import.py::TestImportConflicts.test_overlap_with_existing_event_is_reported`, `tests/test_parser_import.py::TestImportConflicts.test_event_on_another_day_is_not_a_conflict`, `tests/test_parser_import.py::TestImportConflicts.test_back_to_back_classes_do_not_conflict` …
- **Vị trí.** [sourceCode/BE/services/validator.py:281](../../../sourceCode/BE/services/validator.py#L281)

<a id="sourcecode-be-services-validator-py-_normalize_key_text"></a>
<!-- def: sourceCode/BE/services/validator.py::_normalize_key_text -->
### `_normalize_key_text`

`def _normalize_key_text(value: str | None) -> str`

- **Mục đích.** Chuẩn hóa chuỗi làm khóa.
- **Input/Output (tự động dò).** Vào: `value` (`str | None`). Ra: `str`.
- **Luồng xử lý.** Strip, lower, gộp trắng.
- **Kiến thức cần học.** Canonicalization.
- **Lỗi thường gặp.** Không chuẩn hóa Unicode NFC/NFD.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/validator.py:447](../../../sourceCode/BE/services/validator.py#L447)

<a id="sourcecode-be-services-validator-py-_subject_keys_for_row"></a>
<!-- def: sourceCode/BE/services/validator.py::_subject_keys_for_row -->
### `_subject_keys_for_row`

`def _subject_keys_for_row(row: ParsedCsvRow) -> set[tuple[str, str]]`

- **Mục đích.** Khóa nhận diện môn của một dòng mới.
- **Input/Output (tự động dò).** Vào: `row` (`ParsedCsvRow`). Ra: `set[tuple[str, str]]`.
- **Luồng xử lý.** `(kind, code:...)` (trừ "general") và `(kind, title:...)`.
- **Kiến thức cần học.** Nhiều khóa thay thế để khớp giữa nguồn có và không có mã.
- **Lỗi thường gặp.** Hai môn trùng tiêu đề bị coi là một.
- **Gọi tới trong repo (tự động dò theo tên).** `_normalize_key_text`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/validator.py:459](../../../sourceCode/BE/services/validator.py#L459)

<a id="sourcecode-be-services-validator-py-_subject_keys_for_event"></a>
<!-- def: sourceCode/BE/services/validator.py::_subject_keys_for_event -->
### `_subject_keys_for_event`

`def _subject_keys_for_event(ev: Event | EventDomain, course_code_by_id: dict[int, str]) -> set[tuple[str, str]]`

- **Mục đích.** Khóa tương ứng cho event trong DB.
- **Input/Output (tự động dò).** Vào: `ev` (`Event | EventDomain`), `course_code_by_id` (`dict[int, str]`). Ra: `set[tuple[str, str]]`.
- **Luồng xử lý.** Tra mã môn qua `course_id`.
- **Kiến thức cần học.** Đưa hai kiểu dữ liệu về cùng chuẩn.
- **Lỗi thường gặp.** Course đã soft delete không có trong map.
- **Gọi tới trong repo (tự động dò theo tên).** `_normalize_key_text`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/validator.py:479](../../../sourceCode/BE/services/validator.py#L479)

<a id="sourcecode-be-services-validator-py-_build_incoming_subject_windows"></a>
<!-- def: sourceCode/BE/services/validator.py::_build_incoming_subject_windows -->
### `_build_incoming_subject_windows`

`def _build_incoming_subject_windows(rows: list[ParsedCsvRow]) -> dict[tuple[str, str], tuple[date, date]]`

- **Mục đích.** Khoảng ngày mỗi môn trong file mới.
- **Input/Output (tự động dò).** Vào: `rows` (`list[ParsedCsvRow]`). Ra: `dict[tuple[str, str], tuple[date, date]]`.
- **Luồng xử lý.** Min `first_date`, max `last_date` theo khóa.
- **Kiến thức cần học.** Aggregation.
- **Lỗi thường gặp.** Hai kỳ cách xa trong một file tạo cửa sổ phủ cả khoảng giữa.
- **Gọi tới trong repo (tự động dò theo tên).** `_subject_keys_for_row`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/validator.py:506](../../../sourceCode/BE/services/validator.py#L506)

<a id="sourcecode-be-services-validator-py-_is_event_covered_by_incoming_subjects"></a>
<!-- def: sourceCode/BE/services/validator.py::_is_event_covered_by_incoming_subjects -->
### `_is_event_covered_by_incoming_subjects`

`def _is_event_covered_by_incoming_subjects(ev: Event | EventDomain, course_code_by_id: dict[int, str], subject_windows: dict[tuple[str, str], tuple[date, date]]) -> bool`

- **Mục đích.** Event cũ có thuộc phạm vi đang cập nhật không.
- **Input/Output (tự động dò).** Vào: `ev` (`Event | EventDomain`), `course_code_by_id` (`dict[int, str]`), `subject_windows` (`dict[tuple[str, str], tuple[date, date]]`). Ra: `bool`.
- **Luồng xử lý.** Trùng khóa và ngày VN nằm trong cửa sổ.
- **Kiến thức cần học.** Scoped replacement (tương tự partition overwrite).
- **Lỗi thường gặp.** Đổi tên môn trong file mới khiến lịch cũ không bị thay (nếu không có mã).
- **Gọi tới trong repo (tự động dò theo tên).** `_subject_keys_for_event`, `from_db_to_vn`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/validator.py:526](../../../sourceCode/BE/services/validator.py#L526)

<a id="sourcecode-be-services-validator-py-filter_existing_for_conflict_check"></a>
<!-- def: sourceCode/BE/services/validator.py::filter_existing_for_conflict_check -->
### `filter_existing_for_conflict_check`

`def filter_existing_for_conflict_check(db: Session, owner_id: int, incoming_rows: list[ParsedCsvRow], db_events: list[Event], replace_previous_imports: bool=False) -> list[EventDomain]`

- **Mục đích.** Lịch hiện có cần đem so, loại phần sắp bị thay.
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `owner_id` (`int`), `incoming_rows` (`list[ParsedCsvRow]`), `db_events` (`list[Event]`), `replace_previous_imports` (`bool`). Ra: `list[EventDomain]`.
- **Luồng xử lý.** `replace=True` bỏ mọi IMPORTED; ngược lại chỉ bỏ IMPORTED thuộc phạm vi.
- **Kiến thức cần học.** Tránh xung đột giả với chính mình.
- **Lỗi thường gặp.** Phải dùng cùng cờ ở check và commit.
- **Gọi tới trong repo (tự động dò theo tên).** `to_domain`, `active_courses_stmt`, `_build_incoming_subject_windows`, `_is_event_covered_by_incoming_subjects`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/validator.py:549](../../../sourceCode/BE/services/validator.py#L549)

<a id="sourcecode-be-services-validator-py-_event_occurrence_sig"></a>
<!-- def: sourceCode/BE/services/validator.py::_event_occurrence_sig -->
### `_event_occurrence_sig`

`def _event_occurrence_sig(kind_val: str, title: str | None, room: str | None, start_utc_naive: datetime, end_utc_naive: datetime) -> tuple[str, str, str, datetime, datetime]`

- **Mục đích.** Chữ ký một buổi cụ thể.
- **Input/Output (tự động dò).** Vào: `kind_val` (`str`), `title` (`str | None`), `room` (`str | None`), `start_utc_naive` (`datetime`), `end_utc_naive` (`datetime`). Ra: `tuple[str, str, str, datetime, datetime]`.
- **Luồng xử lý.** `(kind, title, room, start UTC, end UTC)`.
- **Kiến thức cần học.** Natural key để diff O(1).
- **Lỗi thường gặp.** Đổi phòng làm chữ ký khác nên tạo dòng mới.
- **Gọi tới trong repo (tự động dò theo tên).** `_normalize_key_text`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/validator.py:587](../../../sourceCode/BE/services/validator.py#L587)

<a id="sourcecode-be-services-validator-py-commit_resolved_import"></a>
<!-- def: sourceCode/BE/services/validator.py::commit_resolved_import -->
### `commit_resolved_import`

`def commit_resolved_import(db: Session, owner_id: int, import_batch_id: str, resolved_rows: list[ParsedCsvRow], replace_previous_imports: bool=False) -> list[EventDomain]`

- **Mục đích.** Đồng bộ lịch import vào DB theo diff.
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `owner_id` (`int`), `import_batch_id` (`str`), `resolved_rows` (`list[ParsedCsvRow]`), `replace_previous_imports` (`bool`). Ra: `list[EventDomain]`.
- **Luồng xử lý.** Nạp course/event còn sống; chọn ứng viên cũ theo phạm vi; map theo chữ ký; bung dòng mới (tạo/cập nhật Course; CLASS cứng priority 2, EXAM cứng 1, EVENT mềm 3, DEADLINE thời lượng 0 priority 1); tái dùng dòng trùng chữ ký; soft delete phần còn lại; soft delete course mồ côi; commit.
- **Kiến thức cần học.** Idempotent load (nạp lại cùng file không tạo bản sao), CDC, giữ khóa nhắc của dòng không đổi.
- **Lỗi thường gặp.** Hàm tự `commit` (khác quy ước service khác) và nhả khóa lịch; gọi `rows` rỗng với `replace=True` sẽ soft delete toàn bộ lịch import.
- **Gọi tới trong repo (tự động dò theo tên).** `active_courses_stmt`, `_normalize_key_text`, `_build_incoming_subject_windows`, `_is_event_covered_by_incoming_subjects`, `_event_occurrence_sig`, `Course`, `_iter_row_dates`, `to_db_utc`, `Event`, `commit`, `refresh`, `to_domain`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/validator.py:613](../../../sourceCode/BE/services/validator.py#L613)

<a id="sourcecode-be-data-academic_profiles-hcmus_fit_2026_2027-json"></a>
<!-- file: sourceCode/BE/data/academic_profiles/hcmus_fit_2026_2027.json -->
## `sourceCode/BE/data/academic_profiles/hcmus_fit_2026_2027.json`

**Vai trò.** Lịch năm học 2026-2027: ngày giảng dạy, tuần dự trữ, thi, khoảng nghỉ mỗi học kỳ. Ảnh hưởng việc bung lịch và cảnh báo import. **Cập nhật:** thêm file mới cho năm học mới rồi chạy `test_academic_profile.py`.

- **File:** [sourceCode/BE/data/academic_profiles/hcmus_fit_2026_2027.json](../../../sourceCode/BE/data/academic_profiles/hcmus_fit_2026_2027.json)

<a id="sourcecode-be-data-academic_profiles-hcmus_fit_tcta-json"></a>
<!-- file: sourceCode/BE/data/academic_profiles/hcmus_fit_tcta.json -->
## `sourceCode/BE/data/academic_profiles/hcmus_fit_tcta.json`

**Vai trò.** Hồ sơ cấu trúc chương trình (tiết học -> giờ, tên cột thời khóa biểu, từ khóa lịch học vụ). Đọc bởi `services/academic_profile.py`. **Cần học:** JSON, `schema_version`. **Lưu ý:** `.gitignore` có `sourceCode/BE/data/` nhưng hai file này vẫn được theo dõi; file mới trong thư mục sẽ bị bỏ qua trừ khi `git add -f`.

- **File:** [sourceCode/BE/data/academic_profiles/hcmus_fit_tcta.json](../../../sourceCode/BE/data/academic_profiles/hcmus_fit_tcta.json)
