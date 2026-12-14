# Đặc tả Kỹ thuật Tính năng: Xếp lịch Thông minh cùng AI (Scheduling with AI)

> **Bảng dẫn đọc nhanh theo PIC (dựa trên [`BE_team_task_description.md`](BE_team_task_description.md)):**
> * **`[PIC: Khôi]`:** Tầng NLU & Cổng giao tiếp AI (`Algo 1`: [routers/assistant.py](routers/assistant.py), [services/nlu.py](services/nlu.py), [services/normalizer.py](services/normalizer.py), [services/privacy.py](services/privacy.py), [services/validator.py](services/validator.py)). Trọng tâm: Mục `3`, `4.1 (1-2)`, `4.2`.
> * **`[PIC: Lâm]`:** Quy đổi thời gian, Quét giờ trống, Chấm điểm/Chia nhỏ slot, Vòng đời `Proposal`, Hàng đợi FIFO & Hàng đợi Ưu tiên (`Algo 2` - `Algo 6`: [services/temporal.py](services/temporal.py), [services/proposals.py](services/proposals.py), [routers/proposals.py](routers/proposals.py), [routers/tasks.py](routers/tasks.py), [services/inference_queue.py](services/inference_queue.py)). Trọng tâm: Mục `4.1 (3-4)`, `7` (bộ chấm điểm `score_candidate_35`).
> * **`[PIC: Khôi & Lâm]`:** Các phần tổng quan luồng chạy, sơ đồ tương tác, cây phân loại và hợp đồng Input/Output dùng chung (Mục `0`, `1`, `2`, `4.3`, `5`, `6`).

### Bảng Định danh 6 Thuật toán Cốt lõi Feature 1 (Đồng bộ với Báo cáo Figure 3.2)

| Mã Thuật toán | Tên Thuật toán | Module Triển khai Chính | Vai trò trong Pipeline |
| :--- | :--- | :--- | :--- |
| **`Algo 1`** | Controlled AI NLU, Prompt-Grounding Checks & Date/Time Resolution | `services/normalizer.py`, `services/nlu.py`, `services/temporal.py` | Chuẩn hóa text, gọi `Llama 3.1` điền JSON `NluResult`, hậu kiểm chữ gốc `_finalize` và quy đổi ngày/hạn chót `+07:00`. |
| **`Algo 2`** | Time Conflict Check & Free-Slot Search | `services/validator.py`, `services/search_engine.py::find_user_free_slots` | Kiểm tra trùng giờ cứng (`_describe_clashes`) và quét khoảng trống `Sort-and-Sweep` (`< 200ms`, lưới 15 phút). |
| **`Algo 3`** | Slot Scoring (35-Point Scale) | `services/proposals.py::score_candidate_35`, `routers/assistant.py::_build_slot_reason_tags` | Chấm điểm ứng viên trên thang 35 điểm ở **cả luồng chính và chế độ Fallback** (kèm `reason_tags` cho người dùng). |
| **`Algo 4`** | Task Split | `services/proposals.py::split_task` | Chia công việc vượt `max_block_minutes` (hoặc không đủ khoảng liền mạch) thành các khối có nghỉ đệm ở **cả luồng chính và Fallback** (bỏ qua nếu chọn `Keep 1 Block`). |
| **`Algo 5`** | Calendar Lock, Time Conflict Re-check & Commit | `services/validator.py::lock_user_calendar`, `services/proposals.py::confirm_proposal` | Khóa hàng MySQL `FOR UPDATE`, kiểm tra trùng lần cuối và ghi `Event (AI_CREATED)` + `Reminder (PK=event_id)`. |
| **`Algo 6`** | Priority Queue Ordering and Batch Scheduling | `services/proposals.py::sort_queue`, `schedule_pending_tasks`, `routers/tasks.py` | Sắp xếp backlog (`is_queued=True`) theo `priority` (`1..3`) + `deadline` (EDF) và xếp hàng loạt sang Weekly Calendar Draft Preview. |

## 0. Kịch bản Trình bày Luồng Xử lý (Từ Input đến Output - Dành cho Thuyết trình) `[PIC: Khôi & Lâm]`

Phần này trình bày liền mạch từng kịch bản tiêu biểu của tính năng từ lúc người dùng nhập yêu cầu cho tới khi nhận được kết quả cuối cùng, tập trung vào bản chất xử lý và công nghệ áp dụng ở từng chặng.

### Kịch bản 1 - Luồng chuẩn: Tạo sự kiện hoặc công việc mới với yêu cầu đầy đủ

Khi người dùng nhập một câu yêu cầu xếp lịch vào khung chat của Trợ lý AI (ví dụ: yêu cầu xếp 2 tiếng làm bài tập trước tối Thứ Sáu và tránh buổi tối), hệ thống trước tiên chạy lớp làm sạch chuỗi (chuẩn hóa Unicode NFC, loại ký tự điều khiển ẩn, giới hạn độ dài) và chuẩn hóa văn bản tiếng Việt/teencode để tạo câu đầu vào sạch. Dữ liệu này được đẩy qua hàng đợi tuần tự FIFO tới mô hình ngôn ngữ lớn cục bộ (`Llama 3.1` vận hành qua `vLLM`) kèm cơ chế ép đầu ra theo khuôn mẫu dữ liệu có cấu trúc (Structured Output) đã định nghĩa sẵn. Ở bước này, AI chỉ đóng vai trò trích xuất các thực thể cần thiết như tên hoạt động, thời lượng hoặc khung giờ mong muốn, mốc ngày, hạn chót, buổi ưu tiên/cần tránh và mức độ quan trọng. Ngay sau khi AI trả JSON, hệ thống áp dụng lớp hậu kiểm đối chiếu chữ gốc để bảo đảm AI không được tự bịa thời lượng hay tự tính ngày tháng ngoài những gì người dùng thực sự đã nói.

Khi đầu vào đã đầy đủ, hệ thống không cho AI tự xếp lịch mà chuyển toàn bộ ràng buộc đã kiểm chứng sang tầng thuật toán tất định. Đầu tiên, bộ quy đổi thời gian chuyển các cụm từ tương đối như "tuần này" hay "thứ sáu" thành khoảng ngày dương lịch cụ thể theo múi giờ Việt Nam `+07:00`, đồng thời khóa chặt cận trên của khung tìm kiếm không vượt quá hạn chót đã nêu. Tiếp đó, thuật toán quét khoảng trống (Sort-and-Sweep chạy dưới 200ms) lấy toàn bộ lịch học, lịch thi, sự kiện cố định hiện có, giờ đi ngủ và thời gian nghỉ đệm 15 phút để loại trừ khỏi quỹ thời gian rảnh trên lưới bước 15 phút. Sau khi có các khoảng trống sạch, thuật toán chấm điểm chọn khung giờ tối ưu nhất theo buổi ưu tiên, buổi cần tránh và khung giờ yêu cầu; nếu công việc kéo dài vượt mức tập trung liên tục cho phép, thuật toán tự động chia nhỏ thành nhiều ca làm việc có khoảng nghỉ xen giữa. Kết quả được lưu ở trạng thái bản nháp đề xuất trên cơ sở dữ liệu MySQL (chưa ghi vào lịch chính thức) và hiển thị lên giao diện dưới dạng Thẻ Đề xuất kèm lời giải thích lý do chọn giờ. Cuối cùng, khi người dùng xem xét và bấm nút Xác nhận (Human-in-the-Loop), hệ thống kiểm tra trùng lịch cứng thêm một lần cuối rồi mới chuyển công việc sang lịch chính thức và kích hoạt nhắc hẹn tương ứng.

### Kịch bản 2 - Luồng bổ sung thông tin nhiều lượt và Đổi lịch (Multi-turn Clarification & Reschedule)

Trong trường hợp người dùng nhập yêu cầu còn thiếu thông tin bắt buộc để xử lý (ví dụ chưa nêu tên công việc, bỏ sót thời lượng cần làm, hoặc dùng cụm ngày mơ hồ như "lúc nào rảnh") hay bấm nút Đổi lịch trên một thẻ đề xuất sẵn có kèm mong muốn điều chỉnh mới (ví dụ "đổi sang buổi chiều"), hệ thống không phỏng đoán đại khái. Với câu lệnh còn thiếu, hệ thống lưu tạm ngữ cảnh hội thoại trong phiên làm việc (có thời hạn hiệu lực 10 phút) rồi trả về câu hỏi làm rõ cụ thể để hỏi lại người dùng.

Ở lượt trả lời tiếp theo, hệ thống ghép câu bổ sung mới với ngữ cảnh đang lưu giữ để tái trích xuất đầy đủ các trường dữ liệu cần thiết; nếu người dùng đang ở luồng Đổi lịch, hệ thống tự kế thừa tên công việc, thời lượng từ thẻ cũ và đưa toàn bộ các khung giờ vừa bị từ chối hoặc đổi lịch trước đó vào bộ nhớ loại trừ. Toàn bộ tập ràng buộc mới lại đi qua thuật toán quét khoảng trống và chấm điểm để tìm ra một phương án thay thế không trùng lại các giờ người dùng không hài lòng. Thẻ đề xuất cũ chỉ được đánh dấu đã đổi lịch sau khi phương án mới tìm thành công, rồi Thẻ Đề xuất mới được gửi ra giao diện chờ người dùng xác nhận. Ngoài ra, nếu người dùng chuyển sang đoạn chat mới hoặc bấm hủy, hệ thống cung cấp thao tác dọn sạch ngữ cảnh chờ và đóng các đề xuất đang treo để không làm nhiễu cuộc trò chuyện tiếp theo.

### Kịch bản 3 - Luồng dự phòng khi AI bận hoặc lỗi (Graceful Fallback sang Chọn thủ công)

Khi hạ tầng suy luận AI cục bộ gặp sự cố như phản hồi chậm quá giới hạn 3 giây, mất kết nối hoặc trả sai định dạng JSON dù đã tự động thử lại một lần, hệ thống lập tức ghi nhận nhật ký lỗi AI phục vụ chẩn đoán và kích hoạt chế độ dự phòng an toàn. Thay vì làm treo giao diện hay báo lỗi hệ thống chung chung, bộ trích xuất dựa trên quy tắc tĩnh (sử dụng biểu thức chính quy và từ điển chuẩn hóa, hoàn toàn không phụ thuộc AI) tự đọc câu yêu cầu gốc để lấy tên việc, thời lượng, khoảng ngày và khung giờ mong muốn nếu có. Sau đó hệ thống vẫn tái sử dụng thuật toán tất định để kiểm tra trùng giờ và tìm khoảng trống (`Algo 2`): nếu thời lượng vượt giới hạn tập trung, hệ thống chia khối (`Algo 4`) và trả thẳng thẻ đề xuất; ngược lại, hệ thống chấm điểm và xếp hạng các khung giờ khả dụng theo thang 35 điểm (`Algo 3`) kèm nhãn lý do dễ hiểu (`reason_tags`) để người dùng chọn trực tiếp một khung giờ và lưu thành sự kiện chính thức (`Algo 5`).

### Kịch bản 4 - Luồng điều hướng chéo khi gõ nhầm câu hỏi tra cứu (Cross-Tab Redirect)

Khi người dùng vô tình gõ một câu hỏi thuộc phạm vi tra cứu (chẳng hạn hỏi lịch thi trong tuần hoặc hỏi quy chế tín chỉ học vụ) vào ô chat dùng để xếp lịch của Trợ lý AI, tầng hiểu ngôn ngữ nhận diện ý định truy vấn thông tin thay vì tạo hoặc đổi lịch. Hệ thống lập tức dừng quy trình tìm slot, không tạo đề xuất nháp và trả về thông báo giải thích rằng tính năng Trợ lý AI dành cho việc xếp lịch, kèm siêu dữ liệu nút bấm điều hướng một chạm giúp người dùng chuyển thẳng sang màn hình Tìm kiếm để xem lịch cá nhân hoặc hỏi đáp học vụ.

---

## 1. Tóm tắt Kiến trúc Luồng Chạy (Dành cho Nhóm Phát triển) `[PIC: Khôi & Lâm]`

Tính năng Xếp lịch cùng AI tuân thủ kiến trúc tách bạch nghiêm ngặt giữa **Trích xuất ngữ nghĩa bằng AI (NLU)** và **Tìm kiếm - Chấm điểm lịch trình bằng Thuật toán Tất định**, đảm bảo người dùng luôn kiểm soát bước xác nhận cuối cùng (Human-in-the-Loop):

```text
[INPUT TỪ NGƯỜI DÙNG]
Câu lệnh tự nhiên (xếp mới, tiếp nối làm rõ, đổi lịch kèm reschedule_proposal_id, reset_context)
hoặc thao tác Confirm / Reject / Reset + JWT Token
   |
   +--> Bước 1 (Quản lý Ngữ cảnh & Bộ nhớ Từ chối - MySQL):
   |    Đọc PendingClarification (hạn 10 phút), hoặc gom các khung giờ bị từ chối/đổi lịch trước đó vào excluded_slots.
   |    Chỉ đóng các đề xuất treo cũ (ABANDONED) SAU KHI NLU xác nhận yêu cầu xếp lịch mới hoặc người dùng hủy/reset.
   |    Nếu câu là cụm điều chỉnh ngắn (ngày/giờ/thời lượng) khi đang có Proposal mở -> giữ thẻ cũ và nhắc bấm Reschedule.
   |
   +--> Bước 2 (`Algo 1` - Trích xuất NLU & Quy đổi Cửa sổ - Hàng đợi FIFO + Llama 3.1 trên vLLM, timeout 3s):
   |    Làm sạch chuỗi, chuẩn hóa teencode -> ép JSON Schema (NluResult, retry 1 lần) + đối chiếu chữ gốc (_finalize) -> resolve_date_hint (+07:00).
   |       |
   |       +--> [Nhánh 2a - Gõ nhầm câu hỏi tra cứu lịch/học vụ vào ô Chat]: Redirect sang tab "Search" (redirect_target = "search_home").
   |       +--> [Nhánh 2b - Thiếu thông tin bắt buộc]: Lưu PendingClarification (10m), bật needs_clarification = true, trả câu hỏi làm rõ.
   |       +--> [Nhánh 2c - AI lỗi / quá 3s]: Ghi AiErrorLog, chạy rule_based_understand:
   |            - Ý định xếp/đổi lịch -> tái sử dụng Algo 2 (tìm giờ trống) -> nếu vượt max_block chạy Algo 4 (chia khối),
   |              ngược lại chạy Algo 3 (chấm thang 35 điểm + reason_tags) trả ranked available_slots (fallback_mode = true).
   |            - Yêu cầu xóa/dời sự kiện sẵn có hoặc unknown -> hướng dẫn thao tác (fallback_mode = false).
   |
   +--> Bước 3 (`Algo 2` -> `Algo 3` / `Algo 4` - Tìm giờ trống, Chấm điểm & Chia khối < 200ms):
   |    Algo 2 kiểm tra xung đột cứng / quét giờ trống trừ lịch bận, ngủ, nghỉ đệm và excluded_slots (giữ block chưa chọn khi reschedule qua target_slot_indices).
   |    Nếu duration > max_block_minutes (và chưa bấm Keep 1 Block) -> Algo 4 (split_task); ngược lại -> Algo 3 (score_candidate_35).
   |    Lưu nháp Task (PENDING, is_queued=False) + Proposal (PROPOSED) -> hiển thị Proposal Card + khối mờ SUGGESTED trên lịch.
   |
   +--> Bước 4 (`Algo 5` - Xác nhận Human-in-the-Loop):
   |    Confirm -> lock_user_calendar + check_hard_conflict -> CONFIRMED, Task -> SCHEDULED, tạo Event (AI_CREATED) + Reminder (PK=event_id).
   |    (Riêng luồng hàng đợi backlog `is_queued=True` đi qua `Algo 6`: sort_queue + batch schedule -> Weekly Calendar Draft Preview.)
   |
   +--> [OUTPUT]: Thẻ Đề xuất (PROPOSED) / Câu hỏi làm rõ / Nút điều hướng / Khung chọn thủ công.
```

---

## 2. Sơ đồ Kiến trúc Luồng Xử lý (Pipeline Flow Diagram) & Kịch bản Luồng chạy `[PIC: Khôi & Lâm]`

![Scheduling with AI Pipeline Flow Diagram](./assets/scheduling_with_AI.svg)

*(Nguồn PlantUML có thể chỉnh sửa: [assets/scheduling_with_AI.puml](assets/scheduling_with_AI.puml))*

### Mô tả chi tiết các luồng kịch bản trên sơ đồ (theo đúng số thứ tự mũi tên):

Để tránh nhầm lẫn giữa lúc **lưu nháp đề xuất (`Proposal`)** và lúc **chính thức tạo sự kiện trên lịch (`Event`)**, quy trình được tách bạch thành 2 vòng tương tác rõ ràng:

1. **Vòng 1 - Sinh viên nhập câu lệnh để nhận Thẻ Đề xuất (`1 -> 2 -> 3 -> 4` & `Algo 1`):**
   * **`1 -> 2 -> 3`:** Sinh viên nhập yêu cầu bằng ngôn ngữ tự nhiên (hoặc kích hoạt `/api/v1/assistant/reset`) tại màn hình **Trợ lý AI**. `Backend API` xác thực JWT và đẩy vào `Scheduling Orchestrator`. `Orchestrator` nạp `events`, `user_preferences`, `pending_clarifications` và `excluded_slots` từ `MySQL`, làm sạch/chuẩn hóa văn bản rồi đẩy qua hàng đợi FIFO (`<= 1.0s`) tới `Llama 3.1 (vLLM)` kèm hậu kiểm chữ gốc `_finalize` (`Algo 1`).
2. **Các nhánh rẽ sau Bước NLU (Chỉ đi theo MỘT trong các nhánh `8a`, `8b`, `8c`, hoặc `8d`):**
   * **Nhánh `[8a: query_schedule]`:** Dừng luồng xếp lịch và trả `redirect_target = "search_home"` nhắc chuyển sang tab **Search**.
   * **Nhánh `[8b: thiếu thông tin / ngày mơ hồ]`:** Lưu `PendingClarification` (TTL 10 phút) vào MySQL và trả `needs_clarification = true` kèm câu hỏi làm rõ.
   * **Nhánh `[8c: đủ thông tin]` (`Algo 2 -> Algo 3 / Algo 4`):** `Algo 2` kiểm tra xung đột (trả tối đa 3 sự kiện trùng qua `_describe_clashes` nếu giờ cố định bị đụng) và quét giờ trống (`< 200ms`). Nếu `duration > max_block_minutes` (và chưa bấm `Keep 1 Block`), chạy `Algo 4` (`split_task`); ngược lại chạy `Algo 3` (`score_candidate_35`) chọn khung tối ưu. Hệ thống lưu `Task (PENDING, is_queued=False)` + `Proposal (PROPOSED)` và trả thẻ đề xuất (`12` trường gồm `rationale`, `task_priority`, `task_deadline`).
   * **Nhánh `[8d: sự cố AI]` (`Fallback tái sử dụng Algo 2, Algo 4, Algo 3`):** Khi `vLLM` quá hạn 3 giây, hết giờ chờ hàng đợi (`QueueWaitTimeout`, mặc định `1.0s`) hoặc lỗi JSON, ghi `AiErrorLog` và chạy `rule_based_understand`. Sau khi chạy `Algo 2` quét giờ trống: nếu `duration > max_block_minutes`, chạy `Algo 4` (`split_task`) trả thẻ `Proposal` chia khối kèm `fallback_mode = true`; ngược lại (`duration <= max_block_minutes`), chạy `Algo 3` (`score_candidate_35`) xếp hạng tối đa `20` slot kèm `reason_tags` để `ManualFallbackModal` hiển thị danh sách có nhãn lý do (gom nhóm chip theo ngày + nút `Pick Time Manually`).
3. **Vòng 2 - Xác nhận / Điều chỉnh (`Algo 5` & `Algo 6`):**
   * **`[14: on Confirm -> Algo 5]`:** Gọi `POST /api/v1/proposals/{id}/confirm` (hoặc `/proposals/manual` trong Fallback), lấy khóa `lock_user_calendar` (`FOR UPDATE`), kiểm tra `_require_live_task`, `_is_past(..., now=...)` và `check_hard_conflict`, chuyển `Proposal -> CONFIRMED`, `Task -> SCHEDULED`, tạo `Event (AI_CREATED)` và `Reminder (PK = event_id)`.
   * **`[PQ: Algo 6]`:** Với hàng đợi `Priority Tasks Queue` (`is_queued=True`), `POST /tasks/schedule` chạy `sort_queue` + quét giờ trống tuần tự và đưa thẳng các bản nháp sang **Weekly Calendar Draft Preview** (`Move Draft` / `Add to Calendar` / `Remove`, hoặc `POST /proposals/abandon-pending` khi bấm `Close` / Back `<-`).

---

## 3. Nguyên tắc Rào chắn Vùng xử lý của AI & Vai trò của `NluResult` `[PIC: Khôi]` *(giao tiếp Pha 1-2 sang `[PIC: Lâm]`)*

### 3.1. Phân định ranh giới AI và Thuật toán Tất định
* **Vùng duy nhất AI được phép xử lý (NLU Layer):** Mô hình `Meta-Llama-3.1-8B-Instruct-AWQ-INT4` (cấu hình mặc định tại `services/llm_config.py`, đổi qua biến `LLM_MODEL`) chạy trên `vLLM` chỉ đọc câu yêu cầu tự nhiên để điền các trường ngữ nghĩa vào [`NluResult`](services/nlu.py#L79-L125): `intent`, `title`, `duration_minutes`, `priority`, `preferred_time_of_day`, `avoid_time_of_day`, `date_hint`, `deadline_hint`, cùng các cờ kiểm soát `needs_clarification`, `clarification_question`, `profanity_found`, `fallback_mode`, `fallback_reason`, `source`. AI bị cấm tự tính ngày dương lịch, không tự tìm giờ trống và không có quyền ghi vào bảng `events`.
* **Tại sao `NluResult` bắt buộc phải tách riêng trường `deadline_hint` (và `deadline`) khỏi `date_hint`?**
  Sau khi tầng NLU chạy xong, đối tượng `NluResult` được truyền làm đầu vào điều khiển **hai pha xử lý tất định kế tiếp**:
  1. **Pha 1 - Bộ quy đổi cửa sổ và Quét giờ trống (`resolve_date_hint` + [`find_user_free_slots`](services/search_engine.py#L1788-L1846)):** Thuật toán `sort-and-sweep` chỉ tìm các khoảng trống nằm trong đoạn `[window_start, window_end]`. Khi sinh viên nói câu ghép: *"Hạn nộp bài tập CTDL là thứ 6, xếp cho mình 2 tiếng làm bài trong tuần này"*, cụm `"tuần này"` mở rộng `window_end` đến hết tối Chủ Nhật. Nếu không có trường `deadline_hint = "thứ 6"` để khóa cận trên `window_end = min(window_end, deadline)` (tức tối Thứ Sáu) tại [`_finalize`](services/nlu.py#L709-L829), thuật toán `find_user_free_slots` sẽ quét sang cả Thứ Bảy, Chủ Nhật và trả về các khung giờ trễ hạn nộp bài.
  2. **Pha 2 - Chọn khung giờ và Đánh giá chất lượng (Runtime 35-Point Scorer + Rubric 35 điểm):** Tại runtime, bộ chọn khung giờ `score_candidate_35` và `_pick_slot` trong [`services/proposals.py`](services/proposals.py#L77-L235) áp dụng trực tiếp thang 35 điểm (`+20` nền không trùng/đúng hạn, cân bằng tải ngày $S_{1,\text{balance}}$ qua `_compute_daily_busy_minutes`, khoảng đệm hạn chót $S_{2,\text{margin}}$, chống phân mảnh $S_{4,\text{packing}}$) kết hợp hệ số giảm dần theo ngày (`-0.5 * day_offset`) để tránh dồn việc ngày nhẹ sang cuối tuần. Khi có giờ yêu cầu tường minh (`requested_start`), slot bắt đầu đúng giờ yêu cầu vẫn được ưu tiên trước. Đồng thời, ở tầng đánh giá chất lượng AI (Mục 7), tham số `deadline` là điều kiện tiên quyết để kiểm tra chốt chặn cứng **`No Missed Deadline (+10 điểm)`** ($t_{\text{end}} \le t_{\text{deadline}}$) và chấm **Mục 2 - Khoảng đệm an toàn hạn chót ($S_{2,\text{margin}}$, tối đa `+5` điểm)** dựa trên $t_{\text{deadline}} - t_{\text{end}}$.

---

## 4. Đặc tả Input chặt chẽ, Ba chốt chặn Input & Cơ chế Điều hướng Chéo `[PIC: Khôi & Lâm]`

### 4.1. Các nhóm Input theo vòng đời xếp lịch `[PIC: Khôi (1-2) | Lâm (3-4)]`
1. **Input gửi yêu cầu tại khung Trợ lý AI ([`POST /api/v1/assistant/understand`](routers/assistant.py)):**
   * Header bắt buộc: `Authorization: Bearer <jwt_token>` (`HTTP 401` nếu thiếu/sai).
   * JSON Body (`UnderstandRequest`): `prompt` (`1..2000` ký tự), `reschedule_proposal_id` (`int | None`), `target_slot_indices` (`list[int] | None`, giữ nguyên các block không chọn kèm đệm nghỉ `min_break_minutes`), và `reset_context` (`bool`).
2. **Input dọn ngữ cảnh hội thoại ([`POST /api/v1/assistant/reset`](routers/assistant.py)):**
   * Xóa bản ghi `PendingClarification` của `current_user.id` và chuyển các `Proposal` đang `PROPOSED` sang `ABANDONED`. *(Ghi chú: Endpoint cũ `/api/v1/assistant/index-file` đã được gỡ bỏ cùng với chỉ mục vector cá nhân.)*
3. **Input phản hồi trên Thẻ Đề xuất (`Proposal` Action APIs - [`routers/proposals.py`](routers/proposals.py)):**
   * `GET /api/v1/proposals` & `GET /api/v1/proposals/{proposal_id}`: Liệt kê các `Proposal` đang `PROPOSED` hoặc đồng bộ trạng thái đề xuất hiện tại (kèm `task_priority` và `task_deadline`).
   * `POST /api/v1/proposals/abandon-pending`: Đóng toàn bộ các `Proposal` đang `PROPOSED` của người dùng hiện tại sang `ABANDONED` (gọi khi thoát khỏi chế độ Weekly Calendar Draft Preview bằng nút `Close` hoặc Back `<-` để không còn khối mờ `SUGGESTED` trên lịch chính).
   * `PATCH /api/v1/proposals/{proposal_id}`: Sửa trực tiếp `title`, `duration_minutes`, `start_time`, `end_time` trên một `Proposal` đang `PROPOSED` không cần gọi AI (kiểm tra `_require_live_task`, `_is_past(..., now=...)`, và **chặn `HTTP 422` nếu `new_end` vượt quá `23:59:59 +07:00` của `task.deadline`**).
   * `POST /api/v1/proposals/{proposal_id}/request-slot`: Nhận khung giờ cụ thể do người dùng chọn (kèm tùy chọn `target_slot_indices`), kiểm tra `_require_live_task`, `_is_past`, xung đột lịch, khối giữ nguyên và giờ ngủ rồi sinh `Proposal` mới thay thế.
   * `POST /api/v1/proposals/{proposal_id}/unsplit`: Gộp một đề xuất chia nhiều khối thành **1 block liên tục duy nhất** (`<= 720` phút, tương ứng nút `"Keep as 1 continuous block"`) mà không đổi cấu hình `max_block_minutes` mặc định (trả `HTTP 409` nếu lịch không đủ chỗ).
   * `POST /api/v1/proposals/{proposal_id}/confirm` (`Algo 5`), `POST /api/v1/proposals/{proposal_id}/reject`, `POST /api/v1/proposals/manual`.
4. **Tạo sự kiện lặp thủ công, Khóa Chương trình học & Hàng đợi Ưu tiên (`Algo 6`, `routers/events.py`, `routers/tasks.py`):**
   * **Sự kiện lặp thủ công (`POST /api/v1/events`):** Hỗ trợ `recurrence_rule` (`daily`, `weekdays`, `weekends`, `weekly`, `monthly`, `yearly` kết hợp `recurrence_end_date` tối đa `365` ngày). Nếu trùng lịch trong chuỗi, trả `HTTP 409` (`detail.code = "RECURRENCE_CONFLICTS"`) kèm từng ngày trùng và cờ `can_override` (`False` khi đụng `CLASS`/`EXAM`) để FE xử lý qua `RecurrenceConflictModal` (`Skip` / `Override`) và gửi lại `conflict_resolutions`.
   * **Khóa chuyển Chương trình học (`study_program_locked`):** `CLC` / `DAI_TRA` cho phép sửa 1 lần nếu chọn nhầm lúc đăng ký/OAuth; sau đó khóa cố định (`HTTP 409` trên BE và khóa nút `Program` trên FE).
   * **Hàng đợi Ưu tiên (`Algo 6` - `Priority Tasks Queue`):**
     * Chỉ hiển thị và xử lý các `Task` được đưa chủ động vào backlog (`is_queued = True`, `status = PENDING`), cô lập hoàn toàn khỏi bản nháp chat (`is_queued = False`).
     * Khi tạo qua `POST /api/v1/tasks`: không dùng AI đoán mức ưu tiên; người dùng chọn trực tiếp `priority` (`1 = High`, `2 = Medium`, `3 = Low`, mặc định `Low` -> `PrioritySource.DEFAULT`/`USER`) và tùy chọn `deadline` (`date | None`).
     * `PATCH /api/v1/tasks/{task_id}` (`TaskUpdate`) hỗ trợ cập nhật hoặc xóa (`deadline = null`) độc lập hoặc đồng thời với `priority`.
     * Khi bấm `AUTO-SCHEDULE ALL` (`POST /api/v1/tasks/schedule`): sắp xếp theo `(priority ASC, deadline IS NULL ASC, deadline ASC, created_at ASC, id ASC)` rồi tìm khung giờ trống tuần tự trước `deadline` (nếu có). Thay vì popup checkbox text, giao diện mở thẳng **Weekly Calendar Draft Preview** hiển thị tuần đầu tiên có draft; người dùng bấm từng khối nháp mở `SuggestedProposalActionModal` (hiển thị chỉ đọc `Priority | Deadline`, hỗ trợ `Move Draft` / `Add to Calendar` / `Remove`), bấm `Confirm All` để lưu toàn bộ, hoặc bấm `Close`/Back `<-` để hủy các draft chưa chốt qua `POST /api/v1/proposals/abandon-pending`.

### 4.2. Ba chốt chặn kiểm tra tính đầy đủ và trung thực của Input `[PIC: Khôi]`
* **Chốt chặn 1 - Kiểm tra biên cú pháp & Khử nhiễu:** Giới hạn độ dài chuỗi, làm sạch chuỗi (`sanitize_prompt`), chuẩn hóa tiếng Việt không dấu/teencode (`normalize_text`), giữ nguyên 6 từ tiếng Anh dễ nhầm với teencode (`gap`, `hop`, `lam`, `vs`, `bai`, `hoc`) trong `_AMBIGUOUS_ENGLISH_TOKENS` ([`services/normalizer.py`](services/normalizer.py)) khi câu không có ngữ cảnh tiếng Việt, không đổi `"k"` đứng sau chữ số (ví dụ `"50k"`) thành `"không"`, và dùng `_TOI_AS_ME` để khôi phục `"cho toi"` / `"giup toi"` thành `"cho tôi"` / `"giúp tôi"` trừ trường hợp ngay sau đó là mốc ngày hoặc giờ (như `"cho toi mai"`).
* **Chốt chặn 2 - Khóa Schema JSON & Đối chiếu chữ gốc (`Literal-Text Guards`):**
  * Ép đầu ra khớp `NluResult` (`duration_minutes` thuộc `15..720`, `priority` thuộc `1..3`).
  * Hỗ trợ cả cụm thời lượng tự nhiên tiếng Anh/Việt qua `_extract_casual_duration` ([`services/nlu.py#L205-L305`](services/nlu.py#L205-L305), ví dụ `"one and a half hr"`, `"half an hour"`, `"hai tiếng rưỡi"`, `"nửa tiếng"`). Nếu câu gốc không có cụm chỉ thời lượng (`_DURATION_RE` / `_DURATION_RANGE_RE` / casual duration) mà LLM tự điền `duration_minutes`, hệ thống xóa về `None`.
  * Chỉ chấp nhận `date_hint` và `deadline_hint` khi cụm từ ngày tháng đó xuất hiện nguyên văn trong câu gốc (hỗ trợ cả tiếng Việt, tiếng Anh như `Friday`, `November 27`, và định dạng `YYYY-MM-DD`). Riêng `deadline_hint` bắt buộc phải có từ khóa chỉ hạn chót (`_DEADLINE_CUE_RE`), loại từ chỉ buổi và tránh nhân đôi một cụm ngày đơn lẻ thành cả `date_hint` lẫn `deadline_hint` trừ khi cụm đó xuất hiện từ 2 lần trở lên (`_count_literal_phrase_in_prompt`, [`services/nlu.py#L759-L766`](services/nlu.py#L759-L766)).
  * Khóa đối chiếu chữ gốc cho tiêu đề, độ ưu tiên và buổi trong ngày: `_title_grounded_in_prompt` ([`services/nlu.py#L699-L706`](services/nlu.py#L699-L706)) loại tiêu đề do LLM tự bịa không có token nào trong prompt; `_PRIORITY_CUE_WORDS_FOLDED` ([`services/nlu.py#L794-L801`](services/nlu.py#L794-L801)) xóa `priority` nếu câu gốc không có từ khóa ưu tiên/gấp; `_prompt_supports_tod` và `_NEGATION_FOLDED` ([`services/nlu.py#L686-L696, L802-L821`](services/nlu.py#L686-L696)) loại bỏ `preferred_time_of_day` / `avoid_time_of_day` bịa đặt khi thiếu từ khóa buổi hoặc từ phủ định.
  * Bộ phân tích khung giờ `parse_clock_constraint` ([`services/nlu.py#L367-L394`](services/nlu.py#L367-L394)) hỗ trợ cả ràng buộc giờ một phía (`"after 3pm"` / `"sau 3h"` -> `15:00..23:00`, `"before 5pm"` -> `06:00..17:00`, `"at 4pm"` -> `16:00..23:00`) bên cạnh khoảng hai phía.
* **Chốt chặn 3 - Cổng yêu cầu làm rõ (`Clarification Gate`) & Điều hướng chéo (`Cross-Tab Redirect Gate`):**
  * Nếu `intent == "query_schedule"` và câu hỏi không nằm trong chuỗi đang đổi lịch (`PendingClarification`): trả `message` nhắc chuyển sang trang Search kèm `redirect_target = "search_home"` và `redirect_button_label = "Search"`. Với các câu nối ngắn trong luồng đổi lịch (ví dụ `"later"`, `"tomorrow afternoon"`, `"after 3pm"` hoặc đổi tên công việc), `_RESCHEDULE_SHIFT_CUE_RE` và `_EXPLICIT_QUERY_CUE_RE` ([`routers/assistant.py#L23-L33`](routers/assistant.py#L23-L33), [`routers/assistant.py#L345-L376`](routers/assistant.py#L345-L376), [`routers/assistant.py#L450-L454`](routers/assistant.py#L450-L454)) cứu ý định từ `unknown`/`query_schedule` về lại `reschedule`; nếu người dùng nối câu mơ hồ trong khi đang reschedule, hệ thống hỏi rõ ngày/giờ mới thay vì điều hướng sang Search.
  * Nếu `intent == "schedule_task"` nhưng thiếu `title`, thiếu `duration_minutes`, chỉ có khoảng giờ trần (`"9am - 11am"` -> `intent="unknown"`, `needs_clarification=True`, `fallback_mode=False`, [`services/nlu.py#L938-L991`](services/nlu.py#L938-L991)), hoặc ngày tháng mơ hồ: bật `needs_clarification = True` kèm `clarification_question` cụ thể bằng tiếng Anh và lưu ngữ cảnh vào `PendingClarification.context_json` (gồm cả `reschedule_proposal_id`, `window_start`, `window_end`, `requested_start`, `requested_end`, `title`, `duration_minutes`, `intent`, `original_prompt` tại [`routers/assistant.py#L188-L217`](routers/assistant.py#L188-L217) và [`routers/assistant.py#L325-L329`](routers/assistant.py#L325-L329)). Khi người dùng gõ lệnh hủy (`cancel`, `hủy`, `thôi`...), hệ thống xóa ngữ cảnh chờ ngay mà không gọi LLM; khi LLM khỏe trả `unknown` nhưng prompt chỉ có thời lượng hoặc động từ xếp lịch, tầng NLU thăng cấp sang `schedule_task` thay vì rơi sang Fallback.

### 4.3. Cây phân loại 5 loại sự kiện (`EventKind`) và Luồng xử lý khi thiếu trường quan trọng `[PIC: Khôi & Lâm]`

Trong `models.py`, hệ thống có 5 loại sự kiện `CLASS`, `EXAM`, `DEADLINE`, `EVENT`, `TASK`, nhưng khung chat AI chỉ tạo được việc linh hoạt `TASK`, 4 cái `EVENT` `CLASS`, `EXAM`, `DEADLINE` đều có điểm chung là có lịch cố định, trong khi gửi yêu cầu xếp lịch trong khung chat AI sẽ gửi request đến AI và chạy thuật toán tìm giờ trống. Một việc đã có giờ cố định mà user phải tuân theo (vd lịch thi cuối kỳ) thì có cần tìm thời gian trống để nhét việc vào nữa không? Nên 4 cái kia có lịch cố định chỉ tạo được qua "Add Event" ở giao diện lịch chính.

```text
[Prompt tại khung chat AI Assistant] -> NLU trích xuất các cụm từ rồi điền vào NluResult + đối chiếu chữ gốc (_finalize)
|
|-- 1. TASK (Việc cần làm linh hoạt - loại chính mà khung chat AI tạo mới)
|   |-- Đủ duration_minutes + mốc ngày rõ (hoặc bỏ trống ngày -> mặc định 7 ngày tới)
|   |   -> Tìm slot tốt nhất -> Tạo Proposal (PROPOSED) -> Confirm -> Event(kind=TASK)
|   |-- Thiếu duration_minutes
|   |   -> Lưu PendingClarification (10 phút) -> Hỏi lại thời lượng -> Chờ lượt trả lời kế tiếp
|   |      Quá 10p thì bản ghi PendingClarification sẽ bị xóa, và cuộc hỏi làm rõ cũ đã hết hạn. 
|   |      Khi đó user vẫn chat bình thường, chỉ là câu mới gửi lên sẽ được xử lý như một yêu cầu mới hoàn toàn 
|   |      chứ không nối vào câu dở dang của hơn 10 phút trước nữa.
|   |-- Có cụm ngày mơ hồ (_VAGUE: "sắp tới", "lúc nào rảnh", ...)
|   |   -> Lưu PendingClarification (10 phút) -> Hỏi lại ngày cụ thể -> Chờ lượt trả lời kế tiếp
|   |-- Có giờ cụ thể nhưng thiếu tên hoạt động
|       -> Không mở Fallback -> Bật needs_clarification hỏi lại hoạt động ("What activity would you like to schedule?")
|
|-- 2. EVENT (Sự kiện cá nhân có khung giờ cố định)
|   |-- Khung chat KHÔNG tạo mới (tạo qua Calendar)
|   |-- Vai trò trong chat: Ràng buộc cứng (is_hard=True) khi quét khoảng trống
|
|-- 3. DEADLINE (Mốc hạn chót có start_time == end_time)
|   |-- Khung chat KHÔNG tạo Event(kind=DEADLINE) độc lập (việc tạo deadline riêng làm qua Calendar/Import)
|   |-- Trong khung chat, deadline_hint là ràng buộc cận trên cho TASK cần làm trước hạn
|       |-- Đủ duration_minutes + deadline_hint -> Khóa window_end <= deadline -> Xếp TASK trước hạn
|       |-- Chỉ nêu hạn chót, thiếu duration_minutes làm bài -> Hỏi lại thời lượng (PendingClarification)
|
|-- 4. CLASS (Lịch học định kỳ từ thời khóa biểu)
|   |-- Khung chat KHÔNG tạo mới (chỉ tạo qua Import thời khóa biểu / Academic Profile)
|   |-- Vai trò trong chat: Ràng buộc cứng (is_hard=True) khi quét khoảng trống
|   |-- Nếu user gõ câu hỏi về lịch học vào khung chat -> Cross-Tab Redirect sang tab Search
|
\-- 5. EXAM (Lịch thi cố định)
    |-- Khung chat KHÔNG tạo mới (tạo qua Calendar hoặc Import lịch thi)
    |-- Vai trò trong chat: Ràng buộc cứng (is_hard=True) khi quét khoảng trống
    |-- Nếu user gõ câu hỏi về lịch thi vào khung chat -> Cross-Tab Redirect sang tab Search
```

---

## 5. Quy trình xử lý bên trong (5 bước End-to-End) `[PIC: Khôi (Bước 1-2) | Lâm (Bước 3-5)]`

1. **Bước 1 - Quản lý Ngữ cảnh, Hủy trì hoãn & Bộ nhớ Từ chối (Clarification TTL, Deferred Abandonment & Rejection Memory):**
   * Nếu `reset_context = True` hoặc chuyển sang chủ đề mới (`is_new_topic`, [`routers/assistant.py`](routers/assistant.py)): xóa `PendingClarification` cũ. Hàm [`abandon_pending_proposals`](database.py#L198-L213) chỉ đóng các đề xuất đang `PROPOSED` sang `ABANDONED` **sau khi tầng NLU xác nhận ý định xếp lịch mới (`schedule_task`) hoặc người dùng hủy/reset tường minh**, tuyệt đối không hủy thẻ cũ khi câu bị phân loại sang `query_schedule` hoặc `unknown`.
   * Khi người dùng đang có đề xuất `PROPOSED` mở và nhắn câu điều chỉnh ngắn (ngày, giờ, buổi, thời lượng hoặc cụm chuyển giờ như `_IMPLICIT_ADJUST_CUE_RE`) mà không bấm `Reschedule`, hệ thống giữ nguyên thẻ đề xuất hiện tại (`abandoned_proposals = 0`, không điều hướng sang Search) và nhắc bấm nút `Reschedule` trên thẻ.
   * Nếu là câu trả lời nối tiếp trong hạn 10 phút: ghép `original_prompt` với câu mới và kế thừa ngữ cảnh còn giữ (kể cả trạng thái đang `reschedule_proposal_id`).
   * Nếu là yêu cầu xếp lại (`reschedule_proposal_id` khác `None`): xác thực đề xuất cha đang ở trạng thái `PROPOSED` (nếu không, trả `HTTP 409`), sau đó trong `create_proposal` truy vấn chuỗi đề xuất cha-con (`_ancestor_slots`) để đưa toàn bộ các khung giờ đã từ chối/đổi lịch của cùng công việc vào danh sách loại trừ `excluded_slots`.
2. **Bước 2 - Trích xuất NLU & Quy đổi Cửa sổ Thời gian - Hạn chót (`Algo 1`):**
   * Gọi `understand_prompt` qua hàng đợi FIFO `broker` tới `vLLM` (`QUEUE_MAX_WAIT_SECONDS` cấu hình qua `INFERENCE_QUEUE_MAX_WAIT_SECONDS` mặc định `1.0s` + timeout AI `3.0s`, chỉ retry JSON khi quỹ thời gian còn `> 0.25s`, [`services/nlu.py`](services/nlu.py)).
   * Quy đổi `date_hint` sang `[window_start, window_end]` (`+07:00`; mặc định 7 ngày tới nếu `date_hint is None`) và khóa cận trên `window_end = min(window_end, deadline)` khi có `deadline_hint`, đồng thời tách `requested_start/requested_end` (hỗ trợ cả `between ... and ...`, `am/pm` và ràng buộc một phía).
3. **Bước 3 - Kiểm tra Xung đột, Quét Giờ trống (`Algo 2`), Chấm điểm (`Algo 3`) & Chia khối (`Algo 4`) (`services/proposals.py`):**
   * Gọi [`find_user_free_slots`](services/search_engine.py) (`Algo 2`, `< 200ms`) trừ lịch học/thi/sự kiện, giờ ngủ, khoảng nghỉ đệm `min_break_minutes` và `excluded_slots`, căn lưới `15` phút.
   * Nếu người dùng chỉ định khung giờ cụ thể (`explicit_clock`), kiểm tra trùng cứng (nếu bận thì báo tối đa 3 sự kiện trùng qua `_describe_clashes`); nếu trống, `_pick_slot` hỗ trợ đặt cả công việc ngắn nằm lọt bên trong cửa sổ rộng và xếp hạng bằng `score_candidate_35` (`Algo 3`); nếu thời lượng vượt `max_block_minutes`, `_clip_gaps_to_clock_window` cắt khoảng trống rồi gọi `split_task` (`Algo 4`).
   * Nếu không có khung giờ cố định, `create_proposal` gọi `_compute_daily_busy_minutes`, rồi `_pick_slot` chấm mọi ứng viên bằng `score_candidate_35` (`Algo 3`); nếu vượt `max_block_minutes` hoặc thiếu khoảng liền mạch (và chưa bấm `Keep 1 Block`), gọi `split_task` (`Algo 4`). Khi `date_assumed = True`, `rationale` ghi rõ hệ thống đã chọn khung tối ưu trong 7 ngày tới. Các `Task` đã có đề xuất cuối `REJECTED`/`RESCHEDULED` bị bỏ qua trong `schedule_pending_tasks`; mọi thao tác đề xuất kiểm tra `_require_live_task` và `_is_past`. Sau đó lưu `Task (PENDING, is_queued=False)` + `Proposal (PROPOSED)` (chuyển đề xuất cha sang `RESCHEDULED` nếu đang reschedule).
4. **Bước 4 - Xử lý Nhánh Sự cố AI (`Fallback` tái sử dụng `Algo 2`, `Algo 4`, `Algo 3`):**
   * Nếu `vLLM` quá hạn 3 giây, hết giờ chờ hàng đợi (`QueueWaitTimeout`) hoặc lỗi định dạng, ghi `AiErrorLog` và chạy `rule_based_understand` (đã mở rộng `_COMMON_ACTIVITY_VERB_RE` song ngữ). Nếu `needs_clarification = True` (ví dụ có tên việc nhưng thiếu thời lượng), hỏi lại trước. Khi đủ thông tin xếp lịch, chạy `Algo 2` (`find_user_free_slots`):
     * Nếu `duration > max_block_minutes`: chạy thẳng `create_proposal` (`Algo 4` `split_task`) để trả luôn thẻ `Proposal` chia khối (`fallback_mode = true`).
     * Ngược lại (`duration <= max_block_minutes`): cắt slot 15 phút, dùng `Algo 3` (`score_candidate_35`) chấm điểm và gắn nhãn lý do `_build_slot_reason_tags` (`reason_tags`, giới hạn `limit = 20`) để `ManualFallbackModal` hiển thị danh sách đã xếp hạng theo ngày cùng nút `Pick Time Manually`.
5. **Bước 5 - Xác nhận Đề xuất (`Algo 5` - Human-in-the-Loop Commit):**
   * Khi bấm `Confirm`, gọi `lock_user_calendar` lấy khóa hàng theo người dùng (`FOR UPDATE`), kiểm tra `_require_live_task`, `_is_past(..., now=...)` và `check_hard_conflict`; nếu hợp lệ, tạo `Event (source = AI_CREATED)` + `Reminder` mặc định (`event_id` làm khóa chính, `offset_minutes = 30`, `CHECK 0..10080`) và cập nhật `Proposal -> CONFIRMED`, `Task -> SCHEDULED`.

---

## 6. Đặc tả Output tương ứng cho từng Kịch bản `[PIC: Khôi & Lâm]`
1. **Kịch bản 1 - Đề xuất xếp lịch thành công (`HTTP 200 OK`):** Trả `nlu` (`fallback_mode = False`, `needs_clarification = False`), đối tượng `proposal` (`ProposalOut` tại [`routers/proposals.py`](routers/proposals.py) gồm `12` trường: `id`, `task_id`, `parent_id`, `task_title`, `duration_minutes`, `start_time` `+07:00`, `end_time` `+07:00`, `rationale`, `status = "PROPOSED"`, `extra_slots`, `task_priority`, `task_deadline`) và `abandoned_proposals`. Trường `rationale` do BE (`services/proposals.py`) sinh tự động trên mọi `Proposal` để nêu rõ lý do chọn giờ hoặc lý do tách khối (`extra_slots` khác rỗng).
2. **Kịch bản 2 - Điều hướng chéo sang trang Tìm kiếm (`HTTP 200 OK`):** Khi `nlu.intent == "query_schedule"`, trả `message` nhắc chuyển tab bằng tiếng Anh, `redirect_target = "search_home"` và `redirect_button_label = "Search"`.
3. **Kịch bản 3 - Thiếu thông tin hoặc Lệnh hủy (`HTTP 200 OK`):** Nếu thiếu thông tin, trả `nlu` với `needs_clarification = True`, `clarification_question` cụ thể bằng tiếng Anh và `proposal = None`. Nếu hủy hội thoại, trả `intent = "unknown"`, `message = "Clarification cancelled."`.
4. **Kịch bản 4 - Chuyển sang chế độ Fallback (`HTTP 200 OK`):** Với ý định xếp lịch, trả `nlu` từ quy tắc (`fallback_mode = True`), `message` báo chuyển chế độ chọn trực tiếp bằng tiếng Anh, kèm `proposal` chia khối (nếu `duration > max_block_minutes`) hoặc danh sách `available_slots` đã chấm điểm 35-pt kèm `reason_tags`.

---

## 7. Công thức Chấm điểm Phương án & Thang Đánh giá Chất lượng AI (`Algo 3`: Rubric 35 Điểm & Ví dụ Minh họa) `[PIC: Lâm (score_candidate_35) & Khôi (đánh giá NLU)]`

### 7.1. Giải thích nguyên lý: Tại sao chấm điểm khung giờ đề xuất cuối cùng dựa trên Prompt gốc lại đánh giá chính xác AI?
Nếu chỉ chấm riêng lẻ đầu ra JSON của mô hình NLU, ta mới chỉ biết mô hình điền đúng bao nhiêu trường từ vựng nhưng không định lượng được mức độ ảnh hưởng của một lỗi trích xuất lên lịch trình thực tế của sinh viên, đồng thời không chứng minh được tính năng xếp lịch của hệ thống tốt hơn việc đặt ngẫu nhiên vào giờ rảnh (Random/First-Fit) bao nhiêu điểm.

Ngược lại, khi dùng công thức đánh giá 35 điểm trong bộ kiểm định QA (cũng chính là hàm `score_candidate_35` chạy trực tiếp trong `_pick_slot` của [`services/proposals.py`](services/proposals.py#L118-L162) lúc gợi ý slot runtime) để chấm **Khung giờ Đề xuất Cuối cùng ($p_i$) đối chiếu trực tiếp với các Ràng buộc Thật trong Câu Prompt Gốc của Người dùng**:
* Thuật toán tìm lịch và chọn slot phía sau là tất định (chạy 1000 lần như nhau nếu cùng đầu vào), nhưng nó phụ thuộc hoàn toàn vào các tham số do AI trích xuất (`duration_minutes`, `deadline`, `priority`, `preferred_time_of_day`, `avoid_time_of_day`).
* Tại runtime, `score_candidate_35` trừ thêm thành phần suy giảm nhẹ theo ngày (`-0.5 * day_offset`) trên cùng thang 35 điểm để tránh bẫy đẩy các công việc ở ngày còn rảnh nhẹ sang cuối tuần chỉ vì cuối tuần có `t_busy = 0`, trong khi vẫn chuyển được việc khỏi những ngày đã quá tải (ví dụ đã bận 6 tiếng/ngày) sang ngày rảnh hơn và tránh cắt vụn khoảng trống (`S_4,packing`).
* Nếu AI trích xuất **đúng 100%** ý người dùng trong prompt gốc, hệ thống nhận đúng ràng buộc và cho ra phương án đạt điểm cao nhất (`30 - 35/35` điểm).
* Nếu AI trích xuất **sai hoặc sót dù chỉ 1 ràng buộc** (ví dụ: câu gốc ghi *"hạn nộp tối thứ 6"* mà AI làm rơi mất `deadline_hint`, hoặc câu gốc ghi *"đừng xếp buổi tối"* mà AI bỏ sót `avoid_time_of_day`), bộ chọn slot phía sau có thể chọn khung giờ rơi vào **sáng Thứ Bảy** (bị nhân `0` điểm vì trễ hạn thật của prompt!) hoặc chọn khung giờ **buổi tối** (mất điểm Mục 1!).

Như vậy, đối chiếu đầu ra cuối cùng với Prompt gốc vừa **chấm trực tiếp độ chính xác hiểu ngôn ngữ của AI**, vừa **đo lường giá trị chất lượng lịch trình đầu cuối**.

### 7.2. Công thức Tổng quát (Tối đa 35 điểm / kịch bản hợp lệ)

$$\text{ScheduleScore}(p_i) = G_{\text{overlap}}(p_i) \times G_{\text{deadline}}(p_i) \times \left( 10 + 10 + S_{1,\text{balance}}(p_i) + S_{2,\text{margin}}(p_i) + S_{4,\text{packing}}(p_i) \right)$$

1. **Hai tiêu chí nền tảng bắt buộc (Mỗi tiêu chí `+10` điểm, đồng thời là cổng nhân cứng $G \in \{0, 1\}$):**
   * **Zero-Overlap (`+10` điểm; $G_{\text{overlap}} \in \{0, 1\}$):** Khung giờ đề xuất không chồng lấn bất kỳ tiết học (`CLASS`), lịch thi (`EXAM`), sự kiện (`EVENT`), công việc đã chốt (`TASK`), không vi phạm giờ ngủ, đảm bảo khoảng nghỉ đệm `min_break_minutes` (`15` phút) và không lặp lại khung giờ đã từ chối (`excluded_slots`). Vi phạm -> $G_{\text{overlap}} = 0$ (toàn phương án nhận `0/35` điểm).
   * **No Missed Deadline (`+10` điểm; $G_{\text{deadline}} \in \{0, 1\}$):** Thời điểm hoàn thành công việc không vượt quá mốc hạn chót thực tế nêu trong câu gốc ($t_{\text{end}} \le t_{\text{deadline}}$). Vi phạm (ví dụ hạn Thứ Sáu nhưng gợi ý sáng Thứ Bảy) -> $G_{\text{deadline}} = 0$ (toàn phương án nhận `0/35` điểm).
2. **Ba tiêu chí tối ưu chất lượng sắp xếp (Kế thừa mục 1, 2, 4; mỗi mục tối đa `+5` điểm):**
   * **Mục 1 - Cân bằng tải trong ngày & Tuân thủ buổi ($S_{1,\text{balance}} \in [0, 5]$):**

     $$S_{1,\text{balance}}(p_i) = 5 \times I_{\text{pref}}(p_i) \times \max\left(0, 1 - \frac{t_{\text{busy}}}{480}\right)$$

     Trong đó $t_{\text{busy}}$ là tổng số phút đã bận sẵn trong ngày chứa khung giờ $p_i$ (trước khi xếp việc mới), ngưỡng tải chuẩn mỗi ngày là `480` phút (8 tiếng); $I_{\text{pref}} = 1$ nếu khung giờ tuân thủ đúng buổi ưu tiên / buổi cần tránh trong câu gốc, và bằng $0$ nếu AI hiểu sai dẫn tới xếp vào buổi người dùng đã cấm.
   * **Mục 2 - Độ an toàn hạn chót & Trọng số ưu tiên ($S_{2,\text{margin}} \in [0, 5]$):**

     $$S_{2,\text{margin}}(p_i) = 5 \times \min\left(1.0, \frac{\Delta t_{\text{margin}}}{24.0}\right)$$

     Với việc có mức ưu tiên cao (`priority = 1` - gấp/ôn thi/sắp nộp), khung giờ hoàn thành trước hạn chót $\Delta t_{\text{margin}} \ge 24$ giờ đạt trọn `+5.0` điểm; nếu xếp sát nút trước hạn chót dưới `24` giờ thì điểm giảm tỷ lệ thuận theo số giờ đệm thực tế.
   * **Mục 4 - Chống phân mảnh lịch trống ($S_{4,\text{packing}} \in [0, 5]$):**
     * Đạt **`+5.0` điểm** nếu công việc được xếp nguyên 1 khối liên tục và đặt sát biên đầu hoặc biên cuối của khoảng trống lớn (khoảng trống còn dư ở đầu/cuối bằng `0` phút hoặc $\ge 60$ phút để tái sử dụng được cho việc khác).
     * Đạt **`+2.5` điểm** nếu đặt lửng lơ ở giữa khoảng trống lớn làm băm nhỏ hai đầu thành các mảnh vụn khó dùng ($0 < \text{khoảng hở hai bên} < 60$ phút).
     * Nhận **`0.0` điểm** nếu tự ý chia cắt công việc thành nhiều mảnh rời rạc khi vẫn còn khoảng trống liên tục đủ dài.

### 7.3. Ví dụ minh họa cách tính điểm trực tiếp (Kịch bản phức tạp đa ràng buộc)

* **Thời điểm hiện tại (`reference_now`):** Sáng Thứ Tư `11/11/2026` lúc `08:00 (+07:00)`.
* **Câu Prompt gốc của sinh viên đưa vào khung Trợ lý AI:**
  > *"Hạn nộp bài tập lớn CTDL là 23:59 thứ sáu tuần này, xếp gấp cho mình 2 tiếng làm bài trong tuần này nhé, đừng xếp vào buổi tối vì tối mình bận việc nhà."*
* **Nhãn chuẩn từ câu Prompt gốc (Ground-Truth Constraints):**
  * Thời lượng yêu cầu: `120` phút (2 tiếng).
  * Độ ưu tiên: `priority = 1` (`"xếp gấp"`).
  * Hạn chót thực tế (`ground_truth_deadline`): Thứ Sáu `13/11/2026` lúc `23:59`.
  * Buổi bị cấm (`avoid_time_of_day`): `"evening"` (cấm từ `18:00` trở đi).
* **Trạng thái lịch hiện tại của sinh viên từ Thứ Tư đến Thứ Bảy:**
  * **Thứ Tư `11/11`:** Đã học chính khóa chỉ **120 phút** (`09:00 - 11:00`). Buổi chiều trống lớn từ `13:00 - 17:00`; buổi tối trống từ `19:00 - 22:00`.
  * **Thứ Sáu `13/11`:** Ngày học rất nặng, đã bận **360 phút** (6 tiếng học từ `07:30 - 11:30` và `13:00 - 15:00`). Cuối buổi chiều còn trống `15:30 - 17:30` (đã tính 15 phút nghỉ đệm).
  * **Thứ Bảy `14/11`:** Trống cả ngày (`00` phút bận).

Hãy chấm điểm trực tiếp **4 trường hợp kết quả đầu ra** để thấy rõ sự khác biệt:

#### Trường hợp 1: AI bóc tách chuẩn xác 100% + Hệ thống chọn phương án tối ưu
* **AI trích xuất:** `duration_minutes = 120`, `priority = 1`, `date_hint = "tuần này"`, `deadline_hint = "thứ sáu"`, `avoid_time_of_day = "evening"`.
* **Khung giờ hệ thống đề xuất ($p_1$):** **Chiều Thứ Tư `11/11` từ `13:00 - 15:00`** (đặt sát biên đầu của khoảng trống `13:00 - 17:00`, chừa lại trọn vẹn `15:00 - 17:00` = 120 phút liên tục cho việc khác).
* **Chấm điểm từng thành phần:**
  1. **Zero-Overlap:** Không đè lên giờ học `09:00 - 11:00`, cách giờ học buổi sáng 2 tiếng (> 15 phút nghỉ đệm) -> **$G_{\text{overlap}} = 1$** (`+10` điểm).
  2. **No Missed Deadline:** Hoàn thành lúc `15:00 Thứ Tư`, trước hạn chót `23:59 Thứ Sáu` -> **$G_{\text{deadline}} = 1$** (`+10` điểm).
  3. **Mục 1 ($S_{1,\text{balance}}$):** Xếp vào buổi chiều (tuân thủ đúng lệnh cấm buổi tối -> $I_{\text{pref}} = 1$). Ngày Thứ Tư chỉ mới bận `120` phút:

     $$S_{1,\text{balance}} = 5 \times 1 \times \left(1 - \frac{120}{480}\right) = 5 \times 0.75 = \mathbf{3.75} \text{ điểm}$$

  4. **Mục 2 ($S_{2,\text{margin}}$):** Hoàn thành lúc `15:00 Thứ Tư`, sớm hơn hạn chót `23:59 Thứ Sáu` tới **`57` giờ** ($\ge 24$ giờ):

     $$S_{2,\text{margin}} = 5 \times \min\left(1.0, \frac{57.0}{24.0}\right) = \mathbf{5.00} \text{ điểm}$$

  5. **Mục 4 ($S_{4,\text{packing}}$):** Xếp liền 1 khối 120 phút sát mép đầu `13:00`, phần dư phía sau còn `120` phút ($\ge 60$ phút) không gây phân mảnh -> **$S_{4,\text{packing}} = \mathbf{5.00}$ điểm**.

  * **Tổng điểm Trường hợp 1:**

    $$\text{ScheduleScore}(p_1) = 1 \times 1 \times (10 + 10 + 3.75 + 5.00 + 5.00) = \mathbf{33.75 / 35} \text{ điểm}$$

#### Trường hợp 2: AI làm sót thông tin phủ định (`avoid_time_of_day = null`)
* **Giả định lỗi của AI:** AI trích xuất đúng hạn Thứ Sáu nhưng quên mất vế *"đừng xếp vào buổi tối"*, dẫn tới gợi ý khung giờ **Tối Thứ Tư `11/11` từ `19:00 - 21:00`**.
* **Chấm điểm:**
  * Không trùng lịch cứng và trước hạn Thứ Sáu -> $G_{\text{overlap}} = 1, G_{\text{deadline}} = 1$ (`20` điểm nền).
  * **Mục 1 ($S_{1,\text{balance}}$):** Vì rơi vào buổi tối trái với ràng buộc thật trong câu gốc của sinh viên -> hệ số tuân thủ buổi **$I_{\text{pref}} = 0$**, kéo $S_{1,\text{balance}} = \mathbf{0.00}$ điểm.
  * **Mục 2 ($S_{2,\text{margin}}$):** Trước hạn 51 giờ -> `+5.00` điểm; **Mục 4 ($S_{4,\text{packing}}$):** Sát biên đầu `19:00` -> `+5.00` điểm.
  * **Tổng điểm Trường hợp 2:** $1 \times 1 \times (10 + 10 + 0.00 + 5.00 + 5.00) = \mathbf{30.00 / 35}$ **điểm** (bị phạt mất 3.75 điểm do lỗi NLU không bắt được phủ định buổi tối).

#### Trường hợp 3: Cách xếp "Quăng đại" vào ngày nặng lịch, sát hạn chót và băm nhỏ khoảng trống
* **Khung giờ giả định ($p_3$):** Xếp vào **Chiều Thứ Sáu `13/11` từ `16:00 - 18:00`** (nằm lửng lơ giữa khoảng trống `15:30 - 18:30`, chừa 2 mảnh vụn 30 phút ở hai đầu, vào ngày đã học 6 tiếng và chỉ cách hạn nộp vài tiếng).
* **Chấm điểm:**
  1. $G_{\text{overlap}} = 1$ (`+10` điểm), $G_{\text{deadline}} = 1$ (`+10` điểm).
  2. **Mục 1 ($S_{1,\text{balance}}$):** Ngày Thứ Sáu đã bận sẵn `360` phút:

     $$S_{1,\text{balance}} = 5 \times 1 \times \left(1 - \frac{360}{480}\right) = 5 \times 0.25 = \mathbf{1.25} \text{ điểm}$$

  3. **Mục 2 ($S_{2,\text{margin}}$):** Làm xong lúc `18:00 Thứ Sáu`, chỉ cách hạn chót `23:59 Thứ Sáu` đúng **`6` giờ**:

     $$S_{2,\text{margin}} = 5 \times \min\left(1.0, \frac{6.0}{24.0}\right) = 5 \times 0.25 = \mathbf{1.25} \text{ điểm}$$

  4. **Mục 4 ($S_{4,\text{packing}}$):** Đặt ở giữa khoảng trống làm dư 2 mảnh 30 phút (< 60 phút) ở hai đầu -> **$S_{4,\text{packing}} = \mathbf{2.50}$ điểm**.
  * **Tổng điểm Trường hợp 3:** $1 \times 1 \times (10 + 10 + 1.25 + 1.25 + 2.50) = \mathbf{25.00 / 35}$ **điểm** (thấp hơn hẳn mức `33.75` điểm của phương án tối ưu).

#### Trường hợp 4: AI làm rơi mất `deadline_hint` khiến hệ thống gợi ý sang sáng Thứ Bảy
* **Giả định lỗi nghiêm trọng của AI:** AI chỉ lấy `date_hint = "tuần này"` mà bỏ sót `deadline_hint = "thứ sáu"`. Thấy Thứ Bảy `14/11` rảnh cả ngày (`busy = 0` phút), hệ thống đề xuất **Sáng Thứ Bảy `14/11` từ `08:00 - 10:00`**.
* **Chấm điểm:**
  * Dù ngày Thứ Bảy rảnh rỗi đạt điểm cân bằng tải và chống phân mảnh tuyệt đối, nhưng $t_{\text{end}} = \text{10:00 Thứ Bảy} > \text{23:59 Thứ Sáu}$ (trễ hạn nộp bài).
  * Chốt chặn cứng **$G_{\text{deadline}}(p_4) = 0$** lập tức kích hoạt:

    $$\text{ScheduleScore}(p_4) = 1 \times 0 \times (10 + 0 + 5.00 + 0.00 + 5.00) = \mathbf{0.00 / 35} \text{ điểm (Loại bỏ)}$$
