"""Chronological Walk-Forward Backtester & Out-of-Sample Calibration Learner.

Evaluates football forecasting models strictly out-of-sample (expanding window
with zero future leakage) using proper scoring rules:
- Ranked Probability Score (RPS — Constantinou & Fenton 2012 gold standard)
- Log-Loss (multi-class cross-entropy)
- Brier Score (3-way 1X2)
- Expected Calibration Error (ECE)

Also provides ``learn_league_calibration`` to learn out-of-sample simplex
Log-Opinion-Pool model weights and temperature scaling directly from each
league's strictly chronological walk-forward residuals.
"""

from __future__ import annotations

import bisect
from typing import Any, Sequence

from quantfoot.models.bivariate_poisson import BivariatePoissonModel
from quantfoot.models.dynamic_gas_poisson import DynamicGASPoissonModel
from quantfoot.models.market_ratings import MarketRatingsModel, market_coverage
from quantfoot.models.pi_ratings import PiRatingsModel
from quantfoot.models.probability_fusion import (
    TemperatureCalibrator,
    brier_score,
    expected_calibration_error,
    fit_log_pool_weights,
    log_loss,
    log_opinion_pool,
    ranked_probability_score,
)
from quantfoot.config import DEFAULT_CONFIG
from quantfoot.models.xg_dixon_coles import HybridXGDixonColes, MatchObservation
from quantfoot.evaluation.zaman_kapisi import egitim_kesimi_dogrula

_CAL_CFG = DEFAULT_CONFIG.calibration
_PI_CFG = DEFAULT_CONFIG.pi_ratings
DEFAULT_FUNDAMENTAL_WEIGHTS: dict[str, float] = _CAL_CFG.fundamental_weights()

_MODEL_ORDER = ("dixon_coles", "bivariate_poisson", "gas_poisson", "pi_ratings")
MARKET_MODEL = "market_ratings"
_MR_CFG = DEFAULT_CONFIG.market_ratings


def active_models(matches: Sequence[MatchObservation]) -> tuple[str, ...]:
    """The four fundamental models, plus market-implied ratings when enough past prices are attached."""
    if market_coverage(matches) >= _MR_CFG.min_coverage:
        return (*_MODEL_ORDER, MARKET_MODEL)
    return _MODEL_ORDER


def prior_weights(models: Sequence[str]) -> dict[str, float]:
    """Ensemble prior: the configured fundamental weights, scaled down to make room for market ratings."""
    if MARKET_MODEL not in models:
        return {k: DEFAULT_FUNDAMENTAL_WEIGHTS[k] for k in models}
    share = _MR_CFG.ensemble_prior_weight
    out = {k: (1.0 - share) * DEFAULT_FUNDAMENTAL_WEIGHTS[k] for k in models if k != MARKET_MODEL}
    out[MARKET_MODEL] = share
    return out


def _outcome_index(home_goals: float, away_goals: float) -> int:
    if home_goals > away_goals:
        return 0
    if home_goals == away_goals:
        return 1
    return 2


def _collect_oos_predictions(
    ordered: Sequence[MatchObservation],
    *,
    min_train: int,
    refit_every: int,
    bp_iterations: int = 22,
) -> tuple[dict[str, list[list[float]]], list[int]]:
    """Run strictly chronological expanding-window predictions for every active model.

    Market-implied ratings join only if the initial fit has at least ``min_coverage``; a
    match's own rates are only ever used after it has been predicted.
    """
    # The first forecast day must not see its own results: matches of the warm-up window played on that same
    # day are held back from the initial fit and released with the day's other results.
    first_day = ordered[min_train].date
    init_slice = [x for x in ordered[:min_train] if x.date < first_day]
    if not init_slice:
        raise ValueError("Need at least one match before the first forecast day to fit the initial models.")
    egitim_kesimi_dogrula((x.date for x in init_slice), first_day, etiket="walk-forward ilk eğitim")
    models = active_models(init_slice)
    preds: dict[str, list[list[float]]] = {k: [] for k in models}
    outcomes: list[int] = []
    as_of_init = init_slice[-1].date
    dc = HybridXGDixonColes().fit(init_slice, as_of=as_of_init)
    mr = MarketRatingsModel().fit(init_slice, as_of=as_of_init) if MARKET_MODEL in models else None
    bp = BivariatePoissonModel().fit(init_slice, as_of=as_of_init, iterations=bp_iterations)
    gas = DynamicGASPoissonModel().fit(init_slice, as_of=as_of_init)
    pi = PiRatingsModel().fit(init_slice, as_of=as_of_init)

    # Results become known only after the day ends: same-day matches (often simultaneous kick-offs) must not
    # feed each other's forecasts, so refits use strictly earlier days and online updates are released per day.
    pending: list[Any] = [x for x in ordered[:min_train] if x.date == first_day]
    pending_day = first_day if pending else None

    for idx in range(min_train, len(ordered)):
        m = ordered[idx]
        if pending and m.date != pending_day:
            for done in pending:
                _online_update(gas, pi, done)
            pending = []
        if idx > min_train and (idx - min_train) % max(1, refit_every) == 0:
            train_slice = [x for x in ordered[:idx] if x.date < m.date]
            egitim_kesimi_dogrula((x.date for x in train_slice), m.date, etiket="walk-forward yeniden eğitim")
        else:
            train_slice = []
        if train_slice:
            as_of_d = train_slice[-1].date
            dc = HybridXGDixonColes().fit(train_slice, as_of=as_of_d)
            bp = BivariatePoissonModel().fit(train_slice, as_of=as_of_d, iterations=bp_iterations)
            if mr is not None:
                mr = MarketRatingsModel().fit(train_slice, as_of=as_of_d)

        p_dc = dc.predict(m.home, m.away, neutral=m.neutral)["1x2"]
        p_bp = bp.predict_match(m.home, m.away, neutral=m.neutral)["1x2"]
        p_gas = gas.predict_match(m.home, m.away, neutral=m.neutral, match_date=m.date)["1x2"]
        p_pi = pi.predict_match(m.home, m.away, neutral=m.neutral)["1x2"]

        preds["dixon_coles"].append([p_dc["home"], p_dc["draw"], p_dc["away"]])
        preds["bivariate_poisson"].append([p_bp["home"], p_bp["draw"], p_bp["away"]])
        preds["gas_poisson"].append([p_gas["home"], p_gas["draw"], p_gas["away"]])
        preds["pi_ratings"].append([p_pi["home"], p_pi["draw"], p_pi["away"]])
        if mr is not None:
            p_mr = mr.predict_match(m.home, m.away, neutral=m.neutral)["1x2"]
            preds[MARKET_MODEL].append([p_mr["home"], p_mr["draw"], p_mr["away"]])
        outcomes.append(_outcome_index(m.home_goals, m.away_goals))

        # Online state-space updates AFTER the day's out-of-sample predictions are recorded
        pending.append(m)
        pending_day = m.date

    return preds, outcomes


def _online_update(gas: Any, pi: Any, m: Any) -> None:
    gas.update(m)
    hg = float(m.home_goals)
    ag = float(m.away_goals)
    if m.home_xg is not None and m.away_xg is not None:
        w_xg = _PI_CFG.xg_blend
        hg = (1.0 - w_xg) * hg + w_xg * float(m.home_xg)
        ag = (1.0 - w_xg) * ag + w_xg * float(m.away_xg)
    pi.update(m.home, m.away, hg, ag, neutral=m.neutral)


def _shrink_weights(learned: Sequence[float], n_obs: int, models: Sequence[str] = _MODEL_ORDER) -> list[float]:
    """Shrink learned simplex weights toward the domain prior on modest sample sizes."""
    pw = prior_weights(models)
    prior = [pw[k] for k in models]
    # Full trust around 100+ OOS matches, smooth Empirical-Bayes shrinkage below that
    alpha = min(0.85, max(0.25, float(n_obs) / 90.0))
    blended = [alpha * float(w) + (1.0 - alpha) * p for w, p in zip(learned, prior)]
    tot = sum(blended) or 1.0
    return [w / tot for w in blended]


def learn_league_calibration(
    matches: Sequence[MatchObservation],
    *,
    min_train: int = _CAL_CFG.min_train_matches,
    refit_every: int = _CAL_CFG.refit_every,
) -> dict[str, Any]:
    """Learn out-of-sample Log-Opinion-Pool weights and Temperature Scaling for a league.

    If fewer than ``min_train + 12`` matches are available, returns safe domain priors.
    """
    ordered = sorted(matches, key=lambda m: m.date)
    if len(ordered) < min_train + 12:
        return {
            "weights": prior_weights(active_models(ordered)),
            "temperature": 1.0,
            "oos_evaluated": 0,
            "oos_rps_default": None,
            "oos_rps_calibrated": None,
            "model_oos_rps": {},
            "source": "prior_insufficient_history",
        }

    preds, outcomes = _collect_oos_predictions(
        ordered,
        min_train=min_train,
        refit_every=refit_every,
        bp_iterations=20,
    )
    models = tuple(preds)
    model_lists = [preds[k] for k in models]
    pw = prior_weights(models)
    prior_vec = [pw[k] for k in models]

    def _fit(lists: Sequence[Sequence[Sequence[float]]], ys: Sequence[int]) -> tuple[list[float], float]:
        raw = fit_log_pool_weights(lists, ys, metric="rps", l2=_CAL_CFG.log_pool_l2,
                                   prior=prior_vec, steps=_CAL_CFG.log_pool_steps)
        weights = _shrink_weights(raw, len(ys), models)
        fused = [log_opinion_pool([lst[i] for lst in lists], weights) for i in range(len(ys))]
        cal = TemperatureCalibrator().fit(fused, ys)
        # Regularize temperature smoothly toward 1.0 on modest sample sizes and clamp to config bounds
        t_alpha = min(0.80, max(0.20, len(ys) / 90.0))
        temp = max(_CAL_CFG.min_temperature, min(_CAL_CFG.max_temperature, 1.0 + t_alpha * (cal.temperature - 1.0)))
        return weights, temp

    # Guardrail on a chronological holdout: weights and temperature are fitted on the earlier 70% of the OOS
    # rows and judged on the later 30%, so the comparison is not scored on the rows it was fitted to.
    n_fit = max(12, int(round(0.7 * len(outcomes))))
    n_fit = min(n_fit, len(outcomes) - 6)
    hold = range(n_fit, len(outcomes))
    hold_y = [outcomes[i] for i in hold]
    fit_weights, fit_temp = _fit([lst[:n_fit] for lst in model_lists], outcomes[:n_fit])
    default_hold = [log_opinion_pool([preds[k][i] for k in models], prior_vec) for i in hold]
    cal_hold = TemperatureCalibrator(temperature=fit_temp)
    learned_hold = [cal_hold.transform_one(log_opinion_pool([preds[k][i] for k in models], fit_weights)) for i in hold]
    rps_default = ranked_probability_score(default_hold, hold_y)
    rps_cal = ranked_probability_score(learned_hold, hold_y)

    if rps_cal > rps_default + _CAL_CFG.rps_guardrail_tolerance:
        final_weights = prior_vec
        final_temp = 1.0
        final_rps = rps_default
        source = "prior_guardrail"
    else:
        # Passed on unseen rows: refit on every OOS row for the parameters actually used going forward.
        final_weights, final_temp = _fit(model_lists, outcomes)
        final_rps = rps_cal
        source = "oos_walk_forward_learned"

    return {
        "weights": {k: round(w, 4) for k, w in zip(models, final_weights)},
        "temperature": round(final_temp, 4),
        "oos_evaluated": len(outcomes),
        "oos_rps_default": round(rps_default, 5),
        "oos_rps_calibrated": round(final_rps, 5),
        "holdout_evaluated": len(hold_y),
        "model_oos_rps": {
            k: round(ranked_probability_score(preds[k], outcomes), 5)
            for k in models
        },
        "source": source,
    }


def walk_forward_benchmark(
    matches: Sequence[MatchObservation],
    *,
    min_train: int = 24,
    refit_every: int = 10,
) -> dict[str, Any]:
    """Run strictly chronological expanding-window walk-forward evaluation across all 4 models."""
    ordered = sorted(matches, key=lambda m: m.date)
    if len(ordered) <= min_train:
        raise ValueError(f"Need more than min_train={min_train} matches (got {len(ordered)}).")

    preds, outcomes = _collect_oos_predictions(
        ordered,
        min_train=min_train,
        refit_every=refit_every,
        bp_iterations=25,
    )

    models = tuple(preds)
    pw = prior_weights(models)
    prior_vec = [pw[k] for k in models]
    preds["ensemble_log_pool"] = [
        log_opinion_pool([preds[k][i] for k in models], prior_vec)
        for i in range(len(outcomes))
    ]

    # Strictly causal online-calibrated ensemble: learns weights & temperature ONLY from past OOS rows
    online_cal_preds: list[list[float]] = []
    cur_weights = list(prior_vec)
    cur_cal = TemperatureCalibrator(temperature=1.0)
    oos_dates = [m.date for m in ordered[min_train:]]
    for i in range(len(outcomes)):
        # Only rows from strictly earlier days are settled when row i is forecast.
        n_past = bisect.bisect_left(oos_dates, oos_dates[i])
        if n_past >= 20 and (i == 20 or i % max(1, refit_every) == 0):
            past_lists = [preds[k][:n_past] for k in models]
            past_y = outcomes[:n_past]
            raw_w = fit_log_pool_weights(past_lists, past_y, metric="rps", l2=_CAL_CFG.log_pool_l2,
                                         prior=prior_vec, steps=_CAL_CFG.log_pool_steps)
            cur_weights = _shrink_weights(raw_w, n_past, models)
            past_fused = [
                log_opinion_pool([preds[k][j] for k in models], cur_weights)
                for j in range(n_past)
            ]
            fit_cal = TemperatureCalibrator().fit(past_fused, past_y)
            t_alpha = min(0.80, max(0.20, n_past / 90.0))
            cur_cal = TemperatureCalibrator(
                temperature=max(
                    _CAL_CFG.min_temperature,
                    min(_CAL_CFG.max_temperature, 1.0 + t_alpha * (fit_cal.temperature - 1.0)),
                )
            )
        p_row = log_opinion_pool([preds[k][i] for k in models], cur_weights)
        online_cal_preds.append(cur_cal.transform_one(p_row))

    preds["ensemble_auto_calibrated"] = online_cal_preds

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
        "learned_weights_final": {k: round(w, 4) for k, w in zip(models, cur_weights)},
        "learned_temperature_final": round(cur_cal.temperature, 4),
        "models": summary,
    }
