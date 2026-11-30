"""Score the two full-page HY-MT jobs and compare them with the Qwen baseline."""

import csv
import json
import re
from pathlib import Path
from statistics import mean
from zipfile import ZipFile

from sacrebleu.metrics import CHRF


HERE = Path(__file__).resolve().parent
BASELINE = HERE.parent
GOLDEN = BASELINE.parent / "dan_khe_ablation_20" / "inputs" / "golden_20_trang.zip"
SOURCES = ("test_dich", "test_chuoi")
HAN = re.compile(r"[㐀-鿿]")


def read_job(source, page_ids):
    job = HERE / "output" / source
    directory = job / source
    filenames = {f"{page}.txt" for page in page_ids}
    if {p.name for p in directory.glob("*.txt")} != filenames:
        raise ValueError(f"Page IDs do not match the selected 20 pages: {directory}")
    with ZipFile(job / f"{source}.zip") as archive:
        if archive.testzip() or {n for n in archive.namelist() if n.endswith(".txt")} != filenames:
            raise ValueError(f"Incomplete archive for {source}")
        for name in filenames:
            if archive.read(name) != (directory / name).read_bytes():
                raise ValueError(f"Archive differs from downloaded text: {name}")

    def read_json(name):
        return json.loads((job / name).read_text(encoding="utf-8"))

    summary = read_json("translation_summary.json")
    speed = read_json("speed_summary.json")
    chunks = [json.loads(line) for line in (job / "source_chunks.jsonl").read_text(encoding="utf-8").splitlines()]
    if len(chunks) != summary["total"] or {c["book"] for c in chunks} != set(page_ids):
        raise ValueError(f"Unexpected chunk coverage for {source}")
    hypotheses = [(directory / f"{page}.txt").read_text(encoding="utf-8").strip() for page in page_ids]
    return hypotheses, summary, speed


def write_csv(path, rows):
    with path.open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


def main():
    with (BASELINE / "trang_da_chon.csv").open(encoding="utf-8-sig", newline="") as file:
        page_ids = [row["id"] for row in csv.DictReader(file)]
    with ZipFile(GOLDEN) as archive:
        member = next(n for n in archive.namelist() if n.startswith("dich_chuan/") and n.endswith(".jsonl"))
        golden = {row["id"]: row["vi"] for line in archive.read(member).splitlines() if (row := json.loads(line))}
    if len(page_ids) != 20 or set(page_ids) != set(golden):
        raise ValueError("Golden does not match the selected 20 pages")
    refs = [golden[page] for page in page_ids]

    metric = CHRF(word_order=2)
    per_page = {page: {"id": page} for page in page_ids}
    totals = []
    for source in SOURCES:
        hypotheses, summary, speed = read_job(source, page_ids)
        models = {
            "HY-MT v2": hypotheses,
            "Qwen2.5": [(BASELINE / "output" / source / source / f"{page}.txt").read_text(encoding="utf-8").strip()
                        for page in page_ids],
        }
        for model, texts in models.items():
            page_scores = [metric.sentence_score(h, [r]).score for h, r in zip(texts, refs, strict=True)]
            for page, score, h, r in zip(page_ids, page_scores, texts, refs, strict=True):
                key = f"{source}_{'hymt' if model == 'HY-MT v2' else 'qwen'}"
                per_page[page][f"chrf_{key}"] = round(score, 2)
                per_page[page][f"ti_le_do_dai_{key}"] = round(len(h.split()) / len(r.split()), 4)
            totals.append({
                "luot": source,
                "model": model,
                "chrf_corpus": round(metric.corpus_score(texts, [refs]).score, 2),
                "chrf_trung_binh_trang": round(mean(page_scores), 2),
                "ti_le_ro_chu_han": round(sum(len(HAN.findall(h)) for h in texts) / max(1, sum(len(h.replace(" ", "")) for h in texts)), 4),
                "ti_le_do_dai": round(sum(len(h.split()) for h in texts) / sum(len(r.split()) for r in refs), 4),
                "trang_thieu": sum(not h or "[chưa dịch]" in h for h in texts),
                "doan_dat": summary["accepted"] if model == "HY-MT v2" else "",
                "tong_so_doan": summary["total"] if model == "HY-MT v2" else "",
                "thoi_gian_notebook_giay": speed["notebook_seconds"] if model == "HY-MT v2" else "",
            })

    destination = HERE / "output" / "evaluate"
    destination.mkdir(exist_ok=True)
    write_csv(destination / "tong_hop.csv", totals)
    write_csv(destination / "dich_trang.csv", list(per_page.values()))
    print(json.dumps(totals, ensure_ascii=False, indent=2))
    print(f"SacreBLEU signature: {metric.get_signature()}")


if __name__ == "__main__":
    main()
