# Đan Khê tâm pháp · Dữ liệu thử nghiệm

## Dữ liệu

| Tệp | Nội dung |
| --- | --- |
| `inputs/Đan Khê tâm pháp.pdf` | PDF gốc 163 trang để xem ảnh và thử lại OCR khi cần. |
| `inputs/golden_dan_khe.zip` | Golden chỉ của Đan Khê. Có 163 bản ghi `golden.jsonl`, 161 trang tham chiếu dịch trong `dich_chuan/` và 161 file `test_dich_zh/`. |
| `inputs/ocr_raw_dan_khe.zip` | Shard OCR gốc của Hunyuan, Paddle và CLC, mỗi model có 163 bản ghi. Có `ocr_worker.py` để đọc shard. |
| `baseline/voting_dan_khe.zip` | Bản voting mặc định, gồm 163 bản ghi voting, file chữ Hán toàn cuốn và `ocr_worker.py`. |
| `baseline/cer_voting.csv` và `baseline/cer_trang.csv` | Bảng so model từ `1_voting_ocr` và CER theo từng trang từ `4_danh_gia`. CER voting theo bảng so model là 0,003. CER theo trang có 162 dòng vì golden trang 1 trống. |
| `baseline/test_chuoi_zh_dan_khe.zip` | 161 file chữ Hán theo trang trích từ bản voting baseline, dùng làm đầu vào dịch chuỗi. |
| `notebooks/` | Notebook cho OCR, voting, tạo input chuỗi, dịch và đánh giá. |

## Thử nghiệm voting trên Kaggle

1. Tạo hai Dataset riêng từ `golden_dan_khe.zip` và `ocr_raw_dan_khe.zip`. Import `1_voting_ocr.ipynb`, bật Internet, dùng CPU và gắn hai Dataset trên. Bạn có thể dùng lại bản baseline trong thư mục `baseline/`.
2. Tạo một bản notebook riêng cho lần thử. Giữ nguyên hai Dataset, đổi một yếu tố trong cách voting rồi **Run All → Save Version**. Đan Khê có đủ ba kết quả OCR hợp lệ trên mọi trang. Thay `UU_TIEN` chỉ tác động khi hòa ở bước chọn bản trục. Một thử nghiệm khác là đổi điều kiện chấp nhận chuỗi chèn, giữ nguyên phần còn lại.
3. Để đo CER cho từng lượt, dùng `4_danh_gia.ipynb` với Dataset golden và **một** Output voting mỗi lần. Đặt `ENGINE = "vote"`. Nếu dùng bản baseline đã lưu, tạo Dataset từ `baseline/voting_dan_khe.zip` rồi gắn Dataset đó. Giữ `ocr_worker.py` cùng cấp với `ocr_raw/`.
4. Có thể lấy cả cuốn hoặc chọn trước 20 ID từ `test_dich_zh/` nếu muốn dùng chung tập cho thử nghiệm dịch. Voting xử lý các trang độc lập, nên có thể chạy cả cuốn rồi đối chiếu đúng 20 ID trong hai file `cer_trang.csv`. Khi tổng hợp CER tập con từ CSV, dùng `so_chu_golden` làm trọng số. CER theo trang đã được làm tròn đến ba chữ số thập phân. Mở ảnh PDF để giải thích những chỗ thay đổi. Golden do HunyuanOCR tạo và có thể đọc sai.

Mỗi ID dạng `Đan_Khê_tâm_pháp__p20` chỉ trang 20 của PDF. Trường `page` trong shard JSONL đếm từ 0.
