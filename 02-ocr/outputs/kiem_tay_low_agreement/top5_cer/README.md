# Kiểm chứng 5 trang CER cao nhất

Xếp 1.211 trang có tham chiếu theo CER giảm dần. Có 10 trang đạt 100%. Khi bằng điểm, ưu tiên số ký tự tham chiếu lớn hơn rồi sắp theo ID. Phép chấm giới hạn lỗi mỗi trang ở độ dài tham chiếu. Trang thiếu vote vẫn được chấm nếu tham chiếu có chữ.

[Bảng dữ liệu](audit.csv) · [Điểm tập dev](../../../../04-experiments/evidence/ablation/low-agreement-dev/pages.csv) · [Điểm tập test](../../../../04-experiments/evidence/ablation/low-agreement-test/pages.csv)

## 1. Bổ di chân truyền y học nguyên lưu - quyển 7  p38

**273/273 lỗi**, CER **100%**. Nguồn sai chính — **Cả hai**.

Ảnh có hai khối cột dọc, với nhan đề 痛指南 ở phần trên và 腸痛門 ở phần dưới. Vote nhận được nội dung ở cả hai khối nhưng lẫn chữ và thứ tự cột. Golden cũng đọc sai và bỏ bớt cột, nên cần đối chiếu cả hai văn bản với ảnh.

- Tham chiếu đầu trang — 腸痛指南 / 肝火論腸痛門 / 三十五 / 照痛者肝必甚也 / 脉沉弦有少便实 / 者當歸竈會在 / 見捶首小步刺湯 / 加黄連醋炒毒炙者 / 胆白芋仲寒左照痛 / 者巧怒長併肝辣肝 / 飲醋或枳号豉 / 下右照痛者乃肝木 / 茎脾稼橘湯捶 / 土盌者宜伐火在途 / 正見下 / 神遺踈肝散治怒 /
- Vote đầu trang — 脇痛指南 / 肝火痛門 / 三十五 / 照痛者肝必甚也 / 脉沉弦有丸便实 / 者當歸竜會花 / 見下按者小節相湯 / 加黄連醋炒青左者 / 胆白芍快寒左照痛 / 者巧怒卷併肝𦀈肝 / 飲驛或枳芎敢 / 下右照痛者乃肝木 / 萎脾辣檣湯捕遺 / 少盞者宜伐火左金 / 臣具下 / 神遗踔肝散治怒 /
- [Ảnh trang PDF (38)](01-bo-di-p38.png)

## 2. Gia giảm thập tam phương  p114

**28/28 lỗi**, CER **100%**. Nguồn sai chính — **Tham chiếu**.

Ảnh là bìa sau tối màu, chưa thấy dòng chữ đọc được. CLC và Paddle trả rỗng, Hunyuan không ghi nhận trang và không có vote. Golden lại chứa đoạn 丁丑…受命. Số 28/28 phản ánh văn bản tham chiếu không được ảnh hỗ trợ.

- Tham chiếu đầu trang — 丁丑 ， 司寇 韩 之 诸 弟 四人 ， 一 升 于 京 ， 左 司寇 韩 之 诸 人 皆 拜手稽首 受 命 。
- Vote đầu trang — (không có vote)
- [Ảnh trang PDF (114)](02-gia-giam-p114.png)

## 3. Kinh trị phụ nhân tiểu nhi chư chứng tổng lược  p83

**15/15 lỗi**, CER **100%**. Nguồn sai chính — **OCR/voting**.

Ảnh có hai cột nhan đề, thước WESTCOTT và bảng màu. Vote theo Paddle giữ hai cột chữ nhưng còn chèn chuỗi ký tự Tây Tạng, tên thước và nhiều chữ số. Golden chỉ chép nhan đề và dòng đề thời gian, phù hợp phạm vi chữ của sách.

- Tham chiếu đầu trang — 庚午春畧輯 / 經治婦人小兒諸症總畧
- Vote đầu trang — 庚午春畧輯 / 經治婦人小兒諸症總畧 / ཆེན་པོ ཆེན་པོ ཆེན་པོ ཆེན་པོ ཆེན་པོ / 0 inch / 1 / 2 / 3 / 4 / 5 / -WESTCOTT / 6 / 7 / 8 / 9 / 10 / 3 / 4 / 5 / 6 / 7 / 8 / 9 / 10
- [Ảnh trang PDF (83)](03-kinh-tri-p83.png)

## 4. Tĩnh Vân Trai tập nghiệm phương  p123

**7/7 lỗi**, CER **100%**. Nguồn sai chính — **Cả hai**.

Ảnh là bìa tối, không thấy chữ đọc được. CLC và Paddle trả rỗng. Vote giữ nguồn Hunyuan duy nhất, bắt đầu 己亥歲; golden lại ghi 三、论革命与建设. Cả hai chuỗi đều không có căn cứ trên ảnh.

- Tham chiếu đầu trang — 三、论革命与建设
- Vote đầu trang — 己亥歲 吴郡武中丞□ 凡所啓□ 之工有□
- [Ảnh trang PDF (123)](04-tinh-van-trai-p123.png)

## 5. Hoạt thế lương phương  p100

**5/5 lỗi**, CER **100%**. Nguồn sai chính — **OCR/voting**.

Ảnh bìa gần trống có nhãn R.1788 góc trên phải. Golden ghi đúng nhãn. Vote chọn Hunyuan và sinh 己亥歲 陰陽, không thấy trên ảnh.

- Tham chiếu đầu trang — R.1788
- Vote đầu trang — 己亥歲 陰陽
- [Ảnh trang PDF (100)](05-hoat-the-p100.png)
