# Deploy từng phần (PowerShell)

[Về mục lục](README.md)

Trạng thái: bước 4 (uvicorn) đã thử trên SQLite nháp; `docker compose config -q` đạt. Các bước còn lại viết theo mã và README, **chưa chạy thử**. Chạy lệnh từ gốc repo.

## 0. Chuẩn bị
```powershell
py -3.12 -m venv .venv
```
```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-fullStack.txt
```
Cần Docker Desktop; vLLM cần GPU NVIDIA; OCR cần Tesseract kèm `vie`.

## 1. MySQL
```powershell
Copy-Item sourceCode\Database\assistant_deploy\.env.example sourceCode\Database\assistant_deploy\.env
```
Điền mật khẩu và hai secret (>= 32 ký tự, khác nhau); không commit `.env`.
```powershell
python -c "import secrets; print(secrets.token_urlsafe(48))"
```
```powershell
docker compose -f sourceCode\Database\assistant_deploy\docker-compose.yml up -d db
```
Kiểm:
```powershell
.\.venv\Scripts\python.exe sourceCode\Database\user_data\create_user_db.py --check
```
Lỗi: `Access denied` do volume cũ giữ mật khẩu cũ (`docker compose down -v` **xóa toàn bộ dữ liệu**, sao lưu trước); cổng là 3307; ngay sau `up` MySQL cần thời gian khởi tạo.

## 2. Schema và migration
`init.sql` chỉ chạy khi volume trống. Database cũ: backend tự tạo bảng thiếu và thêm `study_program` lúc khởi động. Làm tay:
```powershell
.\.venv\Scripts\python.exe sourceCode\Database\user_data\create_user_db.py
```
Script này không thêm cột; cột dùng `migrations\001_add_study_program.sql` (một lần). Áp file SQL (không dùng `<` trong PowerShell):
```powershell
docker cp sourceCode\Database\knowledgebase\search_engine_schema.sql schedule_db:/tmp/kb.sql
```
```powershell
docker exec -it schedule_db sh -c 'mysql --default-character-set=utf8mb4 -u"$MYSQL_USER" -p"$MYSQL_PASSWORD" university_assistant < /tmp/kb.sql'
```
Kiểm: `SHOW TABLES` có 14 bảng người dùng và 8 bảng `kb_*`.

## 3. Knowledge base
Dữ liệu đã có trong `database\UniInfo`; crawl lại là tùy chọn.
```powershell
.\.venv\Scripts\python.exe sourceCode\Database\knowledgebase\crawler\kb_crawler.py --site fit --max-pages 5
```
```powershell
.\.venv\Scripts\python.exe sourceCode\Database\knowledgebase\crawler\kb_extract.py
```
```powershell
.\.venv\Scripts\python.exe sourceCode\Database\knowledgebase\crawler\kb_load.py --dry-run
```
Xem JSON rồi mới chạy lại với `--approve` (chỉ dòng APPROVED hiện cho người dùng). Index vector:
```powershell
.\.venv\Scripts\python.exe sourceCode\Database\knowledgebase\crawler\load_into_backend_kb.py --rebuild
```
Phải cùng `DATA_ENCRYPTION_KEY` và `RAG_DATA_DIR` với server; `--rebuild` xóa cả tài liệu đã upload.

## 4. Backend bằng uvicorn
```powershell
Set-Location sourceCode\BE
```
```powershell
..\..\.venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 8080
```
Kiểm: `curl.exe http://127.0.0.1:8080/health` và `/health/db`; mở `/docs`. Cho máy khác truy cập mới dùng `--host 0.0.0.0` (khi đó đặt `APP_ENV=production`). Đặt `VLLM_ENDPOINT` tường minh.

## 5. vLLM
```powershell
docker compose -f sourceCode\Database\assistant_deploy\docker-compose.yml up -d llama_engine
```
Cần `HF_TOKEN` có quyền model Llama. Kiểm `curl.exe http://127.0.0.1:8000/v1/models`. Lỗi: xem `docker logs local_llama_inference` (token, GPU trong Docker, thiếu VRAM; có thể giảm `--gpu-memory-utilization`). Đo: `python tools\eval_nlu.py` trong `sourceCode\BE`.

## 6. Backend bằng Docker
Dừng uvicorn ở 8080 trước.
```powershell
docker compose -f sourceCode\Database\assistant_deploy\docker-compose.yml up -d --build backend
```
Dev cục bộ thêm `-f sourceCode\Database\assistant_deploy\docker-compose.dev.yml`. Kiểm `/health/db`, `docker logs schedule_backend` (dòng `ACADEMIC KB BOOTSTRAP`). Lỗi `must be set to a non-default secret`: thiếu secret. Cổng 8080 mở trên mọi interface. Muốn không kéo model: thêm `--no-deps` khi `db` đã chạy.

## 7. App Kivy
```powershell
$env:ASSISTANT_API_URL = "http://127.0.0.1:8080"
```
```powershell
.\.venv\Scripts\python.exe sourceCode\FE\main.py
```
Đạt: đăng ký, import `database\user_data\samples\timetable_sample.csv`, thấy sự kiện trên lịch, chat tạo được đề xuất hoặc picker.

## 8. Đóng gói
Luôn build từ **bản clone sạch** để không gói file phiên.
- Windows `.exe` (**chưa thử, PyInstaller chưa cài**): cài `pyinstaller`; cần khai báo hook SDL2/GLEW/ANGLE của Kivy, dữ liệu KivyMD và `assets`; kiểm trên máy sạch. Lưu ý app ghi file cạnh mã nguồn, trong bản đóng gói cần đặt `FE_SESSION_FILE`, `FE_DEVICE_KEY_FILE`.
- APK (**chưa thử trên máy thật**): trên Linux/WSL2, trong `sourceCode/FE` chạy `buildozer android debug`, hoặc chạy workflow `Build Android APK (FE)`. Điện thoại: đặt địa chỉ server bằng nút bánh răng. Debug bằng `adb logcat`. Thử quyền thông báo, nhắc khi đóng app, chọn file.

## 9. OAuth (chưa chạy với provider thật)
Đăng ký redirect URI `http://127.0.0.1:8765/oauth/callback` (dùng 127.0.0.1, không phải localhost); đặt `GOOGLE_CLIENT_ID/SECRET`, `GITHUB_CLIENT_ID/SECRET` trong `.env`; khởi động lại backend. Đạt: `/api/v1/auth/oauth/google/start?redirect_uri=...` trả `authorize_url`. Lỗi: 503 thiếu biến; `redirect_uri_mismatch`; Google cần thêm Test user.

## 10. Mạng LAN / Tailscale
Máy host: đặt `DB_BIND`, `LLM_BIND` chỉ khi máy khác cần; giới hạn firewall; ưu tiên chỉ mở 8080. Client dùng `http://<HOST_IP>:8080`. Backend chỉ gọi LLM ở địa chỉ riêng tư; Tailscale (CGNAT) được chấp nhận, VPN khác khai trong `LLM_ALLOWED_HOSTS`. Kiểm:
```powershell
Test-NetConnection <HOST_IP> -Port 8080
```
HTTP không mã hóa: không phơi ra Internet; muốn công khai phải có HTTPS.

## Kiểm thử
Trên máy viết tài liệu, riêng bộ `tests/` chạy trên SQLite mất khoảng 42 phút; đặt thời gian chờ đủ dài. Một test mã hóa có thể fail ngẫu nhiên (xem [mục lục](README.md), vấn đề 8).

```powershell
.\"QA  docs"\run_qa.ps1
```
