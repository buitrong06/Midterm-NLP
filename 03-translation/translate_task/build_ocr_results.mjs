import fs from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { SpreadsheetFile, Workbook } from "@oai/artifact-tool";

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, "../..");
const metricsPath = path.join(here, "output/ocr_result_table/ocr_metrics.json");
const outputDir = path.join(root, "02-ocr/outputs/ocr_result_table_3_sach");
const metrics = JSON.parse(await fs.readFile(metricsPath, "utf8"));

const wb = Workbook.create();
const result = wb.worksheets.add("Kết quả OCR");
const method = wb.worksheets.add("Phương pháp");
const data = wb.worksheets.add("Dữ liệu");
const font = "Arial";

result.showGridLines = false;
method.showGridLines = false;
data.showGridLines = false;
result.tabColor = "#2F75B5";
method.tabColor = "#9DC3E6";

// Raw, typed source table.
data.getRange("A1:J1").values = [[
  "Hệ thống", "Sách", "Số trang đánh giá", "Số ký tự tham chiếu",
  "CER", "Bi-gram error", "Precision", "Recall", "F1", "Giây/trang"
]];
data.getRange("A2:J17").values = metrics.map(row => [
  row.system_label,
  row.book_label,
  row.pages_evaluated,
  row.reference_characters,
  row.cer,
  row.bigram_error_rate,
  row.precision,
  row.recall,
  row.f1,
  row.avg_seconds_per_page,
]);
data.getRange("A1:J17").format.font = { name: font, size: 10, color: "#1F1F1F" };
data.getRange("A1:J1").format = {
  fill: "#4472C4",
  font: { name: font, size: 10, bold: true, color: "#FFFFFF" },
  horizontalAlignment: "center",
  verticalAlignment: "center",
  wrapText: true,
  borders: { preset: "all", style: "thin", color: "#FFFFFF" },
};
data.getRange("C2:D17").format.numberFormat = "#,##0";
data.getRange("E2:I17").format.numberFormat = "0.0%";
data.getRange("J2:J17").format.numberFormat = "0.00";
data.getRange("A1:J17").format.borders = { preset: "all", style: "thin", color: "#D9E2F3" };
data.getRange("A1:J17").format.verticalAlignment = "center";
data.getRange("A2:B17").format.wrapText = true;
data.getRange("A:A").format.columnWidth = 22;
data.getRange("B:B").format.columnWidth = 48;
data.getRange("C:J").format.columnWidth = 17;
data.freezePanes.freezeRows(1);

// Main report styled after the supplied screenshot.
result.getRange("A2:H2").merge();
result.getRange("A2").values = [["BẢNG KẾT QUẢ OCR TRÊN 3 SÁCH"]];
result.getRange("A2:H2").format = {
  font: { name: font, size: 15, bold: true, color: "#1F4E78" },
  horizontalAlignment: "left",
  verticalAlignment: "center",
};
result.getRange("A3:H3").format.borders = { bottom: { style: "medium", color: "#5B9BD5" } };

result.getRange("A5:H5").values = [[
  "Mô hình / Hệ thống",
  "Sách được giao",
  "CER (%) ↓",
  "Bi-gram Token Error Rate (%) ↓",
  "Precision (%) ↑",
  "Recall (%) ↑",
  "F1-Score (%) ↑",
  "Thời gian TB (s/trang)",
]];

const outputRows = [];
const sourceRows = [];
let metricIndex = 0;
for (let systemIndex = 0; systemIndex < 4; systemIndex++) {
  const systemRows = metrics.slice(metricIndex, metricIndex + 4);
  metricIndex += 4;
  for (let i = 0; i < 4; i++) {
    const row = systemRows[i];
    let systemLabel = i === 0 ? row.system_label : "";
    if (row.system_label === "Bản Voting" && i === 1) systemLabel = "(Hợp nhất)";
    outputRows.push([systemLabel, row.book_label, null, null, null, null, null, row.avg_seconds_per_page === null ? "Chưa đo" : null]);
    sourceRows.push(metricIndex - 4 + i + 2);
  }
  if (systemIndex < 3) {
    outputRows.push(["", "", "", "", "", "", "", ""]);
    sourceRows.push(null);
  }
}

result.getRange("A6:H24").values = outputRows;
for (let i = 0; i < sourceRows.length; i++) {
  const sheetRow = i + 6;
  const sourceRow = sourceRows[i];
  if (sourceRow === null) continue;
  result.getRange(`C${sheetRow}:G${sheetRow}`).formulas = [[
    `='Dữ liệu'!E${sourceRow}`,
    `='Dữ liệu'!F${sourceRow}`,
    `='Dữ liệu'!G${sourceRow}`,
    `='Dữ liệu'!H${sourceRow}`,
    `='Dữ liệu'!I${sourceRow}`,
  ]];
  if (outputRows[i][7] !== "Chưa đo") {
    result.getRange(`H${sheetRow}`).formulas = [[`='Dữ liệu'!J${sourceRow}`]];
  }
}

result.getRange("A5:H5").format = {
  fill: "#D9EAF7",
  font: { name: font, size: 10, bold: true, color: "#1F4E78" },
  horizontalAlignment: "center",
  verticalAlignment: "center",
  wrapText: true,
  borders: { preset: "all", style: "thin", color: "#9FBAD0" },
};
result.getRange("A6:H24").format = {
  font: { name: font, size: 10, color: "#1F1F1F" },
  verticalAlignment: "center",
  borders: { preset: "all", style: "thin", color: "#B4C7E7" },
};
result.getRange("A6:B24").format.wrapText = true;
result.getRange("C6:G24").format.numberFormat = "0.0%";
result.getRange("H6:H24").format.numberFormat = "0.00";
result.getRange("C6:H24").format.horizontalAlignment = "center";

for (const row of [9, 14, 19, 24]) {
  result.getRange(`A${row}:H${row}`).format = {
    fill: "#EAF2F8",
    font: { name: font, size: 10, bold: true, color: "#1F1F1F" },
    borders: {
      top: { style: "medium", color: "#7EA6C9" },
      bottom: { style: "medium", color: "#7EA6C9" },
      left: { style: "thin", color: "#B4C7E7" },
      right: { style: "thin", color: "#B4C7E7" },
      insideVertical: { style: "thin", color: "#B4C7E7" },
    },
    verticalAlignment: "center",
  };
}
for (const row of [10, 15, 20]) {
  result.getRange(`A${row}:H${row}`).clear({ applyTo: "formats" });
  result.getRange(`A${row}:H${row}`).format.rowHeight = 8;
}

result.getRange("A26:D26").values = [["Kết quả kiểm tay 30 mẫu", "Số mẫu", "Tỉ lệ", "Diễn giải"]];
result.getRange("A27:D30").values = [
  ["Voting đúng", 9, 0.30, "Bản voting phù hợp ảnh gốc"],
  ["Tham chiếu đúng", 9, 0.30, "Golden phù hợp ảnh gốc"],
  ["Cả hai sai", 11, 11 / 30, "Cần dùng cách đọc đề xuất trong bảng kiểm tay"],
  ["Không rõ", 1, 1 / 30, "Ảnh cắt/nhòe, chưa đủ chắc chắn"],
];
result.getRange("A26:D26").format = {
  fill: "#D9EAF7",
  font: { name: font, size: 10, bold: true, color: "#1F4E78" },
  horizontalAlignment: "center",
  verticalAlignment: "center",
  borders: { preset: "all", style: "thin", color: "#9FBAD0" },
};
result.getRange("A27:D30").format = {
  font: { name: font, size: 10, color: "#1F1F1F" },
  borders: { preset: "all", style: "thin", color: "#B4C7E7" },
  verticalAlignment: "center",
};
result.getRange("B27:B30").format.numberFormat = "0";
result.getRange("C27:C30").format.numberFormat = "0.0%";
result.getRange("C27:C30").format.horizontalAlignment = "center";
result.getRange("D27:D30").format.wrapText = true;

result.getRange("A32:H34").values = [
  ["Ghi chú", "Các metric so sánh model dùng cùng tập trang có kết quả hợp lệ từ CLC, Hunyuan và Paddle. Golden do HunyuanOCR tạo nên CER thiên vị Hunyuan.", "", "", "", "", "", ""],
  ["CER chính thức của voting", "Bổ di: 44,8% | Gia giảm: 10,1% | Đan Khê: 0,3% (từ 4_danh_gia, gồm quy tắc trang thiếu).", "", "", "", "", "", ""],
  ["Trang bìa cuối", "Gia giảm p114 có golden không phù hợp ảnh bìa; giữ làm bằng chứng trong báo cáo.", "", "", "", "", "", ""],
];
result.getRange("B32:H32").merge();
result.getRange("B33:H33").merge();
result.getRange("B34:H34").merge();
result.getRange("A32:A34").format = { font: { name: font, size: 9, bold: true, color: "#1F4E78" }, verticalAlignment: "top" };
result.getRange("B32:H34").format = { font: { name: font, size: 9, italic: true, color: "#595959" }, wrapText: true, verticalAlignment: "top" };

result.getRange("A:A").format.columnWidth = 22;
result.getRange("B:B").format.columnWidth = 42;
result.getRange("C:C").format.columnWidth = 13;
result.getRange("D:D").format.columnWidth = 22;
result.getRange("E:G").format.columnWidth = 14;
result.getRange("H:H").format.columnWidth = 18;
result.getRange("2:2").format.rowHeight = 28;
result.getRange("5:5").format.rowHeight = 44;
result.getRange("6:24").format.rowHeight = 31;
result.getRange("26:30").format.rowHeight = 28;
result.getRange("32:34").format.rowHeight = 34;
result.freezePanes.freezeRows(5);

// Method and source documentation.
method.getRange("A2:F2").merge();
method.getRange("A2").values = [["PHƯƠNG PHÁP TÍNH VÀ NGUỒN DỮ LIỆU"]];
method.getRange("A2:F2").format = { font: { name: font, size: 14, bold: true, color: "#1F4E78" } };
method.getRange("A4:B4").values = [["Chỉ số", "Định nghĩa sử dụng trong bảng"]];
method.getRange("A5:B9").values = [
  ["CER", "Khoảng cách Levenshtein trên chuỗi đã chuẩn hóa, chia số ký tự tham chiếu; bỏ dấu câu, khoảng trắng và chuẩn hóa giản/phồn bằng OpenCC."],
  ["Bi-gram Token Error Rate", "Khoảng cách Levenshtein trên chuỗi bi-gram ký tự chồng lấp, chia số bi-gram tham chiếu."],
  ["Precision", "Số ký tự khớp theo căn chỉnh Levenshtein chia tổng ký tự OCR."],
  ["Recall", "Số ký tự khớp theo căn chỉnh Levenshtein chia tổng ký tự tham chiếu."],
  ["F1-Score", "Trung bình điều hòa của Precision và Recall."],
];
method.getRange("A11:B11").values = [["Phạm vi", "Mô tả"]];
method.getRange("A12:B15").values = [
  ["Tập trang so sánh", "Chỉ dùng trang có kết quả hợp lệ của cả CLC, Hunyuan và Paddle: Bổ di 70 trang; Gia giảm 111 trang; Đan Khê 162 trang."],
  ["Thời gian", "Trung bình trường sec trên toàn bộ record OCR đã chạy của từng engine. Voting chưa ghi thời gian theo trang nên để Chưa đo."],
  ["CER voting chính thức", "4_danh_gia tính riêng trên toàn bộ trang golden theo quy tắc trang thiếu; số này được ghi chú ở sheet Kết quả OCR."],
  ["Hạn chế", "Golden được tạo bởi HunyuanOCR nên CER và các metric chuỗi có thiên lệch thuận lợi cho Hunyuan."],
];
method.getRange("A17:B17").values = [["Nguồn", "Đường dẫn"]];
method.getRange("A18:B21").values = [
  ["Golden OCR", "golden/golden_Bùi Nguyễn Đức Trọng/golden.jsonl"],
  ["OCR raw và voting", "ocr_task/artifacts/combined/ocr_raw/"],
  ["Đánh giá chính thức", "translate_task/output/evaluate_ocr/cer_trang.csv"],
  ["Kiểm tay", "outputs/ocr_manual_review_30/kiem_tay_30_ket_qua.xlsx"],
];
for (const header of ["A4:B4", "A11:B11", "A17:B17"]) {
  method.getRange(header).format = {
    fill: "#D9EAF7",
    font: { name: font, size: 10, bold: true, color: "#1F4E78" },
    horizontalAlignment: "center",
    verticalAlignment: "center",
    borders: { preset: "all", style: "thin", color: "#9FBAD0" },
  };
}
for (const body of ["A5:B9", "A12:B15", "A18:B21"]) {
  method.getRange(body).format = {
    font: { name: font, size: 10, color: "#1F1F1F" },
    verticalAlignment: "top",
    wrapText: true,
    borders: { preset: "all", style: "thin", color: "#D9E2F3" },
  };
}
method.getRange("A:A").format.columnWidth = 28;
method.getRange("B:B").format.columnWidth = 95;
method.getRange("4:21").format.rowHeight = 34;

wb.recalculate();
await fs.mkdir(outputDir, { recursive: true });

const inspectMain = await wb.inspect({
  kind: "table",
  range: "Kết quả OCR!A2:H34",
  include: "values,formulas",
  tableMaxRows: 36,
  tableMaxCols: 8,
  maxChars: 12000,
});
await fs.writeFile(path.join(outputDir, "inspect_main.ndjson"), inspectMain.ndjson, "utf8");

const errors = await wb.inspect({
  kind: "match",
  searchTerm: "#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!",
  options: { useRegex: true, maxResults: 100 },
  summary: "final formula error scan",
});
await fs.writeFile(path.join(outputDir, "formula_errors.ndjson"), errors.ndjson, "utf8");

for (const [sheetName, range, file] of [
  ["Kết quả OCR", "A2:H34", "preview_results.png"],
  ["Phương pháp", "A2:B21", "preview_method.png"],
  ["Dữ liệu", "A1:J17", "preview_data.png"],
]) {
  const preview = await wb.render({ sheetName, range, scale: 1.25, format: "png" });
  await fs.writeFile(path.join(outputDir, file), new Uint8Array(await preview.arrayBuffer()));
}

const xlsx = await SpreadsheetFile.exportXlsx(wb);
await xlsx.save(path.join(outputDir, "bang_ket_qua_ocr_3_sach.xlsx"));
console.log(JSON.stringify({ outputDir, rows: metrics.length }));
