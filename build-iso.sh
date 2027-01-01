#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")" && pwd)"
WORK_DIR="${WORK_DIR:-/tmp/winliteos-work}"
OUT_DIR="${OUT_DIR:-$ROOT_DIR/out}"

if [[ $EUID -ne 0 ]]; then
  echo "Запустіть скрипт від root (sudo ./build-iso.sh) на Arch Linux або через GitHub Actions."
  exit 1
fi

if ! command -v mkarchiso >/dev/null 2>&1; then
  echo "Не знайдено mkarchiso. Встановіть: pacman -S --needed archiso"
  exit 1
fi

mkdir -p "$OUT_DIR"
rm -rf "$WORK_DIR"

echo "==> Збірка WinLite OS 2.1 ISO..."
mkarchiso -v -w "$WORK_DIR" -o "$OUT_DIR" "$ROOT_DIR"

echo "==> Генерація контрольної суми SHA-256..."
(
  cd "$OUT_DIR"
  for f in winliteos-*.iso; do
    [[ -f "$f" ]] && sha256sum "$f" > "${f}.sha256"
  done
)

echo "==> Готово! Файли знаходяться у: $OUT_DIR"
ls -lh "$OUT_DIR"
