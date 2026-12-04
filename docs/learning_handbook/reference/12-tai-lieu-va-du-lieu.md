# Tài liệu và dữ liệu đi kèm repo

[Về mục lục](../README.md) · [Bảng đối chiếu](../90-doi-chieu.md)

> Phần ghi **(tự động dò)** do script sinh từ mã bằng `ast`; phần còn lại viết tay sau khi đọc mã. Sinh lại: `python docs/learning_handbook/tools/build.py`.

## Mục lục trang

- [`AGENTS.md`](#agents-md)
- [`README.md`](#readme-md)
- [`database/README.md`](#database-readme-md)
- [`database/user_data/.gitignore`](#database-user_data-gitignore)
- [`database/user_data/README.md`](#database-user_data-readme-md)
- [`database/user_data/samples/timetable_sample.csv`](#database-user_data-samples-timetable_sample-csv)
- [`docs/ACADEMIC_QNA_SEARCH_MATRIX.md`](#docs-academic_qna_search_matrix-md)
- [`docs/BE_feedback/Harry_audit_fixes_for_Lam.txt`](#docs-be_feedback-harry_audit_fixes_for_lam-txt)
- [`docs/Database_and_AI_Host_Code_Guide.docx`](#docs-database_and_ai_host_code_guide-docx)
- [`docs/Problem_analysis.pdf`](#docs-problem_analysis-pdf)
- [`docs/README.md`](#docs-readme-md)
- [`docs/RUN_AND_HEALTH_CHECK.md`](#docs-run_and_health_check-md)
- [`docs/SLO_team04.pdf`](#docs-slo_team04-pdf)
- [`docs/Subagent_Test_Generation_Prompt.md`](#docs-subagent_test_generation_prompt-md)
- [`docs/Tester_Code_Guide.docx`](#docs-tester_code_guide-docx)
- [`docs/UI_design_and_BE_integration.md`](#docs-ui_design_and_be_integration-md)
- [`docs/architecture.md`](#docs-architecture-md)
- [`docs/duties.pdf`](#docs-duties-pdf)
- [`sourceCode/BE/AGENTS.md`](#sourcecode-be-agents-md)
- [`sourceCode/BE/BE_team_task_description.md`](#sourcecode-be-be_team_task_description-md)
- [`sourceCode/BE/README.md`](#sourcecode-be-readme-md)
- [`sourceCode/BE/assets/schedule_query.puml`](#sourcecode-be-assets-schedule_query-puml)
- [`sourceCode/BE/assets/schedule_query.svg`](#sourcecode-be-assets-schedule_query-svg)
- [`sourceCode/BE/assets/scheduling_with_AI.puml`](#sourcecode-be-assets-scheduling_with_ai-puml)
- [`sourceCode/BE/assets/scheduling_with_AI.svg`](#sourcecode-be-assets-scheduling_with_ai-svg)
- [`sourceCode/BE/bench_results.json`](#sourcecode-be-bench_results-json)
- [`sourceCode/BE/feature_information_searching.md`](#sourcecode-be-feature_information_searching-md)
- [`sourceCode/BE/feature_scheduling_with_ai.md`](#sourcecode-be-feature_scheduling_with_ai-md)
- [`sourceCode/BE/feature_techniques_and_rag_guide.md`](#sourcecode-be-feature_techniques_and_rag_guide-md)
- [`sourceCode/BE/test_prompts_scheduling_with_ai.md`](#sourcecode-be-test_prompts_scheduling_with_ai-md)
- [`sourceCode/BE/test_scenarios_stage0.md`](#sourcecode-be-test_scenarios_stage0-md)
- [`sourceCode/BE/test_scenarios_stage1.md`](#sourcecode-be-test_scenarios_stage1-md)
- [`sourceCode/FE/README.md`](#sourcecode-fe-readme-md)
- [`sourceCode/FE/assets/icon.ico`](#sourcecode-fe-assets-icon-ico)
- [`sourceCode/FE/assets/icon.png`](#sourcecode-fe-assets-icon-png)
- [`sourceCode/FE/assets/logo.png`](#sourcecode-fe-assets-logo-png)
- [`sourceCode/README.md`](#sourcecode-readme-md)
- [`database/UniInfo/README.md`](#database-uniinfo-readme-md)
- [`database/UniInfo/index.json`](#database-uniinfo-index-json)
- [`database/UniInfo/structured/achievements.json`](#database-uniinfo-structured-achievements-json)
- [`database/UniInfo/structured/departments.json`](#database-uniinfo-structured-departments-json)
- [`database/UniInfo/structured/faculties.json`](#database-uniinfo-structured-faculties-json)
- [`database/UniInfo/structured/lecturers.json`](#database-uniinfo-structured-lecturers-json)
- [`database/UniInfo/structured/programs.json`](#database-uniinfo-structured-programs-json)
- [Trang đã crawl trong `database/UniInfo`](#uniinfo)

<a id="agents-md"></a>
<!-- file: AGENTS.md -->
## `AGENTS.md`

Hợp đồng kiến trúc bắt buộc (file khóa, anti-IDOR, mô hình lịch, state machine proposal, parser, múi giờ, soft delete, fallback AI, PIC, guardrail). Fresher đọc trước khi sửa bất kỳ gì.

- **File:** [AGENTS.md](../../../AGENTS.md)

<a id="readme-md"></a>
<!-- file: README.md -->
## `README.md`

README gốc: đội, kiến trúc, bắt đầu nhanh cho người dùng và host, OAuth, cấu hình, xử lý sự cố. Nên đọc trước handbook.

- **File:** [README.md](../../../README.md)

<a id="database-readme-md"></a>
<!-- file: database/README.md -->
## `database/README.md`

Giải thích thư mục dữ liệu ngoài `sourceCode`.

- **File:** [database/README.md](../../../database/README.md)

<a id="database-user_data-gitignore"></a>
<!-- file: database/user_data/.gitignore -->
## `database/user_data/.gitignore`

Chặn mọi thứ trừ README và mẫu giả.

- **File:** [database/user_data/.gitignore](../../../database/user_data/.gitignore)

<a id="database-user_data-readme-md"></a>
<!-- file: database/user_data/README.md -->
## `database/user_data/README.md`

Quy định không commit dữ liệu người dùng thật.

- **File:** [database/user_data/README.md](../../../database/user_data/README.md)

<a id="database-user_data-samples-timetable_sample-csv"></a>
<!-- file: database/user_data/samples/timetable_sample.csv -->
## `database/user_data/samples/timetable_sample.csv`

Mẫu thời khóa biểu 9 cột dữ liệu giả.

- **File:** [database/user_data/samples/timetable_sample.csv](../../../database/user_data/samples/timetable_sample.csv)

<a id="docs-academic_qna_search_matrix-md"></a>
<!-- file: docs/ACADEMIC_QNA_SEARCH_MATRIX.md -->
## `docs/ACADEMIC_QNA_SEARCH_MATRIX.md`

Ma trận câu hỏi học vụ để kiểm tìm kiếm/RAG.

- **File:** [docs/ACADEMIC_QNA_SEARCH_MATRIX.md](../../../docs/ACADEMIC_QNA_SEARCH_MATRIX.md)

<a id="docs-be_feedback-harry_audit_fixes_for_lam-txt"></a>
<!-- file: docs/BE_feedback/Harry_audit_fixes_for_Lam.txt -->
## `docs/BE_feedback/Harry_audit_fixes_for_Lam.txt`

Ghi chú audit và đề xuất sửa gửi PIC.

- **File:** [docs/BE_feedback/Harry_audit_fixes_for_Lam.txt](../../../docs/BE_feedback/Harry_audit_fixes_for_Lam.txt)

<a id="docs-database_and_ai_host_code_guide-docx"></a>
<!-- file: docs/Database_and_AI_Host_Code_Guide.docx -->
## `docs/Database_and_AI_Host_Code_Guide.docx`

Tài liệu Word hướng dẫn mã Database và AI host (file nhị phân; handbook không trích nội dung).

- **File:** [docs/Database_and_AI_Host_Code_Guide.docx](../../../docs/Database_and_AI_Host_Code_Guide.docx)

<a id="docs-problem_analysis-pdf"></a>
<!-- file: docs/Problem_analysis.pdf -->
## `docs/Problem_analysis.pdf`

Phân tích bài toán (nhị phân; không trích).

- **File:** [docs/Problem_analysis.pdf](../../../docs/Problem_analysis.pdf)

<a id="docs-readme-md"></a>
<!-- file: docs/README.md -->
## `docs/README.md`

Mục lục thư mục `docs`. **Lưu ý:** nhắc "guides 1-6"; các file `docs/Guide_*.md` hiện chỉ có ở máy cục bộ (bị loại bởi `.git/info/exclude`), bản clone mới sẽ không có.

- **File:** [docs/README.md](../../../docs/README.md)

<a id="docs-run_and_health_check-md"></a>
<!-- file: docs/RUN_AND_HEALTH_CHECK.md -->
## `docs/RUN_AND_HEALTH_CHECK.md`

Cách chạy và kiểm tra sức khỏe từng thành phần.

- **File:** [docs/RUN_AND_HEALTH_CHECK.md](../../../docs/RUN_AND_HEALTH_CHECK.md)

<a id="docs-slo_team04-pdf"></a>
<!-- file: docs/SLO_team04.pdf -->
## `docs/SLO_team04.pdf`

Tài liệu SLO của nhóm (nhị phân; không trích).

- **File:** [docs/SLO_team04.pdf](../../../docs/SLO_team04.pdf)

<a id="docs-subagent_test_generation_prompt-md"></a>
<!-- file: docs/Subagent_Test_Generation_Prompt.md -->
## `docs/Subagent_Test_Generation_Prompt.md`

Prompt dùng để sinh test bằng tác tử AI.

- **File:** [docs/Subagent_Test_Generation_Prompt.md](../../../docs/Subagent_Test_Generation_Prompt.md)

<a id="docs-tester_code_guide-docx"></a>
<!-- file: docs/Tester_Code_Guide.docx -->
## `docs/Tester_Code_Guide.docx`

Tài liệu Word cho tester (nhị phân; không trích).

- **File:** [docs/Tester_Code_Guide.docx](../../../docs/Tester_Code_Guide.docx)

<a id="docs-ui_design_and_be_integration-md"></a>
<!-- file: docs/UI_design_and_BE_integration.md -->
## `docs/UI_design_and_BE_integration.md`

Thiết kế UI và hợp đồng tích hợp FE-BE.

- **File:** [docs/UI_design_and_BE_integration.md](../../../docs/UI_design_and_BE_integration.md)

<a id="docs-architecture-md"></a>
<!-- file: docs/architecture.md -->
## `docs/architecture.md`

Mô tả kiến trúc hệ thống.

- **File:** [docs/architecture.md](../../../docs/architecture.md)

<a id="docs-duties-pdf"></a>
<!-- file: docs/duties.pdf -->
## `docs/duties.pdf`

Phân công nhiệm vụ (nhị phân; không trích).

- **File:** [docs/duties.pdf](../../../docs/duties.pdf)

<a id="sourcecode-be-agents-md"></a>
<!-- file: sourceCode/BE/AGENTS.md -->
## `sourceCode/BE/AGENTS.md`

Bản luật tương tự đặt trong thư mục backend.

- **File:** [sourceCode/BE/AGENTS.md](../../../sourceCode/BE/AGENTS.md)

<a id="sourcecode-be-be_team_task_description-md"></a>
<!-- file: sourceCode/BE/BE_team_task_description.md -->
## `sourceCode/BE/BE_team_task_description.md`

Bảng phân công Phase 1/2 và logic nền tảng. Xem lưu ý về file requirements ở mục README backend.

- **File:** [sourceCode/BE/BE_team_task_description.md](../../../sourceCode/BE/BE_team_task_description.md)

<a id="sourcecode-be-readme-md"></a>
<!-- file: sourceCode/BE/README.md -->
## `sourceCode/BE/README.md`

Tài liệu trung tâm của nhóm backend: cài đặt, cấu trúc, phân công PIC, API. **Lưu ý:** `BE_team_task_description.md` có lệnh `pip install -r ../../requirements.txt` nhưng gốc repo chỉ có `requirements-fullStack.txt` và `requirements-endUser.txt`.

- **File:** [sourceCode/BE/README.md](../../../sourceCode/BE/README.md)

<a id="sourcecode-be-assets-schedule_query-puml"></a>
<!-- file: sourceCode/BE/assets/schedule_query.puml -->
## `sourceCode/BE/assets/schedule_query.puml`

Nguồn PlantUML sơ đồ luồng tra cứu. Render bằng PlantUML.

- **File:** [sourceCode/BE/assets/schedule_query.puml](../../../sourceCode/BE/assets/schedule_query.puml)

<a id="sourcecode-be-assets-schedule_query-svg"></a>
<!-- file: sourceCode/BE/assets/schedule_query.svg -->
## `sourceCode/BE/assets/schedule_query.svg`

Ảnh sơ đồ xuất từ file `.puml` tương ứng.

- **File:** [sourceCode/BE/assets/schedule_query.svg](../../../sourceCode/BE/assets/schedule_query.svg)

<a id="sourcecode-be-assets-scheduling_with_ai-puml"></a>
<!-- file: sourceCode/BE/assets/scheduling_with_AI.puml -->
## `sourceCode/BE/assets/scheduling_with_AI.puml`

Nguồn PlantUML sơ đồ xếp lịch với AI.

- **File:** [sourceCode/BE/assets/scheduling_with_AI.puml](../../../sourceCode/BE/assets/scheduling_with_AI.puml)

<a id="sourcecode-be-assets-scheduling_with_ai-svg"></a>
<!-- file: sourceCode/BE/assets/scheduling_with_AI.svg -->
## `sourceCode/BE/assets/scheduling_with_AI.svg`

Ảnh sơ đồ xuất từ `.puml`.

- **File:** [sourceCode/BE/assets/scheduling_with_AI.svg](../../../sourceCode/BE/assets/scheduling_with_AI.svg)

<a id="sourcecode-be-bench_results-json"></a>
<!-- file: sourceCode/BE/bench_results.json -->
## `sourceCode/BE/bench_results.json`

Kết quả benchmark đã lưu (đầu ra của `bench_pure.py`). Số đo phụ thuộc máy.

- **File:** [sourceCode/BE/bench_results.json](../../../sourceCode/BE/bench_results.json)

<a id="sourcecode-be-feature_information_searching-md"></a>
<!-- file: sourceCode/BE/feature_information_searching.md -->
## `sourceCode/BE/feature_information_searching.md`

Đặc tả tính năng tìm kiếm (SQL + vector 2 tầng, RAG học vụ).

- **File:** [sourceCode/BE/feature_information_searching.md](../../../sourceCode/BE/feature_information_searching.md)

<a id="sourcecode-be-feature_scheduling_with_ai-md"></a>
<!-- file: sourceCode/BE/feature_scheduling_with_ai.md -->
## `sourceCode/BE/feature_scheduling_with_ai.md`

Đặc tả tính năng xếp lịch với AI (NLU, bộ nhớ từ chối, sort-and-sweep).

- **File:** [sourceCode/BE/feature_scheduling_with_ai.md](../../../sourceCode/BE/feature_scheduling_with_ai.md)

<a id="sourcecode-be-feature_techniques_and_rag_guide-md"></a>
<!-- file: sourceCode/BE/feature_techniques_and_rag_guide.md -->
## `sourceCode/BE/feature_techniques_and_rag_guide.md`

Cẩm nang regex, vector, RAG và chẩn đoán.

- **File:** [sourceCode/BE/feature_techniques_and_rag_guide.md](../../../sourceCode/BE/feature_techniques_and_rag_guide.md)

<a id="sourcecode-be-test_prompts_scheduling_with_ai-md"></a>
<!-- file: sourceCode/BE/test_prompts_scheduling_with_ai.md -->
## `sourceCode/BE/test_prompts_scheduling_with_ai.md`

Bộ câu thử thủ công cho tính năng xếp lịch.

- **File:** [sourceCode/BE/test_prompts_scheduling_with_ai.md](../../../sourceCode/BE/test_prompts_scheduling_with_ai.md)

<a id="sourcecode-be-test_scenarios_stage0-md"></a>
<!-- file: sourceCode/BE/test_scenarios_stage0.md -->
## `sourceCode/BE/test_scenarios_stage0.md`

Kịch bản kiểm thử thủ công giai đoạn 0.

- **File:** [sourceCode/BE/test_scenarios_stage0.md](../../../sourceCode/BE/test_scenarios_stage0.md)

<a id="sourcecode-be-test_scenarios_stage1-md"></a>
<!-- file: sourceCode/BE/test_scenarios_stage1.md -->
## `sourceCode/BE/test_scenarios_stage1.md`

Kịch bản kiểm thử thủ công giai đoạn 1.

- **File:** [sourceCode/BE/test_scenarios_stage1.md](../../../sourceCode/BE/test_scenarios_stage1.md)

<a id="sourcecode-fe-readme-md"></a>
<!-- file: sourceCode/FE/README.md -->
## `sourceCode/FE/README.md`

Cách chạy app, cấu hình địa chỉ server, bảng file, giới hạn đã biết (APK và nhắc lịch chưa thử máy thật; service không tự khởi động sau reboot).

- **File:** [sourceCode/FE/README.md](../../../sourceCode/FE/README.md)

<a id="sourcecode-fe-assets-icon-ico"></a>
<!-- file: sourceCode/FE/assets/icon.ico -->
## `sourceCode/FE/assets/icon.ico`

Icon Windows (dùng khi đóng gói `.exe`; build chưa được thử).

- **File:** [sourceCode/FE/assets/icon.ico](../../../sourceCode/FE/assets/icon.ico)

<a id="sourcecode-fe-assets-icon-png"></a>
<!-- file: sourceCode/FE/assets/icon.png -->
## `sourceCode/FE/assets/icon.png`

Icon Android/app (`buildozer.spec`).

- **File:** [sourceCode/FE/assets/icon.png](../../../sourceCode/FE/assets/icon.png)

<a id="sourcecode-fe-assets-logo-png"></a>
<!-- file: sourceCode/FE/assets/logo.png -->
## `sourceCode/FE/assets/logo.png`

Logo màn đăng nhập (`auth_screen.py`).

- **File:** [sourceCode/FE/assets/logo.png](../../../sourceCode/FE/assets/logo.png)

<a id="sourcecode-readme-md"></a>
<!-- file: sourceCode/README.md -->
## `sourceCode/README.md`

Giới thiệu cấu trúc `sourceCode/`.

- **File:** [sourceCode/README.md](../../../sourceCode/README.md)

<a id="database-uniinfo-readme-md"></a>
<!-- file: database/UniInfo/README.md -->
## `database/UniInfo/README.md`

Mô tả dữ liệu công khai đã thu thập.

- **File:** [database/UniInfo/README.md](../../../database/UniInfo/README.md)

<a id="database-uniinfo-index-json"></a>
<!-- file: database/UniInfo/index.json -->
## `database/UniInfo/index.json`

Chỉ mục trang đã crawl (site, url, title, file, fetched_at, sha256). Sinh bởi `kb_crawler.rebuild_index`; không sửa tay.

- **File:** [database/UniInfo/index.json](../../../database/UniInfo/index.json)

<a id="database-uniinfo-structured-achievements-json"></a>
<!-- file: database/UniInfo/structured/achievements.json -->
## `database/UniInfo/structured/achievements.json`

Thành tích/công bố/nhóm nghiên cứu trích bởi `kb_extract.py`, nạp bởi `kb_load.py` vào `kb_achievements`.

- **File:** [database/UniInfo/structured/achievements.json](../../../database/UniInfo/structured/achievements.json)

<a id="database-uniinfo-structured-departments-json"></a>
<!-- file: database/UniInfo/structured/departments.json -->
## `database/UniInfo/structured/departments.json`

Bộ môn, nạp vào `kb_departments`.

- **File:** [database/UniInfo/structured/departments.json](../../../database/UniInfo/structured/departments.json)

<a id="database-uniinfo-structured-faculties-json"></a>
<!-- file: database/UniInfo/structured/faculties.json -->
## `database/UniInfo/structured/faculties.json`

Mô tả khoa, cập nhật `kb_faculties`.

- **File:** [database/UniInfo/structured/faculties.json](../../../database/UniInfo/structured/faculties.json)

<a id="database-uniinfo-structured-lecturers-json"></a>
<!-- file: database/UniInfo/structured/lecturers.json -->
## `database/UniInfo/structured/lecturers.json`

Giảng viên (tên, học vị, chức vụ, bộ môn, bio, nguồn). Dữ liệu công khai nhưng vẫn là dữ liệu cá nhân.

- **File:** [database/UniInfo/structured/lecturers.json](../../../database/UniInfo/structured/lecturers.json)

<a id="database-uniinfo-structured-programs-json"></a>
<!-- file: database/UniInfo/structured/programs.json -->
## `database/UniInfo/structured/programs.json`

Chương trình đào tạo, nạp vào `kb_programs`.

- **File:** [database/UniInfo/structured/programs.json](../../../database/UniInfo/structured/programs.json)

<a id="uniinfo"></a>
## Trang đã crawl trong `database/UniInfo`

Mỗi file là một trang web công khai do `kb_crawler.py` lưu (front matter: `source_url`, `title`, `fetched_at`, `sha256`). Vai trò chung: đầu vào của `kb_extract.py` và `load_into_backend_kb.py`. Không sửa tay; crawl lại để cập nhật. Bảng dưới được dò tự động từ front matter.

| File | Tiêu đề | Nguồn |
|---|---|---|
| <!-- file: database/UniInfo/fbb/bo-mon-html-493af8.md -->[fbb/bo-mon-html-493af8.md](../../../database/UniInfo/fbb/bo-mon-html-493af8.md) | Bộ môn | https://fbb.hcmus.edu.vn/bo-mon.html |
| <!-- file: database/UniInfo/fbb/boston-biopharma-research-center-tuyen-dung-html-2f3905.md -->[fbb/boston-biopharma-research-center-tuyen-dung-html-2f3905.md](../../../database/UniInfo/fbb/boston-biopharma-research-center-tuyen-dung-html-2f3905.md) | Boston Biopharma Research Center tuyển dụng | https://fbb.hcmus.edu.vn/boston-biopharma-research-center-tuyen-dung.html |
| <!-- file: database/UniInfo/fbb/buoi-gioi-thieu-va-phong-van-voi-dai-hoc-thanh-hoa-dai-loan-html-0d9379.md -->[fbb/buoi-gioi-thieu-va-phong-van-voi-dai-hoc-thanh-hoa-dai-loan-html-0d9379.md](../../../database/UniInfo/fbb/buoi-gioi-thieu-va-phong-van-voi-dai-hoc-thanh-hoa-dai-loan-html-0d9379.md) | BUỔI GIỚI THIỆU VÀ PHỎNG VẤN VỚI ĐẠI HỌC THANH HOA, ĐÀI LOAN | https://fbb.hcmus.edu.vn/buoi-gioi-thieu-va-phong-van-voi-dai-hoc-thanh-hoa-dai-loan.html |
| <!-- file: database/UniInfo/fbb/buoi-seminar-hoc-thuat-va-gioi-thieu-dai-hoc-quoc-gia-chonnam-han-quoc-html-84728c.md -->[fbb/buoi-seminar-hoc-thuat-va-gioi-thieu-dai-hoc-quoc-gia-chonnam-han-quoc-html-84728c.md](../../../database/UniInfo/fbb/buoi-seminar-hoc-thuat-va-gioi-thieu-dai-hoc-quoc-gia-chonnam-han-quoc-html-84728c.md) | BUỔI SEMINAR HỌC THUẬT VÀ GIỚI THIỆU ĐẠI HỌC QUỐC GIA CHONNAM, HÀN QUỐC | https://fbb.hcmus.edu.vn/buoi-seminar-hoc-thuat-va-gioi-thieu-dai-hoc-quoc-gia-chonnam-han-quoc.html |
| <!-- file: database/UniInfo/fbb/call-for-applications-ms-phd-and-integrated-phd-positions-in-medical-research-ce-df03c0.md -->[fbb/call-for-applications-ms-phd-and-integrated-phd-positions-in-medical-research-ce-df03c0.md](../../../database/UniInfo/fbb/call-for-applications-ms-phd-and-integrated-phd-positions-in-medical-research-ce-df03c0.md) | [Call for Applications] MS, PhD and Integrated PhD Positions in Medical Research Center (MRC) | https://fbb.hcmus.edu.vn/-call-for-applications-ms-phd-and-integrated-phd-positions-in-medical-research-center-mrc-.html |
| <!-- file: database/UniInfo/fbb/camellia-nganiana-nguyen-phi-1790737039-html-9052f9.md -->[fbb/camellia-nganiana-nguyen-phi-1790737039-html-9052f9.md](../../../database/UniInfo/fbb/camellia-nganiana-nguyen-phi-1790737039-html-9052f9.md) | Camellia nganiana Nguyen-Phi & Luu, loài Hồng trà mới được công bố từ Việt Nam | https://fbb.hcmus.edu.vn/camellia-nganiana-nguyen-phi-1790737039.html |
| <!-- file: database/UniInfo/fbb/chuong-trinh-tuyen-dung-heineken-vietnam-nextgen-2027-supply-chain-html-c4e4e5.md -->[fbb/chuong-trinh-tuyen-dung-heineken-vietnam-nextgen-2027-supply-chain-html-c4e4e5.md](../../../database/UniInfo/fbb/chuong-trinh-tuyen-dung-heineken-vietnam-nextgen-2027-supply-chain-html-c4e4e5.md) | CHƯƠNG TRÌNH TUYỂN DỤNG HEINEKEN VIETNAM NEXTGEN 2027-SUPPLY CHAIN | https://fbb.hcmus.edu.vn/chuong-trinh-tuyen-dung-heineken-vietnam-nextgen-2027-supply-chain.html |
| <!-- file: database/UniInfo/fbb/co-hoi-nghe-nghiep-nganh-sinh-hoc-cnsh-html-efee67.md -->[fbb/co-hoi-nghe-nghiep-nganh-sinh-hoc-cnsh-html-efee67.md](../../../database/UniInfo/fbb/co-hoi-nghe-nghiep-nganh-sinh-hoc-cnsh-html-efee67.md) | Co hoi nghe nghiep nganh Sinh hoc - CNSH | https://fbb.hcmus.edu.vn/co-hoi-nghe-nghiep-nganh-sinh-hoc-cnsh.html |
| <!-- file: database/UniInfo/fbb/dao-tao-sau-dai-hoc-html-7dc0b5.md -->[fbb/dao-tao-sau-dai-hoc-html-7dc0b5.md](../../../database/UniInfo/fbb/dao-tao-sau-dai-hoc-html-7dc0b5.md) | Đào tạo sau đại học | https://fbb.hcmus.edu.vn/dao-tao-sau-dai-hoc.html |
| <!-- file: database/UniInfo/fbb/dtdh-cnsh-ctda-gioi-thieu-chung-html-e592eb.md -->[fbb/dtdh-cnsh-ctda-gioi-thieu-chung-html-e592eb.md](../../../database/UniInfo/fbb/dtdh-cnsh-ctda-gioi-thieu-chung-html-e592eb.md) | GIỚI THIỆU CHUNG | https://fbb.hcmus.edu.vn/dtdh-cnsh-ctda-gioi-thieu-chung.html |
| <!-- file: database/UniInfo/fbb/dtdh-cnsh-gioi-thieu-chung-html-cdadf4.md -->[fbb/dtdh-cnsh-gioi-thieu-chung-html-cdadf4.md](../../../database/UniInfo/fbb/dtdh-cnsh-gioi-thieu-chung-html-cdadf4.md) | GIỚI THIỆU CHUNG | https://fbb.hcmus.edu.vn/dtdh-cnsh-gioi-thieu-chung.html |
| <!-- file: database/UniInfo/fbb/dtdh-cong-nghe-sinh-hoc-html-269b31.md -->[fbb/dtdh-cong-nghe-sinh-hoc-html-269b31.md](../../../database/UniInfo/fbb/dtdh-cong-nghe-sinh-hoc-html-269b31.md) | GIỚI THIỆU CHUNG | https://fbb.hcmus.edu.vn/dtdh-cong-nghe-sinh-hoc.html |
| <!-- file: database/UniInfo/fbb/dtdh-cong-nghe-sinh-hoc-tang-cuong-tieng-anh-html-76f5ce.md -->[fbb/dtdh-cong-nghe-sinh-hoc-tang-cuong-tieng-anh-html-76f5ce.md](../../../database/UniInfo/fbb/dtdh-cong-nghe-sinh-hoc-tang-cuong-tieng-anh-html-76f5ce.md) | GIỚI THIỆU CHUNG | https://fbb.hcmus.edu.vn/dtdh-cong-nghe-sinh-hoc-tang-cuong-tieng-anh.html |
| <!-- file: database/UniInfo/fbb/dtdh-sh-ctda-gioi-thieu-chung-html-6b0aec.md -->[fbb/dtdh-sh-ctda-gioi-thieu-chung-html-6b0aec.md](../../../database/UniInfo/fbb/dtdh-sh-ctda-gioi-thieu-chung-html-6b0aec.md) | GIỚI THIỆU CHUNG | https://fbb.hcmus.edu.vn/dtdh-sh-ctda-gioi-thieu-chung.html |
| <!-- file: database/UniInfo/fbb/dtdh-sh-gioi-thieu-chung105-html-964e25.md -->[fbb/dtdh-sh-gioi-thieu-chung105-html-964e25.md](../../../database/UniInfo/fbb/dtdh-sh-gioi-thieu-chung105-html-964e25.md) | GIỚI THIỆU CHUNG | https://fbb.hcmus.edu.vn/dtdh-sh-gioi-thieu-chung105.html |
| <!-- file: database/UniInfo/fbb/dtdh-sinh-hoc-html-913889.md -->[fbb/dtdh-sinh-hoc-html-913889.md](../../../database/UniInfo/fbb/dtdh-sinh-hoc-html-913889.md) | GIỚI THIỆU CHUNG | https://fbb.hcmus.edu.vn/dtdh-sinh-hoc.html |
| <!-- file: database/UniInfo/fbb/dtdh-sinh-hoc-tang-cuong-tieng-anh-html-f4aa41.md -->[fbb/dtdh-sinh-hoc-tang-cuong-tieng-anh-html-f4aa41.md](../../../database/UniInfo/fbb/dtdh-sinh-hoc-tang-cuong-tieng-anh-html-f4aa41.md) | GIỚI THIỆU CHUNG | https://fbb.hcmus.edu.vn/dtdh-sinh-hoc-tang-cuong-tieng-anh.html |
| <!-- file: database/UniInfo/fbb/gioi-thieu-html-ed7c40.md -->[fbb/gioi-thieu-html-ed7c40.md](../../../database/UniInfo/fbb/gioi-thieu-html-ed7c40.md) | Về Khoa Sinh học -  Công nghệ Sinh học | https://fbb.hcmus.edu.vn/gioi-thieu.html |
| <!-- file: database/UniInfo/fbb/gioi-thieu-tuyen-sinh-html-37fa5f.md -->[fbb/gioi-thieu-tuyen-sinh-html-37fa5f.md](../../../database/UniInfo/fbb/gioi-thieu-tuyen-sinh-html-37fa5f.md) | Giới thiệu | https://fbb.hcmus.edu.vn/gioi-thieu-tuyen-sinh.html |
| <!-- file: database/UniInfo/fbb/hm-clause-internship-program-1777367720-html-98806a.md -->[fbb/hm-clause-internship-program-1777367720-html-98806a.md](../../../database/UniInfo/fbb/hm-clause-internship-program-1777367720-html-98806a.md) | HM.CLAUSE INTERNSHIP PROGRAM | https://fbb.hcmus.edu.vn/hm-clause-internship-program-1777367720.html |
| <!-- file: database/UniInfo/fbb/home-0e26b0.md -->[fbb/home-0e26b0.md](../../../database/UniInfo/fbb/home-0e26b0.md) | Khoa Sinh học - Công nghệ Sinh học, Trường Đại học Khoa học tự nhiên, ĐHQG-HCM | http://fbb.hcmus.edu.vn |
| <!-- file: database/UniInfo/fbb/home-173962.md -->[fbb/home-173962.md](../../../database/UniInfo/fbb/home-173962.md) | Khoa Sinh học - Công nghệ Sinh học, Trường Đại học Khoa học tự nhiên, ĐHQG-HCM | https://fbb.hcmus.edu.vn/ |
| <!-- file: database/UniInfo/fbb/le-trao-hoc-bong-dong-manh-nam-2026-lan-toa-tinh-than-dong-hanh-va-tiep-suc-sinh-d5f165.md -->[fbb/le-trao-hoc-bong-dong-manh-nam-2026-lan-toa-tinh-than-dong-hanh-va-tiep-suc-sinh-d5f165.md](../../../database/UniInfo/fbb/le-trao-hoc-bong-dong-manh-nam-2026-lan-toa-tinh-than-dong-hanh-va-tiep-suc-sinh-d5f165.md) | LỄ TRAO HỌC BỔNG ĐỒNG MẠNH NĂM 2026 - LAN TỎA TINH THẦN ĐỒNG HÀNH VÀ TIẾP SỨC SINH VIÊN | https://fbb.hcmus.edu.vn/le-trao-hoc-bong-dong-manh-nam-2026-lan-toa-tinh-than-dong-hanh-va-tiep-suc-sinh-vien.html |
| <!-- file: database/UniInfo/fbb/lich-bao-ve-khoa-luan-tot-nghiep-chuong-trinh-de-an-hoc-ky-2-nam-hoc-2025-2026-h-316252.md -->[fbb/lich-bao-ve-khoa-luan-tot-nghiep-chuong-trinh-de-an-hoc-ky-2-nam-hoc-2025-2026-h-316252.md](../../../database/UniInfo/fbb/lich-bao-ve-khoa-luan-tot-nghiep-chuong-trinh-de-an-hoc-ky-2-nam-hoc-2025-2026-h-316252.md) | LỊCH BẢO VỆ KHOÁ LUẬN TỐT NGHIỆP - CHƯƠNG TRÌNH ĐỀ ÁN - HỌC KỲ 2 NĂM HỌC 2025-2026 | https://fbb.hcmus.edu.vn/lich-bao-ve-khoa-luan-tot-nghiep-chuong-trinh-de-an-hoc-ky-2-nam-hoc-2025-2026.html |
| <!-- file: database/UniInfo/fbb/lien-he-html-be7aa1.md -->[fbb/lien-he-html-be7aa1.md](../../../database/UniInfo/fbb/lien-he-html-be7aa1.md) | Liên hệ | https://fbb.hcmus.edu.vn/lien-he.html |
| <!-- file: database/UniInfo/fbb/nghien-cuu-hop-tac-html-9c04f4.md -->[fbb/nghien-cuu-hop-tac-html-9c04f4.md](../../../database/UniInfo/fbb/nghien-cuu-hop-tac-html-9c04f4.md) | Khoa học - đối ngoại | https://fbb.hcmus.edu.vn/nghien-cuu-hop-tac.html |
| <!-- file: database/UniInfo/fbb/nguoi-hoc-html-ebf416.md -->[fbb/nguoi-hoc-html-ebf416.md](../../../database/UniInfo/fbb/nguoi-hoc-html-ebf416.md) | Người học | https://fbb.hcmus.edu.vn/nguoi-hoc.html |
| <!-- file: database/UniInfo/fbb/phong-thi-nghiem-html-d30124.md -->[fbb/phong-thi-nghiem-html-d30124.md](../../../database/UniInfo/fbb/phong-thi-nghiem-html-d30124.md) | Phòng Thí Nghiệm | https://fbb.hcmus.edu.vn/phong-thi-nghiem.html |
| <!-- file: database/UniInfo/fbb/quy-trinh-viet-thu-gioi-thieu-tu-khoa-sinh-hoc-cong-nghe-sinh-hoc-html-e3abe7.md -->[fbb/quy-trinh-viet-thu-gioi-thieu-tu-khoa-sinh-hoc-cong-nghe-sinh-hoc-html-e3abe7.md](../../../database/UniInfo/fbb/quy-trinh-viet-thu-gioi-thieu-tu-khoa-sinh-hoc-cong-nghe-sinh-hoc-html-e3abe7.md) | Quy trình viết Thư giới thiệu từ Khoa Sinh học - Công nghệ Sinh học | https://fbb.hcmus.edu.vn/quy-trinh-viet-thu-gioi-thieu-tu-khoa-sinh-hoc-cong-nghe-sinh-hoc.html |
| <!-- file: database/UniInfo/fbb/suc-khoe-va-co-cuoc-song-tot-html-b49b00.md -->[fbb/suc-khoe-va-co-cuoc-song-tot-html-b49b00.md](../../../database/UniInfo/fbb/suc-khoe-va-co-cuoc-song-tot-html-b49b00.md) | Sức khỏe và có cuộc sống tốt | https://fbb.hcmus.edu.vn/suc-khoe-va-co-cuoc-song-tot.html |
| <!-- file: database/UniInfo/fbb/thoi-khoa-bieu-hoc-ky-1-2025-2026-chuong-trinh-chuan-html-058050.md -->[fbb/thoi-khoa-bieu-hoc-ky-1-2025-2026-chuong-trinh-chuan-html-058050.md](../../../database/UniInfo/fbb/thoi-khoa-bieu-hoc-ky-1-2025-2026-chuong-trinh-chuan-html-058050.md) | THỜI KHÓA BIỂU HỌC KỲ 1/2025-2026 CHƯƠNG TRÌNH CHUẨN | https://fbb.hcmus.edu.vn/thoi-khoa-bieu-hoc-ky-1/2025-2026-chuong-trinh-chuan.html |
| <!-- file: database/UniInfo/fbb/thoi-khoa-bieu-hoc-ky-1-2025-2026-chuong-trinh-de-an-html-69cc72.md -->[fbb/thoi-khoa-bieu-hoc-ky-1-2025-2026-chuong-trinh-de-an-html-69cc72.md](../../../database/UniInfo/fbb/thoi-khoa-bieu-hoc-ky-1-2025-2026-chuong-trinh-de-an-html-69cc72.md) | THỜI KHÓA BIỂU HỌC KỲ 1/2025-2026 CHƯƠNG TRÌNH ĐỀ ÁN | https://fbb.hcmus.edu.vn/thoi-khoa-bieu-hoc-ky-1/2025-2026-chuong-trinh-de-an.html |
| <!-- file: database/UniInfo/fbb/thoi-khoa-bieu-hoc-ky-1-2026-2027-chuong-trinh-chuan-html-082eb1.md -->[fbb/thoi-khoa-bieu-hoc-ky-1-2026-2027-chuong-trinh-chuan-html-082eb1.md](../../../database/UniInfo/fbb/thoi-khoa-bieu-hoc-ky-1-2026-2027-chuong-trinh-chuan-html-082eb1.md) | THỜI KHÓA BIỂU HỌC KỲ 1/2026-2027 CHƯƠNG TRÌNH CHUẨN | https://fbb.hcmus.edu.vn/thoi-khoa-bieu-hoc-ky-1/2026-2027-chuong-trinh-chuan.html |
| <!-- file: database/UniInfo/fbb/thoi-khoa-bieu-hoc-ky-2-2024-2025-chuong-trinh-chuan-html-483a98.md -->[fbb/thoi-khoa-bieu-hoc-ky-2-2024-2025-chuong-trinh-chuan-html-483a98.md](../../../database/UniInfo/fbb/thoi-khoa-bieu-hoc-ky-2-2024-2025-chuong-trinh-chuan-html-483a98.md) | THỜI KHOÁ BIỂU HỌC KỲ 2/2024-2025 CHƯƠNG TRÌNH CHUẨN | https://fbb.hcmus.edu.vn/thoi-khoa-bieu-hoc-ky-2/2024-2025-chuong-trinh-chuan.html |
| <!-- file: database/UniInfo/fbb/thoi-khoa-bieu-hoc-ky-2-2025-2026-chuong-trinh-chuan-html-bcdd7e.md -->[fbb/thoi-khoa-bieu-hoc-ky-2-2025-2026-chuong-trinh-chuan-html-bcdd7e.md](../../../database/UniInfo/fbb/thoi-khoa-bieu-hoc-ky-2-2025-2026-chuong-trinh-chuan-html-bcdd7e.md) | THỜI KHÓA BIỂU HỌC KỲ 2/2025-2026 CHƯƠNG TRÌNH CHUẨN | https://fbb.hcmus.edu.vn/thoi-khoa-bieu-hoc-ky-2/2025-2026-chuong-trinh-chuan.html |
| <!-- file: database/UniInfo/fbb/thoi-khoa-bieu-hoc-ky-2-2025-2026-chuong-trinh-de-an-html-944251.md -->[fbb/thoi-khoa-bieu-hoc-ky-2-2025-2026-chuong-trinh-de-an-html-944251.md](../../../database/UniInfo/fbb/thoi-khoa-bieu-hoc-ky-2-2025-2026-chuong-trinh-de-an-html-944251.md) | THỜI KHÓA BIỂU HỌC KỲ 2/2025-2026 CHƯƠNG TRÌNH ĐỀ ÁN | https://fbb.hcmus.edu.vn/thoi-khoa-bieu-hoc-ky-2/2025-2026-chuong-trinh-de-an.html |
| <!-- file: database/UniInfo/fbb/thoi-khoa-bieu-hoc-ky-3-2025-2026-chuong-trinh-de-an-html-0a3618.md -->[fbb/thoi-khoa-bieu-hoc-ky-3-2025-2026-chuong-trinh-de-an-html-0a3618.md](../../../database/UniInfo/fbb/thoi-khoa-bieu-hoc-ky-3-2025-2026-chuong-trinh-de-an-html-0a3618.md) | THỜI KHÓA BIỂU HỌC KỲ 3/2025-2026 CHƯƠNG TRÌNH ĐỀ ÁN | https://fbb.hcmus.edu.vn/thoi-khoa-bieu-hoc-ky-3/2025-2026-chuong-trinh-de-an.html |
| <!-- file: database/UniInfo/fbb/tin-tuc-html-9916c6.md -->[fbb/tin-tuc-html-9916c6.md](../../../database/UniInfo/fbb/tin-tuc-html-9916c6.md) | Tin tức | https://fbb.hcmus.edu.vn/tin-tuc.html |
| <!-- file: database/UniInfo/fbb/ve-khoa-sinh-hoc-cong-nghe-sinh-hoc-html-a18c05.md -->[fbb/ve-khoa-sinh-hoc-cong-nghe-sinh-hoc-html-a18c05.md](../../../database/UniInfo/fbb/ve-khoa-sinh-hoc-cong-nghe-sinh-hoc-html-a18c05.md) | Về Khoa Sinh học -  Công nghệ Sinh học | https://fbb.hcmus.edu.vn/ve-khoa-sinh-hoc-cong-nghe-sinh-hoc.html |
| <!-- file: database/UniInfo/fbb/xoa-ngheo-html-73725e.md -->[fbb/xoa-ngheo-html-73725e.md](../../../database/UniInfo/fbb/xoa-ngheo-html-73725e.md) | Xóa nghèo | https://fbb.hcmus.edu.vn/xoa-ngheo.html |
| <!-- file: database/UniInfo/fit/about-staff-handbook-b26820.md -->[fit/about-staff-handbook-b26820.md](../../../database/UniInfo/fit/about-staff-handbook-b26820.md) | Staff Handbook - Faculty of Information Technology - VNUHCM-University of Science | https://www.fit.hcmus.edu.vn/about/staff-handbook |
| <!-- file: database/UniInfo/fit/dai-hoc-c61202.md -->[fit/dai-hoc-c61202.md](../../../database/UniInfo/fit/dai-hoc-c61202.md) | Đại học - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/dai-hoc |
| <!-- file: database/UniInfo/fit/dai-hoc-chat-luong-cao-410da9.md -->[fit/dai-hoc-chat-luong-cao-410da9.md](../../../database/UniInfo/fit/dai-hoc-chat-luong-cao-410da9.md) | Chất lượng cao - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/dai-hoc/chat-luong-cao |
| <!-- file: database/UniInfo/fit/dai-hoc-chuong-trinh-chuan-8bf9c1.md -->[fit/dai-hoc-chuong-trinh-chuan-8bf9c1.md](../../../database/UniInfo/fit/dai-hoc-chuong-trinh-chuan-8bf9c1.md) | Chương trình chuẩn - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/dai-hoc/chuong-trinh-chuan |
| <!-- file: database/UniInfo/fit/dai-hoc-chuong-trinh-tien-tien-63cfbd.md -->[fit/dai-hoc-chuong-trinh-tien-tien-63cfbd.md](../../../database/UniInfo/fit/dai-hoc-chuong-trinh-tien-tien-63cfbd.md) | Chương trình tiên tiến - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/dai-hoc/chuong-trinh-tien-tien |
| <!-- file: database/UniInfo/fit/dai-hoc-chuong-trinh-tien-tien-chat-luong-e80ac5.md -->[fit/dai-hoc-chuong-trinh-tien-tien-chat-luong-e80ac5.md](../../../database/UniInfo/fit/dai-hoc-chuong-trinh-tien-tien-chat-luong-e80ac5.md) | Chất lượng - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/dai-hoc/chuong-trinh-tien-tien/chat-luong |
| <!-- file: database/UniInfo/fit/dai-hoc-chuong-trinh-tien-tien-chuong-trinh-99fd41.md -->[fit/dai-hoc-chuong-trinh-tien-tien-chuong-trinh-99fd41.md](../../../database/UniInfo/fit/dai-hoc-chuong-trinh-tien-tien-chuong-trinh-99fd41.md) | Chương trình học - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/dai-hoc/chuong-trinh-tien-tien/chuong-trinh |
| <!-- file: database/UniInfo/fit/dai-hoc-chuong-trinh-tien-tien-ho-tro-2d8e7e.md -->[fit/dai-hoc-chuong-trinh-tien-tien-ho-tro-2d8e7e.md](../../../database/UniInfo/fit/dai-hoc-chuong-trinh-tien-tien-ho-tro-2d8e7e.md) | Hỗ trợ sinh viên - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/dai-hoc/chuong-trinh-tien-tien/ho-tro |
| <!-- file: database/UniInfo/fit/dai-hoc-chuong-trinh-tien-tien-thuc-tap-ea1976.md -->[fit/dai-hoc-chuong-trinh-tien-tien-thuc-tap-ea1976.md](../../../database/UniInfo/fit/dai-hoc-chuong-trinh-tien-tien-thuc-tap-ea1976.md) | Thực tập & việc làm - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/dai-hoc/chuong-trinh-tien-tien/thuc-tap |
| <!-- file: database/UniInfo/fit/dai-hoc-cu-nhan-tai-nang-5cf3de.md -->[fit/dai-hoc-cu-nhan-tai-nang-5cf3de.md](../../../database/UniInfo/fit/dai-hoc-cu-nhan-tai-nang-5cf3de.md) | Cử nhân tài năng - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/dai-hoc/cu-nhan-tai-nang |
| <!-- file: database/UniInfo/fit/dai-hoc-thong-tin-mon-hoc-46e23b.md -->[fit/dai-hoc-thong-tin-mon-hoc-46e23b.md](../../../database/UniInfo/fit/dai-hoc-thong-tin-mon-hoc-46e23b.md) | Thông tin môn học - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/dai-hoc/thong-tin-mon-hoc |
| <!-- file: database/UniInfo/fit/dai-hoc-tri-tue-nhan-tao-a43776.md -->[fit/dai-hoc-tri-tue-nhan-tao-a43776.md](../../../database/UniInfo/fit/dai-hoc-tri-tue-nhan-tao-a43776.md) | Trí tuệ nhân tạo - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/dai-hoc/tri-tue-nhan-tao |
| <!-- file: database/UniInfo/fit/dao-tao-lien-thong-mon-hoc-2a8cad.md -->[fit/dao-tao-lien-thong-mon-hoc-2a8cad.md](../../../database/UniInfo/fit/dao-tao-lien-thong-mon-hoc-2a8cad.md) | Liên thông môn học - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/dao-tao/lien-thong-mon-hoc |
| <!-- file: database/UniInfo/fit/gioi-thieu-bcn-khoa-fbce86.md -->[fit/gioi-thieu-bcn-khoa-fbce86.md](../../../database/UniInfo/fit/gioi-thieu-bcn-khoa-fbce86.md) | Lãnh đạo Khoa - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/gioi-thieu/bcn-khoa |
| <!-- file: database/UniInfo/fit/gioi-thieu-bo-phan-ho-tro-72b189.md -->[fit/gioi-thieu-bo-phan-ho-tro-72b189.md](../../../database/UniInfo/fit/gioi-thieu-bo-phan-ho-tro-72b189.md) | Các bộ phận hỗ trợ - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/gioi-thieu/bo-phan-ho-tro |
| <!-- file: database/UniInfo/fit/gioi-thieu-chung-fa89e7.md -->[fit/gioi-thieu-chung-fa89e7.md](../../../database/UniInfo/fit/gioi-thieu-chung-fa89e7.md) | Giới thiệu chung - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/gioi-thieu-chung |
| <!-- file: database/UniInfo/fit/gioi-thieu-co-so-vat-chat-321292.md -->[fit/gioi-thieu-co-so-vat-chat-321292.md](../../../database/UniInfo/fit/gioi-thieu-co-so-vat-chat-321292.md) | Cơ sở vật chất - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/gioi-thieu/co-so-vat-chat |
| <!-- file: database/UniInfo/fit/gioi-thieu-hop-tac-doanh-nghiep-116b23.md -->[fit/gioi-thieu-hop-tac-doanh-nghiep-116b23.md](../../../database/UniInfo/fit/gioi-thieu-hop-tac-doanh-nghiep-116b23.md) | Hợp tác doanh nghiệp - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/gioi-thieu/hop-tac-doanh-nghiep |
| <!-- file: database/UniInfo/fit/gioi-thieu-thong-tin-doi-ngu-02cc82.md -->[fit/gioi-thieu-thong-tin-doi-ngu-02cc82.md](../../../database/UniInfo/fit/gioi-thieu-thong-tin-doi-ngu-02cc82.md) | Thông tin đội ngũ - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/gioi-thieu/thong-tin-doi-ngu |
| <!-- file: database/UniInfo/fit/home-4edf0d.md -->[fit/home-4edf0d.md](../../../database/UniInfo/fit/home-4edf0d.md) | Trang chủ - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/ |
| <!-- file: database/UniInfo/fit/nghien-cuu-cong-bo-khoa-hoc-4e79e7.md -->[fit/nghien-cuu-cong-bo-khoa-hoc-4e79e7.md](../../../database/UniInfo/fit/nghien-cuu-cong-bo-khoa-hoc-4e79e7.md) | Công bố khoa học - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/nghien-cuu/cong-bo-khoa-hoc |
| <!-- file: database/UniInfo/fit/nghien-cuu-cong-trinh-khoa-hoc-d0c6e1.md -->[fit/nghien-cuu-cong-trinh-khoa-hoc-d0c6e1.md](../../../database/UniInfo/fit/nghien-cuu-cong-trinh-khoa-hoc-d0c6e1.md) | Công trình NCKH - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/nghien-cuu/cong-trinh-khoa-hoc |
| <!-- file: database/UniInfo/fit/nghien-cuu-nhom-nghien-cuu-3c0008.md -->[fit/nghien-cuu-nhom-nghien-cuu-3c0008.md](../../../database/UniInfo/fit/nghien-cuu-nhom-nghien-cuu-3c0008.md) | Nhóm nghiên cứu - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/nghien-cuu/nhom-nghien-cuu |
| <!-- file: database/UniInfo/fit/nghien-cuu-thanh-tich-nckh-66985b.md -->[fit/nghien-cuu-thanh-tich-nckh-66985b.md](../../../database/UniInfo/fit/nghien-cuu-thanh-tich-nckh-66985b.md) | Thành tích NCKH - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/nghien-cuu/thanh-tich-nckh |
| <!-- file: database/UniInfo/fit/sau-dai-hoc-ae7be0.md -->[fit/sau-dai-hoc-ae7be0.md](../../../database/UniInfo/fit/sau-dai-hoc-ae7be0.md) | Giới thiệu chung - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/sau-dai-hoc |
| <!-- file: database/UniInfo/fit/sau-dai-hoc-chuong-trinh-viet-phap-9a816b.md -->[fit/sau-dai-hoc-chuong-trinh-viet-phap-9a816b.md](../../../database/UniInfo/fit/sau-dai-hoc-chuong-trinh-viet-phap-9a816b.md) | Chương trình Việt Pháp - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/sau-dai-hoc/chuong-trinh-viet-phap |
| <!-- file: database/UniInfo/fit/sau-dai-hoc-giang-vien-b59f8a.md -->[fit/sau-dai-hoc-giang-vien-b59f8a.md](../../../database/UniInfo/fit/sau-dai-hoc-giang-vien-b59f8a.md) | Đội ngũ giảng viên - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/sau-dai-hoc/giang-vien |
| <!-- file: database/UniInfo/fit/sau-dai-hoc-thong-tin-mon-hoc-aa694d.md -->[fit/sau-dai-hoc-thong-tin-mon-hoc-aa694d.md](../../../database/UniInfo/fit/sau-dai-hoc-thong-tin-mon-hoc-aa694d.md) | Thông tin môn học - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/sau-dai-hoc/thong-tin-mon-hoc |
| <!-- file: database/UniInfo/fit/sinh-vien-bang-vang-thanh-tich-12d5e1.md -->[fit/sinh-vien-bang-vang-thanh-tich-12d5e1.md](../../../database/UniInfo/fit/sinh-vien-bang-vang-thanh-tich-12d5e1.md) | Bảng vàng thành tích - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/sinh-vien/bang-vang-thanh-tich |
| <!-- file: database/UniInfo/fit/sinh-vien-hoat-dong-766d2f.md -->[fit/sinh-vien-hoat-dong-766d2f.md](../../../database/UniInfo/fit/sinh-vien-hoat-dong-766d2f.md) | Hoạt động sinh viên - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/sinh-vien/hoat-dong |
| <!-- file: database/UniInfo/fit/sinh-vien-thanh-tich-sinh-vien-0ce977.md -->[fit/sinh-vien-thanh-tich-sinh-vien-0ce977.md](../../../database/UniInfo/fit/sinh-vien-thanh-tich-sinh-vien-0ce977.md) | Thành tích sinh viên - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/sinh-vien/thanh-tich-sinh-vien |
| <!-- file: database/UniInfo/fit/tin-tuc-c-thanh-tich-sinh-vien-e15082.md -->[fit/tin-tuc-c-thanh-tich-sinh-vien-e15082.md](../../../database/UniInfo/fit/tin-tuc-c-thanh-tich-sinh-vien-e15082.md) | Danh sách thông báo - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/tin-tuc/c/thanh-tich-sinh-vien |
| <!-- file: database/UniInfo/fit/tin-tuc-d-bang-vang-thanh-tich-khoa-cong-nghe-thong-tin-nam-hoc-2022-2023-9ac1c8.md -->[fit/tin-tuc-d-bang-vang-thanh-tich-khoa-cong-nghe-thong-tin-nam-hoc-2022-2023-9ac1c8.md](../../../database/UniInfo/fit/tin-tuc-d-bang-vang-thanh-tich-khoa-cong-nghe-thong-tin-nam-hoc-2022-2023-9ac1c8.md) | Thông báo - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/tin-tuc/d/bang-vang-thanh-tich-khoa-cong-nghe-thong-tin-nam-hoc-2022-2023 |
| <!-- file: database/UniInfo/fit/tin-tuc-d-bang-vang-thanh-tich-nam-hoc-2023-2024-3dd2f9.md -->[fit/tin-tuc-d-bang-vang-thanh-tich-nam-hoc-2023-2024-3dd2f9.md](../../../database/UniInfo/fit/tin-tuc-d-bang-vang-thanh-tich-nam-hoc-2023-2024-3dd2f9.md) | Thông báo - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/tin-tuc/d/bang-vang-thanh-tich-nam-hoc-2023-2024 |
| <!-- file: database/UniInfo/fit/tin-tuc-d-bang-vang-thanh-tich-sinh-vien-khoa-cong-nghe-thong-tin-nam-hoc-2024-2-5bd4ec.md -->[fit/tin-tuc-d-bang-vang-thanh-tich-sinh-vien-khoa-cong-nghe-thong-tin-nam-hoc-2024-2-5bd4ec.md](../../../database/UniInfo/fit/tin-tuc-d-bang-vang-thanh-tich-sinh-vien-khoa-cong-nghe-thong-tin-nam-hoc-2024-2-5bd4ec.md) | Thông báo - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/tin-tuc/d/bang-vang-thanh-tich-sinh-vien-khoa-cong-nghe-thong-tin-nam-hoc-2024-2025 |
| <!-- file: database/UniInfo/fit/tin-tuc-d-chuc-mung-nhom-sinh-vien-chuong-trinh-chat-luong-cao-cua-fithcmus-da-c-fce13a.md -->[fit/tin-tuc-d-chuc-mung-nhom-sinh-vien-chuong-trinh-chat-luong-cao-cua-fithcmus-da-c-fce13a.md](../../../database/UniInfo/fit/tin-tuc-d-chuc-mung-nhom-sinh-vien-chuong-trinh-chat-luong-cao-cua-fithcmus-da-c-fce13a.md) | Thông báo - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/tin-tuc/d/chuc-mung-nhom-sinh-vien-chuong-trinh-chat-luong-cao-cua-fithcmus-da-co-de-tai-tot-nghiep-xuat-sac-cung-voi-cong-bo-tren-hoi-nghi-uy-tin-quoc-te |
| <!-- file: database/UniInfo/fit/tin-tuc-d-chuc-mung-nhom-sinh-vien-chuong-trinh-chinh-quy-cua-fithcmus-da-co-de--7c15d4.md -->[fit/tin-tuc-d-chuc-mung-nhom-sinh-vien-chuong-trinh-chinh-quy-cua-fithcmus-da-co-de--7c15d4.md](../../../database/UniInfo/fit/tin-tuc-d-chuc-mung-nhom-sinh-vien-chuong-trinh-chinh-quy-cua-fithcmus-da-co-de--7c15d4.md) | Thông báo - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/tin-tuc/d/chuc-mung-nhom-sinh-vien-chuong-trinh-chinh-quy-cua-fithcmus-da-co-de-tai-tot-nghiep-xuat-sac-cung-voi-cac-cong-bo-tren-hoi-nghi-uy-tin-quoc-te-rank-b |
| <!-- file: database/UniInfo/fit/tin-tuc-d-chuc-mung-nhom-sinh-vien-chuong-trinh-tien-tien-cua-fithcmus-da-co-de--7b9b57.md -->[fit/tin-tuc-d-chuc-mung-nhom-sinh-vien-chuong-trinh-tien-tien-cua-fithcmus-da-co-de--7b9b57.md](../../../database/UniInfo/fit/tin-tuc-d-chuc-mung-nhom-sinh-vien-chuong-trinh-tien-tien-cua-fithcmus-da-co-de--7b9b57.md) | Thông báo - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/tin-tuc/d/chuc-mung-nhom-sinh-vien-chuong-trinh-tien-tien-cua-fithcmus-da-co-de-tai-tot-nghiep-xuat-sac-cung-voi-cong-bo-tren-hoi-nghi-uy-tin-quoc-te-rank-b |
| <!-- file: database/UniInfo/fit/tin-tuc-d-chuc-mung-nhom-sinh-vien-chuong-trinh-tri-tue-nhan-tao-cua-fithcmus-da-9e04de.md -->[fit/tin-tuc-d-chuc-mung-nhom-sinh-vien-chuong-trinh-tri-tue-nhan-tao-cua-fithcmus-da-9e04de.md](../../../database/UniInfo/fit/tin-tuc-d-chuc-mung-nhom-sinh-vien-chuong-trinh-tri-tue-nhan-tao-cua-fithcmus-da-9e04de.md) | Thông báo - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/tin-tuc/d/chuc-mung-nhom-sinh-vien-chuong-trinh-tri-tue-nhan-tao-cua-fithcmus-da-co-cac-cong-bo-duoc-chap-nhan-dang-tren-hoi-nghi-uy-tin-quoc-te-rank-a-xep-hang-1-trong-linh-vuc-tri-tue-nhan-tao-2026 |
| <!-- file: database/UniInfo/fit/tin-tuc-d-chuc-mung-sinh-vien-chuong-trinh-cu-nhan-tai-nang-cua-fithcmus-da-co-c-44b34b.md -->[fit/tin-tuc-d-chuc-mung-sinh-vien-chuong-trinh-cu-nhan-tai-nang-cua-fithcmus-da-co-c-44b34b.md](../../../database/UniInfo/fit/tin-tuc-d-chuc-mung-sinh-vien-chuong-trinh-cu-nhan-tai-nang-cua-fithcmus-da-co-c-44b34b.md) | Thông báo - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/tin-tuc/d/chuc-mung-sinh-vien-chuong-trinh-cu-nhan-tai-nang-cua-fithcmus-da-co-cong-bo-tren-hoi-nghi-uy-tin-quoc-te-nam-trong-top-20-cac-cong-bo-khoa-hoc-hang-dau-the-gioi-cua-nhom-nganh-computer-vision-pattern-recognition |
| <!-- file: database/UniInfo/fit/tin-tuc-d-chuc-mung-sinh-vien-chuong-trinh-cu-nhan-tai-nang-cua-fithcmus-da-co-c-b8dee5.md -->[fit/tin-tuc-d-chuc-mung-sinh-vien-chuong-trinh-cu-nhan-tai-nang-cua-fithcmus-da-co-c-b8dee5.md](../../../database/UniInfo/fit/tin-tuc-d-chuc-mung-sinh-vien-chuong-trinh-cu-nhan-tai-nang-cua-fithcmus-da-co-c-b8dee5.md) | Thông báo - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/tin-tuc/d/chuc-mung-sinh-vien-chuong-trinh-cu-nhan-tai-nang-cua-fithcmus-da-co-cong-bo-tren-hoi-nghi-uy-tin-quoc-te-uy-tin-rank-b-va-nhan-duoc-giai-thuong-women-in-technology-innovation-award-witi-tu-australia-vietnam-strategic-technology-centre-avstc |
| <!-- file: database/UniInfo/fit/tin-tuc-d-chuc-mung-thanh-tich-cua-sinh-vien-khoa-cong-nghe-thong-tin-tai-ky-thi-9e4d5d.md -->[fit/tin-tuc-d-chuc-mung-thanh-tich-cua-sinh-vien-khoa-cong-nghe-thong-tin-tai-ky-thi-9e4d5d.md](../../../database/UniInfo/fit/tin-tuc-d-chuc-mung-thanh-tich-cua-sinh-vien-khoa-cong-nghe-thong-tin-tai-ky-thi-9e4d5d.md) | Thông báo - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/tin-tuc/d/chuc-mung-thanh-tich-cua-sinh-vien-khoa-cong-nghe-thong-tin-tai-ky-thi-olympic-toan-hoc-lan-thu-31 |
| <!-- file: database/UniInfo/fit/tin-tuc-d-doi-tuyen-khoa-cong-nghe-thong-tin-dat-thanh-tich-xuat-sac-tai-olympic-8882e0.md -->[fit/tin-tuc-d-doi-tuyen-khoa-cong-nghe-thong-tin-dat-thanh-tich-xuat-sac-tai-olympic-8882e0.md](../../../database/UniInfo/fit/tin-tuc-d-doi-tuyen-khoa-cong-nghe-thong-tin-dat-thanh-tich-xuat-sac-tai-olympic-8882e0.md) | Thông báo - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/tin-tuc/d/doi-tuyen-khoa-cong-nghe-thong-tin-dat-thanh-tich-xuat-sac-tai-olympic-tri-tue-nhan-tao-sinh-vien-viet-nam-lan-thu-nhat-2025 |
| <!-- file: database/UniInfo/fit/tin-tuc-d-tu-hao-thanh-tich-cua-hcmus-atcoder-tai-vong-chung-ket-icpc-world-fina-ead0ab.md -->[fit/tin-tuc-d-tu-hao-thanh-tich-cua-hcmus-atcoder-tai-vong-chung-ket-icpc-world-fina-ead0ab.md](../../../database/UniInfo/fit/tin-tuc-d-tu-hao-thanh-tich-cua-hcmus-atcoder-tai-vong-chung-ket-icpc-world-fina-ead0ab.md) | Thông báo - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/tin-tuc/d/tu-hao-thanh-tich-cua-hcmus-atcoder-tai-vong-chung-ket-icpc-world-finals-2025 |
| <!-- file: database/UniInfo/fit/tuyen-sinh-dai-hoc-62da55.md -->[fit/tuyen-sinh-dai-hoc-62da55.md](../../../database/UniInfo/fit/tuyen-sinh-dai-hoc-62da55.md) | Đại học - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/tuyen-sinh/dai-hoc |
| <!-- file: database/UniInfo/fit/tuyen-sinh-dai-hoc-hoc-bong-2026-8fc87a.md -->[fit/tuyen-sinh-dai-hoc-hoc-bong-2026-8fc87a.md](../../../database/UniInfo/fit/tuyen-sinh-dai-hoc-hoc-bong-2026-8fc87a.md) | Thông tin học bổng - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/tuyen-sinh/dai-hoc/hoc-bong-2026 |
| <!-- file: database/UniInfo/fit/tuyen-sinh-dai-hoc-thong-bao-8e1ee2.md -->[fit/tuyen-sinh-dai-hoc-thong-bao-8e1ee2.md](../../../database/UniInfo/fit/tuyen-sinh-dai-hoc-thong-bao-8e1ee2.md) | Thông báo tuyển sinh - Khoa Công Nghệ Thông Tin - Trường ĐH KHTN, ĐHQG-HCM | https://www.fit.hcmus.edu.vn/tuyen-sinh/dai-hoc/thong-bao |
| <!-- file: database/UniInfo/hcmus/category-dao-tao-78c278.md -->[hcmus/category-dao-tao-78c278.md](../../../database/UniInfo/hcmus/category-dao-tao-78c278.md) | Đào tạo - Trường Đại học Khoa học tự nhiên, ĐHQG-HCM | https://hcmus.edu.vn/category/dao-tao/ |
| <!-- file: database/UniInfo/hcmus/category-dao-tao-dai-hoc-chuong-trinh-dao-tao-dai-hoc-b1510c.md -->[hcmus/category-dao-tao-dai-hoc-chuong-trinh-dao-tao-dai-hoc-b1510c.md](../../../database/UniInfo/hcmus/category-dao-tao-dai-hoc-chuong-trinh-dao-tao-dai-hoc-b1510c.md) | Chương trình đào tạo Đại học - Trường Đại học Khoa học tự nhiên, ĐHQG-HCM | https://hcmus.edu.vn/category/dao-tao/dai-hoc/chuong-trinh-dao-tao-dai-hoc/ |
| <!-- file: database/UniInfo/hcmus/category-dao-tao-dai-hoc-thong-tin-danh-cho-sinh-vien-912dc2.md -->[hcmus/category-dao-tao-dai-hoc-thong-tin-danh-cho-sinh-vien-912dc2.md](../../../database/UniInfo/hcmus/category-dao-tao-dai-hoc-thong-tin-danh-cho-sinh-vien-912dc2.md) | Thông tin dành cho sinh viên - Trường Đại học Khoa học tự nhiên, ĐHQG-HCM | https://hcmus.edu.vn/category/dao-tao/dai-hoc/thong-tin-danh-cho-sinh-vien/ |
| <!-- file: database/UniInfo/hcmus/category-dao-tao-dao-tao-tu-xa-0ec66e.md -->[hcmus/category-dao-tao-dao-tao-tu-xa-0ec66e.md](../../../database/UniInfo/hcmus/category-dao-tao-dao-tao-tu-xa-0ec66e.md) | Đào tạo từ xa - Trường Đại học Khoa học tự nhiên, ĐHQG-HCM | https://hcmus.edu.vn/category/dao-tao/dao-tao-tu-xa/ |
| <!-- file: database/UniInfo/hcmus/category-dao-tao-sau-dai-hoc-chuong-trinh-dao-tao-sau-dai-hoc-33eaf3.md -->[hcmus/category-dao-tao-sau-dai-hoc-chuong-trinh-dao-tao-sau-dai-hoc-33eaf3.md](../../../database/UniInfo/hcmus/category-dao-tao-sau-dai-hoc-chuong-trinh-dao-tao-sau-dai-hoc-33eaf3.md) | Chương trình đào tạo sau đại học - Trường Đại học Khoa học tự nhiên, ĐHQG-HCM | https://hcmus.edu.vn/category/dao-tao/sau-dai-hoc/chuong-trinh-dao-tao-sau-dai-hoc/ |
| <!-- file: database/UniInfo/hcmus/chuong-trinh-dao-tao-trinh-do-dai-hoc-khoa-2024-0ca6b0.md -->[hcmus/chuong-trinh-dao-tao-trinh-do-dai-hoc-khoa-2024-0ca6b0.md](../../../database/UniInfo/hcmus/chuong-trinh-dao-tao-trinh-do-dai-hoc-khoa-2024-0ca6b0.md) | Chương trình đào tạo trình độ đại học Khóa 2024 - Trường Đại học Khoa học tự nhiên, ĐHQG-HCM | https://hcmus.edu.vn/chuong-trinh-dao-tao-trinh-do-dai-hoc-khoa-2024/ |
| <!-- file: database/UniInfo/hcmus/chuong-trinh-ket-noi-dao-tao-nganh-kinh-te-dat-dai-giua-truong-dai-hoc-khoa-hoc--472791.md -->[hcmus/chuong-trinh-ket-noi-dao-tao-nganh-kinh-te-dat-dai-giua-truong-dai-hoc-khoa-hoc--472791.md](../../../database/UniInfo/hcmus/chuong-trinh-ket-noi-dao-tao-nganh-kinh-te-dat-dai-giua-truong-dai-hoc-khoa-hoc--472791.md) | Chương trình kết nối đào tạo ngành Kinh tế đất đai giữa Trường Đại học Khoa học tự nhiên và Trường Đại học Kin | https://hcmus.edu.vn/chuong-trinh-ket-noi-dao-tao-nganh-kinh-te-dat-dai-giua-truong-dai-hoc-khoa-hoc-tu-nhien-dhqg-hcm-va-truong-dai-hoc-kinh-te-luat-dhqg-hcm/ |
| <!-- file: database/UniInfo/hcmus/co-cau-to-chuc-va-doi-ngu-quan-tri-8a66f9.md -->[hcmus/co-cau-to-chuc-va-doi-ngu-quan-tri-8a66f9.md](../../../database/UniInfo/hcmus/co-cau-to-chuc-va-doi-ngu-quan-tri-8a66f9.md) | Cơ cấu tổ chức và đội ngũ quản trị - Trường Đại học Khoa học tự nhiên, ĐHQG-HCM | https://hcmus.edu.vn/co-cau-to-chuc-va-doi-ngu-quan-tri/ |
| <!-- file: database/UniInfo/hcmus/danh-ba-dien-thoai-noi-bo-829dd4.md -->[hcmus/danh-ba-dien-thoai-noi-bo-829dd4.md](../../../database/UniInfo/hcmus/danh-ba-dien-thoai-noi-bo-829dd4.md) | Danh bạ điện thoại nội bộ - Trường Đại học Khoa học tự nhiên, ĐHQG-HCM | https://hcmus.edu.vn/danh-ba-dien-thoai-noi-bo/ |
| <!-- file: database/UniInfo/hcmus/dhqg-tp-hcm-va-cac-don-vi-thanh-vien-71e91a.md -->[hcmus/dhqg-tp-hcm-va-cac-don-vi-thanh-vien-71e91a.md](../../../database/UniInfo/hcmus/dhqg-tp-hcm-va-cac-don-vi-thanh-vien-71e91a.md) | ĐHQG TP. HCM và các đơn vị thành viên - Trường Đại học Khoa học tự nhiên, ĐHQG-HCM | https://hcmus.edu.vn/dhqg-tp-hcm-va-cac-don-vi-thanh-vien/ |
| <!-- file: database/UniInfo/hcmus/he-thong-nhan-dien-thuong-hieu-589bac.md -->[hcmus/he-thong-nhan-dien-thuong-hieu-589bac.md](../../../database/UniInfo/hcmus/he-thong-nhan-dien-thuong-hieu-589bac.md) | Hệ thống nhận diện thương hiệu - Trường Đại học Khoa học tự nhiên, ĐHQG-HCM | https://hcmus.edu.vn/he-thong-nhan-dien-thuong-hieu/ |
| <!-- file: database/UniInfo/hcmus/hinh-thanh-va-phat-trien-bd1c40.md -->[hcmus/hinh-thanh-va-phat-trien-bd1c40.md](../../../database/UniInfo/hcmus/hinh-thanh-va-phat-trien-bd1c40.md) | Hình thành và phát triển - Trường Đại học Khoa học tự nhiên, ĐHQG-HCM | https://hcmus.edu.vn/hinh-thanh-va-phat-trien/ |
| <!-- file: database/UniInfo/hcmus/hoi-dong-khoa-hoc-va-dao-tao-be1df5.md -->[hcmus/hoi-dong-khoa-hoc-va-dao-tao-be1df5.md](../../../database/UniInfo/hcmus/hoi-dong-khoa-hoc-va-dao-tao-be1df5.md) | Hội đồng Khoa học và Đào tạo - Trường Đại học Khoa học tự nhiên, ĐHQG-HCM | https://hcmus.edu.vn/hoi-dong-khoa-hoc-va-dao-tao/ |
| <!-- file: database/UniInfo/hcmus/home-f7bd75.md -->[hcmus/home-f7bd75.md](../../../database/UniInfo/hcmus/home-f7bd75.md) | University of Science - VNUHCM | https://hcmus.edu.vn/ |
| <!-- file: database/UniInfo/hcmus/khoa-vien-9e2dad.md -->[hcmus/khoa-vien-9e2dad.md](../../../database/UniInfo/hcmus/khoa-vien-9e2dad.md) | Các Khoa và Viện đào tạo - Trường Đại học Khoa học tự nhiên, ĐHQG-HCM | https://hcmus.edu.vn/khoa-vien/ |
| <!-- file: database/UniInfo/hcmus/phong-chuc-nang-e3bb2d.md -->[hcmus/phong-chuc-nang-e3bb2d.md](../../../database/UniInfo/hcmus/phong-chuc-nang-e3bb2d.md) | PHÒNG CHỨC NĂNG - Trường Đại học Khoa học tự nhiên, ĐHQG-HCM | https://hcmus.edu.vn/phong-chuc-nang/ |
| <!-- file: database/UniInfo/hcmus/postech-call-for-2026-postech-summer-program-research-intensive-1eea72.md -->[hcmus/postech-call-for-2026-postech-summer-program-research-intensive-1eea72.md](../../../database/UniInfo/hcmus/postech-call-for-2026-postech-summer-program-research-intensive-1eea72.md) | [POSTECH] Call for 2026 POSTECH Summer Program (Research Intensive) - Trường Đại học Khoa học tự nhiên, ĐHQG-H | https://hcmus.edu.vn/postech-call-for-2026-postech-summer-program-research-intensive/ |
| <!-- file: database/UniInfo/hcmus/thong-bao-buoi-noi-chuyen-gioi-thieu-chuong-trinh-vef-2-0-hoc-ky-fall-2027-878cf2.md -->[hcmus/thong-bao-buoi-noi-chuyen-gioi-thieu-chuong-trinh-vef-2-0-hoc-ky-fall-2027-878cf2.md](../../../database/UniInfo/hcmus/thong-bao-buoi-noi-chuyen-gioi-thieu-chuong-trinh-vef-2-0-hoc-ky-fall-2027-878cf2.md) | [THÔNG BÁO] BUỔI NÓI CHUYỆN GIỚI THIỆU CHƯƠNG TRÌNH VEF 2.0 – HỌC KỲ FALL 2027 - Trường Đại học Khoa học tự nh | https://hcmus.edu.vn/thong-bao-buoi-noi-chuyen-gioi-thieu-chuong-trinh-vef-2-0-hoc-ky-fall-2027/ |
| <!-- file: database/UniInfo/hcmus/thong-bao-nop-ho-so-xet-tot-nghiep-dai-hoc-he-chinh-quy-cac-chuong-trinh-cho-cac-8fa67f.md -->[hcmus/thong-bao-nop-ho-so-xet-tot-nghiep-dai-hoc-he-chinh-quy-cac-chuong-trinh-cho-cac-8fa67f.md](../../../database/UniInfo/hcmus/thong-bao-nop-ho-so-xet-tot-nghiep-dai-hoc-he-chinh-quy-cac-chuong-trinh-cho-cac-8fa67f.md) | Thông báo nộp hồ sơ xét tốt nghiệp đại học hệ chính quy các chương trình cho các đợt công bố danh sách tốt ngh | https://hcmus.edu.vn/thong-bao-nop-ho-so-xet-tot-nghiep-dai-hoc-he-chinh-quy-cac-chuong-trinh-cho-cac-dot-cong-bo-danh-sach-tot-nghiep-thang-9-10-va-11-nam-2025/ |
| <!-- file: database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-chuan-682271.md -->[math/dao-tao-dai-hoc-chuong-trinh-chuan-682271.md](../../../database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-chuan-682271.md) | Khoa Toán - Tin học - Chương trình chuẩn | https://www.math.hcmus.edu.vn/dao-tao-dai-hoc/chuong-trinh-chuan |
| <!-- file: database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-chuan-nganh-khoa-hoc-du-lieu-532ddd.md -->[math/dao-tao-dai-hoc-chuong-trinh-chuan-nganh-khoa-hoc-du-lieu-532ddd.md](../../../database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-chuan-nganh-khoa-hoc-du-lieu-532ddd.md) | Khoa Toán - Tin học - Ngành Khoa học dữ liệu | https://www.math.hcmus.edu.vn/dao-tao-dai-hoc/chuong-trinh-chuan/nganh-khoa-hoc-du-lieu |
| <!-- file: database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-chuan-nganh-thong-ke-635940.md -->[math/dao-tao-dai-hoc-chuong-trinh-chuan-nganh-thong-ke-635940.md](../../../database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-chuan-nganh-thong-ke-635940.md) | Khoa Toán - Tin học - Ngành Thống kê | https://www.math.hcmus.edu.vn/dao-tao-dai-hoc/chuong-trinh-chuan/nganh-thong-ke |
| <!-- file: database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-chuan-nganh-toan-hoc-295924.md -->[math/dao-tao-dai-hoc-chuong-trinh-chuan-nganh-toan-hoc-295924.md](../../../database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-chuan-nganh-toan-hoc-295924.md) | Khoa Toán - Tin học - Ngành Toán học | https://www.math.hcmus.edu.vn/dao-tao-dai-hoc/chuong-trinh-chuan/nganh-toan-hoc |
| <!-- file: database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-chuan-nganh-toan-tin-4800ab.md -->[math/dao-tao-dai-hoc-chuong-trinh-chuan-nganh-toan-tin-4800ab.md](../../../database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-chuan-nganh-toan-tin-4800ab.md) | Khoa Toán - Tin học - Ngành Toán tin | https://www.math.hcmus.edu.vn/dao-tao-dai-hoc/chuong-trinh-chuan/nganh-toan-tin |
| <!-- file: database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-chuan-nganh-toan-ung-dung-0c68be.md -->[math/dao-tao-dai-hoc-chuong-trinh-chuan-nganh-toan-ung-dung-0c68be.md](../../../database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-chuan-nganh-toan-ung-dung-0c68be.md) | Khoa Toán - Tin học - Ngành Toán ứng dụng | https://www.math.hcmus.edu.vn/dao-tao-dai-hoc/chuong-trinh-chuan/nganh-toan-ung-dung |
| <!-- file: database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-cntn-0b5566.md -->[math/dao-tao-dai-hoc-chuong-trinh-cntn-0b5566.md](../../../database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-cntn-0b5566.md) | Khoa Toán - Tin học - Cử nhân tài năng | https://www.math.hcmus.edu.vn/dao-tao-dai-hoc/chuong-trinh-cntn |
| <!-- file: database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-tcta-3dbc51.md -->[math/dao-tao-dai-hoc-chuong-trinh-tcta-3dbc51.md](../../../database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-tcta-3dbc51.md) | Khoa Toán - Tin học - Tăng cường tiếng Anh | https://www.math.hcmus.edu.vn/dao-tao-dai-hoc/chuong-trinh-tcta |
| <!-- file: database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-tcta-nganh-khoa-hoc-du-lieu-e32e7d.md -->[math/dao-tao-dai-hoc-chuong-trinh-tcta-nganh-khoa-hoc-du-lieu-e32e7d.md](../../../database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-tcta-nganh-khoa-hoc-du-lieu-e32e7d.md) | Khoa Toán - Tin học - Ngành Khoa học dữ liệu | https://www.math.hcmus.edu.vn/dao-tao-dai-hoc/chuong-trinh-tcta/nganh-khoa-hoc-du-lieu |
| <!-- file: database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-tcta-nganh-toan-tin-a58f6c.md -->[math/dao-tao-dai-hoc-chuong-trinh-tcta-nganh-toan-tin-a58f6c.md](../../../database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-tcta-nganh-toan-tin-a58f6c.md) | Khoa Toán - Tin học - Ngành Toán tin | https://www.math.hcmus.edu.vn/dao-tao-dai-hoc/chuong-trinh-tcta/nganh-toan-tin |
| <!-- file: database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-tcta-nganh-toan-ung-dung-8627ed.md -->[math/dao-tao-dai-hoc-chuong-trinh-tcta-nganh-toan-ung-dung-8627ed.md](../../../database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-tcta-nganh-toan-ung-dung-8627ed.md) | Khoa Toán - Tin học - Ngành Toán ứng dụng | https://www.math.hcmus.edu.vn/dao-tao-dai-hoc/chuong-trinh-tcta/nganh-toan-ung-dung |
| <!-- file: database/UniInfo/math/en-dao-tao-dai-hoc-chuong-trinh-chuan-nganh-khoa-hoc-du-lieu-d2b79c.md -->[math/en-dao-tao-dai-hoc-chuong-trinh-chuan-nganh-khoa-hoc-du-lieu-d2b79c.md](../../../database/UniInfo/math/en-dao-tao-dai-hoc-chuong-trinh-chuan-nganh-khoa-hoc-du-lieu-d2b79c.md) | Faculty of Mathematics and Computer Science - Ngành Khoa học dữ liệu | https://www.math.hcmus.edu.vn/en/dao-tao-dai-hoc/chuong-trinh-chuan/nganh-khoa-hoc-du-lieu |
| <!-- file: database/UniInfo/math/en-dao-tao-dai-hoc-chuong-trinh-chuan-nganh-thong-ke-6ea777.md -->[math/en-dao-tao-dai-hoc-chuong-trinh-chuan-nganh-thong-ke-6ea777.md](../../../database/UniInfo/math/en-dao-tao-dai-hoc-chuong-trinh-chuan-nganh-thong-ke-6ea777.md) | Faculty of Mathematics and Computer Science - Ngành Thống kê | https://www.math.hcmus.edu.vn/en/dao-tao-dai-hoc/chuong-trinh-chuan/nganh-thong-ke |
| <!-- file: database/UniInfo/math/en-dao-tao-dai-hoc-chuong-trinh-chuan-nganh-toan-hoc-c1e543.md -->[math/en-dao-tao-dai-hoc-chuong-trinh-chuan-nganh-toan-hoc-c1e543.md](../../../database/UniInfo/math/en-dao-tao-dai-hoc-chuong-trinh-chuan-nganh-toan-hoc-c1e543.md) | Faculty of Mathematics and Computer Science - Ngành Toán học | https://www.math.hcmus.edu.vn/en/dao-tao-dai-hoc/chuong-trinh-chuan/nganh-toan-hoc |
| <!-- file: database/UniInfo/math/en-dao-tao-dai-hoc-chuong-trinh-chuan-nganh-toan-tin-e82194.md -->[math/en-dao-tao-dai-hoc-chuong-trinh-chuan-nganh-toan-tin-e82194.md](../../../database/UniInfo/math/en-dao-tao-dai-hoc-chuong-trinh-chuan-nganh-toan-tin-e82194.md) | Faculty of Mathematics and Computer Science - Ngành Toán tin | https://www.math.hcmus.edu.vn/en/dao-tao-dai-hoc/chuong-trinh-chuan/nganh-toan-tin |
| <!-- file: database/UniInfo/math/en-dao-tao-dai-hoc-chuong-trinh-chuan-nganh-toan-ung-dung-e7d5ff.md -->[math/en-dao-tao-dai-hoc-chuong-trinh-chuan-nganh-toan-ung-dung-e7d5ff.md](../../../database/UniInfo/math/en-dao-tao-dai-hoc-chuong-trinh-chuan-nganh-toan-ung-dung-e7d5ff.md) | Faculty of Mathematics and Computer Science - Ngành Toán ứng dụng | https://www.math.hcmus.edu.vn/en/dao-tao-dai-hoc/chuong-trinh-chuan/nganh-toan-ung-dung |
| <!-- file: database/UniInfo/math/en-dao-tao-dai-hoc-chuong-trinh-tcta-nganh-khoa-hoc-du-lieu-5c2f59.md -->[math/en-dao-tao-dai-hoc-chuong-trinh-tcta-nganh-khoa-hoc-du-lieu-5c2f59.md](../../../database/UniInfo/math/en-dao-tao-dai-hoc-chuong-trinh-tcta-nganh-khoa-hoc-du-lieu-5c2f59.md) | Faculty of Mathematics and Computer Science - Ngành Khoa học dữ liệu | https://www.math.hcmus.edu.vn/en/dao-tao-dai-hoc/chuong-trinh-tcta/nganh-khoa-hoc-du-lieu |
| <!-- file: database/UniInfo/math/en-dao-tao-dai-hoc-chuong-trinh-tcta-nganh-toan-tin-206680.md -->[math/en-dao-tao-dai-hoc-chuong-trinh-tcta-nganh-toan-tin-206680.md](../../../database/UniInfo/math/en-dao-tao-dai-hoc-chuong-trinh-tcta-nganh-toan-tin-206680.md) | Faculty of Mathematics and Computer Science - Ngành Toán tin | https://www.math.hcmus.edu.vn/en/dao-tao-dai-hoc/chuong-trinh-tcta/nganh-toan-tin |
| <!-- file: database/UniInfo/math/en-dao-tao-dai-hoc-chuong-trinh-tcta-nganh-toan-ung-dung-243d3b.md -->[math/en-dao-tao-dai-hoc-chuong-trinh-tcta-nganh-toan-ung-dung-243d3b.md](../../../database/UniInfo/math/en-dao-tao-dai-hoc-chuong-trinh-tcta-nganh-toan-ung-dung-243d3b.md) | Faculty of Mathematics and Computer Science - Ngành Toán ứng dụng | https://www.math.hcmus.edu.vn/en/dao-tao-dai-hoc/chuong-trinh-tcta/nganh-toan-ung-dung |
| <!-- file: database/UniInfo/math/en-gioi-thieu-doi-ngu-chuyen-mon-3e8290.md -->[math/en-gioi-thieu-doi-ngu-chuyen-mon-3e8290.md](../../../database/UniInfo/math/en-gioi-thieu-doi-ngu-chuyen-mon-3e8290.md) | Faculty of Mathematics and Computer Science - Đội ngũ chuyên môn | https://www.math.hcmus.edu.vn/en/gioi-thieu/doi-ngu-chuyen-mon |
| <!-- file: database/UniInfo/math/gioi-thieu-bcn-khoa-bo-mon-cdcc75.md -->[math/gioi-thieu-bcn-khoa-bo-mon-cdcc75.md](../../../database/UniInfo/math/gioi-thieu-bcn-khoa-bo-mon-cdcc75.md) | Khoa Toán - Tin học - Ban chủ nhiệm Khoa và Bộ môn | https://www.math.hcmus.edu.vn/gioi-thieu/bcn-khoa-bo-mon |
| <!-- file: database/UniInfo/math/gioi-thieu-bo-phan-ho-tro-812a46.md -->[math/gioi-thieu-bo-phan-ho-tro-812a46.md](../../../database/UniInfo/math/gioi-thieu-bo-phan-ho-tro-812a46.md) | Khoa Toán - Tin học - Bộ phận hỗ trợ | https://www.math.hcmus.edu.vn/gioi-thieu/bo-phan-ho-tro |
| <!-- file: database/UniInfo/math/gioi-thieu-c4ae36.md -->[math/gioi-thieu-c4ae36.md](../../../database/UniInfo/math/gioi-thieu-c4ae36.md) | Khoa Toán - Tin học - Giới thiệu | https://www.math.hcmus.edu.vn/gioi-thieu |
| <!-- file: database/UniInfo/math/gioi-thieu-doi-ngu-chuyen-mon-9b4abb.md -->[math/gioi-thieu-doi-ngu-chuyen-mon-9b4abb.md](../../../database/UniInfo/math/gioi-thieu-doi-ngu-chuyen-mon-9b4abb.md) | Khoa Toán - Tin học - Đội ngũ chuyên môn | https://www.math.hcmus.edu.vn/gioi-thieu/doi-ngu-chuyen-mon |
| <!-- file: database/UniInfo/math/gioi-thieu-hoi-dong-khoa-817230.md -->[math/gioi-thieu-hoi-dong-khoa-817230.md](../../../database/UniInfo/math/gioi-thieu-hoi-dong-khoa-817230.md) | Khoa Toán - Tin học - Hội đồng Khoa | https://www.math.hcmus.edu.vn/gioi-thieu/hoi-dong-khoa |
| <!-- file: database/UniInfo/math/gioi-thieu-lich-su-khoa-f46495.md -->[math/gioi-thieu-lich-su-khoa-f46495.md](../../../database/UniInfo/math/gioi-thieu-lich-su-khoa-f46495.md) | Khoa Toán - Tin học - Lịch sử hình thành và phát triển | https://www.math.hcmus.edu.vn/gioi-thieu/lich-su-khoa |
| <!-- file: database/UniInfo/math/gioi-thieu-logo-khoa-8f0179.md -->[math/gioi-thieu-logo-khoa-8f0179.md](../../../database/UniInfo/math/gioi-thieu-logo-khoa-8f0179.md) | Khoa Toán - Tin học - Biểu tượng Khoa | https://www.math.hcmus.edu.vn/gioi-thieu/logo-khoa |
| <!-- file: database/UniInfo/math/gioi-thieu-mot-so-tu-lieu-ve-khoa-2-t-c3-a0i-nguy-c3-aan-470-quy-e1-ba-bft-c4-91-d48a5a.md -->[math/gioi-thieu-mot-so-tu-lieu-ve-khoa-2-t-c3-a0i-nguy-c3-aan-470-quy-e1-ba-bft-c4-91-d48a5a.md](../../../database/UniInfo/math/gioi-thieu-mot-so-tu-lieu-ve-khoa-2-t-c3-a0i-nguy-c3-aan-470-quy-e1-ba-bft-c4-91-d48a5a.md) | Khoa Toán - Tin học - Quyết định năm 1995 điều động cán bộ từ Khoa Toán sang thành lập Khoa Công nghệ thông ti | https://www.math.hcmus.edu.vn/gioi-thieu/mot-so-tu-lieu-ve-khoa/2-t%C3%A0i-nguy%C3%AAn/470-quy%E1%BA%BFt-%C4%91%E1%BB%8Bnh-n%C4%83m-1995-%C4%91i%E1%BB%81u-%C4%91%E1%BB%99ng-c%C3%A1n-b%E1%BB%99-t%E1%BB%AB-khoa-to%C3%A1n-sang-th%C3%A0nh-l%E1%BA%ADp-khoa-c%C3%B4ng-ngh%E1%BB%87-th%C3%B4ng-tin |
| <!-- file: database/UniInfo/math/gioi-thieu-mot-so-tu-lieu-ve-khoa-20-t-e1-bb-95-ch-e1-bb-a9c-51-b-c3-a0i-vi-e1-b-94ab28.md -->[math/gioi-thieu-mot-so-tu-lieu-ve-khoa-20-t-e1-bb-95-ch-e1-bb-a9c-51-b-c3-a0i-vi-e1-b-94ab28.md](../../../database/UniInfo/math/gioi-thieu-mot-so-tu-lieu-ve-khoa-20-t-e1-bb-95-ch-e1-bb-a9c-51-b-c3-a0i-vi-e1-b-94ab28.md) | Khoa Toán - Tin học - Người cán bộ quân quản năm xưa | https://www.math.hcmus.edu.vn/gioi-thieu/mot-so-tu-lieu-ve-khoa/20-t%E1%BB%95-ch%E1%BB%A9c/51-b%C3%A0i-vi%E1%BA%BFt-v%E1%BB%81-gs-tskh-nguy%E1%BB%85n-cang |
| <!-- file: database/UniInfo/math/gioi-thieu-mot-so-tu-lieu-ve-khoa-780f47.md -->[math/gioi-thieu-mot-so-tu-lieu-ve-khoa-780f47.md](../../../database/UniInfo/math/gioi-thieu-mot-so-tu-lieu-ve-khoa-780f47.md) | Khoa Toán - Tin học - Tư liệu về Khoa | https://www.math.hcmus.edu.vn/gioi-thieu/mot-so-tu-lieu-ve-khoa |
| <!-- file: database/UniInfo/math/home-0c72ee.md -->[math/home-0c72ee.md](../../../database/UniInfo/math/home-0c72ee.md) | Khoa Toán - Tin học - Trang chủ | https://www.math.hcmus.edu.vn/ |
| <!-- file: database/UniInfo/math/html-cam-nang-tra-cuu-hoc-phan-html-b8862b.md -->[math/html-cam-nang-tra-cuu-hoc-phan-html-b8862b.md](../../../database/UniInfo/math/html-cam-nang-tra-cuu-hoc-phan-html-b8862b.md) | Cẩm nang tra cứu học phần \| CTĐT Khóa 2025 | https://www.math.hcmus.edu.vn/html/cam-nang-tra-cuu-hoc-phan.html |
| <!-- file: database/UniInfo/math/html-tuyen-sinh-dai-hoc-2026-html-5cb0f2.md -->[math/html-tuyen-sinh-dai-hoc-2026-html-5cb0f2.md](../../../database/UniInfo/math/html-tuyen-sinh-dai-hoc-2026-html-5cb0f2.md) | Tuyển sinh đại học 2026 - Khoa Toán - Tin học | https://www.math.hcmus.edu.vn/html/tuyen_sinh_dai_hoc_2026.html |
| <!-- file: database/UniInfo/math/nghien-cuu-6b5aad.md -->[math/nghien-cuu-6b5aad.md](../../../database/UniInfo/math/nghien-cuu-6b5aad.md) | Khoa Toán - Tin học - Nghiên cứu | https://www.math.hcmus.edu.vn/nghien-cuu |
| <!-- file: database/UniInfo/math/nghien-cuu-cong-trinh-nghien-cuu-a5f79a.md -->[math/nghien-cuu-cong-trinh-nghien-cuu-a5f79a.md](../../../database/UniInfo/math/nghien-cuu-cong-trinh-nghien-cuu-a5f79a.md) | Khoa Toán - Tin học - Công trình nghiên cứu | https://www.math.hcmus.edu.vn/nghien-cuu/cong-trinh-nghien-cuu |
| <!-- file: database/UniInfo/math/nghien-cuu-huong-nghien-cuu-c37dfc.md -->[math/nghien-cuu-huong-nghien-cuu-c37dfc.md](../../../database/UniInfo/math/nghien-cuu-huong-nghien-cuu-c37dfc.md) | Khoa Toán - Tin học - Hướng/nhóm nghiên cứu | https://www.math.hcmus.edu.vn/nghien-cuu/huong-nghien-cuu |
| <!-- file: database/UniInfo/math/tin-tuc-1437-ct-hn-xac-suat-thong-ke-ky-nguyen-so-ae63db.md -->[math/tin-tuc-1437-ct-hn-xac-suat-thong-ke-ky-nguyen-so-ae63db.md](../../../database/UniInfo/math/tin-tuc-1437-ct-hn-xac-suat-thong-ke-ky-nguyen-so-ae63db.md) | Khoa Toán - Tin học - Chương trình Hội nghị: Xác suất và Thống kê trong kỷ nguyên số | https://www.math.hcmus.edu.vn/tin-tuc/1437-ct-hn-xac-suat-thong-ke-ky-nguyen-so |
| <!-- file: database/UniInfo/math/tin-tuc-1438-hnkh15-chuong-trinh-773af5.md -->[math/tin-tuc-1438-hnkh15-chuong-trinh-773af5.md](../../../database/UniInfo/math/tin-tuc-1438-hnkh15-chuong-trinh-773af5.md) | Khoa Toán - Tin học - Chương trình Hội nghị Khoa học lần thứ 15 – Tiểu ban Toán – Tin học | https://www.math.hcmus.edu.vn/tin-tuc/1438-hnkh15-chuong-trinh |
| <!-- file: database/UniInfo/math/tin-tuc-1441-th-c3-b4ng-b-c3-a1o-t-e1-bb-95-ch-e1-bb-a9c-l-e1-bb-85-trao-b-e1-ba-8486db.md -->[math/tin-tuc-1441-th-c3-b4ng-b-c3-a1o-t-e1-bb-95-ch-e1-bb-a9c-l-e1-bb-85-trao-b-e1-ba-8486db.md](../../../database/UniInfo/math/tin-tuc-1441-th-c3-b4ng-b-c3-a1o-t-e1-bb-95-ch-e1-bb-a9c-l-e1-bb-85-trao-b-e1-ba-8486db.md) | Khoa Toán - Tin học - Thông báo tổ chức Lễ trao bằng tốt nghiệp Cử nhân Khoa Toán - Tin học năm 2026 | https://www.math.hcmus.edu.vn/tin-tuc/1441-th%C3%B4ng-b%C3%A1o-t%E1%BB%95-ch%E1%BB%A9c-l%E1%BB%85-trao-b%E1%BA%B1ng-t%E1%BB%91t-nghi%E1%BB%87p-khoa-to%C3%A1n-tin-h%E1%BB%8Dc-n%C4%83m-2026 |
| <!-- file: database/UniInfo/math/tin-tuc-1443-khoa-to-c3-a1n-e2-80-93-tin-h-e1-bb-8dc-v-c3-a0-viasm-th-c3-bac-c4--80b6f8.md -->[math/tin-tuc-1443-khoa-to-c3-a1n-e2-80-93-tin-h-e1-bb-8dc-v-c3-a0-viasm-th-c3-bac-c4--80b6f8.md](../../../database/UniInfo/math/tin-tuc-1443-khoa-to-c3-a1n-e2-80-93-tin-h-e1-bb-8dc-v-c3-a0-viasm-th-c3-bac-c4--80b6f8.md) | Khoa Toán - Tin học - Khoa Toán – Tin học và VIASM thúc đẩy hợp tác đào tạo tiến sĩ xuất sắc | https://www.math.hcmus.edu.vn/tin-tuc/1443-khoa-to%C3%A1n-%E2%80%93-tin-h%E1%BB%8Dc-v%C3%A0-viasm-th%C3%BAc-%C4%91%E1%BA%A9y-h%E1%BB%A3p-t%C3%A1c-%C4%91%C3%A0o-t%E1%BA%A1o-ti%E1%BA%BFn-s%C4%A9-xu%E1%BA%A5t-s%E1%BA%AFc |
