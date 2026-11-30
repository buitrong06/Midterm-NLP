# Ablation voting trên 20 trang Đan Khê tâm pháp

## Cùng một tập trang cho cả nhóm

Từ danh sách 30 trang trước đó, chọn 20 ID rải đều theo thứ tự trang. Giữ nguyên tập này cho cả ba lượt. Cách chọn chỉ dựa vào vị trí trang, không dựa vào CER. Xem `trang_da_chon.csv` để tra ID, số trang PDF gốc và số thứ tự trong PDF trích. Tất cả shard và golden vẫn dùng ID trang **gốc**. Trường `page` trong shard đếm từ 0.

- `inputs/golden_20_trang.zip` chứa 20 bản ghi chữ Hán tham chiếu, 20 bản ghi tham chiếu dịch và 20 file `test_dich_zh/`.
- `inputs/ocr_raw_20_trang.zip` chứa đúng 20 bản ghi cho mỗi model CLC, Hunyuan và Paddle, cùng `ocr_worker.py`.
- `inputs/Đan_Khê_tâm_pháp_20_trang.pdf` chứa ảnh 20 trang để đối chiếu. Lấy số trang trong cột `trang_pdf_trich` khi mở PDF này.
- `baseline/voting_20_trang.zip` chứa bản voting mặc định đã trích cho đúng 20 trang. `baseline/cer_trang.csv` là CER theo trang đã tính trước đó, làm tròn đến ba chữ số thập phân.

## Chạy độc lập trên Kaggle

Tạo hai Dataset riêng từ hai ZIP trong `inputs/`. Import `notebooks/1_voting_ocr.ipynb`, gắn hai Dataset đó, dùng CPU, bật Internet và tạo bản notebook riêng cho mỗi lượt.

| Lượt | Cấu hình |
| --- | --- |
| Baseline | Dùng lại `baseline/voting_20_trang.zip` hoặc chạy lại notebook mẫu với `UU_TIEN = ["hunyuan", "clc", "paddle"]`. |
| Thử 1 · Ưu tiên | Chỉ đổi `UU_TIEN`, ví dụ `["paddle", "hunyuan", "clc"]`. Tập này có ba kết quả OCR hợp lệ trên mọi trang, nên ưu tiên chỉ tác động khi hòa ở bước chọn bản trục. |
| Thử 2 · Chiến lược | Bắt đầu từ baseline và giữ nguyên `UU_TIEN` mặc định. Chỉ thay một quy tắc, ví dụ tắt chèn chuỗi mà bản trục thiếu, giữ nguyên các quy tắc chọn, thay và xóa ký tự. |

Mỗi lượt thử xuất riêng `ocr_raw/`, `txt/` và log. Để lấy CER chính thức trên 20 trang, mở `notebooks/4_danh_gia.ipynb`, đặt `ENGINE = "vote"`, gắn golden 20 trang và **một** Output voting mỗi lần. Để đo bản baseline đã lưu, tạo thêm một Dataset từ `baseline/voting_20_trang.zip`. Đọc dòng **TỔNG** hoặc dòng của Đan Khê cho CER toàn tập và giữ `cer_trang.csv` để đối chiếu các trang. Có thể dùng bảng trong log `1_voting_ocr` để xem từng model và tỷ lệ đồng ý.

Mỗi người ghi lại thay đổi, CER trước/sau và vài trang tiêu biểu. Nếu CER không đổi, so hai file `vote_shard0.jsonl` theo `page` và kiểm tra quy tắc thay đổi có được kích hoạt hay không. Chỉ dùng cấu hình mới cho bài nộp sau khi nhóm chốt pipeline.
