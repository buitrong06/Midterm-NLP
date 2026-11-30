$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path

$expected = @{
    "Bo di chan truyen y hoc nguyen luu - quyen 7" = "Bổ_di_chân_truyền_y_học_nguyên_lưu_-_quyển_7"
    "Dan Khe tam phap" = "Đan_Khê_tâm_pháp"
    "Gia giam thap tam phuong" = "Gia_giảm_thập_tam_phương"
}

$notebooks = @(
    "paddle\1_ocr_paddle.ipynb",
    "hunyuan\1_ocr_hunyuan.ipynb",
    "clc\1_ocr_clc.ipynb",
    "voting\1_voting_ocr.ipynb"
)

foreach ($relative in $notebooks) {
    $path = Join-Path $root $relative
    $null = Get-Content -LiteralPath $path -Raw -Encoding utf8 | ConvertFrom-Json
    Write-Host "OK JSON notebook: $relative"
}

foreach ($relative in $notebooks[0..2]) {
    $path = Join-Path $root $relative
    $text = Get-Content -LiteralPath $path -Raw -Encoding utf8
    foreach ($pair in $expected.GetEnumerator()) {
        if (-not $text.Contains($pair.Key) -or -not $text.Contains($pair.Value)) {
            throw "Thiếu ánh xạ '$($pair.Key)' trong $relative"
        }
    }
    Write-Host "OK book mapping: $relative"
}

foreach ($dir in @("paddle", "hunyuan", "clc", "voting")) {
    $path = Join-Path $root "$dir\kernel-metadata.json"
    $metadata = Get-Content -LiteralPath $path -Raw -Encoding utf8 | ConvertFrom-Json
    if (-not $metadata.id -or -not $metadata.code_file) {
        throw "Metadata không hợp lệ: $path"
    }
    Write-Host "OK kernel metadata: $dir -> $($metadata.id)"
}

$golden = Join-Path $root "golden_dataset\golden.jsonl"
$goldRows = Get-Content -LiteralPath $golden -Encoding utf8 | ForEach-Object { $_ | ConvertFrom-Json }
$goldIds = @($goldRows | ForEach-Object { $_.id -replace "__p\d+$", "" } | Sort-Object -Unique)
foreach ($id in $expected.Values) {
    if ($id -notin $goldIds) {
        throw "Golden không có ID sách: $id"
    }
}
Write-Host "OK golden: $($goldRows.Count) trang, có đủ 3 ID mục tiêu"
Write-Host "WORKSPACE VALID"
