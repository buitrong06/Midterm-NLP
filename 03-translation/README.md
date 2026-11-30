# Dịch Hán–Việt

Notebook, đầu vào, checkpoint, nhật ký và đầu ra các lượt dịch. Các lần chạy cuối dùng HY-MT v2 trên chữ Hán từ voting low-agreement hoặc golden, tùy bài kiểm thử.

Bắt đầu ở [translate_task](translate_task/README.md). Các metadata Kaggle lưu ID gốc của nhóm. Khi tái chạy bằng tài khoản khác, cập nhật quyền truy cập và ID của job/dataset. Script tính chỉ số OCR cần `opencc-python-reimplemented` và `rapidfuzz`. Script dựng Excel từ số đo cần `@oai/artifact-tool`. Bảng đã dựng nằm trong [02-ocr/outputs](../02-ocr/outputs/README.md).

## Thư mục con

- [chuong_tools](chuong_tools/README.md) — Notebook của Chương.
- [tasks](tasks/README.md) — Hồ sơ chạy theo sách.
- [translate_task](translate_task/README.md) — translate task.
