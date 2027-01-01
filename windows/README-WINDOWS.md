# WinLite OS — Пакет для Windows 11 (Dual-Boot + Оптимізатор ASUS GTX 1650)

Ця папка містить усе потрібне для **Windows 11**, щоб:
1. Тримати **WinLite OS (Linux)** поруч із **Windows 11** на одному **M.2 NVMe SSD** (Dual-Boot).
2. Прискорити **Windows 11** і **Hogwarts Legacy** на **ASUS Gaming GTX 1650 (4 ГБ VRAM) + 16 ГБ RAM**.

## 1. Запуск оптимізатора Windows 11
Відкрийте **PowerShell від імені адміністратора** у папці `windows/` і виконайте:
```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\WinLite-Windows-Optimize.ps1
```
Скрипт **безпечно** (без видалення системних компонентів):
- Вмикає **Game Mode**, вимикає фоновий запис **GameDVR**.
- Вимикає рекламні підказки меню «Пуск».
- Вмикає **Hardware-Accelerated GPU Scheduling (HAGS)**.
- Ставить профіль живлення **High Performance**.
- Вимикає **Windows Fast Startup**, щоб безпечно монтувати NTFS-диски з WinLite OS Linux.
- Додає фікс **4 ГБ VRAM** у `Engine.ini` для **Hogwarts Legacy** *(з бекапом `Engine.ini.winlite.bak`)*.

## 2. Порада для ASUS Gaming
Замініть важкий **Armoury Crate** на легкий open-source **G-Helper** — він їсть мінімум RAM, керує вентиляторами (`Silent / Balanced / Turbo`), режимом GPU (`Eco / Standard / Optimized`) і лімітом батареї (`60% / 80%`).

## 3. Шпалери WinLite
У `windows/wallpapers/` лежать усі 3 фірмові шпалери **1920×1080**: `aurora.png`, `sunset.png`, `emerald.png`.

## 4. Безпечне виділення місця на NVMe під Dual-Boot
1. Натисніть `Win + X` → **Керування дисками (Disk Management)**.
2. Правий клік по `C:` → **Стиснути том (Shrink Volume)** → виділіть `40–80 ГБ` вільного місця (`40960`–`81920` МБ).
3. **Не створюйте NTFS у Windows** — залиште як *Unallocated*, потім створіть `ext4` розділ під час встановлення **WinLite OS**.
4. У BIOS (`F2` на ASUS) вимкніть **Secure Boot**, завантажте флешку WinLite OS і запустіть `sudo winlite-install`.
