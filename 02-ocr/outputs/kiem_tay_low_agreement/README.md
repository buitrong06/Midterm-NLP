# Kiểm tay voting low-agreement

[CSV nộp bài](kiem_tay.csv) gồm 30 vị trí. [CSV theo dõi nguồn](kiem_tay_with_meta.csv) ghi người phụ trách, nhóm chọn mẫu và ID nguồn. Bản CSV nộp bài ở đây và ở [05-results](../../../05-results/kiem_tay.csv) giống nhau.

- 24 vị trí dùng lại nhãn từ 120 vị trí đã kiểm trong gói OCR bàn giao cũ, sáu vị trí mỗi thành viên. Ở 24 trang này, văn bản vote giữ nguyên.
- 6 vị trí được kiểm thêm trên các trang có văn bản đổi so với bản bàn giao cũ. Ảnh toàn trang nằm trong [anh_scan](anh_scan/README.md). Một số ảnh toàn trang được lưu ở 150 DPI.
- Tổng cộng 8 vị trí vote đúng, 7 tham chiếu đúng, 12 cả hai sai và 3 chưa rõ. Các tỷ lệ mô tả mẫu bất đồng đã chọn.

| Mốc so sánh | Trang đổi văn bản | Có CER | Cải thiện | Hòa | Xấu đi |
| --- | ---: | ---: | ---: | ---: | ---: |
| Voting bàn giao cũ | 114 | 100 | 87 | 4 | 9 |
| B0 tái lập | 101 | 88 | 79 | 2 | 7 |

Xem [danh sách trang thay đổi theo từng mốc](doi_chieu_voting_theo_moc.csv), [bảy ví dụ đối chiếu](case_studies_b0_vs_low_agreement.md) và [kiểm chứng 5 trang CER cao nhất](top5_cer/README.md). Điểm dùng cột lỗi của các lượt chấm trong [thư mục ablation](../../../04-experiments/evidence/ablation/README.md). Mẫu gốc 120 vị trí nằm trong [gói bàn giao OCR](../../../07-handoffs/CV07_submission_OCR%20%281%29.zip) tại `submission/doi_chieu/kiem_tay_tat_ca.csv`.
