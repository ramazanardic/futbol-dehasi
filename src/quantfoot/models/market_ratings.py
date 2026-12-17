"""Market-implied team ratings: a Dixon-Coles model fitted to the goal rates past sharp prices implied.

A settled match carries two kinds of evidence about team strength: the goals scored (very noisy) and the
expected goals the closing market priced in before kick-off (much less noisy). This model converts each
past match's margin-free 1X2 and Over/Under 2.5 prices into the pair of Poisson rates that reproduce them
(``implied_goal_rates``), blends those rates with the actual goals, and fits a fast-decaying, lightly
shrunk time-weighted Dixon-Coles on the result.

Only prices of matches that have already been played are used, so a forecast never sees its own price.

Measured on 22 European leagues (walk-forward against the Pinnacle closing price, validation seasons
2021/22-2022/23, 15,621 matches; see scripts/model_piyasa_karsilastirma.py): the goals-only Dixon-Coles
trails the closing price by 3.4% RPS, this model by 1.6%. The tuned defaults below come from that
validation sweep; the evaluation seasons were not used to choose them.
"""

from __future__ import annotations

from dataclasses import dataclass, field, replace
import datetime as dt
import math
from typing import TYPE_CHECKING, Any, Iterable, Sequence

from quantfoot.config import DEFAULT_CONFIG
from quantfoot.models.xg_dixon_coles import HybridXGDixonColes, MatchObservation

if TYPE_CHECKING:
    import numpy as np

# numpy is imported where it is used: the API bridge imports this module in environments without numpy,
# and only the price inversion needs it.
_CFG = DEFAULT_CONFIG.market_ratings
_MAX_GOALS = 10


def _poisson_rows(lam: "np.ndarray") -> "np.ndarray":
    import numpy as np

    goals = np.arange(_MAX_GOALS + 1)
    log_fact = np.cumsum(np.log(np.maximum(goals, 1)))
    lam = np.maximum(np.asarray(lam, dtype=float), 1e-9)[:, None]
    return np.exp(goals[None, :] * np.log(lam) - lam - log_fact[None, :])


def implied_goal_rates(
    p_home: Sequence[float] | np.ndarray,
    p_away: Sequence[float] | np.ndarray,
    p_over25: Sequence[float] | np.ndarray,
    *,
    iterations: int = 40,
) -> "tuple[np.ndarray, np.ndarray]":
    """Independent-Poisson goal rates (home, away) that reproduce fair P(home), P(away) and P(over 2.5).

    The total rate is solved from P(over 2.5); the supremacy from P(home) - P(away) at that total. Both are
    monotone one-dimensional problems, solved by vectorised bisection.
    """
    import numpy as np

    goals = np.arange(_MAX_GOALS + 1)
    home_wins = goals[:, None] > goals[None, :]
    away_wins = goals[:, None] < goals[None, :]
    ph = np.asarray(p_home, dtype=float)
    pa = np.asarray(p_away, dtype=float)
    po = np.clip(np.asarray(p_over25, dtype=float), 0.02, 0.98)
    if not (ph.shape == pa.shape == po.shape):
        raise ValueError("p_home, p_away and p_over25 must have the same shape")
    lo, hi = np.full(ph.shape, 0.2), np.full(ph.shape, 8.0)
    for _ in range(iterations):
        mid = 0.5 * (lo + hi)
        over = 1.0 - _poisson_rows(mid)[:, :3].sum(axis=1)
        below = over < po
        lo, hi = np.where(below, mid, lo), np.where(below, hi, mid)
    total = 0.5 * (lo + hi)
    target = np.clip(ph - pa, -0.99, 0.99)
    lo, hi = -0.98 * total, 0.98 * total
    for _ in range(iterations):
        mid = 0.5 * (lo + hi)
        grid = _poisson_rows(0.5 * (total + mid))[:, :, None] * _poisson_rows(0.5 * (total - mid))[:, None, :]
        diff = (grid * home_wins).sum(axis=(1, 2)) - (grid * away_wins).sum(axis=(1, 2))
        below = diff < target
        lo, hi = np.where(below, mid, lo), np.where(below, hi, mid)
    sup = 0.5 * (lo + hi)
    return 0.5 * (total + sup), 0.5 * (total - sup)


def _fair(odds: Sequence[float]) -> list[float] | None:
    try:
        vals = [float(o) for o in odds]
    except (TypeError, ValueError):
        return None
    if not vals or any(not math.isfinite(o) or o <= 1.0 for o in vals):
        return None
    from quantfoot.models.probability_fusion import devig_power

    return devig_power(vals)


def _p_over25(total: float) -> float:
    return 1.0 - sum(math.exp(-total) * total ** k / math.factorial(k) for k in range(3))


def implied_rates_from_odds(
    odds_1x2: Sequence[float] | None,
    odds_ou25: Sequence[float] | None,
    *,
    total_goals: float | None = None,
) -> tuple[float, float] | None:
    """Goal rates implied by decimal 1X2 and Over/Under 2.5 odds of one match.

    Without a usable Over/Under pair, ``total_goals`` (e.g. the league average) fixes the total and only the
    supremacy is read from the 1X2 price. Returns None when the 1X2 price is unusable or neither total is given.
    """
    p = _fair(odds_1x2) if odds_1x2 is not None else None
    if p is None or len(p) != 3:
        return None
    q = _fair(odds_ou25) if odds_ou25 is not None else None
    if q is not None and len(q) == 2:
        p_over = q[0]
    elif total_goals is not None and math.isfinite(total_goals) and total_goals > 0:
        p_over = _p_over25(float(total_goals))
    else:
        return None
    h, a = implied_goal_rates([p[0]], [p[2]], [p_over])
    return float(h[0]), float(a[0])


def attach_market_rates(
    observations: Sequence[MatchObservation],
    rates: Iterable[tuple[float, float] | None],
) -> list[MatchObservation]:
    """Return copies of ``observations`` carrying the market-implied goal rates (aligned by position)."""
    out = []
    for obs, rate in zip(observations, rates, strict=True):
        if rate is None or not all(math.isfinite(x) and x > 0 for x in rate):
            out.append(obs)
        else:
            out.append(replace(obs, market_home_rate=float(rate[0]), market_away_rate=float(rate[1])))
    return out


def market_coverage(observations: Sequence[MatchObservation]) -> float:
    if not observations:
        return 0.0
    return sum(m.market_home_rate is not None and m.market_away_rate is not None for m in observations) / len(observations)


@dataclass
class MarketRatingsModel:
    """Dixon-Coles fitted to ``market_weight * implied rate + (1 - market_weight) * goals``."""

    xi: float = _CFG.xi
    prior_strength: float = _CFG.prior_strength
    market_weight: float = _CFG.market_weight
    rho: float = DEFAULT_CONFIG.dixon_coles.rho
    dc: HybridXGDixonColes = field(default_factory=HybridXGDixonColes)
    coverage: float = 0.0

    def fit(self, matches: Sequence[MatchObservation], *, as_of: dt.date | None = None) -> "MarketRatingsModel":
        w = max(0.0, min(1.0, float(self.market_weight)))
        rows = []
        for m in matches:
            if m.market_home_rate is not None and m.market_away_rate is not None:
                eh = w * m.market_home_rate + (1.0 - w) * float(m.home_goals)
                ea = w * m.market_away_rate + (1.0 - w) * float(m.away_goals)
                rows.append(replace(m, home_xg=eh, away_xg=ea))
            else:
                rows.append(replace(m, home_xg=None, away_xg=None))
        # Denetim O14: kapsama da modelin gördüğü dönemden (as_of dahil öncesi) hesaplanır.
        self.coverage = market_coverage([m for m in matches if as_of is None or m.date <= as_of])
        self.dc = HybridXGDixonColes(xi=self.xi, xg_weight=1.0, prior_strength=self.prior_strength,
                                     rho=self.rho).fit(rows, as_of=as_of)
        return self

    def predict_match(self, home: str, away: str, *, neutral: bool = False, **kwargs: Any) -> dict[str, Any]:
        return self.dc.predict(home, away, neutral=neutral, **kwargs)

    def expected_goals(self, home: str, away: str, *, neutral: bool = False) -> tuple[float, float]:
        return self.dc.expected_goals(home, away, neutral=neutral)
