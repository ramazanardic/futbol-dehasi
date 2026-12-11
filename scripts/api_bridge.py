"""Safe JSON stdin/stdout bridge for Express server.js -> QuantFoot Pro Python engine."""

from __future__ import annotations

import json
import math
from pathlib import Path
import sys
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.config import DEFAULT_CONFIG  # noqa: E402
from quantfoot.data.live_fixtures import fetch_live_fixtures  # noqa: E402
from quantfoot.data.open_matchday import (  # noqa: E402
    POPULAR_LEAGUES,
    backtest_open_matchday_league,
    fetch_open_matchday_catalog,
    forecast_open_matchday_league,
)
from quantfoot.evaluation.daily_clv_loop import DailyCalibrationLoop  # noqa: E402
from quantfoot.predictor import MatchForecastInput, predict_match  # noqa: E402


def _opt_float(val: Any, lo: float, hi: float) -> float | None:
    if val is None or val == "" or isinstance(val, bool):
        return None
    n = float(val)
    if not math.isfinite(n):
        raise ValueError(f"Value must be finite (got {val!r})")
    if n < lo or n > hi:
        raise ValueError(f"Value {n} out of range [{lo}, {hi}]")
    return n


def handle_predict(payload: dict[str, Any]) -> dict[str, Any]:
    home = str(payload.get("home") or "").strip()[:80]
    away = str(payload.get("away") or "").strip()[:80]
    if not home or not away:
        raise ValueError("home and away team names are required")

    home_xg = _opt_float(payload.get("home_xg"), 0.05, 8.0)
    away_xg = _opt_float(payload.get("away_xg"), 0.05, 8.0)
    if home_xg is None or away_xg is None:
        raise ValueError("home_xg and away_xg are required in [0.05, 8.0]")

    h_pct = _opt_float(payload.get("home_lineup_pct"), -30.0, 30.0) or 0.0
    a_pct = _opt_float(payload.get("away_lineup_pct"), -30.0, 30.0) or 0.0
    adj_h = max(0.05, min(8.0, home_xg * (1.0 + h_pct / 100.0)))
    adj_a = max(0.05, min(8.0, away_xg * (1.0 + a_pct / 100.0)))

    home_elo = _opt_float(payload.get("home_elo"), 900.0, 2600.0)
    away_elo = _opt_float(payload.get("away_elo"), 900.0, 2600.0)
    market_weight = _opt_float(payload.get("market_weight"), 0.0, DEFAULT_CONFIG.fusion.max_market_weight)
    if market_weight is None:
        market_weight = DEFAULT_CONFIG.fusion.market_weight

    sharp_raw = payload.get("sharp_1x2_odds")
    sharp_tuple: tuple[float, float, float] | None = None
    if isinstance(sharp_raw, list) and len(sharp_raw) == 3:
        vals: list[float] = []
        for x in sharp_raw:
            if isinstance(x, bool):
                raise ValueError("sharp_1x2_odds must contain finite numeric odds > 1.01")
            v = float(x)
            if not math.isfinite(v):
                raise ValueError("sharp_1x2_odds must contain finite numeric odds")
            vals.append(v)
        if all(1.01 < v < 100.0 for v in vals):
            sharp_tuple = (vals[0], vals[1], vals[2])

    rho_val = _opt_float(payload.get("rho"), -0.25, 0.20)
    l3_val = _opt_float(payload.get("bivariate_lambda3"), 0.0, 0.40)

    inp = MatchForecastInput(
        home=home,
        away=away,
        league=str(payload.get("league") or "")[:80],
        home_xg=adj_h,
        away_xg=adj_a,
        rho=MatchForecastInput.rho if rho_val is None else rho_val,
        bivariate_lambda3=0.10 if l3_val is None else l3_val,
        neutral=bool(payload.get("neutral", False)),
        home_elo=home_elo,
        away_elo=away_elo,
        sharp_1x2_odds=sharp_tuple,
        market_weight=market_weight,
        home_rest_days=_opt_float(payload.get("home_rest_days"), 1.0, 21.0),
        away_rest_days=_opt_float(payload.get("away_rest_days"), 1.0, 21.0),
        home_european_midweek=bool(payload.get("home_european_midweek", False)),
        away_european_midweek=bool(payload.get("away_european_midweek", False)),
    )
    return predict_match(inp)


def main() -> int:
    if len(sys.argv) < 2:
        print(json.dumps({"error": "missing command"}))
        return 2
    cmd = sys.argv[1]
    try:
        if cmd == "predict":
            raw = sys.stdin.read()
            payload = json.loads(raw) if raw.strip() else {}
            res = handle_predict(payload)
            print(json.dumps(res, ensure_ascii=False, allow_nan=False))
            return 0
        if cmd == "live-fixtures":
            date_iso = sys.argv[2] if len(sys.argv) > 2 and sys.argv[2] else None
            res = fetch_live_fixtures(date_iso=date_iso)
            print(json.dumps(res, ensure_ascii=False, allow_nan=False))
            return 0
        if cmd == "open-matchday-leagues":
            try:
                res = fetch_open_matchday_catalog()
            except Exception:
                res = {
                    "season": "2627",
                    "league_count": len(POPULAR_LEAGUES),
                    "leagues": [{"code": k, "name": v} for k, v in POPULAR_LEAGUES.items()],
                }
            print(json.dumps(res, ensure_ascii=False, allow_nan=False))
            return 0
        if cmd == "open-matchday-forecast":
            league_code = sys.argv[2] if len(sys.argv) > 2 else "TUR_1_super-lig"
            raw_limit = int(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3].isdigit() else 12
            limit = max(1, min(30, raw_limit))
            res = forecast_open_matchday_league(league_code, limit=limit)
            print(json.dumps(res, ensure_ascii=False, allow_nan=False))
            return 0
        if cmd == "open-matchday-backtest":
            league_code = sys.argv[2] if len(sys.argv) > 2 else "TUR_1_super-lig"
            res = backtest_open_matchday_league(league_code)
            print(json.dumps(res, ensure_ascii=False, allow_nan=False))
            return 0
        if cmd == "calibration-loop":
            res = DailyCalibrationLoop().summary()
            print(json.dumps(res, ensure_ascii=False, allow_nan=False))
            return 0
        print(json.dumps({"error": f"unknown command: {cmd}"}))
        return 2
    except Exception as exc:
        print(json.dumps({"error": str(exc)}, ensure_ascii=False))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
