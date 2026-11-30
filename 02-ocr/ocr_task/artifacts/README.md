# OCR artifacts

Các output được tải trực tiếp từ ba Kaggle kernels:

- `trongbui06/ocr-paddle-3-han-viet-books`
- `trongbui06/ocr-hunyuan-3-han-viet-books`
- `trongbui06/ocr-clc-3-han-viet-books`

## Cấu trúc

```text
artifacts/
├── sources/
│   ├── paddle/       # output gốc, giữ nguyên
│   ├── hunyuan/      # output gốc, giữ nguyên
│   └── clc/          # output gốc, giữ nguyên
└── combined/
    ├── ocr_raw/<tên sách>/
    │   ├── paddle_shard*.jsonl
    │   ├── hunyuan_shard*.jsonl
    │   ├── clc_shard*.jsonl
    │   ├── vote_shard0.jsonl
    │   └── *_skip.log
    ├── txt/                    # OCR cuối sau voting
    ├── txt_by_engine/
    │   ├── paddle/
    │   └── hunyuan/
    ├── ocr_worker.py
    ├── kiem_tay.csv
    ├── voting.log
    ├── manifest.csv
    └── manifest.json
```

`combined/ocr_raw` là bản gộp thuận tiện để kiểm tra hoặc làm nguồn cho voting. Các thư mục trong `sources/` là bản tải gốc và không được sửa khi tạo bản gộp.

## Kiểm tra số trang

| Engine | Trang hợp lệ | Ghi chú |
|---|---:|---|
| Paddle | 362/365 | Bổ di..., trang 2, 3, 5 đã chạy nhưng lỗi |
| Hunyuan | 364/365 | Gia giảm..., trang 114 đã chạy nhưng lỗi |
| CLC | 365/365 | Đủ toàn bộ |
| Voting | 363/365 | Gia giảm..., trang 113 và 114 bị loại vì không còn bản OCR hợp lệ |

Chi tiết từng sách nằm trong `combined/manifest.csv` và `combined/manifest.json`.

## Kết quả voting

- Bổ di...: 88 trang, đồng ý trung bình 25%.
- Gia giảm...: 112 trang, đồng ý trung bình 76%.
- Đan Khê...: 163 trang, đồng ý trung bình 96%.
- `kiem_tay.csv` có 30 vị trí cần mở ảnh PDF để điền `ben_dung` và `ghi_chu`.
