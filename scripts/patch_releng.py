#!/usr/bin/env python3
"""Safely patch an Archiso releng profile with WinLite OS 2.1 branding, Plymouth Liquid Orbit, and scripts."""
from __future__ import annotations

import re
import sys
from pathlib import Path


def main() -> None:
    profile = Path(sys.argv[1])
    src = Path("/src")

    # 1. Replace pacman.conf (enables multilib)
    (profile / "pacman.conf").write_text((src / "pacman.conf").read_text())

    # 2. Merge & deduplicate package lists
    releng_pkgs = (profile / "packages.x86_64").read_text().splitlines()
    winlite_pkgs = (src / "packages.x86_64").read_text().splitlines()
    merged = sorted({
        line.split("#", 1)[0].strip()
        for line in (*releng_pkgs, *winlite_pkgs)
        if line.split("#", 1)[0].strip()
    })
    (profile / "packages.x86_64").write_text("\n".join(merged) + "\n")

    # 3. Update profiledef.sh metadata and executable permissions
    pdef = profile / "profiledef.sh"
    txt = pdef.read_text()
    repls = {
        r'^iso_name=.*': 'iso_name="winliteos"',
        r'^iso_label=.*': 'iso_label="WINLITE_21"',
        r'^iso_publisher=.*': 'iso_publisher="WinLite OS Project"',
        r'^iso_application=.*': 'iso_application="WinLite OS 2.1 (Arch-based macOS Sequoia Style)"',
        r'^iso_version=.*': 'iso_version="2.1"',
    }
    for pat, rep in repls.items():
        txt = re.sub(pat, rep, txt, flags=re.MULTILINE)

    extra_perms = """
  ["/usr/local/bin/winlite-run"]="0:0:755"
  ["/usr/local/bin/winlite-center"]="0:0:755"
  ["/usr/local/bin/winlite-install"]="0:0:755"
  ["/usr/local/bin/winlite-asus-setup"]="0:0:755"
  ["/usr/local/bin/winlite-apply-layout"]="0:0:755"
  ["/usr/local/bin/winlite-live-setup"]="0:0:755"
  ["/usr/local/bin/winlite-mount-windows"]="0:0:755"
"""
    if "winlite-center" not in txt:
        txt = txt.replace("file_permissions=(", "file_permissions=(" + extra_perms, 1)
    pdef.write_text(txt)

    # 4. Plymouth default config
    ply_dir = profile / "airootfs/etc/plymouth"
    ply_dir.mkdir(parents=True, exist_ok=True)
    (ply_dir / "plymouthd.conf").write_text("[Daemon]\nTheme=liquid-orbit\nShowDelay=0\n")

    # 5. Add plymouth hook to releng's mkinitcpio.conf.d/*.conf without touching archiso hooks
    for conf in (profile / "airootfs/etc/mkinitcpio.conf.d").glob("*.conf"):
        ct = conf.read_text()
        if "HOOKS=" in ct and "plymouth" not in ct:
            ct = ct.replace("udev ", "udev plymouth ", 1)
            conf.write_text(ct)

    # 6. Add quiet splash + nvidia-drm.modeset=1 to UEFI/GRUB/syslinux boot entries
    for pattern in ("efiboot/loader/entries/*.conf", "syslinux/*.cfg", "grub/grub.cfg"):
        for f in profile.glob(pattern):
            ft = f.read_text()
            if "quiet splash" not in ft:
                ft = ft.replace(
                    "archisobasedir=%INSTALL_DIR%",
                    "archisobasedir=%INSTALL_DIR% quiet splash loglevel=3 nvidia-drm.modeset=1",
                )
                f.write_text(ft)

    print(f"PATCHED_RELENG_OK ({len(merged)} packages)")


if __name__ == "__main__":
    main()
