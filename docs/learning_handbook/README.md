# Sổ tay học tập: University Life Assistant

Dành cho fresher Data Engineering và full-stack.

## Mục lục
- [Lộ trình học và thuật ngữ](01-lo-trinh-hoc.md)
- [Deploy từng phần](02-deploy.md)
- [Bảng đối chiếu mọi file và định nghĩa](90-doi-chieu.md)
- Tham chiếu: [BE nền tảng](reference/01-be-nen-tang.md) · [routers](reference/02-be-routers.md) · [bảo mật, vận hành](reference/03-be-bao-mat-van-hanh.md) · [NLU, RAG, tìm kiếm](reference/04-be-ai-nlu-rag.md) · [lịch và nhập liệu](reference/05-be-lich-va-nhap-lieu.md) · [FE nền tảng](reference/06-fe-nen-tang.md) · [màn hình](reference/07-fe-man-hinh.md) · [modal, sidebar](reference/08-fe-modal-sidebar.md) · [Database, KB](reference/09-database-va-knowledge-base.md) · [build, CI, QA](reference/10-build-ci-qa.md) · [kiểm thử](reference/11-tests.md) · [tài liệu, dữ liệu](reference/12-tai-lieu-va-du-lieu.md)

## Độ tin cậy
- Mã sản phẩm và công cụ: ghi chú viết tay sau khi đọc mã (một số hàm UI dài chỉ đọc dạng dàn ý). Dòng "(tự động dò)" do `ast` sinh.
- Hàm trong file test: mục dựng tự động từ docstring, tên và `assert`.
- File nhị phân (PDF, DOCX, ảnh) chỉ được mô tả theo tên, không đọc nội dung.
- File chỉ có ở máy cục bộ (`.env`, `auth_session.json`, `chat_history_db.json`, `.device_key`, `docs/Guide_*.md`) không nằm trong bảng đối chiếu.
- Chưa chạy: Docker/MySQL (Docker daemon đang tắt), vLLM, APK, `.exe` (PyInstaller chưa cài), OAuth với provider thật, GUI Kivy bằng tay.
- Độ phủ được kiểm bởi `tools/verify.py` (không dùng chung mã với script dựng): mọi file, mọi định nghĩa, đủ trường, link và anchor.
- Kết quả test ngày 2026-12-03 trên máy này (SQLite, MySQL đang tắt): `sourceCode/BE/tests` 127 pass; `tests/` (không gồm 4 file FE) 951 pass, 2 skip vì cần MySQL, 1 fail do test chập chờn (mục 8), mất khoảng 42 phút; 4 file test FE 49 pass.
- Địa chỉ IP và email lấy từ mã test được che thành `<IP>`, `<email>`.

## Vấn đề phát hiện khi viết (chưa sửa mã)
1. `FE/search_screen.py` import `VN_TZ` từ `api_client`, tên này không tồn tại: đã chạy import và nhận `ImportError`. Nút lọc có khả năng lỗi (chưa bấm thử trên GUI).
2. `services/temporal.resolve_date_hint("29/2", 2028-03-01)` ném `ValueError` (đã chạy).
3. Backend chạy trên SQLite: `/assistant/understand` khi AI chết trả 500 vì `ai_error_logs.id` BigInteger không tự tăng (đã chạy). Dùng MySQL.
4. `buildozer.spec` đóng gói `*.json` (lộ file phiên nếu build từ thư mục đang dùng); comment đầu file bị lỗi mã hóa.
5. Tài liệu trỏ file không có: `requirements.txt` (BE_team_task_description), `Database/knowledgebase/requirements.txt` (crawler README), `docs/Guide_*` chỉ có cục bộ.
6. Tab `oauth_tab` trong `auth_screen.py` không thấy lời gọi mở.
7. `chat_screen.send_message` khóa thẻ cũ mà không refresh khối SUGGESTED ngay; `TasksQueueModal._on_schedule_ok` cũng không refresh (đọc mã, chưa thử trên GUI).
8. `tests/test_crypto.py::TestEncryptedVectorIndex::test_index_file_does_not_contain_plaintext` chập chờn: nó đòi chuỗi `120` không xuất hiện trong file mã hóa, nhưng bản mã base64 ngẫu nhiên đôi khi chứa đúng ba ký tự đó (lần fail: `...VFporU120lA4...`). Chạy lại riêng thì pass. Không phải lộ bản rõ.

## Sinh lại và kiểm
```powershell
.\.venv\Scripts\python.exe docs\learning_handbook\tools\build.py
```
```powershell
.\.venv\Scripts\python.exe docs\learning_handbook\tools\verify.py
```
