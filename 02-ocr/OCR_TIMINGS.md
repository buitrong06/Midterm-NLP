# Thời gian OCR theo sách

Mỗi ô cộng trường sec của các trang có số đo, làm tròn đến giây. Số liệu lấy từ [shard OCR](../05-results/ocr_raw/README.md) và [shard timing Hunyuan của Tôn](ton_ocr_logs/README.md). Các GPU có thể chạy song song, nên tổng thời gian xử lý trang có thể dài hơn thời lượng phiên Kaggle.

| Thành viên | Sách | Trang PDF | HunyuanOCR | PaddleOCR-VL | API CLC |
| --- | --- | ---: | ---: | ---: | ---: |
| Bùi Nguyễn Đức Trọng | Bổ di chân truyền y học nguyên lưu, quyển 7 | 88 | 00:46:16 | 00:42:42 (85/88 trang) | 00:14:51 |
| Bùi Nguyễn Đức Trọng | Gia giảm thập tam phương | 114 | 00:43:07 (113/114 trang) | 00:39:20 | 00:11:15 |
| Bùi Nguyễn Đức Trọng | Đan Khê tâm pháp | 163 | 01:41:40 | 01:40:16 | 00:34:10 |
| Nguyễn Chánh Chương | Tân san phổ tế lương phương | 124 | 00:36:32 | 00:41:14 | 00:17:03 |
| Nguyễn Chánh Chương | Tĩnh Vân Trai tập nghiệm phương | 123 | 00:41:46 | 00:52:06 | 00:14:49 |
| Phạm Hữu Nam | Kinh trị phụ nhân tiểu nhi chư chứng tổng lược | 85 | 00:36:49 | 00:36:12 | 00:07:44 |
| Phạm Hữu Nam | Y học thuyết nghi | 139 | 00:50:17 | 00:48:39 | 00:11:33 |
| Huỳnh Chí Tôn | Hoạt thế lương phương | 101 | 00:34:09 | 00:33:08 | 00:18:07 |
| Huỳnh Chí Tôn | Thiên kim bảo yếu | 211 | 00:37:12 | 00:51:46 | 00:20:14 |
| Huỳnh Chí Tôn | Đậu trúng tạp chứng | 85 | 00:37:05 | 00:36:45 | 00:11:50 |

Tổng số bản ghi có thời gian là **1.233 CLC**, **1.232 Hunyuan** và **1.230 Paddle**. Thời gian cộng theo trang lần lượt là **9.694,4**, **27.890,9** và **28.926,4 giây**. [CSV theo sách và model](ocr_timings_all_10_books.csv)

Paddle Kinh trị dùng shard bàn giao sau chạy bù, gồm 85 trang. [Log đối soát 83 trang trước chạy bù](nam_ocr_logs/README.md)

Ba sách của Tôn có tổng **6.504,9 giây** Hunyuan trên 397 trang. Phiên PaddleOCR-VL trên hai GPU T4 mất **1 giờ 11 phút 13 giây** tính đến dòng xuất HTML cuối trong log. Tổng Paddle cộng theo trang là **7.298,3 giây**. [Log phiên và shard timing](ton_ocr_logs/README.md)

Hai sách của Chương cũng chạy chung trong một phiên mỗi engine. Thời lượng theo log Kaggle:
**00:42:55** cho Hunyuan, **00:56:49** cho Paddle-VL, **00:33:16** cho CLC, cộng **00:01:48** cho
lượt Hunyuan chạy bù 6 trang cuối. Các số này tính từ mốc `time` của dòng log cuối nên đã gồm cài
thư viện, tải model và render PDF — vì vậy lớn hơn tổng `sec` ở cột CLC và nhỏ hơn tổng `sec` ở hai
cột GPU (hai worker chạy song song). Log gốc và `id_no` từng notebook:
[chuong_ocr_logs](chuong_ocr_logs/README.md).

Ba sách của Trọng được chạy chung. Thời lượng theo log Kaggle khoảng **1 giờ 45 phút** cho Hunyuan, **2 giờ 18 phút** cho Paddle, **1 giờ 3 phút** cho CLC và **46 giây** cho voting. Chưa có số đo thời lượng voting riêng từng sách. [Log OCR](ocr_task/artifacts/sources/README.md) · [Log voting](ocr_phase_result/voting.log)
