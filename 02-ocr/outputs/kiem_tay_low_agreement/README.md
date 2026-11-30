# Kiểm tay voting low-agreement

[CSV nộp bài](kiem_tay.csv) gồm 30 vị trí và giống hệt [CSV kết quả](../../../05-results/kiem_tay.csv). [CSV theo dõi nguồn](kiem_tay_with_meta.csv) ghi người phụ trách, nguồn nhãn và trạng thái văn bản của từng trang so với B0 tái lập.

- 24 vị trí dùng lại nhãn kiểm tay trước đó, sáu vị trí mỗi thành viên. Văn bản vote của cả 24 trang giữ nguyên so với B0 tái lập.
- 6 vị trí được kiểm thêm trên [ảnh scan](anh_scan/README.md). So với B0 tái lập, 5 trang đổi văn bản và trang Y học thuyết nghi 58 giữ nguyên.
- Tổng cộng 8 vị trí vote đúng, 7 tham chiếu đúng, 12 cả hai sai và 3 chưa rõ. Các tỷ lệ mô tả mẫu bất đồng đã chọn.

## Đối chiếu với B0 tái lập

| Mốc so sánh | Trang đổi văn bản | Có CER | Cải thiện | Hòa | Xấu đi |
| --- | ---: | ---: | ---: | ---: | ---: |
| B0 tái lập | 101 | 88 | 79 | 2 | 7 |

Xem [101 trang thay đổi](doi_chieu_voting_theo_moc.csv), [bảy ví dụ đối chiếu](case_studies_b0_vs_low_agreement.md) và [kiểm chứng 5 trang CER cao nhất](top5_cer/README.md). Điểm lấy từ [B0 tái lập](../../../04-experiments/evidence/ablation/baseline-all/pages.csv) và các lượt low-agreement trên [dev](../../../04-experiments/evidence/ablation/low-agreement-dev/pages.csv) và [test](../../../04-experiments/evidence/ablation/low-agreement-test/pages.csv).
