"""Research only: a coherent HT/FT score forecast, with no serving promotion."""

from __future__ import annotations

import numpy as np
from scipy.signal import fftconvolve

from quantfoot.markets import yuksek_oran_modeli as ym


def joint_score(lh, la, share_h, share_a, mult_h, mult_a, *, rho_ht=0., rho_second=0.):
    """Marginalize P(HT score) × P(second-half goals | HT result).

    Each half uses the same finite grid as the incumbent. FT retains the full
    0..20 support of both finite halves, rather than truncating it a second time.
    """
    lh, la, share_h, share_a = (np.asarray(x, float) for x in (lh, la, share_h, share_a))
    ht = ym.dc_matrix(lh * share_h, la * share_a, rho_ht)
    masks = ym.half_state_masks(ht.shape[1] - 1)
    gs = ym.game_state_model(ht, lh * (1 - share_h), la * (1 - share_a),
                             mult_h, mult_a, rho_second)
    ft = None
    both = np.zeros(len(ht))
    for mask, second in zip(masks, gs["m2s"], strict=True):
        ht_part = ht * mask
        part = fftconvolve(ht_part, second, axes=(1, 2))
        ft = part if ft is None else ft + part
        both += ht_part[:, 1:, 1:].sum(axis=(1, 2)) * ym.btts_from_matrix(second)
    np.maximum(ft, 0., out=ft)
    ft /= ft.sum(axis=(1, 2), keepdims=True)
    six = np.indices(ft.shape[1:]).sum(axis=0) >= 6
    return {"ht_grid": ht, "ft_grid": ft, "htft": gs["htft"], "kg2": gs["kg2"],
            "both_kg": both, "six": ft[:, six].sum(axis=1)}


def aligned_classes(pred):
    return {"ht": ym.score_classes(pred["ht_grid"], ym.HT_SCORES),
            "ft": ym.score_classes(pred["ft_grid"], ym.FT_SCORES),
            "ms_result": pred["htft"].reshape(-1, 3, 3).sum(axis=1),
            **{k: pred[k] for k in ("htft", "kg2", "both_kg", "six")}}


def exact_top_k(p: np.ndarray, y: np.ndarray, k: int) -> float:
    """The residual 'other' class is not an exact score."""
    top = np.argsort(-p[:, :-1], axis=1, kind="stable")[:, :k]
    return float((top == y[:, None]).any(axis=1).mean())


# Operational floor for a weekly percentile bootstrap; this is not a guarantee
# that the weeks are independent or that the interval has nominal coverage.
MIN_CI_WEEKS = 8


def week_block_delta(delta, weeks, *, draws=2000, seed=42):
    """Paired, fixture-aligned resampling of whole weeks (candidate minus baseline).

    Return the match-weighted estimate but no interval when too few distinct
    weeks or no between-week variation can be measured.
    """
    if isinstance(draws, (bool, np.bool_)) or not isinstance(draws, (int, np.integer)) or draws <= 0:
        raise ValueError("draws must be a positive integer")
    try:
        delta = np.asarray(delta, dtype=float)
        weeks = np.asarray(weeks, dtype=object)
    except (TypeError, ValueError, OverflowError) as error:
        raise ValueError("invalid weekly loss deltas or labels") from error
    if delta.ndim != 1 or weeks.ndim != 1 or not delta.size or delta.shape != weeks.shape:
        raise ValueError("weekly loss deltas and labels must be nonempty aligned vectors")
    if not np.isfinite(delta).all():
        raise ValueError("weekly loss deltas must be finite")

    week_ids = {}
    groups = []
    for week in weeks:
        if (week is None
                or isinstance(week, (str, bytes)) and (
                    week.strip().lower() in ("", "nat", "nan", "<na>", b"", b"nat", b"nan", b"<na>"))
                or isinstance(week, (float, np.floating)) and not np.isfinite(week)
                or isinstance(week, (np.datetime64, np.timedelta64)) and np.isnat(week)):
            raise ValueError("week labels must not be missing or nonfinite")
        try:
            if bool(week != week):
                raise ValueError("week labels must not be missing")
            groups.append(week_ids.setdefault(week, len(week_ids)))
        except TypeError as error:
            raise ValueError("week labels must be defined scalar values") from error
    n_weeks = len(week_ids)
    sums = np.bincount(groups, weights=delta)
    ns = np.bincount(groups)
    report = {"delta": float(np.mean(delta)), "low95": None, "high95": None, "weeks": n_weeks}
    if not np.isfinite(sums).all() or not np.isfinite(report["delta"]):
        raise ValueError("weekly loss delta aggregate is nonfinite")
    if n_weeks < MIN_CI_WEEKS:
        return report
    means = sums / ns
    if np.allclose(means, means[0], rtol=1e-12, atol=1e-15):
        return report
    take = np.random.default_rng(seed).integers(n_weeks, size=(draws, n_weeks))
    sample = sums[take].sum(axis=1) / ns[take].sum(axis=1)
    if not np.isfinite(sample).all():
        raise ValueError("weekly bootstrap results are nonfinite")
    lo, hi = np.quantile(sample, [.025, .975])
    if lo < hi:  # A tiny requested draw count can itself produce a degenerate interval.
        report.update(low95=float(lo), high95=float(hi))
    return report
