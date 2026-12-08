"""Chronological Walk-Forward Backtester & Multi-Model Football Benchmark.

Evaluates football forecasting models strictly out-of-sample (expanding window
with zero future leakage) using proper scoring rules:
- Ranked Probability Score (RPS — Constantinou & Fenton 2012 gold standard)
- Log-Loss (multi-class cross-entropy)
- Brier Score (3-way 1X2)
- Expected Calibration Error (ECE)
"""

from __future__ import annotations

from typing import Any, Sequence

from quantfoot.models.bivariate_poisson import BivariatePoissonModel
from quantfoot.models.pi_ratings import PiRatingsModel
from quantfoot.models.probability_fusion import (
    brier_score,
    expected_calibration_error,
    log_loss,
    log_opinion_pool,
    ranked_probability_score,
)
from quantfoot.models.xg_dixon_coles import HybridXGDixonColes, MatchObservation


def _outcome_index(home_goals: float, away_goals: float) -> int:
    if home_goals > away_goals:
        return 0
    if home_goals == away_goals:
        return 1
    return 2


def walk_forward_benchmark(
    matches: Sequence[MatchObservation],
    *,
    min_train: int = 24,
    refit_every: int = 10,
) -> dict[str, Any]:
    """Run strictly chronological expanding-window walk-forward evaluation."""
    ordered = sorted(matches, key=lambda m: m.date)
    if len(ordered) <= min_train:
        raise ValueError(f"Need more than min_train={min_train} matches (got {len(ordered)}).")

    preds: dict[str, list[list[float]]] = {
        "dixon_coles": [],
        "bivariate_poisson": [],
        "pi_ratings": [],
        "ensemble_log_pool": [],
    }
    outcomes: list[int] = []

    dc = HybridXGDixonColes().fit(ordered[:min_train], as_of=ordered[min_train - 1].date)
    bp = BivariatePoissonModel().fit(ordered[:min_train], as_of=ordered[min_train - 1].date, iterations=25)
    pi = PiRatingsModel().fit(ordered[:min_train])

    for idx in range(min_train, len(ordered)):
        if idx > min_train and (idx - min_train) % max(1, refit_every) == 0:
            train_slice = ordered[:idx]
            as_of_d = train_slice[-1].date
            dc = HybridXGDixonColes().fit(train_slice, as_of=as_of_d)
            bp = BivariatePoissonModel().fit(train_slice, as_of=as_of_d, iterations=25)

        m = ordered[idx]
        p_dc_dict = dc.predict(m.home, m.away, neutral=m.neutral)["1x2"]
        p_bp_dict = bp.predict_match(m.home, m.away, neutral=m.neutral)["1x2"]
        p_pi_dict = pi.predict_match(m.home, m.away, neutral=m.neutral)["1x2"]

        v_dc = [p_dc_dict["home"], p_dc_dict["draw"], p_dc_dict["away"]]
        v_bp = [p_bp_dict["home"], p_bp_dict["draw"], p_bp_dict["away"]]
        v_pi = [p_pi_dict["home"], p_pi_dict["draw"], p_pi_dict["away"]]
        v_ens = log_opinion_pool([v_dc, v_bp, v_pi], [0.45, 0.35, 0.20])

        preds["dixon_coles"].append(v_dc)
        preds["bivariate_poisson"].append(v_bp)
        preds["pi_ratings"].append(v_pi)
        preds["ensemble_log_pool"].append(v_ens)
        outcomes.append(_outcome_index(m.home_goals, m.away_goals))

        hg = float(m.home_goals)
        ag = float(m.away_goals)
        if m.home_xg is not None and m.away_xg is not None:
            hg = 0.55 * hg + 0.45 * float(m.home_xg)
            ag = 0.55 * ag + 0.45 * float(m.away_xg)
        pi.update(m.home, m.away, hg, ag, neutral=m.neutral)

    summary: dict[str, dict[str, float]] = {}
    for name, p_list in preds.items():
        top_p = [max(v) for v in p_list]
        top_hit = [1 if v.index(max(v)) == y else 0 for v, y in zip(p_list, outcomes)]
        summary[name] = {
            "rps": round(ranked_probability_score(p_list, outcomes), 5),
            "log_loss": round(log_loss(p_list, outcomes), 5),
            "brier": round(brier_score(p_list, outcomes), 5),
            "ece": round(expected_calibration_error(top_p, top_hit, n_bins=8), 5),
            "accuracy": round(sum(top_hit) / len(top_hit), 4),
        }

    ranked = sorted(summary.items(), key=lambda kv: kv[1]["rps"])
    return {
        "evaluated_matches": len(outcomes),
        "min_train": min_train,
        "best_model_by_rps": ranked[0][0],
        "models": summary,
    }
