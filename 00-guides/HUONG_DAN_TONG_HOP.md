# HƯỚNG DẪN TỔNG HỢP & QUY TRÌNH THỰC HIỆN ĐỒ ÁN GIỮA KỲ NLP
> **Chủ đề:** Dịch sách Y học cổ truyền từ chữ Hán sang tiếng Việt (PDF Scan → Văn bản tiếng Việt)  
> **Tài liệu hợp nhất từ:** `PROBLEM.md`, `FLOW.md`, `HUONG_DAN_NOP_BAI.md`, và `HUONG_DAN_BO_SUNG.md` (đã chuẩn hóa các yêu cầu bắt buộc mới nhất từ Giảng viên).

---

## MỤC LỤC
1. [Tổng quan bài toán & Môi trường thực thi](#1-tổng-quan-bài-toán--môi-trường-thực-thi)
2. [Sơ đồ luồng xử lý toàn diện (End-to-End Pipeline)](#2-sơ-đồ-luồng-xử-lý-toàn-diện-end-to-end-pipeline)
3. [Danh mục Notebooks & Dữ liệu tham chiếu](#3-danh-mục-notebooks--dữ-liệu-tham-chiếu)
4. [Quy trình thực hiện chi tiết từng bước (Step-by-Step)](#4-quy-trình-thực-hiện-chi-tiết-từng-bước-step-by-step)
   - [Giai đoạn 1: Chạy OCR với ≥ 3 model (Bắt buộc có CLC)](#giai-đoạn-1-chạy-ocr-với--3-model-bắt-buộc-có-clc)
   - [Giai đoạn 2: Voting OCR & Kiểm tay (30 vị trí)](#giai-đoạn-2-voting-ocr--kiểm-tay-30-vị-trí)
   - [Giai đoạn 3: Tạo Input kiểm thử cuốn chấm dịch](#giai-đoạn-3-tạo-input-kiểm-thử-cuốn-chấm-dịch)
   - [Giai đoạn 4: Dịch thuật bằng LLM](#giai-đoạn-4-dịch-thuật-bằng-llm)
   - [Giai đoạn 5: Tự đánh giá & Đo lường bằng 4_danh_gia.ipynb](#giai-đoạn-5-tự-đánh-giá--đo-lường-bằng-4_danh_giaipynb)
5. [Thử nghiệm và Cải tiến (Ablation Study)](#5-thử-nghiệm-và-cải-tiến-ablation-study)
6. [Quy định đóng gói bài nộp (Submission Structure)](#6-quy-định-đóng-gói-bài-nộp-submission-structure)
7. [Cấu trúc chi tiết Báo cáo (bao_cao.pdf)](#7-cấu-trúc-chi-tiết-báo-cáo-bao_caopdf)
8. [Tiêu chí chấm điểm & Điểm cộng](#8-tiêu-chí-chấm-điểm--điểm-cộng)
9. [Checklist kiểm tra trước khi nộp](#9-checklist-kiểm-tra-trước-khi-nộp)

---

## 1. Tổng quan bài toán & Môi trường thực thi

### 1.1. Bài toán
Chuyển đổi các tài liệu Y học cổ truyền chữ Hán dạng **PDF scan** (ảnh chụp, không có text layer, gồm chữ phồn thể/giản thể, viết dọc hoặc ngang, 1-2 cột, có hình vẽ, chú thích, dị bản...) thành **văn bản tiếng Việt hoàn chỉnh**:
- **Đầu vào (Input):** Các file `.pdf` trong `data/<tên nhóm trưởng>/` (mỗi file là 1 cuốn sách, tên file đặt theo tên sách không dấu/ký tự đặc biệt, vd: `dong_thi_ky_huyet.pdf`).
- **Đầu ra (Output):** Mỗi cuốn PDF cho ra 1 file `.txt` bản dịch tiếng Việt tương ứng, chuẩn thuật ngữ Hán-Việt, đủ ý và giữ đúng cấu trúc.

### 1.2. Môi trường & Ràng buộc
- **Nền tảng:** Kaggle Notebooks (GPU T4 x2 — 2 × 16 GB VRAM).
- **Ràng buộc:** Tối đa 12 giờ/phiên, quota 30 giờ GPU/tuần.
- **Mô hình:** Chạy local trực tiếp trên Kaggle (tải weights từ HuggingFace/ModelScope), **không sử dụng API thương mại trả phí**. Ngoại lệ duy nhất được phép và bắt buộc dùng là **API CLC của Lab**.

---

## 2. Sơ đồ luồng xử lý toàn diện (End-to-End Pipeline)

```mermaid
flowchart TD
    subgraph GĐ1["Giai đoạn 1: OCR đa mô hình (Chạy đủ mọi trang)"]
        PDF["PDF Sách Scan (data/)"] --> M1["1_ocr_clc.ipynb (Bắt buộc)"]
        PDF --> M2["1_ocr_hunyuan.ipynb"]
        PDF --> M3["1_ocr_paddle.ipynb (hoặc VLM khác)"]
    end

    subgraph GĐ2["Giai đoạn 2: Hợp nhất & Đánh giá OCR"]
        M1 & M2 & M3 --> VOTE["1_voting_ocr.ipynb"]
        GOLDEN_DS["Dataset golden_<tên nhóm trưởng>"] --> VOTE
        VOTE --> OUT_OCR["Kết quả OCR chuẩn: txt/ & ocr_raw/"]
        VOTE --> CSV_KT["kiem_tay.csv (30 vị trí lệch)"]
        CSV_KT --> MANUAL["Kiểm tay trên ảnh gốc (Điền ben_dung)"]
    end

    subgraph GĐ3["Giai đoạn 3: Chuẩn bị dữ liệu kiểm thử"]
        OUT_OCR --> GEN_TEST["3_tao_input_test_chuoi.ipynb"]
        GOLDEN_DS --> GEN_TEST
        GEN_TEST --> CHUOI_ZH["test_chuoi_zh/ (OCR của nhóm trên cuốn chấm dịch)"]
    end

    subgraph GĐ4["Giai đoạn 4: Dịch thuật LLM (2_dich_han_viet.ipynb)"]
        GOLDEN_DS -->|Add Input test_dich_zh| TR1["Lần 1: Dịch tham chiếu"] --> TEST_DICH["test_dich/ (Đo chất lượng riêng của dịch)"]
        CHUOI_ZH -->|Add Input test_chuoi_zh| TR2["Lần 2: Dịch chuỗi OCR"] --> TEST_CHUOI["test_chuoi/ (Đo toàn chuỗi OCR -> Dịch)"]
        OUT_OCR -->|Add Input txt/| TR3["Lần 3: Dịch toàn bộ sách"] --> DICH_ALL["dich/ (Bản dịch hoàn chỉnh các sách)"]
    end

    subgraph GĐ5["Giai đoạn 5: Tự đo lường chất lượng"]
        GOLDEN_DS & OUT_OCR & TEST_DICH & TEST_CHUOI --> EVAL["4_danh_gia.ipynb"]
        EVAL --> CER["Bảng CER từng sách & CER tổng"]
        EVAL --> CHRF["Điểm chrF++, rò chữ Hán, tỉ lệ độ dài"]
    end

    subgraph GĐ6["Giai đoạn 6: Đóng gói & Báo cáo"]
        OUT_OCR & TEST_DICH & TEST_CHUOI & DICH_ALL & MANUAL & CER & CHRF --> SUBMIT["Nén <tên nhóm trưởng>.zip + Viết bao_cao.pdf"]
    end
```

---

## 3. Danh mục Notebooks & Dữ liệu tham chiếu

### 3.1. Các Notebooks trong Workspace (`03_Notebooks/`)
| Tên Notebook | Vai trò & Quy định sử dụng |
| :--- | :--- |
| `1_ocr_clc.ipynb` | **Bắt buộc:** Gọi API CLC của Lab (dùng tài khoản do GV cấp). |
| `1_ocr_hunyuan.ipynb` | OCR end-to-end bằng mô hình HunyuanOCR (hoặc mô hình thay thế). |
| `1_ocr_paddle.ipynb` | OCR pipeline gồm layout detection + PaddleOCR-VL (hoặc mô hình thay thế). |
| `1_voting_ocr.ipynb` | **Bắt buộc:** Hợp nhất kết quả từ ≥ 3 model OCR theo cơ chế bỏ phiếu; sinh `kiem_tay.csv`. |
| `3_tao_input_test_chuoi.ipynb` | Trích xuất OCR của nhóm cho các trang thuộc cuốn chấm dịch để làm đầu vào dịch chuỗi. Không cần GPU. |
| `2_dich_han_viet.ipynb` | Dịch chữ Hán sang tiếng Việt bằng LLM theo batch. Dùng chung cấu hình cho cả sách và các bài test. |
| `4_danh_gia.ipynb` | **Bắt buộc:** Tính toán các chỉ số CER, chrF++, tỉ lệ rò chữ Hán, tỉ lệ độ dài. Giảng viên dùng notebook này để chấm. Không cần GPU. |

### 3.2. Cấu trúc Dataset tham chiếu (`golden_<tên nhóm trưởng>.zip`)
Tải lên Kaggle dưới dạng một Dataset riêng (*Create Dataset*):
```
golden_<tên nhóm trưởng>/
├── golden.jsonl              # Chữ Hán tham chiếu của MỌI trang trong tất cả các sách của nhóm
├── dich_chuan/<cuốn>.jsonl   # Bản dịch tham chiếu của "cuốn chấm dịch"
├── test_dich_zh/<id>.txt     # Chữ Hán từng trang cuốn chấm dịch (để chạy bài test_dich)
└── README.md
```
> **Định dạng `<id>`:** Có dạng `<tên sách>__p<số trang>` (số trang đếm từ 1 theo file PDF gốc).

---

## 4. Quy trình thực hiện chi tiết từng bước (Step-by-Step)

### Giai đoạn 1: Chạy OCR với ≥ 3 model (Bắt buộc có CLC)
1. **Yêu cầu bắt buộc:**
   - Mỗi sách đều phải được OCR độc lập bằng **ít nhất 3 model khác nhau**.
   - **Bắt buộc phải có `1_ocr_clc.ipynb`** (API CLC của Lab).
   - Có thể dùng `1_ocr_hunyuan.ipynb`, `1_ocr_paddle.ipynb` hoặc thay thế bằng VLM khác (Qwen2.5-VL, GOT-OCR 2.0...). Đổi tham số (như DPI) trên cùng một model không được tính là 2 model.
   - **Phải chạy đủ 100% số trang** của từng cuốn sách. Không được bỏ qua trang nào.
2. **Lưu ý với API CLC:**
   - Đăng nhập bằng tài khoản email nhóm trưởng tại `kimhannom.fit.hcmus.edu.vn`.
   - Cấu hình Kaggle Secrets để bảo mật thông tin đăng nhập.
   - Sách in dọc: ~10 giây/trang. Sách in ngang chữ nhỏ: ~15-30 giây/trang (khoảng 600 trang/ngày).
   - Không chạy song song nhiều phiên trên 1 tài khoản để tránh bị khóa/hết lượt.
3. **Lưu Output:** Sau khi chạy xong mỗi notebook OCR, lưu lại Version để làm Input cho bước Voting.

---

### Giai đoạn 2: Voting OCR & Kiểm tay (30 vị trí)
1. **Chạy `1_voting_ocr.ipynb`:**
   - *Add Input:* Output của cả 3 notebook OCR ở Giai đoạn 1 và Dataset `golden_<tên nhóm trưởng>`.
   - *Run All* và *Save Version*.
   - Notebook sẽ đối chiếu theo từng ký tự Hán, chọn chữ được đa số model đồng thuận. Trường hợp hòa sẽ ưu tiên bản trục (bản có độ tương đồng cao nhất với các bản còn lại).
2. **Trích xuất kết quả OCR chuẩn:**
   - Thư mục `txt/` và `ocr_raw/` được sinh ra từ `1_voting_ocr.ipynb` chính là **kết quả OCR chính thức duy nhất** của nhóm. Mọi bước tiếp theo (Dịch, Tạo test chuỗi, Đánh giá, Nộp bài) đều phải dùng Output này.
3. **Thực hiện Kiểm tay (`kiem_tay.csv`):**
   - Notebook voting tự động trích xuất 30 vị trí mà kết quả Voting khác với Chữ Hán tham chiếu (`golden`).
   - Mở file scan gốc của trang tương ứng, đối chiếu thực tế và điền giá trị vào cột `ben_dung` với đúng 1 trong 4 giá trị quy ước:
     - `vote`: Bản voting của nhóm đọc đúng.
     - `tham_chieu`: Chữ Hán tham chiếu trong golden đúng.
     - `ca_hai_sai`: Cả hai bên đều đọc sai chữ gốc.
     - `khong_ro`: Chữ trên bản scan quá mờ/rách/nhoè không thể xác định.
   - Điền nhận xét ngắn gọn vào cột `ghi_chu`. Lưu lại file `kiem_tay.csv` hoàn chỉnh để nộp và đưa vào báo cáo.

---

### Giai đoạn 3: Tạo Input kiểm thử cuốn chấm dịch
1. Mở `3_tao_input_test_chuoi.ipynb` (chỉ cần chạy CPU, không cần GPU).
2. *Add Input*:
   - Dataset `golden_<tên nhóm trưởng>`
   - Output của **`1_voting_ocr.ipynb`** (Tuyệt đối không lấy từ các notebook OCR đơn lẻ).
3. Chạy *Run All* rồi *Save Version*. Output sẽ tạo ra thư mục `test_chuoi_zh/` chứa chữ Hán từng trang của cuốn chấm dịch trích từ kết quả voting của nhóm.

---

### Giai đoạn 4: Dịch thuật bằng LLM
Sử dụng notebook `2_dich_han_viet.ipynb`. Phải giữ **đồng nhất một pipeline** (cùng model LLM, cùng prompt, cùng chunking và tham số) cho toàn bộ 3 lần dịch dưới đây:

| Lần dịch | Nguồn Input được Add vào | Thư mục Output sinh ra | Thao tác đổi tên khi nộp | Mục đích khảo sát |
| :---: | :--- | :--- | :--- | :--- |
| **Lần 1** | Chỉ Add Dataset `golden_<tên nhóm trưởng>` (đọc `test_dich_zh/`) | `dich/` | Đổi tên thành **`test_dich/`** | Khảo sát năng lực dịch thuần túy khi đầu vào chữ Hán gần như chuẩn. |
| **Lần 2** | Chỉ Add Output của Giai đoạn 3 (`test_chuoi_zh/`) | `dich/` | Đổi tên thành **`test_chuoi/`** | Khảo sát tác động thực tế của lỗi OCR lan truyền sang chất lượng bản dịch. |
| **Lần 3** | Chỉ Add Output `txt/` của `1_voting_ocr.ipynb` | `dich/` | Giữ nguyên tên **`dich/`** | Bản dịch hoàn chỉnh cho toàn bộ các cuốn sách của nhóm. |

> **Quy tắc quan trọng:** Trong mỗi lần chạy, chỉ Add duy nhất một nguồn dữ liệu vào Input của notebook dịch, vì mã nguồn sẽ tự động quét và dịch toàn bộ các file `.txt` có trong thư mục input.

---

### Giai đoạn 5: Tự đánh giá & Đo lường bằng `4_danh_gia.ipynb`
1. Mở `4_danh_gia.ipynb` (chạy CPU).
2. *Add Input* 4 thành phần:
   - Dataset `golden_<tên nhóm trưởng>`
   - Output của `1_voting_ocr.ipynb`
   - Output bản dịch `test_dich` (Lần 1)
   - Output bản dịch `test_chuoi` (Lần 2)
3. Chạy notebook để trích xuất các bảng số đo định lượng:
   - **CER (Character Error Rate):** Tỷ lệ lỗi ký tự so với `golden.jsonl` (không phân biệt giản/phồn thể, bỏ qua dấu câu/khoảng trắng). Đo riêng từng sách và CER tổng. Muốn đo riêng từng model đơn lẻ thì chỉnh biến `ENGINE = "clc"`, `"hunyuan"`, hoặc `"paddle"`.
   - **chrF++ (0 - 100):** Mức độ khớp giữa bản dịch nhóm với `dich_chuan/` theo chuỗi ký tự và n-gram từ.
   - **Tỷ lệ rò chữ Hán (%):** Tỷ lệ ký tự Hán còn sót chưa được chuyển dịch trong văn bản tiếng Việt (Mục tiêu: 0%).
   - **Tỷ lệ độ dài:** Tỷ số âm tiết (Bản dịch nhóm / Bản dịch tham chiếu). Chuẩn nằm trong khoảng `[0.7, 1.5]`.

---

## 5. Thử nghiệm và Cải tiến (Ablation Study)

Để đạt trọn vẹn điểm phần C (4 điểm) và điểm cộng:
1. **Thiết lập Mốc cơ sở (Baseline):** Chạy pipeline với cấu hình mặc định, ghi nhận số đo CER và chrF++ trên một tập trang cố định (hoặc cả cuốn chấm dịch).
2. **Thực hiện ≥ 2 lần thử nghiệm có kiểm soát (Ablation):**
   - **Bắt buộc:** Phải có **ít nhất 1 lần thử nghiệm nằm ở bước OCR hoặc Voting** (Ví dụ: Thay đổi DPI ảnh, điều chỉnh ngưỡng layout, thử nghiệm VLM mới, thay đổi thứ tự ưu tiên `UU_TIEN` trong voting, hoặc cải tiến thuật toán căn chỉnh bỏ phiếu).
   - Lần thử còn lại có thể ở bước Dịch (Prompt engineering, thêm bảng từ điển thuật ngữ Hán-Việt, tinh chỉnh chunking, thay đổi temperature...).
   - **Nguyên tắc khoa học:** Mỗi lần thử chỉ thay đổi đúng **1 yếu tố duy nhất**, đo đạc trên **cùng một tập trang đối chứng**, ghi rõ số đo trước/sau, giải thích nguyên nhân thành công hoặc thất bại. Thử nghiệm thất bại nhưng có phân tích sâu sắc vẫn được tính trọn điểm.

---

## 6. Quy định đóng gói bài nộp (Submission Structure)

Nén toàn bộ thư mục thành 1 file zip duy nhất theo tên nhóm trưởng: `<tên nhóm trưởng>.zip`.

```
<tên nhóm trưởng>/
├── txt/                         # Thư mục chứa .txt chữ Hán toàn bộ các sách (Lấy từ 1_voting_ocr)
│   ├── <tên_sach_1>.txt
│   └── <tên_sach_2>.txt
├── ocr_raw/                     # Thư mục chứa kết quả OCR chi tiết từng trang (Lấy từ 1_voting_ocr)
│   ├── <tên_sach_1>/
│   │   ├── clc_shard0.jsonl
│   │   ├── hunyuan_shard0.jsonl
│   │   ├── paddle_shard0.jsonl
│   │   └── vote_shard0.jsonl
│   └── <tên_sach_2>/...
├── dich/                        # Bản dịch tiếng Việt toàn bộ các sách (Lấy từ 2_dich_han_viet)
│   ├── <tên_sach_1>.txt
│   └── <tên_sach_2>.txt
├── test_dich/                   # Cuốn chấm dịch: dịch từ chữ Hán tham chiếu (test_dich_zh)
│   ├── <tên_sach>__p2.txt
│   └── <tên_sach>__p3.txt
├── test_chuoi/                  # Cuốn chấm dịch: dịch từ OCR voting của nhóm (test_chuoi_zh)
│   ├── <tên_sach>__p2.txt
│   └── <tên_sach>__p3.txt
├── kiem_tay.csv                 # Bảng 30 dòng kiểm tra tay giữa Voting và Tham chiếu (đã điền ben_dung)
├── bao_cao.pdf                  # Báo cáo tổng kết toàn bộ đồ án
└── notebooks.txt                # Link các notebook Kaggle đã chạy (cấu hình public hoặc shared cho GV)
```

> **Lưu ý định dạng file `notebooks.txt`:**
> ```text
> CLC OCR:      https://www.kaggle.com/code/<user>/ocr-clc
> Hunyuan OCR:  https://www.kaggle.com/code/<user>/ocr-hunyuan
> Paddle OCR:   https://www.kaggle.com/code/<user>/ocr-paddle
> Voting OCR:   https://www.kaggle.com/code/<user>/voting-ocr
> Dịch Toàn Bộ: https://www.kaggle.com/code/<user>/dich-all
> Test Dịch:    https://www.kaggle.com/code/<user>/test-dich
> Test Chuỗi:   https://www.kaggle.com/code/<user>/test-chuoi
> Đánh giá:     https://www.kaggle.com/code/<user>/danh-gia
> ```

---

## 7. Cấu trúc chi tiết Báo cáo (`bao_cao.pdf`)

Báo cáo không giới hạn số trang nhưng bắt buộc phải có đầy đủ **6 phần chuẩn hóa** sau đây, kèm minh chứng hình ảnh trực quan:

### Phần 1: Quy trình và Lý do lựa chọn
- Sơ đồ kiến trúc toàn chuỗi: Tiền xử lý ảnh → OCR đa mô hình → Thuật toán Voting → Tiền xử lý văn bản → Dịch thuật LLM.
- Nêu rõ các tham số chính (DPI, Max Side, Chunk Chars, Batch size, Top-p, Temperature).
- **Giải thích có bằng chứng:** Vì sao nhóm chọn kiến trúc đó, mô hình đó, tham số đó (dẫn chứng từ số đo, hiện tượng trên ảnh scan hoặc ví dụ lỗi).
- Báo cáo thời gian thực thi của từng cuốn sách trên GPU Kaggle.

### Phần 2: Kết quả OCR và Voting (Phần trọng tâm nhất)
1. **Bảng CER tổng quan:** Bảng CER từng sách và CER tổng của kết quả Voting cuối cùng (lấy từ `4_danh_gia.ipynb`).
2. **Bảng so sánh đa mô hình:** Bảng so sánh CER của từng model riêng lẻ (CLC, Hunyuan, Paddle...) đặt cạnh CER của bản Voting, kèm cột tỷ lệ `đồng ý` (lấy từ `1_voting_ocr.ipynb`). Nhận xét: Voting có thực sự vượt trội từng model đơn lẻ không? Ở cuốn sách nào có lợi, cuốn nào không, nguyên nhân vì sao?
3. **Phân tích kết quả Kiểm tay (30 vị trí):** Thống kê số lượng theo 4 nhãn (`vote`, `tham_chieu`, `ca_hai_sai`, `khong_ro`). Dựa vào kết quả kiểm tay để đánh giá lại độ tin cậy của chỉ số CER (vốn bị thiên lệch do `golden` sinh từ HunyuanOCR).
4. **So sánh ưu / nhược điểm từng model:** Mỗi kiểu lỗi đưa ra 1 ví dụ minh họa. Chỉ ra **ít nhất 1 trường hợp Voting đã sửa đúng** lỗi của model đơn lẻ, và **ít nhất 1 trường hợp Voting chọn sai** (kèm ảnh gốc và phân tích lý do).
5. **Phân tích độ khó của các cuốn sách:** Giải thích vì sao sách này khó hơn sách kia (sách khắc in cổ vs sắp chữ hiện đại, chất lượng scan, độ nghiêng, chữ viết dọc/ngang, xen kẽ chú thích...).
6. **Phân loại các dạng lỗi OCR điển hình:** Nhầm ký tự tương đồng dạng, đọc sai thứ tự cột, mất dòng, lọt header/footer/chú thích vào nội dung chính (kèm ví dụ đối chiếu).

### Phần 3: Kết quả Dịch thuật
1. **Bảng số đo định lượng:** Báo cáo chrF++, tỷ lệ rò chữ Hán (%), tỷ lệ độ dài trên cả 2 tập `test_dich` và `test_chuoi`.
2. **Đánh giá chất lượng dịch:** Đối chiếu song song bản dịch của nhóm với `dich_chuan/`. Phân tích đoạn dịch tốt, đoạn sai lệch ngữ nghĩa, dịch sót ý hoặc hiện tượng LLM tự bịa lời dẫn (hallucination).
3. **Đánh giá Thuật ngữ chuyên ngành:** Tính chính xác của âm Hán-Việt đối với huyệt đạo, vị thuốc, bài thuốc, cơ chế bệnh học. Kiểm tra tính nhất quán thuật ngữ trong toàn bộ tác phẩm.

### Phần 4: Thử nghiệm và Cải tiến (Ablation Study)
1. **Mốc Baseline:** Báo cáo số đo gốc của pipeline mặc định.
2. **Chi tiết các lần thử nghiệm (≥ 2 lần, có ≥ 1 lần tại OCR/Voting):** Bảng so sánh đối chứng (1 biến duy nhất đổi, cùng tập dữ liệu, số đo trước - sau, lý giải nguyên nhân khoa học).
3. **Tổng kết cải tiến:** Mức độ thu hẹp khoảng cách so với dữ liệu chuẩn so với mốc ban đầu.

### Phần 5: Trả lời 4 câu hỏi bắt buộc
- **Câu hỏi 1 (Trang OCR tệ nhất):** Xác định trang có CER cao nhất. Mở ảnh gốc: Hiện trạng trang đó như thế nào? Vì sao các mô hình và voting lại thất bại?
- **Câu hỏi 2 (Hiện tượng rò chữ Hán):** Bản dịch có bị sót chữ Hán hoặc trôi sang tiếng Trung không? Nếu có, xuất hiện ở đâu và đã xử lý thế nào? Nếu không, nhờ vào cơ chế kiểm soát nào?
- **Câu hỏi 3 (So sánh test_dich vs test_chuoi):** Sai số OCR đã làm suy giảm chất lượng dịch thuật ở những khía cạnh nào? Đưa ra ví dụ cụ thể về việc 1 chữ Hán bị OCR sai dẫn tới câu dịch sai lệch hoàn toàn ý nghĩa.
- **Câu hỏi 4 (Kế hoạch mở rộng):** Nếu được cấp thêm 1 tuần GPU T4 x2, nhóm sẽ ưu tiên thử nghiệm giải pháp nào tiếp theo? Vì sao?

### Phần 6: Phân công công việc & Thu hoạch cá nhân
- Bảng phân công nhiệm vụ cụ thể của từng thành viên.
- Đóng góp thực tế và 3 - 5 câu đúc kết bài học kinh nghiệm sâu sắc của **từng thành viên** (yêu cầu trải nghiệm thật, không viết chung chung).

---

## 8. Tiêu chí chấm điểm & Điểm cộng

Tổng điểm cơ bản là **10 điểm**, chia thành 3 phần A, B, C:

### A. Nộp bài đúng quy cách (1.0 điểm)
- [x] Nộp đủ toàn bộ các cuốn sách được giao.
- [x] Cấu trúc thư mục zip chính xác tuyệt đối theo quy định.
- [x] Có đầy đủ `test_dich/` và `test_chuoi/`.
- [x] Có file `kiem_tay.csv` đã điền đủ 30 dòng.
- [x] Thực hiện OCR đúng yêu cầu bắt buộc (≥ 3 model, có CLC, có Voting).
- [x] File `4_danh_gia.ipynb` chạy thông suốt trên bài nộp.
- [x] Toàn bộ link trong `notebooks.txt` ở chế độ công khai/GV truy cập được.

### B. Báo cáo chuyên môn (5.0 điểm — 10 ý × 0.5 điểm)
1. **Ý 1:** Trình bày quy trình rõ ràng, mạch lạc; mọi lựa chọn kiến trúc/tham số/voting đều có lý do xác đáng.
2. **Ý 2:** Bảng CER từng sách khớp với `4_danh_gia.ipynb`; Bảng CER từng model và voting khớp với `1_voting_ocr.ipynb`.
3. **Ý 3:** Đánh giá sâu sắc hiệu quả của Voting: Sách nào voting có lợi, sách nào không có lợi, giải thích cặn kẽ nguyên nhân.
4. **Ý 4:** Kiểm tay đủ 30 vị trí dựa trên ảnh trang; có số liệu thống kê và dùng kết quả này để biện luận lại độ tin cậy của CER.
5. **Ý 5:** Phân tích điểm mạnh/yếu của từng model; có ví dụ minh họa trường hợp Voting sửa đúng và trường hợp Voting chọn sai.
6. **Ý 6:** Giải thích bản chất vì sao sách này khó hơn sách kia; phân loại các nhóm lỗi OCR có ví dụ; trả lời chuẩn xác Câu hỏi 1 về trang tệ nhất.
7. **Ý 7:** Phân tích chi tiết bản dịch khi đặt cạnh bản dịch chuẩn; đánh giá độ chính xác và tính nhất quán của thuật ngữ Hán-Việt.
8. **Ý 8:** Trả lời Câu hỏi 2: Phân tích hiện tượng rò chữ Hán/trôi tiếng Trung và giải pháp xử lý triệt để.
9. **Ý 9:** Trả lời Câu hỏi 3: So sánh `test_dich` với `test_chuoi`, chỉ rõ tác động tiêu cực của lỗi lan truyền từ OCR sang Dịch có ví dụ.
10. **Ý 10:** Trả lời Câu hỏi 4 (định hướng nếu có thêm GPU) và phần thu hoạch cá nhân của từng thành viên có chất lượng, mang tính phản tư sâu sắc.

### C. Thử nghiệm và Cải tiến (4.0 điểm)
1. **Hai lần thử nghiệm có kiểm soát (3.0 điểm — mỗi lần 1.5 điểm):**
   - Thay đổi đúng 1 yếu tố duy nhất: **0.25đ**
   - Thiết lập đối chứng chuẩn xác, có số đo trước và sau trên cùng tập dữ liệu: **0.50đ**
   - Phân tích, giải thích bản chất vì sao thu được kết quả như vậy: **0.75đ**
   *(Bắt buộc có ít nhất 1 lần thử ở bước OCR hoặc Voting. Thử nghiệm không thành công nhưng lý giải đúng bản chất vẫn đạt điểm tối đa).*
2. **Hiệu quả cải tiến so với mốc ban đầu (1.0 điểm — 0.5đ OCR + 0.5đ Dịch):**
   - *Phần OCR (0.5đ):* OCR vượt qua mốc Baseline được 0.25đ; nếu giảm CER từ 20% trở lên so với mốc (vd: từ 0.10 xuống ≤ 0.08) đạt trọn 0.5đ.
   - *Phần Dịch (0.5đ):* Dịch vượt qua mốc Baseline được 0.25đ; nếu chrF++ tăng ≥ 3 điểm và tỷ lệ rò chữ Hán < 1% đạt trọn 0.5đ.

### Điểm cộng khuyến khích (Tối đa +1.0 điểm, tổng không vượt quá 10)
| Hạng mục đóng góp | Mức điểm cộng |
| :--- | :---: |
| Mỗi quyết định trong pipeline được bảo vệ bằng bằng chứng thực nghiệm chặt chẽ (ảnh trang, số đo, mẫu lỗi) | +0.25 / quyết định (tối đa +0.5) |
| Phát hiện và chứng minh được điểm sai trong Dữ liệu tham chiếu (`golden`), có ảnh chụp trang làm chứng | +0.25 / phát hiện |
| Phát hiện lỗi/dị bản bất thường trong dữ liệu PDF được giao | +0.25 / phát hiện |
| Xây dựng và tích hợp từ điển thuật ngữ chuyên ngành Y học cổ truyền giúp dịch nhất quán | +0.25 |
| Xây dựng Pipeline đột phá khác biệt hoàn toàn notebook mẫu (vd: VLM end-to-end không qua OCR trung gian) | +0.25 |

---

## 9. Checklist kiểm tra trước khi nộp

- [ ] **OCR:** Đã chạy đủ 100% số trang cho tất cả các sách bằng ít nhất 3 model (trong đó chắc chắn có `1_ocr_clc.ipynb`).
- [ ] **Voting:** Đã chạy `1_voting_ocr.ipynb`; lấy đúng output `txt/` và `ocr_raw/` của voting làm dữ liệu nộp và dữ liệu dịch.
- [ ] **Kiểm tay:** Đã mở ảnh gốc, kiểm tra đủ 30 chỗ trong `kiem_tay.csv` và điền chuẩn xác cột `ben_dung`.
- [ ] **Tạo Input Chuỗi:** Đã chạy `3_tao_input_test_chuoi.ipynb` với đầu vào là output của voting.
- [ ] **Dịch:** Đã chạy `2_dich_han_viet.ipynb` bằng cùng 1 cấu hình model/prompt để tạo đủ 3 bộ: `test_dich/`, `test_chuoi/`, và `dich/`.
- [ ] **Đo lường:** Đã chạy `4_danh_gia.ipynb`, lưu lại bảng số liệu CER, chrF++, rò chữ Hán, tỷ lệ độ dài.
- [ ] **Thử nghiệm:** Đã thực hiện ít nhất 2 lần thử (với ít nhất 1 lần ở OCR/Voting), đo trên cùng tập trang đối chứng.
- [ ] **Báo cáo:** File `bao_cao.pdf` đầy đủ 6 phần, có hình ảnh minh họa cho mọi nhận định, trả lời đủ 4 câu hỏi.
- [ ] **Đóng gói:** File zip đặt đúng tên `<tên nhóm trưởng>.zip`, kiểm tra mở ra không bị lồng dư thừa thư mục gốc.
- [ ] **Quyền truy cập:** Toàn bộ link Kaggle trong `notebooks.txt` đã bật chế độ Public hoặc chia sẻ quyền xem cho GV.
