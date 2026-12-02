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


def week_block_delta(delta, weeks, *, draws=2000, seed=42):
    """Paired, fixture-aligned resampling of whole weeks (candidate minus baseline)."""
    keys, groups = np.unique(weeks, return_inverse=True)
    sums = np.bincount(groups, weights=delta)
    ns = np.bincount(groups)
    take = np.random.default_rng(seed).integers(len(keys), size=(draws, len(keys)))
    sample = sums[take].sum(axis=1) / ns[take].sum(axis=1)
    lo, hi = np.quantile(sample, [.025, .975])
    return {"delta": float(np.mean(delta)), "low95": float(lo), "high95": float(hi), "weeks": len(keys)}
