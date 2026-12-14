# Đặc tả Kỹ thuật Tính năng: Tìm kiếm Thông tin (Information Searching)

> **Bảng dẫn đọc nhanh theo PIC (dựa trên [`BE_team_task_description.md`](BE_team_task_description.md)):**
> * **`[PIC: Khôi]`:** Toàn bộ nghiệp vụ **[Nhánh 1: Personal Schedule Query]** (SQL + Vector 2 tầng, không LLM) và **[Nhánh 2: Academic Affairs Q&A]** (Hybrid Retrieval: Structured `kb_*` + BM25 + Multilingual E5 + RAG) tại [routers/search.py](routers/search.py) (Mục 1), [services/search_engine.py](services/search_engine.py) (Mục 1-2), [services/rag.py](services/rag.py), [services/kb_models.py](services/kb_models.py).
> * **`[PIC: Lâm]`:** Chỉ phần tìm khoảng trống `POST /api/v1/search/free-slots` và hàm `find_free_slots` / `find_user_free_slots` tại [routers/search.py](routers/search.py) (Mục 2) và [services/search_engine.py](services/search_engine.py) (Mục 3).

---

## 1. Phân tích Đầu vào & Định nghĩa Bài toán (What & Scope) `[PIC: Khôi]`

Trước khi trình bày các bước cài đặt kỹ thuật, phần này làm rõ **đầu vào thực tế của hệ thống** (cả câu truy vấn người dùng lẫn đặc điểm kho dữ liệu) và **phạm vi bài toán** mà từng nhánh trong Feature 2 giải quyết. Mọi lựa chọn kỹ thuật ở Mục 2 và Mục 3 đều bắt nguồn trực tiếp từ các phân tích tại đây.

### 1.1. Phân tích Đầu vào của Feature 2

#### A. Đầu vào của `[Nhánh 1: Personal Schedule Query]`
* **Câu truy vấn của người dùng (`q`, `0..500` ký tự) & Bộ lọc tường minh (`kind`, `start_from`, `end_until`, `room`, `top_k`):** Người dùng nhập câu tìm kiếm ngắn bằng tiếng Việt (có dấu, không dấu hoặc teencode), viết tắt môn học (ví dụ `"xstk"`, `"ctdl"`), hoặc chủ đề rộng (ví dụ `"môn toán tuần sau"`, `"lịch thi buổi chiều"`).
* **Tập dữ liệu đích (`events`, `courses` trong MySQL):** Là dữ liệu cá nhân có cấu trúc chặt chẽ (`owner_id`, `start_time`, `end_time`, `kind`, `room`, `course_code`, `deleted_at`). Mỗi sự kiện là bản ghi độc lập, ngắn gọn, yêu cầu độ chính xác tuyệt đối về giờ giấc và cô lập hoàn toàn theo tài khoản đăng nhập.

#### B. Đầu vào của `[Nhánh 2: Academic Affairs Q&A]`
* **Câu truy vấn của người dùng (`query`, `1..1000` ký tự) & Tham số `top_k` (`1..10`, mặc định `3`):** Gồm hai nhóm nhu cầu chính:
  1. **Truy vấn thực thể cấu trúc:** Hỏi thông tin cụ thể về giảng viên, khoa, bộ môn, chương trình đào tạo, mã môn học hoặc thành tích.
  2. **Truy vấn văn bản học vụ tự nhiên:** Hỏi về quy chế đào tạo, điều kiện tốt nghiệp, cảnh cáo học vụ, học phí, đăng ký học phần bằng tiếng Việt hoặc tiếng Anh (có chứa từ viết tắt như `dkhp`, `ctdt`, `clc`, `kltn`, `drl`).
* **Khảo sát thực tế kho dữ liệu `database/UniInfo` & Quy trình Tiền xử lý Offline trước khi `[Nhánh 2]` chạy:**
  * **Bước 1 - Thu thập (`kb_crawler.py`):** Cào công khai **197 trang** Markdown từ **7 miền website** của trường (`fit`: 47 trang, `math`: 44 trang, `fbb`: 43 trang, `hcmus`: 23 trang, `stsv`: 20 trang, `ctda`: 10 trang, `tuyensinh`: 10 trang), tổng dung lượng **1,299,449 ký tự**. Độ dài trang phân bố rất lệch: trang trung vị dài **2,635 ký tự**, trong khi trang dài nhất lên tới **508,078 ký tự** (và có 3 trang danh mục ngắn chỉ chứa tiêu đề liệt kê trong `fbb` và `fit`). Các tệp PDF trên website bị bộ thu thập HTML bỏ qua.
  * **Bước 2 - Phân tách thành 2 nhóm dữ liệu bằng quy tắc tất định (`kb_extract.py` -> `kb_load.py` song song `load_into_backend_kb.py`):** Hệ thống không dùng phân loại cảm tính mà áp dụng luật khớp URL và mẫu cấu trúc Markdown cố định trong `kb_extract.py`:
    1. **Nhóm 1 - Trích xuất vào `database/UniInfo/structured/*.json` -> nạp 7 bảng `kb_*` trong MySQL (`kb_load.py`):** Chỉ các trang khớp chính xác mẫu URL và cấu trúc trích xuất của từng loại thực thể mới đi qua bộ bóc tách:
       * `faculties.json` (3 khoa): Trang giới thiệu chỉ định của `fit` (`/gioi-thieu-chung`), `math` (`/gioi-thieu`), `fbb` (`/ve-khoa-sinh-hoc-cong-nghe-sinh-hoc.html`), lấy đoạn văn đầu tiên (`first_paragraph`, `>= 100` ký tự).
       * `departments.json` (13 bộ môn) & `lecturers.json` (340 giảng viên): Khớp trang `thong-tin-doi-ngu` (dạng `- <Học hàm/vị>. <Họ tên>` qua `TITLE_RE`), trang `sau-dai-hoc` + `giang-vien` (`<title> <name> hiện là/đang/công tác`, gạch đầu dòng môn/lĩnh vực, regex chức vụ `HEAD_ROLE_RE`), trang `gioi-thieu/bcn-khoa` (`#### (Phó) Trưởng Khoa` + `###### <Họ tên>`, phần `### GIỚI THIỆU CÁC BỘ MÔN` với `#### Bộ môn <Tên>`), và trang Toán `/gioi-thieu/doi-ngu-chuyen-mon` (`### Bộ môn X` kèm `#### <title> <name>`).
       * `programs.json` (17 CTĐT): Khớp regex URL ngành cụ thể của `fit` (`dai-hoc/(chuong-trinh-chuan|chuong-trinh-tien-tien|chat-luong-cao|cu-nhan-tai-nang|tri-tue-nhan-tao)` hoặc `sau-dai-hoc/chuong-trinh-viet-phap`) và `math` (`dao-tao-dai-hoc/chuong-trinh-(chuan|tcta|cntn)(/nganh-...)`), trích tên ngành, đoạn mô tả và `Mã ngành`.
       * `achievements.json` (454 thành tích): Khớp `nghien-cuu/nhom-nghien-cuu` (`###### <Tên nhóm>`) và `nghien-cuu/.../cong-bo-khoa-hoc` (heading năm 4 chữ số `(19|20)\d{2}` theo sau bởi dòng `- ...`, ghép tác giả với giảng viên qua `match_lecturers`).
       * `kb_sources` nạp từ `index.json` (`197` trang). Riêng `kb_courses` và bảng nối `kb_course_lecturers` hiện có **0 dòng** ở luồng tự động nạp vì danh sách môn học/đề cương chi tiết trên website trường nằm trong tệp PDF (bị bộ cào HTML bỏ qua theo thiết kế), nên câu hỏi về học phần hiện truy xuất từ kho văn bản Markdown.
       * Khi chạy `kb_load.py` mặc định trên CLI, dòng mới nhận `review_status = "PENDING"` để kiểm duyệt; truyền cờ `--approve` (hoặc hàm `_bootstrap_academic_kb_if_empty` trong `main.py` tự gọi `load(..., approve=True)` khi DB rỗng lúc khởi động BE) sẽ gán `review_status = "APPROVED"`, còn `KbLecturer.is_active` mặc định `True` theo `models`/`kb_models`.
    2. **Nhóm 2 - Nạp toàn bộ 197 trang Markdown vào kho văn bản (`load_into_backend_kb.py --rebuild` -> `owner_0.idx`):** Tất cả `197` trang (bao gồm quy chế, sổ tay sinh viên, tuyển sinh, thông báo học phí lẫn các trang dài/tự do không có mẫu danh mục cố định) đều được phân đoạn có cấu trúc (`3,845` chunks) và đánh chỉ mục BM25 + vector vào `owner_0.idx`.
* **5 Nhận định cốt lõi (Insights) rút ra từ đầu vào `database/UniInfo`:**
  1. **Độ dài tài liệu phân cực mạnh (`2,635` trung vị vs `508,078` cực đại):** Nếu cắt cứng theo số ký tự đều nhau (ví dụ 400 ký tự), ranh giới giữa hai Chương/Mục sẽ bị dính vào cùng một đoạn (lỗi kinh điển *"300 ký tự cuối Chương 1 dính với 180 ký tự đầu Chương 2"*), vừa làm nhiễu vector tìm kiếm vừa khiến AI ghép nhầm quy định.
  2. **Sự hiện diện của hàng trăm thực thể lặp và chức danh (340 giảng viên, 17 CTĐT, 454 thành tích):** Nhiều giảng viên hoặc chương trình trùng tên đệm/tên khoa; truy xuất văn bản thuần dễ trộn nhầm thuộc tính của người này sang người kia nếu không có bảng quan hệ chuẩn hóa `kb_*`.
  3. **Tính chất phân tầng giữa "dữ liệu tra cứu thực thể" và "văn bản quy chế/hướng dẫn":** Thông tin khoa/bộ môn/giảng viên/thành tích có khung trường cố định -> tách sang MySQL `kb_*`; ngược lại văn bản quy chế, điều kiện học vụ, tuyển sinh mang tính diễn giải dài -> giữ ở dạng tài liệu văn bản chia đoạn theo cấu trúc.
  4. **Sự đồng thời tồn tại của truy vấn từ khóa chính xác và truy vấn lệch từ vựng:** Người dùng vừa tra mã môn chính xác (`CSC10008`), số Điều/Khoản (`Điều 18`), vừa hỏi bằng câu văn tự nhiên hoặc tiếng Anh lệch từ vựng so với câu chữ hành chính trong quy chế.
  5. **Kho tri thức cập nhật offline định kỳ bởi Host operator:** Toàn bộ dữ liệu học vụ do nhóm phát triển thu thập công khai và nạp lại theo đợt (`--rebuild`), không mở cho người dùng tự upload -> tối ưu cho kiến trúc chỉ mục cục bộ tái lập nguyên tử trên một máy chủ host.

### 1.2. Định nghĩa Bài toán & Biên giới Phạm vi

* **Bài toán `[Nhánh 1: Personal Schedule Query]`:** Cho câu truy vấn $q$, tập bộ lọc tường minh và tập sự kiện $E_u$ cô lập theo `owner_id = u`, hệ thống phải lọc đúng 100% sự kiện thỏa mãn ràng buộc thời gian/loại/phòng, xếp hạng theo mức độ khớp ngữ nghĩa chủ đề với $q$ bằng xử lý tất định + tìm kiếm vector không gọi LLM, bảo đảm **0% bịa đặt** và trả về tối đa `top_k` thẻ sự kiện.
* **Bài toán `[Nhánh 2: Academic Affairs Q&A]`:** Cho câu hỏi học vụ $q \in [1, 1000]$ ký tự của người dùng, hệ thống phải truy xuất được tối đa `top_k` bằng chứng xác thực từ 2 nguồn (bảng `kb_*` đã duyệt và chỉ mục 197 trang `database/UniInfo`), tổng hợp câu trả lời tiếng Việt súc tích bám sát nguồn kèm liên kết URL `https://...` công khai để kiểm chứng, hoặc từ chối/dừng sớm trước khi gọi LLM nếu không tìm thấy bằng chứng đạt ngưỡng tin cậy.
* **Định nghĩa rõ biên giới phạm vi cho `[Nhánh 2: Academic Affairs Q&A]` - Bài toán Độ lệch Từ vựng Vừa phải (Moderate Vocabulary Mismatch):**
  * Trong điều kiện triển khai trên một máy chủ host tiết kiệm tài nguyên (ưu tiên VRAM cho `Llama 3.1 8B`), cài đặt hiện tại được định nghĩa để giải quyết tốt các truy vấn có **độ lệch từ vựng từ thấp đến vừa phải (Moderate Vocabulary Mismatch)**:
    1. Lệch hình thái và chính tả tiếng Việt: không dấu, teencode, mã môn tách khoảng trắng (`csc 10008`), viết tắt học vụ thông dụng (`dkhp`, `clc`, `ctdt`, `kltn`, `drl`...).
    2. Lệch diễn đạt đồng nghĩa phổ thông hoặc chuyển ngữ song ngữ Anh-Việt nằm trong phạm vi biểu diễn của mô hình embedding đa ngữ nhỏ gọn (`intfloat/multilingual-e5-small`).
    3. Khớp chính xác thuật ngữ chuyên ngành, mã môn học phần, số Điều/Khoản và tên thực thể có cấu trúc (`kb_*`).
  * Các trường hợp ngoài biên (ví dụ: tiếng lóng chưa từng xuất hiện trong ngữ liệu và không mang ngữ nghĩa đồng nghĩa chuẩn, hoặc câu hỏi đòi hỏi suy luận tổng hợp nhiều bước nối qua hàng chục văn bản vượt quá ngân sách `2400` ký tự ngữ cảnh) được xác định rõ là nằm ngoài phạm vi bảo đảm của cấu hình hiện tại.

---

## 2. Phân rã Bài toán -> Lựa chọn Công nghệ & Kỹ thuật (Why Each Tech Exists) `[PIC: Khôi]`

### 2.1. Phân rã `[Nhánh 1: Personal Schedule Query]`

| Bài toán con (Sub-problem) | Yêu cầu cần đạt | Công nghệ / Kỹ thuật lựa chọn & Lý do |
| :--- | :--- | :--- |
| **1. Tách luồng hành động & Đọc thuần** | Ngăn user gõ nhầm lệnh tạo/xóa lịch vào ô tìm kiếm chỉ đọc | Nhận diện lệnh xếp lịch tất định (`is_scheduling_command`) điều hướng sang tab `AI Assistant`. |
| **2. Tách ràng buộc & Cô lập sở hữu** | 100% không rò rỉ dữ liệu user khác; đúng ngày/buổi/phòng | Chuẩn hóa teencode/dấu + regex ngày có ranh giới `\b` (`prefer_future=False` để tra cứu được lịch quá khứ) + SQLAlchemy lọc cứng `owner_id` và `deleted_at IS NULL`. |
| **3. Khớp từ khóa + Chủ đề rộng (0 LLM)** | Tìm được cả `"xstk"` lẫn `"môn toán"` mà không lộ dữ liệu cá nhân ra ngoài và không bịa giờ/phòng | **Kiến trúc Vector 2 tầng không LLM**: Tầng 1 ghép `SEMANTIC_CONCEPT_CLUSTERS` (9 cụm môn học) + `rag.embed` (Feature Hashing 512d) + điểm từ vựng; Tầng 2 (`ENABLE_NEURAL_SEARCH_FALLBACK=1`) nạp lười `paraphrase-multilingual-MiniLM-L12-v2` trên CPU chỉ khi Tầng 1 thiếu kết quả. |
| **4. Hậu kiểm chuẩn hóa hiển thị** | Biên thời gian chính xác theo giờ Việt Nam | Kiểm tra lại biên `[window_start, window_end]`, quy đổi sang ISO 8601 `+07:00`. |

### 2.2. Phân rã `[Nhánh 2: Academic Affairs Q&A]`

Từ các nhận định ở Mục 1.1.B và biên giới bài toán ở Mục 1.2, Nhánh 2 được phân rã thành **6 bài toán con**:

| Bài toán con (Sub-problem) | Vấn đề gốc từ dữ liệu / truy vấn | Công nghệ / Kỹ thuật lựa chọn & Lý do |
| :--- | :--- | :--- |
| **1. Chuẩn hóa & Chốt chặn điều hướng** | Câu hỏi dính lệnh xếp lịch, hỏi lịch cá nhân nhầm tab, thiếu dấu, tách mã môn, viết tắt học vụ | `sanitize_prompt` + `normalize_text` + ghép mã môn + từ điển `_KB_ABBREVIATIONS` + chốt chặn `_is_personal_schedule_query` (dừng với 0 LLM nếu hỏi lịch cá nhân). |
| **2. Phân đoạn văn bản bảo toàn cấu trúc (Structure-aware Chunking)** | Văn bản phân bố dài lệch (`508 KB` max) và có phân cấp `Chương / Điều / Mục`; cắt cứng làm trộn ngữ cảnh 2 mục cạnh nhau và làm trang chỉ chứa heading bị mất nội dung | **Cắt theo ranh giới tiêu đề cấu trúc (`chunk_markdown_structured`) + Contextual Header (`[<doc_title> > <current_section>]\n`)**: tách riêng từng section theo Markdown `#` / `Chương` / `Điều` / `Mục`, giữ nguyên section `<= 900` ký tự, chỉ chia nội bộ (`<= 500` ký tự, gối đầu `80`) nếu section quá dài, bảo đảm **0 trộn chéo section** và không làm rớt các trang danh mục chỉ có heading. |
| **3. Truy xuất dữ liệu hỗn hợp (Thực thể cấu trúc + Từ khóa hiếm + Ngữ nghĩa đa ngữ)** | Không một phương pháp đơn lẻ nào xử lý tốt cả 3: tra giảng viên/khoa không nhầm người, khớp chính xác mã môn/số Điều, và hiểu đồng nghĩa Anh-Việt | **Truy xuất 3 luồng bổ trợ:** (a) **MySQL `kb_*`** cho thực thể cấu trúc với khớp từ nguyên vẹn và độ tin cậy `>= 0.90`; (b) **Sparse Lexical `BM25Index`** ($k_1=1.5, b=0.75$) giữ độ sắc bén với từ khóa hiếm/mã môn/số Điều nhờ trọng số IDF và chuẩn hóa độ dài chunk; (c) **Dense Multilingual `intfloat/multilingual-e5-small`** (`"query: "` / `"passage: "`) giải quyết *Moderate Vocabulary Mismatch* và hỏi đáp song ngữ Anh-Việt trực tiếp trong không gian vector (loại bỏ bước gọi LLM dịch trung gian `EN->VN` khi E5 hoạt động). Có lớp fallback tự động về `feature-hash-512` nếu máy chưa cài `sentence-transformers`. |
| **4. Hợp nhất & Tái xếp hạng (Union -> Cross-Encoder)** | BM25 ($[0, +\infty)$) và Cosine E5 ($[-1, 1]$) khác hoàn toàn hệ quy chiếu đơn vị nên không cộng tuyến tính $\alpha \cdot \text{BM25} + \beta \cdot \text{Cosine}$; còn RRF ($1/(k_0 + r)$) chỉ cộng thứ hạng một cách cơ học mà không đọc nội dung thực của câu hỏi và đoạn văn | **`Union (Top-5 mỗi nguồn, tối đa 15 cặp) -> Multilingual Cross-Encoder` (`cross-encoder/mmarco-mMiniLMv2-L12-H384-v1`) trong `_rank_academic_candidates`:** Gom tập hợp (Union) tối đa Top-5 từ mỗi nguồn (`kb_*`, BM25, Dense E5) và khử trùng lặp thành tối đa `15` cặp `(query, chunk)` cho Cross-Encoder đọc chéo (full self-attention) để chấm độ liên quan ngữ nghĩa thực chất và chuẩn hóa sigmoid về `(0, 1)`. Nếu môi trường thiếu `sentence-transformers`, tự động fallback xen kẽ theo thứ tự ưu tiên tất định. *(Giữ bộ lọc chặt `direct_entity_hits` cho tra cứu thực thể trực tiếp).* |
| **5. Tổng hợp "Open-Book" & Chống bịa đặt** | LLM dễ bịa quy chế ngoài dữ liệu hoặc sập kết nối làm mất câu trả lời | **Dừng sớm (Short-circuit)** nếu kết quả truy xuất rỗng -> **Open-Book RAG** (`MAX_RAG_CONTEXT_CHARS = 2400`, `temperature = 0.1`, FIFO 1-slot `broker`, khóa phạm vi HCMUS) -> **False-Refusal Guard** -> **Excerpt Fallback** trả thẻ nguồn gốc `https://...` một lần duy nhất khi AI bận. |
| **6. Hiệu năng nạp chỉ mục trên Single Host** | Đọc và `json.loads` lặp lại tệp `.idx` (`~35.94 MB` với `3,845` chunks) ở mỗi request làm tăng độ trễ I/O | **Cache trong RAM theo `mtime` (`_INDEX_CACHE`)** kết hợp khóa `.idx.lock`, `os.replace` nguyên tử khi `--rebuild` offline, và cơ chế tự dựng lại lúc khởi động BE nếu `owner_0.idx` rỗng hoặc hỏng định dạng. |

---

## 3. Đặc tả Kỹ thuật & Luồng Xử lý Chi tiết (How) `[PIC: Khôi]` *(riêng `/free-slots` là `[PIC: Lâm]`)*

### Bảng Định danh 5 Thuật toán Cốt lõi Feature 2 (Thứ tự Chuẩn dùng làm Cơ sở cho Báo cáo)

| Mã Thuật toán | Nhánh áp dụng | Tên Thuật toán | Module Triển khai Chính | Chức năng Cốt lõi |
| :--- | :--- | :--- | :--- | :--- |
| **`Algo 1`** | `[Nhánh 2 - Offline & Startup]` | Offline Data Ingestion & Structure-Aware Indexing | `kb_crawler.py`, `kb_extract.py`, `kb_load.py`, `load_into_backend_kb.py`, `services/rag.py`, `main.py` | Cào `197` trang -> tách `kb_*` (`827+` bản ghi) và `chunk_markdown_structured` (`900`/`500` + Contextual Header + E5 384d) -> `owner_0.idx`; tự rebuild lúc khởi động BE nếu rỗng/hỏng. |
| **`Algo 2`** | `[Nhánh 1: Personal Schedule Query]` | Query Normalizer, Deterministic SQL Filter & 2-Tier Offline Vector Search (Zero-LLM) | `routers/search.py`, `services/search_engine.py`, `services/rag.py::embed` | Chuẩn hóa `\b` (`prefer_future=False`), lọc cứng SQL theo `owner_id`, xếp hạng Vector 2 tầng (`Hash 512d` + 9 cụm môn / `CPU MiniLM` tùy chọn) và định dạng `+07:00` với **0 LLM**. |
| **`Algo 3`** | `[Nhánh 2: Academic Affairs Q&A]` | Query Prep & 3-Stream Hybrid Retrieval | `services/search_engine.py`, `services/rag.py` | Chặn lịch cá nhân, bung `_KB_ABBREVIATIONS`, bỏ dịch `EN->VN` qua LLM khi E5 bật, và quét 3 luồng: `MySQL kb_*` + `BM25Index` + `Dense E5` (`mtime` cache). |
| **`Algo 4`** | `[Nhánh 2: Academic Affairs Q&A]` | Direct-Entity Guard, Union & Multilingual Cross-Encoder Reranking | `services/search_engine.py::_rank_academic_candidates`, `services/rag.py::rerank_academic_pairs` | Lọc thực thể trực tiếp (`>= 0.90`), lấy `Union` tối đa Top-5/nguồn (`<= 15` cặp) cho `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1` chấm tương tác chéo; rỗng thì dừng sớm (`0` LLM). |
| **`Algo 5`** | `[Nhánh 2: Academic Affairs Q&A]` | Bounded Open-Book RAG Synthesis, Refusal Guard & Excerpt Fallback | `services/search_engine.py`, `services/inference_queue.py`, `services/rag.py` | Đóng gói `<= 2400` ký tự -> `FIFO 1-slot` -> `Llama 3.1 (<= 8s)` -> kiểm tra `_is_academic_rag_refusal` -> trả lời kèm URL công khai (hoặc Excerpt Fallback nếu AI bận). |

### 3.1. Kịch bản Vận hành Tổng quan (End-to-End Scenarios)

#### Kịch bản 1 - `[Nhánh 1: Personal Schedule Query]` (`Algo 2`: SQL + Vector 2 tầng, 0 LLM)
Khi sinh viên chọn chế độ Tra cứu lịch cá nhân trên thanh tìm kiếm và gõ truy vấn tự nhiên (ví dụ tìm lịch thi môn toán tuần sau hoặc `"xstk"`), hệ thống chặn sớm nếu đó là lệnh đặt lịch mới (`is_scheduling_command`), rồi chuyển qua `Algo 2`: chuẩn hóa teencode/viết tắt, tách bộ lọc ngày `+07:00` (`prefer_future=False`), `kind`, `room` theo ranh giới `\b`; lọc cứng SQL theo `owner_id` và `deleted_at IS NULL`; xếp hạng bằng Vector 2 tầng không gọi LLM (`Hash 512d + 9 cụm khái niệm` -> `MiniLM` CPU tùy chọn khi thiếu kết quả); và chuẩn hóa `+07:00` trả thẻ sự kiện chính xác 100%.

#### Kịch bản 2 - `[Nhánh 2: Academic Affairs Q&A]` (`Algo 1` offline + `Algo 3` -> `Algo 4` -> `Algo 5`)
Dựa trên kho học vụ đã được `Algo 1` nạp sẵn offline vào 7 bảng `kb_*` và `owner_0.idx` (tự động khôi phục lúc khởi động nếu hỏng/rỗng), `Algo 3` làm sạch chuỗi, bung `_KB_ABBREVIATIONS` và bỏ qua bước LLM dịch `EN->VN` nếu `intfloat/multilingual-e5-small` đang bật, rồi truy xuất song song 3 luồng (`MySQL kb_*`, `BM25Index`, `Dense E5`). Kế tiếp, `Algo 4` áp bộ lọc thực thể trực tiếp (`_is_direct_entity_lookup`) và đưa `Union` Top-5 mỗi nguồn (`<= 15` cặp) qua `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1` (dừng ngay với 0 LLM nếu tập kết quả rỗng). Cuối cùng, `Algo 5` đóng gói tối đa `2400` ký tự gửi `Llama 3.1` qua `broker` FIFO (`connect <= 3.0s`, timeout `8s`), qua hậu kiểm từ chối `_is_academic_rag_refusal` và trả lời tiếng Việt (+ ghi chú tiếng Anh nếu hỏi tiếng Anh) kèm thẻ `citations` công khai `https://...`.

#### Kịch bản 3 - Các Cơ chế An toàn Xuyên suốt
1. **Dừng sớm chống bịa đặt (Short-circuit - `Algo 4`):** Kết quả truy xuất rỗng -> dừng ngay trước LLM.
2. **Dự phòng khi AI bận (Deduplicated Excerpt Fallback - `Algo 5`):** `vLLM` quá hạn hoặc lỗi -> ghi `AiErrorLog`, trả thông báo trạng thái ở `answer` và nguyên văn trích đoạn kèm URL `https://...` một lần ở `citations` (không lộ tên `.md` hay bảng `kb_*`).
3. **Điều hướng chéo 2 chiều:** `is_scheduling_command` chuyển về `AI Assistant` (`redirect_target = "chat_home"`); `_is_personal_schedule_query` trong tab Học vụ chặn sớm với `0` LLM và nhắc chuyển về `My Schedule`.

### 3.2. Tóm tắt Luồng Chạy Hệ thống

```text
[INPUT TỪ NGƯỜI DÙNG]
Sinh viên chọn chế độ trên thanh Search (Step 0) + Nhập câu truy vấn tự nhiên + JWT Bearer Token
   |
   +---> [CHỐT CHẶN ĐIỀU HƯỚNG CHÉO]: Nếu phát hiện câu lệnh đặt/xếp lịch ("xếp cho mình 2 tiếng...")
   |        +--> Dừng tìm kiếm, trả thông báo nhắc bấm nút "AI Assistant" (redirect_target = "chat_home").
   |
   +---> [NHÁNH 1: PERSONAL SCHEDULE QUERY - Algo 2] (GET /api/v1/search/events)
   |        |
   |        +--> Bước 1-2 (Query Normalizer & SQL Exact Filter): Chuẩn hóa + bung viết tắt, \b (prefer_future=False);
   |        |    lọc cứng owner_id, deleted_at IS NULL, thời gian (đến 23:59:59), kind và room.
   |        +--> Bước 3-4 (2-Tier Vector Search + Result Verifier - 0 LLM):
   |        |    Tầng 1 (<2ms): 512d Hash + SEMANTIC_CONCEPT_CLUSTERS + lexical (0.25);
   |        |    Tầng 2 (Opt-in CPU): MiniLM đa ngữ khi Tầng 1 < 1 kết quả (0.42); chuẩn hóa +07:00.
   |        +--> [OUTPUT NHÁNH 1]: Danh sách thẻ sự kiện khớp nhất (ISO 8601 +07:00, 0% bịa đặt).
   |
   +---> [NHÁNH 2: ACADEMIC AFFAIRS Q&A - Algo 1 offline -> Algo 3 -> Algo 4 -> Algo 5] (POST /api/v1/search/academic/ask)
            |
            +--> Chốt chặn lịch cá nhân (_is_personal_schedule_query): 0 LLM, nhắc chuyển về 'My Schedule'.
            +--> Algo 3 (Query Prep & 3-Stream Hybrid Retrieval):
            |    Sanitize, chuẩn hóa, ghép mã môn, _KB_ABBREVIATIONS; bỏ qua dịch EN->VN khi E5 active;
            |    Quét MySQL kb_* + BM25Index (k1=1.5, b=0.75, >=0.5) + Dense E5 (>=0.72, fallback hash >=0.22) qua _INDEX_CACHE.
            +--> Algo 4 (Direct-Entity Guard, Union & Cross-Encoder):
            |    Lọc direct_entity_hits (>=0.90), Union Top-5/nguồn (<=15 cặp) -> cross-encoder/mmarco-mMiniLMv2-L12-H384-v1;
            |    Nếu tập kết quả rỗng -> dừng sớm ngay (0 LLM).
            +--> Algo 5 (Open-Book RAG & Deduplicated Excerpt Fallback - FIFO 1-slot + Llama 3.1, <=8s):
            |    Đóng gói <= 2400 ký tự + _is_academic_rag_refusal; AI bận -> fallback_mode=True + thẻ URL công khai.
            +--> [OUTPUT NHÁNH 2]: Câu trả lời/trạng thái (+ ghi chú nếu hỏi tiếng Anh) + Thẻ trích dẫn URL công khai.
```

### 3.3. Sơ đồ Kiến trúc Luồng Xử lý (Pipeline Flow Diagram)

![Information Searching Pipeline Flow Diagram](./assets/schedule_query.svg)

*(Nguồn PlantUML có thể chỉnh sửa: [assets/schedule_query.puml](assets/schedule_query.puml))*

### 3.4. Đặc tả Chi tiết `[Nhánh 1: Personal Schedule Query]` (`Algo 2`) `[PIC: Khôi]` *(phần `/free-slots` là `[PIC: Lâm]`)*

* **Endpoint:** [`GET /api/v1/search/events`](routers/search.py)
* **Xác thực bắt buộc:** Header `Authorization: Bearer <jwt_token>` (`HTTP 401` nếu thiếu hoặc không hợp lệ).
* **Tham số đầu vào (Query Parameters):**
  * `q` (`str`, mặc định `""`, tối đa `500` ký tự): Chuỗi tìm kiếm tự nhiên.
  * `kind` (`EventKind | None`, tùy chọn): `CLASS`, `EXAM`, `DEADLINE`, `EVENT`, `TASK`.
  * `start_from`, `end_until` (`datetime | None`, tùy chọn, ISO 8601): Tự động gắn `+07:00` nếu thiếu offset; trả `HTTP 422` nếu `end_until < start_from`.
  * `room` (`str | None`, tùy chọn, tối đa `100` ký tự): Lọc theo phòng học/phòng thi.
  * `top_k` (`int`, mặc định `50`, miền giá trị `1..200`): Số bản ghi tối đa trả về.
* **Quy trình xử lý trong `services/search_engine.py`:**
  1. `is_scheduling_command(q)` kiểm tra lệnh đặt/dời/xóa lịch -> nếu khớp, trả `redirect_target = "chat_home"`, `events = []`.
  2. `optimize_search_query` chuẩn hóa teencode/dấu, bung `COURSE_ABBREVIATIONS`, tách `room_hint`, tự nhận diện `kind` (`EXAM` hoặc `DEADLINE` qua `_detect_event_kind`; các loại khác lọc bằng tham số `kind`), tách ngày/buổi bằng `_SEARCH_DATE_RE` (ranh giới `\b`) + `resolve_date_hint(..., prefer_future=False)` -> `[window_start, window_end]` (cận trên `23:59:59`, `+07:00`) và giữ `keywords`.
  3. `execute_local_search` (Pha SQL): Truy vấn `events` + `courses` qua `active_events_stmt` / `active_courses_stmt` với `owner_id == current_user.id`, `deleted_at IS NULL`, giao cắt thời gian, `kind`, `room`. Nếu `keywords` rỗng -> trả thẳng theo thứ tự thời gian.
  4. `execute_local_search` (Pha Vector 2 tầng, 0 LLM): Tầng 1 tính `lex_score` (`>= 0.5`) và `vec_score` (`>= 0.25` trên văn bản sự kiện ghép `course_code` + `SEMANTIC_CONCEPT_CLUSTERS` 9 nhóm môn + `rag.embed`). Khi truy vấn môn cụ thể đã có khớp từ vựng mạnh (`lex_score >= 0.5`), không trộn thêm môn chỉ khớp vector cùng nhóm; truy vấn nhóm rộng (như `"toán"`) giữ cả kết quả vector. Nếu Tầng 1 `< MIN_TIER1_RESULTS` (`1`) và `ENABLE_NEURAL_SEARCH_FALLBACK=1`, kích hoạt Tầng 2 (`_compute_neural_fallback_scores`, CPU `paraphrase-multilingual-MiniLM-L12-v2`, ngưỡng `0.42`).
  5. `verify_and_format_search_results`: Kiểm tra chéo biên thời gian, `kind`, `room_hint`, chuyển sang `+07:00`.
* **Output (`HTTP 200 OK`, `ScheduleSearchResponse`):** `query`, `normalized_query`, `keywords`, `total`, `events` (`list[ScheduleSearchEventOut]`), `message`, `redirect_target`, `redirect_button_label`.

### 3.5. Đặc tả Chi tiết `[Nhánh 2: Academic Affairs Q&A]` (`Algo 1` offline + `Algo 3`, `Algo 4`, `Algo 5`) `[PIC: Khôi]`

* **Endpoint truy vấn:** [`POST /api/v1/search/academic/ask`](routers/search.py)
* **Cơ chế nạp dữ liệu học vụ (`Algo 1` - Chỉ chạy offline/khởi động, không có HTTP endpoint cho user và không còn `owner_<id>.idx`):**
  * Chỉ mục [`sourceCode/BE/data/rag/academic_kb/owner_0.idx`](data/rag/academic_kb/owner_0.idx) (`ACADEMIC_KB_OWNER_ID = 0`, hiện tại `3,845` chunks từ `197` trang, **`35,936,136` bytes** ~ `35.94 MB` với `intfloat/multilingual-e5-small` 384 chiều) được nạp offline qua [`load_into_backend_kb.py`](../Database/knowledgebase/crawler/load_into_backend_kb.py) (`--rebuild`) hoặc tự động lúc khởi động qua `_bootstrap_academic_kb_if_empty` trong [`main.py`](main.py) (tự kích hoạt dựng lại kể cả khi tệp `owner_0.idx` bị rỗng `0` phần tử do hỏng JSON hoặc định dạng mã hóa cũ).
  * Bộ phân đoạn [`chunk_markdown_structured`](services/rag.py) đọc YAML frontmatter (`source_url`, `title`), giữ nguyên phân cấp tiêu đề `#..######` / `Chương` / `Phần` / `Điều` / `Mục` / `I.` / tiêu đề viết hoa ngắn, giữ nguyên section `<= SECTION_MAX_CHARS (900)` ký tự hoặc tách nội bộ theo `SUBCHUNK_CHARS (500)` + `CHUNK_OVERLAP (80)` ký tự (trên ranh giới dòng/câu), ghép Contextual Header `[<doc_title> > <current_section>]\n` (3 trang danh mục chỉ có heading được gộp heading duy nhất làm nội dung thay vì bỏ trống).
  * Cấu trúc mỗi bản ghi JSON trong `owner_0.idx`: `{"source": "https://...", "doc_title": "...", "current_section": "...", "section_path": [...], "embed_model": "intfloat/multilingual-e5-small", "text": "[...]\n...", "vec": [...]}` *(tự hạ cấp về `"feature-hash-512"` nếu môi trường thiếu `sentence-transformers`; xem chi tiết đối chiếu `VectorIndex` vs Vector DB tại [feature_techniques_and_rag_guide.md](feature_techniques_and_rag_guide.md) Mục `4.4`)*.
* **Xác thực & Body (`AcademicRagRequest`):** Header `Authorization: Bearer <jwt_token>`; JSON gồm `query` (`1..1000` ký tự) và `top_k` (`1..10`, mặc định `3`).
* **Quy trình xử lý trong `services/search_engine.py` (`ask_academic_knowledge_base`) & `services/rag.py`:**
  1. **Chốt chặn đầu vào & Chuẩn hóa (`Algo 3`):** Chặn `is_scheduling_command` (`chat_home`) và `_is_personal_schedule_query` (`My Schedule`, 0 LLM); chạy `sanitize_prompt`, `normalize_text`, ghép mã môn `_SPLIT_COURSE_CODE_RE`, bung `_expand_kb_abbreviations`. Kiểm tra `rag.is_academic_e5_active(...)`: nếu E5 hoạt động -> bỏ qua `_translate_query_to_vietnamese_keywords`; chỉ khi chạy fallback hash và `_is_english_academic_query` đúng mới dịch từ khóa ngắn (`<= 4s`, `connect <= 2.5s`, lỗi rơi về từ điển tĩnh).
  2. **Truy xuất 3 luồng song song (`Algo 3`):**
     * **Luồng A (`_retrieve_structured_kb_hits`):** Quét 7 trong 8 bảng `kb_*` trong MySQL (`KbSource`, `KbFaculty`, `KbDepartment`, `KbLecturer`, `KbProgram`, `KbCourse`, `KbAchievement`; lọc `review_status == "APPROVED"` ở 5 bảng nội dung, `is_active == True` với `KbLecturer`; không lọc `review_status` trên `KbFaculty` và `KbSource`), khớp `_token_set` và `_contains_whole_phrase`, ưu tiên chức vụ+khoa (`0.96`), fallback URL công khai `DEFAULT_PUBLIC_KB_URL`.
     * **Luồng B (`rag.retrieve_bm25`):** Xây/tái sử dụng `BM25Index` ($k_1 = 1.5, b = 0.75$) trên token đã chuẩn hóa (`BM25_MIN_SCORE = 0.5`).
     * **Luồng C (`rag.retrieve_dense`):** Nạp chỉ mục từ `_INDEX_CACHE` theo `mtime`, tính Cosine trên `intfloat/multilingual-e5-small` với `ACADEMIC_DENSE_MIN_SCORE = 0.72` (hoặc `MIN_SCORE = 0.22` khi fallback `feature-hash-512`).
  3. **Lọc thực thể, Hợp nhất Union & Cross-Encoder (`Algo 4` - `_rank_academic_candidates`):** Nếu `_is_direct_entity_lookup` đúng và có `direct_entity_hits` (`>= 0.90` cho `"Giảng viên:"`/`"Học phần:"`), lọc nhiễu chéo chỉ giữ ứng viên trùng khớp cao. Sau đó lấy hợp (Union) tối đa Top-5 mỗi nguồn (`kb_*`, `BM25`, `Dense`) tạo thành tối đa `15` cặp `(query, chunk)` duy nhất đưa qua `rag.rerank_academic_pairs` (`cross-encoder/mmarco-mMiniLMv2-L12-H384-v1` trên CPU, sigmoid về `(0, 1)`) để chọn `top_k` `citations` (fallback xen kẽ tất định nếu thiếu `sentence-transformers`). Nếu tập `citations` rỗng -> dừng ngay trước LLM (`0` LLM).
  4. **Tổng hợp Open-Book & Hậu kiểm (`Algo 5`):** `_pack_rag_context` đóng gói tối đa `MAX_RAG_CONTEXT_CHARS = 2400` ký tự cùng `ACADEMIC_RAG_SYSTEM_PROMPT` (`temperature = 0.1`, `max_tokens = 300`, khóa phạm vi HCMUS) đẩy qua hàng đợi FIFO 1-slot `broker` tới `vLLM` (`connect <= 3.0s`, timeout mặc định `8.0s`). `_is_academic_rag_refusal` phân biệt từ chối toàn phần (ẩn `citations`) với trả lời bán phần và trả thẳng `kb_*` nếu từ chối nhầm; nếu `is_english_query == True`, đính `ENGLISH_QUERY_VN_OUTPUT_NOTE`. Nếu `vLLM` lỗi/quá hạn, ghi `AiErrorLog`, bật `fallback_mode = True` và chỉ trả thông báo trạng thái kèm thẻ nguồn công khai một lần.
* **Output (`HTTP 200 OK`, `AcademicRagResponse`):** `query`, `normalized_query`, `answer`, `message`, `citations` (`list[{source, text, score}]`), `fallback_mode`, `redirect_target`, `redirect_button_label`.

---

## 4. Hệ thống Thang Đánh giá Chất lượng (Evaluation Rubrics & Ví dụ Minh họa) `[PIC: Khôi]`

Nguyên lý đánh giá: Chấm điểm **Kết quả Đầu ra Cuối cùng của Hệ thống** đối chiếu trực tiếp với **Nhãn Chuẩn từ Câu Truy vấn Gốc của Người dùng (Ground-Truth Benchmark)**. Bất kỳ sai sót nào ở tầng chuẩn hóa ngôn ngữ, truy xuất hay tổng hợp LLM đều làm giảm điểm trực tiếp trên đầu ra cuối cùng.

### 4.1. Thang đánh giá `[Nhánh 1: Personal Schedule Query]` (Tối đa 30 điểm / câu truy vấn)

$$\text{SearchScore}_{\text{ModeA}}(q) = G_{\text{filter}}(q) \times \left( 10 + S_{\text{recall}}(q) + S_{\text{rank}}(q) \right)$$

Trong đó:
1. **Chốt chặn Tuân thủ Ràng buộc & Cô lập Dữ liệu (`+10` điểm; $G_{\text{filter}} \in \{0, 1\}$):** 100% sự kiện trả về phải thuộc đúng `owner_id`, `deleted_at IS NULL`, nằm trong đúng cửa sổ thời gian `[window_start, window_end]` quy đổi từ câu hỏi, đúng `kind` và `room`. Nếu lọt bất kỳ bản ghi sai ngày, sai loại sự kiện hoặc của người dùng khác -> $G_{\text{filter}} = 0$ (toàn câu nhận `0/30` điểm).

2. **Độ phủ Ngữ nghĩa & Từ viết tắt - Semantic Recall@K ($S_{\text{recall}} \in [0, 10]$):**

   $$S_{\text{recall}}(q) = 10 \times \frac{|E_{\text{returned}} \cap E_{\text{gt}}|}{|E_{\text{gt}}|}$$

   Trong đó $E_{\text{gt}}$ là tập sự kiện đáp án chuẩn thực tế của câu hỏi $q$, và $E_{\text{returned}}$ là tập sự kiện hệ thống trả về.

3. **Độ tinh khiết & Thứ hạng Đầu - Precision & Reciprocal Rank ($S_{\text{rank}} \in [0, 10]$):**

   $$S_{\text{rank}}(q) = 5 \times \frac{|E_{\text{returned}} \cap E_{\text{gt}}|}{|E_{\text{returned}}|} + 5 \times \frac{1}{r_1}$$

   Trong đó thành phần đầu (`+5` điểm) đo độ tinh khiết chống kéo nhầm môn khác ngành, và thành phần thứ hai (`+5` điểm) thưởng cho việc xếp sự kiện đúng lên vị trí đầu tiên ($r_1 = 1$).

#### Ví dụ minh họa cách tính điểm Nhánh 1 (Kịch bản phức tạp đa điều kiện):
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

### 4.2. Thang đánh giá `[Nhánh 2: Academic Affairs Q&A]` (Tối đa 30 điểm / câu hỏi)

$$\text{SearchScore}_{\text{ModeB}}(q) = G_{\text{faithful}}(q) \times \left( 10 + S_{\text{retrieval}}(q) + S_{\text{generation}}(q) \right)$$

Trong đó:
1. **Chốt chặn Trung thực Nguồn trích dẫn - Faithfulness (`+10` điểm; $G_{\text{faithful}} \in \{0, 1\}$):** Mọi con số tín chỉ, điểm trung bình, mức học phí, điều kiện xử lý học vụ trong `answer` đều phải có căn cứ trực tiếp trong các đoạn `citations` (hoặc dừng/từ chối đúng ở bước truy xuất khi câu hỏi nằm ngoài tài liệu). Nếu LLM tự bịa thêm bất kỳ quy định nào ngoài `citations` -> $G_{\text{faithful}} = 0$ (`0/30` điểm).
2. **Độ chính xác Truy xuất Ngữ cảnh - Context Hit@K ($S_{\text{retrieval}} \in [0, 10]$ - chấm tầng Hybrid Retrieval):**
   * Đạt `+10` điểm nếu đoạn tài liệu chứa đầy đủ đáp án chuẩn xuất hiện ngay ở vị trí Top 1 hoặc Top 2 trong `citations` (hoặc chặn đúng trước LLM đối với câu hỏi ngoài phạm vi tài liệu).
   * Đạt `+5` điểm nếu đoạn tài liệu chuẩn nằm ở vị trí thứ 3 đến `top_k`.
   * Nhận `0` điểm nếu `top_k` đoạn lấy lên trượt hoàn toàn thông tin cần tìm.
3. **Độ đầy đủ & Súc tích của Câu trả lời ($S_{\text{generation}} \in [0, 10]$ - chấm tầng RAG Generation):**
   * **Độ phủ ý cốt lõi (`+5` điểm):** $5 \times \frac{N_{\text{correct}}}{N_{\text{target}}}$ (với $N_{\text{correct}}$ là số ý chính trả lời đúng và $N_{\text{target}}$ là tổng số ý chính của đáp án chuẩn).
   * **Độ súc tích & Trích dẫn hợp lệ (`+5` điểm):** Trả lời trực tiếp bằng tiếng Việt chuẩn xác, không mâu thuẫn nội tại và đính kèm danh sách `citations` khớp với nội dung trả lời.

#### Ví dụ minh họa cách tính điểm Nhánh 2 (Kịch bản hỏi quy chế học vụ phức tạp):
* **Đoạn văn bản gốc trong Sổ tay Sinh viên đã nạp (`Chunk #14 - quy_che_dao_tao.md`):**
  > *"Điều 18 - Cảnh cáo học vụ và Buộc thôi học: Sinh viên bị cảnh cáo học vụ nếu điểm trung bình học kỳ (ĐTBHK) dưới 0.80 đối với học kỳ đầu tiên của khóa học, hoặc dưới 1.00 đối với các học kỳ tiếp theo; hoặc tổng số tín chỉ không đạt trong học kỳ vượt quá 50% khối lượng đã đăng ký. Sinh viên bị buộc thôi học nếu số lần cảnh cáo học vụ vượt quá 2 lần liên tiếp."*
* **Câu hỏi kiểm thử $q$:** `"Cho mình hỏi sinh viên năm 2 (học kỳ 3) bị cảnh cáo học vụ trong những trường hợp nào và bị cảnh cáo mấy lần liên tiếp thì buộc thôi học?"`
* **Các ý chính bắt buộc của đáp án chuẩn (3 ý):**
  * Ý 1: Ở học kỳ 3 (các học kỳ tiếp theo sau học kỳ đầu), ĐTBHK dưới `1.00` (không phải `0.80`).
  * Ý 2: Hoặc tổng số tín chỉ không đạt trong học kỳ vượt quá `50%` khối lượng đăng ký.
  * Ý 3: Bị cảnh cáo học vụ vượt quá `2 lần liên tiếp` (tức từ lần thứ 3 liên tiếp) thì bị buộc thôi học.
* **Chấm điểm trên 3 giả định đầu ra của RAG:**
  1. **Giả định 1 (RAG truy xuất chuẩn & Llama 3.1 tổng hợp đầy đủ):**
     * Tầng truy xuất lấy lên `citations = [Chunk #14 (rank 1), Chunk #15 (rank 2)]`.
     * Tầng tổng hợp trả lời: *"Theo Điều 18 Quy chế đào tạo, sinh viên năm 2 (học kỳ tiếp theo sau kỳ đầu) bị cảnh cáo học vụ khi: (1) Điểm trung bình học kỳ dưới 1.00, hoặc (2) Tổng số tín chỉ không đạt trong học kỳ vượt quá 50% khối lượng đã đăng ký. Nếu số lần cảnh cáo học vụ vượt quá 2 lần liên tiếp, sinh viên sẽ bị buộc thôi học."*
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
