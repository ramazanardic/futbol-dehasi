"""Kalshi futbol tarama ve Polymarket çapraz doğrulama CLI aracı."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
from pathlib import Path
from typing import Any

import requests

from quantfoot.markets.kalshi_client import cross_confirm_polymarket, fetch_kalshi_soccer_markets

ROOT = Path(__file__).resolve().parents[1]
OUT_PATH = ROOT / "data" / "global_odds" / "latest" / "kalshi.json"


def _send_telegram(text: str) -> bool:
    token = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
    chat_id = os.getenv("TELEGRAM_CHAT_ID", "").strip()
    if not token or not chat_id:
        return False
    try:
        r = requests.post(
            f"https://api.telegram.org/bot{token}/sendMessage",
            json={"chat_id": chat_id, "text": text},
            timeout=15,
        )
        return r.ok
    except Exception:
        return False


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


def main() -> int:
    ap = argparse.ArgumentParser(description="Kalshi açık API futbol tarayıcı")
    ap.add_argument("--polymarket-json", type=Path, default=None, help="Çapraz doğrulama için Polymarket JSON yolu")
    ap.add_argument("--max-diff", type=float, default=0.04, help="İki borsa arası en fazla olasılık farkı")
    ap.add_argument("--min-vol", type=float, default=100.0, help="En düşük Kalshi hacmi")
    ap.add_argument("--telegram", action="store_true", help="Çift-borsa onaylı sinyalleri Telegram'a gönder")
    args = ap.parse_args()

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

    if args.telegram and confirmed:
        lines = ["Kalshi + Polymarket Çift-Borsa Onayı:"]
        for row in confirmed[:8]:
            lines.append(
                f"- {row['title']}: PM %{row['polymarket_prob']*100:.1f} / Kalshi %{row['kalshi_prob']*100:.1f} "
                f"(ort %{row['consensus_prob']*100:.1f}, fark %{row['prob_diff']*100:.1f})"
            )
        _send_telegram("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
