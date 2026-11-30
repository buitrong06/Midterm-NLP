# Midterm NLP — CV07

Đồ án giữa kỳ môn Nhập môn Xử lý Ngôn ngữ Tự nhiên, HCMUS. Nhóm xây dựng ngữ liệu song song Hán–Việt từ **10 sách y học cổ truyền, 1.233 trang PDF**, bằng OCR đa mô hình, voting cấp ký tự và dịch HY-MT v2.

**Thành viên** — Bùi Nguyễn Đức Trọng, Nguyễn Chánh Chương, Phạm Hữu Nam và Huỳnh Chí Tôn.

## Bắt đầu

1. Mở [kết quả mới nhất](05-results/README.md) để lấy TXT chữ Hán, bản dịch và điểm đánh giá.
2. Mở [quy trình Kaggle](08-notebooks/final-run/README.md) để chạy lại voting, dịch và đánh giá. Dùng [dữ liệu nguồn](01-data/README.md) và các [notebook OCR](02-ocr/ocr_task/README.md) nếu chạy từ PDF.
3. Mở [báo cáo](06-reports/README.md) để xem phương pháp, thí nghiệm và nhận xét kiểm tay.

## Cấu trúc repo

| Thư mục | Nội dung |
| --- | --- |
| [00-guides](00-guides/README.md) | Đề bài, quy định nộp, tài liệu bổ sung của giảng viên, ví dụ mẫu và hướng dẫn tổng hợp của nhóm. |
| [01-data](01-data/README.md) | PDF scan gốc của 10 sách và bộ golden dùng để đối chiếu OCR, chuẩn bị đầu vào chữ Hán và chấm bản dịch Đan Khê. |
| [02-ocr](02-ocr/README.md) | Notebook Kaggle, đầu ra HunyuanOCR, PaddleOCR-VL và API CLC, log chạy, kết quả voting ba sách của Trọng và minh chứng kiểm tay. |
| [03-translation](03-translation/README.md) | Notebook, đầu vào, checkpoint, nhật ký và đầu ra các lượt dịch. Các lần chạy cuối dùng HY-MT v2 trên chữ Hán từ voting low-agreement hoặc golden, tùy bài kiểm thử. |
| [04-experiments](04-experiments/README.md) | Mốc notebook ngày 18/11, thí nghiệm Đan Khê, baseline dịch Qwen và đối chứng HY-MT, cùng bằng chứng các biến thể voting. |
| [05-results](05-results/README.md) | Ảnh chụp kết quả ghép của bốn thành viên từ gói tổng hợp CV07. Dùng thư mục này khi cần kết quả cuối, điểm theo trang hoặc nguồn của từng bản dịch. |
| [06-reports](06-reports/README.md) | Các phiên bản báo cáo PDF, Markdown và nguồn LaTeX. Dùng bảng kết quả hiện tại trong 05-results để đối chiếu các điểm thay đổi sau khi báo cáo được biên dịch. |
| [07-handoffs](07-handoffs/README.md) | ZIP gốc của nhóm và từng thành viên, notebook bàn giao và công cụ kiểm tra cấu trúc gói nộp. |
| [08-notebooks](08-notebooks/README.md) | Pipeline Kaggle tổng quát và bản notebook cuối cho voting, dịch, chuẩn bị đầu vào và đánh giá. Dùng cấu hình theo lượt chạy nếu cần tái lập đúng một phiên. |

Gói nguồn lớn đã được giải nén theo từng chủ đề. Các gói ZIP bàn giao và ZIP đầu vào Kaggle được giữ để tải riêng. README trong từng thư mục mô tả vai trò của dữ liệu và đầu ra.
