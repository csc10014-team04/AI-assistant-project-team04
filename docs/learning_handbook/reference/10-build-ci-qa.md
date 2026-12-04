# Build, CI, cấu hình repo, script QA

[Về mục lục](../README.md) · [Bảng đối chiếu](../90-doi-chieu.md)

> Phần ghi **(tự động dò)** do script sinh từ mã bằng `ast`; phần còn lại viết tay sau khi đọc mã. Sinh lại: `python docs/learning_handbook/tools/build.py`.

## Mục lục trang

- [`QA  docs/api_checks.py`](#qa-docs-api_checks-py) (10 định nghĩa)
- [`QA  docs/db_checks.py`](#qa-docs-db_checks-py) (5 định nghĩa)
- [`QA  docs/kb_quality.py`](#qa-docs-kb_quality-py) (9 định nghĩa)
- [`QA  docs/locustfile.py`](#qa-docs-locustfile-py) (4 định nghĩa)
- [`QA  docs/repro_clarification_deadlock.py`](#qa-docs-repro_clarification_deadlock-py) (2 định nghĩa)
- [`scripts/check_readmes.py`](#scripts-check_readmes-py) (4 định nghĩa)
- [`.gitattributes`](#gitattributes)
- [`.github/workflows/build_android.yml`](#github-workflows-build_android-yml)
- [`.gitignore`](#gitignore)
- [`QA  docs/BE_QA.md`](#qa-docs-be_qa-md)
- [`QA  docs/FE_QA.md`](#qa-docs-fe_qa-md)
- [`QA  docs/QA_Guide.md`](#qa-docs-qa_guide-md)
- [`QA  docs/QA_README.md`](#qa-docs-qa_readme-md)
- [`QA  docs/QA_Report.md`](#qa-docs-qa_report-md)
- [`QA  docs/QA_Test_Summary_Report.pdf`](#qa-docs-qa_test_summary_report-pdf)
- [`QA  docs/SLO_Report_Draft.docx`](#qa-docs-slo_report_draft-docx)
- [`QA  docs/SLO_Report_Official_EN.docx`](#qa-docs-slo_report_official_en-docx)
- [`QA  docs/SLO_Report_Team_VI.docx`](#qa-docs-slo_report_team_vi-docx)
- [`QA  docs/Simulation_Evaluation_Test_Team04.pdf`](#qa-docs-simulation_evaluation_test_team04-pdf)
- [`QA  docs/api_check_results.json`](#qa-docs-api_check_results-json)
- [`QA  docs/bench_results.json`](#qa-docs-bench_results-json)
- [`QA  docs/kb_quality_results.json`](#qa-docs-kb_quality_results-json)
- [`QA  docs/kb_sample_for_review.csv`](#qa-docs-kb_sample_for_review-csv)
- [`QA  docs/last_run/nlu_llm_runs.json`](#qa-docs-last_run-nlu_llm_runs-json)
- [`QA  docs/proof of test and bugs/RAG.png`](#qa-docs-proof-of-test-and-bugs-rag-png)
- [`QA  docs/proof of test and bugs/data quality.png`](#qa-docs-proof-of-test-and-bugs-data-quality-png)
- [`QA  docs/proof of test and bugs/deadline phải là vàng nhưng lưu dạng task tím.png`](#qa-docs-proof-of-test-and-bugs-deadline-ph-u1ea3i-l-xe0-v-xe0ng-nh-u01b0ng-l-u01b0u-d-u1ea1ng-task-t-xedm-png)
- [`QA  docs/proof of test and bugs/dđể sau 1h test prompt lại thì AI bận và không đọc được event nữa.png`](#qa-docs-proof-of-test-and-bugs-d-u0111-u1ec3-sau-1h-test-prompt-l-u1ea1i-th-xec-ai-b-u1eadn-v-xe0-kh-xf4ng-u0111-u1ecdc-u0111-u01b0-u1ee3c-event-n-u1eefa-png)
- [`QA  docs/proof of test and bugs/encrypt.png`](#qa-docs-proof-of-test-and-bugs-encrypt-png)
- [`QA  docs/proof of test and bugs/giao diện chat thoả điều kiện.png`](#qa-docs-proof-of-test-and-bugs-giao-di-u1ec7n-chat-tho-u1ea3-u0111i-u1ec1u-ki-u1ec7n-png)
- [`QA  docs/proof of test and bugs/giao diện có địa chỉ server (xoá khi deploy).png`](#qa-docs-proof-of-test-and-bugs-giao-di-u1ec7n-c-xf3-u0111-u1ecba-ch-u1ec9-server-xo-xe1-khi-deploy-png)
- [`QA  docs/proof of test and bugs/không upload được file png.png`](#qa-docs-proof-of-test-and-bugs-kh-xf4ng-upload-u0111-u01b0-u1ee3c-file-png-png)
- [`QA  docs/proof of test and bugs/lỗi connect server (thường xuyên).png`](#qa-docs-proof-of-test-and-bugs-l-u1ed7i-connect-server-th-u01b0-u1eddng-xuy-xean-png)
- [`QA  docs/proof of test and bugs/parser.png`](#qa-docs-proof-of-test-and-bugs-parser-png)
- [`QA  docs/proof of test and bugs/split_task .png`](#qa-docs-proof-of-test-and-bugs-split_task-png)
- [`QA  docs/proof of test and bugs/vẫn check được conflict khi AI bận.png`](#qa-docs-proof-of-test-and-bugs-v-u1eabn-check-u0111-u01b0-u1ee3c-conflict-khi-ai-b-u1eadn-png)
- [`QA  docs/proof of test and bugs/Độ chính xác bộ phân tích câu lệnh.png`](#qa-docs-proof-of-test-and-bugs-u0110-u1ed9-ch-xednh-x-xe1c-b-u1ed9-ph-xe2n-t-xedch-c-xe2u-l-u1ec7nh-png)
- [`QA  docs/proof of test and bugs/độ trễ.png`](#qa-docs-proof-of-test-and-bugs-u0111-u1ed9-tr-u1ec5-png)
- [`QA  docs/real_user_prompts.jsonl`](#qa-docs-real_user_prompts-jsonl)
- [`QA  docs/requirements-qa.txt`](#qa-docs-requirements-qa-txt)
- [`QA  docs/run_qa.ps1`](#qa-docs-run_qa-ps1)
- [`QA  docs/slo_1user_exceptions.csv`](#qa-docs-slo_1user_exceptions-csv)
- [`QA  docs/slo_1user_failures.csv`](#qa-docs-slo_1user_failures-csv)
- [`QA  docs/slo_1user_stats.csv`](#qa-docs-slo_1user_stats-csv)
- [`QA  docs/slo_1user_stats_history.csv`](#qa-docs-slo_1user_stats_history-csv)
- [`QA  docs/slo_sim_exceptions.csv`](#qa-docs-slo_sim_exceptions-csv)
- [`QA  docs/slo_sim_failures.csv`](#qa-docs-slo_sim_failures-csv)
- [`QA  docs/slo_sim_stats.csv`](#qa-docs-slo_sim_stats-csv)
- [`QA  docs/slo_sim_stats_history.csv`](#qa-docs-slo_sim_stats_history-csv)
- [`requirements-endUser.txt`](#requirements-enduser-txt)
- [`requirements-fullStack.txt`](#requirements-fullstack-txt)
- [`sourceCode/BE/.dockerignore`](#sourcecode-be-dockerignore)
- [`sourceCode/BE/Dockerfile`](#sourcecode-be-dockerfile)
- [`sourceCode/BE/requirements-backend.txt`](#sourcecode-be-requirements-backend-txt)
- [`sourceCode/FE/android_res/xml/network_security_config.xml`](#sourcecode-fe-android_res-xml-network_security_config-xml)
- [`sourceCode/FE/buildozer.spec`](#sourcecode-fe-buildozer-spec)

<a id="qa-docs-api_checks-py"></a>
<!-- file: QA  docs/api_checks.py -->
## `QA  docs/api_checks.py`

**Vai trò.** Kiểm black-box API trên backend **đang chạy** (auth, IDOR, event, assistant, manual, search, import, AI outage, latency). Tạo user `qa_*` thật: chỉ dùng database bỏ đi. Ghi `api_check_results.json`.

**Chạy:** `python "QA  docs\api_checks.py" --base http://127.0.0.1:8080`. **Cần học:** black-box testing, mã HTTP, percentile.

- **File:** [QA  docs/api_checks.py](../../../QA%20%20docs/api_checks.py)

<a id="qa-docs-api_checks-py-iso"></a>
<!-- def: QA  docs/api_checks.py::iso -->
### `iso`

`def iso(dt: datetime) -> str`

- **Mục đích.** Datetime ra chuỗi +07:00.
- **Input/Output (tự động dò).** Vào: `dt` (`datetime`). Ra: `str`.
- **Luồng xử lý.** `strftime`.
- **Kiến thức cần học.** ISO 8601.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [QA  docs/api_checks.py:30](../../../QA%20%20docs/api_checks.py#L30)

<a id="qa-docs-api_checks-py-client"></a>
<!-- def: QA  docs/api_checks.py::Client -->
### `Client`

`class Client`

- **Mục đích.** HTTP client nhỏ cho kiểm thử.
- **Input/Output (tự động dò).** Method: `__init__`, `call`.
- **Luồng xử lý.** Giữ base URL.
- **Kiến thức cần học.** requests.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [QA  docs/api_checks.py:34](../../../QA%20%20docs/api_checks.py#L34)

<a id="qa-docs-api_checks-py-client-__init__"></a>
<!-- def: QA  docs/api_checks.py::Client.__init__ -->
### `Client.__init__`

`def __init__(self, base: str)`

- **Mục đích.** Lưu base.
- **Input/Output (tự động dò).** Vào: `base` (`str`). Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Bỏ `/` cuối.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [QA  docs/api_checks.py:35](../../../QA%20%20docs/api_checks.py#L35)

<a id="qa-docs-api_checks-py-client-call"></a>
<!-- def: QA  docs/api_checks.py::Client.call -->
### `Client.call`

`def call(self, method, path, token=None, json_body=None, params=None, timeout=60)`

- **Mục đích.** Gọi và đo thời gian.
- **Input/Output (tự động dò).** Vào: `method`, `path`, `token`, `json_body`, `params`, `timeout`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Trả status, headers, body, ms.
- **Kiến thức cần học.** `perf_counter`.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `request`, `json`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [QA  docs/api_checks.py:38](../../../QA%20%20docs/api_checks.py#L38)

<a id="qa-docs-api_checks-py-check"></a>
<!-- def: QA  docs/api_checks.py::check -->
### `check`

`def check(cid, desc, expected, actual, ok)`

- **Mục đích.** Ghi một kết quả.
- **Input/Output (tự động dò).** Vào: `cid`, `desc`, `expected`, `actual`, `ok`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Append và in.
- **Kiến thức cần học.** Test reporting.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [QA  docs/api_checks.py:50](../../../QA%20%20docs/api_checks.py#L50)

<a id="qa-docs-api_checks-py-new_user"></a>
<!-- def: QA  docs/api_checks.py::new_user -->
### `new_user`

`def new_user(c: Client, prefix='qa')`

- **Mục đích.** Đăng ký user tạm.
- **Input/Output (tự động dò).** Vào: `c` (`Client`), `prefix`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Tên ngẫu nhiên.
- **Kiến thức cần học.** Test data.
- **Lỗi thường gặp.** Trùng tên ngẫu nhiên; mật khẩu thử phải đạt chính sách.
- **Gọi tới trong repo (tự động dò theo tên).** `call`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [QA  docs/api_checks.py:55](../../../QA%20%20docs/api_checks.py#L55)

<a id="qa-docs-api_checks-py-run"></a>
<!-- def: QA  docs/api_checks.py::run -->
### `run`

`def run(base: str, fallback_base: str | None, perf: int) -> int`

- **Mục đích.** Chạy toàn bộ kịch bản.
- **Input/Output (tự động dò).** Vào: `base` (`str`), `fallback_base` (`str | None`), `perf` (`int`). Ra: `int`.
- **Luồng xử lý.** Tuần tự theo nhóm; lưu JSON; exit code.
- **Kiến thức cần học.** Scenario testing.
- **Lỗi thường gặp.** Kết quả phụ thuộc model thật.
- **Gọi tới trong repo (tự động dò theo tên).** `Client`, `call`, `new_user`, `iso`, `commit`, `exact`, `pc`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [QA  docs/api_checks.py:62](../../../QA%20%20docs/api_checks.py#L62)

<a id="qa-docs-api_checks-py-run-commit"></a>
<!-- def: QA  docs/api_checks.py::run.commit -->
### `run.commit`

`def commit(batch, title, replace)`

- **Mục đích.** Commit một lô import thử.
- **Input/Output (tự động dò).** Vào: `batch`, `title`, `replace`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Dựng một dòng CLASS.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `call`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [QA  docs/api_checks.py:196](../../../QA%20%20docs/api_checks.py#L196)

<a id="qa-docs-api_checks-py-run-exact"></a>
<!-- def: QA  docs/api_checks.py::run.exact -->
### `run.exact`

`def exact(title)`

- **Mục đích.** Đếm event đúng tiêu đề.
- **Input/Output (tự động dò).** Vào: `title`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Qua search.
- **Kiến thức cần học.** Verification qua API.
- **Lỗi thường gặp.** Search có xếp hạng, lọc đúng tiêu đề.
- **Gọi tới trong repo (tự động dò theo tên).** `call`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [QA  docs/api_checks.py:205](../../../QA%20%20docs/api_checks.py#L205)

<a id="qa-docs-api_checks-py-run-pc"></a>
<!-- def: QA  docs/api_checks.py::run.pc -->
### `run.pc`

`def pc(v, p)`

- **Mục đích.** Percentile.
- **Input/Output (tự động dò).** Vào: `v`, `p`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Nearest rank, bỏ NaN.
- **Kiến thức cần học.** p50/p95/p99.
- **Lỗi thường gặp.** Ít mẫu.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [QA  docs/api_checks.py:246](../../../QA%20%20docs/api_checks.py#L246)

<a id="qa-docs-db_checks-py"></a>
<!-- file: QA  docs/db_checks.py -->
## `QA  docs/db_checks.py`

**Vai trò.** Kiểm trên MySQL thật: differential test 200 lịch ngẫu nhiên giữa `find_user_free_slots` và engine thuần, cô lập/soft delete/tùy chọn, cascade. Tạo và xóa user `QA_db_checks_*`. **Cần học:** differential testing, seed cố định.

- **File:** [QA  docs/db_checks.py](../../../QA%20%20docs/db_checks.py)
- **Import nội bộ (tự động dò):** `sourceCode/BE/database.py`, `sourceCode/BE/models.py`, `sourceCode/BE/services/search_engine.py`

<a id="qa-docs-db_checks-py-check"></a>
<!-- def: QA  docs/db_checks.py::check -->
### `check`

`def check(cid, desc, ok, detail='')`

- **Mục đích.** Ghi kết quả.
- **Input/Output (tự động dò).** Vào: `cid`, `desc`, `ok`, `detail`. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** Append và in.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [QA  docs/db_checks.py:46](../../../QA%20%20docs/db_checks.py#L46)

<a id="qa-docs-db_checks-py-mk_user"></a>
<!-- def: QA  docs/db_checks.py::mk_user -->
### `mk_user`

`def mk_user(db, tag)`

- **Mục đích.** User thử kèm preference.
- **Input/Output (tự động dò).** Vào: `db`, `tag`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** add + flush.
- **Kiến thức cần học.** FK.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `User`, `UserPreference`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [QA  docs/db_checks.py:51](../../../QA%20%20docs/db_checks.py#L51)

<a id="qa-docs-db_checks-py-add_event"></a>
<!-- def: QA  docs/db_checks.py::add_event -->
### `add_event`

`def add_event(db, owner, start, end, kind=EventKind.EVENT, deleted=False)`

- **Mục đích.** Thêm event thử.
- **Input/Output (tự động dò).** Vào: `db`, `owner`, `start`, `end`, `kind`, `deleted`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Chuyển UTC; tùy chọn soft delete.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `Event`, `to_db_utc`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [QA  docs/db_checks.py:60](../../../QA%20%20docs/db_checks.py#L60)

<a id="qa-docs-db_checks-py-slots"></a>
<!-- def: QA  docs/db_checks.py::slots -->
### `slots`

`def slots(lst)`

- **Mục đích.** TimeSlot ra tuple để so.
- **Input/Output (tự động dò).** Vào: `lst`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** List comprehension.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [QA  docs/db_checks.py:70](../../../QA%20%20docs/db_checks.py#L70)

<a id="qa-docs-db_checks-py-main"></a>
<!-- def: QA  docs/db_checks.py::main -->
### `main`

`def main() -> int`

- **Mục đích.** Chạy 3 nhóm kiểm và dọn dẹp.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `int`.
- **Luồng xử lý.** `finally` xóa user thử.
- **Kiến thức cần học.** Cleanup.
- **Lỗi thường gặp.** Xóa theo `LIKE` trên database thật phải cẩn thận.
- **Gọi tới trong repo (tự động dò theo tên).** `mk_user`, `commit`, `add_event`, `slots`, `find_user_free_slots`, `find_free_slots`, `to_domain`, `from_db_to_vn`, `Task`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [QA  docs/db_checks.py:74](../../../QA%20%20docs/db_checks.py#L74)

<a id="qa-docs-kb_quality-py"></a>
<!-- file: QA  docs/kb_quality.py -->
## `QA  docs/kb_quality.py`

**Vai trò.** Đo chất lượng dữ liệu bảng `kb_*` (khối lượng, completeness, uniqueness, consistency, privacy, grounding, currentness, coverage), xuất JSON và mẫu CSV để hai người chấm. Chỉ đọc DB. **Cần học (DE):** ISO/IEC 25012, khoảng tin cậy Wilson, Cohen's kappa, SQL tổng hợp.

- **File:** [QA  docs/kb_quality.py](../../../QA%20%20docs/kb_quality.py)

<a id="qa-docs-kb_quality-py-load_env"></a>
<!-- def: QA  docs/kb_quality.py::load_env -->
### `load_env`

`def load_env() -> dict`

- **Mục đích.** Đọc `.env` triển khai.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `dict`.
- **Luồng xử lý.** Regex KEY=VALUE.
- **Kiến thức cần học.** Không in giá trị bí mật.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [QA  docs/kb_quality.py:33](../../../QA%20%20docs/kb_quality.py#L33)

<a id="qa-docs-kb_quality-py-connect"></a>
<!-- def: QA  docs/kb_quality.py::connect -->
### `connect`

`def connect()`

- **Mục đích.** Kết nối PyMySQL.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Cổng 3307.
- **Kiến thức cần học.** DB-API.
- **Lỗi thường gặp.** Mặc định user root khi thiếu `.env`.
- **Gọi tới trong repo (tự động dò theo tên).** `load_env`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [QA  docs/kb_quality.py:44](../../../QA%20%20docs/kb_quality.py#L44)

<a id="qa-docs-kb_quality-py-fold"></a>
<!-- def: QA  docs/kb_quality.py::fold -->
### `fold`

`def fold(text: str) -> str`

- **Mục đích.** Chuẩn hóa so khớp.
- **Input/Output (tự động dò).** Vào: `text` (`str`). Ra: `str`.
- **Luồng xử lý.** Bỏ dấu.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `normalize`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [QA  docs/kb_quality.py:51](../../../QA%20%20docs/kb_quality.py#L51)

<a id="qa-docs-kb_quality-py-wilson"></a>
<!-- def: QA  docs/kb_quality.py::wilson -->
### `wilson`

`def wilson(k: int, n: int, z: float=1.96)`

- **Mục đích.** Khoảng tin cậy tỉ lệ.
- **Input/Output (tự động dò).** Vào: `k` (`int`), `n` (`int`), `z` (`float`). Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Công thức Wilson.
- **Kiến thức cần học.** Thống kê.
- **Lỗi thường gặp.** n=0 trả NaN.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [QA  docs/kb_quality.py:56](../../../QA%20%20docs/kb_quality.py#L56)

<a id="qa-docs-kb_quality-py-pct"></a>
<!-- def: QA  docs/kb_quality.py::pct -->
### `pct`

`def pct(k: int, n: int) -> str`

- **Mục đích.** Chuỗi "k/n = %".
- **Input/Output (tự động dò).** Vào: `k` (`int`), `n` (`int`). Ra: `str`.
- **Luồng xử lý.** Kèm CI.
- **Kiến thức cần học.** Báo cáo.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `wilson`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [QA  docs/kb_quality.py:64](../../../QA%20%20docs/kb_quality.py#L64)

<a id="qa-docs-kb_quality-py-main"></a>
<!-- def: QA  docs/kb_quality.py::main -->
### `main`

`def main() -> int`

- **Mục đích.** Chạy mọi phép đo.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `int`.
- **Luồng xử lý.** Truy vấn, tổng hợp, ghi file.
- **Kiến thức cần học.** Data quality pipeline.
- **Lỗi thường gặp.** Ghi đè kết quả đã commit.
- **Gọi tới trong repo (tự động dò theo tên).** `connect`, `q`, `one`, `pct`, `fold`, `page_text`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [QA  docs/kb_quality.py:76](../../../QA%20%20docs/kb_quality.py#L76)

<a id="qa-docs-kb_quality-py-main-q"></a>
<!-- def: QA  docs/kb_quality.py::main.q -->
### `main.q`

`def q(sql, args=None)`

- **Mục đích.** Chạy SQL trả list dict.
- **Input/Output (tự động dò).** Vào: `sql`, `args`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Cursor.
- **Kiến thức cần học.** Tham số hóa.
- **Lỗi thường gặp.** Tên bảng/cột được chèn bằng f-string (chỉ từ hằng trong mã).
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [QA  docs/kb_quality.py:84](../../../QA%20%20docs/kb_quality.py#L84)

<a id="qa-docs-kb_quality-py-main-one"></a>
<!-- def: QA  docs/kb_quality.py::main.one -->
### `main.one`

`def one(sql, args=None)`

- **Mục đích.** Một giá trị.
- **Input/Output (tự động dò).** Vào: `sql`, `args`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Hàng đầu cột đầu.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Rỗng ném lỗi.
- **Gọi tới trong repo (tự động dò theo tên).** `q`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [QA  docs/kb_quality.py:88](../../../QA%20%20docs/kb_quality.py#L88)

<a id="qa-docs-kb_quality-py-main-page_text"></a>
<!-- def: QA  docs/kb_quality.py::main.page_text -->
### `main.page_text`

`def page_text(sid)`

- **Mục đích.** Text trang nguồn đã fold (có cache).
- **Input/Output (tự động dò).** Vào: `sid`. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Đọc file theo `markdown_file`.
- **Kiến thức cần học.** Memoization.
- **Lỗi thường gặp.** Thiếu file trả None.
- **Gọi tới trong repo (tự động dò theo tên).** `fold`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [QA  docs/kb_quality.py:168](../../../QA%20%20docs/kb_quality.py#L168)

<a id="qa-docs-locustfile-py"></a>
<!-- file: QA  docs/locustfile.py -->
## `QA  docs/locustfile.py`

**Vai trò.** Kịch bản tải Locust: mỗi user đăng ký, gửi prompt xếp lịch (trọng số 3, rồi confirm/reject ngẫu nhiên) và tìm giờ trống (2). **Chạy:** `pip install locust` rồi `locust -f "QA  docs/locustfile.py" --host http://127.0.0.1:8080`. Kết quả mẫu ở `slo_*.csv`. **Cần học:** load testing, SLO, think time.

- **File:** [QA  docs/locustfile.py](../../../QA%20%20docs/locustfile.py)

<a id="qa-docs-locustfile-py-singlestudentuser"></a>
<!-- def: QA  docs/locustfile.py::SingleStudentUser -->
### `SingleStudentUser`

`class SingleStudentUser(HttpUser)`

- **Mục đích.** Người dùng ảo.
- **Input/Output (tự động dò).** Trường: `wait_time`. Method: `on_start`, `schedule_with_ai`, `check_free_slots`.
- **Luồng xử lý.** `wait_time` 1-2 s.
- **Kiến thức cần học.** `HttpUser`.
- **Lỗi thường gặp.** Tạo rất nhiều tài khoản thật.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [QA  docs/locustfile.py:15](../../../QA%20%20docs/locustfile.py#L15)

<a id="qa-docs-locustfile-py-singlestudentuser-on_start"></a>
<!-- def: QA  docs/locustfile.py::SingleStudentUser.on_start -->
### `SingleStudentUser.on_start`

`def on_start(self)`

- **Mục đích.** Đăng ký và lấy token.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** POST register.
- **Kiến thức cần học.** Setup per user.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `raise_for_status`, `json`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [QA  docs/locustfile.py:18](../../../QA%20%20docs/locustfile.py#L18)

<a id="qa-docs-locustfile-py-singlestudentuser-schedule_with_ai"></a>
<!-- def: QA  docs/locustfile.py::SingleStudentUser.schedule_with_ai -->
### `SingleStudentUser.schedule_with_ai`

`def schedule_with_ai(self)`

- **Mục đích.** Luồng xếp lịch.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** `catch_response`; confirm/reject.
- **Kiến thức cần học.** Đặt tên endpoint gộp.
- **Lỗi thường gặp.** Confirm 409 bị tính lỗi.
- **Gọi tới trong repo (tự động dò theo tên).** `json`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [QA  docs/locustfile.py:35](../../../QA%20%20docs/locustfile.py#L35)

<a id="qa-docs-locustfile-py-singlestudentuser-check_free_slots"></a>
<!-- def: QA  docs/locustfile.py::SingleStudentUser.check_free_slots -->
### `SingleStudentUser.check_free_slots`

`def check_free_slots(self)`

- **Mục đích.** Tìm giờ trống ngày mai.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: không trả giá trị (tác dụng phụ).
- **Luồng xử lý.** POST free-slots.
- **Kiến thức cần học.** Tải không dùng LLM.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [QA  docs/locustfile.py:58](../../../QA%20%20docs/locustfile.py#L58)

<a id="qa-docs-repro_clarification_deadlock-py"></a>
<!-- file: QA  docs/repro_clarification_deadlock.py -->
## `QA  docs/repro_clarification_deadlock.py`

**Vai trò.** Script tái hiện bug lịch sử B-15 (deadlock DDL trên `pending_clarifications`). Docstring nhắc `_ensure_clarification_table` trong router assistant; mã hiện tại không còn hàm này, nên đây là tài liệu lịch sử. **Phá hủy** (DROP TABLE, KILL connection): chỉ chạy trên DB bỏ đi. **Cần học:** metadata lock của MySQL, `SHOW PROCESSLIST`.

- **File:** [QA  docs/repro_clarification_deadlock.py](../../../QA%20%20docs/repro_clarification_deadlock.py)

<a id="qa-docs-repro_clarification_deadlock-py-root_conn"></a>
<!-- def: QA  docs/repro_clarification_deadlock.py::root_conn -->
### `root_conn`

`def root_conn()`

- **Mục đích.** Kết nối root.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: có trả giá trị (không khai báo kiểu).
- **Luồng xử lý.** Đọc mật khẩu từ `.env`.
- **Kiến thức cần học.** Quyền quản trị.
- **Lỗi thường gặp.** Không dùng trên DB chung.
- **Gọi tới trong repo (tự động dò theo tên).** `load_env`, `connect`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [QA  docs/repro_clarification_deadlock.py:31](../../../QA%20%20docs/repro_clarification_deadlock.py#L31)

<a id="qa-docs-repro_clarification_deadlock-py-main"></a>
<!-- def: QA  docs/repro_clarification_deadlock.py::main -->
### `main`

`def main() -> int`

- **Mục đích.** Drop bảng, gọi API, in lock, sửa lại.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `int`.
- **Luồng xử lý.** Timeout 15 s là dấu hiệu bug.
- **Kiến thức cần học.** Reproduction script.
- **Lỗi thường gặp.** Dựa vào `init.sql` để tạo lại bảng.
- **Gọi tới trong repo (tự động dò theo tên).** `root_conn`, `json`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [QA  docs/repro_clarification_deadlock.py:37](../../../QA%20%20docs/repro_clarification_deadlock.py#L37)

<a id="scripts-check_readmes-py"></a>
<!-- file: scripts/check_readmes.py -->
## `scripts/check_readmes.py`

**Vai trò.** Kiểm mọi README: không rỗng, không nêu thành viên đã rời, README gốc liệt kê đủ nhóm, link tương đối tồn tại. **Chạy:** `python scripts/check_readmes.py --list`.

- **File:** [scripts/check_readmes.py](../../../scripts/check_readmes.py)

<a id="scripts-check_readmes-py-readmes"></a>
<!-- def: scripts/check_readmes.py::readmes -->
### `readmes`

`def readmes() -> list[Path]`

- **Mục đích.** Danh sách README.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `list[Path]`.
- **Luồng xử lý.** `rglob` bỏ thư mục môi trường.
- **Kiến thức cần học.** pathlib.
- **Lỗi thường gặp.** Không bỏ `.claude/` nên bản sao worktree cũng bị quét.
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [scripts/check_readmes.py:31](../../../scripts/check_readmes.py#L31)

<a id="scripts-check_readmes-py-broken_links"></a>
<!-- def: scripts/check_readmes.py::broken_links -->
### `broken_links`

`def broken_links(readme: Path) -> list[str]`

- **Mục đích.** Link hỏng trong một README.
- **Input/Output (tự động dò).** Vào: `readme` (`Path`). Ra: `list[str]`.
- **Luồng xử lý.** Regex link Markdown; bỏ URL ngoài; kiểm tồn tại.
- **Kiến thức cần học.** Link checking.
- **Lỗi thường gặp.** Link tới file chỉ có ở máy cục bộ vẫn qua ở máy đó.
- **Gọi tới trong repo (tự động dò theo tên).** `exists`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [scripts/check_readmes.py:35](../../../scripts/check_readmes.py#L35)

<a id="scripts-check_readmes-py-problems"></a>
<!-- def: scripts/check_readmes.py::problems -->
### `problems`

`def problems() -> list[str]`

- **Mục đích.** Gom mọi vấn đề.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `list[str]`.
- **Luồng xử lý.** Rỗng, thành viên cũ, link, đội hình.
- **Kiến thức cần học.** Không có gì riêng ngoài kiến thức nền của file (xem đầu mục).
- **Lỗi thường gặp.** Danh sách đội phải cập nhật tay.
- **Gọi tới trong repo (tự động dò theo tên).** `readmes`, `broken_links`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [scripts/check_readmes.py:50](../../../scripts/check_readmes.py#L50)

<a id="scripts-check_readmes-py-main"></a>
<!-- def: scripts/check_readmes.py::main -->
### `main`

`def main() -> int`

- **Mục đích.** CLI, exit 1 khi có lỗi.
- **Input/Output (tự động dò).** Vào: không có tham số. Ra: `int`.
- **Luồng xử lý.** `--list`.
- **Kiến thức cần học.** CI-friendly exit code.
- **Lỗi thường gặp.** Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file.
- **Gọi tới trong repo (tự động dò theo tên).** `readmes`, `problems`
- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.
- **Vị trí.** [scripts/check_readmes.py:69](../../../scripts/check_readmes.py#L69)

<a id="gitattributes"></a>
<!-- file: .gitattributes -->
## `.gitattributes`

Chuẩn hóa xuống dòng LF cho file text, đánh dấu nhị phân cho ảnh/PDF. **Cần học:** CRLF/LF trên Windows (AGENTS.md 10.6).

- **File:** [.gitattributes](../../../.gitattributes)

<a id="github-workflows-build_android-yml"></a>
<!-- file: .github/workflows/build_android.yml -->
## `.github/workflows/build_android.yml`

**Vai trò.** CI build APK debug trên Ubuntu khi push `main`/`Front-end` có đổi `sourceCode/FE/**` hoặc chạy tay: làm sạch file phiên, Python 3.12, Java 17, SDK, buildozer, clone và vá python-for-android cho Python 3.12, cache, build, upload artifact `university-life-assistant-apk`.

**Ghi chú:** `git clone` p4a nhánh mặc định không ghim commit nên bản vá có thể hỏng (assert sẽ báo); workflow không chạy pytest; trạng thái chạy trên GitHub chưa được kiểm trong lần viết tài liệu này.

**Cần học:** GitHub Actions (trigger, job, step, cache, artifact), shell, vá mã build.

- **File:** [.github/workflows/build_android.yml](../../../.github/workflows/build_android.yml)

<a id="gitignore"></a>
<!-- file: .gitignore -->
## `.gitignore`

Quy tắc bỏ qua: bytecode, venv, `.env`, `*.log`, `*.spec` (lưu ý `buildozer.spec` vẫn được theo dõi vì đã add trước/ép add), `sourceCode/BE/logs/`, `sourceCode/BE/data/`, file phiên và lịch sử chat của FE.

- **File:** [.gitignore](../../../.gitignore)

<a id="qa-docs-be_qa-md"></a>
<!-- file: QA  docs/BE_QA.md -->
## `QA  docs/BE_QA.md`

Quy tắc và ca kiểm phía backend.

- **File:** [QA  docs/BE_QA.md](../../../QA%20%20docs/BE_QA.md)

<a id="qa-docs-fe_qa-md"></a>
<!-- file: QA  docs/FE_QA.md -->
## `QA  docs/FE_QA.md`

Ca kiểm phía frontend.

- **File:** [QA  docs/FE_QA.md](../../../QA%20%20docs/FE_QA.md)

<a id="qa-docs-qa_guide-md"></a>
<!-- file: QA  docs/QA_Guide.md -->
## `QA  docs/QA_Guide.md`

Hướng dẫn QA từng bước.

- **File:** [QA  docs/QA_Guide.md](../../../QA%20%20docs/QA_Guide.md)

<a id="qa-docs-qa_readme-md"></a>
<!-- file: QA  docs/QA_README.md -->
## `QA  docs/QA_README.md`

Tóm tắt nhanh cách chạy QA, vị trí các phép đo, vấn đề đã biết (đợt 19/11, phần lớn đã được sửa theo ghi chú 02/12).

- **File:** [QA  docs/QA_README.md](../../../QA%20%20docs/QA_README.md)

<a id="qa-docs-qa_report-md"></a>
<!-- file: QA  docs/QA_Report.md -->
## `QA  docs/QA_Report.md`

Báo cáo QA.

- **File:** [QA  docs/QA_Report.md](../../../QA%20%20docs/QA_Report.md)

<a id="qa-docs-qa_test_summary_report-pdf"></a>
<!-- file: QA  docs/QA_Test_Summary_Report.pdf -->
## `QA  docs/QA_Test_Summary_Report.pdf`

Báo cáo tổng kết test (PDF, không trích).

- **File:** [QA  docs/QA_Test_Summary_Report.pdf](../../../QA%20%20docs/QA_Test_Summary_Report.pdf)

<a id="qa-docs-slo_report_draft-docx"></a>
<!-- file: QA  docs/SLO_Report_Draft.docx -->
## `QA  docs/SLO_Report_Draft.docx`

Bản nháp báo cáo SLO (Word, không trích).

- **File:** [QA  docs/SLO_Report_Draft.docx](../../../QA%20%20docs/SLO_Report_Draft.docx)

<a id="qa-docs-slo_report_official_en-docx"></a>
<!-- file: QA  docs/SLO_Report_Official_EN.docx -->
## `QA  docs/SLO_Report_Official_EN.docx`

Báo cáo SLO tiếng Anh (Word, không trích).

- **File:** [QA  docs/SLO_Report_Official_EN.docx](../../../QA%20%20docs/SLO_Report_Official_EN.docx)

<a id="qa-docs-slo_report_team_vi-docx"></a>
<!-- file: QA  docs/SLO_Report_Team_VI.docx -->
## `QA  docs/SLO_Report_Team_VI.docx`

Báo cáo SLO tiếng Việt (Word, không trích).

- **File:** [QA  docs/SLO_Report_Team_VI.docx](../../../QA%20%20docs/SLO_Report_Team_VI.docx)

<a id="qa-docs-simulation_evaluation_test_team04-pdf"></a>
<!-- file: QA  docs/Simulation_Evaluation_Test_Team04.pdf -->
## `QA  docs/Simulation_Evaluation_Test_Team04.pdf`

Phiếu mô phỏng/đánh giá/test (PDF, không trích).

- **File:** [QA  docs/Simulation_Evaluation_Test_Team04.pdf](../../../QA%20%20docs/Simulation_Evaluation_Test_Team04.pdf)

<a id="qa-docs-api_check_results-json"></a>
<!-- file: QA  docs/api_check_results.json -->
## `QA  docs/api_check_results.json`

Đầu ra đã lưu của `api_checks.py`.

- **File:** [QA  docs/api_check_results.json](../../../QA%20%20docs/api_check_results.json)

<a id="qa-docs-bench_results-json"></a>
<!-- file: QA  docs/bench_results.json -->
## `QA  docs/bench_results.json`

Đầu ra đã lưu của benchmark.

- **File:** [QA  docs/bench_results.json](../../../QA%20%20docs/bench_results.json)

<a id="qa-docs-kb_quality_results-json"></a>
<!-- file: QA  docs/kb_quality_results.json -->
## `QA  docs/kb_quality_results.json`

Đầu ra đã lưu của `kb_quality.py`.

- **File:** [QA  docs/kb_quality_results.json](../../../QA%20%20docs/kb_quality_results.json)

<a id="qa-docs-kb_sample_for_review-csv"></a>
<!-- file: QA  docs/kb_sample_for_review.csv -->
## `QA  docs/kb_sample_for_review.csv`

Mẫu ngẫu nhiên có seed để người chấm đối chiếu trang nguồn.

- **File:** [QA  docs/kb_sample_for_review.csv](../../../QA%20%20docs/kb_sample_for_review.csv)

<a id="qa-docs-last_run-nlu_llm_runs-json"></a>
<!-- file: QA  docs/last_run/nlu_llm_runs.json -->
## `QA  docs/last_run/nlu_llm_runs.json`

Kết quả đo NLU với model thật đã lưu.

- **File:** [QA  docs/last_run/nlu_llm_runs.json](../../../QA%20%20docs/last_run/nlu_llm_runs.json)

<a id="qa-docs-proof-of-test-and-bugs-rag-png"></a>
<!-- file: QA  docs/proof of test and bugs/RAG.png -->
## `QA  docs/proof of test and bugs/RAG.png`

Ảnh minh chứng kiểm RAG.

- **File:** [QA  docs/proof of test and bugs/RAG.png](../../../QA%20%20docs/proof%20of%20test%20and%20bugs/RAG.png)

<a id="qa-docs-proof-of-test-and-bugs-data-quality-png"></a>
<!-- file: QA  docs/proof of test and bugs/data quality.png -->
## `QA  docs/proof of test and bugs/data quality.png`

Ảnh minh chứng đo chất lượng dữ liệu.

- **File:** [QA  docs/proof of test and bugs/data quality.png](../../../QA%20%20docs/proof%20of%20test%20and%20bugs/data%20quality.png)

<a id="qa-docs-proof-of-test-and-bugs-deadline-ph-u1ea3i-l-xe0-v-xe0ng-nh-u01b0ng-l-u01b0u-d-u1ea1ng-task-t-xedm-png"></a>
<!-- file: QA  docs/proof of test and bugs/deadline phải là vàng nhưng lưu dạng task tím.png -->
## `QA  docs/proof of test and bugs/deadline phải là vàng nhưng lưu dạng task tím.png`

Ảnh bug: deadline hiển thị sai loại.

- **File:** [QA  docs/proof of test and bugs/deadline phải là vàng nhưng lưu dạng task tím.png](../../../QA%20%20docs/proof%20of%20test%20and%20bugs/deadline%20ph%E1%BA%A3i%20l%C3%A0%20v%C3%A0ng%20nh%C6%B0ng%20l%C6%B0u%20d%E1%BA%A1ng%20task%20t%C3%ADm.png)

<a id="qa-docs-proof-of-test-and-bugs-d-u0111-u1ec3-sau-1h-test-prompt-l-u1ea1i-th-xec-ai-b-u1eadn-v-xe0-kh-xf4ng-u0111-u1ecdc-u0111-u01b0-u1ee3c-event-n-u1eefa-png"></a>
<!-- file: QA  docs/proof of test and bugs/dđể sau 1h test prompt lại thì AI bận và không đọc được event nữa.png -->
## `QA  docs/proof of test and bugs/dđể sau 1h test prompt lại thì AI bận và không đọc được event nữa.png`

Ảnh bug: sau một thời gian AI báo bận và không đọc được event.

- **File:** [QA  docs/proof of test and bugs/dđể sau 1h test prompt lại thì AI bận và không đọc được event nữa.png](../../../QA%20%20docs/proof%20of%20test%20and%20bugs/d%C4%91%E1%BB%83%20sau%201h%20test%20prompt%20l%E1%BA%A1i%20th%C3%AC%20AI%20b%E1%BA%ADn%20v%C3%A0%20kh%C3%B4ng%20%C4%91%E1%BB%8Dc%20%C4%91%C6%B0%E1%BB%A3c%20event%20n%E1%BB%AFa.png)

<a id="qa-docs-proof-of-test-and-bugs-encrypt-png"></a>
<!-- file: QA  docs/proof of test and bugs/encrypt.png -->
## `QA  docs/proof of test and bugs/encrypt.png`

Ảnh minh chứng mã hóa.

- **File:** [QA  docs/proof of test and bugs/encrypt.png](../../../QA%20%20docs/proof%20of%20test%20and%20bugs/encrypt.png)

<a id="qa-docs-proof-of-test-and-bugs-giao-di-u1ec7n-chat-tho-u1ea3-u0111i-u1ec1u-ki-u1ec7n-png"></a>
<!-- file: QA  docs/proof of test and bugs/giao diện chat thoả điều kiện.png -->
## `QA  docs/proof of test and bugs/giao diện chat thoả điều kiện.png`

Ảnh giao diện chat đạt yêu cầu.

- **File:** [QA  docs/proof of test and bugs/giao diện chat thoả điều kiện.png](../../../QA%20%20docs/proof%20of%20test%20and%20bugs/giao%20di%E1%BB%87n%20chat%20tho%E1%BA%A3%20%C4%91i%E1%BB%81u%20ki%E1%BB%87n.png)

<a id="qa-docs-proof-of-test-and-bugs-giao-di-u1ec7n-c-xf3-u0111-u1ecba-ch-u1ec9-server-xo-xe1-khi-deploy-png"></a>
<!-- file: QA  docs/proof of test and bugs/giao diện có địa chỉ server (xoá khi deploy).png -->
## `QA  docs/proof of test and bugs/giao diện có địa chỉ server (xoá khi deploy).png`

Ảnh giao diện hiện địa chỉ server (cần ẩn khi phát hành).

- **File:** [QA  docs/proof of test and bugs/giao diện có địa chỉ server (xoá khi deploy).png](../../../QA%20%20docs/proof%20of%20test%20and%20bugs/giao%20di%E1%BB%87n%20c%C3%B3%20%C4%91%E1%BB%8Ba%20ch%E1%BB%89%20server%20%28xo%C3%A1%20khi%20deploy%29.png)

<a id="qa-docs-proof-of-test-and-bugs-kh-xf4ng-upload-u0111-u01b0-u1ee3c-file-png-png"></a>
<!-- file: QA  docs/proof of test and bugs/không upload được file png.png -->
## `QA  docs/proof of test and bugs/không upload được file png.png`

Ảnh bug upload PNG.

- **File:** [QA  docs/proof of test and bugs/không upload được file png.png](../../../QA%20%20docs/proof%20of%20test%20and%20bugs/kh%C3%B4ng%20upload%20%C4%91%C6%B0%E1%BB%A3c%20file%20png.png)

<a id="qa-docs-proof-of-test-and-bugs-l-u1ed7i-connect-server-th-u01b0-u1eddng-xuy-xean-png"></a>
<!-- file: QA  docs/proof of test and bugs/lỗi connect server (thường xuyên).png -->
## `QA  docs/proof of test and bugs/lỗi connect server (thường xuyên).png`

Ảnh lỗi kết nối server.

- **File:** [QA  docs/proof of test and bugs/lỗi connect server (thường xuyên).png](../../../QA%20%20docs/proof%20of%20test%20and%20bugs/l%E1%BB%97i%20connect%20server%20%28th%C6%B0%E1%BB%9Dng%20xuy%C3%AAn%29.png)

<a id="qa-docs-proof-of-test-and-bugs-parser-png"></a>
<!-- file: QA  docs/proof of test and bugs/parser.png -->
## `QA  docs/proof of test and bugs/parser.png`

Ảnh minh chứng parser.

- **File:** [QA  docs/proof of test and bugs/parser.png](../../../QA%20%20docs/proof%20of%20test%20and%20bugs/parser.png)

<a id="qa-docs-proof-of-test-and-bugs-split_task-png"></a>
<!-- file: QA  docs/proof of test and bugs/split_task .png -->
## `QA  docs/proof of test and bugs/split_task .png`

Ảnh minh chứng chia nhỏ task.

- **File:** [QA  docs/proof of test and bugs/split_task .png](../../../QA%20%20docs/proof%20of%20test%20and%20bugs/split_task%20.png)

<a id="qa-docs-proof-of-test-and-bugs-v-u1eabn-check-u0111-u01b0-u1ee3c-conflict-khi-ai-b-u1eadn-png"></a>
<!-- file: QA  docs/proof of test and bugs/vẫn check được conflict khi AI bận.png -->
## `QA  docs/proof of test and bugs/vẫn check được conflict khi AI bận.png`

Ảnh: kiểm trùng lịch vẫn hoạt động khi AI bận.

- **File:** [QA  docs/proof of test and bugs/vẫn check được conflict khi AI bận.png](../../../QA%20%20docs/proof%20of%20test%20and%20bugs/v%E1%BA%ABn%20check%20%C4%91%C6%B0%E1%BB%A3c%20conflict%20khi%20AI%20b%E1%BA%ADn.png)

<a id="qa-docs-proof-of-test-and-bugs-u0110-u1ed9-ch-xednh-x-xe1c-b-u1ed9-ph-xe2n-t-xedch-c-xe2u-l-u1ec7nh-png"></a>
<!-- file: QA  docs/proof of test and bugs/Độ chính xác bộ phân tích câu lệnh.png -->
## `QA  docs/proof of test and bugs/Độ chính xác bộ phân tích câu lệnh.png`

Ảnh số đo độ chính xác NLU.

- **File:** [QA  docs/proof of test and bugs/Độ chính xác bộ phân tích câu lệnh.png](../../../QA%20%20docs/proof%20of%20test%20and%20bugs/%C4%90%E1%BB%99%20ch%C3%ADnh%20x%C3%A1c%20b%E1%BB%99%20ph%C3%A2n%20t%C3%ADch%20c%C3%A2u%20l%E1%BB%87nh.png)

<a id="qa-docs-proof-of-test-and-bugs-u0111-u1ed9-tr-u1ec5-png"></a>
<!-- file: QA  docs/proof of test and bugs/độ trễ.png -->
## `QA  docs/proof of test and bugs/độ trễ.png`

Ảnh số đo độ trễ.

- **File:** [QA  docs/proof of test and bugs/độ trễ.png](../../../QA%20%20docs/proof%20of%20test%20and%20bugs/%C4%91%E1%BB%99%20tr%E1%BB%85.png)

<a id="qa-docs-real_user_prompts-jsonl"></a>
<!-- file: QA  docs/real_user_prompts.jsonl -->
## `QA  docs/real_user_prompts.jsonl`

Câu thật từ người thử (dữ liệu đánh giá).

- **File:** [QA  docs/real_user_prompts.jsonl](../../../QA%20%20docs/real_user_prompts.jsonl)

<a id="qa-docs-requirements-qa-txt"></a>
<!-- file: QA  docs/requirements-qa.txt -->
## `QA  docs/requirements-qa.txt`

Công cụ QA: pytest, pytest-cov, pyflakes, ruff, mypy, bandit, radon, sqlglot, beautifulsoup4.

- **File:** [QA  docs/requirements-qa.txt](../../../QA%20%20docs/requirements-qa.txt)

<a id="qa-docs-run_qa-ps1"></a>
<!-- file: QA  docs/run_qa.ps1 -->
## `QA  docs/run_qa.ps1`

**Vai trò.** Một lệnh chạy mọi bộ test, mỗi bộ một tiến trình (vì hai `conftest.py` và test Kivy có thể làm sập process), đánh giá NLU luật, tùy chọn coverage/lint/benchmark, log vào `last_run\`. **Chạy:** `.\"QA  docs"\run_qa.ps1 -Coverage -Lint`. **Cần học:** tham số PowerShell, exit code. Hàm PowerShell: `Test-Import`, `Add-Result`, `Run-Pytest` (không nằm trong phạm vi kiểm `ast`).

- **File:** [QA  docs/run_qa.ps1](../../../QA%20%20docs/run_qa.ps1)

<a id="qa-docs-slo_1user_exceptions-csv"></a>
<!-- file: QA  docs/slo_1user_exceptions.csv -->
## `QA  docs/slo_1user_exceptions.csv`

Đầu ra Locust: ngoại lệ, kịch bản 1 người dùng.

- **File:** [QA  docs/slo_1user_exceptions.csv](../../../QA%20%20docs/slo_1user_exceptions.csv)

<a id="qa-docs-slo_1user_failures-csv"></a>
<!-- file: QA  docs/slo_1user_failures.csv -->
## `QA  docs/slo_1user_failures.csv`

Đầu ra Locust: request lỗi, 1 người dùng.

- **File:** [QA  docs/slo_1user_failures.csv](../../../QA%20%20docs/slo_1user_failures.csv)

<a id="qa-docs-slo_1user_stats-csv"></a>
<!-- file: QA  docs/slo_1user_stats.csv -->
## `QA  docs/slo_1user_stats.csv`

Đầu ra Locust: thống kê độ trễ/RPS, 1 người dùng.

- **File:** [QA  docs/slo_1user_stats.csv](../../../QA%20%20docs/slo_1user_stats.csv)

<a id="qa-docs-slo_1user_stats_history-csv"></a>
<!-- file: QA  docs/slo_1user_stats_history.csv -->
## `QA  docs/slo_1user_stats_history.csv`

Đầu ra Locust: chuỗi thời gian, 1 người dùng.

- **File:** [QA  docs/slo_1user_stats_history.csv](../../../QA%20%20docs/slo_1user_stats_history.csv)

<a id="qa-docs-slo_sim_exceptions-csv"></a>
<!-- file: QA  docs/slo_sim_exceptions.csv -->
## `QA  docs/slo_sim_exceptions.csv`

Đầu ra Locust: ngoại lệ, kịch bản mô phỏng.

- **File:** [QA  docs/slo_sim_exceptions.csv](../../../QA%20%20docs/slo_sim_exceptions.csv)

<a id="qa-docs-slo_sim_failures-csv"></a>
<!-- file: QA  docs/slo_sim_failures.csv -->
## `QA  docs/slo_sim_failures.csv`

Đầu ra Locust: request lỗi, mô phỏng.

- **File:** [QA  docs/slo_sim_failures.csv](../../../QA%20%20docs/slo_sim_failures.csv)

<a id="qa-docs-slo_sim_stats-csv"></a>
<!-- file: QA  docs/slo_sim_stats.csv -->
## `QA  docs/slo_sim_stats.csv`

Đầu ra Locust: thống kê, mô phỏng.

- **File:** [QA  docs/slo_sim_stats.csv](../../../QA%20%20docs/slo_sim_stats.csv)

<a id="qa-docs-slo_sim_stats_history-csv"></a>
<!-- file: QA  docs/slo_sim_stats_history.csv -->
## `QA  docs/slo_sim_stats_history.csv`

Đầu ra Locust: chuỗi thời gian, mô phỏng.

- **File:** [QA  docs/slo_sim_stats_history.csv](../../../QA%20%20docs/slo_sim_stats_history.csv)

<a id="requirements-enduser-txt"></a>
<!-- file: requirements-endUser.txt -->
## `requirements-endUser.txt`

Chỉ UI: Kivy 2.3.1, KivyMD 2.0.0 và các gói đi kèm, `requests`, `plyer`, `pywin32`. Kivy trên Windows có wheel tới cp313.

- **File:** [requirements-endUser.txt](../../../requirements-endUser.txt)

<a id="requirements-fullstack-txt"></a>
<!-- file: requirements-fullStack.txt -->
## `requirements-fullStack.txt`

Bộ cài cho developer: backend, `-r requirements-endUser.txt`, pytest, beautifulsoup4. Python 3.12 hoặc 3.13. vLLM cài riêng trên Linux/WSL2 có GPU. Test PH06 kiểm import của BE có trong file này.

- **File:** [requirements-fullStack.txt](../../../requirements-fullStack.txt)

<a id="sourcecode-be-dockerignore"></a>
<!-- file: sourceCode/BE/.dockerignore -->
## `sourceCode/BE/.dockerignore`

Loại `.venv`, cache, `.env`, `logs/`, `tests/`, `data/rag/` khỏi build context để không nướng bí mật hay index cá nhân vào image. `data/academic_profiles` vẫn được copy.

- **File:** [sourceCode/BE/.dockerignore](../../../sourceCode/BE/.dockerignore)

<a id="sourcecode-be-dockerfile"></a>
<!-- file: sourceCode/BE/Dockerfile -->
## `sourceCode/BE/Dockerfile`

Image production của backend: `python:3.12-slim`, cài Tesseract + `vie`/`eng`, cài `requirements-backend.txt`, copy mã, `uvicorn main:app` cổng 8080. **Cần học:** layer cache (copy requirements trước), image slim, quyền (container chạy root vì không đặt `USER`). **Test:** PH07, PH08.

- **File:** [sourceCode/BE/Dockerfile](../../../sourceCode/BE/Dockerfile)

<a id="sourcecode-be-requirements-backend-txt"></a>
<!-- file: sourceCode/BE/requirements-backend.txt -->
## `sourceCode/BE/requirements-backend.txt`

Phụ thuộc runtime của backend (khoảng phiên bản). **Cần học:** semantic versioning, ghim phiên bản, vì sao `cryptography` cần cho MySQL 8 và Fernet.

- **File:** [sourceCode/BE/requirements-backend.txt](../../../sourceCode/BE/requirements-backend.txt)

<a id="sourcecode-fe-android_res-xml-network_security_config-xml"></a>
<!-- file: sourceCode/FE/android_res/xml/network_security_config.xml -->
## `sourceCode/FE/android_res/xml/network_security_config.xml`

Cho phép HTTP cleartext cho mọi domain để thử qua LAN/emulator. Khi phát hành nên dùng HTTPS và tắt cleartext hoặc chỉ mở theo `domain-config`. **Lưu ý:** spec dùng `android.add_resources`; chưa kiểm trong APK rằng manifest thực sự tham chiếu `networkSecurityConfig`.

- **File:** [sourceCode/FE/android_res/xml/network_security_config.xml](../../../sourceCode/FE/android_res/xml/network_security_config.xml)

<a id="sourcecode-fe-buildozer-spec"></a>
<!-- file: sourceCode/FE/buildozer.spec -->
## `sourceCode/FE/buildozer.spec`

**Vai trò.** Cấu hình đóng gói APK: package `org.team04.universityassistant`, `source.include_exts = py,png,jpg,jpeg,kv,atlas,json,xml`, requirements ghim, API 34/min 26, NDK 27b, `arm64-v8a,armeabi-v7a`, quyền, foreground service `service/main.py`, `network_security_config.xml`.

**Cảnh báo bảo mật:** vì `json` nằm trong `include_exts` và `source.dir = .`, build trực tiếp từ thư mục đang dùng sẽ đóng gói `auth_session.json` và `chat_history_db.json` vào APK. Build từ bản clone sạch.

**Đã kiểm:** các comment tiếng Việt ở phần đầu file đang bị lỗi mã hóa (mojibake); các dòng cấu hình đọc được. **Chưa thử:** APK trên máy thật.

**Cần học:** Buildozer, python-for-android, Android SDK/NDK, ABI, permission.

- **File:** [sourceCode/FE/buildozer.spec](../../../sourceCode/FE/buildozer.spec)
