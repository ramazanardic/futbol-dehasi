"""Günlük ClubElo + opsiyonel Understat xG/xGA güncelleme CLI aracı."""

from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path

from quantfoot.data.clubelo_understat import (
    fetch_clubelo_ratings,
    fetch_understat_top5,
    merge_clubelo_fallback,
)

ROOT = Path(__file__).resolve().parents[1]
ELO_PATH = ROOT / "data" / "clubelo_fallback.json"
XG_OUT_PATH = ROOT / "data" / "understat_xg" / "latest.json"
XG_REPORT_PATH = ROOT / "reports" / "understat_xg_ozet.md"


def _render_markdown(xg_payload: dict) -> str:
    teams = xg_payload.get("teams") or []
    lucky = [t for t in teams if t.get("regresyon_sinyali") == "ASIRI_SANSLI"][:10]
    unlucky = [t for t in teams if t.get("regresyon_sinyali") == "ASIRI_SANSSIZ"][:10]
    lines = [
        f"# Understat xG/xGA Regresyon Özeti ({xg_payload.get('season')})",
        "",
        f"Güncelleme: `{xg_payload.get('fetched_at')}` | Toplam takım: `{len(teams)}`",
        "",
        "## Skorda Aşırı Şanslı (Düşüş Adayı)",
    ]
    for t in lucky:
        lines.append(
            f"- **{t['team']}** ({t['league']}): Puan {t['pts']} vs xPts {t['xpts']} "
            f"({t['pts_minus_xpts']:+.1f}) | G-xG: {t['g_minus_xg']:+.1f}"
        )
    lines.append("")
    lines.append("## Skorda Aşırı Şanssız (Çıkış Adayı)")
    for t in unlucky:
        lines.append(
            f"- **{t['team']}** ({t['league']}): Puan {t['pts']} vs xPts {t['xpts']} "
            f"({t['pts_minus_xpts']:+.1f}) | G-xG: {t['g_minus_xg']:+.1f}"
        )
    return "\n".join(lines) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description="Günlük ClubElo ve opsiyonel Understat xG/xGA akışı")
    ap.add_argument("--date", default=None, help="ClubElo tarihi YYYY-MM-DD (varsayılan bugün)")
    ap.add_argument("--season", default=None, help="Understat sezonu (ör. 2026)")
    ap.add_argument("--understat-atla", action="store_true", help="Understat adımını atla (Actions IP engeli / xg-guncelle tekrarı önlemi)")
    args = ap.parse_args()

    today = args.date or dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    elo_ok = False
    try:
        fresh_elo = fetch_clubelo_ratings(date=today)
        existing = json.loads(ELO_PATH.read_text(encoding="utf-8")) if ELO_PATH.exists() else {"ratings": {}}
        if not fresh_elo:
            raise ValueError("ClubElo geçerli bir takım puanı döndürmedi.")
        if fresh_elo:
            merged = merge_clubelo_fallback(existing, fresh_elo, as_of_date=today)
            ELO_PATH.write_text(json.dumps(merged, ensure_ascii=False, indent=1), encoding="utf-8")
            elo_ok = True
            print(f"ClubElo güncellendi: {len(fresh_elo)} kulüp tazelendi, toplam {merged['clubs']}.")
    except Exception as exc:
        print(f"ClubElo uyarısı (mevcut fallback korundu): {exc}")

    if args.understat_atla:
        print("Understat adımı atlandı (--understat-atla).")
        return 0 if elo_ok else 1

    xg_payload = fetch_understat_top5(season=args.season)
    if xg_payload.get("teams_count", 0) > 0:
        XG_OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        XG_OUT_PATH.write_text(json.dumps(xg_payload, ensure_ascii=False, indent=2), encoding="utf-8")
        XG_REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
        XG_REPORT_PATH.write_text(_render_markdown(xg_payload), encoding="utf-8")
        print(f"Understat xG/xGA: {xg_payload['teams_count']} takım kaydedildi.")
    else:
        print("Understat boş döndü; mevcut xG dosyası korundu.")
    return 0 if elo_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
