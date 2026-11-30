# Chặn trang có lượt Hunyuan bị cụt

Luật *low-agreement* gióng lại quanh Hunyuan khi độ đồng ý của B0 dưới 55% và B0 đã chọn CLC hoặc
Paddle. Trên trang mà chính lượt Hunyuan bị cụt, vote mới mất hẳn một khối cột — đúng bảy trang xấu
đi so với B0 tái lập đều thuộc dạng này.

[tinh_pivot_truncation.py](tinh_pivot_truncation.py) tính cho cả 88 trang đổi văn bản và có điểm tỷ lệ

    hunyuan_over_pivot = số ký tự Hunyuan / số ký tự bản trục của B0

từ shard trong [05-results/ocr_raw](../../../05-results/ocr_raw/README.md), dùng lại
`page_lines` của [ocr_worker.py](../../../02-ocr/ocr_phase_result/ocr_worker.py) nên cách tách dòng
giống notebook. Số lỗi lấy từ [B0 tái lập](../ablation/baseline-all/pages.csv) và các lượt
low-agreement trên [dev](../ablation/low-agreement-dev/pages.csv) và
[test](../ablation/low-agreement-test/pages.csv).

## Kết quả

Tín hiệu tách sạch: tỷ lệ lớn nhất trong bảy trang xấu đi là **0,4726**, còn tỷ lệ nhỏ nhất trong
79 trang tốt lên là **0,7541**. Không có trang nào ở giữa.

| Ngưỡng | Trang bị chặn | Trong đó tốt lên | Lỗi bỏ được | CER toàn tập |
| ---: | ---: | ---: | ---: | ---: |
| 0,50 – 0,75 | 8 | 0 | 1.112 | **12,0068%** |
| 0,80 | 9 | 1 | 1.093 | 12,0108% |
| 0,90 | 12 | 4 | 893 | 12,0532% |

Mọi ngưỡng trong khoảng 0,50 – 0,75 chặn đúng tám trang: bảy trang xấu đi cộng *Thiên kim* trang 2
(hoà, 8 lỗi ở cả hai lượt). Không trang nào tốt lên bị chặn. CER toàn tập giảm từ 12,2425% xuống
**12,0068%**, thêm 0,2357 điểm so với luật đã chốt, trong khi B0 tái lập là 12,9502%.

Số đo theo trang nằm ở [pivot_truncation.csv](pivot_truncation.csv), sắp theo tỷ lệ tăng dần.
Chưa chạy lại toàn bộ pipeline với luật có chặn — đây là ước lượng trên văn bản đã lưu, nên số
cuối cùng chỉ đúng khi mọi trang khác giữ nguyên.
