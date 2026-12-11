#!/usr/bin/env python3
"""Günlük değer listesi: Nesine oranı, keskin piyasanın (Pinnacle / borsa) marjsız adil oranından yüksek mi?

Örnek:
    python scripts/nesine_deger.py                     # Nesine bültenini indir, references.json ile karşılaştır
    python scripts/nesine_deger.py --bulten bulten.json  # kayıtlı bülten JSON'u ile
    python scripts/nesine_deger.py --min-ev 0.03 --json
    python scripts/nesine_deger.py --kasa 2000           # önerilen miktarı TL olarak da yaz

Keskin referans: data/global_odds/latest/references.json (GitHub Actions global-odds işi günceller).
Bu liste garanti değildir; değerin tek ölçüsü uzun vadede kapanış oranına göre kazançtır (CLV).
Miktar kuralı (çeyrek Kelly, seçim ve maç başına kasanın %2'si, gün başına %10): src/quantfoot/strategy/bahis_miktari.py
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from quantfoot.markets import nesine_deger as nd  # noqa: E402
from quantfoot.strategy.bahis_miktari import metin, miktar_ekle  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bulten", type=Path, help="kayıtlı Nesine bülten JSON'u (verilmezse indirilir)")
    ap.add_argument("--referans", type=Path, default=nd.REFERENCES_PATH)
    ap.add_argument("--min-ev", type=float, default=nd.MIN_EV)
    ap.add_argument("--min-oran", type=float, default=nd.MIN_ODDS)
    ap.add_argument("--kasa", type=float, help="kasa (TL); verilirse önerilen miktar TL olarak da yazılır")
    ap.add_argument("--json", action="store_true", help="sonucu JSON yaz")
    args = ap.parse_args(argv)

    try:
        payload = json.loads(args.bulten.read_text(encoding="utf-8")) if args.bulten else nd.fetch_prebulten()
    except RuntimeError as exc:
        print(f"Nesine okunamadı: {exc}", file=sys.stderr)
        return 2
    matches = nd.parse_prebulten(payload)
    refs = nd.load_references(args.referans)
    from quantfoot.evaluation.lig_karnesi import dislanan_ligler

    dislanan = dislanan_ligler()
    rows = nd.value_bets(matches, refs, min_ev=args.min_ev, min_odds=args.min_oran, dislanan=dislanan)
    if args.kasa is not None:
        rows = miktar_ekle(rows, kasa=args.kasa)
    if args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
        return 0
    print(f"Nesine maçı: {len(matches)} · keskin referans: {len(refs)} · değerli seçim: {len(rows)}")
    if dislanan:
        print("Lig karnesine göre dışlanan ligler (kapanışı düzenli kaybettirdi): " + ", ".join(sorted(dislanan)))
    for r in rows:
        print(f"{r['kickoff_utc'] or '?':.16} {r['home']} - {r['away']} | {r['selection']} "
              f"Nesine {r['nesine_odds']:.2f} · adil {r['fair_odds']:.2f} · avantaj %{100 * r['ev']:.1f} "
              f"({r['sharp_source']}, {r['sharp_age_h']} sa önce) | {metin(r)}")
    if not rows:
        print("Eşiği geçen seçim yok: Pas.")
    print("Bahis tavsiyesi değildir; hiçbir seçim garanti değildir.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
