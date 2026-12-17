"""Overdispersed bivariate tail-goal pricing for high-total (5.5+ / 6+ goals) research."""

from __future__ import annotations

from dataclasses import dataclass
import logging
from typing import Iterable, Sequence

import numpy as np
from scipy.optimize import brentq, minimize
from scipy.linalg import eigh_tridiagonal
from scipy.special import gammaln


# Under 0.05 percentage points; more error is not an eligible live fit.
MARKET_RESIDUAL_LIMIT = 5e-4
log = logging.getLogger(__name__)


class MarketConstraintError(ValueError):
    """Reference probabilities cannot be represented by a trustworthy joint."""

# Regime parameters: (token, (com_nu, alpha_nb, shared_kappa))
# Every club league uses CLUB_REGIME. International / youth / friendly competitions keep Gamma-Poisson
# overdispersion (scripts/kuyruk_rejim_olcumu.py measures it against CLUB_REGIME on the archive).
_DEFAULT_LEAGUE_REGIMES: tuple[tuple[str, tuple[float, float, float]], ...] = (
    ("fifa.world.u17", (1.00, 0.12, 0.09)),
    ("uefa.euro.u19", (1.00, 0.12, 0.09)),
    ("uefa.euro.u17", (1.00, 0.12, 0.09)),
    ("uefa.euro_u21", (1.00, 0.10, 0.08)),
    ("fifa.friendly_u21", (1.00, 0.11, 0.08)),
    ("u21", (1.00, 0.11, 0.08)),
    ("u19", (1.00, 0.12, 0.09)),
    ("u17", (1.00, 0.12, 0.09)),
    ("concacaf", (1.00, 0.08, 0.07)),
    ("fifa.friendly", (1.00, 0.09, 0.07)),
    ("copa_del_rey", (1.00, 0.08, 0.06)),
    ("uefa.nations", (1.00, 0.06, 0.05)),
    ("caf.", (1.00, 0.07, 0.06)),
    # Club-league exceptions (bra.1, per.1, col., bol., ind.2 COM-Poisson nu 1.05-1.10; eng.trophy / isthmian /
    # nonleague / nifl / tur.3) removed Dec 2026: on archive scores with walk-forward team ratings each was worse
    # than CLUB_REGIME or untestable (per.1 -0.0056, col. -0.0046, bol. -0.0065, ind.2 -0.0070, eng.trophy -0.0064
    # log-lik per match, 95 % CIs below zero; bra.1 -0.0028, CI spans zero). "bol." also caught the CONMEBOL cups.
    # The international / youth overdispersion above beat CLUB_REGIME by more than the same params do on club
    # leagues (u21 +0.037, caf +0.022 vs club control +0.007..+0.012), so it stays.
    # The v7 "Nov 19 post-mortem" regimes (uae./qat./aus./usa./afc.cup/svk.cup/svn.cup/jor.cup open-tempo and
    # egy./alg./irn./zam. defensive) were fitted and verified on the same day's matches -> removed in Nov 2026.
)
# Club regime re-calibrated on market-anchored FT derivative markets (calibration 2019-22, test 2022+,
# 6,000 matches): nu=1.0 / rho=-0.03 beat the earlier nu=1.10 / rho=-0.07 on every market line
# (total log-loss 4.611 -> 4.554; KG Var mean 48.1% -> 51.3% vs 52.8% observed).
# See reports/research/regime_calibration.md.
CLUB_REGIME: tuple[float, float, float] = (1.00, 0.00, 0.00)
DEFAULT_RHO: float = -0.03
# v7.1 (141e724) high-total Dixon-Coles taper — OFF. Archive test (77,519 matches 2016+, market-anchored, pure
# out-of-sample): it made KG Var significantly worse (log-loss +0.0000159 overall, +0.0000475 when expected total
# > 2.8, both 95 % CIs above zero) and did not significantly help 3.5 Üst / 0-0 / 1-1. Kept as a flag for research.
# reports/research/pazar_kalibrasyonu.md, 22 Nov audit.
HIGH_TOTAL_RHO_TAPER: bool = False
# KL weight of a quoted BTTS probability in fit_tail_rates_from_markets (neutral pre-v7 value).
BTTS_FIT_WEIGHT: float = 2.0
_CLUB_CODES: frozenset[str] = frozenset(
    {"e0", "e1", "e2", "e3", "ec", "sp1", "sp2", "d1", "d2", "i1", "i2", "f1", "f2", "t1", "n1", "p1", "b1", "sc0", "sc1", "sc2", "sc3"}
)


@dataclass(frozen=True)
class TailGoalSummary:
    """Summary probabilities for extreme total-goal events derived from a score matrix."""

    expected_total: float
    variance_total: float
    expected_home: float
    expected_away: float
    p_home: float
    p_draw: float
    p_away: float
    p_btts: float
    p_4plus: float
    p_5plus: float
    p_6plus: float
    p_7plus: float
    fair_odds_6plus: float
    top_6plus_scorelines: tuple[tuple[str, float], ...]


def league_tail_regime(league_slug: str | None) -> tuple[float, float, float]:
    """Return calibrated (com_nu, alpha_nb, shared_kappa) for a competition regime."""
    if not league_slug:
        return CLUB_REGIME
    slug = league_slug.lower()
    if slug in _CLUB_CODES:
        return CLUB_REGIME
    for token, params in _DEFAULT_LEAGUE_REGIMES:
        if token in slug:
            return params
    return CLUB_REGIME


def league_tail_params(league_slug: str | None) -> tuple[float, float]:
    """Return calibrated (alpha_nb, shared_kappa) dispersion parameters for a competition."""
    _, alpha_nb, shared_kappa = league_tail_regime(league_slug)
    return (alpha_nb, shared_kappa)


def com_poisson_pmf(mu: float, nu: float = 1.0, max_goals: int = 14) -> np.ndarray:
    """Mean-calibrated Conway-Maxwell-Poisson PMF over 0..max_goals (nu>1 underdispersed)."""
    goals = np.arange(max_goals + 1, dtype=float)
    if mu <= 0.0:
        out = np.zeros_like(goals)
        out[0] = 1.0
        return out
    if abs(nu - 1.0) < 1e-6:
        return _poisson_pmf(mu, goals)

    fact = gammaln(goals + 1.0)
    target = float(min(mu, max_goals - 0.1))
    lo, hi = -8.0, 6.0
    # 60 halvings of [-8, 6] reach float precision; 24 left the pmf piecewise-constant at ~1e-6,
    # which gave finite-difference optimisers a zero gradient (fits silently stayed at their start).
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        lp = goals * mid - nu * fact
        lp -= lp.max()
        p = np.exp(lp)
        p /= p.sum()
        if float(np.sum(goals * p)) < target:
            lo = mid
        else:
            hi = mid
    mid = 0.5 * (lo + hi)
    lp = goals * mid - nu * fact
    lp -= lp.max()
    p = np.exp(lp)
    return p / p.sum()


def _poisson_pmf(lam: float, goals: np.ndarray) -> np.ndarray:
    """Evaluate numerically stable Poisson PMF over an integer goal grid."""
    if lam <= 0.0:
        out = np.zeros_like(goals, dtype=float)
        out[0] = 1.0
        return out
    log_p = goals * np.log(lam) - lam - gammaln(goals + 1.0)
    return np.exp(log_p)


def _neg_binom_pmf(mu: float, alpha: float, goals: np.ndarray) -> np.ndarray:
    """Evaluate mean-parameterized Negative Binomial PMF (Var = mu + alpha * mu^2)."""
    if mu <= 0.0:
        out = np.zeros_like(goals, dtype=float)
        out[0] = 1.0
        return out
    if alpha <= 1e-8:
        return _poisson_pmf(mu, goals)

    r = 1.0 / alpha
    log_p = (
        gammaln(goals + r)
        - gammaln(r)
        - gammaln(goals + 1.0)
        + r * np.log(r / (r + mu))
        + goals * np.log(mu / (r + mu))
    )
    return np.exp(log_p)


def _apply_dixon_coles_low_scores(
    matrix: np.ndarray, mu_h: float, mu_a: float, rho: float
) -> np.ndarray:
    """Apply safe Dixon-Coles low-score dependence on (0,0), (1,0), (0,1), (1,1)."""
    if abs(rho) < 1e-9 or matrix.shape[0] < 2 or matrix.shape[1] < 2:
        return matrix
    # Keep multiplier safely positive even at extreme blowout rates.
    lam_prod = max(mu_h * mu_a, 1e-6)
    safe_rho = float(np.clip(rho, -0.95 / max(1.0, lam_prod), 0.95))
    adjusted = matrix.copy()
    adjusted[0, 0] *= max(0.05, 1.0 - lam_prod * safe_rho)
    adjusted[1, 0] *= max(0.05, 1.0 + mu_a * safe_rho)
    adjusted[0, 1] *= max(0.05, 1.0 + mu_h * safe_rho)
    adjusted[1, 1] *= max(0.05, 1.0 - safe_rho)
    total = float(adjusted.sum())
    return adjusted / total if total > 0.0 else matrix


def _marginal_pmf(mu: float, alpha_nb: float, com_nu: float, goals: np.ndarray) -> np.ndarray:
    """Evaluate marginal count PMF selecting Negative Binomial, COM-Poisson, or Poisson."""
    if alpha_nb > 1e-8:
        return _neg_binom_pmf(mu, alpha_nb, goals)
    if abs(com_nu - 1.0) > 1e-6:
        return com_poisson_pmf(mu, nu=com_nu, max_goals=int(goals[-1]))
    return _poisson_pmf(mu, goals)


def _gamma_scale_quadrature(kappa: float, n: int = 16) -> tuple[np.ndarray, np.ndarray]:
    """Normalized Gamma quadrature without computing an overflowing Gamma(shape)."""
    j = np.arange(1, n, dtype=float)
    nodes, vectors = eigh_tridiagonal(1.0 + 2.0 * kappa * np.arange(n),
                                     np.sqrt(j * kappa * (1.0 + (j - 1.0) * kappa)))
    return nodes, vectors[0, :] ** 2


def negative_binomial_score_matrix(
    mu_h: float,
    mu_a: float,
    alpha_nb: float = 0.10,
    rho: float = DEFAULT_RHO,
    shared_kappa: float = 0.10,
    max_goals: int = 14,
    com_nu: float = 1.0,
    *,
    high_total_rho_taper: bool | None = None,
) -> np.ndarray:
    """Build a (max_goals+1)x(max_goals+1) regime-calibrated bivariate goal score matrix.

    Combines team-level dispersion (Negative Binomial ``alpha_nb`` or COM-Poisson
    ``com_nu``) with a shared match-tempo Gamma factor (``shared_kappa``) integrated
    via generalized Gauss-Laguerre quadrature, plus Dixon-Coles low-score ``rho``.
    """
    mu_h = float(max(mu_h, 1e-4))
    mu_a = float(max(mu_a, 1e-4))
    goals = np.arange(max_goals + 1, dtype=float)

    if shared_kappa <= 1e-6:
        mat = np.outer(
            _marginal_pmf(mu_h, alpha_nb, com_nu, goals),
            _marginal_pmf(mu_a, alpha_nb, com_nu, goals),
        )
    else:
        scale_factors, norm_weights = _gamma_scale_quadrature(float(shared_kappa))
        mat = np.zeros((max_goals + 1, max_goals + 1), dtype=float)
        for s_val, w_val in zip(scale_factors, norm_weights):
            pmf_h = _marginal_pmf(mu_h * float(s_val), alpha_nb, com_nu, goals)
            pmf_a = _marginal_pmf(mu_a * float(s_val), alpha_nb, com_nu, goals)
            mat += float(w_val) * np.outer(pmf_h, pmf_a)

    total = float(mat.sum())
    if total > 0.0:
        mat /= total
    # Taper Dixon-Coles low-score (0-0 / 1-1) adjustment smoothly on high-total shootouts (tot > 2.8)
    # so 3.5-4.5 xG matches do not artificially elevate 1-1 / 0-0 above true shootout scorelines.
    tot_mu = mu_h + mu_a
    taper = HIGH_TOTAL_RHO_TAPER if high_total_rho_taper is None else high_total_rho_taper
    eff_rho = float(rho * np.exp(-max(0.0, tot_mu - 2.8) / 1.2)) if taper else float(rho)
    return _apply_dixon_coles_low_scores(mat, mu_h, mu_a, eff_rho)


regime_score_matrix = negative_binomial_score_matrix


def matrix_over_probability(score_matrix: np.ndarray, line: float) -> float:
    """Compute push-excluded Over probability for an arbitrary O/U goal line."""
    return matrix_over_split(score_matrix, line)[0]


def matrix_over_split(score_matrix: np.ndarray, line: float) -> tuple[float, float]:
    """Push-excluded Over probability and the share of the stake that is settled (not refunded).

    On a whole line (e.g. 3.0) a total of exactly 3 refunds the stake; on a quarter line (3.25) half of it.
    The expected return per unit stake is ``settled * (p_over * odds - 1)``: using the push-excluded probability
    alone overstates EV by ``1 / settled`` (denetim O23).
    """
    n_h, n_a = score_matrix.shape
    h_idx, a_idx = np.indices((n_h, n_a))
    tot = h_idx + a_idx

    frac = round(line % 1.0, 2)
    sublines = (line - .25, line + .25) if frac in (.25, .75) else (line,)
    # Pool the two half-stakes before conditioning out pushes. Averaging
    # already conditioned shares is biased when only one sub-line can push.
    win = sum(float(score_matrix[tot > subline + 1e-9].sum()) for subline in sublines)
    loss = sum(float(score_matrix[tot < subline - 1e-9].sum()) for subline in sublines)
    p_over = float(np.clip(win / max(win + loss, 1e-12), 0.0, 1.0))
    settled = float(np.clip((win + loss) / (len(sublines) * max(float(score_matrix.sum()), 1e-12)), 0.0, 1.0))
    return p_over, settled


def _ah_payoff_weights(n_h: int, n_a: int, ah_line: float) -> tuple[np.ndarray, np.ndarray]:
    """Return per-scoreline (home_win_weight, away_win_weight) for any whole/half/quarter AH line.

    For quarter lines (e.g. ``-0.25``, ``-0.75``, ``+1.25``), the stake splits 50/50 across
    ``ah_line - 0.25`` and ``ah_line + 0.25``, yielding weights in ``{0.0, 0.5, 1.0}``.
    Exact zero-EV fair decimal odds satisfy ``p_home = E[w_home] / (E[w_home] + E[w_away])``.
    """
    h_idx, a_idx = np.indices((n_h, n_a))
    diff = h_idx - a_idx
    frac = round(abs(float(ah_line)) % 1.0, 4)
    if np.isclose(frac, 0.25) or np.isclose(frac, 0.75):
        sub_lines = ((float(ah_line) - 0.25, 0.5), (float(ah_line) + 0.25, 0.5))
    else:
        sub_lines = ((float(ah_line), 1.0),)

    w_home = np.zeros((n_h, n_a), dtype=float)
    w_away = np.zeros((n_h, n_a), dtype=float)
    for sub_l, stake_w in sub_lines:
        margin = diff + sub_l
        w_home += stake_w * (margin > 1e-9)
        w_away += stake_w * (margin < -1e-9)
    return w_home, w_away


def matrix_ah_outcomes(score_matrix: np.ndarray, ah_line: float) -> dict[str, float]:
    """Compute exact full-win, half-win, push, half-loss, loss and zero-EV home share on an AH line."""
    mat = np.asarray(score_matrix, dtype=float)
    total = float(mat.sum())
    if total > 0.0:
        mat = mat / total
    w_home, w_away = _ah_payoff_weights(mat.shape[0], mat.shape[1], ah_line)
    p_win = float(mat[np.isclose(w_home, 1.0)].sum())
    p_half_win = float(mat[np.isclose(w_home, 0.5)].sum())
    p_loss = float(mat[np.isclose(w_away, 1.0)].sum())
    p_half_loss = float(mat[np.isclose(w_away, 0.5)].sum())
    p_push = float(mat[np.isclose(w_home, 0.0) & np.isclose(w_away, 0.0)].sum())
    e_home = float(np.sum(mat * w_home))
    e_away = float(np.sum(mat * w_away))
    denom = max(e_home + e_away, 1e-12)
    return {
        "win": p_win,
        "half_win": p_half_win,
        "push": p_push,
        "half_loss": p_half_loss,
        "loss": p_loss,
        "fair_home_share": float(np.clip(e_home / denom, 0.0, 1.0)),
    }


def matrix_ah_home_win_share(score_matrix: np.ndarray, ah_line: float) -> float:
    """Compute exact zero-EV home-cover share on Asian Handicap line ``ah_line`` (whole, half, or quarter)."""
    mat = np.asarray(score_matrix, dtype=float)
    w_home, w_away = _ah_payoff_weights(mat.shape[0], mat.shape[1], ah_line)
    e_home = float(np.sum(mat * w_home))
    e_away = float(np.sum(mat * w_away))
    denom = max(e_home + e_away, 1e-12)
    return float(np.clip(e_home / denom, 0.0, 1.0))


def matrix_1x2(score_matrix: np.ndarray) -> np.ndarray:
    """Return (P(H), P(D), P(A)) directly from an arbitrary score matrix."""
    p_draw = float(np.trace(score_matrix))
    # Row index h > col index a (home wins) lies in the lower triangle.
    p_home = float(np.tril(score_matrix, k=-1).sum())
    p_away = float(np.triu(score_matrix, k=1).sum())
    probs = np.array([p_home, p_draw, p_away], dtype=float)
    s = float(probs.sum())
    return probs / s if s > 0.0 else np.array([1.0 / 3.0, 1.0 / 3.0, 1.0 / 3.0])


def fit_tail_rates_from_markets(
    p_1x2: Sequence[float] | None = None,
    ou_line: float | None = None,
    p_over: float | None = None,
    ah_line: float | None = None,
    p_ah_home: float | None = None,
    p_btts: float | None = None,
    ou_lines: Iterable[tuple[float, float]] | None = None,
    ah_lines: Iterable[tuple[float, float]] | None = None,
    seed_rates: tuple[float, float] = (1.4, 1.1),
    alpha_nb: float = 0.10,
    rho: float = DEFAULT_RHO,
    shared_kappa: float = 0.10,
    max_goals: int = 14,
    fund_weight: float = 0.15,
    com_nu: float = 1.0,
    *,
    high_total_rho_taper: bool | None = None,
) -> tuple[float, float, np.ndarray]:
    """Fit overdispersed scoring rates (mu_h, mu_a) jointly against live markets and seed prior."""
    seed_h = float(np.clip(seed_rates[0], 0.08, 7.5))
    seed_a = float(np.clip(seed_rates[1], 0.08, 7.5))

    ou_constraints: list[tuple[float, float]] = []
    if ou_lines is not None:
        for line, prob in ou_lines:
            if line is not None and prob is not None and 0.01 < float(prob) < 0.99:
                ou_constraints.append((float(line), float(prob)))
    if ou_line is not None and p_over is not None and 0.01 < float(p_over) < 0.99:
        pair = (float(ou_line), float(p_over))
        if pair not in ou_constraints:
            ou_constraints.append(pair)

    ah_constraints: list[tuple[float, float]] = []
    if ah_lines is not None:
        for line, prob in ah_lines:
            if line is not None and prob is not None and 0.01 < float(prob) < 0.99:
                ah_constraints.append((float(line), float(prob)))
    if ah_line is not None and p_ah_home is not None and 0.01 < float(p_ah_home) < 0.99:
        pair = (float(ah_line), float(p_ah_home))
        if pair not in ah_constraints:
            ah_constraints.append(pair)

    p1x2_arr: np.ndarray | None = None
    if p_1x2 is not None and len(p_1x2) == 3:
        raw = np.clip(np.asarray(p_1x2, dtype=float), 1e-4, 1.0)
        p1x2_arr = raw / raw.sum()

    has_ou_or_ah = bool(ou_constraints) or bool(ah_constraints)
    # Keep total-goal regularization lighter when O/U lines already anchor the total,
    # stronger when only 1X2 is priced without a total market.
    prior_w = float(fund_weight) * (0.45 if has_ou_or_ah else 1.25)

    def _loss(theta: np.ndarray) -> float:
        mu_h = float(np.exp(theta[0]))
        mu_a = float(np.exp(theta[1]))
        mat = negative_binomial_score_matrix(
            mu_h,
            mu_a,
            alpha_nb=alpha_nb,
            rho=rho,
            shared_kappa=shared_kappa,
            max_goals=max_goals,
            com_nu=com_nu,
            high_total_rho_taper=high_total_rho_taper,
        )
        loss_val = 0.0

        if p1x2_arr is not None:
            m_1x2 = np.clip(matrix_1x2(mat), 1e-6, 1.0)
            loss_val += 3.5 * float(np.sum(p1x2_arr * np.log(p1x2_arr / m_1x2)))

        for line, target_over in ou_constraints:
            m_over = float(np.clip(matrix_over_probability(mat, line), 1e-6, 1.0 - 1e-6))
            t_ov = float(np.clip(target_over, 1e-6, 1.0 - 1e-6))
            kl = t_ov * np.log(t_ov / m_over) + (1.0 - t_ov) * np.log((1.0 - t_ov) / (1.0 - m_over))
            loss_val += 5.0 * float(kl)

        for line_ah, target_ah in ah_constraints:
            m_ah = float(np.clip(matrix_ah_home_win_share(mat, line_ah), 1e-6, 1.0 - 1e-6))
            t_ah = float(np.clip(target_ah, 1e-6, 1.0 - 1e-6))
            kl_ah = t_ah * np.log(t_ah / m_ah) + (1.0 - t_ah) * np.log((1.0 - t_ah) / (1.0 - m_ah))
            loss_val += 4.5 * float(kl_ah)

        if p_btts is not None:
            m_btts = float(np.clip(mat[1:, 1:].sum(), 1e-6, 1.0 - 1e-6))
            t_btts = float(np.clip(float(p_btts), 1e-6, 1.0 - 1e-6))
            kl_b = t_btts * np.log(t_btts / m_btts) + (1.0 - t_btts) * np.log(
                (1.0 - t_btts) / (1.0 - m_btts)
            )
            # Neutral weight (pre-v7). The v7 "blowout BTTS anchor" (2.5 / 4.5 when max 1X2 >= 0.72, commit 7cb38ea)
            # was tuned and "verified" on the same day's 19 Nov results only; the archive has no BTTS prices, so it
            # cannot be walk-forward tested -> reverted (docs/research/deneysel_kod.md, 22 Nov audit).
            loss_val += BTTS_FIT_WEIGHT * float(kl_b)

        # Log-space regularization toward domain-calibrated seed rates.
        loss_val += prior_w * (
            (theta[0] - np.log(seed_h)) ** 2 + (theta[1] - np.log(seed_a)) ** 2
        )
        return loss_val

    if p1x2_arr is None and not ou_constraints and not ah_constraints and p_btts is None:
        mat = negative_binomial_score_matrix(
            seed_h,
            seed_a,
            alpha_nb=alpha_nb,
            rho=rho,
            shared_kappa=shared_kappa,
            max_goals=max_goals,
            com_nu=com_nu,
            high_total_rho_taper=high_total_rho_taper,
        )
        return seed_h, seed_a, mat

    # Smart initialization if a main O/U line and 1X2 exist.
    init_h, init_a = seed_h, seed_a
    if ou_constraints and p1x2_arr is not None:
        highest_line, highest_over = max(ou_constraints, key=lambda x: x[0])
        approx_tot = max(0.8, highest_line + (highest_over - 0.5) * 1.4)
        home_share = float(np.clip(p1x2_arr[0] + 0.5 * p1x2_arr[1], 0.08, 0.92))
        init_h = max(0.10, approx_tot * home_share)
        init_a = max(0.10, approx_tot * (1.0 - home_share))

    x0 = np.log([init_h, init_a])
    bounds = [(np.log(0.05), np.log(9.5)), (np.log(0.05), np.log(9.5))]
    res = minimize(_loss, x0=x0, method="L-BFGS-B", bounds=bounds, options={"eps": 1e-6})
    mu_h = float(np.exp(res.x[0]))
    mu_a = float(np.exp(res.x[1]))
    final_mat = negative_binomial_score_matrix(
        mu_h,
        mu_a,
        alpha_nb=alpha_nb,
        rho=rho,
        shared_kappa=shared_kappa,
        max_goals=max_goals,
        com_nu=com_nu,
        high_total_rho_taper=high_total_rho_taper,
    )
    return mu_h, mu_a, final_mat


def summarize_tail_goals(score_matrix: np.ndarray, top_k: int = 5) -> TailGoalSummary:
    """Extract total-goal moments and exact extreme tail probabilities (>=4, >=5, >=6, >=7)."""
    n_h, n_a = score_matrix.shape
    h_idx, a_idx = np.indices((n_h, n_a))
    tot = h_idx + a_idx

    e_home = float(np.sum(h_idx * score_matrix))
    e_away = float(np.sum(a_idx * score_matrix))
    e_tot = float(np.sum(tot * score_matrix))
    e_tot2 = float(np.sum((tot**2) * score_matrix))
    var_tot = max(0.0, e_tot2 - e_tot**2)

    p1x2 = matrix_1x2(score_matrix)
    p_btts = float(score_matrix[1:, 1:].sum()) if n_h > 1 and n_a > 1 else 0.0

    p_4plus = float(score_matrix[tot >= 4].sum())
    p_5plus = float(score_matrix[tot >= 5].sum())
    p_6plus = float(score_matrix[tot >= 6].sum())
    p_7plus = float(score_matrix[tot >= 7].sum())
    fair_odds_6plus = 1.0 / p_6plus if p_6plus > 1e-6 else float("inf")

    mask = tot >= 6
    cand_coords = np.argwhere(mask)
    ranked = sorted(
        ((f"{int(h)}-{int(a)}", float(score_matrix[h, a])) for h, a in cand_coords),
        key=lambda item: item[1],
        reverse=True,
    )

    return TailGoalSummary(
        expected_total=e_tot,
        variance_total=var_tot,
        expected_home=e_home,
        expected_away=e_away,
        p_home=float(p1x2[0]),
        p_draw=float(p1x2[1]),
        p_away=float(p1x2[2]),
        p_btts=p_btts,
        p_4plus=p_4plus,
        p_5plus=p_5plus,
        p_6plus=p_6plus,
        p_7plus=p_7plus,
        fair_odds_6plus=fair_odds_6plus,
        top_6plus_scorelines=tuple(ranked[:top_k]),
    )


def _apply_ah_projection(
    mat: np.ndarray,
    w_home: np.ndarray,
    w_away: np.ndarray,
    target_home: float,
) -> np.ndarray:
    """Minimum-KL I-projection of ``mat`` onto exact zero-EV Asian Handicap share ``target_home``.

    Solves ``sum(mat * exp(eta * g) * g) = 0`` where ``g = (1 - p) * w_home - p * w_away``.
    For half/whole lines where ``w_home`` and ``w_away`` are disjoint binary masks, this reduces
    to exact closed-form conditional rescaling within the non-push mass.
    """
    is_binary = bool(np.all((w_home == 0.0) | (w_home == 1.0)) and np.all((w_away == 0.0) | (w_away == 1.0)))
    if is_binary:
        m_h = w_home > 0.5
        m_a = w_away > 0.5
        cur_h = float(mat[m_h].sum())
        cur_a = float(mat[m_a].sum())
        non_push = cur_h + cur_a
        if cur_h > 1e-15 and cur_a > 1e-15 and non_push > 1e-15:
            mat[m_h] *= (target_home * non_push) / cur_h
            mat[m_a] *= ((1.0 - target_home) * non_push) / cur_a
        return mat

    # Quarter-line exact exponential tilt: E_Q[g] = 0 where g = (1 - p) * w_home - p * w_away.
    g = (1.0 - target_home) * w_home - target_home * w_away

    def _moment(eta: float) -> float:
        scaled = eta * g
        shift = float(np.max(scaled))
        weights = mat * np.exp(scaled - shift)
        return float(np.sum(weights * g))

    if abs(_moment(0.0)) < 1e-12:
        return mat
    lo, hi = -8.0, 8.0
    if _moment(lo) * _moment(hi) > 0.0:
        return mat
    eta_opt = float(brentq(_moment, lo, hi, xtol=1e-11, maxiter=60))
    scaled = eta_opt * g
    mat = mat * np.exp(scaled - float(np.max(scaled)))
    return mat / float(mat.sum())


def rake_score_matrix_to_markets(
    score_matrix: np.ndarray,
    p_1x2: Sequence[float] | None = None,
    ou_lines: Iterable[tuple[float, float]] | None = None,
    p_btts: float | None = None,
    ah_lines: Iterable[tuple[float, float]] | None = None,
    max_iter: int = 200,
    tol: float = 1e-10,
    margin_tilt: float = 0.0,
    *,
    strict: bool = False,
) -> np.ndarray:
    """Approximate minimum-KL adjustment to the supplied constraints.

    If strict, raise MarketConstraintError when eligible live residual stays above 0.05 pp; otherwise log a warning.

    A two-parameter goal model (mu_h, mu_a) cannot hit three market facts at once (1X2 has two degrees of freedom,
    each O/U line one more), so every derived market inherited the misfit — on 77,503 archive matches the joint's
    draw probability sat 0.8 pp under the devigged 1X2 draw and 1-1 / 2-2 / 'MS 0 & KG Var' / KG Var were all
    under-predicted (reports/research/bahis_aileleri_kalibrasyon_ham.json). Iterative proportional fitting over
    the constraint partitions (H/D/A cells, total > line vs below, both-score vs not, and Asian Handicap goal-margin
    payoffs) is the I-projection of the model onto the matrices that agree with the market: it keeps the model's
    within-class shape and changes it only as much as the quotes require. Whole-goal O/U lines are skipped (push cells
    belong to neither side). When ``p_1x2`` is already supplied, redundant AH lines with ``|line| <= 0.5`` (already
    uniquely pinned by 1X2) are skipped to prevent cross-book oscillation, while ``|line| >= 0.75`` pins exact
    multi-goal margin probabilities (``Hnd(-1)``, ``Hnd(+1)``, ``2+ fark``).

    ``margin_tilt`` (θ >= 0) multiplies the prior by exp(−θ·max(|h−a|−1, 0)) before the projection: it thins the
    big-margin tail without touching draws / one-goal wins (the 1X2 constraint then restores the H/D/A totals)."""
    mat = np.asarray(score_matrix, dtype=float).copy()
    if mat.ndim != 2 or not np.isfinite(mat).all() or np.any(mat < 0) or mat.sum() <= 0:
        raise MarketConstraintError("Invalid score matrix for market projection.")
    mat /= mat.sum()
    n_h, n_a = mat.shape
    gi, gj = np.meshgrid(np.arange(n_h), np.arange(n_a), indexing="ij")
    if margin_tilt:
        mat = mat * np.exp(-float(margin_tilt) * np.maximum(np.abs(gi - gj) - 1, 0))
        mat /= mat.sum()
    parts: list[tuple[list[np.ndarray], list[float]]] = []
    has_1x2 = p_1x2 is not None
    if has_1x2:
        try:
            q = np.asarray(p_1x2, dtype=float)
        except (TypeError, ValueError, OverflowError) as exc:
            raise MarketConstraintError("Invalid 1X2 probabilities for market projection.") from exc
        if q.shape != (3,) or not np.isfinite(q).all() or np.any((q < 0.0) | (q > 1.0)) or q.sum() <= 0:
            raise MarketConstraintError("Invalid 1X2 probabilities for market projection.")
        q = np.clip(q, 1e-6, 1.0)
        q = q / q.sum()
        parts.append(([gi > gj, gi == gj, gi < gj], [float(x) for x in q]))
    for line, p_over in ou_lines or ():
        if line is None or p_over is None or abs(float(line) % 1 - 0.5) > 1e-9 or not 0.005 < float(p_over) < 0.995:
            continue
        over = (gi + gj) > float(line)
        parts.append(([over, ~over], [float(p_over), 1.0 - float(p_over)]))
    if p_btts is not None and 0.005 < float(p_btts) < 0.995:
        yes = (gi >= 1) & (gj >= 1)
        parts.append(([yes, ~yes], [float(p_btts), 1.0 - float(p_btts)]))

    ah_specs: list[tuple[float, float, np.ndarray, np.ndarray]] = []
    for line, p_home in ah_lines or ():
        if line is None or p_home is None or not 0.005 < float(p_home) < 0.995:
            continue
        fline = float(line)
        # Lines within [-0.5, +0.5] are exact functions of (P(H), P(D), P(A)) alone;
        # skip them when p_1x2 is already enforced to avoid conflicting-quote oscillation.
        if has_1x2 and abs(fline) <= 0.5 + 1e-9:
            continue
        w_h, w_a = _ah_payoff_weights(n_h, n_a, fline)
        ah_specs.append((fline, float(p_home), w_h, w_a))

    if not parts and not ah_specs:
        return mat
    worst = float("inf")
    for _ in range(max_iter):
        for part_masks, targets in parts:
            for m, t in zip(part_masks, targets):
                cur = float(mat[m].sum())
                if cur > 1e-15:
                    mat[m] *= t / cur
        for _, target_home, w_h, w_a in ah_specs:
            mat = _apply_ah_projection(mat, w_h, w_a, target_home)
        mat /= mat.sum()
        worst = 0.0
        if parts:
            worst = max(abs(float(mat[m].sum()) - t) for part_masks, targets in parts for m, t in zip(part_masks, targets))
        for _, target_home, w_h, w_a in ah_specs:
            e_h = float(np.sum(mat * w_h))
            e_a = float(np.sum(mat * w_a))
            if e_h + e_a > 1e-12:
                worst = max(worst, abs(e_h / (e_h + e_a) - target_home))
            else:
                worst = float("inf")
        if worst < tol:
            break
    if not np.isfinite(mat).all() or not np.isfinite(worst) or worst > MARKET_RESIDUAL_LIMIT:
        if strict:
            raise MarketConstraintError(f"Score market projection residual {worst:.6g} exceeds {MARKET_RESIDUAL_LIMIT:g}.")
        # Conflicting quotes (e.g. two books' O/U lines that no grid can meet together): the grid is the best
        # compromise, but the caller should know the markets were not matched.
        log.warning("Skor tablosu piyasalara oturmadı: en büyük artık %.6g > %g (%d tur).", worst,
                    MARKET_RESIDUAL_LIMIT, max_iter)
    return mat
