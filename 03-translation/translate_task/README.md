# Translation task - 3 sách

Workspace cho phase dịch, dùng bản notebook mới nhất trong bộ hướng dẫn bổ sung ngày 18/11.

## Luồng chạy

```text
OCR Voting ───────────────► full_books ─────────► dich/ của 3 sách
      │
      └─► prepare_test_chuoi ─► test_chuoi ────► dich/ (đổi tên thành test_chuoi khi nộp)

Golden ───────────────────► test_dich ──────────► dich/ (đổi tên thành test_dich khi nộp)

Golden + Voting + test_dich + test_chuoi ──────► evaluate
```

## Các notebook

| Thư mục | Notebook | Input đã khai báo trong metadata | Output chính |
|---|---|---|---|
| `full_books/` | `2_dich_han_viet.ipynb` | Output voting | `dich/` của ba sách |
| `prepare_test_chuoi/` | `3_tao_input_test_chuoi.ipynb` | Golden + Output voting | `test_chuoi_zh/` |
| `test_dich/` | `2_dich_han_viet.ipynb` | Golden | `dich/`, dùng làm `test_dich/` |
| `test_chuoi/` | `2_dich_han_viet.ipynb` | Output của `prepare_test_chuoi` | `dich/`, dùng làm `test_chuoi/` |
| `evaluate_ocr/` | `4_danh_gia.ipynb` | Golden + Voting | CER chính thức trước phase dịch |
| `evaluate/` | `4_danh_gia.ipynb` | Golden + Voting + hai output dịch kiểm thử | `cer_trang.csv`, `dich_trang.csv` và số đo tổng hợp |

Ba bản `2_dich_han_viet.ipynb` là cùng một notebook gốc. Không thay model, prompt hoặc tham số giữa `test_dich` và `test_chuoi`, nếu không phép so sẽ không còn công bằng.

## Thứ tự push lên Kaggle

Chạy từ thư mục `translate_task`:

```powershell
kaggle kernels push -p .\full_books --accelerator NvidiaTeslaT4
kaggle kernels push -p .\prepare_test_chuoi
kaggle kernels push -p .\test_dich --accelerator NvidiaTeslaT4
```

Chờ `prepare_test_chuoi` hoàn tất rồi chạy:

```powershell
kaggle kernels push -p .\test_chuoi --accelerator NvidiaTeslaT4
```

Chờ cả `test_dich` và `test_chuoi` hoàn tất rồi chạy:

```powershell
kaggle kernels push -p .\evaluate
```

`full_books` độc lập với hai lượt kiểm thử nên có thể chạy khi còn GPU trống. Không Add Input thủ công khác với nguồn đã khai báo trong `kernel-metadata.json`, vì notebook dịch đọc mọi file `.txt` tìm thấy trong Input.

## Output cần tải về

- `full_books`: `dich/`, `dich_raw/`, `chunks.jsonl`.
- `prepare_test_chuoi`: `test_chuoi_zh/`.
- `test_dich`: `dich/`, `dich_raw/`, `chunks.jsonl`.
- `test_chuoi`: `dich/`, `dich_raw/`, `chunks.jsonl`.
- `evaluate`: `cer_trang.csv`, `dich_trang.csv` và log notebook.

