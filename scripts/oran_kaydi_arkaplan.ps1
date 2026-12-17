<#
Nesine oran kaydını Windows'ta pencere açmadan, arka planda çalıştırır.

Kurar ya da günceller: kullanıcı oturumu açılınca başlayan, gizli "Nesine oran kaydi" zamanlanmış görevi.
Görev pythonw ile (konsol penceresi yok) şunu çalıştırır:
    scripts\oran_kaydi.py --dongu 10 --git-pull --git-push --keskin --log tahminler\oran_kaydi.log
Aynı adla görev varsa onu değiştirir, ikinci görev açmaz. Betik zaten tek kopya çalışır (kilit dosyası).
Görev ayrıca her 10 dakikada bir yeniden tetiklenir (bekçi): döngü çalışıyorsa yeni kopya kilidi alamayıp sessizce
çıkar; döngü çökmüş ya da kapanmışsa o kopya devralır. Böylece çökme ve kod güncellemesi elle müdahale istemez.

Kullanım (depo klasöründe):
    powershell -ExecutionPolicy Bypass -File scripts\oran_kaydi_arkaplan.ps1            # kur / güncelle ve başlat
    powershell -ExecutionPolicy Bypass -File scripts\oran_kaydi_arkaplan.ps1 -Yeniden   # yeni kodla yeniden başlat
    powershell -ExecutionPolicy Bypass -File scripts\oran_kaydi_arkaplan.ps1 -Durdur    # durdur (görev kalır, kapatılır)
    powershell -ExecutionPolicy Bypass -File scripts\oran_kaydi_arkaplan.ps1 -Kaldir    # durdur ve görevi sil
    powershell -ExecutionPolicy Bypass -File scripts\oran_kaydi_arkaplan.ps1 -GitHubsuz # GitHub'a göndermeden kur

Kurulumda bir tur önde (görünür) çalışır: GitHub girişi gerekiyorsa Git Credential Manager penceresi o an açılır,
sonraki arka plan turları kayıtlı girişi kullanır.
#>
param(
    [switch]$Yeniden,
    [switch]$Durdur,
    [switch]$Kaldir,
    [switch]$GitHubsuz,
    [int]$Dakika = 10
)

$ErrorActionPreference = "Stop"
$GorevAdi = "Nesine oran kaydi"
$Depo = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$Betik = Join-Path $Depo "scripts\oran_kaydi.py"
$Log = Join-Path $Depo "tahminler\oran_kaydi.log"

function Durdur-Kayit {
    $g = Get-ScheduledTask -TaskName $GorevAdi -ErrorAction SilentlyContinue
    if ($g) { Stop-ScheduledTask -TaskName $GorevAdi -ErrorAction SilentlyContinue }
    # Görev dışında (elle) başlatılmış kopyalar da dursun: komut satırında oran_kaydi.py geçen python süreçleri.
    Get-CimInstance Win32_Process -Filter "Name='python.exe' OR Name='pythonw.exe'" |
        Where-Object { $_.CommandLine -and $_.CommandLine -like "*oran_kaydi.py*" } |
        ForEach-Object {
            Write-Host "Durduruluyor: süreç $($_.ProcessId)"
            Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue
        }
    Start-Sleep -Seconds 2
    $kalan = Get-CimInstance Win32_Process -Filter "Name='python.exe' OR Name='pythonw.exe'" |
        Where-Object { $_.CommandLine -and $_.CommandLine -like "*oran_kaydi.py*" }
    if ($kalan) {
        $idler = ($kalan | ForEach-Object { $_.ProcessId }) -join ", "
        Write-Host "DURDURULAMADI: süreç $idler hâlâ çalışıyor. PowerShell'i 'Yönetici olarak çalıştır' ile açıp bu komutu yeniden deneyin."
        exit 1
    }
}

if ($Kaldir) {
    Durdur-Kayit
    if (Get-ScheduledTask -TaskName $GorevAdi -ErrorAction SilentlyContinue) {
        Unregister-ScheduledTask -TaskName $GorevAdi -Confirm:$false
    }
    Write-Host "Kaldırıldı: '$GorevAdi' görevi yok, kayıt çalışmıyor."
    exit 0
}

if ($Durdur) {
    # Bekçi tetiği görevi 10 dakikada bir başlatır: kalıcı durdurmak için görev kapatılır.
    if (Get-ScheduledTask -TaskName $GorevAdi -ErrorAction SilentlyContinue) {
        Disable-ScheduledTask -TaskName $GorevAdi | Out-Null
    }
    Durdur-Kayit
    Write-Host "Durduruldu. Yeniden başlatmak: powershell -ExecutionPolicy Bypass -File scripts\oran_kaydi_arkaplan.ps1 -Yeniden"
    exit 0
}

if ($Yeniden) {
    Durdur-Kayit
    if (Get-ScheduledTask -TaskName $GorevAdi -ErrorAction SilentlyContinue) {
        Enable-ScheduledTask -TaskName $GorevAdi | Out-Null
        Start-ScheduledTask -TaskName $GorevAdi
        Write-Host "Yeniden başladı (yeni kodla). Günlük: $Log"
        exit 0
    }
    Write-Host "'$GorevAdi' görevi yok; şimdi kuruluyor."
}

# --- Kur / güncelle ---
$python = (Get-Command python -ErrorAction SilentlyContinue).Source
$pythonw = (Get-Command pythonw -ErrorAction SilentlyContinue).Source
if (-not $pythonw -and $python) {
    $aday = Join-Path (Split-Path $python) "pythonw.exe"
    if (Test-Path $aday) { $pythonw = $aday }
}
if (-not $python -or -not $pythonw) {
    Write-Error "python / pythonw bulunamadı. Python'u PATH'e ekleyip yeniden deneyin."
}
# Microsoft Store'un sahte python'u (WindowsApps) zamanlanmış görevde çalışmaz.
if ($pythonw -like "*\WindowsApps\*") {
    $gercek = & $python -c "import sys, os; print(os.path.join(os.path.dirname(sys.executable), 'pythonw.exe'))"
    if ($gercek -and (Test-Path $gercek)) { $pythonw = $gercek }
}
New-Item -ItemType Directory -Force -Path (Split-Path $Log) | Out-Null

$gitBayrak = if ($GitHubsuz) { "" } else { " --git-push" }
Durdur-Kayit

Write-Host "Bir deneme turu (görünür) çalışıyor..."
Push-Location $Depo
try {
    if ($GitHubsuz) { & $python $Betik --git-pull --keskin }
    else { & $python $Betik --git-pull --git-push --keskin }
} finally { Pop-Location }

$argumanlar = "`"$Betik`" --dongu $Dakika --git-pull$gitBayrak --keskin --log `"$Log`""
$eylem = New-ScheduledTaskAction -Execute $pythonw -Argument $argumanlar -WorkingDirectory $Depo
$tetik = New-ScheduledTaskTrigger -AtLogOn -User "$env:USERDOMAIN\$env:USERNAME"
# Bekçi: süresiz, $Dakika dakikada bir. Döngü çalışıyorsa yeni kopya kilidi alamayıp sessizce çıkar.
$bekci = New-ScheduledTaskTrigger -Once -At (Get-Date).AddMinutes(2) -RepetitionInterval (New-TimeSpan -Minutes $Dakika)
$ayar = New-ScheduledTaskSettingsSet -Hidden -MultipleInstances IgnoreNew -ExecutionTimeLimit ([TimeSpan]::Zero) `
    -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable `
    -RestartCount 999 -RestartInterval (New-TimeSpan -Minutes 5)
$kisi = New-ScheduledTaskPrincipal -UserId "$env:USERDOMAIN\$env:USERNAME" -LogonType Interactive -RunLevel Limited

Register-ScheduledTask -TaskName $GorevAdi -Action $eylem -Trigger @($tetik, $bekci) -Settings $ayar -Principal $kisi `
    -Description "Nesine oranlarını $Dakika dakikada bir kaydeder (futbol-dehasi, scripts\oran_kaydi_arkaplan.ps1)." `
    -Force | Out-Null
Start-ScheduledTask -TaskName $GorevAdi

Write-Host ""
Write-Host "Kuruldu ve başladı: '$GorevAdi' (pencere açmaz, oturum açılınca başlar, durursa $Dakika dakika içinde yeniden başlar)."
Write-Host "Günlük:  Get-Content '$Log' -Tail 20"
Write-Host "Durdur:  powershell -ExecutionPolicy Bypass -File scripts\oran_kaydi_arkaplan.ps1 -Durdur"
Write-Host "Kaldır:  powershell -ExecutionPolicy Bypass -File scripts\oran_kaydi_arkaplan.ps1 -Kaldir"
