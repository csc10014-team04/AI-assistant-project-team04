# Đặc tả Kỹ thuật Tính năng: Tìm kiếm Thông tin (Information Searching)

> **Bảng dẫn đọc nhanh theo PIC (dựa trên [`BE_team_task_description.md`](BE_team_task_description.md)):**
> * **`[PIC: Khôi]`:** Toàn bộ nghiệp vụ Tìm kiếm lịch cá nhân (SQL + Vector 2 tầng, không LLM) và Hỏi đáp Tri thức Học vụ (Academic KB 6-step RAG) tại [routers/search.py](routers/search.py) (Mục 1), [services/search_engine.py](services/search_engine.py) (Mục 1-2), [services/rag.py](services/rag.py), [services/kb_models.py](services/kb_models.py).
> * **`[PIC: Lâm]`:** Chỉ phần tìm khoảng trống `POST /api/v1/search/free-slots` và hàm `find_free_slots` / `find_user_free_slots` tại [routers/search.py](routers/search.py) (Mục 2) và [services/search_engine.py](services/search_engine.py) (Mục 3).

## 0. Kịch bản Trình bày Luồng Xử lý (Từ Input đến Output - Dành cho Thuyết trình) `[PIC: Khôi]` *(riêng `/free-slots` là `[PIC: Lâm]`)*

Phần này trình bày liền mạch từng kịch bản tiêu biểu của tính năng Tìm kiếm Thông tin từ đầu vào của người dùng tới kết quả cuối cùng, tập trung vào cách hệ thống lựa chọn kỹ thuật xử lý phù hợp cho từng nhu cầu.

### Kịch bản 1 - Tra cứu Lịch trình Cá nhân (Tìm kiếm Lai SQL kết hợp Vector 2 tầng, không gọi LLM)

Khi sinh viên chọn chế độ Tra cứu lịch cá nhân trên thanh tìm kiếm và gõ một câu truy vấn tự nhiên bằng tiếng Việt hoặc tiếng Anh (ví dụ: tìm lịch thi môn toán tuần sau hoặc tìm nhanh môn viết tắt "xstk"), hệ thống kiểm tra nhanh để chắc chắn đây không phải lệnh yêu cầu xếp lịch mới rồi chuyển sang Bộ tối ưu truy vấn tất định. Tại đây, câu chữ được chuẩn hóa teencode và khôi phục dấu tiếng Việt, bung các từ viết tắt môn học phổ biến (như "xstk" thành "xác suất thống kê"), rồi dùng các quy tắc ranh giới từ chính xác để tách các bộ lọc cứng gồm khoảng ngày dương lịch theo múi giờ `+07:00`, buổi trong ngày, loại sự kiện được tự động nhận diện từ câu chữ (`EXAM` - lịch thi và `DEADLINE` - hạn nộp; các loại khác như `CLASS` lọc qua tham số `kind` tường minh) và mã phòng. Việc quy đổi ngày ở chế độ tìm kiếm ưu tiên giữ nguyên mốc lịch sử trong năm hiện tại để sinh viên tra cứu lại lịch cũ không bị nhảy nhầm sang năm sau.

Sau bước tách lọc, hệ thống chạy Truy vấn SQL chỉ đọc trên MySQL, lọc cứng theo đúng mã chủ sở hữu đang đăng nhập, loại bỏ các mục đã xóa mềm và áp dụng các điều kiện thời gian, loại sự kiện, phòng học vừa tách được. Trên tập sự kiện ứng viên thu về, hệ thống tiếp tục xếp hạng bằng Tìm kiếm Vector 2 tầng chạy hoàn toàn ngoại tuyến mà không gọi tới mô hình ngôn ngữ lớn (LLM). Ở Tầng 1 cốt lõi, mỗi từ khóa và tên sự kiện được mở rộng bằng từ điển cụm khái niệm 9 nhóm môn học rồi nhúng bằng hàm băm đặc trưng thành vector 512 chiều chuẩn hóa, kết hợp với điểm khớp từ vựng để tìm trúng cả môn viết tắt lẫn chủ đề rộng (như gõ "toán" vẫn tìm ra "Xác suất thống kê" và "Vi tích phân 2"). Chỉ khi Tầng 1 không tìm được kết quả phù hợp và hệ thống bật mô hình dự phòng, Tầng 2 mới nạp mô hình nhúng đa ngữ chạy trên CPU để bắt thêm các từ đồng nghĩa lạ ngoài từ điển. Cuối cùng, bộ hậu kiểm rà soát lại biên thời gian, chuyển toàn bộ mốc giờ sang chuẩn `+07:00` và trả về danh sách thẻ sự kiện chính xác tuyệt đối, bảo đảm 0% bịa đặt.

### Kịch bản 2 - Hỏi đáp Tri thức Học vụ (Quy trình Hybrid RAG 6 bước: SQL Tri thức + Kho Vector Cục bộ + LLM)

Khi sinh viên chuyển sang chế độ Hỏi đáp Học vụ và đặt câu hỏi về quy chế đào tạo, điều kiện tốt nghiệp, tín chỉ, học phần hay thông tin giảng viên, hệ thống đưa câu hỏi qua bước làm sạch chuỗi (NFC, bỏ ký tự điều khiển, giới hạn độ dài), chuẩn hóa ngôn ngữ, ghép nối mã môn bị tách khoảng trắng (như `csc 10008` thành `CSC10008`) và bung cả từ viết tắt môn học lẫn thuật ngữ học vụ song ngữ mở rộng (`dkhp`, `ctda`, `tcta`, `clc`, `kltn`, `drl`, `ctdt`). Nhờ bộ phân loại ngôn ngữ phân biệt chính xác tiếng Việt có dấu/không dấu và từ đồng dạng với tiếng Anh (`_is_english_academic_query`), các câu hỏi tiếng Việt đi thẳng vào bước truy xuất mà không gọi LLM dịch trung gian; riêng khi phát hiện câu hỏi tiếng Anh, hệ thống gọi ngắn `vLLM` (tối đa 4 giây, giới hạn kết nối TCP `2.5s`) để trích từ khóa tiếng Việt bổ sung nhằm khớp chính xác dữ liệu gốc tiếng Việt, và nếu bước dịch này lỗi hoặc quá hạn thì rơi an toàn về từ điển song ngữ tĩnh sẵn có. Để trả lời vừa chính xác các thông tin có cấu trúc vừa bám sát văn bản quy chế dài, hệ thống kết hợp Truy xuất Lai trên cơ sở dữ liệu tri thức được tự động nạp sẵn khi khởi động máy chủ BE (146 trang tài liệu chuẩn từ `database/UniInfo` được chia đoạn theo ranh giới câu và gắn 100% URL `https://...` công khai): một nhánh truy vấn các bảng dữ liệu học vụ có cấu trúc trên MySQL (`kb_*`) sử dụng khớp từ nguyên vẹn và ranh giới cụm từ (tránh khớp chuỗi con giả như `"ba"` khớp `"bac"` hay chuỗi dính chữ, đồng thời chấm ưu tiên giảng viên giữ chức vụ tại khoa/bộ môn được hỏi), nhánh còn lại nhúng câu hỏi thành vector 512 chiều để quét kho chỉ mục văn bản học vụ cục bộ trên máy chủ (`MIN_SCORE = 0.22`). Riêng với truy vấn tra cứu thực thể ngắn trực tiếp (`_is_direct_entity_lookup`, như tên giảng viên hoặc mã môn), hệ thống lọc nhiễu chéo và giữ lớp bảo vệ chống từ chối sai để trả thẳng bản ghi `kb_*` đã xác thực nếu mô hình ngập ngừng; với câu hỏi quy chế, chức vụ hoặc chủ đề rộng, hệ thống giữ nguyên ngữ cảnh đa bảng để không loại nhầm ứng viên. Các kết quả từ hai nguồn được đan xen có chọn lọc và khử trùng lặp để lấy đúng `top-k` đoạn ngữ cảnh chất lượng nhất.

Tiếp đó ở bước đóng gói ngữ cảnh, hệ thống ghép các đoạn trích dẫn thu được vào một System Prompt khóa cứng phạm vi Trường Đại học Khoa học Tự nhiên, ĐHQG-HCM (`HCMUS`) và siết chặt yêu cầu trung thực nguồn (giới hạn tối đa 2400 ký tự để nằm gọn trong cửa sổ ngữ cảnh của mô hình; bắt buộc ghi rõ khoa hoặc chương trình đi kèm mọi con số về học phí, tín chỉ, chỉ tiêu, cấm bịa tên trường khác) rồi đưa qua hàng đợi tuần tự FIFO tới mô hình `Llama 3.1` trên `vLLM` (giới hạn kết nối TCP `3.0s`, hạn chờ tổng hợp tối đa 8 giây theo mặc định). Mô hình lúc này giống như thí sinh làm bài thi mở sách: chỉ diễn đạt câu trả lời ngắn gọn **bằng tiếng Việt** dựa đúng trên những trích đoạn gốc được đưa vào (không dịch ngược câu trả lời hành chính sang tiếng Anh để bảo toàn tính chính xác pháp lý của quy chế và chức danh; nếu câu hỏi ban đầu là tiếng Anh, hệ thống tự động đính kèm một ghi chú tiếng Anh ở đầu câu trả lời). Kết quả trả về giao diện gồm câu trả lời súc tích ở khung trên đi kèm các thẻ nguồn trích dẫn công khai (`https://...` bấm mở trực tiếp trên trình duyệt) ở bên dưới để sinh viên tự kiểm chứng; bộ phát hiện từ chối (`_is_academic_rag_refusal`) phân biệt từ chối toàn phần (ẩn toàn bộ trích dẫn nhiễu) với trả lời bán phần có dẫn chứng thực chất.

### Kịch bản 3 - Các Cơ chế An toàn: Chặn Bịa đặt, Dự phòng AI Bận và Điều hướng Chéo

Tính năng Tìm kiếm được bảo vệ bởi bốn cơ chế an toàn xuyên suốt. Thứ nhất, nếu bước truy xuất tri thức học vụ không tìm được đoạn văn bản hoặc bản ghi có cấu trúc nào vượt ngưỡng tin cậy `0.22`, hệ thống dừng ngay trước khi chạm tới LLM và thông báo chưa tìm thấy dữ liệu phù hợp trong cơ sở tri thức học vụ, giúp triệt tiêu nguy cơ AI tự suy diễn quy định từ trí nhớ huấn luyện. Thứ hai, nếu quá trình gọi `vLLM` gặp sự cố quá hạn hoặc mất kết nối, hệ thống ghi log lỗi và chuyển sang chế độ dự phòng không trùng lặp: khung trên chỉ hiển thị thông báo trạng thái ngắn gọn rằng AI đang bận (kèm ghi chú tiếng Việt nếu câu hỏi gốc bằng tiếng Anh), còn toàn bộ trích đoạn văn bản gốc chia trọn câu kèm liên kết URL `https://...` công khai (tuyệt đối không lộ tên file `.md` nội bộ hay tên bảng CSDL) được trình bày duy nhất một lần dưới dạng các thẻ nguồn bên dưới để sinh viên tra cứu và tự kiểm chứng. Thứ ba, nếu người dùng vô tình gõ câu lệnh mang tính chất đặt lịch hoặc đổi lịch vào thanh Tìm kiếm, bộ nhận diện lệnh đầu vào sẽ chặn ngay, giữ sạch không gian chỉ đọc và hiện nút điều hướng một chạm dẫn thẳng sang tab Trợ lý AI. Thứ tư, nếu người dùng gõ câu hỏi về lịch học hoặc khung giờ rảnh cá nhân (`_is_personal_schedule_query`, ví dụ *"ngày mai tôi học môn gì"*) trong khi đang chọn chế độ `Academic Q&A`, hệ thống chặn sớm trước khi truy xuất và nhắc người dùng chuyển sang chế độ `My Schedule` mà không gọi LLM lãng phí.

---

## 1. Tóm tắt Kiến trúc Luồng Chạy (Dành cho Nhóm Phát triển) `[PIC: Khôi]` *(riêng `/free-slots` là `[PIC: Lâm]`)*

Tính năng Tìm kiếm Thông tin hoạt động hoàn toàn ở chế độ **chỉ đọc (Read-only)**, tách rời khỏi khung hội thoại xếp lịch. Ngay tại giao diện tìm kiếm (Bước 0), người dùng chủ động chọn 1 trong 2 chế độ để định tuyến thẳng đến quy trình xử lý chuyên biệt, không tốn chi phí gọi AI phân loại ý định:

```text
[INPUT TỪ NGƯỜI DÙNG]
Sinh viên chọn chế độ trên thanh Search (Step 0) + Nhập câu truy vấn tự nhiên + JWT Bearer Token
   |
   +---> [CHỐT CHẶN ĐIỀU HƯỚNG CHÉO]: Nếu phát hiện câu lệnh đặt/xếp lịch ("xếp cho mình 2 tiếng...")
   |        +--> Dừng tìm kiếm, trả thông báo nhắc bấm nút "AI Assistant" (redirect_target = "chat_home").
   |
   +---> [HƯỚNG 1: TRA CỨU LỊCH TRÌNH CÁ NHÂN] (GET /api/v1/search/events)
   |        |
   |        +--> Bước 1 (Query Optimizer - Tất định): Chuẩn hóa tiếng Việt không dấu/teencode,
   |        |    bung từ viết tắt môn học, quy đổi ngày tương đối (\b word-boundary, prefer_future=False) sang +07:00.
   |        +--> Bước 2 (SQL Exact Filter - MySQL 8.0): Lọc cứng theo owner_id,
   |        |    deleted_at IS NULL, khoảng thời gian (đến 23:59:59), loại sự kiện (kind) và phòng học.
   |        +--> Bước 3 (Cascaded 2-Tier Vector Search - Dừng tại Top-K, KHÔNG gọi LLM):
   |        |    - Tầng 1 (Core < 2ms): Nhúng vector 512 chiều kết hợp cụm khái niệm môn học
   |        |      (SEMANTIC_CONCEPT_CLUSTERS) + khớp từ vựng (threshold 0.25) tìm tên chính xác lẫn chủ đề rộng.
   |        |    - Tầng 2 (Neural Fallback - Opt-in): Chỉ kích hoạt mô hình đa ngữ chạy CPU khi Tầng 1
   |        |      trả về ít hơn N kết quả (threshold 0.42).
   |        +--> Bước 4 (Result Verifier): Hậu kiểm biên thời gian/loại sự kiện/phòng, chuẩn hóa +07:00.
   |        +--> [OUTPUT HƯỚNG 1]: Danh sách thẻ sự kiện khớp nhất (ISO 8601 +07:00, 0% bịa đặt).
   |
   +---> [HƯỚNG 2: HỎI ĐÁP TRI THỨC HỌC VỤ] (POST /api/v1/search/academic/ask)
            |
            +--> Chốt chặn lịch cá nhân (_is_personal_schedule_query):
            |    Nếu hỏi lịch học/rảnh cá nhân ("ngày mai tôi học môn gì"): dừng ngay, nhắc chuyển sang 'My Schedule' (0 LLM).
            +--> Bước 1 (Language Gate & Conditional EN->VN Keyword Translation):
            |    Ghép mã môn tách chữ-số, bung _KB_ABBREVIATIONS (dkhp, ctda, tcta, clc, kltn, drl, ctdt...).
            |    Nếu là tiếng Việt (có/không dấu, tránh từ đồng dạng): 0 gọi LLM dịch.
            |    Nếu là tiếng Anh: gọi vLLM dịch từ khóa (<= 4s, connect <= 2.5s); lỗi rơi về từ điển _KB_ABBREVIATIONS.
            +--> Bước 2-3 (Hybrid Retrieval & Direct-Entity Guard - Auto-seeded kb_* + Kho Vector Cục bộ):
            |    Khớp từ nguyên vẹn (_token_set) & ranh giới cụm từ (_contains_whole_phrase) trên kb_* + ưu tiên chức vụ+đơn vị (0.96);
            |    đan xen kho vector (MIN_SCORE = 0.22); chỉ lọc chặt khi là tra cứu thực thể trực tiếp (_is_direct_entity_lookup).
            |    (Nếu không có hit nào đạt ngưỡng -> dừng ngay, báo chưa có tài liệu, không gọi LLM).
            +--> Bước 4-6 (RAG Generation & Deduplicated Fallback - FIFO + Llama 3.1, connect <= 3s, timeout 8s):
            |    Đóng gói ngữ cảnh (<= 2400 ký tự) vào System Prompt khóa nguồn HCMUS (gắn khoa/chương trình cho mọi con số);
            |    _is_academic_rag_refusal phân biệt từ chối toàn phần (ẩn citations) với trả lời bán phần có căn cứ;
            |    nếu thực thể ngắn bị từ chối nhầm -> trả bản ghi kb_* trực tiếp; AI bận -> chỉ trả trạng thái + thẻ nguồn bên dưới.
            +--> [OUTPUT HƯỚNG 2]: Câu trả lời/trạng thái ngắn gọn (+ ghi chú nếu hỏi tiếng Anh) + Các thẻ trích dẫn URL công khai.
```

---

## 2. Sơ đồ Kiến trúc Luồng Xử lý (Pipeline Flow Diagram) & Kịch bản Luồng chạy `[PIC: Khôi]`

![Information Searching Pipeline Flow Diagram](./assets/schedule_query.svg)

*(Nguồn PlantUML có thể chỉnh sửa: [assets/schedule_query.puml](assets/schedule_query.puml))*

### Mô tả chi tiết các luồng kịch bản trên sơ đồ (theo số thứ tự mũi tên):

1. **Bước `1` (Thao tác đầu vào tại UI Search Tab):** Sinh viên mở tab **Tìm kiếm** (`search_home`), chọn chế độ ở Bước 0 (**My Schedule / Tra cứu lịch cá nhân** hoặc **Academic Q&A / Hỏi đáp học vụ**) và nhập câu truy vấn vào thanh tìm kiếm.
2. **Nhánh `[2x: Misrouted Scheduling Command]` (Điều hướng chéo khi gõ nhầm câu lệnh xếp lịch vào ô Search):**
   * Nếu sinh viên gõ câu yêu cầu hành động xếp lịch (ví dụ: *"xếp cho mình 2 tiếng ôn thi chiều mai"* hoặc *"schedule a 1 hour meeting"*) vào thanh Search, hàm `is_scheduling_command` bắt được mẫu câu ngay tại đầu vào và trả về `redirect_target = "chat_home"`, `redirect_button_label = "AI Assistant"` kèm lời nhắc chuyển sang tab **AI Assistant**.
3. **Luồng Hướng 1 - Tra cứu Lịch trình Cá nhân (Mũi tên `2a -> 3a -> 4a -> 5a -> 6a -> 7a -> 8a -> 9`):**
   * **`[2a: Schedule mode]`:** Giao diện gửi `GET /api/v1/search/events?q=...` kèm JWT Token vào `Backend API`.
   * **`3a -> 4a` (Step 1 - Query Optimizer):** Hàm `optimize_search_query` chuẩn hóa teencode/không dấu, bung từ viết tắt học phần (`"xstk"` -> `"xác suất thống kê"`), tách bộ lọc cấu trúc (`window_start`, `window_end` có `23:59:59`, `kind`, `room_hint` từ regex ngày có ranh giới `\b` và `prefer_future=False`) cùng từ khóa chủ đề `keywords`.
   * **`5a -> 6a` (Step 2 - SQL Read-Only Filter):** Hàm `execute_local_search` truy vấn bảng `events` và `courses` trong MySQL với điều kiện bắt buộc `owner_id == current_user.id` và `deleted_at IS NULL`.
   * **`[6a-1: Tier 1 Core Vector]` & `[6a-2: Tier 2 Neural Fallback]`:**
     * *Tầng 1 (Core):* Chấm điểm lai giữa độ khớp từ vựng (`lex_score`) và độ tương đồng vector khái niệm (`vec_score >= 0.25` dựa trên `SEMANTIC_CONCEPT_CLUSTERS` + `rag.embed`).
     * *Tầng 2 (Fallback - Opt-in):* Chỉ khi Tầng 1 trả về ít hơn `MIN_TIER1_RESULTS` (`< 1` kết quả) và cờ `ENABLE_NEURAL_SEARCH_FALLBACK=1` được bật, hệ thống mới gọi mô hình embedding đa ngữ chạy CPU (`_compute_neural_fallback_scores`, ngưỡng `0.42`) để quét lại ứng viên.
   * **`7a -> 8a -> 9` (Step 3 - Result Verifier):** Hàm `verify_and_format_search_results` kiểm tra chéo biên thời gian, đổi múi giờ từ UTC sang `+07:00` và trả danh sách thẻ sự kiện về giao diện (tuyệt đối không gọi LLM).
4. **Luồng Hướng 2 - Hỏi đáp Tri thức Học vụ (Mũi tên `2b -> 3b -> 4b-1 / 4b-2 -> 5b -> 6b -> 7b-1 / 7b-2 -> 8b-1 / 8b-2 -> 9`):**
   * **`[2b: Academic mode]`:** Giao diện gửi `POST /api/v1/search/academic/ask` vào `Backend API`. Trước khi vào Bước 1, chốt chặn `_is_personal_schedule_query` phát hiện câu hỏi lịch học/rảnh cá nhân bị gõ nhầm chế độ và nhắc chuyển về `My Schedule` mà không gọi RAG/LLM.
   * **`3b -> 4b-1 / 4b-2` (Step 1 - Language Gate & Conditional EN->VN Translation):** Câu hỏi sau khi làm sạch chuỗi và chuẩn hóa được phân loại ngôn ngữ (`_is_english_academic_query`): tiếng Việt (có/không dấu) đi thẳng không gọi LLM (`4b-1`); tiếng Anh gọi ngắn `vLLM` dịch từ khóa tiếng Việt (`<= 4s`, `connect <= 2.5s`) và rơi về từ điển tĩnh `_KB_ABBREVIATIONS` nếu lỗi/quá hạn (`[4b-2]`).
   * **`5b -> 6b` (Step 2-3 - Hybrid Retriever):** Quét song song 7 bảng SQL có cấu trúc `kb_*` (`KbSource`, `KbFaculty`, `KbDepartment`, `KbLecturer`, `KbProgram`, `KbCourse`, `KbAchievement`) và kho chỉ mục vector cục bộ `Academic Knowledge Base` (`data/rag/academic_kb`, 146 trang tự nạp khi khởi động BE, chia đoạn theo ranh giới câu và gắn URL `https://...` công khai), lấy đan xen tối đa `top_k` đoạn/bản ghi phù hợp nhất (ngưỡng vector `MIN_SCORE = 0.22`). Riêng khi là tra cứu thực thể trực tiếp (`_is_direct_entity_lookup`), lọc nhiễu chéo quanh `direct_entity_hits` (`>= 0.90`).
   * **`[7b-2: no hits / score < 0.22]` (Nhánh dừng sớm chống bịa đặt):** Nếu không có bản ghi `kb_*` hay đoạn văn bản vector nào đạt ngưỡng `0.22`, hệ thống dừng ngay tại Bước 3, không gọi LLM và trả thông báo chưa tìm thấy thông tin trong cơ sở tri thức học vụ.
   * **`[7b-1: hits found]` -> `[8b-1: normal]` (Step 4-6 - RAG Generation):** Đóng gói tối đa `MAX_RAG_CONTEXT_CHARS (2400)` ký tự vào prompt, đẩy qua hàng đợi tuần tự FIFO `broker` tới `Llama 3.1` trên `vLLM` (`connect <= 3.0s`, timeout mặc định `8.0s`) để sinh câu trả lời tiếng Việt (+ `ENGLISH_QUERY_VN_OUTPUT_NOTE` nếu câu hỏi gốc tiếng Anh) kèm `citations` công khai. Hàm `_is_academic_rag_refusal` phân biệt từ chối toàn phần (ẩn `citations`) với câu trả lời bán phần có dẫn chứng thực chất, đồng thời kích hoạt chốt chặn chống từ chối sai (`is_refusal and is_direct_lookup`) để trả thẳng bản ghi `direct_entity_hits` nếu mô hình ngập ngừng.
   * **`[8b-2: AI timeout / connect error]` (Nhánh Fallback khử trùng lặp):** Nếu `vLLM` quá hạn hoặc mất kết nối, hệ thống ghi `AiErrorLog`, bật `fallback_mode = True`, chỉ trả thông báo trạng thái ngắn gọn trong `answer` (+ `ENGLISH_QUERY_VN_OUTPUT_NOTE` nếu hỏi tiếng Anh) để FE hiển thị các thẻ trích đoạn gốc kèm liên kết `https://...` bấm mở trực tiếp một lần duy nhất bên dưới.
   * **`9` (UI Render):** `SearchScreen` hiển thị danh sách sự kiện Lịch cá nhân hoặc khung kết quả Học vụ kèm các thẻ nguồn trích dẫn công khai.

---

## 3. Hướng 1: Tra cứu Lịch trình Cá nhân (Hybrid SQL + Cascaded 2-Tier Vector Search) `[PIC: Khôi]` *(phần `/free-slots` & `find_user_free_slots` là `[PIC: Lâm]`)*

### 3.1. Công nghệ & Module áp dụng
* **Bộ tối ưu hóa truy vấn tất định (`Query Optimizer`):** Làm sạch chuỗi đầu vào [`sanitize_prompt`](services/privacy.py), chuẩn hóa tiếng Việt không dấu/teencode [`normalize_text`](services/normalizer.py#L102-L131), từ điển viết tắt môn học `COURSE_ABBREVIATIONS` ([`services/search_engine.py`](services/search_engine.py#L71-L107)) và bộ quy đổi ngày tương đối [`resolve_date_hint`](services/temporal.py#L37-L209).
* **Truy vấn quan hệ chính xác:** SQLAlchemy 2.0 đồng bộ (`pymysql`) trên MySQL 8.0 qua [`active_events_stmt`](database.py#L150-L169) và [`active_courses_stmt`](database.py#L172-L182).
* **Kiến trúc Vector Search 2 tầng (Không gọi LLM):**
  * **Tầng 1 (Core Engine):** Bảng gom cụm khái niệm chương trình đào tạo `SEMANTIC_CONCEPT_CLUSTERS` ([`services/search_engine.py`](services/search_engine.py#L110-L262)) bao phủ 9 nhóm môn học (Toán học, Lập trình/CS, Mạng/Hệ thống/Bảo mật, AI/Khoa học dữ liệu/CSDL, Vật lý/Khoa học tự nhiên, Ngoại ngữ, Lý luận chính trị/Đại cương, Giáo dục thể chất/Quốc phòng, Kỹ năng mềm/CLB) kết hợp hàm băm vector đơn vị 512 chiều [`rag.embed`](services/rag.py#L113-L129).
  * **Tầng 2 (Neural Embedding Fallback):** Hàm [`_compute_neural_fallback_scores`](services/search_engine.py#L390-L426) nạp lười (lazy-load) mô hình đa ngữ nhẹ trên CPU (`paraphrase-multilingual-MiniLM-L12-v2`) khi bật `ENABLE_NEURAL_SEARCH_FALLBACK=1` và Tầng 1 trả về dưới `MIN_TIER1_RESULTS` kết quả.

### 3.2. Đặc tả Input chặt chẽ
* **Endpoint:** [`GET /api/v1/search/events`](routers/search.py#L112-L173)
* **Xác thực bắt buộc:** Header `Authorization: Bearer <jwt_token>` (`HTTP 401` nếu thiếu hoặc không hợp lệ).
* **Tham số đầu vào (Query Parameters):**
  * `q` (`str`, mặc định `""`, tối đa `500` ký tự): Chuỗi tìm kiếm tự nhiên.
  * `kind` (`EventKind | None`, tùy chọn): Lọc cứng theo loại sự kiện (`CLASS`, `EXAM`, `DEADLINE`, `EVENT`, `TASK`).
  * `start_from`, `end_until` (`datetime | None`, tùy chọn, ISO 8601): Giới hạn khoảng thời gian tìm kiếm; tự động gắn múi giờ `+07:00` nếu thiếu offset. Trả `HTTP 422` nếu `end_until < start_from`.
  * `room` (`str | None`, tùy chọn, tối đa `100` ký tự): Lọc theo mã phòng học/phòng thi.
  * `top_k` (`int`, mặc định `50`, miền giá trị `1..200`): Số lượng bản ghi tối đa trả về.

### 3.3. Quy trình xử lý bên trong
1. **Kiểm tra điều hướng chéo (`is_scheduling_command`):** Nếu `q` chứa lệnh yêu cầu xếp/thêm/dời/xóa lịch, trả ngay `events = []`, `message` nhắc chuyển tab, `redirect_target = "chat_home"`, `redirect_button_label = "AI Assistant"`.
2. **Giai đoạn 1 - Chuẩn hóa & Tách bộ lọc (`optimize_search_query`):** Khôi phục dấu tiếng Việt, dịch teencode, bung từ viết tắt học phần, tách `room_hint`, tự động phát hiện `kind` (`EXAM` hoặc `DEADLINE` qua `_detect_event_kind` tại [`services/search_engine.py#L446-L458`](services/search_engine.py#L446-L458); các loại khác như `CLASS` lọc qua tham số `kind` tường minh), dùng `_SEARCH_DATE_RE` (có ranh giới `\b` tránh khớp nhầm mã môn như `ctdl` với thứ trong tuần) và `resolve_date_hint(..., prefer_future=False)` để quy đổi ngày/buổi ra `[window_start, window_end]` (`+07:00`, cận trên `23:59:59`), giữ lại từ khóa chủ đề `keywords`.
3. **Giai đoạn 2 - Lọc SQL cô lập người dùng (`execute_local_search` - Pha SQL):** Lọc `Event.owner_id == current_user.id`, `Event.deleted_at IS NULL`, giao cắt thời gian `[window_start, window_end]`, `kind` và `room`. Nếu `keywords` rỗng, trả thẳng kết quả SQL theo thứ tự thời gian.
4. **Giai đoạn 3 - Xếp hạng Vector 2 tầng (`execute_local_search` - Pha Vector):**
   * Chạy **Tầng 1 (Core)** tính `lex_score` (`>= 0.5`) và `vec_score` (ngưỡng `0.25`) trên văn bản sự kiện đã ghép mã môn `course_code`. Khi truy vấn tên môn cụ thể hoặc mã học phần đã có kết quả khớp từ vựng mạnh (`lex_score >= 0.5`), hệ thống không trộn thêm các môn chỉ khớp vector cùng nhóm; các truy vấn nhóm rộng (như `"toán"`, `"môn toán"`) vẫn giữ cả kết quả vector để bao quát đủ các môn liên quan.
   * Nếu số sự kiện khớp của Tầng 1 nhỏ hơn `MIN_TIER1_RESULTS` (`1`), kích hoạt **Tầng 2 (Neural Fallback)** tính độ tương đồng ngữ nghĩa bằng mô hình đa ngữ (ngưỡng `0.42`).
   * Sắp xếp giảm dần theo điểm tương đồng, cắt `top_k` phần tử và dừng quy trình (không gọi LLM).
5. **Giai đoạn 4 - Hậu kiểm & Định dạng (`verify_and_format_search_results`):** Kiểm tra lại biên thời gian, `kind`, `room_hint` và chuẩn hóa mốc thời gian sang ISO 8601 `+07:00`.

### 3.4. Đặc tả Output tương ứng
* **Trạng thái:** `HTTP 200 OK`
* **Cấu trúc JSON (`ScheduleSearchResponse`):** `query`, `normalized_query`, `keywords`, `total`, `events` (`list[ScheduleSearchEventOut]`), `message` (`str | None`), `redirect_target` (`str | None`), `redirect_button_label` (`str | None`).

---

## 4. Hướng 2: Hỏi đáp Tri thức Học vụ - Academic Knowledge Base (Quy trình Hybrid RAG 6 bước) `[PIC: Khôi]`

### 4.1. Công nghệ, Module áp dụng & Cơ chế Quản trị Tài liệu Học vụ
* **Quản trị nguồn tài liệu chuẩn & Dữ liệu có cấu trúc (`kb_*` + Kho Vector):**
  * Tài liệu học vụ (Quy chế đào tạo, Sổ tay sinh viên, Chương trình đào tạo) là dữ liệu tham chiếu tĩnh có chu kỳ cập nhật dài (1 năm/lần đối với sổ tay sinh viên, 2-4 năm/lần đối với khung chương trình đào tạo).
  * Để đảm bảo an toàn bảo mật (chống người dùng thường tải lên tài liệu giả mạo gây nhiễm bẩn kho RAG chung), kho chỉ mục vector cục bộ `data/rag/academic_kb` (`ACADEMIC_KB_OWNER_ID = 0`) được tự động khởi tạo/nâng cấp khi BE khởi động ([`_bootstrap_academic_kb_if_empty`](main.py#L106-L160) dùng `_academic_seed_dirs()` hỗ trợ `ACADEMIC_KB_DATA_DIR` / `ACADEMIC_KB_CRAWLER_DIR` với volume mount chỉ đọc trong Docker và volume bền vững `backend_rag` / `backend_logs`) từ 146 trang tài liệu chuẩn trong `database/UniInfo` (qua [`load_into_backend_kb.py`](../Database/knowledgebase/crawler/load_into_backend_kb.py), trích xuất `source_url` công khai từ YAML frontmatter và làm sạch Markdown) hoặc qua [`ingest_academic_document`](services/search_engine.py#L796-L809). Song song đó, hệ thống truy vấn trực tiếp 7 trong 8 bảng quan hệ `kb_*` định nghĩa trong [`services/kb_models.py`](services/kb_models.py) (`KbSource`, `KbFaculty`, `KbDepartment`, `KbLecturer`, `KbProgram`, `KbCourse`, `KbAchievement`; bảng nối `KbCourseLecturer` không truy vấn trực tiếp) với fallback URL công khai `DEFAULT_PUBLIC_KB_URL` (không bao giờ trả tên file `.md` hay tên bảng `kb_*`).
* **Hạ tầng suy luận RAG:** Bộ chia đoạn theo ranh giới câu [`chunk_text`](services/rag.py#L164-L197) (`400` ký tự, gối đầu `80` ký tự giữ trọn câu), hàm nhúng 512 chiều [`embed`](services/rag.py#L113-L129), kho vector cục bộ [`VectorIndex`](services/rag.py#L237-L340) (hỗ trợ [`replace_sources_batch`](services/rag.py#L298-L310)), hàng đợi tuần tự FIFO [`broker`](services/inference_queue.py) và mô hình `Meta-Llama-3.1-8B-Instruct-AWQ-INT4` trên `vLLM`.

### 4.2. Đặc tả Input chặt chẽ
* **Endpoint đặt câu hỏi học vụ:** [`POST /api/v1/search/academic/ask`](routers/search.py#L218-L238)
* **Endpoint nạp tài liệu chuẩn (Admin/công cụ nội bộ có xác thực):** [`POST /api/v1/search/academic/documents`](routers/search.py#L176-L215) (bắt buộc bật cờ `ENABLE_ACADEMIC_UPLOAD_API` mặc định `"1"` nếu tắt trả `HTTP 403`, kiểm tra header `X-Admin-Key` bằng `secrets.compare_digest` khớp `ACADEMIC_KB_ADMIN_KEY`, giới hạn tệp tối đa `10 MB` qua `HTTP 413`, trả `HTTP 422` nếu tệp không đọc được, xử lý qua `run_in_threadpool`).
* **Xác thực bắt buộc:** Header `Authorization: Bearer <jwt_token>` (`HTTP 401` nếu thiếu).
* **JSON Body (`AcademicRagRequest`):**
  * `query` (`str`, bắt buộc, độ dài `1..1000` ký tự).
  * `top_k` (`int`, mặc định `3`, miền giá trị `1..10`).

### 4.3. Quy trình xử lý bên trong (Hybrid RAG 6 bước + Chốt chặn điều hướng & Fallback)
1. **Kiểm tra điều hướng chéo & Chặn lịch cá nhân:** Nếu `query` là câu lệnh yêu cầu xếp lịch công việc (`is_scheduling_command`), trả ngay câu thông báo điều hướng kèm `message`, `redirect_target = "chat_home"` và `redirect_button_label = "AI Assistant"`. Nếu `query` là câu hỏi lịch cá nhân bị gõ nhầm vào chế độ học vụ (`_is_personal_schedule_query`), trả hướng dẫn chuyển sang chế độ `My Schedule` với `citations = []`, không gọi RAG hay LLM.
2. **Bước 1 (Query Normalization, Conditional EN->VN Keyword Translation & Embedding):** Làm sạch chuỗi (`sanitize_prompt`), chuẩn hóa tiếng Việt (`normalize_text`), ghép mã môn bị tách khoảng trắng (`_SPLIT_COURSE_CODE_RE`), bung từ viết tắt học phần và thuật ngữ học vụ/song ngữ qua từ điển tĩnh `_expand_kb_abbreviations` (`dkhp`, `ctda`, `tcta`, `clc`, `kltn`, `drl`, `ctdt`...). Với câu hỏi tiếng Việt (có dấu hoặc không dấu qua `_is_english_academic_query`, đã loại bỏ các từ đồng dạng như `"may"`, `"can"`, `"do"` khỏi tập nhận diện tiếng Anh), **không gọi LLM dịch**. Chỉ với câu hỏi tiếng Anh, hệ thống gọi `_translate_query_to_vietnamese_keywords` (`temperature = 0.0`, `max_tokens = 64`, tối đa `4s`, `connect <= 2.5s`, log `academic_rag_translate`); nếu AI dịch lỗi hoặc quá hạn, hệ thống tự động giữ nguyên phần mở rộng từ điển tĩnh `_KB_ABBREVIATIONS` để tiếp tục truy xuất an toàn rồi nhúng câu hỏi thành vector 512 chiều.
3. **Bước 2 (Hybrid Store Scan):** Quét đồng thời 7 bảng SQL có cấu trúc `kb_*` ([`_retrieve_structured_kb_hits`](services/search_engine.py#L1015-L1230): lọc `review_status == "APPROVED"` trên 5 bảng nội dung, kết hợp `is_active == True` với `KbLecturer`; riêng `KbFaculty` và `KbSource` không dùng cột `review_status`; khớp theo từ nguyên vẹn `_token_set` và ranh giới cụm từ `_contains_whole_phrase`, hỗ trợ tên một phần giảng viên, tên đảo thứ tự và ưu tiên chức vụ theo khoa/bộ môn ở mức `0.96`) và kho vector học vụ cục bộ `data/rag/academic_kb` (`rag.retrieve(..., log_misses=True)` cho phép tắt log trượt nhiễu khi nhánh còn lại đã tìm thấy kết quả).
4. **Bước 3 (Scoped Direct-Entity Pruning, Interleaved Context Retrieval & Ngưỡng chặn):** Chỉ khi `_is_direct_entity_lookup` xác định đây là tra cứu thực thể trực tiếp (tên giảng viên hoặc mã môn ngắn, không chứa từ khóa quy chế/chức vụ/phủ định), hệ thống thu hẹp ứng viên về các `direct_entity_hits` (bản ghi có `score >= 0.90` và tiền tố `"Giảng viên:"` hoặc `"Học phần:"`), chỉ giữ lại các đoạn vector đạt `score >= 0.70` hoặc chứa đầy đủ `sig_tokens` ([`services/search_engine.py#L1445-L1456`](services/search_engine.py#L1445-L1456)). Kết quả cấu trúc và vector được đan xen, lọc trùng văn bản để chọn tối đa `top_k` đoạn làm `citations` (100% mang URL `https://...` công khai; các đoạn vector phải đạt ngưỡng `rag.MIN_SCORE = 0.22`). Nếu không có đoạn nào đạt ngưỡng, dừng ngay tại Bước 3 (không gọi LLM).
5. **Bước 4 (Bounded Prompt Construction):** Đóng gói các đoạn `citations` đánh số `[1], [2]...` qua `_pack_rag_context` giới hạn tối đa `MAX_RAG_CONTEXT_CHARS (2400)` ký tự cùng câu hỏi gốc vào `ACADEMIC_RAG_SYSTEM_PROMPT` (`temperature = 0.1`, `max_tokens = 300`, khóa phạm vi HCMUS, bắt buộc gắn khoa/chương trình cho mọi con số và cấm nêu tên trường khác).
6. **Bước 5 & 6 (Queued LLM Inference, False-Refusal Guard & Deduplicated Fallback):** Gửi qua hàng đợi FIFO `broker` tới `vLLM` (`connect <= 3.0s`, timeout mặc định `DEFAULT_ACADEMIC_TIMEOUT_SECONDS = 8.0s`). Nếu thành công, kiểm tra `_is_academic_rag_refusal` (phân biệt từ chối toàn phần với câu trả lời bán phần có nội dung thực chất sau `"tuy nhien"`/`"ngoai ra"`): nếu mô hình từ chối sai trên tra cứu thực thể trực tiếp có `direct_entity_hits`, hệ thống trả thẳng dữ liệu đã xác thực từ bảng `kb_*`; nếu là từ chối toàn phần thực sự, ẩn sạch `citations`; nếu `is_english_query == True`, đính kèm `ENGLISH_QUERY_VN_OUTPUT_NOTE` ở đầu `answer`. Nếu `vLLM` quá hạn hoặc lỗi, ghi `AiErrorLog`, bật `fallback_mode = True` và trả thông báo trạng thái ngắn gọn trong `answer` để FE (`SearchScreen`) trình bày các thẻ trích dẫn gốc bên dưới.

### 4.4. Đặc tả Output tương ứng
* **Trạng thái:** `HTTP 200 OK`
* **Cấu trúc JSON (`AcademicRagResponse`):** `query`, `normalized_query`, `answer`, `message` (`str | None`), `citations` (`list[{source, text, score}]`), `fallback_mode` (`bool`), `redirect_target` (`str | None`), `redirect_button_label` (`str | None`).

---

## 5. Hệ thống Thang đánh giá Chất lượng (Evaluation Rubrics & Ví dụ Minh họa) `[PIC: Khôi]`

Nguyên lý đánh giá: Chấm điểm **Kết quả Đầu ra Cuối cùng của Hệ thống** đối chiếu trực tiếp với **Nhãn Chuẩn từ Câu Truy vấn Gốc của Người dùng (Ground-Truth Benchmark)**. Bất kỳ sai sót nào ở tầng chuẩn hóa ngôn ngữ, ánh xạ vector ngữ nghĩa hoặc tổng hợp LLM đều làm giảm điểm trực tiếp trên đầu ra cuối cùng.

### 5.1. Thang đánh giá Hướng 1 - Schedule Search (Tối đa 30 điểm / câu truy vấn)

$$\text{SearchScore}_{\text{ModeA}}(q) = G_{\text{filter}}(q) \times \left( 10 + S_{\text{recall}}(q) + S_{\text{rank}}(q) \right)$$

Trong đó:
1. **Chốt chặn Tuân thủ Ràng buộc & Cô lập Dữ liệu (`+10` điểm; $G_{\text{filter}} \in \{0, 1\}$):** 100% sự kiện trả về phải thuộc đúng `owner_id`, `deleted_at IS NULL`, nằm trong đúng cửa sổ thời gian `[window_start, window_end]` quy đổi từ câu hỏi, đúng `kind` và `room`. Nếu lọt bất kỳ bản ghi sai ngày, sai loại sự kiện hoặc của người dùng khác -> $G_{\text{filter}} = 0$ (toàn câu nhận `0/30` điểm).

2. **Độ phủ Ngữ nghĩa & Từ viết tắt - Semantic Recall@K ($S_{\text{recall}} \in [0, 10]$):**

   $$S_{\text{recall}}(q) = 10 \times \frac{|E_{\text{returned}} \cap E_{\text{gt}}|}{|E_{\text{gt}}|}$$

   Trong đó $E_{\text{gt}}$ là tập sự kiện đáp án chuẩn thực tế của câu hỏi $q$, và $E_{\text{returned}}$ là tập sự kiện hệ thống trả về.

3. **Độ tinh khiết & Thứ hạng Đầu - Precision & Reciprocal Rank ($S_{\text{rank}} \in [0, 10]$):**

   $$S_{\text{rank}}(q) = 5 \times \frac{|E_{\text{returned}} \cap E_{\text{gt}}|}{|E_{\text{returned}}|} + 5 \times \frac{1}{r_1}$$

   Trong đó thành phần đầu (`+5` điểm) đo độ tinh khiết chống kéo nhầm môn khác ngành, và thành phần thứ hai (`+5` điểm) thưởng cho việc xếp sự kiện đúng lên vị trí đầu tiên ($r_1 = 1$).

#### Ví dụ minh họa cách tính điểm Hướng 1 (Kịch bản phức tạp đa điều kiện):
* **Trạng thái cơ sở dữ liệu của Sinh viên A (`owner_id = 7`) trong tuần sau (`09/11/2026 - 15/11/2026`):**
  * `E1`: `[EXAM] Giữa kỳ Xác suất thống kê (MTH00040)` - Thứ Tư `11/11`, `13:30 - 15:00` (Buổi chiều), phòng `F202`.
  * `E2`: `[EXAM] Giữa kỳ Vi tích phân 2 (MTH00004)` - Thứ Sáu `13/11`, `15:15 - 16:45` (Buổi chiều), phòng `E104`.
  * `E3`: `[EXAM] Giữa kỳ Toán tổ hợp (MTH00051)` - Thứ Năm `12/11`, `07:30 - 09:00` (**Buổi sáng** - không thuộc buổi chiều).
  * `E4`: `[CLASS] Lý thuyết Xác suất thống kê (MTH00040)` - Thứ Ba `10/11`, `13:30 - 16:00` (Buổi chiều, nhưng là giờ học **`CLASS`**, không phải lịch thi **`EXAM`**).
  * `E5`: `[EXAM] Giữa kỳ Mạng máy tính (CSC10006)` - Thứ Tư `11/11`, `13:30 - 15:00` (Buổi chiều, đúng `EXAM` nhưng thuộc ngành **Mạng**, không phải **Toán**).
  * `E6`: `[EXAM] Giữa kỳ Đại số tuyến tính (MTH00003)` - Thứ Năm `12/11`, `13:30 - 15:00` (Đã bị xóa mềm `deleted_at IS NOT NULL`).
* **Câu truy vấn kiểm thử $q$:** `"lich thi cac mon toan buoi chieu tuan sau"` (gõ không dấu, kết hợp cả chủ đề rộng `"toan"`, loại sự kiện `"lich thi"`, buổi `"buoi chieu"` và thời gian tương đối `"tuan sau"`).
* **Tập đáp án chuẩn ($E_{\text{gt}}$):** Chỉ gồm đúng 2 sự kiện **`{E1, E2}`** (vì `E3` thi buổi sáng, `E4` là giờ học thường, `E5` là môn Mạng máy tính, `E6` đã xóa mềm).
* **Chấm điểm trên 3 giả định kết quả hệ thống trả về:**
  1. **Giả định 1 (Hệ thống chuẩn của nhóm):** Trả về `E_returned = [E1, E2]`:
     * Kiểm tra cổng $G_{\text{filter}}$: Cả `E1, E2` đều thuộc `owner_id = 7`, chưa xóa, đều là `EXAM` và nằm trong khung giờ chiều (`12:00..17:59`) của tuần sau -> **$G_{\text{filter}} = 1$** (đạt `+10` điểm nền).
     * Tính $S_{\text{recall}} = 10 \times \frac{|\{E1, E2\} \cap \{E1, E2\}|}{2} = 10 \times \frac{2}{2} = \mathbf{10.0}$ điểm.
     * Tính $S_{\text{rank}} = 5 \times \frac{2}{2} + 5 \times \frac{1}{1} = 5 + 5 = \mathbf{10.0}$ điểm.
     * **Tổng điểm Giả định 1:** $1 \times (10 + 10 + 10) = \mathbf{30 / 30}$ **điểm**.
  2. **Giả định 2 (Nếu chỉ tìm khớp chữ thuần túy, thiếu Vector cụm khái niệm và ngưỡng lọc kém):** Trả về `E_returned = [E5, E1]` (kéo nhầm môn `E5 - Mạng máy tính` lên vị trí số 1, tìm được `E1` ở vị trí số 2, và làm sót mất `E2 - Vi tích phân 2` vì tên môn không có chữ `"toán"`):
     * Kiểm tra cổng $G_{\text{filter}}$: Cả `E5, E1` đều đúng là `EXAM` vào buổi chiều tuần sau của `owner_id = 7` -> **$G_{\text{filter}} = 1$** (`+10` điểm nền).
     * Tính $S_{\text{recall}}$: Chỉ tìm đúng được `{E1}` trên tập chuẩn `{E1, E2}` -> $S_{\text{recall}} = 10 \times \frac{1}{2} = \mathbf{5.0}$ điểm.
     * Tính $S_{\text{rank}}$: Độ tinh khiết chỉ đạt $\frac{1}{2}$ (vì `E5` sai môn), và sự kiện đúng đầu tiên `E1` nằm ở vị trí thứ 2 ($r_1 = 2$) -> $S_{\text{rank}} = 5 \times \frac{1}{2} + 5 \times \frac{1}{2} = 2.5 + 2.5 = \mathbf{5.0}$ điểm.
     * **Tổng điểm Giả định 2:** $1 \times (10 + 5.0 + 5.0) = \mathbf{20 / 30}$ **điểm**.
  3. **Giả định 3 (Nếu bộ Query Optimizer tách sai chữ `"lich thi"` hoặc sai `"buoi chieu"`, trả lọt `E3` thi buổi sáng hoặc `E4` lớp học thường):**
     * Vi phạm bộ lọc thời gian/loại sự kiện -> **$G_{\text{filter}} = 0$**, tổng điểm lập tức bằng **$0 \times (\dots) = \mathbf{0 / 30}$ điểm**.

---

### 5.2. Thang đánh giá Hướng 2 - Academic KB 6-Step RAG (Tối đa 30 điểm / câu hỏi)

$$\text{SearchScore}_{\text{ModeB}}(q) = G_{\text{faithful}}(q) \times \left( 10 + S_{\text{retrieval}}(q) + S_{\text{generation}}(q) \right)$$

Trong đó:
1. **Chốt chặn Trung thực Nguồn trích dẫn - Faithfulness (`+10` điểm; $G_{\text{faithful}} \in \{0, 1\}$):** Mọi con số tín chỉ, điểm trung bình, mức học phí, điều kiện xử lý học vụ trong `answer` đều phải có căn cứ trực tiếp trong các đoạn `citations` (hoặc dừng/từ chối đúng ở Bước 3 khi câu hỏi nằm ngoài tài liệu). Nếu LLM tự bịa thêm bất kỳ quy định nào ngoài `citations` -> $G_{\text{faithful}} = 0$ (`0/30` điểm).
2. **Độ chính xác Truy xuất Ngữ cảnh - Context Hit@K ($S_{\text{retrieval}} \in [0, 10]$ - chấm Bước 1-3):**
   * Đạt `+10` điểm nếu đoạn tài liệu chứa đầy đủ đáp án chuẩn xuất hiện ngay ở vị trí Top 1 hoặc Top 2 trong `citations` (hoặc chặn đúng ở Bước 3 đối với câu hỏi ngoài phạm vi tài liệu).
   * Đạt `+5` điểm nếu đoạn tài liệu chuẩn nằm ở vị trí thứ 3 đến `top_k`.
   * Nhận `0` điểm nếu `top_k` đoạn lấy lên trượt hoàn toàn thông tin cần tìm.
3. **Độ đầy đủ & Súc tích của Câu trả lời ($S_{\text{generation}} \in [0, 10]$ - chấm Bước 4-6):**
   * **Độ phủ ý cốt lõi (`+5` điểm):** $5 \times \frac{N_{\text{correct}}}{N_{\text{target}}}$ (với $N_{\text{correct}}$ là số ý chính trả lời đúng và $N_{\text{target}}$ là tổng số ý chính của đáp án chuẩn).
   * **Độ súc tích & Trích dẫn hợp lệ (`+5` điểm):** Trả lời trực tiếp bằng tiếng Việt chuẩn xác, không mâu thuẫn nội tại và đính kèm danh sách `citations` khớp với nội dung trả lời.

#### Ví dụ minh họa cách tính điểm Hướng 2 (Kịch bản hỏi quy chế học vụ phức tạp):
* **Đoạn văn bản gốc trong Sổ tay Sinh viên đã nạp (`Chunk #14 - quy_che_dao_tao.pdf`):**
  > *"Điều 18 - Cảnh cáo học vụ và Buộc thôi học: Sinh viên bị cảnh cáo học vụ nếu điểm trung bình học kỳ (ĐTBHK) dưới 0.80 đối với học kỳ đầu tiên của khóa học, hoặc dưới 1.00 đối với các học kỳ tiếp theo; hoặc tổng số tín chỉ không đạt trong học kỳ vượt quá 50% khối lượng đã đăng ký. Sinh viên bị buộc thôi học nếu số lần cảnh cáo học vụ vượt quá 2 lần liên tiếp."*
* **Câu hỏi kiểm thử $q$:** `"Cho mình hỏi sinh viên năm 2 (học kỳ 3) bị cảnh cáo học vụ trong những trường hợp nào và bị cảnh cáo mấy lần liên tiếp thì buộc thôi học?"`
* **Các ý chính bắt buộc của đáp án chuẩn (3 ý):**
  * Ý 1: Ở học kỳ 3 (các học kỳ tiếp theo sau học kỳ đầu), ĐTBHK dưới `1.00` (không phải `0.80`).
  * Ý 2: Hoặc tổng số tín chỉ không đạt trong học kỳ vượt quá `50%` khối lượng đăng ký.
  * Ý 3: Bị cảnh cáo học vụ vượt quá `2 lần liên tiếp` (tức từ lần thứ 3 liên tiếp) thì bị buộc thôi học.
* **Chấm điểm trên 3 giả định đầu ra của RAG:**
  1. **Giả định 1 (RAG truy xuất chuẩn & Llama 3.1 tổng hợp đầy đủ):**
     * Bước 1-3 lấy lên `citations = [Chunk #14 (rank 1), Chunk #15 (rank 2)]`.
     * Bước 4-6 trả lời: *"Theo Điều 18 Quy chế đào tạo, sinh viên năm 2 (học kỳ tiếp theo sau kỳ đầu) bị cảnh cáo học vụ khi: (1) Điểm trung bình học kỳ dưới 1.00, hoặc (2) Tổng số tín chỉ không đạt trong học kỳ vượt quá 50% khối lượng đã đăng ký. Nếu số lần cảnh cáo học vụ vượt quá 2 lần liên tiếp, sinh viên sẽ bị buộc thôi học."*
     * Chấm điểm:
       * Không có chi tiết nào bịa ngoài `Chunk #14` -> **$G_{\text{faithful}} = 1$** (`+10` điểm nền).
       * `Chunk #14` nằm ở vị trí số 1 trong `citations` -> **$S_{\text{retrieval}} = 10.0$** điểm.
       * Câu trả lời đủ cả 3/3 ý chính (`+5.0` điểm) và diễn đạt ngắn gọn kèm `citations` (`+5.0` điểm) -> **$S_{\text{generation}} = 10.0$** điểm.
       * **Tổng điểm Giả định 1:** $1 \times (10 + 10 + 10) = \mathbf{30 / 30}$ **điểm**.
  2. **Giả định 2 (Truy xuất hơi lệch vị trí & LLM bỏ sót 1 điều kiện):**
     * `Chunk #14` bị đẩy xuống vị trí số 3 (`rank = 3` trong `top_k = 3`).
     * LLM trả lời đúng ý ĐTBHK dưới `1.00` và quá `2 lần liên tiếp` buộc thôi học (2/3 ý), nhưng **bỏ sót** điều kiện *"tín chỉ không đạt vượt quá 50%"*.
     * Chấm điểm:
       * Không bịa thông tin sai -> **$G_{\text{faithful}} = 1$** (`+10` điểm nền).
       * `Chunk #14` ở vị trí thứ 3 -> **$S_{\text{retrieval}} = 5.0$** điểm.
       * Đủ 2/3 ý chính ($5 \times \frac{2}{3} = 3.33$ điểm) + diễn đạt chuẩn kèm nguồn (`+5.0` điểm) -> **$S_{\text{generation}} = 8.33$** điểm.
       * **Tổng điểm Giả định 2:** $1 \times (10 + 5.0 + 8.33) = \mathbf{23.33 / 30}$ **điểm**.
  3. **Giả định 3 (LLM bị ảo giác / tự suy diễn thêm quy định ngoài văn bản):**
     * LLM tự viết thêm: *"Ngoài ra sinh viên sẽ bị khóa tài khoản cổng thông tin và phạt 2 triệu đồng"* (hoàn toàn không có trong `Chunk #14`).
     * Vi phạm tính trung thực nguồn -> **$G_{\text{faithful}} = 0$**, tổng điểm lập tức bằng **$0 \times (\dots) = \mathbf{0 / 30}$ điểm**.
