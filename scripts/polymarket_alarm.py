#!/usr/bin/env python3
"""Polymarket bağımsız maç önü + canlı maç para akışı ve steam Telegram alarm döngüsü.

    python scripts/polymarket_alarm.py --tek --dry-run
    python scripts/polymarket_alarm.py --sure 295 --aralik-canli 120 --aralik-on 300 --telegram
"""

from __future__ import annotations

import argparse
import datetime as dt
import os
import sys
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from quantfoot.data.polymarket import fetch_polymarket_references  # noqa: E402
from quantfoot.markets.polymarket_alarm import (  # noqa: E402
    AlarmThresholds,
    format_telegram_alert,
    record_alert,
    scan_polymarket_alerts,
)


def _send_telegram(text: str, token: str, chat_id: str, session: requests.Session) -> bool:
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    try:
        r = session.post(url, json={"chat_id": chat_id, "text": text, "disable_web_page_preview": True}, timeout=(6.0, 12.0))
        return r.status_code == 200
    except requests.RequestException:
        return False


def _run_once(
    *,
    window_hours: float,
    state: dict[str, dict],
    send_tg: bool,
    dry_run: bool,
    token: str,
    chat_id: str,
    session: requests.Session,
) -> tuple[int, int]:
    now = dt.datetime.now(dt.timezone.utc)
    refs, meta = fetch_polymarket_references(
        window_hours=window_hours,
        max_spread=0.05,
        min_volume_usd=20_000.0,
        include_history=True,
        include_oi=True,
        include_live=True,
        include_whales=True,
        max_history_events=30,
        time_budget_s=55.0,
        session=session,
        now=now,
    )
    live_count = sum(1 for r in refs if (r.get("polymarket_meta") or {}).get("is_live"))
    alerts = scan_polymarket_alerts(refs, now=now, thresholds=AlarmThresholds(), state=state)
    print(f"[{now:%H:%M:%S}Z] taranan={len(refs)} (canli={live_count}) | uyari={len(alerts)} | sayfa={meta.get('pages_fetched', 0)}", flush=True)
    sent = 0
    for al in alerts:
        msg = format_telegram_alert(al)
        if dry_run or not send_tg:
            print(msg + "\n", flush=True)
            record_alert(state, al, now)
            sent += 1
        elif token and chat_id and _send_telegram(msg, token, chat_id, session):
            record_alert(state, al, now)
            sent += 1
    return live_count, sent


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Polymarket bağımsız maç önü + canlı maç para akışı alarmı")
    ap.add_argument("--pencere", type=float, default=24.0, help="Maç önü tarama penceresi (saat)")
    ap.add_argument("--sure", type=float, default=295.0, help="Döngü çalışma süresi (dakika)")
    ap.add_argument("--aralik-canli", type=float, default=120.0, help="Canlı maç varken bekleme (saniye)")
    ap.add_argument("--aralik-on", type=float, default=300.0, help="Yalnızca maç önü varken bekleme (saniye)")
    ap.add_argument("--tek", action="store_true", help="Tek tarama yapıp çık")
    ap.add_argument("--telegram", action="store_true", help="Telegram botuna gönder")
    ap.add_argument("--dry-run", action="store_true", help="Telegram'a atmadan ekrana yaz")
    args = ap.parse_args(argv)

    token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    chat_id = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
    sess = requests.Session()
    state: dict[str, dict] = {}

    if args.tek:
        _run_once(window_hours=args.pencere, state=state, send_tg=args.telegram, dry_run=args.dry_run, token=token, chat_id=chat_id, session=sess)
        return 0

    end_at = time.monotonic() + max(1.0, args.sure) * 60.0
    while time.monotonic() < end_at:
        live_count, _ = _run_once(
            window_hours=args.pencere, state=state, send_tg=args.telegram, dry_run=args.dry_run, token=token, chat_id=chat_id, session=sess,
        )
        wait_s = args.aralik_canli if live_count > 0 else args.aralik_on
        rem = end_at - time.monotonic()
        if rem <= 15.0:
            break
        time.sleep(min(wait_s, rem))
    return 0


if __name__ == "__main__":
    sys.exit(main())
