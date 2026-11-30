# Đối chiếu trước khi nộp báo cáo

## Chạy lại notebook chấm

Đã chạy các cell chấm OCR và dịch của [4_danh_gia.ipynb, bản bổ sung 18/11](../00-guides/midterm%20instruction/gui_bo_sung_18_11/4_danh_gia.ipynb) trên 1.231 bản ghi vote đã chọn, bộ golden và hai thư mục TXT cuối. Các tệp TXT dịch có cùng 161 ID Đan Khê. Notebook hiển thị chrF++ đến một chữ số thập phân. Báo cáo dùng hai chữ số.

| Đầu vào dịch | Notebook hiển thị chrF++ | chrF++ toàn tập | chrF++ trung bình theo trang | Tỷ lệ độ dài | Rò chữ Hán | Trang thiếu |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Tham chiếu | 46,2 | 46,22 | 46,30 | 1,3818 | 0% | 0/161 |
| Voting OCR | 46,1 | 46,12 | 46,20 | 1,3802 | 0% | 0/161 |

CER toàn tập khớp **57.761 lỗi / 471.807 ký tự tham chiếu = 12,2425%**. Notebook dùng OpenCC t2s và giới hạn lỗi từng trang ở độ dài tham chiếu. [Kết quả đóng gói](danh_gia_161_trang.json)

## Rà lời dẫn và thuật ngữ

Quét cả chín tệp TXT cuối bằng cụm chỉ dẫn dịch và lời dẫn tiếng Việt. [CSV](prompt_echo_audit.csv) ghi số dòng bắt đầu từ 1 và cụm khớp. Có **110 dòng bị gắn cờ**. Số đếm tính theo dòng khớp các cụm đã chọn.

| Sách | Dòng bị gắn cờ |
| --- | ---: |
| [Bổ di chân truyền y học nguyên lưu - quyển 7](dich/B%E1%BB%95_di_ch%C3%A2n_truy%E1%BB%81n_y_h%E1%BB%8Dc_nguy%C3%AAn_l%C6%B0u_-_quy%E1%BB%83n_7.txt) | 15 |
| [Gia giảm thập tam phương](dich/Gia_gi%E1%BA%A3m_th%E1%BA%ADp_tam_ph%C6%B0%C6%A1ng.txt) | 15 |
| [Hoạt thế lương phương](dich/Ho%E1%BA%A1t_th%E1%BA%BF_l%C6%B0%C6%A1ng_ph%C6%B0%C6%A1ng.txt) | 8 |
| [Kinh trị phụ nhân tiểu nhi chư chứng tổng lược](dich/Kinh_tr%E1%BB%8B_ph%E1%BB%A5_nh%C3%A2n_ti%E1%BB%83u_nhi_ch%C6%B0_ch%E1%BB%A9ng_t%E1%BB%95ng_l%C6%B0%E1%BB%A3c.txt) | 12 |
| [Thiên kim bảo yếu](dich/Thi%C3%AAn_kim_b%E1%BA%A3o_y%E1%BA%BFu.txt) | 2 |
| [Tân san phổ tế lương phương](dich/T%C3%A2n_san_ph%E1%BB%95_t%E1%BA%BF_l%C6%B0%C6%A1ng_ph%C6%B0%C6%A1ng.txt) | 5 |
| [Tĩnh Vân Trai tập nghiệm phương](dich/T%C4%A9nh_V%C3%A2n_Trai_t%E1%BA%ADp_nghi%E1%BB%87m_ph%C6%B0%C6%A1ng.txt) | 6 |
| [Y học thuyết nghi](dich/Y_h%E1%BB%8Dc_thuy%E1%BA%BFt_nghi.txt) | 26 |
| [Đậu trúng tạp chứng](dich/%C4%90%E1%BA%ADu_tr%C3%BAng_t%E1%BA%A1p_ch%E1%BB%A9ng.txt) | 21 |

Các cụm phát hiện gồm chỉ thị chỉ cung cấp bản dịch tiếng Việt, chỉ thị đánh dấu chữ không rõ và lời dẫn giới thiệu bản dịch. Bảng sau nối thuật ngữ trong chữ Hán đầu vào với trang dịch tương ứng.

| Trang | Chữ Hán | Cụm trong bản dịch |
| --- | --- | --- |
| [Đan_Khê_tâm_pháp__p20](test_dich/%C4%90an_Kh%C3%AA_t%C3%A2m_ph%C3%A1p__p20.txt) | 川芎 | Xuyên khung |
| [Đan_Khê_tâm_pháp__p21](test_dich/%C4%90an_Kh%C3%AA_t%C3%A2m_ph%C3%A1p__p21.txt) | 潤腸丸 | Nhuận tràng hoàn |

## Quyền xem notebook Kaggle

Kiểm tra trạng thái ngày 30/11/2026 bằng tài khoản Kaggle của phiên làm việc. Bảy notebook trong danh mục báo cáo trả về COMPLETE. Ba notebook sau trả về lỗi quyền truy cập.

- [Voting của Chương](https://www.kaggle.com/code/chubeecode/cv07-low-agreement-voting)
- [Dịch lượt chính của Chương](https://www.kaggle.com/code/chubeecode/cv07-low-agreement-hymt-chuong)
- [Dịch lượt nối của Chương](https://www.kaggle.com/code/nguyenthaoo/cv07-low-agreement-hymt-chuong-resume)

GitHub có [minh chứng của Chương](../02-ocr/chuong_ocr_logs/README.md) và [gói đầu ra dùng chấm](README.md). Chủ notebook cần chia sẻ cho giảng viên và kiểm tra bằng tài khoản chấm bài.
