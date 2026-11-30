# CV07 · Quy trình chạy bản cuối

Gói này dành cho thành viên đã có kết quả OCR từ Hunyuan, Paddle và CLC cho sách được phân công. Nhóm dùng lại shard OCR thô để chạy biến thể voting đạt CER tốt nhất trong ablation, rồi dùng output mới để dịch, đánh giá và ghép bài nộp.

## Chốt voting và cấu hình dịch

- **OCR chính thức:** Chọn biến thể `low-agreement`. Biến thể này đạt CER thấp nhất trong bốn lần thử trên dev và giảm CER từ 13,0936% xuống 12,4311% trên 652 trang test. Nếu đủ ba nguồn hợp lệ, độ đồng ý B0 dưới 55% và trục B0 là CLC hoặc Paddle, chọn Hunyuan làm trục rồi căn chỉnh lại và bỏ phiếu bằng cả ba model. Mức giảm CER tập trung ở Bổ di. Trang 83 của Tân san xấu đi. Ghi cả hai kết quả khi giải thích lựa chọn trong báo cáo.
- **Dịch:** Dùng HY-MT v2, checkpoint `tencent/HY-MT1.5-7B`, `BATCH = 4`. Trên cùng 20 trang Đan Khê, chrF++ của `test_dich` tăng từ 16,49 (Qwen) lên 47,89; `test_chuoi` tăng từ 19,51 lên 48,26. Tỷ lệ rò chữ Hán của HY-MT là 0% trong cả hai lượt. Notebook giữ model, prompt, glossary, cách chia đoạn và retry đã thử. Dùng cùng cấu hình cho tất cả các lượt nộp bài.

## 1. Chuẩn bị OCR cho từng thành viên

**Dùng lại OCR thô đã chạy.** Lấy shard từ `CV07_submission_OCR (1).zip` hoặc từ output OCR từng thành viên. Để khớp với ablation, lấy `ocr_worker.py` từ phần bài nộp trong ZIP CV07. Giải nén gói nguồn trước khi upload vào Kaggle Dataset riêng tư.

```text
ocr_raw_<thanh_vien>/
├── ocr_worker.py
└── ocr_raw/
    └── <tên_sách>/
        ├── clc_shard0.jsonl
        ├── hunyuan_shard0.jsonl
        └── paddle_shard0.jsonl
```

Giữ mọi shard hợp lệ của cả ba model, kể cả `shard1` hoặc `shard2`. Trường `page` trong JSONL đếm từ 0. Gắn Dataset OCR và golden vào `notebooks/1_voting_ocr.ipynb`. Chạy CPU và bật Internet. Notebook dùng `NGUONG_DONG_Y = 0.55` và thứ tự B0 `UU_TIEN = ["hunyuan", "clc", "paddle"]`.

Người tổng hợp có thể chạy một lần cho cả 10 sách để có bộ vote và mẫu kiểm tay cấp nhóm. Nếu chạy riêng, mọi thành viên dùng cùng notebook, helper và ngưỡng, rồi ghép output theo tên sách. Lấy `ocr_raw/`, `ocr_worker.py` và `txt/` từ output mới. Dataset cho lượt dịch sách chỉ cần `txt/<tên_sách>.txt` của các sách phân công, giữ nguyên tên file có dấu.

## 2. Chạy dịch trên Kaggle

Import `notebooks/2_dich_han_viet_HYMT_v2.ipynb`. Chọn **GPU T4 x2**, bật **Internet**, đặt `RUN_MODE` và gắn riêng nguồn theo bảng. Mỗi lượt **Run All → Save Version**. Để các thành viên có thể chạy độc lập, mỗi người tạo notebook riêng và ghi tên mình vào tiêu đề.

| Lượt | Ai chạy | RUN_MODE | Add Input chữ Hán | Output |
| --- | --- | --- | --- | --- |
| Dịch các sách phân công | Mỗi thành viên | `books` | Dataset có `txt/<tên_sách>.txt` từ voting low-agreement đã chốt | `dich/<tên_sách>.txt`, `dich.zip` |
| Dịch tham chiếu Đan Khê | Người phụ trách chấm dịch, một lần cho cả nhóm | `test_dich` | Dataset golden của nhóm, có `test_dich_zh/<id>.txt` | `test_dich/<id>.txt`, `test_dich.zip` |
| Dịch OCR Đan Khê | Người phụ trách chấm dịch, một lần cho cả nhóm | `test_chuoi` | Output notebook 3, có `test_chuoi_zh/<id>.txt` | `test_chuoi/<id>.txt`, `test_chuoi.zip` |

Để tạo `test_chuoi_zh/`, chạy `notebooks/3_tao_input_test_chuoi.ipynb` trên CPU. Gắn hai nguồn là golden và Output voting mới có Đan Khê, gồm `ocr_raw/` và `ocr_worker.py` cùng cấp. Kiểm tra có **161 file** và dùng output này làm nguồn duy nhất của lượt `test_chuoi`. Hai lượt test phải có cùng 161 ID trang theo golden. Bản dịch toàn cuốn Đan Khê được phép bỏ khỏi `dich/` nếu đã có `test_chuoi/`.

## 3. Kiểm tra, tải output và chạy tiếp khi thiếu đoạn

- Mở `translation_summary.json` rồi kiểm tra `accepted = total`, đủ tên file và không còn dấu `[chưa dịch]`. Hai lượt test phải xuất đủ 161 TXT. Notebook giữ log và `translation_review.jsonl` để xem các đoạn còn thiếu, rò chữ Hán hoặc có lỗi định dạng. Đọc soát tên thuốc và nội dung ở vài vị trí tiêu biểu.
- Tải ZIP của lượt dịch. Các file TXT trong ZIP nằm ở cấp gốc, cùng file chẩn đoán. Khi bàn giao, đặt **chỉ các TXT dịch tương ứng** vào thư mục `dich/`, `test_dich/` hoặc `test_chuoi/`. Giữ summary, log và link Kaggle riêng để đối chiếu trong báo cáo.
- Nếu hết ngân sách hoặc còn đoạn cần dịch lại, giữ nguyên nguồn, chế độ và cấu hình, rồi **Add Input** Output phiên trước có `dich_raw/<run_id>/`. Có thể tải và giải nén `translation_diagnostics.zip` rồi upload riêng thư mục `dich_raw/` để chạy tiếp. Notebook đối chiếu cấu hình và nội dung nguồn, sau đó bỏ qua các đoạn đã đạt.

## 4. Ghép bài nộp chung

Người tổng hợp lấy `txt/`, `ocr_raw/` và `kiem_tay.csv` của bản low-agreement đã chốt, ghép bản dịch các sách, hai thư mục test, `bao_cao.pdf` và `notebooks.txt`. Thêm link các lượt OCR, voting, dịch và đánh giá thực tế, cấp quyền xem cho giảng viên.

```text
Bùi_Nguyễn_Đức_Trọng/
├── txt/
├── ocr_raw/
├── dich/
├── test_dich/
├── test_chuoi/
├── kiem_tay.csv
├── bao_cao.pdf
└── notebooks.txt
```

Dùng mẫu `kiem_tay.csv` sinh từ vote mới để mở ảnh kiểm tra và điền nhãn. Chạy `notebooks/4_danh_gia.ipynb` trên CPU với golden và các đầu ra đã chốt. Để chấm OCR, giữ `ocr_worker.py` cùng cấp `ocr_raw/` trong bản dùng để đánh giá. Notebook phải đọc được cả `test_dich/` và `test_chuoi/`. Đưa CER cuối, chrF++, rò chữ Hán, tỷ lệ độ dài và số trang thiếu vào báo cáo. Ghi riêng phép so pipeline trên 20 trang và ablation voting theo tập dev/test; số đo cuối dùng hai lượt test đủ 161 trang.

Hai tài liệu quy định gốc nằm trong `huong_dan/`. Khi có cập nhật, dùng yêu cầu tương ứng trong bản bổ sung 18/11.
