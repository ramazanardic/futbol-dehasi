#!/usr/bin/env python3
"""Masaüstü uygulamasının simgesini (src/quantfoot/uygulama/simge.ico) logo işaretinden üretir.

İşaret marka kitindeki "gülen" X-O çizimidir (X ve O göz, kalın pas oku ağız); simgede kobalt zemin üstünde
beyaz çizilir (marka kitindeki profil fotoğrafı düzeni). Yalnız Pillow kullanır; çıktı depoya girer (kendi logomuz).
"""

from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CIKTI = ROOT / "src" / "quantfoot" / "uygulama" / "simge.ico"
KOBALT = (31, 59, 255, 255)
BEYAZ = (255, 255, 255, 255)


def _kalin_cizgi(d, pts, w, renk):
    d.line(pts, fill=renk, width=int(w), joint="curve")
    r = w / 2
    for x, y in (pts[0], pts[-1]):
        d.ellipse((x - r, y - r, x + r, y + r), fill=renk)


def ciz(boy: int = 1024):
    from PIL import Image, ImageDraw

    img = Image.new("RGBA", (boy, boy), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((0, 0, boy - 1, boy - 1), radius=int(boy * 0.2), fill=KOBALT)
    # İşaretin viewBox'ı 20 20 980 430; kare içine ortalanır.
    vb_x, vb_y, vb_w, vb_h = 20, 20, 980, 430
    s = boy * 0.8 / vb_w
    ox = (boy - vb_w * s) / 2 - vb_x * s
    oy = (boy - vb_h * s) / 2 - vb_y * s

    def p(x, y):
        return (ox + x * s, oy + y * s)

    _kalin_cizgi(d, [p(60, 60), p(250, 250)], 64 * s, BEYAZ)
    _kalin_cizgi(d, [p(250, 60), p(60, 250)], 64 * s, BEYAZ)
    egri = []
    for i in range(41):  # Q 250,330 470,520 700,300
        t = i / 40
        x = (1 - t) ** 2 * 250 + 2 * (1 - t) * t * 470 + t * t * 700
        y = (1 - t) ** 2 * 330 + 2 * (1 - t) * t * 520 + t * t * 300
        egri.append(p(x, y))
    _kalin_cizgi(d, egri, 46 * s, BEYAZ)
    _kalin_cizgi(d, [p(610, 300), p(712, 288), p(716, 390)], 46 * s, BEYAZ)
    cx, cy = p(850, 170)
    r_dis, r_ic = (108 + 32) * s, (108 - 32) * s
    d.ellipse((cx - r_dis, cy - r_dis, cx + r_dis, cy + r_dis), fill=BEYAZ)
    d.ellipse((cx - r_ic, cy - r_ic, cx + r_ic, cy + r_ic), fill=KOBALT)
    return img


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cikti", type=Path, default=CIKTI)
    args = ap.parse_args(argv)
    from PIL import Image

    img = ciz(1024).resize((256, 256), Image.LANCZOS)
    args.cikti.parent.mkdir(parents=True, exist_ok=True)
    img.save(args.cikti, sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
    print(f"yazıldı: {args.cikti}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
