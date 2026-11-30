Offline truncation audit
Run: python -X utf8 tinh_pivot_truncation.py
Requires Python standard library only. No network or GPU is needed.
The bundled script changes only the input paths from repository_script.py.
inputs/ablation contains the full baseline/dev/test page score tables.
inputs/ocr_raw contains the Hunyuan and baseline-pivot records for all 88 changed scored pages.
Other raw records are unnecessary for this calculation; denominators use the full score tables.
Expected: 7 worsening pages, maximum ratio 0.4726; 79 improving pages, minimum 0.7541.
Thresholds 0.50 through 0.75 block 8 pages, lose no improvements, remove 1112 edits;
estimated corpus CER is 12.0068%. This is retrospective analysis, not fresh held-out validation.
