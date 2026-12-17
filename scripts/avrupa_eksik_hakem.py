"""Avrupa geneli sakat/cezalı ve hakem kart ortalaması CLI aracı."""

from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path

from quantfoot.data.avrupa_eksik_hakem import EUROPE_LEAGUES, scan_europe_leagues

ROOT = Path(__file__).resolve().parents[1]
LEDGER_PATH = ROOT / "data" / "hakem_kart_defteri.json"
OUT_PATH = ROOT / "data" / "avrupa_eksik_hakem" / "latest.json"
REPORT_PATH = ROOT / "reports" / "avrupa_eksik_hakem.md"


def veri_durumu(rows: list[dict], ledger: dict) -> dict:
    """Taramanın gerçekte ne kadar veri bulduğu: sinyaller boşsa nedenini rapor söylesin."""
    return {
        "mac": len(rows),
        "hakemi_bilinen": sum(1 for r in rows if r.get("referee")),
        "eksik_verisi_olan": sum(1 for r in rows if r.get("injuries_reported")),
        "defterdeki_hakem": len(ledger.get("referees") or {}),
        "defterdeki_mac": len(ledger.get("seen_event_ids") or []),
    }


def _render_md(rows: list[dict], durum: dict | None = None) -> str:
    lines = ["# Avrupa Sakat/Cezalı ve Hakem Kart Raporu", ""]
    if durum is not None:
        lines.append(
            f"Veri durumu: hakemi bilinen `{durum['hakemi_bilinen']}/{durum['mac']}` | "
            f"eksik listesi gelen `{durum['eksik_verisi_olan']}/{durum['mac']}` | "
            f"hakem defteri `{durum['defterdeki_hakem']}` hakem, `{durum['defterdeki_mac']}` maç"
        )
        if durum["mac"] and (durum["hakemi_bilinen"] == 0 or durum["eksik_verisi_olan"] == 0):
            lines.append("")
            lines.append("**Uyarı:** kaynak bu taramada hakem ya da eksik bilgisi vermedi; sinyaller `VERI_YOK`.")
        lines.append("")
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
            {
                "fetched_at": dt.datetime.now(dt.timezone.utc).isoformat(),
                "veri_durumu": veri_durumu(upcoming, new_ledger),
                "matches": upcoming,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    durum = veri_durumu(upcoming, new_ledger)
    REPORT_PATH.write_text(_render_md(upcoming, durum), encoding="utf-8")
    print(
        f"Avrupa tarama: {durum['mac']} yaklaşan maç | hakemi bilinen {durum['hakemi_bilinen']} | "
        f"eksik listesi gelen {durum['eksik_verisi_olan']} | hakem defteri {durum['defterdeki_hakem']}"
    )
    if durum["mac"] and (durum["hakemi_bilinen"] == 0 or durum["eksik_verisi_olan"] == 0):
        # İş akışı günlüğünde görünür uyarı; veri işini durdurmaz.
        print("::warning::ESPN bu taramada hakem ya da eksik bilgisi vermedi; sinyaller VERI_YOK.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
