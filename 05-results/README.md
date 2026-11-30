# Kết quả tổng hợp mới nhất

Ảnh chụp kết quả ghép của bốn thành viên từ gói tổng hợp CV07. Dùng thư mục này khi cần kết quả cuối, điểm theo trang hoặc nguồn của từng bản dịch.

[Manifest](manifest.json) ghi nguồn từng tệp dịch và số shard theo sách. [Bảng đánh giá](danh_gia_161_trang.json) chứa điểm tổng hợp và theo trang.

- **OCR:** 10 sách, 1.231/1.233 trang có voting. CER toàn tập của low-agreement là **12,2425%**.
- **Dịch toàn cuốn:** 9 sách, 1.952/1.962 đoạn có văn bản. Hai sách của Nam còn tổng cộng 10 dấu `[chưa dịch]`.

| Lượt Đan Khê | Trang | Đoạn đạt | chrF++ toàn tập | chrF++ TB trang | Ký tự Hán sót |
| --- | ---: | ---: | ---: | ---: | ---: |
| test_dich | 161 | 620/620 | 46,22 | 46,30 | 0 |
| test_chuoi | 161 | 619/619 | 46,12 | 46,20 | 0 |

## Thư mục con

- [dich](dich/README.md) — dich.
- [ocr_raw](ocr_raw/README.md) — ocr raw.
- [test_chuoi](test_chuoi/README.md) — test chuoi.
- [test_dich](test_dich/README.md) — test dich.
- [txt](txt/README.md) — txt.

## Tệp trong thư mục

- [danh_gia_161_trang.json](danh_gia_161_trang.json)
- [manifest.json](manifest.json)
