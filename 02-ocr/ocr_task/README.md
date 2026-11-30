# OCR task - 3 sách

Workspace này chuẩn bị pipeline OCR cho ba PDF đang có trong Kaggle Dataset `trongbui06/raw-books-pdf`:

1. `Bo di chan truyen y hoc nguyen luu - quyen 7.pdf`
2. `Dan Khe tam phap.pdf`
3. `Gia giam thap tam phuong.pdf`

Ba notebook OCR đã được thêm `BOOK_NAME_MAP`, nên output dùng đúng ID có dấu trong `golden.jsonl` dù tên PDF trên Kaggle không dấu.

## Cấu trúc

```text
ocr_task/
├── paddle/           # GPU T4, Internet On
├── hunyuan/          # GPU T4, Internet On
├── clc/              # CPU, Internet On, cần Kaggle Secrets
├── voting/           # CPU; nhận output của ba kernel trên + golden
├── golden_dataset/   # nguồn tạo private Kaggle Dataset
├── book_name_map.json
└── validate_workspace.ps1
```

## Kiểm tra local

```powershell
pwsh -File .\validate_workspace.ps1
```

Dùng PowerShell 7 (`pwsh`) để các ID sách tiếng Việt được đọc đúng UTF-8.

## Chuẩn bị CLC Secrets

Trên Kaggle, tạo hai secret `CLC_USER` và `CLC_PASS`, sau đó bật quyền truy cập cho kernel `ocr-clc-3-han-viet-books`. Không ghi giá trị secret vào notebook, metadata hoặc script.

## Thứ tự upload/chạy

Chạy các lệnh từ thư mục `ocr_task`.

1. Tạo private golden dataset:

```powershell
kaggle datasets create -p .\golden_dataset -r zip
```

2. Push ba kernel OCR. Paddle và Hunyuan yêu cầu GPU T4:

```powershell
kaggle kernels push -p .\paddle --accelerator NvidiaTeslaT4
kaggle kernels push -p .\hunyuan --accelerator NvidiaTeslaT4
kaggle kernels push -p .\clc
```

3. Chờ cả ba kernel hoàn tất rồi mới push voting:

```powershell
kaggle kernels status trongbui06/ocr-paddle-3-han-viet-books
kaggle kernels status trongbui06/ocr-hunyuan-3-han-viet-books
kaggle kernels status trongbui06/ocr-clc-3-han-viet-books
kaggle kernels push -p .\voting
```

4. Tải output voting và điền `kiem_tay.csv`:

```powershell
kaggle kernels output trongbui06/ocr-voting-3-han-viet-books -p .\output\voting
```

## Lưu ý

- Không dùng output `baseline-ocr` cũ: chỉ có một sách, thiếu một trang và tên sách không khớp golden.
- Mỗi model phải chạy đủ 365 trang. Kiểm tra số record không tính các file `*_layout_shard*.jsonl`.
- Golden chứa đủ 10 sách của nhóm; voting chỉ xử lý ba sách có trong ba output OCR này.
- Khi nhóm chạy `4_danh_gia.ipynb` cuối cùng, cần gộp thêm output của bảy sách do các thành viên khác phụ trách.

## Output đã tải

Các output Kaggle đã được tải và tổ chức tại [`artifacts/`](artifacts/README.md). Bản gốc của từng engine nằm trong `artifacts/sources/`; bản gộp theo sách nằm trong `artifacts/combined/ocr_raw/`.
