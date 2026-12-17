"""Fractional Kelly criterion, correlated portfolio optimization, and MacLean-Thorp-Ziemba risk metrics."""

from __future__ import annotations

import math
import warnings
from decimal import Decimal, ROUND_DOWN

import numpy as np
from scipy.optimize import minimize
from scipy.stats import norm
from quantfoot.strategy.bahis_miktari import GUN_TAVAN, SECIM_TAVAN


def kelly_fraction(
    prob: float,
    decimal_odds: float,
    multiplier: float = 0.25,
    max_stake: float = SECIM_TAVAN,
) -> float:
    """Compute capped fractional Kelly stake fraction for a single binary bet."""
    if not (all(math.isfinite(x) for x in (prob, decimal_odds, multiplier, max_stake))
            and 0 < prob <= 1 and decimal_odds > 1 and 0 <= multiplier <= 1 and 0 <= max_stake <= 1):
        return 0.0
    full = prob - (1.0 - prob) / (decimal_odds - 1.0)
    return float(min(multiplier * max(0.0, full), max_stake))


def baker_mchale_kelly_fraction(
    prob: float,
    decimal_odds: float,
    prob_std: float = 0.0,
    multiplier: float = 0.25,
    max_stake: float = SECIM_TAVAN,
) -> float:
    """Compute Baker & McHale (2013) parameter-uncertainty shrunken fractional Kelly stake."""
    if not (math.isfinite(prob_std) and 0 <= prob_std <= 1
            and math.isfinite(max_stake) and 0 <= max_stake <= 1):
        return 0.0
    base = kelly_fraction(prob, decimal_odds, multiplier=multiplier, max_stake=1.0)
    if base <= 0.0:
        return 0.0
    # Divide both uncertainty and edge by the odds before squaring to prevent overflow.
    edge = prob - 1.0 / decimal_odds
    if edge <= 0:
        return 0.0
    shrinkage = (edge / math.hypot(edge, prob_std)) ** 2
    return float(min(base * shrinkage, max_stake))


def maclean_doubling_before_halving(kelly_multiplier: float) -> dict[str, float]:
    """Return continuous-time capital growth and drawdown probabilities (MacLean, Thorp, Ziemba)."""
    if kelly_multiplier <= 0.0:
        raise ValueError("kelly_multiplier must be positive.")
    c = float(kelly_multiplier)
    rel_growth = c * (2.0 - c)
    if c >= 2.0:
        return {
            "kelly_multiplier": c,
            "relative_growth_rate": rel_growth,
            "prob_double_before_half": 0.0,
            "prob_ever_half_capital": 1.0,
        }
    a = (2.0 / c) - 1.0
    p_double = (2.0**a) / (2.0**a + 1.0)
    p_ever_half = 0.5**a
    return {
        "kelly_multiplier": c,
        "relative_growth_rate": float(rel_growth),
        "prob_double_before_half": float(p_double),
        "prob_ever_half_capital": float(p_ever_half),
    }


def _simulate_copula_returns(
    probs: np.ndarray,
    odds: np.ndarray,
    corr_matrix: np.ndarray,
    n_scenarios: int,
    seed: int,
) -> np.ndarray:
    """Simulate correlated binary bet net returns using a Gaussian copula with antithetic variates."""
    rng = np.random.default_rng(seed)
    n_bets = len(probs)
    half = max(n_scenarios // 2, 1)

    # Ensure PSD correlation matrix with small jitter if needed
    eig_min = float(np.min(np.linalg.eigvalsh(corr_matrix)))
    mat = corr_matrix.copy()
    if eig_min < 1e-6:
        mat += np.eye(n_bets) * (1e-6 - eig_min)

    z_half = rng.multivariate_normal(np.zeros(n_bets), mat, size=half)
    z = np.vstack([z_half, -z_half])
    thresholds = norm.ppf(np.clip(probs, 1e-6, 1.0 - 1e-6))
    wins = z <= thresholds[None, :]
    b = odds - 1.0
    return np.where(wins, b[None, :], -1.0)


def optimize_correlated_kelly(
    probs: np.ndarray | list[float],
    odds: np.ndarray | list[float],
    corr_matrix: np.ndarray | None = None,
    multiplier: float = 0.25,
    max_per_bet: float = SECIM_TAVAN,
    max_total: float = GUN_TAVAN,
    n_scenarios: int = 8000,
    seed: int = 42,
) -> dict[str, object]:
    """Solve simultaneous fractional Kelly allocation across correlated bets."""
    p_arr = np.asarray(probs, dtype=float)
    o_arr = np.asarray(odds, dtype=float)
    n = len(p_arr)
    if n == 0:
        return {"fractions": np.array([]), "full_kelly": np.array([]), "expected_log_growth": 0.0}
    if o_arr.shape != p_arr.shape:
        raise ValueError("probs and odds must have identical shapes.")

    if corr_matrix is None:
        # Bağımsızlık varsayımı aynı maçın bacaklarında payı şişirir (denetim Y4): çağıran korelasyonu vermeli.
        if n > 1:
            warnings.warn("optimize_correlated_kelly: korelasyon verilmedi, bahisler bağımsız sayılıyor",
                          RuntimeWarning, stacklevel=2)
        corr = np.eye(n, dtype=float)
    else:
        corr = np.asarray(corr_matrix, dtype=float)
        if corr.shape != (n, n):
            raise ValueError(f"corr_matrix must have shape ({n}, {n}).")

    # Zero out non-+EV bets before portfolio optimization
    ev = p_arr * o_arr - 1.0
    active = (ev > 0.0) & (o_arr > 1.0) & (p_arr > 0.0)
    if not np.any(active):
        zeros = np.zeros(n, dtype=float)
        return {"fractions": zeros, "full_kelly": zeros, "expected_log_growth": 0.0}

    idx = np.where(active)[0]
    p_sub = p_arr[idx]
    o_sub = o_arr[idx]
    corr_sub = corr[np.ix_(idx, idx)]

    returns = _simulate_copula_returns(p_sub, o_sub, corr_sub, n_scenarios=n_scenarios, seed=seed)
    m = len(idx)

    # Solve full Kelly portfolio with wealth >= 0.05 safety margin, then apply fractional multiplier.
    def _neg_log_growth(f: np.ndarray) -> float:
        wealth = 1.0 + returns @ f
        if np.any(wealth <= 1e-4):
            return 1e9 + float(np.sum(np.maximum(1e-4 - wealth, 0.0))) * 1e6
        return -float(np.mean(np.log(wealth)))

    bounds = [(0.0, 0.5) for _ in range(m)]
    constraints = ({"type": "ineq", "fun": lambda f: 0.95 - float(np.sum(f))},)
    init = np.minimum((p_sub * o_sub - 1.0) / (o_sub - 1.0), 0.15) / max(m, 1)

    res = minimize(_neg_log_growth, init, method="SLSQP", bounds=bounds, constraints=constraints, options={"ftol": 1e-9, "maxiter": 600})
    solved = bool(getattr(res, "success", False) and res.x is not None and np.all(np.isfinite(res.x)))
    if not solved:  # denetim O25: sessizce kaba başlangıca düşmek yerine söyle
        warnings.warn(f"optimize_correlated_kelly: eniyileme yakınsamadı ({getattr(res, 'message', '')}); "
                      "kaba Kelly başlangıcı kullanılıyor", RuntimeWarning, stacklevel=2)
    raw_x = res.x if solved else init
    f_full_sub = np.clip(raw_x, 0.0, 1.0)
    f_scaled_sub = np.minimum(multiplier * f_full_sub, max_per_bet)
    if float(np.sum(f_scaled_sub)) > max_total:
        f_scaled_sub *= max_total / float(np.sum(f_scaled_sub))

    full_kelly = np.zeros(n, dtype=float)
    fractions = np.zeros(n, dtype=float)
    full_kelly[idx] = f_full_sub
    fractions[idx] = f_scaled_sub

    wealth_final = 1.0 + returns @ f_scaled_sub
    growth = float(np.mean(np.log(np.maximum(wealth_final, 1e-9))))
    return {
        "fractions": fractions,
        "full_kelly": full_kelly,
        "expected_log_growth": growth,
        "optimizer_converged": solved,
    }


def leg_correlation(score_matrix: np.ndarray, payoff_signs: list[np.ndarray]) -> np.ndarray:
    """Aynı maçtaki bahis bacaklarının sonuç korelasyonu, skor tablosundan (denetim Y4).

    ``payoff_signs[i]`` her skor hücresi için bacağın yönü: +1 kazanır, −1 kaybeder, 0 iade, ±0,5 yarım (çeyrek
    çizgi). MS 1 ile 2,5 Üst gibi bacaklar sabit bir sayıyla değil, aynı skor dağılımından gelen gerçek ortak
    hareketleriyle eşlenir.
    """
    w = np.asarray(score_matrix, dtype=float)
    w = w / w.sum()
    k = len(payoff_signs)
    corr = np.eye(k)
    stats = []
    for g in payoff_signs:
        g = np.asarray(g, dtype=float)
        mu = float((w * g).sum())
        sd = float(np.sqrt(max((w * (g - mu) ** 2).sum(), 0.0)))
        stats.append((g, mu, sd))
    for i in range(k):
        for j in range(i + 1, k):
            gi, mi, si = stats[i]
            gj, mj, sj = stats[j]
            if si > 1e-12 and sj > 1e-12:
                c = float((w * (gi - mi) * (gj - mj)).sum() / (si * sj))
                corr[i, j] = corr[j, i] = float(np.clip(c, -0.999, 0.999))
    return corr


def payoff_sign_grid(shape: tuple[int, int], market: str, side: int | bool, line: float | None = None) -> np.ndarray:
    """Bir bacağın skor tablosu üzerindeki yönü (``leg_correlation`` girdisi).

    market: ``"1x2"`` (side 0/1/2), ``"ou"`` (side True = Üst; tam/yarım/çeyrek çizgi), ``"ah"`` (side True = ev;
    ev handikabı ``line``)."""
    h, a = np.indices(shape)
    if market == "1x2":
        out = [h > a, h == a, h < a][int(side)]
        return np.where(out, 1.0, -1.0)
    if line is None:
        raise ValueError("ou/ah için çizgi gerekir")
    frac = round(abs(float(line)) % 1.0, 4)
    subs = (float(line) - 0.25, float(line) + 0.25) if np.isclose(frac, 0.25) or np.isclose(frac, 0.75) else (float(line),)
    sign = np.zeros(shape)
    for sub in subs:
        if market == "ou":
            m = (h + a) - sub
            m = m if side else -m
        elif market == "ah":
            m = (h - a) + sub
            m = m if side else -m
        else:
            raise ValueError(market)
        sign += (np.sign(np.where(np.abs(m) < 1e-9, 0.0, m))) / len(subs)
    return sign


def adaptive_kelly_stake(
    prob: float,
    decimal_odds: float,
    *,
    bankroll: float = 1000.0,
    peak_bankroll: float | None = None,
    daily_pnl: float = 0.0,
    weekly_pnl: float = 0.0,
    daily_exposure: float = 0.0,
    prob_std: float = 0.02,
    base_multiplier: float = 0.25,
    max_per_bet: float = SECIM_TAVAN,
    max_daily_exposure: float = 0.10,
    daily_loss_limit: float = 0.05,
    weekly_loss_limit: float = 0.12,
    drawdown_halt: float = 0.25,
    min_drawdown_scale: float = 0.25,
) -> dict[str, object]:
    """Adaptive drawdown-throttled Baker-McHale Kelly staking with daily/weekly loss circuit breakers.

    Implements Roadmap P3-15 (Uhrín et al. 2021; Long 2026):
      1. Halts betting immediately (``stake_fraction = 0.0``) if daily loss exceeds
         ``daily_loss_limit`` (default 5%), weekly loss exceeds ``weekly_loss_limit`` (12%),
         or peak-to-trough drawdown reaches ``drawdown_halt`` (25%).
      2. Smoothly scales the fractional Kelly multiplier down as drawdown grows, down to
         ``min_drawdown_scale`` of ``base_multiplier``.
      3. Applies Baker-McHale parameter-uncertainty shrinkage (``prob_std``) and enforces
         remaining daily exposure budget ``max_daily_exposure - daily_exposure``.
    """
    values = (prob, decimal_odds, bankroll, daily_pnl, weekly_pnl, daily_exposure, prob_std,
              base_multiplier, max_per_bet, max_daily_exposure, daily_loss_limit,
              weekly_loss_limit, drawdown_halt, min_drawdown_scale)
    fractions = (daily_exposure, prob_std, base_multiplier, max_per_bet, max_daily_exposure,
                 daily_loss_limit, weekly_loss_limit, drawdown_halt, min_drawdown_scale)
    if not (all(math.isfinite(x) for x in values)
            and 0 <= prob <= 1 and decimal_odds > 1
            and all(0 <= x <= 1 for x in fractions)
            and (peak_bankroll is None or (math.isfinite(peak_bankroll) and peak_bankroll >= 0))):
        return {"allowed": False, "reason": "geçersiz kasa veya risk girdisi",
                "stake_fraction": 0.0, "stake_amount": 0.0, "effective_multiplier": 0.0, "drawdown": 0.0}

    b_now = max(0.0, float(bankroll))
    b_peak = max(b_now, float(peak_bankroll)) if peak_bankroll is not None else b_now
    if b_now <= 0.0:
        return {
            "allowed": False,
            "reason": "kasa tükendi",
            "stake_fraction": 0.0,
            "stake_amount": 0.0,
            "effective_multiplier": 0.0,
            "drawdown": 1.0,
        }

    drawdown = max(0.0, (b_peak - b_now) / b_peak) if b_peak > 0.0 else 0.0
    daily_loss_frac = max(0.0, -float(daily_pnl) / b_now)
    weekly_loss_frac = max(0.0, -float(weekly_pnl) / b_now)
    rem_daily_exp = max(0.0, float(max_daily_exposure) - max(0.0, float(daily_exposure)))

    if daily_loss_frac >= float(daily_loss_limit) - 1e-12:
        return {
            "allowed": False,
            "reason": f"günlük kayıp limiti aşıldı ({daily_loss_frac * 100:.1f}% >= {daily_loss_limit * 100:.1f}%)",
            "stake_fraction": 0.0,
            "stake_amount": 0.0,
            "effective_multiplier": 0.0,
            "drawdown": round(drawdown, 5),
        }
    if weekly_loss_frac >= float(weekly_loss_limit) - 1e-12:
        return {
            "allowed": False,
            "reason": f"haftalık kayıp limiti aşıldı ({weekly_loss_frac * 100:.1f}% >= {weekly_loss_limit * 100:.1f}%)",
            "stake_fraction": 0.0,
            "stake_amount": 0.0,
            "effective_multiplier": 0.0,
            "drawdown": round(drawdown, 5),
        }
    if drawdown >= float(drawdown_halt) - 1e-12:
        return {
            "allowed": False,
            "reason": f"maksimum düşüş (drawdown) durdurucusu tetiklendi ({drawdown * 100:.1f}% >= {drawdown_halt * 100:.1f}%)",
            "stake_fraction": 0.0,
            "stake_amount": 0.0,
            "effective_multiplier": 0.0,
            "drawdown": round(drawdown, 5),
        }
    if rem_daily_exp <= 1e-9:
        return {
            "allowed": False,
            "reason": "günlük toplam risk tavanı doldu",
            "stake_fraction": 0.0,
            "stake_amount": 0.0,
            "effective_multiplier": 0.0,
            "drawdown": round(drawdown, 5),
        }

    dd_scale = max(float(min_drawdown_scale), 1.0 - drawdown / max(float(drawdown_halt), 1e-6))
    eff_mult = float(base_multiplier) * dd_scale
    cap = min(float(max_per_bet), rem_daily_exp)
    frac = baker_mchale_kelly_fraction(
        prob,
        decimal_odds,
        prob_std=prob_std,
        multiplier=eff_mult,
        max_stake=cap,
    )
    stake_amount = float((Decimal(str(b_now)) * Decimal(str(frac)) * 100).to_integral_value(rounding=ROUND_DOWN) / 100)
    if stake_amount <= 0.0:
        return {
            "allowed": False,
            "reason": "pozitif beklenen değer yok (EV <= 0)" if frac <= 0 else "tutar 0,01 altında",
            "stake_fraction": 0.0,
            "stake_amount": 0.0,
            "effective_multiplier": round(eff_mult, 5),
            "drawdown": round(drawdown, 5),
        }
    return {
        "allowed": True,
        "reason": "uygun",
        "stake_fraction": stake_amount / b_now,
        "stake_amount": stake_amount,
        "effective_multiplier": round(eff_mult, 5),
        "drawdown": round(drawdown, 5),
    }
