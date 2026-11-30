# HY-MT v2 · Đánh giá 20 đoạn Đan Khê

Hai job dùng HY-MT v2, batch 4. Mỗi job dịch đoạn đầu của từng trang trong 20 trang đã chốt. Cả hai có đủ 20 đoạn đạt bộ lọc. Không phát hiện chữ Hán trong 40 đoạn đã tải.

| Tập đo | chrF++ test_dich | chrF++ test_chuoi |
| --- | ---: | ---: |
| 20 đoạn, căn tham chiếu theo từng lượt | 44,20 | 44,09 |
| 18 cặp có cùng điểm kết thúc | 43,42 | 43,63 |

Tỷ lệ độ dài trên 20 đoạn là 1,27 với `test_dich` và 1,26 với `test_chuoi`. Trong 18 cặp cùng điểm kết thúc, trang 40 tăng từ 46,56 lên 52,01 và trang 118 giảm từ 43,05 xuống 39,92. Chênh lệch toàn tập nhỏ.

## Cách tính

- Từ `source_chunks.jsonl`, đối chiếu đoạn đầu tiếng Hán với phần đầu của bản tham chiếu tiếng Việt trong golden. Cắt bản tham chiếu ngay sau cụm đối ứng với điểm kết thúc của mỗi đoạn. Việc cắt được đối chiếu thủ công và lưu tại `tham_chieu_theo_doan.jsonl`.
- Hai lượt cắt ở điểm khác nhau tại trang 74 và 102. Bảng 20 đoạn dùng phần tham chiếu phù hợp với từng lượt. Bảng 18 cặp bỏ hai trang này và dùng cùng tham chiếu cho mỗi cặp.
- Dùng SacreBLEU 2.6.0 với `CHRF(word_order=2)`, tức chrF++, lấy `corpus_score` theo tập. `tong_hop.csv` cũng có trung bình chrF++ theo đoạn. `dich_tung_doan.csv` chứa số đo mỗi đoạn.
- Điểm này mô tả mẫu đoạn đầu và tham chiếu đã căn theo đoạn. Baseline Qwen trước đó dùng bản dịch và tham chiếu đủ trang, nên cần đánh giá HY-MT trên đủ 20 trang để so hai pipeline theo cùng cách.
