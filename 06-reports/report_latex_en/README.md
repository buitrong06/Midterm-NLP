# English report

LaTeX source, figures, compiled PDF and the package used for the Prism handoff.

The reviewed English report is `CV07_Midterm_Report_EN.pdf`. Both ZIP packages
include the same PDF bytes as `bao_cao.pdf`, current LaTeX sources and offline
evidence. Page counts can change after corrections; the packaged PDF must match
the standalone PDF by SHA-256, not just by page count.

Compile `main.tex` twice with XeLaTeX. Install SimSun or Noto Serif CJK TC/SC;
the old partial font in earlier Prism archives is not used by the current source.

Offline evidence:

- `evidence/truncation_guard/README.txt`: run the included Python script using
  only the standard library. The package includes the 88 relevant pages' raw
  records, full score tables, extraction helper and length-ratio CSV.
- `evidence/ocr_translation/README.txt`: Đan Khê page 42 scan/crop, paired input
  chunks and unmodified translations documenting the 30-to-39 quantity error.
- `evidence/terminology_presence.csv`: exact source and case-insensitive output
  matches by page for the ten Đan Khê terms in the reference-input evaluation.
- `REVIEW_FIXES.txt`: the eight review points and their resolutions.

## Thư mục con

- [content](content/README.md) — content.
- [img](img/README.md) — img.

## Tệp trong thư mục

- [CV07_LaTeX_EN.zip](CV07_LaTeX_EN.zip)
- [CV07_Midterm_Report_EN.pdf](CV07_Midterm_Report_EN.pdf)
- [CV07_Report_Prism.zip](CV07_Report_Prism.zip)
- [main.tex](main.tex)
