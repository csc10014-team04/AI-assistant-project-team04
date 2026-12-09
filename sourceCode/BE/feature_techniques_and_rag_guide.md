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

## Phần 2: Kỹ thuật Xử lý trong Tính năng Xếp lịch cùng AI (`Scheduling with AI`) `[PIC: Khôi & Lâm]`

### 2.1. Giới hạn vai trò AI, Few-Shot Prompting và Structured Output `[PIC: Khôi]`

* **Bản chất LLM:** Mô hình ngôn ngữ lớn (`Meta-Llama-3.1-8B-Instruct-AWQ-INT4` chạy trên `vLLM`) là mô hình dự đoán token tiếp theo. Nó rất mạnh ở khả năng hiểu ngữ nghĩa linh hoạt nhiều cách diễn đạt nhưng có nhược điểm cố hữu là tính toán số học/lịch dương không chính xác và có thể **ảo giác (hallucination)**, tức tự bịa ra dữ liệu nghe hợp lý nhưng sai sự thật.
* **Cách hệ thống kiểm soát ([services/nlu.py](services/nlu.py#L42-L125)):**
  1. **Bounded Role:** AI chỉ làm nhiệm vụ **trích xuất thực thể NLU**, tuyệt đối không tự tìm giờ trống và không được phép ghi vào cơ sở dữ liệu lịch chính thức.
  2. **Few-Shot Prompting + `temperature = 0.0`:** Gắn kèm các cặp câu hỏi - JSON mẫu trong `FEW_SHOT` để định hướng phân biệt giữa xếp lịch (`schedule_task`), hỏi lịch (`query_schedule`), đổi lịch (`reschedule`), xóa (`delete_event`) và câu xã giao (`unknown`), cùng `temperature = 0.0` nghĩa là yêu cầu LLM luôn ưu tiên chọn từ hoặc token có xác suất cao nhất thay vì lấy mẫu ngẫu nhiên (temp cao hơn là tăng tính sáng tạo/đa dạng).
  3. **Structured Output, Retry & Deferred Abandonment:** Yêu cầu `response_format = {"type": "json_object"}` và kiểm tra bằng `Pydantic` (`NluResult`). Nếu JSON vỡ cấu trúc hoặc lệch kiểu dữ liệu, hệ thống từ chối kết quả và tự động thử lại tối đa 1 lần trước khi rơi về bộ quy tắc dự phòng (`rule_based_understand`, có tập động từ hoạt động phổ biến `_COMMON_ACTIVITY_VERB_RE` loại trừ xã giao/câu hỏi). Tại tầng điều phối [`routers/assistant.py`](routers/assistant.py), các đề xuất cũ chỉ chuyển sang `ABANDONED` sau khi NLU xác nhận yêu cầu xếp lịch mới (hoặc hủy/reset), giúp tránh hủy nhầm thẻ đề xuất khi người dùng gõ câu điều chỉnh ngắn hoặc bị nhận nhầm sang `query_schedule`/`unknown`.

### 2.2. Chốt chặn Chống Ảo giác bằng Đối chiếu Chữ gốc (Literal-Text Guards) `[PIC: Khôi]`

* AI không được phép điền bừa những trường người dùng chưa nói. Trong [`_finalize`](services/nlu.py#L709-L829) cùng các bộ parser phụ trợ trong [`services/nlu.py`](services/nlu.py):
  * **Thời lượng (`duration_minutes`):** Hỗ trợ cả cụm tự nhiên tiếng Anh/Việt qua `_extract_casual_duration` ([services/nlu.py#L205-L305](services/nlu.py#L205-L305), ví dụ `"one and a half hr"`, `"half an hour"`, `"hai tiếng rưỡi"`, `"nửa tiếng"`). Chỉ nhận khi nằm trong `15..720` phút và câu gốc thực sự chứa cụm chỉ thời lượng; nếu người dùng không nêu thời lượng, hệ thống đặt lại thành `None` để hỏi làm rõ.
  * **Ngày tháng & Hạn chót (`date_hint`, `deadline_hint`):** Giá trị AI trích ra chỉ được giữ lại nếu cụm từ đó xuất hiện nguyên văn trong câu gốc của người dùng (và không nhầm các từ chỉ buổi như `sáng`, `chiều`, `tối`). Riêng `deadline_hint` bắt buộc phải đi kèm từ khóa hạn chót (`_DEADLINE_CUE_RE`), đồng thời tránh nhân đôi một cụm ngày đơn lẻ thành cả `date_hint` và `deadline_hint` trừ khi cụm đó lặp lại từ 2 lần (`_count_literal_phrase_in_prompt`, [services/nlu.py#L759-L766](services/nlu.py#L759-L766)).
  * **Tiêu đề, Mức ưu tiên & Buổi trong ngày:** `_title_grounded_in_prompt` ([services/nlu.py#L699-L706](services/nlu.py#L699-L706)) loại bỏ tiêu đề do LLM tự bịa không có token nào trong prompt; `_PRIORITY_CUE_WORDS_FOLDED` xóa `priority` nếu thiếu từ khóa ưu tiên/gấp; `_prompt_supports_tod` cùng `_NEGATION_FOLDED` ([services/nlu.py#L686-L696, L794-L821](services/nlu.py#L686-L696)) loại bỏ `preferred_time_of_day` / `avoid_time_of_day` không có căn cứ chữ gốc.
  * **Ràng buộc giờ một phía (`parse_clock_constraint`):** Bên cạnh khoảng hai phía (`"9am - 11am"`), bộ parser ([services/nlu.py#L367-L394](services/nlu.py#L367-L394)) còn quy đổi được `"after 3pm"` / `"sau 3h"`, `"before 5pm"`, `"at 4pm"`.

### 2.3. Quy đổi Ngày Tương đối Tất định & Chặn Cận trên Hạn chót `[PIC: Lâm]` *(phối hợp `_DATE_HINT_RE` & `_finalize` của `[PIC: Khôi]`)*

* Hàm [`resolve_date_hint`](services/temporal.py#L37-L209) biến các chuỗi tự nhiên tiếng Việt và tiếng Anh (*"hôm nay"*, *"ngày mai"*, *"thứ sáu"*, *"tuần sau"*, *"Friday"*, *"2nd of Jan"*, *"3rd of Jan"*, kể cả lỗi gõ số thứ tự như *"2rd of Jan"*, *"2026-12-18"*) thành khoảng ngày `[start, end]` cố định dựa duy nhất vào đồng hồ `reference_now` theo múi giờ `+07:00`.
* Nếu câu vừa có phạm vi tìm lịch (`date_hint = "tuần này"`) vừa có hạn chót (`deadline_hint = "thứ sáu"`), hệ thống áp dụng phép chặn cận trên `window_end = min(window_end, deadline)` để thuật toán tìm slot không bao giờ gợi ý khung giờ trễ hạn.
* Xử lý khi thiếu ngày hoặc chứa cụm thời gian mơ hồ (toàn bộ bằng code tất định, không dùng AI):
  * Trường hợp có cụm mơ hồ (*"lúc nào rảnh"*, *"sắp tới"*, *"vài hôm nữa"*...): Regex `_DATE_HINT_RE` trong [`services/nlu.py`](services/nlu.py#L153-L155) bắt cụm từ (hoặc `LLM` trích nguyên văn từ câu gốc rồi qua chốt chặn `_finalize`), sau đó hàm [`resolve_date_hint`](services/temporal.py#L103-L106) đối chiếu với danh sách hằng `_VAGUE` ([services/temporal.py#L21](services/temporal.py#L21)) để kết luận là mơ hồ và gắn `clarification_question` hỏi lại người dùng chốt ngày. <br>
  Vậy là một cụm có mơ hồ hay không là code deterministic quyết định, nên dù AI tìm ra một cụm và cho rằng là mơ hồ nhưng không nằm trong ds _VAGUE thì vẫn không tính, nếu AI tìm ra mà có trong ds hằng, mà hàm _finalize kiểm lại đúng là có tồn tại cụm đó trong prompt gốc thì okay, có cụm mơ hồ và tiến hành hỏi lại.
   * Lý do không để AI tự đánh giá cụm mơ hồ: Danh sách `_VAGUE` đã phủ các cách nói phổ biến; việc khóa bằng code tất định giúp không phải mở rộng schema JSON hay prompt `FEW_SHOT`, tránh rủi ro mô hình 8B hỏi vặn sai trên các mốc ngày rõ ràng, giữ độ trễ xử lý bằng `0` và chỉ cần bổ sung vào `_VAGUE` nếu muốn mở rộng thêm từ khóa.
  * Trường hợp câu hoàn toàn không nhắc tới ngày (`hint is None`): theo `resolve_date_hint` ([services/temporal.py#L53-L56](services/temporal.py#L53-L56)) là **không hỏi lại**, mà đặt `assumed = True` với cửa sổ mặc định `7` ngày tới (`[today, today + 6 days]`) để hệ thống gợi ý luôn khung giờ trống sớm nhất trong 7 ngày tới, không phải tốn lượt hỏi lại ngày cụ thể, cứ đưa ra khung rảnh sớm nhất, nếu user không thích thì user tự reschedule và thêm ngày cụ thể vào.


### 2.4. Thuật toán Tìm Khung giờ Trống Sort-and-Sweep ($O(N \log N)$) `[PIC: Lâm]`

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


### 2.5. Chấm điểm Slot, Bộ nhớ Từ chối, Chia nhỏ Việc dài (thành nhiều khối), Chỉnh sửa Đề xuất có nhiều khối và Hàng đợi FIFO `[PIC: Lâm]`

* **Chọn khung giờ tối ưu theo thang 35 điểm & Khung giờ rộng ([services/proposals.py](services/proposals.py#L77-L235)):** Hàm `_pick_slot` trượt bước `15` phút trong các khoảng trống khả dụng và dùng trực tiếp hàm `score_candidate_35` (kết hợp `_score` và `_compute_daily_busy_minutes`) để chấm đồng thời 4 yếu tố: 
   - tuân thủ buổi mong muốn (`preferred_time_of_day`) / né toàn khoảng với buổi cần tránh (`avoid_time_of_day`)
   - cân bằng tải ngày (`S1_balance`)
   - khoảng đệm trước `deadline` (không để sát deadline, `S2_margin`)
   - chống phân mảnh khoảng trống (`S4_packing`, ưu tiên đặt sát mép đầu/cuối của `gap` thay vì băm vụn giữa khoảng) <br>
kèm hệ số suy giảm nhẹ theo số ngày trễ (`-0.5 * day_offset`) để tránh dồn việc ngày nhẹ sang cuối tuần. Khi người dùng chỉ định khung giờ cụ thể (kể cả khoảng rộng như *"từ 2pm đến 5pm trong 1 tiếng"*), `_pick_slot` tìm khối phù hợp nằm gọn trong `[want_start, want_end]` thay vì ép độ dài phải bằng đúng cả khoảng.

* **Bộ nhớ Từ chối (`excluded_slots`):** Khi người dùng bấm `Reschedule` để nhờ AI tìm giờ khác, hệ thống truy ngược chuỗi `parent_id` của đề xuất để thu thập mọi khung giờ đã từng gợi ý trước đó và cắt bỏ ra khỏi các khoảng trống, tránh đề xuất lặp lại đúng giờ người dùng vừa từ chối. Khi người dùng đổi ý và nêu rõ giờ cụ thể bằng ngôn ngữ tự nhiên (`requested_start` và `requested_end`), hàm `_filter_ancestor_excluded` bỏ lọc các khung giờ tiền nhiệm trùng với khoảng giờ tường minh đó để người dùng có thể lấy lại khung giờ cũ.

* **Chia nhỏ Việc dài (`split_task`), Ghi đè 1 khối (`unsplit_proposal`) & Fallback khi vượt ngưỡng tập trung:** Nếu thời lượng vượt quá giới hạn làm việc liên tục (`max_block_minutes`, mặc định `180` phút) hoặc không có một khoảng trống đơn lẻ đủ dài, hàm đệ quy `split_task` chia công việc thành nhiều khối (mỗi khối tối thiểu `30` phút, tối đa `6` mảnh), chừa khoảng nghỉ `min_break_minutes` giữa các khối và lưu phần phụ vào `extra_slots_json`. Ngay cả khi AI bận (`fallback_mode = True`), nếu `duration > max_block_minutes`, hệ thống vẫn chạy `split_task` tất định để trả về thẻ `Proposal` chia khối thay vì bắt người dùng chọn tay toàn bộ (còn khi `duration <= max_block_minutes`, `ManualFallbackModal` gom các slot trống theo chip ngày, tối đa 5 slot/ngày, kèm nút `Pick Time Manually`). Đối với những hoạt động ngoại lệ cần liền mạch (như đi concert hay teambuilding), người dùng có thể bấm nút `"Keep as 1 continuous block"` trên thẻ `ProposalCard` gọi `POST /api/v1/proposals/{id}/unsplit`: hệ thống vẫn giữ nguyên `max_block_minutes` cho các lần sau và chỉ tìm 1 khoảng trống liên tục (`<= 720` phút, tránh lịch học và giờ ngủ) cho riêng đề xuất hiện tại (hoặc trả `409` nếu không đủ chỗ).

* **Chỉnh sửa Đề xuất có nhiều khối (`slots`):** Với thẻ đề xuất bị chia nhỏ nhiều khối (`extra_slots`), cửa sổ chỉnh sửa `Edit Proposal` hiển thị danh sách tick chọn (`All slots`, `Slot 1`, `Slot 2`, ...) để giữ nguyên các khối không được tick chọn (khóa kèm đệm nghỉ `min_break_minutes`) và chỉ xếp lại phần được chọn thông qua `target_slot_indices` trên cả `POST /api/v1/assistant/understand` lẫn `POST /api/v1/proposals/{id}/request-slot`.
**Lưu ý:**
   * Chỉ khi đúng 1 slot được chọn thì mới hiện bộ chọn ngày/giờ đóng (`DatePickerModal`, `Time30mPickerModal`) khóa ngày quá khứ và làm mờ các mốc giờ kết thúc nhỏ hơn hoặc bằng giờ bắt đầu; `Date`, `Start Time`, `End Time` được mở khóa và tự điền đúng ngày, giờ bắt đầu, giờ kết thúc của slot đang chọn. Khi sửa ngày/giờ cụ thể, FE gọi `POST /api/v1/proposals/{id}/request-slot` để kiểm tra xung đột lịch và giờ ngủ rồi sinh thẻ `Proposal` mới kèm lý do (`rationale`).
   * Khi tick từ 2 slot trở lên (`len(selected) > 1`, ví dụ `All slots` hoặc `Slot 2 + Slot 3`): một bộ 3 ô `Date / Start / End` đơn lẻ không thể biểu diễn đồng thời nhiều khung giờ tách rời nhau. Hệ thống **khóa mờ (disable)** 3 ô này, trả `_time_changed()` về `False` để tránh bấm nhầm gửi một khung giờ đè lên nhiều block, và hiện hướng dẫn rõ ngay bên dưới danh sách tick: người dùng có thể sửa `Title` (`Save Changes` qua `PATCH`) hoặc bấm `Describe Time in Chat (Ask AI)` để AI dời toàn bộ các slot đã chọn.
   * Khi bỏ tick hết (`len(selected) == 0`): khóa cả 3 ô ngày giờ lẫn nút `Describe Time in Chat (Ask AI)`, chỉ giữ lại khả năng sửa tiêu đề hoặc nhắc chọn ít nhất 1 slot.

* **Hàng đợi FIFO `InferenceBroker` ([services/inference_queue.py](services/inference_queue.py)):** Dùng hàng đợi vé `deque` kết hợp biến điều kiện `threading.Condition` để bảo đảm mỗi thời điểm chỉ có 1 yêu cầu suy luận chạy tới mô hình cục bộ, tránh quá tải GPU/VRAM; nếu đợi hàng quá `1.0s` sẽ ngắt ngay để không treo trải nghiệm người dùng.

* **Human-in-the-Loop (`Proposal` -> `Event`):** Đề xuất nháp chỉ lưu vào bảng `proposals` (`PROPOSED`). Chỉ khi người dùng bấm `Confirm`, hệ thống mới chạy kiểm tra trùng lịch cứng lần cuối (`check_hard_conflict`) rồi mới đổi trạng thái sang `CONFIRMED` và ghi vào bảng `events`. Các `Task` trung gian sinh từ luồng chat được gắn `is_queued = False` để không làm lẫn dữ liệu vào `Priority Tasks Queue` (`is_queued = True`, `status = PENDING`).
* **Sự kiện Lặp Thủ công & Xử lý Xung đột Theo ngày (`RECURRENCE_CONFLICTS`):** Khi tạo sự kiện từ nút `+` với `recurrence_rule` (`daily`, `weekdays`, `weekends`, `weekly`, `monthly`, `yearly`) và `recurrence_end_date` (tối đa 1 năm), BE kiểm tra trùng lịch toàn chuỗi trước khi ghi DB; nếu phát hiện ngày trùng, trả `409` kèm danh sách ngày và trạng thái khóa cứng (`can_override`) để FE hiển thị bảng xử lý từng ngày (`Skip` / `Override` / khóa cứng cho `CLASS`/`EXAM`). Tương tự, `UserPreference.study_program_locked` khóa chương trình học (`CLC`/`DAI_TRA`) sau lần chỉnh sửa đầu tiên để tránh thao tác đổi nhầm liên tục.

---

## Phần 3: Kỹ thuật Xử lý trong Tính năng Tìm kiếm Thông tin (`Information Searching`) `[PIC: Khôi]`

### 3.1. Tìm kiếm Lai (Hybrid SQL + Vector Search) và Tư duy Không dùng LLM

* **Vì sao Tra cứu Lịch cá nhân không gọi LLM?** Câu trả lời cho *"tuần sau mình thi môn gì"* phải chính xác tuyệt đối 100% theo dữ liệu thực trong DB. Nếu đưa cho LLM tự tóm tắt danh sách lịch, LLM có thể bỏ sót hoặc nhìn nhầm giờ/phòng. Vì vậy luồng Schedule Search dừng hẳn ở bước xếp hạng Vector rồi trả thẻ sự kiện có cấu trúc từ MySQL.
* **Thứ tự 2 pha ([services/search_engine.py](services/search_engine.py#L538-L646)):**
  1. **Pha SQL (Lọc cứng trước):** Truy vấn ngay những sự kiện thuộc đúng `owner_id`, chưa bị xóa mềm (`deleted_at IS NULL`), nằm trong khung thời gian, đúng `kind` và `room` (**CẦN CHÚ Ý**: nếu không mention đến `kind` hay `room` thì sao). Mục tiêu là vừa bảo mật chống xem chéo dữ liệu người khác (anti-IDOR), vừa thu hẹp tập candidates về đúng phạm vi cấu trúc.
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

## Phần 4: Chuyên sâu về RAG - Tham chiếu Học liệu và Sổ tay Chẩn đoán `[PIC: Khôi]`

### 4.1. Bản chất của RAG ("Bài thi mở sách" - Lab 6 CSC10014)

Theo tài liệu thực hành *Lab 6 - Adding AI to the Assistant, Safely* của giảng viên TS. Lê Thanh Tùng:
* Hỏi trực tiếp LLM giống như bắt sinh viên **thi đóng sách**: AI trả lời từ trí nhớ huấn luyện tổng quát nên không hề biết quy chế riêng của khoa/trường và có xu hướng **bịa thông tin mạch lạc** (hallucination).
* **RAG (Retrieval-Augmented Generation)** biến bài toán thành **thi mở sách**: tìm đúng đoạn văn bản quy định liên quan trước, rồi đưa đoạn đó cho AI và buộc AI chỉ được tổng hợp câu trả lời từ nguồn vừa tìm thấy (hoặc nói *"không biết / tài liệu không đề cập"* nếu không có căn cứ).
* Trong quy trình 4 khâu của RAG, **3 khâu là lập trình tất định** (tìm kiếm/truy xuất đoạn liên quan, kiểm tra ngưỡng để dừng sớm khi không có kết quả, và hậu kiểm trích dẫn/fallback) và **chỉ duy nhất khâu diễn đạt lại văn bản** là giao cho LLM.

### 4.2. Chia đoạn (Chunking) & Tìm kiếm Lai Học vụ trong Hệ thống

* **Chiến lược `chunk_text` hiện tại ([services/rag.py](services/rag.py#L132-L197)):**
  * Đọc văn bản theo từng dòng không rỗng để **không bao giờ cắt ngang một dòng thời khóa biểu hoặc một dòng quy định ngắn**. Với các dòng dài vượt quá `CHUNK_CHARS = 400`, hàm `_split_long_line` chia theo ranh giới câu trước rồi mới chia theo khoảng trắng.
  * Gom các đơn vị vào từng đoạn dài tối đa `CHUNK_CHARS = 400` ký tự; phần gối đầu `CHUNK_OVERLAP = 80` ký tự chỉ giữ lại trọn vẹn các đơn vị cuối cùng nằm gọn trong `80` ký tự để tránh cắt ngang giữa từ hoặc giữa câu.
  * Mỗi chunk được lưu kèm tên nguồn (`source`) và vector 512 chiều trong tệp chỉ mục vector cục bộ (`VectorIndex`, tệp `owner_0.idx` hoặc thư mục `data/rag/academic_kb`).
* **So sánh với chiến lược gắn siêu dữ liệu theo mục (`H26#5.3` trong Lab 6):** Trong Lab 6, tài liệu Markdown học vụ được chia **mỗi mục là một chunk** kèm metadata (`doc_id`, `title`, `version`, `owner`) để khi truy xuất có thể chỉ đích danh số hiệu văn bản, phiên bản và điều khoản gốc.
* **Cách Hệ thống thực thi Hybrid RAG 6 bước ([services/search_engine.py](services/search_engine.py)):**
  1. **Chốt chặn đầu vào:** Loại trừ lệnh xếp lịch (`is_scheduling_command` điều hướng sang `AI Assistant`) và câu hỏi lịch cá nhân gõ nhầm tab (`_is_personal_schedule_query` nhắc chuyển sang `My Schedule`, 0 gọi LLM).
  2. **Bước 1 (Chuẩn hóa & Mở rộng câu hỏi):** Làm sạch chuỗi (`NFC`, bỏ ký tự điều khiển, cắt `500` ký tự), chuẩn hóa teencode, ghép mã môn tách chữ-số (`csc 10008 -> CSC10008`), bung viết tắt môn học và thuật ngữ học vụ/song ngữ (`_expand_kb_abbreviations`, bao gồm `dkhp`, `ctda`, `tcta`, `clc`, `kltn`, `drl`, `graduation`, `credits`, `cntt`...). Nếu câu hỏi là tiếng Anh thuần (`_is_english_academic_query`), gọi LLM dịch từ khóa ngắn với timeout `<= 4.0s`, kết nối TCP `<= 2.5s`, `max_tokens = 64` (ghi log tác vụ `academic_rag_translate`), hoặc rơi an toàn về từ điển tĩnh nếu lỗi/quá hạn.
  3. **Bước 2-3 (Truy xuất Lai có cấu trúc + Vector & Lọc nhiễu có điều kiện):** Kho tri thức học vụ được tự nạp khi khởi động qua `_academic_seed_dirs()` trong [`main.py`](main.py) (hỗ trợ `ACADEMIC_KB_DATA_DIR` / `ACADEMIC_KB_CRAWLER_DIR` trong Docker cùng volume bền vững `backend_rag` / `backend_logs`). Hệ thống quét đồng thời 7 trong 8 bảng SQL `kb_*` (`KbSource`, `KbFaculty`, `KbDepartment`, `KbLecturer`, `KbProgram`, `KbCourse`, `KbAchievement`; trừ bảng nối `KbCourseLecturer`, các bảng nội dung lọc `APPROVED` và `KbLecturer` kiểm tra thêm `is_active`, còn `KbFaculty`/`KbSource` không có cột `review_status`) qua `_retrieve_structured_kb_hits` (khớp từ nguyên vẹn `_token_set`, ranh giới cụm từ `_contains_whole_phrase`, hỗ trợ tên một phần/đảo thứ tự và ưu tiên chức vụ theo bộ môn/khoa ở mức `0.96`) và kho vector học vụ cục bộ (`rag.retrieve(..., log_misses=True)` với `MIN_SCORE = 0.22`). Riêng với tra cứu thực thể trực tiếp ngắn (`_is_direct_entity_lookup`), hệ thống thu hẹp ngữ cảnh quanh `direct_entity_hits` (`>= 0.90`, tiền tố `"Giảng viên:"`/`"Học phần:"`) và giữ đoạn vector `>= 0.70` hoặc khớp đủ `sig_tokens`; kết quả hai nguồn được đan xen để lấy tối đa `top_k` trích dẫn, và dừng trước LLM nếu rỗng.
  4. **Bước 4 (Đóng gói Ngữ cảnh giới hạn & Khóa phạm vi HCMUS):** Hàm `_pack_rag_context` ([services/search_engine.py#L992-L1007](services/search_engine.py#L992-L1007)) đánh số `[1], [2]...` trong giới hạn `MAX_RAG_CONTEXT_CHARS = 2400` ký tự ([services/search_engine.py#L812](services/search_engine.py#L812)); `ACADEMIC_RAG_SYSTEM_PROMPT` khóa phạm vi HCMUS, cấm nêu tên trường khác và yêu cầu gắn rõ khoa/chương trình khi trích dẫn con số.
  5. **Bước 5-6 (Sinh câu trả lời qua vLLM & Hậu kiểm Từ chối/Fallback):** Gửi qua hàng đợi FIFO với `temperature = 0.1`. Bộ phát hiện `_is_academic_rag_refusal` phân biệt từ chối toàn phần (xóa `citations` để tránh lộ nguồn nhiễu) với trả lời bán phần có nội dung thực chất; nếu LLM từ chối sai trên tra cứu thực thể trực tiếp (`is_direct_lookup`), hệ thống trả thẳng dữ liệu `direct_entity_hits` đã xác thực. Nếu `vLLM` quá hạn hoặc sập, hệ thống bật `fallback_mode = True` với `answer` chỉ chứa thông báo trạng thái ngắn gọn (+ `ENGLISH_QUERY_VN_OUTPUT_NOTE` nếu hỏi tiếng Anh), còn trích đoạn gốc chỉ nằm một lần trong danh sách `citations` bên dưới.

### 4.3. Sổ tay Chẩn đoán 2 Bước khi RAG Trả lời Dở (Theo Ghi chú Giảng viên)

Khi kiểm thử thấy hệ thống RAG trả lời sai, thiếu ý hoặc lạc đề, ta tuyệt đối không đoán mò mà kiểm tra tuần tự đúng **2 tầng** sau:

#### Bước 1: Kiểm tra Tầng Truy xuất (Retrieval Quality)

Trước hết, thử truy xuất với `top_k` nhỏ (ví dụ **`top_k = 2`**) và kiểm tra danh sách trích dẫn trả về (qua `citations` trong response, trường `retrieved_context` trong `logs/ai_errors.jsonl`, hoặc in log kiểm thử trong terminal):

1. **Tình huống 1A - Top-2 hoàn toàn KHÔNG liên quan đến câu hỏi ban đầu:**
   * **Kiểm tra đồng nhất không gian Vector DB và Query:** Vector lưu trong DB (`.idx`) lúc nạp tài liệu và vector của câu hỏi lúc truy vấn bắt buộc phải được tạo bởi **cùng một hàm `embed`**, cùng chuẩn hóa `fold()`, cùng từ điển viết tắt `_EMBED_ABBREVIATIONS` và cùng số chiều (`512`).
   * **Lỗi hay gặp trong dự án:** Nếu lập trình viên bổ sung từ viết tắt mới vào `_EMBED_ABBREVIATIONS` hoặc chỉnh `_WEEKDAY_CANONICAL_PATTERNS` trong [services/rag.py](services/rag.py#L40-L92) nhưng lại **quên nạp lại (re-index)** các tệp `.idx` cũ, vector câu hỏi lúc search sẽ lệch hệ quy chiếu so với vector đã lưu trong DB, dẫn đến điểm Cosine thấp hoặc trượt kết quả.
   * **Kiểm tra ngưỡng lọc:** Nếu `best score < MIN_SCORE (0.22)`, `rag.retrieve` ghi nhận mã `RAG_LOW_SCORE` vào `logs/ai_errors.jsonl` kèm nội dung đoạn có điểm cao nhất để người phát triển soi lại xem tại sao điểm lại thấp.

2. **Tình huống 1B - Top-2 có chữ liên quan thật, nhưng nội dung lấy ra lại SAI hoặc LỖI THỜI so với bản chất câu hỏi:**
   * **Ví dụ kinh điển:** Trong bộ quy chế có *Luật 264 nội dung "sửa đổi, bổ sung Luật 263"*, nên văn bản Luật 264 vẫn nhắc tên cụm từ của Luật 263, còn Luật 263 gốc lại chứa toàn bộ đoạn mô tả chi tiết khớp rất nhiều từ khóa của câu hỏi. Khi người dùng hỏi về quy định đó, bộ tìm kiếm có thể kéo nhầm **chunk của Luật 263 cũ** lên Top 1 vì mật độ từ khớp bề mặt cao hơn.
   * **Nguyên nhân gốc nằm ở Kỹ thuật Tách Chunk và Siêu dữ liệu (Chunking & Metadata):**
     * Nếu chỉ cắt đều `400` ký tự thuần túy theo số ký tự (`CHUNK_CHARS = 400`), tiêu đề điều khoản cha hoặc ghi chú *"được sửa đổi bởi Luật 264"* có thể bị rớt ở chunk trước đó, làm chunk chứa điều khoản mất ngữ cảnh hiệu lực.
     * Kho vector hiện tại xếp hạng thuần túy theo điểm tương đồng văn bản, chưa có trường trạng thái hiệu lực (`superseded_by`) hay trọng số ưu tiên phiên bản mới.
   * **Hướng xử lý triệt để khi gặp lỗi này:**
     1. **Section-aware Chunking (như gợi ý trong Lab 6):** Chia chunk theo ranh giới Điều/Khoản/Mục và **gắn kèm tiêu đề cha + metadata phiên bản/ngày hiệu lực** vào đầu mỗi chunk trước khi `embed`.
     2. **Hợp nhất văn bản trước khi nạp (Consolidation):** Với văn bản sửa đổi bổ sung, hợp nhất phần sửa đổi vào văn bản gốc (hoặc gắn cờ loại bỏ chunk cũ đã hết hiệu lực khỏi chỉ mục) ngay ở khâu chuẩn bị dữ liệu DB/Admin.
     3. **Tăng cường Metadata Filtering / Re-ranking:** Lọc hoặc cộng điểm ưu tiên cho tài liệu có phiên bản/năm ban hành mới hơn khi hai đoạn có cùng chủ đề.

#### Bước 2: Kiểm tra Tầng Đẩy Ngữ cảnh vào LLM (Context Injection & Generation)

Nếu Bước 1 đã xác nhận Top-2 chứa đúng đoạn tài liệu trả lời hoàn hảo cho câu hỏi nhưng câu trả lời cuối cùng của AI vẫn dở, ta kiểm tra ngay xem **context có thực sự được đẩy đủ vào LLM hay không**:

1. **Kiểm tra quá trình đóng gói `_pack_rag_context`:**
   * Tổng dung lượng ngữ cảnh bị giới hạn bởi `MAX_RAG_CONTEXT_CHARS = 2400` ([services/search_engine.py#L812](services/search_engine.py#L812), [services/search_engine.py#L992-L1007](services/search_engine.py#L992-L1007)). Nếu đoạn đứng đầu hoặc các dòng `kb_*` quá dài, đoạn chứa đáp án nằm ở vị trí sau có thể bị cắt bớt dấu `...` hoặc bị loại khỏi `context_block` trước khi gửi tới LLM.
   * Ngược lại, trong cửa sổ tối đa `2048` token của `vLLM`, nếu câu hỏi cộng ngữ cảnh cộng `300` token đầu ra vượt ngân sách token, `vLLM` sẽ từ chối hoặc cắt bớt phần đầu ngữ cảnh.
2. **Cách tự kiểm tra trực tiếp trên máy chủ BE:**
   * Mở `logs/ai_calls.jsonl` (hoặc bật `ENABLE_DEBUG_API=1` cùng `DEBUG_API_KEY` để gọi `GET /api/v1/debug/logs` kèm header `X-Debug-Key`, xem [`main.py`](main.py); lưu ý endpoint này mặc định trả `404` và tự che `user_id`, `prompt`, `raw_output` khi trả về) để kiểm tra bản ghi cuộc gọi `academic_rag`: xem `status` (`OK` hay `FALLBACK`), `latency_ms` và `usage`.
   * Kiểm tra `logs/ai_errors.jsonl` nếu `fallback_mode = True`: xem AI bị ngắt vì `TIMEOUT` (vượt `8.0s`) hay `INFRA_CRASH` (sai endpoint/vLLM chưa bật/bị chặn allowlist `LLM_ALLOWED_HOSTS`).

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
4. **BM25 Ranking Function (đối chiếu tìm kiếm văn bản học liệu Lab 6):** Stephen Robertson và Hugo Zaragoza, *The Probabilistic Relevance Framework: BM25 and Beyond*, Foundations and Trends in Information Retrieval, 2009.
5. **JSON Web Token (JWT):**
   * M. Jones, J. Bradley, N. Sakimura, *JSON Web Token (JWT)*, IETF RFC 7519 (2015).
