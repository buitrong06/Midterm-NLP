# Báo cáo đồ án giữa kỳ NLP — Nhóm CV07

**Đề tài:** Xây dựng ngữ liệu song song Hán–Việt từ sách y học cổ truyền Việt Nam  
**Lớp:** 24A01  
**Thành viên:** Bùi Nguyễn Đức Trọng, Nguyễn Chánh Chương, Phạm Hữu Nam, Huỳnh Chí Tôn  
**Cập nhật:** 30/11/2026

> Các mục **[CHỜ BỔ SUNG]** ghi rõ số liệu hoặc minh chứng còn thiếu. Kết quả thử nghiệm dịch trên 20 trang và kết quả dịch toàn cuốn được trình bày theo phạm vi tương ứng.

## 1. Quy trình và lý do lựa chọn

Nhóm xử lý 10 cuốn với 1.233 trang PDF. Ba nguồn OCR là **HunyuanOCR**, **PaddleOCR‑VL** và **API CLC**. Nhóm giữ shard gốc theo model và theo trang để có thể thay quy tắc voting trên cùng đầu vào. Ba sách của Trọng đã được xử lý trong các lượt Hunyuan khoảng **1 giờ 45 phút**, Paddle **2 giờ 18 phút**, CLC **1 giờ 3 phút**. Lượt voting ba sách mất dưới một phút. [Log OCR của ba sách](../02-ocr/ocr_task/artifacts/sources) · [Log voting](../02-ocr/ocr_phase_result/voting.log)

- **Voting mặc định B0.** Loại đầu ra rỗng, chạm trần sinh hoặc có tỷ lệ lặp trên 0,30. Khi còn đủ ba nguồn, chuẩn hóa ký tự rồi lấy chuỗi có tổng khoảng cách chỉnh sửa nhỏ nhất làm trục. Căn hai chuỗi còn lại vào trục để bỏ phiếu, giữ chữ của trục ở vị trí hòa. Thứ tự ưu tiên `Hunyuan → CLC → Paddle` dùng khi hòa ở bước chọn trục hoặc chỉ có hai nguồn hợp lệ. Nếu chỉ còn một nguồn, giữ kết quả đó.
- **Voting được chọn `low-agreement`.** Tính trục và độ đồng ý của B0 trước. Với đúng ba nguồn hợp lệ, độ đồng ý dưới **55%** và trục gốc là CLC hoặc Paddle, căn lại theo Hunyuan rồi để **cả ba model bỏ phiếu lại**. Chọn quy tắc này vì có CER thấp nhất trên dev và mức giảm lặp lại trên tập test. Phần 4 trình bày các trang xấu đi và giới hạn của phép đo. [Mã và kết quả đối chứng](../07-handoffs/CV07_submission_OCR%20%281%29.zip) · [Output voting đã chọn](../07-handoffs/low_agreement_final.zip)
- **Dịch HY‑MT v2.** Dùng `tencent/HY-MT1.5-7B`, checkpoint `397085d46158ad0b437ffd74228499e8c2a35c76`, FP16 trên T4 ×2, `BATCH = 4`, chia đoạn khoảng 300 ký tự, `temperature = 0,7`, `top_p = 0,6`, `top_k = 20`, seed 42. Prompt và bảng thuật ngữ yêu cầu giữ tên riêng, số lượng và đơn vị gốc. Bộ lọc đánh dấu đoạn rỗng, cụt, quá ngắn, rò chữ Hán hoặc có lời dẫn. Đoạn lỗi được thử lại với prompt sửa lỗi. Chọn HY‑MT v2 theo đối chiếu 20 trang ở mục 3. Cấu hình batch 4 đã chạy đủ hai lượt 20 trang mà không phải hạ batch vì thiếu VRAM. [Notebook và hướng dẫn chạy cuối](../07-handoffs/final-run.zip)
- **Hai lượt chấm dịch.** `test_dich` nhận chữ Hán tham chiếu. `test_chuoi` nhận chữ Hán từ voting cho cùng 161 trang Đan Khê. Dùng cùng cấu hình dịch và cùng bản tham chiếu Việt để chấm. Khi đối chiếu bản `low-agreement` với bản bàn giao cũ, Đan Khê chỉ khác ở trang 1. Cả 161 trang dùng cho `test_chuoi` có cùng nội dung chữ Hán trong hai bản voting. [Voting cuối](../07-handoffs/low_agreement_final.zip) · [Input 161 trang từ voting](../03-translation/translate_task/prepare_low_agreement/output/low_agreement_test_chuoi_input.zip)

**Quyền xem notebook (cập nhật 30/11/2026).** Theo xác nhận mới nhất của nhóm, Chương đã bật công khai cả ba notebook: [voting](https://www.kaggle.com/code/chubeecode/cv07-low-agreement-voting), [dịch lượt chính](https://www.kaggle.com/code/chubeecode/cv07-low-agreement-hymt-chuong) và [dịch lượt nối](https://www.kaggle.com/code/nguyenthaoo/cv07-low-agreement-hymt-chuong-resume). Ba lỗi quyền truy cập trong lần kiểm trước là trạng thái lịch sử, không phải trạng thái hiện tại. [Biên bản và lịch sử kiểm tra](../05-results/report_checks.md) lưu diễn biến này; cập nhật ở đây dựa trên xác nhận của nhóm, không phải một lần kiểm tra HTTP mới.

**[CHỜ BỔ SUNG]** Điền thời gian theo từng sách và trạng thái của các lượt OCR, dịch do các thành viên khác phụ trách.

## 2. Kết quả OCR và voting

### 2.1. Độ phủ và CER theo sách

Bản `low-agreement` có **1.231/1.233 trang có bản ghi và có văn bản**. Gia giảm thiếu bản voting ở trang 113 và 114 do không còn đầu ra hợp lệ sau khi lọc. Trang 113 có tham chiếu rỗng sau khi chuẩn hóa. Trang 114 có 28 ký tự tham chiếu và chịu đủ 28 lỗi. Để tính CER, thực hiện NFKC, đổi phồn thể sang giản thể, loại dấu câu, ký hiệu và khoảng trắng. CER toàn tập lấy tổng số lỗi chia cho tổng số ký tự tham chiếu. Số lỗi mỗi trang được giới hạn ở độ dài tham chiếu. Bỏ các trang có tham chiếu rỗng sau chuẩn hóa.

| Sách | Trang có vote / phân công | Trang tính CER | CER bản bàn giao cũ | CER low-agreement |
| --- | ---: | ---: | ---: | ---: |
| Bổ di chân truyền y học nguyên lưu, quyển 7 | 88/88 | 73 | 44,75% | **35,62%** |
| Gia giảm thập tam phương | 112/114 | 112 | 10,12% | 10,00% |
| Hoạt thế lương phương | 101/101 | 100 | 13,35% | 13,05% |
| Kinh trị phụ nhân tiểu nhi chư chứng tổng lược | 85/85 | 84 | 29,82% | 29,14% |
| Thiên kim bảo yếu | 211/211 | 211 | 1,06% | 1,48% |
| Tân san phổ tế lương phương | 124/124 | 124 | 7,47% | 8,33% |
| Tĩnh Vân Trai tập nghiệm phương | 123/123 | 123 | 21,39% | 21,15% |
| Y học thuyết nghi | 139/139 | 138 | 7,13% | 6,88% |
| Đan Khê tâm pháp | 163/163 | 162 | 0,29% | **0,29%** |
| Đậu trúng tạp chứng | 85/85 | 84 | 22,45% | 22,91% |
| **Toàn tập** | **1.231/1.233** | **1.211** | **12,9521%** | **12,2425%** |

Nhóm tái lập `low-agreement` trên cùng shard và golden, thu được **57.761 lỗi trên 471.807 ký tự** và đối chiếu khớp cả 1.231 bản ghi trong gói vote mới. So với B0 tái lập (**12,9502%**), CER toàn tập giảm **0,7077 điểm phần trăm**. So với bản bàn giao cũ, giảm **0,7096 điểm phần trăm**. Ba sách Thiên kim, Tân san và Đậu trúng có CER cao hơn bản bàn giao cũ. [Gói shard và mã tái lập](../07-handoffs/CV07_submission_OCR%20%281%29.zip) · [Gói vote cuối](../07-handoffs/low_agreement_final.zip)

### 2.2. So model trên cùng tập trang

Trong B0, bảng đối chiếu trên **1.194 trang có đủ ba nguồn hợp lệ và có tham chiếu** cho CER **11,60% Hunyuan**, **18,86% Paddle**, **24,50% CLC**, **12,79% voting**. Tỷ lệ đồng ý trung bình theo trang của B0 là **73,86%**. Trên tập chung, Hunyuan có CER thấp nhất trong ba model riêng lẻ. Hai nguồn còn lại vẫn có thể bổ sung ký tự đúng mà Hunyuan đọc sai. Chữ Hán tham chiếu được tạo bằng HunyuanOCR, nên các vị trí bất đồng cần kiểm chứng với ảnh gốc. [Bảng `doi_chieu/baseline/common.csv` trong gói CV07](../07-handoffs/CV07_submission_OCR%20%281%29.zip)

| Sách | Trang chung | Hunyuan | Paddle | CLC | Vote low-agreement | Đồng ý cuối |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Bổ di | 70 | 33,63% | 49,44% | 88,11% | 34,41% | 25,72% |
| Gia giảm | 111 | 9,34% | 18,82% | 18,33% | 9,94% | 75,80% |
| Hoạt thế | 98 | 12,71% | 24,98% | 21,60% | 13,04% | 71,46% |
| Kinh trị | 83 | 28,15% | 47,28% | 50,18% | 29,14% | 44,03% |
| Thiên kim | 206 | 1,44% | 3,51% | 2,95% | 1,48% | 95,10% |
| Tân san | 123 | 7,29% | 13,35% | 17,31% | 8,33% | 81,25% |
| Tĩnh Vân Trai | 121 | 20,38% | 30,75% | 37,00% | 21,13% | 58,16% |
| Y học thuyết nghi | 137 | 6,47% | 10,38% | 17,07% | 6,88% | 82,70% |
| Đan Khê | 162 | 0,31% | 0,48% | 4,96% | 0,29% | 95,67% |
| Đậu trúng | 83 | 22,13% | 31,69% | 31,90% | 22,90% | 62,76% |
| **Toàn tập** | **1.194** | **11,60%** | **18,86%** | **24,50%** | **12,08%** | **74,27%** |

CER toàn tập của bảng trên dùng 470.395 ký tự tham chiếu. Cột đồng ý lấy trung bình trên các trang có kết quả vote trong mỗi sách. Trường hợp chỉ có một nguồn hợp lệ được tính đồng ý 100% theo quy ước của notebook. Đọc cột này cùng số trang có đủ nguồn để đánh giá mức đồng thuận giữa các model.

### 2.3. Kiểm ảnh và phân tích lỗi

Mẫu kiểm tay của **bản bàn giao trước khi đổi quy tắc** gồm 20 vị trí Bổ di và 10 vị trí Gia giảm. Kết quả là **9 voting đúng, 9 tham chiếu đúng, 11 cả hai sai, 1 không rõ**. Mẫu lấy từ các vị trí bất đồng, vì vậy số đếm chỉ mô tả mẫu đó. [CSV kiểm tay bản bàn giao](../02-ocr/ocr_phase_result/kiem_tay.csv)

| Ví dụ đã kiểm ảnh trên bản bàn giao | Nhận xét |
| --- | --- |
| **Bổ di, trang 65** · Ảnh ghi `再煎一劑服之`. Voting giữ `劑`, Hunyuan đọc `覓`, tham chiếu ghi `剉`. | CLC và Paddle đọc đúng `劑`, giúp voting sửa lỗi của Hunyuan dù đáp án tham chiếu vẫn tính khác. |
| **Bổ di, trang 17** · Ảnh ghi `血虚宜用川芎`. Voting giữ `慶`, ba nguồn cho `虔`, `慶` và `清`. | Không nguồn nào đề xuất chữ đúng `虚`, nên bỏ phiếu vẫn giữ lỗi. |
| **Gia giảm, trang 50** · Ảnh có chú thích nhỏ `炒` sau `薏苡仁`. Hunyuan giữ chữ này, Paddle và CLC bỏ sót. | Hai nguồn cùng bỏ một chú thích nhỏ có thể làm mất thông tin khi bỏ phiếu. |
| **Gia giảm, trang 70** · Ảnh có `浸` trong `乾又浸三日`. Hunyuan và Paddle giữ chữ, CLC bỏ sót. | Paddle hỗ trợ Hunyuan để giữ chữ ở vị trí này. |
| **Gia giảm, trang 84** · Ghi chú kiểm ảnh đọc `望轔羅妬` tại chỗ chuyển cột. | CLC cung cấp cách đọc khớp ghi chú trong ví dụ này. Voting, tham chiếu và hai model còn lại có sai khác. |

Bổ di có độ đồng ý B0 **25,06%**, thấp hơn nhiều so với Đan Khê (**95,69%**). Mẫu Bổ di trang 21 có cả lỗi nhận dạng mặt chữ và lỗi mất cụm ở cột kế bên, minh họa vì sao độ khó cao hơn. Gia giảm trang 76 có nhầm chữ `蜜` thành `密`. Hoạt thế trang 100 có kiểu lỗi sinh chữ Hán trên bìa gần như trống. [Ghi chú từng ảnh](../02-ocr/ocr_phase_result/kiem_tay.csv) · [Báo cáo trước, mục 2 và hình Hoạt thế trang 100](report_v0.1.pdf)

**[CHỜ BỔ SUNG]** Sinh mẫu kiểm tay từ output `low-agreement`, mở ảnh đối chiếu đủ 30 vị trí, điền `kiem_tay.csv` với `ben_dung` và `ghi_chu`. Cập nhật thống kê theo bốn nhãn, ảnh minh chứng và nhận xét riêng với bàn giao cuối.

## 3. Kết quả dịch

### 3.1. Đối chứng trên 20 trang Đan Khê

Hai pipeline được đo trên cùng 20 ID và cùng tham chiếu tiếng Việt nguyên trang. Hai lượt HY‑MT hoàn thành **74/74 đoạn** mỗi lượt. `test_dich` mất khoảng **31 phút 37 giây** và `test_chuoi` **30 phút 9 giây** trên Kaggle. Tỷ lệ độ dài là số âm tiết của bản dịch chia cho số âm tiết của tham chiếu.

| Nguồn chữ Hán | Pipeline | chrF++ toàn tập | chrF++ trung bình theo trang | Rò chữ Hán | Tỷ lệ độ dài |
| --- | --- | ---: | ---: | ---: | ---: |
| Tham chiếu · `test_dich` | Qwen2.5 | 16,49 | 17,99 | 36,23% | 0,338 |
| Tham chiếu · `test_dich` | HY‑MT v2 | **47,89** | **47,26** | **0%** | 1,316 |
| Voting · `test_chuoi` | Qwen2.5 | 19,51 | 20,61 | 30,48% | 0,369 |
| Voting · `test_chuoi` | HY‑MT v2 | **48,26** | **47,62** | **0%** | 1,308 |

Ở trang 151, `test_dich` của Qwen gần như chép lại chữ Hán và đạt chrF++ **0,00**. HY‑MT tạo bản dịch tiếng Việt và đạt **43,52** trên cùng trang. Kiểm tra từ khóa của HY‑MT vẫn bỏ sót một tên bài thuốc. Ở mẫu `潤腸丸`, đầu ra dùng cụm “Viên bổ ruột” thay tên “Nhuận tràng hoàn”. Ví dụ này cho thấy cần đối chiếu thuật ngữ bên cạnh các chỉ số tự động. [Điểm từng trang](../04-experiments/baseline_eval_dich/hymt_full_20/output/evaluate/dich_trang.csv) · [Kết quả kiểm tra từ khóa của HY‑MT](../03-translation/tasks/%C4%90an%20Kh%C3%AA%20t%C3%A2m%20ph%C3%A1p/dich_tool_chuong.zip)

### 3.2. Bản dịch toàn cuốn và lượt chấm cuối

Job đầu hoàn tất sau **4 giờ 13 phút**, đạt **441/465 đoạn**. Job chạy bổ sung dùng checkpoint để giữ 441 đoạn đã đạt, thử lại 24 đoạn và khôi phục thêm **3 đoạn** sau **47 phút**. Kết quả đã tải về có **444/465 đoạn đạt bộ lọc (95,5%)**. Hai file TXT trong ZIP khớp với các file đã giải nén, và số dấu `[chưa dịch]` khớp số đoạn còn thiếu của từng sách.

| Sách | Tổng đoạn | Đạt sau lượt đầu | Đạt sau lượt bổ sung | Còn thiếu |
| --- | ---: | ---: | ---: | ---: |
| Bổ di | 236 | 228 | 229 | 7 |
| Gia giảm | 229 | 213 | 215 | 14 |
| **Tổng** | **465** | **441** | **444** | **21** |

Trong 21 đoạn còn thiếu, 11 bị gắn cờ rò chữ Hán, 9 quá ngắn và 1 chưa đạt kiểm tra tiếng Việt. Hai TXT đã xuất không chứa chữ Hán trong dải ký tự kiểm tra, nhưng còn 21 dấu `[chưa dịch]`. Bổ di và Gia giảm không có tham chiếu dịch chính thức để tính chrF++ theo quy trình chấm của nhóm. [Lượt dịch đầu](https://www.kaggle.com/code/trongbui06/cv07-hymt-v2-low-agreement-books) · [Lượt bổ sung](https://www.kaggle.com/code/trongbui06/cv07-hymt-v2-low-agreement-books-resume) · [ZIP đã tải](../03-translation/translate_task/low_agreement_books_final/output/resume/dich.zip) · [Danh sách đoạn cần soát](../03-translation/translate_task/low_agreement_books_final/output/resume/translation_review.jsonl)

| Đầu ra chấm cuối | Số trang | chrF++ toàn tập | chrF++ trung bình trang | Rò chữ Hán | Tỷ lệ độ dài | Trang chưa đầy đủ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `test_dich` · Đan Khê | 161 | **46,13** | 46,17 | 0% | 1,3758 | 3 |
| `test_chuoi` · Đan Khê | 161 | **46,04** | 46,08 | 0% | 1,3761 | 2 |

Hai ZIP có đủ 161 ID và được chấm với cùng bản tham chiếu Việt bằng SacreBLEU (`CHRF(word_order=2)`). Khi làm tròn như notebook `4_danh_gia.ipynb`, chrF++ lần lượt là **46,1** và **46,0**. `test_dich` đạt **617/620 đoạn**, còn dấu `[chưa dịch]` tại trang **6, 111 và 155**. `test_chuoi` đạt **617/619 đoạn**, còn dấu này tại trang **6 và 116**. Phép đo chính giữ nguyên output và tính cả các trang này. [Bảng tổng hợp 161 trang](../03-translation/translate_task/low_agreement_final_tests/output/evaluate/tong_hop.csv) · [Điểm từng trang](../03-translation/translate_task/low_agreement_final_tests/output/evaluate/dich_trang.csv)

**[CHỜ BỔ SUNG]** Xử lý năm đoạn chưa đạt và cập nhật lại điểm nếu thay bản dịch. Tổng hợp bản dịch toàn cuốn của các thành viên khác và bổ sung ví dụ đối chiếu thuật ngữ giữa các sách.

## 4. Thử nghiệm và cải tiến

### 4.1. Thử từng thay đổi trong voting

Nhóm giữ cố định shard OCR thô, bộ lọc và cách chấm. Tập dev có **559 trang chấm được**. Mỗi dòng thay một yếu tố so với B0. Sau khi chọn cấu hình bằng CER dev, nhóm kiểm tra lại trên **652 trang test giữ lại**. [Kế hoạch và mã tái lập](../07-handoffs/CV07_submission_OCR%20%281%29.zip) · [Số đo đối chiếu trong báo cáo trước](report_v0.1.pdf)

| Cấu hình | Thay đổi so với B0 | CER dev |
| --- | --- | ---: |
| B0 | Voting mặc định | 12,7676% |
| Đảo ưu tiên | `Paddle → CLC → Hunyuan` | 12,7965% |
| **Low-agreement** | Đổi trục sang Hunyuan khi độ đồng ý B0 dưới 55% và đủ điều kiện | **12,0022%** |
| Chuẩn hóa khoảng cách | Chia khoảng cách chỉnh sửa cho độ dài chuỗi dài hơn khi chọn trục | 12,1978% |
| Chỉ lấy trục | Giữ văn bản trục, bỏ bước sửa theo phiếu | 12,8804% |

Đảo ưu tiên khiến CER tăng **0,0289 điểm phần trăm**. Quy tắc ưu tiên chỉ can thiệp khi hai nguồn còn hợp lệ hoặc khi hòa lúc chọn trục. Bỏ bước sửa theo phiếu làm CER tăng **0,1128 điểm phần trăm**, cho thấy phiếu từ các nguồn khác có tác dụng trên mốc gốc. Chuẩn hóa khoảng cách cải thiện CER dev nhưng `low-agreement` cho mức giảm lớn hơn. Trên test, `low-agreement` giảm CER từ **13,0936% xuống 12,4311%**, tương đương **1.751 lỗi ít hơn**, với **41 trang giảm lỗi, 609 giữ nguyên và 2 tăng lỗi**. Bổ di đóng góp **1.519 lỗi giảm**. Tân san trang 83 tăng từ **18 lên 195 lỗi**, cho thấy đổi trục có thể làm mất nội dung ở một số trang.

**[CHỜ BỔ SUNG]** Đính kèm bảng và ảnh của lượt kiểm độc lập các vị trí khác nhau giữa B0 và `low-agreement`. Ghi số vị trí phân xử được cùng tiêu chí chọn ảnh.

### 4.2. Cải tiến pipeline dịch so với baseline

Trên đúng 20 trang, `test_dich` tăng **31,40 điểm chrF++ toàn tập**, hoặc **29,27 điểm** khi lấy trung bình theo trang. Tỷ lệ rò chữ Hán giảm từ **36,23% xuống 0%**. `test_chuoi` tăng **28,75 điểm chrF++ toàn tập**. Thay đổi bao gồm model, prompt, bảng thuật ngữ, cách chia đoạn và retry, nên đây là phép đo của **cả pipeline dịch**. Hai thử nghiệm đổi ưu tiên và đổi trục ở mục 4.1 cung cấp so sánh một yếu tố.

## 5. Trả lời bốn câu hỏi thảo luận

### 5.1. Trang nào có CER cao nhất và vì sao OCR sai?

Trang 100 của **Hoạt thế lương phương** là một ví dụ đạt **CER 100%**. Ảnh bìa có nhãn lưu trữ `R.1788`. Model Hunyuan và CLC có đầu ra hợp lệ nhưng không đồng ý, nên quy tắc hai nguồn chọn Hunyuan và cho `己亥歲 陰陽`. Có năm ký tự tham chiếu sau chuẩn hóa, và trang chịu cả năm lỗi. Ví dụ cho thấy CER theo trang cao có thể đến từ một nhãn ngắn bị đọc sai. [Ảnh và phân tích ở mục 5.1 của báo cáo trước](report_v0.1.pdf) · [Vote shard cuối](../07-handoffs/low_agreement_final.zip)

### 5.2. Bản dịch còn sót chữ Hán ở đâu và nhóm xử lý thế nào?

Qwen để sót nhiều chữ Hán ngay cả khi đầu vào là tham chiếu, ví dụ trang 151 Đan Khê đã nêu ở mục 3. HY‑MT dùng bộ lọc và retry để giảm rò chữ Hán. Trên 161 trang, hai lượt đều có **0% rò chữ Hán** theo dải ký tự mà notebook chấm. Năm đoạn bị loại vẫn được ghi là `[chưa dịch]`. [Kết quả trên 161 trang](../03-translation/translate_task/low_agreement_final_tests/output/evaluate/tong_hop.csv)

### 5.3. Lỗi OCR ảnh hưởng đến bản dịch thế nào?

Trên 161 trang, `test_chuoi` thấp hơn `test_dich` **0,09 điểm** chrF++ toàn tập. Khi chỉ đo trên cùng 157 trang đã dịch đủ ở cả hai lượt, chênh lệch vẫn nhỏ, **46,14 so với 46,24**. Trong phép thử 20 trang trước đó, trang 57 có CER voting khoảng **0,3%** nhưng Qwen giảm từ **17,19** xuống **4,00** và chép lại nhiều chữ Hán từ OCR. HY‑MT trên mẫu 20 trang đạt **48,39** và **47,59** ở trang này. Chênh lệch theo trang cũng có thể xuất hiện khi đầu vào giống hệt nhau. Trong lượt 161 trang, hai đầu vào trang 18 có cùng một đoạn chữ Hán, nhưng hai kết quả đạt **39,14** và **34,78**. HY‑MT dùng sampling nên cần đối chiếu chữ Hán và bản Việt cụ thể trước khi quy chênh lệch điểm cho OCR. [Điểm trên 20 trang](../04-experiments/baseline_eval_dich/hymt_full_20/output/evaluate/dich_trang.csv) · [Điểm trên 161 trang](../03-translation/translate_task/low_agreement_final_tests/output/evaluate/dich_trang.csv)

### 5.4. Nếu có thêm một tuần GPU, nhóm sẽ thử gì?

Nhóm sẽ ưu tiên xử lý các đoạn còn bị bộ lọc loại bằng thử nghiệm kiểm soát, giữ cố định model và đầu vào rồi chỉ chỉnh một yếu tố như kích thước đoạn. So tỷ lệ đoạn đạt, rò chữ Hán, chrF++ và thời gian trên cùng tập. Đọc soát các trang có biến động lớn và danh sách tên thuốc, đơn vị cổ để kiểm tra liệu thay đổi giữ được nội dung gốc.

## 6. Phân công và bài học rút ra

| Thành viên | Phần việc đã xác minh | Bài học cá nhân |
| --- | --- | --- |
| **Bùi Nguyễn Đức Trọng** | OCR Bổ di, Gia giảm, Đan Khê, kiểm tay mẫu 30 vị trí, chuẩn bị đầu vào và chạy so sánh pipeline dịch trên 20 trang, dịch toàn cuốn Bổ di và Gia giảm. | **[CHỜ BỔ SUNG]** Thành viên viết 3–5 câu về kiểm tay, so hai nguồn đầu vào dịch và kết quả chạy bổ sung. |
| **Nguyễn Chánh Chương** | OCR Tân san phổ tế lương phương và Tĩnh Vân Trai tập nghiệm phương theo hồ sơ bàn giao. | **[CHỜ BỔ SUNG]** Xác nhận phần dịch và viết 3–5 câu về các trang bổ sung hoặc lỗi đã gặp. |
| **Phạm Hữu Nam** | OCR Kinh trị phụ nhân tiểu nhi chư chứng tổng lược và Y học thuyết nghi theo hồ sơ bàn giao. | **[CHỜ BỔ SUNG]** Xác nhận phần dịch và viết 3–5 câu về bài học của mình. |
| **Huỳnh Chí Tôn** | OCR Hoạt thế lương phương, Thiên kim bảo yếu, Đậu trúng tạp chứng. Tổng hợp OCR và khảo sát quy tắc voting theo báo cáo trước. | **[CHỜ BỔ SUNG]** Xác nhận để chuyển phần hồi cứu cá nhân từ mục 6.1 của bản trước và cập nhật kết quả dịch toàn cuốn mới nhất. |

Nguồn quy định [Hướng dẫn nộp bài giữa kỳ](../00-guides/midterm%20instruction/GK_CV07_CV08_Instruction/HUONG_DAN_NOP_BAI.md) · [Bản bổ sung 18/11](../00-guides/midterm%20instruction/gui_bo_sung_18_11/HUONG_DAN_BO_SUNG.md) · [Hướng dẫn tổng hợp](../00-guides/HUONG_DAN_TONG_HOP.md)
