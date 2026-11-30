"""Kiểm file nộp: python check_submission.py pairs.csv [...] (dòng lỗi -> <file>_loi.csv)."""
from __future__ import annotations

import re
import sys

import pandas as pd

REQUIRED = ["pair_id", "book_id", "zh", "vi", "sim", "zh_page", "vi_page", "sv_check"]
CJK = re.compile(r"[㐀-䶿一-鿿豈-﫿\U00020000-\U0002ffff]")
LATIN = re.compile(r"[A-Za-zÀ-ỹĐđ]")
VI_MARK = re.compile(r"[À-ỹĐđ]")
CHECK_OK = {"dung", "sai", "sua", "đúng", "sửa"}


def check(path: str) -> bool:
    df = pd.read_csv(path, dtype=str, keep_default_na=False)
    print(f"\n=== {path}: {len(df)} cặp")
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        print(f"  [NẶNG] thiếu cột: {missing}")
        return False
    issues = {}

    def flag(mask, name):
        for i in df.index[mask]:
            issues.setdefault(i, []).append(name)
        return int(mask.sum())

    zh_cjk = df["zh"].map(lambda s: len(CJK.findall(s)))
    zh_lat = df["zh"].map(lambda s: len(LATIN.findall(s)))
    vi_lat = df["vi"].map(lambda s: len(LATIN.findall(s)))
    vi_cjk = df["vi"].map(lambda s: len(CJK.findall(s)))
    vi_words = df["vi"].map(lambda s: len(s.split()))
    sv = df["sv_check"].str.strip().str.lower()

    hard = {
        "ô trống": flag((df["zh"].str.strip() == "") | (df["vi"].str.strip() == ""), "o_trong"),
        "zh không phải chữ Hán": flag(zh_cjk < 0.6 * (zh_cjk + zh_lat).clip(lower=1), "zh_khong_han"),
        "vi không phải tiếng Việt": flag((vi_lat < 0.6 * (vi_lat + vi_cjk).clip(lower=1))
                                         | ~df["vi"].str.contains(VI_MARK), "vi_khong_viet"),
        "cặp trùng nguyên văn": flag(df.duplicated(["zh", "vi"], keep="first"), "trung"),
        "pair_id trùng": flag(df["pair_id"].duplicated(keep="first"), "pair_id_trung"),
        "sv_check sai giá trị": flag((sv != "") & ~sv.isin(CHECK_OK), "sv_check_sai"),
    }
    ratio = vi_words / zh_cjk.clip(lower=1)
    warn = {
        "độ dài lệch (âm tiết Việt / chữ Hán < 0,4 hoặc > 6)": flag((ratio < 0.4) | (ratio > 6), "lech_do_dai"),
        "câu Hán quá ngắn (< 3 chữ)": flag(zh_cjk < 3, "zh_qua_ngan"),
        "zh trùng nhưng vi khác": flag(df.duplicated("zh", keep=False) & ~df.duplicated(["zh", "vi"], keep=False),
                                       "zh_trung_vi_khac"),
    }
    if "flags" in df.columns:
        warn["vi là phiên âm (flags)"] = flag(df["flags"].str.contains("phien_am"), "phien_am")
    for k, v in hard.items():
        print(f"  [{'NẶNG' if v else ' ok '}] {k}: {v}")
    for k, v in warn.items():
        print(f"  [{'cảnh báo' if v else '   ok   '}] {k}: {v}")
    n_checked = int(sv.isin(CHECK_OK).sum())
    print(f"  Đã soát tay: {n_checked} cặp" + (f" — đúng {int(sv.isin({'dung', 'đúng'}).sum())}, "
                                                f"sai {int((sv == 'sai').sum())}, sửa {int(sv.isin({'sua', 'sửa'}).sum())}"
                                                if n_checked else " (nên soát ít nhất 100 cặp ngẫu nhiên)"))
    if issues:
        out = path.rsplit(".", 1)[0] + "_loi.csv"
        bad = df.loc[sorted(issues)].assign(loi=[",".join(issues[i]) for i in sorted(issues)])
        bad.to_csv(out, index=False, encoding="utf-8-sig")
        print(f"  -> {len(bad)} dòng có vấn đề: {out}")
    ok = not any(hard.values())
    print("  KẾT QUẢ:", "ĐẠT" if ok else "CHƯA ĐẠT (sửa lỗi NẶNG)")
    return ok


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    results = [check(p) for p in sys.argv[1:]]
    sys.exit(0 if all(results) else 1)
