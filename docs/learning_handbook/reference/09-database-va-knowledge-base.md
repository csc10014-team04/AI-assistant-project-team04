# Database, triển khai Docker, knowledge base, AI host

[Về mục lục](../README.md) · [Bảng đối chiếu](../90-doi-chieu.md)

> Phần ghi **(tự động dò)** do script sinh từ mã bằng `ast`; phần còn lại viết tay sau khi đọc mã. Sinh lại: `python docs/learning_handbook/tools/build.py`.

## Mục lục trang

- [`sourceCode/Database/assistant_deploy/backend/main.py`](#sourcecode-database-assistant_deploy-backend-main-py) (6 định nghĩa)
- [`sourceCode/Database/assistant_deploy/frontend/main.py`](#sourcecode-database-assistant_deploy-frontend-main-py) (2 định nghĩa)
- [`sourceCode/Database/assistant_deploy/frontend/status_server.py`](#sourcecode-database-assistant_deploy-frontend-status_server-py) (3 định nghĩa)
- [`sourceCode/Database/knowledgebase/crawler/kb_crawler.py`](#sourcecode-database-knowledgebase-crawler-kb_crawler-py) (20 định nghĩa)
- [`sourceCode/Database/knowledgebase/crawler/kb_extract.py`](#sourcecode-database-knowledgebase-crawler-kb_extract-py) (16 định nghĩa)
- [`sourceCode/Database/knowledgebase/crawler/kb_load.py`](#sourcecode-database-knowledgebase-crawler-kb_load-py) (4 định nghĩa)
- [`sourceCode/Database/knowledgebase/crawler/load_into_backend_kb.py`](#sourcecode-database-knowledgebase-crawler-load_into_backend_kb-py) (4 định nghĩa)
- [`sourceCode/Database/user_data/create_user_db.py`](#sourcecode-database-user_data-create_user_db-py) (12 định nghĩa)
- [`sourceCode/AI-host/README.md`](#sourcecode-ai-host-readme-md)
- [`sourceCode/Database/README.md`](#sourcecode-database-readme-md)
- [`sourceCode/Database/assistant_deploy/.env.example`](#sourcecode-database-assistant_deploy-env-example)
- [`sourceCode/Database/assistant_deploy/.gitignore`](#sourcecode-database-assistant_deploy-gitignore)
- [`sourceCode/Database/assistant_deploy/backend/Dockerfile`](#sourcecode-database-assistant_deploy-backend-dockerfile)
- [`sourceCode/Database/assistant_deploy/docker-compose.dev.yml`](#sourcecode-database-assistant_deploy-docker-compose-dev-yml)
- [`sourceCode/Database/assistant_deploy/docker-compose.yml`](#sourcecode-database-assistant_deploy-docker-compose-yml)
- [`sourceCode/Database/assistant_deploy/frontend/Dockerfile`](#sourcecode-database-assistant_deploy-frontend-dockerfile)
- [`sourceCode/Database/assistant_deploy/init.sql`](#sourcecode-database-assistant_deploy-init-sql)
- [`sourceCode/Database/assistant_deploy/migrations/001_add_study_program.sql`](#sourcecode-database-assistant_deploy-migrations-001_add_study_program-sql)
- [`sourceCode/Database/assistant_deploy/migrations/002_add_token_revocation.sql`](#sourcecode-database-assistant_deploy-migrations-002_add_token_revocation-sql)
- [`sourceCode/Database/knowledgebase/README.md`](#sourcecode-database-knowledgebase-readme-md)
- [`sourceCode/Database/knowledgebase/crawler/README.md`](#sourcecode-database-knowledgebase-crawler-readme-md)
- [`sourceCode/Database/knowledgebase/search_engine_schema.sql`](#sourcecode-database-knowledgebase-search_engine_schema-sql)
- [`sourceCode/Database/knowledgebase/sources.json`](#sourcecode-database-knowledgebase-sources-json)
- [`sourceCode/Database/user_data/.gitignore`](#sourcecode-database-user_data-gitignore)
- [`sourceCode/Database/user_data/README.md`](#sourcecode-database-user_data-readme-md)
- [`sourceCode/Database/user_data/samples/timetable_sample.csv`](#sourcecode-database-user_data-samples-timetable_sample-csv)
- [`sourceCode/Database/user_data/user_data_schema.sql`](#sourcecode-database-user_data-user_data_schema-sql)

<a id="sourcecode-database-assistant_deploy-backend-main-py"></a>
<!-- file: sourceCode/Database/assistant_deploy/backend/main.py -->
## `sourceCode/Database/assistant_deploy/backend/main.py`

**Vai trò.** Backend khung ban đầu (async SQLAlchemy + aiomysql, endpoint thử DB/AI). **Không được `docker-compose.yml` hiện tại sử dụng** (compose build `../../BE`). Giữ để tham khảo; test health vẫn kiểm Dockerfile của nó.

**Kiến thức:** `create_async_engine`, async dependency, gọi vLLM `/v1/models` và `/v1/chat/completions`.

- **File:** [sourceCode/Database/assistant_deploy/backend/main.py](../../../sourceCode/Database/assistant_deploy/backend/main.py)

<a id="sourcecode-database-assistant_deploy-backend-main-py-get_db"></a>
<!-- def: sourceCode/Database/assistant_deploy/backend/main.py::get_db -->
### `get_db`

`async def get_db()`

- **Mục đích.** Session async cho mỗi request.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: generator.
- **Luồng xử lý.** `async with` rồi yield, đóng.
- **Kiến thức cần học.** Async context manager.
- **Lỗi thường gặp.** Dùng session sync lẫn async.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/assistant_deploy/backend/main.py:17](../../../sourceCode/Database/assistant_deploy/backend/main.py#L17)

<a id="sourcecode-database-assistant_deploy-backend-main-py-health_check"></a>
<!-- def: sourceCode/Database/assistant_deploy/backend/main.py::health_check -->
### `health_check`

`async def health_check()`

- **Mục đích.** `GET /health`.
- **Route (tự động dò).** `GET /health`
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Trả trạng thái tĩnh.
- **Kiến thức cần học.** Liveness.
- **Lỗi thường gặp.** Không kiểm DB.
- **Test liên quan (tự động dò, 2).** `sourceCode/BE/tests/test_assistant_reminders_api.py::test_x_process_time_ms_header`, `tests/test_fe_event_store.py::test_ST03_status_server_has_its_own_health_endpoint`
- **Vị trí.** [sourceCode/Database/assistant_deploy/backend/main.py:25](../../../sourceCode/Database/assistant_deploy/backend/main.py#L25)

<a id="sourcecode-database-assistant_deploy-backend-main-py-test_db_connection"></a>
<!-- def: sourceCode/Database/assistant_deploy/backend/main.py::test_db_connection -->
### `test_db_connection`

`async def test_db_connection(db: AsyncSession=Depends(get_db))`

- **Mục đích.** `GET /db_test`.
- **Route (tự động dò).** `GET /db_test`
- **Input/Output (tự động dò).** Vào: `db` (`AsyncSession`). Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** `SELECT VERSION()`; lỗi 500 không lộ chi tiết.
- **Kiến thức cần học.** Raw SQL `text()`.
- **Lỗi thường gặp.** Cần `DATABASE_URL` dạng `mysql+aiomysql`.
- **Ném lỗi (tự động dò).** `HTTPException(status_code=500, detail='database unreachable')`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/assistant_deploy/backend/main.py:29](../../../sourceCode/Database/assistant_deploy/backend/main.py#L29)

<a id="sourcecode-database-assistant_deploy-backend-main-py-promptrequest"></a>
<!-- def: sourceCode/Database/assistant_deploy/backend/main.py::PromptRequest -->
### `PromptRequest`

`class PromptRequest(BaseModel)`

- **Mục đích.** Body chat thử.
- **Input/Output (tự động dò).** Trường: `prompt: str`.
- **Luồng xử lý.** `prompt` 1..500.
- **Kiến thức cần học.** Validation.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/assistant_deploy/backend/main.py:43](../../../sourceCode/Database/assistant_deploy/backend/main.py#L43)

<a id="sourcecode-database-assistant_deploy-backend-main-py-test_ai_connection"></a>
<!-- def: sourceCode/Database/assistant_deploy/backend/main.py::test_ai_connection -->
### `test_ai_connection`

`async def test_ai_connection()`

- **Mục đích.** `GET /ai_test`.
- **Route (tự động dò).** `GET /ai_test`
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** GET `/v1/models` timeout 5 s.
- **Kiến thức cần học.** Healthcheck dịch vụ ngoài.
- **Lỗi thường gặp.** Tên host `local_llama_inference` chỉ phân giải trong mạng compose.
- **Gọi tới trong repo (tự động dò theo tên).** `raise_for_status`, `json`
- **Ném lỗi (tự động dò).** `HTTPException(status_code=500, detail='AI engine unreachable')`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/assistant_deploy/backend/main.py:50](../../../sourceCode/Database/assistant_deploy/backend/main.py#L50)

<a id="sourcecode-database-assistant_deploy-backend-main-py-chat_with_llama"></a>
<!-- def: sourceCode/Database/assistant_deploy/backend/main.py::chat_with_llama -->
### `chat_with_llama`

`async def chat_with_llama(request: PromptRequest)`

- **Mục đích.** `POST /chat` thử suy luận.
- **Route (tự động dò).** `POST /chat`
- **Input/Output (tự động dò).** Vào: `request` (`PromptRequest`). Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Lấy model id đầu tiên; POST chat; lỗi 502.
- **Kiến thức cần học.** OpenAI-compatible API.
- **Lỗi thường gặp.** Không xác thực: tuyệt đối không phơi ra ngoài.
- **Gọi tới trong repo (tự động dò theo tên).** `json`, `raise_for_status`
- **Ném lỗi (tự động dò).** `HTTPException(status_code=502, detail='AI engine error')`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/assistant_deploy/backend/main.py:61](../../../sourceCode/Database/assistant_deploy/backend/main.py#L61)

<a id="sourcecode-database-assistant_deploy-frontend-main-py"></a>
<!-- file: sourceCode/Database/assistant_deploy/frontend/main.py -->
## `sourceCode/Database/assistant_deploy/frontend/main.py`

Cửa sổ Kivy thử kết nối `/health` (cần màn hình nên không chạy trong container). Được thay bằng `status_server.py` khi build image. **Biến:** `BACKEND_URL`.

- **File:** [sourceCode/Database/assistant_deploy/frontend/main.py](../../../sourceCode/Database/assistant_deploy/frontend/main.py)

<a id="sourcecode-database-assistant_deploy-frontend-main-py-universityassistantapp"></a>
<!-- def: sourceCode/Database/assistant_deploy/frontend/main.py::UniversityAssistantApp -->
### `UniversityAssistantApp`

`class UniversityAssistantApp(MDApp)`

- **Mục đích.** App Kivy tối giản.
- **Input/Output (tự động dò).** Method: `build`.
- **Luồng xử lý.** Một nhãn trạng thái.
- **Kiến thức cần học.** KivyMD App.
- **Lỗi thường gặp.** Request đồng bộ trong `build` làm chặn UI.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/assistant_deploy/frontend/main.py:11](../../../sourceCode/Database/assistant_deploy/frontend/main.py#L11)

<a id="sourcecode-database-assistant_deploy-frontend-main-py-universityassistantapp-build"></a>
<!-- def: sourceCode/Database/assistant_deploy/frontend/main.py::UniversityAssistantApp.build -->
### `UniversityAssistantApp.build`

`def build(self)`

- **Mục đích.** Gọi `/health` và hiện kết quả.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Timeout 2 s, bắt `RequestException`.
- **Kiến thức cần học.** HTTP đồng bộ.
- **Lỗi thường gặp.** Response không phải JSON ném lỗi khác.
- **Gọi tới trong repo (tự động dò theo tên).** `json`, `add_widget`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/assistant_deploy/frontend/main.py:12](../../../sourceCode/Database/assistant_deploy/frontend/main.py#L12)

<a id="sourcecode-database-assistant_deploy-frontend-status_server-py"></a>
<!-- file: sourceCode/Database/assistant_deploy/frontend/status_server.py -->
## `sourceCode/Database/assistant_deploy/frontend/status_server.py`

**Vai trò.** Trang trạng thái (container `frontend`, cổng 80): thăm dò `/health` và `/health/db` của backend. **Test:** `tests/test_fe_event_store.py` (ST-01..03).

- **File:** [sourceCode/Database/assistant_deploy/frontend/status_server.py](../../../sourceCode/Database/assistant_deploy/frontend/status_server.py)

<a id="sourcecode-database-assistant_deploy-frontend-status_server-py-_probe"></a>
<!-- def: sourceCode/Database/assistant_deploy/frontend/status_server.py::_probe -->
### `_probe`

`def _probe(path: str) -> tuple[bool, str]`

- **Mục đích.** Thử một đường dẫn.
- **Input/Output (tự động dò).** Vào: `path` (`str`). Ra: `tuple[bool, str]`.
- **Luồng xử lý.** GET timeout 3 s; trả `(ok, chi tiết)`.
- **Kiến thức cần học.** Synthetic monitoring.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/assistant_deploy/frontend/status_server.py:20](../../../sourceCode/Database/assistant_deploy/frontend/status_server.py#L20)

<a id="sourcecode-database-assistant_deploy-frontend-status_server-py-health"></a>
<!-- def: sourceCode/Database/assistant_deploy/frontend/status_server.py::health -->
### `health`

`def health() -> dict[str, str]`

- **Mục đích.** Health của chính trang.
- **Route (tự động dò).** `GET /health`
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `dict[str, str]`.
- **Luồng xử lý.** Tĩnh.
- **Kiến thức cần học.** Liveness.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò, 2).** `sourceCode/BE/tests/test_assistant_reminders_api.py::test_x_process_time_ms_header`, `tests/test_fe_event_store.py::test_ST03_status_server_has_its_own_health_endpoint`
- **Vị trí.** [sourceCode/Database/assistant_deploy/frontend/status_server.py:29](../../../sourceCode/Database/assistant_deploy/frontend/status_server.py#L29)

<a id="sourcecode-database-assistant_deploy-frontend-status_server-py-status_page"></a>
<!-- def: sourceCode/Database/assistant_deploy/frontend/status_server.py::status_page -->
### `status_page`

`def status_page() -> str`

- **Mục đích.** HTML bảng trạng thái.
- **Route (tự động dò).** `GET /`
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `str`.
- **Luồng xử lý.** Probe hai đường; `html.escape` mọi giá trị.
- **Kiến thức cần học.** Chống XSS, server-side render.
- **Lỗi thường gặp.** Hiển thị URL nội bộ của backend: không mở công khai.
- **Gọi tới trong repo (tự động dò theo tên).** `_probe`
- **Test liên quan (tự động dò, 2).** `tests/test_fe_event_store.py::test_ST01_status_page_shows_ok_when_the_backend_answers`, `tests/test_fe_event_store.py::test_ST02_status_page_shows_down_instead_of_crashing_when_the_backend_is_unreachable`
- **Vị trí.** [sourceCode/Database/assistant_deploy/frontend/status_server.py:34](../../../sourceCode/Database/assistant_deploy/frontend/status_server.py#L34)

<a id="sourcecode-database-knowledgebase-crawler-kb_crawler-py"></a>
<!-- file: sourceCode/Database/knowledgebase/crawler/kb_crawler.py -->
## `sourceCode/Database/knowledgebase/crawler/kb_crawler.py`

**Vai trò.** Bước 1 pipeline KB: crawl lịch sự theo `robots.txt`, trích text ra Markdown có front matter vào `database/UniInfo/<site>/`, dựng `index.json`.

**Phụ thuộc:** `beautifulsoup4`, `urllib`. **Chạy:** từ gốc repo `python sourceCode/Database/knowledgebase/crawler/kb_crawler.py --site fit --max-pages 5`. **Test:** `tests/test_kb_crawler.py` (offline).

**Kiến thức (DE):** HTTP, robots.txt, crawl delay, frontier ưu tiên, giới hạn độ sâu, retry backoff, giới hạn kích thước, HTML parsing, content hashing để chạy lại idempotent, redaction PII, đạo đức thu thập dữ liệu.

- **File:** [sourceCode/Database/knowledgebase/crawler/kb_crawler.py](../../../sourceCode/Database/knowledgebase/crawler/kb_crawler.py)
- **Được import bởi (tự động dò):** `sourceCode/Database/knowledgebase/crawler/kb_extract.py`, `tests/test_kb_crawler.py`

<a id="sourcecode-database-knowledgebase-crawler-kb_crawler-py-fold"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_crawler.py::fold -->
### `fold`

`def fold(text: str) -> str`

- **Mục đích.** Bỏ dấu, thường hóa.
- **Input/Output (tự động dò).** Vào: `text` (`str`). Ra: `str`.
- **Luồng xử lý.** NFD.
- **Kiến thức cần học.** Matching không dấu.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `normalize`
- **Test liên quan (tự động dò, 1).** `tests/test_kb_crawler.py::test_KB03_fold_removes_vietnamese_accents`
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_crawler.py:50](../../../sourceCode/Database/knowledgebase/crawler/kb_crawler.py#L50)

<a id="sourcecode-database-knowledgebase-crawler-kb_crawler-py-redact_contacts"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_crawler.py::redact_contacts -->
### `redact_contacts`

`def redact_contacts(text: str) -> str`

- **Mục đích.** Xóa email/điện thoại.
- **Input/Output (tự động dò).** Vào: `text` (`str`). Ra: `str`.
- **Luồng xử lý.** Regex.
- **Kiến thức cần học.** Data minimization.
- **Lỗi thường gặp.** Định dạng số khác lọt.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_crawler.py:56](../../../sourceCode/Database/knowledgebase/crawler/kb_crawler.py#L56)

<a id="sourcecode-database-knowledgebase-crawler-kb_crawler-py-slugify"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_crawler.py::slugify -->
### `slugify`

`def slugify(url: str) -> str`

- **Mục đích.** Tên file ổn định từ URL.
- **Input/Output (tự động dò).** Vào: `url` (`str`). Ra: `str`.
- **Luồng xử lý.** Đường dẫn đã fold + 6 ký tự SHA-1.
- **Kiến thức cần học.** Deterministic naming.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `fold`
- **Test liên quan (tự động dò, 1).** `tests/test_kb_crawler.py::test_KB07_slug_is_filesystem_safe_unique_and_stable`
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_crawler.py:60](../../../sourceCode/Database/knowledgebase/crawler/kb_crawler.py#L60)

<a id="sourcecode-database-knowledgebase-crawler-kb_crawler-py-is_candidate_url"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_crawler.py::is_candidate_url -->
### `is_candidate_url`

`def is_candidate_url(url: str, base_host: str, cfg: dict) -> bool`

- **Mục đích.** URL có nên crawl.
- **Input/Output (tự động dò).** Vào: `url` (`str`), `base_host` (`str`), `cfg` (`dict`). Ra: `bool`.
- **Luồng xử lý.** Cùng host, không query, không đuôi/từ bị cấm.
- **Kiến thức cần học.** Crawl trap.
- **Lỗi thường gặp.** Trang hợp lệ dùng query bị bỏ.
- **Test liên quan (tự động dò, 1).** `tests/test_kb_crawler.py::test_KB05_which_urls_may_be_visited`
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_crawler.py:67](../../../sourceCode/Database/knowledgebase/crawler/kb_crawler.py#L67)

<a id="sourcecode-database-knowledgebase-crawler-kb_crawler-py-link_score"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_crawler.py::link_score -->
### `link_score`

`def link_score(url: str, anchor_text: str, keywords: list[str]) -> int`

- **Mục đích.** Điểm ưu tiên link.
- **Input/Output (tự động dò).** Vào: `url` (`str`), `anchor_text` (`str`), `keywords` (`list[str]`). Ra: `int`.
- **Luồng xử lý.** +2 mỗi từ khóa.
- **Kiến thức cần học.** Best-first crawl.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `fold`
- **Test liên quan (tự động dò, 1).** `tests/test_kb_crawler.py::test_KB04_staff_and_course_links_outrank_news_links`
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_crawler.py:79](../../../sourceCode/Database/knowledgebase/crawler/kb_crawler.py#L79)

<a id="sourcecode-database-knowledgebase-crawler-kb_crawler-py-ascii_url"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_crawler.py::ascii_url -->
### `ascii_url`

`def ascii_url(url: str) -> str`

- **Mục đích.** Percent-encode tiếng Việt.
- **Input/Output (tự động dò).** Vào: `url` (`str`). Ra: `str`.
- **Luồng xử lý.** `quote` path và query.
- **Kiến thức cần học.** URL encoding.
- **Lỗi thường gặp.** Encode hai lần (đã để `%` an toàn).
- **Test liên quan (tự động dò, 1).** `tests/test_kb_crawler.py::test_KB11_non_ascii_links_are_percent_encoded_so_requests_cannot_crash`
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_crawler.py:84](../../../sourceCode/Database/knowledgebase/crawler/kb_crawler.py#L84)

<a id="sourcecode-database-knowledgebase-crawler-kb_crawler-py-extract_links"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_crawler.py::extract_links -->
### `extract_links`

`def extract_links(html: str, page_url: str) -> list[tuple[str, str]]`

- **Mục đích.** Lấy link và anchor.
- **Input/Output (tự động dò).** Vào: `html` (`str`), `page_url` (`str`). Ra: `list[tuple[str, str]]`.
- **Luồng xử lý.** BeautifulSoup, bỏ mailto/tel/js, `urljoin`.
- **Kiến thức cần học.** HTML parsing.
- **Lỗi thường gặp.** Link tạo bằng JavaScript không thấy.
- **Gọi tới trong repo (tự động dò theo tên).** `ascii_url`
- **Test liên quan (tự động dò, 2).** `tests/test_kb_crawler.py::test_KB06_links_are_resolved_and_fragments_and_mail_links_ignored`, `tests/test_kb_crawler.py::test_KB11_non_ascii_links_are_percent_encoded_so_requests_cannot_crash`
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_crawler.py:90](../../../sourceCode/Database/knowledgebase/crawler/kb_crawler.py#L90)

<a id="sourcecode-database-knowledgebase-crawler-kb_crawler-py-extract_page"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_crawler.py::extract_page -->
### `extract_page`

`def extract_page(html: str, content_selector: str | None=None) -> tuple[str, str]`

- **Mục đích.** HTML thành (title, markdown).
- **Input/Output (tự động dò).** Vào: `html` (`str`), `content_selector` (`str | None`). Ra: `tuple[str, str]`.
- **Luồng xử lý.** Bỏ tag nhiễu và khối menu theo class; chọn vùng nội dung; chuyển heading/list/bảng; fallback text thuần khi mất quá nhiều; redact.
- **Kiến thức cần học.** Boilerplate removal.
- **Lỗi thường gặp.** Heuristic theo class; site đổi giao diện cần `content_selector`.
- **Gọi tới trong repo (tự động dò theo tên).** `find`, `redact_contacts`
- **Test liên quan (tự động dò, 6).** `tests/test_kb_crawler.py::test_KB01_extract_keeps_content_and_drops_menus_scripts_and_footers`, `tests/test_kb_crawler.py::test_KB02_emails_and_phone_numbers_are_redacted`, `tests/test_kb_crawler.py::test_KB10_loader_indexes_pages_so_retrieval_finds_them`, `tests/test_kb_crawler.py::test_KB16_small_headings_and_template_wrappers_do_not_hide_content`, `tests/test_kb_crawler.py::test_KB17_plain_text_fallback_rescues_a_page_whose_content_sits_in_skipped_elements`, `tests/test_kb_crawler.py::test_KB18_content_selector_reads_siblings_that_an_article_tag_alone_would_miss`
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_crawler.py:101](../../../sourceCode/Database/knowledgebase/crawler/kb_crawler.py#L101)

<a id="sourcecode-database-knowledgebase-crawler-kb_crawler-py-is_error_page"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_crawler.py::is_error_page -->
### `is_error_page`

`def is_error_page(title: str, text: str) -> bool`

- **Mục đích.** Trang lỗi trả 200.
- **Input/Output (tự động dò).** Vào: `title` (`str`), `text` (`str`). Ra: `bool`.
- **Luồng xử lý.** Từ khóa và độ dài.
- **Kiến thức cần học.** Soft 404.
- **Lỗi thường gặp.** Bài viết ngắn nói về lỗi bị bỏ.
- **Test liên quan (tự động dò, 1).** `tests/test_kb_crawler.py::test_KB12_error_screens_served_with_http_200_are_not_kept`
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_crawler.py:167](../../../sourceCode/Database/knowledgebase/crawler/kb_crawler.py#L167)

<a id="sourcecode-database-knowledgebase-crawler-kb_crawler-py-fetcher"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_crawler.py::Fetcher -->
### `Fetcher`

`class Fetcher`

- **Mục đích.** HTTP client lịch sự.
- **Input/Output (tự động dò).** Method: `__init__`, `wait`, `get`, `_get_once`.
- **Luồng xử lý.** Giữ delay và giới hạn.
- **Kiến thức cần học.** Rate limiting.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò, 3).** `tests/test_kb_crawler.py::test_KB08_robots_disallow_and_crawl_delay_are_honoured`, `tests/test_kb_crawler.py::test_KB09_html_error_page_instead_of_robots_means_nothing_is_disallowed`, `tests/test_kb_crawler.py::test_KB19_request_budget_stops_a_crawl_even_when_most_pages_are_too_short`
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_crawler.py:174](../../../sourceCode/Database/knowledgebase/crawler/kb_crawler.py#L174)

<a id="sourcecode-database-knowledgebase-crawler-kb_crawler-py-fetcher-__init__"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_crawler.py::Fetcher.__init__ -->
### `Fetcher.__init__`

`def __init__(self, user_agent: str, max_bytes: int, min_delay: float)`

- **Mục đích.** Cấu hình.
- **Input/Output (tự động dò).** Vào: `user_agent` (`str`), `max_bytes` (`int`), `min_delay` (`float`). Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** UA, max bytes, delay.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_crawler.py:175](../../../sourceCode/Database/knowledgebase/crawler/kb_crawler.py#L175)

<a id="sourcecode-database-knowledgebase-crawler-kb_crawler-py-fetcher-wait"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_crawler.py::Fetcher.wait -->
### `Fetcher.wait`

`def wait(self) -> None`

- **Mục đích.** Đợi đủ khoảng cách.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `None`.
- **Luồng xử lý.** `monotonic`.
- **Kiến thức cần học.** Throttling.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_crawler.py:180](../../../sourceCode/Database/knowledgebase/crawler/kb_crawler.py#L180)

<a id="sourcecode-database-knowledgebase-crawler-kb_crawler-py-fetcher-get"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_crawler.py::Fetcher.get -->
### `Fetcher.get`

`def get(self, url: str, attempts: int=3) -> tuple[int, str, str]`

- **Mục đích.** GET có retry.
- **Input/Output (tự động dò).** Vào: `url` (`str`), `attempts` (`int`). Ra: `tuple[int, str, str]`.
- **Luồng xử lý.** Thử lại khi lỗi mạng/5xx với chờ tăng dần.
- **Kiến thức cần học.** Retry policy.
- **Lỗi thường gặp.** Không retry 429.
- **Gọi tới trong repo (tự động dò theo tên).** `_get_once`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_crawler.py:186](../../../sourceCode/Database/knowledgebase/crawler/kb_crawler.py#L186)

<a id="sourcecode-database-knowledgebase-crawler-kb_crawler-py-fetcher-_get_once"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_crawler.py::Fetcher._get_once -->
### `Fetcher._get_once`

`def _get_once(self, url: str) -> tuple[int, str, str]`

- **Mục đích.** Một lần GET.
- **Input/Output (tự động dò).** Vào: `url` (`str`). Ra: `tuple[int, str, str]`.
- **Luồng xử lý.** Đọc tối đa; quá cỡ trả 413; giải mã charset; lỗi trả 0.
- **Kiến thức cần học.** urllib.
- **Lỗi thường gặp.** Charset khai sai.
- **Gọi tới trong repo (tự động dò theo tên).** `wait`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_crawler.py:195](../../../sourceCode/Database/knowledgebase/crawler/kb_crawler.py#L195)

<a id="sourcecode-database-knowledgebase-crawler-kb_crawler-py-load_robots"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_crawler.py::load_robots -->
### `load_robots`

`def load_robots(base_url: str, fetcher: Fetcher) -> urllib.robotparser.RobotFileParser`

- **Mục đích.** Đọc robots.txt.
- **Input/Output (tự động dò).** Vào: `base_url` (`str`), `fetcher` (`Fetcher`). Ra: `urllib.robotparser.RobotFileParser`.
- **Luồng xử lý.** Không có hoặc HTML thì cho phép tất cả.
- **Kiến thức cần học.** Robots Exclusion Protocol.
- **Lỗi thường gặp.** Lỗi mạng cũng thành "cho phép": cần cân nhắc.
- **Gọi tới trong repo (tự động dò theo tên).** `parse`
- **Test liên quan (tự động dò, 2).** `tests/test_kb_crawler.py::test_KB08_robots_disallow_and_crawl_delay_are_honoured`, `tests/test_kb_crawler.py::test_KB09_html_error_page_instead_of_robots_means_nothing_is_disallowed`
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_crawler.py:212](../../../sourceCode/Database/knowledgebase/crawler/kb_crawler.py#L212)

<a id="sourcecode-database-knowledgebase-crawler-kb_crawler-py-crawl_site"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_crawler.py::crawl_site -->
### `crawl_site`

`def crawl_site(site: dict, cfg: dict, max_pages: int | None, out_dir: Path, log=print) -> list[dict]`

- **Mục đích.** Crawl một site.
- **Input/Output (tự động dò).** Vào: `site` (`dict`), `cfg` (`dict`), `max_pages` (`int | None`), `out_dir` (`Path`), `log`. Ra: `list[dict]`.
- **Luồng xử lý.** Frontier ưu tiên, kiểm robots, giới hạn trang/lần tải, bỏ trang lỗi/ngắn, giữ `fetched_at` nếu hash không đổi, ghi Markdown.
- **Kiến thức cần học.** Incremental crawl.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `Fetcher`, `load_robots`, `extract_page`, `extract_links`, `is_candidate_url`, `may_follow`, `link_score`, `is_error_page`, `slugify`
- **Test liên quan (tự động dò, 1).** `tests/test_kb_crawler.py::test_KB19_request_budget_stops_a_crawl_even_when_most_pages_are_too_short`
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_crawler.py:222](../../../sourceCode/Database/knowledgebase/crawler/kb_crawler.py#L222)

<a id="sourcecode-database-knowledgebase-crawler-kb_crawler-py-crawl_site-may_follow"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_crawler.py::crawl_site.may_follow -->
### `crawl_site.may_follow`

`def may_follow(link: str) -> bool`

- **Mục đích.** Quy tắc đi tiếp.
- **Input/Output (tự động dò).** Vào: `link` (`str`). Ra: `bool`.
- **Luồng xử lý.** `none`, `seed_paths`, `site`.
- **Kiến thức cần học.** Scope control.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_crawler.py:240](../../../sourceCode/Database/knowledgebase/crawler/kb_crawler.py#L240)

<a id="sourcecode-database-knowledgebase-crawler-kb_crawler-py-parse_front_matter"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_crawler.py::parse_front_matter -->
### `parse_front_matter`

`def parse_front_matter(md_text: str) -> dict`

- **Mục đích.** Đọc khối `---`.
- **Input/Output (tự động dò).** Vào: `md_text` (`str`). Ra: `dict`.
- **Luồng xử lý.** `key: value`, giải JSON cho chuỗi.
- **Kiến thức cần học.** Front matter.
- **Lỗi thường gặp.** Không phải YAML đầy đủ; CRLF không khớp.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_crawler.py:296](../../../sourceCode/Database/knowledgebase/crawler/kb_crawler.py#L296)

<a id="sourcecode-database-knowledgebase-crawler-kb_crawler-py-rebuild_index"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_crawler.py::rebuild_index -->
### `rebuild_index`

`def rebuild_index(data_dir: Path) -> list[dict]`

- **Mục đích.** Dựng `index.json` từ file.
- **Input/Output (tự động dò).** Vào: `data_dir` (`Path`). Ra: `list[dict]`.
- **Luồng xử lý.** Quét `*/*.md`.
- **Kiến thức cần học.** Derived metadata, chạy song song an toàn hơn.
- **Lỗi thường gặp.** File thiếu front matter bị bỏ.
- **Gọi tới trong repo (tự động dò theo tên).** `parse_front_matter`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_crawler.py:307](../../../sourceCode/Database/knowledgebase/crawler/kb_crawler.py#L307)

<a id="sourcecode-database-knowledgebase-crawler-kb_crawler-py-main"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_crawler.py::main -->
### `main`

`def main(argv: list[str] | None=None) -> int`

- **Mục đích.** CLI.
- **Input/Output (tự động dò).** Vào: `argv` (`list[str] | None`). Ra: `int`.
- **Luồng xử lý.** `--site`, `--max-pages`, `--out`, `--reindex`.
- **Kiến thức cần học.** argparse.
- **Lỗi thường gặp.** Site id sai trả mã 2.
- **Gọi tới trong repo (tự động dò theo tên).** `rebuild_index`, `crawl_site`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_crawler.py:323](../../../sourceCode/Database/knowledgebase/crawler/kb_crawler.py#L323)

<a id="sourcecode-database-knowledgebase-crawler-kb_extract-py"></a>
<!-- file: sourceCode/Database/knowledgebase/crawler/kb_extract.py -->
## `sourceCode/Database/knowledgebase/crawler/kb_extract.py`

**Vai trò.** Bước 2: từ Markdown ra JSON có cấu trúc (`database/UniInfo/structured/*.json`), mỗi họ trang một extractor, chỉ chép dữ kiện có thật và giữ `source_url`. Không ghi DB.

**Chạy:** `python sourceCode/Database/knowledgebase/crawler/kb_extract.py`. **Test:** `tests/test_kb_structured.py`.

**Kiến thức (DE):** rule-based information extraction, entity resolution (trùng tên/bộ môn), conflation, provenance, fixture test.

- **File:** [sourceCode/Database/knowledgebase/crawler/kb_extract.py](../../../sourceCode/Database/knowledgebase/crawler/kb_extract.py)
- **Import nội bộ (tự động dò):** `sourceCode/Database/knowledgebase/crawler/kb_crawler.py`
- **Được import bởi (tự động dò):** `tests/test_kb_structured.py`

<a id="sourcecode-database-knowledgebase-crawler-kb_extract-py-split_title"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_extract.py::split_title -->
### `split_title`

`def split_title(text: str) -> tuple[str | None, str]`

- **Mục đích.** Tách học hàm/học vị khỏi tên.
- **Input/Output (tự động dò).** Vào: `text` (`str`). Ra: `tuple[str | None, str]`.
- **Luồng xử lý.** Regex.
- **Kiến thức cần học.** Tên người Việt.
- **Lỗi thường gặp.** Học vị lạ.
- **Test liên quan (tự động dò, 1).** `tests/test_kb_structured.py::test_KS01_titles_are_split_from_names`
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_extract.py:36](../../../sourceCode/Database/knowledgebase/crawler/kb_extract.py#L36)

<a id="sourcecode-database-knowledgebase-crawler-kb_extract-py-name_tokens"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_extract.py::name_tokens -->
### `name_tokens`

`def name_tokens(name: str) -> frozenset[str]`

- **Mục đích.** Tập token tên không dấu.
- **Input/Output (tự động dò).** Vào: `name` (`str`). Ra: `frozenset[str]`.
- **Luồng xử lý.** frozenset.
- **Kiến thức cần học.** So tên không phụ thuộc thứ tự.
- **Lỗi thường gặp.** Hai người cùng tập từ.
- **Gọi tới trong repo (tự động dò theo tên).** `fold`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_extract.py:45](../../../sourceCode/Database/knowledgebase/crawler/kb_extract.py#L45)

<a id="sourcecode-database-knowledgebase-crawler-kb_extract-py-page_body"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_extract.py::page_body -->
### `page_body`

`def page_body(md: str) -> tuple[dict, str]`

- **Mục đích.** Tách meta và thân.
- **Input/Output (tự động dò).** Vào: `md` (`str`). Ra: `tuple[dict, str]`.
- **Luồng xử lý.** `parse_front_matter`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `parse_front_matter`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_extract.py:49](../../../sourceCode/Database/knowledgebase/crawler/kb_extract.py#L49)

<a id="sourcecode-database-knowledgebase-crawler-kb_extract-py-first_paragraph"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_extract.py::first_paragraph -->
### `first_paragraph`

`def first_paragraph(body: str, min_chars: int=80) -> str`

- **Mục đích.** Đoạn đầu đủ dài.
- **Input/Output (tự động dò).** Vào: `body` (`str`), `min_chars` (`int`). Ra: `str`.
- **Luồng xử lý.** Bỏ heading/list.
- **Kiến thức cần học.** Heuristic mô tả.
- **Lỗi thường gặp.** Lấy nhầm đoạn quảng cáo.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_extract.py:54](../../../sourceCode/Database/knowledgebase/crawler/kb_extract.py#L54)

<a id="sourcecode-database-knowledgebase-crawler-kb_extract-py-extract_fit_staff_list"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_extract.py::extract_fit_staff_list -->
### `extract_fit_staff_list`

`def extract_fit_staff_list(body: str) -> list[dict]`

- **Mục đích.** Giảng viên FIT từ danh sách gạch đầu dòng.
- **Input/Output (tự động dò).** Vào: `body` (`str`). Ra: `list[dict]`.
- **Luồng xử lý.** Cần có học vị, 2..6 từ.
- **Kiến thức cần học.** Pattern extraction.
- **Lỗi thường gặp.** Người không học vị bị bỏ.
- **Gọi tới trong repo (tự động dò theo tên).** `split_title`
- **Test liên quan (tự động dò, 1).** `tests/test_kb_structured.py::test_KS02_fit_staff_list_keeps_titled_people_only`
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_extract.py:63](../../../sourceCode/Database/knowledgebase/crawler/kb_extract.py#L63)

<a id="sourcecode-database-knowledgebase-crawler-kb_extract-py-extract_fit_bios"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_extract.py::extract_fit_bios -->
### `extract_fit_bios`

`def extract_fit_bios(body: str) -> list[dict]`

- **Mục đích.** Tiểu sử giảng viên FIT.
- **Input/Output (tự động dò).** Vào: `body` (`str`). Ra: `list[dict]`.
- **Luồng xử lý.** Câu "... hiện là ..."; lấy link, chủ đề, chức vụ.
- **Kiến thức cần học.** Regex tên tiếng Việt.
- **Lỗi thường gặp.** Đổi văn phong trang.
- **Gọi tới trong repo (tự động dò theo tên).** `split_title`
- **Test liên quan (tự động dò, 1).** `tests/test_kb_structured.py::test_KS03_fit_bios_give_position_department_link_and_topics`
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_extract.py:75](../../../sourceCode/Database/knowledgebase/crawler/kb_extract.py#L75)

<a id="sourcecode-database-knowledgebase-crawler-kb_extract-py-extract_math_departments"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_extract.py::extract_math_departments -->
### `extract_math_departments`

`def extract_math_departments(body: str) -> tuple[list[dict], list[dict]]`

- **Mục đích.** Bộ môn và người của khoa Toán-Tin.
- **Input/Output (tự động dò).** Vào: `body` (`str`). Ra: `tuple[list[dict], list[dict]]`.
- **Luồng xử lý.** Theo heading.
- **Kiến thức cần học.** Parse theo cấu trúc.
- **Lỗi thường gặp.** Phụ thuộc thứ tự heading.
- **Gọi tới trong repo (tự động dò theo tên).** `split_title`
- **Test liên quan (tự động dò, 1).** `tests/test_kb_structured.py::test_KS04_math_departments_members_ranks_and_heads`
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_extract.py:102](../../../sourceCode/Database/knowledgebase/crawler/kb_extract.py#L102)

<a id="sourcecode-database-knowledgebase-crawler-kb_extract-py-extract_fit_leadership"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_extract.py::extract_fit_leadership -->
### `extract_fit_leadership`

`def extract_fit_leadership(body: str) -> tuple[list[dict], list[dict]]`

- **Mục đích.** Ban chủ nhiệm và trưởng bộ môn FIT.
- **Input/Output (tự động dò).** Vào: `body` (`str`). Ra: `tuple[list[dict], list[dict]]`.
- **Luồng xử lý.** Máy trạng thái trên các dòng.
- **Kiến thức cần học.** Stateful parsing.
- **Lỗi thường gặp.** Tiêu đề mục đổi.
- **Gọi tới trong repo (tự động dò theo tên).** `split_title`
- **Test liên quan (tự động dò, 1).** `tests/test_kb_structured.py::test_KS15_fit_leadership_gives_dean_vice_dean_department_heads_and_research_areas`
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_extract.py:136](../../../sourceCode/Database/knowledgebase/crawler/kb_extract.py#L136)

<a id="sourcecode-database-knowledgebase-crawler-kb_extract-py-extract_research_groups"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_extract.py::extract_research_groups -->
### `extract_research_groups`

`def extract_research_groups(body: str) -> list[str]`

- **Mục đích.** Tên nhóm nghiên cứu.
- **Input/Output (tự động dò).** Vào: `body` (`str`). Ra: `list[str]`.
- **Luồng xử lý.** Heading `######`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò, 1).** `tests/test_kb_structured.py::test_KS16_research_groups_are_listed_without_the_link_text`
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_extract.py:172](../../../sourceCode/Database/knowledgebase/crawler/kb_extract.py#L172)

<a id="sourcecode-database-knowledgebase-crawler-kb_extract-py-extract_program"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_extract.py::extract_program -->
### `extract_program`

`def extract_program(site_id: str, url: str, title: str, body: str) -> dict | None`

- **Mục đích.** Một chương trình đào tạo.
- **Input/Output (tự động dò).** Vào: `site_id` (`str`), `url` (`str`), `title` (`str`), `body` (`str`). Ra: `dict | None`.
- **Luồng xử lý.** Tên từ title, mô tả đoạn đầu, mã ngành; mô tả quá ngắn bỏ.
- **Kiến thức cần học.** Quality gate.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `first_paragraph`
- **Test liên quan (tự động dò, 1).** `tests/test_kb_structured.py::test_KS07_programme_gets_name_description_and_code`
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_extract.py:178](../../../sourceCode/Database/knowledgebase/crawler/kb_extract.py#L178)

<a id="sourcecode-database-knowledgebase-crawler-kb_extract-py-extract_publications"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_extract.py::extract_publications -->
### `extract_publications`

`def extract_publications(body: str) -> list[dict]`

- **Mục đích.** Công bố theo năm.
- **Input/Output (tự động dò).** Vào: `body` (`str`). Ra: `list[dict]`.
- **Luồng xử lý.** Gom khối bullet; đoán tác giả/tiêu đề/venue.
- **Kiến thức cần học.** Semi-structured parsing.
- **Lỗi thường gặp.** Điều kiện hỗn hợp `and/or` khó đọc; dễ lệch trường.
- **Test liên quan (tự động dò, 2).** `tests/test_kb_structured.py::test_KS05_publications_are_parsed_with_year_authors_and_title`, `tests/test_kb_structured.py::test_KS06_lecturers_are_matched_to_publications_by_name_not_by_accident`
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_extract.py:193](../../../sourceCode/Database/knowledgebase/crawler/kb_extract.py#L193)

<a id="sourcecode-database-knowledgebase-crawler-kb_extract-py-match_lecturers"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_extract.py::match_lecturers -->
### `match_lecturers`

`def match_lecturers(pub: dict, lecturers: list[dict]) -> list[dict]`

- **Mục đích.** Gắn công bố với giảng viên.
- **Input/Output (tự động dò).** Vào: `pub` (`dict`), `lecturers` (`list[dict]`). Ra: `list[dict]`.
- **Luồng xử lý.** So tập token tác giả, hoặc chuỗi tên trong raw.
- **Kiến thức cần học.** Record linkage.
- **Lỗi thường gặp.** Trùng tên gây gán sai.
- **Gọi tới trong repo (tự động dò theo tên).** `name_tokens`, `fold`
- **Test liên quan (tự động dò, 1).** `tests/test_kb_structured.py::test_KS06_lecturers_are_matched_to_publications_by_name_not_by_accident`
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_extract.py:219](../../../sourceCode/Database/knowledgebase/crawler/kb_extract.py#L219)

<a id="sourcecode-database-knowledgebase-crawler-kb_extract-py-build"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_extract.py::build -->
### `build`

`def build(data_dir: Path=DATA_DIR) -> dict[str, list[dict]]`

- **Mục đích.** Điều phối toàn bộ extractor.
- **Input/Output (tự động dò).** Vào: `data_dir` (`Path`). Ra: `dict[str, list[dict]]`.
- **Luồng xử lý.** Đọc trang, trích, hợp nhất giảng viên theo khóa, khử trùng bộ môn (tên ngắn/dài), gọn chức vụ.
- **Kiến thức cần học.** Merge/dedup.
- **Lỗi thường gặp.** URL cố định trong mã.
- **Gọi tới trong repo (tự động dò theo tên).** `page_body`, `fold`, `first_paragraph`, `find`, `extract_fit_staff_list`, `add_lecturer`, `extract_fit_bios`, `extract_fit_leadership`, `extract_research_groups`, `extract_math_departments`, `extract_program`, `extract_publications`, `match_lecturers`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_extract.py:234](../../../sourceCode/Database/knowledgebase/crawler/kb_extract.py#L234)

<a id="sourcecode-database-knowledgebase-crawler-kb_extract-py-build-find"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_extract.py::build.find -->
### `build.find`

`def find(site: str, *needles: str)`

- **Mục đích.** Tìm trang theo site và mảnh URL.
- **Input/Output (tự động dò).** Vào: `site` (`str`), `needles` (`str`). Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Duyệt.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Lấy trang đầu khớp.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_extract.py:241](../../../sourceCode/Database/knowledgebase/crawler/kb_extract.py#L241)

<a id="sourcecode-database-knowledgebase-crawler-kb_extract-py-build-add_lecturer"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_extract.py::build.add_lecturer -->
### `build.add_lecturer`

`def add_lecturer(site: str, url: str, row: dict) -> None`

- **Mục đích.** Upsert giảng viên.
- **Input/Output (tự động dò).** Vào: `site` (`str`), `url` (`str`), `row` (`dict`). Ra: `None`.
- **Luồng xử lý.** Chỉ điền trường trống.
- **Kiến thức cần học.** First-writer-wins.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `fold`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_extract.py:249](../../../sourceCode/Database/knowledgebase/crawler/kb_extract.py#L249)

<a id="sourcecode-database-knowledgebase-crawler-kb_extract-py-main"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_extract.py::main -->
### `main`

`def main() -> int`

- **Mục đích.** Ghi JSON và in số lượng.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `int`.
- **Luồng xử lý.** `ensure_ascii=False`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Ghi đè file đã chỉnh tay.
- **Gọi tới trong repo (tự động dò theo tên).** `build`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_extract.py:360](../../../sourceCode/Database/knowledgebase/crawler/kb_extract.py#L360)

<a id="sourcecode-database-knowledgebase-crawler-kb_load-py"></a>
<!-- file: sourceCode/Database/knowledgebase/crawler/kb_load.py -->
## `sourceCode/Database/knowledgebase/crawler/kb_load.py`

**Vai trò.** Bước 3: nạp JSON + index vào bảng `kb_*` (upsert theo khóa duy nhất, mặc định `PENDING`). **Chạy:** `--dry-run`, mặc định, `--approve`. Được `main.py` gọi tự động lần đầu với `approve=True`.

**Kiến thức:** idempotent load, upsert thủ công, transaction và dry-run bằng rollback, review gate.

- **File:** [sourceCode/Database/knowledgebase/crawler/kb_load.py](../../../sourceCode/Database/knowledgebase/crawler/kb_load.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/services/rag.py`, `sourceCode/BE/services/kb_models.py`, `sourceCode/BE/database.py`
- **Được import bởi (tự động dò):** `tests/test_kb_structured.py`

<a id="sourcecode-database-knowledgebase-crawler-kb_load-py-folded"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_load.py::folded -->
### `folded`

`def folded(text: str) -> str`

- **Mục đích.** Khóa không dấu.
- **Input/Output (tự động dò).** Vào: `text` (`str`). Ra: `str`.
- **Luồng xử lý.** `fold` + gộp trắng.
- **Kiến thức cần học.** Natural key.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `fold`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_load.py:45](../../../sourceCode/Database/knowledgebase/crawler/kb_load.py#L45)

<a id="sourcecode-database-knowledgebase-crawler-kb_load-py-_read"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_load.py::_read -->
### `_read`

`def _read(path: Path)`

- **Mục đích.** Đọc JSON, thiếu thì rỗng.
- **Input/Output (tự động dò).** Vào: `path` (`Path`). Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** `read_text`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** JSON hỏng ném lỗi.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_load.py:49](../../../sourceCode/Database/knowledgebase/crawler/kb_load.py#L49)

<a id="sourcecode-database-knowledgebase-crawler-kb_load-py-load"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_load.py::load -->
### `load`

`def load(db: Session, uniinfo: Path=UNIINFO_DIR, approve: bool=False) -> dict`

- **Mục đích.** Nạp theo thứ tự phụ thuộc: sources, faculties, departments, lecturers, programs, achievements.
- **Input/Output (tự động dò).** Vào: `db` (`Session`), `uniinfo` (`Path`), `approve` (`bool`). Ra: `dict`.
- **Luồng xử lý.** Select theo khóa rồi insert/update; flush lấy id; achievement khử trùng theo chủ+năm+tiêu đề.
- **Kiến thức cần học.** FK ordering.
- **Lỗi thường gặp.** Hàm không commit; caller phải commit. Dòng bị xóa ở nguồn không bị xóa ở DB.
- **Gọi tới trong repo (tự động dò theo tên).** `KbSource`, `_read`, `KbFaculty`, `folded`, `KbDepartment`, `KbLecturer`, `KbProgram`, `KbAchievement`
- **Test liên quan (tự động dò, 7).** `tests/test_kb_structured.py::test_KS08_loader_fills_every_table_with_folded_names_and_sources`, `tests/test_kb_structured.py::test_KS09_loading_twice_never_duplicates`, `tests/test_kb_structured.py::test_KS10_new_rows_wait_for_review_and_approve_publishes_them`, `tests/test_kb_structured.py::test_KS11_a_lecturer_unknown_to_the_faculty_list_does_not_get_achievements`, `tests/test_kb_structured.py::test_KS14_real_crawled_data_loads_and_answers_the_example_questions`, `tests/test_kb_structured.py::test_KS17_faculty_level_achievements_load_without_a_lecturer_and_do_not_duplicate` …
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_load.py:53](../../../sourceCode/Database/knowledgebase/crawler/kb_load.py#L53)

<a id="sourcecode-database-knowledgebase-crawler-kb_load-py-main"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/kb_load.py::main -->
### `main`

`def main() -> int`

- **Mục đích.** CLI.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `int`.
- **Luồng xử lý.** `--approve`, `--dry-run`, `--uniinfo`; dùng `database.engine`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** `--approve` công bố dữ liệu chưa ai xem.
- **Gọi tới trong repo (tự động dò theo tên).** `commit`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/kb_load.py:167](../../../sourceCode/Database/knowledgebase/crawler/kb_load.py#L167)

<a id="sourcecode-database-knowledgebase-crawler-load_into_backend_kb-py"></a>
<!-- file: sourceCode/Database/knowledgebase/crawler/load_into_backend_kb.py -->
## `sourceCode/Database/knowledgebase/crawler/load_into_backend_kb.py`

**Vai trò.** Đưa các trang Markdown vào vector index học vụ dùng chung (nguồn là `source_url` công khai). Phải chạy cùng `RAG_DATA_DIR` và `DATA_ENCRYPTION_KEY` với server.

- **File:** [sourceCode/Database/knowledgebase/crawler/load_into_backend_kb.py](../../../sourceCode/Database/knowledgebase/crawler/load_into_backend_kb.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/services/rag.py`, `sourceCode/BE/services/search_engine.py`
- **Được import bởi (tự động dò):** `tests/test_kb_crawler.py`

<a id="sourcecode-database-knowledgebase-crawler-load_into_backend_kb-py-_parse_uniinfo_markdown"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/load_into_backend_kb.py::_parse_uniinfo_markdown -->
### `_parse_uniinfo_markdown`

`def _parse_uniinfo_markdown(raw_text: str, site_id: str) -> tuple[str, str]`

- **Mục đích.** Lấy `source_url` và làm sạch thân.
- **Input/Output (tự động dò).** Vào: `raw_text` (`str`), `site_id` (`str`). Ra: `tuple[str, str]`.
- **Luồng xử lý.** Regex front matter; bỏ ký hiệu heading/đường kẻ.
- **Kiến thức cần học.** Text cleaning.
- **Lỗi thường gặp.** Thiếu URL thì dùng trang chủ site (citation kém chính xác).
- **Test liên quan (tự động dò, 1).** `sourceCode/BE/tests/test_events_and_search_coverage.py::test_academic_fallback_dedup_language_urls_and_sentence_chunking`
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/load_into_backend_kb.py:40](../../../sourceCode/Database/knowledgebase/crawler/load_into_backend_kb.py#L40)

<a id="sourcecode-database-knowledgebase-crawler-load_into_backend_kb-py-_is_legacy_md_source"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/load_into_backend_kb.py::_is_legacy_md_source -->
### `_is_legacy_md_source`

`def _is_legacy_md_source(source: str) -> bool`

- **Mục đích.** Nguồn kiểu cũ cần xóa.
- **Input/Output (tự động dò).** Vào: `source` (`str`). Ra: `bool`.
- **Luồng xử lý.** Không phải http và đuôi `.md`.
- **Kiến thức cần học.** Data migration.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/load_into_backend_kb.py:66](../../../sourceCode/Database/knowledgebase/crawler/load_into_backend_kb.py#L66)

<a id="sourcecode-database-knowledgebase-crawler-load_into_backend_kb-py-load"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/load_into_backend_kb.py::load -->
### `load`

`def load(data_dir: Path=DATA_DIR, site: str | None=None, dry_run: bool=False, rag_dir: Path | None=None, rebuild: bool=False) -> dict`

- **Mục đích.** Index toàn bộ.
- **Input/Output (tự động dò).** Vào: `data_dir` (`Path`), `site` (`str | None`), `dry_run` (`bool`), `rag_dir` (`Path | None`), `rebuild` (`bool`). Ra: `dict`.
- **Luồng xử lý.** Gom chunk theo URL; `rebuild` thì clear; thay batch; trả số trang, chunk, lỗi.
- **Kiến thức cần học.** Batch indexing.
- **Lỗi thường gặp.** `rebuild` xóa cả tài liệu admin đã upload.
- **Gọi tới trong repo (tự động dò theo tên).** `_parse_uniinfo_markdown`, `chunk_text`, `_get_academic_kb_dir`, `VectorIndex`, `clear`, `drop_sources_matching`, `replace_sources_batch`
- **Test liên quan (tự động dò, 1).** `tests/test_kb_crawler.py::test_KB10_loader_indexes_pages_so_retrieval_finds_them`
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/load_into_backend_kb.py:71](../../../sourceCode/Database/knowledgebase/crawler/load_into_backend_kb.py#L71)

<a id="sourcecode-database-knowledgebase-crawler-load_into_backend_kb-py-main"></a>
<!-- def: sourceCode/Database/knowledgebase/crawler/load_into_backend_kb.py::main -->
### `main`

`def main() -> int`

- **Mục đích.** CLI.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `int`.
- **Luồng xử lý.** `--site`, `--dry-run`, `--rebuild`, `--data-dir`.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Khác khóa mã hóa với server làm server không đọc được.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/knowledgebase/crawler/load_into_backend_kb.py:111](../../../sourceCode/Database/knowledgebase/crawler/load_into_backend_kb.py#L111)

<a id="sourcecode-database-user_data-create_user_db-py"></a>
<!-- file: sourceCode/Database/user_data/create_user_db.py -->
## `sourceCode/Database/user_data/create_user_db.py`

**Vai trò.** Tạo/kiểm database dữ liệu người dùng trên MySQL (tạo bảng thiếu, không bao giờ drop) hoặc SQLite một file; sinh lại `user_data_schema.sql` từ `init.sql`.

**Chạy:** `python sourceCode\Database\user_data\create_user_db.py --check`. **Test:** `tests/test_user_data_db.py`.

**Kiến thức (DE):** schema-as-code, sinh artefact từ một nguồn sự thật và test chống lệch, `inspect`, che mật khẩu khi in URL, hook `@compiles` cho khác biệt dialect.

- **File:** [sourceCode/Database/user_data/create_user_db.py](../../../sourceCode/Database/user_data/create_user_db.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/models.py`, `sourceCode/BE/database.py`

<a id="sourcecode-database-user_data-create_user_db-py-render_schema"></a>
<!-- def: sourceCode/Database/user_data/create_user_db.py::render_schema -->
### `render_schema`

`def render_schema(init_sql: Path=INIT_SQL) -> str`

- **Mục đích.** Sinh nội dung schema chạy lại được.
- **Input/Output (tự động dò).** Vào: `init_sql` (`Path`). Ra: `str`.
- **Luồng xử lý.** Regex lấy khối `CREATE TABLE` trong `init.sql`, thêm `IF NOT EXISTS`, gắn header.
- **Kiến thức cần học.** Code generation bằng regex.
- **Lỗi thường gặp.** Câu lệnh không khớp mẫu `ENGINE=` bị bỏ sót.
- **Test liên quan (tự động dò, 1).** `tests/test_user_data_db.py::test_UD08_the_committed_mysql_file_is_exactly_what_the_generator_makes_from_init_sql`
- **Vị trí.** [sourceCode/Database/user_data/create_user_db.py:63](../../../sourceCode/Database/user_data/create_user_db.py#L63)

<a id="sourcecode-database-user_data-create_user_db-py-schema_statements"></a>
<!-- def: sourceCode/Database/user_data/create_user_db.py::schema_statements -->
### `schema_statements`

`def schema_statements(schema_sql: Path=SCHEMA_SQL) -> list[str]`

- **Mục đích.** Tách file SQL thành câu lệnh.
- **Input/Output (tự động dò).** Vào: `schema_sql` (`Path`). Ra: `list[str]`.
- **Luồng xử lý.** Bỏ dòng comment, tách theo `;`.
- **Kiến thức cần học.** Tách SQL đơn giản.
- **Lỗi thường gặp.** Dấu `;` trong chuỗi literal làm tách sai.
- **Test liên quan (tự động dò, 1).** `tests/test_user_data_db.py::test_UD11_statements_are_split_cleanly_for_execution`
- **Vị trí.** [sourceCode/Database/user_data/create_user_db.py:74](../../../sourceCode/Database/user_data/create_user_db.py#L74)

<a id="sourcecode-database-user_data-create_user_db-py-mysql_url"></a>
<!-- def: sourceCode/Database/user_data/create_user_db.py::mysql_url -->
### `mysql_url`

`def mysql_url(explicit: str | None=None) -> str`

- **Mục đích.** Chọn URL.
- **Input/Output (tự động dò).** Vào: `explicit` (`str | None`). Ra: `str`.
- **Luồng xử lý.** `--url`, env, quy tắc backend; ép pymysql.
- **Kiến thức cần học.** Thứ tự cấu hình.
- **Lỗi thường gặp.** Truyền mật khẩu trên dòng lệnh bị lưu vào lịch sử shell.
- **Gọi tới trong repo (tự động dò theo tên).** `resolve_database_url`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/user_data/create_user_db.py:80](../../../sourceCode/Database/user_data/create_user_db.py#L80)

<a id="sourcecode-database-user_data-create_user_db-py-create_mysql"></a>
<!-- def: sourceCode/Database/user_data/create_user_db.py::create_mysql -->
### `create_mysql`

`def create_mysql(url: str) -> list[str]`

- **Mục đích.** Tạo database và bảng thiếu.
- **Input/Output (tự động dò).** Vào: `url` (`str`). Ra: `list[str]`.
- **Luồng xử lý.** Kết nối không chọn DB để `CREATE DATABASE`; chạy từng câu.
- **Kiến thức cần học.** DDL idempotent.
- **Lỗi thường gặp.** User thiếu quyền CREATE.
- **Gọi tới trong repo (tự động dò theo tên).** `schema_statements`
- **Ném lỗi (tự động dò).** `ValueError(f'not a MySQL url: {target.render_as_string(hide_password=…`
- **Test liên quan (tự động dò, 2).** `tests/test_user_data_db.py::test_UD12_mysql_helpers_refuse_a_sqlite_url_and_reset_is_not_offered_for_mysql`, `tests/test_user_data_db.py::test_UD14_on_a_real_mysql_the_script_creates_the_tables_and_can_run_twice`
- **Vị trí.** [sourceCode/Database/user_data/create_user_db.py:91](../../../sourceCode/Database/user_data/create_user_db.py#L91)

<a id="sourcecode-database-user_data-create_user_db-py-count_rows"></a>
<!-- def: sourceCode/Database/user_data/create_user_db.py::count_rows -->
### `count_rows`

`def count_rows(url: str) -> dict[str, int]`

- **Mục đích.** Đếm dòng mỗi bảng.
- **Input/Output (tự động dò).** Vào: `url` (`str`). Ra: `dict[str, int]`.
- **Luồng xử lý.** `inspect` rồi `COUNT(*)`.
- **Kiến thức cần học.** Data profiling cơ bản.
- **Lỗi thường gặp.** Chậm trên bảng lớn.
- **Gọi tới trong repo (tự động dò theo tên).** `connect`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/user_data/create_user_db.py:111](../../../sourceCode/Database/user_data/create_user_db.py#L111)

<a id="sourcecode-database-user_data-create_user_db-py-_bigint_as_integer"></a>
<!-- def: sourceCode/Database/user_data/create_user_db.py::_bigint_as_integer -->
### `_bigint_as_integer`

`def _bigint_as_integer(type_, compiler, **kw)`

- **Mục đích.** Cho SQLite tự tăng khóa BigInteger.
- **Input/Output (tự động dò).** Vào: `type_`, `compiler`, `kw`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Biên dịch thành INTEGER.
- **Kiến thức cần học.** Dialect compiler.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/user_data/create_user_db.py:122](../../../sourceCode/Database/user_data/create_user_db.py#L122)

<a id="sourcecode-database-user_data-create_user_db-py-make_engine"></a>
<!-- def: sourceCode/Database/user_data/create_user_db.py::make_engine -->
### `make_engine`

`def make_engine(path: Path)`

- **Mục đích.** Engine SQLite bật khóa ngoại.
- **Input/Output (tự động dò).** Vào: `path` (`Path`). Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Listener `connect` chạy PRAGMA.
- **Kiến thức cần học.** SQLite tắt FK mặc định.
- **Lỗi thường gặp.** Connection khác không bật PRAGMA.
- **Test liên quan (tự động dò, 3).** `tests/test_user_data_db.py::test_UD03_running_twice_keeps_the_data_and_reset_deletes_it`, `tests/test_user_data_db.py::test_UD04_foreign_keys_and_cascade_work_on_the_script_connection`, `tests/test_user_data_db.py::test_UD06_password_is_stored_only_as_a_hash`
- **Vị trí.** [sourceCode/Database/user_data/create_user_db.py:126](../../../sourceCode/Database/user_data/create_user_db.py#L126)

<a id="sourcecode-database-user_data-create_user_db-py-make_engine-_fk_on"></a>
<!-- def: sourceCode/Database/user_data/create_user_db.py::make_engine._fk_on -->
### `make_engine._fk_on`

`def _fk_on(dbapi_connection, _record)`

- **Mục đích.** Bật FK.
- **Input/Output (tự động dò).** Vào: `dbapi_connection`, `_record`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** `PRAGMA foreign_keys=ON`.
- **Kiến thức cần học.** Event listener.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/user_data/create_user_db.py:130](../../../sourceCode/Database/user_data/create_user_db.py#L130)

<a id="sourcecode-database-user_data-create_user_db-py-create"></a>
<!-- def: sourceCode/Database/user_data/create_user_db.py::create -->
### `create`

`def create(path: Path=DEFAULT_SQLITE, reset: bool=False) -> Path`

- **Mục đích.** Tạo file SQLite từ ORM.
- **Input/Output (tự động dò).** Vào: `path` (`Path`), `reset` (`bool`). Ra: `Path`.
- **Luồng xử lý.** `--reset` xóa file; `create_all`.
- **Kiến thức cần học.** Phá hủy dữ liệu khi reset.
- **Lỗi thường gặp.** Backend dùng SQLite khác hành vi MySQL.
- **Gọi tới trong repo (tự động dò theo tên).** `exists`, `make_engine`
- **Test liên quan (tự động dò, 3).** `tests/test_user_data_db.py::test_UD03_running_twice_keeps_the_data_and_reset_deletes_it`, `tests/test_user_data_db.py::test_UD05_the_real_backend_runs_on_the_file_register_login_and_data_are_stored`, `tests/test_user_data_db.py::test_UD06_password_is_stored_only_as_a_hash`
- **Vị trí.** [sourceCode/Database/user_data/create_user_db.py:136](../../../sourceCode/Database/user_data/create_user_db.py#L136)

<a id="sourcecode-database-user_data-create_user_db-py-summary"></a>
<!-- def: sourceCode/Database/user_data/create_user_db.py::summary -->
### `summary`

`def summary(path: Path=DEFAULT_SQLITE) -> dict[str, int]`

- **Mục đích.** Đếm dòng SQLite.
- **Input/Output (tự động dò).** Vào: `path` (`Path`). Ra: `dict[str, int]`.
- **Luồng xử lý.** Như count_rows.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `make_engine`, `connect`
- **Test liên quan (tự động dò, 2).** `tests/test_user_data_db.py::test_UD03_running_twice_keeps_the_data_and_reset_deletes_it`, `tests/test_user_data_db.py::test_UD05_the_real_backend_runs_on_the_file_register_login_and_data_are_stored`
- **Vị trí.** [sourceCode/Database/user_data/create_user_db.py:150](../../../sourceCode/Database/user_data/create_user_db.py#L150)

<a id="sourcecode-database-user_data-create_user_db-py-_print_counts"></a>
<!-- def: sourceCode/Database/user_data/create_user_db.py::_print_counts -->
### `_print_counts`

`def _print_counts(counts: dict[str, int]) -> None`

- **Mục đích.** In bảng đếm kèm loại.
- **Input/Output (tự động dò).** Vào: `counts` (`dict[str, int]`). Ra: `None`.
- **Luồng xử lý.** user data/log/other.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [sourceCode/Database/user_data/create_user_db.py:160](../../../sourceCode/Database/user_data/create_user_db.py#L160)

<a id="sourcecode-database-user_data-create_user_db-py-main"></a>
<!-- def: sourceCode/Database/user_data/create_user_db.py::main -->
### `main`

`def main() -> int`

- **Mục đích.** CLI.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `int`.
- **Luồng xử lý.** `--export-sql`, `--sqlite`, `--check`, `--reset`, `--url`; in lỗi và gợi ý bật Docker.
- **Kiến thức cần học.** argparse, exit code.
- **Lỗi thường gặp.** `--reset` chỉ cho SQLite.
- **Gọi tới trong repo (tự động dò theo tên).** `render_schema`, `exists`, `_print_counts`, `summary`, `mysql_url`, `create_mysql`, `count_rows`
- **Test liên quan (tự động dò, 2).** `tests/test_user_data_db.py::test_UD12_mysql_helpers_refuse_a_sqlite_url_and_reset_is_not_offered_for_mysql`, `tests/test_user_data_db.py::test_UD13_unreachable_mysql_gives_a_clear_message_not_a_traceback`
- **Vị trí.** [sourceCode/Database/user_data/create_user_db.py:166](../../../sourceCode/Database/user_data/create_user_db.py#L166)

<a id="sourcecode-ai-host-readme-md"></a>
<!-- file: sourceCode/AI-host/README.md -->
## `sourceCode/AI-host/README.md`

Bản đồ tầng AI và server: module nào làm duty nào, biến môi trường, cách đo bằng `eval_nlu.py`. Mã thực tế nằm trong `sourceCode/BE`; việc host model là service `llama_engine` trong compose hoặc vLLM chạy riêng.

- **File:** [sourceCode/AI-host/README.md](../../../sourceCode/AI-host/README.md)

<a id="sourcecode-database-readme-md"></a>
<!-- file: sourceCode/Database/README.md -->
## `sourceCode/Database/README.md`

Tài liệu tầng dữ liệu/triển khai (Docker, schema, kết nối). Đọc cùng hướng dẫn deploy của handbook.

- **File:** [sourceCode/Database/README.md](../../../sourceCode/Database/README.md)

<a id="sourcecode-database-assistant_deploy-env-example"></a>
<!-- file: sourceCode/Database/assistant_deploy/.env.example -->
## `sourceCode/Database/assistant_deploy/.env.example`

Mẫu biến môi trường cho compose: mật khẩu DB, `HF_TOKEN`, `JWT_SECRET_KEY`, `DATA_ENCRYPTION_KEY`, OAuth, tùy chọn mạng (`DB_BIND`, `LLM_BIND`, `FRONTEND_BIND`, `LLM_ALLOWED_HOSTS`). Copy thành `.env` (bị git bỏ qua) rồi điền. Đổi `DATA_ENCRYPTION_KEY` làm index cũ không đọc được. **Cần học:** quản lý secret, `.env`.

- **File:** [sourceCode/Database/assistant_deploy/.env.example](../../../sourceCode/Database/assistant_deploy/.env.example)

<a id="sourcecode-database-assistant_deploy-gitignore"></a>
<!-- file: sourceCode/Database/assistant_deploy/.gitignore -->
## `sourceCode/Database/assistant_deploy/.gitignore`

Bỏ qua `.env`, bytecode, `db_data/`. File có BOM UTF-8 ở dòng đầu.

- **File:** [sourceCode/Database/assistant_deploy/.gitignore](../../../sourceCode/Database/assistant_deploy/.gitignore)

<a id="sourcecode-database-assistant_deploy-backend-dockerfile"></a>
<!-- file: sourceCode/Database/assistant_deploy/backend/Dockerfile -->
## `sourceCode/Database/assistant_deploy/backend/Dockerfile`

Image Python 3.11 cho backend khung ở trên, CMD `uvicorn main:app` cổng 8080. Không dùng bởi compose hiện tại.

- **File:** [sourceCode/Database/assistant_deploy/backend/Dockerfile](../../../sourceCode/Database/assistant_deploy/backend/Dockerfile)

<a id="sourcecode-database-assistant_deploy-docker-compose-dev-yml"></a>
<!-- file: sourceCode/Database/assistant_deploy/docker-compose.dev.yml -->
## `sourceCode/Database/assistant_deploy/docker-compose.dev.yml`

Override đặt `APP_ENV=development` cho backend để chạy cục bộ không cần secret production. **Dùng:** `docker compose -f docker-compose.yml -f docker-compose.dev.yml up -d`. Không dùng cho máy chia sẻ.

- **File:** [sourceCode/Database/assistant_deploy/docker-compose.dev.yml](../../../sourceCode/Database/assistant_deploy/docker-compose.dev.yml)

<a id="sourcecode-database-assistant_deploy-docker-compose-yml"></a>
<!-- file: sourceCode/Database/assistant_deploy/docker-compose.yml -->
## `sourceCode/Database/assistant_deploy/docker-compose.yml`

**Vai trò.** Hạ tầng triển khai 4 service: `db` (MySQL 8.0, host 127.0.0.1:3307), `llama_engine` (vLLM OpenAI-compatible, 127.0.0.1:8000, cần GPU NVIDIA), `backend` (build từ `../../BE`, cổng **8080 mở trên mọi interface**), `frontend` (trang trạng thái, 127.0.0.1:80). Volume `db_data`, `backend_rag`, `backend_logs`; mạng `internal_bridge`.

**Nối:** `init.sql` và `search_engine_schema.sql` được mount vào `/docker-entrypoint-initdb.d/` (chỉ chạy khi volume rỗng); `database/UniInfo` và crawler mount read-only để backend tự seed.

**Chạy/kiểm:** `docker compose config`, `docker compose up -d db`, `docker compose ps`, `docker compose logs -f backend`.

**Kiến thức:** YAML, service/volume/network, port binding có địa chỉ, biến `${VAR:-default}`, `restart`, GPU reservation, `shm_size`. **Lưu ý:** `depends_on` không đợi MySQL sẵn sàng (không có healthcheck); mật khẩu chứa ký tự đặc biệt chèn thẳng vào `DATABASE_URL` có thể làm hỏng URL; image `vllm/vllm-openai:latest` không ghim phiên bản.

**Test:** `tests/test_database_layer.py`, `test_release_blockers.py` (RB02, RB03), `test_project_health.py` (PH07, PH08), `test_security_and_ops.py`.

- **File:** [sourceCode/Database/assistant_deploy/docker-compose.yml](../../../sourceCode/Database/assistant_deploy/docker-compose.yml)

<a id="sourcecode-database-assistant_deploy-frontend-dockerfile"></a>
<!-- file: sourceCode/Database/assistant_deploy/frontend/Dockerfile -->
## `sourceCode/Database/assistant_deploy/frontend/Dockerfile`

Image trang trạng thái: copy `status_server.py`, CMD uvicorn cổng 80 (khớp mapping compose, test PH08).

- **File:** [sourceCode/Database/assistant_deploy/frontend/Dockerfile](../../../sourceCode/Database/assistant_deploy/frontend/Dockerfile)

<a id="sourcecode-database-assistant_deploy-init-sql"></a>
<!-- file: sourceCode/Database/assistant_deploy/init.sql -->
## `sourceCode/Database/assistant_deploy/init.sql`

**Vai trò.** Schema MySQL chuẩn của dữ liệu người dùng (14 bảng: users, auth_identities, user_preferences, revoked_tokens, user_token_state, pending_clarifications, courses, tasks, proposals, events, reminders, telemetry_metric_logs, ai_error_logs, inference_queue_logs). `AGENTS.md` gọi hợp đồng schema là `schema.sql`; trong repo file đóng vai trò đó là `init.sql`.

**Kiến thức SQL:** InnoDB, `utf8mb4_unicode_ci`, `ENUM`, FK `ON DELETE CASCADE/SET NULL`, `CHECK`, composite index, `DATETIME(3)`, `ON UPDATE CURRENT_TIMESTAMP`, JSON.

**Thứ tự tạo bảng** theo phụ thuộc FK. Script dùng `CREATE TABLE` (không `IF NOT EXISTS`) nên chỉ chạy trên database trống; database cũ dùng `migrations/` hoặc `user_data_schema.sql`.

**Test:** `tests/test_database_layer.py` (so khớp ORM), `test_user_data_db.py`, RB01.

- **File:** [sourceCode/Database/assistant_deploy/init.sql](../../../sourceCode/Database/assistant_deploy/init.sql)

<a id="sourcecode-database-assistant_deploy-migrations-001_add_study_program-sql"></a>
<!-- file: sourceCode/Database/assistant_deploy/migrations/001_add_study_program.sql -->
## `sourceCode/Database/assistant_deploy/migrations/001_add_study_program.sql`

Migration chạy **một lần** cho database tạo trước khi có `study_program` (`ALTER TABLE`). Backend cũng tự làm việc này lúc khởi động (`ensure_schema_compatibility`); chạy cả hai thì lần sau báo cột đã tồn tại. **Cần học:** migration, tính không idempotent của `ADD COLUMN` trong MySQL.

- **File:** [sourceCode/Database/assistant_deploy/migrations/001_add_study_program.sql](../../../sourceCode/Database/assistant_deploy/migrations/001_add_study_program.sql)

<a id="sourcecode-database-assistant_deploy-migrations-002_add_token_revocation-sql"></a>
<!-- file: sourceCode/Database/assistant_deploy/migrations/002_add_token_revocation.sql -->
## `sourceCode/Database/assistant_deploy/migrations/002_add_token_revocation.sql`

Thêm `revoked_tokens` và `user_token_state` bằng `CREATE TABLE IF NOT EXISTS` (idempotent, không đăng xuất ai).

- **File:** [sourceCode/Database/assistant_deploy/migrations/002_add_token_revocation.sql](../../../sourceCode/Database/assistant_deploy/migrations/002_add_token_revocation.sql)

<a id="sourcecode-database-knowledgebase-readme-md"></a>
<!-- file: sourceCode/Database/knowledgebase/README.md -->
## `sourceCode/Database/knowledgebase/README.md`

Mô tả pipeline knowledge base, quy tắc, giới hạn (ví dụ danh sách môn nằm trong PDF).

- **File:** [sourceCode/Database/knowledgebase/README.md](../../../sourceCode/Database/knowledgebase/README.md)

<a id="sourcecode-database-knowledgebase-crawler-readme-md"></a>
<!-- file: sourceCode/Database/knowledgebase/crawler/README.md -->
## `sourceCode/Database/knowledgebase/crawler/README.md`

Bảng 4 script crawler và lệnh mẫu. **Lưu ý đã kiểm:** lệnh `pip install -r sourceCode/Database/knowledgebase/requirements.txt` trỏ tới file không tồn tại; dùng `pip install beautifulsoup4` hoặc `requirements-fullStack.txt`.

- **File:** [sourceCode/Database/knowledgebase/crawler/README.md](../../../sourceCode/Database/knowledgebase/crawler/README.md)

<a id="sourcecode-database-knowledgebase-search_engine_schema-sql"></a>
<!-- file: sourceCode/Database/knowledgebase/search_engine_schema.sql -->
## `sourceCode/Database/knowledgebase/search_engine_schema.sql`

**Vai trò.** Schema knowledge base công khai, 8 bảng `kb_*` (sources, faculties, departments, lecturers, programs, courses, course_lecturers, achievements), idempotent, tách hoàn toàn khỏi schema xếp lịch.

**Kiến thức (DE):** dimensional/relational modelling, lineage (`source_id`), `url_hash` để unique URL dài, `content_sha256` phát hiện thay đổi, cột `name_folded`, vòng duyệt `PENDING/APPROVED`, `INSERT IGNORE` seed.

**Áp vào volume cũ:** `Get-Content sourceCode\Database\knowledgebase\search_engine_schema.sql -Raw | docker exec -i schedule_db mysql -u<DB_USER> -p university_assistant` (lưu ý mã hóa UTF-8, xem hướng dẫn deploy).

**Test:** `tests/test_search_schema.py`, `test_kb_structured.py`.

- **File:** [sourceCode/Database/knowledgebase/search_engine_schema.sql](../../../sourceCode/Database/knowledgebase/search_engine_schema.sql)

<a id="sourcecode-database-knowledgebase-sources-json"></a>
<!-- file: sourceCode/Database/knowledgebase/sources.json -->
## `sourceCode/Database/knowledgebase/sources.json`

Cấu hình crawler: `user_agent`, `min_delay_seconds`, `max_page_bytes`, danh sách site (`base_url`, `max_pages`, `follow`, `max_depth`, `seed_urls`, `content_selector`, `max_fetches`) và từ khóa ưu tiên, đuôi/đường dẫn bỏ qua. **Cần học:** config-driven crawling, politeness.

- **File:** [sourceCode/Database/knowledgebase/sources.json](../../../sourceCode/Database/knowledgebase/sources.json)

<a id="sourcecode-database-user_data-gitignore"></a>
<!-- file: sourceCode/Database/user_data/.gitignore -->
## `sourceCode/Database/user_data/.gitignore`

Mẫu "bỏ qua tất cả, chỉ cho phép vài file" để không commit dữ liệu thật (`user_data.db` cục bộ bị bỏ qua).

- **File:** [sourceCode/Database/user_data/.gitignore](../../../sourceCode/Database/user_data/.gitignore)

<a id="sourcecode-database-user_data-readme-md"></a>
<!-- file: sourceCode/Database/user_data/README.md -->
## `sourceCode/Database/user_data/README.md`

Hướng dẫn script tạo database người dùng và quy tắc không commit dữ liệu.

- **File:** [sourceCode/Database/user_data/README.md](../../../sourceCode/Database/user_data/README.md)

<a id="sourcecode-database-user_data-samples-timetable_sample-csv"></a>
<!-- file: sourceCode/Database/user_data/samples/timetable_sample.csv -->
## `sourceCode/Database/user_data/samples/timetable_sample.csv`

CSV mẫu 9 cột (dữ liệu giả) để thử import. Bản sao giống hệt ở `database/user_data/samples/`.

- **File:** [sourceCode/Database/user_data/samples/timetable_sample.csv](../../../sourceCode/Database/user_data/samples/timetable_sample.csv)

<a id="sourcecode-database-user_data-user_data_schema-sql"></a>
<!-- file: sourceCode/Database/user_data/user_data_schema.sql -->
## `sourceCode/Database/user_data/user_data_schema.sql`

SQL **sinh tự động** từ `init.sql` (`--export-sql`), mọi bảng `IF NOT EXISTS`. Không sửa tay. `IF NOT EXISTS` không thêm cột vào bảng đã có. **Test:** `test_user_data_db.py` so lại.

- **File:** [sourceCode/Database/user_data/user_data_schema.sql](../../../sourceCode/Database/user_data/user_data_schema.sql)
