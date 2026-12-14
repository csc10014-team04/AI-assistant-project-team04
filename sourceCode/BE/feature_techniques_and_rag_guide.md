# Cẩm nang Kỹ thuật Xử lý Cốt lõi và Chẩn đoán RAG trong Hệ thống Backend

> **Bảng dẫn đọc nhanh theo PIC (dựa trên [`BE_team_task_description.md`](BE_team_task_description.md)):**
> * **`[PIC: Khôi]`:** Phần `1` (trừ ghi chú `parser.py`), Mục `2.1`, `2.2`, Phần `3`, Phần `4`, và mảng bảo mật/kiểm tra xung đột ở Phần `5`.
> * **`[PIC: Lâm]`:** Mục `2.3` (`temporal.py`), `2.4` (`Sort-and-Sweep`), `2.5` (`score_candidate_35`, `excluded_slots`, `split_task`, `InferenceBroker`, vòng đời `Proposal`), và phần khóa giao dịch/hàng đợi ở Phần `5`.
> * **`[PIC: Khôi & Lâm]`:** Phần `5` (tổng hợp toàn vẹn DB) và Phần `6` (nguồn tham chiếu chung).

Tài liệu này hệ thống hóa toàn bộ các kỹ thuật xử lý, thuật toán và công nghệ được áp dụng **trực tiếp trong mã nguồn Backend** của đồ án. Mục tiêu của tài liệu là giải thích bản chất vấn đề, lý do chọn kỹ thuật và cơ chế vận hành tới đúng mức cần thiết để người đọc hiểu rõ cách hệ thống xử lý trước khi đi sâu vào từng dòng code.

---

## Phần 1: Biểu thức Chính quy (Regex) và Tiền xử lý Văn bản `[PIC: Khôi]` *(phần parse file là `[PIC: Lâm]`)*

### 1.1. Biểu thức Chính quy (Regular Expressions) vừa đủ dùng để đọc hiểu mã nguồn

Trong hệ thống này ([services/nlu.py](services/nlu.py), [services/normalizer.py](services/normalizer.py), [services/search_engine.py](services/search_engine.py), [services/temporal.py](services/temporal.py)), Regex được dùng ở 2 việc chính: bóc tách thời lượng/ngày/giờ từ câu tự nhiên và chuẩn hóa teencode/viết tắt. Cần nắm 5 thành phần sau:

1. **Lớp ký tự cơ bản:**
   * `\d`: khớp một chữ số (`0` đến `9`). Ví dụ `\d{1,2}` khớp `8` hoặc `14`.
   * `\w`: khớp ký tự chữ cái, chữ số hoặc gạch dưới (`_`).
   * `\s`: khớp khoảng trắng, tab hoặc xuống dòng.
2. **Định lượng số lần lặp (Quantifiers):**
   * `?`: lặp 0 hoặc 1 lần (tùy chọn).
   * `+`: lặp 1 lần trở lên.
   * `*`: lặp 0 lần trở lên.
   * `{m,n}`: lặp từ `m` đến `n` lần (ví dụ `\d{4}-\d{1,2}-\d{1,2}` khớp ngày chuẩn ISO `2026-11-26`).
3. **Nhóm giữ lại và Nhóm không giữ lại (`(...)` so với `(?:...)`):**
   * `(...)` vừa gom cụm vừa lưu giá trị bắt được để code lấy qua `.group(1)`, `.group(2)`.
   * `(?:...)` chỉ gom cụm để áp dụng phép OR `|` hoặc `?` mà không làm rối chỉ số nhóm. Ví dụ `(?:thứ|thu)\s*(hai|ba|[2-7])` khớp cụm nhưng chỉ lưu phần số/tên thứ ở `.group(1)`.
4. **Ranh giới từ `\b` (Word Boundary):**
   * Khớp vị trí ranh giới giữa một ký tự từ (`\w`) và một ký tự không phải từ (khoảng trắng, dấu câu, đầu/cuối chuỗi).
   * **Ví dụ thực tế trong đồ án:** Trước đây biểu thức `_SEARCH_DATE_RE` thiếu `\b`, khiến một mẫu ngắn khớp nhầm vào bên trong chuỗi dài khác. Khi đặt `\b(...)\b` bao ngoài danh sách mẫu ngày và thứ (ví dụ trong [services/search_engine.py](services/search_engine.py#L268-L274)), hệ thống bảo đảm từ khóa mã môn như `"ctdl"` không bao giờ bị nhận nhầm thành một phần của từ chỉ ngày hay thứ.
5. **Kiểm tra điều kiện xung quanh không tiêu thụ ký tự (Lookaround):**
   * **Negative Lookbehind `(?<!pattern)` (nhìn lùi phủ định):** Khẳng định chuỗi ngay phía trước KHÔNG được khớp `pattern`. Ví dụ trong [services/temporal.py](services/temporal.py#L118), mẫu `(?:^|(?<!\d))(\d{1,2})\s*[/-]\s*(\d{1,2})` giúp sau khi đã xử lý ngày ISO `YYYY-MM-DD`, bộ bắt ngày kiểu `dd/mm` hoặc `dd-mm` không cắt nhầm 2 chữ số cuối năm trong `"2026-12-18"`.
   * **Negative Lookahead `(?!pattern)` (nhìn tới phủ định):** Khẳng định chuỗi ngay phía sau KHÔNG được khớp `pattern`. Ví dụ trong [services/nlu.py](services/nlu.py#L576), mẫu `lịch(?!\s+sự\b(?!\s+kiện))` và `có gì(?!\s+đâu\b)` ngăn bộ phân loại ý định nhận nhầm câu xã giao *"lịch sự"* hoặc *"không có gì đâu"* thành yêu cầu xem lịch trình `query_schedule`.

### 1.2. Chuẩn hóa Unicode (`NFC`, `NFD`) và Gấp dấu tiếng Việt (`fold`)

* **Vấn đề:** Cùng một chữ tiếng Việt có dấu (như chữ `á`) có thể được biểu diễn theo kiểu dựng sẵn (1 mã Unicode - `NFC`) hoặc kiểu tổ hợp (chữ `a` cộng thêm dấu sắc - `NFD`). Nếu không thống nhất, hai chuỗi nhìn giống hệt nhau trên màn hình vẫn so sánh sai khi so khớp.
* **Cách xử lý trong hệ thống:**
  * Tiền xử lý chuẩn hóa đầu vào về `NFC` ([services/normalizer.py](services/normalizer.py#L111)).
  * Khi lập chỉ mục vector và so khớp từ khóa không phân biệt dấu ([services/rag.py](services/rag.py#L95-L98)), hàm `fold()` chuyển chữ thường, đổi `đ` thành `d`, phân rã sang `NFD` rồi lọc bỏ mọi ký tự dấu phụ (`unicodedata.category(c) != "Mn"`). Nhờ vậy `"đồ án"` và `"do an"` sinh ra vector hoàn toàn giống nhau.

### 1.3. Làm sạch Chuỗi Đầu vào & Bảo vệ Ngữ cảnh Tiếng Anh

* **Làm sạch chuỗi đầu vào (`sanitize_prompt` trong [services/privacy.py](services/privacy.py)):** Trước khi văn bản đi vào LLM cục bộ hay ghi log, hệ thống chuẩn hóa Unicode `NFC`, loại bỏ ký tự điều khiển ẩn, gộp khoảng trắng thừa và giới hạn độ dài tối đa `500` ký tự để vừa cửa sổ ngữ cảnh mô hình và tránh làm treo tiến trình AI.
* **Bảo vệ từ tiếng Anh đa nghĩa & đơn vị tiền (`_has_vietnamese_context` trong [services/normalizer.py](services/normalizer.py#L51-L93)):** Một số từ viết tắt teencode tiếng Việt trùng mặt chữ với từ tiếng Anh thông dụng (`gap` - gấp, `vs` - với, `hop` - họp, `lam` - làm, `bai` - bài, `hoc` - học). Hệ thống kiểm tra xem câu có dấu tiếng Việt hoặc từ khóa bối cảnh tiếng Việt hay không; nếu là câu tiếng Anh thuần như *"Mind the gap vs other"*, hệ thống bỏ qua không đổi chữ `"gap"` thành `"gấp"`. Ngoài ra, token `"k"` đứng liền sau chữ số (như `"50k"`) cũng được giữ nguyên để không biến thành `"không"`.

---

## Phần 2: Kỹ thuật Xử lý trong Tính năng Xếp lịch cùng AI (`Scheduling with AI`: `Algo 1` - `Algo 6`) `[PIC: Khôi & Lâm]`

### 2.1. Giới hạn vai trò AI, Few-Shot Prompting và Structured Output (`Feature 1 - Algo 1`) `[PIC: Khôi]`

* **Bản chất LLM:** Mô hình ngôn ngữ lớn (`Meta-Llama-3.1-8B-Instruct-AWQ-INT4` chạy trên `vLLM`) là mô hình dự đoán token tiếp theo. Nó rất mạnh ở khả năng hiểu ngữ nghĩa linh hoạt nhiều cách diễn đạt nhưng có nhược điểm cố hữu là tính toán số học/lịch dương không chính xác và có thể **ảo giác (hallucination)**, tức tự bịa ra dữ liệu nghe hợp lý nhưng sai sự thật.
* **Cách hệ thống kiểm soát ([services/nlu.py](services/nlu.py#L42-L125)):**
  1. **Bounded Role:** AI chỉ làm nhiệm vụ **trích xuất thực thể NLU**, tuyệt đối không tự tìm giờ trống và không được phép ghi vào cơ sở dữ liệu lịch chính thức.
  2. **Few-Shot Prompting + `temperature = 0.0`:** Gắn kèm các cặp câu hỏi - JSON mẫu trong `FEW_SHOT` để định hướng phân biệt giữa xếp lịch (`schedule_task`), hỏi lịch (`query_schedule`), đổi lịch (`reschedule`), xóa (`delete_event`) và câu xã giao (`unknown`), cùng `temperature = 0.0` nghĩa là yêu cầu LLM luôn ưu tiên chọn từ hoặc token có xác suất cao nhất thay vì lấy mẫu ngẫu nhiên (temp cao hơn là tăng tính sáng tạo/đa dạng).
  3. **Structured Output, Retry & Deferred Abandonment:** Yêu cầu `response_format = {"type": "json_object"}` và kiểm tra bằng `Pydantic` (`NluResult`). Nếu JSON vỡ cấu trúc hoặc lệch kiểu dữ liệu, hệ thống từ chối kết quả và tự động thử lại tối đa 1 lần trước khi rơi về bộ quy tắc dự phòng (`rule_based_understand`, có tập động từ hoạt động phổ biến `_COMMON_ACTIVITY_VERB_RE` loại trừ xã giao/câu hỏi). Tại tầng điều phối [`routers/assistant.py`](routers/assistant.py), các đề xuất cũ chỉ chuyển sang `ABANDONED` sau khi NLU xác nhận yêu cầu xếp lịch mới (hoặc hủy/reset), giúp tránh hủy nhầm thẻ đề xuất khi người dùng gõ câu điều chỉnh ngắn hoặc bị nhận nhầm sang `query_schedule`/`unknown`.

### 2.2. Chốt chặn Chống Ảo giác bằng Đối chiếu Chữ gốc (`Literal-Text Guards` - `Feature 1 - Algo 1`) `[PIC: Khôi]`

* AI không được phép điền bừa những trường người dùng chưa nói. Trong [`_finalize`](services/nlu.py#L709-L829) cùng các bộ parser phụ trợ trong [`services/nlu.py`](services/nlu.py):
  * **Thời lượng (`duration_minutes`):** Hỗ trợ cả cụm tự nhiên tiếng Anh/Việt qua `_extract_casual_duration` ([services/nlu.py#L205-L305](services/nlu.py#L205-L305), ví dụ `"one and a half hr"`, `"half an hour"`, `"hai tiếng rưỡi"`, `"nửa tiếng"`). Chỉ nhận khi nằm trong `15..720` phút và câu gốc thực sự chứa cụm chỉ thời lượng; nếu người dùng không nêu thời lượng, hệ thống đặt lại thành `None` để hỏi làm rõ.
  * **Ngày tháng & Hạn chót (`date_hint`, `deadline_hint`):** Giá trị AI trích ra chỉ được giữ lại nếu cụm từ đó xuất hiện nguyên văn trong câu gốc của người dùng (và không nhầm các từ chỉ buổi như `sáng`, `chiều`, `tối`). Riêng `deadline_hint` bắt buộc phải đi kèm từ khóa hạn chót (`_DEADLINE_CUE_RE`), đồng thời tránh nhân đôi một cụm ngày đơn lẻ thành cả `date_hint` và `deadline_hint` trừ khi cụm đó lặp lại từ 2 lần (`_count_literal_phrase_in_prompt`, [services/nlu.py#L759-L766](services/nlu.py#L759-L766)).
  * **Tiêu đề, Mức ưu tiên & Buổi trong ngày:** `_title_grounded_in_prompt` ([services/nlu.py#L699-L706](services/nlu.py#L699-L706)) loại bỏ tiêu đề do LLM tự bịa không có token nào trong prompt; `_PRIORITY_CUE_WORDS_FOLDED` xóa `priority` nếu thiếu từ khóa ưu tiên/gấp; `_prompt_supports_tod` cùng `_NEGATION_FOLDED` ([services/nlu.py#L686-L696, L794-L821](services/nlu.py#L686-L696)) loại bỏ `preferred_time_of_day` / `avoid_time_of_day` không có căn cứ chữ gốc.
  * **Ràng buộc giờ một phía (`parse_clock_constraint`):** Bên cạnh khoảng hai phía (`"9am - 11am"`), bộ parser ([services/nlu.py#L367-L394](services/nlu.py#L367-L394)) còn quy đổi được `"after 3pm"` / `"sau 3h"`, `"before 5pm"`, `"at 4pm"`.

### 2.3. Quy đổi Ngày Tương đối Tất định & Chặn Cận trên Hạn chót (`Feature 1 - Algo 1`) `[PIC: Lâm]` *(phối hợp `_DATE_HINT_RE` & `_finalize` của `[PIC: Khôi]`)*

* Hàm [`resolve_date_hint`](services/temporal.py#L37-L209) biến các chuỗi tự nhiên tiếng Việt và tiếng Anh (*"hôm nay"*, *"ngày mai"*, *"thứ sáu"*, *"tuần sau"*, *"Friday"*, *"2nd of Jan"*, *"3rd of Jan"*, kể cả lỗi gõ số thứ tự như *"2rd of Jan"*, *"2026-12-18"*) thành khoảng ngày `[start, end]` cố định dựa duy nhất vào đồng hồ `reference_now` theo múi giờ `+07:00`.
* Nếu câu vừa có phạm vi tìm lịch (`date_hint = "tuần này"`) vừa có hạn chót (`deadline_hint = "thứ sáu"`), hệ thống áp dụng phép chặn cận trên `window_end = min(window_end, deadline)` để thuật toán tìm slot không bao giờ gợi ý khung giờ trễ hạn.
* Xử lý khi thiếu ngày hoặc chứa cụm thời gian mơ hồ (toàn bộ bằng code tất định, không dùng AI):
  * Trường hợp có cụm mơ hồ (*"lúc nào rảnh"*, *"sắp tới"*, *"vài hôm nữa"*...): Regex `_DATE_HINT_RE` trong [`services/nlu.py`](services/nlu.py#L153-L155) bắt cụm từ (hoặc `LLM` trích nguyên văn từ câu gốc rồi qua chốt chặn `_finalize`), sau đó hàm [`resolve_date_hint`](services/temporal.py#L103-L106) đối chiếu với danh sách hằng `_VAGUE` ([services/temporal.py#L21](services/temporal.py#L21)) để kết luận là mơ hồ và gắn `clarification_question` hỏi lại người dùng chốt ngày. <br>
  Vậy là một cụm có mơ hồ hay không là code deterministic quyết định, nên dù AI tìm ra một cụm và cho rằng là mơ hồ nhưng không nằm trong ds _VAGUE thì vẫn không tính, nếu AI tìm ra mà có trong ds hằng, mà hàm _finalize kiểm lại đúng là có tồn tại cụm đó trong prompt gốc thì okay, có cụm mơ hồ và tiến hành hỏi lại.
   * Lý do không để AI tự đánh giá cụm mơ hồ: Danh sách `_VAGUE` đã phủ các cách nói phổ biến; việc khóa bằng code tất định giúp không phải mở rộng schema JSON hay prompt `FEW_SHOT`, tránh rủi ro mô hình 8B hỏi vặn sai trên các mốc ngày rõ ràng, giữ độ trễ xử lý bằng `0` và chỉ cần bổ sung vào `_VAGUE` nếu muốn mở rộng thêm từ khóa.
  * Trường hợp câu hoàn toàn không nhắc tới ngày (`hint is None`): theo `resolve_date_hint` ([services/temporal.py#L53-L56](services/temporal.py#L53-L56)) là **không hỏi lại**, mà đặt `assumed = True` với cửa sổ mặc định `7` ngày tới (`[today, today + 6 days]`) để hệ thống gợi ý luôn khung giờ trống sớm nhất trong 7 ngày tới, không phải tốn lượt hỏi lại ngày cụ thể, cứ đưa ra khung rảnh sớm nhất, nếu user không thích thì user tự reschedule và thêm ngày cụ thể vào.


### 2.4. Thuật toán Tìm Khung giờ Trống Sort-and-Sweep ($O(N \log N)$) & Kiểm tra Xung đột (`Feature 1 - Algo 2`) `[PIC: Lâm]`

* Thay vì kiểm tra từng ô thời gian (lãng phí khi khoảng tìm kiếm dài nhiều tuần), hàm [`find_free_slots`](services/search_engine.py#L1711-L1785) dùng kỹ thuật quét đoạn (Sort-and-Sweep / Merge Intervals):
  1. Thu thập mọi sự kiện chiếm thời gian (tức bỏ qua deadline vì deadline là thời điểm, không phải khoảng thời gian), mở rộng hai đầu thêm khoảng nghỉ đệm `min_break_minutes`, và sinh các đoạn giờ ngủ hằng đêm (`_build_sleep_intervals`).
  2. Sắp xếp toàn bộ khoảng bận tăng dần theo thời điểm bắt đầu ($O(N \log N)$) rồi gộp các đoạn giao nhau hoặc liền kề thành danh sách khoảng bận không chồng lấn.
  3. Quét tuyến tính phần bù giữa `[window_start, window_end]` và danh sách đã gộp, làm tròn đầu khoảng trống lên và cuối khoảng trống xuống theo lưới bước `15` phút (`slot_step_minutes = 15`). Chỉ giữ lại các khoảng trống có độ dài lớn hơn hoặc bằng `duration_minutes`.

Minh họa:
```text
TRỤC GIỜ : 08:00   08:45  09:00  09:30  09:45  10:00  10:15  10:45  11:00         13:00

             |-------|------|------|------|------|------|------|------|-------------|
             |                                                                      |
1. Lịch gốc  |              [======|======|======]          (Gốc: 09:00 - 10:00)    |
   + Đệm 15p |       [=============|=============]          (Đệm: 08:45 - 10:15)    |

             |                                                                      |
             |                     |      [======|======|======]  (Gốc: 09:45-10:45)|
             |                     [=============|=============]  (Đệm: 09:30-11:00)|
             |                      \___________/                                   |
             |                       (Chồng lấn)                                    |
             |                            |                                         |
2. Gộp bận   |                            v                                         |
   (Merge)   |       [================================================]             |

             |       08:45                                        11:00             |
             |                                                                      |
3. Quét trống| \___/                                                    \_________/ |
   (Sweep)   | 08:00-08:45                                              11:00-13:00 |

             |  (45 phút)                                               (120 phút)  |
             |     |                                                         |      |
             |     v                                                         v      |
4. Kết quả   |  [NHẬN]                                                    [NHẬN]    |
  (>= 45p)   | (Đủ 45p)                                                  (Đủ 120p)  |
```


### 2.5. Chấm điểm (`Algo 3`), Chia khối (`Algo 4`), Commit (`Algo 5`), Hàng đợi Ưu tiên (`Algo 6`) & Hàng đợi FIFO `[PIC: Lâm]`

* **Chọn khung giờ tối ưu theo thang 35 điểm (`Algo 3`) & Khung giờ rộng ([services/proposals.py](services/proposals.py)):** Hàm `_pick_slot` trượt bước `15` phút trong các khoảng trống khả dụng và dùng trực tiếp `score_candidate_35` chấm đồng thời 4 yếu tố: tuân thủ buổi mong muốn (`preferred_time_of_day`) / né buổi cần tránh (`avoid_time_of_day`), cân bằng tải ngày (`S1_balance`), khoảng đệm trước `deadline` (`S2_margin`), và chống phân mảnh khoảng trống (`S4_packing`, ưu tiên đặt sát mép đầu/cuối `gap`), kèm suy giảm `-0.5 * day_offset`. Khi nêu cửa sổ rộng (như *"từ 2pm đến 5pm trong 1 tiếng"*), `_pick_slot` tìm khối lọt trong `[want_start, want_end]`.

* **Bộ nhớ Từ chối (`excluded_slots`):** Khi bấm `Reschedule`, hệ thống truy ngược `parent_id` cắt bỏ các khung giờ vừa từ chối ra khỏi khoảng trống. Nếu người dùng nêu rõ giờ cụ thể (`requested_start`/`requested_end`), `_filter_ancestor_excluded` bỏ lọc các slot trùng khoảng giờ tường minh đó.

* **Chia nhỏ Việc dài (`Algo 4` `split_task`), Ghi đè 1 khối (`unsplit_proposal`) & Tái sử dụng `Algo 3`/`Algo 4` ở Fallback:** Nếu thời lượng vượt `max_block_minutes` (mặc định `180` phút) hoặc không có khoảng liền mạch đủ dài, `split_task` chia nhỏ (tối thiểu `30` phút/khối, tối đa `6` mảnh, chừa `min_break_minutes`) và lưu vào `extra_slots_json`. Ngay cả khi AI bận (`fallback_mode = True`), hệ thống vẫn chạy `Algo 2`: nếu `duration > max_block_minutes`, chạy `Algo 4` trả thẻ `Proposal` chia khối; ngược lại (`duration <= max_block_minutes`), chạy `Algo 3` (`score_candidate_35`) chấm điểm và gắn `reason_tags` (giới hạn `20` slot) để `ManualFallbackModal` hiển thị danh sách có nhãn lý do kèm `Pick Time Manually`. Với ngoại lệ cần liền mạch, nút `"Keep as 1 continuous block"` (`POST /api/v1/proposals/{id}/unsplit`) tìm 1 khối liên tục (`<= 720` phút) cho riêng đề xuất hiện tại mà không đổi `max_block_minutes`.

* **Chỉnh sửa Đề xuất có nhiều khối (`slots`):** Giao diện `Edit Proposal` cho tick từng block (`target_slot_indices`), giữ nguyên block không tick kèm `min_break_minutes`. Chỉ khi đúng `1` slot được chọn mới mở chỉnh `Date / Start Time / End Time` (`request-slot` + khóa ngày quá khứ + **chặn `HTTP 422` trên `PATCH /proposals/{id}` nếu vượt `task.deadline`**); khi chọn `>= 2` slot hoặc `0` slot thì khóa 3 ô thời gian để tránh ghi đè sai lên nhiều khối tách rời.

* **Hàng đợi FIFO `InferenceBroker` ([services/inference_queue.py](services/inference_queue.py)):** Dùng hàng đợi vé `deque` + `threading.Condition` bảo đảm mỗi thời điểm chỉ 1 yêu cầu gọi mô hình cục bộ; quá `1.0s` chờ hàng sẽ ngắt kịp thời để chuyển sang Fallback.

* **Human-in-the-Loop Commit (`Algo 5`):** Đề xuất nháp chỉ ở bảng `proposals` (`PROPOSED`). Khi bấm `Confirm`, `lock_user_calendar` + `check_hard_conflict` kiểm tra trùng lần cuối rồi mới chuyển sang `CONFIRMED`, tạo `Event (AI_CREATED)` và `Reminder` (`event_id` làm khóa chính, `CHECK offset_minutes BETWEEN 0 AND 10080`). Chat drafts luôn gắn `Task.is_queued = False`.

* **Hàng đợi Ưu tiên Backlog & Weekly Draft Preview (`Algo 6`, `routers/tasks.py`):** Backlog chỉ chứa `Task(is_queued = True, status = PENDING)`, không dùng AI suy đoán priority (người dùng chọn `High`/`Medium`/`Low`, tùy chọn `deadline` với `PATCH /tasks/{id}` hỗ trợ sửa/xóa độc lập). `sort_queue` sắp theo `(priority ASC, deadline IS NULL ASC, deadline ASC, created_at ASC, id ASC)` và xếp tuần tự vào Weekly Calendar Draft Preview (`SuggestedProposalActionModal`: `Move Draft` / `Add to Calendar` / `Remove`; thoát Preview bấm `Close` hoặc Back `<-` gọi `POST /api/v1/proposals/abandon-pending`).

* **Sự kiện Lặp Thủ công & Khóa Chương trình học:** `POST /events` hỗ trợ `recurrence_rule` (tối đa 1 năm) và trả `409 RECURRENCE_CONFLICTS` chi tiết từng ngày (`can_override = False` nếu đụng `CLASS`/`EXAM`). `UserPreference.study_program_locked` khóa `CLC`/`DAI_TRA` sau lần đổi đầu tiên.

---

## Phần 3: Kỹ thuật Xử lý trong Tính năng Tìm kiếm Thông tin (`Information Searching`: `Feature 2 - Algo 2` - `[Nhánh 1: Personal Schedule Query]`) `[PIC: Khôi]`

### 3.1. Tìm kiếm Lai (Hybrid SQL + Vector Search) và Tư duy Không dùng LLM (`[Nhánh 1]`)

* **Vì sao `[Nhánh 1: Personal Schedule Query]` không gọi LLM?** Câu trả lời cho *"tuần sau mình thi môn gì"* phải chính xác tuyệt đối 100% theo dữ liệu thực trong DB. Nếu đưa cho LLM tự tóm tắt danh sách lịch, LLM có thể bỏ sót hoặc nhìn nhầm giờ/phòng. Vì vậy luồng Schedule Search dừng hẳn ở bước xếp hạng Vector rồi trả thẻ sự kiện có cấu trúc từ MySQL.
* **Thứ tự 2 pha ([services/search_engine.py](services/search_engine.py)):**
  1. **Pha SQL (Lọc cứng trước):** Truy vấn ngay những sự kiện thuộc đúng `owner_id`, chưa bị xóa mềm (`deleted_at IS NULL`), nằm trong khung thời gian; nếu người dùng có đề cập hoặc truyền `kind`/`room` thì gắn thêm điều kiện lọc tương ứng, còn không truyền thì bỏ qua ràng buộc đó. Mục tiêu là vừa bảo mật chống xem chéo dữ liệu người khác (anti-IDOR), vừa thu hẹp tập candidates về đúng phạm vi cấu trúc.
  2. **Pha Vector & Từ vựng (Xếp hạng ngữ nghĩa sau):** Nếu người dùng có từ khóa chủ đề (`keywords`), hệ thống tính điểm tương đồng giữa truy vấn và từng sự kiện ứng viên rồi sắp xếp giảm dần theo điểm và tăng dần theo thời gian.

### 3.2. Độ tương đồng Cosine & Cơ chế Vector 2 Tầng

* **Vector Embedding & Cosine Similarity:** Thay vì so khớp đúng từng chữ cái, văn bản được ánh xạ thành một vector số thực nhiều chiều. Khi hai vector đã được chuẩn hóa độ dài đơn vị (L2 normalization, tức $\lVert \vec{v} \rVert_2 = 1$), độ tương đồng Cosine chính là tích vô hướng:

  $$\cos(\theta) = \vec{q} \cdot \vec{d} = \sum_{i=1}^{D} q_i d_i$$

* **Tầng 1 - Signed Feature Hashing 512 chiều + Cụm Khái niệm (`rag.embed` + `SEMANTIC_CONCEPT_CLUSTERS`):**
  * Vì dữ liệu lịch cá nhân không được gửi ra dịch vụ đám mây bên ngoài (quy tắc cô lập riêng tư P1-2) và cần tốc độ dưới 2ms mà không phụ thuộc GPU, hệ thống dùng kỹ thuật băm đặc trưng (Feature Hashing, Weinberger et al., 2009) trên hàm băm xác định `zlib.crc32`:
    1. Tách từ đơn (word unigrams), cặp từ liên tiếp (word bigrams) và bộ 3 ký tự (character trigrams, ví dụ `"^to"`, `"toa"`, `"oan"`, `"an$"`). Trigrams ký tự giúp bắt tốt cả lỗi chính tả nhẹ hoặc biến thể ngắn.
    2. Ánh xạ mỗi đặc trưng sang chỉ số `h % 512` và cộng `+1.0` hoặc `-1.0` tùy bit dấu `(h >> 16) & 1` (kỹ thuật băm có dấu giúp giảm nhiễu va chạm so với cộng một chiều), sau đó chuẩn hóa L2.
    3. Kết hợp từ điển **9 cụm khái niệm môn học** (`SEMANTIC_CONCEPT_CLUSTERS`) gắn các token neo trực giao (ví dụ mọi môn Toán `MTH`, *Xác suất thống kê*, *Vi tích phân 2* đều được chèn thêm tag cụm Toán), nhờ đó gõ `"toán"` vẫn kéo được đúng các môn Toán với ngưỡng vector `0.25`.
    4. Điểm cuối tầng 1 kết hợp độ khớp từ vựng (`_compute_lexical_score`) và điểm vector (`VECTOR_SIMILARITY_THRESHOLD = 0.25`).
* **Tầng 2 - Neural Embedding Fallback (Tùy chọn qua CPU):**
  * Chỉ kích hoạt khi Tầng 1 trả về ít hơn `MIN_TIER1_RESULTS` (`1`) kết quả và biến môi trường `ENABLE_NEURAL_SEARCH_FALLBACK=1` được bật.
  * Mô hình nhẹ đa ngữ `paraphrase-multilingual-MiniLM-L12-v2` được nạp lười (lazy-load) trên CPU để biểu diễn vector ngữ nghĩa cho các từ đồng nghĩa hoàn toàn mới chưa có trong từ điển, với ngưỡng lọc `NEURAL_FALLBACK_THRESHOLD = 0.42`.

---

## Phần 4: Chuyên sâu về RAG - `[Nhánh 2: Academic Affairs Q&A]` (`Feature 2 - Algo 1, 3, 4, 5`) và Sổ tay Chẩn đoán `[PIC: Khôi]`

### 4.1. Bản chất của RAG ("Bài thi mở sách" - Lab 6 CSC10014) & Đầu vào thực tế (`[Nhánh 2]`, `Algo 1`) `[PIC: Khôi]`

Theo tài liệu thực hành *Lab 6 - Adding AI to the Assistant, Safely* của giảng viên TS. Lê Thanh Tùng:
* Hỏi trực tiếp LLM giống như bắt sinh viên **thi đóng sách**: AI trả lời từ trí nhớ huấn luyện tổng quát nên không hề biết quy chế riêng của khoa/trường và có xu hướng **bịa thông tin mạch lạc** (hallucination).
* **RAG (Retrieval-Augmented Generation)** biến bài toán thành **thi mở sách**: tìm đúng đoạn văn bản quy định liên quan trước, rồi đưa đoạn đó cho AI và buộc AI chỉ được tổng hợp câu trả lời từ nguồn vừa tìm thấy (hoặc dừng/nói *"không biết / chưa tìm thấy trong kho học vụ"* nếu không có căn cứ).
* Trong quy trình 4 khâu của RAG, **3 khâu là lập trình tất định** (chuẩn bị/truy xuất đoạn liên quan, kiểm tra ngưỡng để dừng sớm khi không có kết quả, và hậu kiểm trích dẫn/fallback) và **chỉ duy nhất khâu diễn đạt lại văn bản** là giao cho LLM.

**Phân tích đầu vào & Quy trình Tiền xử lý Offline trước khi `[Nhánh 2: Academic Affairs Q&A]` chạy (`database/UniInfo`):**
* **Kho văn bản Markdown (`kb_crawler.py` -> `197` trang):** Thu thập công khai từ 7 website của HCMUS (`fit`: 47, `math`: 44, `fbb`: 43, `hcmus`: 23, `stsv`: 20, `ctda`: 10, `tuyensinh`: 10), tổng cộng **1,299,449 ký tự** với phân bố rất lệch: trung vị **2,635 ký tự/trang**, trang lớn nhất **508,078 ký tự**, và có 3 trang danh mục ngắn chỉ chứa các dòng tiêu đề. Các tệp PDF trên website bị bỏ qua.
* **Tách tự động thành 2 nhóm bằng quy tắc tất định (`kb_extract.py` + `kb_load.py` song song `load_into_backend_kb.py`):**
  * **Nhóm 1 -> `database/UniInfo/structured/*.json` -> MySQL `kb_*`:** [`kb_extract.py`](../Database/knowledgebase/crawler/kb_extract.py) dùng luật khớp URL và mẫu cấu trúc Markdown cố định để bóc tách 5 tệp JSON thực thể: trang giới thiệu chỉ định (`gioi-thieu-chung`, `gioi-thieu`, `ve-khoa-sinh-hoc-cong-nghe-sinh-hoc.html`) -> `faculties.json` (3); trang nhân sự (`thong-tin-doi-ngu`, `sau-dai-hoc/.../giang-vien`, `gioi-thieu/bcn-khoa`, `/gioi-thieu/doi-ngu-chuyen-mon`) dùng `TITLE_RE`, `HEAD_ROLE_RE`, `### Bộ môn`, `#### <title> <name>`, `###### <Họ tên>` -> `departments.json` (13) và `lecturers.json` (340); regex URL ngành cụ thể của `fit`/`math` -> `programs.json` (17); `nghien-cuu/nhom-nghien-cuu` (`###### <Tên nhóm>`) và `cong-bo-khoa-hoc` (heading năm + dòng `- ...`) -> `achievements.json` (454). [`kb_load.py`](../Database/knowledgebase/crawler/kb_load.py) nạp `index.json` (197 nguồn) vào `kb_sources` và 5 tệp JSON vào 5 bảng thực thể với `PENDING` mặc định (hoặc `APPROVED` khi chạy `--approve` / lúc `_bootstrap_academic_kb_if_empty` trong [`main.py`](main.py) gọi `approve=True`, còn `KbLecturer.is_active` mặc định `True`). Bảng `kb_courses` và `kb_course_lecturers` hiện có **0 dòng** vì danh sách môn học của trường nằm trong PDF (bị crawler HTML bỏ qua).
  * **Nhóm 2 -> Kho văn bản `owner_0.idx` (`load_into_backend_kb.py`):** Toàn bộ **197 trang** Markdown được giữ nguyên phạm vi và đưa qua phân đoạn cấu trúc + đánh chỉ mục BM25/Dense vào `owner_0.idx` để trả lời câu hỏi quy chế, tuyển sinh, học phần, học phí.
* **Biên giới bài toán (*Moderate Vocabulary Mismatch*):** Cài đặt hiện tại được thiết kế để giải quyết các câu hỏi học vụ có **độ lệch từ vựng vừa phải**: (1) lệch hình thức tiếng Việt (không dấu, teencode, mã môn tách khoảng trắng, viết tắt học vụ `dkhp`, `ctdt`, `clc`, `kltn`, `drl`...), (2) diễn đạt đồng nghĩa phổ thông hoặc song ngữ Anh-Việt nằm trong năng lực biểu diễn của `intfloat/multilingual-e5-small`, và (3) tra cứu thực thể chuẩn hóa trên `kb_*`.

### 4.2. Phân rã Bài toán & Lý do Chọn Kỹ thuật cho `[Nhánh 2: Academic Affairs Q&A]` (`Algo 1`, `Algo 3`, `Algo 4`)

#### 1) Vì sao nâng cấp từ cắt cứng `400` ký tự sang `Structure-aware Chunking + Contextual Header`?
* **Vấn đề khi dùng Fixed-size chunking thuần túy:** Với tài liệu dài tới `508,078` ký tự có cấu trúc phân cấp `Chương -> Điều -> Khoản`, việc đếm ký tự mù quáng tạo ra lỗi kinh điển *"300 ký tự cuối Chương 1 dính với 180 ký tự đầu Chương 2"*, làm nhiễu vector lẫn điểm BM25 và khiến LLM ghép nhầm điều kiện giữa hai chương.
* **Cách giải quyết trong [`chunk_markdown_structured`](services/rag.py):**
  1. Tách tài liệu theo ranh giới tiêu đề phân cấp (Markdown `#..######`, `Chương`, `Phần`, `Điều`, `Mục`, `I.`, hoặc tiêu đề viết hoa ngắn), giữ ngăn xếp đường dẫn mục `section_path` -> **tuyệt đối không gộp chéo nội dung hai section khác nhau**.
  2. Nếu cả section `<= SECTION_MAX_CHARS (900)` ký tự -> giữ nguyên cả section thành **1 chunk trọn vẹn**. Nếu dài hơn -> mới gọi `chunk_text` chia nội bộ theo dòng/câu ở kích thước `SUBCHUNK_CHARS = 500` ký tự, gối đầu `CHUNK_OVERLAP = 80` ký tự.
  3. Gắn **Contextual Header** `[<doc_title> > <current_section>]\n` vào đầu mọi chunk trước khi tính BM25 và vector. Nhờ vậy dù Chương 3 dài bị tách thành nhiều đoạn con, đoạn cuối vẫn giữ nguyên từ khóa tiêu đề chương trong cả vector lẫn chỉ mục từ khóa. (Với 3 trang danh mục chỉ có heading trong `fbb`/`fit`, hệ thống gộp danh sách heading duy nhất làm nội dung thay vì bỏ rỗng).

#### 2) Vì sao kết hợp 3 luồng truy xuất (`MySQL kb_*` + `BM25Index` + `intfloat/multilingual-e5-small`)?
* **Luồng A - MySQL `kb_*` (Exact Structured Entity Lookup):** Dùng cho thực thể ngắn (tên giảng viên trong 340 người, tên khoa/bộ môn/CTĐT) để trả kết quả chính xác với độ tin cậy cao (`>= 0.90`), tránh trộn lẫn thông tin giữa hai giảng viên cùng họ hoặc gần tên.
* **Luồng B - Sparse `BM25Index` ($k_1 = 1.5, b = 0.75$):** Theo Robertson & Zaragoza (2009), BM25 tính trọng số IDF (từ hiếm như mã môn `CSC10008`, `"Điều 18"`, `"học bổng Lê Văn Thới"` được nhân trọng số rất cao, còn từ phổ biến như `"sinh viên"`, `"quy chế"` bị giảm nhiễu) và chuẩn hóa theo độ dài chunk ($b=0.75$). Điểm chuẩn `BM25_MIN_SCORE = 0.5`.
* **Luồng C - Dense `intfloat/multilingual-e5-small` (Wang et al., 2024):** Vector 384 chiều có chuẩn hóa L2, dùng đúng tiền tố bất đối xứng của họ mô hình E5 (`"passage: "` khi nạp chỉ mục, `"query: "` khi tìm kiếm), ngưỡng `ACADEMIC_DENSE_MIN_SCORE = 0.72`.
  * **Lợi ích kiến trúc trực tiếp:** Vì E5 đa ngữ căn chỉnh ngữ nghĩa tiếng Việt và tiếng Anh vào cùng không gian vector, hàm [`ask_academic_knowledge_base`](services/search_engine.py) kiểm tra `rag.is_academic_e5_active(...)` và **bỏ qua hoàn toàn bước gọi `vLLM` dịch từ khóa `EN->VN`** (`_translate_query_to_vietnamese_keywords`), triệt tiêu độ trễ `2.5-4s` và rủi ro dịch sai thuật ngữ học vụ.
  * **Fallback an toàn theo môi trường:** Khi triển khai trên máy chưa cài `sentence-transformers` / PyTorch, `embed_academic_batch` tự động hạ cấp về `embed_model = "feature-hash-512"` (`MIN_SCORE = 0.22`) và giữ nguyên bước dịch `EN->VN` để hệ thống không bị sập lúc khởi động hoặc chạy test nhẹ.

#### 3) Bài toán Hợp nhất & Tái xếp hạng (`_rank_academic_candidates`: `Union -> Cross-Encoder`)
* **Tại sao KHÔNG cộng tuyến tính thô $\alpha \cdot \text{BM25} + \beta \cdot \text{Cosine}$?** Điểm BM25 chạy trên miền không bị chặn `[0, +inf)` còn Cosine E5 nằm trong `[-1, 1]` (thực tế thường tập trung ở `[0.72, 0.90]`). Cộng hai đại lượng lệch thang đo (incommensurable scales) khiến một nguồn dễ áp đảo hoàn toàn nguồn kia khi đổi câu hỏi.
* **Tại sao KHÔNG dùng RRF mà chốt `Union (Top-5/nguồn, max 15 cặp) -> Multilingual Cross-Encoder`?**
  * **Hạn chế của RRF ($1/(k_0 + r)$):** RRF chỉ thực hiện phép cộng thứ hạng một cách cơ học dựa trên vị trí trong từng danh sách trả về, hoàn toàn không đọc nội dung câu hỏi hay nội dung đoạn văn bản, nên không phân biệt được sự khác nhau tinh tế về điều kiện, đối tượng áp dụng hoặc phủ định giữa các ứng viên ngang thứ hạng.
  * **Cơ chế đã chốt trong [`_rank_academic_candidates`](services/search_engine.py) & [`rerank_academic_pairs`](services/rag.py) (Nogueira & Cho, 2019):**
    1. Lấy hợp (Union) tối đa **Top-5 ứng viên** từ mỗi nguồn (`MySQL kb_*`, `BM25`, `Dense E5`) và khử trùng lặp thành tối đa **15 cặp `(query, chunk)`**.
    2. Đưa tối đa 15 cặp này qua mô hình **`cross-encoder/mmarco-mMiniLMv2-L12-H384-v1`** (chạy CPU, chuẩn hóa logit qua hàm sigmoid về `(0, 1)`). Nhờ cơ chế full self-attention đọc chéo trực tiếp từng từ giữa câu hỏi và đoạn văn bản trong tập giới hạn $\le 15$ cặp, Cross-Encoder nâng độ chính xác xếp hạng vượt trội so với RRF mà vẫn kiểm soát được chi phí $O(K \cdot L^2)$ ($K \le 15$).
    3. Nếu máy chưa cài `sentence-transformers`, hệ thống tự động hạ cấp an toàn về thứ tự xen kẽ tất định giữa các nguồn (không dùng RRF cơ học).

### 4.3. Sổ tay Chẩn đoán 2 Bước cho Pipeline `[Nhánh 2: Academic Affairs Q&A]` (`Algo 3 -> Algo 4 -> Algo 5`)

*(Đặc tả từng bước của `Algo 3` -> `Algo 4` -> `Algo 5` trong `ask_academic_knowledge_base` và `services/rag.py` xem tại [feature_information_searching.md](feature_information_searching.md) Mục `3.5`; phần dưới đây tập trung vào quy trình chẩn đoán lỗi khi chất lượng trả lời chưa đạt.)*

1. **Bước 1 - Kiểm tra Tầng Truy xuất (`Algo 3` & `Algo 4`, thử với `top_k = 2`):**
   * **Nếu Top-2 lệch hoàn toàn chủ đề:** Kiểm tra trường `embed_model` trong `owner_0.idx` có khớp với mô hình runtime của `is_academic_e5_active` không (tránh trường hợp DB nạp bằng `feature-hash-512` nhưng server truy vấn bằng `intfloat/multilingual-e5-small` hoặc ngược lại -> chạy `load_into_backend_kb.py --rebuild`). Kiểm tra log `RAG_LOW_SCORE` trong `logs/ai_errors.jsonl`.
   * **Nếu Top-2 có từ khóa nhưng sai quy chế/sai chương:** Kiểm tra trường `doc_title`, `current_section`, `section_path` và phần `[<doc_title> > <current_section>]` ở đầu `text` xem tài liệu nguồn Markdown gốc có phân cấp heading chuẩn không, hoặc có văn bản mới hơn sửa đổi văn bản cũ cần hợp nhất/loại bỏ trước khi `--rebuild` không.
2. **Bước 2 - Kiểm tra Tầng Đẩy Ngữ cảnh vào LLM (`Algo 5`):**
   * Kiểm tra `_pack_rag_context` xem 2400 ký tự đầu có bị chiếm hết bởi đoạn đứng rank 1 hoặc bảng `kb_*` làm cắt mất đoạn chứa đáp án ở rank 2 không.
   * Mở `logs/ai_calls.jsonl` (hoặc `GET /api/v1/debug/logs` với `ENABLE_DEBUG_API=1`) để xem `academic_rag` đạt `OK` hay `FALLBACK`, và xem `logs/ai_errors.jsonl` nếu xảy ra `TIMEOUT` (`> 8.0s`) hay `INFRA_CRASH`.

### 4.4. Kiến trúc Kho Vector Cục bộ (`VectorIndex`), So sánh Vector DB & Bộ Câu hỏi Phản biện `[Nhánh 2]`

#### 1) Cấu trúc lưu trữ thực tế trên đĩa (`services/rag.py`)
* **Vị trí tệp thực tế:**
  * Kho tri thức học vụ dùng chung (`ACADEMIC_KB_OWNER_ID = 0`): [`sourceCode/BE/data/rag/academic_kb/owner_0.idx`](data/rag/academic_kb/owner_0.idx) (hiện có **3,845 chunks** từ **197 trang**, dung lượng **35,936,136 bytes** ~ `35.94 MB` khi nhúng bằng `intfloat/multilingual-e5-small` 384 chiều).
  * Chỉ mục riêng theo tài khoản (`owner_<id>.idx`): Đã **ngừng tạo hoàn toàn** (gỡ bỏ lời gọi `rag.index_timetable_rows` khi import thời khóa biểu tại [`routers/ingestion.py`](routers/ingestion.py) và gỡ endpoint `POST /api/v1/assistant/index-file` tại [`routers/assistant.py`](routers/assistant.py)), đồng thời chỉ giữ `VectorIndex(uid).clear()` trong [`routers/auth.py`](routers/auth.py) để dọn tệp cũ nếu còn tồn tại khi xóa tài khoản. `[Nhánh 1]` truy vấn trực tiếp MySQL `events`/`courses`, còn `[Nhánh 2]` chỉ đọc duy nhất `owner_0.idx`.
* **Thành phần bên trong mỗi phần tử JSON của `owner_0.idx`:**
  ```json
  {
    "source": "https://...",
    "doc_title": "Tiêu đề tài liệu",
    "current_section": "Tên mục / điều khoản",
    "section_path": ["Cấp 1", "Cấp 2"],
    "embed_model": "intfloat/multilingual-e5-small",
    "text": "[Tiêu đề tài liệu > Tên mục / điều khoản]\nNội dung đoạn văn bản...",
    "vec": [0.0441, -0.0, ...]
  }
  ```
* **Cơ chế đọc, ghi & tự phục hồi lúc khởi động:**
  * **Ghi offline (`replace_structured_sources_batch`):** Khóa luồng (`threading.Lock`) + khóa tệp liên tiến trình (`.idx.lock` qua `fcntl`/`msvcrt`), thay thế toàn bộ chunk của các `source` cần cập nhật, tính vector hàng loạt (`embed_academic_batch`), ghi `.tmp` kèm `flush` + `os.fsync`, hoán đổi nguyên tử bằng `os.replace` và xóa cache RAM tương ứng.
  * **Đọc online (`VectorIndex` + `_INDEX_CACHE`):** Kiểm tra `os.stat(path).st_mtime_ns` và kích thước tệp; nếu không đổi so với bản đã nạp trong `_INDEX_CACHE` thì tái sử dụng trực tiếp danh sách chunk cùng `BM25Index` đã dựng sẵn trên RAM (không phải `json.loads` lặp lại ~35.94 MB mỗi request).
  * **Tự phục hồi lúc khởi động (`main.py::_bootstrap_academic_kb_if_empty`):** Nếu `owner_0.idx` bị thiếu, chứa nguồn `.md` cũ chưa có URL công khai, hoặc bị hỏng JSON / còn sót định dạng mã hóa cũ khiến `VectorIndex` đọc về `len(existing_idx) == 0`, BE tự động gọi `load_into_backend_kb.py --rebuild` để dựng lại chỉ mục sạch từ `database/UniInfo`.

#### 2) Đối chiếu: Kho Vector Cục bộ (`VectorIndex`) vs. Vector DB chuyên biệt (Qdrant, Milvus, ChromaDB, FAISS)

| Tiêu chí | `VectorIndex` cục bộ (`.idx` JSON + `_INDEX_CACHE` + `BM25Index`) | Vector DB chuyên biệt (Qdrant / Milvus / Chroma / FAISS) |
| :--- | :--- | :--- |
| **Thuật toán & độ phức tạp tìm kiếm** | Quét tuyến tính chính xác trên mảng đã cache RAM ($O(N \cdot D)$), đủ nhanh cho ~3,845 chunks; BM25 dùng inverted index trong RAM. | Chỉ mục xấp xỉ **ANN** (HNSW, IVF-PQ) đạt $O(\log N)$ khi quy mô lên hàng trăm nghìn đến hàng triệu vector. |
| **Lưu trữ & tiêu thụ đĩa/RAM** | Lưu `vec` dưới dạng ASCII JSON (~7-10 KB/chunk); nhờ `_INDEX_CACHE` chỉ `json.loads` 1 lần sau mỗi đợt `--rebuild`. | Lưu nhị phân (`float32` / `int8`) kèm `mmap`, tiết kiệm hơn 4-8 lần dung lượng đĩa và RAM. |
| **Lọc siêu dữ liệu & Tìm kiếm lai** | Lưu `doc_title`, `current_section`, `section_path`, `embed_model`; truy vấn quan hệ sâu (giảng viên, khoa) tách sang MySQL `kb_*` rồi hợp nhất qua `_rank_academic_candidates`. | Hỗ trợ pre-filtering phức hợp và hybrid dense + sparse vector ngay trong cùng một engine dịch vụ. |
| **Vận hành & chi phí host** | Không cần cài thêm container/service ngoài, phù hợp single host ưu tiên VRAM cho `vLLM` và kho dữ liệu cập nhật offline định kỳ. | Tốn thêm tiến trình/container riêng, cấu hình giám sát và RAM nền thường trực. |

#### 3) Bộ câu hỏi phản biện chuyên sâu về `[Nhánh 2: Academic Affairs Q&A]`

1. **Hỏi: "Tại sao không dùng Vector DB có sẵn (Qdrant/ChromaDB), và vì sao không gộp hết vào JSON mà vẫn giữ 7-8 bảng `kb_*` trong MySQL?"**
   * **Đáp:** Kho văn bản học vụ của nhóm chỉ gồm `197` trang (`3,845` chunks), được cập nhật offline định kỳ theo năm học chứ không có tải ghi đồng thời từ user. Việc dùng `VectorIndex` + `_INDEX_CACHE` (theo `mtime`) loại bỏ hoàn toàn một dịch vụ Vector DB rời trên single host. Tuy nhiên, tra cứu thực thể có cấu trúc (340 giảng viên, 17 CTĐT, 13 bộ môn) vẫn cần MySQL `kb_*` để lọc `review_status == "APPROVED"`, `is_active == True`, khớp chức vụ theo đơn vị (`0.96`) và chống trộn nhầm thuộc tính giữa các giảng viên trùng tên.
2. **Hỏi: "Nếu đã dùng `intfloat/multilingual-e5-small` thì còn cần `BM25Index` làm gì, và vì sao bỏ bước gọi LLM dịch câu hỏi tiếng Anh?"**
   * **Đáp:** Neural Embedding mạnh ở đồng nghĩa và ngữ nghĩa đa ngữ (*Moderate Vocabulary Mismatch*), nhưng vẫn có thể mờ nhạt ở mã môn chính xác (`CSC10008`), số hiệu điều khoản (`Điều 18`) hoặc tên riêng hiếm; ngược lại `BM25` giữ chính xác trọng số IDF cho các từ hiếm đó. Nhờ `multilingual-e5-small` map sẵn tiếng Anh và tiếng Việt vào chung một không gian vector, nhóm bỏ được lượt gọi `vLLM` dịch `EN->VN` (`2.5-4s`), vừa giảm độ trễ vừa tránh lỗi LLM dịch sai thuật ngữ hành chính trước khi tìm kiếm; bước dịch chỉ giữ lại làm lưới an toàn khi chạy ở chế độ fallback `feature-hash-512`.
3. **Hỏi: "Tại sao chọn Structure-aware Chunking (`900` / `500` ký tự) thay vì cắt đều `400` ký tự như trước?"**
   * **Đáp:** Khảo sát `database/UniInfo` cho thấy độ dài trang trải từ trang ngắn vài trăm ký tự đến trang `508,078` ký tự. Cắt đều 400 ký tự làm gãy ngang và dính phần cuối mục này vào đầu mục sau. Chia theo cấu trúc giữ trọn các mục `<= 900` ký tự và chỉ tách nội bộ `<= 500` ký tự cho mục quá dài, kèm `[<doc_title> > <current_section>]` ở đầu mỗi chunk nên cả BM25 lẫn E5 luôn nhận diện đúng ngữ cảnh chương/điều mà vẫn nằm gọn trong ngân sách `MAX_RAG_CONTEXT_CHARS = 2400` khi đẩy vào `Llama 3.1`.
4. **Hỏi: "Sao không lấy thẳng `alpha * BM25 + beta * Cosine`, và vì sao lại chọn `Union -> Cross-Encoder` thay cho RRF?"**
   * **Đáp:** Điểm BM25 chạy trên miền không bị chặn `[0, +inf)` còn Cosine E5 nằm trong `[-1, 1]` (thực tế `[0.72, 0.90]`), nên tổ hợp tuyến tính dễ lệch theo từng câu hỏi. RRF lại chỉ cộng thứ hạng một cách cơ học mà không đọc nội dung câu hỏi hay đoạn văn. Do đó hệ thống chốt lấy **Union tối đa Top-5 từ mỗi nguồn (`<= 15` cặp duy nhất)** rồi đưa qua **Multilingual Cross-Encoder (`cross-encoder/mmarco-mMiniLMv2-L12-H384-v1`)** để chấm tương tác ngữ nghĩa trực tiếp giữa câu hỏi và từng đoạn trước khi chọn `top_k`.
5. **Hỏi: "Vì sao phải định nghĩa biên giới *Moderate Vocabulary Mismatch* thay vì tuyên bố trả lời mọi câu hỏi?"**
   * **Đáp:** Với giới hạn ngữ cảnh `2400` ký tự trên `Llama 3.1 8B INT4` và kho chỉ mục `197` trang công khai, hệ thống bảo đảm độ chính xác cao và 0% bịa đặt cho các câu hỏi học vụ khớp cấu trúc hoặc lệch từ vựng vừa phải (thiếu dấu, viết tắt chuẩn hóa, đồng nghĩa phổ thông, Anh-Việt), và chủ động từ chối/dừng sớm trước LLM đối với câu hỏi nằm ngoài ngữ liệu hoặc yêu cầu suy luận tổng hợp nhiều văn bản vượt khung ngữ cảnh.

### 4.5. Bảng Cấu hình LLM Xuyên suốt 2 Tính năng, Tiêu chí Thiết kế `FEW_SHOT` & Suy dẫn Ngân sách Token (`max_model_len = 2048`) `[PIC: Khôi & Lâm]`

Toàn bộ các tham số cấu hình quanh LLM trong cả Feature 1 lẫn Feature 2 `[Nhánh 2: Academic Affairs Q&A]` đều bắt nguồn từ ràng buộc phần cứng tại [`docker-compose.yml`](../Database/assistant_deploy/docker-compose.yml):
* **Mô hình & lượng tử hóa:** `hugging-quants/Meta-Llama-3.1-8B-Instruct-AWQ-INT4` (nén 4-bit AWQ, đặt `--gpu-memory-utilization 0.8` để chạy ổn định trên GPU đơn host).
* **Trần cửa sổ ngữ cảnh cứng (`--max-model-len 2048`):** Tổng `input_tokens + output_tokens <= 2048` tokens cho mỗi lượt suy luận. Theo bộ tách từ BPE của Llama 3, tiếng Anh tiêu tốn khoảng `4` ký tự/token, còn tiếng Việt có dấu tiêu tốn khoảng `2.0 - 2.5` ký tự/token.

#### 1) Vị trí lưu Prompt & Tiêu chí Thiết kế 9 cặp `FEW_SHOT`
* **Feature 1 (`Algo 1` NLU):** `SYSTEM_PROMPT` (`948` ký tự, nối thêm mốc giờ hiện tại `+07:00`) và `FEW_SHOT` (**9 cặp ví dụ = `18` messages**, `1,879` ký tự) đặt tại [`services/nlu.py`](services/nlu.py). Do nhóm phát triển thiết kế theo nguyên lý *In-Context Few-Shot Learning* và phủ ranh giới quyết định (*Decision-Boundary Coverage*) dựa trên **5 tiêu chí**:
  1. **Phủ các lớp `intent` dễ nhầm lẫn:** `schedule_task` (cặp 1, 2, 3, 6), `delete_event` (cặp 4), `query_schedule` (cặp 5), `unknown` (cặp 7, 8, 9); riêng `reschedule` đã được neo bởi `reschedule_proposal_id` từ nút bấm nên không tốn thêm cặp mẫu.
  2. **Phân tách cặp trường ngữ nghĩa sát nhau:** Buổi ưu tiên `preferred_time_of_day` vs. buổi tránh `avoid_time_of_day` (cặp 2 vs. cặp 1); cửa sổ tìm kiếm `date_hint` vs. hạn chót cứng `deadline_hint` (cặp 3).
  3. **Kỷ luật trả `null` khi thiếu dữ kiện:** Cặp 6 (`"xếp lịch học bài"`) bắt buộc giữ `duration_minutes = null` để kích hoạt hỏi làm rõ thay vì tự đoán `60` phút.
  4. **Mẫu âm tính chống nhiễu (`unknown`):** Phủ cả tán gẫu tiếng Việt (cặp 7), xã giao tiếng Anh (cặp 8) và tác vụ ngoài hệ thống (cặp 9).
  5. **Khóa JSON rút gọn:** Đủ 8 khóa cố định, không xuống dòng hay văn xuôi giải thích để tiết kiệm token.
* **Feature 2 `[Nhánh 2: Academic Affairs Q&A]` (`Algo 5` RAG):** `ACADEMIC_RAG_SYSTEM_PROMPT` (`1,284` ký tự) đặt tại [`services/search_engine.py`](services/search_engine.py), **chủ đích chạy Zero-Shot** (chỉ định luật khóa chặt) nhằm nhường tối đa ngân sách token cho trích đoạn tài liệu. Riêng nhánh phụ dịch từ khóa `EN->VN` (chỉ chạy khi thiếu E5) đặt prompt ngắn tại [`services/search_engine.py`](services/search_engine.py).

#### 2) Bảng Tổng hợp Cấu hình & Suy dẫn Giá trị Hợp lý

| Điểm gọi AI | Module | `temperature` | `max_tokens` | Timeout mặc định | Giới hạn Input & Ngữ cảnh |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Feature 1 (`Algo 1` NLU)** | [`services/nlu.py`](services/nlu.py), [`services/privacy.py`](services/privacy.py) | `0.0` (+ `json_object`) | `200` | `3.0s` + chờ FIFO `1.0s` (`retry <= 1`) | `MAX_PROMPT_CHARS = 500` ký tự |
| **Feature 2 `[Nhánh 2]` (`Algo 5` RAG)** | [`services/search_engine.py`](services/search_engine.py), [`services/rag.py`](services/rag.py) | `0.1` | `300` | `8.0s` (`connect <= 3.0s`) + FIFO `1.0s` | `MAX_RAG_CONTEXT_CHARS = 2400` ký tự (`top_k = 3`, `900`/`500`) |
| **Feature 2 `[Nhánh 2]` (Dịch `EN->VN` dự phòng)** | [`services/search_engine.py`](services/search_engine.py) | `0.0` | `64` | `min(academic_timeout, 4.0s)` | Cụm 5 - 15 từ khóa tiếng Việt |

* **Suy dẫn cho Feature 1 (`MAX_PROMPT_CHARS = 500`, `max_tokens = 200`, `timeout = 3.0s`):**
  * Ngân sách đầu vào tối đa gồm `SYSTEM_PROMPT` (`~250` tokens) + 9 cặp `FEW_SHOT` (`~680` tokens) + câu người dùng tối đa `500` ký tự tiếng Việt (`~250` tokens) + thẻ chat (`~70` tokens) $\approx 1,250$ tokens. Một JSON `NluResult` 8 khóa thực tế chỉ tốn `60 - 90` tokens nên `max_tokens = 200` đủ an toàn gấp đôi mà tổng tải $1,250 + 200 = 1,450 < 2,048$ tokens (luôn dư ~`600` tokens dự phòng).
* **Suy dẫn cho Feature 2 `[Nhánh 2]` (`MAX_RAG_CONTEXT_CHARS = 2400`, `SECTION_MAX_CHARS = 900`, `SUBCHUNK_CHARS = 500`, `max_tokens = 300`, `timeout = 8.0s`):**
  * Lấy trần `2048` trừ đi `ACADEMIC_RAG_SYSTEM_PROMPT` (`~300` tokens), `max_tokens = 300`, câu hỏi (`~150 - 200` tokens) và thẻ chat (`~50` tokens), quỹ còn lại cho ngữ cảnh học vụ là $2048 - (300 + 300 + 200 + 50) = 1,198$ tokens. Với tiếng Việt có dấu (`~2.0 - 2.2` ký tự/token), `~1,150` tokens tương ứng **`2,400` ký tự (`MAX_RAG_CONTEXT_CHARS`)**.
  * Với `top_k = 3`, ngân sách bình quân mỗi trích đoạn là $2400 / 3 = 800$ ký tự; do đó chọn `SECTION_MAX_CHARS = 900` và `SUBCHUNK_CHARS = 500` (gối đầu `80` ký tự) để cả 3 trích đoạn lọt vừa khung `2400` ký tự mà không cắt cụt đoạn hạng 2 hoặc 3. Câu trả lời văn xuôi tiếng Việt dài hơn JSON nên cần `max_tokens = 300` và `timeout = 8.0s` (vẫn nằm dưới ngưỡng `20s` phía FE).

---

## Phần 5: 5 Trụ cột Bảo mật Cốt lõi và Toàn vẹn Giao dịch trong BE `[PIC: Khôi & Lâm]`

1. **Xác thực & Quản lý phiên (`bcrypt` + JWT bền vững):**
   * Mật khẩu băm bằng `bcrypt` (salt ngẫu nhiên, giới hạn 72 byte); phiên làm việc dùng `JWT` (`HS256`, `ACCESS_TOKEN_EXPIRE_MINUTES = 30`, `REFRESH_TOKEN_EXPIRE_MINUTES = 10080` = 7 ngày). Mọi endpoint bảo mật đều kiểm tra chữ ký, `type == "access"`, hạn dùng và trạng thái thu hồi qua dependency `get_current_user`.
   * Trạng thái thu hồi token lưu trong MySQL ([`services/security.py`](services/security.py), [`models.py`](models.py)) qua `RevokedToken` (`jti` khi đăng xuất/xoay refresh token) và `UserTokenState` (tăng `generation` khi đổi mật khẩu hoặc xóa tài khoản), giữ hiệu lực thu hồi ngay cả sau khi khởi động lại server.
2. **Phân quyền & Chống truy cập chéo (`Anti-IDOR`):**
   * BE luôn lấy `current_user.id` từ JWT đã giải mã, không nhận `user_id` từ body hoặc query param của client. Mọi truy vấn tài nguyên cá nhân (`active_events_stmt`, `active_courses_stmt`, `get_proposal`, `_get_event`) luôn đối chiếu `owner_id == current_user.id` và trả `HTTP 404` nếu không khớp để tránh lộ ID.
3. **Kiểm tra & Làm sạch Đầu vào (`Input Validation`):**
   * Mọi request JSON được kiểm tra kiểu, độ dài và miền giá trị bằng **Pydantic** ngay tại tầng Router (ví dụ `duration_minutes` trong `15..720`, `priority` trong `1..3`).
   * Trước khi gửi prompt tới LLM cục bộ hoặc ghi log, `sanitize_prompt` ([`services/privacy.py`](services/privacy.py)) chuẩn hóa Unicode `NFC`, thay ký tự điều khiển ẩn bằng khoảng trắng và cắt ngắn tối đa `500` ký tự để tránh treo/tràn ngữ cảnh mô hình.
4. **Chống tiêm mã SQL (`SQL Injection`):**
   * Toàn bộ truy vấn MySQL đi qua **SQLAlchemy 2.0 ORM** (`select`, `update`, `delete` với tham số ràng buộc), tuyệt đối không nối chuỗi SQL thô từ biến đầu vào của người dùng.
5. **Quản lý Bí mật, CORS, Rate Limit & Kiểm soát Tải AI:**
   * Các thông tin cấu hình bí mật (`DATABASE_URL`, `JWT_SECRET_KEY`, `VLLM_ENDPOINT`, OAuth credentials) được tách ra `.env`; `validate_security_config()` từ chối khởi động ở `production`/`staging` nếu thiếu hoặc dùng khóa yếu. `assert_private_endpoint()` khóa `VLLM_ENDPOINT` chỉ được phép trỏ tới mạng nội bộ/riêng tư.
   * **CORS & Giới hạn tần suất:** Ứng dụng native (Kivy) không dùng CORS từ trình duyệt, `CORS_ORIGINS` mặc định rỗng `[]` (không mở `*` kèm credentials). Rate limiter sliding-window (`5` lần sai/`300s` -> khóa `300s` trả `HTTP 429`) bảo vệ endpoint `/auth/login`; riêng các endpoint gọi LLM chống quá tải bằng hàng đợi FIFO 1-slot (`InferenceBroker`, chờ tối đa `1.0s`) để kịp chuyển sang chế độ dự phòng. (Chi tiết đầy đủ xem thêm tại [feature_core_foundation_khoi.md](feature_core_foundation_khoi.md).)
6. **Toàn vẹn Giao dịch, Khóa Ghi Lịch & Chống Race Condition (`Savepoint`):**
   * Khi xác nhận đề xuất (`POST /proposals/{id}/confirm`, `POST /proposals/manual`) hoặc ghi/sửa sự kiện (`POST /events`, `PATCH /events/{id}`), BE gọi `lock_user_calendar(db, owner_id)` ([`services/validator.py`](services/validator.py)) để đóng giao dịch chỉ đọc cũ và khóa hàng người dùng (`FOR UPDATE`), tránh hai luồng đồng thời vượt qua kiểm tra trùng lịch dưới mức cô lập `REPEATABLE READ` của MySQL.
   * Khi cập nhật thời gian sự kiện ([routers/events.py](routers/events.py)), kiểm tra ràng buộc hợp lệ trên cặp biến tạm trước khi gán vào đối tượng ORM; khi tạo/cập nhật `Reminder` đồng thời hoặc ghi/xóa trạng thái `PendingClarification` trong [routers/assistant.py](routers/assistant.py) (`_upsert_pending_clarification`, `_delete_pending_clarification`), dùng savepoint lồng nhau (`with db.begin_nested():`) để bắt an toàn `IntegrityError`/`StaleDataError` mà không làm hỏng giao dịch chính.
   * Ngoài ra, do hàng đợi FIFO `InferenceBroker` và bộ đếm đăng nhập sai nằm trong bộ nhớ tiến trình, container BE bắt buộc chạy đơn tiến trình (`--workers 1` trong `Dockerfile` và quy định trong `AGENTS.md`).
7. **Tương thích Schema Khi Khởi động (`main.py::lifespan` & `database.py`):**
   * Trên các volume Docker MySQL đã tồn tại sẵn, container không tự chạy lại `init.sql`. Vì vậy hàm `lifespan` trong [`main.py`](main.py) luôn gọi `Base.metadata.create_all(bind=engine, checkfirst=True)` để tự tạo các bảng ORM mới và gọi `ensure_schema_compatibility(engine)` trong [`database.py`](database.py) để bổ sung idempotent các cột mới thiếu trước khi nhận request.

---

## Phần 6: Nguồn Tham chiếu Có thể Kiểm chứng (Verifiable Sources) `[PIC: Khôi & Lâm]`

1. **Học liệu môn học CSC10014 - Thực hành Tuần 6:** Dr. Lê Thanh Tùng, *Lab 6: Adding AI to the Assistant, Safely (LLM, Inverted Index, BM25, Open-book RAG, Structured Output & Grounding Check)*, Khoa Công nghệ Thông tin, Trường Đại học Khoa học Tự nhiên, ĐHQG-HCM (FIT-HCMUS, 2026).
2. **Retrieval-Augmented Generation (RAG):** Patrick Lewis et al., *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*, Advances in Neural Information Processing Systems (NeurIPS 2020), arXiv:2005.11401.
3. **Feature Hashing (Signed Vector Projection dùng trong `rag.embed`):** Kilian Q. Weinberger, Anirban Dasgupta, John Langford, Alex Smola, Josh Attenberg, *Feature Hashing for Large Scale Multitask Learning*, ICML 2009.
4. **BM25 Ranking Function (`BM25Index` trong `services/rag.py` và đối chiếu Lab 6):** Stephen Robertson và Hugo Zaragoza, *The Probabilistic Relevance Framework: BM25 and Beyond*, Foundations and Trends in Information Retrieval, 2009.
5. **Multilingual E5 Embedding (`intfloat/multilingual-e5-small`):** Liang Wang, Nan Yang, Xiaolong Huang, Linjun Yang, Rangan Majumder, Furu Wei, *Multilingual E5 Text Embeddings: A Technical Report*, arXiv:2402.05672 (2024).
6. **Reciprocal Rank Fusion (RRF - phương án đã loại bỏ để thay bằng Cross-Encoder):** Gordon V. Cormack, Charles L. A. Clarke, Stefan Buettcher, *Reciprocal Rank Fusion Outperforms Condorcet and Individual Rank Learning Methods*, SIGIR 2009.
7. **Cross-Encoder Reranking (`cross-encoder/mmarco-mMiniLMv2-L12-H384-v1` trong `_rank_academic_candidates`):** Rodrigo Nogueira và Kyunghyun Cho, *Passage Re-ranking with BERT*, arXiv:1901.04085 (2019).
8. **JSON Web Token (JWT):**
   * M. Jones, J. Bradley, N. Sakimura, *JSON Web Token (JWT)*, IETF RFC 7519 (2015).
9. **In-Context Few-Shot Learning (áp dụng cho `FEW_SHOT` trong `services/nlu.py`):** T. Brown et al., *Language Models are Few-Shot Learners*, NeurIPS 2020 (arXiv:2005.14165).
10. **vLLM & PagedAttention (triển khai phục vụ `Llama 3.1` với `--max-model-len 2048`):** W. Kwon et al., *Efficient Memory Management for Large Language Model Serving with PagedAttention*, SOSP 2023 (arXiv:2309.06180).
11. **AWQ 4-bit Quantization (`Meta-Llama-3.1-8B-Instruct-AWQ-INT4`):** J. Lin et al., *AWQ: Activation-aware Weight Quantization for LLM Compression and Acceleration*, MLSys 2024 (arXiv:2306.00978).
