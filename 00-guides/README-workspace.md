# Đồ án giữa kỳ — Dựng ngữ liệu song ngữ Hán – Việt (Y học cổ truyền)

## Mục tiêu
Từ 1 cuốn sách Hán (nguyên văn) và bản dịch tiếng Việt của nó, tạo ra các **cặp câu Hán – Việt** đúng nghĩa,
theo hướng **bán tự động**: máy làm phần lớn (OCR, tách câu, gióng câu), người soát lại và cải tiến.

## Bạn nhận được
- `data/ch/` (bản Hán), `data/vi/` (bản Việt): PDF thì OCR bằng notebook, `.txt` là bản gõ sẵn. Sách + **phần trang** của bạn: giao riêng.
- `kaggle_hanviet_pipeline.ipynb` — pipeline mẫu chạy trọn trên Kaggle, GPU miễn phí (T4 x2, 30 giờ/tuần).
- `check_submission.py` — tự kiểm tra file nộp (notebook đã chạy sẵn ở bước cuối).

Hai kiểu dữ liệu:
| Kiểu | Ví dụ | `MODE` |
|---|---|---|
| Bản Hán và bản Việt là 2 file riêng | Tỳ vị luận (Hán: PDF có chữ, Việt: ảnh chụp) | `two_files` |
| Sách song ngữ: nguyên văn Hán + lời dịch trong cùng cuốn | Châm cứu Giáp Ất kinh, Linh Khu (Huỳnh Minh Đức) | `one_file` |

## Chạy
1. Kaggle → *New Notebook* → *File → Import Notebook* → chọn `kaggle_hanviet_pipeline.ipynb`.
2. *Settings*: Accelerator **GPU T4 x2**, Internet **On**. *Add Input*: bộ dữ liệu sách của bạn.
3. Sửa ô **CẤU HÌNH**: `STUDENT`, `BOOK_ID`, `MODE`, đường dẫn file, `ZH_PAGES` / `VI_PAGES` (phần được giao).
4. *Run All*. OCR ~17 giây/trang (200 trang ≈ 1 giờ); chạy lại không phải OCR lại.
5. Tab *Output* → tải `<BOOK_ID>.zip`.

Pipeline mẫu: OCR (HunyuanOCR) → làm sạch → tách câu (dấu câu + model đặt dấu câu văn ngôn) → gióng câu
(embedding bge-m3 + quy hoạch động) → (tuỳ chọn) LLM chấm lại → `pairs.csv`.

## Nộp
1. `pairs.csv` — mọi cặp máy gióng được (đừng sửa tên cột).
2. `review.xlsx` — 100 cặp ngẫu nhiên, **bạn soát tay** cột `sv_check`: `dung` / `sai` / `sua`
   (nếu `sua` thì ghi câu đúng vào `sv_note`). Độ chính xác = số `dung` / 100.
3. Báo cáo ngắn (1–2 trang): đã chạy gì, sửa/cải tiến gì, kết quả trước–sau (số cặp, độ chính xác trên 100 cặp soát tay),
   lỗi hay gặp.

`check_submission.py` phải báo **ĐẠT** (không còn lỗi NẶNG).

## Được khuyến khích cải tiến
Pipeline mẫu chỉ là điểm xuất phát — mỗi bước là 1 hàm trong `hvkit.py`, thay bằng cách của bạn cũng được
(model OCR khác, LLM đặt dấu câu, Bertalign/Vecalign, LLM sửa ranh giới cặp...). Gợi ý cụ thể ở cuối notebook.
Điều kiện: **đo** được tốt hơn trên cùng 100 cặp soát tay, và vẫn xuất đúng định dạng `pairs.csv`.

## Lỗi hay gặp
- *Không có GPU / OCR rất chậm*: chưa bật GPU T4 x2 → bật rồi *Run All* lại.
- *Hết 12 giờ phiên Kaggle khi OCR*: chia `VI_PAGES` thành nhiều lần chạy (vd `1-150`, rồi `151-300`).
  File `pages_<lang>.jsonl` trong zip là text đã OCR — lần sau đưa nó làm Input và trỏ `ZH_PATH`/`VI_PATH` vào đó
  để khỏi OCR lại.
- *Phía Việt toàn ký tự lạ (`¸`, `µ`, `ñ`...)*: PDF gõ font cũ VNI/TCVN3 → đổi sang Unicode (Unikey → Công cụ chuyển mã)
  hoặc OCR ảnh trang.
- *Ít cặp*: xem in ra ở bước 2–3 — rác OCR, câu bị cắt vụn, hoặc phần trang Hán và Việt không cùng nội dung.
