"""Arşivde ilk yarı skoru boş maçları football-data'nın aynı maçından doldurur (denetim Y25).

Arşivin İY kapsamı kaynağa göre çok farklı (schochastics %2, ESPN %22, Wikipedia %29). football-data
(data/matches.csv) kapsadığı 38 ligin çoğunda İY skorunu taşıyor (Avrupa'nın ana liglerinde %99-100). Bir arşiv satırı yalnız şu durumda doldurulur: ±1 gün içinde iki takım adı da
sözcük düzeyinde tutan TEK football-data maçı var, iki maç skoru aynı, İY skoru geçerli (her taraf ≤ maç sonu).
İki kaynakta da İY olan 40.320 eşleşmede skorlar %99,9 aynı (40.288). Dolu bir İY hiç değiştirilmez.

    python scripts/arsiv_iy_doldur.py            # doldurur ve yazar
    python scripts/arsiv_iy_doldur.py --kontrol  # yalnız sayar; doldurulacak satır varsa 1 döner
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import gzip
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
from arsiv_tekrar_temizle import _kelimeler, _ortak, referans_gunluk  # noqa: E402

ARSIV = ROOT / "data" / "arsiv" / "maclar.csv.gz"
REFERANS = ROOT / "data" / "matches.csv"


def iy_bul(r: dict, gunluk: dict[str, list[dict]]) -> tuple[int, int] | None:
    """Satırın İY skorunu tek eşleşen football-data maçından döndürür; belirsizse None."""
    try:
        gun = dt.date.fromisoformat(r.get("tarih") or "")
        hg, ag = int(r["hg"]), int(r["ag"])
    except (TypeError, ValueError):
        return None
    ev, dep = _kelimeler(r["ev"]), _kelimeler(r["dep"])
    aday = [f for k in (-1, 0, 1) for f in gunluk.get((gun + dt.timedelta(days=k)).isoformat(), [])
            if _ortak(f["ev"], ev) and _ortak(f["dep"], dep)]
    if len(aday) != 1:
        return None
    f = aday[0]
    if (f["hg"], f["ag"]) != (hg, ag) or f["iy_ev"] is None or f["iy_dep"] is None:
        return None
    if not (0 <= f["iy_ev"] <= hg and 0 <= f["iy_dep"] <= ag):
        return None
    return f["iy_ev"], f["iy_dep"]


def doldur(satirlar: list[dict], gunluk: dict[str, list[dict]]) -> int:
    n = 0
    for r in satirlar:
        if r.get("durum") != "FT" or (r.get("iy_ev") or "").strip() or (r.get("iy_dep") or "").strip():
            continue
        if (iy := iy_bul(r, gunluk)) is not None:
            r["iy_ev"], r["iy_dep"] = str(iy[0]), str(iy[1])
            n += 1
    return n


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--arsiv", type=Path, default=ARSIV)
    ap.add_argument("--referans", type=Path, default=REFERANS)
    ap.add_argument("--kontrol", action="store_true")
    a = ap.parse_args(argv)
    with gzip.open(a.arsiv, "rt", encoding="utf-8", newline="") as f:
        oku = csv.DictReader(f)
        alanlar = list(oku.fieldnames or [])
        satirlar = list(oku)
    n = doldur(satirlar, referans_gunluk(a.referans))
    print(f"{len(satirlar):,} satır: {n:,} maçın İY skoru football-data'dan dolduruldu")
    if a.kontrol:
        return 1 if n else 0
    if n:
        with gzip.open(a.arsiv, "wt", encoding="utf-8", newline="", compresslevel=9) as g:
            w = csv.DictWriter(g, fieldnames=alanlar)
            w.writeheader()
            w.writerows(satirlar)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
