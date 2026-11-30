# Đề tài: Dịch sách Y học cổ truyền từ chữ Hán sang tiếng Việt

```
PDF sách Hán (scan) ──► Bước 1: OCR ──► .txt chữ Hán ──► Bước 2: LLM dịch ──► .txt tiếng Việt
```

## Bạn nhận được
| | |
|---|---|
| `data/` | PDF sách Hán (bản scan, không lấy chữ trực tiếp được) |
| `1_ocr_hunyuan.ipynb` | Bước 1 bằng **HunyuanOCR** (Tencent) |
| `1_ocr_paddle.ipynb` | Bước 1 bằng **PaddleOCR-VL** (Baidu) |
| `2_dich_han_viet.ipynb` | Bước 2: dịch bằng một LLM nhỏ tuỳ chọn |
| `PROBLEM.md` | Mô tả bài toán: input / output của từng bước |
| `FLOW.md` | Giải thích từng bước notebook làm gì + gợi ý các cách làm khác |

Bước 1 chọn **1 trong 2** notebook; chạy cả 2 rồi so sánh chất lượng OCR thì càng tốt.
Notebook chỉ là cách làm mẫu — bạn được tự đề xuất cách khác (xem cuối `FLOW.md`).

## Chuẩn bị trên Kaggle
1. Upload `data/` thành một Dataset (*Datasets → New Dataset*, kéo thả file zip).
2. *Create → New Notebook → File → Import Notebook* → chọn file `.ipynb`.
3. *Settings*: **Accelerator = GPU T4 x2** (2 GPU, mỗi GPU 16 GB VRAM), **Internet = On**.
4. *Add Input* → dataset ở bước 1 → *Save Version* → **Save & Run All (Commit)**: chạy nền, tắt máy được;
   xong thì tải kết quả ở tab *Output* (bấm *Run All* trong phiên tương tác cũng được, nhưng tắt phiên là mất file).

Kaggle cho 30 giờ GPU/tuần, mỗi phiên tối đa 12 giờ.

## Bước 1 — OCR
- Notebook tự tìm mọi PDF trong Input, OCR từng trang trên cả 2 GPU, ghi ra `txt/<tên sách>.txt`.
- Mục **Layout detection** vẽ các khung (tiêu đề, đoạn văn, bảng, hình…) mà model nhận ra trên vài trang mẫu, lưu ở
  `layout/<engine>_<tên sách>_tr<trang>.png`. Chạy cả 2 notebook rồi đặt ảnh cạnh nhau để so cách 2 model "nhìn" trang.
- Chạy thử nhanh: đặt `PAGES = "1-10"` ở ô cấu hình.
- Tốc độ khoảng 10–20 giây/trang/GPU.

## Bước 2 — Dịch
- *Add Input* → *Notebooks* → chọn notebook bước 1 (lấy Output của nó), hoặc một dataset chứa các file `.txt`.
- Sửa ô cấu hình rồi chạy như trên. Kết quả nằm ở `dich/<tên sách>.txt`.
- `MODEL`: model chat/instruct bất kỳ trên Hugging Face, miễn vừa VRAM. Ví dụ:

| Model | `GPU_PER_MODEL` | `LOAD_4BIT` |
|---|---|---|
| `Qwen/Qwen2.5-3B-Instruct`, `Qwen/Qwen3-4B` | 1 (2 bản chạy song song) | False |
| `Qwen/Qwen2.5-7B-Instruct` (mặc định), `Qwen/Qwen3-8B`, `SeaLLMs/SeaLLMs-v3-7B-Chat`, `sail/Sailor2-8B-Chat` | 2 | False |
| `Qwen/Qwen2.5-14B-Instruct`, `Qwen/Qwen3-14B` | 2 | True |

  Model cần đăng nhập (Llama, Gemma…): *Add-ons → Secrets*, thêm `HF_TOKEN`.
- Chạy thử nhanh: đặt `LIMIT = 20`.

## Hết 12 giờ mà chưa xong
Cả 3 notebook đều lưu kết quả sau từng trang hoặc từng đoạn. Khi bị dừng: *Add Input* → *Notebooks* → chọn chính notebook đó (lấy Output phiên vừa chạy) →
*Save & Run All* lại. Phần đã xong sẽ không phải chạy lại.

## Gợi ý thử nghiệm
Ngoài đổi model, có thể chỉnh các tham số trong ô cấu hình rồi so kết quả. Mỗi lần chỉ đổi 1 tham số, chạy trên cùng
vài trang/đoạn (`PAGES`, `LIMIT`), và **không** Add Input Output cũ (nếu không, phần đã chạy sẽ được dùng lại).

**OCR**
| Tham số | Thử | Xem gì |
|---|---|---|
| `DPI`, `MAX_SIDE` | 150 / 200 / 300; 1280 / 1600 / 2048 | chữ nhỏ, nét mờ đọc đúng hơn không; chậm hơn bao nhiêu |
| `PROMPT` (Hunyuan) | prompt cho văn bản cổ `提取图中的文字。`, hoặc tự viết | sách chữ dọc, văn ngôn |
| `DTYPE` (Hunyuan) | `"fp16"` | nhanh gấp đôi, chữ có sai khác không |
| `REPETITION_PENALTY` (Hunyuan) | 1.0 / 1.08 / 1.2 | trang bị lặp chữ vô hạn, hoặc mất chữ lặp thật (vd 一一) |
| `MAX_NEW_TOKENS` | 2000 / 6000 | trang dày chữ có bị cụt không |
| `PADDLE_VERSION`, `PADDLE_ARGS` (Paddle) | `"v1.5"`; `{"use_doc_orientation_classify": True}`, `{"use_doc_unwarping": True}` | trang xoay, trang scan cong; tên tham số xem tài liệu PaddleOCR-VL |

Ô **Layout detection** cho thấy model chia vùng ra sao. Với Paddle, vùng nào bị bỏ (chú thích, số trang) hay xếp sai
thứ tự thì text cũng thiếu hoặc lộn xộn theo. Với Hunyuan, khung chỉ để xem: lượt OCR chính đọc nguyên trang.

**Dịch**
| Tham số | Thử | Xem gì |
|---|---|---|
| `SYSTEM`, `USER` (prompt) | thêm vài cặp câu mẫu Hán–Việt, thêm bảng thuật ngữ (tên huyệt, vị thuốc), yêu cầu giữ xuống dòng | thuật ngữ đúng và nhất quán hơn không |
| `CHUNK_CHARS` | 150 / 300 / 600 | đoạn dài: đủ ngữ cảnh hơn nhưng dễ dịch sót |
| `TEMPERATURE` | 0 / 0.3 / 0.7 | văn tự nhiên hơn hay bịa thêm |
| `REPETITION_PENALTY` | 1.0 / 1.05 / 1.15 | lặp câu, hoặc né lặp cả thuật ngữ phải lặp |
| `LOAD_4BIT` | cùng model, bật/tắt | nén 4-bit kém đi bao nhiêu, đổi lại được model lớn hơn |
| `MAX_NEW_TOKENS` | tăng nếu báo "chạm MAX_NEW_TOKENS" | đoạn dịch bị cụt |
