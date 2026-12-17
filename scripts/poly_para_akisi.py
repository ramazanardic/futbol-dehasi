"""Nesine'den bağımsız Polymarket + Kalshi Maç Pazarları Para Akışı Radarı CLI aracı (v2)."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
from pathlib import Path

import requests

from quantfoot.markets.poly_para_akisi import (
    RadarSourceError,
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
STATUS_PATH = LATEST_PATH.with_name("status.json")
CLV_PATH = ROOT / "data" / "poly_radar" / "clv_ledger.json"


def _send_telegram(text: str) -> tuple[int, int]:
    chunks = split_telegram_chunks(text)
    token = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
    chat_id = os.getenv("TELEGRAM_CHAT_ID", "").strip()
    if not token or not chat_id:
        return 0, len(chunks)
    accepted = 0
    for chunk in chunks:
        try:
            r = requests.post(
                f"https://api.telegram.org/bot{token}/sendMessage",
                json={"chat_id": chat_id, "text": chunk, "disable_web_page_preview": True},
                timeout=15,
            )
            if r.ok:
                payload = r.json()
                if isinstance(payload, dict) and payload.get("ok") is True:
                    accepted += 1
        except (requests.RequestException, ValueError):
            continue
    return accepted, len(chunks)


def _health(status: str, count: int, *, dry: bool):
    if dry:
        return
    try:
        previous = json.loads(LATEST_PATH.read_text(encoding="utf-8"))
        last_nonempty = previous.get("fetched_at") if isinstance(previous, dict) else None
    except (OSError, ValueError):
        last_nonempty = None
    STATUS_PATH.parent.mkdir(parents=True, exist_ok=True)
    STATUS_PATH.write_text(json.dumps({
        "checked_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "status": status, "eligible_markets": count, "last_nonempty_utc": last_nonempty,
    }, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description="Nesine'den bağımsız Polymarket + Kalshi maç pazarları para akışı radarı")
    ap.add_argument("--min-delta", type=float, default=0.03, help="Anlık alarm için en az olasılık kayması (0.03 = %%3)")
    ap.add_argument("--min-vol", type=float, default=5000.0, help="Gerçek para filtresi: en az 24s hacim (USD)")
    ap.add_argument("--pencere-saat", type=float, default=72.0, help="Yaklaşan tek maç penceresi (saat)")
    ap.add_argument("--cooldown-saat", type=float, default=3.0, help="Aynı yönde tekrar alarm kilidi (saat)")
    ap.add_argument("--ozet", action="store_true", help="Gerçek para akan tüm maç pazarlarını maç bazında gruplu dök")
    ap.add_argument("--karne", action="store_true", help="Son 7 günlük CLV performans karnesini mesaja ekle")
    ap.add_argument("--kalshi-kapali", action="store_true", help="Kalshi çift borsa doğrulamasını atla")
    ap.add_argument("--telegram", action="store_true", help="Telegram bildirimi gönder")
    ap.add_argument("--kuru", action="store_true", help="Dosya yazma ve Telegram gönderme, yalnız ekrana bas")
    args = ap.parse_args()

    try:
        markets = fetch_polymarket_soccer(
            min_volume_24h=args.min_vol,
            match_window_hours=args.pencere_saat,
        )
    except RadarSourceError as exc:
        print(f"{exc} Onceki kayit korunuyor.")
        _health("source_error", 0, dry=args.kuru)
        return 1
    if not markets:
        print("Polymarket: Esikleri karsilayan dogrulanmis mac pazari bulunamadi; onceki kayit korunuyor.")
        _health("no_eligible_markets", 0, dry=args.kuru)
        return 0
    kalshi_matched = 0
    kalshi_status = "kapali"
    if not args.kalshi_kapali:
        try:
            kalshi_markets = fetch_kalshi_for_radar()
        except RadarSourceError as exc:
            kalshi_status = "kaynak_hatasi"
            print(f"::warning::{exc} Polymarket bagimsiz devam ediyor.")
        else:
            kalshi_status = "tarandi"
            kalshi_matched = enrich_with_kalshi(markets, kalshi_markets)

    prev_state = json.loads(STATE_PATH.read_text(encoding="utf-8")) if STATE_PATH.exists() else {}
    alerts, new_state = detect_money_flow(
        markets,
        prev_state,
        min_delta_prob=args.min_delta,
        min_volume_24h=args.min_vol,
        cooldown_hours=args.cooldown_saat,
    )

    prev_ledger = json.loads(CLV_PATH.read_text(encoding="utf-8")) if CLV_PATH.exists() else []
    new_ledger = update_clv_ledger(prev_ledger, alerts, markets)
    clv_report = summarize_clv_report(new_ledger, days=7) if args.karne else None

    msg = format_telegram_message(alerts, markets, include_digest=args.ozet, clv_report=clv_report)
    print(
        f"Polymarket mac pazarlari: {len(markets)} pazar | Kalshi onayli: {kalshi_matched} | "
        f"Kalshi durum: {kalshi_status} | Hareket: {len(alerts)} | CLV kayit: {len(new_ledger)}"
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
                "min_volume_24h": args.min_vol,
                "markets_count": len(markets),
                "kalshi_confirmed_count": kalshi_matched,
                "kalshi_status": kalshi_status,
                "alerts_count": len(alerts),
                "alerts": alerts,
                "markets": markets,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    _health("ok", len(markets), dry=args.kuru)
    if args.telegram and msg:
        accepted, total = _send_telegram(msg)
        print(f"Telegram API kabul etti: {accepted}/{total} parca.")
        if accepted < total:
            print("::warning::Telegram bildirimi eksik veya kabul edilmedi.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
