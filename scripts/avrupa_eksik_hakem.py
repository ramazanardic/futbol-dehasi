"""Avrupa geneli sakat/cezalı ve hakem kart ortalaması CLI aracı."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
from pathlib import Path

import requests

from quantfoot.data.avrupa_eksik_hakem import EUROPE_LEAGUES, scan_europe_leagues

ROOT = Path(__file__).resolve().parents[1]
LEDGER_PATH = ROOT / "data" / "hakem_kart_defteri.json"
OUT_PATH = ROOT / "data" / "avrupa_eksik_hakem" / "latest.json"
REPORT_PATH = ROOT / "reports" / "avrupa_eksik_hakem.md"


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


def _render_md(rows: list[dict]) -> str:
    lines = ["# Avrupa Sakat/Cezalı ve Hakem Kart Raporu", ""]
    flagged = [
        r
        for r in rows
        if (r.get("signals") or {}).get("card_signal") in ("YUKSEK_KART", "DUSUK_KART")
        or (r.get("signals") or {}).get("injury_signal") == "KRITIK_EKSIK"
    ]
    lines.append(f"Taranan maç: `{len(rows)}` | Öne çıkan sinyal: `{len(flagged)}`")
    lines.append("")
    for r in flagged[:25]:
        sig = r.get("signals") or {}
        lines.append(
            f"- **{r.get('name')}** (`{r.get('league')}`) | Hakem: {r.get('referee') or '-'} "
            f"({sig.get('card_signal')}, ort: {sig.get('ref_avg_cards')}) | "
            f"Eksik: {sig.get('injury_signal')} (max {sig.get('max_team_absences')})"
        )
    return "\n".join(lines) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description="Avrupa sakat/cezalı ve hakem kart tarayıcı")
    ap.add_argument("--days-back", type=int, default=1, help="Hakem kart biriktirme için geriye gün")
    ap.add_argument("--days-ahead", type=int, default=2, help="Yaklaşan maç tarama penceresi (gün)")
    ap.add_argument("--telegram", action="store_true", help="Kritik eksik/kart sinyallerini Telegram'a at")
    args = ap.parse_args()

    today = dt.datetime.now(dt.timezone.utc).date()
    dates = [
        (today + dt.timedelta(days=d)).strftime("%Y-%m-%d")
        for d in range(-args.days_back, args.days_ahead + 1)
    ]
    ledger = json.loads(LEDGER_PATH.read_text(encoding="utf-8")) if LEDGER_PATH.exists() else {}
    upcoming, new_ledger = scan_europe_leagues(dates=dates, leagues=EUROPE_LEAGUES, ledger=ledger, strict=True)

    LEDGER_PATH.parent.mkdir(parents=True, exist_ok=True)
    LEDGER_PATH.write_text(json.dumps(new_ledger, ensure_ascii=False, indent=2), encoding="utf-8")
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(
        json.dumps(
            {"fetched_at": dt.datetime.now(dt.timezone.utc).isoformat(), "matches": upcoming},
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(_render_md(upcoming), encoding="utf-8")
    print(f"Avrupa tarama: {len(upcoming)} yaklaşan maç | Hakem defteri: {len(new_ledger.get('referees') or {})}")

    if args.telegram:
        alerts = [
            r for r in upcoming
            if (r.get("signals") or {}).get("card_signal") == "YUKSEK_KART"
            or (r.get("signals") or {}).get("injury_signal") == "KRITIK_EKSIK"
        ]
        if alerts:
            msg = ["Avrupa Eksik & Hakem Kart Sinyali:"]
            for a in alerts[:8]:
                s = a["signals"]
                msg.append(f"- {a['name']} | Hakem: {a.get('referee') or '-'} ({s['card_signal']}) | Eksik: {s['max_team_absences']}")
            _send_telegram("\n".join(msg))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
