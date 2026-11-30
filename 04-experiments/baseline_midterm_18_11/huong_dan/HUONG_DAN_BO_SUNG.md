# Bổ sung hướng dẫn nộp bài giữa kỳ

Thầy bổ sung yêu cầu về bước OCR. Phần nào không nhắc tới ở đây thì giữ nguyên như hướng dẫn nộp bài đã gửi.

## 1. Tài liệu gửi thêm đợt này

| File | Dùng để |
|---|---|
| `1_ocr_clc.ipynb` | OCR bằng API CLC của Lab, mới |
| `1_voting_ocr.ipynb` | Voting kết quả OCR của nhiều model, mới |
| `3_tao_input_test_chuoi.ipynb` | Bản mới, đọc được kết quả voting. Thay bản cũ |
| `4_danh_gia.ipynb` | Bản mới, đọc được kết quả voting và đo riêng từng model. Thay bản cũ |
| `vi_du_nop_bai/Nguyen_Van_A/` | Bài nộp mẫu, có thêm `kiem_tay.csv`. Thay bản cũ |

Ba notebook `1_ocr_hunyuan`, `1_ocr_paddle`, `2_dich_han_viet` và file golden đã gửi giữ nguyên, không đổi.

## 2. OCR bằng nhiều model và voting

**Yêu cầu bắt buộc của thầy.** Bài chưa đúng yêu cầu này sẽ phải làm lại.

1. **API CLC của Lab là bắt buộc** với mọi sách của nhóm.
2. Mọi sách đều OCR bằng **ít nhất ba model khác nhau, trong đó có API CLC**, rồi voting để ra kết quả cuối. Cùng một
   model chạy hai lần với tham số khác nhau, ví dụ đổi DPI, chỉ tính là một model.
3. Mỗi model phải chạy **đủ mọi trang** của sách. Trang nào model chạy ra kết quả hỏng thì notebook voting tự bỏ, nhưng
   không được bỏ qua không chạy.

**Các bước.**

1. Chạy `1_ocr_paddle`, `1_ocr_hunyuan` và `1_ocr_clc` cho mọi sách, mỗi notebook một Output. Nhóm được thay Paddle hoặc
   Hunyuan bằng model khác, riêng `1_ocr_clc` thì không được thay. Nhóm nào đã chạy xong Paddle và Hunyuan thì chỉ cần
   chạy thêm `1_ocr_clc`.
2. Mở `1_voting_ocr.ipynb`, *Add Input* Output của cả ba notebook trên và dataset `golden_<tên nhóm trưởng>`. *Run All*
   rồi *Save Version*. Notebook in ra CER của từng model và của bản voting, đồng thời tạo file `kiem_tay.csv`.
3. **Kiểm tay.** File `kiem_tay.csv` gồm 30 chỗ bản voting khác chữ tham chiếu. Mở ảnh trang, tìm đoạn đó rồi điền cột
   `ben_dung` bằng một trong bốn giá trị `vote`, `tham_chieu`, `ca_hai_sai`, `khong_ro`. Chữ tham chiếu do HunyuanOCR
   đọc nên CER thiên vị HunyuanOCR, kiểm tay là cách để biết CER phản ánh lỗi thật hay không.
4. Output của notebook voting là **kết quả OCR cuối** của nhóm. Dùng Output này ở mọi bước sau: dịch, tạo
   `test_chuoi_zh`, tự đo bằng `4_danh_gia`, và khi nộp bài.

**Dùng API CLC.** Lab đã cấp tài khoản cho nhóm trưởng tại `kimhannom.fit.hcmus.edu.vn`. Tên đăng nhập là email của
nhóm trưởng trong danh sách đăng ký nhóm, mật khẩu GV gửi riêng. Cách đưa tài khoản vào Kaggle ghi ở đầu notebook.
Sách in dọc mất khoảng 10 giây một trang. Sách in ngang chữ nhỏ được notebook cắt thành từng ô rồi mới gửi nên chậm
hơn, khoảng 15 đến 30 giây một trang, mỗi ngày chạy được khoảng 600 trang. Không chạy nhiều phiên cùng lúc trên một tài
khoản. Bị dừng giữa chừng thì phần đã xong vẫn được giữ, chạy tiếp được. Nhóm nên chạy sớm, gặp lỗi đăng nhập hay hết
lượt thì báo GV ngay.

**Voting làm thế nào.** Ở từng trang, notebook chọn bản giống các bản còn lại nhất làm bản trục, rồi bỏ phiếu theo từng
chữ Hán: chữ nào được nhiều model nhất thì giữ, hoà thì giữ chữ của bản trục. Cột `đồng ý` là tỉ lệ chữ mà mọi model
đọc giống nhau, sách hay trang nào có tỉ lệ này thấp thì nên xem kỹ. Voting so theo thứ tự chữ, nên trang có chữ chú
thích nhỏ xen trong chính văn, hay trang hình vẽ chỉ một model đọc được, dễ bị ghép nhầm hoặc mất chữ. Đây là chỗ đáng
nhận xét, và cải tiến cách voting cũng được tính là một lần thử nghiệm.

## 3. Thay đổi ở các mục của hướng dẫn cũ

**Mục 2, bài nộp.** `txt/` và `ocr_raw/` lấy từ Output của **notebook voting**, không lấy từ notebook OCR. Nộp thêm
file `kiem_tay.csv` đã điền. Cuốn chấm dịch không bắt buộc nộp trong `dich/` vì đã có trong `test_chuoi/`.

**Mục 3, dịch cuốn chấm dịch.** Khi tạo `test_chuoi_zh`, *Add Input* Output của notebook voting thay cho Output notebook
OCR. Khi dịch cả sách, chỉ *Add Input* Output của notebook voting.

**Mục 4, báo cáo.**

* Phần 1 nêu thêm cách voting.
* Phần 2 đổi thành **Kết quả OCR và voting**, là phần thầy chú trọng nhất, gồm sáu ý:
  1. Bảng CER của từng sách và CER tổng của kết quả cuối, lấy từ `4_danh_gia.ipynb`.
  2. Bảng CER của từng model và của bản voting, kèm cột `đồng ý`, lấy từ `1_voting_ocr.ipynb`. Voting có tốt hơn từng
     model không, ở sách nào thì có, sách nào thì không, vì sao.
  3. Kết quả kiểm tay 30 chỗ: bao nhiêu chỗ bản voting đúng, bao nhiêu chỗ chữ tham chiếu đúng, bao nhiêu chỗ cả hai sai.
     Dựa vào đó nhận xét lại bảng CER ở ý 2.
  4. Điểm mạnh và điểm yếu của từng model, mỗi kiểu lỗi một ví dụ. Chỉ ra ít nhất một chỗ voting sửa được lỗi của một
     model và một chỗ voting chọn sai, giải thích vì sao.
  5. Sách nào khó hơn và vì sao.
  6. Các loại lỗi hay gặp của kết quả cuối, mỗi loại kèm một ví dụ.
* Phần 4, mốc ban đầu là chạy các notebook OCR, notebook voting và notebook dịch với cấu hình mặc định. Trong hai lần
  thử phải có **ít nhất một lần ở bước OCR hoặc voting**, ví dụ đổi DPI, thay hoặc thêm một model, đổi thứ tự ưu tiên
  `UU_TIEN`, sửa cách voting.

**Mục 5, tự đo.** *Add Input* Output của notebook voting thay cho Output notebook OCR. Mặc định notebook đo kết quả sau
voting; muốn đo riêng một model thì ghi tên model vào biến `ENGINE`, ví dụ `ENGINE = "clc"`.

**Mục 6, cách tính điểm.**

* **A.** Thêm điều kiện: có `kiem_tay.csv` đã điền, và OCR đúng yêu cầu ở mục 2 của bản bổ sung này. **Bài chưa đúng
  yêu cầu OCR thì phải làm lại.**
* **B.** Vẫn 10 ý, mỗi ý 0,5 điểm, nhưng sáu ý đầu là về OCR và voting:

| Ý | Nội dung |
|---|---|
| 1 | Quy trình rõ ràng, mỗi lựa chọn đều có nêu lý do, kể cả cách voting |
| 2 | Bảng CER từng sách khớp với `4_danh_gia.ipynb`, bảng CER từng model và bản voting khớp với `1_voting_ocr.ipynb` |
| 3 | Nhận xét được voting có lợi ở sách nào, không có lợi ở sách nào, và vì sao |
| 4 | Kiểm tay đủ 30 chỗ bằng ảnh trang, có thống kê và dùng kết quả đó để nhận xét lại CER |
| 5 | Điểm mạnh, điểm yếu của từng model, có ví dụ voting sửa đúng và voting chọn sai |
| 6 | Giải thích được vì sao sách này khó hơn sách kia, phân loại lỗi OCR có ví dụ, và câu hỏi 1 về trang tệ nhất |
| 7 | Nhận xét bản dịch khi đặt cạnh bản tham chiếu và nhận xét thuật ngữ, có ví dụ |
| 8 | Câu hỏi 2: rò chữ Hán và cách xử lý |
| 9 | Câu hỏi 3: so `test_dich` với `test_chuoi`, có ví dụ cụ thể |
| 10 | Câu hỏi 4 và phần rút ra của từng thành viên có nội dung thật, không chung chung |

* **C.** Thêm điều kiện: phải có ít nhất một lần thử ở bước OCR hoặc voting. Nếu cả hai lần đều ở bước dịch thì chỉ tính
  một lần.
