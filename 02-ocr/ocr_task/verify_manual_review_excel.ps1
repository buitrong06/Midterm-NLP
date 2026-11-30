$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$xlsx = Join-Path $root 'outputs\ocr_manual_review_30\kiem_tay_30_ket_qua.xlsx'
$pdf = Join-Path $root 'outputs\ocr_manual_review_30\qa_preview.pdf'
$excel = $null
$workbook = $null
try {
    $excel = New-Object -ComObject Excel.Application
    $excel.Visible = $false
    $excel.DisplayAlerts = $false
    $workbook = $excel.Workbooks.Open($xlsx, 0, $true)
    $detail = $workbook.Worksheets.Item('Kiem tay')
    $summary = $workbook.Worksheets.Item('Tong hop')
    $excel.CalculateFull()
    $counts = [ordered]@{
        total = $summary.Range('B4').Value2
        vote = $summary.Range('B5').Value2
        tham_chieu = $summary.Range('B6').Value2
        ca_hai_sai = $summary.Range('B7').Value2
        khong_ro = $summary.Range('B8').Value2
        confidence_high = $summary.Range('E4').Value2
        confidence_medium = $summary.Range('E5').Value2
        confidence_low = $summary.Range('E6').Value2
        last_id = $detail.Range('A31').Value2
        last_decision = $detail.Range('H31').Value2
    }
    $detail.PageSetup.Orientation = 2
    $detail.PageSetup.Zoom = $false
    $detail.PageSetup.FitToPagesWide = 1
    $detail.PageSetup.FitToPagesTall = $false
    $detail.PageSetup.PrintArea = '$A$1:$K$31'
    $summary.PageSetup.Orientation = 2
    $summary.PageSetup.Zoom = $false
    $summary.PageSetup.FitToPagesWide = 1
    $summary.PageSetup.FitToPagesTall = 1
    $summary.PageSetup.PrintArea = '$A$1:$G$10'
    $workbook.ExportAsFixedFormat(0, $pdf)
    $counts | ConvertTo-Json -Compress
}
finally {
    if ($workbook) { $workbook.Close($false) }
    if ($excel) { $excel.Quit() }
    if ($summary) { [void][Runtime.InteropServices.Marshal]::ReleaseComObject($summary) }
    if ($detail) { [void][Runtime.InteropServices.Marshal]::ReleaseComObject($detail) }
    if ($workbook) { [void][Runtime.InteropServices.Marshal]::ReleaseComObject($workbook) }
    if ($excel) { [void][Runtime.InteropServices.Marshal]::ReleaseComObject($excel) }
    [GC]::Collect()
    [GC]::WaitForPendingFinalizers()
}
