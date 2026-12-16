"""Multinomial Skor Kalibrasyonu & Akıllı Çoklu-Skor Örtme (Score Dutching).

1. `score_calibration.json`: 6 makro rejim x skor sınıfı için tarihsel (2018-2023)
   Empirical Bayes düzeltme çarpanları. Ham dağılımı tarihsel gerçekleşmeye yaklaştırır.
2. `optimize_score_dutching`: Canlı Nesine MTID 777 skor oranlarıyla aynı maçta en yüksek
   EV veya kapsama olasılığını veren 2 ya da 3 skorluk küme için optimal tutar dağılımı hesaplar.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from functools import lru_cache
import itertools
import json
import math
from pathlib import Path
from typing import Any

from quantfoot.paths import REPO_ROOT

CALIBRATION_PATH = REPO_ROOT / "data" / "calibration" / "score_calibration.json"


def classify_score_regime(
    p1: float,
    px: float,
    p2: float,
    p_over25: float | None = None,
) -> str:
    """Maçı 6 makro skor rejiminden birine ayır."""
    is_open = (p_over25 is not None and p_over25 >= 0.51)
    if p1 - p2 >= 0.14 and p1 >= 0.44:
        return "strong_home_open" if is_open else "strong_home_low"
    if p2 - p1 >= 0.12 and p2 >= 0.42:
        return "strong_away_open" if is_open else "strong_away_low"
    return "balanced_open" if is_open else "balanced_low"


@lru_cache(maxsize=1)
def load_score_calibration(path: Path | None = None) -> dict[str, Any]:
    p = path or CALIBRATION_PATH
    if not p.exists():
        return {}
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, json.JSONDecodeError):
        return {}


def calibrate_score_distribution(
    ft_dist: Mapping[str, float] | None,
    f1x2: Sequence[float] | None = None,
    p_over25: float | None = None,
    table: Mapping[str, Any] | None = None,
) -> dict[str, float]:
    """Ham skor dağılımını rejim bazlı Empirical Bayes çarpanlarıyla kalibre et."""
    if not ft_dist:
        return {}
    def finite(value, fallback):
        try:
            result = float(value)
        except (ValueError, TypeError, OverflowError):
            return fallback
        return result if math.isfinite(result) else fallback

    cal = table if table is not None else load_score_calibration()
    triplet = [0.34, 0.32, 0.34]
    if f1x2 is not None and len(f1x2) == 3:
        triplet = [finite(p, fallback) for p, fallback in zip(f1x2, triplet)]
        if any(p < 0 or p > 1 for p in triplet) or sum(triplet) <= 0:
            triplet = [0.34, 0.32, 0.34]
    triplet = [p / sum(triplet) for p in triplet]
    regime = classify_score_regime(*triplet, finite(p_over25, None))
    mult_map = ((cal.get("regimes") or {}).get(regime) or {}).get("multipliers") or {}

    valid: dict[str, float] = {}
    for sc, p in ft_dist.items():
        norm_sc = str(sc).replace(":", "-").strip()
        value = finite(p, None)
        if value is None or not 0 <= value <= 1:
            continue
        if norm_sc in valid and not math.isclose(valid[norm_sc], value, abs_tol=1e-12, rel_tol=0):
            return {}  # conflicting aliases do not describe one unambiguous outcome
        valid[norm_sc] = value
    out = {}
    for key, probability in valid.items():
        multiplier = finite(mult_map.get(key), 1.0)
        out[key] = probability * (multiplier if multiplier > 0 else 1.0)
    # Rescale before summing to avoid overflow even if an external table has
    # extreme finite weights; leave presentation rounding to its caller.
    high = max(out.values(), default=0)
    if high <= 0:
        return {}
    scaled = {key: value / high for key, value in out.items()}
    total = math.fsum(scaled.values())
    return {key: value / total for key, value in scaled.items()}

@dataclass(frozen=True)
class ScoreDutchingPlan:
    scores: tuple[str, ...]
    odds: tuple[float, ...]
    probs: tuple[float, ...]
    stake_weights: tuple[float, ...]
    stake_tl: tuple[float, ...]
    effective_odds: float
    cover_prob: float
    ev: float
    expected_payout_if_hit: float


def optimize_score_dutching(
    calibrated_probs: Mapping[str, float],
    market_score_odds: Mapping[str, float],
    *,
    sizes: Sequence[int] = (2, 3),
    min_cover_prob: float = 0.16,
    min_eff_odds: float = 2.30,
    budget_tl: float = 100.0,
    pool_top_n: int = 10,
) -> list[ScoreDutchingPlan]:
    """Canlı skor oranlarıyla aynı maçta 2 veya 3 skoru eşit-kazançlı örten Dutching planları kur."""
    cands: list[tuple[str, float, float]] = []
    for sc, p in calibrated_probs.items():
        norm = str(sc).replace(":", "-").strip()
        od = market_score_odds.get(norm)
        if od is None or not (math.isfinite(od) and math.isfinite(p) and od > 1.05 and 0.005 < p <= 1.0):
            continue
        cands.append((norm, float(p), float(od)))
    if len(cands) < 2:
        return []
    cands.sort(key=lambda x: (-x[1], -x[1] * x[2]))
    pool = cands[:pool_top_n]

    plans: list[ScoreDutchingPlan] = []
    for k in sizes:
        if k > len(pool):
            continue
        for comb in itertools.combinations(pool, int(k)):
            inv_sum = sum(1.0 / item[2] for item in comb)
            if inv_sum <= 0 or inv_sum >= 1.0:
                continue
            eff_odds = 1.0 / inv_sum
            if eff_odds < min_eff_odds:
                continue
            cover_prob = sum(item[1] for item in comb)
            if cover_prob < min_cover_prob:
                continue
            ev = cover_prob * eff_odds - 1.0
            raw_weights = [(1.0 / item[2]) / inv_sum for item in comb]
            weights = tuple(round(w, 4) for w in raw_weights)
            total_cents = int(round(budget_tl * 100))
            exact_cents = [budget_tl * 100.0 * w for w in raw_weights]
            floor_cents = [int(math.floor(c)) for c in exact_cents]
            rem_cents = total_cents - sum(floor_cents)
            order = sorted(range(len(comb)), key=lambda i: exact_cents[i] - floor_cents[i], reverse=True)
            for idx_i in range(max(0, rem_cents)):
                floor_cents[order[idx_i % len(comb)]] += 1
            stakes = tuple(round(c / 100.0, 2) for c in floor_cents)
            plans.append(
                ScoreDutchingPlan(
                    scores=tuple(item[0] for item in comb),
                    odds=tuple(round(item[2], 2) for item in comb),
                    probs=tuple(round(item[1], 4) for item in comb),
                    stake_weights=weights,
                    stake_tl=stakes,
                    effective_odds=round(eff_odds, 2),
                    cover_prob=round(cover_prob, 4),
                    ev=round(ev, 4),
                    expected_payout_if_hit=round(budget_tl * eff_odds, 2),
                )
            )
    plans.sort(key=lambda pl: (-pl.ev, -pl.cover_prob, -pl.effective_odds))
    return plans
