$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing

$workspace = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
$sourceDir = Join-Path $workspace 'manual_review_inputs\manual_check_remaining'
$outputDir = Join-Path $sourceDir 'crops'
New-Item -ItemType Directory -Force -Path $outputDir | Out-Null

$items = @(
    @{N=6;  F='bo_p27.png'; W=1600; H=1492; B=@(1080,490,1280,1440)},
    @{N=7;  F='bo_p27.png'; W=1600; H=1492; B=@(970,480,1140,1280)},
    @{N=8;  F='bo_p28.png'; W=1600; H=1492; B=@(330,120,510,560)},
    @{N=9;  F='bo_p41.png'; W=1600; H=1492; B=@(130,120,320,570)},
    @{N=10; F='bo_p47.png'; W=1600; H=1492; B=@(220,480,570,1450)},
    @{N=11; F='bo_p49.png'; W=1600; H=1492; B=@(390,120,720,570)},
    @{N=12; F='bo_p52.png'; W=1600; H=1492; B=@(830,120,1080,570)},
    @{N=13; F='bo_p56.png'; W=1600; H=1492; B=@(650,120,1130,560)},
    @{N=14; F='bo_p58.png'; W=1600; H=1492; B=@(1180,110,1450,570)},
    @{N=15; F='bo_p61.png'; W=1600; H=1492; B=@(650,500,850,1450)},
    @{N=16; F='bo_p65.png'; W=1600; H=1492; B=@(120,490,420,1450)},
    @{N=17; F='bo_p66.png'; W=1600; H=1492; B=@(130,480,390,1450)},
    @{N=18; F='bo_p70.png'; W=1600; H=1492; B=@(170,480,440,1450)},
    @{N=19; F='bo_p74.png'; W=1600; H=1492; B=@(420,480,680,1450)},
    @{N=20; F='bo_p78.png'; W=1600; H=1492; B=@(270,480,550,1450)},
    @{N=21; F='gia_p17.png';W=1600; H=1409; B=@(90,100,1460,1340)},
    @{N=22; F='gia_p33.png';W=1600; H=1409; B=@(940,120,1460,1350)},
    @{N=23; F='gia_p37.png';W=1600; H=1409; B=@(930,120,1140,1330)},
    @{N=24; F='gia_p50.png';W=1600; H=1409; B=@(610,120,1450,1330)},
    @{N=25; F='gia_p61.png';W=1600; H=1409; B=@(390,110,990,1320)},
    @{N=26; F='gia_p7.png'; W=1600; H=1409; B=@(1090,100,1480,1360)},
    @{N=27; F='gia_p70.png';W=1600; H=1409; B=@(850,110,1380,1310)},
    @{N=28; F='gia_p76.png';W=1600; H=1409; B=@(80,110,910,1340)},
    @{N=29; F='gia_p84.png';W=1600; H=1453; B=@(370,120,1470,1380)},
    @{N=30; F='gia_p9.png'; W=1600; H=1456; B=@(820,80,1340,1420)}
)

foreach ($item in $items) {
    $path = Join-Path $sourceDir $item.F
    $source = [System.Drawing.Image]::FromFile($path)
    try {
        $sx = $source.Width / $item.W
        $sy = $source.Height / $item.H
        $b = $item.B
        $x = [Math]::Max(0, [int]($b[0] * $sx))
        $y = [Math]::Max(0, [int]($b[1] * $sy))
        $right = [Math]::Min($source.Width, [int]($b[2] * $sx))
        $bottom = [Math]::Min($source.Height, [int]($b[3] * $sy))
        $rect = New-Object System.Drawing.Rectangle($x, $y, ($right - $x), ($bottom - $y))
        $crop = New-Object System.Drawing.Bitmap($rect.Width, $rect.Height)
        $graphics = [System.Drawing.Graphics]::FromImage($crop)
        try {
            $graphics.DrawImage($source, (New-Object System.Drawing.Rectangle(0, 0, $rect.Width, $rect.Height)), $rect, [System.Drawing.GraphicsUnit]::Pixel)
        }
        finally { $graphics.Dispose() }
        $name = 'item_{0:D2}.png' -f $item.N
        $crop.Save((Join-Path $outputDir $name), [System.Drawing.Imaging.ImageFormat]::Png)
        $crop.Dispose()
    }
    finally { $source.Dispose() }
}

Get-ChildItem -LiteralPath $outputDir -Filter '*.png' | Select-Object Name, Length
