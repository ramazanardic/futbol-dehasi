"""Source-weighted price diagnostics, causal log-pool and model-risk diagnostics."""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Sequence

import numpy as np

from quantfoot.markets.selection_policy import (KELLY_KATSAYI, MAX_EDGE, MIN_EDGE, MIN_ODDS, SECIM_TAVAN,
                                                disallowed_market, value_threshold)

EPS = 1e-9
SOURCE_WEIGHTS = {"pinnacle": 1.0, "betfair": 0.7, "smarkets": 0.55, "matchbook": 0.5, "polymarket": 0.4}
_EXCHANGES = frozenset(SOURCE_WEIGHTS) - {"pinnacle"}


def _provider(source: str) -> str | None:
    # Canonical provider, not the transport or arbitrary text containing its name.
    name = source.casefold().strip()
    return next((key for key in SOURCE_WEIGHTS if name == key or name.startswith(key + " ")), None)


@dataclass(frozen=True)
class SourceQuote:
    source: str
    odds: tuple[float, ...]
    age_hours: float = 0.0
    spread: float | None = None

    @property
    def overround(self) -> float:
        return sum(1 / o for o in self.odds) - 1

    @property
    def is_sharp_pinnacle(self) -> bool:
        return _provider(self.source) == "pinnacle"


@dataclass(frozen=True)
class ConsensusResult:
    probs: tuple[float, ...]
    usable_for_betting: bool
    reason: str
    sources_used: tuple[str, ...]
    effective_margin: float


def _inverse_odds(odds, iterations):
    arr = np.asarray(odds, dtype=float)
    if arr.ndim != 1 or arr.size < 2 or np.any(~np.isfinite(arr)) or np.any(arr <= 1) or iterations < 1:
        raise ValueError("Need finite decimal odds > 1 and a positive iteration count")
    return 1 / arr


def _bisect_devig(inv, lo, hi, evaluate, iterations):
    if float(inv.sum()) <= 1 + 1e-12:
        p = inv
    else:
        for _ in range(iterations):
            mid = (lo + hi) / 2
            if float(evaluate(mid).sum()) > 1:
                lo = mid
            else:
                hi = mid
        p = np.clip(evaluate((lo + hi) / 2), EPS, 1)
    return tuple(float(x) for x in p / p.sum())


def shin_devig(odds: Sequence[float], *, iterations: int = 48) -> tuple[float, ...]:
    """Shin de-vig using an algebraically stable root."""
    inv = _inverse_odds(odds, iterations)
    x = inv**2 / inv.sum()
    return _bisect_devig(inv, 0.0, 1.0 - EPS, lambda z: 2 * x / (np.sqrt(z*z + 4*(1-z)*x) + z), iterations)


def odds_ratio_devig(odds: Sequence[float], *, iterations: int = 48) -> tuple[float, ...]:
    """De-vig by applying a common odds-ratio multiplier in logit space."""
    inv = _inverse_odds(odds, iterations)
    # Each term is <= 1 / len(inv) at this (data-dependent) upper bound.
    hi = max(1.0, float((len(inv) - 1) * np.max(inv / (1 - inv))))
    return _bisect_devig(inv, 1.0, hi, lambda c: inv / (inv + c * (1 - inv)), iterations)


def liquidity_weighted_consensus(
    quotes: Sequence[SourceQuote],
    *,
    method: str = "shin",
    max_age_hours: float = 2.0,
    max_overround: float = 0.12,
    max_exchange_spread: float = 0.03,
    require_sharp_for_betting: bool = True,
) -> ConsensusResult:
    """Pool valid same-market quotes; the gate is diagnostic, not selection approval."""
    methods = {"shin": shin_devig, "odds_ratio": odds_ratio_devig}
    if not quotes or method not in methods:
        raise ValueError("Need quotes and a recognized de-vig method")
    if not all(not math.isnan(x) and x >= 0 for x in (max_age_hours, max_overround, max_exchange_spread)):
        raise ValueError("Price thresholds must be non-negative numbers")
    if len({len(q.odds) for q in quotes}) != 1 or len(quotes[0].odds) not in (2, 3):
        raise ValueError("Quotes must describe the same two- or three-way market")
    valid = {}
    for q in quotes:
        if not math.isfinite(q.age_hours) or q.age_hours < 0 or any(not math.isfinite(x) or x <= 1 for x in q.odds):
            continue
        margin = q.overround
        provider = _provider(q.source)
        if not -0.03 <= margin <= max_overround:
            continue
        if not q.is_sharp_pinnacle and q.spread is not None and not 0 <= q.spread <= max_exchange_spread:
            continue
        key = provider or q.source.casefold().strip()
        if key not in valid or q.age_hours < valid[key][0].age_hours:
            valid[key] = (q, provider, margin)
    if not valid:
        raise ValueError("No valid quotes passed the age/margin/spread filters")
    fresh = [v for v in valid.values() if v[0].age_hours <= max_age_hours]
    selected = fresh or list(valid.values())
    probs = np.asarray([methods[method](q.odds) for q, _, _ in selected])
    weights = [SOURCE_WEIGHTS.get(provider, 0.25) / (1 + 15 * max(0, margin))
               * math.exp(-min(q.age_hours, 100) / 4) for q, provider, margin in selected]
    pooled = np.average(np.log(np.clip(probs, EPS, 1)), axis=0, weights=weights)
    p = np.exp(pooled - pooled.max())
    verified_exchanges = [
        ix for ix, (q, provider, _) in enumerate(fresh) if provider in _EXCHANGES and q.spread is not None
    ]
    agrees = any(
        np.max(np.abs(probs[i] - probs[j])) <= 0.05
        for pos, i in enumerate(verified_exchanges) for j in verified_exchanges[pos+1:]
    )
    if not fresh:
        usable, reason = False, "eski_fiyat"
    elif any(provider == "pinnacle" for _, provider, _ in fresh):
        usable, reason = True, "keskin_taze"
    elif agrees:
        usable, reason = True, "coklu_borsa_konsensus"
    elif not require_sharp_for_betting:
        usable, reason = True, "taze_model_girdisi"
    else:
        usable, reason = False, "tek_borsa_fiyati"
    return ConsensusResult(tuple(float(x) for x in p / p.sum()), usable, reason,
                           tuple(q.source for q, _, _ in selected),
                           float(np.average([margin for _, _, margin in selected], weights=weights)))


def _logs(a, b):
    out = []
    for v in (a, b):
        arr = np.asarray(v, dtype=float)
        if arr.ndim != 1 or arr.size < 2 or np.any(~np.isfinite(arr)) or np.any(arr < 0) or not arr.max() > 0:
            raise ValueError("Expected a finite, non-negative probability vector with positive mass")
        arr = arr / arr.max()
        out.append(np.log(np.clip(arr / arr.sum(), EPS, 1)))
    if out[0].shape != out[1].shape:
        raise ValueError("Probability vectors must have identical length")
    return out


def log_pool_blend(p_closing: Sequence[float], p_pro: Sequence[float], w_pro: float) -> tuple[float, ...]:
    if not 0 <= w_pro <= 1:
        raise ValueError("w_pro must lie in [0, 1]")
    c, p = _logs(p_closing, p_pro)
    logits = (1 - w_pro) * c + w_pro * p
    out = np.exp(logits - logits.max())
    return tuple(float(x) for x in out / out.sum())


class WalkForwardLogPool:
    """Incremental fixed-grid log loss; call update only once a score is known."""

    def __init__(self, *, min_samples: int = 25, kappa: float = 150.0,
                 max_pro_weight: float = 0.35, grid_steps: int = 36) -> None:
        if min_samples < 1 or grid_steps < 2 or not math.isfinite(kappa) or kappa < 0 or not 0 <= max_pro_weight <= 1:
            raise ValueError("Invalid log-pool configuration")
        self._min_samples = min_samples
        self._kappa = kappa
        self._grid = np.linspace(0, max_pro_weight, grid_steps)
        self._loss = np.zeros(grid_steps)
        self._count = 0
        self._weight = 0.0

    @property
    def n_samples(self) -> int:
        return self._count

    @property
    def current_weight(self) -> float:
        return self._weight

    def predict(self, p_closing, p_pro) -> tuple[float, ...]:
        return log_pool_blend(p_closing, p_pro, self._weight)

    def update(self, p_closing, p_pro, outcome_idx: int) -> None:
        c, p = _logs(p_closing, p_pro)
        if not isinstance(outcome_idx, (int, np.integer)) or not 0 <= outcome_idx < len(c):
            raise ValueError("outcome_idx out of range")
        logits = c + self._grid[:, None] * (p - c)
        logits -= logits.max(axis=1, keepdims=True)
        self._loss += np.log(np.exp(logits).sum(axis=1)) - logits[:, outcome_idx]
        self._count += 1
        if self._count >= self._min_samples:
            winner = int(np.argmin(self._loss))
            if self._loss[0] - self._loss[winner] > self._count * 1e-6:
                self._weight = float(self._grid[winner] * self._count / (self._count + self._kappa))
            else:
                self._weight = 0.0


def quarter_kelly_stake(market: str, fair_prob: float, book_odds: float, *, fraction: float = KELLY_KATSAYI,
                       max_stake: float = SECIM_TAVAN, correlated_bets_same_slate: int = 0,
                       min_edge: float = MIN_EDGE, max_edge: float = MAX_EDGE) -> float:
    """Simulated stake fraction, not an order or an estimate of actual correlation.

    Defaults come from ``selection_policy`` (currently full Kelly, no cap)."""
    if disallowed_market(market):
        return 0.0
    if not all(math.isfinite(x) for x in (fair_prob, book_odds, fraction, min_edge)) or math.isnan(max_stake) \
            or math.isnan(max_edge):
        return 0.0
    if book_odds <= 1 or book_odds < MIN_ODDS or not 0 < fair_prob < 1 or not 0 <= fraction <= 1 or max_stake < 0:
        return 0.0
    edge = fair_prob * book_odds - 1
    if not value_threshold(market, minimum=min_edge) - 1e-12 <= edge < min(MAX_EDGE, max_edge):
        return 0.0
    penalty = 1 + 0.35 * max(0, correlated_bets_same_slate)
    return min(max_stake, fraction * edge / (book_odds - 1) / penalty)


def detect_steam_lag(sharp_open_prob: float, sharp_close_prob: float, book_odds: float,
                     *, min_steam_delta: float = 0.03) -> dict[str, float | bool]:
    if not all(math.isfinite(x) and 0 < x < 1 for x in (sharp_open_prob, sharp_close_prob)) or not math.isfinite(book_odds):
        return {"steam_delta": 0.0, "edge": 0.0, "steam_lag_signal": False}
    delta = sharp_close_prob - sharp_open_prob
    edge = sharp_close_prob * book_odds - 1
    return {"steam_delta": round(delta, 4), "edge": round(edge, 4),
            "steam_lag_signal": book_odds >= MIN_ODDS and delta >= min_steam_delta and MIN_EDGE <= edge < MAX_EDGE}


_LOW = ("egypt", "mısır", "misir", "south africa", "güney afrika", "guney afrika", "algeria", "cezayir",
        "uganda", "tunisia", "tunus", "morocco", "fas", "greece", "yunanistan", "argentina", "arjantin",
        "ligue 2", "serie b")
_HIGH = ("u21", "u23", "u20", "u19", "primavera", "development", "youth",
         "eredivisie", "austria", "avusturya", "switzerland", "isviçre", "bundesliga")


def dynamic_rho(total_lambda: float, league: str | None = None) -> float:
    """Bounded scenario heuristic, not an estimated or production-fitted rho."""
    if not math.isfinite(total_lambda) or total_lambda <= 0:
        return -0.11
    rho = -0.11 + 0.045 * (total_lambda - 2.60) / 0.80
    name = (league or "").casefold()
    rho += -0.02 if any(s in name for s in _LOW) else 0.02 if any(s in name for s in _HIGH) else 0
    return max(-0.18, min(-0.04, rho))


def adjust_lambdas_for_lineup(lambda_home: float, lambda_away: float, *, home_att_delta: float = 0.0,
                               home_def_delta: float = 0.0, away_att_delta: float = 0.0,
                               away_def_delta: float = 0.0, max_shift: float = 0.22) -> tuple[float, float]:
    if not all(math.isfinite(x) for x in (
        lambda_home, lambda_away, home_att_delta, home_def_delta, away_att_delta, away_def_delta, max_shift
    )) or min(lambda_home, lambda_away) <= 0:
        raise ValueError("Expected finite deltas and positive expected goals")
    cap = abs(max_shift)
    return (max(0.15, lambda_home * math.exp(max(-cap, min(cap, home_att_delta - away_def_delta)))),
            max(0.15, lambda_away * math.exp(max(-cap, min(cap, away_att_delta - home_def_delta)))))


def compute_clv(bet_odds: float, closing_fair_prob: float) -> float:
    if not math.isfinite(bet_odds) or bet_odds <= 1 or not 0 < closing_fair_prob < 1:
        raise ValueError("Need valid opening decimal odds and de-vigged closing probability")
    return bet_odds * closing_fair_prob - 1


def clv_gate(clv_values: Sequence[float], *, min_samples: int = 50, min_mean_clv: float = 0.01,
             min_z: float = 1.645) -> dict[str, float | int | bool | str]:
    """Exploratory gate, assuming independent observations; does not promote a model."""
    if min_samples < 2 or not math.isfinite(min_z) or not math.isfinite(min_mean_clv):
        raise ValueError("Invalid CLV thresholds")
    vals = [float(v) for v in clv_values if math.isfinite(v)]
    n = len(vals)
    mean = float(np.mean(vals)) if n else 0.0
    se = float(np.std(vals, ddof=1)) / math.sqrt(n) if n > 1 else 0.0
    z = mean / se if se > EPS else 0.0
    reason = ("veri_yok" if not n else "yetersiz_orneklem" if n < min_samples else
              "varyans_yok" if se <= EPS else "dusuk_clv" if mean < min_mean_clv else
              "anlamsiz_z" if z < min_z else "onayli")
    return {"passed": reason == "onayli", "n": n, "mean_clv": round(mean, 5),
            "z_score": round(z, 3), "reason": reason}
