# WinLite OS — Safe Windows 11 Lite & ASUS Gaming GTX 1650 Optimizer
# Run in PowerShell as Administrator:
#   Set-ExecutionPolicy -Scope Process Bypass; .\WinLite-Windows-Optimize.ps1

#Requires -RunAsAdministrator
$ErrorActionPreference = "Continue"

Write-Host "=== WinLite OS Companion — Windows 11 Optimizer (ASUS GTX 1650 + 16 GB RAM + NVMe) ===" -ForegroundColor Cyan

# 1. Enable Game Mode & disable unnecessary Game Bar recording overhead
New-Item -Path "HKCU:\Software\Microsoft\GameBar" -Force | Out-Null
Set-ItemProperty -Path "HKCU:\Software\Microsoft\GameBar" -Name "AllowAutoGameMode" -Value 1 -Type DWord
Set-ItemProperty -Path "HKCU:\Software\Microsoft\GameBar" -Name "AutoGameModeEnabled" -Value 1 -Type DWord
Set-ItemProperty -Path "HKCU:\Software\Microsoft\GameBar" -Name "UseNexusForGameBarEnabled" -Value 0 -Type DWord

New-Item -Path "HKCU:\System\GameConfigStore" -Force | Out-Null
Set-ItemProperty -Path "HKCU:\System\GameConfigStore" -Name "GameDVR_Enabled" -Value 0 -Type DWord
Write-Host "[OK] Game Mode ON, фоновий запис GameDVR OFF." -ForegroundColor Green

# 2. Reduce harmless Windows tips / ad suggestions (non-destructive)
$cdm = "HKCU:\Software\Microsoft\Windows\CurrentVersion\ContentDeliveryManager"
if (Test-Path $cdm) {
    Set-ItemProperty -Path $cdm -Name "SystemPaneSuggestionsEnabled" -Value 0 -Type DWord
    Set-ItemProperty -Path $cdm -Name "SoftLandingEnabled" -Value 0 -Type DWord
    Set-ItemProperty -Path $cdm -Name "SubscribedContent-338388Enabled" -Value 0 -Type DWord
    Set-ItemProperty -Path $cdm -Name "SubscribedContent-338389Enabled" -Value 0 -Type DWord
}
Write-Host "[OK] Рекламні підказки Windows вимкнено." -ForegroundColor Green

# 3. Enable Hardware-Accelerated GPU Scheduling (optional tweak useful for GTX 1650 + DX12)
New-Item -Path "HKLM:\SYSTEM\CurrentControlSet\Control\GraphicsDrivers" -Force | Out-Null
Set-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\GraphicsDrivers" -Name "HwSchMode" -Value 2 -Type DWord
Write-Host "[OK] Hardware-Accelerated GPU Scheduling увімкнено (потрібен ребут)." -ForegroundColor Green

# 4. High Performance power plan for plugged-in gaming
powercfg /setactive 8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c 2>$null
if ($LASTEXITCODE -eq 0) {
    Write-Host "[OK] Профіль живлення: High Performance." -ForegroundColor Green
}

# 5. Disable Windows Fast Startup (SAFE for Dual-Boot NTFS sharing with WinLite OS Linux!)
$sessionMgr = "HKLM:\SYSTEM\CurrentControlSet\Control\Session Manager\Power"
if (Test-Path $sessionMgr) {
    Set-ItemProperty -Path $sessionMgr -Name "HiberbootEnabled" -Value 0 -Type DWord
    Write-Host "[OK] Fast Startup вимкнено (безпечний Dual-Boot із WinLite OS Linux)." -ForegroundColor Green
}

# 6. Apply Hogwarts Legacy 4 GB VRAM anti-stutter Engine.ini (with backup!)
$hlDir = Join-Path $env:LOCALAPPDATA "Hogwarts Legacy\Saved\Config\WindowsNoEditor"
if (Test-Path $hlDir) {
    $iniPath = Join-Path $hlDir "Engine.ini"
    if (Test-Path $iniPath) {
        Copy-Item $iniPath "$iniPath.winlite.bak" -Force
        Write-Host "[OK] Бекап існуючого Engine.ini -> Engine.ini.winlite.bak" -ForegroundColor Yellow
    }
    $patch = @"

[SystemSettings]
r.TextureStreaming=1
r.Streaming.PoolSize=2048
r.Streaming.LimitPoolSizeToVRAM=1
r.Streaming.UseFixedPoolSize=1
r.Fog=0
r.VolumetricCloud=0
"@
    $current = if (Test-Path $iniPath) { Get-Content $iniPath -Raw } else { "" }
    if ($current -notmatch "r\.Streaming\.PoolSize=2048") {
        Add-Content -Path $iniPath -Value $patch
        Write-Host "[OK] Застосовано фікс 4 ГБ VRAM для Hogwarts Legacy!" -ForegroundColor Green
    } else {
        Write-Host "[INFO] Фікс Hogwarts Legacy вже присутній у Engine.ini." -ForegroundColor Gray
    }
} else {
    Write-Host "[INFO] Папку Hogwarts Legacy ще не знайдено (запустіть гру хоча б 1 раз)." -ForegroundColor Gray
}

Write-Host ""
Write-Host "Порада для ASUS Gaming GTX 1650: встановіть легкий G-Helper (https://github.com/seerge/g-helper) замість важкого Armoury Crate." -ForegroundColor Cyan
Write-Host "Готово! Перезавантажте ноутбук, щоб усі зміни набули чинності." -ForegroundColor Cyan
