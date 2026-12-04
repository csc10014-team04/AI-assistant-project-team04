# Bảng đối chiếu file và định nghĩa

[Về mục lục](README.md)

Sinh bởi `tools/build.py`, script dừng nếu thiếu ghi chú cho file hoặc định nghĩa.

- File được git theo dõi (không tính chính handbook): **387**
- Định nghĩa `class`/`def` dò bằng `ast`: **2423** (mã sản phẩm và công cụ: 1318, trong file test: 1105)
- Mục viết tay đủ 4 trường cho mã sản phẩm và công cụ: **1318/1318**
- Mục trong file test viết tay: **23**; còn lại dựng tự động từ mã

## 1. File

| File | Tài liệu | Số định nghĩa |
|---|---|---|
| `.gitattributes` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#gitattributes) | 0 |
| `.github/workflows/build_android.yml` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#github-workflows-build_android-yml) | 0 |
| `.gitignore` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#gitignore) | 0 |
| `AGENTS.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#agents-md) | 0 |
| `QA  docs/BE_QA.md` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-be_qa-md) | 0 |
| `QA  docs/FE_QA.md` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-fe_qa-md) | 0 |
| `QA  docs/QA_Guide.md` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-qa_guide-md) | 0 |
| `QA  docs/QA_README.md` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-qa_readme-md) | 0 |
| `QA  docs/QA_Report.md` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-qa_report-md) | 0 |
| `QA  docs/QA_Test_Summary_Report.pdf` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-qa_test_summary_report-pdf) | 0 |
| `QA  docs/SLO_Report_Draft.docx` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-slo_report_draft-docx) | 0 |
| `QA  docs/SLO_Report_Official_EN.docx` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-slo_report_official_en-docx) | 0 |
| `QA  docs/SLO_Report_Team_VI.docx` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-slo_report_team_vi-docx) | 0 |
| `QA  docs/Simulation_Evaluation_Test_Team04.pdf` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-simulation_evaluation_test_team04-pdf) | 0 |
| `QA  docs/api_check_results.json` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-api_check_results-json) | 0 |
| `QA  docs/api_checks.py` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-api_checks-py) | 10 |
| `QA  docs/bench_results.json` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-bench_results-json) | 0 |
| `QA  docs/db_checks.py` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-db_checks-py) | 5 |
| `QA  docs/kb_quality.py` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-kb_quality-py) | 9 |
| `QA  docs/kb_quality_results.json` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-kb_quality_results-json) | 0 |
| `QA  docs/kb_sample_for_review.csv` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-kb_sample_for_review-csv) | 0 |
| `QA  docs/last_run/nlu_llm_runs.json` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-last_run-nlu_llm_runs-json) | 0 |
| `QA  docs/locustfile.py` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-locustfile-py) | 4 |
| `QA  docs/proof of test and bugs/RAG.png` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-proof-of-test-and-bugs-rag-png) | 0 |
| `QA  docs/proof of test and bugs/data quality.png` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-proof-of-test-and-bugs-data-quality-png) | 0 |
| `QA  docs/proof of test and bugs/deadline phải là vàng nhưng lưu dạng task tím.png` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-proof-of-test-and-bugs-deadline-ph-u1ea3i-l-xe0-v-xe0ng-nh-u01b0ng-l-u01b0u-d-u1ea1ng-task-t-xedm-png) | 0 |
| `QA  docs/proof of test and bugs/dđể sau 1h test prompt lại thì AI bận và không đọc được event nữa.png` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-proof-of-test-and-bugs-d-u0111-u1ec3-sau-1h-test-prompt-l-u1ea1i-th-xec-ai-b-u1eadn-v-xe0-kh-xf4ng-u0111-u1ecdc-u0111-u01b0-u1ee3c-event-n-u1eefa-png) | 0 |
| `QA  docs/proof of test and bugs/encrypt.png` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-proof-of-test-and-bugs-encrypt-png) | 0 |
| `QA  docs/proof of test and bugs/giao diện chat thoả điều kiện.png` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-proof-of-test-and-bugs-giao-di-u1ec7n-chat-tho-u1ea3-u0111i-u1ec1u-ki-u1ec7n-png) | 0 |
| `QA  docs/proof of test and bugs/giao diện có địa chỉ server (xoá khi deploy).png` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-proof-of-test-and-bugs-giao-di-u1ec7n-c-xf3-u0111-u1ecba-ch-u1ec9-server-xo-xe1-khi-deploy-png) | 0 |
| `QA  docs/proof of test and bugs/không upload được file png.png` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-proof-of-test-and-bugs-kh-xf4ng-upload-u0111-u01b0-u1ee3c-file-png-png) | 0 |
| `QA  docs/proof of test and bugs/lỗi connect server (thường xuyên).png` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-proof-of-test-and-bugs-l-u1ed7i-connect-server-th-u01b0-u1eddng-xuy-xean-png) | 0 |
| `QA  docs/proof of test and bugs/parser.png` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-proof-of-test-and-bugs-parser-png) | 0 |
| `QA  docs/proof of test and bugs/split_task .png` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-proof-of-test-and-bugs-split_task-png) | 0 |
| `QA  docs/proof of test and bugs/vẫn check được conflict khi AI bận.png` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-proof-of-test-and-bugs-v-u1eabn-check-u0111-u01b0-u1ee3c-conflict-khi-ai-b-u1eadn-png) | 0 |
| `QA  docs/proof of test and bugs/Độ chính xác bộ phân tích câu lệnh.png` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-proof-of-test-and-bugs-u0110-u1ed9-ch-xednh-x-xe1c-b-u1ed9-ph-xe2n-t-xedch-c-xe2u-l-u1ec7nh-png) | 0 |
| `QA  docs/proof of test and bugs/độ trễ.png` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-proof-of-test-and-bugs-u0111-u1ed9-tr-u1ec5-png) | 0 |
| `QA  docs/real_user_prompts.jsonl` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-real_user_prompts-jsonl) | 0 |
| `QA  docs/repro_clarification_deadlock.py` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-repro_clarification_deadlock-py) | 2 |
| `QA  docs/requirements-qa.txt` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-requirements-qa-txt) | 0 |
| `QA  docs/run_qa.ps1` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-run_qa-ps1) | 0 |
| `QA  docs/slo_1user_exceptions.csv` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-slo_1user_exceptions-csv) | 0 |
| `QA  docs/slo_1user_failures.csv` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-slo_1user_failures-csv) | 0 |
| `QA  docs/slo_1user_stats.csv` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-slo_1user_stats-csv) | 0 |
| `QA  docs/slo_1user_stats_history.csv` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-slo_1user_stats_history-csv) | 0 |
| `QA  docs/slo_sim_exceptions.csv` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-slo_sim_exceptions-csv) | 0 |
| `QA  docs/slo_sim_failures.csv` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-slo_sim_failures-csv) | 0 |
| `QA  docs/slo_sim_stats.csv` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-slo_sim_stats-csv) | 0 |
| `QA  docs/slo_sim_stats_history.csv` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#qa-docs-slo_sim_stats_history-csv) | 0 |
| `README.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#readme-md) | 0 |
| `database/README.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#database-readme-md) | 0 |
| `database/UniInfo/README.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#database-uniinfo-readme-md) | 0 |
| `database/UniInfo/fbb/bo-mon-html-493af8.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/boston-biopharma-research-center-tuyen-dung-html-2f3905.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/buoi-gioi-thieu-va-phong-van-voi-dai-hoc-thanh-hoa-dai-loan-html-0d9379.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/buoi-seminar-hoc-thuat-va-gioi-thieu-dai-hoc-quoc-gia-chonnam-han-quoc-html-84728c.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/call-for-applications-ms-phd-and-integrated-phd-positions-in-medical-research-ce-df03c0.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/camellia-nganiana-nguyen-phi-1790737039-html-9052f9.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/chuong-trinh-tuyen-dung-heineken-vietnam-nextgen-2027-supply-chain-html-c4e4e5.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/co-hoi-nghe-nghiep-nganh-sinh-hoc-cnsh-html-efee67.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/dao-tao-sau-dai-hoc-html-7dc0b5.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/dtdh-cnsh-ctda-gioi-thieu-chung-html-e592eb.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/dtdh-cnsh-gioi-thieu-chung-html-cdadf4.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/dtdh-cong-nghe-sinh-hoc-html-269b31.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/dtdh-cong-nghe-sinh-hoc-tang-cuong-tieng-anh-html-76f5ce.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/dtdh-sh-ctda-gioi-thieu-chung-html-6b0aec.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/dtdh-sh-gioi-thieu-chung105-html-964e25.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/dtdh-sinh-hoc-html-913889.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/dtdh-sinh-hoc-tang-cuong-tieng-anh-html-f4aa41.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/gioi-thieu-html-ed7c40.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/gioi-thieu-tuyen-sinh-html-37fa5f.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/hm-clause-internship-program-1777367720-html-98806a.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/home-0e26b0.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/home-173962.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/le-trao-hoc-bong-dong-manh-nam-2026-lan-toa-tinh-than-dong-hanh-va-tiep-suc-sinh-d5f165.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/lich-bao-ve-khoa-luan-tot-nghiep-chuong-trinh-de-an-hoc-ky-2-nam-hoc-2025-2026-h-316252.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/lien-he-html-be7aa1.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/nghien-cuu-hop-tac-html-9c04f4.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/nguoi-hoc-html-ebf416.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/phong-thi-nghiem-html-d30124.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/quy-trinh-viet-thu-gioi-thieu-tu-khoa-sinh-hoc-cong-nghe-sinh-hoc-html-e3abe7.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/suc-khoe-va-co-cuoc-song-tot-html-b49b00.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/thoi-khoa-bieu-hoc-ky-1-2025-2026-chuong-trinh-chuan-html-058050.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/thoi-khoa-bieu-hoc-ky-1-2025-2026-chuong-trinh-de-an-html-69cc72.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/thoi-khoa-bieu-hoc-ky-1-2026-2027-chuong-trinh-chuan-html-082eb1.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/thoi-khoa-bieu-hoc-ky-2-2024-2025-chuong-trinh-chuan-html-483a98.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/thoi-khoa-bieu-hoc-ky-2-2025-2026-chuong-trinh-chuan-html-bcdd7e.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/thoi-khoa-bieu-hoc-ky-2-2025-2026-chuong-trinh-de-an-html-944251.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/thoi-khoa-bieu-hoc-ky-3-2025-2026-chuong-trinh-de-an-html-0a3618.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/tin-tuc-html-9916c6.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/ve-khoa-sinh-hoc-cong-nghe-sinh-hoc-html-a18c05.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fbb/xoa-ngheo-html-73725e.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/about-staff-handbook-b26820.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/dai-hoc-c61202.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/dai-hoc-chat-luong-cao-410da9.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/dai-hoc-chuong-trinh-chuan-8bf9c1.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/dai-hoc-chuong-trinh-tien-tien-63cfbd.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/dai-hoc-chuong-trinh-tien-tien-chat-luong-e80ac5.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/dai-hoc-chuong-trinh-tien-tien-chuong-trinh-99fd41.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/dai-hoc-chuong-trinh-tien-tien-ho-tro-2d8e7e.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/dai-hoc-chuong-trinh-tien-tien-thuc-tap-ea1976.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/dai-hoc-cu-nhan-tai-nang-5cf3de.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/dai-hoc-thong-tin-mon-hoc-46e23b.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/dai-hoc-tri-tue-nhan-tao-a43776.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/dao-tao-lien-thong-mon-hoc-2a8cad.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/gioi-thieu-bcn-khoa-fbce86.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/gioi-thieu-bo-phan-ho-tro-72b189.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/gioi-thieu-chung-fa89e7.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/gioi-thieu-co-so-vat-chat-321292.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/gioi-thieu-hop-tac-doanh-nghiep-116b23.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/gioi-thieu-thong-tin-doi-ngu-02cc82.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/home-4edf0d.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/nghien-cuu-cong-bo-khoa-hoc-4e79e7.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/nghien-cuu-cong-trinh-khoa-hoc-d0c6e1.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/nghien-cuu-nhom-nghien-cuu-3c0008.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/nghien-cuu-thanh-tich-nckh-66985b.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/sau-dai-hoc-ae7be0.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/sau-dai-hoc-chuong-trinh-viet-phap-9a816b.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/sau-dai-hoc-giang-vien-b59f8a.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/sau-dai-hoc-thong-tin-mon-hoc-aa694d.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/sinh-vien-bang-vang-thanh-tich-12d5e1.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/sinh-vien-hoat-dong-766d2f.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/sinh-vien-thanh-tich-sinh-vien-0ce977.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/tin-tuc-c-thanh-tich-sinh-vien-e15082.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/tin-tuc-d-bang-vang-thanh-tich-khoa-cong-nghe-thong-tin-nam-hoc-2022-2023-9ac1c8.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/tin-tuc-d-bang-vang-thanh-tich-nam-hoc-2023-2024-3dd2f9.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/tin-tuc-d-bang-vang-thanh-tich-sinh-vien-khoa-cong-nghe-thong-tin-nam-hoc-2024-2-5bd4ec.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/tin-tuc-d-chuc-mung-nhom-sinh-vien-chuong-trinh-chat-luong-cao-cua-fithcmus-da-c-fce13a.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/tin-tuc-d-chuc-mung-nhom-sinh-vien-chuong-trinh-chinh-quy-cua-fithcmus-da-co-de--7c15d4.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/tin-tuc-d-chuc-mung-nhom-sinh-vien-chuong-trinh-tien-tien-cua-fithcmus-da-co-de--7b9b57.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/tin-tuc-d-chuc-mung-nhom-sinh-vien-chuong-trinh-tri-tue-nhan-tao-cua-fithcmus-da-9e04de.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/tin-tuc-d-chuc-mung-sinh-vien-chuong-trinh-cu-nhan-tai-nang-cua-fithcmus-da-co-c-44b34b.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/tin-tuc-d-chuc-mung-sinh-vien-chuong-trinh-cu-nhan-tai-nang-cua-fithcmus-da-co-c-b8dee5.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/tin-tuc-d-chuc-mung-thanh-tich-cua-sinh-vien-khoa-cong-nghe-thong-tin-tai-ky-thi-9e4d5d.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/tin-tuc-d-doi-tuyen-khoa-cong-nghe-thong-tin-dat-thanh-tich-xuat-sac-tai-olympic-8882e0.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/tin-tuc-d-tu-hao-thanh-tich-cua-hcmus-atcoder-tai-vong-chung-ket-icpc-world-fina-ead0ab.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/tuyen-sinh-dai-hoc-62da55.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/tuyen-sinh-dai-hoc-hoc-bong-2026-8fc87a.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/fit/tuyen-sinh-dai-hoc-thong-bao-8e1ee2.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/hcmus/category-dao-tao-78c278.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/hcmus/category-dao-tao-dai-hoc-chuong-trinh-dao-tao-dai-hoc-b1510c.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/hcmus/category-dao-tao-dai-hoc-thong-tin-danh-cho-sinh-vien-912dc2.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/hcmus/category-dao-tao-dao-tao-tu-xa-0ec66e.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/hcmus/category-dao-tao-sau-dai-hoc-chuong-trinh-dao-tao-sau-dai-hoc-33eaf3.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/hcmus/chuong-trinh-dao-tao-trinh-do-dai-hoc-khoa-2024-0ca6b0.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/hcmus/chuong-trinh-ket-noi-dao-tao-nganh-kinh-te-dat-dai-giua-truong-dai-hoc-khoa-hoc--472791.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/hcmus/co-cau-to-chuc-va-doi-ngu-quan-tri-8a66f9.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/hcmus/danh-ba-dien-thoai-noi-bo-829dd4.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/hcmus/dhqg-tp-hcm-va-cac-don-vi-thanh-vien-71e91a.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/hcmus/he-thong-nhan-dien-thuong-hieu-589bac.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/hcmus/hinh-thanh-va-phat-trien-bd1c40.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/hcmus/hoi-dong-khoa-hoc-va-dao-tao-be1df5.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/hcmus/home-f7bd75.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/hcmus/khoa-vien-9e2dad.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/hcmus/phong-chuc-nang-e3bb2d.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/hcmus/postech-call-for-2026-postech-summer-program-research-intensive-1eea72.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/hcmus/thong-bao-buoi-noi-chuyen-gioi-thieu-chuong-trinh-vef-2-0-hoc-ky-fall-2027-878cf2.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/hcmus/thong-bao-nop-ho-so-xet-tot-nghiep-dai-hoc-he-chinh-quy-cac-chuong-trinh-cho-cac-8fa67f.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/index.json` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#database-uniinfo-index-json) | 0 |
| `database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-chuan-682271.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-chuan-nganh-khoa-hoc-du-lieu-532ddd.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-chuan-nganh-thong-ke-635940.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-chuan-nganh-toan-hoc-295924.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-chuan-nganh-toan-tin-4800ab.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-chuan-nganh-toan-ung-dung-0c68be.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-cntn-0b5566.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-tcta-3dbc51.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-tcta-nganh-khoa-hoc-du-lieu-e32e7d.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-tcta-nganh-toan-tin-a58f6c.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/dao-tao-dai-hoc-chuong-trinh-tcta-nganh-toan-ung-dung-8627ed.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/en-dao-tao-dai-hoc-chuong-trinh-chuan-nganh-khoa-hoc-du-lieu-d2b79c.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/en-dao-tao-dai-hoc-chuong-trinh-chuan-nganh-thong-ke-6ea777.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/en-dao-tao-dai-hoc-chuong-trinh-chuan-nganh-toan-hoc-c1e543.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/en-dao-tao-dai-hoc-chuong-trinh-chuan-nganh-toan-tin-e82194.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/en-dao-tao-dai-hoc-chuong-trinh-chuan-nganh-toan-ung-dung-e7d5ff.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/en-dao-tao-dai-hoc-chuong-trinh-tcta-nganh-khoa-hoc-du-lieu-5c2f59.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/en-dao-tao-dai-hoc-chuong-trinh-tcta-nganh-toan-tin-206680.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/en-dao-tao-dai-hoc-chuong-trinh-tcta-nganh-toan-ung-dung-243d3b.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/en-gioi-thieu-doi-ngu-chuyen-mon-3e8290.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/gioi-thieu-bcn-khoa-bo-mon-cdcc75.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/gioi-thieu-bo-phan-ho-tro-812a46.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/gioi-thieu-c4ae36.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/gioi-thieu-doi-ngu-chuyen-mon-9b4abb.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/gioi-thieu-hoi-dong-khoa-817230.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/gioi-thieu-lich-su-khoa-f46495.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/gioi-thieu-logo-khoa-8f0179.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/gioi-thieu-mot-so-tu-lieu-ve-khoa-2-t-c3-a0i-nguy-c3-aan-470-quy-e1-ba-bft-c4-91-d48a5a.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/gioi-thieu-mot-so-tu-lieu-ve-khoa-20-t-e1-bb-95-ch-e1-bb-a9c-51-b-c3-a0i-vi-e1-b-94ab28.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/gioi-thieu-mot-so-tu-lieu-ve-khoa-780f47.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/home-0c72ee.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/html-cam-nang-tra-cuu-hoc-phan-html-b8862b.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/html-tuyen-sinh-dai-hoc-2026-html-5cb0f2.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/nghien-cuu-6b5aad.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/nghien-cuu-cong-trinh-nghien-cuu-a5f79a.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/nghien-cuu-huong-nghien-cuu-c37dfc.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/tin-tuc-1437-ct-hn-xac-suat-thong-ke-ky-nguyen-so-ae63db.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/tin-tuc-1438-hnkh15-chuong-trinh-773af5.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/tin-tuc-1441-th-c3-b4ng-b-c3-a1o-t-e1-bb-95-ch-e1-bb-a9c-l-e1-bb-85-trao-b-e1-ba-8486db.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/math/tin-tuc-1443-khoa-to-c3-a1n-e2-80-93-tin-h-e1-bb-8dc-v-c3-a0-viasm-th-c3-bac-c4--80b6f8.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#uniinfo) | 0 |
| `database/UniInfo/structured/achievements.json` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#database-uniinfo-structured-achievements-json) | 0 |
| `database/UniInfo/structured/departments.json` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#database-uniinfo-structured-departments-json) | 0 |
| `database/UniInfo/structured/faculties.json` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#database-uniinfo-structured-faculties-json) | 0 |
| `database/UniInfo/structured/lecturers.json` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#database-uniinfo-structured-lecturers-json) | 0 |
| `database/UniInfo/structured/programs.json` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#database-uniinfo-structured-programs-json) | 0 |
| `database/user_data/.gitignore` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#database-user_data-gitignore) | 0 |
| `database/user_data/README.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#database-user_data-readme-md) | 0 |
| `database/user_data/samples/timetable_sample.csv` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#database-user_data-samples-timetable_sample-csv) | 0 |
| `docs/ACADEMIC_QNA_SEARCH_MATRIX.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#docs-academic_qna_search_matrix-md) | 0 |
| `docs/BE_feedback/Harry_audit_fixes_for_Lam.txt` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#docs-be_feedback-harry_audit_fixes_for_lam-txt) | 0 |
| `docs/Database_and_AI_Host_Code_Guide.docx` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#docs-database_and_ai_host_code_guide-docx) | 0 |
| `docs/Problem_analysis.pdf` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#docs-problem_analysis-pdf) | 0 |
| `docs/README.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#docs-readme-md) | 0 |
| `docs/RUN_AND_HEALTH_CHECK.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#docs-run_and_health_check-md) | 0 |
| `docs/SLO_team04.pdf` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#docs-slo_team04-pdf) | 0 |
| `docs/Subagent_Test_Generation_Prompt.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#docs-subagent_test_generation_prompt-md) | 0 |
| `docs/Tester_Code_Guide.docx` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#docs-tester_code_guide-docx) | 0 |
| `docs/UI_design_and_BE_integration.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#docs-ui_design_and_be_integration-md) | 0 |
| `docs/architecture.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#docs-architecture-md) | 0 |
| `docs/duties.pdf` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#docs-duties-pdf) | 0 |
| `requirements-endUser.txt` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#requirements-enduser-txt) | 0 |
| `requirements-fullStack.txt` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#requirements-fullstack-txt) | 0 |
| `scripts/check_readmes.py` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#scripts-check_readmes-py) | 4 |
| `sourceCode/AI-host/README.md` | [09-database-va-knowledge-base.md](reference/09-database-va-knowledge-base.md#sourcecode-ai-host-readme-md) | 0 |
| `sourceCode/BE/.dockerignore` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#sourcecode-be-dockerignore) | 0 |
| `sourceCode/BE/AGENTS.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#sourcecode-be-agents-md) | 0 |
| `sourceCode/BE/BE_team_task_description.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#sourcecode-be-be_team_task_description-md) | 0 |
| `sourceCode/BE/Dockerfile` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#sourcecode-be-dockerfile) | 0 |
| `sourceCode/BE/README.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#sourcecode-be-readme-md) | 0 |
| `sourceCode/BE/assets/schedule_query.puml` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#sourcecode-be-assets-schedule_query-puml) | 0 |
| `sourceCode/BE/assets/schedule_query.svg` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#sourcecode-be-assets-schedule_query-svg) | 0 |
| `sourceCode/BE/assets/scheduling_with_AI.puml` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#sourcecode-be-assets-scheduling_with_ai-puml) | 0 |
| `sourceCode/BE/assets/scheduling_with_AI.svg` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#sourcecode-be-assets-scheduling_with_ai-svg) | 0 |
| `sourceCode/BE/bench_results.json` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#sourcecode-be-bench_results-json) | 0 |
| `sourceCode/BE/data/academic_profiles/hcmus_fit_2026_2027.json` | [05-be-lich-va-nhap-lieu.md](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-data-academic_profiles-hcmus_fit_2026_2027-json) | 0 |
| `sourceCode/BE/data/academic_profiles/hcmus_fit_tcta.json` | [05-be-lich-va-nhap-lieu.md](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-data-academic_profiles-hcmus_fit_tcta-json) | 0 |
| `sourceCode/BE/database.py` | [01-be-nen-tang.md](reference/01-be-nen-tang.md#sourcecode-be-database-py) | 11 |
| `sourceCode/BE/feature_information_searching.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#sourcecode-be-feature_information_searching-md) | 0 |
| `sourceCode/BE/feature_scheduling_with_ai.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#sourcecode-be-feature_scheduling_with_ai-md) | 0 |
| `sourceCode/BE/feature_techniques_and_rag_guide.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#sourcecode-be-feature_techniques_and_rag_guide-md) | 0 |
| `sourceCode/BE/main.py` | [01-be-nen-tang.md](reference/01-be-nen-tang.md#sourcecode-be-main-py) | 14 |
| `sourceCode/BE/models.py` | [01-be-nen-tang.md](reference/01-be-nen-tang.md#sourcecode-be-models-py) | 43 |
| `sourceCode/BE/requirements-backend.txt` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#sourcecode-be-requirements-backend-txt) | 0 |
| `sourceCode/BE/routers/__init__.py` | [02-be-routers.md](reference/02-be-routers.md#sourcecode-be-routers-__init__-py) | 0 |
| `sourceCode/BE/routers/assistant.py` | [02-be-routers.md](reference/02-be-routers.md#sourcecode-be-routers-assistant-py) | 8 |
| `sourceCode/BE/routers/auth.py` | [02-be-routers.md](reference/02-be-routers.md#sourcecode-be-routers-auth-py) | 23 |
| `sourceCode/BE/routers/events.py` | [02-be-routers.md](reference/02-be-routers.md#sourcecode-be-routers-events-py) | 19 |
| `sourceCode/BE/routers/ingestion.py` | [02-be-routers.md](reference/02-be-routers.md#sourcecode-be-routers-ingestion-py) | 25 |
| `sourceCode/BE/routers/oauth.py` | [02-be-routers.md](reference/02-be-routers.md#sourcecode-be-routers-oauth-py) | 10 |
| `sourceCode/BE/routers/proposals.py` | [02-be-routers.md](reference/02-be-routers.md#sourcecode-be-routers-proposals-py) | 19 |
| `sourceCode/BE/routers/reminders.py` | [02-be-routers.md](reference/02-be-routers.md#sourcecode-be-routers-reminders-py) | 16 |
| `sourceCode/BE/routers/search.py` | [02-be-routers.md](reference/02-be-routers.md#sourcecode-be-routers-search-py) | 14 |
| `sourceCode/BE/routers/tasks.py` | [02-be-routers.md](reference/02-be-routers.md#sourcecode-be-routers-tasks-py) | 14 |
| `sourceCode/BE/services/__init__.py` | [03-be-bao-mat-van-hanh.md](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-__init__-py) | 0 |
| `sourceCode/BE/services/academic_profile.py` | [05-be-lich-va-nhap-lieu.md](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-academic_profile-py) | 15 |
| `sourceCode/BE/services/ai_logging.py` | [03-be-bao-mat-van-hanh.md](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-ai_logging-py) | 7 |
| `sourceCode/BE/services/inference_queue.py` | [03-be-bao-mat-van-hanh.md](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-inference_queue-py) | 8 |
| `sourceCode/BE/services/kb_models.py` | [04-be-ai-nlu-rag.md](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-kb_models-py) | 10 |
| `sourceCode/BE/services/llm_config.py` | [03-be-bao-mat-van-hanh.md](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-llm_config-py) | 9 |
| `sourceCode/BE/services/nlu.py` | [04-be-ai-nlu-rag.md](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-nlu-py) | 29 |
| `sourceCode/BE/services/normalizer.py` | [04-be-ai-nlu-rag.md](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-normalizer-py) | 5 |
| `sourceCode/BE/services/parser.py` | [05-be-lich-va-nhap-lieu.md](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py) | 45 |
| `sourceCode/BE/services/privacy.py` | [03-be-bao-mat-van-hanh.md](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-privacy-py) | 7 |
| `sourceCode/BE/services/proposals.py` | [05-be-lich-va-nhap-lieu.md](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-proposals-py) | 30 |
| `sourceCode/BE/services/rag.py` | [04-be-ai-nlu-rag.md](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-rag-py) | 24 |
| `sourceCode/BE/services/search_engine.py` | [04-be-ai-nlu-rag.md](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-search_engine-py) | 30 |
| `sourceCode/BE/services/security.py` | [03-be-bao-mat-van-hanh.md](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-security-py) | 15 |
| `sourceCode/BE/services/study_program.py` | [05-be-lich-va-nhap-lieu.md](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-study_program-py) | 5 |
| `sourceCode/BE/services/telemetry.py` | [03-be-bao-mat-van-hanh.md](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-telemetry-py) | 11 |
| `sourceCode/BE/services/temporal.py` | [04-be-ai-nlu-rag.md](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-temporal-py) | 3 |
| `sourceCode/BE/services/validator.py` | [05-be-lich-va-nhap-lieu.md](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-validator-py) | 20 |
| `sourceCode/BE/test_prompts_scheduling_with_ai.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#sourcecode-be-test_prompts_scheduling_with_ai-md) | 0 |
| `sourceCode/BE/test_scenarios_stage0.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#sourcecode-be-test_scenarios_stage0-md) | 0 |
| `sourceCode/BE/test_scenarios_stage1.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#sourcecode-be-test_scenarios_stage1-md) | 0 |
| `sourceCode/BE/tests/README.md` | [11-tests.md](reference/11-tests.md#sourcecode-be-tests-readme-md) | 0 |
| `sourceCode/BE/tests/conftest.py` | [11-tests.md](reference/11-tests.md#sourcecode-be-tests-conftest-py) | 8 |
| `sourceCode/BE/tests/data/nlu_eval.jsonl` | [11-tests.md](reference/11-tests.md#sourcecode-be-tests-data-nlu_eval-jsonl) | 0 |
| `sourceCode/BE/tests/ingestion_test.py` | [11-tests.md](reference/11-tests.md#sourcecode-be-tests-ingestion_test-py) | 0 |
| `sourceCode/BE/tests/parser_test.py` | [11-tests.md](reference/11-tests.md#sourcecode-be-tests-parser_test-py) | 2 |
| `sourceCode/BE/tests/test_academic_profile.py` | [11-tests.md](reference/11-tests.md#sourcecode-be-tests-test_academic_profile-py) | 6 |
| `sourceCode/BE/tests/test_ai_endpoints_audit.py` | [11-tests.md](reference/11-tests.md#sourcecode-be-tests-test_ai_endpoints_audit-py) | 13 |
| `sourceCode/BE/tests/test_assistant_reminders_api.py` | [11-tests.md](reference/11-tests.md#sourcecode-be-tests-test_assistant_reminders_api-py) | 28 |
| `sourceCode/BE/tests/test_audit_fixes.py` | [11-tests.md](reference/11-tests.md#sourcecode-be-tests-test_audit_fixes-py) | 13 |
| `sourceCode/BE/tests/test_auth.py` | [11-tests.md](reference/11-tests.md#sourcecode-be-tests-test_auth-py) | 8 |
| `sourceCode/BE/tests/test_events_and_search_coverage.py` | [11-tests.md](reference/11-tests.md#sourcecode-be-tests-test_events_and_search_coverage-py) | 31 |
| `sourceCode/BE/tests/test_p2_ai.py` | [11-tests.md](reference/11-tests.md#sourcecode-be-tests-test_p2_ai-py) | 29 |
| `sourceCode/BE/tests/test_privacy_nlu.py` | [11-tests.md](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py) | 32 |
| `sourceCode/BE/tests/test_validator.py` | [11-tests.md](reference/11-tests.md#sourcecode-be-tests-test_validator-py) | 7 |
| `sourceCode/BE/tools/__init__.py` | [04-be-ai-nlu-rag.md](reference/04-be-ai-nlu-rag.md#sourcecode-be-tools-__init__-py) | 0 |
| `sourceCode/BE/tools/eval_nlu.py` | [04-be-ai-nlu-rag.md](reference/04-be-ai-nlu-rag.md#sourcecode-be-tools-eval_nlu-py) | 1 |
| `sourceCode/Database/README.md` | [09-database-va-knowledge-base.md](reference/09-database-va-knowledge-base.md#sourcecode-database-readme-md) | 0 |
| `sourceCode/Database/assistant_deploy/.env.example` | [09-database-va-knowledge-base.md](reference/09-database-va-knowledge-base.md#sourcecode-database-assistant_deploy-env-example) | 0 |
| `sourceCode/Database/assistant_deploy/.gitignore` | [09-database-va-knowledge-base.md](reference/09-database-va-knowledge-base.md#sourcecode-database-assistant_deploy-gitignore) | 0 |
| `sourceCode/Database/assistant_deploy/backend/Dockerfile` | [09-database-va-knowledge-base.md](reference/09-database-va-knowledge-base.md#sourcecode-database-assistant_deploy-backend-dockerfile) | 0 |
| `sourceCode/Database/assistant_deploy/backend/main.py` | [09-database-va-knowledge-base.md](reference/09-database-va-knowledge-base.md#sourcecode-database-assistant_deploy-backend-main-py) | 6 |
| `sourceCode/Database/assistant_deploy/docker-compose.dev.yml` | [09-database-va-knowledge-base.md](reference/09-database-va-knowledge-base.md#sourcecode-database-assistant_deploy-docker-compose-dev-yml) | 0 |
| `sourceCode/Database/assistant_deploy/docker-compose.yml` | [09-database-va-knowledge-base.md](reference/09-database-va-knowledge-base.md#sourcecode-database-assistant_deploy-docker-compose-yml) | 0 |
| `sourceCode/Database/assistant_deploy/frontend/Dockerfile` | [09-database-va-knowledge-base.md](reference/09-database-va-knowledge-base.md#sourcecode-database-assistant_deploy-frontend-dockerfile) | 0 |
| `sourceCode/Database/assistant_deploy/frontend/main.py` | [09-database-va-knowledge-base.md](reference/09-database-va-knowledge-base.md#sourcecode-database-assistant_deploy-frontend-main-py) | 2 |
| `sourceCode/Database/assistant_deploy/frontend/status_server.py` | [09-database-va-knowledge-base.md](reference/09-database-va-knowledge-base.md#sourcecode-database-assistant_deploy-frontend-status_server-py) | 3 |
| `sourceCode/Database/assistant_deploy/init.sql` | [09-database-va-knowledge-base.md](reference/09-database-va-knowledge-base.md#sourcecode-database-assistant_deploy-init-sql) | 0 |
| `sourceCode/Database/assistant_deploy/migrations/001_add_study_program.sql` | [09-database-va-knowledge-base.md](reference/09-database-va-knowledge-base.md#sourcecode-database-assistant_deploy-migrations-001_add_study_program-sql) | 0 |
| `sourceCode/Database/assistant_deploy/migrations/002_add_token_revocation.sql` | [09-database-va-knowledge-base.md](reference/09-database-va-knowledge-base.md#sourcecode-database-assistant_deploy-migrations-002_add_token_revocation-sql) | 0 |
| `sourceCode/Database/knowledgebase/README.md` | [09-database-va-knowledge-base.md](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-readme-md) | 0 |
| `sourceCode/Database/knowledgebase/crawler/README.md` | [09-database-va-knowledge-base.md](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-readme-md) | 0 |
| `sourceCode/Database/knowledgebase/crawler/kb_crawler.py` | [09-database-va-knowledge-base.md](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_crawler-py) | 20 |
| `sourceCode/Database/knowledgebase/crawler/kb_extract.py` | [09-database-va-knowledge-base.md](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_extract-py) | 16 |
| `sourceCode/Database/knowledgebase/crawler/kb_load.py` | [09-database-va-knowledge-base.md](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_load-py) | 4 |
| `sourceCode/Database/knowledgebase/crawler/load_into_backend_kb.py` | [09-database-va-knowledge-base.md](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-load_into_backend_kb-py) | 4 |
| `sourceCode/Database/knowledgebase/search_engine_schema.sql` | [09-database-va-knowledge-base.md](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-search_engine_schema-sql) | 0 |
| `sourceCode/Database/knowledgebase/sources.json` | [09-database-va-knowledge-base.md](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-sources-json) | 0 |
| `sourceCode/Database/user_data/.gitignore` | [09-database-va-knowledge-base.md](reference/09-database-va-knowledge-base.md#sourcecode-database-user_data-gitignore) | 0 |
| `sourceCode/Database/user_data/README.md` | [09-database-va-knowledge-base.md](reference/09-database-va-knowledge-base.md#sourcecode-database-user_data-readme-md) | 0 |
| `sourceCode/Database/user_data/create_user_db.py` | [09-database-va-knowledge-base.md](reference/09-database-va-knowledge-base.md#sourcecode-database-user_data-create_user_db-py) | 12 |
| `sourceCode/Database/user_data/samples/timetable_sample.csv` | [09-database-va-knowledge-base.md](reference/09-database-va-knowledge-base.md#sourcecode-database-user_data-samples-timetable_sample-csv) | 0 |
| `sourceCode/Database/user_data/user_data_schema.sql` | [09-database-va-knowledge-base.md](reference/09-database-va-knowledge-base.md#sourcecode-database-user_data-user_data_schema-sql) | 0 |
| `sourceCode/FE/README.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#sourcecode-fe-readme-md) | 0 |
| `sourceCode/FE/alarm_queue.py` | [06-fe-nen-tang.md](reference/06-fe-nen-tang.md#sourcecode-fe-alarm_queue-py) | 12 |
| `sourceCode/FE/android_res/xml/network_security_config.xml` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#sourcecode-fe-android_res-xml-network_security_config-xml) | 0 |
| `sourceCode/FE/api_client.py` | [06-fe-nen-tang.md](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py) | 78 |
| `sourceCode/FE/assets/icon.ico` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#sourcecode-fe-assets-icon-ico) | 0 |
| `sourceCode/FE/assets/icon.png` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#sourcecode-fe-assets-icon-png) | 0 |
| `sourceCode/FE/assets/logo.png` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#sourcecode-fe-assets-logo-png) | 0 |
| `sourceCode/FE/auth_screen.py` | [07-fe-man-hinh.md](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py) | 52 |
| `sourceCode/FE/buildozer.spec` | [10-build-ci-qa.md](reference/10-build-ci-qa.md#sourcecode-fe-buildozer-spec) | 0 |
| `sourceCode/FE/calendar_screen.py` | [07-fe-man-hinh.md](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py) | 69 |
| `sourceCode/FE/chat_history_sidebar.py` | [07-fe-man-hinh.md](reference/07-fe-man-hinh.md#sourcecode-fe-chat_history_sidebar-py) | 20 |
| `sourceCode/FE/chat_screen.py` | [07-fe-man-hinh.md](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py) | 103 |
| `sourceCode/FE/event_modals.py` | [08-fe-modal-sidebar.md](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py) | 157 |
| `sourceCode/FE/event_store.py` | [06-fe-nen-tang.md](reference/06-fe-nen-tang.md#sourcecode-fe-event_store-py) | 20 |
| `sourceCode/FE/fallback.py` | [06-fe-nen-tang.md](reference/06-fe-nen-tang.md#sourcecode-fe-fallback-py) | 13 |
| `sourceCode/FE/main.py` | [06-fe-nen-tang.md](reference/06-fe-nen-tang.md#sourcecode-fe-main-py) | 5 |
| `sourceCode/FE/mock_data.py` | [06-fe-nen-tang.md](reference/06-fe-nen-tang.md#sourcecode-fe-mock_data-py) | 0 |
| `sourceCode/FE/notifier.py` | [06-fe-nen-tang.md](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py) | 33 |
| `sourceCode/FE/oauth_flow.py` | [06-fe-nen-tang.md](reference/06-fe-nen-tang.md#sourcecode-fe-oauth_flow-py) | 12 |
| `sourceCode/FE/screen_manager.py` | [06-fe-nen-tang.md](reference/06-fe-nen-tang.md#sourcecode-fe-screen_manager-py) | 3 |
| `sourceCode/FE/search_screen.py` | [07-fe-man-hinh.md](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py) | 53 |
| `sourceCode/FE/secure_store.py` | [06-fe-nen-tang.md](reference/06-fe-nen-tang.md#sourcecode-fe-secure_store-py) | 8 |
| `sourceCode/FE/service/main.py` | [06-fe-nen-tang.md](reference/06-fe-nen-tang.md#sourcecode-fe-service-main-py) | 4 |
| `sourceCode/FE/side_bar_menu.py` | [08-fe-modal-sidebar.md](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py) | 85 |
| `sourceCode/README.md` | [12-tai-lieu-va-du-lieu.md](reference/12-tai-lieu-va-du-lieu.md#sourcecode-readme-md) | 0 |
| `tests/QA_REPORT.md` | [11-tests.md](reference/11-tests.md#tests-qa_report-md) | 0 |
| `tests/README.md` | [11-tests.md](reference/11-tests.md#tests-readme-md) | 0 |
| `tests/bench_pure.py` | [11-tests.md](reference/11-tests.md#tests-bench_pure-py) | 14 |
| `tests/bench_results.json` | [11-tests.md](reference/11-tests.md#tests-bench_results-json) | 0 |
| `tests/conftest.py` | [11-tests.md](reference/11-tests.md#tests-conftest-py) | 14 |
| `tests/requirements-ci.txt` | [11-tests.md](reference/11-tests.md#tests-requirements-ci-txt) | 0 |
| `tests/search_eval.jsonl` | [11-tests.md](reference/11-tests.md#tests-search_eval-jsonl) | 0 |
| `tests/search_eval_corpus.jsonl` | [11-tests.md](reference/11-tests.md#tests-search_eval_corpus-jsonl) | 0 |
| `tests/test_ai_layer.py` | [11-tests.md](reference/11-tests.md#tests-test_ai_layer-py) | 29 |
| `tests/test_be_domain_and_auth.py` | [11-tests.md](reference/11-tests.md#tests-test_be_domain_and_auth-py) | 22 |
| `tests/test_be_ingestion_search.py` | [11-tests.md](reference/11-tests.md#tests-test_be_ingestion_search-py) | 23 |
| `tests/test_be_oauth.py` | [11-tests.md](reference/11-tests.md#tests-test_be_oauth-py) | 15 |
| `tests/test_be_proposals.py` | [11-tests.md](reference/11-tests.md#tests-test_be_proposals-py) | 13 |
| `tests/test_be_rag_timetable.py` | [11-tests.md](reference/11-tests.md#tests-test_be_rag_timetable-py) | 6 |
| `tests/test_be_scheduling.py` | [11-tests.md](reference/11-tests.md#tests-test_be_scheduling-py) | 14 |
| `tests/test_coverage_boost.py` | [11-tests.md](reference/11-tests.md#tests-test_coverage_boost-py) | 4 |
| `tests/test_crypto.py` | [11-tests.md](reference/11-tests.md#tests-test_crypto-py) | 24 |
| `tests/test_database_layer.py` | [11-tests.md](reference/11-tests.md#tests-test_database_layer-py) | 25 |
| `tests/test_e2e_student_journeys.py` | [11-tests.md](reference/11-tests.md#tests-test_e2e_student_journeys-py) | 37 |
| `tests/test_fe_event_store.py` | [11-tests.md](reference/11-tests.md#tests-test_fe_event_store-py) | 16 |
| `tests/test_fe_fallback.py` | [11-tests.md](reference/11-tests.md#tests-test_fe_fallback-py) | 8 |
| `tests/test_fe_notifier.py` | [11-tests.md](reference/11-tests.md#tests-test_fe_notifier-py) | 17 |
| `tests/test_fe_oauth_flow.py` | [11-tests.md](reference/11-tests.md#tests-test_fe_oauth_flow-py) | 12 |
| `tests/test_free_slots_accuracy.py` | [11-tests.md](reference/11-tests.md#tests-test_free_slots_accuracy-py) | 59 |
| `tests/test_frontend.py` | [11-tests.md](reference/11-tests.md#tests-test_frontend-py) | 32 |
| `tests/test_kb_crawler.py` | [11-tests.md](reference/11-tests.md#tests-test_kb_crawler-py) | 31 |
| `tests/test_kb_structured.py` | [11-tests.md](reference/11-tests.md#tests-test_kb_structured-py) | 20 |
| `tests/test_nlu_and_normalizer.py` | [11-tests.md](reference/11-tests.md#tests-test_nlu_and_normalizer-py) | 32 |
| `tests/test_oauth_flow.py` | [11-tests.md](reference/11-tests.md#tests-test_oauth_flow-py) | 12 |
| `tests/test_parser_formats.py` | [11-tests.md](reference/11-tests.md#tests-test_parser_formats-py) | 56 |
| `tests/test_parser_import.py` | [11-tests.md](reference/11-tests.md#tests-test_parser_import-py) | 34 |
| `tests/test_priority1_fixes.py` | [11-tests.md](reference/11-tests.md#tests-test_priority1_fixes-py) | 16 |
| `tests/test_priority2_fixes.py` | [11-tests.md](reference/11-tests.md#tests-test_priority2_fixes-py) | 23 |
| `tests/test_priority_queue.py` | [11-tests.md](reference/11-tests.md#tests-test_priority_queue-py) | 23 |
| `tests/test_project_health.py` | [11-tests.md](reference/11-tests.md#tests-test_project_health-py) | 11 |
| `tests/test_proposal_state_machine.py` | [11-tests.md](reference/11-tests.md#tests-test_proposal_state_machine-py) | 30 |
| `tests/test_rag_quality.py` | [11-tests.md](reference/11-tests.md#tests-test_rag_quality-py) | 17 |
| `tests/test_release_blockers.py` | [11-tests.md](reference/11-tests.md#tests-test_release_blockers-py) | 8 |
| `tests/test_reminders_audit.py` | [11-tests.md](reference/11-tests.md#tests-test_reminders_audit-py) | 23 |
| `tests/test_scheduling_engine.py` | [11-tests.md](reference/11-tests.md#tests-test_scheduling_engine-py) | 38 |
| `tests/test_search_schema.py` | [11-tests.md](reference/11-tests.md#tests-test_search_schema-py) | 10 |
| `tests/test_security_and_ops.py` | [11-tests.md](reference/11-tests.md#tests-test_security_and_ops-py) | 20 |
| `tests/test_security_matrix.py` | [11-tests.md](reference/11-tests.md#tests-test_security_matrix-py) | 37 |
| `tests/test_split_task.py` | [11-tests.md](reference/11-tests.md#tests-test_split_task-py) | 35 |
| `tests/test_study_program.py` | [11-tests.md](reference/11-tests.md#tests-test_study_program-py) | 18 |
| `tests/test_time_and_grid.py` | [11-tests.md](reference/11-tests.md#tests-test_time_and_grid-py) | 34 |
| `tests/test_user_data_db.py` | [11-tests.md](reference/11-tests.md#tests-test_user_data_db-py) | 16 |

## 2. Định nghĩa

### `QA  docs/api_checks.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 30 | def | `iso` | [xem](reference/10-build-ci-qa.md#qa-docs-api_checks-py-iso) |
| 34 | class | `Client` | [xem](reference/10-build-ci-qa.md#qa-docs-api_checks-py-client) |
| 35 | def | `Client.__init__` | [xem](reference/10-build-ci-qa.md#qa-docs-api_checks-py-client-__init__) |
| 38 | def | `Client.call` | [xem](reference/10-build-ci-qa.md#qa-docs-api_checks-py-client-call) |
| 50 | def | `check` | [xem](reference/10-build-ci-qa.md#qa-docs-api_checks-py-check) |
| 55 | def | `new_user` | [xem](reference/10-build-ci-qa.md#qa-docs-api_checks-py-new_user) |
| 62 | def | `run` | [xem](reference/10-build-ci-qa.md#qa-docs-api_checks-py-run) |
| 196 | def | `run.commit` | [xem](reference/10-build-ci-qa.md#qa-docs-api_checks-py-run-commit) |
| 205 | def | `run.exact` | [xem](reference/10-build-ci-qa.md#qa-docs-api_checks-py-run-exact) |
| 246 | def | `run.pc` | [xem](reference/10-build-ci-qa.md#qa-docs-api_checks-py-run-pc) |

### `QA  docs/db_checks.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 46 | def | `check` | [xem](reference/10-build-ci-qa.md#qa-docs-db_checks-py-check) |
| 51 | def | `mk_user` | [xem](reference/10-build-ci-qa.md#qa-docs-db_checks-py-mk_user) |
| 60 | def | `add_event` | [xem](reference/10-build-ci-qa.md#qa-docs-db_checks-py-add_event) |
| 70 | def | `slots` | [xem](reference/10-build-ci-qa.md#qa-docs-db_checks-py-slots) |
| 74 | def | `main` | [xem](reference/10-build-ci-qa.md#qa-docs-db_checks-py-main) |

### `QA  docs/kb_quality.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 33 | def | `load_env` | [xem](reference/10-build-ci-qa.md#qa-docs-kb_quality-py-load_env) |
| 44 | def | `connect` | [xem](reference/10-build-ci-qa.md#qa-docs-kb_quality-py-connect) |
| 51 | def | `fold` | [xem](reference/10-build-ci-qa.md#qa-docs-kb_quality-py-fold) |
| 56 | def | `wilson` | [xem](reference/10-build-ci-qa.md#qa-docs-kb_quality-py-wilson) |
| 64 | def | `pct` | [xem](reference/10-build-ci-qa.md#qa-docs-kb_quality-py-pct) |
| 76 | def | `main` | [xem](reference/10-build-ci-qa.md#qa-docs-kb_quality-py-main) |
| 84 | def | `main.q` | [xem](reference/10-build-ci-qa.md#qa-docs-kb_quality-py-main-q) |
| 88 | def | `main.one` | [xem](reference/10-build-ci-qa.md#qa-docs-kb_quality-py-main-one) |
| 168 | def | `main.page_text` | [xem](reference/10-build-ci-qa.md#qa-docs-kb_quality-py-main-page_text) |

### `QA  docs/locustfile.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 15 | class | `SingleStudentUser` | [xem](reference/10-build-ci-qa.md#qa-docs-locustfile-py-singlestudentuser) |
| 18 | def | `SingleStudentUser.on_start` | [xem](reference/10-build-ci-qa.md#qa-docs-locustfile-py-singlestudentuser-on_start) |
| 35 | def | `SingleStudentUser.schedule_with_ai` | [xem](reference/10-build-ci-qa.md#qa-docs-locustfile-py-singlestudentuser-schedule_with_ai) |
| 58 | def | `SingleStudentUser.check_free_slots` | [xem](reference/10-build-ci-qa.md#qa-docs-locustfile-py-singlestudentuser-check_free_slots) |

### `QA  docs/repro_clarification_deadlock.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 31 | def | `root_conn` | [xem](reference/10-build-ci-qa.md#qa-docs-repro_clarification_deadlock-py-root_conn) |
| 37 | def | `main` | [xem](reference/10-build-ci-qa.md#qa-docs-repro_clarification_deadlock-py-main) |

### `scripts/check_readmes.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 31 | def | `readmes` | [xem](reference/10-build-ci-qa.md#scripts-check_readmes-py-readmes) |
| 35 | def | `broken_links` | [xem](reference/10-build-ci-qa.md#scripts-check_readmes-py-broken_links) |
| 50 | def | `problems` | [xem](reference/10-build-ci-qa.md#scripts-check_readmes-py-problems) |
| 69 | def | `main` | [xem](reference/10-build-ci-qa.md#scripts-check_readmes-py-main) |

### `sourceCode/BE/database.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 23 | def | `_read_dotenv_file` | [xem](reference/01-be-nen-tang.md#sourcecode-be-database-py-_read_dotenv_file) |
| 42 | def | `resolve_database_url` | [xem](reference/01-be-nen-tang.md#sourcecode-be-database-py-resolve_database_url) |
| 84 | def | `get_db` | [xem](reference/01-be-nen-tang.md#sourcecode-be-database-py-get_db) |
| 98 | def | `ensure_schema_compatibility` | [xem](reference/01-be-nen-tang.md#sourcecode-be-database-py-ensure_schema_compatibility) |
| 131 | def | `to_db_utc` | [xem](reference/01-be-nen-tang.md#sourcecode-be-database-py-to_db_utc) |
| 143 | def | `from_db_to_vn` | [xem](reference/01-be-nen-tang.md#sourcecode-be-database-py-from_db_to_vn) |
| 154 | def | `round_up_to_15m` | [xem](reference/01-be-nen-tang.md#sourcecode-be-database-py-round_up_to_15m) |
| 175 | def | `active_events_stmt` | [xem](reference/01-be-nen-tang.md#sourcecode-be-database-py-active_events_stmt) |
| 197 | def | `active_courses_stmt` | [xem](reference/01-be-nen-tang.md#sourcecode-be-database-py-active_courses_stmt) |
| 210 | def | `active_tasks_stmt` | [xem](reference/01-be-nen-tang.md#sourcecode-be-database-py-active_tasks_stmt) |
| 223 | def | `abandon_pending_proposals` | [xem](reference/01-be-nen-tang.md#sourcecode-be-database-py-abandon_pending_proposals) |

### `sourceCode/BE/main.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 48 | def | `_classify_error_source` | [xem](reference/01-be-nen-tang.md#sourcecode-be-main-py-_classify_error_source) |
| 61 | def | `_record_be_error` | [xem](reference/01-be-nen-tang.md#sourcecode-be-main-py-_record_be_error) |
| 73 | def | `_read_recent_ai_errors` | [xem](reference/01-be-nen-tang.md#sourcecode-be-main-py-_read_recent_ai_errors) |
| 94 | def | `_extract_be_origin` | [xem](reference/01-be-nen-tang.md#sourcecode-be-main-py-_extract_be_origin) |
| 106 | def | `_academic_seed_dirs` | [xem](reference/01-be-nen-tang.md#sourcecode-be-main-py-_academic_seed_dirs) |
| 122 | def | `_bootstrap_academic_kb_if_empty` | [xem](reference/01-be-nen-tang.md#sourcecode-be-main-py-_bootstrap_academic_kb_if_empty) |
| 133 | def | `_bootstrap_academic_kb_if_empty._load_script` | [xem](reference/01-be-nen-tang.md#sourcecode-be-main-py-_bootstrap_academic_kb_if_empty-_load_script) |
| 178 | async def | `lifespan` | [xem](reference/01-be-nen-tang.md#sourcecode-be-main-py-lifespan) |
| 220 | async def | `diagnostic_error_middleware` | [xem](reference/01-be-nen-tang.md#sourcecode-be-main-py-diagnostic_error_middleware) |
| 326 | def | `health_check` | [xem](reference/01-be-nen-tang.md#sourcecode-be-main-py-health_check) |
| 331 | def | `health_db` | [xem](reference/01-be-nen-tang.md#sourcecode-be-main-py-health_db) |
| 340 | def | `_sanitize_debug_http_entry` | [xem](reference/01-be-nen-tang.md#sourcecode-be-main-py-_sanitize_debug_http_entry) |
| 346 | def | `_sanitize_debug_ai_entry` | [xem](reference/01-be-nen-tang.md#sourcecode-be-main-py-_sanitize_debug_ai_entry) |
| 357 | def | `get_diagnostic_logs` | [xem](reference/01-be-nen-tang.md#sourcecode-be-main-py-get_diagnostic_logs) |

### `sourceCode/BE/models.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 33 | class | `AuthProvider` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-authprovider) |
| 39 | class | `EventKind` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-eventkind) |
| 47 | class | `CsvRowKind` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-csvrowkind) |
| 54 | class | `Weekday` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-weekday) |
| 64 | class | `EventSource` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-eventsource) |
| 70 | class | `ProposalStatus` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-proposalstatus) |
| 78 | class | `StudyProgram` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-studyprogram) |
| 83 | class | `TaskStatus` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-taskstatus) |
| 89 | class | `PriorityLevel` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-prioritylevel) |
| 95 | class | `PrioritySource` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-prioritysource) |
| 101 | class | `AiErrorType` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-aierrortype) |
| 108 | class | `QueueStatus` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-queuestatus) |
| 121 | def | `ensure_aware` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-ensure_aware) |
| 128 | class | `TimeSlot` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-timeslot) |
| 133 | def | `TimeSlot.__post_init__` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-timeslot-__post_init__) |
| 139 | def | `TimeSlot.duration_minutes` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-timeslot-duration_minutes) |
| 142 | def | `TimeSlot.overlaps` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-timeslot-overlaps) |
| 146 | def | `TimeSlot.is_aligned_to_step` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-timeslot-is_aligned_to_step) |
| 157 | class | `EventDomain` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-eventdomain) |
| 175 | def | `EventDomain.__post_init__` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-eventdomain-__post_init__) |
| 184 | def | `EventDomain.is_deadline` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-eventdomain-is_deadline) |
| 188 | def | `EventDomain.blocks_availability` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-eventdomain-blocks_availability) |
| 192 | def | `EventDomain.to_slot` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-eventdomain-to_slot) |
| 197 | class | `ParsedCsvRow` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-parsedcsvrow) |
| 212 | class | `InvalidCsvRow` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-invalidcsvrow) |
| 222 | class | `ParseBatchResult` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-parsebatchresult) |
| 234 | class | `Base` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-base) |
| 238 | class | `User` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-user) |
| 267 | class | `AuthIdentity` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-authidentity) |
| 290 | class | `RevokedToken` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-revokedtoken) |
| 299 | class | `UserTokenState` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-usertokenstate) |
| 309 | class | `PendingClarification` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-pendingclarification) |
| 324 | class | `UserPreference` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-userpreference) |
| 349 | class | `Course` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-course) |
| 373 | class | `Task` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-task) |
| 402 | def | `Task.__init__` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-task-__init__) |
| 416 | class | `Proposal` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-proposal) |
| 458 | class | `Event` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-event) |
| 507 | def | `Event.to_domain` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-event-to_domain) |
| 538 | class | `Reminder` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-reminder) |
| 569 | class | `TelemetryMetricLog` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-telemetrymetriclog) |
| 582 | class | `AiErrorLog` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-aierrorlog) |
| 598 | class | `InferenceQueueLog` | [xem](reference/01-be-nen-tang.md#sourcecode-be-models-py-inferencequeuelog) |

### `sourceCode/BE/routers/assistant.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 37 | class | `UnderstandRequest` | [xem](reference/02-be-routers.md#sourcecode-be-routers-assistant-py-understandrequest) |
| 43 | class | `FallbackSlotOut` | [xem](reference/02-be-routers.md#sourcecode-be-routers-assistant-py-fallbackslotout) |
| 49 | def | `_slice_fallback_slots` | [xem](reference/02-be-routers.md#sourcecode-be-routers-assistant-py-_slice_fallback_slots) |
| 110 | def | `_describe_clashes` | [xem](reference/02-be-routers.md#sourcecode-be-routers-assistant-py-_describe_clashes) |
| 139 | class | `UnderstandResponse` | [xem](reference/02-be-routers.md#sourcecode-be-routers-assistant-py-understandresponse) |
| 152 | def | `understand` | [xem](reference/02-be-routers.md#sourcecode-be-routers-assistant-py-understand) |
| 527 | def | `reset_assistant_context` | [xem](reference/02-be-routers.md#sourcecode-be-routers-assistant-py-reset_assistant_context) |
| 544 | async def | `index_file` | [xem](reference/02-be-routers.md#sourcecode-be-routers-assistant-py-index_file) |

### `sourceCode/BE/routers/auth.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 60 | def | `reset_login_rate_limiter` | [xem](reference/02-be-routers.md#sourcecode-be-routers-auth-py-reset_login_rate_limiter) |
| 67 | def | `_login_rate_limit_config` | [xem](reference/02-be-routers.md#sourcecode-be-routers-auth-py-_login_rate_limit_config) |
| 74 | def | `_validate_password_strength` | [xem](reference/02-be-routers.md#sourcecode-be-routers-auth-py-_validate_password_strength) |
| 98 | class | `RegisterRequest` | [xem](reference/02-be-routers.md#sourcecode-be-routers-auth-py-registerrequest) |
| 106 | def | `RegisterRequest._check_password` | [xem](reference/02-be-routers.md#sourcecode-be-routers-auth-py-registerrequest-_check_password) |
| 110 | class | `RegisterResponse` | [xem](reference/02-be-routers.md#sourcecode-be-routers-auth-py-registerresponse) |
| 119 | class | `LoginRequest` | [xem](reference/02-be-routers.md#sourcecode-be-routers-auth-py-loginrequest) |
| 124 | class | `TokenResponse` | [xem](reference/02-be-routers.md#sourcecode-be-routers-auth-py-tokenresponse) |
| 133 | class | `RefreshTokenRequest` | [xem](reference/02-be-routers.md#sourcecode-be-routers-auth-py-refreshtokenrequest) |
| 137 | class | `LogoutRequest` | [xem](reference/02-be-routers.md#sourcecode-be-routers-auth-py-logoutrequest) |
| 141 | class | `UpdateUsernameRequest` | [xem](reference/02-be-routers.md#sourcecode-be-routers-auth-py-updateusernamerequest) |
| 146 | class | `UpdateUsernameResponse` | [xem](reference/02-be-routers.md#sourcecode-be-routers-auth-py-updateusernameresponse) |
| 152 | class | `ChangePasswordRequest` | [xem](reference/02-be-routers.md#sourcecode-be-routers-auth-py-changepasswordrequest) |
| 158 | def | `ChangePasswordRequest._check_new_password` | [xem](reference/02-be-routers.md#sourcecode-be-routers-auth-py-changepasswordrequest-_check_new_password) |
| 162 | class | `DeleteAccountRequest` | [xem](reference/02-be-routers.md#sourcecode-be-routers-auth-py-deleteaccountrequest) |
| 167 | class | `DeleteAccountResponse` | [xem](reference/02-be-routers.md#sourcecode-be-routers-auth-py-deleteaccountresponse) |
| 178 | def | `register_user` | [xem](reference/02-be-routers.md#sourcecode-be-routers-auth-py-register_user) |
| 235 | def | `login_user` | [xem](reference/02-be-routers.md#sourcecode-be-routers-auth-py-login_user) |
| 303 | def | `refresh_session_token` | [xem](reference/02-be-routers.md#sourcecode-be-routers-auth-py-refresh_session_token) |
| 334 | def | `logout_user` | [xem](reference/02-be-routers.md#sourcecode-be-routers-auth-py-logout_user) |
| 355 | def | `change_password` | [xem](reference/02-be-routers.md#sourcecode-be-routers-auth-py-change_password) |
| 401 | def | `update_username` | [xem](reference/02-be-routers.md#sourcecode-be-routers-auth-py-update_username) |
| 454 | def | `delete_account` | [xem](reference/02-be-routers.md#sourcecode-be-routers-auth-py-delete_account) |

### `sourceCode/BE/routers/events.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 23 | class | `CreateEventRequest` | [xem](reference/02-be-routers.md#sourcecode-be-routers-events-py-createeventrequest) |
| 37 | class | `EventPatchRequest` | [xem](reference/02-be-routers.md#sourcecode-be-routers-events-py-eventpatchrequest) |
| 49 | class | `ReminderAuditRequest` | [xem](reference/02-be-routers.md#sourcecode-be-routers-events-py-reminderauditrequest) |
| 54 | class | `EventOut` | [xem](reference/02-be-routers.md#sourcecode-be-routers-events-py-eventout) |
| 68 | def | `_reminder_state` | [xem](reference/02-be-routers.md#sourcecode-be-routers-events-py-_reminder_state) |
| 76 | def | `_reminder_change` | [xem](reference/02-be-routers.md#sourcecode-be-routers-events-py-_reminder_change) |
| 89 | def | `_event_out` | [xem](reference/02-be-routers.md#sourcecode-be-routers-events-py-_event_out) |
| 104 | def | `_get_event` | [xem](reference/02-be-routers.md#sourcecode-be-routers-events-py-_get_event) |
| 111 | def | `_parse_aware_dt` | [xem](reference/02-be-routers.md#sourcecode-be-routers-events-py-_parse_aware_dt) |
| 123 | def | `create_event` | [xem](reference/02-be-routers.md#sourcecode-be-routers-events-py-create_event) |
| 183 | def | `patch_event` | [xem](reference/02-be-routers.md#sourcecode-be-routers-events-py-patch_event) |
| 268 | def | `delete_event` | [xem](reference/02-be-routers.md#sourcecode-be-routers-events-py-delete_event) |
| 285 | def | `reminder_audit` | [xem](reference/02-be-routers.md#sourcecode-be-routers-events-py-reminder_audit) |
| 332 | class | `UserPreferencesPayload` | [xem](reference/02-be-routers.md#sourcecode-be-routers-events-py-userpreferencespayload) |
| 343 | def | `_parse_time_str` | [xem](reference/02-be-routers.md#sourcecode-be-routers-events-py-_parse_time_str) |
| 382 | def | `_match_to_time` | [xem](reference/02-be-routers.md#sourcecode-be-routers-events-py-_match_to_time) |
| 398 | def | `_parse_natural_language_preference` | [xem](reference/02-be-routers.md#sourcecode-be-routers-events-py-_parse_natural_language_preference) |
| 424 | def | `get_user_preferences` | [xem](reference/02-be-routers.md#sourcecode-be-routers-events-py-get_user_preferences) |
| 446 | def | `save_user_preferences` | [xem](reference/02-be-routers.md#sourcecode-be-routers-events-py-save_user_preferences) |

### `sourceCode/BE/routers/ingestion.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 76 | class | `ParsedCsvRowSchema` | [xem](reference/02-be-routers.md#sourcecode-be-routers-ingestion-py-parsedcsvrowschema) |
| 94 | class | `InvalidCsvRowSchema` | [xem](reference/02-be-routers.md#sourcecode-be-routers-ingestion-py-invalidcsvrowschema) |
| 107 | class | `ParsePreviewTextRequest` | [xem](reference/02-be-routers.md#sourcecode-be-routers-ingestion-py-parsepreviewtextrequest) |
| 116 | class | `ParsePreviewResponse` | [xem](reference/02-be-routers.md#sourcecode-be-routers-ingestion-py-parsepreviewresponse) |
| 129 | class | `CorrectedRowPayload` | [xem](reference/02-be-routers.md#sourcecode-be-routers-ingestion-py-correctedrowpayload) |
| 148 | class | `ResolvePreviewRequest` | [xem](reference/02-be-routers.md#sourcecode-be-routers-ingestion-py-resolvepreviewrequest) |
| 171 | class | `ResolvePreviewResponse` | [xem](reference/02-be-routers.md#sourcecode-be-routers-ingestion-py-resolvepreviewresponse) |
| 190 | class | `CsvRowPayload` | [xem](reference/02-be-routers.md#sourcecode-be-routers-ingestion-py-csvrowpayload) |
| 203 | def | `CsvRowPayload.validate_date_range` | [xem](reference/02-be-routers.md#sourcecode-be-routers-ingestion-py-csvrowpayload-validate_date_range) |
| 212 | def | `CsvRowPayload.to_domain` | [xem](reference/02-be-routers.md#sourcecode-be-routers-ingestion-py-csvrowpayload-to_domain) |
| 233 | class | `CheckConflictsRequest` | [xem](reference/02-be-routers.md#sourcecode-be-routers-ingestion-py-checkconflictsrequest) |
| 238 | class | `CommitImportRequest` | [xem](reference/02-be-routers.md#sourcecode-be-routers-ingestion-py-commitimportrequest) |
| 245 | class | `EventResponseItem` | [xem](reference/02-be-routers.md#sourcecode-be-routers-ingestion-py-eventresponseitem) |
| 263 | class | `CommitImportResponse` | [xem](reference/02-be-routers.md#sourcecode-be-routers-ingestion-py-commitimportresponse) |
| 277 | def | `_domain_to_schema` | [xem](reference/02-be-routers.md#sourcecode-be-routers-ingestion-py-_domain_to_schema) |
| 300 | def | `_invalid_to_schema` | [xem](reference/02-be-routers.md#sourcecode-be-routers-ingestion-py-_invalid_to_schema) |
| 317 | def | `_corrected_payload_to_csv_line` | [xem](reference/02-be-routers.md#sourcecode-be-routers-ingestion-py-_corrected_payload_to_csv_line) |
| 344 | def | `_expand_weekdays` | [xem](reference/02-be-routers.md#sourcecode-be-routers-ingestion-py-_expand_weekdays) |
| 370 | def | `_revalidate_corrected_rows` | [xem](reference/02-be-routers.md#sourcecode-be-routers-ingestion-py-_revalidate_corrected_rows) |
| 422 | def | `_schema_to_domain` | [xem](reference/02-be-routers.md#sourcecode-be-routers-ingestion-py-_schema_to_domain) |
| 466 | def | `_serialize_conflict_option` | [xem](reference/02-be-routers.md#sourcecode-be-routers-ingestion-py-_serialize_conflict_option) |
| 509 | async def | `parse_preview` | [xem](reference/02-be-routers.md#sourcecode-be-routers-ingestion-py-parse_preview) |
| 641 | async def | `resolve_preview` | [xem](reference/02-be-routers.md#sourcecode-be-routers-ingestion-py-resolve_preview) |
| 698 | def | `check_conflicts_endpoint` | [xem](reference/02-be-routers.md#sourcecode-be-routers-ingestion-py-check_conflicts_endpoint) |
| 739 | def | `commit_import_endpoint` | [xem](reference/02-be-routers.md#sourcecode-be-routers-ingestion-py-commit_import_endpoint) |

### `sourceCode/BE/routers/oauth.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 47 | class | `StartResponse` | [xem](reference/02-be-routers.md#sourcecode-be-routers-oauth-py-startresponse) |
| 52 | class | `ExchangeRequest` | [xem](reference/02-be-routers.md#sourcecode-be-routers-oauth-py-exchangerequest) |
| 58 | class | `OAuthTokenResponse` | [xem](reference/02-be-routers.md#sourcecode-be-routers-oauth-py-oauthtokenresponse) |
| 67 | def | `_provider` | [xem](reference/02-be-routers.md#sourcecode-be-routers-oauth-py-_provider) |
| 74 | def | `_credentials` | [xem](reference/02-be-routers.md#sourcecode-be-routers-oauth-py-_credentials) |
| 82 | def | `make_state` | [xem](reference/02-be-routers.md#sourcecode-be-routers-oauth-py-make_state) |
| 88 | def | `check_state` | [xem](reference/02-be-routers.md#sourcecode-be-routers-oauth-py-check_state) |
| 98 | def | `start` | [xem](reference/02-be-routers.md#sourcecode-be-routers-oauth-py-start) |
| 108 | def | `fetch_profile` | [xem](reference/02-be-routers.md#sourcecode-be-routers-oauth-py-fetch_profile) |
| 138 | def | `exchange` | [xem](reference/02-be-routers.md#sourcecode-be-routers-oauth-py-exchange) |

### `sourceCode/BE/routers/proposals.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 18 | class | `ProposalOut` | [xem](reference/02-be-routers.md#sourcecode-be-routers-proposals-py-proposalout) |
| 31 | class | `EventOut` | [xem](reference/02-be-routers.md#sourcecode-be-routers-proposals-py-eventout) |
| 41 | class | `ReminderOut` | [xem](reference/02-be-routers.md#sourcecode-be-routers-proposals-py-reminderout) |
| 47 | class | `ConfirmResponse` | [xem](reference/02-be-routers.md#sourcecode-be-routers-proposals-py-confirmresponse) |
| 53 | class | `ManualEventRequest` | [xem](reference/02-be-routers.md#sourcecode-be-routers-proposals-py-manualeventrequest) |
| 60 | class | `UpdateProposalRequest` | [xem](reference/02-be-routers.md#sourcecode-be-routers-proposals-py-updateproposalrequest) |
| 67 | class | `RequestProposalSlotRequest` | [xem](reference/02-be-routers.md#sourcecode-be-routers-proposals-py-requestproposalslotrequest) |
| 73 | def | `proposal_out` | [xem](reference/02-be-routers.md#sourcecode-be-routers-proposals-py-proposal_out) |
| 83 | def | `_confirm_out` | [xem](reference/02-be-routers.md#sourcecode-be-routers-proposals-py-_confirm_out) |
| 84 | def | `_confirm_out.ev` | [xem](reference/02-be-routers.md#sourcecode-be-routers-proposals-py-_confirm_out-ev) |
| 95 | def | `_confirm_out.rem` | [xem](reference/02-be-routers.md#sourcecode-be-routers-proposals-py-_confirm_out-rem) |
| 106 | def | `_run` | [xem](reference/02-be-routers.md#sourcecode-be-routers-proposals-py-_run) |
| 118 | def | `list_pending` | [xem](reference/02-be-routers.md#sourcecode-be-routers-proposals-py-list_pending) |
| 124 | def | `read_proposal` | [xem](reference/02-be-routers.md#sourcecode-be-routers-proposals-py-read_proposal) |
| 129 | def | `patch_proposal` | [xem](reference/02-be-routers.md#sourcecode-be-routers-proposals-py-patch_proposal) |
| 151 | def | `request_slot` | [xem](reference/02-be-routers.md#sourcecode-be-routers-proposals-py-request_slot) |
| 172 | def | `confirm` | [xem](reference/02-be-routers.md#sourcecode-be-routers-proposals-py-confirm) |
| 179 | def | `reject` | [xem](reference/02-be-routers.md#sourcecode-be-routers-proposals-py-reject) |
| 185 | def | `manual` | [xem](reference/02-be-routers.md#sourcecode-be-routers-proposals-py-manual) |

### `sourceCode/BE/routers/reminders.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 28 | class | `ReminderUpsert` | [xem](reference/02-be-routers.md#sourcecode-be-routers-reminders-py-reminderupsert) |
| 32 | class | `DeviceReport` | [xem](reference/02-be-routers.md#sourcecode-be-routers-reminders-py-devicereport) |
| 37 | def | `DeviceReport.require_aware_timestamp` | [xem](reference/02-be-routers.md#sourcecode-be-routers-reminders-py-devicereport-require_aware_timestamp) |
| 44 | class | `ReminderOut` | [xem](reference/02-be-routers.md#sourcecode-be-routers-reminders-py-reminderout) |
| 53 | class | `ReminderChange` | [xem](reference/02-be-routers.md#sourcecode-be-routers-reminders-py-reminderchange) |
| 62 | def | `fire_time` | [xem](reference/02-be-routers.md#sourcecode-be-routers-reminders-py-fire_time) |
| 67 | def | `_audit` | [xem](reference/02-be-routers.md#sourcecode-be-routers-reminders-py-_audit) |
| 80 | def | `scrub_user_reminder_audit` | [xem](reference/02-be-routers.md#sourcecode-be-routers-reminders-py-scrub_user_reminder_audit) |
| 120 | def | `_get_event` | [xem](reference/02-be-routers.md#sourcecode-be-routers-reminders-py-_get_event) |
| 127 | def | `_get_reminder` | [xem](reference/02-be-routers.md#sourcecode-be-routers-reminders-py-_get_reminder) |
| 135 | def | `_out` | [xem](reference/02-be-routers.md#sourcecode-be-routers-reminders-py-_out) |
| 146 | def | `upsert_reminder` | [xem](reference/02-be-routers.md#sourcecode-be-routers-reminders-py-upsert_reminder) |
| 175 | def | `_report` | [xem](reference/02-be-routers.md#sourcecode-be-routers-reminders-py-_report) |
| 199 | def | `report_scheduled` | [xem](reference/02-be-routers.md#sourcecode-be-routers-reminders-py-report_scheduled) |
| 206 | def | `report_delivered` | [xem](reference/02-be-routers.md#sourcecode-be-routers-reminders-py-report_delivered) |
| 213 | def | `audit_trail` | [xem](reference/02-be-routers.md#sourcecode-be-routers-reminders-py-audit_trail) |

### `sourceCode/BE/routers/search.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 33 | def | `_coerce_vn_aware` | [xem](reference/02-be-routers.md#sourcecode-be-routers-search-py-_coerce_vn_aware) |
| 55 | class | `ScheduleSearchEventOut` | [xem](reference/02-be-routers.md#sourcecode-be-routers-search-py-schedulesearcheventout) |
| 73 | class | `ScheduleSearchResponse` | [xem](reference/02-be-routers.md#sourcecode-be-routers-search-py-schedulesearchresponse) |
| 85 | class | `AcademicDocumentIndexResponse` | [xem](reference/02-be-routers.md#sourcecode-be-routers-search-py-academicdocumentindexresponse) |
| 90 | class | `AcademicRagRequest` | [xem](reference/02-be-routers.md#sourcecode-be-routers-search-py-academicragrequest) |
| 95 | class | `AcademicCitationOut` | [xem](reference/02-be-routers.md#sourcecode-be-routers-search-py-academiccitationout) |
| 101 | class | `AcademicRagResponse` | [xem](reference/02-be-routers.md#sourcecode-be-routers-search-py-academicragresponse) |
| 113 | def | `search_schedule_events` | [xem](reference/02-be-routers.md#sourcecode-be-routers-search-py-search_schedule_events) |
| 177 | async def | `upload_academic_document` | [xem](reference/02-be-routers.md#sourcecode-be-routers-search-py-upload_academic_document) |
| 219 | def | `ask_academic_kb_endpoint` | [xem](reference/02-be-routers.md#sourcecode-be-routers-search-py-ask_academic_kb_endpoint) |
| 247 | class | `FreeSlotsRequest` | [xem](reference/02-be-routers.md#sourcecode-be-routers-search-py-freeslotsrequest) |
| 254 | class | `TimeSlotOut` | [xem](reference/02-be-routers.md#sourcecode-be-routers-search-py-timeslotout) |
| 260 | class | `FreeSlotsResponse` | [xem](reference/02-be-routers.md#sourcecode-be-routers-search-py-freeslotsresponse) |
| 266 | def | `search_free_time_slots` | [xem](reference/02-be-routers.md#sourcecode-be-routers-search-py-search_free_time_slots) |

### `sourceCode/BE/routers/tasks.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 19 | class | `TaskCreate` | [xem](reference/02-be-routers.md#sourcecode-be-routers-tasks-py-taskcreate) |
| 26 | class | `PriorityUpdate` | [xem](reference/02-be-routers.md#sourcecode-be-routers-tasks-py-priorityupdate) |
| 30 | class | `TaskOut` | [xem](reference/02-be-routers.md#sourcecode-be-routers-tasks-py-taskout) |
| 39 | class | `ScheduleRequest` | [xem](reference/02-be-routers.md#sourcecode-be-routers-tasks-py-schedulerequest) |
| 44 | def | `ScheduleRequest.validate_window_order` | [xem](reference/02-be-routers.md#sourcecode-be-routers-tasks-py-schedulerequest-validate_window_order) |
| 51 | class | `UnscheduledOut` | [xem](reference/02-be-routers.md#sourcecode-be-routers-tasks-py-unscheduledout) |
| 56 | class | `ScheduleResponse` | [xem](reference/02-be-routers.md#sourcecode-be-routers-tasks-py-scheduleresponse) |
| 61 | def | `task_out` | [xem](reference/02-be-routers.md#sourcecode-be-routers-tasks-py-task_out) |
| 66 | def | `_own_task` | [xem](reference/02-be-routers.md#sourcecode-be-routers-tasks-py-_own_task) |
| 74 | def | `create_task` | [xem](reference/02-be-routers.md#sourcecode-be-routers-tasks-py-create_task) |
| 90 | def | `list_tasks` | [xem](reference/02-be-routers.md#sourcecode-be-routers-tasks-py-list_tasks) |
| 96 | def | `set_priority` | [xem](reference/02-be-routers.md#sourcecode-be-routers-tasks-py-set_priority) |
| 104 | def | `delete_task` | [xem](reference/02-be-routers.md#sourcecode-be-routers-tasks-py-delete_task) |
| 112 | def | `schedule` | [xem](reference/02-be-routers.md#sourcecode-be-routers-tasks-py-schedule) |

### `sourceCode/BE/services/academic_profile.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 26 | def | `get_profiles_dir` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-academic_profile-py-get_profiles_dir) |
| 34 | def | `clear_cache` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-academic_profile-py-clear_cache) |
| 39 | def | `_normalize_text` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-academic_profile-py-_normalize_text) |
| 47 | def | `normalize_semester_code` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-academic_profile-py-normalize_semester_code) |
| 53 | def | `_load_bundle` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-academic_profile-py-_load_bundle) |
| 78 | def | `load_profile` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-academic_profile-py-load_profile) |
| 84 | def | `load_calendars` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-academic_profile-py-load_calendars) |
| 92 | def | `resolve_semester_dates` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-academic_profile-py-resolve_semester_dates) |
| 115 | def | `get_excluded_ranges_for_dates` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-academic_profile-py-get_excluded_ranges_for_dates) |
| 157 | def | `_add_minutes_to_hhmm` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-academic_profile-py-_add_minutes_to_hhmm) |
| 162 | def | `resolve_period_to_clock` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-academic_profile-py-resolve_period_to_clock) |
| 207 | def | `_parse_ddmmyyyy_iso` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-academic_profile-py-_parse_ddmmyyyy_iso) |
| 217 | def | `_row_note_texts` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-academic_profile-py-_row_note_texts) |
| 221 | def | `extract_semesters_from_calendar_rows` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-academic_profile-py-extract_semesters_from_calendar_rows) |
| 349 | def | `parse_academic_calendar_pdf` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-academic_profile-py-parse_academic_calendar_pdf) |

### `sourceCode/BE/services/ai_logging.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 35 | def | `log_ai_failure` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-ai_logging-py-log_ai_failure) |
| 73 | def | `get_call_log_path` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-ai_logging-py-get_call_log_path) |
| 87 | def | `_sanitize_usage` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-ai_logging-py-_sanitize_usage) |
| 99 | def | `log_ai_call` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-ai_logging-py-log_ai_call) |
| 157 | def | `read_recent_ai_calls` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-ai_logging-py-read_recent_ai_calls) |
| 180 | def | `_scrub_jsonl_file` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-ai_logging-py-_scrub_jsonl_file) |
| 219 | def | `scrub_user_ai_logs` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-ai_logging-py-scrub_user_ai_logs) |

### `sourceCode/BE/services/inference_queue.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 22 | def | `read_queue_wait_seconds` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-inference_queue-py-read_queue_wait_seconds) |
| 35 | class | `QueueWaitTimeout` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-inference_queue-py-queuewaittimeout) |
| 39 | class | `InferenceBroker` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-inference_queue-py-inferencebroker) |
| 45 | def | `InferenceBroker.__init__` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-inference_queue-py-inferencebroker-__init__) |
| 53 | def | `InferenceBroker.depth` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-inference_queue-py-inferencebroker-depth) |
| 58 | def | `InferenceBroker.run` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-inference_queue-py-inferencebroker-run) |
| 104 | def | `InferenceBroker._record` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-inference_queue-py-inferencebroker-_record) |
| 115 | def | `db_recorder` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-inference_queue-py-db_recorder) |

### `sourceCode/BE/services/kb_models.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 19 | class | `KbBase` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-kb_models-py-kbbase) |
| 26 | def | `_review` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-kb_models-py-_review) |
| 30 | class | `KbSource` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-kb_models-py-kbsource) |
| 43 | class | `KbFaculty` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-kb_models-py-kbfaculty) |
| 57 | class | `KbDepartment` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-kb_models-py-kbdepartment) |
| 70 | class | `KbLecturer` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-kb_models-py-kblecturer) |
| 89 | class | `KbProgram` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-kb_models-py-kbprogram) |
| 103 | class | `KbCourse` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-kb_models-py-kbcourse) |
| 120 | class | `KbCourseLecturer` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-kb_models-py-kbcourselecturer) |
| 129 | class | `KbAchievement` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-kb_models-py-kbachievement) |

### `sourceCode/BE/services/llm_config.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 18 | def | `load_be_dotenv` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-llm_config-py-load_be_dotenv) |
| 41 | def | `normalize_chat_completions_url` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-llm_config-py-normalize_chat_completions_url) |
| 57 | def | `sanitize_endpoint_url` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-llm_config-py-sanitize_endpoint_url) |
| 73 | def | `resolve_vllm_endpoint` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-llm_config-py-resolve_vllm_endpoint) |
| 99 | def | `resolve_llm_model` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-llm_config-py-resolve_llm_model) |
| 110 | def | `resolve_llm_api_key` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-llm_config-py-resolve_llm_api_key) |
| 116 | def | `build_llm_headers` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-llm_config-py-build_llm_headers) |
| 122 | def | `resolve_llm_timeout` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-llm_config-py-resolve_llm_timeout) |
| 153 | def | `describe_runtime_ai_config` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-llm_config-py-describe_runtime_ai_config) |

### `sourceCode/BE/services/nlu.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 83 | class | `NluResult` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-nlu-py-nluresult) |
| 111 | def | `NluResult._validate_duration` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-nlu-py-nluresult-_validate_duration) |
| 122 | def | `NluResult._validate_priority` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-nlu-py-nluresult-_validate_priority) |
| 266 | def | `_word_to_int` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-nlu-py-_word_to_int) |
| 281 | def | `_extract_casual_duration` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-nlu-py-_extract_casual_duration) |
| 312 | def | `_strip_clock_times` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-nlu-py-_strip_clock_times) |
| 320 | def | `_has_explicit_duration` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-nlu-py-_has_explicit_duration) |
| 333 | def | `_hour24` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-nlu-py-_hour24) |
| 346 | def | `parse_clock_window` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-nlu-py-parse_clock_window) |
| 371 | def | `parse_clock_constraint` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-nlu-py-parse_clock_constraint) |
| 401 | def | `extract_time_range_minutes` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-nlu-py-extract_time_range_minutes) |
| 407 | def | `has_duration_phrase` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-nlu-py-has_duration_phrase) |
| 412 | def | `extract_duration_minutes` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-nlu-py-extract_duration_minutes) |
| 447 | def | `_time_of_day_flags` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-nlu-py-_time_of_day_flags) |
| 463 | def | `_extract_title` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-nlu-py-_extract_title) |
| 535 | def | `_has_scheduling_verb` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-nlu-py-_has_scheduling_verb) |
| 547 | def | `rule_based_understand` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-nlu-py-rule_based_understand) |
| 609 | def | `_extract_json_object` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-nlu-py-_extract_json_object) |
| 620 | def | `log_ai_error` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-nlu-py-log_ai_error) |
| 662 | def | `_fold_for_guard` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-nlu-py-_fold_for_guard) |
| 670 | def | `_count_literal_phrase_in_prompt` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-nlu-py-_count_literal_phrase_in_prompt) |
| 679 | def | `_literal_phrase_in_prompt` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-nlu-py-_literal_phrase_in_prompt) |
| 684 | def | `_contains_tod_word` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-nlu-py-_contains_tod_word) |
| 690 | def | `_prompt_supports_tod` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-nlu-py-_prompt_supports_tod) |
| 703 | def | `_title_grounded_in_prompt` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-nlu-py-_title_grounded_in_prompt) |
| 713 | def | `_finalize` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-nlu-py-_finalize) |
| 836 | def | `_personal_context` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-nlu-py-_personal_context) |
| 848 | def | `understand_prompt` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-nlu-py-understand_prompt) |
| 932 | def | `understand_prompt._do_post` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-nlu-py-understand_prompt-_do_post) |

### `sourceCode/BE/services/normalizer.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 52 | class | `NormalizedText` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-normalizer-py-normalizedtext) |
| 62 | def | `_has_vietnamese_context` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-normalizer-py-_has_vietnamese_context) |
| 77 | def | `_word_sub` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-normalizer-py-_word_sub) |
| 92 | def | `_word_sub._replace_k` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-normalizer-py-_word_sub-_replace_k) |
| 110 | def | `normalize_text` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-normalizer-py-normalize_text) |

### `sourceCode/BE/services/parser.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 64 | def | `_validate_file_magic_bytes` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_validate_file_magic_bytes) |
| 287 | def | `_split_line_into_cells` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_split_line_into_cells) |
| 345 | def | `_is_header_row` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_is_header_row) |
| 363 | def | `_parse_time_cell` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_parse_time_cell) |
| 399 | def | `_parse_date_cell` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_parse_date_cell) |
| 419 | def | `_parse_date_range_cell` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_parse_date_range_cell) |
| 430 | def | `_is_parseable_date_or_range` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_is_parseable_date_or_range) |
| 434 | def | `_normalize_room_cell` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_normalize_room_cell) |
| 445 | def | `_can_parse_date` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_can_parse_date) |
| 453 | def | `_normalize_kind_token` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_normalize_kind_token) |
| 476 | def | `_parse_and_validate_row` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_parse_and_validate_row) |
| 532 | def | `_parse_and_validate_row._invalid` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_parse_and_validate_row-_invalid) |
| 714 | def | `_repair_ocr_rooms` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_repair_ocr_rooms) |
| 719 | def | `_normalize_header_label` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_normalize_header_label) |
| 738 | def | `_map_table_headers` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_map_table_headers) |
| 754 | def | `_is_canonical_nine_column_header` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_is_canonical_nine_column_header) |
| 776 | def | `_table_header_is_supported` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_table_header_is_supported) |
| 796 | def | `_table_cell` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_table_cell) |
| 809 | def | `_parse_weekday_token` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_parse_weekday_token) |
| 833 | def | `_schedule_entries_from_text` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_schedule_entries_from_text) |
| 885 | def | `_parse_timetable_table_rows` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_parse_timetable_table_rows) |
| 1178 | def | `_table_rows_from_text` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_table_rows_from_text) |
| 1203 | def | `_parse_positional_table_rows` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_parse_positional_table_rows) |
| 1246 | def | `_parse_headered_text_table` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_parse_headered_text_table) |
| 1283 | def | `parse_timetable_content` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-parse_timetable_content) |
| 1362 | def | `export_valid_rows_to_csv` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-export_valid_rows_to_csv) |
| 1413 | def | `_extract_text_from_pdf` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_extract_text_from_pdf) |
| 1480 | def | `_ocr_with_lang_fallback` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_ocr_with_lang_fallback) |
| 1498 | def | `_prepare_ocr_image` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_prepare_ocr_image) |
| 1525 | def | `_sort_cell_words_by_line` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_sort_cell_words_by_line) |
| 1557 | def | `_extract_text_from_image` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_extract_text_from_image) |
| 1606 | def | `_grid_line_positions` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_grid_line_positions) |
| 1658 | def | `_coordinate_band_index` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_coordinate_band_index) |
| 1678 | def | `_fix_ocr_course_codes` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_fix_ocr_course_codes) |
| 1687 | def | `_repair_ocr_weekdays` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_repair_ocr_weekdays) |
| 1704 | def | `_reread_empty_cells` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_reread_empty_cells) |
| 1731 | def | `_extract_image_table_rows` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_extract_image_table_rows) |
| 1824 | def | `extract_raw_text_from_file` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-extract_raw_text_from_file) |
| 1868 | def | `_read_delimited_table` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_read_delimited_table) |
| 1911 | def | `_table_rows_to_csv` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_table_rows_to_csv) |
| 1924 | def | `_combine_parse_results` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_combine_parse_results) |
| 1961 | def | `_result_has_rows` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_result_has_rows) |
| 1971 | def | `_no_timetable_result` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_no_timetable_result) |
| 1993 | def | `_parse_pdf_timetable` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-_parse_pdf_timetable) |
| 2159 | def | `parse_timetable_file` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-parser-py-parse_timetable_file) |

### `sourceCode/BE/services/privacy.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 38 | def | `sanitize_prompt` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-privacy-py-sanitize_prompt) |
| 57 | def | `is_private_endpoint` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-privacy-py-is_private_endpoint) |
| 84 | def | `assert_private_endpoint` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-privacy-py-assert_private_endpoint) |
| 96 | def | `_derive_fernet_key` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-privacy-py-_derive_fernet_key) |
| 108 | def | `_fernet` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-privacy-py-_fernet) |
| 125 | def | `encrypt_text` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-privacy-py-encrypt_text) |
| 133 | def | `decrypt_text` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-privacy-py-decrypt_text) |

### `sourceCode/BE/services/proposals.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 41 | class | `ProposalError` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-proposals-py-proposalerror) |
| 44 | def | `ProposalError.__init__` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-proposals-py-proposalerror-__init__) |
| 50 | class | `ConfirmResult` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-proposals-py-confirmresult) |
| 56 | def | `_slots_of` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-proposals-py-_slots_of) |
| 64 | def | `_search_window` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-proposals-py-_search_window) |
| 77 | def | `_score` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-proposals-py-_score) |
| 94 | def | `_parse_hhmm_minutes` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-proposals-py-_parse_hhmm_minutes) |
| 99 | def | `_pick_slot` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-proposals-py-_pick_slot) |
| 152 | def | `_clip_gaps_to_clock_window` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-proposals-py-_clip_gaps_to_clock_window) |
| 172 | def | `_subtract` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-proposals-py-_subtract) |
| 189 | def | `split_task` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-proposals-py-split_task) |
| 236 | def | `_ancestor_slots` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-proposals-py-_ancestor_slots) |
| 252 | def | `get_proposal` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-proposals-py-get_proposal) |
| 260 | def | `_require_live_task` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-proposals-py-_require_live_task) |
| 266 | def | `_is_past` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-proposals-py-_is_past) |
| 272 | def | `list_pending_proposals` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-proposals-py-list_pending_proposals) |
| 288 | def | `create_proposal` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-proposals-py-create_proposal) |
| 462 | def | `_validate_slots_against_calendar` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-proposals-py-_validate_slots_against_calendar) |
| 469 | def | `_sanitize_proposal_title` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-proposals-py-_sanitize_proposal_title) |
| 476 | def | `_to_vn_aware` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-proposals-py-_to_vn_aware) |
| 480 | def | `update_proposal` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-proposals-py-update_proposal) |
| 527 | def | `request_proposal_slot` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-proposals-py-request_proposal_slot) |
| 607 | def | `_create_events` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-proposals-py-_create_events) |
| 636 | def | `confirm_proposal` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-proposals-py-confirm_proposal) |
| 665 | def | `reject_proposal` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-proposals-py-reject_proposal) |
| 687 | def | `create_manual_event` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-proposals-py-create_manual_event) |
| 735 | def | `sort_queue` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-proposals-py-sort_queue) |
| 737 | def | `sort_queue.sort_key` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-proposals-py-sort_queue-sort_key) |
| 747 | class | `BatchResult` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-proposals-py-batchresult) |
| 752 | def | `schedule_pending_tasks` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-proposals-py-schedule_pending_tasks) |

### `sourceCode/BE/services/rag.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 36 | class | `IndexDecryptionError` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-rag-py-indexdecryptionerror) |
| 95 | def | `fold` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-rag-py-fold) |
| 101 | def | `_canonicalize_for_embed` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-rag-py-_canonicalize_for_embed) |
| 113 | def | `embed` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-rag-py-embed) |
| 132 | def | `_split_long_line` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-rag-py-_split_long_line) |
| 164 | def | `chunk_text` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-rag-py-chunk_text) |
| 201 | class | `Hit` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-rag-py-hit) |
| 208 | def | `_file_lock` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-rag-py-_file_lock) |
| 237 | class | `VectorIndex` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-rag-py-vectorindex) |
| 242 | def | `VectorIndex.__init__` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-rag-py-vectorindex-__init__) |
| 249 | def | `VectorIndex._load` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-rag-py-vectorindex-_load) |
| 273 | def | `VectorIndex._save` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-rag-py-vectorindex-_save) |
| 291 | def | `VectorIndex.__len__` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-rag-py-vectorindex-__len__) |
| 294 | def | `VectorIndex.replace_source` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-rag-py-vectorindex-replace_source) |
| 298 | def | `VectorIndex.replace_sources_batch` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-rag-py-vectorindex-replace_sources_batch) |
| 312 | def | `VectorIndex.drop_sources_starting_with` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-rag-py-vectorindex-drop_sources_starting_with) |
| 316 | def | `VectorIndex.has_sources_matching` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-rag-py-vectorindex-has_sources_matching) |
| 320 | def | `VectorIndex.drop_sources_matching` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-rag-py-vectorindex-drop_sources_matching) |
| 331 | def | `VectorIndex.clear` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-rag-py-vectorindex-clear) |
| 337 | def | `VectorIndex.search` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-rag-py-vectorindex-search) |
| 343 | def | `ingest_file` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-rag-py-ingest_file) |
| 368 | def | `describe_timetable_row` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-rag-py-describe_timetable_row) |
| 379 | def | `index_timetable_rows` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-rag-py-index_timetable_rows) |
| 394 | def | `retrieve` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-rag-py-retrieve) |

### `sourceCode/BE/services/search_engine.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 298 | def | `_expand_course_abbreviations` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-search_engine-py-_expand_course_abbreviations) |
| 313 | def | `_extract_concept_tags` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-search_engine-py-_extract_concept_tags) |
| 336 | def | `_build_semantic_vector` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-search_engine-py-_build_semantic_vector) |
| 350 | def | `_cosine_similarity` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-search_engine-py-_cosine_similarity) |
| 379 | def | `is_scheduling_command` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-search_engine-py-is_scheduling_command) |
| 390 | def | `_compute_neural_fallback_scores` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-search_engine-py-_compute_neural_fallback_scores) |
| 429 | def | `_detect_time_of_day` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-search_engine-py-_detect_time_of_day) |
| 446 | def | `_detect_event_kind` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-search_engine-py-_detect_event_kind) |
| 461 | def | `optimize_search_query` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-search_engine-py-optimize_search_query) |
| 517 | def | `_compute_lexical_score` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-search_engine-py-_compute_lexical_score) |
| 538 | def | `execute_local_search` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-search_engine-py-execute_local_search) |
| 649 | def | `verify_and_format_search_results` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-search_engine-py-verify_and_format_search_results) |
| 764 | def | `_is_academic_rag_refusal` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-search_engine-py-_is_academic_rag_refusal) |
| 786 | def | `_get_academic_kb_dir` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-search_engine-py-_get_academic_kb_dir) |
| 796 | def | `ingest_academic_document` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-search_engine-py-ingest_academic_document) |
| 961 | def | `_expand_kb_abbreviations` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-search_engine-py-_expand_kb_abbreviations) |
| 971 | def | `_contains_whole_phrase` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-search_engine-py-_contains_whole_phrase) |
| 979 | def | `_is_direct_entity_lookup` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-search_engine-py-_is_direct_entity_lookup) |
| 984 | def | `_is_personal_schedule_query` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-search_engine-py-_is_personal_schedule_query) |
| 992 | def | `_pack_rag_context` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-search_engine-py-_pack_rag_context) |
| 1010 | def | `_token_set` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-search_engine-py-_token_set) |
| 1015 | def | `_retrieve_structured_kb_hits` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-search_engine-py-_retrieve_structured_kb_hits) |
| 1233 | def | `_is_english_academic_query` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-search_engine-py-_is_english_academic_query) |
| 1267 | def | `_translate_query_to_vietnamese_keywords` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-search_engine-py-_translate_query_to_vietnamese_keywords) |
| 1355 | def | `ask_academic_knowledge_base` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-search_engine-py-ask_academic_knowledge_base) |
| 1643 | def | `_align_up_to_step` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-search_engine-py-_align_up_to_step) |
| 1659 | def | `_align_down_to_step` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-search_engine-py-_align_down_to_step) |
| 1673 | def | `_build_sleep_intervals` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-search_engine-py-_build_sleep_intervals) |
| 1711 | def | `find_free_slots` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-search_engine-py-find_free_slots) |
| 1788 | def | `find_user_free_slots` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-search_engine-py-find_user_free_slots) |

### `sourceCode/BE/services/security.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 38 | def | `validate_security_config` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-security-py-validate_security_config) |
| 65 | def | `hash_password` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-security-py-hash_password) |
| 80 | def | `verify_password` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-security-py-verify_password) |
| 96 | def | `_utc_naive` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-security-py-_utc_naive) |
| 100 | def | `revoke_token` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-security-py-revoke_token) |
| 125 | def | `_current_generation` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-security-py-_current_generation) |
| 134 | def | `revoke_user_tokens` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-security-py-revoke_user_tokens) |
| 149 | def | `clear_revoked_tokens` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-security-py-clear_revoked_tokens) |
| 156 | def | `_is_token_revoked` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-security-py-_is_token_revoked) |
| 168 | def | `create_access_token` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-security-py-create_access_token) |
| 193 | def | `create_refresh_token` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-security-py-create_refresh_token) |
| 213 | def | `decode_access_token_claims` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-security-py-decode_access_token_claims) |
| 240 | def | `decode_access_token` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-security-py-decode_access_token) |
| 250 | def | `decode_refresh_token` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-security-py-decode_refresh_token) |
| 276 | def | `get_current_user` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-security-py-get_current_user) |

### `sourceCode/BE/services/study_program.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 11 | class | `ProgramRule` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-study_program-py-programrule) |
| 25 | def | `semester_of` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-study_program-py-semester_of) |
| 40 | def | `_course_key` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-study_program-py-_course_key) |
| 44 | def | `_invalid_course` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-study_program-py-_invalid_course) |
| 55 | def | `import_warnings` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-study_program-py-import_warnings) |

### `sourceCode/BE/services/telemetry.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 25 | def | `record_latency_ms` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-telemetry-py-record_latency_ms) |
| 34 | def | `_percentile` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-telemetry-py-_percentile) |
| 43 | def | `_gpu_memory_mb` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-telemetry-py-_gpu_memory_mb) |
| 60 | def | `collect_sample` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-telemetry-py-collect_sample) |
| 84 | def | `write_sample_to_db` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-telemetry-py-write_sample_to_db) |
| 96 | class | `TelemetryCollector` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-telemetry-py-telemetrycollector) |
| 99 | def | `TelemetryCollector.__init__` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-telemetry-py-telemetrycollector-__init__) |
| 105 | def | `TelemetryCollector.start` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-telemetry-py-telemetrycollector-start) |
| 112 | def | `TelemetryCollector.stop` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-telemetry-py-telemetrycollector-stop) |
| 117 | def | `TelemetryCollector._loop` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-telemetry-py-telemetrycollector-_loop) |
| 126 | def | `_read_interval_seconds` | [xem](reference/03-be-bao-mat-van-hanh.md#sourcecode-be-services-telemetry-py-_read_interval_seconds) |

### `sourceCode/BE/services/temporal.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 25 | class | `ResolvedWindow` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-temporal-py-resolvedwindow) |
| 33 | def | `_week_monday` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-temporal-py-_week_monday) |
| 37 | def | `resolve_date_hint` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-services-temporal-py-resolve_date_hint) |

### `sourceCode/BE/services/validator.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 65 | def | `_resolve_row_weekday` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-validator-py-_resolve_row_weekday) |
| 77 | def | `_parse_recurrence_spec` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-validator-py-_parse_recurrence_spec) |
| 102 | def | `_nth_weekday_of_month` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-validator-py-_nth_weekday_of_month) |
| 119 | def | `_iter_row_dates` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-validator-py-_iter_row_dates) |
| 139 | def | `_iter_row_dates._is_excluded` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-validator-py-_iter_row_dates-_is_excluded) |
| 169 | def | `_expand_row_slots` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-validator-py-_expand_row_slots) |
| 187 | def | `_format_time_range` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-validator-py-_format_time_range) |
| 197 | def | `check_hard_conflict` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-validator-py-check_hard_conflict) |
| 217 | def | `lock_user_calendar` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-validator-py-lock_user_calendar) |
| 235 | def | `find_conflicting_events` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-validator-py-find_conflicting_events) |
| 264 | def | `_bucket_slots_by_vn_date` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-validator-py-_bucket_slots_by_vn_date) |
| 281 | def | `detect_import_conflicts` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-validator-py-detect_import_conflicts) |
| 447 | def | `_normalize_key_text` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-validator-py-_normalize_key_text) |
| 459 | def | `_subject_keys_for_row` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-validator-py-_subject_keys_for_row) |
| 479 | def | `_subject_keys_for_event` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-validator-py-_subject_keys_for_event) |
| 506 | def | `_build_incoming_subject_windows` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-validator-py-_build_incoming_subject_windows) |
| 526 | def | `_is_event_covered_by_incoming_subjects` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-validator-py-_is_event_covered_by_incoming_subjects) |
| 549 | def | `filter_existing_for_conflict_check` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-validator-py-filter_existing_for_conflict_check) |
| 587 | def | `_event_occurrence_sig` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-validator-py-_event_occurrence_sig) |
| 613 | def | `commit_resolved_import` | [xem](reference/05-be-lich-va-nhap-lieu.md#sourcecode-be-services-validator-py-commit_resolved_import) |

### `sourceCode/BE/tests/conftest.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 27 | def | `_isolate_runtime_logs` | [xem](reference/11-tests.md#sourcecode-be-tests-conftest-py-_isolate_runtime_logs) |
| 37 | def | `_bigint_as_integer` | [xem](reference/11-tests.md#sourcecode-be-tests-conftest-py-_bigint_as_integer) |
| 41 | def | `_sqlite_fallback_engine` | [xem](reference/11-tests.md#sourcecode-be-tests-conftest-py-_sqlite_fallback_engine) |
| 46 | def | `resolve_test_database_url` | [xem](reference/11-tests.md#sourcecode-be-tests-conftest-py-resolve_test_database_url) |
| 60 | def | `mysql_engine` | [xem](reference/11-tests.md#sourcecode-be-tests-conftest-py-mysql_engine) |
| 90 | def | `db_session` | [xem](reference/11-tests.md#sourcecode-be-tests-conftest-py-db_session) |
| 133 | def | `client` | [xem](reference/11-tests.md#sourcecode-be-tests-conftest-py-client) |
| 140 | def | `client._override_get_db` | [xem](reference/11-tests.md#sourcecode-be-tests-conftest-py-client-_override_get_db) |

### `sourceCode/BE/tests/parser_test.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 19 | def | `check` | [xem](reference/11-tests.md#sourcecode-be-tests-parser_test-py-check) |
| 45 | def | `counted_table_reader` | [xem](reference/11-tests.md#sourcecode-be-tests-parser_test-py-counted_table_reader) |

### `sourceCode/BE/tests/test_academic_profile.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 24 | def | `test_resolve_semester_dates_exact_and_unlisted` | [xem](reference/11-tests.md#sourcecode-be-tests-test_academic_profile-py-test_resolve_semester_dates_exact_and_unlisted) |
| 35 | def | `test_fit_csv_semester_auto_fills_teaching_dates` | [xem](reference/11-tests.md#sourcecode-be-tests-test_academic_profile-py-test_fit_csv_semester_auto_fills_teaching_dates) |
| 50 | def | `test_validator_skips_tet_and_thpt_break_weeks_for_semester_windows` | [xem](reference/11-tests.md#sourcecode-be-tests-test_academic_profile-py-test_validator_skips_tet_and_thpt_break_weeks_for_semester_windows) |
| 86 | def | `test_custom_short_class_range_does_not_hit_semester_exclusions` | [xem](reference/11-tests.md#sourcecode-be-tests-test_academic_profile-py-test_custom_short_class_range_does_not_hit_semester_exclusions) |
| 103 | def | `test_resolve_period_to_clock_supports_integer_and_half_periods` | [xem](reference/11-tests.md#sourcecode-be-tests-test_academic_profile-py-test_resolve_period_to_clock_supports_integer_and_half_periods) |
| 112 | def | `test_extract_semesters_from_calendar_rows_matches_2026_2027_json` | [xem](reference/11-tests.md#sourcecode-be-tests-test_academic_profile-py-test_extract_semesters_from_calendar_rows_matches_2026_2027_json) |

### `sourceCode/BE/tests/test_ai_endpoints_audit.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 29 | def | `_register_user` | [xem](reference/11-tests.md#sourcecode-be-tests-test_ai_endpoints_audit-py-_register_user) |
| 40 | def | `_mock_llm_transport` | [xem](reference/11-tests.md#sourcecode-be-tests-test_ai_endpoints_audit-py-_mock_llm_transport) |
| 44 | def | `_mock_llm_transport.dispatch` | [xem](reference/11-tests.md#sourcecode-be-tests-test_ai_endpoints_audit-py-_mock_llm_transport-dispatch) |
| 54 | def | `_openai_reply` | [xem](reference/11-tests.md#sourcecode-be-tests-test_ai_endpoints_audit-py-_openai_reply) |
| 69 | def | `_read_jsonl` | [xem](reference/11-tests.md#sourcecode-be-tests-test_ai_endpoints_audit-py-_read_jsonl) |
| 76 | def | `_isolated_rag_and_call_logs` | [xem](reference/11-tests.md#sourcecode-be-tests-test_ai_endpoints_audit-py-_isolated_rag_and_call_logs) |
| 86 | def | `test_llm_config_dotenv_precedence_normalization_and_timeouts` | [xem](reference/11-tests.md#sourcecode-be-tests-test_ai_endpoints_audit-py-test_llm_config_dotenv_precedence_normalization_and_timeouts) |
| 146 | def | `test_feature2_tc01_to_tc11_and_edge_cases_invoke_llm_and_write_audit_log` | [xem](reference/11-tests.md#sourcecode-be-tests-test_ai_endpoints_audit-py-test_feature2_tc01_to_tc11_and_edge_cases_invoke_llm_and_write_audit_log) |
| 147 | def | `test_feature2_tc01_to_tc11_and_edge_cases_invoke_llm_and_write_audit_log.scripted_llm` | [xem](reference/11-tests.md#sourcecode-be-tests-test_ai_endpoints_audit-py-test_feature2_tc01_to_tc11_and_edge_cases_invoke_llm_and_write_audit_log-scripted_llm) |
| 308 | def | `test_feature2_tc12_llm_down_logs_fallback_and_returns_slots` | [xem](reference/11-tests.md#sourcecode-be-tests-test_ai_endpoints_audit-py-test_feature2_tc12_llm_down_logs_fallback_and_returns_slots) |
| 309 | def | `test_feature2_tc12_llm_down_logs_fallback_and_returns_slots.down` | [xem](reference/11-tests.md#sourcecode-be-tests-test_ai_endpoints_audit-py-test_feature2_tc12_llm_down_logs_fallback_and_returns_slots-down) |
| 333 | def | `_seed_kb_tables` | [xem](reference/11-tests.md#sourcecode-be-tests-test_ai_endpoints_audit-py-_seed_kb_tables) |
| 376 | def | `test_feature1_academic_rag_structured_vector_redirect_empty_and_fallback` | [xem](reference/11-tests.md#sourcecode-be-tests-test_ai_endpoints_audit-py-test_feature1_academic_rag_structured_vector_redirect_empty_and_fallback) |

### `sourceCode/BE/tests/test_assistant_reminders_api.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 14 | def | `_no_llm_and_isolated_logs` | [xem](reference/11-tests.md#sourcecode-be-tests-test_assistant_reminders_api-py-_no_llm_and_isolated_logs) |
| 20 | def | `_register` | [xem](reference/11-tests.md#sourcecode-be-tests-test_assistant_reminders_api-py-_register) |
| 27 | def | `_event` | [xem](reference/11-tests.md#sourcecode-be-tests-test_assistant_reminders_api-py-_event) |
| 36 | def | `test_understand_requires_auth` | [xem](reference/11-tests.md#sourcecode-be-tests-test_assistant_reminders_api-py-test_understand_requires_auth) |
| 40 | def | `test_understand_falls_back_logs_and_abandons` | [xem](reference/11-tests.md#sourcecode-be-tests-test_assistant_reminders_api-py-test_understand_falls_back_logs_and_abandons) |
| 60 | def | `test_reschedule_prompt_does_not_abandon` | [xem](reference/11-tests.md#sourcecode-be-tests-test_assistant_reminders_api-py-test_reschedule_prompt_does_not_abandon) |
| 80 | def | `test_reschedule_of_an_unknown_or_foreign_proposal_is_404` | [xem](reference/11-tests.md#sourcecode-be-tests-test_assistant_reminders_api-py-test_reschedule_of_an_unknown_or_foreign_proposal_is_404) |
| 87 | def | `test_reminder_lifecycle_and_audit` | [xem](reference/11-tests.md#sourcecode-be-tests-test_assistant_reminders_api-py-test_reminder_lifecycle_and_audit) |
| 101 | def | `test_reminder_idor_blocked` | [xem](reference/11-tests.md#sourcecode-be-tests-test_assistant_reminders_api-py-test_reminder_idor_blocked) |
| 109 | def | `test_events_create_patch_delete_and_audit` | [xem](reference/11-tests.md#sourcecode-be-tests-test_assistant_reminders_api-py-test_events_create_patch_delete_and_audit) |
| 244 | def | `test_user_preferences_get_and_post` | [xem](reference/11-tests.md#sourcecode-be-tests-test_assistant_reminders_api-py-test_user_preferences_get_and_post) |
| 273 | def | `test_x_process_time_ms_header` | [xem](reference/11-tests.md#sourcecode-be-tests-test_assistant_reminders_api-py-test_x_process_time_ms_header) |
| 287 | def | `_fake_model` | [xem](reference/11-tests.md#sourcecode-be-tests-test_assistant_reminders_api-py-_fake_model) |
| 291 | def | `_fake_model.post` | [xem](reference/11-tests.md#sourcecode-be-tests-test_assistant_reminders_api-py-_fake_model-post) |
| 299 | def | `test_reschedule_inherits_parent_duration_without_clarification` | [xem](reference/11-tests.md#sourcecode-be-tests-test_assistant_reminders_api-py-test_reschedule_inherits_parent_duration_without_clarification) |
| 302 | class | `test_reschedule_inherits_parent_duration_without_clarification._FakeResp` | [xem](reference/11-tests.md#sourcecode-be-tests-test_assistant_reminders_api-py-test_reschedule_inherits_parent_duration_without_clarification-_fakeresp) |
| 303 | def | `test_reschedule_inherits_parent_duration_without_clarification._FakeResp.__init__` | [xem](reference/11-tests.md#sourcecode-be-tests-test_assistant_reminders_api-py-test_reschedule_inherits_parent_duration_without_clarification-_fakeresp-__init__) |
| 306 | def | `test_reschedule_inherits_parent_duration_without_clarification._FakeResp.raise_for_status` | [xem](reference/11-tests.md#sourcecode-be-tests-test_assistant_reminders_api-py-test_reschedule_inherits_parent_duration_without_clarification-_fakeresp-raise_for_status) |
| 309 | def | `test_reschedule_inherits_parent_duration_without_clarification._FakeResp.json` | [xem](reference/11-tests.md#sourcecode-be-tests-test_assistant_reminders_api-py-test_reschedule_inherits_parent_duration_without_clarification-_fakeresp-json) |
| 346 | def | `test_clarification_duration_reply_keeps_task_and_no_busy_fallback` | [xem](reference/11-tests.md#sourcecode-be-tests-test_assistant_reminders_api-py-test_clarification_duration_reply_keeps_task_and_no_busy_fallback) |
| 349 | class | `test_clarification_duration_reply_keeps_task_and_no_busy_fallback._FakeResp` | [xem](reference/11-tests.md#sourcecode-be-tests-test_assistant_reminders_api-py-test_clarification_duration_reply_keeps_task_and_no_busy_fallback-_fakeresp) |
| 351 | def | `test_clarification_duration_reply_keeps_task_and_no_busy_fallback._FakeResp.__init__` | [xem](reference/11-tests.md#sourcecode-be-tests-test_assistant_reminders_api-py-test_clarification_duration_reply_keeps_task_and_no_busy_fallback-_fakeresp-__init__) |
| 354 | def | `test_clarification_duration_reply_keeps_task_and_no_busy_fallback._FakeResp.raise_for_status` | [xem](reference/11-tests.md#sourcecode-be-tests-test_assistant_reminders_api-py-test_clarification_duration_reply_keeps_task_and_no_busy_fallback-_fakeresp-raise_for_status) |
| 357 | def | `test_clarification_duration_reply_keeps_task_and_no_busy_fallback._FakeResp.json` | [xem](reference/11-tests.md#sourcecode-be-tests-test_assistant_reminders_api-py-test_clarification_duration_reply_keeps_task_and_no_busy_fallback-_fakeresp-json) |
| 360 | def | `test_clarification_duration_reply_keeps_task_and_no_busy_fallback.fake_post` | [xem](reference/11-tests.md#sourcecode-be-tests-test_assistant_reminders_api-py-test_clarification_duration_reply_keeps_task_and_no_busy_fallback-fake_post) |
| 393 | def | `test_split_task_and_batch_respect_min_break_between_max_blocks` | [xem](reference/11-tests.md#sourcecode-be-tests-test_assistant_reminders_api-py-test_split_task_and_batch_respect_min_break_between_max_blocks) |
| 440 | def | `test_fallback_available_slots_match_requested_duration` | [xem](reference/11-tests.md#sourcecode-be-tests-test_assistant_reminders_api-py-test_fallback_available_slots_match_requested_duration) |
| 459 | def | `test_fe_fallback_slot_slicing_and_clip_duration` | [xem](reference/11-tests.md#sourcecode-be-tests-test_assistant_reminders_api-py-test_fe_fallback_slot_slicing_and_clip_duration) |

### `sourceCode/BE/tests/test_audit_fixes.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 32 | def | `ctx` | [xem](reference/11-tests.md#sourcecode-be-tests-test_audit_fixes-py-ctx) |
| 41 | def | `ctx.override_get_db` | [xem](reference/11-tests.md#sourcecode-be-tests-test_audit_fixes-py-ctx-override_get_db) |
| 70 | def | `_register` | [xem](reference/11-tests.md#sourcecode-be-tests-test_audit_fixes-py-_register) |
| 80 | def | `test_a1_a2_debug_endpoint_gated_and_500_sanitized` | [xem](reference/11-tests.md#sourcecode-be-tests-test_audit_fixes-py-test_a1_a2_debug_endpoint_gated_and_500_sanitized) |
| 106 | def | `test_a1_a2_debug_endpoint_gated_and_500_sanitized._boom` | [xem](reference/11-tests.md#sourcecode-be-tests-test_audit_fixes-py-test_a1_a2_debug_endpoint_gated_and_500_sanitized-_boom) |
| 122 | def | `test_a4_a5_ingestion_auth_limits_and_magic_bytes` | [xem](reference/11-tests.md#sourcecode-be-tests-test_audit_fixes-py-test_a4_a5_ingestion_auth_limits_and_magic_bytes) |
| 154 | class | `test_a4_a5_ingestion_auth_limits_and_magic_bytes._FakePdf` | [xem](reference/11-tests.md#sourcecode-be-tests-test_audit_fixes-py-test_a4_a5_ingestion_auth_limits_and_magic_bytes-_fakepdf) |
| 156 | def | `test_a4_a5_ingestion_auth_limits_and_magic_bytes._FakePdf.__enter__` | [xem](reference/11-tests.md#sourcecode-be-tests-test_audit_fixes-py-test_a4_a5_ingestion_auth_limits_and_magic_bytes-_fakepdf-__enter__) |
| 157 | def | `test_a4_a5_ingestion_auth_limits_and_magic_bytes._FakePdf.__exit__` | [xem](reference/11-tests.md#sourcecode-be-tests-test_audit_fixes-py-test_a4_a5_ingestion_auth_limits_and_magic_bytes-_fakepdf-__exit__) |
| 186 | def | `test_a6_a7_a10_auth_422_admin_kb_guard_and_delete_scrub` | [xem](reference/11-tests.md#sourcecode-be-tests-test_audit_fixes-py-test_a6_a7_a10_auth_422_admin_kb_guard_and_delete_scrub) |
| 264 | def | `test_b1_b2_b3_b4_events_conflicts_atomic_confirm_and_nl_prefs` | [xem](reference/11-tests.md#sourcecode-be-tests-test_audit_fixes-py-test_b1_b2_b3_b4_events_conflicts_atomic_confirm_and_nl_prefs) |
| 422 | def | `test_b5_b6_c1_c2_normalizer_search_rag_and_nlu_budget` | [xem](reference/11-tests.md#sourcecode-be-tests-test_audit_fixes-py-test_b5_b6_c1_c2_normalizer_search_rag_and_nlu_budget) |
| 465 | def | `test_b5_b6_c1_c2_normalizer_search_rag_and_nlu_budget._slow_bad_json` | [xem](reference/11-tests.md#sourcecode-be-tests-test_audit_fixes-py-test_b5_b6_c1_c2_normalizer_search_rag_and_nlu_budget-_slow_bad_json) |

### `sourceCode/BE/tests/test_auth.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 33 | def | `_unique_username` | [xem](reference/11-tests.md#sourcecode-be-tests-test_auth-py-_unique_username) |
| 43 | def | `test_password_hashing_and_verification` | [xem](reference/11-tests.md#sourcecode-be-tests-test_auth-py-test_password_hashing_and_verification) |
| 61 | def | `test_jwt_lifecycle_and_current_user_guard` | [xem](reference/11-tests.md#sourcecode-be-tests-test_auth-py-test_jwt_lifecycle_and_current_user_guard) |
| 95 | def | `test_register_login_and_mysql_three_table_atomicity` | [xem](reference/11-tests.md#sourcecode-be-tests-test_auth-py-test_register_login_and_mysql_three_table_atomicity) |
| 162 | def | `test_update_username_and_uniqueness` | [xem](reference/11-tests.md#sourcecode-be-tests-test_auth-py-test_update_username_and_uniqueness) |
| 223 | def | `test_mysql_utc_roundtrip_check_constraints_and_owner_isolation` | [xem](reference/11-tests.md#sourcecode-be-tests-test_auth-py-test_mysql_utc_roundtrip_check_constraints_and_owner_isolation) |
| 282 | def | `test_security_password_policy_lockout_refresh_logout_and_change_password` | [xem](reference/11-tests.md#sourcecode-be-tests-test_auth-py-test_security_password_policy_lockout_refresh_logout_and_change_password) |
| 365 | def | `test_delete_account_hard_deletes_all_user_data_and_revokes_tokens` | [xem](reference/11-tests.md#sourcecode-be-tests-test_auth-py-test_delete_account_hard_deletes_all_user_data_and_revokes_tokens) |

### `sourceCode/BE/tests/test_events_and_search_coverage.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 23 | def | `_register` | [xem](reference/11-tests.md#sourcecode-be-tests-test_events_and_search_coverage-py-_register) |
| 35 | def | `_mock_llm` | [xem](reference/11-tests.md#sourcecode-be-tests-test_events_and_search_coverage-py-_mock_llm) |
| 37 | def | `_mock_llm._factory` | [xem](reference/11-tests.md#sourcecode-be-tests-test_events_and_search_coverage-py-_mock_llm-_factory) |
| 52 | def | `test_events_edge_cases_and_preferences_bounds` | [xem](reference/11-tests.md#sourcecode-be-tests-test_events_and_search_coverage-py-test_events_edge_cases_and_preferences_bounds) |
| 172 | def | `test_search_events_filters_semantic_and_b16_redirect` | [xem](reference/11-tests.md#sourcecode-be-tests-test_events_and_search_coverage-py-test_search_events_filters_semantic_and_b16_redirect) |
| 266 | def | `test_academic_rag_b17_refusal_clears_citations_and_upload_validation` | [xem](reference/11-tests.md#sourcecode-be-tests-test_events_and_search_coverage-py-test_academic_rag_b17_refusal_clears_citations_and_upload_validation) |
| 311 | def | `test_b02_b03_b04_parser_timezone_and_bom_regressions` | [xem](reference/11-tests.md#sourcecode-be-tests-test_events_and_search_coverage-py-test_b02_b03_b04_parser_timezone_and_bom_regressions) |
| 328 | def | `test_b05_b06_nlu_delete_variants_and_english_queries` | [xem](reference/11-tests.md#sourcecode-be-tests-test_events_and_search_coverage-py-test_b05_b06_nlu_delete_variants_and_english_queries) |
| 336 | def | `test_b07_validator_sweep_line_equivalence_and_speed` | [xem](reference/11-tests.md#sourcecode-be-tests-test_events_and_search_coverage-py-test_b07_validator_sweep_line_equivalence_and_speed) |
| 374 | def | `test_b08_b09_b12_b15_security_rag_and_deadlock_fixes` | [xem](reference/11-tests.md#sourcecode-be-tests-test_events_and_search_coverage-py-test_b08_b09_b12_b15_security_rag_and_deadlock_fixes) |
| 432 | def | `test_reschedule_afternoon_not_redirected_and_query_does_not_mutate_parent` | [xem](reference/11-tests.md#sourcecode-be-tests-test_events_and_search_coverage-py-test_reschedule_afternoon_not_redirected_and_query_does_not_mutate_parent) |
| 494 | def | `test_parse_preview_prefill_and_resolve_preview_batch_dates` | [xem](reference/11-tests.md#sourcecode-be-tests-test_events_and_search_coverage-py-test_parse_preview_prefill_and_resolve_preview_batch_dates) |
| 546 | def | `test_event_patch_atomic_deadline_and_reminder_cleanup` | [xem](reference/11-tests.md#sourcecode-be-tests-test_events_and_search_coverage-py-test_event_patch_atomic_deadline_and_reminder_cleanup) |
| 598 | def | `test_reminder_scheduled_auto_creates_missing_and_preserves_idor` | [xem](reference/11-tests.md#sourcecode-be-tests-test_events_and_search_coverage-py-test_reminder_scheduled_auto_creates_missing_and_preserves_idor) |
| 621 | def | `test_assistant_reset_wide_window_english_dates_and_normalizer` | [xem](reference/11-tests.md#sourcecode-be-tests-test_events_and_search_coverage-py-test_assistant_reset_wide_window_english_dates_and_normalizer) |
| 674 | def | `test_search_date_word_boundary_ctdl_not_thursday` | [xem](reference/11-tests.md#sourcecode-be-tests-test_events_and_search_coverage-py-test_search_date_word_boundary_ctdl_not_thursday) |
| 679 | def | `test_casual_durations_and_one_sided_clock_bounds` | [xem](reference/11-tests.md#sourcecode-be-tests-test_events_and_search_coverage-py-test_casual_durations_and_one_sided_clock_bounds) |
| 719 | def | `test_reschedule_after_3pm_does_not_redirect_to_search` | [xem](reference/11-tests.md#sourcecode-be-tests-test_events_and_search_coverage-py-test_reschedule_after_3pm_does_not_redirect_to_search) |
| 794 | def | `test_academic_rag_vietnamese_vs_english_bilingual_policy` | [xem](reference/11-tests.md#sourcecode-be-tests-test_events_and_search_coverage-py-test_academic_rag_vietnamese_vs_english_bilingual_policy) |
| 821 | def | `test_academic_rag_vietnamese_vs_english_bilingual_policy.dispatch` | [xem](reference/11-tests.md#sourcecode-be-tests-test_events_and_search_coverage-py-test_academic_rag_vietnamese_vs_english_bilingual_policy-dispatch) |
| 863 | def | `test_academic_rag_vietnamese_vs_english_bilingual_policy.trans_timeout_rag_ok` | [xem](reference/11-tests.md#sourcecode-be-tests-test_events_and_search_coverage-py-test_academic_rag_vietnamese_vs_english_bilingual_policy-trans_timeout_rag_ok) |
| 888 | def | `test_academic_fallback_dedup_language_urls_and_sentence_chunking` | [xem](reference/11-tests.md#sourcecode-be-tests-test_events_and_search_coverage-py-test_academic_fallback_dedup_language_urls_and_sentence_chunking) |
| 934 | def | `test_academic_fallback_dedup_language_urls_and_sentence_chunking._offline` | [xem](reference/11-tests.md#sourcecode-be-tests-test_events_and_search_coverage-py-test_academic_fallback_dedup_language_urls_and_sentence_chunking-_offline) |
| 959 | def | `test_structured_kb_excludes_pending_rows` | [xem](reference/11-tests.md#sourcecode-be-tests-test_events_and_search_coverage-py-test_structured_kb_excludes_pending_rows) |
| 1008 | def | `test_ocr_line_band_sorting_and_image_upscaling` | [xem](reference/11-tests.md#sourcecode-be-tests-test_events_and_search_coverage-py-test_ocr_line_band_sorting_and_image_upscaling) |
| 1040 | def | `test_structured_kb_whole_token_partial_name_and_false_refusal_guard` | [xem](reference/11-tests.md#sourcecode-be-tests-test_events_and_search_coverage-py-test_structured_kb_whole_token_partial_name_and_false_refusal_guard) |
| 1109 | def | `test_structured_kb_whole_token_partial_name_and_false_refusal_guard._mock_handler` | [xem](reference/11-tests.md#sourcecode-be-tests-test_events_and_search_coverage-py-test_structured_kb_whole_token_partial_name_and_false_refusal_guard-_mock_handler) |
| 1129 | def | `test_academic_qna_group1_hardening` | [xem](reference/11-tests.md#sourcecode-be-tests-test_events_and_search_coverage-py-test_academic_qna_group1_hardening) |
| 1238 | def | `test_academic_qna_group1_hardening._fail_if_called` | [xem](reference/11-tests.md#sourcecode-be-tests-test_events_and_search_coverage-py-test_academic_qna_group1_hardening-_fail_if_called) |
| 1257 | def | `test_reschedule_title_change_and_patch_proposal` | [xem](reference/11-tests.md#sourcecode-be-tests-test_events_and_search_coverage-py-test_reschedule_title_change_and_patch_proposal) |
| 1396 | def | `test_event_priority_is_hard_and_allow_hard_edit_contract` | [xem](reference/11-tests.md#sourcecode-be-tests-test_events_and_search_coverage-py-test_event_priority_is_hard_and_allow_hard_edit_contract) |

### `sourceCode/BE/tests/test_p2_ai.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 27 | def | `test_parse_clock_windows` | [xem](reference/11-tests.md#sourcecode-be-tests-test_p2_ai-py-test_parse_clock_windows) |
| 35 | def | `test_resolve_ordinal_dates` | [xem](reference/11-tests.md#sourcecode-be-tests-test_p2_ai-py-test_resolve_ordinal_dates) |
| 42 | def | `_isolate_logs` | [xem](reference/11-tests.md#sourcecode-be-tests-test_p2_ai-py-_isolate_logs) |
| 47 | def | `_client` | [xem](reference/11-tests.md#sourcecode-be-tests-test_p2_ai-py-_client) |
| 51 | def | `_reply` | [xem](reference/11-tests.md#sourcecode-be-tests-test_p2_ai-py-_reply) |
| 57 | def | `test_normalizer_non_diacritic_and_teencode` | [xem](reference/11-tests.md#sourcecode-be-tests-test_p2_ai-py-test_normalizer_non_diacritic_and_teencode) |
| 62 | def | `test_normalizer_profanity_emoji_specials` | [xem](reference/11-tests.md#sourcecode-be-tests-test_p2_ai-py-test_normalizer_profanity_emoji_specials) |
| 68 | def | `test_normalizer_keeps_duration_h_and_empty` | [xem](reference/11-tests.md#sourcecode-be-tests-test_p2_ai-py-test_normalizer_keeps_duration_h_and_empty) |
| 86 | def | `test_resolve_dates` | [xem](reference/11-tests.md#sourcecode-be-tests-test_p2_ai-py-test_resolve_dates) |
| 91 | def | `test_resolve_default_and_vague` | [xem](reference/11-tests.md#sourcecode-be-tests-test_p2_ai-py-test_resolve_default_and_vague) |
| 99 | def | `test_resolve_today_weekday_flagged` | [xem](reference/11-tests.md#sourcecode-be-tests-test_p2_ai-py-test_resolve_today_weekday_flagged) |
| 105 | def | `test_llm_result_gets_window_and_few_shot_prompt` | [xem](reference/11-tests.md#sourcecode-be-tests-test_p2_ai-py-test_llm_result_gets_window_and_few_shot_prompt) |
| 108 | def | `test_llm_result_gets_window_and_few_shot_prompt.handler` | [xem](reference/11-tests.md#sourcecode-be-tests-test_p2_ai-py-test_llm_result_gets_window_and_few_shot_prompt-handler) |
| 118 | def | `test_temporal_hallucination_dropped` | [xem](reference/11-tests.md#sourcecode-be-tests-test_p2_ai-py-test_temporal_hallucination_dropped) |
| 124 | def | `test_missing_duration_asks_clarification` | [xem](reference/11-tests.md#sourcecode-be-tests-test_p2_ai-py-test_missing_duration_asks_clarification) |
| 130 | def | `test_failures_are_taxonomized` | [xem](reference/11-tests.md#sourcecode-be-tests-test_p2_ai-py-test_failures_are_taxonomized) |
| 134 | def | `test_failures_are_taxonomized.boom` | [xem](reference/11-tests.md#sourcecode-be-tests-test_p2_ai-py-test_failures_are_taxonomized-boom) |
| 144 | def | `test_profanity_flagged_not_blocking` | [xem](reference/11-tests.md#sourcecode-be-tests-test_p2_ai-py-test_profanity_flagged_not_blocking) |
| 150 | def | `test_unknown_log_category_rejected` | [xem](reference/11-tests.md#sourcecode-be-tests-test_p2_ai-py-test_unknown_log_category_rejected) |
| 155 | def | `test_eval_dataset_rules_quality` | [xem](reference/11-tests.md#sourcecode-be-tests-test_p2_ai-py-test_eval_dataset_rules_quality) |
| 163 | def | `test_broker_is_fifo_and_serial` | [xem](reference/11-tests.md#sourcecode-be-tests-test_p2_ai-py-test_broker_is_fifo_and_serial) |
| 167 | def | `test_broker_is_fifo_and_serial.job` | [xem](reference/11-tests.md#sourcecode-be-tests-test_p2_ai-py-test_broker_is_fifo_and_serial-job) |
| 168 | def | `test_broker_is_fifo_and_serial.job.fn` | [xem](reference/11-tests.md#sourcecode-be-tests-test_p2_ai-py-test_broker_is_fifo_and_serial-job-fn) |
| 190 | def | `test_broker_wait_timeout_and_records` | [xem](reference/11-tests.md#sourcecode-be-tests-test_p2_ai-py-test_broker_wait_timeout_and_records) |
| 206 | def | `test_telemetry_sample_and_collector` | [xem](reference/11-tests.md#sourcecode-be-tests-test_p2_ai-py-test_telemetry_sample_and_collector) |
| 230 | def | `test_chunking_keeps_rows_whole` | [xem](reference/11-tests.md#sourcecode-be-tests-test_p2_ai-py-test_chunking_keeps_rows_whole) |
| 236 | def | `test_embedding_ignores_diacritics_and_ranks` | [xem](reference/11-tests.md#sourcecode-be-tests-test_p2_ai-py-test_embedding_ignores_diacritics_and_ranks) |
| 243 | def | `test_index_encrypted_isolated_and_replaced` | [xem](reference/11-tests.md#sourcecode-be-tests-test_p2_ai-py-test_index_encrypted_isolated_and_replaced) |
| 252 | def | `test_ingest_text_file_and_failures` | [xem](reference/11-tests.md#sourcecode-be-tests-test_p2_ai-py-test_ingest_text_file_and_failures) |

### `sourceCode/BE/tests/test_privacy_nlu.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 17 | def | `_client` | [xem](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py-_client) |
| 21 | def | `_llm_reply` | [xem](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py-_llm_reply) |
| 26 | def | `test_sanitize_redacts_pii_and_control_chars` | [xem](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py-test_sanitize_redacts_pii_and_control_chars) |
| 36 | def | `test_sanitize_truncates` | [xem](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py-test_sanitize_truncates) |
| 45 | def | `test_private_endpoint` | [xem](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py-test_private_endpoint) |
| 49 | def | `test_encrypt_roundtrip_and_tamper` | [xem](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py-test_encrypt_roundtrip_and_tamper) |
| 55 | def | `test_rules_extract_duration_and_avoid_evening` | [xem](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py-test_rules_extract_duration_and_avoid_evening) |
| 62 | def | `test_rules_decimal_and_minutes` | [xem](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py-test_rules_decimal_and_minutes) |
| 68 | def | `test_llm_happy_path_and_duration_guard` | [xem](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py-test_llm_happy_path_and_duration_guard) |
| 75 | def | `test_llm_invented_duration_dropped` | [xem](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py-test_llm_invented_duration_dropped) |
| 81 | def | `test_malformed_json_retries_then_falls_back` | [xem](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py-test_malformed_json_retries_then_falls_back) |
| 83 | def | `test_malformed_json_retries_then_falls_back.handler` | [xem](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py-test_malformed_json_retries_then_falls_back-handler) |
| 90 | def | `test_retry_recovers_on_second_attempt` | [xem](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py-test_retry_recovers_on_second_attempt) |
| 96 | def | `test_timeout_and_crash_fall_back` | [xem](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py-test_timeout_and_crash_fall_back) |
| 97 | def | `test_timeout_and_crash_fall_back.timeout` | [xem](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py-test_timeout_and_crash_fall_back-timeout) |
| 98 | def | `test_timeout_and_crash_fall_back.refused` | [xem](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py-test_timeout_and_crash_fall_back-refused) |
| 103 | def | `test_5xx_falls_back` | [xem](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py-test_5xx_falls_back) |
| 108 | def | `test_naive_now_rejected` | [xem](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py-test_naive_now_rejected) |
| 113 | def | `test_private_endpoint_allowlist_and_tailscale` | [xem](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py-test_private_endpoint_allowlist_and_tailscale) |
| 123 | def | `test_rules_explicit_duration_without_xep` | [xem](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py-test_rules_explicit_duration_without_xep) |
| 131 | def | `test_healthy_llm_unknown_never_triggers_busy_fallback` | [xem](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py-test_healthy_llm_unknown_never_triggers_busy_fallback) |
| 144 | def | `test_half_hour_ruoi_duration_and_title` | [xem](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py-test_half_hour_ruoi_duration_and_title) |
| 149 | def | `test_clock_range_vs_duration_range_disambiguation` | [xem](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py-test_clock_range_vs_duration_range_disambiguation) |
| 170 | def | `test_long_prompt_header_auth_and_oauth_email_masking` | [xem](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py-test_long_prompt_header_auth_and_oauth_email_masking) |
| 181 | def | `test_long_prompt_header_auth_and_oauth_email_masking.capture_handler` | [xem](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py-test_long_prompt_header_auth_and_oauth_email_masking-capture_handler) |
| 197 | class | `test_long_prompt_header_auth_and_oauth_email_masking._MockOAuthClient` | [xem](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py-test_long_prompt_header_auth_and_oauth_email_masking-_mockoauthclient) |
| 198 | def | `test_long_prompt_header_auth_and_oauth_email_masking._MockOAuthClient.__init__` | [xem](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py-test_long_prompt_header_auth_and_oauth_email_masking-_mockoauthclient-__init__) |
| 201 | def | `test_long_prompt_header_auth_and_oauth_email_masking._MockOAuthClient.__enter__` | [xem](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py-test_long_prompt_header_auth_and_oauth_email_masking-_mockoauthclient-__enter__) |
| 204 | def | `test_long_prompt_header_auth_and_oauth_email_masking._MockOAuthClient.__exit__` | [xem](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py-test_long_prompt_header_auth_and_oauth_email_masking-_mockoauthclient-__exit__) |
| 207 | def | `test_long_prompt_header_auth_and_oauth_email_masking._MockOAuthClient.post` | [xem](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py-test_long_prompt_header_auth_and_oauth_email_masking-_mockoauthclient-post) |
| 210 | def | `test_long_prompt_header_auth_and_oauth_email_masking._MockOAuthClient.get` | [xem](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py-test_long_prompt_header_auth_and_oauth_email_masking-_mockoauthclient-get) |
| 222 | def | `test_finalize_literal_text_guards_prevent_hallucinations` | [xem](reference/11-tests.md#sourcecode-be-tests-test_privacy_nlu-py-test_finalize_literal_text_guards_prevent_hallucinations) |

### `sourceCode/BE/tests/test_validator.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 29 | def | `_unique_username` | [xem](reference/11-tests.md#sourcecode-be-tests-test_validator-py-_unique_username) |
| 39 | def | `_register_and_get_headers` | [xem](reference/11-tests.md#sourcecode-be-tests-test_validator-py-_register_and_get_headers) |
| 63 | def | `test_check_hard_conflict_boundary_cases` | [xem](reference/11-tests.md#sourcecode-be-tests-test_validator-py-test_check_hard_conflict_boundary_cases) |
| 118 | def | `test_detect_import_conflicts_series_grouping_and_api` | [xem](reference/11-tests.md#sourcecode-be-tests-test_validator-py-test_detect_import_conflicts_series_grouping_and_api) |
| 182 | def | `test_commit_import_endpoint_and_safe_reimport_on_mysql` | [xem](reference/11-tests.md#sourcecode-be-tests-test_validator-py-test_commit_import_endpoint_and_safe_reimport_on_mysql) |
| 287 | def | `test_smart_diff_partial_update_and_part_time_import` | [xem](reference/11-tests.md#sourcecode-be-tests-test_validator-py-test_smart_diff_partial_update_and_part_time_import) |
| 448 | def | `test_multi_interval_recurrence_biweekly_3weekly_and_monthly` | [xem](reference/11-tests.md#sourcecode-be-tests-test_validator-py-test_multi_interval_recurrence_biweekly_3weekly_and_monthly) |

### `sourceCode/BE/tools/eval_nlu.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 25 | def | `evaluate` | [xem](reference/04-be-ai-nlu-rag.md#sourcecode-be-tools-eval_nlu-py-evaluate) |

### `sourceCode/Database/assistant_deploy/backend/main.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 17 | async def | `get_db` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-assistant_deploy-backend-main-py-get_db) |
| 25 | async def | `health_check` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-assistant_deploy-backend-main-py-health_check) |
| 29 | async def | `test_db_connection` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-assistant_deploy-backend-main-py-test_db_connection) |
| 43 | class | `PromptRequest` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-assistant_deploy-backend-main-py-promptrequest) |
| 50 | async def | `test_ai_connection` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-assistant_deploy-backend-main-py-test_ai_connection) |
| 61 | async def | `chat_with_llama` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-assistant_deploy-backend-main-py-chat_with_llama) |

### `sourceCode/Database/assistant_deploy/frontend/main.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 11 | class | `UniversityAssistantApp` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-assistant_deploy-frontend-main-py-universityassistantapp) |
| 12 | def | `UniversityAssistantApp.build` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-assistant_deploy-frontend-main-py-universityassistantapp-build) |

### `sourceCode/Database/assistant_deploy/frontend/status_server.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 20 | def | `_probe` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-assistant_deploy-frontend-status_server-py-_probe) |
| 29 | def | `health` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-assistant_deploy-frontend-status_server-py-health) |
| 34 | def | `status_page` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-assistant_deploy-frontend-status_server-py-status_page) |

### `sourceCode/Database/knowledgebase/crawler/kb_crawler.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 50 | def | `fold` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_crawler-py-fold) |
| 56 | def | `redact_contacts` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_crawler-py-redact_contacts) |
| 60 | def | `slugify` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_crawler-py-slugify) |
| 67 | def | `is_candidate_url` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_crawler-py-is_candidate_url) |
| 79 | def | `link_score` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_crawler-py-link_score) |
| 84 | def | `ascii_url` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_crawler-py-ascii_url) |
| 90 | def | `extract_links` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_crawler-py-extract_links) |
| 101 | def | `extract_page` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_crawler-py-extract_page) |
| 167 | def | `is_error_page` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_crawler-py-is_error_page) |
| 174 | class | `Fetcher` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_crawler-py-fetcher) |
| 175 | def | `Fetcher.__init__` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_crawler-py-fetcher-__init__) |
| 180 | def | `Fetcher.wait` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_crawler-py-fetcher-wait) |
| 186 | def | `Fetcher.get` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_crawler-py-fetcher-get) |
| 195 | def | `Fetcher._get_once` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_crawler-py-fetcher-_get_once) |
| 212 | def | `load_robots` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_crawler-py-load_robots) |
| 222 | def | `crawl_site` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_crawler-py-crawl_site) |
| 240 | def | `crawl_site.may_follow` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_crawler-py-crawl_site-may_follow) |
| 296 | def | `parse_front_matter` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_crawler-py-parse_front_matter) |
| 307 | def | `rebuild_index` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_crawler-py-rebuild_index) |
| 323 | def | `main` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_crawler-py-main) |

### `sourceCode/Database/knowledgebase/crawler/kb_extract.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 36 | def | `split_title` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_extract-py-split_title) |
| 45 | def | `name_tokens` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_extract-py-name_tokens) |
| 49 | def | `page_body` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_extract-py-page_body) |
| 54 | def | `first_paragraph` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_extract-py-first_paragraph) |
| 63 | def | `extract_fit_staff_list` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_extract-py-extract_fit_staff_list) |
| 75 | def | `extract_fit_bios` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_extract-py-extract_fit_bios) |
| 102 | def | `extract_math_departments` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_extract-py-extract_math_departments) |
| 136 | def | `extract_fit_leadership` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_extract-py-extract_fit_leadership) |
| 172 | def | `extract_research_groups` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_extract-py-extract_research_groups) |
| 178 | def | `extract_program` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_extract-py-extract_program) |
| 193 | def | `extract_publications` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_extract-py-extract_publications) |
| 219 | def | `match_lecturers` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_extract-py-match_lecturers) |
| 234 | def | `build` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_extract-py-build) |
| 241 | def | `build.find` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_extract-py-build-find) |
| 249 | def | `build.add_lecturer` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_extract-py-build-add_lecturer) |
| 360 | def | `main` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_extract-py-main) |

### `sourceCode/Database/knowledgebase/crawler/kb_load.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 45 | def | `folded` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_load-py-folded) |
| 49 | def | `_read` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_load-py-_read) |
| 53 | def | `load` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_load-py-load) |
| 167 | def | `main` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-kb_load-py-main) |

### `sourceCode/Database/knowledgebase/crawler/load_into_backend_kb.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 40 | def | `_parse_uniinfo_markdown` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-load_into_backend_kb-py-_parse_uniinfo_markdown) |
| 66 | def | `_is_legacy_md_source` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-load_into_backend_kb-py-_is_legacy_md_source) |
| 71 | def | `load` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-load_into_backend_kb-py-load) |
| 111 | def | `main` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-knowledgebase-crawler-load_into_backend_kb-py-main) |

### `sourceCode/Database/user_data/create_user_db.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 63 | def | `render_schema` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-user_data-create_user_db-py-render_schema) |
| 74 | def | `schema_statements` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-user_data-create_user_db-py-schema_statements) |
| 80 | def | `mysql_url` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-user_data-create_user_db-py-mysql_url) |
| 91 | def | `create_mysql` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-user_data-create_user_db-py-create_mysql) |
| 111 | def | `count_rows` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-user_data-create_user_db-py-count_rows) |
| 122 | def | `_bigint_as_integer` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-user_data-create_user_db-py-_bigint_as_integer) |
| 126 | def | `make_engine` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-user_data-create_user_db-py-make_engine) |
| 130 | def | `make_engine._fk_on` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-user_data-create_user_db-py-make_engine-_fk_on) |
| 136 | def | `create` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-user_data-create_user_db-py-create) |
| 150 | def | `summary` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-user_data-create_user_db-py-summary) |
| 160 | def | `_print_counts` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-user_data-create_user_db-py-_print_counts) |
| 166 | def | `main` | [xem](reference/09-database-va-knowledge-base.md#sourcecode-database-user_data-create_user_db-py-main) |

### `sourceCode/FE/alarm_queue.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 24 | def | `_locked` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-alarm_queue-py-_locked) |
| 51 | def | `_delivered_path` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-alarm_queue-py-_delivered_path) |
| 55 | def | `_read` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-alarm_queue-py-_read) |
| 64 | def | `_write` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-alarm_queue-py-_write) |
| 71 | def | `_same` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-alarm_queue-py-_same) |
| 75 | def | `pending` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-alarm_queue-py-pending) |
| 79 | def | `put` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-alarm_queue-py-put) |
| 86 | def | `remove` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-alarm_queue-py-remove) |
| 96 | def | `claim_due` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-alarm_queue-py-claim_due) |
| 115 | def | `delivered` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-alarm_queue-py-delivered) |
| 120 | def | `was_delivered` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-alarm_queue-py-was_delivered) |
| 124 | def | `forget_delivered` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-alarm_queue-py-forget_delivered) |

### `sourceCode/FE/api_client.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 25 | def | `redact` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-redact) |
| 41 | def | `format_api_error` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-format_api_error) |
| 87 | class | `APIClient` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient) |
| 91 | def | `APIClient.__init__` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-__init__) |
| 111 | def | `APIClient.token` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-token) |
| 115 | def | `APIClient.set_base_url` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-set_base_url) |
| 124 | def | `APIClient._derive_token_key` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-_derive_token_key) |
| 135 | def | `APIClient._xor_keystream` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-_xor_keystream) |
| 152 | def | `APIClient._encrypt_token` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-_encrypt_token) |
| 157 | def | `APIClient._decrypt_token` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-_decrypt_token) |
| 178 | def | `APIClient._load_session` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-_load_session) |
| 202 | def | `APIClient.save_session` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-save_session) |
| 219 | def | `APIClient.clear_session` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-clear_session) |
| 229 | def | `APIClient.get_headers` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-get_headers) |
| 240 | def | `APIClient._header_ci` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-_header_ci) |
| 251 | def | `APIClient._infer_http_error_source` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-_infer_http_error_source) |
| 266 | def | `APIClient._safe_payload_preview` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-_safe_payload_preview) |
| 272 | def | `APIClient._emit_diagnostic_block` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-_emit_diagnostic_block) |
| 283 | def | `APIClient._print_http_failure` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-_print_http_failure) |
| 325 | def | `APIClient._print_network_error` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-_print_network_error) |
| 356 | def | `APIClient._refresh_and_replay` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-_refresh_and_replay) |
| 375 | def | `APIClient._refresh_and_replay._drain` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-_refresh_and_replay-_drain) |
| 388 | def | `APIClient._refresh_and_replay._after_refresh` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-_refresh_and_replay-_after_refresh) |
| 402 | def | `APIClient._refresh_and_replay._refresh_failed` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-_refresh_and_replay-_refresh_failed) |
| 418 | def | `APIClient._request` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-_request) |
| 427 | def | `APIClient._request.default_cb` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-_request-default_cb) |
| 430 | def | `APIClient._request.wrapped_failure` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-_request-wrapped_failure) |
| 445 | def | `APIClient._request.wrapped_error` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-_request-wrapped_error) |
| 461 | def | `APIClient.logout` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-logout) |
| 480 | def | `APIClient.check_health` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-check_health) |
| 502 | def | `APIClient.get_debug_logs` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-get_debug_logs) |
| 521 | def | `APIClient.change_password` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-change_password) |
| 533 | def | `APIClient.update_username` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-update_username) |
| 545 | def | `APIClient.delete_account` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-delete_account) |
| 556 | def | `APIClient.register` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-register) |
| 567 | def | `APIClient.login` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-login) |
| 572 | def | `APIClient.oauth_start` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-oauth_start) |
| 578 | def | `APIClient.oauth_exchange` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-oauth_exchange) |
| 587 | def | `APIClient.upload_timetable_file` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-upload_timetable_file) |
| 594 | def | `APIClient.upload_timetable_file._worker` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-upload_timetable_file-_worker) |
| 665 | def | `APIClient.parse_preview` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-parse_preview) |
| 681 | def | `APIClient.parse_preview._worker` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-parse_preview-_worker) |
| 729 | def | `APIClient.resolve_preview` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-resolve_preview) |
| 746 | def | `APIClient.check_conflicts` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-check_conflicts) |
| 761 | def | `APIClient.commit_import` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-commit_import) |
| 779 | def | `APIClient.commit_events` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-commit_events) |
| 794 | def | `APIClient.list_events` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-list_events) |
| 801 | def | `APIClient.search_events` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-search_events) |
| 816 | def | `APIClient.search_events_query` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-search_events_query) |
| 837 | def | `APIClient.ask_academic_kb` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-ask_academic_kb) |
| 852 | def | `APIClient.understand` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-understand) |
| 862 | def | `APIClient.reset_assistant_context` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-reset_assistant_context) |
| 867 | def | `APIClient.get_preferences` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-get_preferences) |
| 871 | def | `APIClient.save_preferences` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-save_preferences) |
| 874 | def | `APIClient.get_free_slots` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-get_free_slots) |
| 881 | def | `APIClient.create_event` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-create_event) |
| 900 | def | `APIClient.patch_event` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-patch_event) |
| 905 | def | `APIClient.delete_event` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-delete_event) |
| 910 | def | `APIClient.upsert_reminder` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-upsert_reminder) |
| 916 | def | `APIClient.get_reminders` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-get_reminders) |
| 921 | def | `APIClient.audit_reminder` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-audit_reminder) |
| 934 | def | `APIClient._device_time` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-_device_time) |
| 939 | def | `APIClient.report_reminder_scheduled` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-report_reminder_scheduled) |
| 942 | def | `APIClient.report_reminder_delivered` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-report_reminder_delivered) |
| 947 | def | `APIClient.report_reminder_delivered.on_success` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-report_reminder_delivered-on_success) |
| 950 | def | `APIClient.report_reminder_delivered.on_failure` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-report_reminder_delivered-on_failure) |
| 960 | def | `APIClient.list_pending_proposals` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-list_pending_proposals) |
| 965 | def | `APIClient.get_proposal` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-get_proposal) |
| 969 | def | `APIClient.confirm_proposal` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-confirm_proposal) |
| 973 | def | `APIClient.reject_proposal` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-reject_proposal) |
| 977 | def | `APIClient.update_proposal` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-update_proposal) |
| 981 | def | `APIClient.request_proposal_slot` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-request_proposal_slot) |
| 985 | def | `APIClient.create_manual_event` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-create_manual_event) |
| 994 | def | `APIClient.list_tasks` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-list_tasks) |
| 998 | def | `APIClient.create_task` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-create_task) |
| 1007 | def | `APIClient.update_task_priority` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-update_task_priority) |
| 1011 | def | `APIClient.delete_task` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-delete_task) |
| 1015 | def | `APIClient.schedule_tasks` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-api_client-py-apiclient-schedule_tasks) |

### `sourceCode/FE/auth_screen.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 58 | class | `CustomTextField` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-customtextfield) |
| 59 | def | `CustomTextField.__init__` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-customtextfield-__init__) |
| 75 | def | `CustomTextField.on_touch_down` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-customtextfield-on_touch_down) |
| 85 | class | `CustomButton` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-custombutton) |
| 86 | def | `CustomButton.__init__` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-custombutton-__init__) |
| 108 | def | `CustomButton.update_border` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-custombutton-update_border) |
| 112 | class | `ServerConfigModal` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-serverconfigmodal) |
| 118 | def | `ServerConfigModal.__init__` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-serverconfigmodal-__init__) |
| 193 | def | `ServerConfigModal._validate_url_text` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-serverconfigmodal-_validate_url_text) |
| 201 | def | `ServerConfigModal._test_connection` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-serverconfigmodal-_test_connection) |
| 208 | def | `ServerConfigModal._test_connection._ok` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-serverconfigmodal-_test_connection-_ok) |
| 212 | def | `ServerConfigModal._test_connection._fail` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-serverconfigmodal-_test_connection-_fail) |
| 217 | def | `ServerConfigModal._test_connection._err` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-serverconfigmodal-_test_connection-_err) |
| 223 | def | `ServerConfigModal._save_url` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-serverconfigmodal-_save_url) |
| 237 | class | `AuthScreen` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen) |
| 238 | def | `AuthScreen.__init__` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-__init__) |
| 243 | def | `AuthScreen.build_ui` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-build_ui) |
| 300 | def | `AuthScreen.resume_session` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-resume_session) |
| 310 | def | `AuthScreen._on_session_restored` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-_on_session_restored) |
| 321 | def | `AuthScreen._on_session_rejected` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-_on_session_rejected) |
| 331 | def | `AuthScreen._on_session_unreachable` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-_on_session_unreachable) |
| 337 | def | `AuthScreen.open_server_config` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-open_server_config) |
| 341 | def | `AuthScreen._on_server_saved` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-_on_server_saved) |
| 346 | def | `AuthScreen.on_enter` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-on_enter) |
| 351 | def | `AuthScreen._reset_inputs` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-_reset_inputs) |
| 366 | def | `AuthScreen.setup_login_tab` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-setup_login_tab) |
| 394 | def | `AuthScreen.setup_register_tab` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-setup_register_tab) |
| 437 | def | `AuthScreen.select_program` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-select_program) |
| 445 | def | `AuthScreen.setup_oauth_tab` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-setup_oauth_tab) |
| 470 | def | `AuthScreen.update_main_container_width` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-update_main_container_width) |
| 476 | def | `AuthScreen.update_sm_height` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-update_sm_height) |
| 481 | def | `AuthScreen.switch_tab` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-switch_tab) |
| 486 | def | `AuthScreen.show_error` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-show_error) |
| 494 | def | `AuthScreen.clear_error` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-clear_error) |
| 502 | def | `AuthScreen.start_oauth_login` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-start_oauth_login) |
| 520 | def | `AuthScreen._on_oauth_started` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-_on_oauth_started) |
| 541 | def | `AuthScreen._on_oauth_callback` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-_on_oauth_callback) |
| 556 | def | `AuthScreen._on_oauth_success` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-_on_oauth_success) |
| 561 | def | `AuthScreen._on_oauth_failure` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-_on_oauth_failure) |
| 571 | def | `AuthScreen._on_oauth_network_error` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-_on_oauth_network_error) |
| 577 | def | `AuthScreen._cancel_oauth` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-_cancel_oauth) |
| 582 | def | `AuthScreen.on_leave` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-on_leave) |
| 585 | def | `AuthScreen.confirm_oauth_username` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-confirm_oauth_username) |
| 597 | def | `AuthScreen.do_register` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-do_register) |
| 620 | def | `AuthScreen.on_register_success` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-on_register_success) |
| 628 | def | `AuthScreen.on_register_failure` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-on_register_failure) |
| 636 | def | `AuthScreen.do_login` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-do_login) |
| 652 | def | `AuthScreen.on_login_success` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-on_login_success) |
| 670 | def | `AuthScreen.on_login_failure` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-on_login_failure) |
| 685 | def | `AuthScreen.on_network_error` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-authscreen-on_network_error) |
| 692 | class | `TestApp` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-testapp) |
| 693 | def | `TestApp.build` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-auth_screen-py-testapp-build) |

### `sourceCode/FE/calendar_screen.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 84 | class | `EventIndicatorLine` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-eventindicatorline) |
| 86 | def | `EventIndicatorLine.__init__` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-eventindicatorline-__init__) |
| 101 | def | `EventIndicatorLine.update_canvas` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-eventindicatorline-update_canvas) |
| 105 | class | `HoverClickLabel` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-hoverclicklabel) |
| 112 | def | `HoverClickLabel.__init__` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-hoverclicklabel-__init__) |
| 138 | def | `HoverClickLabel.text` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-hoverclicklabel-text) |
| 142 | def | `HoverClickLabel.text#2` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-hoverclicklabel-text-2) |
| 147 | def | `HoverClickLabel.on_parent` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-hoverclicklabel-on_parent) |
| 155 | def | `HoverClickLabel._on_mouse_pos` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-hoverclicklabel-_on_mouse_pos) |
| 163 | class | `NavTab` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-navtab) |
| 164 | def | `NavTab.__init__` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-navtab-__init__) |
| 192 | def | `NavTab.update_canvas` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-navtab-update_canvas) |
| 197 | def | `NavTab.on_release` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-navtab-on_release) |
| 210 | class | `DayNode` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-daynode) |
| 211 | def | `DayNode.__init__` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-daynode-__init__) |
| 263 | def | `DayNode.update_data` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-daynode-update_data) |
| 277 | def | `DayNode.set_events` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-daynode-set_events) |
| 298 | def | `DayNode.on_touch_down` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-daynode-on_touch_down) |
| 307 | def | `DayNode.on_touch_up` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-daynode-on_touch_up) |
| 322 | def | `DayNode.on_release` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-daynode-on_release) |
| 329 | class | `MonthItemButton` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-monthitembutton) |
| 336 | def | `MonthItemButton.__init__` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-monthitembutton-__init__) |
| 366 | def | `MonthItemButton.update_canvas` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-monthitembutton-update_canvas) |
| 372 | class | `MonthYearSelectorModal` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-monthyearselectormodal) |
| 379 | def | `MonthYearSelectorModal.__init__` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-monthyearselectormodal-__init__) |
| 396 | def | `MonthYearSelectorModal.setup_ui` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-monthyearselectormodal-setup_ui) |
| 451 | def | `MonthYearSelectorModal.update_bg` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-monthyearselectormodal-update_bg) |
| 455 | def | `MonthYearSelectorModal.change_year` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-monthyearselectormodal-change_year) |
| 459 | def | `MonthYearSelectorModal.select_month` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-monthyearselectormodal-select_month) |
| 464 | class | `WeekTimeSlotRow` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-weektimeslotrow) |
| 466 | def | `WeekTimeSlotRow.__init__` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-weektimeslotrow-__init__) |
| 500 | def | `WeekTimeSlotRow._update_cell_lines` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-weektimeslotrow-_update_cell_lines) |
| 510 | class | `EventBlock` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-eventblock) |
| 520 | def | `EventBlock.__init__` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-eventblock-__init__) |
| 614 | def | `EventBlock.update_canvas` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-eventblock-update_canvas) |
| 642 | def | `EventBlock.on_release` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-eventblock-on_release) |
| 653 | class | `DeadlineListModal` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-deadlinelistmodal) |
| 658 | def | `DeadlineListModal.__init__` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-deadlinelistmodal-__init__) |
| 725 | def | `DeadlineListModal._open_detail` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-deadlinelistmodal-_open_detail) |
| 731 | class | `DeadlineBanner` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-deadlinebanner) |
| 739 | def | `DeadlineBanner.__init__` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-deadlinebanner-__init__) |
| 800 | def | `DeadlineBanner.update_canvas` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-deadlinebanner-update_canvas) |
| 805 | def | `DeadlineBanner.on_release` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-deadlinebanner-on_release) |
| 819 | class | `CalendarHomeScreen` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-calendarhomescreen) |
| 820 | def | `CalendarHomeScreen.__init__` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-calendarhomescreen-__init__) |
| 832 | def | `CalendarHomeScreen.build_ui` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-calendarhomescreen-build_ui) |
| 1011 | def | `CalendarHomeScreen._update_top_menu_bg` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-calendarhomescreen-_update_top_menu_bg) |
| 1016 | def | `CalendarHomeScreen.update_add_btn_bg` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-calendarhomescreen-update_add_btn_bg) |
| 1020 | def | `CalendarHomeScreen.open_add_menu` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-calendarhomescreen-open_add_menu) |
| 1023 | def | `CalendarHomeScreen.add_menu_callback` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-calendarhomescreen-add_menu_callback) |
| 1030 | def | `CalendarHomeScreen.update_top_title` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-calendarhomescreen-update_top_title) |
| 1042 | def | `CalendarHomeScreen.on_pre_enter` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-calendarhomescreen-on_pre_enter) |
| 1046 | def | `CalendarHomeScreen.on_enter` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-calendarhomescreen-on_enter) |
| 1050 | def | `CalendarHomeScreen._redraw_events` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-calendarhomescreen-_redraw_events) |
| 1059 | def | `CalendarHomeScreen.on_menu_or_back` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-calendarhomescreen-on_menu_or_back) |
| 1072 | def | `CalendarHomeScreen.on_day_selected` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-calendarhomescreen-on_day_selected) |
| 1081 | def | `CalendarHomeScreen.render_month_view` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-calendarhomescreen-render_month_view) |
| 1108 | def | `CalendarHomeScreen.render_week_view` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-calendarhomescreen-render_week_view) |
| 1122 | def | `CalendarHomeScreen.load_week_events` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-calendarhomescreen-load_week_events) |
| 1173 | def | `CalendarHomeScreen.recalculate_event_positions` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-calendarhomescreen-recalculate_event_positions) |
| 1195 | def | `CalendarHomeScreen._ensure_loaded_for` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-calendarhomescreen-_ensure_loaded_for) |
| 1199 | def | `CalendarHomeScreen.change_time_period` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-calendarhomescreen-change_time_period) |
| 1208 | def | `CalendarHomeScreen.shift_week_view_by_day` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-calendarhomescreen-shift_week_view_by_day) |
| 1214 | def | `CalendarHomeScreen.change_month` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-calendarhomescreen-change_month) |
| 1225 | def | `CalendarHomeScreen.open_month_selector` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-calendarhomescreen-open_month_selector) |
| 1232 | def | `CalendarHomeScreen.on_month_selected_from_modal` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-calendarhomescreen-on_month_selected_from_modal) |
| 1238 | def | `CalendarHomeScreen.reset_view` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-calendarhomescreen-reset_view) |
| 1253 | class | `TestApp` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-testapp) |
| 1254 | def | `TestApp.build` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-calendar_screen-py-testapp-build) |

### `sourceCode/FE/chat_history_sidebar.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 20 | class | `HistoryItem` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_history_sidebar-py-historyitem) |
| 28 | def | `HistoryItem.__init__` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_history_sidebar-py-historyitem-__init__) |
| 79 | def | `HistoryItem.update_canvas` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_history_sidebar-py-historyitem-update_canvas) |
| 84 | def | `HistoryItem._trigger_long_press` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_history_sidebar-py-historyitem-_trigger_long_press) |
| 89 | def | `HistoryItem.enable_delete_mode` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_history_sidebar-py-historyitem-enable_delete_mode) |
| 96 | def | `HistoryItem.disable_delete_mode` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_history_sidebar-py-historyitem-disable_delete_mode) |
| 103 | def | `HistoryItem._on_delete_press` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_history_sidebar-py-historyitem-_on_delete_press) |
| 108 | def | `HistoryItem.on_touch_down` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_history_sidebar-py-historyitem-on_touch_down) |
| 126 | def | `HistoryItem.on_touch_move` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_history_sidebar-py-historyitem-on_touch_move) |
| 137 | def | `HistoryItem.on_touch_up` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_history_sidebar-py-historyitem-on_touch_up) |
| 155 | def | `HistoryItem._cancel_long_press` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_history_sidebar-py-historyitem-_cancel_long_press) |
| 162 | class | `ChatHistorySideBar` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_history_sidebar-py-chathistorysidebar) |
| 163 | def | `ChatHistorySideBar.__init__` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_history_sidebar-py-chathistorysidebar-__init__) |
| 237 | def | `ChatHistorySideBar.update_canvas` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_history_sidebar-py-chathistorysidebar-update_canvas) |
| 241 | def | `ChatHistorySideBar._update_header_canvas` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_history_sidebar-py-chathistorysidebar-_update_header_canvas) |
| 246 | def | `ChatHistorySideBar.load_history` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_history_sidebar-py-chathistorysidebar-load_history) |
| 280 | def | `ChatHistorySideBar.on_item_delete` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_history_sidebar-py-chathistorysidebar-on_item_delete) |
| 285 | def | `ChatHistorySideBar.on_item_select` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_history_sidebar-py-chathistorysidebar-on_item_select) |
| 290 | def | `ChatHistorySideBar.open` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_history_sidebar-py-chathistorysidebar-open) |
| 301 | def | `ChatHistorySideBar.animate_close` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_history_sidebar-py-chathistorysidebar-animate_close) |

### `sourceCode/FE/chat_screen.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 58 | class | `SlotSelectionItem` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-slotselectionitem) |
| 60 | def | `SlotSelectionItem.__init__` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-slotselectionitem-__init__) |
| 91 | class | `NavTab` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-navtab) |
| 92 | def | `NavTab.__init__` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-navtab-__init__) |
| 120 | def | `NavTab.update_canvas` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-navtab-update_canvas) |
| 125 | def | `NavTab.on_release` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-navtab-on_release) |
| 139 | class | `SelectableChatLabel` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-selectablechatlabel) |
| 147 | def | `SelectableChatLabel.__init__` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-selectablechatlabel-__init__) |
| 169 | def | `SelectableChatLabel._on_min_height` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-selectablechatlabel-_on_min_height) |
| 172 | def | `SelectableChatLabel._on_width_change` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-selectablechatlabel-_on_width_change) |
| 176 | class | `ChatBubble` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatbubble) |
| 178 | def | `ChatBubble.__init__` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatbubble-__init__) |
| 208 | def | `ChatBubble.update_height` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatbubble-update_height) |
| 211 | def | `ChatBubble.update_canvas` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatbubble-update_canvas) |
| 217 | class | `ChatInputField` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatinputfield) |
| 223 | def | `ChatInputField.__init__` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatinputfield-__init__) |
| 227 | def | `ChatInputField.keyboard_on_key_down` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatinputfield-keyboard_on_key_down) |
| 248 | class | `ManualFallbackModal` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-manualfallbackmodal) |
| 250 | def | `ManualFallbackModal.__init__` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-manualfallbackmodal-__init__) |
| 323 | def | `ManualFallbackModal._populate_slots` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-manualfallbackmodal-_populate_slots) |
| 352 | def | `ManualFallbackModal._retry_ignoring_preferences` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-manualfallbackmodal-_retry_ignoring_preferences) |
| 360 | def | `ManualFallbackModal._retry_ignoring_preferences._ok` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-manualfallbackmodal-_retry_ignoring_preferences-_ok) |
| 365 | def | `ManualFallbackModal._retry_ignoring_preferences._err` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-manualfallbackmodal-_retry_ignoring_preferences-_err) |
| 378 | def | `ManualFallbackModal.on_confirm` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-manualfallbackmodal-on_confirm) |
| 396 | def | `ManualFallbackModal.on_confirm._on_success` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-manualfallbackmodal-on_confirm-_on_success) |
| 417 | def | `ManualFallbackModal.on_cancel_clicked` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-manualfallbackmodal-on_cancel_clicked) |
| 422 | def | `ManualFallbackModal._show_error` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-manualfallbackmodal-_show_error) |
| 428 | class | `ProposalCard` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard) |
| 429 | def | `ProposalCard.__init__` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-__init__) |
| 455 | def | `ProposalCard._format_proposal_display` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-_format_proposal_display) |
| 483 | def | `ProposalCard._build_info_ui` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-_build_info_ui) |
| 496 | def | `ProposalCard.refresh_from_proposal` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-refresh_from_proposal) |
| 506 | def | `ProposalCard.sync_status_from_server` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-sync_status_from_server) |
| 514 | def | `ProposalCard.sync_status_from_server._on_ok` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-sync_status_from_server-_on_ok) |
| 529 | def | `ProposalCard.sync_status_from_server._on_fail` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-sync_status_from_server-_on_fail) |
| 535 | def | `ProposalCard._build_buttons_ui` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-_build_buttons_ui) |
| 582 | def | `ProposalCard.update_canvas` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-update_canvas) |
| 587 | def | `ProposalCard._set_buttons_disabled` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-_set_buttons_disabled) |
| 591 | def | `ProposalCard._clear_active_reschedule_ref` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-_clear_active_reschedule_ref) |
| 595 | def | `ProposalCard.on_confirm` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-on_confirm) |
| 616 | def | `ProposalCard.on_reject` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-on_reject) |
| 634 | def | `ProposalCard._handle_action_error` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-_handle_action_error) |
| 641 | def | `ProposalCard._handle_action_failure` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-_handle_action_failure) |
| 657 | def | `ProposalCard._failure_text` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-_failure_text) |
| 661 | def | `ProposalCard.on_reschedule` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-on_reschedule) |
| 666 | def | `ProposalCard._open_reschedule_modal` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal) |
| 771 | def | `ProposalCard._open_reschedule_modal._set_error` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal-_set_error) |
| 803 | def | `ProposalCard._open_reschedule_modal._time_changed` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal-_time_changed) |
| 806 | def | `ProposalCard._open_reschedule_modal._sync_primary_btn` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal-_sync_primary_btn) |
| 809 | def | `ProposalCard._open_reschedule_modal._ensure_end_after_start` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal-_ensure_end_after_start) |
| 819 | def | `ProposalCard._open_reschedule_modal._open_date_picker` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal-_open_date_picker) |
| 821 | def | `ProposalCard._open_reschedule_modal._open_date_picker._picked` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal-_open_date_picker-_picked) |
| 835 | def | `ProposalCard._open_reschedule_modal._open_start_picker` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal-_open_start_picker) |
| 839 | def | `ProposalCard._open_reschedule_modal._open_start_picker._picked` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal-_open_start_picker-_picked) |
| 852 | def | `ProposalCard._open_reschedule_modal._open_end_picker` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal-_open_end_picker) |
| 854 | def | `ProposalCard._open_reschedule_modal._open_end_picker._picked` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal-_open_end_picker-_picked) |
| 870 | def | `ProposalCard._open_reschedule_modal._handle_primary` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal-_handle_primary) |
| 879 | def | `ProposalCard._open_reschedule_modal._handle_primary._fail` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal-_handle_primary-_fail) |
| 889 | def | `ProposalCard._open_reschedule_modal._handle_primary._err` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal-_handle_primary-_err) |
| 894 | def | `ProposalCard._open_reschedule_modal._handle_primary._ok_title` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal-_handle_primary-_ok_title) |
| 930 | def | `ProposalCard._open_reschedule_modal._handle_primary._ok_slot` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal-_handle_primary-_ok_slot) |
| 947 | def | `ProposalCard._open_reschedule_modal._on_ask_ai` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-_open_reschedule_modal-_on_ask_ai) |
| 964 | def | `ProposalCard.show_status` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-show_status) |
| 972 | def | `ProposalCard.disable_card` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-proposalcard-disable_card) |
| 996 | class | `ChatAssistantScreen` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen) |
| 997 | def | `ChatAssistantScreen.__init__` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-__init__) |
| 1023 | def | `ChatAssistantScreen._db_user_key` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-_db_user_key) |
| 1026 | def | `ChatAssistantScreen._load_chat_history_from_db` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-_load_chat_history_from_db) |
| 1034 | def | `ChatAssistantScreen._save_chat_history_to_db` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-_save_chat_history_to_db) |
| 1040 | def | `ChatAssistantScreen._do_save_chat_history_to_db` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-_do_save_chat_history_to_db) |
| 1049 | def | `ChatAssistantScreen._reset_active_chat_ui` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-_reset_active_chat_ui) |
| 1067 | def | `ChatAssistantScreen._sync_user_session_storage` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-_sync_user_session_storage) |
| 1082 | def | `ChatAssistantScreen.reset_state` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-reset_state) |
| 1102 | def | `ChatAssistantScreen.on_pre_enter` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-on_pre_enter) |
| 1105 | def | `ChatAssistantScreen.build_ui` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-build_ui) |
| 1205 | def | `ChatAssistantScreen._update_input_shape` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-_update_input_shape) |
| 1217 | def | `ChatAssistantScreen.auto_resize_input` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-auto_resize_input) |
| 1223 | def | `ChatAssistantScreen.scroll_to_bottom` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-scroll_to_bottom) |
| 1226 | def | `ChatAssistantScreen.trigger_reschedule_mode` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-trigger_reschedule_mode) |
| 1234 | def | `ChatAssistantScreen._clear_reschedule_banner` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-_clear_reschedule_banner) |
| 1240 | def | `ChatAssistantScreen._mark_reset_backend_context` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-_mark_reset_backend_context) |
| 1244 | def | `ChatAssistantScreen.cancel_reschedule` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-cancel_reschedule) |
| 1247 | def | `ChatAssistantScreen.send_message` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-send_message) |
| 1291 | def | `ChatAssistantScreen._redirect_to` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-_redirect_to) |
| 1296 | def | `ChatAssistantScreen._format_slot_vn` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-_format_slot_vn) |
| 1305 | def | `ChatAssistantScreen._trigger_fallback_ui` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-_trigger_fallback_ui) |
| 1325 | def | `ChatAssistantScreen._trigger_fallback_ui.on_scheduled` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-_trigger_fallback_ui-on_scheduled) |
| 1330 | def | `ChatAssistantScreen._trigger_fallback_ui.on_canceled` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-_trigger_fallback_ui-on_canceled) |
| 1346 | def | `ChatAssistantScreen._disable_active_cards` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-_disable_active_cards) |
| 1352 | def | `ChatAssistantScreen.append_proposal_card` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-append_proposal_card) |
| 1366 | def | `ChatAssistantScreen.on_api_success` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-on_api_success) |
| 1455 | def | `ChatAssistantScreen._open_manual_picker` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-_open_manual_picker) |
| 1471 | def | `ChatAssistantScreen._open_manual_picker.show` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-_open_manual_picker-show) |
| 1481 | def | `ChatAssistantScreen.on_api_failure` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-on_api_failure) |
| 1504 | def | `ChatAssistantScreen.on_api_error` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-on_api_error) |
| 1517 | def | `ChatAssistantScreen.append_ai_message` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-append_ai_message) |
| 1522 | def | `ChatAssistantScreen.save_current_session` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-save_current_session) |
| 1544 | def | `ChatAssistantScreen.start_new_chat` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-start_new_chat) |
| 1550 | def | `ChatAssistantScreen.load_chat_session` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-load_chat_session) |
| 1586 | def | `ChatAssistantScreen.delete_chat_session` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-delete_chat_session) |
| 1610 | def | `ChatAssistantScreen.open_history` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-chatassistantscreen-open_history) |
| 1622 | class | `TestApp` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-testapp) |
| 1623 | def | `TestApp.build` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-chat_screen-py-testapp-build) |

### `sourceCode/FE/event_modals.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 37 | def | `check_event_conflict` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-check_event_conflict) |
| 76 | class | `ClickableTextField` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-clickabletextfield) |
| 82 | def | `ClickableTextField.__init__` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-clickabletextfield-__init__) |
| 89 | def | `ClickableTextField.on_touch_down` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-clickabletextfield-on_touch_down) |
| 98 | def | `ClickableTextField.on_touch_up` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-clickabletextfield-on_touch_up) |
| 116 | class | `KindPickerModal` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-kindpickermodal) |
| 125 | def | `KindPickerModal.__init__` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-kindpickermodal-__init__) |
| 191 | def | `KindPickerModal._choose` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-kindpickermodal-_choose) |
| 200 | class | `_WheelColumn` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-_wheelcolumn) |
| 206 | def | `_WheelColumn.__init__` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-_wheelcolumn-__init__) |
| 231 | def | `_WheelColumn.set_items` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-_wheelcolumn-set_items) |
| 237 | def | `_WheelColumn.refresh_styles` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-_wheelcolumn-refresh_styles) |
| 250 | def | `_WheelColumn._rebuild_rows` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-_wheelcolumn-_rebuild_rows) |
| 272 | def | `_WheelColumn._on_tap_row` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-_wheelcolumn-_on_tap_row) |
| 277 | def | `_WheelColumn.scroll_to_index` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-_wheelcolumn-scroll_to_index) |
| 291 | def | `_WheelColumn._schedule_snap` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-_wheelcolumn-_schedule_snap) |
| 298 | def | `_WheelColumn._snap_to_nearest` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-_wheelcolumn-_snap_to_nearest) |
| 312 | def | `_attach_wheel_highlight` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-_attach_wheel_highlight) |
| 318 | def | `_attach_wheel_highlight._sync` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-_attach_wheel_highlight-_sync) |
| 326 | class | `Time30mPickerModal` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-time30mpickermodal) |
| 329 | def | `Time30mPickerModal.__init__` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-time30mpickermodal-__init__) |
| 405 | def | `Time30mPickerModal._is_slot_disabled` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-time30mpickermodal-_is_slot_disabled) |
| 411 | def | `Time30mPickerModal._hour_has_valid_minute` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-time30mpickermodal-_hour_has_valid_minute) |
| 414 | def | `Time30mPickerModal._clamp_to_valid` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-time30mpickermodal-_clamp_to_valid) |
| 423 | def | `Time30mPickerModal._on_hour_change` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-time30mpickermodal-_on_hour_change) |
| 430 | def | `Time30mPickerModal._on_min_change` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-time30mpickermodal-_on_min_change) |
| 435 | def | `Time30mPickerModal._choose` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-time30mpickermodal-_choose) |
| 445 | class | `DatePickerModal` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-datepickermodal) |
| 453 | def | `DatePickerModal.__init__` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-datepickermodal-__init__) |
| 546 | def | `DatePickerModal._days_in_month` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-datepickermodal-_days_in_month) |
| 551 | def | `DatePickerModal._is_month_disabled` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-datepickermodal-_is_month_disabled) |
| 554 | def | `DatePickerModal._is_day_disabled` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-datepickermodal-_is_day_disabled) |
| 557 | def | `DatePickerModal._clamp_date` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-datepickermodal-_clamp_date) |
| 566 | def | `DatePickerModal._sync_after_ym` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-datepickermodal-_sync_after_ym) |
| 575 | def | `DatePickerModal._on_year_change` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-datepickermodal-_on_year_change) |
| 579 | def | `DatePickerModal._on_month_change` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-datepickermodal-_on_month_change) |
| 583 | def | `DatePickerModal._on_day_change` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-datepickermodal-_on_day_change) |
| 588 | def | `DatePickerModal._choose` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-datepickermodal-_choose) |
| 594 | class | `PriorityPickerModal` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-prioritypickermodal) |
| 597 | def | `PriorityPickerModal.__init__` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-prioritypickermodal-__init__) |
| 655 | def | `PriorityPickerModal._pick` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-prioritypickermodal-_pick) |
| 664 | class | `OffsetPickerModal` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-offsetpickermodal) |
| 669 | def | `OffsetPickerModal.__init__` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-offsetpickermodal-__init__) |
| 738 | def | `OffsetPickerModal._choose` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-offsetpickermodal-_choose) |
| 744 | class | `EditEventTimeModal` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-editeventtimemodal) |
| 749 | def | `EditEventTimeModal.__init__` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-editeventtimemodal-__init__) |
| 936 | def | `EditEventTimeModal.open_date_picker` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-editeventtimemodal-open_date_picker) |
| 946 | def | `EditEventTimeModal.open_priority_picker` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-editeventtimemodal-open_priority_picker) |
| 954 | def | `EditEventTimeModal._on_priority_selected` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-editeventtimemodal-_on_priority_selected) |
| 958 | def | `EditEventTimeModal.open_deadline_picker` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-editeventtimemodal-open_deadline_picker) |
| 965 | def | `EditEventTimeModal._on_deadline_selected` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-editeventtimemodal-_on_deadline_selected) |
| 970 | def | `EditEventTimeModal._set_conflict_text` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-editeventtimemodal-_set_conflict_text) |
| 980 | def | `EditEventTimeModal.open_start_picker` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-editeventtimemodal-open_start_picker) |
| 988 | def | `EditEventTimeModal.open_end_picker` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-editeventtimemodal-open_end_picker) |
| 998 | def | `EditEventTimeModal.confirm_save` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-editeventtimemodal-confirm_save) |
| 1079 | def | `EditEventTimeModal.confirm_save._parse_vn` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-editeventtimemodal-confirm_save-_parse_vn) |
| 1083 | def | `EditEventTimeModal.confirm_save._rearm_local` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-editeventtimemodal-confirm_save-_rearm_local) |
| 1104 | def | `EditEventTimeModal.confirm_save._rollback_local` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-editeventtimemodal-confirm_save-_rollback_local) |
| 1134 | def | `EditEventTimeModal.confirm_save.on_patch_success` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-editeventtimemodal-confirm_save-on_patch_success) |
| 1147 | def | `EditEventTimeModal.confirm_save.on_patch_fail` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-editeventtimemodal-confirm_save-on_patch_fail) |
| 1152 | def | `EditEventTimeModal.confirm_save.on_patch_err` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-editeventtimemodal-confirm_save-on_patch_err) |
| 1184 | class | `AddEventModal` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-addeventmodal) |
| 1185 | def | `AddEventModal.__init__` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-addeventmodal-__init__) |
| 1354 | def | `AddEventModal.open_date_picker` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-addeventmodal-open_date_picker) |
| 1363 | def | `AddEventModal.open_priority_picker` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-addeventmodal-open_priority_picker) |
| 1370 | def | `AddEventModal._on_priority_selected` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-addeventmodal-_on_priority_selected) |
| 1374 | def | `AddEventModal.open_kind_picker` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-addeventmodal-open_kind_picker) |
| 1381 | def | `AddEventModal.set_kind` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-addeventmodal-set_kind) |
| 1397 | def | `AddEventModal.open_start_picker` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-addeventmodal-open_start_picker) |
| 1406 | def | `AddEventModal._on_start_selected` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-addeventmodal-_on_start_selected) |
| 1411 | def | `AddEventModal.open_end_picker` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-addeventmodal-open_end_picker) |
| 1423 | def | `AddEventModal.save_event` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-addeventmodal-save_event) |
| 1481 | def | `AddEventModal.save_event.on_create_fail` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-addeventmodal-save_event-on_create_fail) |
| 1484 | def | `AddEventModal.save_event.on_create_err` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-addeventmodal-save_event-on_create_err) |
| 1503 | def | `AddEventModal._on_committed` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-addeventmodal-_on_committed) |
| 1533 | def | `AddEventModal._save_local_event` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-addeventmodal-_save_local_event) |
| 1560 | def | `AddEventModal._set_error` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-addeventmodal-_set_error) |
| 1569 | class | `ImportStep1Modal` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep1modal) |
| 1581 | def | `ImportStep1Modal.__init__` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep1modal-__init__) |
| 1762 | def | `ImportStep1Modal._update_middle_border` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep1modal-_update_middle_border) |
| 1770 | def | `ImportStep1Modal.open_file_manager` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep1modal-open_file_manager) |
| 1785 | def | `ImportStep1Modal._open_android_saf_picker` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep1modal-_open_android_saf_picker) |
| 1830 | def | `ImportStep1Modal._on_saf_result` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep1modal-_on_saf_result) |
| 1846 | def | `ImportStep1Modal._copy_uri_and_select` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep1modal-_copy_uri_and_select) |
| 1895 | def | `ImportStep1Modal._on_plyer_file_selected` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep1modal-_on_plyer_file_selected) |
| 1900 | def | `ImportStep1Modal._on_android_file_selected` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep1modal-_on_android_file_selected) |
| 1909 | def | `ImportStep1Modal.select_path` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep1modal-select_path) |
| 1924 | def | `ImportStep1Modal.exit_manager` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep1modal-exit_manager) |
| 1927 | def | `ImportStep1Modal._set_loading` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep1modal-_set_loading) |
| 1934 | def | `ImportStep1Modal.analyze_data` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep1modal-analyze_data) |
| 1953 | def | `ImportStep1Modal.on_parse_success` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep1modal-on_parse_success) |
| 1964 | def | `ImportStep1Modal.on_parse_failure` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep1modal-on_parse_failure) |
| 1989 | def | `ImportStep1Modal.on_parse_error` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep1modal-on_parse_error) |
| 1997 | def | `_normalize_input_date` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-_normalize_input_date) |
| 2018 | def | `missing_import_fields` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-missing_import_fields) |
| 2025 | def | `_default_row_fields` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-_default_row_fields) |
| 2042 | class | `EditImportRowModal` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-editimportrowmodal) |
| 2045 | def | `EditImportRowModal.__init__` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-editimportrowmodal-__init__) |
| 2140 | def | `EditImportRowModal._save` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-editimportrowmodal-_save) |
| 2183 | class | `ImportStep2Modal` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep2modal) |
| 2184 | def | `ImportStep2Modal.__init__` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep2modal-__init__) |
| 2468 | def | `ImportStep2Modal.__init__._sync_btn_box_layout` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep2modal-__init__-_sync_btn_box_layout) |
| 2487 | def | `ImportStep2Modal._sync_status_height` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep2modal-_sync_status_height) |
| 2497 | def | `ImportStep2Modal._unresolved_count` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep2modal-_unresolved_count) |
| 2505 | def | `ImportStep2Modal._refresh_summary_and_button` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep2modal-_refresh_summary_and_button) |
| 2516 | def | `ImportStep2Modal._update_invalid_card_visual` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep2modal-_update_invalid_card_visual) |
| 2544 | def | `ImportStep2Modal._open_edit_modal` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep2modal-_open_edit_modal) |
| 2549 | def | `ImportStep2Modal._on_row_edited` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep2modal-_on_row_edited) |
| 2557 | def | `ImportStep2Modal._toggle_skip_line` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep2modal-_toggle_skip_line) |
| 2567 | def | `ImportStep2Modal._apply_batch_dates` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep2modal-_apply_batch_dates) |
| 2616 | def | `ImportStep2Modal.check_conflicts` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep2modal-check_conflicts) |
| 2650 | def | `ImportStep2Modal.on_resolve_success` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep2modal-on_resolve_success) |
| 2660 | def | `ImportStep2Modal.on_resolve_failure` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep2modal-on_resolve_failure) |
| 2673 | def | `ImportStep2Modal._run_conflict_check` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep2modal-_run_conflict_check) |
| 2684 | def | `ImportStep2Modal.on_check_success` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep2modal-on_check_success) |
| 2709 | def | `ImportStep2Modal.on_commit_success` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep2modal-on_commit_success) |
| 2714 | def | `ImportStep2Modal.on_check_failure` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep2modal-on_check_failure) |
| 2721 | def | `ImportStep2Modal.on_check_error` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep2modal-on_check_error) |
| 2731 | class | `ImportStep3Modal` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep3modal) |
| 2732 | def | `ImportStep3Modal.__init__` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep3modal-__init__) |
| 2853 | def | `ImportStep3Modal.commit_safe` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep3modal-commit_safe) |
| 2857 | def | `ImportStep3Modal.commit_all` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep3modal-commit_all) |
| 2874 | def | `ImportStep3Modal._do_commit` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep3modal-_do_commit) |
| 2892 | def | `ImportStep3Modal.on_commit_success` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep3modal-on_commit_success) |
| 2897 | def | `ImportStep3Modal.on_commit_failure` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep3modal-on_commit_failure) |
| 2903 | def | `ImportStep3Modal.on_commit_error` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-importstep3modal-on_commit_error) |
| 2911 | class | `EventDetailModal` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-eventdetailmodal) |
| 2920 | def | `EventDetailModal.__init__` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-eventdetailmodal-__init__) |
| 2941 | def | `EventDetailModal.__init__.on_reminders_loaded` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-eventdetailmodal-__init__-on_reminders_loaded) |
| 3142 | def | `EventDetailModal._format_time_str` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-eventdetailmodal-_format_time_str) |
| 3155 | def | `EventDetailModal.open_edit_time_picker` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-eventdetailmodal-open_edit_time_picker) |
| 3163 | def | `EventDetailModal._on_time_saved` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-eventdetailmodal-_on_time_saved) |
| 3184 | def | `EventDetailModal.open_offset_picker` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-eventdetailmodal-open_offset_picker) |
| 3191 | def | `EventDetailModal._on_offset_chosen` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-eventdetailmodal-_on_offset_chosen) |
| 3203 | def | `EventDetailModal._arm_alarm` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-eventdetailmodal-_arm_alarm) |
| 3231 | def | `EventDetailModal._arm_alarm.on_audit_ok` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-eventdetailmodal-_arm_alarm-on_audit_ok) |
| 3235 | def | `EventDetailModal._arm_alarm.on_audit_fail_or_err` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-eventdetailmodal-_arm_alarm-on_audit_fail_or_err) |
| 3249 | def | `EventDetailModal.toggle_important` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-eventdetailmodal-toggle_important) |
| 3287 | def | `EventDetailModal.toggle_important._revert_important` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-eventdetailmodal-toggle_important-_revert_important) |
| 3317 | def | `EventDetailModal.delete_event` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-eventdetailmodal-delete_event) |
| 3327 | def | `EventDetailModal.delete_event.on_del_ok` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-eventdetailmodal-delete_event-on_del_ok) |
| 3332 | def | `EventDetailModal.delete_event.on_del_fail` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-eventdetailmodal-delete_event-on_del_fail) |
| 3343 | def | `EventDetailModal.delete_event.on_del_err` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-eventdetailmodal-delete_event-on_del_err) |
| 3360 | def | `EventDetailModal._remove_from_local_store` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-eventdetailmodal-_remove_from_local_store) |
| 3376 | class | `TasksQueueModal` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-tasksqueuemodal) |
| 3379 | def | `TasksQueueModal.__init__` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-tasksqueuemodal-__init__) |
| 3473 | def | `TasksQueueModal._set_status` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-tasksqueuemodal-_set_status) |
| 3477 | def | `TasksQueueModal.open_add_priority_picker` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-tasksqueuemodal-open_add_priority_picker) |
| 3484 | def | `TasksQueueModal._on_add_priority_chosen` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-tasksqueuemodal-_on_add_priority_chosen) |
| 3488 | def | `TasksQueueModal.load_tasks` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-tasksqueuemodal-load_tasks) |
| 3499 | def | `TasksQueueModal._render_tasks` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-tasksqueuemodal-_render_tasks) |
| 3550 | def | `TasksQueueModal._pick_row_priority` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-tasksqueuemodal-_pick_row_priority) |
| 3551 | def | `TasksQueueModal._pick_row_priority._update` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-tasksqueuemodal-_pick_row_priority-_update) |
| 3562 | def | `TasksQueueModal._delete_task` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-tasksqueuemodal-_delete_task) |
| 3570 | def | `TasksQueueModal.add_task` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-tasksqueuemodal-add_task) |
| 3592 | def | `TasksQueueModal.schedule_all` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-tasksqueuemodal-schedule_all) |
| 3603 | def | `TasksQueueModal._on_schedule_ok` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-event_modals-py-tasksqueuemodal-_on_schedule_ok) |

### `sourceCode/FE/event_store.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 24 | def | `normalize` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-event_store-py-normalize) |
| 57 | class | `EventStore` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-event_store-py-eventstore) |
| 58 | def | `EventStore.__init__` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-event_store-py-eventstore-__init__) |
| 68 | def | `EventStore.set_events` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-event_store-py-eventstore-set_events) |
| 75 | def | `EventStore.use_demo` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-event_store-py-eventstore-use_demo) |
| 83 | def | `EventStore.by_date` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-event_store-py-eventstore-by_date) |
| 90 | def | `EventStore.on_change` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-event_store-py-eventstore-on_change) |
| 96 | def | `EventStore.refresh` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-event_store-py-eventstore-refresh) |
| 112 | def | `EventStore.refresh.ok` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-event_store-py-eventstore-refresh-ok) |
| 120 | def | `EventStore.refresh.fail` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-event_store-py-eventstore-refresh-fail) |
| 128 | def | `EventStore.refresh_suggestions` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-event_store-py-eventstore-refresh_suggestions) |
| 134 | def | `EventStore.refresh_suggestions.apply` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-event_store-py-eventstore-refresh_suggestions-apply) |
| 139 | def | `EventStore.refresh_suggestions.ok` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-event_store-py-eventstore-refresh_suggestions-ok) |
| 153 | def | `EventStore._fetch_range` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-event_store-py-eventstore-_fetch_range) |
| 161 | def | `EventStore._fetch_range.request` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-event_store-py-eventstore-_fetch_range-request) |
| 164 | def | `EventStore._fetch_range.request.ok` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-event_store-py-eventstore-_fetch_range-request-ok) |
| 182 | def | `EventStore._fetch_range.request.abort` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-event_store-py-eventstore-_fetch_range-request-abort) |
| 187 | def | `EventStore._fetch_range.request.failed` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-event_store-py-eventstore-_fetch_range-request-failed) |
| 191 | def | `EventStore._fetch_range.request.error` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-event_store-py-eventstore-_fetch_range-request-error) |
| 198 | def | `EventStore.ensure_date_loaded` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-event_store-py-eventstore-ensure_date_loaded) |

### `sourceCode/FE/fallback.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 94 | def | `_has_clock_marker` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-fallback-py-_has_clock_marker) |
| 101 | def | `_strip_clock` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-fallback-py-_strip_clock) |
| 107 | def | `_hour24` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-fallback-py-_hour24) |
| 118 | def | `parse_clock_window` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-fallback-py-parse_clock_window) |
| 136 | def | `parse_clock_constraint` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-fallback-py-parse_clock_constraint) |
| 162 | def | `_ceil_15m` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-fallback-py-_ceil_15m) |
| 175 | def | `_range_minutes` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-fallback-py-_range_minutes) |
| 180 | def | `clip_slot_to_window` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-fallback-py-clip_slot_to_window) |
| 219 | def | `slice_slots_to_duration` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-fallback-py-slice_slots_to_duration) |
| 276 | def | `is_timeout` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-fallback-py-is_timeout) |
| 283 | def | `_word_to_int` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-fallback-py-_word_to_int) |
| 298 | def | `_extract_casual_duration` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-fallback-py-_extract_casual_duration) |
| 328 | def | `parse_request` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-fallback-py-parse_request) |

### `sourceCode/FE/main.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 32 | class | `MainApp` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-main-py-mainapp) |
| 35 | def | `MainApp.build` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-main-py-mainapp-build) |
| 58 | def | `MainApp._on_keyboard` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-main-py-mainapp-_on_keyboard) |
| 82 | def | `MainApp._show_exit_toast` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-main-py-mainapp-_show_exit_toast) |
| 111 | def | `MainApp._hide_exit_toast` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-main-py-mainapp-_hide_exit_toast) |

### `sourceCode/FE/notifier.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 43 | def | `get_snooze_interval` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-get_snooze_interval) |
| 48 | def | `set_snooze_interval` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-set_snooze_interval) |
| 54 | class | `DeviceNotificationModal` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-devicenotificationmodal) |
| 63 | def | `DeviceNotificationModal.__init__` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-devicenotificationmodal-__init__) |
| 157 | def | `DeviceNotificationModal._tick` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-devicenotificationmodal-_tick) |
| 167 | def | `DeviceNotificationModal.confirm_action` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-devicenotificationmodal-confirm_action) |
| 175 | def | `DeviceNotificationModal.snooze_action` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-devicenotificationmodal-snooze_action) |
| 184 | def | `_default_timer` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-_default_timer) |
| 198 | def | `_android_notify` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-_android_notify) |
| 266 | def | `_default_notify` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-_default_notify) |
| 282 | class | `ReminderScheduler` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-reminderscheduler) |
| 283 | def | `ReminderScheduler.__init__` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-reminderscheduler-__init__) |
| 293 | def | `ReminderScheduler.schedule` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-reminderscheduler-schedule) |
| 325 | def | `ReminderScheduler._is_valid_event_id` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-reminderscheduler-_is_valid_event_id) |
| 331 | def | `ReminderScheduler.schedule_snooze` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-reminderscheduler-schedule_snooze) |
| 344 | def | `ReminderScheduler._format_start_time` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-reminderscheduler-_format_start_time) |
| 355 | def | `ReminderScheduler.schedule_from_confirm` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-reminderscheduler-schedule_from_confirm) |
| 371 | def | `ReminderScheduler.cancel` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-reminderscheduler-cancel) |
| 381 | def | `ReminderScheduler.cancel_all` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-reminderscheduler-cancel_all) |
| 390 | def | `ReminderScheduler.sync_from_backend` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-reminderscheduler-sync_from_backend) |
| 397 | def | `ReminderScheduler.sync_from_backend._on_ok` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-reminderscheduler-sync_from_backend-_on_ok) |
| 434 | def | `ReminderScheduler.pending` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-reminderscheduler-pending) |
| 437 | def | `ReminderScheduler._fire` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-reminderscheduler-_fire) |
| 473 | def | `ReminderScheduler._take_over_from_service` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-reminderscheduler-_take_over_from_service) |
| 489 | def | `ReminderScheduler.report_service_deliveries` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-reminderscheduler-report_service_deliveries) |
| 513 | def | `ReminderScheduler.apply_cancellations` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-reminderscheduler-apply_cancellations) |
| 520 | def | `ReminderScheduler._on_confirmed` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-reminderscheduler-_on_confirmed) |
| 529 | def | `ReminderScheduler._on_snoozed` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-reminderscheduler-_on_snoozed) |
| 545 | def | `request_android_notification_permission` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-request_android_notification_permission) |
| 562 | def | `_get_alarm_queue_path` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-_get_alarm_queue_path) |
| 587 | def | `_device_queue` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-_device_queue) |
| 598 | def | `android_alarm` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-android_alarm) |
| 630 | def | `cancel_android_alarm` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-notifier-py-cancel_android_alarm) |

### `sourceCode/FE/oauth_flow.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 28 | class | `CallbackResult` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-oauth_flow-py-callbackresult) |
| 33 | def | `redirect_port` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-oauth_flow-py-redirect_port) |
| 41 | class | `_Server` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-oauth_flow-py-_server) |
| 48 | class | `_Handler` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-oauth_flow-py-_handler) |
| 51 | def | `_Handler.do_GET` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-oauth_flow-py-_handler-do_get) |
| 68 | def | `_Handler._reply` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-oauth_flow-py-_handler-_reply) |
| 77 | def | `_Handler.log_message` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-oauth_flow-py-_handler-log_message) |
| 81 | class | `LoopbackReceiver` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-oauth_flow-py-loopbackreceiver) |
| 84 | def | `LoopbackReceiver.__init__` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-oauth_flow-py-loopbackreceiver-__init__) |
| 91 | def | `LoopbackReceiver.wait` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-oauth_flow-py-loopbackreceiver-wait) |
| 102 | def | `LoopbackReceiver._serve` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-oauth_flow-py-loopbackreceiver-_serve) |
| 112 | def | `LoopbackReceiver.cancel` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-oauth_flow-py-loopbackreceiver-cancel) |

### `sourceCode/FE/screen_manager.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 14 | class | `AppScreenManager` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-screen_manager-py-appscreenmanager) |
| 17 | def | `AppScreenManager.__init__` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-screen_manager-py-appscreenmanager-__init__) |
| 32 | def | `AppScreenManager.handle_back_button` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-screen_manager-py-appscreenmanager-handle_back_button) |

### `sourceCode/FE/search_screen.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 52 | class | `EventCard` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-eventcard) |
| 60 | def | `EventCard.__init__` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-eventcard-__init__) |
| 164 | def | `EventCard._priority_tag` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-eventcard-_priority_tag) |
| 171 | def | `EventCard._on_content_height` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-eventcard-_on_content_height) |
| 174 | def | `EventCard._update_important_badge` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-eventcard-_update_important_badge) |
| 188 | def | `EventCard.on_release` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-eventcard-on_release) |
| 193 | def | `EventCard._on_event_updated` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-eventcard-_on_event_updated) |
| 227 | def | `EventCard.get_color` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-eventcard-get_color) |
| 237 | def | `EventCard.update_canvas` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-eventcard-update_canvas) |
| 244 | class | `NavTab` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-navtab) |
| 245 | def | `NavTab.__init__` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-navtab-__init__) |
| 273 | def | `NavTab.update_canvas` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-navtab-update_canvas) |
| 278 | def | `NavTab.on_release` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-navtab-on_release) |
| 293 | class | `SearchScreen` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen) |
| 294 | def | `SearchScreen.__init__` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-__init__) |
| 324 | def | `SearchScreen._on_store_changed` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-_on_store_changed) |
| 332 | def | `SearchScreen.show_loading` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-show_loading) |
| 345 | def | `SearchScreen.hide_loading` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-hide_loading) |
| 352 | def | `SearchScreen._cancel_progressive_rendering` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-_cancel_progressive_rendering) |
| 360 | def | `SearchScreen.on_pre_enter` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-on_pre_enter) |
| 368 | def | `SearchScreen.on_enter` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-on_enter) |
| 379 | def | `SearchScreen.on_enter._after_refresh` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-on_enter-_after_refresh) |
| 386 | def | `SearchScreen.on_leave` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-on_leave) |
| 390 | def | `SearchScreen._on_store_refresh_done` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-_on_store_refresh_done) |
| 396 | def | `SearchScreen.build_ui` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-build_ui) |
| 413 | def | `SearchScreen.build_ui.update_input_border` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-build_ui-update_input_border) |
| 524 | def | `SearchScreen.switch_mode` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-switch_mode) |
| 560 | def | `SearchScreen.open_filter_modal` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-open_filter_modal) |
| 584 | def | `SearchScreen.open_filter_modal.update_modal_bg` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-open_filter_modal-update_modal_bg) |
| 605 | def | `SearchScreen.open_filter_modal.update_filter` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-open_filter_modal-update_filter) |
| 668 | def | `SearchScreen.open_filter_modal._pick_bound` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-open_filter_modal-_pick_bound) |
| 670 | def | `SearchScreen.open_filter_modal._pick_bound._picked` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-open_filter_modal-_pick_bound-_picked) |
| 695 | def | `SearchScreen.open_filter_modal._clear_all` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-open_filter_modal-_clear_all) |
| 718 | def | `SearchScreen.open_filter_modal.update_btn_bg` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-open_filter_modal-update_btn_bg) |
| 731 | def | `SearchScreen.apply_filters` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-apply_filters) |
| 737 | def | `SearchScreen._on_scroll` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-_on_scroll) |
| 742 | def | `SearchScreen._set_search_results` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-_set_search_results) |
| 762 | def | `SearchScreen._render_next_batch` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-_render_next_batch) |
| 782 | def | `SearchScreen._step_render` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-_step_render) |
| 813 | def | `SearchScreen.on_text_change` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-on_text_change) |
| 824 | def | `SearchScreen._redirect_to` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-_redirect_to) |
| 829 | def | `SearchScreen._show_redirect_banner` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-_show_redirect_banner) |
| 860 | def | `SearchScreen.perform_search` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-perform_search) |
| 870 | def | `SearchScreen._matches_schedule_filters` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-_matches_schedule_filters) |
| 895 | def | `SearchScreen._perform_schedule_search` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-_perform_schedule_search) |
| 919 | def | `SearchScreen._on_schedule_search_ok` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-_on_schedule_search_ok) |
| 941 | def | `SearchScreen._local_schedule_filter` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-_local_schedule_filter) |
| 969 | def | `SearchScreen._perform_academic_search` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-_perform_academic_search) |
| 998 | def | `SearchScreen._on_academic_ok` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-_on_academic_ok) |
| 1108 | def | `SearchScreen._on_academic_error` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-_on_academic_error) |
| 1127 | def | `SearchScreen.reset_state` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-searchscreen-reset_state) |
| 1154 | class | `TestApp` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-testapp) |
| 1155 | def | `TestApp.build` | [xem](reference/07-fe-man-hinh.md#sourcecode-fe-search_screen-py-testapp-build) |

### `sourceCode/FE/secure_store.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 25 | def | `_device_key` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-secure_store-py-_device_key) |
| 42 | def | `_keys` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-secure_store-py-_keys) |
| 48 | def | `_xor` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-secure_store-py-_xor) |
| 56 | def | `seal` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-secure_store-py-seal) |
| 64 | def | `unseal` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-secure_store-py-unseal) |
| 80 | def | `save_sessions` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-secure_store-py-save_sessions) |
| 84 | def | `load_sessions` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-secure_store-py-load_sessions) |
| 104 | def | `seal_plaintext_history` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-secure_store-py-seal_plaintext_history) |

### `sourceCode/FE/service/main.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 42 | def | `_get_queue_path` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-service-main-py-_get_queue_path) |
| 64 | def | `_send_notification` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-service-main-py-_send_notification) |
| 125 | def | `_fire_alarm` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-service-main-py-_fire_alarm) |
| 140 | def | `_run_loop` | [xem](reference/06-fe-nen-tang.md#sourcecode-fe-service-main-py-_run_loop) |

### `sourceCode/FE/side_bar_menu.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 44 | def | `_perform_local_signout` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-_perform_local_signout) |
| 77 | class | `AccountSettingsModal` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-accountsettingsmodal) |
| 79 | def | `AccountSettingsModal.__init__` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-accountsettingsmodal-__init__) |
| 204 | def | `AccountSettingsModal._set_status` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-accountsettingsmodal-_set_status) |
| 208 | def | `AccountSettingsModal._do_update_username` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-accountsettingsmodal-_do_update_username) |
| 216 | def | `AccountSettingsModal._do_update_username._ok` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-accountsettingsmodal-_do_update_username-_ok) |
| 238 | def | `AccountSettingsModal._do_change_password` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-accountsettingsmodal-_do_change_password) |
| 246 | def | `AccountSettingsModal._do_change_password._ok` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-accountsettingsmodal-_do_change_password-_ok) |
| 267 | def | `AccountSettingsModal._do_delete_account` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-accountsettingsmodal-_do_delete_account) |
| 271 | def | `AccountSettingsModal._do_delete_account._ok` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-accountsettingsmodal-_do_delete_account-_ok) |
| 287 | class | `UserAccountWidget` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-useraccountwidget) |
| 288 | def | `UserAccountWidget.__init__` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-useraccountwidget-__init__) |
| 328 | def | `UserAccountWidget._set_expanded` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-useraccountwidget-_set_expanded) |
| 336 | def | `UserAccountWidget.on_release` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-useraccountwidget-on_release) |
| 340 | def | `UserAccountWidget.open_account_settings` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-useraccountwidget-open_account_settings) |
| 344 | def | `UserAccountWidget.do_logout` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-useraccountwidget-do_logout) |
| 352 | class | `SimpleTimePicker` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-simpletimepicker) |
| 361 | def | `SimpleTimePicker.__init__` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-simpletimepicker-__init__) |
| 430 | def | `SimpleTimePicker._choose` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-simpletimepicker-_choose) |
| 448 | class | `DownwardDropDown` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-downwarddropdown) |
| 453 | def | `DownwardDropDown.__init__` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-downwarddropdown-__init__) |
| 458 | def | `DownwardDropDown._reposition` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-downwarddropdown-_reposition) |
| 469 | class | `DownwardSpinnerOption` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-downwardspinneroption) |
| 475 | def | `DownwardSpinnerOption.__init__` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-downwardspinneroption-__init__) |
| 485 | class | `DurationSpinnerModal` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-durationspinnermodal) |
| 495 | def | `DurationSpinnerModal.__init__` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-durationspinnermodal-__init__) |
| 618 | def | `DurationSpinnerModal._update_spinner_border` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-durationspinnermodal-_update_spinner_border) |
| 623 | def | `DurationSpinnerModal._decrement` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-durationspinnermodal-_decrement) |
| 629 | def | `DurationSpinnerModal._increment` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-durationspinnermodal-_increment) |
| 635 | def | `DurationSpinnerModal._on_spinner_text` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-durationspinnermodal-_on_spinner_text) |
| 643 | def | `DurationSpinnerModal._confirm` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-durationspinnermodal-_confirm) |
| 656 | class | `SchedulePreferencesDialog` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog) |
| 657 | def | `SchedulePreferencesDialog.__init__` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-__init__) |
| 715 | def | `SchedulePreferencesDialog.tf_break` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-tf_break) |
| 716 | class | `SchedulePreferencesDialog.tf_break._TfProxy` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-tf_break-_tfproxy) |
| 717 | def | `SchedulePreferencesDialog.tf_break._TfProxy.__init__` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-tf_break-_tfproxy-__init__) |
| 720 | def | `SchedulePreferencesDialog.tf_break._TfProxy.text` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-tf_break-_tfproxy-text) |
| 723 | def | `SchedulePreferencesDialog.tf_break._TfProxy.text#2` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-tf_break-_tfproxy-text-2) |
| 733 | def | `SchedulePreferencesDialog.tf_max_duration` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-tf_max_duration) |
| 734 | class | `SchedulePreferencesDialog.tf_max_duration._TfProxy` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-tf_max_duration-_tfproxy) |
| 735 | def | `SchedulePreferencesDialog.tf_max_duration._TfProxy.__init__` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-tf_max_duration-_tfproxy-__init__) |
| 738 | def | `SchedulePreferencesDialog.tf_max_duration._TfProxy.text` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-tf_max_duration-_tfproxy-text) |
| 741 | def | `SchedulePreferencesDialog.tf_max_duration._TfProxy.text#2` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-tf_max_duration-_tfproxy-text-2) |
| 750 | def | `SchedulePreferencesDialog.show_time_picker` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-show_time_picker) |
| 762 | def | `SchedulePreferencesDialog.on_time_save` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-on_time_save) |
| 769 | def | `SchedulePreferencesDialog.show_break_picker` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-show_break_picker) |
| 780 | def | `SchedulePreferencesDialog.on_break_save` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-on_break_save) |
| 785 | def | `SchedulePreferencesDialog.show_max_duration_picker` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-show_max_duration_picker) |
| 796 | def | `SchedulePreferencesDialog.on_max_duration_save` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-on_max_duration_save) |
| 801 | def | `SchedulePreferencesDialog.save_preferences` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-schedulepreferencesdialog-save_preferences) |
| 825 | class | `SideBarMenu` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu) |
| 826 | def | `SideBarMenu.__init__` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu-__init__) |
| 1064 | def | `SideBarMenu._update_header_canvas` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu-_update_header_canvas) |
| 1069 | def | `SideBarMenu._on_snooze_changed` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu-_on_snooze_changed) |
| 1088 | def | `SideBarMenu.tf_break` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu-tf_break) |
| 1090 | class | `SideBarMenu.tf_break._TfProxy` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu-tf_break-_tfproxy) |
| 1091 | def | `SideBarMenu.tf_break._TfProxy.__init__` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu-tf_break-_tfproxy-__init__) |
| 1094 | def | `SideBarMenu.tf_break._TfProxy.text` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu-tf_break-_tfproxy-text) |
| 1097 | def | `SideBarMenu.tf_break._TfProxy.text#2` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu-tf_break-_tfproxy-text-2) |
| 1107 | def | `SideBarMenu.tf_max_duration` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu-tf_max_duration) |
| 1109 | class | `SideBarMenu.tf_max_duration._TfProxy` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu-tf_max_duration-_tfproxy) |
| 1110 | def | `SideBarMenu.tf_max_duration._TfProxy.__init__` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu-tf_max_duration-_tfproxy-__init__) |
| 1113 | def | `SideBarMenu.tf_max_duration._TfProxy.text` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu-tf_max_duration-_tfproxy-text) |
| 1116 | def | `SideBarMenu.tf_max_duration._TfProxy.text#2` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu-tf_max_duration-_tfproxy-text-2) |
| 1125 | def | `SideBarMenu.show_time_picker` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu-show_time_picker) |
| 1138 | def | `SideBarMenu.on_time_save` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu-on_time_save) |
| 1146 | def | `SideBarMenu.set_program` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu-set_program) |
| 1151 | def | `SideBarMenu.toggle_program` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu-toggle_program) |
| 1155 | def | `SideBarMenu._open_tasks_queue` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu-_open_tasks_queue) |
| 1161 | def | `SideBarMenu.show_break_picker` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu-show_break_picker) |
| 1173 | def | `SideBarMenu.on_break_save` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu-on_break_save) |
| 1179 | def | `SideBarMenu.show_max_duration_picker` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu-show_max_duration_picker) |
| 1191 | def | `SideBarMenu.on_max_duration_save` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu-on_max_duration_save) |
| 1197 | def | `SideBarMenu.save_preferences` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu-save_preferences) |
| 1221 | def | `SideBarMenu.save_preferences.on_ok` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu-save_preferences-on_ok) |
| 1242 | def | `SideBarMenu.save_preferences.on_fail` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu-save_preferences-on_fail) |
| 1247 | def | `SideBarMenu.save_preferences.on_local_only` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu-save_preferences-on_local_only) |
| 1259 | def | `SideBarMenu.load_preferences` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu-load_preferences) |
| 1291 | def | `SideBarMenu.load_preferences.on_server_pref` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu-load_preferences-on_server_pref) |
| 1316 | def | `SideBarMenu.update_canvas` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu-update_canvas) |
| 1320 | def | `SideBarMenu.open` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu-open) |
| 1343 | def | `SideBarMenu.animate_close` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu-animate_close) |
| 1352 | def | `SideBarMenu.on_touch_down` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-sidebarmenu-on_touch_down) |
| 1365 | class | `TestApp` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-testapp) |
| 1366 | def | `TestApp.build` | [xem](reference/08-fe-modal-sidebar.md#sourcecode-fe-side_bar_menu-py-testapp-build) |

### `tests/bench_pure.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 49 | def | `percentile` | [xem](reference/11-tests.md#tests-bench_pure-py-percentile) |
| 55 | def | `measure` | [xem](reference/11-tests.md#tests-bench_pure-py-measure) |
| 68 | def | `slope` | [xem](reference/11-tests.md#tests-bench_pure-py-slope) |
| 78 | def | `hardware` | [xem](reference/11-tests.md#tests-bench_pure-py-hardware) |
| 88 | def | `make_events` | [xem](reference/11-tests.md#tests-bench_pure-py-make_events) |
| 101 | def | `make_csv` | [xem](reference/11-tests.md#tests-bench_pure-py-make_csv) |
| 114 | def | `make_prompt` | [xem](reference/11-tests.md#tests-bench_pure-py-make_prompt) |
| 122 | def | `build_free_slots` | [xem](reference/11-tests.md#tests-bench_pure-py-build_free_slots) |
| 127 | def | `build_normalizer` | [xem](reference/11-tests.md#tests-bench_pure-py-build_normalizer) |
| 135 | def | `build_temporal` | [xem](reference/11-tests.md#tests-bench_pure-py-build_temporal) |
| 139 | def | `build_validator` | [xem](reference/11-tests.md#tests-bench_pure-py-build_validator) |
| 145 | def | `build_parser` | [xem](reference/11-tests.md#tests-bench_pure-py-build_parser) |
| 150 | def | `build_crypto_roundtrip` | [xem](reference/11-tests.md#tests-bench_pure-py-build_crypto_roundtrip) |
| 166 | def | `main` | [xem](reference/11-tests.md#tests-bench_pure-py-main) |

### `tests/conftest.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 40 | def | `_bigint_as_integer` | [xem](reference/11-tests.md#tests-conftest-py-_bigint_as_integer) |
| 45 | def | `_isolate_runtime_output` | [xem](reference/11-tests.md#tests-conftest-py-_isolate_runtime_output) |
| 56 | def | `_isolate_runtime_output._down` | [xem](reference/11-tests.md#tests-conftest-py-_isolate_runtime_output-_down) |
| 63 | def | `engine` | [xem](reference/11-tests.md#tests-conftest-py-engine) |
| 77 | def | `db` | [xem](reference/11-tests.md#tests-conftest-py-db) |
| 84 | def | `client` | [xem](reference/11-tests.md#tests-conftest-py-client) |
| 85 | def | `client._override` | [xem](reference/11-tests.md#tests-conftest-py-client-_override) |
| 94 | class | `Account` | [xem](reference/11-tests.md#tests-conftest-py-account) |
| 95 | def | `Account.__init__` | [xem](reference/11-tests.md#tests-conftest-py-account-__init__) |
| 101 | def | `register` | [xem](reference/11-tests.md#tests-conftest-py-register) |
| 103 | def | `register._make` | [xem](reference/11-tests.md#tests-conftest-py-register-_make) |
| 114 | def | `alice` | [xem](reference/11-tests.md#tests-conftest-py-alice) |
| 119 | def | `bob` | [xem](reference/11-tests.md#tests-conftest-py-bob) |
| 123 | def | `class_row` | [xem](reference/11-tests.md#tests-conftest-py-class_row) |

### `tests/test_ai_layer.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 17 | def | `llm` | [xem](reference/11-tests.md#tests-test_ai_layer-py-llm) |
| 21 | def | `llm.wrapped` | [xem](reference/11-tests.md#tests-test_ai_layer-py-llm-wrapped) |
| 29 | def | `reply` | [xem](reference/11-tests.md#tests-test_ai_layer-py-reply) |
| 33 | def | `understand` | [xem](reference/11-tests.md#tests-test_ai_layer-py-understand) |
| 38 | def | `test_AI01_happy_path_extracts_intent_duration_and_window` | [xem](reference/11-tests.md#tests-test_ai_layer-py-test_ai01_happy_path_extracts_intent_duration_and_window) |
| 48 | def | `test_AI02_model_hallucinated_duration_is_overridden_by_the_users_words` | [xem](reference/11-tests.md#tests-test_ai_layer-py-test_ai02_model_hallucinated_duration_is_overridden_by_the_users_words) |
| 53 | def | `test_AI03_invented_date_not_in_prompt_is_discarded` | [xem](reference/11-tests.md#tests-test_ai_layer-py-test_ai03_invented_date_not_in_prompt_is_discarded) |
| 59 | def | `test_AI04_malformed_json_is_retried_once_then_falls_back` | [xem](reference/11-tests.md#tests-test_ai_layer-py-test_ai04_malformed_json_is_retried_once_then_falls_back) |
| 67 | def | `test_AI05_llm_down_returns_200_fallback_never_500` | [xem](reference/11-tests.md#tests-test_ai_layer-py-test_ai05_llm_down_returns_200_fallback_never_500) |
| 75 | def | `test_AI06_every_failure_is_logged_in_db_and_in_taxonomy_file` | [xem](reference/11-tests.md#tests-test_ai_layer-py-test_ai06_every_failure_is_logged_in_db_and_in_taxonomy_file) |
| 90 | def | `test_AI07_dirty_input_still_yields_clean_extraction` | [xem](reference/11-tests.md#tests-test_ai_layer-py-test_ai07_dirty_input_still_yields_clean_extraction) |
| 95 | def | `test_AI08_profanity_is_flagged_for_the_ui` | [xem](reference/11-tests.md#tests-test_ai_layer-py-test_ai08_profanity_is_flagged_for_the_ui) |
| 99 | def | `test_AI09_missing_duration_triggers_clarifying_question` | [xem](reference/11-tests.md#tests-test_ai_layer-py-test_ai09_missing_duration_triggers_clarifying_question) |
| 104 | def | `test_AI10_vague_date_asks_instead_of_guessing` | [xem](reference/11-tests.md#tests-test_ai_layer-py-test_ai10_vague_date_asks_instead_of_guessing) |
| 109 | def | `test_AI11_prompt_is_sanitized_before_leaving_the_server` | [xem](reference/11-tests.md#tests-test_ai_layer-py-test_ai11_prompt_is_sanitized_before_leaving_the_server) |
| 117 | def | `test_AI12_new_root_prompt_abandons_pending_proposals_but_reschedule_does_not` | [xem](reference/11-tests.md#tests-test_ai_layer-py-test_ai12_new_root_prompt_abandons_pending_proposals_but_reschedule_does_not) |
| 133 | def | `test_AI13_abandonment_never_touches_another_users_proposals` | [xem](reference/11-tests.md#tests-test_ai_layer-py-test_ai13_abandonment_never_touches_another_users_proposals) |
| 151 | def | `test_AI14_llm_calls_are_only_allowed_to_private_hosts` | [xem](reference/11-tests.md#tests-test_ai_layer-py-test_ai14_llm_calls_are_only_allowed_to_private_hosts) |
| 155 | def | `test_AI15_public_llm_endpoint_is_refused_and_falls_back` | [xem](reference/11-tests.md#tests-test_ai_layer-py-test_ai15_public_llm_endpoint_is_refused_and_falls_back) |
| 162 | def | `test_AI16_rag_index_is_per_user_and_encrypted_on_disk` | [xem](reference/11-tests.md#tests-test_ai_layer-py-test_ai16_rag_index_is_per_user_and_encrypted_on_disk) |
| 174 | def | `_event_id` | [xem](reference/11-tests.md#tests-test_ai_layer-py-_event_id) |
| 180 | def | `test_AI17_reminder_lifecycle_is_audited` | [xem](reference/11-tests.md#tests-test_ai_layer-py-test_ai17_reminder_lifecycle_is_audited) |
| 192 | def | `test_AI18_reminders_are_owner_isolated` | [xem](reference/11-tests.md#tests-test_ai_layer-py-test_ai18_reminders_are_owner_isolated) |
| 199 | def | `test_AI19_reminder_offset_limits_and_missing_event` | [xem](reference/11-tests.md#tests-test_ai_layer-py-test_ai19_reminder_offset_limits_and_missing_event) |
| 206 | def | `test_AI20_deleted_event_disappears_from_reminder_audit` | [xem](reference/11-tests.md#tests-test_ai_layer-py-test_ai20_deleted_event_disappears_from_reminder_audit) |
| 214 | def | `test_AI21_other_vague_phrases_also_trigger_a_question` | [xem](reference/11-tests.md#tests-test_ai_layer-py-test_ai21_other_vague_phrases_also_trigger_a_question) |
| 230 | def | `test_AI22_rules_read_ranges_clock_times_and_compound_durations` | [xem](reference/11-tests.md#tests-test_ai_layer-py-test_ai22_rules_read_ranges_clock_times_and_compound_durations) |
| 235 | def | `test_AI23_a_clock_time_alone_is_not_a_duration_so_the_server_asks` | [xem](reference/11-tests.md#tests-test_ai_layer-py-test_ai23_a_clock_time_alone_is_not_a_duration_so_the_server_asks) |
| 240 | def | `test_AI24_range_longer_than_twelve_hours_or_backwards_gives_no_duration` | [xem](reference/11-tests.md#tests-test_ai_layer-py-test_ai24_range_longer_than_twelve_hours_or_backwards_gives_no_duration) |

### `tests/test_be_domain_and_auth.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 13 | def | `vn` | [xem](reference/11-tests.md#tests-test_be_domain_and_auth-py-vn) |
| 17 | def | `ev` | [xem](reference/11-tests.md#tests-test_be_domain_and_auth-py-ev) |
| 23 | def | `test_BE01_naive_datetimes_are_rejected` | [xem](reference/11-tests.md#tests-test_be_domain_and_auth-py-test_be01_naive_datetimes_are_rejected) |
| 30 | def | `test_BE02_vn_to_utc_roundtrip_is_exact` | [xem](reference/11-tests.md#tests-test_be_domain_and_auth-py-test_be02_vn_to_utc_roundtrip_is_exact) |
| 37 | def | `test_BE03_round_up_to_15_minute_grid` | [xem](reference/11-tests.md#tests-test_be_domain_and_auth-py-test_be03_round_up_to_15_minute_grid) |
| 43 | def | `test_BE04_deadline_is_zero_duration_and_never_blocks` | [xem](reference/11-tests.md#tests-test_be_domain_and_auth-py-test_be04_deadline_is_zero_duration_and_never_blocks) |
| 51 | def | `test_BE05_slot_overlap_semantics` | [xem](reference/11-tests.md#tests-test_be_domain_and_auth-py-test_be05_slot_overlap_semantics) |
| 59 | def | `test_BE06_hard_conflict_detected` | [xem](reference/11-tests.md#tests-test_be_domain_and_auth-py-test_be06_hard_conflict_detected) |
| 65 | def | `test_BE07_boundary_touch_and_free_slot_are_allowed` | [xem](reference/11-tests.md#tests-test_be_domain_and_auth-py-test_be07_boundary_touch_and_free_slot_are_allowed) |
| 71 | def | `test_BE08_soft_events_and_deadlines_do_not_block` | [xem](reference/11-tests.md#tests-test_be_domain_and_auth-py-test_be08_soft_events_and_deadlines_do_not_block) |
| 77 | def | `test_BE09_candidate_inside_and_around_hard_event` | [xem](reference/11-tests.md#tests-test_be_domain_and_auth-py-test_be09_candidate_inside_and_around_hard_event) |
| 84 | def | `test_BE10_password_hash_is_salted_and_verifiable` | [xem](reference/11-tests.md#tests-test_be_domain_and_auth-py-test_be10_password_hash_is_salted_and_verifiable) |
| 91 | def | `test_BE11_token_roundtrip_and_tamper` | [xem](reference/11-tests.md#tests-test_be_domain_and_auth-py-test_be11_token_roundtrip_and_tamper) |
| 99 | def | `test_BE12_expired_and_alg_none_tokens_rejected` | [xem](reference/11-tests.md#tests-test_be_domain_and_auth-py-test_be12_expired_and_alg_none_tokens_rejected) |
| 111 | def | `test_BE13_register_creates_user_identity_and_default_preferences` | [xem](reference/11-tests.md#tests-test_be_domain_and_auth-py-test_be13_register_creates_user_identity_and_default_preferences) |
| 124 | def | `test_BE14_duplicate_username_is_409` | [xem](reference/11-tests.md#tests-test_be_domain_and_auth-py-test_be14_duplicate_username_is_409) |
| 135 | def | `test_BE15_register_input_validation` | [xem](reference/11-tests.md#tests-test_be_domain_and_auth-py-test_be15_register_input_validation) |
| 139 | def | `test_BE16_login_success_and_failures` | [xem](reference/11-tests.md#tests-test_be_domain_and_auth-py-test_be16_login_success_and_failures) |
| 146 | def | `test_BE17_login_does_not_reveal_which_field_was_wrong` | [xem](reference/11-tests.md#tests-test_be_domain_and_auth-py-test_be17_login_does_not_reveal_which_field_was_wrong) |
| 160 | def | `test_BE18_every_protected_endpoint_rejects_anonymous` | [xem](reference/11-tests.md#tests-test_be_domain_and_auth-py-test_be18_every_protected_endpoint_rejects_anonymous) |
| 165 | def | `test_BE19_garbage_and_foreign_tokens_rejected` | [xem](reference/11-tests.md#tests-test_be_domain_and_auth-py-test_be19_garbage_and_foreign_tokens_rejected) |
| 172 | def | `test_BE20_token_for_deleted_user_rejected` | [xem](reference/11-tests.md#tests-test_be_domain_and_auth-py-test_be20_token_for_deleted_user_rejected) |

### `tests/test_be_ingestion_search.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 21 | def | `test_BE21_parser_accepts_clean_csv` | [xem](reference/11-tests.md#tests-test_be_ingestion_search-py-test_be21_parser_accepts_clean_csv) |
| 27 | def | `test_BE22_parser_isolates_bad_rows_instead_of_crashing` | [xem](reference/11-tests.md#tests-test_be_ingestion_search-py-test_be22_parser_isolates_bad_rows_instead_of_crashing) |
| 42 | def | `test_BE23_parser_flags_each_kind_of_malformed_row` | [xem](reference/11-tests.md#tests-test_be_ingestion_search-py-test_be23_parser_flags_each_kind_of_malformed_row) |
| 47 | def | `test_BE24_parser_handles_empty_input_and_vietnamese_text` | [xem](reference/11-tests.md#tests-test_be_ingestion_search-py-test_be24_parser_handles_empty_input_and_vietnamese_text) |
| 54 | def | `test_BE25_export_then_reparse_is_lossless` | [xem](reference/11-tests.md#tests-test_be_ingestion_search-py-test_be25_export_then_reparse_is_lossless) |
| 62 | def | `test_BE26_parse_preview_from_pasted_text_requires_login` | [xem](reference/11-tests.md#tests-test_be_ingestion_search-py-test_be26_parse_preview_from_pasted_text_requires_login) |
| 71 | def | `test_BE27_parse_preview_rejects_empty_request` | [xem](reference/11-tests.md#tests-test_be_ingestion_search-py-test_be27_parse_preview_rejects_empty_request) |
| 75 | def | `test_BE28_parse_preview_file_upload_csv` | [xem](reference/11-tests.md#tests-test_be_ingestion_search-py-test_be28_parse_preview_file_upload_csv) |
| 83 | def | `test_BE29_resolve_preview_merges_corrections_and_skips` | [xem](reference/11-tests.md#tests-test_be_ingestion_search-py-test_be29_resolve_preview_merges_corrections_and_skips) |
| 98 | def | `test_BE30_check_conflicts_groups_weekly_series_into_one_card` | [xem](reference/11-tests.md#tests-test_be_ingestion_search-py-test_be30_check_conflicts_groups_weekly_series_into_one_card) |
| 108 | def | `test_BE31_back_to_back_classes_are_not_conflicts` | [xem](reference/11-tests.md#tests-test_be_ingestion_search-py-test_be31_back_to_back_classes_are_not_conflicts) |
| 115 | def | `test_BE32_commit_expands_weekly_occurrences_in_vn_time` | [xem](reference/11-tests.md#tests-test_be_ingestion_search-py-test_be32_commit_expands_weekly_occurrences_in_vn_time) |
| 127 | def | `test_BE33_commit_stores_utc_and_links_course` | [xem](reference/11-tests.md#tests-test_be_ingestion_search-py-test_be33_commit_stores_utc_and_links_course) |
| 136 | def | `test_BE34_reimport_replaces_only_imported_events` | [xem](reference/11-tests.md#tests-test_be_ingestion_search-py-test_be34_reimport_replaces_only_imported_events) |
| 151 | def | `test_BE35_existing_calendar_conflicts_with_new_import` | [xem](reference/11-tests.md#tests-test_be_ingestion_search-py-test_be35_existing_calendar_conflicts_with_new_import) |
| 158 | def | `test_BE36_users_cannot_see_each_others_calendar` | [xem](reference/11-tests.md#tests-test_be_ingestion_search-py-test_be36_users_cannot_see_each_others_calendar) |
| 165 | def | `test_BE37_replace_flag_never_touches_other_users` | [xem](reference/11-tests.md#tests-test_be_ingestion_search-py-test_be37_replace_flag_never_touches_other_users) |
| 176 | def | `test_BE38_commit_rejects_malformed_rows` | [xem](reference/11-tests.md#tests-test_be_ingestion_search-py-test_be38_commit_rejects_malformed_rows) |
| 183 | def | `test_BE39_find_free_slots_returns_gaps_between_events` | [xem](reference/11-tests.md#tests-test_be_ingestion_search-py-test_be39_find_free_slots_returns_gaps_between_events) |
| 196 | def | `test_BE40_availability_engine_meets_200ms_budget_for_a_semester` | [xem](reference/11-tests.md#tests-test_be_ingestion_search-py-test_be40_availability_engine_meets_200ms_budget_for_a_semester) |
| 210 | def | `_seed_search_events` | [xem](reference/11-tests.md#tests-test_be_ingestion_search-py-_seed_search_events) |
| 220 | def | `test_BE41_deadline_words_find_deadline_events` | [xem](reference/11-tests.md#tests-test_be_ingestion_search-py-test_be41_deadline_words_find_deadline_events) |
| 226 | def | `test_BE42_a_day_query_returns_that_days_events` | [xem](reference/11-tests.md#tests-test_be_ingestion_search-py-test_be42_a_day_query_returns_that_days_events) |

### `tests/test_be_oauth.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 17 | def | `_creds` | [xem](reference/11-tests.md#tests-test_be_oauth-py-_creds) |
| 23 | def | `fake_provider` | [xem](reference/11-tests.md#tests-test_be_oauth-py-fake_provider) |
| 27 | def | `fake_provider.handler` | [xem](reference/11-tests.md#tests-test_be_oauth-py-fake_provider-handler) |
| 37 | def | `start` | [xem](reference/11-tests.md#tests-test_be_oauth-py-start) |
| 43 | def | `exchange` | [xem](reference/11-tests.md#tests-test_be_oauth-py-exchange) |
| 47 | def | `test_OA01_start_returns_consent_url_with_client_id_scope_and_state` | [xem](reference/11-tests.md#tests-test_be_oauth-py-test_oa01_start_returns_consent_url_with_client_id_scope_and_state) |
| 54 | def | `test_OA02_unknown_provider_is_404_and_unconfigured_provider_is_503` | [xem](reference/11-tests.md#tests-test_be_oauth-py-test_oa02_unknown_provider_is_404_and_unconfigured_provider_is_503) |
| 60 | def | `test_OA03_first_google_login_creates_user_identity_and_default_preferences` | [xem](reference/11-tests.md#tests-test_be_oauth-py-test_oa03_first_google_login_creates_user_identity_and_default_preferences) |
| 71 | def | `test_OA04_second_login_reuses_the_account_and_token_works` | [xem](reference/11-tests.md#tests-test_be_oauth-py-test_oa04_second_login_reuses_the_account_and_token_works) |
| 81 | def | `test_OA05_github_numeric_id_is_stored_as_text` | [xem](reference/11-tests.md#tests-test_be_oauth-py-test_oa05_github_numeric_id_is_stored_as_text) |
| 88 | def | `test_OA06_bad_expired_or_wrong_provider_state_is_rejected` | [xem](reference/11-tests.md#tests-test_be_oauth-py-test_oa06_bad_expired_or_wrong_provider_state_is_rejected) |
| 96 | def | `test_OA07_a_login_token_cannot_be_used_as_oauth_state` | [xem](reference/11-tests.md#tests-test_be_oauth-py-test_oa07_a_login_token_cannot_be_used_as_oauth_state) |
| 101 | def | `test_OA08_provider_errors_become_401_or_502_never_500` | [xem](reference/11-tests.md#tests-test_be_oauth-py-test_oa08_provider_errors_become_401_or_502_never_500) |
| 107 | def | `test_OA08_provider_errors_become_401_or_502_never_500.boom` | [xem](reference/11-tests.md#tests-test_be_oauth-py-test_oa08_provider_errors_become_401_or_502_never_500-boom) |
| 114 | def | `test_OA09_secret_is_sent_to_the_provider_only_and_never_returned` | [xem](reference/11-tests.md#tests-test_be_oauth-py-test_oa09_secret_is_sent_to_the_provider_only_and_never_returned) |

### `tests/test_be_proposals.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 13 | def | `make_proposal` | [xem](reference/11-tests.md#tests-test_be_proposals-py-make_proposal) |
| 20 | def | `test_PR01_understand_returns_a_proposal_and_writes_no_event` | [xem](reference/11-tests.md#tests-test_be_proposals-py-test_pr01_understand_returns_a_proposal_and_writes_no_event) |
| 29 | def | `test_PR02_confirm_creates_task_event_reminder_and_updates_task` | [xem](reference/11-tests.md#tests-test_be_proposals-py-test_pr02_confirm_creates_task_event_reminder_and_updates_task) |
| 42 | def | `test_PR03_confirm_twice_is_rejected_with_409` | [xem](reference/11-tests.md#tests-test_be_proposals-py-test_pr03_confirm_twice_is_rejected_with_409) |
| 48 | def | `test_PR04_confirm_revalidates_conflicts_if_calendar_changed` | [xem](reference/11-tests.md#tests-test_be_proposals-py-test_pr04_confirm_revalidates_conflicts_if_calendar_changed) |
| 60 | def | `test_PR05_reject_marks_rejected_and_leaves_calendar_empty` | [xem](reference/11-tests.md#tests-test_be_proposals-py-test_pr05_reject_marks_rejected_and_leaves_calendar_empty) |
| 68 | def | `test_PR06_other_users_cannot_see_or_change_a_proposal` | [xem](reference/11-tests.md#tests-test_be_proposals-py-test_pr06_other_users_cannot_see_or_change_a_proposal) |
| 75 | def | `test_PR07_reschedule_creates_child_proposal_for_same_task_at_new_slot` | [xem](reference/11-tests.md#tests-test_be_proposals-py-test_pr07_reschedule_creates_child_proposal_for_same_task_at_new_slot) |
| 88 | def | `test_PR08_new_root_prompt_abandons_the_pending_proposal` | [xem](reference/11-tests.md#tests-test_be_proposals-py-test_pr08_new_root_prompt_abandons_the_pending_proposal) |
| 95 | def | `test_PR09_ai_down_gives_fallback_and_no_proposal` | [xem](reference/11-tests.md#tests-test_be_proposals-py-test_pr09_ai_down_gives_fallback_and_no_proposal) |
| 100 | def | `test_PR10_manual_pick_places_task_at_gap_start_with_source_manual` | [xem](reference/11-tests.md#tests-test_be_proposals-py-test_pr10_manual_pick_places_task_at_gap_start_with_source_manual) |
| 112 | def | `test_PR11_manual_pick_validates_slot_length_and_grid` | [xem](reference/11-tests.md#tests-test_be_proposals-py-test_pr11_manual_pick_validates_slot_length_and_grid) |
| 120 | def | `test_PR12_manual_pick_cannot_overlap_an_existing_class` | [xem](reference/11-tests.md#tests-test_be_proposals-py-test_pr12_manual_pick_cannot_overlap_an_existing_class) |

### `tests/test_be_rag_timetable.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 6 | def | `commit` | [xem](reference/11-tests.md#tests-test_be_rag_timetable-py-commit) |
| 13 | def | `test_RG01_commit_indexes_the_timetable_and_retrieval_finds_the_class` | [xem](reference/11-tests.md#tests-test_be_rag_timetable-py-test_rg01_commit_indexes_the_timetable_and_retrieval_finds_the_class) |
| 20 | def | `test_RG02_second_import_keeps_the_first_unless_replacing` | [xem](reference/11-tests.md#tests-test_be_rag_timetable-py-test_rg02_second_import_keeps_the_first_unless_replacing) |
| 28 | def | `test_RG03_each_user_has_a_private_index` | [xem](reference/11-tests.md#tests-test_be_rag_timetable-py-test_rg03_each_user_has_a_private_index) |
| 33 | def | `test_RG04_indexing_failure_never_breaks_the_import` | [xem](reference/11-tests.md#tests-test_be_rag_timetable-py-test_rg04_indexing_failure_never_breaks_the_import) |
| 38 | def | `test_RG05_row_description_is_readable_vietnamese_with_dates` | [xem](reference/11-tests.md#tests-test_be_rag_timetable-py-test_rg05_row_description_is_readable_vietnamese_with_dates) |

### `tests/test_be_scheduling.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 14 | def | `gap` | [xem](reference/11-tests.md#tests-test_be_scheduling-py-gap) |
| 19 | def | `mins` | [xem](reference/11-tests.md#tests-test_be_scheduling-py-mins) |
| 24 | def | `test_SC01_split_uses_two_small_gaps_when_no_gap_is_long_enough` | [xem](reference/11-tests.md#tests-test_be_scheduling-py-test_sc01_split_uses_two_small_gaps_when_no_gap_is_long_enough) |
| 29 | def | `test_SC02_split_respects_the_longest_block_cap` | [xem](reference/11-tests.md#tests-test_be_scheduling-py-test_sc02_split_respects_the_longest_block_cap) |
| 34 | def | `test_SC03_split_avoids_a_tiny_last_piece` | [xem](reference/11-tests.md#tests-test_be_scheduling-py-test_sc03_split_avoids_a_tiny_last_piece) |
| 39 | def | `test_SC04_split_fails_when_free_time_is_not_enough_and_never_overlaps` | [xem](reference/11-tests.md#tests-test_be_scheduling-py-test_sc04_split_fails_when_free_time_is_not_enough_and_never_overlaps) |
| 46 | def | `_fragment_tomorrow` | [xem](reference/11-tests.md#tests-test_be_scheduling-py-_fragment_tomorrow) |
| 57 | def | `test_SC05_long_task_is_split_across_gaps_and_stored_in_extra_slots` | [xem](reference/11-tests.md#tests-test_be_scheduling-py-test_sc05_long_task_is_split_across_gaps_and_stored_in_extra_slots) |
| 74 | def | `_task` | [xem](reference/11-tests.md#tests-test_be_scheduling-py-_task) |
| 80 | def | `test_SC06_priority_is_user_given_inferred_or_default` | [xem](reference/11-tests.md#tests-test_be_scheduling-py-test_sc06_priority_is_user_given_inferred_or_default) |
| 88 | def | `test_SC07_task_list_is_in_queue_order` | [xem](reference/11-tests.md#tests-test_be_scheduling-py-test_sc07_task_list_is_in_queue_order) |
| 95 | def | `test_SC08_schedule_serves_high_priority_first_and_drops_the_lowest` | [xem](reference/11-tests.md#tests-test_be_scheduling-py-test_sc08_schedule_serves_high_priority_first_and_drops_the_lowest) |
| 110 | def | `test_SC09_scheduled_tasks_are_not_scheduled_twice` | [xem](reference/11-tests.md#tests-test_be_scheduling-py-test_sc09_scheduled_tasks_are_not_scheduled_twice) |
| 121 | def | `test_SC10_tasks_are_private_and_soft_deleted` | [xem](reference/11-tests.md#tests-test_be_scheduling-py-test_sc10_tasks_are_private_and_soft_deleted) |

### `tests/test_coverage_boost.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 14 | def | `test_events_create_deadline_and_validation` | [xem](reference/11-tests.md#tests-test_coverage_boost-py-test_events_create_deadline_and_validation) |
| 74 | def | `test_events_patch_delete_idor_and_hard_guard` | [xem](reference/11-tests.md#tests-test_coverage_boost-py-test_events_patch_delete_idor_and_hard_guard) |
| 158 | def | `test_events_reminder_audit_and_user_preferences` | [xem](reference/11-tests.md#tests-test_coverage_boost-py-test_events_reminder_audit_and_user_preferences) |
| 242 | def | `test_temporal_resolve_date_hint_branches` | [xem](reference/11-tests.md#tests-test_coverage_boost-py-test_temporal_resolve_date_hint_branches) |

### `tests/test_crypto.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 33 | def | `fixed_key` | [xem](reference/11-tests.md#tests-test_crypto-py-fixed_key) |
| 51 | class | `TestRoundTrip` | [xem](reference/11-tests.md#tests-test_crypto-py-testroundtrip) |
| 53 | def | `TestRoundTrip.test_decrypt_of_encrypt_is_identity` | [xem](reference/11-tests.md#tests-test_crypto-py-testroundtrip-test_decrypt_of_encrypt_is_identity) |
| 56 | def | `TestRoundTrip.test_random_strings_round_trip` | [xem](reference/11-tests.md#tests-test_crypto-py-testroundtrip-test_random_strings_round_trip) |
| 63 | def | `TestRoundTrip.test_token_is_ascii_and_not_the_plaintext` | [xem](reference/11-tests.md#tests-test_crypto-py-testroundtrip-test_token_is_ascii_and_not_the_plaintext) |
| 67 | def | `TestRoundTrip.test_same_plaintext_gives_different_tokens` | [xem](reference/11-tests.md#tests-test_crypto-py-testroundtrip-test_same_plaintext_gives_different_tokens) |
| 71 | class | `TestIntegrityAndKeys` | [xem](reference/11-tests.md#tests-test_crypto-py-testintegrityandkeys) |
| 72 | def | `TestIntegrityAndKeys.test_wrong_key_returns_none` | [xem](reference/11-tests.md#tests-test_crypto-py-testintegrityandkeys-test_wrong_key_returns_none) |
| 77 | def | `TestIntegrityAndKeys.test_every_single_byte_tamper_is_detected` | [xem](reference/11-tests.md#tests-test_crypto-py-testintegrityandkeys-test_every_single_byte_tamper_is_detected) |
| 89 | def | `TestIntegrityAndKeys.test_garbage_input_returns_none_not_exception` | [xem](reference/11-tests.md#tests-test_crypto-py-testintegrityandkeys-test_garbage_input_returns_none_not_exception) |
| 92 | def | `TestIntegrityAndKeys.test_truncated_token_returns_none` | [xem](reference/11-tests.md#tests-test_crypto-py-testintegrityandkeys-test_truncated_token_returns_none) |
| 96 | def | `TestIntegrityAndKeys.test_key_is_derived_from_sha256_of_secret` | [xem](reference/11-tests.md#tests-test_crypto-py-testintegrityandkeys-test_key_is_derived_from_sha256_of_secret) |
| 103 | class | `TestKnownRisks` | [xem](reference/11-tests.md#tests-test_crypto-py-testknownrisks) |
| 106 | def | `TestKnownRisks.test_missing_env_falls_back_to_public_dev_key` | [xem](reference/11-tests.md#tests-test_crypto-py-testknownrisks-test_missing_env_falls_back_to_public_dev_key) |
| 113 | def | `TestKnownRisks.test_key_derivation_has_no_salt_or_iterations` | [xem](reference/11-tests.md#tests-test_crypto-py-testknownrisks-test_key_derivation_has_no_salt_or_iterations) |
| 121 | class | `TestEncryptedVectorIndex` | [xem](reference/11-tests.md#tests-test_crypto-py-testencryptedvectorindex) |
| 122 | def | `TestEncryptedVectorIndex.make` | [xem](reference/11-tests.md#tests-test_crypto-py-testencryptedvectorindex-make) |
| 125 | def | `TestEncryptedVectorIndex.test_index_file_does_not_contain_plaintext` | [xem](reference/11-tests.md#tests-test_crypto-py-testencryptedvectorindex-test_index_file_does_not_contain_plaintext) |
| 131 | def | `TestEncryptedVectorIndex.test_index_persists_and_reloads` | [xem](reference/11-tests.md#tests-test_crypto-py-testencryptedvectorindex-test_index_persists_and_reloads) |
| 137 | def | `TestEncryptedVectorIndex.test_owners_are_isolated` | [xem](reference/11-tests.md#tests-test_crypto-py-testencryptedvectorindex-test_owners_are_isolated) |
| 141 | def | `TestEncryptedVectorIndex.test_reimport_replaces_same_source` | [xem](reference/11-tests.md#tests-test_crypto-py-testencryptedvectorindex-test_reimport_replaces_same_source) |
| 147 | def | `TestEncryptedVectorIndex.test_wrong_key_makes_index_look_empty` | [xem](reference/11-tests.md#tests-test_crypto-py-testencryptedvectorindex-test_wrong_key_makes_index_look_empty) |
| 153 | def | `TestEncryptedVectorIndex.test_wrong_key_then_write_overwrites_old_data` | [xem](reference/11-tests.md#tests-test_crypto-py-testencryptedvectorindex-test_wrong_key_then_write_overwrites_old_data) |
| 162 | def | `TestEncryptedVectorIndex.test_stored_vectors_are_512_floats` | [xem](reference/11-tests.md#tests-test_crypto-py-testencryptedvectorindex-test_stored_vectors_are_512_floats) |

### `tests/test_database_layer.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 18 | def | `sql_tables` | [xem](reference/11-tests.md#tests-test_database_layer-py-sql_tables) |
| 31 | def | `sql_enum` | [xem](reference/11-tests.md#tests-test_database_layer-py-sql_enum) |
| 38 | def | `test_DB01_every_orm_table_exists_in_init_sql_and_vice_versa` | [xem](reference/11-tests.md#tests-test_database_layer-py-test_db01_every_orm_table_exists_in_init_sql_and_vice_versa) |
| 42 | def | `test_DB02_every_column_matches_between_init_sql_and_orm` | [xem](reference/11-tests.md#tests-test_database_layer-py-test_db02_every_column_matches_between_init_sql_and_orm) |
| 48 | def | `test_DB03_enum_values_match_between_init_sql_and_orm` | [xem](reference/11-tests.md#tests-test_database_layer-py-test_db03_enum_values_match_between_init_sql_and_orm) |
| 63 | def | `test_DB04_all_tables_use_utf8mb4_for_vietnamese_text` | [xem](reference/11-tests.md#tests-test_database_layer-py-test_db04_all_tables_use_utf8mb4_for_vietnamese_text) |
| 68 | def | `test_DB05_owned_tables_have_owner_id_and_indexes` | [xem](reference/11-tests.md#tests-test_database_layer-py-test_db05_owned_tables_have_owner_id_and_indexes) |
| 74 | def | `test_DB06_soft_delete_tables_and_state_tracked_proposals` | [xem](reference/11-tests.md#tests-test_database_layer-py-test_db06_soft_delete_tables_and_state_tracked_proposals) |
| 81 | def | `_user` | [xem](reference/11-tests.md#tests-test_database_layer-py-_user) |
| 88 | def | `test_DB07_priority_outside_1_to_3_is_rejected` | [xem](reference/11-tests.md#tests-test_database_layer-py-test_db07_priority_outside_1_to_3_is_rejected) |
| 95 | def | `test_DB08_non_positive_task_duration_rejected` | [xem](reference/11-tests.md#tests-test_database_layer-py-test_db08_non_positive_task_duration_rejected) |
| 102 | def | `test_DB09_event_end_before_start_rejected` | [xem](reference/11-tests.md#tests-test_database_layer-py-test_db09_event_end_before_start_rejected) |
| 111 | def | `test_DB10_one_reminder_per_event` | [xem](reference/11-tests.md#tests-test_database_layer-py-test_db10_one_reminder_per_event) |
| 122 | def | `test_DB11_same_username_cannot_register_twice_per_provider` | [xem](reference/11-tests.md#tests-test_database_layer-py-test_db11_same_username_cannot_register_twice_per_provider) |
| 130 | def | `test_DB12_oauth_identity_may_have_no_password` | [xem](reference/11-tests.md#tests-test_database_layer-py-test_db12_oauth_identity_may_have_no_password) |
| 137 | def | `test_DB13_active_helpers_hide_soft_deleted_rows_and_other_owners` | [xem](reference/11-tests.md#tests-test_database_layer-py-test_db13_active_helpers_hide_soft_deleted_rows_and_other_owners) |
| 150 | def | `test_DB14_active_events_window_filter_is_inclusive_and_ordered` | [xem](reference/11-tests.md#tests-test_database_layer-py-test_db14_active_events_window_filter_is_inclusive_and_ordered) |
| 161 | def | `test_DB15_abandon_pending_proposals_only_touches_owner_and_proposed` | [xem](reference/11-tests.md#tests-test_database_layer-py-test_db15_abandon_pending_proposals_only_touches_owner_and_proposed) |
| 177 | def | `test_DB16_compose_publishes_documented_ports` | [xem](reference/11-tests.md#tests-test_database_layer-py-test_db16_compose_publishes_documented_ports) |
| 184 | def | `test_DB17_compose_has_no_hardcoded_secrets` | [xem](reference/11-tests.md#tests-test_database_layer-py-test_db17_compose_has_no_hardcoded_secrets) |
| 190 | def | `test_DB18_llm_context_window_and_db_volume_settings` | [xem](reference/11-tests.md#tests-test_database_layer-py-test_db18_llm_context_window_and_db_volume_settings) |
| 195 | def | `test_DB19_env_example_lists_required_variables_and_real_env_is_ignored` | [xem](reference/11-tests.md#tests-test_database_layer-py-test_db19_env_example_lists_required_variables_and_real_env_is_ignored) |
| 202 | def | `test_DB20_deploy_backend_stub_has_no_embedded_credentials_or_sql_echo` | [xem](reference/11-tests.md#tests-test_database_layer-py-test_db20_deploy_backend_stub_has_no_embedded_credentials_or_sql_echo) |
| 209 | def | `test_DB21_health_db_really_queries_mysql_and_reports_503_when_down` | [xem](reference/11-tests.md#tests-test_database_layer-py-test_db21_health_db_really_queries_mysql_and_reports_503_when_down) |
| 212 | def | `test_DB21_health_db_really_queries_mysql_and_reports_503_when_down.broken` | [xem](reference/11-tests.md#tests-test_database_layer-py-test_db21_health_db_really_queries_mysql_and_reports_503_when_down-broken) |

### `tests/test_e2e_student_journeys.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 25 | def | `commit_timetable` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-commit_timetable) |
| 33 | def | `get_events` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-get_events) |
| 47 | def | `test_E2E01_full_timetable_import_lifecycle` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e01_full_timetable_import_lifecycle) |
| 65 | def | `test_E2E02_conflict_check_before_commit` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e02_conflict_check_before_commit) |
| 83 | def | `test_E2E03_ai_schedule_confirm_creates_event` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e03_ai_schedule_confirm_creates_event) |
| 113 | def | `test_E2E04_reject_proposal_creates_no_event` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e04_reject_proposal_creates_no_event) |
| 137 | def | `test_E2E05_reschedule_creates_child_proposal` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e05_reschedule_creates_child_proposal) |
| 169 | def | `test_E2E06_llm_down_returns_fallback_not_500` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e06_llm_down_returns_fallback_not_500) |
| 179 | def | `test_E2E07_cross_user_proposal_access_denied` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e07_cross_user_proposal_access_denied) |
| 198 | def | `test_E2E08_reimport_preserves_ai_created_events` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e08_reimport_preserves_ai_created_events) |
| 243 | def | `test_E2E09_reminder_full_lifecycle` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e09_reminder_full_lifecycle) |
| 266 | def | `test_E2E10_preference_update_persists` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e10_preference_update_persists) |
| 285 | def | `test_E2E11_manual_event_via_fallback_picker` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e11_manual_event_via_fallback_picker) |
| 307 | def | `test_E2E12_user_isolation_in_calendar` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e12_user_isolation_in_calendar) |
| 327 | def | `test_E2E13_double_confirm_returns_409` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e13_double_confirm_returns_409) |
| 347 | def | `test_E2E14_understand_alone_does_not_create_events` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e14_understand_alone_does_not_create_events) |
| 363 | def | `test_E2E15_search_events_by_date_range` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e15_search_events_by_date_range) |
| 383 | def | `test_E2E16_deadline_has_zero_duration` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e16_deadline_has_zero_duration) |
| 399 | def | `test_E2E17_profanity_flagged_in_nlu` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e17_profanity_flagged_in_nlu) |
| 409 | def | `test_E2E18_empty_prompt_returns_gracefully` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e18_empty_prompt_returns_gracefully) |
| 419 | def | `test_E2E19_index_csv_file_returns_chunk_count` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e19_index_csv_file_returns_chunk_count) |
| 437 | def | `test_E2E20_index_empty_file_returns_422` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e20_index_empty_file_returns_422) |
| 450 | def | `test_E2E21_new_root_prompt_abandons_old_proposals` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e21_new_root_prompt_abandons_old_proposals) |
| 474 | def | `test_E2E22_login_wrong_password_returns_401` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e22_login_wrong_password_returns_401) |
| 484 | def | `test_E2E23_very_long_prompt_is_handled` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e23_very_long_prompt_is_handled) |
| 494 | def | `test_E2E24_conflict_check_empty_list` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e24_conflict_check_empty_list) |
| 507 | def | `test_E2E25_second_reminder_upserts_not_duplicates` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e25_second_reminder_upserts_not_duplicates) |
| 526 | def | `test_E2E26_soft_deleted_event_invisible` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e26_soft_deleted_event_invisible) |
| 549 | def | `test_E2E27_task_status_scheduled_after_confirm` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e27_task_status_scheduled_after_confirm) |
| 571 | def | `test_E2E28_imported_class_events_are_hard` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e28_imported_class_events_are_hard) |
| 583 | def | `test_E2E29_imported_exam_events_are_hard` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e29_imported_exam_events_are_hard) |
| 598 | def | `test_E2E30_confirm_conflict_at_confirm_time_returns_409` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e30_confirm_conflict_at_confirm_time_returns_409) |
| 631 | def | `test_E2E31_new_user_has_empty_audit_trail` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e31_new_user_has_empty_audit_trail) |
| 640 | def | `test_E2E32_parallel_user_proposals_independent` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e32_parallel_user_proposals_independent) |
| 656 | def | `test_E2E33_multiple_events_same_day_all_returned` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e33_multiple_events_same_day_all_returned) |
| 678 | def | `test_E2E34_reminder_on_nonexistent_event_is_404` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e34_reminder_on_nonexistent_event_is_404) |
| 688 | def | `test_E2E35_pii_removed_before_llm` | [xem](reference/11-tests.md#tests-test_e2e_student_journeys-py-test_e2e35_pii_removed_before_llm) |

### `tests/test_fe_event_store.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 15 | class | `FakeApi` | [xem](reference/11-tests.md#tests-test_fe_event_store-py-fakeapi) |
| 16 | def | `FakeApi.__init__` | [xem](reference/11-tests.md#tests-test_fe_event_store-py-fakeapi-__init__) |
| 19 | def | `FakeApi.list_events` | [xem](reference/11-tests.md#tests-test_fe_event_store-py-fakeapi-list_events) |
| 30 | def | `test_ES01_logged_in_user_gets_backend_events_not_mock_data` | [xem](reference/11-tests.md#tests-test_fe_event_store-py-test_es01_logged_in_user_gets_backend_events_not_mock_data) |
| 37 | def | `test_ES02_request_covers_a_month_back_and_a_semester_ahead_and_asks_for_200` | [xem](reference/11-tests.md#tests-test_fe_event_store-py-test_es02_request_covers_a_month_back_and_a_semester_ahead_and_asks_for_200) |
| 45 | def | `test_ES03_nobody_logged_in_means_demo_events_and_no_request` | [xem](reference/11-tests.md#tests-test_fe_event_store-py-test_es03_nobody_logged_in_means_demo_events_and_no_request) |
| 52 | def | `test_ES04_failures_keep_the_old_events_and_record_the_reason` | [xem](reference/11-tests.md#tests-test_fe_event_store-py-test_es04_failures_keep_the_old_events_and_record_the_reason) |
| 59 | def | `test_ES05_events_without_usable_times_are_dropped_and_the_rest_sorted` | [xem](reference/11-tests.md#tests-test_fe_event_store-py-test_es05_events_without_usable_times_are_dropped_and_the_rest_sorted) |
| 66 | def | `test_ES06_by_date_groups_events_for_the_calendar_cells` | [xem](reference/11-tests.md#tests-test_fe_event_store-py-test_es06_by_date_groups_events_for_the_calendar_cells) |
| 73 | def | `test_ES07_listeners_are_told_when_the_events_change` | [xem](reference/11-tests.md#tests-test_fe_event_store-py-test_es07_listeners_are_told_when_the_events_change) |
| 81 | def | `test_ES08_screens_read_the_store_and_never_the_mock_list_directly` | [xem](reference/11-tests.md#tests-test_fe_event_store-py-test_es08_screens_read_the_store_and_never_the_mock_list_directly) |
| 90 | def | `status_app` | [xem](reference/11-tests.md#tests-test_fe_event_store-py-status_app) |
| 97 | def | `test_ST01_status_page_shows_ok_when_the_backend_answers` | [xem](reference/11-tests.md#tests-test_fe_event_store-py-test_st01_status_page_shows_ok_when_the_backend_answers) |
| 105 | def | `test_ST02_status_page_shows_down_instead_of_crashing_when_the_backend_is_unreachable` | [xem](reference/11-tests.md#tests-test_fe_event_store-py-test_st02_status_page_shows_down_instead_of_crashing_when_the_backend_is_unreachable) |
| 108 | def | `test_ST02_status_page_shows_down_instead_of_crashing_when_the_backend_is_unreachable.boom` | [xem](reference/11-tests.md#tests-test_fe_event_store-py-test_st02_status_page_shows_down_instead_of_crashing_when_the_backend_is_unreachable-boom) |
| 116 | def | `test_ST03_status_server_has_its_own_health_endpoint` | [xem](reference/11-tests.md#tests-test_fe_event_store-py-test_st03_status_server_has_its_own_health_endpoint) |

### `tests/test_fe_fallback.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 13 | def | `test_FB01_timeouts_are_recognised_but_refused_connections_are_not` | [xem](reference/11-tests.md#tests-test_fe_fallback-py-test_fb01_timeouts_are_recognised_but_refused_connections_are_not) |
| 19 | def | `test_FB02_parse_request_reads_duration_and_activity` | [xem](reference/11-tests.md#tests-test_fe_fallback-py-test_fb02_parse_request_reads_duration_and_activity) |
| 25 | def | `test_FB03_parse_request_units` | [xem](reference/11-tests.md#tests-test_fe_fallback-py-test_fb03_parse_request_units) |
| 29 | def | `test_FB04_missing_or_absurd_duration_falls_back_to_60` | [xem](reference/11-tests.md#tests-test_fe_fallback-py-test_fb04_missing_or_absurd_duration_falls_back_to_60) |
| 34 | def | `test_FB05_empty_title_gets_a_default_name` | [xem](reference/11-tests.md#tests-test_fe_fallback-py-test_fb05_empty_title_gets_a_default_name) |
| 38 | def | `test_FB06_timeout_is_a_strict_positive_number_and_wired_into_the_chat_request` | [xem](reference/11-tests.md#tests-test_fe_fallback-py-test_fb06_timeout_is_a_strict_positive_number_and_wired_into_the_chat_request) |
| 51 | def | `test_FB07_offline_parser_handles_time_ranges_and_clock_times` | [xem](reference/11-tests.md#tests-test_fe_fallback-py-test_fb07_offline_parser_handles_time_ranges_and_clock_times) |
| 61 | def | `test_FB08_offline_parser_strips_english_dates_tod_and_boilerplate` | [xem](reference/11-tests.md#tests-test_fe_fallback-py-test_fb08_offline_parser_strips_english_dates_tod_and_boilerplate) |

### `tests/test_fe_notifier.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 14 | class | `FakeTimer` | [xem](reference/11-tests.md#tests-test_fe_notifier-py-faketimer) |
| 15 | def | `FakeTimer.__init__` | [xem](reference/11-tests.md#tests-test_fe_notifier-py-faketimer-__init__) |
| 18 | def | `FakeTimer.cancel` | [xem](reference/11-tests.md#tests-test_fe_notifier-py-faketimer-cancel) |
| 22 | class | `Harness` | [xem](reference/11-tests.md#tests-test_fe_notifier-py-harness) |
| 23 | def | `Harness.__init__` | [xem](reference/11-tests.md#tests-test_fe_notifier-py-harness-__init__) |
| 28 | def | `Harness._timer` | [xem](reference/11-tests.md#tests-test_fe_notifier-py-harness-_timer) |
| 33 | def | `Harness.report_reminder_scheduled` | [xem](reference/11-tests.md#tests-test_fe_notifier-py-harness-report_reminder_scheduled) |
| 36 | def | `Harness.report_reminder_delivered` | [xem](reference/11-tests.md#tests-test_fe_notifier-py-harness-report_reminder_delivered) |
| 40 | def | `iso` | [xem](reference/11-tests.md#tests-test_fe_notifier-py-iso) |
| 44 | def | `test_NT01_future_reminder_is_armed_with_the_right_delay_and_audited` | [xem](reference/11-tests.md#tests-test_fe_notifier-py-test_nt01_future_reminder_is_armed_with_the_right_delay_and_audited) |
| 50 | def | `test_NT02_firing_shows_a_notification_and_reports_delivery` | [xem](reference/11-tests.md#tests-test_fe_notifier-py-test_nt02_firing_shows_a_notification_and_reports_delivery) |
| 57 | def | `test_NT03_rescheduling_cancels_the_old_alarm` | [xem](reference/11-tests.md#tests-test_fe_notifier-py-test_nt03_rescheduling_cancels_the_old_alarm) |
| 64 | def | `test_NT04_cancel_removes_the_alarm_and_unknown_cancel_is_harmless` | [xem](reference/11-tests.md#tests-test_fe_notifier-py-test_nt04_cancel_removes_the_alarm_and_unknown_cancel_is_harmless) |
| 70 | def | `test_NT05_recently_overdue_fires_now_but_long_past_is_skipped` | [xem](reference/11-tests.md#tests-test_fe_notifier-py-test_nt05_recently_overdue_fires_now_but_long_past_is_skipped) |
| 76 | def | `test_NT06_confirm_response_arms_one_alarm_per_block_with_event_titles` | [xem](reference/11-tests.md#tests-test_fe_notifier-py-test_nt06_confirm_response_arms_one_alarm_per_block_with_event_titles) |
| 86 | def | `test_NT07_naive_fire_at_is_treated_as_vietnam_time` | [xem](reference/11-tests.md#tests-test_fe_notifier-py-test_nt07_naive_fire_at_is_treated_as_vietnam_time) |
| 92 | def | `test_NT08_android_alarm_is_a_safe_noop_off_device_and_api_reports_use_device_time` | [xem](reference/11-tests.md#tests-test_fe_notifier-py-test_nt08_android_alarm_is_a_safe_noop_off_device_and_api_reports_use_device_time) |

### `tests/test_fe_oauth_flow.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 17 | def | `visit` | [xem](reference/11-tests.md#tests-test_fe_oauth_flow-py-visit) |
| 27 | class | `Waiter` | [xem](reference/11-tests.md#tests-test_fe_oauth_flow-py-waiter) |
| 28 | def | `Waiter.__init__` | [xem](reference/11-tests.md#tests-test_fe_oauth_flow-py-waiter-__init__) |
| 31 | def | `Waiter.__call__` | [xem](reference/11-tests.md#tests-test_fe_oauth_flow-py-waiter-__call__) |
| 37 | def | `listening` | [xem](reference/11-tests.md#tests-test_fe_oauth_flow-py-listening) |
| 44 | def | `test_OF01_redirect_with_our_state_delivers_the_code` | [xem](reference/11-tests.md#tests-test_fe_oauth_flow-py-test_of01_redirect_with_our_state_delivers_the_code) |
| 51 | def | `test_OF02_foreign_state_and_other_paths_are_ignored` | [xem](reference/11-tests.md#tests-test_fe_oauth_flow-py-test_of02_foreign_state_and_other_paths_are_ignored) |
| 61 | def | `test_OF03_refused_consent_is_reported` | [xem](reference/11-tests.md#tests-test_fe_oauth_flow-py-test_of03_refused_consent_is_reported) |
| 67 | def | `test_OF04_time_out_is_reported_and_cancel_is_silent_and_frees_the_port` | [xem](reference/11-tests.md#tests-test_fe_oauth_flow-py-test_of04_time_out_is_reported_and_cancel_is_silent_and_frees_the_port) |
| 82 | def | `test_OF05_full_round_trip_with_the_backend` | [xem](reference/11-tests.md#tests-test_fe_oauth_flow-py-test_of05_full_round_trip_with_the_backend) |
| 87 | def | `test_OF05_full_round_trip_with_the_backend.profile` | [xem](reference/11-tests.md#tests-test_fe_oauth_flow-py-test_of05_full_round_trip_with_the_backend-profile) |
| 103 | def | `test_OF06_buttons_use_the_real_flow_and_docker_passes_the_credentials` | [xem](reference/11-tests.md#tests-test_fe_oauth_flow-py-test_of06_buttons_use_the_real_flow_and_docker_passes_the_credentials) |

### `tests/test_free_slots_accuracy.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 32 | def | `at` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-at) |
| 36 | def | `ev` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-ev) |
| 41 | def | `run` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-run) |
| 49 | class | `TestKnownAnswers` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers) |
| 50 | def | `TestKnownAnswers.test_01_no_events_whole_window` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_01_no_events_whole_window) |
| 53 | def | `TestKnownAnswers.test_02_one_event_in_the_middle` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_02_one_event_in_the_middle) |
| 56 | def | `TestKnownAnswers.test_03_event_at_window_start` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_03_event_at_window_start) |
| 59 | def | `TestKnownAnswers.test_04_event_at_window_end` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_04_event_at_window_end) |
| 62 | def | `TestKnownAnswers.test_05_event_covers_whole_window` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_05_event_covers_whole_window) |
| 65 | def | `TestKnownAnswers.test_06_event_ends_off_grid_start_rounds_up` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_06_event_ends_off_grid_start_rounds_up) |
| 68 | def | `TestKnownAnswers.test_07_event_starts_off_grid_end_rounds_down` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_07_event_starts_off_grid_end_rounds_down) |
| 71 | def | `TestKnownAnswers.test_08_min_break_extends_both_sides` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_08_min_break_extends_both_sides) |
| 74 | def | `TestKnownAnswers.test_09_overlapping_events_merge` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_09_overlapping_events_merge) |
| 77 | def | `TestKnownAnswers.test_10_touching_events_merge` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_10_touching_events_merge) |
| 80 | def | `TestKnownAnswers.test_11_deadline_does_not_block` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_11_deadline_does_not_block) |
| 84 | def | `TestKnownAnswers.test_12_every_timed_kind_blocks` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_12_every_timed_kind_blocks) |
| 87 | def | `TestKnownAnswers.test_13_gap_exactly_duration_is_kept` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_13_gap_exactly_duration_is_kept) |
| 90 | def | `TestKnownAnswers.test_14_gap_shorter_than_duration_is_dropped` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_14_gap_shorter_than_duration_is_dropped) |
| 93 | def | `TestKnownAnswers.test_15_sleep_blocks_early_morning` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_15_sleep_blocks_early_morning) |
| 96 | def | `TestKnownAnswers.test_16_sleep_across_midnight_window` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_16_sleep_across_midnight_window) |
| 100 | def | `TestKnownAnswers.test_17_equal_sleep_times_disable_blocking` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_17_equal_sleep_times_disable_blocking) |
| 103 | def | `TestKnownAnswers.test_18_only_one_sleep_bound_means_no_sleep` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_18_only_one_sleep_bound_means_no_sleep) |
| 107 | def | `TestKnownAnswers.test_19_empty_or_inverted_window` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_19_empty_or_inverted_window) |
| 111 | def | `TestKnownAnswers.test_20_non_positive_duration_raises` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_20_non_positive_duration_raises) |
| 115 | def | `TestKnownAnswers.test_21_naive_datetime_raises` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_21_naive_datetime_raises) |
| 119 | def | `TestKnownAnswers.test_22_event_in_utc_window_in_vn` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_22_event_in_utc_window_in_vn) |
| 123 | def | `TestKnownAnswers.test_23_event_overlapping_window_start` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_23_event_overlapping_window_start) |
| 126 | def | `TestKnownAnswers.test_24_event_outside_window_ignored` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_24_event_outside_window_ignored) |
| 129 | def | `TestKnownAnswers.test_25_window_start_off_grid` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_25_window_start_off_grid) |
| 132 | def | `TestKnownAnswers.test_26_window_end_off_grid` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_26_window_end_off_grid) |
| 135 | def | `TestKnownAnswers.test_27_step_30_minutes` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_27_step_30_minutes) |
| 138 | def | `TestKnownAnswers.test_28_break_and_sleep_together` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_28_break_and_sleep_together) |
| 144 | def | `TestKnownAnswers.test_29_duration_longer_than_window` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_29_duration_longer_than_window) |
| 147 | def | `TestKnownAnswers.test_30_input_order_does_not_matter` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_30_input_order_does_not_matter) |
| 151 | def | `TestKnownAnswers.test_31_seconds_on_event_end_round_start_up` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_31_seconds_on_event_end_round_start_up) |
| 154 | def | `TestKnownAnswers.test_32_zero_length_non_deadline_event_does_not_block` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_32_zero_length_non_deadline_event_does_not_block) |
| 157 | def | `TestKnownAnswers.test_33_two_day_window_events_on_both_days` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_33_two_day_window_events_on_both_days) |
| 161 | def | `TestKnownAnswers.test_34_many_back_to_back_events_leave_no_gap` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_34_many_back_to_back_events_leave_no_gap) |
| 165 | def | `TestKnownAnswers.test_35_big_break_swallows_small_gap` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testknownanswers-test_35_big_break_swallows_small_gap) |
| 171 | def | `_sleeping` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-_sleeping) |
| 178 | def | `oracle` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-oracle) |
| 205 | def | `random_case` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-random_case) |
| 223 | def | `engine` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-engine) |
| 231 | def | `cases` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-cases) |
| 237 | class | `TestAgainstOracle` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testagainstoracle) |
| 238 | def | `TestAgainstOracle.test_engine_equals_brute_force_oracle` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testagainstoracle-test_engine_equals_brute_force_oracle) |
| 248 | def | `TestAgainstOracle.test_all_slots_on_the_step_grid` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testagainstoracle-test_all_slots_on_the_step_grid) |
| 254 | def | `TestAgainstOracle.test_all_slots_inside_window_and_long_enough` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testagainstoracle-test_all_slots_inside_window_and_long_enough) |
| 260 | def | `TestAgainstOracle.test_slots_sorted_and_disjoint` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testagainstoracle-test_slots_sorted_and_disjoint) |
| 266 | def | `TestAgainstOracle.test_no_slot_overlaps_a_blocking_event` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testagainstoracle-test_no_slot_overlaps_a_blocking_event) |
| 274 | def | `TestAgainstOracle.test_no_slot_overlaps_sleep_time` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testagainstoracle-test_no_slot_overlaps_sleep_time) |
| 287 | class | `TestMetamorphic` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testmetamorphic) |
| 288 | def | `TestMetamorphic.test_shuffling_events_changes_nothing` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testmetamorphic-test_shuffling_events_changes_nothing) |
| 294 | def | `TestMetamorphic.test_adding_a_deadline_changes_nothing` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testmetamorphic-test_adding_a_deadline_changes_nothing) |
| 300 | def | `TestMetamorphic.test_adding_an_event_never_adds_free_time` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testmetamorphic-test_adding_an_event_never_adds_free_time) |
| 308 | def | `TestMetamorphic.test_duplicate_events_are_idempotent` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testmetamorphic-test_duplicate_events_are_idempotent) |
| 313 | def | `TestMetamorphic.test_longer_required_duration_gives_subset` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testmetamorphic-test_longer_required_duration_gives_subset) |
| 319 | def | `TestMetamorphic.test_larger_break_never_adds_free_time` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-testmetamorphic-test_larger_break_never_adds_free_time) |
| 327 | def | `test_p95_under_200ms_for_300_events` | [xem](reference/11-tests.md#tests-test_free_slots_accuracy-py-test_p95_under_200ms_for_300_events) |

### `tests/test_frontend.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 17 | class | `_Label` | [xem](reference/11-tests.md#tests-test_frontend-py-_label) |
| 18 | def | `_Label.__init__` | [xem](reference/11-tests.md#tests-test_frontend-py-_label-__init__) |
| 22 | class | `_Screen` | [xem](reference/11-tests.md#tests-test_frontend-py-_screen) |
| 23 | def | `_Screen.__init__` | [xem](reference/11-tests.md#tests-test_frontend-py-_screen-__init__) |
| 26 | def | `_Screen.add_widget` | [xem](reference/11-tests.md#tests-test_frontend-py-_screen-add_widget) |
| 30 | class | `_App` | [xem](reference/11-tests.md#tests-test_frontend-py-_app) |
| 31 | def | `_App.__init__` | [xem](reference/11-tests.md#tests-test_frontend-py-_app-__init__) |
| 35 | def | `_fake_requests` | [xem](reference/11-tests.md#tests-test_frontend-py-_fake_requests) |
| 40 | class | `_fake_requests.RequestException` | [xem](reference/11-tests.md#tests-test_frontend-py-_fake_requests-requestexception) |
| 43 | class | `_fake_requests.ConnectionError` | [xem](reference/11-tests.md#tests-test_frontend-py-_fake_requests-connectionerror) |
| 46 | class | `_fake_requests.Timeout` | [xem](reference/11-tests.md#tests-test_frontend-py-_fake_requests-timeout) |
| 55 | def | `load_fe` | [xem](reference/11-tests.md#tests-test_frontend-py-load_fe) |
| 75 | class | `_Resp` | [xem](reference/11-tests.md#tests-test_frontend-py-_resp) |
| 76 | def | `_Resp.json` | [xem](reference/11-tests.md#tests-test_frontend-py-_resp-json) |
| 81 | def | `test_FE01_status_page_shows_backend_state_when_online` | [xem](reference/11-tests.md#tests-test_frontend-py-test_fe01_status_page_shows_backend_state_when_online) |
| 86 | def | `test_FE02_status_page_survives_backend_down` | [xem](reference/11-tests.md#tests-test_frontend-py-test_fe02_status_page_survives_backend_down) |
| 87 | def | `test_FE02_status_page_survives_backend_down.boom` | [xem](reference/11-tests.md#tests-test_frontend-py-test_fe02_status_page_survives_backend_down-boom) |
| 94 | def | `test_FE03_status_page_survives_timeout` | [xem](reference/11-tests.md#tests-test_frontend-py-test_fe03_status_page_survives_timeout) |
| 95 | def | `test_FE03_status_page_survives_timeout.slow` | [xem](reference/11-tests.md#tests-test_frontend-py-test_fe03_status_page_survives_timeout-slow) |
| 102 | def | `test_FE04_status_request_has_a_short_timeout` | [xem](reference/11-tests.md#tests-test_frontend-py-test_fe04_status_request_has_a_short_timeout) |
| 105 | def | `test_FE04_status_request_has_a_short_timeout.spy` | [xem](reference/11-tests.md#tests-test_frontend-py-test_fe04_status_request_has_a_short_timeout-spy) |
| 113 | def | `test_FE05_status_page_only_calls_the_unauthenticated_health_endpoint` | [xem](reference/11-tests.md#tests-test_frontend-py-test_fe05_status_page_only_calls_the_unauthenticated_health_endpoint) |
| 119 | def | `test_FE06_backend_address_is_not_hard_coded_in_source` | [xem](reference/11-tests.md#tests-test_frontend-py-test_fe06_backend_address_is_not_hard_coded_in_source) |
| 125 | def | `_fe_sources` | [xem](reference/11-tests.md#tests-test_frontend-py-_fe_sources) |
| 131 | def | `test_FE07_android_calendar_project_exists` | [xem](reference/11-tests.md#tests-test_frontend-py-test_fe07_android_calendar_project_exists) |
| 136 | def | `test_FE08_calendar_renders_busy_and_free_slots` | [xem](reference/11-tests.md#tests-test_frontend-py-test_fe08_calendar_renders_busy_and_free_slots) |
| 141 | def | `test_FE09_chat_has_accept_reject_reschedule_buttons` | [xem](reference/11-tests.md#tests-test_frontend-py-test_fe09_chat_has_accept_reject_reschedule_buttons) |
| 146 | def | `test_FE10_manual_picker_opens_on_ai_failure` | [xem](reference/11-tests.md#tests-test_frontend-py-test_fe10_manual_picker_opens_on_ai_failure) |
| 152 | def | `test_FE11_calendar_events_carry_everything_the_ui_needs` | [xem](reference/11-tests.md#tests-test_frontend-py-test_fe11_calendar_events_carry_everything_the_ui_needs) |
| 161 | def | `test_FE12_ai_fallback_payload_lets_the_app_open_the_manual_form` | [xem](reference/11-tests.md#tests-test_frontend-py-test_fe12_ai_fallback_payload_lets_the_app_open_the_manual_form) |
| 169 | def | `test_FE13_android_build_spec_declares_network_and_reminder_permissions` | [xem](reference/11-tests.md#tests-test_frontend-py-test_fe13_android_build_spec_declares_network_and_reminder_permissions) |
| 177 | def | `test_FE14_backend_address_can_be_saved_on_the_device` | [xem](reference/11-tests.md#tests-test_frontend-py-test_fe14_backend_address_can_be_saved_on_the_device) |

### `tests/test_kb_crawler.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 27 | def | `test_KB01_extract_keeps_content_and_drops_menus_scripts_and_footers` | [xem](reference/11-tests.md#tests-test_kb_crawler-py-test_kb01_extract_keeps_content_and_drops_menus_scripts_and_footers) |
| 35 | def | `test_KB02_emails_and_phone_numbers_are_redacted` | [xem](reference/11-tests.md#tests-test_kb_crawler-py-test_kb02_emails_and_phone_numbers_are_redacted) |
| 40 | def | `test_KB03_fold_removes_vietnamese_accents` | [xem](reference/11-tests.md#tests-test_kb_crawler-py-test_kb03_fold_removes_vietnamese_accents) |
| 44 | def | `test_KB04_staff_and_course_links_outrank_news_links` | [xem](reference/11-tests.md#tests-test_kb_crawler-py-test_kb04_staff_and_course_links_outrank_news_links) |
| 60 | def | `test_KB05_which_urls_may_be_visited` | [xem](reference/11-tests.md#tests-test_kb_crawler-py-test_kb05_which_urls_may_be_visited) |
| 64 | def | `test_KB06_links_are_resolved_and_fragments_and_mail_links_ignored` | [xem](reference/11-tests.md#tests-test_kb_crawler-py-test_kb06_links_are_resolved_and_fragments_and_mail_links_ignored) |
| 69 | def | `test_KB07_slug_is_filesystem_safe_unique_and_stable` | [xem](reference/11-tests.md#tests-test_kb_crawler-py-test_kb07_slug_is_filesystem_safe_unique_and_stable) |
| 75 | def | `test_KB08_robots_disallow_and_crawl_delay_are_honoured` | [xem](reference/11-tests.md#tests-test_kb_crawler-py-test_kb08_robots_disallow_and_crawl_delay_are_honoured) |
| 76 | class | `test_KB08_robots_disallow_and_crawl_delay_are_honoured.Stub` | [xem](reference/11-tests.md#tests-test_kb_crawler-py-test_kb08_robots_disallow_and_crawl_delay_are_honoured-stub) |
| 77 | def | `test_KB08_robots_disallow_and_crawl_delay_are_honoured.Stub.get` | [xem](reference/11-tests.md#tests-test_kb_crawler-py-test_kb08_robots_disallow_and_crawl_delay_are_honoured-stub-get) |
| 85 | def | `test_KB09_html_error_page_instead_of_robots_means_nothing_is_disallowed` | [xem](reference/11-tests.md#tests-test_kb_crawler-py-test_kb09_html_error_page_instead_of_robots_means_nothing_is_disallowed) |
| 86 | class | `test_KB09_html_error_page_instead_of_robots_means_nothing_is_disallowed.Stub` | [xem](reference/11-tests.md#tests-test_kb_crawler-py-test_kb09_html_error_page_instead_of_robots_means_nothing_is_disallowed-stub) |
| 87 | def | `test_KB09_html_error_page_instead_of_robots_means_nothing_is_disallowed.Stub.get` | [xem](reference/11-tests.md#tests-test_kb_crawler-py-test_kb09_html_error_page_instead_of_robots_means_nothing_is_disallowed-stub-get) |
| 93 | def | `test_KB10_loader_indexes_pages_so_retrieval_finds_them` | [xem](reference/11-tests.md#tests-test_kb_crawler-py-test_kb10_loader_indexes_pages_so_retrieval_finds_them) |
| 111 | def | `test_KB11_non_ascii_links_are_percent_encoded_so_requests_cannot_crash` | [xem](reference/11-tests.md#tests-test_kb_crawler-py-test_kb11_non_ascii_links_are_percent_encoded_so_requests_cannot_crash) |
| 117 | def | `test_KB12_error_screens_served_with_http_200_are_not_kept` | [xem](reference/11-tests.md#tests-test_kb_crawler-py-test_kb12_error_screens_served_with_http_200_are_not_kept) |
| 124 | def | `_page` | [xem](reference/11-tests.md#tests-test_kb_crawler-py-_page) |
| 128 | def | `_run_focus` | [xem](reference/11-tests.md#tests-test_kb_crawler-py-_run_focus) |
| 138 | class | `_run_focus.FakeFetcher` | [xem](reference/11-tests.md#tests-test_kb_crawler-py-_run_focus-fakefetcher) |
| 139 | def | `_run_focus.FakeFetcher.get` | [xem](reference/11-tests.md#tests-test_kb_crawler-py-_run_focus-fakefetcher-get) |
| 145 | def | `_run_focus.FakeFetcher.wait` | [xem](reference/11-tests.md#tests-test_kb_crawler-py-_run_focus-fakefetcher-wait) |
| 154 | def | `test_KB13_seed_urls_are_fetched_first_in_the_given_order_and_only_their_sections_are_followed` | [xem](reference/11-tests.md#tests-test_kb_crawler-py-test_kb13_seed_urls_are_fetched_first_in_the_given_order_and_only_their_sections_are_followed) |
| 161 | def | `test_KB14_follow_none_and_depth_limit_stop_the_crawl_at_the_seeds` | [xem](reference/11-tests.md#tests-test_kb_crawler-py-test_kb14_follow_none_and_depth_limit_stop_the_crawl_at_the_seeds) |
| 167 | def | `test_KB15_sources_json_focus_list_matches_the_requested_fit_and_hcmus_pages` | [xem](reference/11-tests.md#tests-test_kb_crawler-py-test_kb15_sources_json_focus_list_matches_the_requested_fit_and_hcmus_pages) |
| 176 | def | `test_KB16_small_headings_and_template_wrappers_do_not_hide_content` | [xem](reference/11-tests.md#tests-test_kb_crawler-py-test_kb16_small_headings_and_template_wrappers_do_not_hide_content) |
| 186 | def | `test_KB17_plain_text_fallback_rescues_a_page_whose_content_sits_in_skipped_elements` | [xem](reference/11-tests.md#tests-test_kb_crawler-py-test_kb17_plain_text_fallback_rescues_a_page_whose_content_sits_in_skipped_elements) |
| 192 | def | `test_KB18_content_selector_reads_siblings_that_an_article_tag_alone_would_miss` | [xem](reference/11-tests.md#tests-test_kb_crawler-py-test_kb18_content_selector_reads_siblings_that_an_article_tag_alone_would_miss) |
| 201 | def | `test_KB19_request_budget_stops_a_crawl_even_when_most_pages_are_too_short` | [xem](reference/11-tests.md#tests-test_kb_crawler-py-test_kb19_request_budget_stops_a_crawl_even_when_most_pages_are_too_short) |
| 206 | class | `test_KB19_request_budget_stops_a_crawl_even_when_most_pages_are_too_short.FakeFetcher` | [xem](reference/11-tests.md#tests-test_kb_crawler-py-test_kb19_request_budget_stops_a_crawl_even_when_most_pages_are_too_short-fakefetcher) |
| 207 | def | `test_KB19_request_budget_stops_a_crawl_even_when_most_pages_are_too_short.FakeFetcher.get` | [xem](reference/11-tests.md#tests-test_kb_crawler-py-test_kb19_request_budget_stops_a_crawl_even_when_most_pages_are_too_short-fakefetcher-get) |
| 213 | def | `test_KB19_request_budget_stops_a_crawl_even_when_most_pages_are_too_short.FakeFetcher.wait` | [xem](reference/11-tests.md#tests-test_kb_crawler-py-test_kb19_request_budget_stops_a_crawl_even_when_most_pages_are_too_short-fakefetcher-wait) |

### `tests/test_kb_structured.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 75 | def | `test_KS01_titles_are_split_from_names` | [xem](reference/11-tests.md#tests-test_kb_structured-py-test_ks01_titles_are_split_from_names) |
| 82 | def | `test_KS02_fit_staff_list_keeps_titled_people_only` | [xem](reference/11-tests.md#tests-test_kb_structured-py-test_ks02_fit_staff_list_keeps_titled_people_only) |
| 88 | def | `test_KS03_fit_bios_give_position_department_link_and_topics` | [xem](reference/11-tests.md#tests-test_kb_structured-py-test_ks03_fit_bios_give_position_department_link_and_topics) |
| 95 | def | `test_KS04_math_departments_members_ranks_and_heads` | [xem](reference/11-tests.md#tests-test_kb_structured-py-test_ks04_math_departments_members_ranks_and_heads) |
| 104 | def | `test_KS05_publications_are_parsed_with_year_authors_and_title` | [xem](reference/11-tests.md#tests-test_kb_structured-py-test_ks05_publications_are_parsed_with_year_authors_and_title) |
| 111 | def | `test_KS06_lecturers_are_matched_to_publications_by_name_not_by_accident` | [xem](reference/11-tests.md#tests-test_kb_structured-py-test_ks06_lecturers_are_matched_to_publications_by_name_not_by_accident) |
| 118 | def | `test_KS07_programme_gets_name_description_and_code` | [xem](reference/11-tests.md#tests-test_kb_structured-py-test_ks07_programme_gets_name_description_and_code) |
| 127 | def | `kb_db` | [xem](reference/11-tests.md#tests-test_kb_structured-py-kb_db) |
| 134 | def | `make_uniinfo` | [xem](reference/11-tests.md#tests-test_kb_structured-py-make_uniinfo) |
| 153 | def | `test_KS08_loader_fills_every_table_with_folded_names_and_sources` | [xem](reference/11-tests.md#tests-test_kb_structured-py-test_ks08_loader_fills_every_table_with_folded_names_and_sources) |
| 163 | def | `test_KS09_loading_twice_never_duplicates` | [xem](reference/11-tests.md#tests-test_kb_structured-py-test_ks09_loading_twice_never_duplicates) |
| 170 | def | `test_KS10_new_rows_wait_for_review_and_approve_publishes_them` | [xem](reference/11-tests.md#tests-test_kb_structured-py-test_ks10_new_rows_wait_for_review_and_approve_publishes_them) |
| 178 | def | `test_KS11_a_lecturer_unknown_to_the_faculty_list_does_not_get_achievements` | [xem](reference/11-tests.md#tests-test_kb_structured-py-test_ks11_a_lecturer_unknown_to_the_faculty_list_does_not_get_achievements) |
| 186 | def | `test_KS12_orm_models_list_the_same_columns_as_the_sql_file` | [xem](reference/11-tests.md#tests-test_kb_structured-py-test_ks12_orm_models_list_the_same_columns_as_the_sql_file) |
| 194 | def | `test_KS13_models_use_their_own_base_not_the_scheduling_one` | [xem](reference/11-tests.md#tests-test_kb_structured-py-test_ks13_models_use_their_own_base_not_the_scheduling_one) |
| 199 | def | `test_KS14_real_crawled_data_loads_and_answers_the_example_questions` | [xem](reference/11-tests.md#tests-test_kb_structured-py-test_ks14_real_crawled_data_loads_and_answers_the_example_questions) |
| 237 | def | `test_KS15_fit_leadership_gives_dean_vice_dean_department_heads_and_research_areas` | [xem](reference/11-tests.md#tests-test_kb_structured-py-test_ks15_fit_leadership_gives_dean_vice_dean_department_heads_and_research_areas) |
| 246 | def | `test_KS16_research_groups_are_listed_without_the_link_text` | [xem](reference/11-tests.md#tests-test_kb_structured-py-test_ks16_research_groups_are_listed_without_the_link_text) |
| 251 | def | `test_KS17_faculty_level_achievements_load_without_a_lecturer_and_do_not_duplicate` | [xem](reference/11-tests.md#tests-test_kb_structured-py-test_ks17_faculty_level_achievements_load_without_a_lecturer_and_do_not_duplicate) |
| 261 | def | `test_KS18_real_data_has_the_fit_dean_department_heads_and_research_groups` | [xem](reference/11-tests.md#tests-test_kb_structured-py-test_ks18_real_data_has_the_fit_dean_department_heads_and_research_groups) |

### `tests/test_nlu_and_normalizer.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 26 | def | `test_NLU01_profanity_removed_from_text` | [xem](reference/11-tests.md#tests-test_nlu_and_normalizer-py-test_nlu01_profanity_removed_from_text) |
| 34 | def | `test_NLU02_no_profanity_flag_when_clean` | [xem](reference/11-tests.md#tests-test_nlu_and_normalizer-py-test_nlu02_no_profanity_flag_when_clean) |
| 46 | def | `test_NLU03_teencode_expansion` | [xem](reference/11-tests.md#tests-test_nlu_and_normalizer-py-test_nlu03_teencode_expansion) |
| 60 | def | `test_NLU04_restore_phrases_add_diacritics` | [xem](reference/11-tests.md#tests-test_nlu_and_normalizer-py-test_nlu04_restore_phrases_add_diacritics) |
| 67 | def | `test_NLU05_emoji_stripped_from_text` | [xem](reference/11-tests.md#tests-test_nlu_and_normalizer-py-test_nlu05_emoji_stripped_from_text) |
| 74 | def | `test_NLU06_control_chars_stripped` | [xem](reference/11-tests.md#tests-test_nlu_and_normalizer-py-test_nlu06_control_chars_stripped) |
| 82 | def | `test_NLU07_html_tags_stripped` | [xem](reference/11-tests.md#tests-test_nlu_and_normalizer-py-test_nlu07_html_tags_stripped) |
| 89 | def | `test_NLU08_multiple_spaces_collapsed` | [xem](reference/11-tests.md#tests-test_nlu_and_normalizer-py-test_nlu08_multiple_spaces_collapsed) |
| 96 | def | `test_NLU09_nfc_normalization` | [xem](reference/11-tests.md#tests-test_nlu_and_normalizer-py-test_nlu09_nfc_normalization) |
| 105 | def | `test_NLU10_repeated_chars_compressed` | [xem](reference/11-tests.md#tests-test_nlu_and_normalizer-py-test_nlu10_repeated_chars_compressed) |
| 112 | def | `test_NLU11_original_preserved` | [xem](reference/11-tests.md#tests-test_nlu_and_normalizer-py-test_nlu11_original_preserved) |
| 123 | def | `test_NLU12_normalize_text_never_raises` | [xem](reference/11-tests.md#tests-test_nlu_and_normalizer-py-test_nlu12_normalize_text_never_raises) |
| 140 | def | `test_NLU13_nlu_result_duration_validator` | [xem](reference/11-tests.md#tests-test_nlu_and_normalizer-py-test_nlu13_nlu_result_duration_validator) |
| 151 | def | `test_NLU14_nlu_result_priority_validator` | [xem](reference/11-tests.md#tests-test_nlu_and_normalizer-py-test_nlu14_nlu_result_priority_validator) |
| 158 | def | `test_NLU15_unknown_intent_default` | [xem](reference/11-tests.md#tests-test_nlu_and_normalizer-py-test_nlu15_unknown_intent_default) |
| 165 | def | `test_NLU16_fallback_mode_default_false` | [xem](reference/11-tests.md#tests-test_nlu_and_normalizer-py-test_nlu16_fallback_mode_default_false) |
| 172 | def | `test_NLU17_vague_date_needs_clarification_via_api` | [xem](reference/11-tests.md#tests-test_nlu_and_normalizer-py-test_nlu17_vague_date_needs_clarification_via_api) |
| 181 | def | `test_NLU18_missing_duration_needs_clarification` | [xem](reference/11-tests.md#tests-test_nlu_and_normalizer-py-test_nlu18_missing_duration_needs_clarification) |
| 188 | def | `test_NLU19_fallback_extracts_duration_from_text` | [xem](reference/11-tests.md#tests-test_nlu_and_normalizer-py-test_nlu19_fallback_extracts_duration_from_text) |
| 198 | def | `test_NLU20_fallback_source_is_rules` | [xem](reference/11-tests.md#tests-test_nlu_and_normalizer-py-test_nlu20_fallback_source_is_rules) |
| 205 | def | `test_NLU21_bad_ai_json_falls_back` | [xem](reference/11-tests.md#tests-test_nlu_and_normalizer-py-test_nlu21_bad_ai_json_falls_back) |
| 214 | def | `test_NLU22_llm_source_on_success` | [xem](reference/11-tests.md#tests-test_nlu_and_normalizer-py-test_nlu22_llm_source_on_success) |
| 227 | def | `test_NLU23_llm_date_not_in_prompt_is_discarded` | [xem](reference/11-tests.md#tests-test_nlu_and_normalizer-py-test_nlu23_llm_date_not_in_prompt_is_discarded) |
| 241 | def | `test_NLU24_text_duration_overrides_llm_hallucination` | [xem](reference/11-tests.md#tests-test_nlu_and_normalizer-py-test_nlu24_text_duration_overrides_llm_hallucination) |
| 253 | def | `test_NLU25_profanity_flagged_in_api_response` | [xem](reference/11-tests.md#tests-test_nlu_and_normalizer-py-test_nlu25_profanity_flagged_in_api_response) |
| 260 | def | `test_NLU26_changes_list_records_modifications` | [xem](reference/11-tests.md#tests-test_nlu_and_normalizer-py-test_nlu26_changes_list_records_modifications) |
| 267 | def | `test_NLU27_teencode_dict_all_lowercase` | [xem](reference/11-tests.md#tests-test_nlu_and_normalizer-py-test_nlu27_teencode_dict_all_lowercase) |
| 274 | def | `test_NLU28_restore_phrases_values_have_diacritics` | [xem](reference/11-tests.md#tests-test_nlu_and_normalizer-py-test_nlu28_restore_phrases_values_have_diacritics) |
| 282 | def | `test_NLU29_resolve_weekday_thu_hai` | [xem](reference/11-tests.md#tests-test_nlu_and_normalizer-py-test_nlu29_resolve_weekday_thu_hai) |
| 290 | def | `test_NLU30_resolve_weekday_thu_bay` | [xem](reference/11-tests.md#tests-test_nlu_and_normalizer-py-test_nlu30_resolve_weekday_thu_bay) |
| 297 | def | `test_NLU31_resolve_chu_nhat` | [xem](reference/11-tests.md#tests-test_nlu_and_normalizer-py-test_nlu31_resolve_chu_nhat) |
| 304 | def | `test_NLU32_float_duration_rounded` | [xem](reference/11-tests.md#tests-test_nlu_and_normalizer-py-test_nlu32_float_duration_rounded) |

### `tests/test_oauth_flow.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 13 | def | `_creds` | [xem](reference/11-tests.md#tests-test_oauth_flow-py-_creds) |
| 19 | def | `_claims` | [xem](reference/11-tests.md#tests-test_oauth_flow-py-_claims) |
| 23 | def | `_assert_rejected` | [xem](reference/11-tests.md#tests-test_oauth_flow-py-_assert_rejected) |
| 29 | def | `test_OA2_01_state_carries_purpose_provider_and_a_ten_minute_expiry` | [xem](reference/11-tests.md#tests-test_oauth_flow-py-test_oa2_01_state_carries_purpose_provider_and_a_ten_minute_expiry) |
| 38 | def | `test_OA2_02_a_fresh_state_is_accepted_for_its_own_provider` | [xem](reference/11-tests.md#tests-test_oauth_flow-py-test_oa2_02_a_fresh_state_is_accepted_for_its_own_provider) |
| 42 | def | `test_OA2_03_a_tampered_signature_is_rejected` | [xem](reference/11-tests.md#tests-test_oauth_flow-py-test_oa2_03_a_tampered_signature_is_rejected) |
| 48 | def | `test_OA2_04_an_unsigned_state_is_rejected` | [xem](reference/11-tests.md#tests-test_oauth_flow-py-test_oa2_04_an_unsigned_state_is_rejected) |
| 52 | def | `test_OA2_05_a_state_signed_with_another_key_is_rejected` | [xem](reference/11-tests.md#tests-test_oauth_flow-py-test_oa2_05_a_state_signed_with_another_key_is_rejected) |
| 56 | def | `test_OA2_06_a_correctly_signed_token_with_another_purpose_is_rejected` | [xem](reference/11-tests.md#tests-test_oauth_flow-py-test_oa2_06_a_correctly_signed_token_with_another_purpose_is_rejected) |
| 62 | def | `test_OA2_07_exchange_without_a_state_is_refused` | [xem](reference/11-tests.md#tests-test_oauth_flow-py-test_oa2_07_exchange_without_a_state_is_refused) |
| 66 | def | `test_OA2_08_the_same_subject_id_on_two_providers_gives_two_accounts` | [xem](reference/11-tests.md#tests-test_oauth_flow-py-test_oa2_08_the_same_subject_id_on_two_providers_gives_two_accounts) |
| 74 | def | `test_OA2_09_an_oauth_login_never_takes_over_a_password_account` | [xem](reference/11-tests.md#tests-test_oauth_flow-py-test_oa2_09_an_oauth_login_never_takes_over_a_password_account) |

### `tests/test_parser_formats.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 31 | def | `make_pdf` | [xem](reference/11-tests.md#tests-test_parser_formats-py-make_pdf) |
| 51 | def | `text_pdf` | [xem](reference/11-tests.md#tests-test_parser_formats-py-text_pdf) |
| 58 | def | `grid_pdf` | [xem](reference/11-tests.md#tests-test_parser_formats-py-grid_pdf) |
| 74 | def | `tesseract_ready` | [xem](reference/11-tests.md#tests-test_parser_formats-py-tesseract_ready) |
| 94 | def | `table_image_bytes` | [xem](reference/11-tests.md#tests-test_parser_formats-py-table_image_bytes) |
| 119 | def | `parse` | [xem](reference/11-tests.md#tests-test_parser_formats-py-parse) |
| 123 | def | `codes` | [xem](reference/11-tests.md#tests-test_parser_formats-py-codes) |
| 128 | class | `TestScheduleCell` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testschedulecell) |
| 138 | def | `TestScheduleCell.test_sessions_are_split_and_normalised` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testschedulecell-test_sessions_are_split_and_normalised) |
| 144 | def | `TestScheduleCell.test_unreadable_cells_return_an_error_entry_not_an_exception` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testschedulecell-test_unreadable_cells_return_an_error_entry_not_an_exception) |
| 148 | def | `TestScheduleCell.test_empty_cell_gives_no_entries` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testschedulecell-test_empty_cell_gives_no_entries) |
| 154 | def | `TestScheduleCell.test_weekday_tokens` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testschedulecell-test_weekday_tokens) |
| 163 | class | `TestAliasedTables` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testaliasedtables) |
| 164 | def | `TestAliasedTables.test_markdown_table_with_vietnamese_headers` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testaliasedtables-test_markdown_table_with_vietnamese_headers) |
| 174 | def | `TestAliasedTables.test_delimiter_is_detected` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testaliasedtables-test_delimiter_is_detected) |
| 179 | def | `TestAliasedTables.test_english_aliases` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testaliasedtables-test_english_aliases) |
| 183 | def | `TestAliasedTables.test_schedule_cells_expand_into_one_row_per_session` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testaliasedtables-test_schedule_cells_expand_into_one_row_per_session) |
| 191 | def | `TestAliasedTables.test_line_numbers_are_unique_when_one_row_expands` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testaliasedtables-test_line_numbers_are_unique_when_one_row_expands) |
| 199 | def | `TestAliasedTables.test_merged_course_cells_inherit_the_previous_course` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testaliasedtables-test_merged_course_cells_inherit_the_previous_course) |
| 207 | def | `TestAliasedTables.test_repeated_header_row_in_the_middle_is_skipped` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testaliasedtables-test_repeated_header_row_in_the_middle_is_skipped) |
| 212 | def | `TestAliasedTables.test_exam_row_without_weekday` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testaliasedtables-test_exam_row_without_weekday) |
| 217 | def | `TestAliasedTables.test_row_without_any_schedule_is_flagged_not_dropped` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testaliasedtables-test_row_without_any_schedule_is_flagged_not_dropped) |
| 222 | def | `TestAliasedTables.test_bad_schedule_cells_are_flagged` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testaliasedtables-test_bad_schedule_cells_are_flagged) |
| 227 | def | `TestAliasedTables.test_end_before_start_is_flagged` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testaliasedtables-test_end_before_start_is_flagged) |
| 231 | def | `TestAliasedTables.test_short_ragged_row_does_not_crash` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testaliasedtables-test_short_ragged_row_does_not_crash) |
| 235 | def | `TestAliasedTables.test_all_rows_are_accounted_for` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testaliasedtables-test_all_rows_are_accounted_for) |
| 240 | def | `TestAliasedTables.test_tables_without_dates_are_flagged_with_a_clear_message` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testaliasedtables-test_tables_without_dates_are_flagged_with_a_clear_message) |
| 245 | def | `TestAliasedTables.test_semester_column_explains_why_dates_are_needed` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testaliasedtables-test_semester_column_explains_why_dates_are_needed) |
| 249 | def | `TestAliasedTables.test_unsupported_header_falls_back_to_the_nine_column_parser_without_crashing` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testaliasedtables-test_unsupported_header_falls_back_to_the_nine_column_parser_without_crashing) |
| 255 | def | `TestAliasedTables.test_header_aliases` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testaliasedtables-test_header_aliases) |
| 260 | class | `TestFileDispatch` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testfiledispatch) |
| 264 | def | `TestFileDispatch.test_plain_text_extensions_are_accepted` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testfiledispatch-test_plain_text_extensions_are_accepted) |
| 268 | def | `TestFileDispatch.test_latin1_fallback_decodes_legacy_files` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testfiledispatch-test_latin1_fallback_decodes_legacy_files) |
| 277 | def | `TestFileDispatch.test_unsupported_types_are_rejected_with_a_clear_message` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testfiledispatch-test_unsupported_types_are_rejected_with_a_clear_message) |
| 281 | def | `TestFileDispatch.test_empty_file` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testfiledispatch-test_empty_file) |
| 285 | def | `TestFileDispatch.test_export_round_trip` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testfiledispatch-test_export_round_trip) |
| 294 | class | `TestPdf` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testpdf) |
| 298 | def | `TestPdf.test_text_layer_pdf_with_csv_lines` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testpdf-test_text_layer_pdf_with_csv_lines) |
| 303 | def | `TestPdf.test_ruled_table_pdf_canonical_header` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testpdf-test_ruled_table_pdf_canonical_header) |
| 308 | def | `TestPdf.test_ruled_table_pdf_with_schedule_cells` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testpdf-test_ruled_table_pdf_with_schedule_cells) |
| 314 | def | `TestPdf.test_pdf_without_text_is_reported_not_crashed` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testpdf-test_pdf_without_text_is_reported_not_crashed) |
| 320 | def | `TestPdf.test_free_text_lines_are_flagged_row_by_row` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testpdf-test_free_text_lines_are_flagged_row_by_row) |
| 325 | def | `TestPdf.test_corrupt_pdf_raises_a_clear_error` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testpdf-test_corrupt_pdf_raises_a_clear_error) |
| 332 | class | `TestImages` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testimages) |
| 334 | def | `TestImages.test_blank_image_is_reported_as_no_timetable` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testimages-test_blank_image_is_reported_as_no_timetable) |
| 342 | def | `TestImages.test_corrupt_image_raises_a_clear_error` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testimages-test_corrupt_image_raises_a_clear_error) |
| 347 | def | `TestImages.test_ocr_reads_a_ruled_table_with_dates` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testimages-test_ocr_reads_a_ruled_table_with_dates) |
| 357 | def | `TestImages.test_ocr_table_without_dates_is_flagged_for_correction` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testimages-test_ocr_table_without_dates_is_flagged_for_correction) |
| 363 | def | `TestImages.test_ocr_raw_text_contains_the_cells` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testimages-test_ocr_raw_text_contains_the_cells) |
| 370 | class | `TestCombine` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testcombine) |
| 371 | def | `TestCombine._result` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testcombine-_result) |
| 376 | def | `TestCombine.test_line_numbers_are_renumbered_without_duplicates` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testcombine-test_line_numbers_are_renumbered_without_duplicates) |
| 382 | def | `TestCombine.test_empty_list` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testcombine-test_empty_list) |
| 386 | def | `TestCombine.test_result_has_rows` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testcombine-test_result_has_rows) |
| 389 | def | `TestCombine.test_no_timetable_result_shape` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testcombine-test_no_timetable_result_shape) |
| 393 | def | `TestCombine.test_table_rows_to_csv_quotes_commas` | [xem](reference/11-tests.md#tests-test_parser_formats-py-testcombine-test_table_rows_to_csv_quotes_commas) |

### `tests/test_parser_import.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 91 | def | `parse_one` | [xem](reference/11-tests.md#tests-test_parser_import-py-parse_one) |
| 96 | class | `TestGoldenRows` | [xem](reference/11-tests.md#tests-test_parser_import-py-testgoldenrows) |
| 98 | def | `TestGoldenRows.test_row_is_classified_as_labelled` | [xem](reference/11-tests.md#tests-test_parser_import-py-testgoldenrows-test_row_is_classified_as_labelled) |
| 108 | def | `TestGoldenRows.test_golden_set_size_exceeds_plan_minimum` | [xem](reference/11-tests.md#tests-test_parser_import-py-testgoldenrows-test_golden_set_size_exceeds_plan_minimum) |
| 111 | def | `TestGoldenRows.test_precision_recall_of_invalid_detection` | [xem](reference/11-tests.md#tests-test_parser_import-py-testgoldenrows-test_precision_recall_of_invalid_detection) |
| 130 | def | `batch` | [xem](reference/11-tests.md#tests-test_parser_import-py-batch) |
| 135 | class | `TestBatchBehaviour` | [xem](reference/11-tests.md#tests-test_parser_import-py-testbatchbehaviour) |
| 136 | def | `TestBatchBehaviour.test_no_line_is_silently_dropped` | [xem](reference/11-tests.md#tests-test_parser_import-py-testbatchbehaviour-test_no_line_is_silently_dropped) |
| 140 | def | `TestBatchBehaviour.test_counts_match_labels` | [xem](reference/11-tests.md#tests-test_parser_import-py-testbatchbehaviour-test_counts_match_labels) |
| 145 | def | `TestBatchBehaviour.test_invalid_rows_point_to_their_own_source_line` | [xem](reference/11-tests.md#tests-test_parser_import-py-testbatchbehaviour-test_invalid_rows_point_to_their_own_source_line) |
| 150 | def | `TestBatchBehaviour.test_each_batch_gets_a_unique_id` | [xem](reference/11-tests.md#tests-test_parser_import-py-testbatchbehaviour-test_each_batch_gets_a_unique_id) |
| 155 | def | `TestBatchBehaviour.test_empty_or_header_only_files_do_not_crash` | [xem](reference/11-tests.md#tests-test_parser_import-py-testbatchbehaviour-test_empty_or_header_only_files_do_not_crash) |
| 159 | def | `TestBatchBehaviour.test_crlf_and_blank_lines_between_rows` | [xem](reference/11-tests.md#tests-test_parser_import-py-testbatchbehaviour-test_crlf_and_blank_lines_between_rows) |
| 164 | def | `TestBatchBehaviour.test_file_without_header_row_is_accepted` | [xem](reference/11-tests.md#tests-test_parser_import-py-testbatchbehaviour-test_file_without_header_row_is_accepted) |
| 168 | def | `TestBatchBehaviour.test_utf8_bom_is_tolerated` | [xem](reference/11-tests.md#tests-test_parser_import-py-testbatchbehaviour-test_utf8_bom_is_tolerated) |
| 172 | def | `TestBatchBehaviour.test_parsing_is_deterministic_apart_from_batch_id` | [xem](reference/11-tests.md#tests-test_parser_import-py-testbatchbehaviour-test_parsing_is_deterministic_apart_from_batch_id) |
| 179 | def | `mutate` | [xem](reference/11-tests.md#tests-test_parser_import-py-mutate) |
| 203 | class | `TestFuzz` | [xem](reference/11-tests.md#tests-test_parser_import-py-testfuzz) |
| 204 | def | `TestFuzz.test_mutated_rows_never_crash_and_never_lose_lines` | [xem](reference/11-tests.md#tests-test_parser_import-py-testfuzz-test_mutated_rows_never_crash_and_never_lose_lines) |
| 224 | def | `TestFuzz.test_random_text_never_crashes` | [xem](reference/11-tests.md#tests-test_parser_import-py-testfuzz-test_random_text_never_crashes) |
| 232 | def | `TestFuzz.test_very_long_line_and_many_lines` | [xem](reference/11-tests.md#tests-test_parser_import-py-testfuzz-test_very_long_line_and_many_lines) |
| 241 | class | `TestKnownDefects` | [xem](reference/11-tests.md#tests-test_parser_import-py-testknowndefects) |
| 245 | def | `TestKnownDefects.test_mixed_timezone_suffix_must_not_crash` | [xem](reference/11-tests.md#tests-test_parser_import-py-testknowndefects-test_mixed_timezone_suffix_must_not_crash) |
| 250 | def | `TestKnownDefects.test_timezone_suffix_on_both_sides_should_be_rejected` | [xem](reference/11-tests.md#tests-test_parser_import-py-testknowndefects-test_timezone_suffix_on_both_sides_should_be_rejected) |
| 256 | def | `rows_from` | [xem](reference/11-tests.md#tests-test_parser_import-py-rows_from) |
| 262 | def | `existing_event` | [xem](reference/11-tests.md#tests-test_parser_import-py-existing_event) |
| 268 | class | `TestImportConflicts` | [xem](reference/11-tests.md#tests-test_parser_import-py-testimportconflicts) |
| 269 | def | `TestImportConflicts.test_non_overlapping_rows_have_no_conflict` | [xem](reference/11-tests.md#tests-test_parser_import-py-testimportconflicts-test_non_overlapping_rows_have_no_conflict) |
| 276 | def | `TestImportConflicts.test_overlap_within_file_makes_one_card_not_one_per_week` | [xem](reference/11-tests.md#tests-test_parser_import-py-testimportconflicts-test_overlap_within_file_makes_one_card_not_one_per_week) |
| 282 | def | `TestImportConflicts.test_overlap_with_existing_event_is_reported` | [xem](reference/11-tests.md#tests-test_parser_import-py-testimportconflicts-test_overlap_with_existing_event_is_reported) |
| 287 | def | `TestImportConflicts.test_event_on_another_day_is_not_a_conflict` | [xem](reference/11-tests.md#tests-test_parser_import-py-testimportconflicts-test_event_on_another_day_is_not_a_conflict) |
| 292 | def | `TestImportConflicts.test_back_to_back_classes_do_not_conflict` | [xem](reference/11-tests.md#tests-test_parser_import-py-testimportconflicts-test_back_to_back_classes_do_not_conflict) |
| 297 | def | `TestImportConflicts.test_empty_input` | [xem](reference/11-tests.md#tests-test_parser_import-py-testimportconflicts-test_empty_input) |
| 306 | def | `test_lenient_rows_are_interpreted_as_agreed` | [xem](reference/11-tests.md#tests-test_parser_import-py-test_lenient_rows_are_interpreted_as_agreed) |

### `tests/test_priority1_fixes.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 20 | def | `_new_task` | [xem](reference/11-tests.md#tests-test_priority1_fixes-py-_new_task) |
| 26 | def | `_schedule` | [xem](reference/11-tests.md#tests-test_priority1_fixes-py-_schedule) |
| 32 | def | `_ask` | [xem](reference/11-tests.md#tests-test_priority1_fixes-py-_ask) |
| 38 | def | `test_P1F01_a_rejected_task_is_not_proposed_again` | [xem](reference/11-tests.md#tests-test_priority1_fixes-py-test_p1f01_a_rejected_task_is_not_proposed_again) |
| 47 | def | `test_P1F02_a_deleted_task_cannot_be_booked` | [xem](reference/11-tests.md#tests-test_priority1_fixes-py-test_p1f02_a_deleted_task_cannot_be_booked) |
| 59 | def | `test_P1F03_nothing_can_be_booked_in_the_past` | [xem](reference/11-tests.md#tests-test_priority1_fixes-py-test_p1f03_nothing_can_be_booked_in_the_past) |
| 78 | def | `test_P1F04_absurd_import_dates_are_a_validation_error` | [xem](reference/11-tests.md#tests-test_priority1_fixes-py-test_p1f04_absurd_import_dates_are_a_validation_error) |
| 86 | def | `test_P1F05_cho_toi_means_for_me` | [xem](reference/11-tests.md#tests-test_priority1_fixes-py-test_p1f05_cho_toi_means_for_me) |
| 92 | def | `test_P1F06_real_evening_requests_still_work` | [xem](reference/11-tests.md#tests-test_priority1_fixes-py-test_p1f06_real_evening_requests_still_work) |
| 98 | def | `test_P1F07_delete_and_move_requests_get_an_answer` | [xem](reference/11-tests.md#tests-test_priority1_fixes-py-test_p1f07_delete_and_move_requests_get_an_answer) |
| 105 | def | `test_P1F07b_scheduling_requests_are_not_mistaken_for_delete_or_move` | [xem](reference/11-tests.md#tests-test_priority1_fixes-py-test_p1f07b_scheduling_requests_are_not_mistaken_for_delete_or_move) |
| 109 | def | `test_P1F08_a_request_on_top_of_a_class_names_the_class` | [xem](reference/11-tests.md#tests-test_priority1_fixes-py-test_p1f08_a_request_on_top_of_a_class_names_the_class) |
| 128 | class | `PagedApi` | [xem](reference/11-tests.md#tests-test_priority1_fixes-py-pagedapi) |
| 132 | def | `PagedApi.__init__` | [xem](reference/11-tests.md#tests-test_priority1_fixes-py-pagedapi-__init__) |
| 138 | def | `PagedApi.list_events` | [xem](reference/11-tests.md#tests-test_priority1_fixes-py-pagedapi-list_events) |
| 146 | def | `test_P1F09_the_calendar_loads_more_than_200_events` | [xem](reference/11-tests.md#tests-test_priority1_fixes-py-test_p1f09_the_calendar_loads_more_than_200_events) |

### `tests/test_priority2_fixes.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 24 | def | `_day` | [xem](reference/11-tests.md#tests-test_priority2_fixes-py-_day) |
| 28 | def | `_event` | [xem](reference/11-tests.md#tests-test_priority2_fixes-py-_event) |
| 37 | def | `test_P2F01_moving_or_unflagging_an_event_returns_the_reminder_change` | [xem](reference/11-tests.md#tests-test_priority2_fixes-py-test_p2f01_moving_or_unflagging_an_event_returns_the_reminder_change) |
| 53 | def | `test_P2F02_deleting_an_event_names_the_alarm_to_cancel` | [xem](reference/11-tests.md#tests-test_priority2_fixes-py-test_p2f02_deleting_an_event_names_the_alarm_to_cancel) |
| 63 | def | `test_P2F03_a_replacing_import_returns_the_alarms_of_removed_classes` | [xem](reference/11-tests.md#tests-test_priority2_fixes-py-test_p2f03_a_replacing_import_returns_the_alarms_of_removed_classes) |
| 78 | def | `_sent_system_prompt` | [xem](reference/11-tests.md#tests-test_priority2_fixes-py-_sent_system_prompt) |
| 81 | def | `_sent_system_prompt.handler` | [xem](reference/11-tests.md#tests-test_priority2_fixes-py-_sent_system_prompt-handler) |
| 92 | def | `test_P2F04_the_nlu_prompt_carries_the_students_own_timetable_only` | [xem](reference/11-tests.md#tests-test_priority2_fixes-py-test_p2f04_the_nlu_prompt_carries_the_students_own_timetable_only) |
| 101 | def | `test_P2F05_an_unreadable_index_does_not_break_understanding` | [xem](reference/11-tests.md#tests-test_priority2_fixes-py-test_p2f05_an_unreadable_index_does_not_break_understanding) |
| 108 | def | `test_P2F06_pending_suggestions_are_listed_for_their_owner_until_answered` | [xem](reference/11-tests.md#tests-test_priority2_fixes-py-test_p2f06_pending_suggestions_are_listed_for_their_owner_until_answered) |
| 120 | class | `SuggestApi` | [xem](reference/11-tests.md#tests-test_priority2_fixes-py-suggestapi) |
| 127 | def | `SuggestApi.list_events` | [xem](reference/11-tests.md#tests-test_priority2_fixes-py-suggestapi-list_events) |
| 130 | def | `SuggestApi.list_pending_proposals` | [xem](reference/11-tests.md#tests-test_priority2_fixes-py-suggestapi-list_pending_proposals) |
| 134 | def | `test_P2F07_suggested_blocks_are_kept_apart_from_real_events` | [xem](reference/11-tests.md#tests-test_priority2_fixes-py-test_p2f07_suggested_blocks_are_kept_apart_from_real_events) |
| 144 | def | `test_P2F08_the_alarm_queue_hands_each_due_alarm_to_one_reader` | [xem](reference/11-tests.md#tests-test_priority2_fixes-py-test_p2f08_the_alarm_queue_hands_each_due_alarm_to_one_reader) |
| 160 | class | `Phone` | [xem](reference/11-tests.md#tests-test_priority2_fixes-py-phone) |
| 163 | def | `Phone.__init__` | [xem](reference/11-tests.md#tests-test_priority2_fixes-py-phone-__init__) |
| 174 | def | `Phone.report_reminder_scheduled` | [xem](reference/11-tests.md#tests-test_priority2_fixes-py-phone-report_reminder_scheduled) |
| 177 | def | `Phone.report_reminder_delivered` | [xem](reference/11-tests.md#tests-test_priority2_fixes-py-phone-report_reminder_delivered) |
| 182 | def | `Phone.get_reminders` | [xem](reference/11-tests.md#tests-test_priority2_fixes-py-phone-get_reminders) |
| 188 | def | `test_P2F09_a_reminder_is_shown_once_whoever_fires_first` | [xem](reference/11-tests.md#tests-test_priority2_fixes-py-test_p2f09_a_reminder_is_shown_once_whoever_fires_first) |
| 200 | def | `test_P2F10_service_deliveries_are_reported_with_their_time_and_not_repeated` | [xem](reference/11-tests.md#tests-test_priority2_fixes-py-test_p2f10_service_deliveries_are_reported_with_their_time_and_not_repeated) |
| 211 | def | `test_P2F11_docker_turns_telemetry_on` | [xem](reference/11-tests.md#tests-test_priority2_fixes-py-test_p2f11_docker_turns_telemetry_on) |

### `tests/test_priority_queue.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 21 | def | `make_task` | [xem](reference/11-tests.md#tests-test_priority_queue-py-make_task) |
| 35 | def | `test_PRI01_priority_order_high_medium_low` | [xem](reference/11-tests.md#tests-test_priority_queue-py-test_pri01_priority_order_high_medium_low) |
| 52 | def | `test_PRI02_same_priority_older_first` | [xem](reference/11-tests.md#tests-test_priority_queue-py-test_pri02_same_priority_older_first) |
| 64 | def | `test_PRI03_same_priority_same_time_lower_id_first` | [xem](reference/11-tests.md#tests-test_priority_queue-py-test_pri03_same_priority_same_time_lower_id_first) |
| 76 | def | `test_PRI04_empty_task_list` | [xem](reference/11-tests.md#tests-test_priority_queue-py-test_pri04_empty_task_list) |
| 82 | def | `test_PRI05_single_task_passthrough` | [xem](reference/11-tests.md#tests-test_priority_queue-py-test_pri05_single_task_passthrough) |
| 90 | def | `test_PRI06_priority_level_values` | [xem](reference/11-tests.md#tests-test_priority_queue-py-test_pri06_priority_level_values) |
| 98 | def | `test_PRI07_schedule_pending_returns_batch_result` | [xem](reference/11-tests.md#tests-test_priority_queue-py-test_pri07_schedule_pending_returns_batch_result) |
| 107 | def | `test_PRI08_high_priority_task_proposed_before_low` | [xem](reference/11-tests.md#tests-test_priority_queue-py-test_pri08_high_priority_task_proposed_before_low) |
| 122 | def | `test_PRI09_dropped_tasks_have_reason` | [xem](reference/11-tests.md#tests-test_priority_queue-py-test_pri09_dropped_tasks_have_reason) |
| 130 | def | `test_PRI10_already_proposed_task_skipped_in_batch` | [xem](reference/11-tests.md#tests-test_priority_queue-py-test_pri10_already_proposed_task_skipped_in_batch) |
| 156 | def | `test_PRI11_scheduled_tasks_excluded_from_batch` | [xem](reference/11-tests.md#tests-test_priority_queue-py-test_pri11_scheduled_tasks_excluded_from_batch) |
| 168 | def | `test_PRI12_completed_tasks_excluded` | [xem](reference/11-tests.md#tests-test_priority_queue-py-test_pri12_completed_tasks_excluded) |
| 180 | def | `test_PRI13_soft_deleted_tasks_excluded` | [xem](reference/11-tests.md#tests-test_priority_queue-py-test_pri13_soft_deleted_tasks_excluded) |
| 192 | def | `test_PRI14_batch_scheduling_per_user` | [xem](reference/11-tests.md#tests-test_priority_queue-py-test_pri14_batch_scheduling_per_user) |
| 204 | def | `test_PRI15_proposal_created_with_task_priority` | [xem](reference/11-tests.md#tests-test_priority_queue-py-test_pri15_proposal_created_with_task_priority) |
| 218 | def | `test_PRI16_multiple_same_priority_all_attempted` | [xem](reference/11-tests.md#tests-test_priority_queue-py-test_pri16_multiple_same_priority_all_attempted) |
| 232 | def | `test_PRI17_ai_inferred_high_priority` | [xem](reference/11-tests.md#tests-test_priority_queue-py-test_pri17_ai_inferred_high_priority) |
| 246 | def | `test_PRI18_default_priority_is_low` | [xem](reference/11-tests.md#tests-test_priority_queue-py-test_pri18_default_priority_is_low) |
| 255 | def | `test_PRI19_sort_queue_preserves_all_tasks` | [xem](reference/11-tests.md#tests-test_priority_queue-py-test_pri19_sort_queue_preserves_all_tasks) |
| 269 | def | `test_PRI20_batch_result_unscheduled_contains_dropped` | [xem](reference/11-tests.md#tests-test_priority_queue-py-test_pri20_batch_result_unscheduled_contains_dropped) |
| 299 | def | `test_PRI21_batch_proposals_are_proposed` | [xem](reference/11-tests.md#tests-test_priority_queue-py-test_pri21_batch_proposals_are_proposed) |
| 310 | def | `test_PRI22_consecutive_batch_no_duplicates` | [xem](reference/11-tests.md#tests-test_priority_queue-py-test_pri22_consecutive_batch_no_duplicates) |

### `tests/test_project_health.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 14 | def | `files` | [xem](reference/11-tests.md#tests-test_project_health-py-files) |
| 18 | def | `test_PH01_no_git_conflict_markers_in_any_text_file` | [xem](reference/11-tests.md#tests-test_project_health-py-test_ph01_no_git_conflict_markers_in_any_text_file) |
| 32 | def | `test_PH02_every_python_file_compiles` | [xem](reference/11-tests.md#tests-test_project_health-py-test_ph02_every_python_file_compiles) |
| 42 | def | `test_PH03_no_module_defines_the_same_class_or_function_twice` | [xem](reference/11-tests.md#tests-test_project_health-py-test_ph03_no_module_defines_the_same_class_or_function_twice) |
| 56 | def | `test_PH04_frontend_only_calls_api_client_methods_that_exist_with_valid_arguments` | [xem](reference/11-tests.md#tests-test_project_health-py-test_ph04_frontend_only_calls_api_client_methods_that_exist_with_valid_arguments) |
| 76 | def | `test_PH05_no_undefined_names_in_the_frontend_or_backend` | [xem](reference/11-tests.md#tests-test_project_health-py-test_ph05_no_undefined_names_in_the_frontend_or_backend) |
| 90 | def | `test_PH06_backend_third_party_imports_are_in_requirements` | [xem](reference/11-tests.md#tests-test_project_health-py-test_ph06_backend_third_party_imports_are_in_requirements) |
| 108 | def | `test_PH07_dockerfiles_have_no_bom_and_their_start_command_exists` | [xem](reference/11-tests.md#tests-test_project_health-py-test_ph07_dockerfiles_have_no_bom_and_their_start_command_exists) |
| 118 | def | `test_PH08_compose_port_of_each_service_matches_the_port_its_container_listens_on` | [xem](reference/11-tests.md#tests-test_project_health-py-test_ph08_compose_port_of_each_service_matches_the_port_its_container_listens_on) |
| 127 | def | `test_PH09_no_readme_is_empty` | [xem](reference/11-tests.md#tests-test_project_health-py-test_ph09_no_readme_is_empty) |
| 132 | def | `test_PH10_readmes_list_the_current_team_of_five` | [xem](reference/11-tests.md#tests-test_project_health-py-test_ph10_readmes_list_the_current_team_of_five) |

### `tests/test_proposal_state_machine.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 24 | def | `_proposal_via_ai` | [xem](reference/11-tests.md#tests-test_proposal_state_machine-py-_proposal_via_ai) |
| 34 | def | `_bare_proposal` | [xem](reference/11-tests.md#tests-test_proposal_state_machine-py-_bare_proposal) |
| 51 | def | `test_PSM01_initial_proposal_state_is_proposed` | [xem](reference/11-tests.md#tests-test_proposal_state_machine-py-test_psm01_initial_proposal_state_is_proposed) |
| 61 | def | `test_PSM02_confirm_transitions_to_confirmed` | [xem](reference/11-tests.md#tests-test_proposal_state_machine-py-test_psm02_confirm_transitions_to_confirmed) |
| 73 | def | `test_PSM03_reject_transitions_to_rejected` | [xem](reference/11-tests.md#tests-test_proposal_state_machine-py-test_psm03_reject_transitions_to_rejected) |
| 85 | def | `test_PSM04_double_confirm_returns_409` | [xem](reference/11-tests.md#tests-test_proposal_state_machine-py-test_psm04_double_confirm_returns_409) |
| 96 | def | `test_PSM05_confirm_rejected_returns_409` | [xem](reference/11-tests.md#tests-test_proposal_state_machine-py-test_psm05_confirm_rejected_returns_409) |
| 107 | def | `test_PSM06_reject_confirmed_returns_409` | [xem](reference/11-tests.md#tests-test_proposal_state_machine-py-test_psm06_reject_confirmed_returns_409) |
| 118 | def | `test_PSM07_double_reject_returns_409` | [xem](reference/11-tests.md#tests-test_proposal_state_machine-py-test_psm07_double_reject_returns_409) |
| 129 | def | `test_PSM08_reschedule_child_has_parent_id` | [xem](reference/11-tests.md#tests-test_proposal_state_machine-py-test_psm08_reschedule_child_has_parent_id) |
| 150 | def | `test_PSM09_reschedule_parent_marked_rescheduled` | [xem](reference/11-tests.md#tests-test_proposal_state_machine-py-test_psm09_reschedule_parent_marked_rescheduled) |
| 168 | def | `test_PSM10_new_root_prompt_abandons_proposed` | [xem](reference/11-tests.md#tests-test_proposal_state_machine-py-test_psm10_new_root_prompt_abandons_proposed) |
| 187 | def | `test_PSM11_reschedule_does_not_abandon_parent` | [xem](reference/11-tests.md#tests-test_proposal_state_machine-py-test_psm11_reschedule_does_not_abandon_parent) |
| 207 | def | `test_PSM12_confirmed_event_has_ai_created_source` | [xem](reference/11-tests.md#tests-test_proposal_state_machine-py-test_psm12_confirmed_event_has_ai_created_source) |
| 221 | def | `test_PSM13_confirm_creates_reminder` | [xem](reference/11-tests.md#tests-test_proposal_state_machine-py-test_psm13_confirm_creates_reminder) |
| 234 | def | `test_PSM14_nonexistent_proposal_returns_404` | [xem](reference/11-tests.md#tests-test_proposal_state_machine-py-test_psm14_nonexistent_proposal_returns_404) |
| 241 | def | `test_PSM15_task_status_becomes_scheduled_after_confirm` | [xem](reference/11-tests.md#tests-test_proposal_state_machine-py-test_psm15_task_status_becomes_scheduled_after_confirm) |
| 254 | def | `test_PSM16_abandon_only_affects_proposed_not_confirmed` | [xem](reference/11-tests.md#tests-test_proposal_state_machine-py-test_psm16_abandon_only_affects_proposed_not_confirmed) |
| 276 | def | `test_PSM17_proposal_has_correct_owner_id` | [xem](reference/11-tests.md#tests-test_proposal_state_machine-py-test_psm17_proposal_has_correct_owner_id) |
| 286 | def | `test_PSM18_proposal_has_rationale` | [xem](reference/11-tests.md#tests-test_proposal_state_machine-py-test_psm18_proposal_has_rationale) |
| 296 | def | `test_PSM19_proposal_source_prompt_stored` | [xem](reference/11-tests.md#tests-test_proposal_state_machine-py-test_psm19_proposal_source_prompt_stored) |
| 313 | def | `test_PSM20_single_piece_proposal_extra_slots_null` | [xem](reference/11-tests.md#tests-test_proposal_state_machine-py-test_psm20_single_piece_proposal_extra_slots_null) |
| 324 | def | `test_PSM21_proposals_have_no_deleted_at` | [xem](reference/11-tests.md#tests-test_proposal_state_machine-py-test_psm21_proposals_have_no_deleted_at) |
| 331 | def | `test_PSM22_confirm_response_includes_fire_at` | [xem](reference/11-tests.md#tests-test_proposal_state_machine-py-test_psm22_confirm_response_includes_fire_at) |
| 342 | def | `test_PSM23_confirm_with_conflict_returns_409` | [xem](reference/11-tests.md#tests-test_proposal_state_machine-py-test_psm23_confirm_with_conflict_returns_409) |
| 368 | def | `test_PSM24_proposal_status_enum_values` | [xem](reference/11-tests.md#tests-test_proposal_state_machine-py-test_psm24_proposal_status_enum_values) |
| 378 | def | `test_PSM25_abandoned_proposal_cannot_be_confirmed` | [xem](reference/11-tests.md#tests-test_proposal_state_machine-py-test_psm25_abandoned_proposal_cannot_be_confirmed) |
| 397 | def | `test_PSM26_abandon_scoped_to_owner` | [xem](reference/11-tests.md#tests-test_proposal_state_machine-py-test_psm26_abandon_scoped_to_owner) |
| 423 | def | `test_PSM27_manual_event_has_confirmed_proposal` | [xem](reference/11-tests.md#tests-test_proposal_state_machine-py-test_psm27_manual_event_has_confirmed_proposal) |
| 444 | def | `test_PSM28_reschedule_excludes_ancestor_slots` | [xem](reference/11-tests.md#tests-test_proposal_state_machine-py-test_psm28_reschedule_excludes_ancestor_slots) |

### `tests/test_rag_quality.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 48 | def | `ndcg_at` | [xem](reference/11-tests.md#tests-test_rag_quality-py-ndcg_at) |
| 55 | def | `indexes` | [xem](reference/11-tests.md#tests-test_rag_quality-py-indexes) |
| 66 | def | `results` | [xem](reference/11-tests.md#tests-test_rag_quality-py-results) |
| 80 | def | `mean` | [xem](reference/11-tests.md#tests-test_rag_quality-py-mean) |
| 84 | def | `wilson` | [xem](reference/11-tests.md#tests-test_rag_quality-py-wilson) |
| 95 | class | `TestDataset` | [xem](reference/11-tests.md#tests-test_rag_quality-py-testdataset) |
| 96 | def | `TestDataset.test_answerable_query_count_exceeds_plan_minimum` | [xem](reference/11-tests.md#tests-test_rag_quality-py-testdataset-test_answerable_query_count_exceeds_plan_minimum) |
| 100 | def | `TestDataset.test_every_relevant_id_exists_in_a_corpus` | [xem](reference/11-tests.md#tests-test_rag_quality-py-testdataset-test_every_relevant_id_exists_in_a_corpus) |
| 105 | def | `TestDataset.test_corpus_chunks_fit_in_one_chunk_each` | [xem](reference/11-tests.md#tests-test_rag_quality-py-testdataset-test_corpus_chunks_fit_in_one_chunk_each) |
| 109 | class | `TestRetrievalQuality` | [xem](reference/11-tests.md#tests-test_rag_quality-py-testretrievalquality) |
| 110 | def | `TestRetrievalQuality.test_report_and_floors` | [xem](reference/11-tests.md#tests-test_rag_quality-py-testretrievalquality-test_report_and_floors) |
| 133 | def | `TestRetrievalQuality.test_easy_groups_are_nearly_perfect` | [xem](reference/11-tests.md#tests-test_rag_quality-py-testretrievalquality-test_easy_groups_are_nearly_perfect) |
| 137 | def | `TestRetrievalQuality.test_scores_are_cosine_in_range` | [xem](reference/11-tests.md#tests-test_rag_quality-py-testretrievalquality-test_scores_are_cosine_in_range) |
| 140 | def | `TestRetrievalQuality.test_ranking_is_deterministic` | [xem](reference/11-tests.md#tests-test_rag_quality-py-testretrievalquality-test_ranking_is_deterministic) |
| 145 | class | `TestOutOfScopeRejection` | [xem](reference/11-tests.md#tests-test_rag_quality-py-testoutofscoperejection) |
| 146 | def | `TestOutOfScopeRejection.test_rejection_and_false_rejection_rates` | [xem](reference/11-tests.md#tests-test_rag_quality-py-testoutofscoperejection-test_rejection_and_false_rejection_rates) |
| 174 | def | `TestOutOfScopeRejection.test_empty_query_scores_zero` | [xem](reference/11-tests.md#tests-test_rag_quality-py-testoutofscoperejection-test_empty_query_scores_zero) |

### `tests/test_release_blockers.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 26 | def | `test_RB01_init_sql_creates_each_table_only_once` | [xem](reference/11-tests.md#tests-test_release_blockers-py-test_rb01_init_sql_creates_each_table_only_once) |
| 32 | def | `test_RB02_compose_backend_gets_the_secrets_and_runs_in_production` | [xem](reference/11-tests.md#tests-test_release_blockers-py-test_rb02_compose_backend_gets_the_secrets_and_runs_in_production) |
| 42 | def | `test_RB03_production_refuses_to_start_with_empty_secrets` | [xem](reference/11-tests.md#tests-test_release_blockers-py-test_rb03_production_refuses_to_start_with_empty_secrets) |
| 63 | def | `test_RB03_development_treats_empty_secrets_as_unset` | [xem](reference/11-tests.md#tests-test_release_blockers-py-test_rb03_development_treats_empty_secrets_as_unset) |
| 74 | def | `test_RB03_production_refuses_to_encrypt_with_an_empty_key` | [xem](reference/11-tests.md#tests-test_release_blockers-py-test_rb03_production_refuses_to_encrypt_with_an_empty_key) |
| 83 | def | `test_RB04_two_parallel_accepts_of_the_same_slot_book_it_once` | [xem](reference/11-tests.md#tests-test_release_blockers-py-test_rb04_two_parallel_accepts_of_the_same_slot_book_it_once) |
| 106 | def | `test_RB04_two_parallel_accepts_of_the_same_slot_book_it_once.slow_check` | [xem](reference/11-tests.md#tests-test_release_blockers-py-test_rb04_two_parallel_accepts_of_the_same_slot_book_it_once-slow_check) |
| 113 | def | `test_RB04_two_parallel_accepts_of_the_same_slot_book_it_once.accept` | [xem](reference/11-tests.md#tests-test_release_blockers-py-test_rb04_two_parallel_accepts_of_the_same_slot_book_it_once-accept) |

### `tests/test_reminders_audit.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 21 | def | `_commit_and_get_event_id` | [xem](reference/11-tests.md#tests-test_reminders_audit-py-_commit_and_get_event_id) |
| 33 | def | `test_REM01_fire_at_has_vn_timezone` | [xem](reference/11-tests.md#tests-test_reminders_audit-py-test_rem01_fire_at_has_vn_timezone) |
| 46 | def | `test_REM02_fire_at_is_start_minus_offset` | [xem](reference/11-tests.md#tests-test_reminders_audit-py-test_rem02_fire_at_is_start_minus_offset) |
| 59 | def | `test_REM03_negative_offset_422` | [xem](reference/11-tests.md#tests-test_reminders_audit-py-test_rem03_negative_offset_422) |
| 70 | def | `test_REM04_oversized_offset_422` | [xem](reference/11-tests.md#tests-test_reminders_audit-py-test_rem04_oversized_offset_422) |
| 81 | def | `test_REM05_nonexistent_event_404` | [xem](reference/11-tests.md#tests-test_reminders_audit-py-test_rem05_nonexistent_event_404) |
| 89 | def | `test_REM06_second_put_upserts` | [xem](reference/11-tests.md#tests-test_reminders_audit-py-test_rem06_second_put_upserts) |
| 105 | def | `test_REM07_scheduled_on_device_recorded` | [xem](reference/11-tests.md#tests-test_reminders_audit-py-test_rem07_scheduled_on_device_recorded) |
| 117 | def | `test_REM08_delivered_recorded` | [xem](reference/11-tests.md#tests-test_reminders_audit-py-test_rem08_delivered_recorded) |
| 130 | def | `test_REM09_delivered_without_reminder_returns_404` | [xem](reference/11-tests.md#tests-test_reminders_audit-py-test_rem09_delivered_without_reminder_returns_404) |
| 140 | def | `test_REM10_audit_trail_complete_lifecycle` | [xem](reference/11-tests.md#tests-test_reminders_audit-py-test_rem10_audit_trail_complete_lifecycle) |
| 154 | def | `test_REM11_new_user_audit_empty` | [xem](reference/11-tests.md#tests-test_reminders_audit-py-test_rem11_new_user_audit_empty) |
| 161 | def | `test_REM12_audit_isolated_per_user` | [xem](reference/11-tests.md#tests-test_reminders_audit-py-test_rem12_audit_isolated_per_user) |
| 171 | def | `test_REM13_bob_cannot_put_alice_reminder` | [xem](reference/11-tests.md#tests-test_reminders_audit-py-test_rem13_bob_cannot_put_alice_reminder) |
| 181 | def | `test_REM14_soft_deleted_event_removed_from_audit` | [xem](reference/11-tests.md#tests-test_reminders_audit-py-test_rem14_soft_deleted_event_removed_from_audit) |
| 197 | def | `test_REM15_reminder_includes_offset_in_response` | [xem](reference/11-tests.md#tests-test_reminders_audit-py-test_rem15_reminder_includes_offset_in_response) |
| 207 | def | `test_REM16_ai_confirmed_event_has_reminder` | [xem](reference/11-tests.md#tests-test_reminders_audit-py-test_rem16_ai_confirmed_event_has_reminder) |
| 223 | def | `test_REM17_default_reminder_offset_30min` | [xem](reference/11-tests.md#tests-test_reminders_audit-py-test_rem17_default_reminder_offset_30min) |
| 240 | def | `test_REM18_one_reminder_per_event` | [xem](reference/11-tests.md#tests-test_reminders_audit-py-test_rem18_one_reminder_per_event) |
| 254 | def | `test_REM19_bob_cannot_schedule_alice_reminder` | [xem](reference/11-tests.md#tests-test_reminders_audit-py-test_rem19_bob_cannot_schedule_alice_reminder) |
| 265 | def | `test_REM20_bob_cannot_deliver_alice_reminder` | [xem](reference/11-tests.md#tests-test_reminders_audit-py-test_rem20_bob_cannot_deliver_alice_reminder) |
| 277 | def | `test_REM21_reminder_response_includes_event_id` | [xem](reference/11-tests.md#tests-test_reminders_audit-py-test_rem21_reminder_response_includes_event_id) |
| 287 | def | `test_REM22_zero_offset_is_valid` | [xem](reference/11-tests.md#tests-test_reminders_audit-py-test_rem22_zero_offset_is_valid) |

### `tests/test_scheduling_engine.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 22 | def | `vn` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-vn) |
| 26 | def | `ev` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-ev) |
| 34 | def | `slot` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-slot) |
| 43 | def | `test_ENG01_no_events_entire_window_free` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng01_no_events_entire_window_free) |
| 51 | def | `test_ENG02_single_class_blocks_time` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng02_single_class_blocks_time) |
| 61 | def | `test_ENG03_deadline_does_not_block` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng03_deadline_does_not_block) |
| 72 | def | `test_ENG04_back_to_back_classes_no_gap` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng04_back_to_back_classes_no_gap) |
| 82 | def | `test_ENG05_min_duration_filter` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng05_min_duration_filter) |
| 91 | def | `test_ENG06_multiple_classes_correct_free_gaps` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng06_multiple_classes_correct_free_gaps) |
| 104 | def | `test_ENG07_duration_too_long_returns_empty` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng07_duration_too_long_returns_empty) |
| 112 | def | `test_ENG08_split_task_two_pieces` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng08_split_task_two_pieces) |
| 122 | def | `test_ENG09_split_task_impossible_returns_none` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng09_split_task_impossible_returns_none) |
| 130 | def | `test_ENG10_split_task_respects_max_pieces` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng10_split_task_respects_max_pieces) |
| 142 | def | `test_ENG11_split_task_remaining_zero` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng11_split_task_remaining_zero) |
| 149 | def | `test_ENG12_split_task_no_tiny_trailing_piece` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng12_split_task_no_tiny_trailing_piece) |
| 159 | def | `test_ENG13_split_task_pieces_sorted` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng13_split_task_pieces_sorted) |
| 169 | def | `test_ENG14_subtract_removes_excluded_slot` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng14_subtract_removes_excluded_slot) |
| 181 | def | `test_ENG15_subtract_non_overlapping_no_change` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng15_subtract_non_overlapping_no_change) |
| 191 | def | `test_ENG16_subtract_full_coverage_gives_empty` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng16_subtract_full_coverage_gives_empty) |
| 200 | def | `test_ENG17_free_slots_within_window_only` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng17_free_slots_within_window_only) |
| 209 | def | `test_ENG18_soft_task_event_still_occupies_its_time` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng18_soft_task_event_still_occupies_its_time) |
| 220 | def | `test_ENG19_exam_event_blocks_time` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng19_exam_event_blocks_time) |
| 229 | def | `test_ENG20_zero_duration_window_empty` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng20_zero_duration_window_empty) |
| 236 | def | `test_ENG21_single_gap_exactly_fills_duration` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng21_single_gap_exactly_fills_duration) |
| 246 | def | `test_ENG22_gaps_start_on_15min_grid` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng22_gaps_start_on_15min_grid) |
| 254 | def | `test_ENG23_split_task_cap_per_piece` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng23_split_task_cap_per_piece) |
| 265 | def | `test_ENG24_overlapping_input_events_handled` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng24_overlapping_input_events_handled) |
| 277 | def | `test_ENG25_all_day_class_gives_no_slots` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng25_all_day_class_gives_no_slots) |
| 285 | def | `test_ENG26_split_task_first_piece_becomes_proposal_primary` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng26_split_task_first_piece_becomes_proposal_primary) |
| 294 | def | `test_ENG27_free_slots_exact_exclusion` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng27_free_slots_exact_exclusion) |
| 304 | def | `test_ENG28_find_free_slots_uses_only_provided_events` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng28_find_free_slots_uses_only_provided_events) |
| 314 | def | `test_ENG29_split_task_single_large_gap_no_split` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng29_split_task_single_large_gap_no_split) |
| 322 | def | `test_ENG30_sort_queue_priority_then_creation` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng30_sort_queue_priority_then_creation) |
| 344 | def | `test_ENG31_sort_queue_tie_broken_by_creation_time` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng31_sort_queue_tie_broken_by_creation_time) |
| 362 | def | `test_ENG32_free_slots_chronological` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng32_free_slots_chronological) |
| 371 | def | `test_ENG33_adjacent_events_no_gap` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng33_adjacent_events_no_gap) |
| 381 | def | `test_ENG34_split_task_depth_overflow_returns_none` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng34_split_task_depth_overflow_returns_none) |
| 389 | def | `test_ENG35_event_domain_to_slot` | [xem](reference/11-tests.md#tests-test_scheduling_engine-py-test_eng35_event_domain_to_slot) |

### `tests/test_search_schema.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 9 | def | `tables` | [xem](reference/11-tests.md#tests-test_search_schema-py-tables) |
| 13 | def | `search_sql` | [xem](reference/11-tests.md#tests-test_search_schema-py-search_sql) |
| 19 | def | `scheduling_sql` | [xem](reference/11-tests.md#tests-test_search_schema-py-scheduling_sql) |
| 23 | def | `test_SS01_search_tables_all_start_with_kb_and_scheduling_ones_do_not` | [xem](reference/11-tests.md#tests-test_search_schema-py-test_ss01_search_tables_all_start_with_kb_and_scheduling_ones_do_not) |
| 28 | def | `test_SS02_the_two_schemas_share_no_table_name` | [xem](reference/11-tests.md#tests-test_search_schema-py-test_ss02_the_two_schemas_share_no_table_name) |
| 32 | def | `test_SS03_no_foreign_key_crosses_between_the_schemas` | [xem](reference/11-tests.md#tests-test_search_schema-py-test_ss03_no_foreign_key_crosses_between_the_schemas) |
| 40 | def | `test_SS04_search_schema_holds_no_user_data` | [xem](reference/11-tests.md#tests-test_search_schema-py-test_ss04_search_schema_holds_no_user_data) |
| 45 | def | `test_SS05_expected_tables_exist_and_every_fact_table_keeps_its_source` | [xem](reference/11-tests.md#tests-test_search_schema-py-test_ss05_expected_tables_exist_and_every_fact_table_keeps_its_source) |
| 54 | def | `test_SS06_file_is_idempotent_utf8mb4_and_folded_names_exist` | [xem](reference/11-tests.md#tests-test_search_schema-py-test_ss06_file_is_idempotent_utf8mb4_and_folded_names_exist) |
| 63 | def | `test_SS07_docker_compose_mounts_the_search_schema_next_to_init_sql` | [xem](reference/11-tests.md#tests-test_search_schema-py-test_ss07_docker_compose_mounts_the_search_schema_next_to_init_sql) |

### `tests/test_security_and_ops.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 21 | def | `_account` | [xem](reference/11-tests.md#tests-test_security_and_ops-py-_account) |
| 26 | def | `_restart` | [xem](reference/11-tests.md#tests-test_security_and_ops-py-_restart) |
| 30 | def | `test_SO01_logout_stays_in_force_after_a_restart` | [xem](reference/11-tests.md#tests-test_security_and_ops-py-test_so01_logout_stays_in_force_after_a_restart) |
| 39 | def | `test_SO02_a_rotated_refresh_token_cannot_be_replayed_after_a_restart` | [xem](reference/11-tests.md#tests-test_security_and_ops-py-test_so02_a_rotated_refresh_token_cannot_be_replayed_after_a_restart) |
| 47 | def | `test_SO03_a_password_change_invalidates_old_tokens_but_not_the_new_ones` | [xem](reference/11-tests.md#tests-test_security_and_ops-py-test_so03_a_password_change_invalidates_old_tokens_but_not_the_new_ones) |
| 62 | def | `test_SO04_old_databases_get_the_two_new_tables` | [xem](reference/11-tests.md#tests-test_security_and_ops-py-test_so04_old_databases_get_the_two_new_tables) |
| 69 | def | `_api_client` | [xem](reference/11-tests.md#tests-test_security_and_ops-py-_api_client) |
| 76 | def | `test_SO05_the_app_log_never_contains_secrets_or_chat_text` | [xem](reference/11-tests.md#tests-test_security_and_ops-py-test_so05_the_app_log_never_contains_secrets_or_chat_text) |
| 89 | def | `test_SO05b_tests_never_touch_the_developers_saved_session` | [xem](reference/11-tests.md#tests-test_security_and_ops-py-test_so05b_tests_never_touch_the_developers_saved_session) |
| 95 | def | `test_SO06_http_diagnostics_are_off_unless_asked_for` | [xem](reference/11-tests.md#tests-test_security_and_ops-py-test_so06_http_diagnostics_are_off_unless_asked_for) |
| 100 | class | `FakeStore` | [xem](reference/11-tests.md#tests-test_security_and_ops-py-fakestore) |
| 101 | def | `FakeStore.exists` | [xem](reference/11-tests.md#tests-test_security_and_ops-py-fakestore-exists) |
| 104 | def | `FakeStore.get` | [xem](reference/11-tests.md#tests-test_security_and_ops-py-fakestore-get) |
| 107 | def | `FakeStore.put` | [xem](reference/11-tests.md#tests-test_security_and_ops-py-fakestore-put) |
| 110 | def | `FakeStore.keys` | [xem](reference/11-tests.md#tests-test_security_and_ops-py-fakestore-keys) |
| 114 | def | `test_SO07_chat_history_is_encrypted_and_old_files_are_converted` | [xem](reference/11-tests.md#tests-test_security_and_ops-py-test_so07_chat_history_is_encrypted_and_old_files_are_converted) |
| 128 | def | `test_SO08_a_saved_session_is_resumed_at_start` | [xem](reference/11-tests.md#tests-test_security_and_ops-py-test_so08_a_saved_session_is_resumed_at_start) |
| 135 | def | `test_SO09_avoiding_the_evening_counts_any_overlap` | [xem](reference/11-tests.md#tests-test_security_and_ops-py-test_so09_avoiding_the_evening_counts_any_overlap) |
| 142 | def | `test_SO10_the_queue_wait_is_configurable_within_limits` | [xem](reference/11-tests.md#tests-test_security_and_ops-py-test_so10_the_queue_wait_is_configurable_within_limits) |
| 147 | def | `test_SO11_docker_keeps_data_and_finds_the_academic_files` | [xem](reference/11-tests.md#tests-test_security_and_ops-py-test_so11_docker_keeps_data_and_finds_the_academic_files) |

### `tests/test_security_matrix.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 24 | def | `_commit` | [xem](reference/11-tests.md#tests-test_security_matrix-py-_commit) |
| 34 | def | `_make_token` | [xem](reference/11-tests.md#tests-test_security_matrix-py-_make_token) |
| 51 | def | `test_SEC01_anonymous_access_rejected` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec01_anonymous_access_rejected) |
| 59 | def | `test_SEC02_garbage_bearer_token_is_401` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec02_garbage_bearer_token_is_401) |
| 67 | def | `test_SEC03_alg_none_jwt_rejected` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec03_alg_none_jwt_rejected) |
| 80 | def | `test_SEC04_wrong_secret_jwt_rejected` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec04_wrong_secret_jwt_rejected) |
| 89 | def | `test_SEC05_expired_token_is_401` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec05_expired_token_is_401) |
| 98 | def | `test_SEC06_token_for_nonexistent_user_is_401` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec06_token_for_nonexistent_user_is_401) |
| 107 | def | `test_SEC07_idor_proposal_confirm` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec07_idor_proposal_confirm) |
| 122 | def | `test_SEC08_idor_proposal_reject` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec08_idor_proposal_reject) |
| 137 | def | `test_SEC09_idor_reminder_audit_isolated` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec09_idor_reminder_audit_isolated) |
| 149 | def | `test_SEC10_idor_reminder_put` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec10_idor_reminder_put) |
| 162 | def | `test_SEC11_password_hashes_are_salted` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec11_password_hashes_are_salted) |
| 172 | def | `test_SEC12_wrong_password_does_not_verify` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec12_wrong_password_does_not_verify) |
| 179 | def | `test_SEC13_corrupted_hash_returns_false_not_exception` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec13_corrupted_hash_returns_false_not_exception) |
| 197 | def | `test_SEC14_llm_endpoint_allowlist` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec14_llm_endpoint_allowlist) |
| 203 | def | `test_SEC15_public_llm_refused_at_call_time` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec15_public_llm_refused_at_call_time) |
| 215 | def | `test_SEC16_email_redacted_from_prompt` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec16_email_redacted_from_prompt) |
| 223 | def | `test_SEC17_phone_redacted_from_prompt` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec17_phone_redacted_from_prompt) |
| 231 | def | `test_SEC18_url_redacted_from_prompt` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec18_url_redacted_from_prompt) |
| 239 | def | `test_SEC19_long_prompt_truncated` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec19_long_prompt_truncated) |
| 246 | def | `test_SEC20_encrypt_decrypt_roundtrip` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec20_encrypt_decrypt_roundtrip) |
| 255 | def | `test_SEC21_corrupted_ciphertext_returns_none` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec21_corrupted_ciphertext_returns_none) |
| 262 | def | `test_SEC22_import_is_owner_isolated` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec22_import_is_owner_isolated) |
| 291 | def | `test_SEC23_login_error_indistinguishable` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec23_login_error_indistinguishable) |
| 301 | def | `test_SEC24_duplicate_registration_is_409` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec24_duplicate_registration_is_409) |
| 311 | def | `test_SEC25_short_password_rejected` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec25_short_password_rejected) |
| 321 | def | `test_SEC26_short_username_rejected` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec26_short_username_rejected) |
| 330 | def | `test_SEC27_basic_auth_scheme_rejected` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec27_basic_auth_scheme_rejected) |
| 340 | def | `test_SEC28_control_chars_removed_from_prompt` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec28_control_chars_removed_from_prompt) |
| 348 | def | `test_SEC29_unicode_normalization_applied` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec29_unicode_normalization_applied) |
| 358 | def | `test_SEC30_audit_trail_owner_isolated` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec30_audit_trail_owner_isolated) |
| 382 | def | `test_SEC31_jwt_sub_non_numeric_rejected` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec31_jwt_sub_non_numeric_rejected) |
| 395 | def | `test_SEC32_sql_injection_in_search_query_is_handled` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec32_sql_injection_in_search_query_is_handled) |
| 408 | def | `test_SEC33_oversized_reminder_offset_rejected` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec33_oversized_reminder_offset_rejected) |
| 426 | def | `test_SEC34_negative_reminder_offset_rejected` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec34_negative_reminder_offset_rejected) |
| 444 | def | `test_SEC35_rag_index_per_user` | [xem](reference/11-tests.md#tests-test_security_matrix-py-test_sec35_rag_index_per_user) |

### `tests/test_split_task.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 30 | def | `gap` | [xem](reference/11-tests.md#tests-test_split_task-py-gap) |
| 35 | def | `minutes` | [xem](reference/11-tests.md#tests-test_split_task-py-minutes) |
| 39 | def | `random_instance` | [xem](reference/11-tests.md#tests-test_split_task-py-random_instance) |
| 50 | def | `inside_a_gap` | [xem](reference/11-tests.md#tests-test_split_task-py-inside_a_gap) |
| 55 | class | `TestKnownAnswers` | [xem](reference/11-tests.md#tests-test_split_task-py-testknownanswers) |
| 56 | def | `TestKnownAnswers.test_zero_remaining_returns_empty` | [xem](reference/11-tests.md#tests-test_split_task-py-testknownanswers-test_zero_remaining_returns_empty) |
| 59 | def | `TestKnownAnswers.test_fits_in_one_gap_single_piece` | [xem](reference/11-tests.md#tests-test_split_task-py-testknownanswers-test_fits_in_one_gap_single_piece) |
| 63 | def | `TestKnownAnswers.test_cap_forces_two_pieces_from_one_gap` | [xem](reference/11-tests.md#tests-test_split_task-py-testknownanswers-test_cap_forces_two_pieces_from_one_gap) |
| 67 | def | `TestKnownAnswers.test_two_small_gaps_are_combined` | [xem](reference/11-tests.md#tests-test_split_task-py-testknownanswers-test_two_small_gaps_are_combined) |
| 71 | def | `TestKnownAnswers.test_pieces_come_back_in_time_order` | [xem](reference/11-tests.md#tests-test_split_task-py-testknownanswers-test_pieces_come_back_in_time_order) |
| 75 | def | `TestKnownAnswers.test_not_enough_free_time_returns_none` | [xem](reference/11-tests.md#tests-test_split_task-py-testknownanswers-test_not_enough_free_time_returns_none) |
| 78 | def | `TestKnownAnswers.test_no_gaps_returns_none` | [xem](reference/11-tests.md#tests-test_split_task-py-testknownanswers-test_no_gaps_returns_none) |
| 81 | def | `TestKnownAnswers.test_gap_shorter_than_min_block_is_unusable` | [xem](reference/11-tests.md#tests-test_split_task-py-testknownanswers-test_gap_shorter_than_min_block_is_unusable) |
| 84 | def | `TestKnownAnswers.test_gap_length_not_multiple_of_15_is_floored` | [xem](reference/11-tests.md#tests-test_split_task-py-testknownanswers-test_gap_length_not_multiple_of_15_is_floored) |
| 88 | def | `TestKnownAnswers.test_exactly_max_pieces_is_allowed` | [xem](reference/11-tests.md#tests-test_split_task-py-testknownanswers-test_exactly_max_pieces_is_allowed) |
| 93 | def | `TestKnownAnswers.test_more_than_max_pieces_returns_none` | [xem](reference/11-tests.md#tests-test_split_task-py-testknownanswers-test_more_than_max_pieces_returns_none) |
| 97 | def | `TestKnownAnswers.test_does_not_mutate_input` | [xem](reference/11-tests.md#tests-test_split_task-py-testknownanswers-test_does_not_mutate_input) |
| 103 | def | `TestKnownAnswers.test_deterministic` | [xem](reference/11-tests.md#tests-test_split_task-py-testknownanswers-test_deterministic) |
| 107 | def | `TestKnownAnswers.test_leaves_usable_last_piece_instead_of_sliver` | [xem](reference/11-tests.md#tests-test_split_task-py-testknownanswers-test_leaves_usable_last_piece_instead_of_sliver) |
| 114 | class | `TestCharacterization` | [xem](reference/11-tests.md#tests-test_split_task-py-testcharacterization) |
| 115 | def | `TestCharacterization.test_trailing_sliver_below_min_block_can_remain` | [xem](reference/11-tests.md#tests-test_split_task-py-testcharacterization-test_trailing_sliver_below_min_block_can_remain) |
| 129 | def | `cases` | [xem](reference/11-tests.md#tests-test_split_task-py-cases) |
| 138 | class | `TestInvariants` | [xem](reference/11-tests.md#tests-test_split_task-py-testinvariants) |
| 139 | def | `TestInvariants.test_total_duration_equals_task_duration` | [xem](reference/11-tests.md#tests-test_split_task-py-testinvariants-test_total_duration_equals_task_duration) |
| 143 | def | `TestInvariants.test_no_piece_exceeds_max_block` | [xem](reference/11-tests.md#tests-test_split_task-py-testinvariants-test_no_piece_exceeds_max_block) |
| 147 | def | `TestInvariants.test_every_piece_lies_inside_a_free_gap` | [xem](reference/11-tests.md#tests-test_split_task-py-testinvariants-test_every_piece_lies_inside_a_free_gap) |
| 151 | def | `TestInvariants.test_pieces_never_overlap_each_other` | [xem](reference/11-tests.md#tests-test_split_task-py-testinvariants-test_pieces_never_overlap_each_other) |
| 157 | def | `TestInvariants.test_pieces_sorted_and_at_most_max_pieces` | [xem](reference/11-tests.md#tests-test_split_task-py-testinvariants-test_pieces_sorted_and_at_most_max_pieces) |
| 163 | def | `TestInvariants.test_pieces_on_15_minute_grid` | [xem](reference/11-tests.md#tests-test_split_task-py-testinvariants-test_pieces_on_15_minute_grid) |
| 168 | def | `TestInvariants.test_at_most_one_piece_below_min_block` | [xem](reference/11-tests.md#tests-test_split_task-py-testinvariants-test_at_most_one_piece_below_min_block) |
| 173 | def | `TestInvariants.test_failure_report` | [xem](reference/11-tests.md#tests-test_split_task-py-testinvariants-test_failure_report) |
| 180 | def | `oracle_feasible` | [xem](reference/11-tests.md#tests-test_split_task-py-oracle_feasible) |
| 202 | class | `TestCompleteness` | [xem](reference/11-tests.md#tests-test_split_task-py-testcompleteness) |
| 203 | def | `TestCompleteness.test_never_invents_a_schedule_when_infeasible` | [xem](reference/11-tests.md#tests-test_split_task-py-testcompleteness-test_never_invents_a_schedule_when_infeasible) |
| 210 | def | `TestCompleteness.test_completeness_rate_is_reported_and_high` | [xem](reference/11-tests.md#tests-test_split_task-py-testcompleteness-test_completeness_rate_is_reported_and_high) |

### `tests/test_study_program.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 19 | def | `_table` | [xem](reference/11-tests.md#tests-test_study_program-py-_table) |
| 24 | def | `_register` | [xem](reference/11-tests.md#tests-test_study_program-py-_register) |
| 29 | def | `_headers` | [xem](reference/11-tests.md#tests-test_study_program-py-_headers) |
| 35 | def | `_preview` | [xem](reference/11-tests.md#tests-test_study_program-py-_preview) |
| 42 | def | `test_SP01_the_program_chosen_at_registration_is_stored_and_can_be_changed` | [xem](reference/11-tests.md#tests-test_study_program-py-test_sp01_the_program_chosen_at_registration_is_stored_and_can_be_changed) |
| 53 | def | `test_SP02_a_full_clc_semester_gives_every_session_and_no_warning` | [xem](reference/11-tests.md#tests-test_study_program-py-test_sp02_a_full_clc_semester_gives_every_session_and_no_warning) |
| 59 | def | `test_SP03_a_short_clc_semester_is_warned_about_but_still_previewed` | [xem](reference/11-tests.md#tests-test_study_program-py-test_sp03_a_short_clc_semester_is_warned_about_but_still_previewed) |
| 66 | def | `test_SP04_the_regular_program_expects_four_courses` | [xem](reference/11-tests.md#tests-test_study_program-py-test_sp04_the_regular_program_expects_four_courses) |
| 74 | def | `test_SP05_the_third_semester_exists_only_in_clc` | [xem](reference/11-tests.md#tests-test_study_program-py-test_sp05_the_third_semester_exists_only_in_clc) |
| 80 | def | `test_SP06_ocr_cells_of_a_portal_screenshot_are_all_read` | [xem](reference/11-tests.md#tests-test_study_program-py-test_sp06_ocr_cells_of_a_portal_screenshot_are_all_read) |
| 95 | def | `test_SP07_new_and_old_databases_get_the_column` | [xem](reference/11-tests.md#tests-test_study_program-py-test_sp07_new_and_old_databases_get_the_column) |
| 102 | def | `_fill_military_training` | [xem](reference/11-tests.md#tests-test_study_program-py-_fill_military_training) |
| 111 | def | `test_SP08_a_course_without_a_schedule_arrives_prefilled_and_asks_for_the_rest` | [xem](reference/11-tests.md#tests-test_study_program-py-test_sp08_a_course_without_a_schedule_arrives_prefilled_and_asks_for_the_rest) |
| 120 | def | `test_SP09_the_user_can_enter_several_days_for_a_block_course` | [xem](reference/11-tests.md#tests-test_study_program-py-test_sp09_the_user_can_enter_several_days_for_a_block_course) |
| 133 | def | `test_SP10_unreadable_days_are_reported_not_guessed` | [xem](reference/11-tests.md#tests-test_study_program-py-test_sp10_unreadable_days_are_reported_not_guessed) |
| 139 | def | `test_SP11_the_app_names_what_a_row_still_lacks` | [xem](reference/11-tests.md#tests-test_study_program-py-test_sp11_the_app_names_what_a_row_still_lacks) |
| 157 | def | `test_SP12_sidebar_defines_study_program_in_SideBarMenu_not_legacy_dialog` | [xem](reference/11-tests.md#tests-test_study_program-py-test_sp12_sidebar_defines_study_program_in_sidebarmenu_not_legacy_dialog) |
| 176 | def | `test_SP13_ensure_schema_compatibility_adds_study_program_idempotently` | [xem](reference/11-tests.md#tests-test_study_program-py-test_sp13_ensure_schema_compatibility_adds_study_program_idempotently) |

### `tests/test_time_and_grid.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 20 | def | `vn` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-vn) |
| 24 | def | `utc` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-utc) |
| 28 | def | `naive` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-naive) |
| 36 | def | `test_TIME01_ensure_aware_rejects_naive` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-test_time01_ensure_aware_rejects_naive) |
| 43 | def | `test_TIME02_ensure_aware_accepts_aware` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-test_time02_ensure_aware_accepts_aware) |
| 49 | def | `test_TIME03_vn_to_db_utc_gives_naive_utc` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-test_time03_vn_to_db_utc_gives_naive_utc) |
| 57 | def | `test_TIME04_to_db_utc_rejects_naive` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-test_time04_to_db_utc_rejects_naive) |
| 64 | def | `test_TIME05_to_db_utc_truncates_seconds` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-test_time05_to_db_utc_truncates_seconds) |
| 72 | def | `test_TIME06_from_db_to_vn_naive_utc_gives_vn_time` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-test_time06_from_db_to_vn_naive_utc_gives_vn_time) |
| 80 | def | `test_TIME07_from_db_to_vn_aware_utc_input` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-test_time07_from_db_to_vn_aware_utc_input) |
| 87 | def | `test_TIME08_roundtrip_vn_utc_vn` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-test_time08_roundtrip_vn_utc_vn) |
| 110 | def | `test_TIME09_round_up_to_15m_parametrize` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-test_time09_round_up_to_15m_parametrize) |
| 121 | def | `test_TIME10_round_up_to_15m_rejects_naive` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-test_time10_round_up_to_15m_rejects_naive) |
| 128 | def | `test_TIME11_timeslot_reversed_raises` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-test_time11_timeslot_reversed_raises) |
| 135 | def | `test_TIME12_timeslot_naive_raises` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-test_time12_timeslot_naive_raises) |
| 142 | def | `test_TIME13_timeslot_duration` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-test_time13_timeslot_duration) |
| 157 | def | `test_TIME14_timeslot_overlap_parametrize` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-test_time14_timeslot_overlap_parametrize) |
| 160 | def | `test_TIME14_timeslot_overlap_parametrize.h` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-test_time14_timeslot_overlap_parametrize-h) |
| 179 | def | `test_TIME15_timeslot_grid_alignment` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-test_time15_timeslot_grid_alignment) |
| 186 | def | `test_TIME16_resolve_today` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-test_time16_resolve_today) |
| 194 | def | `test_TIME17_resolve_tomorrow` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-test_time17_resolve_tomorrow) |
| 202 | def | `test_TIME18_resolve_day_after_tomorrow` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-test_time18_resolve_day_after_tomorrow) |
| 210 | def | `test_TIME19_resolve_this_week` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-test_time19_resolve_this_week) |
| 220 | def | `test_TIME20_resolve_next_week` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-test_time20_resolve_next_week) |
| 229 | def | `test_TIME21_resolve_weekend` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-test_time21_resolve_weekend) |
| 238 | def | `test_TIME22_vague_date_triggers_clarification` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-test_time22_vague_date_triggers_clarification) |
| 246 | def | `test_TIME23_none_hint_gives_7_day_default` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-test_time23_none_hint_gives_7_day_default) |
| 255 | def | `test_TIME24_numeric_date_dd_mm` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-test_time24_numeric_date_dd_mm) |
| 262 | def | `test_TIME25_naive_reference_now_raises` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-test_time25_naive_reference_now_raises) |
| 269 | def | `test_TIME26_deadline_nonzero_duration_raises` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-test_time26_deadline_nonzero_duration_raises) |
| 281 | def | `test_TIME27_deadline_does_not_block_availability` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-test_time27_deadline_does_not_block_availability) |
| 294 | def | `test_TIME28_class_event_blocks_availability` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-test_time28_class_event_blocks_availability) |
| 306 | def | `test_TIME29_api_timestamps_in_vn_tz` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-test_time29_api_timestamps_in_vn_tz) |
| 322 | def | `test_TIME30_manual_event_non_grid_start_rejected` | [xem](reference/11-tests.md#tests-test_time_and_grid-py-test_time30_manual_event_non_grid_start_rejected) |

### `tests/test_user_data_db.py`

| Dòng | Loại | Tên | Mục |
|---|---|---|---|
| 17 | def | `db_file` | [xem](reference/11-tests.md#tests-test_user_data_db-py-db_file) |
| 21 | def | `test_UD01_creates_exactly_the_user_tables_and_the_log_tables` | [xem](reference/11-tests.md#tests-test_user_data_db-py-test_ud01_creates_exactly_the_user_tables_and_the_log_tables) |
| 26 | def | `test_UD02_user_tables_are_the_ones_describing_a_student` | [xem](reference/11-tests.md#tests-test_user_data_db-py-test_ud02_user_tables_are_the_ones_describing_a_student) |
| 31 | def | `test_UD03_running_twice_keeps_the_data_and_reset_deletes_it` | [xem](reference/11-tests.md#tests-test_user_data_db-py-test_ud03_running_twice_keeps_the_data_and_reset_deletes_it) |
| 43 | def | `test_UD04_foreign_keys_and_cascade_work_on_the_script_connection` | [xem](reference/11-tests.md#tests-test_user_data_db-py-test_ud04_foreign_keys_and_cascade_work_on_the_script_connection) |
| 56 | def | `test_UD05_the_real_backend_runs_on_the_file_register_login_and_data_are_stored` | [xem](reference/11-tests.md#tests-test_user_data_db-py-test_ud05_the_real_backend_runs_on_the_file_register_login_and_data_are_stored) |
| 77 | def | `test_UD06_password_is_stored_only_as_a_hash` | [xem](reference/11-tests.md#tests-test_user_data_db-py-test_ud06_password_is_stored_only_as_a_hash) |
| 89 | def | `test_UD07_the_database_file_can_never_be_committed` | [xem](reference/11-tests.md#tests-test_user_data_db-py-test_ud07_the_database_file_can_never_be_committed) |
| 105 | def | `_tables` | [xem](reference/11-tests.md#tests-test_user_data_db-py-_tables) |
| 109 | def | `test_UD08_the_committed_mysql_file_is_exactly_what_the_generator_makes_from_init_sql` | [xem](reference/11-tests.md#tests-test_user_data_db-py-test_ud08_the_committed_mysql_file_is_exactly_what_the_generator_makes_from_init_sql) |
| 113 | def | `test_UD09_schema_has_every_init_sql_table_is_rerunnable_and_parses_as_mysql` | [xem](reference/11-tests.md#tests-test_user_data_db-py-test_ud09_schema_has_every_init_sql_table_is_rerunnable_and_parses_as_mysql) |
| 122 | def | `test_UD10_schema_file_contains_no_data_and_no_secrets` | [xem](reference/11-tests.md#tests-test_user_data_db-py-test_ud10_schema_file_contains_no_data_and_no_secrets) |
| 128 | def | `test_UD11_statements_are_split_cleanly_for_execution` | [xem](reference/11-tests.md#tests-test_user_data_db-py-test_ud11_statements_are_split_cleanly_for_execution) |
| 134 | def | `test_UD12_mysql_helpers_refuse_a_sqlite_url_and_reset_is_not_offered_for_mysql` | [xem](reference/11-tests.md#tests-test_user_data_db-py-test_ud12_mysql_helpers_refuse_a_sqlite_url_and_reset_is_not_offered_for_mysql) |
| 141 | def | `test_UD13_unreachable_mysql_gives_a_clear_message_not_a_traceback` | [xem](reference/11-tests.md#tests-test_user_data_db-py-test_ud13_unreachable_mysql_gives_a_clear_message_not_a_traceback) |
| 149 | def | `test_UD14_on_a_real_mysql_the_script_creates_the_tables_and_can_run_twice` | [xem](reference/11-tests.md#tests-test_user_data_db-py-test_ud14_on_a_real_mysql_the_script_creates_the_tables_and_can_run_twice) |
