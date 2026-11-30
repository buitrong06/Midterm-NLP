import json, os, glob, csv, hashlib

# Sinh lai 4 CSV trong thu muc nay tu shard OCR goc da co trong repo.
# Chay: python3 02-ocr/chuong_ocr_logs/bang/sinh_bang.py   (tu bat ky dau)
HERE = os.path.dirname(os.path.abspath(__file__))        # .../02-ocr/chuong_ocr_logs/bang
OUT  = os.path.dirname(HERE)                             # .../02-ocr/chuong_ocr_logs
REPO = os.path.dirname(os.path.dirname(OUT))             # goc repo
SRC  = os.path.join(REPO, "05-results", "ocr_raw")
BOOKS = ["Tân_san_phổ_tế_lương_phương", "Tĩnh_Vân_Trai_tập_nghiệm_phương"]
PHIEN = {
    "clc":     "nguyenthaoo/nlp-midterm-ocr-clc",
    "hunyuan": "nguyenthaoo/nlp-midterm-ocr-hunyuan",
    "paddle":  "nguyenthaoo/nlp-midterm-ocr-paddle-vl",
}
PHIEN_BU = {
    # Khong co phien Kaggle doi chung cho CLC va Paddle - xem README muc 2 diem 3
    "clc":     "KHONG_CO_PHIEN_KAGGLE",
    "hunyuan": "nguyenthaoo/nlp-midterm-ocr-last-six-hunyuan",
    "paddle":  "KHONG_CO_PHIEN_KAGGLE",
}
def hms(s):
    s = int(round(s)); return f"{s//3600}:{(s%3600)//60:02d}:{s%60:02d}"

def load(path):
    return [json.loads(l) for l in open(path, encoding="utf-8")]

# ---------- Bảng 1: thời gian OCR ----------
rows = []
agg = {}
for b in BOOKS:
    for eng in ["clc", "hunyuan", "paddle"]:
        for f in sorted(glob.glob(f"{SRC}/{b}/{eng}_shard*.jsonl")):
            if "layout" in f: continue
            recs = load(f)
            secs = [r["sec"] for r in recs if r.get("sec") is not None]
            name = os.path.basename(f)
            kind = "bo_sung" if "bo_sung" in name else "chinh"
            rows.append(dict(
                sach=b, engine=eng, shard=name, luot=kind,
                phien_kaggle=(PHIEN_BU if kind == "bo_sung" else PHIEN)[eng],
                so_trang=len(recs),
                trang_0based=f"{min(r['page'] for r in recs)}-{max(r['page'] for r in recs)}",
                tong_giay_ocr=round(sum(secs), 1), hh_mm_ss=hms(sum(secs)),
                giay_tb_moi_trang=round(sum(secs)/max(len(secs),1), 1),
            ))
            agg.setdefault((b, eng, kind), []).append(sum(secs))

with open(f"{OUT}/bang/bang_thoi_gian_ocr_theo_shard.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

# tổng hợp theo sách × engine (shard song song trên 2 GPU → cả Σ và ước tính wall-clock)
srows = []
for b in BOOKS:
    for eng in ["clc", "hunyuan", "paddle"]:
        main = agg.get((b, eng, "chinh"), [0.0]); bu = agg.get((b, eng, "bo_sung"), [0.0])
        tong = sum(main) + sum(bu)
        wall = max(main) + sum(bu)
        srows.append(dict(
            sach=b, engine=eng, so_shard_chinh=len(main),
            tong_giay_gpu=round(tong, 1), tong_hh_mm_ss=hms(tong),
            uoc_wall_clock_giay=round(wall, 1), uoc_wall_hh_mm_ss=hms(wall),
        ))
with open(f"{OUT}/bang/bang_thoi_gian_ocr_theo_sach.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.DictWriter(fh, fieldnames=list(srows[0].keys())); w.writeheader(); w.writerows(srows)

# ---------- Bảng 2: 6 trang chạy bù ----------
TARGET = {"Tân_san_phổ_tế_lương_phương": [121,122,123],
          "Tĩnh_Vân_Trai_tập_nghiệm_phương": [120,121,122]}
cer = {}
# cer_trang.csv day du (1.211 dong, tu notebook 4) khong nam trong repo;
# 6 dong can dung da trich san ra cer_trang_6_trang_bu.csv
for r in csv.DictReader(open(os.path.join(HERE, "cer_trang_6_trang_bu.csv"), encoding="utf-8-sig")):
    cer[r["id"]] = r
brows = []
for b, pages in TARGET.items():
    vote = {r["page"]: r for r in load(f"{SRC}/{b}/vote_shard0.jsonl")}
    per = {eng: {r["page"]: r for r in load(f"{SRC}/{b}/{eng}_shard_bo_sung.jsonl")}
           for eng in ["clc","hunyuan","paddle"]}
    for p0 in pages:
        pid = f"{b}__p{p0+1}"
        c = cer.get(pid, {})
        v = vote[p0]
        for eng in ["clc","hunyuan","paddle"]:
            r = per[eng][p0]
            brows.append(dict(
                id_trang=pid, trang_pdf_1based=p0+1, page_shard_0based=p0,
                model=eng, phien_kaggle=PHIEN_BU[eng],
                tep_shard_bo_sung=f"ocr_raw/{b}/{eng}_shard_bo_sung.jsonl",
                giay=r.get("sec"), so_ky_tu=len((r.get("text") or "")),
                truc_vote=v.get("truc"), dong_y_vote=round(v.get("dong_y",0),4),
                bo_vi_hong=",".join(v.get("bo_vi_hong") or []) or "-",
                so_ky_tu_vote=len(v.get("text") or ""),
                cer_trang_ban_chot=c.get("cer",""), so_chu_golden=c.get("so_chu_golden",""),
            ))
with open(f"{OUT}/bang/bang_6_trang_chay_bu.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.DictWriter(fh, fieldnames=list(brows[0].keys())); w.writeheader(); w.writerows(brows)

# ---------- Bảng 3: 4 đoạn hiệu đính ----------
pe = load(f"{OUT}/post_editing.jsonl")
prows = []
for d in pe:
    b = d["book"]; pg = d["pdf_page"]
    prows.append(dict(
        chunk_id=d["chunk_id"], book=b, chunk_index=d["chunk_index"], pdf_page=pg,
        reason_flags=",".join(d["reason_flags"]),
        anh_scan=f"anh_scan_hieu_dinh/{b}__pdf{pg:03d}.png",
        so_ky_tu_vi=len(d["vi"]),
    ))
with open(f"{OUT}/bang/bang_4_doan_hieu_dinh.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.DictWriter(fh, fieldnames=list(prows[0].keys())); w.writeheader(); w.writerows(prows)

print("=== theo sách ===")
for r in srows: print(r)
print("=== 6 trang bù (gọn) ===")
for r in brows:
    print(r["id_trang"], r["model"], r["giay"], "kt=",r["so_ky_tu"], "| truc",r["truc_vote"], "dong_y",r["dong_y_vote"], "cer",r["cer_trang_ban_chot"])
print("=== 4 đoạn ===")
for r in prows: print(r["book"], "pdf", r["pdf_page"], r["chunk_id"])
