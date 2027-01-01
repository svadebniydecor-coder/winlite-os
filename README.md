# WinLite OS 2.1 — Справжня завантажувальна ОС (Arch Linux ISO + Windows Dual-Boot Kit)

Реальний **`archiso`** проєкт для збірки завантажувального **`WinLiteOS-2.1-x86_64.iso`** (для запису на флешку через **Rufus** / **Ventoy**) + **Windows 11 Companion Kit** (`windows/`).

Стиль **macOS Sequoia** (KDE Plasma 6 dark smoky glass + Blur/Translucency), логотип **Liquid Orbit** на заставці **Plymouth**, **3 шпалери** (`Aurora`, `Sunset`, `Emerald`), **WinCompat** (`.exe` / `.msi` / `.bat` через Wine-Staging + DXVK + GameMode), **WinLite Center** (PyQt6 Driver Center / Hogwarts Legacy / Шпалери / Характеристики) і підтримка **Dual-Boot поруч із Windows**.

## Швидка збірка справжнього `.iso` через GitHub Actions
1. Завантажте вміст папки `winlite-os-iso/` у ваш репозиторій на GitHub (наприклад, `winlite-os`).
2. Відкрийте вкладку **Actions** → **Build WinLite OS ISO** → **Run workflow**.
3. Дочекайтеся завершення (~15–25 хв у контейнері `archlinux:latest`).
4. Завантажте артефакт **`WinLiteOS-2.1-x86_64-ISO`** (`.iso` + `.sha256`) і **`WinLiteOS-Windows-Kit`**.

> Також можна зібрати локально на Arch Linux:
> ```bash
> sudo pacman -S --needed archiso python-pillow squashfs-tools dosfstools libisoburn
> sudo ./build-iso.sh
> ```

## Встановлення на ASUS Gaming GTX 1650 + 16 ГБ RAM + M.2 NVMe SSD
1. Запишіть `.iso` на флешку (8 ГБ+) через **Ventoy** або **Rufus** (режим DD).
2. *(Якщо потрібен Dual-Boot із Windows)* — виконайте кроки з [windows/README-WINDOWS.md](windows/README-WINDOWS.md) (`Fast Startup OFF`, стиснути `C:` на 40–80 ГБ).
3. У BIOS ASUS (`F2` або `Esc`) вимкніть **Secure Boot** та оберіть флешку.
4. Завантажтеся у Live-сесію (користувач `winlite`, пароль `winlite`, авто-вхід).
5. Запустіть **`WinLite Center`** або термінал:
   - Встановлення на NVMe SSD (з авто-додаванням Windows у GRUB): `sudo winlite-install`
   - Утиліти ASUS (`asusctl` / `supergfxctl` / ліміт батареї `80%`): `sudo winlite-asus-setup`
   - Монтування Windows NTFS-розділу (читання ігор/файлів): `sudo winlite-mount-windows ro`
   - Запуск Windows файлів: подвійний клік у **Dolphin** або `winlite-run program.exe`

## Структура проєкту
- `profiledef.sh`, `pacman.conf`, `packages.x86_64` — конфігурація **archiso** (`core` + `extra` + `multilib`).
- `efiboot/`, `syslinux/` — UEFI та BIOS завантажувачі з `quiet splash` і `nvidia-drm.modeset=1`.
- `.github/workflows/build-iso.yml` — автоматична збірка `.iso` у GitHub Actions.
- `airootfs/usr/share/plymouth/themes/liquid-orbit/` — анімована заставка завантаження **Liquid Orbit**.
- `airootfs/usr/share/wallpapers/WinLite/` — 3 шпалери `1920×1080` (`aurora.png`, `sunset.png`, `emerald.png`).
- `airootfs/usr/local/bin/winlite-center` — нативний застосунок **PyQt6** (Driver Center, Hogwarts Legacy, Шпалери + вибір свого фото, Характеристики).
- `airootfs/usr/local/bin/winlite-run` + `.desktop` — запуск `.exe`/`.msi`/`.bat` через Wine-Staging + PRIME Offload.
- `airootfs/usr/local/bin/winlite-install` — безпечний інсталятор на SSD/NVMe з `os-prober` (зберігає Windows).
- `windows/` — скрипт оптимізації **Windows 11** (`WinLite-Windows-Optimize.ps1`), шпалери та інструкція Dual-Boot.

## Чесні обмеження
- **Hogwarts Legacy** на **GTX 1650 (4 ГБ VRAM) + 16 ГБ RAM** у Windows 11 зазвичай дає **+5…+12% FPS** порівняно з Proton/VKD3D-Proton, а сама WinLite OS (Linux) виграє за чистотою системи, швидкістю інтерфейсу та економією RAM.
- Ігри з **kernel anti-cheat** (*Valorant*, *Fortnite*, *CoD Warzone*) працюють **тільки на Windows** (тому й додано Dual-Boot + Windows Kit).
- Цей образ є реальною кастомізацією **Arch Linux** (не новим пропрієтарним ядром ОС із нуля).
