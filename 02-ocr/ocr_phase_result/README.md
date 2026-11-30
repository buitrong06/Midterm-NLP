# Kết quả OCR ba sách

- `ocr_raw/` giữ nguyên các shard Hunyuan, Paddle, CLC và voting từ Output của `1_voting_ocr.ipynb`. `txt/` chứa bản chữ Hán cuối sau voting. Giữ `ocr_worker.py` cùng cấp với `ocr_raw/` để notebook tạo input chuỗi và notebook đánh giá đọc được các shard.
- `cer_voting.csv` trích từ `voting.log`. Các cột CER dùng thang 0–1. Cột `so_trang_chung_trong_log` giữ số trang có kết quả hợp lệ của cả ba model theo log. Khi tính CER, notebook bỏ qua trang có tham chiếu trống.
- `manifest.csv` ghi số trang dự kiến và số trang có bản ghi cho mỗi model. Paddle đã thử nhưng lỗi ở trang 2, 3, 5 của Bổ di. Hunyuan đã thử nhưng lỗi ở trang 114 của Gia giảm. Voting có 363/365 trang. Hai trang Gia giảm 113 và 114 không có đầu ra hợp lệ sau khi lọc.
- `kiem_tay.csv` giữ nguyên 30 mẫu do voting sinh ra và điền hai cột `ben_dung`, `ghi_chu` từ workbook đi kèm. Kết quả gồm 9 `vote`, 9 `tham_chieu`, 11 `ca_hai_sai`, 1 `khong_ro`.
