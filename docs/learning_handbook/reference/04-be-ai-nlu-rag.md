# Backend services: NLU, RAG, tìm kiếm, knowledge base

[Về mục lục](../README.md) · [Bảng đối chiếu](../90-doi-chieu.md)

> Phần ghi **(tự động dò)** do script sinh từ mã bằng `ast`; phần còn lại viết tay sau khi đọc mã. Sinh lại: `python docs/learning_handbook/tools/build.py`.

## Mục lục trang

- [`sourceCode/BE/services/kb_models.py`](#sourcecode-be-services-kb_models-py) (10 định nghĩa)
- [`sourceCode/BE/services/nlu.py`](#sourcecode-be-services-nlu-py) (29 định nghĩa)
- [`sourceCode/BE/services/normalizer.py`](#sourcecode-be-services-normalizer-py) (5 định nghĩa)
- [`sourceCode/BE/services/rag.py`](#sourcecode-be-services-rag-py) (24 định nghĩa)
- [`sourceCode/BE/services/search_engine.py`](#sourcecode-be-services-search_engine-py) (30 định nghĩa)
- [`sourceCode/BE/services/temporal.py`](#sourcecode-be-services-temporal-py) (3 định nghĩa)
- [`sourceCode/BE/tools/__init__.py`](#sourcecode-be-tools-__init__-py)
- [`sourceCode/BE/tools/eval_nlu.py`](#sourcecode-be-tools-eval_nlu-py) (1 định nghĩa)

<a id="sourcecode-be-services-kb_models-py"></a>
<!-- file: sourceCode/BE/services/kb_models.py -->
## `sourceCode/BE/services/kb_models.py`

**Vai trò.** ORM cho schema knowledge base học vụ `kb_*`, dùng `KbBase` riêng để không trộn với schema xếp lịch. SQL chuẩn nằm ở `sourceCode/Database/knowledgebase/search_engine_schema.sql`. PIC: khoi.

**Được dùng bởi:** `services/search_engine.py`, `main.py` (seed), `kb_load.py`. **Test:** `tests/test_search_schema.py` (so cột), `tests/test_kb_structured.py`.

**Kiến thức (DE):** mô hình quan hệ, bảng nối many-to-many, lineage (`source_id`, `url_hash`, `content_sha256`), cột `*_folded` để tìm không dấu, quy trình duyệt `review_status`.

- **File:** [sourceCode/BE/services/kb_models.py](../../../sourceCode/BE/services/kb_models.py)
- **Được import bởi (tự động dò):** `sourceCode/BE/main.py`, `sourceCode/BE/services/search_engine.py`, `sourceCode/BE/tests/test_ai_endpoints_audit.py`, `sourceCode/BE/tests/test_events_and_search_coverage.py`, `sourceCode/Database/knowledgebase/crawler/kb_load.py`, `tests/test_kb_structured.py`

<a id="sourcecode-be-services-kb_models-py-kbbase"></a>
<!-- def: sourceCode/BE/services/kb_models.py::KbBase -->
### `KbBase`

`class KbBase(DeclarativeBase)`

- **Mục đích.** Declarative base riêng.
- **Input/Output (tự động dò).** Lớp không khai báo trường ở thân lớp.
- **Luồng xử lý.** `KbBase.metadata.create_all` chỉ tạo bảng kb.
- **Kiến thức cần học.** Nhiều metadata.
- **Lỗi thường gặp.** `models.Base.create_all` không tạo bảng kb.
- **Test liên quan (tự động dò, 2).** `tests/test_kb_structured.py::test_KS12_orm_models_list_the_same_columns_as_the_sql_file`, `tests/test_kb_structured.py::test_KS13_models_use_their_own_base_not_the_scheduling_one`
- **Vị trí.** [sourceCode/BE/services/kb_models.py:19](../../../sourceCode/BE/services/kb_models.py#L19)

<a id="sourcecode-be-services-kb_models-py-_review"></a>
<!-- def: sourceCode/BE/services/kb_models.py::_review -->
### `_review`

`def _review() -> Mapped[str]`

- **Mục đích.** Tạo cột trạng thái duyệt.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `Mapped[str]`.
- **Luồng xử lý.** Enum PENDING/APPROVED/REJECTED, mặc định PENDING.
- **Kiến thức cần học.** Factory cho column (mỗi bảng cần object riêng).
- **Lỗi thường gặp.** Truy vấn quên lọc APPROVED sẽ lộ dữ liệu chưa duyệt.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/kb_models.py:26](../../../sourceCode/BE/services/kb_models.py#L26)

<a id="sourcecode-be-services-kb_models-py-kbsource"></a>
<!-- def: sourceCode/BE/services/kb_models.py::KbSource -->
### `KbSource`

`class KbSource(KbBase)`

- **Mục đích.** Nguồn gốc mỗi trang crawl.
- **Input/Output (tự động dò).** Trường: `__tablename__`, `id: Mapped[int]`, `site_id: Mapped[str]`, `url: Mapped[str]`, `url_hash: Mapped[str]`, `title: Mapped[str | None]`, `content_sha256: Mapped[str | None]`, `markdown_file: Mapped[str | None]`, `fetched_at: Mapped[datetime]`, `created_at: Mapped[datetime]`.
- **Luồng xử lý.** URL, hash duy nhất, hash nội dung, file markdown, thời điểm lấy.
- **Kiến thức cần học.** Data lineage, phát hiện thay đổi.
- **Lỗi thường gặp.** URL dài 1000 không index unique trực tiếp nên dùng `url_hash`.
- **Test liên quan (tự động dò, 3).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_structured_kb_excludes_pending_rows`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_structured_kb_whole_token_partial_name_and_false_refusal_guard`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_academic_qna_group1_hardening`
- **Vị trí.** [sourceCode/BE/services/kb_models.py:30](../../../sourceCode/BE/services/kb_models.py#L30)

<a id="sourcecode-be-services-kb_models-py-kbfaculty"></a>
<!-- def: sourceCode/BE/services/kb_models.py::KbFaculty -->
### `KbFaculty`

`class KbFaculty(KbBase)`

- **Mục đích.** Khoa.
- **Input/Output (tự động dò).** Trường: `__tablename__`, `id: Mapped[int]`, `site_id: Mapped[str]`, `name: Mapped[str]`, `name_folded: Mapped[str]`, `short_name: Mapped[str | None]`, `home_url: Mapped[str | None]`, `description: Mapped[str | None]`, `source_id: Mapped[int | None]`, `created_at: Mapped[datetime]`, `updated_at: Mapped[datetime]`.
- **Luồng xử lý.** Một bản ghi mỗi `site_id`.
- **Kiến thức cần học.** Natural key.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò, 6).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_structured_kb_excludes_pending_rows`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_structured_kb_whole_token_partial_name_and_false_refusal_guard`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_academic_qna_group1_hardening`, `tests/test_kb_structured.py::test_KS08_loader_fills_every_table_with_folded_names_and_sources`, `tests/test_kb_structured.py::test_KS14_real_crawled_data_loads_and_answers_the_example_questions`, `tests/test_kb_structured.py::test_KS18_real_data_has_the_fit_dean_department_heads_and_research_groups`
- **Vị trí.** [sourceCode/BE/services/kb_models.py:43](../../../sourceCode/BE/services/kb_models.py#L43)

<a id="sourcecode-be-services-kb_models-py-kbdepartment"></a>
<!-- def: sourceCode/BE/services/kb_models.py::KbDepartment -->
### `KbDepartment`

`class KbDepartment(KbBase)`

- **Mục đích.** Bộ môn.
- **Input/Output (tự động dò).** Trường: `__tablename__`, `__table_args__`, `id: Mapped[int]`, `faculty_id: Mapped[int]`, `name: Mapped[str]`, `name_folded: Mapped[str]`, `description: Mapped[str | None]`, `source_id: Mapped[int | None]`, `review_status: Mapped[str]`, `created_at: Mapped[datetime]`.
- **Luồng xử lý.** Unique `(faculty_id, name_folded)`.
- **Kiến thức cần học.** Khử trùng theo tên không dấu.
- **Lỗi thường gặp.** Hai tên khác nhau chỉ ở dấu bị coi là một.
- **Test liên quan (tự động dò, 3).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_academic_qna_group1_hardening`, `tests/test_kb_structured.py::test_KS08_loader_fills_every_table_with_folded_names_and_sources`, `tests/test_kb_structured.py::test_KS14_real_crawled_data_loads_and_answers_the_example_questions`
- **Vị trí.** [sourceCode/BE/services/kb_models.py:57](../../../sourceCode/BE/services/kb_models.py#L57)

<a id="sourcecode-be-services-kb_models-py-kblecturer"></a>
<!-- def: sourceCode/BE/services/kb_models.py::KbLecturer -->
### `KbLecturer`

`class KbLecturer(KbBase)`

- **Mục đích.** Giảng viên.
- **Input/Output (tự động dò).** Trường: `__tablename__`, `__table_args__`, `id: Mapped[int]`, `faculty_id: Mapped[int]`, `department_id: Mapped[int | None]`, `full_name: Mapped[str]`, `name_folded: Mapped[str]`, `academic_title: Mapped[str | None]`, `position: Mapped[str | None]`, `bio: Mapped[str | None]`, `profile_url: Mapped[str | None]`, `source_id: Mapped[int | None]`, `review_status: Mapped[str]`, `is_active: Mapped[bool]`, `created_at: Mapped[datetime]`, `updated_at: Mapped[datetime]`.
- **Luồng xử lý.** Chức danh, vị trí, tiểu sử, `is_active`.
- **Kiến thức cần học.** Dữ liệu công khai vẫn là dữ liệu cá nhân.
- **Lỗi thường gặp.** Trùng tên trong cùng khoa va unique.
- **Test liên quan (tự động dò, 7).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_structured_kb_excludes_pending_rows`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_structured_kb_whole_token_partial_name_and_false_refusal_guard`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_academic_qna_group1_hardening`, `tests/test_kb_structured.py::test_KS08_loader_fills_every_table_with_folded_names_and_sources`, `tests/test_kb_structured.py::test_KS10_new_rows_wait_for_review_and_approve_publishes_them`, `tests/test_kb_structured.py::test_KS14_real_crawled_data_loads_and_answers_the_example_questions` …
- **Vị trí.** [sourceCode/BE/services/kb_models.py:70](../../../sourceCode/BE/services/kb_models.py#L70)

<a id="sourcecode-be-services-kb_models-py-kbprogram"></a>
<!-- def: sourceCode/BE/services/kb_models.py::KbProgram -->
### `KbProgram`

`class KbProgram(KbBase)`

- **Mục đích.** Chương trình đào tạo.
- **Input/Output (tự động dò).** Trường: `__tablename__`, `__table_args__`, `id: Mapped[int]`, `faculty_id: Mapped[int]`, `name: Mapped[str]`, `name_folded: Mapped[str]`, `level: Mapped[str | None]`, `description: Mapped[str | None]`, `source_id: Mapped[int | None]`, `review_status: Mapped[str]`, `created_at: Mapped[datetime]`.
- **Luồng xử lý.** `level`, mô tả.
- **Kiến thức cần học.** Như trên.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/kb_models.py:89](../../../sourceCode/BE/services/kb_models.py#L89)

<a id="sourcecode-be-services-kb_models-py-kbcourse"></a>
<!-- def: sourceCode/BE/services/kb_models.py::KbCourse -->
### `KbCourse`

`class KbCourse(KbBase)`

- **Mục đích.** Môn học.
- **Input/Output (tự động dò).** Trường: `__tablename__`, `__table_args__`, `id: Mapped[int]`, `faculty_id: Mapped[int]`, `program_id: Mapped[int | None]`, `course_code: Mapped[str | None]`, `name: Mapped[str]`, `name_folded: Mapped[str]`, `credits: Mapped[Decimal | None]`, `description: Mapped[str | None]`, `source_id: Mapped[int | None]`, `review_status: Mapped[str]`, `created_at: Mapped[datetime]`, `updated_at: Mapped[datetime]`.
- **Luồng xử lý.** `credits` kiểu `Numeric(3,1)`; unique gồm `course_code` nullable.
- **Kiến thức cần học.** DECIMAL; NULL trong unique của MySQL không coi là trùng.
- **Lỗi thường gặp.** Chèn trùng khi `course_code` NULL.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/kb_models.py:103](../../../sourceCode/BE/services/kb_models.py#L103)

<a id="sourcecode-be-services-kb_models-py-kbcourselecturer"></a>
<!-- def: sourceCode/BE/services/kb_models.py::KbCourseLecturer -->
### `KbCourseLecturer`

`class KbCourseLecturer(KbBase)`

- **Mục đích.** Bảng nối môn-giảng viên theo học kỳ.
- **Input/Output (tự động dò).** Trường: `__tablename__`, `course_id: Mapped[int]`, `lecturer_id: Mapped[int]`, `semester: Mapped[str]`, `source_id: Mapped[int | None]`, `review_status: Mapped[str]`.
- **Luồng xử lý.** Khóa chính ghép; `semester` mặc định rỗng.
- **Kiến thức cần học.** Composite primary key.
- **Lỗi thường gặp.** Dùng NULL cho semester không được vì thuộc PK.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/kb_models.py:120](../../../sourceCode/BE/services/kb_models.py#L120)

<a id="sourcecode-be-services-kb_models-py-kbachievement"></a>
<!-- def: sourceCode/BE/services/kb_models.py::KbAchievement -->
### `KbAchievement`

`class KbAchievement(KbBase)`

- **Mục đích.** Thành tích.
- **Input/Output (tự động dò).** Trường: `__tablename__`, `id: Mapped[int]`, `lecturer_id: Mapped[int | None]`, `faculty_id: Mapped[int | None]`, `kind: Mapped[str]`, `year: Mapped[int | None]`, `title: Mapped[str]`, `details: Mapped[str | None]`, `source_id: Mapped[int | None]`, `review_status: Mapped[str]`, `created_at: Mapped[datetime]`.
- **Luồng xử lý.** Gắn giảng viên hoặc khoa; loại; năm.
- **Kiến thức cần học.** Quan hệ tùy chọn.
- **Lỗi thường gặp.** Cả hai khóa ngoại đều NULL.
- **Test liên quan (tự động dò, 4).** `tests/test_kb_structured.py::test_KS09_loading_twice_never_duplicates`, `tests/test_kb_structured.py::test_KS10_new_rows_wait_for_review_and_approve_publishes_them`, `tests/test_kb_structured.py::test_KS17_faculty_level_achievements_load_without_a_lecturer_and_do_not_duplicate`, `tests/test_kb_structured.py::test_KS18_real_data_has_the_fit_dean_department_heads_and_research_groups`
- **Vị trí.** [sourceCode/BE/services/kb_models.py:129](../../../sourceCode/BE/services/kb_models.py#L129)

<a id="sourcecode-be-services-nlu-py"></a>
<!-- file: sourceCode/BE/services/nlu.py -->
## `sourceCode/BE/services/nlu.py`

**Vai trò.** Hiểu câu tiếng Việt/Anh thành ý định xếp lịch. Hai tầng: bộ luật regex xác định (cũng là fallback không "ảo giác") và LLM Llama qua API OpenAI-compatible, kèm hàng loạt "guard" chỉ giữ giá trị có thật trong câu. PIC: khoi.

**Phụ thuộc:** `services.normalizer`, `privacy`, `llm_config`, `inference_queue`, `temporal`, `rag`, `ai_logging`, `telemetry`; `httpx`, `pydantic`. **Được dùng bởi:** `routers/assistant.py`, `routers/tasks.py`; đánh giá bằng `tools/eval_nlu.py`.

**Pipeline `understand_prompt`:** sanitize PII -> normalize -> luật -> lấy ngữ cảnh thời khóa biểu cá nhân (RAG, tối đa 2 đoạn) -> system prompt + few-shot -> POST qua broker FIFO (timeout) -> trích JSON -> Pydantic (retry 1 lần) -> `_finalize` (guard + giải ngày) -> nếu lỗi: log 3 nơi, trả kết quả luật với `fallback_mode=True`.

**Lưu ý kiến trúc cần xác nhận với nhóm:** AGENTS.md mục 10.4 nhắc không tự ý thêm RAG/ngữ cảnh cá nhân vào prompt NLU, trong khi mã hiện tại có `_personal_context` (ghi chú P2-2). Tài liệu chỉ nêu hiện trạng.

**Kiến thức:** prompt engineering, few-shot, `response_format=json_object`, temperature 0, schema validation, hallucination, prompt injection (ngữ cảnh được dặn là dữ liệu), regex Unicode, `unicodedata`, timeout budget.

**Test:** `tests/test_nlu_and_normalizer.py`, `tests/test_ai_layer.py`, `sourceCode/BE/tests/test_p2_ai.py`, `test_privacy_nlu.py`, dữ liệu `sourceCode/BE/tests/data/nlu_eval.jsonl`.

- **File:** [sourceCode/BE/services/nlu.py](../../../sourceCode/BE/services/nlu.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/services/rag.py`, `sourceCode/BE/services/ai_logging.py`, `sourceCode/BE/services/inference_queue.py`, `sourceCode/BE/services/llm_config.py`, `sourceCode/BE/services/normalizer.py`, `sourceCode/BE/services/privacy.py`, `sourceCode/BE/services/telemetry.py`, `sourceCode/BE/services/temporal.py`
- **Được import bởi (tự động dò):** `sourceCode/BE/routers/assistant.py`, `sourceCode/BE/routers/tasks.py`, `sourceCode/BE/services/proposals.py`, `sourceCode/BE/tests/test_ai_endpoints_audit.py`, `sourceCode/BE/tests/test_assistant_reminders_api.py`, `sourceCode/BE/tests/test_audit_fixes.py`, `sourceCode/BE/tests/test_events_and_search_coverage.py`, `sourceCode/BE/tests/test_p2_ai.py`, `sourceCode/BE/tests/test_privacy_nlu.py`, `sourceCode/BE/tools/eval_nlu.py`, `tests/conftest.py`, `tests/test_ai_layer.py`, `tests/test_nlu_and_normalizer.py`, `tests/test_priority1_fixes.py` và 2 file khác

<a id="sourcecode-be-services-nlu-py-nluresult"></a>
<!-- def: sourceCode/BE/services/nlu.py::NluResult -->
### `NluResult`

`class NluResult(BaseModel)`

- **Mục đích.** Hợp đồng đầu ra của NLU.
- **Input/Output (tự động dò).** Trường: `intent: Intent`, `title: str | None`, `duration_minutes: int | None`, `priority: int | None`, `preferred_time_of_day: TimeOfDay | None`, `avoid_time_of_day: TimeOfDay | None`, `date_hint: str | None`, `deadline_hint: str | None`, `window_start: date | None`, `window_end: date | None`, `requested_start: str | None`, `requested_end: str | None`, `deadline: date | None`, `date_assumed: bool`, `needs_clarification: bool`, `clarification_question: str | None`, `profanity_found: bool`, `fallback_mode: bool`, `source: Literal['llm', 'rules']`, `fallback_reason: str | None`. Method: `_validate_duration`, `_validate_priority`.
- **Luồng xử lý.** intent, title, thời lượng, ưu tiên, buổi muốn/tránh, date/deadline hint, cửa sổ ngày đã giải, khung giờ yêu cầu, cờ làm rõ/fallback.
- **Kiến thức cần học.** Pydantic model làm "guardrail" cho output LLM; `Literal`.
- **Lỗi thường gặp.** Gán thuộc tính sau khi tạo không chạy lại validator (không bật `validate_assignment`).
- **Test liên quan (tự động dò, 9).** `sourceCode/BE/tests/test_assistant_reminders_api.py::test_split_task_and_batch_respect_min_break_between_max_blocks`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_reschedule_title_change_and_patch_proposal`, `sourceCode/BE/tests/test_privacy_nlu.py::test_finalize_literal_text_guards_prevent_hallucinations`, `tests/test_nlu_and_normalizer.py::test_NLU13_nlu_result_duration_validator`, `tests/test_nlu_and_normalizer.py::test_NLU14_nlu_result_priority_validator`, `tests/test_nlu_and_normalizer.py::test_NLU15_unknown_intent_default` …
- **Vị trí.** [sourceCode/BE/services/nlu.py:83](../../../sourceCode/BE/services/nlu.py#L83)

<a id="sourcecode-be-services-nlu-py-nluresult-_validate_duration"></a>
<!-- def: sourceCode/BE/services/nlu.py::NluResult._validate_duration -->
### `NluResult._validate_duration`

`def _validate_duration(cls, v: int | float | None) -> int | None`

- **Mục đích.** Giữ thời lượng hợp lệ 15..720.
- **Input/Output (tự động dò).** Vào: `v` (`int | float | None`). Ra: `int | None`.
- **Luồng xử lý.** Ép số, làm tròn; ngoài khoảng/không đọc được thì `None` (không ném lỗi).
- **Kiến thức cần học.** `mode="before"`.
- **Lỗi thường gặp.** Giá trị sai biến thành "thiếu thời lượng" và hệ thống hỏi lại.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/nlu.py:111](../../../sourceCode/BE/services/nlu.py#L111)

<a id="sourcecode-be-services-nlu-py-nluresult-_validate_priority"></a>
<!-- def: sourceCode/BE/services/nlu.py::NluResult._validate_priority -->
### `NluResult._validate_priority`

`def _validate_priority(cls, v: int | None) -> int | None`

- **Mục đích.** Chỉ nhận 1..3.
- **Input/Output (tự động dò).** Vào: `v` (`int | None`). Ra: `int | None`.
- **Luồng xử lý.** Khác thì `None`.
- **Kiến thức cần học.** Lenient validation.
- **Lỗi thường gặp.** Như trên.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/nlu.py:122](../../../sourceCode/BE/services/nlu.py#L122)

<a id="sourcecode-be-services-nlu-py-_word_to_int"></a>
<!-- def: sourceCode/BE/services/nlu.py::_word_to_int -->
### `_word_to_int`

`def _word_to_int(raw: str) -> int | None`

- **Mục đích.** Đổi chữ số bằng lời (Anh/Việt) sang int.
- **Input/Output (tự động dò).** Vào: `raw` (`str`). Ra: `int | None`.
- **Luồng xử lý.** Tra bảng; "couple"=2, "few"=3.
- **Kiến thức cần học.** Lookup table.
- **Lỗi thường gặp.** "sau" vừa là "sáu" không dấu vừa là "sau".
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/nlu.py:266](../../../sourceCode/BE/services/nlu.py#L266)

<a id="sourcecode-be-services-nlu-py-_extract_casual_duration"></a>
<!-- def: sourceCode/BE/services/nlu.py::_extract_casual_duration -->
### `_extract_casual_duration`

`def _extract_casual_duration(text: str) -> int | None`

- **Mục đích.** Bắt cách nói thông tục: "one and a half hr", "nửa tiếng", "hai tiếng".
- **Input/Output (tự động dò).** Vào: `text` (`str`). Ra: `int | None`.
- **Luồng xử lý.** Thử lần lượt nhiều regex theo độ đặc thù; kiểm 15..720.
- **Kiến thức cần học.** Thứ tự ưu tiên pattern.
- **Lỗi thường gặp.** Đổi thứ tự làm "1 and a half" thành 30 phút.
- **Gọi tới trong repo (tự động dò theo tên).** `_word_to_int`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/nlu.py:281](../../../sourceCode/BE/services/nlu.py#L281)

<a id="sourcecode-be-services-nlu-py-_strip_clock_times"></a>
<!-- def: sourceCode/BE/services/nlu.py::_strip_clock_times -->
### `_strip_clock_times`

`def _strip_clock_times(text: str) -> str`

- **Mục đích.** Che các mốc giờ để số của chúng không bị đọc thành thời lượng.
- **Input/Output (tự động dò).** Vào: `text` (`str`). Ra: `str`.
- **Luồng xử lý.** Lần lượt thay khoảng thời lượng, khoảng giờ, mốc một phía, mốc điểm bằng khoảng trắng.
- **Kiến thức cần học.** Masking trước khi trích xuất.
- **Lỗi thường gặp.** "lúc 9h" bị hiểu là 9 tiếng nếu bỏ bước này.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/nlu.py:312](../../../sourceCode/BE/services/nlu.py#L312)

<a id="sourcecode-be-services-nlu-py-_has_explicit_duration"></a>
<!-- def: sourceCode/BE/services/nlu.py::_has_explicit_duration -->
### `_has_explicit_duration`

`def _has_explicit_duration(text: str) -> bool`

- **Mục đích.** Câu có nêu độ dài không.
- **Input/Output (tự động dò).** Vào: `text` (`str`). Ra: `bool`.
- **Luồng xử lý.** Kiểm khoảng thời lượng, rồi các mẫu trên chuỗi đã che.
- **Kiến thức cần học.** Predicate.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_strip_clock_times`, `_extract_casual_duration`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/nlu.py:320](../../../sourceCode/BE/services/nlu.py#L320)

<a id="sourcecode-be-services-nlu-py-_hour24"></a>
<!-- def: sourceCode/BE/services/nlu.py::_hour24 -->
### `_hour24`

`def _hour24(hour: int, period: str | None) -> int`

- **Mục đích.** Đổi giờ + buổi (am/pm/sáng/chiều/trưa/tối) sang 24h.
- **Input/Output (tự động dò).** Vào: `hour` (`int`), `period` (`str | None`). Ra: `int`.
- **Luồng xử lý.** Quy tắc riêng cho 12am/12pm và "trưa".
- **Kiến thức cần học.** Biểu diễn giờ tiếng Việt.
- **Lỗi thường gặp.** "12 tối" giữ 12 theo mã hiện tại.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/nlu.py:333](../../../sourceCode/BE/services/nlu.py#L333)

<a id="sourcecode-be-services-nlu-py-parse_clock_window"></a>
<!-- def: sourceCode/BE/services/nlu.py::parse_clock_window -->
### `parse_clock_window`

`def parse_clock_window(text: str) -> tuple[int, int] | None`

- **Mục đích.** Đọc khoảng giờ "từ A đến B" ra (phút bắt đầu, phút kết thúc).
- **Input/Output (tự động dò).** Vào: `text` (`str`). Ra: `tuple[int, int] | None`.
- **Luồng xử lý.** Che khoảng thời lượng; khớp regex; suy buổi chiều khi mơ hồ; yêu cầu dài 15..720.
- **Kiến thức cần học.** Heuristic mơ hồ AM/PM.
- **Lỗi thường gặp.** Khoảng qua nửa đêm trả `None`.
- **Gọi tới trong repo (tự động dò theo tên).** `_hour24`
- **Test liên quan (tự động dò, 2).** `sourceCode/BE/tests/test_p2_ai.py::test_parse_clock_windows`, `sourceCode/BE/tests/test_privacy_nlu.py::test_clock_range_vs_duration_range_disambiguation`
- **Vị trí.** [sourceCode/BE/services/nlu.py:346](../../../sourceCode/BE/services/nlu.py#L346)

<a id="sourcecode-be-services-nlu-py-parse_clock_constraint"></a>
<!-- def: sourceCode/BE/services/nlu.py::parse_clock_constraint -->
### `parse_clock_constraint`

`def parse_clock_constraint(text: str) -> tuple[int, int] | None`

- **Mục đích.** Thêm mốc một phía: "sau 3h", "before 5pm".
- **Input/Output (tự động dò).** Vào: `text` (`str`). Ra: `tuple[int, int] | None`.
- **Luồng xử lý.** Có khoảng hai phía thì dùng; nếu không, chỉ nhận mốc có `:`/h hoặc buổi; "trước" -> (06:00, X), "sau/lúc" -> (X, 23:00).
- **Kiến thức cần học.** Ràng buộc một phía.
- **Lỗi thường gặp.** "at 4pm" được xem là "từ 16:00 trở đi", không phải đúng 16:00.
- **Gọi tới trong repo (tự động dò theo tên).** `parse_clock_window`, `_hour24`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_casual_durations_and_one_sided_clock_bounds`
- **Vị trí.** [sourceCode/BE/services/nlu.py:371](../../../sourceCode/BE/services/nlu.py#L371)

<a id="sourcecode-be-services-nlu-py-extract_time_range_minutes"></a>
<!-- def: sourceCode/BE/services/nlu.py::extract_time_range_minutes -->
### `extract_time_range_minutes`

`def extract_time_range_minutes(text: str) -> int | None`

- **Mục đích.** Độ dài của khoảng giờ.
- **Input/Output (tự động dò).** Vào: `text` (`str`). Ra: `int | None`.
- **Luồng xử lý.** `end-start` từ `parse_clock_window`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `parse_clock_window`
- **Test liên quan (tự động dò, 2).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_casual_durations_and_one_sided_clock_bounds`, `tests/test_ai_layer.py::test_AI24_range_longer_than_twelve_hours_or_backwards_gives_no_duration`
- **Vị trí.** [sourceCode/BE/services/nlu.py:401](../../../sourceCode/BE/services/nlu.py#L401)

<a id="sourcecode-be-services-nlu-py-has_duration_phrase"></a>
<!-- def: sourceCode/BE/services/nlu.py::has_duration_phrase -->
### `has_duration_phrase`

`def has_duration_phrase(text: str) -> bool`

- **Mục đích.** Câu có thông tin độ dài dưới dạng bất kỳ.
- **Input/Output (tự động dò).** Vào: `text` (`str`). Ra: `bool`.
- **Luồng xử lý.** Thời lượng tường minh hoặc khoảng giờ.
- **Kiến thức cần học.** Dùng để chặn LLM bịa thời lượng.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_has_explicit_duration`, `extract_time_range_minutes`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_casual_durations_and_one_sided_clock_bounds`
- **Vị trí.** [sourceCode/BE/services/nlu.py:407](../../../sourceCode/BE/services/nlu.py#L407)

<a id="sourcecode-be-services-nlu-py-extract_duration_minutes"></a>
<!-- def: sourceCode/BE/services/nlu.py::extract_duration_minutes -->
### `extract_duration_minutes`

`def extract_duration_minutes(text: str) -> int | None`

- **Mục đích.** Trích số phút.
- **Input/Output (tự động dò).** Vào: `text` (`str`). Ra: `int | None`.
- **Luồng xử lý.** Khoảng thời lượng (lấy cận trên) -> "rưỡi" -> thông tục -> giờ+phút -> số+đơn vị -> khoảng giờ.
- **Kiến thức cần học.** Cascade parser; dấu phẩy thập phân tiếng Việt.
- **Lỗi thường gặp.** Đơn vị `m` có thể trùng ngữ cảnh khác (mét).
- **Gọi tới trong repo (tự động dò theo tên).** `_strip_clock_times`, `_extract_casual_duration`, `extract_time_range_minutes`
- **Test liên quan (tự động dò, 2).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_casual_durations_and_one_sided_clock_bounds`, `sourceCode/BE/tests/test_privacy_nlu.py::test_rules_decimal_and_minutes`
- **Vị trí.** [sourceCode/BE/services/nlu.py:412](../../../sourceCode/BE/services/nlu.py#L412)

<a id="sourcecode-be-services-nlu-py-_time_of_day_flags"></a>
<!-- def: sourceCode/BE/services/nlu.py::_time_of_day_flags -->
### `_time_of_day_flags`

`def _time_of_day_flags(text: str) -> tuple[TimeOfDay | None, TimeOfDay | None]`

- **Mục đích.** Tìm buổi muốn và buổi tránh.
- **Input/Output (tự động dò).** Vào: `text` (`str`). Ra: `tuple[TimeOfDay | None, TimeOfDay | None]`.
- **Luồng xử lý.** Tìm từ chỉ buổi; nếu 3 từ ngay trước có phủ định thì là "tránh".
- **Kiến thức cần học.** Negation scope đơn giản.
- **Lỗi thường gặp.** "tối đa" chứa từ "tối" nên có thể bị hiểu là buổi tối.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/nlu.py:447](../../../sourceCode/BE/services/nlu.py#L447)

<a id="sourcecode-be-services-nlu-py-_extract_title"></a>
<!-- def: sourceCode/BE/services/nlu.py::_extract_title -->
### `_extract_title`

`def _extract_title(text: str) -> str | None`

- **Mục đích.** Còn lại gì sau khi bỏ từ yêu cầu, thời lượng, ngày giờ chính là tên hoạt động.
- **Input/Output (tự động dò).** Vào: `text` (`str`). Ra: `str | None`.
- **Luồng xử lý.** Nhiều lượt `re.sub`, bỏ ký tự đặc biệt, gọt giới từ đầu/cuối, cắt 255.
- **Kiến thức cần học.** Slot filling bằng loại trừ.
- **Lỗi thường gặp.** Bỏ nhầm từ nằm trong tên hoạt động (ví dụ "book", "plan", "sang").
- **Gọi tới trong repo (tự động dò theo tên).** `_strip_clock_times`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/nlu.py:463](../../../sourceCode/BE/services/nlu.py#L463)

<a id="sourcecode-be-services-nlu-py-_has_scheduling_verb"></a>
<!-- def: sourceCode/BE/services/nlu.py::_has_scheduling_verb -->
### `_has_scheduling_verb`

`def _has_scheduling_verb(lowered: str) -> bool`

- **Mục đích.** Phân biệt lệnh xếp lịch với câu hỏi về lịch.
- **Input/Output (tự động dò).** Vào: `lowered` (`str`). Ra: `bool`.
- **Luồng xử lý.** Động từ tiếng Việt; mẫu "please schedule"; từ `schedule` nhưng không phải "what is my schedule".
- **Kiến thức cần học.** Intent disambiguation.
- **Lỗi thường gặp.** Danh từ "plan" trong câu hỏi.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/nlu.py:535](../../../sourceCode/BE/services/nlu.py#L535)

<a id="sourcecode-be-services-nlu-py-rule_based_understand"></a>
<!-- def: sourceCode/BE/services/nlu.py::rule_based_understand -->
### `rule_based_understand`

`def rule_based_understand(text: str) -> NluResult`

- **Mục đích.** NLU thuần luật.
- **Input/Output (tự động dò).** Vào: `text` (`str`). Ra: `NluResult`.
- **Luồng xử lý.** Trích thời lượng, buổi, deadline, ngày; suy intent theo thứ tự xóa > dời > xếp > hỏi > unknown; ưu tiên 1 nếu có từ khẩn.
- **Kiến thức cần học.** Hệ luật làm baseline và fallback.
- **Lỗi thường gặp.** Từ khóa trùng tên riêng ("Huy" bị đọc là "huỷ"); router có bù bằng `_has_scheduling_verb`.
- **Gọi tới trong repo (tự động dò theo tên).** `extract_duration_minutes`, `_time_of_day_flags`, `_strip_clock_times`, `_has_explicit_duration`, `extract_time_range_minutes`, `_extract_title`, `_has_scheduling_verb`, `NluResult`
- **Test liên quan (tự động dò, 10).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_b05_b06_nlu_delete_variants_and_english_queries`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_assistant_reset_wide_window_english_dates_and_normalizer`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_casual_durations_and_one_sided_clock_bounds`, `sourceCode/BE/tests/test_privacy_nlu.py::test_rules_extract_duration_and_avoid_evening`, `sourceCode/BE/tests/test_privacy_nlu.py::test_rules_explicit_duration_without_xep`, `sourceCode/BE/tests/test_privacy_nlu.py::test_half_hour_ruoi_duration_and_title` …
- **Vị trí.** [sourceCode/BE/services/nlu.py:547](../../../sourceCode/BE/services/nlu.py#L547)

<a id="sourcecode-be-services-nlu-py-_extract_json_object"></a>
<!-- def: sourceCode/BE/services/nlu.py::_extract_json_object -->
### `_extract_json_object`

`def _extract_json_object(raw: str) -> dict`

- **Mục đích.** Lấy khối JSON đầu-cuối trong câu trả lời model.
- **Input/Output (tự động dò).** Vào: `raw` (`str`). Ra: `dict`.
- **Luồng xử lý.** Từ `{` đầu đến `}` cuối; `json.loads`; phải là object.
- **Kiến thức cần học.** Parse output LLM phòng thủ.
- **Lỗi thường gặp.** Có hai object rời nhau sẽ lỗi parse.
- **Gọi tới trong repo (tự động dò theo tên).** `find`
- **Ném lỗi (tự động dò).** `ValueError('json root is not an object')`; `ValueError('no json object in model output')`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/nlu.py:609](../../../sourceCode/BE/services/nlu.py#L609)

<a id="sourcecode-be-services-nlu-py-log_ai_error"></a>
<!-- def: sourceCode/BE/services/nlu.py::log_ai_error -->
### `log_ai_error`

`def log_ai_error(db: Session | None, user_id: int | None, prompt: str, raw_output: str | None, error_type: AiErrorType, retry_count: int) -> None`

- **Mục đích.** Thêm bản ghi `AiErrorLog`.
- **Input/Output (tự động dò).** Vào: `db` (`Session | None`), `user_id` (`int | None`), `prompt` (`str`), `raw_output` (`str | None`), `error_type` (`AiErrorType`), `retry_count` (`int`). Ra: `None`.
- **Luồng xử lý.** `db=None` thì thôi; `add` + `flush` (caller commit); cắt output 4000.
- **Kiến thức cần học.** Flush so với commit.
- **Lỗi thường gặp.** Request rollback sẽ mất log DB (file JSONL vẫn còn).
- **Gọi tới trong repo (tự động dò theo tên).** `AiErrorLog`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/nlu.py:620](../../../sourceCode/BE/services/nlu.py#L620)

<a id="sourcecode-be-services-nlu-py-_fold_for_guard"></a>
<!-- def: sourceCode/BE/services/nlu.py::_fold_for_guard -->
### `_fold_for_guard`

`def _fold_for_guard(text: str) -> str`

- **Mục đích.** Bỏ dấu tiếng Việt để so khớp văn bản.
- **Input/Output (tự động dò).** Vào: `text` (`str`). Ra: `str`.
- **Luồng xử lý.** `đ`->`d`, NFKD, bỏ combining mark, gộp khoảng trắng.
- **Kiến thức cần học.** Chuẩn hóa Unicode.
- **Lỗi thường gặp.** NFKD không tách `đ`, phải thay riêng.
- **Gọi tới trong repo (tự động dò theo tên).** `normalize`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/nlu.py:662](../../../sourceCode/BE/services/nlu.py#L662)

<a id="sourcecode-be-services-nlu-py-_count_literal_phrase_in_prompt"></a>
<!-- def: sourceCode/BE/services/nlu.py::_count_literal_phrase_in_prompt -->
### `_count_literal_phrase_in_prompt`

`def _count_literal_phrase_in_prompt(phrase: str, prompt: str) -> int`

- **Mục đích.** Đếm cụm từ xuất hiện nguyên từ.
- **Input/Output (tự động dò).** Vào: `phrase` (`str`), `prompt` (`str`). Ra: `int`.
- **Luồng xử lý.** So trên bản đã fold với biên `(?<!\w)...(?!\w)`.
- **Kiến thức cần học.** `re.escape`.
- **Lỗi thường gặp.** So substring thường sẽ khớp "an" trong "ban".
- **Gọi tới trong repo (tự động dò theo tên).** `_fold_for_guard`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/nlu.py:670](../../../sourceCode/BE/services/nlu.py#L670)

<a id="sourcecode-be-services-nlu-py-_literal_phrase_in_prompt"></a>
<!-- def: sourceCode/BE/services/nlu.py::_literal_phrase_in_prompt -->
### `_literal_phrase_in_prompt`

`def _literal_phrase_in_prompt(phrase: str, prompt: str) -> bool`

- **Mục đích.** Cụm từ có trong câu không.
- **Input/Output (tự động dò).** Vào: `phrase` (`str`), `prompt` (`str`). Ra: `bool`.
- **Luồng xử lý.** Đếm > 0.
- **Kiến thức cần học.** Grounding check.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `_count_literal_phrase_in_prompt`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/nlu.py:679](../../../sourceCode/BE/services/nlu.py#L679)

<a id="sourcecode-be-services-nlu-py-_contains_tod_word"></a>
<!-- def: sourceCode/BE/services/nlu.py::_contains_tod_word -->
### `_contains_tod_word`

`def _contains_tod_word(phrase: str) -> bool`

- **Mục đích.** Cụm có chứa từ chỉ buổi không.
- **Input/Output (tự động dò).** Vào: `phrase` (`str`). Ra: `bool`.
- **Luồng xử lý.** Tách token, so danh sách.
- **Kiến thức cần học.** Loại date_hint lẫn buổi.
- **Lỗi thường gặp.** "sang tuần" (chuyển sang) cũng chứa "sang".
- **Gọi tới trong repo (tự động dò theo tên).** `_fold_for_guard`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/nlu.py:684](../../../sourceCode/BE/services/nlu.py#L684)

<a id="sourcecode-be-services-nlu-py-_prompt_supports_tod"></a>
<!-- def: sourceCode/BE/services/nlu.py::_prompt_supports_tod -->
### `_prompt_supports_tod`

`def _prompt_supports_tod(bucket: str, prompt: str) -> bool`

- **Mục đích.** Câu có bằng chứng cho buổi mà LLM nói không.
- **Input/Output (tự động dò).** Vào: `bucket` (`str`), `prompt` (`str`). Ra: `bool`.
- **Luồng xử lý.** Từ gợi ý theo buổi hoặc số kèm am/pm.
- **Kiến thức cần học.** Anti-hallucination.
- **Lỗi thường gặp.** Từ "am" tiếng Việt/Anh có thể gây dương tính giả.
- **Gọi tới trong repo (tự động dò theo tên).** `_literal_phrase_in_prompt`, `_fold_for_guard`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/nlu.py:690](../../../sourceCode/BE/services/nlu.py#L690)

<a id="sourcecode-be-services-nlu-py-_title_grounded_in_prompt"></a>
<!-- def: sourceCode/BE/services/nlu.py::_title_grounded_in_prompt -->
### `_title_grounded_in_prompt`

`def _title_grounded_in_prompt(title: str, prompt: str) -> bool`

- **Mục đích.** Tên do LLM đưa ra có bám câu gốc không.
- **Input/Output (tự động dò).** Vào: `title` (`str`), `prompt` (`str`). Ra: `bool`.
- **Luồng xử lý.** Ít nhất một token có nghĩa trùng.
- **Kiến thức cần học.** Grounding mức token.
- **Lỗi thường gặp.** Ngưỡng một token khá lỏng.
- **Gọi tới trong repo (tự động dò theo tên).** `_fold_for_guard`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/nlu.py:703](../../../sourceCode/BE/services/nlu.py#L703)

<a id="sourcecode-be-services-nlu-py-_finalize"></a>
<!-- def: sourceCode/BE/services/nlu.py::_finalize -->
### `_finalize`

`def _finalize(result: NluResult, rules: NluResult, prompt: str, now: datetime, norm_profanity: bool, *, parent_title: str | None=None, parent_duration: int | None=None) -> NluResult`

- **Mục đích.** Hậu xử lý chung cho kết quả LLM và luật.
- **Input/Output (tự động dò).** Vào: `result` (`NluResult`), `rules` (`NluResult`), `prompt` (`str`), `now` (`datetime`), `norm_profanity` (`bool`), `parent_title` (`str | None`), `parent_duration` (`int | None`). Ra: `NluResult`.
- **Luồng xử lý.** Thời lượng theo chữ viết thắng model; kế thừa từ parent; guard title, intent, date, deadline; giải cửa sổ ngày và kẹp theo deadline; hỏi lại khi thiếu thời lượng/tên; guard priority và buổi; gắn khung giờ.
- **Kiến thức cần học.** Deterministic post-processing quanh LLM; "model đề xuất, luật quyết định".
- **Lỗi thường gặp.** Thêm trường mới vào prompt mà không thêm guard cho phép giá trị bịa đi thẳng vào lịch.
- **Gọi tới trong repo (tự động dò theo tên).** `has_duration_phrase`, `_title_grounded_in_prompt`, `_literal_phrase_in_prompt`, `_contains_tod_word`, `_fold_for_guard`, `_count_literal_phrase_in_prompt`, `resolve_date_hint`, `_prompt_supports_tod`, `parse_clock_constraint`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_privacy_nlu.py::test_finalize_literal_text_guards_prevent_hallucinations`
- **Vị trí.** [sourceCode/BE/services/nlu.py:713](../../../sourceCode/BE/services/nlu.py#L713)

<a id="sourcecode-be-services-nlu-py-_personal_context"></a>
<!-- def: sourceCode/BE/services/nlu.py::_personal_context -->
### `_personal_context`

`def _personal_context(user_id: int | None, prompt: str) -> list[str]`

- **Mục đích.** Lấy đoạn thời khóa biểu liên quan của chính user.
- **Input/Output (tự động dò).** Vào: `user_id` (`int | None`), `prompt` (`str`). Ra: `list[str]`.
- **Luồng xử lý.** `rag.retrieve(k=2)`; mọi lỗi thì trả rỗng; sanitize từng đoạn.
- **Kiến thức cần học.** RAG theo tenant; nội dung truy hồi là dữ liệu không đáng tin.
- **Lỗi thường gặp.** Thêm ngữ cảnh làm prompt dài, tăng latency.
- **Gọi tới trong repo (tự động dò theo tên).** `retrieve`, `sanitize_prompt`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/nlu.py:836](../../../sourceCode/BE/services/nlu.py#L836)

<a id="sourcecode-be-services-nlu-py-understand_prompt"></a>
<!-- def: sourceCode/BE/services/nlu.py::understand_prompt -->
### `understand_prompt`

`def understand_prompt(prompt: str, reference_now: datetime, *, db: Session | None=None, user_id: int | None=None, client: httpx.Client | None=None, parent_title: str | None=None, parent_duration: int | None=None) -> NluResult`

- **Mục đích.** Điểm vào NLU; không bao giờ ném lỗi vì AI.
- **Input/Output (tự động dò).** Vào: `prompt` (`str`), `reference_now` (`datetime`), `db` (`Session | None`), `user_id` (`int | None`), `client` (`httpx.Client | None`), `parent_title` (`str | None`), `parent_duration` (`int | None`). Ra: `NluResult`.
- **Luồng xử lý.** Yêu cầu `reference_now` aware; normalize; kết quả luật; cấu hình endpoint/model/timeout (tôn trọng monkeypatch); chỉ gọi endpoint riêng tư (`assert_private_endpoint`); vòng gọi qua broker với ngân sách thời gian, retry 1 lần khi JSON/schema sai; xử lý riêng câu chỉ có khoảng giờ và "unknown"; timeout/queue -> TIMEOUT, mạng/HTTP/endpoint -> INFRA_CRASH; ghi log lỗi (JSONL + DB + call log).
- **Kiến thức cần học.** Timeout budget tổng, retry có điều kiện, exception hierarchy của httpx, dependency injection `client` để test.
- **Lỗi thường gặp.** Hàm đồng bộ; model chậm hơn 3 s luôn rơi fallback (chỉnh `LLM_TIMEOUT_SECONDS`).
- **Gọi tới trong repo (tự động dò theo tên).** `normalize_text`, `sanitize_prompt`, `NluResult`, `rule_based_understand`, `_finalize`, `_personal_context`, `normalize_chat_completions_url`, `resolve_vllm_endpoint`, `resolve_llm_model`, `resolve_llm_timeout`, `Timeout`, `build_llm_headers`, `Client`, `assert_private_endpoint`
- **Ném lỗi (tự động dò).** `httpx.TimeoutException('NLU total timeout budget exhausted')`; `ValueError('reference_now must be timezone-aware')`
- **Test liên quan (tự động dò, 16).** `sourceCode/BE/tests/test_audit_fixes.py::test_b5_b6_c1_c2_normalizer_search_rag_and_nlu_budget`, `sourceCode/BE/tests/test_p2_ai.py::test_llm_result_gets_window_and_few_shot_prompt`, `sourceCode/BE/tests/test_p2_ai.py::test_temporal_hallucination_dropped`, `sourceCode/BE/tests/test_p2_ai.py::test_missing_duration_asks_clarification`, `sourceCode/BE/tests/test_p2_ai.py::test_failures_are_taxonomized`, `sourceCode/BE/tests/test_p2_ai.py::test_profanity_flagged_not_blocking` …
- **Vị trí.** [sourceCode/BE/services/nlu.py:848](../../../sourceCode/BE/services/nlu.py#L848)

<a id="sourcecode-be-services-nlu-py-understand_prompt-_do_post"></a>
<!-- def: sourceCode/BE/services/nlu.py::understand_prompt._do_post -->
### `understand_prompt._do_post`

`def _do_post()`

- **Mục đích.** Một lần POST trong broker.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Tính timeout còn lại, gửi kèm header nếu có khóa.
- **Kiến thức cần học.** Closure.
- **Lỗi thường gặp.** Timeout phải tính tại thời điểm tới lượt, không phải lúc xếp hàng.
- **Gọi tới trong repo (tự động dò theo tên).** `Timeout`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/nlu.py:932](../../../sourceCode/BE/services/nlu.py#L932)

<a id="sourcecode-be-services-normalizer-py"></a>
<!-- file: sourceCode/BE/services/normalizer.py -->
## `sourceCode/BE/services/normalizer.py`

**Vai trò.** Chuẩn hóa tiếng Việt không dấu, teencode, emoji, tục tĩu trước khi NLU. PIC: khoi. **Được dùng bởi:** `services/nlu.py`, `services/search_engine.py`.

**Kiến thức:** Unicode NFC/NFD, `re.subn`, biên từ, thứ tự thay thế khóa dài trước, nhập nhằng ngôn ngữ.

**Test:** `tests/test_nlu_and_normalizer.py`, `sourceCode/BE/tests/test_p2_ai.py`.

- **File:** [sourceCode/BE/services/normalizer.py](../../../sourceCode/BE/services/normalizer.py)
- **Được import bởi (tự động dò):** `sourceCode/BE/services/nlu.py`, `sourceCode/BE/services/search_engine.py`, `sourceCode/BE/tests/test_audit_fixes.py`, `sourceCode/BE/tests/test_events_and_search_coverage.py`, `sourceCode/BE/tests/test_p2_ai.py`, `sourceCode/BE/tools/eval_nlu.py`, `tests/bench_pure.py`, `tests/test_nlu_and_normalizer.py`, `tests/test_priority1_fixes.py`

<a id="sourcecode-be-services-normalizer-py-normalizedtext"></a>
<!-- def: sourceCode/BE/services/normalizer.py::NormalizedText -->
### `NormalizedText`

`class NormalizedText`

- **Mục đích.** Kết quả chuẩn hóa kèm dấu vết thay đổi.
- **Input/Output (tự động dò).** Trường: `text: str`, `original: str`, `profanity_found: bool`, `changes: list[str]`.
- **Luồng xử lý.** `text`, `original`, `profanity_found`, `changes`.
- **Kiến thức cần học.** Truy vết biến đổi dữ liệu.
- **Lỗi thường gặp.** Lưu `original` chưa sanitize PII vào log.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/normalizer.py:52](../../../sourceCode/BE/services/normalizer.py#L52)

<a id="sourcecode-be-services-normalizer-py-_has_vietnamese_context"></a>
<!-- def: sourceCode/BE/services/normalizer.py::_has_vietnamese_context -->
### `_has_vietnamese_context`

`def _has_vietnamese_context(text: str) -> bool`

- **Mục đích.** Quyết định có nên thay các token nhập nhằng.
- **Input/Output (tự động dò).** Vào: `text` (`str`). Ra: `bool`.
- **Luồng xử lý.** Có ký tự ngoài ASCII, hoặc có từ đánh dấu tiếng Việt, hoặc cụm quen thuộc.
- **Kiến thức cần học.** Nhận diện ngôn ngữ nhẹ.
- **Lỗi thường gặp.** Câu tiếng Anh có "mai" (tên riêng) bị coi là tiếng Việt.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/normalizer.py:62](../../../sourceCode/BE/services/normalizer.py#L62)

<a id="sourcecode-be-services-normalizer-py-_word_sub"></a>
<!-- def: sourceCode/BE/services/normalizer.py::_word_sub -->
### `_word_sub`

`def _word_sub(text: str, mapping: dict[str, str], changes: list[str], tag: str) -> str`

- **Mục đích.** Thay nguyên từ theo từ điển, ghi lại thay đổi.
- **Input/Output (tự động dò).** Vào: `text` (`str`), `mapping` (`dict[str, str]`), `changes` (`list[str]`), `tag` (`str`). Ra: `str`.
- **Luồng xử lý.** Khóa dài trước; bỏ khóa nhập nhằng trong câu tiếng Anh; xử lý riêng `k` (không thay sau chữ số, ví dụ "50 k").
- **Kiến thức cần học.** Lookaround, `nonlocal`.
- **Lỗi thường gặp.** Khôi phục dấu theo từ điển có thể sai nghĩa ("gio" thành "giờ").
- **Gọi tới trong repo (tự động dò theo tên).** `_has_vietnamese_context`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/normalizer.py:77](../../../sourceCode/BE/services/normalizer.py#L77)

<a id="sourcecode-be-services-normalizer-py-_word_sub-_replace_k"></a>
<!-- def: sourceCode/BE/services/normalizer.py::_word_sub._replace_k -->
### `_word_sub._replace_k`

`def _replace_k(match: re.Match[str]) -> str`

- **Mục đích.** Callback thay `k` thành "không" có điều kiện.
- **Input/Output (tự động dò).** Vào: `match` (`re.Match[str]`). Ra: `str`.
- **Luồng xử lý.** Ký tự trước là số thì giữ nguyên; đếm số lần thay.
- **Kiến thức cần học.** Callback của `re.sub`.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/normalizer.py:92](../../../sourceCode/BE/services/normalizer.py#L92)

<a id="sourcecode-be-services-normalizer-py-normalize_text"></a>
<!-- def: sourceCode/BE/services/normalizer.py::normalize_text -->
### `normalize_text`

`def normalize_text(raw: str) -> NormalizedText`

- **Mục đích.** Pipeline chuẩn hóa, không ném lỗi.
- **Input/Output (tự động dò).** Vào: `raw` (`str`). Ra: `NormalizedText`.
- **Luồng xử lý.** NFC; bỏ emoji/ký hiệu; rút ký tự lặp còn 2; bỏ từ tục; khôi phục dấu; teencode; "cho toi" thành "cho tôi"; gộp trắng.
- **Kiến thức cần học.** Thứ tự bước ảnh hưởng kết quả.
- **Lỗi thường gặp.** Ký tự bị loại (ví dụ `&`, `#`, `@`) làm mất thông tin mã môn đặc biệt.
- **Gọi tới trong repo (tự động dò theo tên).** `normalize`, `_word_sub`, `NormalizedText`
- **Test liên quan (tự động dò, 20).** `sourceCode/BE/tests/test_audit_fixes.py::test_b5_b6_c1_c2_normalizer_search_rag_and_nlu_budget`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_assistant_reset_wide_window_english_dates_and_normalizer`, `sourceCode/BE/tests/test_p2_ai.py::test_normalizer_non_diacritic_and_teencode`, `sourceCode/BE/tests/test_p2_ai.py::test_normalizer_profanity_emoji_specials`, `sourceCode/BE/tests/test_p2_ai.py::test_normalizer_keeps_duration_h_and_empty`, `tests/test_nlu_and_normalizer.py::test_NLU01_profanity_removed_from_text` …
- **Vị trí.** [sourceCode/BE/services/normalizer.py:110](../../../sourceCode/BE/services/normalizer.py#L110)

<a id="sourcecode-be-services-rag-py"></a>
<!-- file: sourceCode/BE/services/rag.py -->
## `sourceCode/BE/services/rag.py`

**Vai trò.** RAG cục bộ: tách chunk, embedding bằng feature hashing (không tải model), vector index mỗi user trong một file JSON mã hóa Fernet. PIC: khoi.

**Phụ thuộc:** `services.privacy` (mã hóa), `services.ai_logging`, `services.parser` (import trễ). **Được dùng bởi:** `services/nlu.py`, `services/search_engine.py`, `routers/assistant.py`, `ingestion.py`, `auth.py`, `main.py`, script crawler `load_into_backend_kb.py`.

**Biến môi trường:** `RAG_DATA_DIR` (mặc định `sourceCode/BE/data/rag`; cần volume bền khi chạy Docker), `DATA_ENCRYPTION_KEY`.

**Kiến thức (AI + DE):** chunking và overlap, bag-of-ngrams, feature hashing (CRC32, dấu ±), L2 normalize, cosine = dot product, ngưỡng điểm, top-k, brute force O(n·d), khóa file đa nền tảng (`msvcrt`/`fcntl`), ghi nguyên tử. Giới hạn: embedding hashing không hiểu đồng nghĩa; thay bằng sentence-transformer thì phải dựng lại index.

**Test:** `tests/test_rag_quality.py`, `tests/test_be_rag_timetable.py`, `tests/test_crypto.py`, `sourceCode/BE/tests/test_p2_ai.py`.

- **File:** [sourceCode/BE/services/rag.py](../../../sourceCode/BE/services/rag.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/services/ai_logging.py`, `sourceCode/BE/services/privacy.py`, `sourceCode/BE/services/parser.py`
- **Được import bởi (tự động dò):** `sourceCode/BE/main.py`, `sourceCode/BE/routers/assistant.py`, `sourceCode/BE/routers/auth.py`, `sourceCode/BE/routers/ingestion.py`, `sourceCode/BE/services/nlu.py`, `sourceCode/BE/services/search_engine.py`, `sourceCode/BE/tests/test_ai_endpoints_audit.py`, `sourceCode/BE/tests/test_audit_fixes.py`, `sourceCode/BE/tests/test_auth.py`, `sourceCode/BE/tests/test_events_and_search_coverage.py`, `sourceCode/BE/tests/test_p2_ai.py`, `sourceCode/Database/knowledgebase/crawler/kb_load.py`, `sourceCode/Database/knowledgebase/crawler/load_into_backend_kb.py`, `tests/conftest.py` và 5 file khác

<a id="sourcecode-be-services-rag-py-indexdecryptionerror"></a>
<!-- def: sourceCode/BE/services/rag.py::IndexDecryptionError -->
### `IndexDecryptionError`

`class IndexDecryptionError(RuntimeError)`

- **Mục đích.** Từ chối ghi đè index không đọc được.
- **Input/Output (tự động dò).** Lớp không khai báo trường ở thân lớp.
- **Luồng xử lý.** Ném khi `_save` sau một lần giải mã lỗi.
- **Kiến thức cần học.** Fail safe cho dữ liệu mã hóa.
- **Lỗi thường gặp.** Đổi `DATA_ENCRYPTION_KEY`: khôi phục khóa cũ hoặc `clear()` rồi index lại.
- **Test liên quan (tự động dò, 2).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_b08_b09_b12_b15_security_rag_and_deadlock_fixes`, `tests/test_crypto.py::TestEncryptedVectorIndex.test_wrong_key_then_write_overwrites_old_data`
- **Vị trí.** [sourceCode/BE/services/rag.py:36](../../../sourceCode/BE/services/rag.py#L36)

<a id="sourcecode-be-services-rag-py-fold"></a>
<!-- def: sourceCode/BE/services/rag.py::fold -->
### `fold`

`def fold(text: str) -> str`

- **Mục đích.** Bỏ dấu và hạ chữ.
- **Input/Output (tự động dò).** Vào: `text` (`str`). Ra: `str`.
- **Luồng xử lý.** NFD, bỏ ký tự loại `Mn`.
- **Kiến thức cần học.** Unicode combining marks.
- **Lỗi thường gặp.** Mất phân biệt "ban"/"bàn"/"bán".
- **Gọi tới trong repo (tự động dò theo tên).** `normalize`
- **Test liên quan (tự động dò, 1).** `tests/test_kb_crawler.py::test_KB03_fold_removes_vietnamese_accents`
- **Vị trí.** [sourceCode/BE/services/rag.py:95](../../../sourceCode/BE/services/rag.py#L95)

<a id="sourcecode-be-services-rag-py-_canonicalize_for_embed"></a>
<!-- def: sourceCode/BE/services/rag.py::_canonicalize_for_embed -->
### `_canonicalize_for_embed`

`def _canonicalize_for_embed(text: str) -> str`

- **Mục đích.** Chuẩn hóa thứ trong tuần và mở rộng viết tắt trước khi embed.
- **Input/Output (tự động dò).** Vào: `text` (`str`). Ra: `str`.
- **Luồng xử lý.** Thay mẫu thứ bằng token riêng; nối thêm dạng đầy đủ của viết tắt môn.
- **Kiến thức cần học.** Query/document expansion.
- **Lỗi thường gặp.** "mon" trong "mon hoc" (môn học) khớp mẫu Monday.
- **Gọi tới trong repo (tự động dò theo tên).** `fold`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/rag.py:101](../../../sourceCode/BE/services/rag.py#L101)

<a id="sourcecode-be-services-rag-py-embed"></a>
<!-- def: sourceCode/BE/services/rag.py::embed -->
### `embed`

`def embed(text: str, dim: int=EMBED_DIM) -> list[float]`

- **Mục đích.** Vector 512 chiều xác định.
- **Input/Output (tự động dò).** Vào: `text` (`str`), `dim` (`int`). Ra: `list[float]`.
- **Luồng xử lý.** Đặc trưng từ, cặp từ, trigram ký tự; CRC32 chọn ô và dấu; chuẩn hóa L2.
- **Kiến thức cần học.** Hashing trick, va chạm hash.
- **Lỗi thường gặp.** Đổi `EMBED_DIM` hay cách canonicalize làm vector cũ không tương thích.
- **Gọi tới trong repo (tự động dò theo tên).** `_canonicalize_for_embed`
- **Test liên quan (tự động dò, 2).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_b08_b09_b12_b15_security_rag_and_deadlock_fixes`, `sourceCode/BE/tests/test_p2_ai.py::test_embedding_ignores_diacritics_and_ranks`
- **Vị trí.** [sourceCode/BE/services/rag.py:113](../../../sourceCode/BE/services/rag.py#L113)

<a id="sourcecode-be-services-rag-py-_split_long_line"></a>
<!-- def: sourceCode/BE/services/rag.py::_split_long_line -->
### `_split_long_line`

`def _split_long_line(line: str, size: int) -> list[str]`

- **Mục đích.** Cắt dòng quá dài mà không mất chữ.
- **Input/Output (tự động dò).** Vào: `line` (`str`), `size` (`int`). Ra: `list[str]`.
- **Luồng xử lý.** Gộp theo câu; câu dài cắt tại khoảng trắng; không có thì cắt cứng.
- **Kiến thức cần học.** Sentence segmentation đơn giản.
- **Lỗi thường gặp.** Viết tắt có dấu chấm bị tách câu.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/rag.py:132](../../../sourceCode/BE/services/rag.py#L132)

<a id="sourcecode-be-services-rag-py-chunk_text"></a>
<!-- def: sourceCode/BE/services/rag.py::chunk_text -->
### `chunk_text`

`def chunk_text(text: str, size: int=CHUNK_CHARS, overlap: int=CHUNK_OVERLAP) -> list[str]`

- **Mục đích.** Tạo chunk <= 400 ký tự có overlap theo đơn vị nguyên vẹn.
- **Input/Output (tự động dò).** Vào: `text` (`str`), `size` (`int`), `overlap` (`int`). Ra: `list[str]`.
- **Luồng xử lý.** Tách dòng/câu thành unit; gom đến đầy; mang theo các unit cuối vừa 80 ký tự.
- **Kiến thức cần học.** Chunking strategy ảnh hưởng chất lượng retrieval.
- **Lỗi thường gặp.** Bảng bị tách mất tiêu đề cột.
- **Gọi tới trong repo (tự động dò theo tên).** `_split_long_line`
- **Test liên quan (tự động dò, 2).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_academic_fallback_dedup_language_urls_and_sentence_chunking`, `sourceCode/BE/tests/test_p2_ai.py::test_chunking_keeps_rows_whole`
- **Vị trí.** [sourceCode/BE/services/rag.py:164](../../../sourceCode/BE/services/rag.py#L164)

<a id="sourcecode-be-services-rag-py-hit"></a>
<!-- def: sourceCode/BE/services/rag.py::Hit -->
### `Hit`

`class Hit`

- **Mục đích.** Một kết quả truy hồi.
- **Input/Output (tự động dò).** Trường: `text: str`, `score: float`, `source: str`.
- **Luồng xử lý.** `text`, `score`, `source`.
- **Kiến thức cần học.** Retrieval result có nguồn.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/rag.py:201](../../../sourceCode/BE/services/rag.py#L201)

<a id="sourcecode-be-services-rag-py-_file_lock"></a>
<!-- def: sourceCode/BE/services/rag.py::_file_lock -->
### `_file_lock`

`def _file_lock(lock_path: Path)`

- **Mục đích.** Khóa liên tiến trình bằng lockfile.
- **Input/Output (tự động dò).** Vào: `lock_path` (`Path`). Ra: generator.
- **Luồng xử lý.** Windows dùng `msvcrt.locking` 1 byte; Unix dùng `flock`; nền khác không khóa.
- **Kiến thức cần học.** Context manager, advisory lock.
- **Lỗi thường gặp.** `LK_LOCK` trên Windows chỉ thử khoảng 10 giây rồi ném lỗi.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/rag.py:208](../../../sourceCode/BE/services/rag.py#L208)

<a id="sourcecode-be-services-rag-py-vectorindex"></a>
<!-- def: sourceCode/BE/services/rag.py::VectorIndex -->
### `VectorIndex`

`class VectorIndex`

- **Mục đích.** Kho vector theo `owner_id`.
- **Input/Output (tự động dò).** Trường: `_lock`. Method: `__init__`, `_load`, `_save`, `__len__`, `replace_source`, `replace_sources_batch`, `drop_sources_starting_with`, `has_sources_matching`, `drop_sources_matching`, `clear`, `search`.
- **Luồng xử lý.** File `owner_<id>.idx` mã hóa; khóa thread cấp lớp cộng file lock.
- **Kiến thức cần học.** Cô lập tenant ở mức file.
- **Lỗi thường gặp.** Mỗi lần khởi tạo giải mã và parse cả file: chi phí tăng theo kích thước.
- **Test liên quan (tự động dò, 10).** `sourceCode/BE/tests/test_audit_fixes.py::test_b5_b6_c1_c2_normalizer_search_rag_and_nlu_budget`, `sourceCode/BE/tests/test_auth.py::test_delete_account_hard_deletes_all_user_data_and_revokes_tokens`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_b08_b09_b12_b15_security_rag_and_deadlock_fixes`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_academic_fallback_dedup_language_urls_and_sentence_chunking`, `sourceCode/BE/tests/test_p2_ai.py::test_embedding_ignores_diacritics_and_ranks`, `sourceCode/BE/tests/test_p2_ai.py::test_index_encrypted_isolated_and_replaced` …
- **Vị trí.** [sourceCode/BE/services/rag.py:237](../../../sourceCode/BE/services/rag.py#L237)

<a id="sourcecode-be-services-rag-py-vectorindex-__init__"></a>
<!-- def: sourceCode/BE/services/rag.py::VectorIndex.__init__ -->
### `VectorIndex.__init__`

`def __init__(self, owner_id: int, directory: Path | None=None) -> None`

- **Mục đích.** Mở index.
- **Input/Output (tự động dò).** Vào: `owner_id` (`int`), `directory` (`Path | None`). Ra: `None`.
- **Luồng xử lý.** Dựng đường dẫn, nạp nội dung.
- **Kiến thức cần học.** `int()` chống path injection.
- **Lỗi thường gặp.** Hai instance giữ bản sao cũ; thao tác ghi sẽ nạp lại dưới khóa.
- **Gọi tới trong repo (tự động dò theo tên).** `_load`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/rag.py:242](../../../sourceCode/BE/services/rag.py#L242)

<a id="sourcecode-be-services-rag-py-vectorindex-_load"></a>
<!-- def: sourceCode/BE/services/rag.py::VectorIndex._load -->
### `VectorIndex._load`

`def _load(self) -> list[dict]`

- **Mục đích.** Đọc và giải mã.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `list[dict]`.
- **Luồng xử lý.** Không có file: rỗng; giải mã/JSON/cấu trúc sai: đặt cờ lỗi và trả rỗng.
- **Kiến thức cần học.** Phân biệt "rỗng" và "hỏng".
- **Lỗi thường gặp.** Tìm kiếm trên index hỏng trả rỗng, chỉ thấy lỗi trong log.
- **Gọi tới trong repo (tự động dò theo tên).** `decrypt_text`, `error`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/rag.py:249](../../../sourceCode/BE/services/rag.py#L249)

<a id="sourcecode-be-services-rag-py-vectorindex-_save"></a>
<!-- def: sourceCode/BE/services/rag.py::VectorIndex._save -->
### `VectorIndex._save`

`def _save(self) -> None`

- **Mục đích.** Ghi mã hóa nguyên tử.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `None`.
- **Luồng xử lý.** Cờ lỗi thì ném; file tạm, `fsync`, `os.replace`.
- **Kiến thức cần học.** Durability.
- **Lỗi thường gặp.** Windows từ chối replace nếu file đang bị giữ.
- **Gọi tới trong repo (tự động dò theo tên).** `IndexDecryptionError`, `encrypt_text`
- **Ném lỗi (tự động dò).** `IndexDecryptionError(f'Refusing to overwrite unreadable encrypted ind…`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/rag.py:273](../../../sourceCode/BE/services/rag.py#L273)

<a id="sourcecode-be-services-rag-py-vectorindex-__len__"></a>
<!-- def: sourceCode/BE/services/rag.py::VectorIndex.__len__ -->
### `VectorIndex.__len__`

`def __len__(self) -> int`

- **Mục đích.** Số chunk.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `int`.
- **Luồng xử lý.** `len(items)`.
- **Kiến thức cần học.** Dunder method.
- **Lỗi thường gặp.** `if index:` trả False khi rỗng.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/rag.py:291](../../../sourceCode/BE/services/rag.py#L291)

<a id="sourcecode-be-services-rag-py-vectorindex-replace_source"></a>
<!-- def: sourceCode/BE/services/rag.py::VectorIndex.replace_source -->
### `VectorIndex.replace_source`

`def replace_source(self, source: str, chunks: list[str]) -> int`

- **Mục đích.** Thay toàn bộ chunk của một nguồn.
- **Input/Output (tự động dò).** Vào: `source` (`str`), `chunks` (`list[str]`). Ra: `int`.
- **Luồng xử lý.** Gọi bản batch.
- **Kiến thức cần học.** Idempotent upsert theo source.
- **Lỗi thường gặp.** Hai file cùng tên đè nhau.
- **Gọi tới trong repo (tự động dò theo tên).** `replace_sources_batch`
- **Test liên quan (tự động dò, 14).** `sourceCode/BE/tests/test_audit_fixes.py::test_b5_b6_c1_c2_normalizer_search_rag_and_nlu_budget`, `sourceCode/BE/tests/test_auth.py::test_delete_account_hard_deletes_all_user_data_and_revokes_tokens`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_b08_b09_b12_b15_security_rag_and_deadlock_fixes`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_academic_fallback_dedup_language_urls_and_sentence_chunking`, `sourceCode/BE/tests/test_p2_ai.py::test_embedding_ignores_diacritics_and_ranks`, `sourceCode/BE/tests/test_p2_ai.py::test_index_encrypted_isolated_and_replaced` …
- **Vị trí.** [sourceCode/BE/services/rag.py:294](../../../sourceCode/BE/services/rag.py#L294)

<a id="sourcecode-be-services-rag-py-vectorindex-replace_sources_batch"></a>
<!-- def: sourceCode/BE/services/rag.py::VectorIndex.replace_sources_batch -->
### `VectorIndex.replace_sources_batch`

`def replace_sources_batch(self, source_chunks: list[tuple[str, list[str]]]) -> int`

- **Mục đích.** Thay nhiều nguồn một lần.
- **Input/Output (tự động dò).** Vào: `source_chunks` (`list[tuple[str, list[str]]]`). Ra: `int`.
- **Luồng xử lý.** Dưới khóa: nạp lại, bỏ nguồn đích, embed và thêm, lưu; trả số chunk.
- **Kiến thức cần học.** Read-modify-write có khóa.
- **Lỗi thường gặp.** Embed bên trong khóa làm người ghi khác chờ lâu.
- **Gọi tới trong repo (tự động dò theo tên).** `_file_lock`, `_load`, `embed`, `_save`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/rag.py:298](../../../sourceCode/BE/services/rag.py#L298)

<a id="sourcecode-be-services-rag-py-vectorindex-drop_sources_starting_with"></a>
<!-- def: sourceCode/BE/services/rag.py::VectorIndex.drop_sources_starting_with -->
### `VectorIndex.drop_sources_starting_with`

`def drop_sources_starting_with(self, prefix: str) -> int`

- **Mục đích.** Xóa nguồn theo tiền tố.
- **Input/Output (tự động dò).** Vào: `prefix` (`str`). Ra: `int`.
- **Luồng xử lý.** Gọi `drop_sources_matching`.
- **Kiến thức cần học.** Namespacing bằng tiền tố.
- **Lỗi thường gặp.** Tiền tố rỗng xóa tất cả.
- **Gọi tới trong repo (tự động dò theo tên).** `drop_sources_matching`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/rag.py:312](../../../sourceCode/BE/services/rag.py#L312)

<a id="sourcecode-be-services-rag-py-vectorindex-has_sources_matching"></a>
<!-- def: sourceCode/BE/services/rag.py::VectorIndex.has_sources_matching -->
### `VectorIndex.has_sources_matching`

`def has_sources_matching(self, predicate) -> bool`

- **Mục đích.** Có nguồn thỏa điều kiện không.
- **Input/Output (tự động dò).** Vào: `predicate`. Ra: `bool`.
- **Luồng xử lý.** `any`.
- **Kiến thức cần học.** Predicate.
- **Lỗi thường gặp.** Dựa trên bản nạp lúc khởi tạo.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/rag.py:316](../../../sourceCode/BE/services/rag.py#L316)

<a id="sourcecode-be-services-rag-py-vectorindex-drop_sources_matching"></a>
<!-- def: sourceCode/BE/services/rag.py::VectorIndex.drop_sources_matching -->
### `VectorIndex.drop_sources_matching`

`def drop_sources_matching(self, predicate) -> int`

- **Mục đích.** Xóa theo predicate nguyên tử.
- **Input/Output (tự động dò).** Vào: `predicate`. Ra: `int`.
- **Luồng xử lý.** Khóa, nạp, lọc, lưu nếu có thay đổi.
- **Kiến thức cần học.** Như trên.
- **Lỗi thường gặp.** Index lỗi giải mã: items rỗng nên không xóa gì.
- **Gọi tới trong repo (tự động dò theo tên).** `_file_lock`, `_load`, `_save`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/rag.py:320](../../../sourceCode/BE/services/rag.py#L320)

<a id="sourcecode-be-services-rag-py-vectorindex-clear"></a>
<!-- def: sourceCode/BE/services/rag.py::VectorIndex.clear -->
### `VectorIndex.clear`

`def clear(self) -> None`

- **Mục đích.** Xóa index.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `None`.
- **Luồng xử lý.** Reset cờ, `unlink`.
- **Kiến thức cần học.** Hard delete file.
- **Lỗi thường gặp.** Không đảo ngược.
- **Gọi tới trong repo (tự động dò theo tên).** `_file_lock`
- **Test liên quan (tự động dò, 2).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_b08_b09_b12_b15_security_rag_and_deadlock_fixes`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_academic_rag_vietnamese_vs_english_bilingual_policy`
- **Vị trí.** [sourceCode/BE/services/rag.py:331](../../../sourceCode/BE/services/rag.py#L331)

<a id="sourcecode-be-services-rag-py-vectorindex-search"></a>
<!-- def: sourceCode/BE/services/rag.py::VectorIndex.search -->
### `VectorIndex.search`

`def search(self, query: str, k: int=3) -> list[Hit]`

- **Mục đích.** Top-k theo tích vô hướng.
- **Input/Output (tự động dò).** Vào: `query` (`str`), `k` (`int`). Ra: `list[Hit]`.
- **Luồng xử lý.** Embed query, chấm mọi item, sắp giảm.
- **Kiến thức cần học.** Cosine similarity trên vector đơn vị.
- **Lỗi thường gặp.** Không lọc ngưỡng ở đây.
- **Gọi tới trong repo (tự động dò theo tên).** `embed`, `Hit`
- **Test liên quan (tự động dò, 6).** `sourceCode/BE/tests/test_p2_ai.py::test_embedding_ignores_diacritics_and_ranks`, `tests/test_be_rag_timetable.py::test_RG02_second_import_keeps_the_first_unless_replacing`, `tests/test_crypto.py::TestEncryptedVectorIndex.test_index_persists_and_reloads`, `tests/test_rag_quality.py::TestRetrievalQuality.test_ranking_is_deterministic`, `tests/test_rag_quality.py::TestOutOfScopeRejection.test_rejection_and_false_rejection_rates`, `tests/test_rag_quality.py::TestOutOfScopeRejection.test_empty_query_scores_zero`
- **Vị trí.** [sourceCode/BE/services/rag.py:337](../../../sourceCode/BE/services/rag.py#L337)

<a id="sourcecode-be-services-rag-py-ingest_file"></a>
<!-- def: sourceCode/BE/services/rag.py::ingest_file -->
### `ingest_file`

`def ingest_file(owner_id: int, file_bytes: bytes, filename: str, directory: Path | None=None) -> int`

- **Mục đích.** File -> text -> chunk -> index.
- **Input/Output (tự động dò).** Vào: `owner_id` (`int`), `file_bytes` (`bytes`), `filename` (`str`), `directory` (`Path | None`). Ra: `int`.
- **Luồng xử lý.** Lỗi trích xuất hoặc rỗng: log và `ValueError`.
- **Kiến thức cần học.** Pipeline ingest, lazy import.
- **Lỗi thường gặp.** PDF scan không có lớp text cần OCR.
- **Gọi tới trong repo (tự động dò theo tên).** `extract_raw_text_from_file`, `log_ai_failure`, `chunk_text`, `VectorIndex`, `replace_source`
- **Ném lỗi (tự động dò).** `ValueError(f'no readable text found in {filename}')`; `ValueError(f'cannot extract text from {filename}: {exc}')`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_p2_ai.py::test_ingest_text_file_and_failures`
- **Vị trí.** [sourceCode/BE/services/rag.py:343](../../../sourceCode/BE/services/rag.py#L343)

<a id="sourcecode-be-services-rag-py-describe_timetable_row"></a>
<!-- def: sourceCode/BE/services/rag.py::describe_timetable_row -->
### `describe_timetable_row`

`def describe_timetable_row(row) -> str`

- **Mục đích.** Một dòng mô tả lịch bằng tiếng Việt để tìm kiếm.
- **Input/Output (tự động dò).** Vào: `row`. Ra: `str`.
- **Luồng xử lý.** Ghép mã, tên, loại, thứ, giờ, phòng, khoảng ngày.
- **Kiến thức cần học.** Verbalization dữ liệu có cấu trúc.
- **Lỗi thường gặp.** Đổi mẫu câu cần re-index.
- **Test liên quan (tự động dò, 1).** `tests/test_be_rag_timetable.py::test_RG05_row_description_is_readable_vietnamese_with_dates`
- **Vị trí.** [sourceCode/BE/services/rag.py:368](../../../sourceCode/BE/services/rag.py#L368)

<a id="sourcecode-be-services-rag-py-index_timetable_rows"></a>
<!-- def: sourceCode/BE/services/rag.py::index_timetable_rows -->
### `index_timetable_rows`

`def index_timetable_rows(owner_id: int, batch_id: str, rows: list, replace_previous: bool=False, directory: Path | None=None) -> int`

- **Mục đích.** Index một lô import.
- **Input/Output (tự động dò).** Vào: `owner_id` (`int`), `batch_id` (`str`), `rows` (`list`), `replace_previous` (`bool`), `directory` (`Path | None`). Ra: `int`.
- **Luồng xử lý.** `replace_previous` thì xóa mọi nguồn `timetable-`; nguồn mới `timetable-<batch>`.
- **Kiến thức cần học.** Đồng bộ với quy tắc re-import DB.
- **Lỗi thường gặp.** Sửa/xóa event thủ công sau đó không cập nhật index.
- **Gọi tới trong repo (tự động dò theo tên).** `VectorIndex`, `drop_sources_starting_with`, `chunk_text`, `describe_timetable_row`, `replace_source`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/rag.py:379](../../../sourceCode/BE/services/rag.py#L379)

<a id="sourcecode-be-services-rag-py-retrieve"></a>
<!-- def: sourceCode/BE/services/rag.py::retrieve -->
### `retrieve`

`def retrieve(owner_id: int, query: str, k: int=3, directory: Path | None=None, log_misses: bool=True) -> list[Hit]`

- **Mục đích.** Truy hồi top-k đạt ngưỡng 0.22.
- **Input/Output (tự động dò).** Vào: `owner_id` (`int`), `query` (`str`), `k` (`int`), `directory` (`Path | None`), `log_misses` (`bool`). Ra: `list[Hit]`.
- **Luồng xử lý.** Index rỗng trả rỗng; không đạt thì log `RAG_LOW_SCORE` (nếu bật).
- **Kiến thức cần học.** Precision/recall theo ngưỡng.
- **Lỗi thường gặp.** Chỉnh ngưỡng mà không chạy `tests/test_rag_quality.py`.
- **Gọi tới trong repo (tự động dò theo tên).** `VectorIndex`, `log_ai_failure`
- **Test liên quan (tự động dò, 4).** `sourceCode/BE/tests/test_p2_ai.py::test_ingest_text_file_and_failures`, `tests/test_be_rag_timetable.py::test_RG01_commit_indexes_the_timetable_and_retrieval_finds_the_class`, `tests/test_be_rag_timetable.py::test_RG03_each_user_has_a_private_index`, `tests/test_kb_crawler.py::test_KB10_loader_indexes_pages_so_retrieval_finds_them`
- **Vị trí.** [sourceCode/BE/services/rag.py:394](../../../sourceCode/BE/services/rag.py#L394)

<a id="sourcecode-be-services-search_engine-py"></a>
<!-- file: sourceCode/BE/services/search_engine.py -->
## `sourceCode/BE/services/search_engine.py`

**Vai trò.** Ba phần: (1) tìm lịch cá nhân bằng SQL + vector, không LLM (PIC khoi); (2) hỏi đáp học vụ bằng RAG đầy đủ trên bảng `kb_*` và vector index dùng chung `owner_id=0` (PIC khoi); (3) engine tìm khung giờ trống xác định (PIC lam).

**Phụ thuộc:** `database`, `models`, `services.rag`, `kb_models`, `llm_config`, `inference_queue`, `privacy`, `normalizer`, `temporal`, `ai_logging`, `telemetry`; tùy chọn `sentence_transformers`.

**Biến môi trường:** `ENABLE_NEURAL_SEARCH_FALLBACK`, `SEARCH_NEURAL_EMBED_MODEL`, cùng các biến LLM.

**Kiến thức:** information retrieval (lexical, vector, hybrid, rerank), RAG (retrieve -> pack -> generate -> cite), grounding và từ chối trả lời, interval merging, `zip_longest` để xen kẽ nguồn.

**Test:** `tests/test_be_ingestion_search.py`, `test_rag_quality.py`, `test_scheduling_engine.py`, `test_free_slots_accuracy.py`, `test_kb_structured.py`, `sourceCode/BE/tests/test_events_and_search_coverage.py`; eval `tests/search_eval.jsonl`.

**Các hằng số cần hiểu:** `VECTOR_SIMILARITY_THRESHOLD=0.25`, `NEURAL_FALLBACK_THRESHOLD=0.42`, `MIN_TIER1_RESULTS=1`, `MAX_RAG_CONTEXT_CHARS=2400`; các từ điển `COURSE_ABBREVIATIONS`, `SEMANTIC_CONCEPT_CLUSTERS`, `_KB_ABBREVIATIONS` là nơi bổ sung tri thức miền.

- **File:** [sourceCode/BE/services/search_engine.py](../../../sourceCode/BE/services/search_engine.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/services/rag.py`, `sourceCode/BE/services/ai_logging.py`, `sourceCode/BE/services/inference_queue.py`, `sourceCode/BE/services/llm_config.py`, `sourceCode/BE/services/kb_models.py`, `sourceCode/BE/services/normalizer.py`, `sourceCode/BE/services/privacy.py`, `sourceCode/BE/services/telemetry.py`, `sourceCode/BE/services/temporal.py`
- **Được import bởi (tự động dò):** `QA  docs/db_checks.py`, `sourceCode/BE/main.py`, `sourceCode/BE/routers/assistant.py`, `sourceCode/BE/routers/search.py`, `sourceCode/BE/services/proposals.py`, `sourceCode/BE/tests/test_ai_endpoints_audit.py`, `sourceCode/BE/tests/test_audit_fixes.py`, `sourceCode/BE/tests/test_events_and_search_coverage.py`, `sourceCode/Database/knowledgebase/crawler/load_into_backend_kb.py`, `tests/bench_pure.py`, `tests/test_be_ingestion_search.py`, `tests/test_free_slots_accuracy.py`, `tests/test_kb_crawler.py`, `tests/test_scheduling_engine.py`

<a id="sourcecode-be-services-search_engine-py-_expand_course_abbreviations"></a>
<!-- def: sourceCode/BE/services/search_engine.py::_expand_course_abbreviations -->
### `_expand_course_abbreviations`

`def _expand_course_abbreviations(text: str) -> str`

- **Mục đích.** Mở rộng viết tắt môn thành tên đầy đủ.
- **Input/Output (tự động dò).** Vào: `text` (`str`). Ra: `str`.
- **Luồng xử lý.** Khóa dài trước, thay nguyên từ không phân biệt hoa thường.
- **Kiến thức cần học.** Query expansion.
- **Lỗi thường gặp.** Biên dịch regex mỗi lần gọi (tốn CPU); viết tắt trùng từ thường.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/search_engine.py:298](../../../sourceCode/BE/services/search_engine.py#L298)

<a id="sourcecode-be-services-search_engine-py-_extract_concept_tags"></a>
<!-- def: sourceCode/BE/services/search_engine.py::_extract_concept_tags -->
### `_extract_concept_tags`

`def _extract_concept_tags(text: str, course_code: str='') -> list[str]`

- **Mục đích.** Gắn nhãn khái niệm cho văn bản.
- **Input/Output (tự động dò).** Vào: `text` (`str`), `course_code` (`str`). Ra: `list[str]`.
- **Luồng xử lý.** Fold; khớp cụm từ hoặc tiền tố mã môn với cụm trong `SEMANTIC_CONCEPT_CLUSTERS`.
- **Kiến thức cần học.** Ontology thủ công.
- **Lỗi thường gặp.** Thiếu cụm thì môn không được nhóm.
- **Gọi tới trong repo (tự động dò theo tên).** `fold`, `_expand_course_abbreviations`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/search_engine.py:313](../../../sourceCode/BE/services/search_engine.py#L313)

<a id="sourcecode-be-services-search_engine-py-_build_semantic_vector"></a>
<!-- def: sourceCode/BE/services/search_engine.py::_build_semantic_vector -->
### `_build_semantic_vector`

`def _build_semantic_vector(text: str, course_code: str='') -> list[float]`

- **Mục đích.** Vector có tăng trọng số khái niệm.
- **Input/Output (tự động dò).** Vào: `text` (`str`), `course_code` (`str`). Ra: `list[float]`.
- **Luồng xử lý.** Nối nhãn lặp 2 lần rồi `rag.embed`.
- **Kiến thức cần học.** Feature boosting.
- **Lỗi thường gặp.** Tăng quá mức làm mọi môn cùng nhóm giống nhau.
- **Gọi tới trong repo (tự động dò theo tên).** `_expand_course_abbreviations`, `_extract_concept_tags`, `embed`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/search_engine.py:336](../../../sourceCode/BE/services/search_engine.py#L336)

<a id="sourcecode-be-services-search_engine-py-_cosine_similarity"></a>
<!-- def: sourceCode/BE/services/search_engine.py::_cosine_similarity -->
### `_cosine_similarity`

`def _cosine_similarity(vec_a: list[float], vec_b: list[float]) -> float`

- **Mục đích.** Độ tương đồng.
- **Input/Output (tự động dò).** Vào: `vec_a` (`list[float]`), `vec_b` (`list[float]`). Ra: `float`.
- **Luồng xử lý.** Tích vô hướng.
- **Kiến thức cần học.** Cosine trên vector đã chuẩn hóa.
- **Lỗi thường gặp.** `zip` cắt âm thầm khi khác chiều (model neural và hash).
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/search_engine.py:350](../../../sourceCode/BE/services/search_engine.py#L350)

<a id="sourcecode-be-services-search_engine-py-is_scheduling_command"></a>
<!-- def: sourceCode/BE/services/search_engine.py::is_scheduling_command -->
### `is_scheduling_command`

`def is_scheduling_command(raw_query: str) -> bool`

- **Mục đích.** Câu trong tab Search có phải lệnh xếp lịch.
- **Input/Output (tự động dò).** Vào: `raw_query` (`str`). Ra: `bool`.
- **Luồng xử lý.** Chuẩn hóa rồi regex.
- **Kiến thức cần học.** Intent routing.
- **Lỗi thường gặp.** Câu hỏi quy chế có chữ "đăng ký lịch" có thể bị định tuyến nhầm.
- **Gọi tới trong repo (tự động dò theo tên).** `normalize_text`, `sanitize_prompt`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/search_engine.py:379](../../../sourceCode/BE/services/search_engine.py#L379)

<a id="sourcecode-be-services-search_engine-py-_compute_neural_fallback_scores"></a>
<!-- def: sourceCode/BE/services/search_engine.py::_compute_neural_fallback_scores -->
### `_compute_neural_fallback_scores`

`def _compute_neural_fallback_scores(query_keywords: str, candidate_texts: list[str]) -> list[float]`

- **Mục đích.** Điểm từ sentence-transformer khi tầng 1 ít kết quả.
- **Input/Output (tự động dò).** Vào: `query_keywords` (`str`), `candidate_texts` (`list[str]`). Ra: `list[float]`.
- **Luồng xử lý.** Lazy load một lần nếu bật cờ; mọi lỗi trả 0.
- **Kiến thức cần học.** Tiered retrieval, lazy singleton.
- **Lỗi thường gặp.** Lần đầu có thể tải model từ Internet; không có trong requirements.
- **Gọi tới trong repo (tự động dò theo tên).** `_cosine_similarity`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/search_engine.py:390](../../../sourceCode/BE/services/search_engine.py#L390)

<a id="sourcecode-be-services-search_engine-py-_detect_time_of_day"></a>
<!-- def: sourceCode/BE/services/search_engine.py::_detect_time_of_day -->
### `_detect_time_of_day`

`def _detect_time_of_day(text: str) -> str | None`

- **Mục đích.** Buổi trong câu tìm.
- **Input/Output (tự động dò).** Vào: `text` (`str`). Ra: `str | None`.
- **Luồng xử lý.** Regex.
- **Kiến thức cần học.** Filter extraction.
- **Lỗi thường gặp.** "tối" trong "tối đa".
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/search_engine.py:429](../../../sourceCode/BE/services/search_engine.py#L429)

<a id="sourcecode-be-services-search_engine-py-_detect_event_kind"></a>
<!-- def: sourceCode/BE/services/search_engine.py::_detect_event_kind -->
### `_detect_event_kind`

`def _detect_event_kind(text: str) -> EventKind | None`

- **Mục đích.** Suy loại thi/deadline.
- **Input/Output (tự động dò).** Vào: `text` (`str`). Ra: `EventKind | None`.
- **Luồng xử lý.** Regex marker rõ ràng.
- **Kiến thức cần học.** Chỉ lọc khi chắc.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/search_engine.py:446](../../../sourceCode/BE/services/search_engine.py#L446)

<a id="sourcecode-be-services-search_engine-py-optimize_search_query"></a>
<!-- def: sourceCode/BE/services/search_engine.py::optimize_search_query -->
### `optimize_search_query`

`def optimize_search_query(raw_query: str, reference_now: datetime) -> dict[str, Any]`

- **Mục đích.** Câu tìm tự do thành bộ lọc có cấu trúc.
- **Input/Output (tự động dò).** Vào: `raw_query` (`str`), `reference_now` (`datetime`). Ra: `dict[str, Any]`.
- **Luồng xử lý.** Sanitize, normalize, mở viết tắt; tách phòng, ngày (cho phép quá khứ), buổi, loại; phần còn lại là từ khóa.
- **Kiến thức cần học.** Query understanding.
- **Lỗi thường gặp.** Buổi chỉ áp dụng khi có ngày.
- **Gọi tới trong repo (tự động dò theo tên).** `ensure_aware`, `sanitize_prompt`, `normalize_text`, `_expand_course_abbreviations`, `_detect_time_of_day`, `_detect_event_kind`, `resolve_date_hint`
- **Test liên quan (tự động dò, 2).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_search_events_filters_semantic_and_b16_redirect`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_search_date_word_boundary_ctdl_not_thursday`
- **Vị trí.** [sourceCode/BE/services/search_engine.py:461](../../../sourceCode/BE/services/search_engine.py#L461)

<a id="sourcecode-be-services-search_engine-py-_compute_lexical_score"></a>
<!-- def: sourceCode/BE/services/search_engine.py::_compute_lexical_score -->
### `_compute_lexical_score`

`def _compute_lexical_score(query_keywords: str, candidate_text: str) -> float`

- **Mục đích.** Điểm khớp từ.
- **Input/Output (tự động dò).** Vào: `query_keywords` (`str`), `candidate_text` (`str`). Ra: `float`.
- **Luồng xử lý.** Cụm nguyên 1.0; nếu không thì 0.85 × tỉ lệ token trúng.
- **Kiến thức cần học.** Token overlap.
- **Lỗi thường gặp.** Token 1 ký tự bị bỏ (ví dụ "1" trong "vật lý 1").
- **Gọi tới trong repo (tự động dò theo tên).** `fold`, `_expand_course_abbreviations`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/search_engine.py:517](../../../sourceCode/BE/services/search_engine.py#L517)

<a id="sourcecode-be-services-search_engine-py-execute_local_search"></a>
<!-- def: sourceCode/BE/services/search_engine.py::execute_local_search -->
### `execute_local_search`

`def execute_local_search(db: Session, owner_id: int, structured_filters: dict[str, Any]) -> list[EventDomain]`

- **Mục đích.** Tìm sự kiện của user.
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `owner_id` (`int`), `structured_filters` (`dict[str, Any]`). Ra: `list[EventDomain]`.
- **Luồng xử lý.** SQL lọc owner/thời gian/kind/phòng; không từ khóa trả theo thời gian; có từ khóa: lexical + vector, bỏ hit thuần vector khi đã có lexical cho truy vấn cụ thể; fallback neural; sắp theo điểm rồi giờ; ghi `_scores` vào dict filter.
- **Kiến thức cần học.** Hybrid ranking, SQL pre-filter.
- **Lỗi thường gặp.** Hàm sửa dict đầu vào; embed mọi ứng viên mỗi request. `ilike` với `%` hay `_` trong phòng được hiểu là wildcard.
- **Gọi tới trong repo (tự động dò theo tên).** `active_events_stmt`, `to_domain`, `active_courses_stmt`, `_build_semantic_vector`, `_compute_lexical_score`, `_cosine_similarity`, `fold`, `_expand_course_abbreviations`, `_compute_neural_fallback_scores`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/search_engine.py:538](../../../sourceCode/BE/services/search_engine.py#L538)

<a id="sourcecode-be-services-search_engine-py-verify_and_format_search_results"></a>
<!-- def: sourceCode/BE/services/search_engine.py::verify_and_format_search_results -->
### `verify_and_format_search_results`

`def verify_and_format_search_results(results: list[EventDomain], structured_filters: dict[str, Any]) -> list[dict[str, Any]]`

- **Mục đích.** Kiểm lại bất biến và serialize.
- **Input/Output (tự động dò).** Vào: `results` (`list[EventDomain]`), `structured_filters` (`dict[str, Any]`). Ra: `list[dict[str, Any]]`.
- **Luồng xử lý.** Lọc lần hai; đổi giờ VN; gắn điểm.
- **Kiến thức cần học.** Defense in depth.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `from_db_to_vn`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/search_engine.py:649](../../../sourceCode/BE/services/search_engine.py#L649)

<a id="sourcecode-be-services-search_engine-py-_is_academic_rag_refusal"></a>
<!-- def: sourceCode/BE/services/search_engine.py::_is_academic_rag_refusal -->
### `_is_academic_rag_refusal`

`def _is_academic_rag_refusal(answer: str) -> bool`

- **Mục đích.** Câu trả lời có phải từ chối hoàn toàn.
- **Input/Output (tự động dò).** Vào: `answer` (`str`). Ra: `bool`.
- **Luồng xử lý.** Khớp mẫu từ chối trên bản bỏ dấu; có "tuy nhiên/ngoài ra" kèm nội dung đủ dài thì không coi là từ chối.
- **Kiến thức cần học.** Output classification.
- **Lỗi thường gặp.** Mô hình đổi cách diễn đạt sẽ lọt.
- **Gọi tới trong repo (tự động dò theo tên).** `fold`
- **Test liên quan (tự động dò, 2).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_structured_kb_whole_token_partial_name_and_false_refusal_guard`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_academic_qna_group1_hardening`
- **Vị trí.** [sourceCode/BE/services/search_engine.py:764](../../../sourceCode/BE/services/search_engine.py#L764)

<a id="sourcecode-be-services-search_engine-py-_get_academic_kb_dir"></a>
<!-- def: sourceCode/BE/services/search_engine.py::_get_academic_kb_dir -->
### `_get_academic_kb_dir`

`def _get_academic_kb_dir(directory: Path | None=None) -> Path`

- **Mục đích.** Thư mục index học vụ.
- **Input/Output (tự động dò).** Vào: `directory` (`Path | None`). Ra: `Path`.
- **Luồng xử lý.** `RAG_DIR/academic_kb` trừ khi truyền vào.
- **Kiến thức cần học.** Test isolation.
- **Lỗi thường gặp.** Volume Docker phải giữ thư mục này.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/search_engine.py:786](../../../sourceCode/BE/services/search_engine.py#L786)

<a id="sourcecode-be-services-search_engine-py-ingest_academic_document"></a>
<!-- def: sourceCode/BE/services/search_engine.py::ingest_academic_document -->
### `ingest_academic_document`

`def ingest_academic_document(file_bytes: bytes, filename: str, *, directory: Path | None=None) -> int`

- **Mục đích.** Nạp tài liệu vào KB dùng chung.
- **Input/Output (tự động dò).** Vào: `file_bytes` (`bytes`), `filename` (`str`), `directory` (`Path | None`). Ra: `int`.
- **Luồng xử lý.** `rag.ingest_file(0, ...)`.
- **Kiến thức cần học.** Namespace dùng chung.
- **Lỗi thường gặp.** Tài liệu sai nội dung ảnh hưởng mọi user.
- **Gọi tới trong repo (tự động dò theo tên).** `_get_academic_kb_dir`, `ingest_file`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/search_engine.py:796](../../../sourceCode/BE/services/search_engine.py#L796)

<a id="sourcecode-be-services-search_engine-py-_expand_kb_abbreviations"></a>
<!-- def: sourceCode/BE/services/search_engine.py::_expand_kb_abbreviations -->
### `_expand_kb_abbreviations`

`def _expand_kb_abbreviations(text: str) -> str`

- **Mục đích.** Ghép mã môn bị tách và mở viết tắt học vụ.
- **Input/Output (tự động dò).** Vào: `text` (`str`). Ra: `str`.
- **Luồng xử lý.** "CSC 10001" thành "CSC10001"; mở viết tắt môn rồi viết tắt KB.
- **Kiến thức cần học.** Normalization.
- **Lỗi thường gặp.** "may", "exam" tiếng Anh/Việt bị dịch ngoài ý.
- **Gọi tới trong repo (tự động dò theo tên).** `_expand_course_abbreviations`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_academic_qna_group1_hardening`
- **Vị trí.** [sourceCode/BE/services/search_engine.py:961](../../../sourceCode/BE/services/search_engine.py#L961)

<a id="sourcecode-be-services-search_engine-py-_contains_whole_phrase"></a>
<!-- def: sourceCode/BE/services/search_engine.py::_contains_whole_phrase -->
### `_contains_whole_phrase`

`def _contains_whole_phrase(haystack: str, phrase: str) -> bool`

- **Mục đích.** Cụm xuất hiện nguyên từ.
- **Input/Output (tự động dò).** Vào: `haystack` (`str`), `phrase` (`str`). Ra: `bool`.
- **Luồng xử lý.** Lookaround.
- **Kiến thức cần học.** Regex.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/search_engine.py:971](../../../sourceCode/BE/services/search_engine.py#L971)

<a id="sourcecode-be-services-search_engine-py-_is_direct_entity_lookup"></a>
<!-- def: sourceCode/BE/services/search_engine.py::_is_direct_entity_lookup -->
### `_is_direct_entity_lookup`

`def _is_direct_entity_lookup(q_fold: str, q_tokens: list[str]) -> bool`

- **Mục đích.** Truy vấn ngắn chỉ hỏi tên/mã.
- **Input/Output (tự động dò).** Vào: `q_fold` (`str`), `q_tokens` (`list[str]`). Ra: `bool`.
- **Luồng xử lý.** 1..5 token và không có cụm hỏi quy định/vai trò.
- **Kiến thức cần học.** Routing heuristic.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_academic_qna_group1_hardening`
- **Vị trí.** [sourceCode/BE/services/search_engine.py:979](../../../sourceCode/BE/services/search_engine.py#L979)

<a id="sourcecode-be-services-search_engine-py-_is_personal_schedule_query"></a>
<!-- def: sourceCode/BE/services/search_engine.py::_is_personal_schedule_query -->
### `_is_personal_schedule_query`

`def _is_personal_schedule_query(raw_text: str) -> bool`

- **Mục đích.** Câu hỏi lịch cá nhân lạc sang tab học vụ.
- **Input/Output (tự động dò).** Vào: `raw_text` (`str`). Ra: `bool`.
- **Luồng xử lý.** Không có từ khóa học vụ và khớp mẫu đại từ/ngày.
- **Kiến thức cần học.** Guard clause.
- **Lỗi thường gặp.** Câu có cả hai loại bị coi là học vụ.
- **Gọi tới trong repo (tự động dò theo tên).** `fold`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/search_engine.py:984](../../../sourceCode/BE/services/search_engine.py#L984)

<a id="sourcecode-be-services-search_engine-py-_pack_rag_context"></a>
<!-- def: sourceCode/BE/services/search_engine.py::_pack_rag_context -->
### `_pack_rag_context`

`def _pack_rag_context(hits: list[rag.Hit], max_chars: int=MAX_RAG_CONTEXT_CHARS) -> str`

- **Mục đích.** Đóng gói ngữ cảnh trong ngân sách ký tự.
- **Input/Output (tự động dò).** Vào: `hits` (`list[rag.Hit]`), `max_chars` (`int`). Ra: `str`.
- **Luồng xử lý.** Đánh số nguồn, cắt đoạn cuối.
- **Kiến thức cần học.** Context window budgeting (vLLM chạy cửa sổ khoảng 2048 token theo ghi chú trong mã).
- **Lỗi thường gặp.** Ký tự không phải token; tiếng Việt tốn nhiều token hơn.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/search_engine.py:992](../../../sourceCode/BE/services/search_engine.py#L992)

<a id="sourcecode-be-services-search_engine-py-_token_set"></a>
<!-- def: sourceCode/BE/services/search_engine.py::_token_set -->
### `_token_set`

`def _token_set(folded_text: str) -> set[str]`

- **Mục đích.** Tập token.
- **Input/Output (tự động dò).** Vào: `folded_text` (`str`). Ra: `set[str]`.
- **Luồng xử lý.** `re.findall(\w+)`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/search_engine.py:1010](../../../sourceCode/BE/services/search_engine.py#L1010)

<a id="sourcecode-be-services-search_engine-py-_retrieve_structured_kb_hits"></a>
<!-- def: sourceCode/BE/services/search_engine.py::_retrieve_structured_kb_hits -->
### `_retrieve_structured_kb_hits`

`def _retrieve_structured_kb_hits(db: Session | None, normalized_query: str, top_k: int=3) -> list[rag.Hit]`

- **Mục đích.** Tìm trong bảng `kb_*` đã duyệt.
- **Input/Output (tự động dò).** Vào: `db` (`Session | None`), `normalized_query` (`str`), `top_k` (`int`). Ra: `list[rag.Hit]`.
- **Luồng xử lý.** Nạp khoa/bộ môn/nguồn; giảng viên active + APPROVED cùng thành tích; bộ môn, chương trình, môn APPROVED; chấm điểm theo khớp tên/vai trò/token; định dạng thành `Hit` kèm URL nguồn; mọi lỗi trả rỗng.
- **Kiến thức cần học.** Scoring thủ công, lineage thành citation.
- **Lỗi thường gặp.** Tải cả bảng mỗi truy vấn; `except Exception` che lỗi schema; bảng khoa không lọc review.
- **Gọi tới trong repo (tự động dò theo tên).** `fold`, `_expand_kb_abbreviations`, `_token_set`, `_contains_whole_phrase`, `Hit`
- **Test liên quan (tự động dò, 3).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_structured_kb_excludes_pending_rows`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_structured_kb_whole_token_partial_name_and_false_refusal_guard`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_academic_qna_group1_hardening`
- **Vị trí.** [sourceCode/BE/services/search_engine.py:1015](../../../sourceCode/BE/services/search_engine.py#L1015)

<a id="sourcecode-be-services-search_engine-py-_is_english_academic_query"></a>
<!-- def: sourceCode/BE/services/search_engine.py::_is_english_academic_query -->
### `_is_english_academic_query`

`def _is_english_academic_query(raw_text: str, normalized_plain: str | None=None) -> bool`

- **Mục đích.** Có nên dịch câu hỏi.
- **Input/Output (tự động dò).** Vào: `raw_text` (`str`), `normalized_plain` (`str | None`). Ra: `bool`.
- **Luồng xử lý.** Có dấu tiếng Việt thì False; bỏ mã môn; đếm từ gợi ý Anh/Việt không dấu.
- **Kiến thức cần học.** Language identification theo từ điển.
- **Lỗi thường gặp.** Câu ngắn mơ hồ.
- **Gọi tới trong repo (tự động dò theo tên).** `normalize_text`, `fold`
- **Test liên quan (tự động dò, 2).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_academic_rag_vietnamese_vs_english_bilingual_policy`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_academic_fallback_dedup_language_urls_and_sentence_chunking`
- **Vị trí.** [sourceCode/BE/services/search_engine.py:1233](../../../sourceCode/BE/services/search_engine.py#L1233)

<a id="sourcecode-be-services-search_engine-py-_translate_query_to_vietnamese_keywords"></a>
<!-- def: sourceCode/BE/services/search_engine.py::_translate_query_to_vietnamese_keywords -->
### `_translate_query_to_vietnamese_keywords`

`def _translate_query_to_vietnamese_keywords(query: str, *, client: httpx.Client | None=None, user_id: int | None=None, normalized_plain: str | None=None) -> str`

- **Mục đích.** Dịch câu tiếng Anh sang từ khóa Việt qua LLM.
- **Input/Output (tự động dò).** Vào: `query` (`str`), `client` (`httpx.Client | None`), `user_id` (`int | None`), `normalized_plain` (`str | None`). Ra: `str`.
- **Luồng xử lý.** Timeout <= 4 s, endpoint riêng, qua broker, log; lỗi trả rỗng.
- **Kiến thức cần học.** Query translation.
- **Lỗi thường gặp.** Thêm một lượt LLM làm tăng độ trễ.
- **Gọi tới trong repo (tự động dò theo tên).** `_is_english_academic_query`, `resolve_vllm_endpoint`, `resolve_llm_model`, `resolve_llm_timeout`, `Timeout`, `assert_private_endpoint`, `build_llm_headers`, `Client`, `raise_for_status`, `json`, `log_ai_call`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/search_engine.py:1267](../../../sourceCode/BE/services/search_engine.py#L1267)

<a id="sourcecode-be-services-search_engine-py-ask_academic_knowledge_base"></a>
<!-- def: sourceCode/BE/services/search_engine.py::ask_academic_knowledge_base -->
### `ask_academic_knowledge_base`

`def ask_academic_knowledge_base(raw_query: str, *, top_k: int=3, db: Session | None=None, user_id: int | None=None, directory: Path | None=None, client: httpx.Client | None=None) -> dict[str, Any]`

- **Mục đích.** Pipeline RAG 6 bước.
- **Input/Output (tự động dò).** Vào: `raw_query` (`str`), `top_k` (`int`), `db` (`Session | None`), `user_id` (`int | None`), `directory` (`Path | None`), `client` (`httpx.Client | None`). Ra: `dict[str, Any]`.
- **Luồng xử lý.** Sanitize/normalize; chuyển hướng lệnh xếp lịch và câu cá nhân; dịch nếu tiếng Anh; lấy hit cấu trúc + vector, tỉa khi hỏi đích danh, xen kẽ và khử trùng; đóng gói; gọi LLM (temperature 0.1, 300 token); chặn từ chối sai; lỗi: ghi `AiErrorLog` (flush), JSONL, trả trích đoạn với `fallback_mode=True`.
- **Kiến thức cần học.** Grounded generation, citation, graceful degradation.
- **Lỗi thường gặp.** Router phải commit để giữ log; không có hit thì trả "không tìm thấy" mà không gọi LLM.
- **Gọi tới trong repo (tự động dò theo tên).** `sanitize_prompt`, `normalize_text`, `_expand_course_abbreviations`, `is_scheduling_command`, `_is_personal_schedule_query`, `_is_english_academic_query`, `_expand_kb_abbreviations`, `_translate_query_to_vietnamese_keywords`, `_get_academic_kb_dir`, `_retrieve_structured_kb_hits`, `retrieve`, `fold`, `_is_direct_entity_lookup`, `_token_set`
- **Test liên quan (tự động dò, 4).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_academic_rag_b17_refusal_clears_citations_and_upload_validation`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_academic_fallback_dedup_language_urls_and_sentence_chunking`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_structured_kb_whole_token_partial_name_and_false_refusal_guard`, `sourceCode/BE/tests/test_events_and_search_coverage.py::test_academic_qna_group1_hardening`
- **Vị trí.** [sourceCode/BE/services/search_engine.py:1355](../../../sourceCode/BE/services/search_engine.py#L1355)

<a id="sourcecode-be-services-search_engine-py-_align_up_to_step"></a>
<!-- def: sourceCode/BE/services/search_engine.py::_align_up_to_step -->
### `_align_up_to_step`

`def _align_up_to_step(dt: datetime, step_minutes: int) -> datetime`

- **Mục đích.** Làm tròn lên lưới.
- **Input/Output (tự động dò).** Vào: `dt` (`datetime`), `step_minutes` (`int`). Ra: `datetime`.
- **Luồng xử lý.** Có giây thì cộng 1 phút trước, rồi lên bội.
- **Kiến thức cần học.** Không bao giờ lùi vào khoảng bận.
- **Lỗi thường gặp.** Khác `database.round_up_to_15m` ở xử lý giây.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/search_engine.py:1643](../../../sourceCode/BE/services/search_engine.py#L1643)

<a id="sourcecode-be-services-search_engine-py-_align_down_to_step"></a>
<!-- def: sourceCode/BE/services/search_engine.py::_align_down_to_step -->
### `_align_down_to_step`

`def _align_down_to_step(dt: datetime, step_minutes: int) -> datetime`

- **Mục đích.** Làm tròn xuống.
- **Input/Output (tự động dò).** Vào: `dt` (`datetime`), `step_minutes` (`int`). Ra: `datetime`.
- **Luồng xử lý.** Bỏ giây, trừ phần dư.
- **Kiến thức cần học.** Như trên.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/search_engine.py:1659](../../../sourceCode/BE/services/search_engine.py#L1659)

<a id="sourcecode-be-services-search_engine-py-_build_sleep_intervals"></a>
<!-- def: sourceCode/BE/services/search_engine.py::_build_sleep_intervals -->
### `_build_sleep_intervals`

`def _build_sleep_intervals(window_start: datetime, window_end: datetime, sleep_start: time, sleep_end: time) -> list[tuple[datetime, datetime]]`

- **Mục đích.** Khoảng ngủ hằng ngày trong cửa sổ.
- **Input/Output (tự động dò).** Vào: `window_start` (`datetime`), `window_end` (`datetime`), `sleep_start` (`time`), `sleep_end` (`time`). Ra: `list[tuple[datetime, datetime]]`.
- **Luồng xử lý.** Hỗ trợ qua đêm (bắt đầu từ ngày trước), cắt theo cửa sổ; hai mốc bằng nhau tức tắt.
- **Kiến thức cần học.** Recurring interval generation.
- **Lỗi thường gặp.** Giờ ngủ diễn giải theo VN.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/search_engine.py:1673](../../../sourceCode/BE/services/search_engine.py#L1673)

<a id="sourcecode-be-services-search_engine-py-find_free_slots"></a>
<!-- def: sourceCode/BE/services/search_engine.py::find_free_slots -->
### `find_free_slots`

`def find_free_slots(existing_events: list[EventDomain], window_start: datetime, window_end: datetime, duration_minutes: int, *, sleep_start: time | None=None, sleep_end: time | None=None, min_break_minutes: int=0, slot_step_minutes: int=15) -> list[TimeSlot]`

- **Mục đích.** Khoảng trống >= thời lượng.
- **Input/Output (tự động dò).** Vào: `existing_events` (`list[EventDomain]`), `window_start` (`datetime`), `window_end` (`datetime`), `duration_minutes` (`int`), `sleep_start` (`time | None`), `sleep_end` (`time | None`), `min_break_minutes` (`int`), `slot_step_minutes` (`int`). Ra: `list[TimeSlot]`.
- **Luồng xử lý.** Lấy sự kiện chặn, nới theo giờ nghỉ; thêm giờ ngủ; sort và merge; quét khe; căn lưới; O(n log n).
- **Kiến thức cần học.** Merge intervals (bài toán kinh điển).
- **Lỗi thường gặp.** Giờ nghỉ không áp cho giờ ngủ; kết quả là khoảng trống lớn, chưa cắt theo thời lượng.
- **Gọi tới trong repo (tự động dò theo tên).** `ensure_aware`, `_build_sleep_intervals`, `_align_up_to_step`, `_align_down_to_step`, `TimeSlot`
- **Ném lỗi (tự động dò).** `ValueError('slot_step_minutes must be positive')`; `ValueError('duration_minutes must be positive')`
- **Test liên quan (tự động dò, 24).** `tests/test_be_ingestion_search.py::test_BE39_find_free_slots_returns_gaps_between_events`, `tests/test_be_ingestion_search.py::test_BE40_availability_engine_meets_200ms_budget_for_a_semester`, `tests/test_free_slots_accuracy.py::TestKnownAnswers.test_20_non_positive_duration_raises`, `tests/test_free_slots_accuracy.py::TestKnownAnswers.test_21_naive_datetime_raises`, `tests/test_free_slots_accuracy.py::test_p95_under_200ms_for_300_events`, `tests/test_scheduling_engine.py::test_ENG01_no_events_entire_window_free` …
- **Vị trí.** [sourceCode/BE/services/search_engine.py:1711](../../../sourceCode/BE/services/search_engine.py#L1711)

<a id="sourcecode-be-services-search_engine-py-find_user_free_slots"></a>
<!-- def: sourceCode/BE/services/search_engine.py::find_user_free_slots -->
### `find_user_free_slots`

`def find_user_free_slots(db: Session, owner_id: int, window_start: datetime, window_end: datetime, duration_minutes: int, *, respect_preferences: bool=True) -> list[TimeSlot]`

- **Mục đích.** Bản có DB của engine.
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `owner_id` (`int`), `window_start` (`datetime`), `window_end` (`datetime`), `duration_minutes` (`int`), `respect_preferences` (`bool`). Ra: `list[TimeSlot]`.
- **Luồng xử lý.** Đọc preference; truy vấn event với đệm giờ nghỉ; gọi `find_free_slots` theo giờ VN.
- **Kiến thức cần học.** Tách IO khỏi thuật toán.
- **Lỗi thường gặp.** `respect_preferences=False` bỏ cả giờ ngủ, giờ nghỉ và bước lưới.
- **Gọi tới trong repo (tự động dò theo tên).** `ensure_aware`, `active_events_stmt`, `to_domain`, `find_free_slots`
- **Ném lỗi (tự động dò).** `ValueError('duration_minutes must be positive')`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/search_engine.py:1788](../../../sourceCode/BE/services/search_engine.py#L1788)

<a id="sourcecode-be-services-temporal-py"></a>
<!-- file: sourceCode/BE/services/temporal.py -->
## `sourceCode/BE/services/temporal.py`

**Vai trò.** Đổi cụm ngày tương đối ("thứ sáu tuần sau", "tomorrow", "25/11") thành cửa sổ ngày theo giờ VN, hoàn toàn bằng luật. PIC: lam. **Được dùng bởi:** `services/nlu.py`, `routers/assistant.py`, `services/search_engine.py`.

**Kiến thức:** `date.weekday()`, số học `timedelta`, định dạng ngày Việt Nam `dd/mm`, năm nhuận, khoảng bao gồm.

**Test:** `tests/test_time_and_grid.py`, `tests/test_nlu_and_normalizer.py`.

**Lỗi đã kiểm chứng (chạy ngày 2026-12-03):** `resolve_date_hint("29/2", datetime(2028,3,1,tzinfo=VN_TZ))` ném `ValueError: day is out of range for month`, vì nhánh `dd/mm` đẩy sang năm sau mà không bọc `try`.

- **File:** [sourceCode/BE/services/temporal.py](../../../sourceCode/BE/services/temporal.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`
- **Được import bởi (tự động dò):** `sourceCode/BE/routers/assistant.py`, `sourceCode/BE/services/nlu.py`, `sourceCode/BE/services/search_engine.py`, `sourceCode/BE/tests/test_events_and_search_coverage.py`, `sourceCode/BE/tests/test_p2_ai.py`, `tests/bench_pure.py`, `tests/test_coverage_boost.py`, `tests/test_nlu_and_normalizer.py`, `tests/test_time_and_grid.py`

<a id="sourcecode-be-services-temporal-py-resolvedwindow"></a>
<!-- def: sourceCode/BE/services/temporal.py::ResolvedWindow -->
### `ResolvedWindow`

`class ResolvedWindow`

- **Mục đích.** Cửa sổ ngày đã giải.
- **Input/Output (tự động dò).** Trường: `start: date`, `end: date`, `assumed: bool`, `clarification_question: str | None`, `note: str | None`.
- **Luồng xử lý.** `start`, `end` (bao gồm), `assumed`, câu hỏi làm rõ, ghi chú.
- **Kiến thức cần học.** Trả cả mức độ chắc chắn.
- **Lỗi thường gặp.** Coi `assumed=True` như người dùng đã nói.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/temporal.py:25](../../../sourceCode/BE/services/temporal.py#L25)

<a id="sourcecode-be-services-temporal-py-_week_monday"></a>
<!-- def: sourceCode/BE/services/temporal.py::_week_monday -->
### `_week_monday`

`def _week_monday(d: date) -> date`

- **Mục đích.** Thứ Hai của tuần chứa ngày d.
- **Input/Output (tự động dò).** Vào: `d` (`date`). Ra: `date`.
- **Luồng xử lý.** `d - weekday()`.
- **Kiến thức cần học.** Số học lịch.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/BE/services/temporal.py:33](../../../sourceCode/BE/services/temporal.py#L33)

<a id="sourcecode-be-services-temporal-py-resolve_date_hint"></a>
<!-- def: sourceCode/BE/services/temporal.py::resolve_date_hint -->
### `resolve_date_hint`

`def resolve_date_hint(hint: str | None, reference_now: datetime, *, prefer_future: bool=True) -> ResolvedWindow`

- **Mục đích.** Giải date hint.
- **Input/Output (tự động dò).** Vào: `hint` (`str | None`), `reference_now` (`datetime`), `prefer_future` (`bool`). Ra: `ResolvedWindow`.
- **Luồng xử lý.** Mặc định 7 ngày; ưu tiên: tên tháng tiếng Anh, từ mơ hồ (hỏi lại), ISO, dd/mm, thứ tự "5th", hôm nay/mai/kia, tuần sau/này, cuối tuần, tháng sau/cuối tháng, thứ tiếng Anh, thứ tiếng Việt/chủ nhật; không hiểu thì hỏi lại. `prefer_future` đẩy ngày đã qua sang kỳ sau.
- **Kiến thức cần học.** Quy tắc ưu tiên pattern; tham số `reference_now` giúp test xác định.
- **Lỗi thường gặp.** Xem lỗi 29/2 ở trên; "thứ sáu" nói vào đúng thứ sáu được hiểu là hôm nay.
- **Gọi tới trong repo (tự động dò theo tên).** `ResolvedWindow`, `normalize`, `_week_monday`
- **Ném lỗi (tự động dò).** `ValueError('reference_now must be timezone-aware')`
- **Test liên quan (tự động dò, 19).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_assistant_reset_wide_window_english_dates_and_normalizer`, `sourceCode/BE/tests/test_p2_ai.py::test_resolve_ordinal_dates`, `sourceCode/BE/tests/test_p2_ai.py::test_resolve_dates`, `sourceCode/BE/tests/test_p2_ai.py::test_resolve_default_and_vague`, `sourceCode/BE/tests/test_p2_ai.py::test_resolve_today_weekday_flagged`, `tests/test_coverage_boost.py::test_temporal_resolve_date_hint_branches` …
- **Vị trí.** [sourceCode/BE/services/temporal.py:37](../../../sourceCode/BE/services/temporal.py#L37)

<a id="sourcecode-be-tools-__init__-py"></a>
<!-- file: sourceCode/BE/tools/__init__.py -->
## `sourceCode/BE/tools/__init__.py`

File rỗng đánh dấu package `tools`.

- **File:** [sourceCode/BE/tools/__init__.py](../../../sourceCode/BE/tools/__init__.py)

<a id="sourcecode-be-tools-eval_nlu-py"></a>
<!-- file: sourceCode/BE/tools/eval_nlu.py -->
## `sourceCode/BE/tools/eval_nlu.py`

**Vai trò.** Đánh giá độ chính xác NLU trên `tests/data/nlu_eval.jsonl` (offline bằng luật hoặc với LLM thật). **Chạy:** trong `sourceCode/BE`: `..\..\.venv\Scripts\python.exe -m tools.eval_nlu --help`.

**Kiến thức (ML eval):** tập đánh giá JSONL, accuracy theo trường, so baseline luật với LLM, tránh rò rỉ few-shot vào tập test.

- **File:** [sourceCode/BE/tools/eval_nlu.py](../../../sourceCode/BE/tools/eval_nlu.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/services/nlu.py`, `sourceCode/BE/services/normalizer.py`
- **Được import bởi (tự động dò):** `sourceCode/BE/tests/test_p2_ai.py`

<a id="sourcecode-be-tools-eval_nlu-py-evaluate"></a>
<!-- def: sourceCode/BE/tools/eval_nlu.py::evaluate -->
### `evaluate`

`def evaluate(rules_only: bool=False) -> dict[str, int | float]`

- **Mục đích.** Chạy tập 200 câu qua NLU và tính độ chính xác.
- **Input/Output (tự động dò).** Vào: `rules_only` (`bool`). Ra: `dict[str, int | float]`.
- **Luồng xử lý.** `rules_only=True` dùng `rule_based_understand` trên câu đã normalize, ngược lại `understand_prompt` với mốc thời gian cố định (thứ Hai 19/10/2026 09:00 +07:00); đếm intent/duration/date_hint đúng, số fallback và số cụm ngày không có trong câu (`bad_dates`).
- **Kiến thức cần học.** Đánh giá xác định (fixed clock), schema adherence, temporal hallucination, `argparse` đơn giản qua `sys.argv`.
- **Lỗi thường gặp.** Chạy chế độ LLM khi vLLM tắt sẽ đo fallback chứ không đo model; timeout được nới lên 20 s trong script nên không phản ánh SLO.
- **Gọi tới trong repo (tự động dò theo tên).** `rule_based_understand`, `normalize_text`, `understand_prompt`
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_p2_ai.py::test_eval_dataset_rules_quality`
- **Vị trí.** [sourceCode/BE/tools/eval_nlu.py:25](../../../sourceCode/BE/tools/eval_nlu.py#L25)
