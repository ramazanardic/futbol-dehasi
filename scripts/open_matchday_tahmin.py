#!/usr/bin/env python3
"""Train QuantFoot Pro (Hybrid xG Dixon-Coles + Bivariate Poisson + Dynamic GAS-Poisson + Pi-Ratings) on any of 100+
`oladeeayo/open-matchday` leagues and forecast upcoming fixtures or run chronological walk-forward backtests.

Examples:
    python3 scripts/open_matchday_tahmin.py --league TUR_1_super-lig --limit 10
    python3 scripts/open_matchday_tahmin.py --league ENG_1_premier-league --backtest
    python3 scripts/open_matchday_tahmin.py --list-leagues
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.config import DEFAULT_CONFIG  # noqa: E402
from quantfoot.data.open_matchday import (  # noqa: E402
    POPULAR_LEAGUES,
    backtest_open_matchday_league,
    fetch_open_matchday_catalog,
    forecast_open_matchday_league,
)


def _print_forecast_markdown(data: dict) -> None:
    cal = data.get("calibration") or {}
    w = cal.get("weights") or {}
    w_str = ", ".join(f"{k}={v:.2f}" for k, v in w.items()) if w else "-"
    print(f"# {data['league_name']} ({data['league_code']}) — Sezon {data['season']}")
    print(
        f"Eğitim maçı: {data['trained_matches']} (son maç: {data['latest_result_date']}) · "
        f"Proxy xG: {'Aktif' if data['proxy_xg_enabled'] else 'Yok'} · "
        f"ρ = {data['fitted_rho']:+.3f} · Ev avantajı = {data['fitted_home_advantage']:+.3f}"
    )
    print(
        f"OOS Kalibrasyon ({cal.get('source', '-')}): T = {cal.get('temperature', 1.0):.3f} · "
        f"Ağırlıklar [{w_str}] · ClubElo eşleşme: {data.get('club_elo_matched', 0)} · "
        f"Sakatlık eşleşme: {data.get('absences_matched', 0)}\n"
    )
    print("| Tarih | Maç | xG (Ev-Dep) | MS 1 / X / 2 | 2.5 Üst | KG Var | Korner | Kart | En Olası Skor |")
    print("|---|---|---:|---:|---:|---:|---:|---:|---|")
    for fx in data["fixtures"]:
        fc = fx["forecast"]
        c1 = fc["1x2"]
        ou25 = fc["over_under"]["2.5"]["over"]
        btts = fc["btts"]["yes"]
        cor = fc["corners_cards"]["expected_corners"]["total"]
        crd = fc["corners_cards"]["expected_cards"]["total"]
        top_s = fc["top_scores"][0] if fc["top_scores"] else {"score": "-", "prob": 0.0}
        books = f" ({fx['n_books']}b)" if fx.get("n_books") else ""
        print(
            f"| {fx['date']} {fx['time']} | {fx['home_team']} - {fx['away_team']}{books} | "
            f"{fc['lambda_home']:.2f} - {fc['lambda_away']:.2f} | "
            f"%{c1['home']*100:.1f} / %{c1['draw']*100:.1f} / %{c1['away']*100:.1f} | "
            f"%{ou25*100:.1f} | %{btts*100:.1f} | {cor:.1f} | {crd:.1f} | "
            f"{top_s['score']} (%{top_s['prob']*100:.1f}) |"
        )


def _print_backtest_markdown(data: dict) -> None:
    bm = data["benchmark"]
    print(f"# Walk-Forward Backtest — {data['league_name']} ({data['league_code']}, Sezon {data['season']})")
    print(
        f"Toplam maç: {data['total_results']} · Out-of-sample test maçı: {bm['evaluated_matches']} · "
        f"En iyi model (RPS): {bm.get('best_model_by_rps', '-')}\n"
    )
    print("| Model | RPS (↓) | Log-Loss (↓) | Brier (↓) | İsabet (↑) | ECE (↓) |")
    print("|---|---:|---:|---:|---:|---:|")
    for name, m in bm["models"].items():
        print(
            f"| {name} | {m['rps']:.4f} | {m['log_loss']:.4f} | "
            f"{m['brier']:.4f} | %{m['accuracy']*100:.1f} | {m['ece']:.4f} |"
        )


def main() -> int:
    ap = argparse.ArgumentParser(description="Open-Matchday 100+ Lig Eğitim, Tahmin ve Walk-Forward Backtest CLI")
    ap.add_argument("--league", default="TUR_1_super-lig", help="Lig kodu (ör. TUR_1_super-lig, ENG_1_premier-league)")
    ap.add_argument("--season", default=None, help="Opsiyonel 4 haneli sezon kodu (ör. 2627)")
    ap.add_argument("--limit", type=int, default=12, help="Tahmin edilecek maksimum fikstür sayısı")
    ap.add_argument("--market-weight", type=float, default=DEFAULT_CONFIG.fusion.market_weight,
                    help="Piyasa konsensüs füzyon ağırlığı (0.0-0.97)")
    ap.add_argument("--backtest", action="store_true", help="Kronolojik walk-forward backtest çalıştır")
    ap.add_argument("--min-train", type=int, default=50, help="Backtest minimum başlangıç eğitim maçı")
    ap.add_argument("--refit-every", type=int, default=10, help="Backtest kaç maçta bir model yeniden eğitilsin")
    ap.add_argument("--list-leagues", action="store_true", help="Mevcut open-matchday liglerini listele")
    ap.add_argument("--json", action="store_true", help="Çıktıyı JSON olarak yazdır")
    args = ap.parse_args()

    if args.list_leagues:
        try:
            cat = fetch_open_matchday_catalog()
        except (OSError, ValueError):
            cat = {
                "season": "2627",
                "league_count": len(POPULAR_LEAGUES),
                "leagues": [{"code": k, "name": v} for k, v in POPULAR_LEAGUES.items()],
            }
        if args.json:
            print(json.dumps(cat, ensure_ascii=False, indent=2, allow_nan=False))
        else:
            print(f"Sezon: {cat['season']} · Toplam lig: {cat['league_count']}")
            for item in cat["leagues"]:
                extra = f" (sonuç: {item.get('results', '-')}, fikstür: {item.get('fixtures', '-')})" if "results" in item else ""
                print(f"- {item['code']}: {item['name']}{extra}")
        return 0

    if args.backtest:
        res = backtest_open_matchday_league(
            args.league,
            min_train_matches=args.min_train,
            refit_every=args.refit_every,
            season=args.season,
        )
        if args.json:
            print(json.dumps(res, ensure_ascii=False, indent=2, allow_nan=False))
        else:
            _print_backtest_markdown(res)
        return 0

    res = forecast_open_matchday_league(
        args.league,
        limit=args.limit,
        market_weight=args.market_weight,
        season=args.season,
    )
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2, allow_nan=False))
    else:
        _print_forecast_markdown(res)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
