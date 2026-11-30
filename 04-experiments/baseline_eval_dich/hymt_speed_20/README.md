# Thử tốc độ HY-MT v2

Một notebook dùng chung cho hai job riêng tư. Mỗi lượt lấy đoạn đầu của từng trang trong 20 ID baseline, với một nguồn chữ Hán duy nhất. Job voting dịch từ `test_chuoi_zh/`.

So với v2 gốc, lượt thử tăng batch từ 1 lên 4. Worker tự hạ batch khi gặp OOM. Giữ nguyên checkpoint model của lượt v2 đã lưu, prompt, glossary, chunking, retry và tham số sinh. Hai job lưu `speed_summary.json`, log, số đoạn đạt kiểm tra và output dịch mẫu. Dùng số liệu trên đúng tập đoạn này khi so tốc độ. ChrF++ với tham chiếu toàn trang cần bản dịch đủ trang.

Metadata của hai job ở `jobs/`. Khi push lại, đưa notebook dùng chung và metadata của job tương ứng vào cùng một thư mục staging.
