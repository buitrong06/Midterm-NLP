# Log OCR và đối soát voting của Phạm Hữu Nam

Thư mục này lưu các log OCR và bộ đối soát voting gốc của hai cuốn do Phạm Hữu Nam phụ trách:
- `Kinh_trị_phụ_nhân_tiểu_nhi_chư_chứng_tổng_lược` (85 trang PDF)
- `Y_học_thuyết_nghi` (139 trang PDF)

## 1. Sai khác số liệu Paddle *Kinh trị* giữa lượt đối soát và shard bàn giao
- **Lượt đối soát gốc (`voting_doi_soat/`):** Paddle *Kinh trị* có **83 trang**, tổng thời gian **2.098,0 giây** (thiếu trang 4 và 6 trong raw gốc trước khi chạy bù; xem `voting_doi_soat/coverage.csv` và `voting_doi_soat/timing.csv`).
- **Shard bàn giao cuối (`05-results/ocr_raw/Kinh_trị_phụ_nhân_tiểu_nhi_chư_chứng_tổng_lược/`):** Sau khi chạy bù trang 4 và 6, Paddle *Kinh trị* có đủ **85 trang**, tổng thời gian **2.172,2 giây** (khớp `02-ocr/OCR_TIMINGS.md`: `00:36:12`).
- **Log kèm theo:** `paddle_logs/_paddle_0.log` và `paddle_logs/_paddle_1.log` là log chạy Paddle trên 2 GPU của phiên gốc; lượt chạy bù trang 4 và 6 không lưu riêng tệp log bổ sung.

## 2. Đối soát kiểm tay 30 vị trí (`voting_doi_soat/`)
- `manual_evidence.csv` tham chiếu trực tiếp tới 30 ảnh tại `voting_doi_soat/anh_minh_chung/manual_01.jpg` đến `manual_30.jpg` (đã đính kèm đầy đủ trong cây thư mục này).
- Các tệp CSV/JSON còn lại (`cer_trang.csv`, `experiments.csv`, `voting_changes.csv`, `metrics.csv`, `summary.json`) ghi lại toàn bộ số đo đối soát voting gốc và 2 thử nghiệm `UU_TIEN`.
