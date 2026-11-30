$ErrorActionPreference = 'Stop'

$root = Split-Path -Parent $PSScriptRoot
$csvPath = Join-Path $root 'ocr_task\artifacts\combined\kiem_tay.csv'
$outDir = Join-Path $root 'outputs\ocr_manual_review_30'
$outPath = Join-Path $outDir 'kiem_tay_30_ket_qua.xlsx'

$decisions = @(
    @('tham_chieu','Ảnh có 五; voting bỏ sót ký tự.','Phía trên, gần mép phải/gáy sách','Trung bình'),
    @('tham_chieu','Cụm trên ảnh là 血虚宜用川芎.','Nửa dưới, phía phải','Cao'),
    @('tham_chieu','Cột kế bên đọc 火寒厥.','Phía trên, gần gáy sách','Cao'),
    @('ca_hai_sai','Ký tự đúng là 草 trong 甘草一兩.','Nửa dưới, phía trái','Cao'),
    @('tham_chieu','Cụm trên ảnh là 百粒.','Nửa dưới, sát mép trái','Cao'),
    @('ca_hai_sai','Đọc đúng: 湯熨自左; vote bỏ sót, tham chiếu nhầm 熨 thành 步.','Nửa dưới, phía phải gần gáy','Trung bình'),
    @('vote','Ảnh thể hiện 不可忍者.','Nửa dưới, phía phải','Cao'),
    @('khong_ro','Vùng 積聚痛 bị cắt/nhòe, chưa đủ chắc chắn để chọn.','Phía trên, bên trái gần tiêu đề','Thấp'),
    @('vote','Ảnh thể hiện 肝血不足.','Phía trên, sát mép trái','Cao'),
    @('vote','Ảnh thể hiện 所藏無以收之.','Nửa dưới, phía trái','Cao'),
    @('ca_hai_sai','Đọc đúng: 偏墜者宜服內消正…; ký tự là 宜.','Phía trên, bên trái','Cao'),
    @('ca_hai_sai','Đọc đúng: 五六十丸; ký tự là 丸.','Phía trên, bên phải','Cao'),
    @('ca_hai_sai','Đoạn đúng: 灰土三兩，右為末，酒煮麵糊為丸; hai chuỗi bị lệch vị trí.','Phía trên, gần gáy sách','Cao'),
    @('ca_hai_sai','Đọc đúng: 以四君加枳實青皮; ký tự là 四君.','Phía trên, cột ngoài cùng bên phải','Cao'),
    @('vote','Ảnh thể hiện 湯浸蒸餅.','Nửa dưới, vùng giữa','Cao'),
    @('vote','Ảnh thể hiện 再煎一劑服之.','Nửa dưới, cột ngoài cùng bên trái','Cao'),
    @('tham_chieu','Ảnh thể hiện 夫痛於四肢.','Nửa dưới, phía trái','Cao'),
    @('tham_chieu','Đoạn 甘草三分，右細切…; ký tự cần xét là 右.','Nửa dưới, cột ngoài cùng bên trái','Cao'),
    @('ca_hai_sai','Đọc đúng: 脾氣熱則胃乾; ký tự là 氣熱.','Nửa dưới, phía trái','Cao'),
    @('vote','Ảnh thể hiện 所謂九蟲者一曰伏蟲; có 曰 rõ.','Nửa dưới, phía trái','Cao'),
    @('vote','Tiêu đề là 復元通氣散; ký tự cuối là 散.','Phía trên, cột ngoài cùng bên phải','Cao'),
    @('tham_chieu','Ảnh thể hiện 治背腹瘡毒.','Nửa phải trang','Cao'),
    @('vote','Ảnh là 瀉肝散; dạng 㵼 của vote gần hình OCR hơn, tham chiếu 㵐 không khớp.','Giữa trang, phía phải','Trung bình'),
    @('tham_chieu','Có chữ nhỏ 炒 sau 薏苡仁.','Vùng giữa trang','Cao'),
    @('ca_hai_sai','Đọc đúng: 緣驚膽動數而弦; ký tự là 弦.','Vùng giữa trang','Cao'),
    @('tham_chieu','Tiêu đề là 槐花散.','Phía trên, bên phải','Cao'),
    @('vote','Ảnh thể hiện 乾又浸三日.','Phía trên, lệch phải','Cao'),
    @('ca_hai_sai','Đọc đúng: 肥潤者蜜炙; ký tự là 蜜 (vote 密, tham chiếu 宻).','Nửa trái trang','Cao'),
    @('ca_hai_sai','Đọc đúng: 望轔羅妬 qua điểm chuyển cột; cả hai phương án đều sai.','Vùng giữa hai cột','Trung bình'),
    @('ca_hai_sai','Đọc đúng: 石蓮肉、黃芪、茯苓; ký tự là 芪.','Giữa trang, lệch phải','Cao')
)

$rows = Import-Csv -LiteralPath $csvPath -Encoding UTF8
if ($rows.Count -ne 30) { throw "Expected 30 rows, found $($rows.Count)." }
New-Item -ItemType Directory -Force -Path $outDir | Out-Null

$excel = $null
$workbook = $null
try {
    $excel = New-Object -ComObject Excel.Application
    $excel.Visible = $false
    $excel.DisplayAlerts = $false
    $workbook = $excel.Workbooks.Add()
    $detail = $workbook.Worksheets.Item(1)
    $detail.Name = 'Kiem tay'
    $summary = $workbook.Worksheets.Add()
    $summary.Name = 'Tong hop'

    $headers = @('id','ngu_canh','vote','tham_chieu','clc','hunyuan','paddle','ben_dung','ghi_chu','vi_tri_tuong_doi','do_tin_cay')
    for ($c = 0; $c -lt $headers.Count; $c++) { $detail.Cells.Item(1, $c + 1).Value2 = $headers[$c] }
    for ($r = 0; $r -lt $rows.Count; $r++) {
        $src = $rows[$r]
        $values = @($src.id,$src.ngu_canh,$src.vote,$src.tham_chieu,$src.clc,$src.hunyuan,$src.paddle,$decisions[$r][0],$decisions[$r][1],$decisions[$r][2],$decisions[$r][3])
        for ($c = 0; $c -lt $values.Count; $c++) { $detail.Cells.Item($r + 2, $c + 1).Value2 = [string]$values[$c] }
    }

    $used = $detail.Range('A1:K31')
    $used.WrapText = $true
    $used.VerticalAlignment = -4160
    $used.Borders.LineStyle = 1
    $used.Borders.Color = 12632256
    $header = $detail.Range('A1:K1')
    $header.Interior.Color = 7889456
    $header.Font.Color = 16777215
    $header.Font.Bold = $true
    $header.HorizontalAlignment = -4108
    $header.RowHeight = 30
    $widths = @(34,45,18,18,18,18,18,18,72,34,14)
    for ($c = 0; $c -lt $widths.Count; $c++) { $detail.Columns.Item($c + 1).ColumnWidth = $widths[$c] }
    $detail.Rows.Item('2:31').RowHeight = 45
    $detail.Range('A1:K31').AutoFilter() | Out-Null
    $detail.Activate()
    $excel.ActiveWindow.SplitRow = 1
    $excel.ActiveWindow.FreezePanes = $true

    for ($r = 2; $r -le 31; $r++) {
        switch ([string]$detail.Cells.Item($r,8).Value2) {
            'vote' { $detail.Cells.Item($r,8).Interior.Color = 14277081 }
            'tham_chieu' { $detail.Cells.Item($r,8).Interior.Color = 16247773 }
            'ca_hai_sai' { $detail.Cells.Item($r,8).Interior.Color = 14082550 }
            'khong_ro' { $detail.Cells.Item($r,8).Interior.Color = 13434879 }
        }
    }

    $summary.Range('A1:G1').Merge()
    $summary.Range('A1').Value2 = 'TỔNG HỢP KIỂM TAY KẾT QUẢ OCR'
    $summary.Range('A1:G1').Interior.Color = 7889456
    $summary.Range('A1:G1').Font.Color = 16777215
    $summary.Range('A1:G1').Font.Bold = $true
    $summary.Range('A1:G1').Font.Size = 16
    $summary.Range('A1:G1').HorizontalAlignment = -4108
    $summary.Range('A1:G1').RowHeight = 34
    $summary.Range('A3').Value2 = 'Chỉ số'
    $summary.Range('B3').Value2 = 'Giá trị'
    $summary.Range('A4').Value2 = 'Tổng số hàng'
    $summary.Range('A5').Value2 = 'Chọn vote'
    $summary.Range('A6').Value2 = 'Chọn tham chiếu'
    $summary.Range('A7').Value2 = 'Cả hai sai'
    $summary.Range('A8').Value2 = 'Không rõ'
    $summary.Range('B4').Formula = "=COUNTA('Kiem tay'!A2:A31)"
    $summary.Range('B5').Formula = "=COUNTIF('Kiem tay'!H2:H31,""vote"")"
    $summary.Range('B6').Formula = "=COUNTIF('Kiem tay'!H2:H31,""tham_chieu"")"
    $summary.Range('B7').Formula = "=COUNTIF('Kiem tay'!H2:H31,""ca_hai_sai"")"
    $summary.Range('B8').Formula = "=COUNTIF('Kiem tay'!H2:H31,""khong_ro"")"
    $summary.Range('D3').Value2 = 'Độ tin cậy'
    $summary.Range('E3').Value2 = 'Số hàng'
    $summary.Range('D4').Value2 = 'Cao'
    $summary.Range('D5').Value2 = 'Trung bình'
    $summary.Range('D6').Value2 = 'Thấp'
    $summary.Range('E4').Formula = "=COUNTIF('Kiem tay'!K2:K31,""Cao"")"
    $summary.Range('E5').Formula = "=COUNTIF('Kiem tay'!K2:K31,""Trung bình"")"
    $summary.Range('E6').Formula = "=COUNTIF('Kiem tay'!K2:K31,""Thấp"")"
    $summary.Range('A10:G10').Merge()
    $summary.Range('A10').Value2 = 'Ghi chú: ca_hai_sai nghĩa là ảnh gốc không khớp cả vote lẫn tham chiếu; cách đọc đề xuất nằm trong cột ghi_chu.'
    $summary.Range('A10:G10').Interior.Color = 13434879
    $summary.Range('A10:G10').Font.Italic = $true
    $summary.Range('A10:G10').WrapText = $true
    $summary.Range('A10:G10').RowHeight = 42
    $summary.Range('A3:B3').Interior.Color = 16247773
    $summary.Range('A3:B3').Font.Bold = $true
    $summary.Range('D3:E3').Interior.Color = 16247773
    $summary.Range('D3:E3').Font.Bold = $true
    $summary.Range('A3:B8').Borders.LineStyle = 1
    $summary.Range('D3:E6').Borders.LineStyle = 1
    $summary.Columns.Item(1).ColumnWidth = 27
    $summary.Columns.Item(2).ColumnWidth = 14
    $summary.Columns.Item(3).ColumnWidth = 4
    $summary.Columns.Item(4).ColumnWidth = 20
    $summary.Columns.Item(5).ColumnWidth = 14
    $summary.Columns.Item(6).ColumnWidth = 12
    $summary.Columns.Item(7).ColumnWidth = 12
    $summary.Activate()
    $excel.ActiveWindow.SplitRow = 1
    $excel.ActiveWindow.FreezePanes = $true

    $excel.CalculateFull()
    $workbook.SaveAs($outPath, 51)
    Write-Output $outPath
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
