"""Kapanış Motoru: closing-anchored market engine with calibrated derived markets and honest pick selection.

Why this design (reports/research/kapanis_motoru.md):

* The latest Pinnacle price is the best free probability for 1X2 and 2.5 goals. On 2023+ matches no model,
  rating or soft-book signal we tried lowered log-loss below Pinnacle's pre-closing price out of sample, and
  only the closing price beats it. So 1X2 and over/under 2.5 are taken from the freshest sharp price as is.
* Markets the sharp price does not quote (other goal lines, both teams to score, team goals, result + goals
  combinations) come from one score grid raked to that price, so every market is priced from the same joint
  distribution. A grid fitted to 1X2 and 2.5 goals prices "both teams score" about 1.5 points too low on
  every season since 2019 (the first with Pinnacle goal prices); a two-parameter logistic correction learned
  on past seasons removes most of it, and the grid is raked to the corrected value so combinations stay consistent.
* Picks: a pick is only recommended when its expected value passes the common threshold (the offered price must
  beat the sharp fair price by the market's margin, ``selection_policy.value_threshold``). Among those the most
  probable one is the match's recommendation (``oneri``); without one the match is a pass. The most probable
  priced market (``en_olasi``) is reported for information only: at a high-margin book it is almost always negative
  expected value, so it is never a recommendation. Nothing is a guarantee.
"""

from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Mapping, Sequence

import numpy as np

from quantfoot.markets.selection_policy import MAX_EDGE, MIN_EDGE, value_threshold

GRID_GOALS = 11
DEFAULT_RHO = -0.06
# logit(KG_cal) = slope * logit(KG_grid) + intercept, fitted on Pinnacle bet-time 1X2 + 2.5 goals prices for
# 2019-2025 (scripts/kapanis_motoru_backtest.py --fit). Walk-forward the same form lowers BTTS log-loss on
# 2023+ seasons (see the report).
BTTS_CALIBRATION = (0.889, 0.045)
# Without an over/under 2.5 price the total is read from the 1X2 price: the lower the draw price, the fewer goals
# the market expects, and a lopsided match has more goals. logit(P(over 2.5)) = a + b * logit(P(draw)) +
# c * |log(P(home) / P(away))|, fitted on Pinnacle closing prices 2019-2025 (scripts/skor_tahmin_olcum.py --fit).
# Fitted on 2019-2022 and tested on 2023+ (18 thousand matches) it lowers the exact-score log-loss from 2.898
# (a fixed 2.65 goals) to 2.876; the real 2.5 price reaches 2.869 (reports/research/skor_tahmini.md).
IMPLIED_OVER25 = (-1.754, -2.0102, -0.4758)
# Even after the power method a near margin-free 1X2 price overrates long shots and underrates the draw (favourite-
# longshot bias): on 2019-2025 Pinnacle prices the outcomes priced below 10% came in 6.1% of the time against 7.1%
# priced, and the draw is about half a point low. q_k ∝ p_k^gamma · exp(draw_shift · [k = draw]), fitted on Pinnacle
# bet-time 1X2 prices 2019-2025 (44,377 matches). Fitted season by season on earlier seasons only it lowers MS
# log-loss on every test season since 2023 and on Betfair Exchange closing prices it was never fitted on
# (reports/research/ms_uc_kalibrasyon.md).
MS_CALIBRATION = (1.0394, 0.0413)


_H = np.arange(GRID_GOALS)[:, None]
_A = np.arange(GRID_GOALS)[None, :]
_HOME = _H > _A
_DRAW = _H == _A
_AWAY = _H < _A
_OVER25 = (_H + _A) >= 3
_BTTS = (_H > 0) & (_A > 0)
_LOG_FACT = np.array([math.lgamma(k + 1) for k in range(GRID_GOALS)])


def devig_power_batch(odds: np.ndarray) -> np.ndarray:
    """Power-method fair probabilities for rows of decimal odds; rows with a missing or invalid price are NaN."""
    arr = np.atleast_2d(np.asarray(odds, dtype=float))
    out = np.full(arr.shape, np.nan)
    ok = np.isfinite(arr).all(axis=1) & (arr > 1.0).all(axis=1)
    if not ok.any():
        return out
    inv = 1.0 / arr[ok]
    lo = np.full(len(inv), 0.2)
    hi = np.full(len(inv), 5.0)
    for _ in range(70):
        k = 0.5 * (lo + hi)
        total = (inv ** k[:, None]).sum(axis=1)
        hi = np.where(total < 1.0, k, hi)
        lo = np.where(total < 1.0, lo, k)
    p = inv ** (0.5 * (lo + hi))[:, None]
    out[ok] = p / p.sum(axis=1, keepdims=True)
    return out


def _poisson(rate: np.ndarray) -> np.ndarray:
    k = np.arange(GRID_GOALS)
    return np.exp(-rate[:, None] + k * np.log(np.maximum(rate[:, None], 1e-12)) - _LOG_FACT)


def _grid(lh: np.ndarray, la: np.ndarray, rho: float) -> np.ndarray:
    m = _poisson(lh)[:, :, None] * _poisson(la)[:, None, :]
    if rho:
        m[:, 0, 0] *= 1.0 - lh * la * rho
        m[:, 0, 1] *= 1.0 + lh * rho
        m[:, 1, 0] *= 1.0 + la * rho
        m[:, 1, 1] *= 1.0 - rho
    m = np.maximum(m, 0.0)
    return m / m.sum(axis=(1, 2), keepdims=True)


def _mass(m: np.ndarray, mask: np.ndarray) -> np.ndarray:
    return (m * mask).sum(axis=(1, 2))


def _rake(m: np.ndarray, p1x2: np.ndarray, margins: Sequence[tuple[np.ndarray, np.ndarray]], iterations: int) -> np.ndarray:
    """Iterative proportional fitting: the smallest (KL) change that matches the 1X2 and each (cell mask, target)
    margin; a NaN target leaves that margin free for that row."""
    fitted = [(mask, tgt, np.isfinite(tgt)) for mask, tgt in margins]
    for _ in range(iterations):
        f = p1x2 / np.stack([_mass(m, _HOME), _mass(m, _DRAW), _mass(m, _AWAY)], axis=1)
        m = m * (_HOME * f[:, 0, None, None] + _DRAW * f[:, 1, None, None] + _AWAY * f[:, 2, None, None])
        for mask, target, has in fitted:
            if not has.any():
                continue
            cur = _mass(m, mask)
            tgt = np.where(has, target, cur)
            up = np.where(cur > 0, tgt / np.maximum(cur, 1e-15), 1.0)
            down = np.where(cur < 1, (1.0 - tgt) / np.maximum(1.0 - cur, 1e-15), 1.0)
            m = m * (mask * up[:, None, None] + (~mask) * down[:, None, None])
    return m / m.sum(axis=(1, 2), keepdims=True)


def raise_btts(m: np.ndarray, p1x2: np.ndarray, p_over25: np.ndarray, p_btts: np.ndarray) -> np.ndarray:
    """Move the grid onto a target BTTS while 1X2 and the 1.5, 2.5, 3.5 and 4.5 goal lines stay where they are,
    so only how goals split between the teams changes (e.g. 2-0 towards 1-1)."""
    total = _H + _A
    holds = [(total >= k, _mass(m, total >= k)) for k in (2, 4, 5)]
    # Without an over 2.5 price the line is still held where the grid already has it; a NaN target would
    # leave it free and the BTTS move would shift it.
    over = np.asarray(p_over25, dtype=float).reshape(len(m))
    over = np.where(np.isfinite(over), over, _mass(m, _OVER25))
    return _rake(m, p1x2, [(_OVER25, over), (_BTTS, p_btts), *holds], 80)


def calibrate_btts(p_grid: np.ndarray, calibration: tuple[float, float] = BTTS_CALIBRATION) -> np.ndarray:
    p = np.clip(np.asarray(p_grid, dtype=float), 1e-6, 1.0 - 1e-6)
    z = calibration[0] * np.log(p / (1.0 - p)) + calibration[1]
    return 1.0 / (1.0 + np.exp(-z))


def calibrate_1x2(p1x2: np.ndarray, calibration: tuple[float, float] | None = MS_CALIBRATION) -> np.ndarray:
    """Fair 1X2 probabilities (rows) with the long-shot / draw correction ``MS_CALIBRATION``; ``None`` returns them
    unchanged. Rows still sum to 1 and keep their order (a favourite stays the favourite)."""
    p = np.atleast_2d(np.asarray(p1x2, dtype=float))
    if calibration is None:
        return p
    gamma, draw_shift = calibration
    z = gamma * np.log(np.clip(p, 1e-12, 1.0))
    z[:, 1] += draw_shift
    z -= z.max(axis=1, keepdims=True)
    q = np.exp(z)
    return q / q.sum(axis=1, keepdims=True)


def fit_1x2_calibration(p1x2: np.ndarray, outcome: np.ndarray) -> tuple[float, float]:
    """Maximum-likelihood ``(gamma, draw_shift)`` for ``calibrate_1x2`` from fair 1X2 rows and results
    (0 home, 1 draw, 2 away). This is how ``MS_CALIBRATION`` was fitted."""
    from scipy.optimize import minimize

    p = np.atleast_2d(np.asarray(p1x2, dtype=float))
    y = np.asarray(outcome, dtype=int)
    ok = np.isfinite(p).all(axis=1) & (y >= 0) & (y <= 2)
    p, y = p[ok], y[ok]
    rows = np.arange(len(y))

    def loss(w: np.ndarray) -> float:
        return float(-np.log(calibrate_1x2(p, (float(w[0]), float(w[1])))[rows, y]).mean())

    w = minimize(loss, np.array([1.0, 0.0]), method="L-BFGS-B", bounds=[(0.7, 1.4), (-0.5, 0.5)]).x
    return float(w[0]), float(w[1])


def score_grid_from_market(
    p1x2: np.ndarray,
    p_over25: np.ndarray | None = None,
    *,
    rho: float = DEFAULT_RHO,
    btts_calibration: tuple[float, float] | None = BTTS_CALIBRATION,
    ms_calibration: tuple[float, float] | None = MS_CALIBRATION,
    outer_iterations: int = 8,
    implied_total: bool = True,
) -> np.ndarray:
    """Score grids (n, 11, 11) whose 1X2 and over 2.5 equal the given fair prices exactly (the 1X2 after
    ``calibrate_1x2`` with ``ms_calibration``; ``None`` keeps the price as given).

    Goal rates are solved so the home/away ratio matches the price's home/away ratio and the total matches the
    over 2.5 price. Without one the over 2.5 probability comes from the 1X2 price (``implied_over25``), or with
    ``implied_total=False`` the total is a fixed 2.65 goals. The grid is then raked onto the price and, when a
    calibration is given, onto the calibrated both-teams-to-score probability.
    """
    raw = np.atleast_2d(np.asarray(p1x2, dtype=float))
    p = raw
    n = len(p)
    over = np.full(n, np.nan) if p_over25 is None else np.asarray(p_over25, dtype=float).reshape(n)
    if implied_total:
        over = np.where(np.isfinite(over), over, implied_over25(raw))
    has_over = np.isfinite(over)
    target_sup = np.log(p[:, 0] / p[:, 2])
    total = np.full(n, 2.65)
    ratio = np.zeros(n)
    for _ in range(outer_iterations):
        lo, hi = np.full(n, -5.0), np.full(n, 5.0)
        for _ in range(28):
            mid = 0.5 * (lo + hi)
            lh = total / (1.0 + np.exp(-mid))
            g = _grid(lh, total - lh, rho)
            sup = np.log(_mass(g, _HOME) / _mass(g, _AWAY))
            hi = np.where(sup > target_sup, mid, hi)
            lo = np.where(sup > target_sup, lo, mid)
        ratio = 0.5 * (lo + hi)
        if not has_over.any():
            break
        lo, hi = np.full(n, 0.3), np.full(n, 8.0)
        for _ in range(28):
            mid = 0.5 * (lo + hi)
            lh = mid / (1.0 + np.exp(-ratio))
            o = _mass(_grid(lh, mid - lh, rho), _OVER25)
            hi = np.where(o > over, mid, hi)
            lo = np.where(o > over, lo, mid)
        total = np.where(has_over, 0.5 * (lo + hi), total)
    lh = total / (1.0 + np.exp(-ratio))
    m = _rake(_grid(lh, total - lh, rho), p, [(_OVER25, over)], 40)
    if btts_calibration is not None:
        m = raise_btts(m, p, over, calibrate_btts(_mass(m, _BTTS), btts_calibration))
    if ms_calibration is not None:
        # En son: gol dağılımları ve KG olduğu gibi kalır, yalnız 1X2 düzeltilmiş fiyata taşınır.
        m = shift_1x2_holding_goals(m, calibrate_1x2(raw, ms_calibration))
    return m


def shift_1x2_holding_goals(m: np.ndarray, p1x2: np.ndarray, iterations: int = 200, *,
                            hold_over: bool = False) -> np.ndarray:
    """Move a grid's 1X2 onto ``p1x2`` with the smallest (KL) change that keeps the home-goal, away-goal and
    total-goal distributions and the both-teams-to-score probability. Rakes the result regions in turn with the
    two team marginals, the both-teams-to-score split and the total-goal diagonals.

    Raking the whole grid onto a corrected 1X2 instead (re-solving the goal rates) also moves team totals: a
    smaller away-win probability then means fewer away goals, which the archive does not show (away 1.5 over
    and both-teams-to-score got worse)."""
    m = np.array(m, dtype=float, copy=True)
    q = np.atleast_2d(np.asarray(p1x2, dtype=float))
    rows, cols = m.sum(axis=2), m.sum(axis=1)
    tot = _H + _A
    diag = [tot == k for k in range(int(tot.max()) + 1)]
    td = np.stack([_mass(m, d) for d in diag], axis=1)
    halves = (_BTTS, ~_BTTS)
    tb = np.stack([_mass(m, b) for b in halves], axis=1)
    if hold_over:
        # 1X2 × 2,5 Üst kesişimleri yerinde; düzeltme yalnız 2,5 Alt maçlara gider.
        over_parts = [_mass(m, r & _OVER25) for r in (_HOME, _DRAW, _AWAY)]
        under_tot = _mass(m, ~_OVER25)
        tu = np.stack([np.maximum(q[:, k] - over_parts[k], 1e-9) for k in range(3)], axis=1)
        tu = tu / tu.sum(axis=1, keepdims=True) * under_tot[:, None]
        regions = tuple(r & ~_OVER25 for r in (_HOME, _DRAW, _AWAY)) + tuple(r & _OVER25 for r in (_HOME, _DRAW, _AWAY))
        q = np.concatenate([tu, np.stack(over_parts, axis=1)], axis=1)
    else:
        regions = (_HOME, _DRAW, _AWAY)
    for _ in range(iterations):
        for k, mask in enumerate(regions):
            m = np.where(mask, m * (q[:, k] / np.maximum(_mass(m, mask), 1e-300))[:, None, None], m)
        m *= (rows / np.maximum(m.sum(axis=2), 1e-300))[:, :, None]
        m *= (cols / np.maximum(m.sum(axis=1), 1e-300))[:, None, :]
        for k, b in enumerate(halves):
            m = np.where(b, m * (tb[:, k] / np.maximum(_mass(m, b), 1e-300))[:, None, None], m)
        for k, d in enumerate(diag):
            m = np.where(d, m * (td[:, k] / np.maximum(_mass(m, d), 1e-300))[:, None, None], m)
    return m


def implied_over25(p1x2: np.ndarray, coefficients: Sequence[float] = IMPLIED_OVER25) -> np.ndarray:
    """Over 2.5 probability read from fair 1X2 probabilities (rows) when no goal price is known."""
    p = np.clip(np.atleast_2d(np.asarray(p1x2, dtype=float)), 1e-6, 1.0)
    a, b, c = coefficients
    draw = np.clip(p[:, 1], 1e-6, 1.0 - 1e-6)
    z = a + b * np.log(draw / (1.0 - draw)) + c * np.abs(np.log(p[:, 0] / p[:, 2]))
    return np.clip(1.0 / (1.0 + np.exp(-z)), 0.05, 0.95)


def market_probabilities(grids: np.ndarray) -> dict[str, np.ndarray]:
    """Every full-time market the selection uses, from score grids (double chance and odd/even included)."""
    m = np.asarray(grids, dtype=float)
    if m.ndim == 2:
        m = m[None]
    total = _H + _A
    out: dict[str, np.ndarray] = {"MS 1": _mass(m, _HOME), "MS X": _mass(m, _DRAW), "MS 2": _mass(m, _AWAY)}
    for line in (1.5, 2.5, 3.5, 4.5):
        under = _mass(m, total < line)
        out[f"{line} Alt"] = under
        out[f"{line} Üst"] = 1.0 - under
    out["ÇŞ 1X"] = out["MS 1"] + out["MS X"]
    out["ÇŞ 12"] = out["MS 1"] + out["MS 2"]
    out["ÇŞ X2"] = out["MS X"] + out["MS 2"]
    out["Çift"] = _mass(m, total % 2 == 0)
    out["Tek"] = 1.0 - out["Çift"]
    out["KG Var"] = _mass(m, _BTTS)
    out["KG Yok"] = 1.0 - out["KG Var"]
    out["Ev 1.5 Üst"] = _mass(m, _H >= 2)
    out["Dep 1.5 Üst"] = _mass(m, _A >= 2)
    for side, mask in (("1", _HOME), ("X", _DRAW), ("2", _AWAY)):
        out[f"MS {side} + 1.5 Üst"] = _mass(m, mask & (total > 1.5))
        for line in (2.5, 3.5, 4.5):
            out[f"MS {side} + {line} Üst"] = _mass(m, mask & (total > line))
            out[f"MS {side} + {line} Alt"] = _mass(m, mask & (total < line))
    for line in (2.5, 3.5):
        out[f"{line} Üst + KG Var"] = _mass(m, (total > line) & _BTTS)
        out[f"{line} Üst + KG Yok"] = _mass(m, (total > line) & ~_BTTS)
        out[f"{line} Alt + KG Var"] = _mass(m, (total < line) & _BTTS)
        out[f"{line} Alt + KG Yok"] = _mass(m, (total < line) & ~_BTTS)
    return out


def predict_from_odds(
    sharp_1x2_odds: Sequence[float],
    sharp_ou25_odds: Sequence[float] | None = None,
) -> dict[str, float]:
    """Fair probabilities for one match from its sharp (Pinnacle) 1X2 and, if known, over/under 2.5 prices."""
    from quantfoot.markets.selection_policy import valid_market_odds

    if not valid_market_odds(sharp_1x2_odds, 3):
        raise ValueError("1X2 price has invalid odds or margin")
    if sharp_ou25_odds is not None and not valid_market_odds(sharp_ou25_odds, 2):
        raise ValueError("2.5 price has invalid odds or margin")
    p = devig_power_batch(np.array([sharp_1x2_odds], dtype=float))
    if not np.isfinite(p).all():
        raise ValueError("A valid 1X2 price (three decimal odds above 1) is required.")
    over = np.array([np.nan])
    if sharp_ou25_odds is not None:
        over = devig_power_batch(np.array([sharp_ou25_odds], dtype=float))[:, 0]
    grid = score_grid_from_market(p, over)
    return {k: float(v[0]) for k, v in market_probabilities(grid).items()}


@dataclass(frozen=True)
class Pick:
    market: str
    probability: float
    odds: float
    edge: float  # p * odds - 1
    kelly_fraction: float  # çeyrek Kelly, seçim tavanı %2 (strategy/bahis_miktari.ham_pay); avantaj yoksa 0


def _pick(market: str, p: float, odds: float) -> Pick:
    from quantfoot.strategy.bahis_miktari import ham_pay

    edge = p * odds - 1.0
    return Pick(market, round(p, 4), odds, round(edge, 4), round(ham_pay(p, odds), 4))


def select_picks(
    probabilities: Mapping[str, float],
    offered_odds: Mapping[str, float],
    *,
    min_odds: float = 1.0,
    min_edge: float = MIN_EDGE,
    max_edge: float = MAX_EDGE,
) -> dict[str, object]:
    """Expected-value-filtered picks among markets with a real offered price.

    There is no fixed minimum price: the expected-value filter decides. ``min_odds`` is an optional caller filter.

    * ``degerli``: every market whose expected value ``p * odds - 1`` reaches the market's threshold
      (``value_threshold``) and stays below ``max_edge``, best expected value first.
    * ``oneri``: the most probable of ``degerli``; ``None`` means pass.
    * ``en_olasi``: the most probable market regardless of expected value. Information only, never a
      recommendation (it replaces the old "safest" pick, which chose by probability and ignored expected value).

    ``offered_odds`` must hold real bookmaker prices (e.g. Nesine); a market without one is never picked and the
    model's fair price is never used in its place. Every market, double chance and odd/even included, passes the
    same expected-value filter.
    """
    max_edge = min(MAX_EDGE, max_edge)
    candidates: list[tuple[str, float, float]] = []
    for market, odds in offered_odds.items():
        if market not in probabilities:
            continue
        try:
            o, p = float(odds), float(probabilities[market])
        except (TypeError, ValueError, OverflowError):
            continue
        if not (math.isfinite(o) and o > 1.0 and o >= min_odds and math.isfinite(p) and 0 <= p <= 1):
            continue
        candidates.append((market, p, o))
    # Pick fields are rounded for display. Decisions must use the unrounded inputs.
    likeliest = max(candidates, key=lambda c: c[1], default=None)
    # Compare p * odds to the gross-return threshold, avoiding cancellation at the exact edge boundary.
    raw_value = [c for c in candidates if passes_ev_filter(c[0], c[1], c[2], min_edge=min_edge, max_edge=max_edge)]
    best_value = max(raw_value, key=lambda c: (c[1], c[1] * c[2]), default=None)
    value = [_pick(*c) for c in sorted(raw_value, key=lambda c: c[1] * c[2], reverse=True)]
    return {
        "oneri": _pick(*best_value) if best_value is not None else None,
        "degerli": value,
        "en_olasi": _pick(*likeliest) if likeliest is not None else None,
        "not": ("Yalnız beklenen değeri eşiği geçen seçim önerilir; geçen yoksa Pas. En olası seçenek bilgi içindir, "
                "öneri değildir. Olasılıklar garanti değildir."),
    }


def passes_ev_filter(
    market: str, probability: float, odds: float, *, min_edge: float = MIN_EDGE, max_edge: float = MAX_EDGE,
) -> bool:
    """The common expected-value gate: ``p * odds - 1`` must reach the market's threshold and stay below ``max_edge``.

    An edge of ``max_edge`` or more is treated as a mismatch, never as value.
    """
    try:
        p, o = float(probability), float(odds)
    except (TypeError, ValueError, OverflowError):
        return False
    if not (math.isfinite(p) and math.isfinite(o) and 0 <= p <= 1 and o > 1.0):
        return False
    gross = p * o
    return 1.0 + value_threshold(market, minimum=min_edge) <= gross < 1.0 + min(MAX_EDGE, max_edge)
