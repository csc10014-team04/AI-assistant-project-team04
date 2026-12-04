# Lộ trình học và thuật ngữ

[Về mục lục](README.md)

| Chặng | Học | Đọc trong repo | Đạt khi |
|---|---|---|---|
| 1 | Python 3.12 (type hint, dataclass, enum), Git, PowerShell, venv | `AGENTS.md`, `models.py` | giải thích được `TimeSlot.overlaps` |
| 2 | SQL, MySQL 8, index, FK, transaction, UTC | `init.sql`, `database.py` | viết được truy vấn sự kiện theo cửa sổ, lọc `owner_id` và `deleted_at` |
| 3 | HTTP, REST, FastAPI, Pydantic, SQLAlchemy 2 | `main.py`, `routers/` | thêm được một endpoint kèm test |
| 4 | Bảo mật: bcrypt, JWT, IDOR, secret, OAuth | `services/security.py`, `routers/auth.py` | nói được vì sao cần `jti` và `generation` |
| 5 | Thuật toán: interval merge, sweep line, greedy | `search_engine.find_free_slots`, `validator.py`, `proposals.split_task` | tự cài lại tìm giờ trống |
| 6 | DE: ETL, quarantine dòng lỗi, idempotent load, lineage, data quality | `parser.py`, `ingestion.py`, `knowledgebase/crawler/`, `QA  docs/kb_quality.py` | chạy lại pipeline không tạo bản trùng |
| 7 | AI: prompt, schema validation, RAG, embedding, fallback, đánh giá | `nlu.py`, `rag.py`, `tools/eval_nlu.py` | giải thích các guard trong `_finalize` |
| 8 | Frontend Kivy: widget, callback async, UI thread | `FE/api_client.py`, `chat_screen.py` | thêm một lời gọi API và hiện kết quả |
| 9 | Vận hành: Docker Compose, log, test, CI | `docker-compose.yml`, `tests/`, workflow | deploy theo [hướng dẫn](02-deploy.md) |

## Thuật ngữ
| Thuật ngữ | Nghĩa trong dự án |
|---|---|
| ORM | Ánh xạ lớp Python với bảng (SQLAlchemy) |
| Migration | Thay đổi schema trên database đã có dữ liệu |
| Idempotent | Chạy lại không gây thay đổi thêm |
| Soft delete | Đánh dấu `deleted_at` thay vì xóa |
| IDOR | Truy cập dữ liệu người khác bằng cách đổi id; chặn bằng `owner_id` |
| JWT, jti | Token có chữ ký; mã định danh để thu hồi |
| Proposal | Đề xuất lịch chờ người dùng duyệt |
| NLU | Rút ý định và thực thể từ câu nói |
| RAG | Truy hồi đoạn liên quan rồi đưa vào prompt |
| Embedding | Vector biểu diễn văn bản (ở đây là feature hashing) |
| Fallback | Đường dự phòng khi AI lỗi: luật và chọn giờ tay |
| vLLM, AWQ | Server suy luận LLM; lượng tử hóa 4 bit |
| ETL, lineage | Trích, biến đổi, nạp; truy vết nguồn dữ liệu |
| SLO, p95 | Mục tiêu chất lượng; phân vị 95 của độ trễ |
| CGNAT | Dải `100.64.0.0/10` mà Tailscale dùng |
