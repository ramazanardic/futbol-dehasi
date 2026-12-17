"""Bookmaker overround removal (devigging) solvers."""

from __future__ import annotations

from dataclasses import dataclass
import sys
import types
from typing import Literal

import numpy as np
from scipy.optimize import brentq

DevigMethod = Literal["power", "shin", "odds_ratio", "multiplicative", "goto", "ensemble"]


@dataclass(frozen=True)
class DevigResult:
    """Fair probabilities and market overround extracted from decimal odds."""

    probabilities: np.ndarray
    overround: float
    method: str
    parameter: float | None = None


# Denetim Y9: geçerli bülten toplamı (1/oran) aralığı. Arşivdeki 83.942 1X2 satırında toplam 0,99-1,20
# arasında (binde 999'u 1,123'ün altında); 0,90 altı ya da 1,30 üstü bir bülten eksik, kaymış ya da yanlış
# eşlenmiş fiyattır. 1'in hemen altı (borsa ya da en iyi oran derlemesi) geçerlidir ve orantılı ölçeklenir.
BOOK_SUM_BOUNDS: tuple[float, float] = (0.90, 1.30)


def book_problem(
    odds: np.ndarray | list[float] | tuple[float, ...] | None,
    n_outcomes: int | None = None,
    bounds: tuple[float, float] = BOOK_SUM_BOUNDS,
) -> str | None:
    """Bülten kullanılamazsa nedenini, kullanılabilirse None döndürür."""
    if odds is None:
        return "bülten yok"
    try:
        arr = np.asarray(odds, dtype=float).ravel()
    except (TypeError, ValueError):
        return "sayı olmayan oran"
    if n_outcomes is not None and arr.size != n_outcomes:
        return f"{n_outcomes} sonuç bekleniyordu, {arr.size} oran geldi"
    if arr.size < 2:
        return "en az iki oran gerekir"
    if not np.isfinite(arr).all() or np.any(arr <= 1.0):
        return "oranlar 1'den büyük olmalı"
    total = float(np.sum(1.0 / arr))
    lo, hi = bounds
    if not lo <= total <= hi:
        return f"bülten toplamı {total:.3f}, geçerli aralık {lo:.2f}-{hi:.2f}"
    return None


def book_overround(odds: np.ndarray | list[float]) -> float:
    """Compute bookmaker overround (vig), e.g. 0.05 for a 105% book."""
    arr = np.asarray(odds, dtype=float)
    return float(np.sum(1.0 / arr) - 1.0)


def _solve_power(inv: np.ndarray) -> tuple[np.ndarray, float]:
    logs = np.log(inv)
    fav = int(np.argmax(logs))
    others = np.delete(logs, fav)
    def residual(k):
        return float(np.expm1(k * logs[fav]) + np.exp(k * others).sum())
    upper = (np.log(inv.size) + 1.0) / -logs[fav]
    k = brentq(residual, 1.0, upper, xtol=1e-10)
    probs = np.exp(k * logs)
    return probs / np.sum(probs), float(k)


def _solve_odds_ratio(inv: np.ndarray) -> tuple[np.ndarray, float]:
    fn = lambda ratio: float(np.sum(inv / (ratio + (1.0 - ratio) * inv)) - 1.0)  # noqa: E731
    upper = 25.0
    while fn(upper) > 0.0 and upper < 1e6:
        upper *= 4.0
    lower = 0.05
    if fn(lower) <= 0.0:
        return inv / float(np.sum(inv)), 1.0
    c = brentq(fn, lower, upper, xtol=1e-10)
    probs = inv / (c + (1.0 - c) * inv)
    return probs / np.sum(probs), float(c)


def _solve_shin(inv: np.ndarray) -> tuple[np.ndarray, float]:
    s = float(np.sum(inv))

    def _shin_probs(z: float) -> np.ndarray:
        inner = np.maximum(z * z + 4.0 * (1.0 - z) * (inv * inv) / s, 0.0)
        return (np.sqrt(inner) - z) / (2.0 * (1.0 - z))

    fn = lambda z: float(np.sum(_shin_probs(z)) - 1.0)  # noqa: E731
    lo = 0.0
    if fn(lo) <= 0.0:
        return inv / s, 0.0
    hi = 0.75
    while fn(hi) > 0.0 and hi < 0.99999:
        hi = 1.0 - 0.25 * (1.0 - hi)
    if fn(hi) > 0.0:
        probs = np.clip(_shin_probs(hi), 1e-12, None)
        return probs / np.sum(probs), float(hi)
    z_opt = brentq(fn, lo, hi, xtol=1e-10)
    probs = np.clip(_shin_probs(z_opt), 1e-12, None)
    return probs / np.sum(probs), float(z_opt)


def _solve_goto(inv: np.ndarray) -> tuple[np.ndarray, float]:
    """Closed-form Kaito Goto standard-error conversion for favorite-longshot bias.

    Shifts each naive inverse probability ``p_i = 1 / O_i`` by a uniform number of
    standard-error units ``se_i = sqrt((p_i - p_i^2) / p_i) = sqrt(1 - p_i)`` so
    ``sum(p_i - step * se_i) = 1``. Longshots carry larger relative standard error
    and therefore absorb proportionally more bookmaker margin than heavy favorites.
    When an extreme longshot would be pushed non-positive, the row falls back to the power method.
    """
    p = np.asarray(inv, dtype=float)
    se = np.sqrt(np.maximum(1.0 - p, 1e-15))
    overround = float(np.sum(p) - 1.0)
    se_sum = float(np.sum(se))
    if se_sum <= 1e-15:
        return p / float(np.sum(p)), 0.0

    step = overround / se_sum
    probs = p - step * se
    eps = 1e-9

    if np.all(probs > eps):
        return probs / float(np.sum(probs)), float(step)

    # An extreme longshot would be pushed to <= 0. The former active-set projection then priced it at 1e-9
    # (a 15.0-50.0 longshot as impossible; 62 Bet365 and 13 Pinnacle closing rows in data/matches.csv).
    # The power method keeps every outcome positive; it is used for these rows only.
    return _solve_power(p)


def _solve_ensemble(inv: np.ndarray) -> tuple[np.ndarray, float]:
    """Equal-weight ensemble of Power, Shin, and Goto devigging solvers."""
    p_pow, _ = _solve_power(inv)
    p_shin, _ = _solve_shin(inv)
    p_goto, step = _solve_goto(inv)
    probs = (p_pow + p_shin + p_goto) / 3.0
    return probs / float(np.sum(probs)), float(step)


def devig(
    odds: np.ndarray | list[float],
    method: DevigMethod = "power",
    n_outcomes: int | None = None,
    strict: bool = False,
) -> DevigResult:
    """Strip bookmaker margin from decimal odds using the requested method.

    ``n_outcomes`` verilirse oran sayısı denetlenir; ``strict`` bülten toplamını da BOOK_SUM_BOUNDS ile sınar.
    """
    arr = np.asarray(odds, dtype=float)
    if not np.isfinite(arr).all() or np.any(arr <= 1.0):
        raise ValueError(f"All decimal odds must exceed 1.0, got {arr}.")
    if n_outcomes is not None or strict:
        problem = book_problem(arr, n_outcomes=n_outcomes, bounds=BOOK_SUM_BOUNDS if strict else (0.0, np.inf))
        if problem:
            raise ValueError(f"Geçersiz bülten {arr.tolist()}: {problem}.")

    inv = 1.0 / arr
    s = float(np.sum(inv))
    overround = s - 1.0

    # When odds already offer zero or negative vig, proportional scaling preserves order cleanly.
    if method == "multiplicative" or s <= 1.0 + 1e-12:
        return DevigResult(probabilities=inv / s, overround=overround, method=method, parameter=None)

    solvers = {
        "power": _solve_power,
        "odds_ratio": _solve_odds_ratio,
        "shin": _solve_shin,
        "goto": _solve_goto,
        "ensemble": _solve_ensemble,
    }
    if method not in solvers:
        raise ValueError(f"Unknown devigging method: {method}")

    probs, param = solvers[method](inv)
    return DevigResult(probabilities=probs, overround=overround, method=method, parameter=param)


def devig_batch(odds_matrix: np.ndarray, method: DevigMethod = "power") -> np.ndarray:
    """Vectorized/batch margin removal across an (N, K) matrix of decimal odds."""
    arr = np.asarray(odds_matrix, dtype=float)
    if arr.ndim != 2:
        raise ValueError("odds_matrix must be 2D of shape (N, K).")
    if not np.isfinite(arr).all() or np.any(arr <= 1.0):
        raise ValueError("All decimal odds must exceed 1.0.")
    if method == "multiplicative":
        inv = 1.0 / arr
        return inv / np.sum(inv, axis=1, keepdims=True)
    if method == "goto":
        inv = 1.0 / arr
        s = np.sum(inv, axis=1, keepdims=True)
        se = np.sqrt(np.maximum(1.0 - inv, 1e-15))
        step = np.maximum(s - 1.0, 0.0) / np.maximum(np.sum(se, axis=1, keepdims=True), 1e-15)
        probs = inv - step * se
        # Fast path when all rows have positive vig and strictly positive probabilities.
        clean = (s[:, 0] > 1.0 + 1e-12) & np.all(probs > 1e-9, axis=1)
        if np.all(clean):
            return probs / np.sum(probs, axis=1, keepdims=True)
        out = np.empty_like(probs)
        out[clean] = probs[clean] / np.sum(probs[clean], axis=1, keepdims=True)
        for idx in np.flatnonzero(~clean):
            out[idx] = devig(arr[idx], method="goto").probabilities
        return out
    return np.vstack([devig(row, method=method).probabilities for row in arr])


class _DevigModule(types.ModuleType):
    """ModuleType subclass delegating direct calls to ``devig(...)``."""

    def __call__(self, *args, **kwargs) -> DevigResult:
        return devig(*args, **kwargs)


_mod = sys.modules.get(__name__)
if _mod is not None and isinstance(_mod, types.ModuleType):
    _mod.__class__ = _DevigModule


