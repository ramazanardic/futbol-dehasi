"""Kalshi futbol tarama ve Polymarket çapraz doğrulama CLI aracı."""

from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path
from typing import Any

from quantfoot.markets.kalshi_client import cross_confirm_polymarket, fetch_kalshi_soccer_markets

ROOT = Path(__file__).resolve().parents[1]
OUT_PATH = ROOT / "data" / "global_odds" / "latest" / "kalshi.json"


def _load_polymarket(path: Path | None) -> list[dict[str, Any]]:
    if path is None or not path.exists():
        return []
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return []
    if isinstance(raw, list):
        return [x for x in raw if isinstance(x, dict)]
    if isinstance(raw, dict):
        for key in ("markets", "signals", "rows", "items"):
            if isinstance(raw.get(key), list):
                return [x for x in raw[key] if isinstance(x, dict)]
    return []


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Kalshi açık API futbol tarayıcı")
    ap.add_argument("--polymarket-json", type=Path, default=None, help="Çapraz doğrulama için Polymarket JSON yolu")
    ap.add_argument("--max-diff", type=float, default=0.04, help="İki borsa arası en fazla olasılık farkı")
    ap.add_argument("--min-vol", type=float, default=100.0, help="En düşük Kalshi hacmi")
    args = ap.parse_args(argv)

    markets = fetch_kalshi_soccer_markets(strict=True)
    pm_rows = _load_polymarket(args.polymarket_json)
    confirmed = cross_confirm_polymarket(
        markets,
        pm_rows,
        max_prob_diff=args.max_diff,
        min_kalshi_volume=args.min_vol,
    )
    payload = {
        "fetched_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "kalshi_soccer_count": len(markets),
        "confirmed_count": len(confirmed),
        "markets": markets,
        "cross_confirmed": confirmed,
    }
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Kalshi futbol: {len(markets)} pazar | Çift-borsa onaylı: {len(confirmed)}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
