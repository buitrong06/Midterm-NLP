# Baseline giữa kỳ NLP

Bộ chạy mẫu cho nhóm **Bùi Nguyễn Đức Trọng**, theo hướng dẫn gốc và bản bổ sung 18/11. Bắt đầu từ trang này. Hai tài liệu của giảng viên nằm trong `huong_dan/`.

## 1. Chuẩn bị trên Kaggle

- Tạo hai Kaggle Dataset riêng từ `datasets/pdf_sach_nhom.zip` và `datasets/golden_Bùi Nguyễn Đức Trọng.zip`. Bộ PDF có **10 sách, 1.233 trang**. Cuốn chấm dịch là **Đan Khê tâm pháp**, có **161 trang chấm dịch** trong golden.
- Import các file trong `notebooks/` qua **File → Import Notebook**. Bật Internet để notebook cài thư viện, tải model hoặc gọi CLC. Hunyuan, Paddle và dịch dùng **GPU T4 x2** theo notebook mẫu. CLC, voting, tạo input chuỗi và đánh giá chạy CPU.
- Trong notebook CLC, bật hai Kaggle Secrets `CLC_USER` và `CLC_PASS` bằng tài khoản giảng viên cấp cho nhóm trưởng. Nếu cần chạy tiếp, gắn Output của phiên CLC trước cùng dataset PDF. Chạy tuần tự trên một tài khoản.

## 2. Chạy baseline với cấu hình mặc định

| Bước | Notebook | Add Input | Kết quả cần giữ |
| --- | --- | --- | --- |
| 1 | `1_ocr_hunyuan.ipynb`, `1_ocr_paddle.ipynb`, `1_ocr_clc.ipynb` | Dataset PDF, mỗi notebook một lần chạy riêng | Output từng model có `ocr_raw/`. Cả ba model chạy đủ mọi trang của cả 10 sách. Giữ `PAGES = ""` ở Hunyuan và Paddle. |
| 2 | `1_voting_ocr.ipynb` | Ba Output OCR và dataset golden | `txt/`, `ocr_raw/`, `ocr_worker.py`, `kiem_tay.csv`, bảng CER từng model và voting, cột `đồng ý` trong log. |
| 3 | `3_tao_input_test_chuoi.ipynb` | Dataset golden và Output đầy đủ từ bước 2 | `test_chuoi_zh/`. |
| 4a | `2_dich_han_viet.ipynb` | Chỉ dataset golden | Output `dich/`, khi nộp đổi tên thành `test_dich/`. |
| 4b | `2_dich_han_viet.ipynb` | Chỉ Output bước 3 | Output `dich/`, khi nộp đổi tên thành `test_chuoi/`. |
| 4c | `2_dich_han_viet.ipynb` | Chỉ Output bước 2 | Output `dich/` chứa bản dịch cả sách. Có thể bỏ cuốn chấm dịch khỏi `dich/` khi nộp. |
| 5 | `4_danh_gia.ipynb` | Golden, Output voting và hai Output dịch theo trang từ 4a–4b | CER từng sách và tổng, chrF++, tỉ lệ rò chữ Hán, tỉ lệ độ dài, `cer_trang.csv` và `dich_trang.csv`. |

Chọn **Run All → Save Version** để các bước sau gắn được Output. Nếu phải chia OCR qua nhiều phiên, đưa đủ shard của mỗi model vào voting. Bước 2 tạo `ocr_worker.py` cùng cấp với `ocr_raw/`. Gắn Output đầy đủ của bước này cho bước 3 và 5 để hai notebook tìm được file đọc OCR.

Tạo ba bản chạy riêng cho bước dịch, giữ cùng model, prompt, chunking và tham số. Notebook quét mọi file `.txt` trong Input. Giữ nguyên tên file `<id>.txt` khi đổi tên hai thư mục test. File dưới 50 chữ Hán bị notebook dịch bỏ qua, trang thiếu bản dịch được tính chrF++ theo trang bằng 0. Nếu notebook đánh giá nhận nhầm hai Output cùng tên `dich/`, điền đường dẫn rõ ràng vào `BAI_TEST_DICH` và `BAI_TEST_CHUOI`.

## 3. Kiểm tay và làm hai thử nghiệm

- Mở PDF gốc tại trang ghi trong `id` của `kiem_tay.csv` và tìm đoạn theo `ngu_canh`. Kiểm đủ 30 vị trí, điền `ben_dung` bằng `vote`, `tham_chieu`, `ca_hai_sai` hoặc `khong_ro`. Thêm `ghi_chu` khi cần ghi lại bằng chứng. Thống kê kết quả rồi dùng để nhận xét CER. Golden chữ Hán do HunyuanOCR tạo nên có thể có lỗi và có lợi cho Hunyuan khi so CER.
- Dùng baseline mặc định ở trên làm đối chứng. Có thể đo trên cả cuốn chấm dịch hoặc chọn trước **10–20 trang của Đan Khê tâm pháp** có tham chiếu, lưu danh sách `id` và giữ đúng tập trang qua các lần đo.
- Hai thay đổi đơn giản để thử là **đổi thứ tự `UU_TIEN`** trong một bản chạy voting riêng, rồi **đổi `CHUNK_CHARS`** trong một bản chạy dịch `test_dich` riêng. Mỗi lần so với baseline và chỉ đổi một yếu tố. Có thể chạy voting lại trên ba Output OCR đã lưu. Nếu thử dịch trên tập con, chỉ đưa các file `test_dich_zh/<id>.txt` của tập đã chọn vào notebook dịch.
- Ghi CER và chrF++ của `test_dich` ở baseline. Với lần thử voting, đối chiếu CER trên cùng tập trang. Với lần thử dịch, đối chiếu chrF++ của `test_dich`. Dùng hai CSV theo trang khi đo tập con. Ghi rõ số đo trước/sau, vì sao kết quả đổi hoặc giữ nguyên, và quyết định giữ hay bỏ thay đổi. Nếu chọn cấu hình dịch mới cho bài nộp, dùng cấu hình đó cho cả ba lần dịch.

## 4. Viết báo cáo và đóng gói

Ghi đủ sáu phần trong `bao_cao.pdf`:

1. **Quy trình và lý do lựa chọn.** Ghi model, tham số, cách voting, thời gian từng sách và bằng chứng giải thích các lựa chọn.
2. **OCR và voting.** Ghi CER từng sách và tổng từ notebook đánh giá. Thêm bảng CER từng model và voting, kèm tỉ lệ `đồng ý` từ notebook voting. Nêu sách nào được lợi, thống kê kiểm tay, điểm mạnh/yếu từng model, ví dụ voting sửa đúng và chọn sai, độ khó từng sách và các lỗi OCR thường gặp. Bảng so model của voting dùng các trang mà mọi model đều có kết quả hợp lệ.
3. **Dịch.** Ghi ba chỉ số cho `test_dich` và `test_chuoi`. Đối chiếu với bản tham chiếu, lấy ví dụ về dịch đúng, sai, sót hoặc thêm lời và nhận xét tính nhất quán thuật ngữ.
4. **Thử nghiệm.** Ghi baseline, hai thay đổi, đối chứng, số đo và kết luận.
5. **Bốn câu hỏi.** Trang OCR tệ nhất và nguyên nhân khi xem ảnh gốc. Rò chữ Hán và cách xử lý. Ví dụ lỗi OCR ảnh hưởng bản dịch. Thử nghiệm tiếp theo nếu có thêm một tuần GPU.
6. **Phân công.** Ghi phần việc và 3–5 câu rút kinh nghiệm của từng thành viên.

Nén thư mục sau thành `Bùi Nguyễn Đức Trọng.zip`:

```text
Bùi Nguyễn Đức Trọng/
├── txt/              # Output voting, giữ nguyên tên sách
├── ocr_raw/          # Output voting, giữ các shard gốc
├── dich/             # Bản dịch các sách, cuốn chấm dịch được phép bỏ
├── test_dich/        # Bản dịch theo trang từ chữ Hán tham chiếu
├── test_chuoi/       # Bản dịch theo trang từ OCR voting
├── kiem_tay.csv      # Đã mở ảnh kiểm và điền ben_dung
├── bao_cao.pdf
└── notebooks.txt    # Link các notebook Kaggle đã chạy, GV có quyền xem
```

Kiểm tra lần cuối bằng `4_danh_gia.ipynb`. Nếu chạy trên bản giải nén ở máy, dùng một bản kiểm tra có `ocr_worker.py` từ Output voting đặt cùng cấp với `ocr_raw/` để notebook đọc được shard.

## Tài liệu đi kèm

- `huong_dan/HUONG_DAN_BO_SUNG.md` cập nhật yêu cầu OCR, voting, kiểm tay và chấm điểm.
- `huong_dan/HUONG_DAN_NOP_BAI.md` chứa quy định gốc về dịch, báo cáo và nộp bài. Dùng bản bổ sung cho các mục được cập nhật.
