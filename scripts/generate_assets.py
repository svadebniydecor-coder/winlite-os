#!/usr/bin/env python3
"""Generate crisp Liquid Orbit silver logo PNGs, Plymouth bar sprites, and 3 1920x1080 wallpapers (Aurora, Sunset, Emerald)."""
from __future__ import annotations

import math
import os
import random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
PLYMOUTH_DIR = ROOT / "airootfs/usr/share/plymouth/themes/liquid-orbit"
ICON_DIR = ROOT / "airootfs/usr/share/icons/hicolor/256x256/apps"
WP_DIR = ROOT / "airootfs/usr/share/wallpapers/WinLite"


def make_liquid_orbit(size: int = 256, black_bg: bool = False) -> Image.Image:
    scale = 3
    S = size * scale
    cx = cy = S / 2.0
    bg = (0, 0, 0, 255) if black_bg else (0, 0, 0, 0)
    img = Image.new("RGBA", (S, S), bg)

    # Ambient halo
    halo = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    hd = ImageDraw.Draw(halo)
    r_halo = S * 0.42
    hd.ellipse((cx - r_halo, cy - r_halo, cx + r_halo, cy + r_halo), fill=(210, 224, 240, 28))
    halo = halo.filter(ImageFilter.GaussianBlur(S * 0.08))
    img = Image.alpha_composite(img, halo)

    def draw_ring(angle_deg: float, c_hi=(248, 250, 252), c_mid=(148, 163, 184), c_lo=(51, 65, 85), width_ratio=0.056, knockout=False):
        layer = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        rx = S * 0.36
        ry = S * 0.15
        w = max(2, int(S * width_ratio))
        if knockout:
            d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), outline=(0, 0, 0, 255), width=int(w * 1.78))
        else:
            # Draw segmented metallic silver gradient ellipse
            steps = 240
            pts = []
            for i in range(steps + 1):
                t = (i / steps) * math.tau
                pts.append((cx + rx * math.cos(t), cy + ry * math.sin(t)))
            for i in range(steps):
                t = i / steps
                s = 0.5 + 0.5 * math.sin(t * math.tau * 2.0 + 0.4)
                r = int(c_lo[0] + (c_hi[0] - c_lo[0]) * (s ** 1.3))
                g = int(c_lo[1] + (c_hi[1] - c_lo[1]) * (s ** 1.3))
                b = int(c_lo[2] + (c_hi[2] - c_lo[2]) * (s ** 1.3))
                d.line([pts[i], pts[i + 1]], fill=(r, g, b, 255), width=w)
            # Crisp thin inner specular glint
            d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), outline=(255, 255, 255, 110), width=max(1, w // 5))
        return layer.rotate(angle_deg, resample=Image.Resampling.BICUBIC, center=(cx, cy))

    # Core subtle sphere
    core = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    cd = ImageDraw.Draw(core)
    rc = S * 0.115
    cd.ellipse((cx - rc, cy - rc, cx + rc, cy + rc), fill=(14, 18, 26, 220), outline=(226, 232, 240, 48), width=max(2, scale))
    img = Image.alpha_composite(img, core)

    # Arc A back pass
    ring_a = draw_ring(34)
    img = Image.alpha_composite(img, ring_a)

    # Arc B knockout + front pass (over left/right)
    img = Image.alpha_composite(img, draw_ring(-34, knockout=True))
    img = Image.alpha_composite(img, draw_ring(-34, c_hi=(255, 255, 255), c_mid=(180, 192, 208), c_lo=(45, 58, 76)))

    # Arc A over-weave clipped strictly to top and bottom bands
    mask = Image.new("L", (S, S), 0)
    md = ImageDraw.Draw(mask)
    md.rectangle((0, 0, S, int(S * 0.39)), fill=255)
    md.rectangle((0, int(S * 0.61), S, S), fill=255)

    ko_a = draw_ring(34, knockout=True)
    img.paste(ko_a, (0, 0), Image.composite(ko_a.split()[3], Image.new("L", (S, S), 0), mask))
    img.paste(ring_a, (0, 0), Image.composite(ring_a.split()[3], Image.new("L", (S, S), 0), mask))

    # Two liquid silver pinpoint glints
    glint = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glint)
    for gx, gy in [(S * 0.25, S * 0.325), (S * 0.75, S * 0.675)]:
        gr = S * 0.018
        gd.ellipse((gx - gr * 2.2, gy - gr * 2.2, gx + gr * 2.2, gy + gr * 2.2), fill=(255, 255, 255, 95))
        gd.ellipse((gx - gr, gy - gr, gx + gr, gy + gr), fill=(255, 255, 255, 255))
    glint = glint.filter(ImageFilter.GaussianBlur(1.5))
    img = Image.alpha_composite(img, glint)

    return img.resize((size, size), Image.Resampling.LANCZOS)


def make_plymouth_bars() -> None:
    w, h = 280, 6
    box = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    bd = ImageDraw.Draw(box)
    bd.rounded_rectangle((0, 0, w - 1, h - 1), radius=3, fill=(255, 255, 255, 42))
    box.save(PLYMOUTH_DIR / "progress_box.png")

    bar = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    bdraw = ImageDraw.Draw(bar)
    for x in range(w):
        t = x / max(1, w - 1)
        c = int(165 + 88 * math.sin(t * math.pi))
        bdraw.line((x, 0, x, h - 1), fill=(min(255, c), min(255, c + 4), min(255, c + 10), 255))
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, w - 1, h - 1), radius=3, fill=255)
    bar.putalpha(mask)
    bar.save(PLYMOUTH_DIR / "progress_bar.png")


def make_wallpaper(name: str, w: int = 1920, h: int = 1080) -> Image.Image:
    themes = {
        "aurora": {
            "sky": ((4, 8, 20), (8, 22, 38)),
            "orbs": [
                (0.28, 0.28, 0.50, (20, 184, 166, 95)),
                (0.73, 0.22, 0.48, (56, 189, 248, 82)),
                (0.55, 0.54, 0.42, (59, 130, 246, 52)),
            ],
            "ribbons": [
                (0.49, 0.085, 2.1, 0.4, (45, 212, 191, 120)),
                (0.60, 0.075, 1.8, 1.8, (56, 189, 248, 115)),
                (0.73, 0.065, 2.4, 3.1, (14, 116, 144, 175)),
                (0.85, 0.045, 1.6, 4.3, (8, 22, 36, 238)),
            ],
            "stars": True,
        },
        "sunset": {
            "sky": ((19, 9, 31), (78, 24, 34)),
            "orbs": [
                (0.50, 0.52, 0.46, (251, 146, 60, 120)),
                (0.24, 0.34, 0.44, (225, 29, 72, 85)),
                (0.78, 0.28, 0.42, (245, 158, 11, 78)),
            ],
            "ribbons": [
                (0.54, 0.075, 2.0, 0.3, (244, 63, 94, 120)),
                (0.66, 0.075, 1.7, 2.0, (217, 119, 6, 155)),
                (0.79, 0.055, 2.3, 3.5, (69, 10, 26, 226)),
                (0.89, 0.038, 1.5, 4.8, (18, 8, 12, 245)),
            ],
            "stars": False,
        },
        "emerald": {
            "sky": ((2, 11, 9), (6, 30, 24)),
            "orbs": [
                (0.35, 0.32, 0.50, (16, 185, 129, 96)),
                (0.72, 0.44, 0.45, (110, 231, 183, 68)),
                (0.50, 0.76, 0.44, (6, 78, 59, 105)),
            ],
            "ribbons": [
                (0.47, 0.090, 1.9, 0.6, (52, 211, 153, 120)),
                (0.61, 0.080, 2.2, 2.1, (5, 150, 105, 150)),
                (0.75, 0.060, 1.7, 3.4, (6, 78, 59, 215)),
                (0.86, 0.042, 2.1, 4.6, (3, 24, 19, 242)),
            ],
            "stars": True,
        },
    }
    cfg = themes[name]

    # Fast smooth vertical gradient base
    base = Image.new("RGBA", (w, h), (0, 0, 0, 255))
    bd = ImageDraw.Draw(base)
    c0, c1 = cfg["sky"]
    for y in range(h):
        t = y / (h - 1)
        r = int(c0[0] + (c1[0] - c0[0]) * t)
        g = int(c0[1] + (c1[1] - c0[1]) * t)
        b = int(c0[2] + (c1[2] - c0[2]) * t)
        bd.line((0, y, w, y), fill=(r, g, b, 255))

    # Blurred glowing orbs
    orbs_layer = Image.new("RGBA", (w // 4, h // 4), (0, 0, 0, 0))
    od = ImageDraw.Draw(orbs_layer)
    ow, oh = orbs_layer.size
    for ox, oy, orad, col in cfg["orbs"]:
        rr = max(ow, oh) * orad * 0.55
        od.ellipse((ox * ow - rr, oy * oh - rr, ox * ow + rr, oy * oh + rr), fill=col)
    orbs_layer = orbs_layer.filter(ImageFilter.GaussianBlur(ow * 0.14)).resize((w, h), Image.Resampling.BICUBIC)
    base = Image.alpha_composite(base, orbs_layer)

    if cfg["stars"]:
        rng = random.Random(42 if name == "aurora" else 77)
        sd = ImageDraw.Draw(base)
        for _ in range(90):
            sx = rng.randint(0, w - 1)
            sy = rng.randint(0, int(h * 0.58))
            sr = rng.choice([1, 1, 2])
            alpha = rng.randint(80, 200)
            sd.ellipse((sx, sy, sx + sr, sy + sr), fill=(235, 245, 255, alpha))

    # Flowing Sequoia ribbons
    for y_ratio, amp_ratio, freq, phase, col in cfg["ribbons"]:
        rl = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        rd = ImageDraw.Draw(rl)
        pts = [(0, h)]
        crest = []
        steps = 120
        yb = h * y_ratio
        amp = h * amp_ratio
        for i in range(steps + 1):
            t = i / steps
            x = t * w
            y = yb + math.sin(t * math.pi * freq + phase) * amp + math.cos(t * math.pi * freq * 0.62 - phase * 0.7) * (amp * 0.42)
            pts.append((x, y))
            crest.append((x, y))
        pts.append((w, h))
        rd.polygon(pts, fill=col)
        rd.line(crest, fill=(255, 255, 255, 58), width=2)
        base = Image.alpha_composite(base, rl)

    return base.convert("RGB")


def main() -> None:
    PLYMOUTH_DIR.mkdir(parents=True, exist_ok=True)
    ICON_DIR.mkdir(parents=True, exist_ok=True)
    WP_DIR.mkdir(parents=True, exist_ok=True)

    logo_ply = make_liquid_orbit(220, black_bg=True)
    logo_ply.save(PLYMOUTH_DIR / "logo.png")
    make_plymouth_bars()

    logo_icon = make_liquid_orbit(256, black_bg=False)
    logo_icon.save(ICON_DIR / "winlite-os.png")

    for name in ("aurora", "sunset", "emerald"):
        make_wallpaper(name).save(WP_DIR / f"{name}.png", optimize=True)

    print("ASSETS_GENERATED_OK")


if __name__ == "__main__":
    main()
