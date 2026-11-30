# Kết quả tổng hợp mới nhất

Ảnh chụp kết quả ghép của bốn thành viên từ gói tổng hợp CV07. Dùng thư mục này khi cần kết quả cuối, điểm theo trang hoặc nguồn của từng bản dịch.

[Manifest](manifest.json) ghi nguồn từng tệp dịch và số shard theo sách. [Bảng đánh giá](danh_gia_161_trang.json) chứa điểm tổng hợp và theo trang.

- **OCR:** 10 sách, 1.231/1.233 trang có voting. CER toàn tập giảm từ **12,9502%** ở B0 tái lập xuống **12,2425%** ở low-agreement. Có **101 trang đổi văn bản**. Trong 88 trang có điểm CER, **79 cải thiện, 2 hòa và 7 xấu đi**. [Bảng đối chiếu B0](../02-ocr/outputs/kiem_tay_low_agreement/doi_chieu_voting_theo_moc.csv)
- **Dịch toàn cuốn:** 9 sách, 1.962/1.962 đoạn có văn bản (0 dấu `[chưa dịch]` sau khi rà soát bổ sung 10 đoạn còn thiếu của hai sách Nam).

| Lượt Đan Khê | Trang | Đoạn đạt | chrF++ toàn tập | chrF++ TB trang | Ký tự Hán sót |
| --- | ---: | ---: | ---: | ---: | ---: |
| test_dich | 161 | 620/620 | 46,22 | 46,30 | 0 |
| test_chuoi | 161 | 619/619 | 46,12 | 46,20 | 0 |

[CSV kiểm tay 30 vị trí](kiem_tay.csv) · [Nguồn nhãn, ảnh và kiểm chứng 5 trang CER](../02-ocr/outputs/kiem_tay_low_agreement/README.md)

[Đối chiếu notebook chấm, rà prompt echo và quyền xem Kaggle](report_checks.md)

## Thư mục con

- [dich](dich/README.md) — dich.
- [ocr_raw](ocr_raw/README.md) — ocr raw.
- [test_chuoi](test_chuoi/README.md) — test chuoi.
- [test_dich](test_dich/README.md) — test dich.
- [txt](txt/README.md) — txt.

## Tệp trong thư mục

- [danh_gia_161_trang.json](danh_gia_161_trang.json)
- [manifest.json](manifest.json)
- [kiem_tay.csv](kiem_tay.csv)
- [prompt_echo_audit.csv](prompt_echo_audit.csv)
- [report_checks.md](report_checks.md)
