$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$jobs = @(
    @{ Dir = 'full_books'; Notebook = '2_dich_han_viet.ipynb' },
    @{ Dir = 'prepare_test_chuoi'; Notebook = '3_tao_input_test_chuoi.ipynb' },
    @{ Dir = 'test_dich'; Notebook = '2_dich_han_viet.ipynb' },
    @{ Dir = 'test_chuoi'; Notebook = '2_dich_han_viet.ipynb' },
    @{ Dir = 'evaluate_ocr'; Notebook = '4_danh_gia.ipynb' },
    @{ Dir = 'evaluate'; Notebook = '4_danh_gia.ipynb' }
)

$ids = @{}
foreach ($job in $jobs) {
    $dir = Join-Path $root $job.Dir
    $nbPath = Join-Path $dir $job.Notebook
    $metaPath = Join-Path $dir 'kernel-metadata.json'
    if (-not (Test-Path -LiteralPath $nbPath)) { throw "Missing notebook: $nbPath" }
    if (-not (Test-Path -LiteralPath $metaPath)) { throw "Missing metadata: $metaPath" }

    $null = Get-Content -LiteralPath $nbPath -Raw -Encoding UTF8 | ConvertFrom-Json
    $meta = Get-Content -LiteralPath $metaPath -Raw -Encoding UTF8 | ConvertFrom-Json
    if ($meta.code_file -ne $job.Notebook) { throw "code_file mismatch in $metaPath" }
    if ($ids.ContainsKey($meta.id)) { throw "Duplicate kernel id: $($meta.id)" }
    $ids[$meta.id] = $true
    Write-Output ("OK  {0,-20} {1}" -f $job.Dir, $meta.id)
}

$a = (Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $root 'test_dich\2_dich_han_viet.ipynb')).Hash
$b = (Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $root 'test_chuoi\2_dich_han_viet.ipynb')).Hash
if ($a -ne $b) { throw 'test_dich and test_chuoi notebooks differ; comparison would not be controlled.' }
Write-Output 'OK  test_dich and test_chuoi use identical translation notebooks.'
