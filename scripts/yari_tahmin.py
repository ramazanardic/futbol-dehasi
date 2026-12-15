#!/usr/bin/env python3
"""Yarı Motoru: İY/MS, iki yarıda KG, 5.5 Üst, İY skoru ve 2. yarı skoru — tek maç ya da bültendeki tüm maçlar.

Tek maç (Pinnacle fiyatı ve varsa Nesine'de görülen oranlar):
    python scripts/yari_tahmin.py --pinnacle 2.10 3.40 3.60 --pinnacle-ou25 1.95 1.90 --lig T1 \
        --oran "İY/MS 2/1=21" --oran "İki Yarıda KG Var=6.50" --oran "İY Skor 1-1=7.00"

Bülten (data/global_odds/latest/references.json içindeki başlamamış maçlar; keskin 1X2 ve 2.5 Alt/Üst):
    python scripts/yari_tahmin.py --bulten [--lig E0 --lig T1] [--en-fazla 30]

--oran fiyatları bültende gerçekten görülen oranlar olmalı. Oranı verilmeyen pazar tercih edilmez; motorun adil
oranı bülten oranı yerine kullanılmaz. "En az oran" sütunu: bu oranın altında beklenen getiri eksidir.
Bu pazarlarda bayi marjı yüksektir; hiçbir çıktı garanti değildir, bahis tavsiyesi değildir.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from quantfoot.data.fixture_scope import excluded
from quantfoot.markets.selection_policy import MIN_EDGE, value_threshold
from quantfoot.models import yari_motoru as ym  # noqa: E402
from quantfoot.models.kapanis_motoru import MIN_ODDS, select_picks  # noqa: E402

FOCUS = ("İY/MS 2/1", "İY/MS 1/2", "İY/MS 1/0", "İY/MS 0/1", "İY/MS 2/0", "İY/MS 0/2", "İki Yarıda KG Var", "5.5 Üst")


def _parse_offer(raw: str) -> tuple[str, float]:
    market, sep, price = raw.rpartition("=")
    if not sep or not market.strip():
        raise argparse.ArgumentTypeError(f"'Pazar=oran' biçiminde olmalı: {raw!r}")
    return market.strip(), float(price.replace(",", "."))


def _fmt(p: float) -> str:
    return f"%{100 * p:5.1f}  adil {1 / p:6.2f}" if p > 0 else "%0"


def print_match(probs: dict[str, float], *, min_edge: float, title: str | None = None) -> None:
    if title:
        print(f"\n=== {title}")
    s = ym.summary(probs, top=3)
    for group, rows in s.items():
        print(f"  {group:<14} " + " | ".join(f"{n.split(' ')[-1]} %{100 * p:.1f} ({o:.2f})" for n, p, o in rows))
    print("  Yüksek oranlı seçimler (olasılık, adil oran, en az oran):")
    for name in FOCUS:
        p = probs[name]
        print(f"    {name:<20} {_fmt(p)}   en az {(1 + value_threshold(name, minimum=min_edge)) / p:6.2f}")


def single(args: argparse.Namespace) -> int:
    probs = ym.predict_from_odds(args.pinnacle, args.pinnacle_ou25, division=args.lig[0] if args.lig else None)
    print("Yarı pazarları (Pinnacle'a oturtulmuş skor tablosu + İY|MS tablosu):")
    print_match(probs, min_edge=args.min_avantaj)
    offers = dict(args.oran)
    unknown = sorted(set(offers) - set(probs))
    if unknown:
        print(f"\nTanınmayan pazar adları atlandı: {', '.join(unknown)}")
    if offers:
        picks = select_picks(probs, offers, min_odds=args.min_oran, min_edge=args.min_avantaj)
        print()
        if picks["degerli"]:
            print("Değerli tercihler (adil fiyata göre; fiyatların güncel olduğunu kontrol et):")
            for c in picks["degerli"]:
                print(f"  {c.market} @ {c.odds:.2f} — olasılık %{100 * c.probability:.1f}, avantaj {c.edge:+.1%}")
        else:
            print("Değerli tercih yok: verilen oranların hiçbiri adil oranı yeterince geçmiyor. Pas.")
    print("\nOlasılıklar garanti değildir; bahis tavsiyesi değildir.")
    return 0


def bulten(args: argparse.Namespace) -> int:
    path = Path(args.referans)
    data = json.loads(path.read_text(encoding="utf-8"))
    now = dt.datetime.now(dt.timezone.utc)
    prm = ym.load_params()
    shown = 0
    rows = []
    for ref in data.get("references", []):
        if excluded(ref):
            continue
        try:
            ko = dt.datetime.fromisoformat(str(ref.get("kickoff_utc")).replace("Z", "+00:00"))
        except ValueError:
            continue
        if ko <= now or (args.lig and ref.get("league") not in args.lig):
            continue
        x12 = ref.get("x12")
        ou = ref.get("ou") or [None, None]
        if not x12 or len(x12) != 3:
            continue
        ou25 = ou[1] if ou[0] == 2.5 and ou[1] and len(ou[1]) == 2 else None
        try:
            probs = ym.predict_from_odds(x12, ou25, division=ref.get("league"), params=prm)
        except ValueError:
            continue
        rows.append((ko, ref, probs, ou25 is not None))
    rows.sort(key=lambda r: r[0])
    for ko, ref, probs, has_ou in rows[: args.en_fazla]:
        local = ko.astimezone(dt.timezone(dt.timedelta(hours=3)))
        title = (f"{local:%d.%m %H:%M} TSİ  {ref.get('league') or ''}  {ref.get('home')} - {ref.get('away')}"
                 f"  [{ref.get('source')}{'' if has_ou else ', 2.5 fiyatı yok'}]")
        print_match(probs, min_edge=args.min_avantaj, title=title)
        shown += 1
    if not shown:
        print("Başlamamış ve keskin fiyatı olan maç bulunamadı.")
    print(f"\nKaynak: {path} (üretim {data.get('generated_utc')}). Fiyatları maçtan önce tazele. "
          "Olasılıklar garanti değildir; bahis tavsiyesi değildir.")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--devre", nargs=2, type=int, metavar=("EV", "DEP"), help="Doğrulanmış devre skoru")
    ap.add_argument("--pinnacle", nargs=3, type=float, metavar=("EV", "BER", "DEP"))
    ap.add_argument("--pinnacle-ou25", nargs=2, type=float, metavar=("UST", "ALT"))
    ap.add_argument("--lig", action="append", default=[], help="football-data lig kodu (E0, T1 …)")
    ap.add_argument("--oran", action="append", type=_parse_offer, default=[], help="'Pazar=oran', tekrarlanabilir")
    ap.add_argument("--bulten", action="store_true", help="references.json'daki başlamamış maçlar")
    ap.add_argument("--referans", default=str(ROOT / "data" / "global_odds" / "latest" / "references.json"))
    ap.add_argument("--en-fazla", type=int, default=40)
    ap.add_argument("--min-oran", type=float, default=MIN_ODDS)
    ap.add_argument("--min-avantaj", type=float, default=MIN_EDGE, help="değerli tercih için olasılık×oran−1 eşiği")
    args = ap.parse_args(argv)
    if any(excluded({"league": name}) for name in args.lig or []):
        ap.error("Lig kapsam dışında.")
    if args.devre is not None:
        if args.bulten or args.oran or not args.pinnacle or not args.pinnacle_ou25:
            ap.error("--devre yalnız maç önü 1X2 ve 2.5 gol fiyatlarıyla ayrı çalışır.")
        try:
            forecast = ym.second_half_at_break(args.pinnacle, args.pinnacle_ou25,
                                               tuple(args.devre), division=args.lig[0] if args.lig else None)
        except ValueError as exc:
            ap.error(str(exc))
        print("Devre arası • yalnız ikinci yarı • maç önü tahmini değildir")
        print(" / ".join(f"{name} %{100*p:.1f}" for name, p in forecast.items()))
        return 0
    if args.bulten:
        return bulten(args)
    if not args.pinnacle:
        ap.error("--pinnacle ya da --bulten gerekli")
    return single(args)


if __name__ == "__main__":
    raise SystemExit(main())
