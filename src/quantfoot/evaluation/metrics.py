"""Strictly proper scoring rules, calibration diagnostics, and betting risk-return metrics."""

from __future__ import annotations

import numpy as np
from scipy.stats import t as student_t
from sklearn.metrics import log_loss

from quantfoot.strategy.kelly import kelly_fraction
from quantfoot.strategy.bahis_miktari import SECIM_TAVAN


def wilson_interval(hits: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """Gerçekleşen oran için Wilson aralığı (küçük n ve 0/1'e yakın oranlarda normal yaklaşımdan güvenilir)."""
    if n <= 0:
        return 0.0, 1.0
    p = hits / n
    den = 1 + z * z / n
    mid = (p + z * z / (2 * n)) / den
    half = z * float(np.sqrt(p * (1 - p) / n + z * z / (4 * n * n))) / den
    return max(0.0, mid - half), min(1.0, mid + half)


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


def _group_sums(arr: np.ndarray, groups: np.ndarray | None) -> tuple[np.ndarray, np.ndarray]:
    """Per-group sums and counts; without groups every value is its own group."""
    if groups is None:
        return arr, np.ones_like(arr)
    g = np.asarray(groups)
    if g.shape[0] != arr.shape[0]:
        raise ValueError("groups ile values aynı uzunlukta olmalı.")
    _, inv = np.unique(g, return_inverse=True)
    return np.bincount(inv, weights=arr), np.bincount(inv).astype(float)


def bootstrap_means(
    values: np.ndarray,
    groups: np.ndarray | None = None,
    n_boot: int = 2000,
    seed: int = 7,
) -> np.ndarray:
    """Bootstrap distribution of the mean, resampling whole groups (cluster/block bootstrap).

    Aynı maçın birden çok pazarı ya da aynı günün maçları birbirinden bağımsız değildir; tek tek satır yeniden
    örneklemek aralığı yapay olarak daraltır. ``groups`` maç kimliği ya da gün olarak verilirse bütün grup birlikte
    çekilir. ``groups`` yoksa her değer kendi grubudur (sıradan bootstrap).
    """
    arr = np.asarray(values, dtype=float)
    if arr.size == 0:
        return np.zeros(0)
    sums, counts = _group_sums(arr, groups)
    n_groups = sums.size
    rng = np.random.default_rng(seed)
    out = np.empty(n_boot, dtype=float)
    batch = max(1, min(n_boot, 2_000_000 // n_groups))
    for start in range(0, n_boot, batch):
        b = min(batch, n_boot - start)
        idx = rng.integers(0, n_groups, (b, n_groups))
        out[start : start + b] = sums[idx].sum(axis=1) / counts[idx].sum(axis=1)
    return out


def bootstrap_mean_ci(
    values: np.ndarray,
    n_boot: int = 2000,
    seed: int = 7,
    groups: np.ndarray | None = None,
) -> tuple[float, float]:
    """95% percentile bootstrap confidence interval for the sample mean (grouped when ``groups`` is given)."""
    means = bootstrap_means(values, groups=groups, n_boot=n_boot, seed=seed)
    if means.size == 0:
        return 0.0, 0.0
    return float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5))


def cluster_mean_se(values: np.ndarray, groups: np.ndarray | None = None) -> float:
    """Standard error of the mean, robust to correlation inside groups (cluster-robust, CR1).

    Her değer kendi grubundaysa sıradan ``std(ddof=1) / sqrt(n)`` ile aynıdır.
    """
    arr = np.asarray(values, dtype=float)
    if arr.size < 2:
        return float("nan")
    sums, counts = _group_sums(arr, groups)
    n_groups = sums.size
    if n_groups < 2:
        return float("nan")
    resid = sums - counts * (arr.sum() / arr.size)
    return float(np.sqrt(n_groups / (n_groups - 1) * np.sum(resid**2)) / arr.size)


def betting_metrics(
    returns: np.ndarray, odds_taken: np.ndarray | None = None, groups: np.ndarray | None = None
) -> dict[str, float]:
    """Compute ROI, hit rate, t-statistic, one-sided p-value, and per-bet Sharpe.

    ``groups`` (ör. maç kimliği) verilirse aynı maçtaki bahisler bağımsız sayılmaz: t istatistiği küme-dayanıklı
    standart hatayla ve grup sayısı - 1 serbestlik derecesiyle hesaplanır.
    """
    returns = np.asarray(returns, dtype=float)
    n = len(returns)
    if n == 0:
        return {"bets": 0, "win_rate": 0.0, "avg_odds": 0.0, "roi": 0.0, "t_stat": 0.0, "p_value": 1.0, "sharpe_per_bet": 0.0}

    roi = float(np.mean(returns))
    std = float(np.std(returns, ddof=1)) if n > 1 else 0.0
    se = cluster_mean_se(returns, groups)
    dof = (len(np.unique(groups)) if groups is not None else n) - 1
    if n > 1 and std > 1e-12 and np.isfinite(se) and se > 1e-12 and dof > 0:
        t_stat = roi / se
        p_val = float(student_t.sf(t_stat, df=dof))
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


def simulate_fraction_equity(
    fractions: np.ndarray,
    odds: np.ndarray,
    won: np.ndarray,
    groups: np.ndarray | None = None,
    initial_bankroll: float = 1000.0,
) -> dict[str, object]:
    """Kasa eğrisi: her bahsin payı ``fractions``; aynı ``groups`` değerindeki ardışık bahisler eşzamanlıdır.

    Eşzamanlı bahisler (aynı gün ya da aynı maç) dilimin başındaki aynı kasadan boyutlanır, sonuçları birlikte
    yazılır; toplam pay 1'i aşarsa orantılı küçültülür (kasadan fazlası yatırılamaz). ``groups`` yoksa her bahis
    ayrı dilimdir. Bahisler kronolojik sırada verilmelidir.
    """
    f = np.asarray(fractions, dtype=float)
    o = np.asarray(odds, dtype=float)
    w = np.asarray(won, dtype=bool)
    bank = float(initial_bankroll)
    peak = bank
    max_dd = 0.0
    curve = [bank]
    if f.size:
        if groups is None:
            starts = np.arange(f.size)
        else:
            g = np.asarray(groups)
            starts = np.flatnonzero(np.r_[True, g[1:] != g[:-1]])
        for a, b in zip(starts, np.r_[starts[1:], f.size]):
            fs = np.clip(f[a:b], 0.0, None)
            total = fs.sum()
            if total <= 0.0:
                continue
            if total > 1.0:
                fs = fs / total
            stakes = bank * fs
            bank += float(np.sum(np.where(w[a:b], stakes * (o[a:b] - 1.0), -stakes)))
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


def simulate_kelly_equity(
    probs: np.ndarray,
    odds: np.ndarray,
    won: np.ndarray,
    initial_bankroll: float = 1000.0,
    kelly_mult: float = 0.25,
    max_stake: float = SECIM_TAVAN,
    groups: np.ndarray | None = None,
) -> dict[str, object]:
    """Simulate chronological fractional Kelly bankroll trajectory and max drawdown.

    ``groups`` (ör. maç günü) verilirse aynı dilimdeki bahisler aynı kasadan boyutlanır; sırayla bileşiklenmez.
    """
    fr = np.array(
        [kelly_fraction(float(p), float(o), multiplier=kelly_mult, max_stake=max_stake) for p, o in zip(probs, odds)],
        dtype=float,
    )
    return simulate_fraction_equity(fr, odds, won, groups=groups, initial_bankroll=initial_bankroll)
