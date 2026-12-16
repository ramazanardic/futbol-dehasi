"""Nesine'den bağımsız Polymarket + Kalshi Para Akışı Radarı ve CLV Karnesi CLI aracı."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
from pathlib import Path

import requests

from quantfoot.markets.poly_para_akisi import (
    detect_money_flow,
    enrich_with_kalshi,
    fetch_kalshi_for_radar,
    fetch_polymarket_soccer,
    format_telegram_message,
    split_telegram_chunks,
    summarize_clv_report,
    update_clv_ledger,
)

ROOT = Path(__file__).resolve().parents[1]
STATE_PATH = ROOT / "data" / "poly_radar" / "state.json"
LATEST_PATH = ROOT / "data" / "poly_radar" / "latest.json"
CLV_PATH = ROOT / "data" / "poly_radar" / "clv_ledger.json"


def _send_telegram(text: str) -> bool:
    token = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
    chat_id = os.getenv("TELEGRAM_CHAT_ID", "").strip()
    if not token or not chat_id:
        return False
    ok_all = True
    for chunk in split_telegram_chunks(text):
        try:
            r = requests.post(
                f"https://api.telegram.org/bot{token}/sendMessage",
                json={"chat_id": chat_id, "text": chunk, "disable_web_page_preview": True},
                timeout=15,
            )
            ok_all = ok_all and r.ok
        except Exception:
            ok_all = False
    return ok_all


def main() -> int:
    ap = argparse.ArgumentParser(description="Nesine'den bağımsız Polymarket + Kalshi para akışı radarı")
    ap.add_argument("--min-delta", type=float, default=0.03, help="Anlık alarm için en az olasılık kayması (0.03 = %3)")
    ap.add_argument("--min-vol", type=float, default=1000.0, help="Anlık alarm için en az 24s hacim (USD)")
    ap.add_argument("--ozet", action="store_true", help="Tüm aktif futbol pazarlarını Maç/Uzun Vadeli ayrımlı dök")
    ap.add_argument("--karne", action="store_true", help="Son 7 günlük CLV performans karnesini mesaja ekle")
    ap.add_argument("--kalshi-kapali", action="store_true", help="Kalshi çift borsa doğrulamasını atla")
    ap.add_argument("--telegram", action="store_true", help="Telegram bildirimi gönder")
    ap.add_argument("--kuru", action="store_true", help="Dosya yazma ve Telegram gönderme, yalnız ekrana bas")
    args = ap.parse_args()

    markets = fetch_polymarket_soccer()
    if not markets:
        print("Polymarket'ten doğrulanabilir futbol pazarı alınamadı; önceki kayıt korunuyor.")
        return 0
    kalshi_matched = 0
    if not args.kalshi_kapali:
        kalshi_markets = fetch_kalshi_for_radar()
        kalshi_matched = enrich_with_kalshi(markets, kalshi_markets)

    prev_state = json.loads(STATE_PATH.read_text(encoding="utf-8")) if STATE_PATH.exists() else {}
    alerts, new_state = detect_money_flow(
        markets,
        prev_state,
        min_delta_prob=args.min_delta,
        min_volume_24h=args.min_vol,
    )

    prev_ledger = json.loads(CLV_PATH.read_text(encoding="utf-8")) if CLV_PATH.exists() else []
    new_ledger = update_clv_ledger(prev_ledger, alerts, markets)
    clv_report = summarize_clv_report(new_ledger, days=7) if args.karne else None

    msg = format_telegram_message(alerts, markets, include_digest=args.ozet, clv_report=clv_report)
    print(
        f"Polymarket futbol: {len(markets)} pazar | Kalshi onayli: {kalshi_matched} | "
        f"Hareket: {len(alerts)} | CLV kayit: {len(new_ledger)}"
    )
    if msg:
        print(msg)

    if args.kuru:
        return 0

    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    STATE_PATH.write_text(json.dumps(new_state, ensure_ascii=False, indent=2), encoding="utf-8")
    CLV_PATH.write_text(json.dumps(new_ledger, ensure_ascii=False, indent=2), encoding="utf-8")
    LATEST_PATH.write_text(
        json.dumps(
            {
                "fetched_at": dt.datetime.now(dt.timezone.utc).isoformat(),
                "markets_count": len(markets),
                "kalshi_confirmed_count": kalshi_matched,
                "alerts_count": len(alerts),
                "alerts": alerts,
                "markets": markets,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    if args.telegram and msg:
        sent = _send_telegram(msg)
        print(f"Telegram gonderildi: {sent}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
