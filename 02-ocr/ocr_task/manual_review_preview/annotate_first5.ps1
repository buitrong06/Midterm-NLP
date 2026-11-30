$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing

$workspace = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
$sourceDir = Join-Path $workspace 'manual_review_inputs\manual_check_first5'
$outputDir = $PSScriptRoot

function Write-AnnotatedPage {
    param(
        [string]$SourceName,
        [string]$OutputName,
        [array]$Marks
    )

    $sourcePath = Join-Path $sourceDir $SourceName
    $outputPath = Join-Path $outputDir $OutputName
    $source = [System.Drawing.Image]::FromFile($sourcePath)
    try {
        $bitmap = New-Object System.Drawing.Bitmap($source.Width, $source.Height)
        $graphics = [System.Drawing.Graphics]::FromImage($bitmap)
        try {
            $graphics.DrawImage($source, 0, 0, $source.Width, $source.Height)
            $graphics.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
            $font = New-Object System.Drawing.Font('Arial', 30, [System.Drawing.FontStyle]::Bold)
            $contextPen = New-Object System.Drawing.Pen([System.Drawing.Color]::Red, 7)
            $targetPen = New-Object System.Drawing.Pen([System.Drawing.Color]::Gold, 7)
            $labelBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::Red)
            try {
                foreach ($mark in $Marks) {
                    $c = $mark.Context
                    $t = $mark.Target
                    $graphics.DrawRectangle($contextPen, $c[0], $c[1], $c[2], $c[3])
                    $graphics.DrawRectangle($targetPen, $t[0], $t[1], $t[2], $t[3])
                    $graphics.DrawString([string]$mark.Number, $font, $labelBrush, $c[0], [Math]::Max(0, $c[1] - 42))
                }
            }
            finally {
                $font.Dispose()
                $contextPen.Dispose()
                $targetPen.Dispose()
                $labelBrush.Dispose()
            }
        }
        finally {
            $graphics.Dispose()
        }
        $bitmap.Save($outputPath, [System.Drawing.Imaging.ImageFormat]::Png)
        $bitmap.Dispose()
    }
    finally {
        $source.Dispose()
    }
}

Write-AnnotatedPage 'p11.png' 'page11_items.png' @(
    @{ Number = 1; Context = @(1050, 200, 165, 430); Target = @(1110, 455, 75, 120) }
)

Write-AnnotatedPage 'p17.png' 'page17_items.png' @(
    @{ Number = 2; Context = @(1270, 600, 500, 1110); Target = @(1340, 625, 105, 170) }
)

Write-AnnotatedPage 'p21.png' 'page21_items.png' @(
    @{ Number = 3; Context = @(995, 170, 220, 480); Target = @(1040, 190, 90, 260) },
    @{ Number = 4; Context = @(620, 600, 130, 570); Target = @(635, 900, 100, 180) },
    @{ Number = 5; Context = @(170, 600, 190, 1110); Target = @(205, 970, 105, 220) }
)

Get-ChildItem -LiteralPath $outputDir -Filter 'page*_items.png' | Select-Object FullName, Length
