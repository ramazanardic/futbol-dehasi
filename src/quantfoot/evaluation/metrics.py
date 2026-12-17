"""Strictly proper scoring rules, calibration diagnostics, and betting risk-return metrics."""

from __future__ import annotations

import math

import numpy as np
from scipy.stats import t as student_t
from sklearn.metrics import log_loss

from quantfoot.strategy.kelly import kelly_fraction
from quantfoot.strategy.bahis_miktari import SECIM_TAVAN


def _normalize_probs(probs: np.ndarray) -> np.ndarray:
    arr = np.asarray(probs, dtype=float)
    if arr.ndim != 2 or arr.shape[1] == 0:
        return arr
    if not np.all(np.isfinite(arr)):
        raise ValueError("Geçersiz olasılık dağılımı: NaN veya sonsuz değer içeriyor.")
    if np.any(arr < 0.0):
        raise ValueError("Geçersiz olasılık dağılımı: negatif olasılık içeriyor.")
    sums = arr.sum(axis=1, keepdims=True)
    if np.any(sums <= 0.0):
        raise ValueError("Geçersiz olasılık dağılımı: satır toplamı sıfır.")
    return arr / sums


def _validate_targets(y_idx: np.ndarray, n: int, k: int) -> np.ndarray:
    arr = np.asarray(y_idx)
    if arr.ndim != 1 or arr.shape[0] != n:
        raise ValueError(f"Geçersiz hedef sınıf vektörü: beklenen uzunluk {n}, gelen şekil {arr.shape}.")
    if n == 0:
        return arr.astype(np.int64)
    if arr.dtype.kind == "b" or arr.dtype.kind not in ("i", "u", "f"):
        raise ValueError("Geçersiz sınıf etiketi: tam sayı sınıf indeksleri bekleniyor.")
    if arr.dtype.kind == "f":
        if not np.all(np.isfinite(arr)) or not np.all(arr == np.floor(arr)):
            raise ValueError("Geçersiz sınıf etiketi: NaN/sonsuz veya tam sayı olmayan değer içeriyor.")
    y = arr.astype(np.int64)
    if np.any((y < 0) | (y >= k)):
        raise ValueError(f"Geçersiz sınıf etiketi: indeksler [0, {k - 1}] aralığında olmalıdır.")
    return y


def multiclass_log_loss(probs: np.ndarray, y_idx: np.ndarray) -> float:
    """Compute multi-class cross-entropy log-loss."""
    probs_n = _normalize_probs(probs)
    y = _validate_targets(y_idx, probs_n.shape[0], probs_n.shape[1])
    labels = list(range(probs_n.shape[1]))
    return float(log_loss(y, probs_n, labels=labels))


def ranked_probability_score(probs: np.ndarray, y_idx: np.ndarray) -> float:
    """Compute Ranked Probability Score (Constantinou & Fenton, 2012) for ordinal outcomes.

    Scaled by ``1 / (K - 1)`` so the score stays in [0, 1] for any number of ordered outcomes (``0.5`` for 1X2)."""
    probs = _normalize_probs(probs)
    n, k = probs.shape
    y = _validate_targets(y_idx, n, k)
    y_oh = np.zeros((n, k), dtype=float)
    y_oh[np.arange(n), y] = 1.0
    cum_p = np.cumsum(probs, axis=1)[:, :-1]
    cum_y = np.cumsum(y_oh, axis=1)[:, :-1]
    if k < 2:
        return 0.0
    return float(np.mean(np.sum((cum_p - cum_y) ** 2, axis=1) / (k - 1)))


def multiclass_brier(probs: np.ndarray, y_idx: np.ndarray) -> float:
    """Compute multi-class Brier score."""
    probs = _normalize_probs(probs)
    n, k = probs.shape
    y = _validate_targets(y_idx, n, k)
    y_oh = np.zeros((n, k), dtype=float)
    y_oh[np.arange(n), y] = 1.0
    return float(np.mean(np.sum((probs - y_oh) ** 2, axis=1)))


def classwise_ece(probs: np.ndarray, y_idx: np.ndarray, n_bins: int = 10) -> float:
    """Compute mean classwise Expected Calibration Error (ECE)."""
    probs = _normalize_probs(probs)
    y = _validate_targets(y_idx, probs.shape[0], probs.shape[1])
    bins = np.linspace(0.0, 1.0, n_bins + 1)
    ece_total = 0.0
    for c in range(probs.shape[1]):
        p_c = probs[:, c]
        y_c = (y == c).astype(float)
        ece_c = 0.0
        for b in range(n_bins):
            if b == n_bins - 1:
                mask = (p_c >= bins[b]) & (p_c <= bins[b + 1])
            else:
                mask = (p_c >= bins[b]) & (p_c < bins[b + 1])
            if np.any(mask):
                ece_c += (float(np.sum(mask)) / len(p_c)) * abs(float(np.mean(y_c[mask])) - float(np.mean(p_c[mask])))
        ece_total += ece_c
    return float(ece_total / probs.shape[1])


def binary_log_loss_vec(p: np.ndarray, y: np.ndarray, eps: float = 1e-6) -> np.ndarray:
    """Element-wise binary cross-entropy log-loss for calibrated probability vectors."""
    clipped = np.clip(np.asarray(p, dtype=float), eps, 1.0 - eps)
    target = np.asarray(y, dtype=float)
    return -(target * np.log(clipped) + (1.0 - target) * np.log(1.0 - clipped))


def binary_ece(p: np.ndarray, y: np.ndarray, bins: int = 10) -> float:
    """Equal-width Expected Calibration Error (ECE) for binary probability forecasts."""
    probs = np.asarray(p, dtype=float)
    target = np.asarray(y, dtype=float)
    if probs.size == 0:
        return 0.0
    bin_idx = np.clip((probs * bins).astype(int), 0, bins - 1)
    return float(
        sum(
            abs(probs[bin_idx == k].mean() - target[bin_idx == k].mean()) * (bin_idx == k).mean()
            for k in range(bins)
            if (bin_idx == k).any()
        )
    )


def bootstrap_mean_ci(
    values: np.ndarray,
    n_boot: int = 500,
    seed: int = 7,
) -> tuple[float, float]:
    """95% percentile bootstrap confidence interval for the sample mean."""
    arr = np.asarray(values, dtype=float)
    if arr.size == 0:
        return 0.0, 0.0
    rng = np.random.default_rng(seed)
    n = arr.size
    means = np.empty(n_boot, dtype=float)
    for k in range(n_boot):
        means[k] = arr[rng.integers(0, n, n)].mean()
    return float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5))


def betting_metrics(returns: np.ndarray, odds_taken: np.ndarray | None = None) -> dict[str, float]:
    """Compute ROI, hit rate, t-statistic, one-sided p-value, and per-bet Sharpe."""
    n = len(returns)
    if n == 0:
        return {"bets": 0, "win_rate": 0.0, "avg_odds": 0.0, "roi": 0.0, "t_stat": 0.0, "p_value": 1.0, "sharpe_per_bet": 0.0}

    roi = float(np.mean(returns))
    std = float(np.std(returns, ddof=1)) if n > 1 else 0.0
    if n > 1 and std > 1e-12:
        t_stat = roi / (std / math.sqrt(n))
        p_val = float(student_t.sf(t_stat, df=n - 1))
    else:
        t_stat = 0.0
        p_val = 1.0
    sharpe = (roi / std) if std > 1e-12 else 0.0
    avg_odd = float(np.mean(odds_taken)) if odds_taken is not None and len(odds_taken) == n else 0.0

    return {
        "bets": int(n),
        "win_rate": float(np.mean(returns > 0.0)),
        "avg_odds": avg_odd,
        "roi": roi,
        "t_stat": float(t_stat),
        "p_value": p_val,
        "sharpe_per_bet": float(sharpe),
    }


def simulate_kelly_equity(
    probs: np.ndarray,
    odds: np.ndarray,
    won: np.ndarray,
    initial_bankroll: float = 1000.0,
    kelly_mult: float = 0.25,
    max_stake: float = SECIM_TAVAN,
) -> dict[str, object]:
    """Simulate chronological fractional Kelly bankroll trajectory and max drawdown."""
    bank = float(initial_bankroll)
    peak = bank
    max_dd = 0.0
    curve = [bank]

    for p, o, w in zip(probs, odds, won):
        f = kelly_fraction(float(p), float(o), multiplier=kelly_mult, max_stake=max_stake)
        if f <= 0.0:
            continue
        stake = bank * f
        bank += stake * (float(o) - 1.0) if bool(w) else -stake
        peak = max(peak, bank)
        dd = (peak - bank) / peak if peak > 0 else 0.0
        max_dd = max(max_dd, dd)
        curve.append(bank)

    return {
        "initial_bankroll": initial_bankroll,
        "final_bankroll": float(bank),
        "total_return_pct": float((bank / initial_bankroll - 1.0) * 100.0),
        "max_drawdown_pct": float(max_dd * 100.0),
        "curve": np.asarray(curve, dtype=float),
    }
