# Hướng dẫn chạy bản PC (.exe) kết nối Backend local -> LLM Server

## 1. Cấu hình đường dẫn LLM Server trong Backend
Mở file `sourceCode/Database/assistant_deploy/.env` (copy từ `.env.example` nếu chưa có) và cấu hình:

```env
# Trỏ tới máy chủ LLM (Tailscale / LAN / localhost)
VLLM_ENDPOINT=http://100.75.23.71:8000/v1/chat/completions

# Nếu dùng IP ngoài dải LAN/Tailscale (vd Radmin/Hamachi), khai báo thêm:
# LLM_ALLOWED_HOSTS=26.211.52.63
```

> **Lưu ý:** Giữ `--workers 1` cho `uvicorn` (đã cấu hình sẵn trong `sourceCode/BE/Dockerfile`) để hàng đợi FIFO AI và rate-limiter hoạt động đúng.

## 2. Khởi chạy 1-click trên Windows
Chạy file [launch_local_pc.bat](launch_local_pc.bat) để tự động:
1. Bật MySQL + Backend local tại `http://127.0.0.1:8080`.
2. Mở `dist\UniversityLifeAssistant.exe` (tự lưu dữ liệu người dùng tại `%LOCALAPPDATA%\UniversityLifeAssistant`).
