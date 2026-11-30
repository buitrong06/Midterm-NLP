from __future__ import annotations

import csv
import json
import re
import unicodedata
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]

from opencc import OpenCC  # type: ignore  # noqa: E402
from rapidfuzz.distance import Levenshtein  # type: ignore  # noqa: E402

RAW = ROOT / "02-ocr" / "ocr_task" / "artifacts" / "combined" / "ocr_raw"
GOLDEN = ROOT / "01-data" / "golden" / "golden_Bùi Nguyễn Đức Trọng" / "golden.jsonl"
OUT_DIR = HERE / "output" / "ocr_result_table"

BOOKS = [
    "Bổ_di_chân_truyền_y_học_nguyên_lưu_-_quyển_7",
    "Gia_giảm_thập_tam_phương",
    "Đan_Khê_tâm_pháp",
]
BOOK_LABELS = {
    BOOKS[0]: "Bổ di chân truyền y học nguyên lưu - quyển 7",
    BOOKS[1]: "Gia giảm thập tam phương",
    BOOKS[2]: "Đan Khê tâm pháp",
}
SYSTEMS = ["hunyuan", "paddle", "clc", "vote"]
SYSTEM_LABELS = {
    "hunyuan": "HunyuanOCR-1.5",
    "paddle": "PaddleOCR-VL",
    "clc": "API CLC Lab",
    "vote": "Bản Voting",
}

cc = OpenCC("t2s")
han_re = re.compile(r"[㐀-鿿豈-﫿\U00020000-\U0003134f]")


def md_to_lines(md: str) -> list[str]:
    md = re.sub(r"</t[dh]>", " ", md)
    md = re.sub(r"</tr>|<br\s*/?>", "\n", md)
    md = re.sub(r"<[^>]+>", "", md)
    md = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", md)
    out: list[str] = []
    for line in md.splitlines():
        line = re.sub(r"^\s{0,3}#{1,6}\s*", "", line)
        line = re.sub(r"^\s*[-*+]\s+(?=\S)", "", line)
        line = re.sub(r"(?:[ \t,，]*\(\d{1,4},\d{1,4}\),\(\d{1,4},\d{1,4}\))+\s*$", "", line)
        line = line.replace("**", "").replace("__", "").strip()
        if line.startswith("|") and line.endswith("|"):
            line = " ".join(cell.strip() for cell in line.strip("|").split("|") if cell.strip())
        if line and not re.fullmatch(r"[-|:\s]+", line):
            out.append(line)
    return out


def page_lines(rec: dict) -> list[str]:
    if "blocks" not in rec:
        return md_to_lines(str(rec.get("text", "")))
    ordered = sorted(
        (b for b in rec["blocks"] if b.get("order") is not None),
        key=lambda b: b["order"],
    )

    def center(block: dict) -> tuple[float, float]:
        box = block["box"]
        return (float(box[0] + box[2]) / 2, float(box[1] + box[3]) / 2)

    for block in (b for b in rec["blocks"] if b.get("order") is None):
        if not ordered:
            ordered.append(block)
            continue
        cx, cy = center(block)
        k = min(
            range(len(ordered)),
            key=lambda i: (center(ordered[i])[0] - cx) ** 2 + (center(ordered[i])[1] - cy) ** 2,
        )
        ordered.insert(k + int(cy > center(ordered[k])[1]), block)
    return [line for block in ordered for line in md_to_lines(str(block.get("text", "")))]


def loop_ratio(text: str) -> float:
    text = re.sub(r"\s+", " ", text)
    if len(text) < 600:
        return 0.0
    chunks = [text[i : i + 30] for i in range(0, len(text) - 30, 10)]
    return 1 - len(set(chunks)) / len(chunks)


def norm(text: str) -> str:
    text = cc.convert(unicodedata.normalize("NFKC", text))
    return "".join(char for char in text if unicodedata.category(char)[0] not in "PSZC")


def bigrams(text: str) -> list[str]:
    return [text[i : i + 2] for i in range(max(0, len(text) - 1))]


gold = {}
for line in GOLDEN.read_text(encoding="utf-8").splitlines():
    rec = json.loads(line)
    if rec["id"].split("__p", 1)[0] in BOOKS:
        gold[rec["id"]] = rec.get("zh", "")

texts: dict[str, dict[int, dict[str, str]]] = defaultdict(lambda: defaultdict(dict))
times: dict[str, dict[str, list[float]]] = defaultdict(lambda: defaultdict(list))

for book in BOOKS:
    for path in sorted((RAW / book).glob("*_shard*.jsonl")):
        engine = re.sub(r"_retry$", "", path.name.split("_shard")[0])
        if engine not in SYSTEMS:
            continue
        for line in path.read_text(encoding="utf-8").splitlines():
            try:
                rec = json.loads(line)
            except json.JSONDecodeError:
                continue
            page = int(rec["page"])
            text = "\n".join(page_lines(rec)).strip()
            sec = rec.get("sec")
            if engine != "vote" and isinstance(sec, (int, float)):
                times[book][engine].append(float(sec))
            if engine == "vote":
                if text:
                    texts[book][page][engine] = text
                continue
            if not text or rec.get("hit_max") or loop_ratio(text) > 0.3:
                continue
            texts[book][page][engine] = text


def blank_acc() -> dict[str, float]:
    return {
        "pages": 0,
        "ref_chars": 0,
        "pred_chars": 0,
        "char_errors": 0,
        "matches": 0,
        "ref_bigrams": 0,
        "bigram_errors": 0,
        "time_sum": 0,
        "time_pages": 0,
    }


acc: dict[tuple[str, str], dict[str, float]] = defaultdict(blank_acc)
total_acc: dict[str, dict[str, float]] = defaultdict(blank_acc)

for book in BOOKS:
    common_pages = [
        page
        for page, engines in texts[book].items()
        if all(engine in engines for engine in ("clc", "hunyuan", "paddle"))
        and gold.get(f"{book}__p{page + 1}", "").strip()
    ]
    for system in SYSTEMS:
        target = acc[(book, system)]
        for page in common_pages:
            ref = norm(gold[f"{book}__p{page + 1}"])
            pred = norm(texts[book][page].get(system, ""))
            ref_bg, pred_bg = bigrams(ref), bigrams(pred)
            target["pages"] += 1
            target["ref_chars"] += len(ref)
            target["pred_chars"] += len(pred)
            target["char_errors"] += min(Levenshtein.distance(ref, pred), len(ref))
            target["matches"] += sum(
                i2 - i1
                for tag, i1, i2, _, _ in Levenshtein.opcodes(ref, pred)
                if tag == "equal"
            )
            target["ref_bigrams"] += len(ref_bg)
            target["bigram_errors"] += min(Levenshtein.distance(ref_bg, pred_bg), len(ref_bg))
        if system != "vote":
            target["time_sum"] = sum(times[book][system])
            target["time_pages"] = len(times[book][system])
        for key, value in target.items():
            total_acc[system][key] += value


def finish(system: str, book: str | None, values: dict[str, float]) -> dict:
    precision = values["matches"] / values["pred_chars"] if values["pred_chars"] else 0
    recall = values["matches"] / values["ref_chars"] if values["ref_chars"] else 0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0
    return {
        "system": system,
        "system_label": SYSTEM_LABELS[system],
        "book": book or "TỔNG 3 SÁCH",
        "book_label": BOOK_LABELS.get(book, "TỔNG 3 SÁCH") if book else "TỔNG 3 SÁCH",
        "pages_evaluated": int(values["pages"]),
        "reference_characters": int(values["ref_chars"]),
        "cer": values["char_errors"] / values["ref_chars"] if values["ref_chars"] else None,
        "bigram_error_rate": values["bigram_errors"] / values["ref_bigrams"] if values["ref_bigrams"] else None,
        "precision": precision,
        "recall": recall,
        "f1": f1,
        "avg_seconds_per_page": (
            values["time_sum"] / values["time_pages"] if values["time_pages"] else None
        ),
    }


rows = []
for system in SYSTEMS:
    for book in BOOKS:
        rows.append(finish(system, book, acc[(book, system)]))
    rows.append(finish(system, None, total_acc[system]))

OUT_DIR.mkdir(parents=True, exist_ok=True)
(OUT_DIR / "ocr_metrics.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
with (OUT_DIR / "ocr_metrics.csv").open("w", newline="", encoding="utf-8-sig") as handle:
    writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)

print(f"Wrote {len(rows)} metric rows to {OUT_DIR}")
