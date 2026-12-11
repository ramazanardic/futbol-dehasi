#!/usr/bin/env python3
"""Closed-loop Daily Calibration & CLV runner for QuantFoot Pro.

Examples:
    PYTHONPATH=src python3 scripts/gunluk_kalibrasyon_dongusu.py --status
    PYTHONPATH=src python3 scripts/gunluk_kalibrasyon_dongusu.py --record-live --date 2026-12-09
    PYTHONPATH=src python3 scripts/gunluk_kalibrasyon_dongusu.py --closing-odds 9001 1.72 3.90 4.65
    PYTHONPATH=src python3 scripts/gunluk_kalibrasyon_dongusu.py --settle-match 9001 2 1
    PYTHONPATH=src python3 scripts/gunluk_kalibrasyon_dongusu.py --recalibrate
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.data.live_fixtures import fetch_live_fixtures  # noqa: E402
from quantfoot.evaluation.daily_clv_loop import DailyCalibrationLoop, ForecastWindowClosed  # noqa: E402


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="QuantFoot Pro Günlük Kalibrasyon ve CLV Döngüsü")
    p.add_argument("--ledger", default=None, help="Özel JSONL defter yolu (varsayılan: data/calibration/pro_clv_ledger.jsonl)")
    p.add_argument("--state", default=None, help="Özel kalibrasyon durum JSON yolu")
    p.add_argument("--status", action="store_true", help="Güncel CLV ve kalibrasyon özetini yazdır")
    p.add_argument("--record-live", action="store_true", help="Canlı fikstür tahminlerini deftere kaydet")
    p.add_argument("--date", default=None, help="YYYY-MM-DD tarih filtresi (--record-live için)")
    p.add_argument("--closing-odds", nargs=4, metavar=("MATCH_ID", "O1", "OX", "O2"), help="Kapanış keskin 1X2 oranını kaydet")
    p.add_argument("--settle-match", nargs=3, metavar=("MATCH_ID", "HOME_G", "AWAY_G"), help="Maç sonucunu kapat ve skorla")
    p.add_argument("--recalibrate", action="store_true", help="Kapanan maçlardan güvenli ağırlık/sıcaklık kalibrasyonu çalıştır")
    p.add_argument("--min-settled", type=int, default=None, help="Yeniden kalibrasyon için minimum kapanan maç sayısı")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    kwargs = {}
    if args.ledger:
        kwargs["ledger_path"] = Path(args.ledger)
    if args.state:
        kwargs["state_path"] = Path(args.state)
    loop = DailyCalibrationLoop(**kwargs)

    out: dict[str, object] = {}
    if args.record_live:
        live = fetch_live_fixtures(date_iso=args.date)
        recorded = 0
        skipped = 0
        for f in live.get("fixtures", []):
            if f.get("state") != "pre":
                skipped += 1
                continue
            fc = f.get("forecast") or {}
            c1 = fc.get("1x2")
            if not c1:
                continue
            try:
                loop.record_forecast(
                    match_id=str(f.get("id") or f"{live.get('date')}_{f.get('home_team')}_{f.get('away_team')}"),
                    kickoff_utc=f.get("kickoff_utc"),
                    date=str(live.get("date") or ""),
                    league=str(f.get("league") or "Global"),
                    home=str(f.get("home_team") or ""),
                    away=str(f.get("away_team") or ""),
                    model_1x2=c1,
                    fundamental_1x2=fc.get("fundamental_1x2"),
                    components=fc.get("model_components"),
                    opening_sharp_odds=f.get("sharp_1x2_odds"),
                )
            except ForecastWindowClosed:
                skipped += 1
                continue
            recorded += 1
        out["skipped_outside_prematch"] = skipped
        out["recorded_live"] = recorded

    if args.closing_odds:
        mid, o1, ox, o2 = args.closing_odds
        out["closing_updated"] = loop.update_closing_odds(mid, [float(o1), float(ox), float(o2)])

    if args.settle_match:
        mid, hg, ag = args.settle_match
        out["settled"] = loop.settle_result(mid, int(hg), int(ag))

    if args.recalibrate:
        out["recalibration"] = loop.recalibrate(min_settled=args.min_settled)

    if args.status or not out:
        out["summary"] = loop.summary()

    print(json.dumps(out, ensure_ascii=False, indent=2, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
