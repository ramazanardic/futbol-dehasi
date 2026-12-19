# Futbol Dehası masaüstü uygulaması için Masaüstü ve Başlat menüsü kısayolu oluşturur (tek seferlik).
# Kullanım (depo klasöründe):  powershell -ExecutionPolicy Bypass -File scripts\uygulama_kisayol.ps1
# Kısayol pythonw.exe ile scripts\uygulama_baslat.pyw'yi açar: konsol penceresi görünmez, simge uygulamanın kendi simgesidir.
# Kaldırmak için: -Kaldir

param([switch]$Kaldir)

$ErrorActionPreference = "Stop"
$depo = Split-Path -Parent $PSScriptRoot
$baslatici = Join-Path $depo "scripts\uygulama_baslat.pyw"
$simge = Join-Path $depo "src\quantfoot\uygulama\simge.ico"
$ad = "Futbol Dehası.lnk"
$hedefler = @(
    (Join-Path ([Environment]::GetFolderPath("Desktop")) $ad),
    (Join-Path ([Environment]::GetFolderPath("Programs")) $ad)
)

if ($Kaldir) {
    foreach ($h in $hedefler) { if (Test-Path $h) { Remove-Item $h; Write-Host "Kaldırıldı: $h" } }
    exit 0
}

$pythonw = $null
foreach ($aday in @("pythonw.exe")) {
    $komut = Get-Command $aday -ErrorAction SilentlyContinue | Where-Object { $_.Source -notlike "*WindowsApps*" } | Select-Object -First 1
    if ($komut) { $pythonw = $komut.Source }
}
if (-not $pythonw) {
    $python = (Get-Command python.exe -ErrorAction SilentlyContinue | Where-Object { $_.Source -notlike "*WindowsApps*" } | Select-Object -First 1).Source
    if ($python) { $pythonw = Join-Path (Split-Path $python) "pythonw.exe" }
}
if (-not $pythonw -or -not (Test-Path $pythonw)) { throw "pythonw.exe bulunamadı. Python 3.11+ kurulu olmalı." }

& (Join-Path (Split-Path $pythonw) "python.exe") -c "import webview" 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Warning "pywebview kurulu değil. Önce depo klasöründe çalıştırın:  python -m pip install -e "".[app]"""
}

$kabuk = New-Object -ComObject WScript.Shell
foreach ($h in $hedefler) {
    $k = $kabuk.CreateShortcut($h)
    $k.TargetPath = $pythonw
    $k.Arguments = "`"$baslatici`""
    $k.WorkingDirectory = $depo
    $k.IconLocation = "$simge,0"
    $k.Description = "Futbol Dehası: günün tahminleri ve maç analizi (yalnız bu bilgisayarda)"
    $k.Save()
    Write-Host "Oluşturuldu: $h"
}
