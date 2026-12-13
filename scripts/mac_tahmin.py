#!/usr/bin/env python3
"""Büro bağımsız QuantFoot Pro Maç Tahmin Aracı (CLI).

Örnek kullanım:
    PYTHONPATH=src python3 scripts/mac_tahmin.py \
        --home "Arsenal" --away "Chelsea" --league "Premier League" \
        --home-xg 1.85 --away-xg 1.05 \
        --home-elo 1980 --away-elo 1860 \
        --sharp-1x2 1.72 3.85 4.90 --sharp-ou25 1.82 2.02
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from quantfoot.data.fixture_scope import excluded
from quantfoot.config import DEFAULT_CONFIG  # noqa: E402
from quantfoot.data.shot_xg_lineup import PlayerImpact  # noqa: E402
from quantfoot.predictor import MatchForecastInput, format_forecast_markdown, predict_match  # noqa: E402


def _parse_absences(raw: list[str]) -> tuple[PlayerImpact, ...]:
    """Parse ``Name:POS:status[:minutes_share]`` strings into PlayerImpact objects."""
    out = []
    for item in raw:
        parts = [p.strip() for p in item.split(":")]
        if len(parts) < 2 or not parts[0] or not parts[1]:
            continue
        share = 0.80
        if len(parts) >= 4 and parts[3]:
            val = float(parts[3])
            if not math.isfinite(val):
                raise ValueError(f"Invalid non-finite minutes_share in absence spec: {item!r}")
            share = max(0.0, min(1.0, val))
        out.append(
            PlayerImpact(
                name=parts[0],
                position=parts[1].upper(),
                status=parts[2] if len(parts) >= 3 and parts[2] else "out",
                minutes_share=share,
            )
        )
    return tuple(out)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="QuantFoot Pro Maç Tahmin Motoru")
    ap.add_argument("--home", required=True, help="Ev sahibi takım")
    ap.add_argument("--away", required=True, help="Deplasman takımı")
    ap.add_argument("--league", default="", help="Lig adı")
    ap.add_argument("--home-xg", type=float, default=None, help="Ev sahibi temel xG")
    ap.add_argument("--away-xg", type=float, default=None, help="Deplasman temel xG")
    ap.add_argument("--rho", type=float, default=MatchForecastInput.rho, help="Dixon-Coles düşük skor korelasyonu")
    ap.add_argument("--neutral", action="store_true", help="Tarafsız saha")
    ap.add_argument("--home-elo", type=float, default=None, help="Ev sahibi ClubElo puanı")
    ap.add_argument("--away-elo", type=float, default=None, help="Deplasman ClubElo puanı")
    ap.add_argument("--sharp-1x2", type=float, nargs=3, metavar=("O1", "OX", "O2"), help="Keskin piyasa 1X2 oranları")
    ap.add_argument("--sharp-ou25", type=float, nargs=2, metavar=("OVER", "UNDER"), help="Keskin piyasa 2.5 Üst/Alt oranları")
    ap.add_argument("--market-weight", type=float, default=DEFAULT_CONFIG.fusion.market_weight,
                    help="Keskin fiyat varken piyasa log-havuzu ağırlığı (0..0.97)")
    ap.add_argument("--home-out", action="append", default=[], help="Ev eksik (Ad:POZ:durum[:dakika_payi])")
    ap.add_argument("--away-out", action="append", default=[], help="Dep eksik (Ad:POZ:durum[:dakika_payi])")
    ap.add_argument("--home-rest", type=float, default=None, help="Ev sahibi dinlenme günü")
    ap.add_argument("--away-rest", type=float, default=None, help="Deplasman dinlenme günü")
    ap.add_argument("--json", action="store_true", help="JSON çıktısı bas")
    args = ap.parse_args(argv)
    if excluded(vars(args)):
        ap.error("Karşılaşma kapsam dışında.")

    inp = MatchForecastInput(
        home=args.home,
        away=args.away,
        league=args.league,
        home_xg=args.home_xg,
        away_xg=args.away_xg,
        rho=args.rho,
        neutral=args.neutral,
        home_elo=args.home_elo,
        away_elo=args.away_elo,
        sharp_1x2_odds=tuple(args.sharp_1x2) if args.sharp_1x2 else None,
        sharp_ou25_odds=tuple(args.sharp_ou25) if args.sharp_ou25 else None,
        market_weight=args.market_weight,
        home_absences=_parse_absences(args.home_out),
        away_absences=_parse_absences(args.away_out),
        home_rest_days=args.home_rest,
        away_rest_days=args.away_rest,
    )
    res = predict_match(inp)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2, allow_nan=False))
    else:
        print(format_forecast_markdown(res))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
