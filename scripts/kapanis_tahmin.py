#!/usr/bin/env python3
"""Kapanış Motoru ile tek maç: Pinnacle fiyatından tüm varsayılan pazarlar ve beklenen değer
filtresinden geçen tercih (geçen yoksa Pas). En olası seçenek yalnız bilgi olarak yazılır, öneri değildir.

Örnek:
    python scripts/kapanis_tahmin.py --pinnacle 2.10 3.40 3.60 --pinnacle-ou25 1.95 1.90 \
        --oran "MS 1=2.00" --oran "KG Var=1.70" --oran "2.5 Üst=1.85"

--oran ile verilen fiyatlar bültende gerçekten görülen oranlar olmalı (ör. Nesine). Oranı verilmeyen pazar
tercih edilmez; motor adil oranı bülten oranı yerine kullanmaz. Çifte şans hiç önerilmez.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from quantfoot.models.kapanis_motoru import MIN_EDGE, MIN_ODDS, predict_from_odds, select_picks  # noqa: E402


def _parse_offer(raw: str) -> tuple[str, float]:
    market, sep, price = raw.rpartition("=")
    if not sep or not market.strip():
        raise argparse.ArgumentTypeError(f"'Pazar=oran' biçiminde olmalı: {raw!r}")
    return market.strip(), float(price.replace(",", "."))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pinnacle", nargs=3, type=float, required=True, metavar=("EV", "BER", "DEP"))
    ap.add_argument("--pinnacle-ou25", nargs=2, type=float, metavar=("UST", "ALT"))
    ap.add_argument("--oran", action="append", type=_parse_offer, default=[], help="'Pazar=oran', tekrarlanabilir")
    ap.add_argument("--min-oran", type=float, default=MIN_ODDS)
    ap.add_argument("--min-avantaj", type=float, default=MIN_EDGE, help="değerli tercih için olasılık×oran−1 eşiği")
    args = ap.parse_args(argv)

    probs = predict_from_odds(args.pinnacle, args.pinnacle_ou25)
    print("Pazar olasılıkları (Pinnacle'a oturtulmuş skor tablosu, KG ayarlı):")
    for market, p in probs.items():
        print(f"  {market:<22} %{100 * p:5.1f}   adil oran {1 / p:6.2f}" if p > 0 else f"  {market:<22} %0")
    offers = dict(args.oran)
    unknown = sorted(set(offers) - set(probs))
    if unknown:
        print(f"\nTanınmayan pazar adları atlandı: {', '.join(unknown)}")
    picks = select_picks(probs, offers, min_odds=args.min_oran, min_edge=args.min_avantaj)
    oneri, likeliest = picks["oneri"], picks["en_olasi"]
    print()
    if oneri is None:
        print("Öneri: Pas (beklenen değer eşiğini geçen seçim yok)")
    else:
        print(f"Öneri: {oneri.market} @ {oneri.odds:.2f} — olasılık %{100 * oneri.probability:.1f}, "
              f"beklenen getiri {oneri.edge:+.1%}")
    if likeliest is None:
        print(f"Bilgi: en az {max(MIN_ODDS, args.min_oran):.2f} oranla verilen pazar yok")
    else:
        print(f"Bilgi (öneri değil): en olası {likeliest.market} @ {likeliest.odds:.2f} — olasılık "
              f"%{100 * likeliest.probability:.1f}, beklenen getiri {likeliest.edge:+.1%}")
    if picks["degerli"]:
        print("Değerli tercihler (Pinnacle adil fiyatına göre; iki fiyatın da güncel olduğunu kontrol et):")
        for c in picks["degerli"]:
            print(f"  {c.market} @ {c.odds:.2f} — olasılık %{100 * c.probability:.1f}, avantaj {c.edge:+.1%}, "
                  f"çeyrek Kelly: kasanın %{100 * c.kelly_fraction:.1f} kadarı")
    else:
        print("Değerli tercih: yok")
    print(f"\n{picks['not']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
