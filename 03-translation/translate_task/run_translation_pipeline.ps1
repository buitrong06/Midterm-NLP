$ErrorActionPreference = 'Stop'

$root = Split-Path -Parent $PSScriptRoot
$outputRoot = Join-Path $PSScriptRoot 'output'
$logPath = Join-Path $outputRoot 'pipeline_monitor.log'
$env:PYTHONUTF8 = '1'
New-Item -ItemType Directory -Force -Path $outputRoot | Out-Null

$fullId = 'trongbui06/translate-full-3-han-viet-books'
$testDichId = 'trongbui06/translate-test-dich-golden'
$testChuoiId = 'trongbui06/translate-test-chuoi-voting'
$evaluateId = 'trongbui06/evaluate-ocr-translation-3-books'

function Write-ProgressLog([string]$message) {
    $line = "[$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')] $message"
    $line | Tee-Object -FilePath $logPath -Append
}

function Get-KernelStatus([string]$id) {
    for ($attempt = 1; $attempt -le 5; $attempt++) {
        $text = (& kaggle kernels status $id 2>&1 | Out-String).Trim()
        if ($LASTEXITCODE -eq 0 -and $text -match 'KernelWorkerStatus\.([A-Z_]+)') {
            return $Matches[1]
        }
        Write-ProgressLog "status retry $attempt for ${id}: $text"
        Start-Sleep -Seconds 15
    }
    throw "Cannot read status for $id"
}

function Wait-Kernels([hashtable]$jobs) {
    $last = @{}
    while ($true) {
        $allDone = $true
        foreach ($name in $jobs.Keys) {
            $status = Get-KernelStatus $jobs[$name]
            if ($last[$name] -ne $status) {
                Write-ProgressLog "$name -> $status"
                $last[$name] = $status
            }
            if ($status -in @('ERROR','CANCELLED')) {
                throw "$name ended with $status"
            }
            if ($status -ne 'COMPLETE') { $allDone = $false }
        }
        if ($allDone) { return }
        Start-Sleep -Seconds 45
    }
}

function Download-Kernel([string]$id, [string]$folder) {
    $target = Join-Path $outputRoot $folder
    New-Item -ItemType Directory -Force -Path $target | Out-Null
    Write-ProgressLog "Downloading $id -> $folder"
    & kaggle kernels output $id -p $target -q -o --page-size 200
    if ($LASTEXITCODE -ne 0) { throw "Download failed for $id" }
    Write-ProgressLog "Downloaded $id"
}

Set-Location $root
Write-ProgressLog 'Pipeline monitor started'

# Wait until one of the two current GPU batch slots is released, then push test_chuoi.
$pushedTestChuoi = $false
$lastFull = ''
$lastTestDich = ''
while (-not $pushedTestChuoi) {
    $fullStatus = Get-KernelStatus $fullId
    $testDichStatus = Get-KernelStatus $testDichId
    if ($lastFull -ne $fullStatus) { Write-ProgressLog "full_books -> $fullStatus"; $lastFull = $fullStatus }
    if ($lastTestDich -ne $testDichStatus) { Write-ProgressLog "test_dich -> $testDichStatus"; $lastTestDich = $testDichStatus }
    if ($fullStatus -in @('ERROR','CANCELLED') -or $testDichStatus -in @('ERROR','CANCELLED')) {
        throw 'A current translation kernel failed before test_chuoi could be pushed.'
    }
    if ($fullStatus -eq 'COMPLETE' -or $testDichStatus -eq 'COMPLETE') {
        Write-ProgressLog 'GPU slot available; pushing test_chuoi'
        $push = (& kaggle kernels push -p '.\translate_task\test_chuoi' --accelerator NvidiaTeslaT4 2>&1 | Out-String).Trim()
        if ($LASTEXITCODE -eq 0) {
            Write-ProgressLog $push
            $pushedTestChuoi = $true
            break
        }
        Write-ProgressLog "test_chuoi push retry: $push"
    }
    Start-Sleep -Seconds 45
}

Wait-Kernels ([ordered]@{
    full_books = $fullId
    test_dich = $testDichId
    test_chuoi = $testChuoiId
})

Download-Kernel $fullId 'full_books'
Download-Kernel $testDichId 'test_dich'
Download-Kernel $testChuoiId 'test_chuoi'

Write-ProgressLog 'Pushing final evaluation'
$evalPush = (& kaggle kernels push -p '.\translate_task\evaluate' 2>&1 | Out-String).Trim()
if ($LASTEXITCODE -ne 0) { throw "Evaluation push failed: $evalPush" }
Write-ProgressLog $evalPush

Wait-Kernels ([ordered]@{ evaluate = $evaluateId })
Download-Kernel $evaluateId 'evaluate'
Write-ProgressLog 'PIPELINE COMPLETE'
