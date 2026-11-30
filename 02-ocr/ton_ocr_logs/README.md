# Minh chứng thời gian OCR và các đoạn dịch bổ sung của Tôn

| Sách | Trang | HunyuanOCR (giây cộng dồn) | PaddleOCR-VL (giây cộng dồn) | Đoạn dịch bổ sung |
|---|---:|---:|---:|---:|
| Hoạt thế lương phương | 101 | 2.048,6 | 1.988,0 | 4 |
| Thiên kim bảo yếu | 211 | 2.231,7 | 3.105,6 | 3 |
| Đậu trúng tạp chứng | 85 | 2.224,6 | 2.204,7 | 17 |
| Tổng | 397 | 6.504,9 | 7.298,3 | 24 |

## HunyuanOCR

Mỗi dòng trong `ocr_raw/<sách>/hunyuan_shard0.jsonl` ứng với một trang, đánh số từ 0. Cộng trường `sec` theo sách. Để tính giây/trang, chia tổng cho số trang. Shard bàn giao ghép văn bản lưu trữ với thời gian của hai shard Kaggle theo sách và trang. Trang 116 của Thiên kim có văn bản lưu trữ khác bản gốc và có ghi chú riêng. [Phiên OCR gốc](https://www.kaggle.com/code/tonhuynhchi/cv07-hunyuanocr-ba-sach?scriptVersionId=368426172)

## PaddleOCR-VL

Hai GPU xử lý song song. Tổng thời gian cộng từ từng trang là 7.298,3 giây (2 giờ 01 phút 38,3 giây). Thời lượng phiên tính đến sự kiện cuối trong log là 4.272,814 giây, làm tròn thành **1 giờ 11 phút 13 giây**. Mốc này bao gồm khởi tạo, OCR và xuất notebook. Tệp `paddle_session_excerpt.jsonl` trích các mốc tiến độ và sự kiện ghi HTML cuối cùng. Trường `time` là giây kể từ đầu phiên. [Phiên PaddleOCR-VL gốc](https://www.kaggle.com/code/tonhuynhchi/cv07-paddleocr-vl-ba-sach?scriptVersionId=365896480)

## Dịch

HY-MT đã thử dịch 569 đoạn và bộ lọc chấp nhận **545/569** ở lượt gốc (xem `dich/translation_summary.json`). Bản bàn giao cuối có **569/569 đoạn có nội dung** sau khi bổ sung 24 đoạn. Mỗi dòng trong `dich/doi_chieu_24_doan.jsonl` ghi sách, ID, trang, phần, nguồn OCR, bản dịch bổ sung và cách xử lý. Cả 24 bản bổ sung đã được đối chiếu với văn bản toàn cuốn. Số đoạn có nội dung đo độ phủ bản bàn giao.
