# HY-MT v2 · Dịch đủ 20 trang Đan Khê

- `test_dich` dùng 20 trang chữ Hán tham chiếu. `test_chuoi` dùng cùng 20 ID từ voting baseline. Notebook đối chiếu SHA-256 của đầu vào và dịch mọi đoạn của mỗi trang.
- Giữ checkpoint, prompt, glossary và batch 4 của lượt thử tốc độ. Worker có thể hạ batch khi thiếu VRAM. Sau lượt đầu, notebook chạy thêm một lần nếu còn đoạn chưa đạt bộ lọc.
- Output có tệp theo trang, báo cáo đoạn chưa đạt, số liệu thời gian và shard dịch. Dùng tham chiếu Việt nguyên trang để so với baseline Qwen.
