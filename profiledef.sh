#!/usr/bin/env bash
# shellcheck disable=SC2034

iso_name="winliteos"
iso_label="WINLITE_21"
iso_publisher="WinLite OS Project"
iso_application="WinLite OS 2.1 (Arch-based macOS Sequoia Style)"
iso_version="2.1"
install_dir="arch"
buildmodes=('iso')
bootmodes=(
  'bios.syslinux.mbr'
  'bios.syslinux.eltorito'
  'uefi-x64.systemd-boot.esp'
  'uefi-x64.systemd-boot.eltorito'
)
arch="x86_64"
pacman_conf="pacman.conf"
airootfs_image_type="squashfs"
airootfs_image_tool_options=('-comp' 'zstd' '-Xcompression-level' '15' '-b' '1M')
file_permissions=(
  ["/etc/shadow"]="0:0:400"
  ["/etc/gshadow"]="0:0:400"
  ["/root"]="0:0:750"
  ["/root/.automated_script.sh"]="0:0:755"
  ["/usr/local/bin/winlite-run"]="0:0:755"
  ["/usr/local/bin/winlite-center"]="0:0:755"
  ["/usr/local/bin/winlite-install"]="0:0:755"
  ["/usr/local/bin/winlite-asus-setup"]="0:0:755"
  ["/usr/local/bin/winlite-apply-layout"]="0:0:755"
  ["/usr/local/bin/winlite-live-setup"]="0:0:755"
  ["/usr/local/bin/winlite-mount-windows"]="0:0:755"
)
