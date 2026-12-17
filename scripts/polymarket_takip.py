#!/usr/bin/env python3
"""Polymarket canlı futbol piyasaları, açık pozisyon ve steam takip aracı.

    python scripts/polymarket_takip.py                 # 48 saat içindeki likit maçları listeler
    python scripts/polymarket_takip.py --pencere 24 --steam --oi --kaydet
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from quantfoot.data.polymarket import (  # noqa: E402
    MAX_SPREAD,
    MIN_VOLUME_USD,
    append_shadow_snapshot,
    fetch_polymarket_references,
)

TSI = dt.timezone(dt.timedelta(hours=3))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Polymarket canlı futbol piyasaları, likidite ve steam takibi")
    ap.add_argument("--pencere", type=float, default=48.0, help="Saat cinsinden maç penceresi (varsayılan 48)")
    ap.add_argument("--min-hacim", type=float, default=MIN_VOLUME_USD, help="Minimum toplam hacim USD")
    ap.add_argument("--max-spread", type=float, default=MAX_SPREAD, help="Maksimum bid-ask spread (ör. 0.04)")
    ap.add_argument("--steam", action="store_true", help="1s/6s fiyat kayması (Data API v2 prices-history) çek")
    ap.add_argument("--oi", action="store_true", help="Data API açık pozisyon (open interest USD) çek")
    ap.add_argument("--kaydet", action="store_true", help="data/ileri_kayit/&lt;ay&gt;/polymarket_golge.jsonl'a kaydet")
    ap.add_argument("--json", action="store_true", dest="as_json", help="Ham JSON çıktı ver")
    args = ap.parse_args(argv)

    refs, meta = fetch_polymarket_references(
        window_hours=args.pencere,
        max_spread=args.max_spread,
        min_volume_usd=args.min_hacim,
        include_history=args.steam,
        include_oi=args.oi,
    )
    if args.kaydet and refs:
        path = append_shadow_snapshot(refs, ledger_root=ROOT / "data" / "ileri_kayit")
        meta["shadow_path"] = str(path)
    if args.as_json:
        print(json.dumps({"meta": meta, "references": refs}, ensure_ascii=False, indent=2))
        return 0

    print(f"Polymarket futbol: {len(refs)} likit maç (etkinlik: {meta['events_raw']}, sayfa: {meta['pages_fetched']})")
    for r in sorted(refs, key=lambda x: x.get("kickoff_utc") or ""):
        ko = dt.datetime.fromisoformat(str(r["kickoff_utc"]).replace("Z", "+00:00")).astimezone(TSI)
        x12 = r["x12"]
        pm = r.get("polymarket_meta") or {}
        ou_txt = f"2.5Ü {r['ou'][1][0]:.2f}/{r['ou'][1][1]:.2f}" if r.get("ou") else "-"
        oi_txt = f" | OI ${pm['open_interest_usd']:,.0f}" if pm.get("open_interest_usd") else ""
        ek = ",".join(sorted((r.get("markets") or {}).keys())) or "-"
        steam_parts = []
        for side, d in (pm.get("steam") or {}).items():
            if "delta_1h" in d and abs(d["delta_1h"]) >= 0.02:
                steam_parts.append(f"{side} {d['delta_1h']:+.1%}/1s")
        steam_txt = " | STEAM: " + ", ".join(steam_parts) if steam_parts else ""
        print(
            f"  {ko:%d.%m %H:%M} [{r.get('league') or '-'}] {r['home']} - {r['away']} | "
            f"MS {x12[0]:.2f}/{x12[1]:.2f}/{x12[2]:.2f} (sp {r.get('x12_spread', 0):.1%}) | "
            f"{ou_txt} | Hacim ${pm.get('volume_usd', 0):,.0f}{oi_txt} | Ek: {ek}{steam_txt}"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
