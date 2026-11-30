# Baseline dịch 20 trang Đan Khê

- `test_dich/` dịch đúng 20 file trong `test_dich_zh/` của golden.
- `test_chuoi/` dịch đúng 20 file trong `test_chuoi_zh/` của voting mặc định.
- Hai notebook dùng cùng Qwen2.5-7B-Instruct, prompt và tham số mặc định. Cả hai kiểm tra ID và nội dung nguồn trước khi tải model. Danh sách trang nằm trong `trang_da_chon.csv`.
- Sau khi hai job dịch hoàn tất, chạy `evaluate/` với cả hai Output và golden. Kết quả có chrF++ trên cả tập, trung bình chrF++ của 20 trang, tỷ lệ rò chữ Hán, tỷ lệ độ dài và bảng `dich_trang.csv`.
