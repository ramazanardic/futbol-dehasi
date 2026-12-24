"""ESPN erkek ligleri maç istatistiği arşivini günceller (``data/arsiv/espn_istatistik.csv.gz``).

Örnekler:
    python scripts/espn_istatistik.py                 # son 7 gün (günlük iş akışı)
    python scripts/espn_istatistik.py --gun 3
    python scripts/espn_istatistik.py --baslangic 2025-07-01 --bitis 2026-12-16

Ağ hatası işi kırmızıya çevirmez: okunamayan gün/maç atlanır ve sayaçta yazar. Kadın futbolu alınmaz.
"""

from __future__ import annotations

import argparse
import datetime as dt
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.data import espn_istatistik as E  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--gun", type=int, default=7, help="bugünden geriye kaç gün (varsayılan 7)")
    ap.add_argument("--baslangic", type=dt.date.fromisoformat)
    ap.add_argument("--bitis", type=dt.date.fromisoformat)
    ap.add_argument("--dosya", type=Path, default=E.DOSYA)
    ap.add_argument("--en-fazla", type=int, default=None, help="en fazla kaç yeni maç")
    ap.add_argument("--onar", type=int, default=0, metavar="N",
                    help="90 dakika skoru bilinmeyen eski kupa/eleme maçlarından en çok N tanesini yeniden oku")
    a = ap.parse_args(argv)
    bugun = dt.datetime.now(dt.timezone.utc).date()
    bitis = a.bitis or bugun
    baslangic = a.baslangic or bitis - dt.timedelta(days=max(a.gun, 1) - 1)
    once = len(E.oku(a.dosya))
    sayac = E.guncelle(baslangic, bitis, yol=a.dosya, en_fazla=a.en_fazla)
    print(f"ESPN istatistik arşivi {baslangic}…{bitis}: {once} → {sayac['toplam']} maç; {sayac}")
    if sayac["gun"] and sayac["gun_okunamadi"] == sayac["gun"]:
        print("::warning::ESPN skor tablosu hiçbir gün okunamadı; arşiv değişmedi.")
    if a.onar:
        print(f"Eski kupa ve eleme satırları: {E.onar(yol=a.dosya, en_fazla=a.onar)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
