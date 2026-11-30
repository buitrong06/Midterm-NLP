# Log OCR hai sách của Chương — Tân san phổ tế lương phương & Tĩnh Vân Trai tập nghiệm phương

Thư mục này trả lời ba yêu cầu trong PR: (1) log + link phiên Kaggle của ba engine,
(2) minh chứng 6 trang OCR chạy bù, (3) ảnh scan cho 4 đoạn dịch đã hiệu đính.

**Không đẩy lại TXT.** Hai bản dịch và SHA-256 đầu vào đã khớp bản bàn giao
(`source_sha256 = a82d3191…4531`, xem `translation_summary.json`).

Mọi số trong README này được sinh lại từ shard trong
`final-run/luu_tru_ket_qua_chay/ocr_da_chot/ocr_raw/` chứ không gõ tay; script sinh bảng để trong
`bang/`. Giữ nguyên hai số báo cáo: **482/486 đoạn HY-MT đạt** và **486/486 đoạn có bản dịch sau
hiệu đính**.

---

## 1. Phiên Kaggle và thời lượng OCR

Cả bốn phiên OCR của hai sách này chạy trên tài khoản **`nguyenthaoo`** (lượt dịch chính nằm ở
`chubeecode` — ghi rõ để phần đóng góp không bị hiểu sai).

| Engine | Phiên Kaggle | `id_no` | Máy | Đầu vào | **Thời lượng phiên** | Lần chạy cuối (UTC) |
|---|---|---|---|---|---|---|
| CLC | [`nlp-midterm-ocr-clc`](https://www.kaggle.com/code/nguyenthaoo/nlp-midterm-ocr-clc) | 146841762 | CPU | 121 + 120 tr. | **0:33:16** | 23/11/2026 09:04:17 |
| HunyuanOCR | [`nlp-midterm-ocr-hunyuan`](https://www.kaggle.com/code/nguyenthaoo/nlp-midterm-ocr-hunyuan) | 146842835 | GPU T4 ×2 | 121 + 120 tr. | **0:42:55** | 23/11/2026 08:59:55 |
| PaddleOCR-VL | [`nlp-midterm-ocr-paddle-vl`](https://www.kaggle.com/code/nguyenthaoo/nlp-midterm-ocr-paddle-vl) | 146842834 | GPU T4 ×2 | 121 + 120 tr. | **0:56:49** | 23/11/2026 08:59:52 |
| HunyuanOCR bổ sung | [`nlp-midterm-ocr-last-six-hunyuan`](https://www.kaggle.com/code/nguyenthaoo/nlp-midterm-ocr-last-six-hunyuan) | 147302640 | GPU T4 ×2 | 3 + 3 tr. (xem §2) | **0:01:48** | 25/11/2026 07:00:04 |

Thời lượng trên là **số thật từ log Kaggle**: mốc `time` của dòng log cuối trong
`log_kaggle/<notebook>.log.json`, tính từ lúc phiên bắt đầu — nên đã **gồm** cài đặt thư viện, tải
model và render PDF. Riêng PaddleOCR-VL mất khá nhiều phút đầu để dựng venv và cài
`paddlepaddle-gpu==3.2.1`, thấy rõ trong `log_kaggle/nlp-midterm-ocr-paddle-vl.stdout.txt`.

Kaggle không cho truy số version qua API; `id_no` là mã notebook bền, dùng nó thay cho số version.

Log đã tải về `log_kaggle/`:

| Tệp | Nội dung |
|---|---|
| `<notebook>.log.json` | log phiên nguyên bản Kaggle trả về (có mốc `time` từng dòng) |
| `<notebook>.stdout.txt` | bản đọc được, chỉ stdout, dòng đầu ghi thời lượng phiên |
| `<notebook>___<worker>.log` | log từng worker GPU (`_hunyuan_0/1`, `_paddle_0/1`, `_hunyuan_layout_0/1`) |

CLC log in thời gian **từng trang** cho cả 241 trang; Hunyuan và Paddle in mốc 2 phút một lần kèm
tiến độ hai worker. Đây là nguồn đối chiếu trực tiếp cho bảng thời gian chung.

### Thời lượng thực tế theo sách × engine

Nguồn: trường `sec` của **từng trang** trong mọi shard (CLC/Hunyuan/Paddle, kể cả shard bổ sung).
Hunyuan và Paddle chia hai shard chạy song song trên T4 ×2, nên có hai cột: `Σ giây GPU` là tổng
công GPU, `ước wall-clock` là `max(shard chính) + shard bù` — gần với thời lượng phiên hơn.
Cả hai **chưa gồm** khởi tạo GPU, tải model và bước render PDF.

| Sách | Engine | Shard chính | Σ giây GPU | Σ hh:mm:ss | Ước wall-clock |
|---|---|---|---|---|---|
| Tân san | CLC | 1 | 1 023,4 | 0:17:03 | 0:17:03 |
| Tân san | HunyuanOCR | 2 | 2 192,3 | 0:36:32 | 0:18:54 |
| Tân san | PaddleOCR-VL | 2 | 2 473,7 | 0:41:14 | 0:22:32 |
| Tĩnh Vân Trai | CLC | 1 | 888,5 | 0:14:49 | 0:14:49 |
| Tĩnh Vân Trai | HunyuanOCR | 2 | 2 505,8 | 0:41:46 | 0:21:20 |
| Tĩnh Vân Trai | PaddleOCR-VL | 2 | 3 125,7 | 0:52:06 | 0:32:36 |

Gộp cả hai sách trong một phiên: CLC **0:31:52** · HunyuanOCR Σ **1:18:18** (wall ≈ 0:40:14) ·
PaddleOCR-VL Σ **1:33:19** (wall ≈ 0:55:08).

Chi tiết từng shard: `bang/bang_thoi_gian_ocr_theo_shard.csv`.
Tổng hợp theo sách: `bang/bang_thoi_gian_ocr_theo_sach.csv`.

Ba điểm nên nói trong bảng thời gian chung:

- PaddleOCR-VL chậm nhất ở cả hai sách; riêng Tĩnh Vân Trai (chữ viết tay, nhiều chú nhỏ) Paddle
  mất 0:52:06 công GPU so với 0:14:49 của CLC.
- CLC ở lượt này chạy **không GPU** và vẫn nhanh nhất — nó chỉ render 2000 px, không sinh chữ.
- Trang bù của Paddle trên Tĩnh Vân mất 232,7 giây cho **một** trang (tr.121, trang bìa trong dày
  đặc chữ), gấp ~8 lần trung bình mỗi trang của chính nó.

### Đã lấy xong

Log và `id_no` của bốn phiên đã tải về bằng `kaggle` CLI (account `nguyenthaoo`), không còn chỗ
trống nào ở §1. Lệnh tái lập:

```bash
kaggle kernels output nguyenthaoo/nlp-midterm-ocr-clc -p ./_log_clc   # có .log trong đó
kaggle kernels pull   nguyenthaoo/nlp-midterm-ocr-clc -p ./_meta -m   # kernel-metadata.json -> id_no
```

Hai log CPU có sẵn trong repo, thuộc **thế hệ G1** (voting v2 riêng của Chương trên 241 trang nội
dung, CER 0,149 — **không phải** số bản chốt):

- `log_voting_hai_sach_G1.txt` — tỉ lệ đồng ý, đồng thuận theo cặp, 241/241 trang đủ ba model.
- `log_danh_gia_hai_sach_G1.txt` — CER từng sách và 10 trang CER cao nhất (Tân san tr.115 = 0,464).

---

## 2. Sáu trang OCR chạy bù (3 trang mỗi sách)

Đây là ba trang cuối mỗi sách, bị thiếu ở lượt OCR đầu và được chạy riêng vào shard
`*_shard_bo_sung.jsonl`. Sau khi bù, cả hai sách đủ trang so với `golden.jsonl`
(Tân san 124, Tĩnh Vân Trai 123) và cả 6 trang đều có `co_ocr = True` trong
`danh_gia_ocr/cer_trang.csv`.

**Lưu ý đánh số:** `page` trong shard đếm từ 0, ID trang và mọi bảng đếm từ 1.

| ID trang | page trong shard | Model đã chạy | Phiên chạy | Tệp shard bổ sung | Trục vote | Đồng ý | CER bản chốt |
|---|---|---|---|---|---|---|---|
| `Tân_san_phổ_tế_lương_phương__p122` | 121 | clc · hunyuan · paddle | Hunyuan: `last-six-hunyuan` (đã khớp byte) · CLC/Paddle: ngoài Kaggle | `clc/hunyuan/paddle_shard_bo_sung.jsonl` | paddle | 0,625 | 0,062 |
| `Tân_san_phổ_tế_lương_phương__p123` | 122 | clc · hunyuan · paddle | nt | nt | hunyuan | 0,750 | 0,000 |
| `Tân_san_phổ_tế_lương_phương__p124` | 123 | clc · hunyuan · paddle | nt | nt | hunyuan | 1,000 | 1,000 |
| `Tĩnh_Vân_Trai_tập_nghiệm_phương__p121` | 120 | clc · hunyuan · paddle | nt | nt | hunyuan | 0,659 | 0,201 |
| `Tĩnh_Vân_Trai_tập_nghiệm_phương__p122` | 121 | clc · hunyuan · paddle | nt | nt | hunyuan | 0,000 | 1,000 |
| `Tĩnh_Vân_Trai_tập_nghiệm_phương__p123` | 122 | clc · hunyuan · paddle | nt | nt | hunyuan | 1,000 | 1,000 |

Bảng đầy đủ (19 cột: giây từng engine, số ký tự từng engine, `bo_vi_hong`, số chữ golden):
`bang/bang_6_trang_chay_bu.csv`.

Shard gốc **không nhân bản ở đây** — sáu tệp `*_shard_bo_sung.jsonl` đã có trong repo tại
[`05-results/ocr_raw/<sách>/`](../../05-results/ocr_raw/), và đã đối chiếu trùng SHA-256 với bản
dùng để sinh các bảng trên. Cột `tep_shard_bo_sung` trong CSV ghi đường dẫn theo `ocr_raw/`.

Ba điều cần nói rõ khi ghép vào kết quả tổng hợp:

1. **Ba trang chỉ còn một engine.** Tân san p124 và Tĩnh Vân p122, p123 có `bo_vi_hong` loại CLC
   và/hoặc Paddle vì hai engine này trả về rỗng; vote rơi về HunyuanOCR một mình, `dong_y = 1,0`
   chỉ là hệ quả của "một phiếu", không phải ba engine đồng thuận.
2. **CER = 1,0 ở ba trang** (Tân san p124, Tĩnh Vân p122, p123) là trang bìa/trang trống, golden chỉ
   có 1–7 chữ. Chúng nằm trong 1 211 trang chấm CER nhưng đóng góp nhiễu, nên nếu báo cáo nêu thì
   phải nêu kèm `so_chu_golden`.
3. **Nguồn gốc shard bù — đã truy bằng CLI, kết quả không đều giữa ba engine.**

   | Engine | Kết luận |
   |---|---|
   | HunyuanOCR | ✅ **Khớp tuyệt đối.** `hunyuan_shard_bo_sung.jsonl` trên đĩa = output của `nlp-midterm-ocr-last-six-hunyuan`, 3/3 bản ghi mỗi sách khớp cả `page`, `sec` và nội dung text. Phiên đó chạy đúng 6 trang, 0:01:48. |
   | CLC | ❌ **Không có phiên Kaggle nào tương ứng.** Output của `nlp-midterm-ocr-clc` chỉ có 121 + 120 trang, không chứa trang bù, và không có notebook `last-six-clc` nào trên account. |
   | PaddleOCR-VL | ❌ **Hai phiên bù đều bị cancel.** `nlp-midterm-ocr-last-six-paddle-vl` (id_no 147302639) và `nlp-midterm-ocr-last-six-paddle-l4` (id_no 147307009) đều ở trạng thái `CANCEL_ACKNOWLEDGED` và **không có output file nào**. Output của `nlp-midterm-ocr-paddle-vl` cũng chỉ có 121 + 120 trang. |

   Đã rà cả ba account có trên máy (`nguyenthaoo`, `chubeecode`, `nghnag`): không account nào sinh ra
   `clc_shard_bo_sung.jsonl` hay `paddle_shard_bo_sung.jsonl`. Ba notebook của `tonhuynhchi`
   (`ocr-chuong`, `paddleocr-vl`, `cv07-clc-ba-sach`) đều trả **403 Forbidden**, không kiểm được.

   Giả thuyết hợp lý nhất: hai lượt bù CLC và Paddle chạy trong **phiên interactive** (không
   `Save & Run All`), tải `/kaggle/working` về trực tiếp — nên có dữ liệu trên đĩa mà Kaggle không
   lưu version, log hay output. Điều này khớp với việc hai lượt batch của Paddle bị cancel: có thể
   đã bỏ batch để chuyển sang interactive.

   **Việc cần làm:** hỏi Tôn xem `tonhuynhchi/ocr-chuong` có chạy 6 trang này không. Nếu không, báo
   cáo phải ghi thẳng: *3 trang bù của CLC và Paddle không có link phiên Kaggle đối chứng, dữ liệu
   chỉ có trong shard đã bàn giao.* **Đừng gán chúng cho `nlp-midterm-ocr-clc` /
   `nlp-midterm-ocr-paddle-vl`** — log của hai notebook đó chứng minh ngược lại.

---

## 3. Ảnh scan cho 4 đoạn dịch đã hiệu đính

Bốn đoạn bị HY-MT loại vì cờ `han_outside_uncertainty_marker` (còn sót chữ Hán ngoài dấu
`[không rõ: …]`), sau đó hiệu đính tay dựa trên OCR `low_agreement_final` và trang PDF tương ứng.
Ảnh render lại từ PDF gốc trong `books/` bằng `pdftoppm -r 200` (đúng DPI render của lượt OCR cuối).

| chunk_id | Sách | chunk_index | pdf_page | Ảnh scan |
|---|---|---|---|---|
| `7a9e71cafb7d0e45\|Tân_san_phổ_tế_lương_phương\|21\|7c1c84d97c9795c8` | Tân san | 21 | 17 | `anh_scan_hieu_dinh/Tân_san_phổ_tế_lương_phương__pdf017.png` |
| `7a9e71cafb7d0e45\|Tân_san_phổ_tế_lương_phương\|149\|03722771cc336860` | Tân san | 149 | 78 | `anh_scan_hieu_dinh/Tân_san_phổ_tế_lương_phương__pdf078.png` |
| `7a9e71cafb7d0e45\|Tĩnh_Vân_Trai_tập_nghiệm_phương\|132\|779a9158cdcef3bb` | Tĩnh Vân Trai | 132 | 66 | `anh_scan_hieu_dinh/Tĩnh_Vân_Trai_tập_nghiệm_phương__pdf066.png` |
| `7a9e71cafb7d0e45\|Tĩnh_Vân_Trai_tập_nghiệm_phương\|159\|b8077025654b19bb` | Tĩnh Vân Trai | 159 | 79 | `anh_scan_hieu_dinh/Tĩnh_Vân_Trai_tập_nghiệm_phương__pdf079.png` |

Cũng ở `bang/bang_4_doan_hieu_dinh.csv`.

**Cái bẫy phải tránh khi nối ảnh với đoạn dịch:** `pdf_page` trong `post_editing.jsonl` là trường
**đúng**. Trường `page` trong `dich_raw/<run_id>/dich_shard0.jsonl` lệch ở cả bốn đoạn
(18 vs 17, 93 vs 78, 74 vs 66, 92 vs 79) — đã kiểm bằng cách tìm chuỗi Hán của chunk trong vote
shard. Đừng dùng `page` của dich_shard để chọn ảnh.

Hai ảnh còn lưu từ lúc hiệu đính thì không có; bốn ảnh trên là **render lại từ chính PDF nguồn**,
nên nội dung trang giống hệt, chỉ khác ở chỗ không có khoanh/đánh dấu vùng. SHA-256 của bốn ảnh:

```
fd60606cbcd82704647195d863ff82e953867ac9b9dda67f45adbbb16172ce9a  Tân_san_phổ_tế_lương_phương__pdf017.png
abde1d1efbcbb476666bfc137eabb45d44d10ec1506bf3559cf64adaaf88a140  Tân_san_phổ_tế_lương_phương__pdf078.png
e0dc2aea3fdc41e9d5bd2c85527a88e3ae331dfc8b218b733a199cc96d1c618a  Tĩnh_Vân_Trai_tập_nghiệm_phương__pdf066.png
fae874bbf103e56f6a4292ee93976652863dbdd16a858266364bf3c6a0108bce  Tĩnh_Vân_Trai_tập_nghiệm_phương__pdf079.png
```

---

## 4. Quyền xem của giảng viên — 11/12 link đang PRIVATE

Kiểm bằng `kaggle kernels pull -m` rồi đọc `is_private`. Đây là việc chặn nộp bài (mục 6 trong
`BAN_DO_DU_AN.md`), không chỉ riêng phần OCR:

| Notebook | Quyền |
|---|---|
| `nguyenthaoo/nlp-midterm-ocr-paddle-vl` | **public** ✅ |
| `nguyenthaoo/nlp-midterm-ocr-clc` | PRIVATE |
| `nguyenthaoo/nlp-midterm-ocr-hunyuan` | PRIVATE |
| `nguyenthaoo/nlp-midterm-ocr-last-six-hunyuan` | PRIVATE |
| `nguyenthaoo/cv07-low-agreement-hymt-chuong-resume` | PRIVATE |
| `nguyenthaoo/cv07-low-agreement-hymt-test-chuoi` | PRIVATE |
| `nguyenthaoo/cv07-low-agreement-hymt-test-dich-resume` | PRIVATE |
| `nguyenthaoo/cv07-low-agreement-hymt-test-dich-resume-2` | PRIVATE |
| `chubeecode/cv07-low-agreement-voting` | PRIVATE |
| `chubeecode/cv07-low-agreement-dan-khe-ocr-input` | PRIVATE |
| `chubeecode/cv07-low-agreement-hymt-test-dich` | PRIVATE |
| `chubeecode/cv07-low-agreement-hymt-chuong` | PRIVATE |

Giảng viên mở link PRIVATE sẽ thấy 404. Phải chuyển sang public hoặc thêm email giảng viên vào
*Share* cho từng notebook, trước khi nộp. Ba notebook của `tonhuynhchi` chưa kiểm được (403).

---

## Nội dung thư mục

```
02-ocr/chuong_ocr_logs/
├── README.md                           ← bản này
├── bang/
│   ├── bang_thoi_gian_ocr_theo_shard.csv   (18 dòng, từng shard)
│   ├── bang_thoi_gian_ocr_theo_sach.csv    (6 dòng, sách × engine)
│   ├── bang_6_trang_chay_bu.csv            (18 dòng = 6 trang × 3 engine)
│   ├── bang_4_doan_hieu_dinh.csv
│   ├── cer_trang_6_trang_bu.csv            (6 dòng trích từ cer_trang.csv của notebook 4)
│   └── sinh_bang.py                        (sinh lại 4 CSV từ shard trong 05-results/)
├── log_kaggle/                         ← log thật tải bằng kaggle CLI
│   ├── <notebook>.log.json             (4 phiên, có mốc time từng dòng)
│   ├── <notebook>.stdout.txt           (bản đọc được + thời lượng phiên)
│   └── <notebook>___<worker>.log       (log từng worker GPU)
├── anh_scan_hieu_dinh/*.png            (4 trang, DPI 200)
├── post_editing.jsonl                  (từ ZIP bàn giao, 4 dòng)
├── translation_summary.json            (482/486 đạt, 4 hiệu đính, 486/486 sau hiệu đính)
├── log_voting_hai_sach_G1.txt          (thế hệ G1 — không dùng cho số bản chốt)
└── log_danh_gia_hai_sach_G1.txt        (thế hệ G1)
```

Shard bù nằm ở [`05-results/ocr_raw/`](../../05-results/ocr_raw/).
Bảng thời gian chung: [`../OCR_TIMINGS.md`](../OCR_TIMINGS.md).

Mọi CSV ghi `utf-8-sig`. Tên sách giữ nguyên dấu và gạch dưới — đó là khoá join.

Bốn bảng trong `bang/` sinh lại được ngay trong repo:

```bash
python3 02-ocr/chuong_ocr_logs/bang/sinh_bang.py
```

Script đọc shard từ `05-results/ocr_raw/` nên nếu shard đổi thì bảng đổi theo. Cột
`phien_kaggle` ghi `KHONG_CO_PHIEN_KAGGLE` cho CLC và Paddle ở các trang bù — xem §2 điểm 3.
