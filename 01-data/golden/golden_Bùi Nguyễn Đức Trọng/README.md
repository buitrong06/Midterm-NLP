# Dữ liệu tham chiếu của nhóm Bùi Nguyễn Đức Trọng

1. `golden.jsonl` là chữ Hán tham chiếu của từng trang, gồm mọi sách của nhóm. Mỗi dòng có dạng
   `{"id": "<tên sách>__p<số trang>", "zh": "..."}`, số trang đếm từ 1 theo file PDF. Trang có `"zh": ""` là trang
   không có chữ hoặc model không đọc được, khi đo sẽ bỏ qua.
2. `dich_chuan/Đan_Khê_tâm_pháp.jsonl` là bản dịch tham chiếu của cuốn chấm dịch **Đan Khê tâm pháp**, gồm 161 trang. Mỗi dòng có dạng
   `{"id": "...", "zh": "<chữ Hán>", "vi": "<bản dịch>"}`.
3. `test_dich_zh/<id>.txt` là chữ Hán của đúng 161 trang đó, mỗi trang một file, dùng làm input để dịch ra `test_dich/`.

Chữ Hán tham chiếu do model HunyuanOCR đọc, bản dịch tham chiếu do một model ngôn ngữ lớn dịch. Cả hai chạy tự động nên
**không phải đáp án tuyệt đối**. Khi số đo xấu, hãy mở ảnh trang và đọc lại bản dịch để xem bên nào sai.
Cách dùng xem mục 5 trong `HUONG_DAN_NOP_BAI.md`.
