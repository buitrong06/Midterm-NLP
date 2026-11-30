"""Đo mức cụt của Hunyuan trên những trang mà luật low-agreement đổi trục.

Luật low-agreement gióng lại quanh Hunyuan khi độ đồng ý của B0 dưới 55% và B0 đã
chọn CLC hoặc Paddle. Nếu lượt Hunyuan của trang đó bị cụt (sinh thiếu), vote mới
mất hẳn một khối cột. Script tính tỷ lệ độ dài

    ty_le = số ký tự Hunyuan / số ký tự bản trục của B0

cho mọi trang đổi văn bản và có điểm, rồi quét ngưỡng chặn: trang dưới ngưỡng thì
giữ lại văn bản B0 thay vì nhận vote mới.

Chạy từ gốc repo:
    python 04-experiments/evidence/truncation_guard/tinh_pivot_truncation.py
"""
from __future__ import annotations

import csv
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
AB = ROOT / "inputs" / "ablation"
RAW = ROOT / "inputs" / "ocr_raw"
OUT = Path(__file__).resolve().parent / "pivot_truncation.csv"
THRESHOLDS = (0.50, 0.60, 0.70, 0.75, 0.80, 0.90)

_spec = importlib.util.spec_from_file_location("ocr_worker", ROOT / "inputs/ocr_worker.py")
ocr_worker = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ocr_worker)

_cache: dict[tuple[str, str], dict] = {}


def page_text(book: str, engine: str, page_1based: int) -> str | None:
    """Văn bản một trang của một engine. `page` trong shard là 0-based, CSV là 1-based."""
    key = (book, engine)
    if key not in _cache:
        _cache[key] = ocr_worker.load_results(RAW, book, engine)
    rec = _cache[key].get(page_1based - 1)
    return None if rec is None else "\n".join(ocr_worker.page_lines(rec))


def load(*runs: str) -> dict[str, dict]:
    rows: dict[str, dict] = {}
    for run in runs:
        with open(AB / run / "pages.csv", encoding="utf-8-sig") as f:
            for row in csv.DictReader(f):
                rows[row["id"]] = row
    return rows


def main() -> None:
    b0 = load("baseline-all")
    sel = load("low-agreement-dev", "low-agreement-test")

    out_rows = []
    for page_id, s in sel.items():
        base = b0[page_id]
        if s["text_sha256"] == base["text_sha256"] or int(s["ref_chars"]) == 0:
            continue  # trang không đổi văn bản, hoặc tham chiếu rỗng nên không có điểm
        book, page = s["book"], int(s["page"])
        hun = page_text(book, "hunyuan", page)
        piv = page_text(book, base["pivot"], page)
        n_hun = -1 if hun is None else len(hun)
        n_piv = -1 if piv is None else len(piv)
        out_rows.append({
            "id": page_id, "book": book, "page_pdf": page, "split": s["split"],
            "pivot_b0": base["pivot"], "ref_chars": s["ref_chars"],
            "chars_hunyuan": n_hun, "chars_pivot_b0": n_piv,
            "hunyuan_over_pivot": "" if n_piv <= 0 else round(n_hun / n_piv, 4),
            "errors_b0": base["replay_errors"], "errors_selected": s["replay_errors"],
            "errors_delta": int(s["replay_errors"]) - int(base["replay_errors"]),
        })
    out_rows.sort(key=lambda r: (r["hunyuan_over_pivot"] == "", r["hunyuan_over_pivot"]))

    with open(OUT, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out_rows[0]))
        w.writeheader()
        w.writerows(out_rows)

    ref_total = sum(int(r["ref_chars"]) for r in sel.values())
    sel_errors = sum(int(r["replay_errors"]) for r in sel.values())
    b0_errors = sum(int(r["replay_errors"]) for r in b0.values())
    worse = [r for r in out_rows if r["errors_delta"] > 0]
    print(f"{len(out_rows)} trang đổi văn bản và có điểm; {len(worse)} trang xấu đi")
    print(f"CER B0 tái lập {b0_errors / ref_total:.4%} -> low-agreement {sel_errors / ref_total:.4%}")
    better = [r for r in out_rows if r["errors_delta"] < 0]
    print(f"ty_le lớn nhất trong nhóm xấu đi: {max(r['hunyuan_over_pivot'] for r in worse):.4f}")
    print(f"ty_le nhỏ nhất trong nhóm tốt lên: {min(r['hunyuan_over_pivot'] for r in better):.4f}")
    print("\nnguong  chan  trong_do_tot_len  loi_bo_duoc  CER_moi")
    for th in THRESHOLDS:
        blocked = [r for r in out_rows if r["hunyuan_over_pivot"] != "" and r["hunyuan_over_pivot"] < th]
        saved = sum(r["errors_delta"] for r in blocked)
        print(f"{th:6.2f}  {len(blocked):4d}  {sum(1 for r in blocked if r['errors_delta'] < 0):16d}"
              f"  {-saved:11d}  {(sel_errors - saved) / ref_total:.4%}")
    print(f"\nĐã ghi {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
