"""Bivariate Poisson & Diagonal-Inflated Football Goal Model (Karlis & Ntzoufras 2003).

Inspired by Karlis & Ntzoufras (2003, *The Statistician*) and open-source
implementations such as ``penaltyblog``. Unlike independent Poisson or
Dixon-Coles (which only adjusts 0-0/1-0/0-1/1-1), the Bivariate Poisson models
positive covariance across ALL scorelines via a shared match-tempo component
``lambda3``:

    HomeGoals = U1 + U3,  AwayGoals = U2 + U3
    U1 ~ Poisson(lambda1), U2 ~ Poisson(lambda2), U3 ~ Poisson(lambda3)
    E[HomeGoals] = lambda1 + lambda3,  E[AwayGoals] = lambda2 + lambda3
    Cov(HomeGoals, AwayGoals) = lambda3

Pure Python + ``math``, zero external dependencies.
"""

from __future__ import annotations

from dataclasses import dataclass
import datetime as dt
import math
from typing import Any, Sequence

from quantfoot.config import DEFAULT_CONFIG
from quantfoot.models.xg_dixon_coles import (
    DEFAULT_MAX_GOALS,
    MatchObservation,
    derive_markets_from_matrix,
)


def _poisson_pmf(lam: float, k: int) -> float:
    if lam <= 0.0:
        return 1.0 if k == 0 else 0.0
    if k < 0:
        return 0.0
    return math.exp(-lam + k * math.log(lam) - math.lgamma(k + 1))


def bivariate_poisson_cell_prob(
    lambda_home: float,
    lambda_away: float,
    home_goals: int,
    away_goals: int,
    *,
    lambda3: float = 0.12,
    diag_inflation: float = 0.0,
) -> float:
    """Compute exact single-cell Bivariate Poisson PMF ``P(H=h, A=a)`` in O(min(h, a))."""
    h = max(0, int(home_goals))
    a = max(0, int(away_goals))
    lh = max(0.05, float(lambda_home))
    la = max(0.05, float(lambda_away))
    l3 = max(0.0, min(float(lambda3), 0.70 * min(lh, la)))
    l1 = max(0.01, lh - l3)
    l2 = max(0.01, la - l3)
    p_diag = max(0.0, min(0.25, float(diag_inflation)))

    lim = min(h, a)
    val = 0.0
    for k in range(lim + 1):
        val += _poisson_pmf(l1, h - k) * _poisson_pmf(l2, a - k) * _poisson_pmf(l3, k)
    if p_diag > 0.0:
        if h == a:
            diag_mean = max(0.25, math.sqrt(lh * la))
            val = (1.0 - p_diag) * val + p_diag * _poisson_pmf(diag_mean, h)
        else:
            val = (1.0 - p_diag) * val
    return max(0.0, val)


def bivariate_poisson_matrix(
    lambda_home: float,
    lambda_away: float,
    *,
    lambda3: float = 0.12,
    diag_inflation: float = 0.0,
    max_goals: int = DEFAULT_MAX_GOALS,
) -> list[list[float]]:
    """Compute exact normalized Bivariate Poisson scoreline matrix ``P(H=h, A=a)``."""
    lh = max(0.05, float(lambda_home))
    la = max(0.05, float(lambda_away))
    l3 = max(0.0, min(float(lambda3), 0.70 * min(lh, la)))
    l1 = max(0.01, lh - l3)
    l2 = max(0.01, la - l3)
    p_diag = max(0.0, min(0.25, float(diag_inflation)))

    p1 = [_poisson_pmf(l1, k) for k in range(max_goals + 1)]
    p2 = [_poisson_pmf(l2, k) for k in range(max_goals + 1)]
    p3 = [_poisson_pmf(l3, k) for k in range(max_goals + 1)]

    # Match-scaled Poisson draw distribution preserves expected scoring level on the diagonal
    diag_mean = max(0.25, math.sqrt(lh * la))
    draw_weights = [_poisson_pmf(diag_mean, d) for d in range(max_goals + 1)]
    draw_sum = sum(draw_weights)
    draw_dist = [w / draw_sum for w in draw_weights] if draw_sum > 0 else [1.0] + [0.0] * max_goals

    mat: list[list[float]] = []
    total = 0.0
    for h in range(max_goals + 1):
        row: list[float] = []
        for a in range(max_goals + 1):
            lim = min(h, a)
            val = 0.0
            for k in range(lim + 1):
                val += p1[h - k] * p2[a - k] * p3[k]
            if p_diag > 0.0:
                val = (1.0 - p_diag) * val + (p_diag * draw_dist[h] if h == a else 0.0)
            val = max(0.0, val)
            row.append(val)
            total += val
        mat.append(row)

    if total <= 0.0:
        mat[0][0] = 1.0
        return mat
    return [[v / total for v in row] for row in mat]


def expected_points_from_matrix(mat: Sequence[Sequence[float]]) -> dict[str, float]:
    """Compute Expected Points (xPTS) for home and away teams from a score matrix."""
    p_home = 0.0
    p_draw = 0.0
    p_away = 0.0
    for h, row in enumerate(mat):
        for a, p in enumerate(row):
            if h > a:
                p_home += p
            elif h == a:
                p_draw += p
            else:
                p_away += p
    return {
        "home_xpts": round(3.0 * p_home + 1.0 * p_draw, 4),
        "away_xpts": round(3.0 * p_away + 1.0 * p_draw, 4),
        "p_home": round(p_home, 4),
        "p_draw": round(p_draw, 4),
        "p_away": round(p_away, 4),
    }


def estimate_tempo_covariance(matches: Sequence[MatchObservation]) -> float:
    """Estimate empirical shared goal covariance ``lambda3`` from historical scores."""
    if len(matches) < 8:
        return 0.12
    hs = [float(m.home_goals) for m in matches]
    as_ = [float(m.away_goals) for m in matches]
    mh = sum(hs) / len(hs)
    ma = sum(as_) / len(as_)
    cov = sum((h - mh) * (a - ma) for h, a in zip(hs, as_)) / max(1, len(matches) - 1)
    # Önceden 0,04'ün altındaki kovaryans 0,10'a çekiliyordu (düşük gözlem yüksek değere dönüyordu). Bu değer
    # yalnız olabilirlik taramasının adaylarından biri; gözlenen değer kırpılarak kullanılır.
    return round(max(0.0, min(0.30, cov)), 4)


@dataclass
class BivariatePoissonModel:
    """Time-decayed Hybrid Goals+xG Bivariate Poisson match model."""

    xg_weight: float = DEFAULT_CONFIG.bivariate_poisson.xg_weight
    time_decay_xi: float = DEFAULT_CONFIG.bivariate_poisson.time_decay_xi
    reg_lambda: float = DEFAULT_CONFIG.bivariate_poisson.reg_lambda
    goal_cap: float = DEFAULT_CONFIG.bivariate_poisson.goal_cap
    max_goals: int = DEFAULT_CONFIG.bivariate_poisson.max_goals

    attack: dict[str, float] | None = None
    defense: dict[str, float] | None = None
    home_adv: float = DEFAULT_CONFIG.bivariate_poisson.home_adv
    intercept: float = DEFAULT_CONFIG.bivariate_poisson.intercept
    lambda3: float = DEFAULT_CONFIG.bivariate_poisson.lambda3
    diag_inflation: float = DEFAULT_CONFIG.bivariate_poisson.diag_inflation
    league_avg_home: float = 1.48
    league_avg_away: float = 1.18

    def _effective_goals(self, obs: MatchObservation) -> tuple[float, float]:
        hg = min(float(obs.home_goals), self.goal_cap)
        ag = min(float(obs.away_goals), self.goal_cap)
        if obs.home_xg is not None and obs.away_xg is not None:
            w = max(0.0, min(1.0, self.xg_weight))
            eh = (1.0 - w) * hg + w * min(float(obs.home_xg), self.goal_cap)
            ea = (1.0 - w) * ag + w * min(float(obs.away_xg), self.goal_cap)
            return max(0.05, eh), max(0.05, ea)
        return max(0.05, hg), max(0.05, ag)

    def fit(
        self,
        matches: Sequence[MatchObservation],
        *,
        as_of: dt.date | None = None,
        iterations: int = 35,
    ) -> "BivariatePoissonModel":
        valid = [m for m in matches if as_of is None or m.date <= as_of]
        if not valid:
            self.attack = {}
            self.defense = {}
            return self

        ref_date = as_of or max(m.date for m in valid)
        teams = sorted({m.home for m in valid} | {m.away for m in valid})
        attack = {t: 0.0 for t in teams}
        defense = {t: 0.0 for t in teams}
        home_adv = 0.24
        intercept = 0.22

        weights = [
            max(1e-4, float(m.weight) * math.exp(-self.time_decay_xi * max(0, (ref_date - m.date).days)))
            for m in valid
        ]
        eff = [self._effective_goals(m) for m in valid]
        w_sum = sum(weights)
        self.league_avg_home = sum(w * e[0] for w, e in zip(weights, eff)) / w_sum
        self.league_avg_away = sum(w * e[1] for w, e in zip(weights, eff)) / w_sum

        for _ in range(iterations):
            g_att = {t: 0.0 for t in teams}
            h_att = {t: self.reg_lambda for t in teams}
            g_def = {t: 0.0 for t in teams}
            h_def = {t: self.reg_lambda for t in teams}
            g_ha = 0.0
            h_ha = self.reg_lambda
            g_int = 0.0
            h_int = self.reg_lambda

            for m, w, (eh, ea) in zip(valid, weights, eff):
                ha = 0.0 if m.neutral else home_adv
                lh = math.exp(max(-3.0, min(3.0, intercept + ha + attack[m.home] - defense[m.away])))
                la = math.exp(max(-3.0, min(3.0, intercept + attack[m.away] - defense[m.home])))
                dh = eh - lh
                da = ea - la

                g_att[m.home] += w * dh
                h_att[m.home] += w * lh
                g_def[m.away] -= w * dh
                h_def[m.away] += w * lh

                g_att[m.away] += w * da
                h_att[m.away] += w * la
                g_def[m.home] -= w * da
                h_def[m.home] += w * la

                if not m.neutral:
                    g_ha += w * dh
                    h_ha += w * lh
                g_int += w * (dh + da)
                h_int += w * (lh + la)

            for t in teams:
                attack[t] += max(-0.4, min(0.4, (g_att[t] - self.reg_lambda * attack[t]) / max(1e-6, h_att[t])))
                defense[t] += max(-0.4, min(0.4, (g_def[t] - self.reg_lambda * defense[t]) / max(1e-6, h_def[t])))

            mean_att = sum(attack.values()) / len(teams)
            mean_def = sum(defense.values()) / len(teams)
            for t in teams:
                attack[t] -= mean_att
                defense[t] -= mean_def

            home_adv += max(-0.25, min(0.25, (g_ha - self.reg_lambda * (home_adv - 0.24)) / max(1e-6, h_ha)))
            intercept += max(-0.25, min(0.25, g_int / max(1e-6, h_int)))

        self.attack = attack
        self.defense = defense
        self.home_adv = round(home_adv, 5)
        self.intercept = round(intercept, 5)

        base_cov = estimate_tempo_covariance(valid)
        precomputed = [
            (
                *self.predict_lambdas(m.home, m.away, neutral=m.neutral),
                max(0, int(round(m.home_goals))),
                max(0, int(round(m.away_goals))),
                w,
            )
            for m, w in zip(valid, weights)
        ]
        best_ll = -1e18
        best_l3 = base_cov
        best_diag = DEFAULT_CONFIG.bivariate_poisson.diag_inflation
        for cand_l3 in (0.04, 0.08, 0.12, 0.18, 0.24, base_cov):
            for cand_diag in (0.0, 0.02, 0.05):
                ll = 0.0
                for lh, la, hg_i, ag_i, w in precomputed:
                    p_cell = bivariate_poisson_cell_prob(
                        lh, la, hg_i, ag_i, lambda3=cand_l3, diag_inflation=cand_diag
                    )
                    ll += w * math.log(max(1e-12, p_cell))
                if ll > best_ll:
                    best_ll = ll
                    best_l3 = cand_l3
                    best_diag = cand_diag

        self.lambda3 = round(best_l3, 4)
        self.diag_inflation = round(best_diag, 4)
        return self

    def predict_lambdas(self, home: str, away: str, *, neutral: bool = False) -> tuple[float, float]:
        att = self.attack or {}
        df = self.defense or {}
        ha = 0.0 if neutral else self.home_adv
        lh = math.exp(max(-2.5, min(2.5, self.intercept + ha + att.get(home, -0.08) - df.get(away, -0.08))))
        la = math.exp(max(-2.5, min(2.5, self.intercept + att.get(away, -0.08) - df.get(home, -0.08))))
        return round(lh, 4), round(la, 4)

    def predict_match(
        self,
        home: str,
        away: str,
        *,
        neutral: bool = False,
        lambda3: float | None = None,
    ) -> dict[str, Any]:
        lh, la = self.predict_lambdas(home, away, neutral=neutral)
        l3 = self.lambda3 if lambda3 is None else float(lambda3)
        mat = bivariate_poisson_matrix(
            lh,
            la,
            lambda3=l3,
            diag_inflation=self.diag_inflation,
            max_goals=self.max_goals,
        )
        markets = derive_markets_from_matrix(mat, lh, la, rho=0.0)
        return {
            "home": home,
            "away": away,
            "lambda_home": lh,
            "lambda_away": la,
            "lambda3": round(l3, 4),
            "diag_inflation": self.diag_inflation,
            **markets,
        }


class DiagonalBivariatePoisson:
    """Backwards-compatible array-API Diagonal-Inflated Bivariate Poisson model (used by cli.py & test_models.py).

    Wraps ``BivariatePoissonModel`` so callers passing ``(home, away, hg, ag, days)`` arrays
    get a normalized score matrix (``numpy.ndarray`` when NumPy is installed, else nested list).
    """

    def __init__(
        self,
        *,
        xi: float = 0.002,
        l2_reg: float = 0.1,
        max_goals: int = 10,
        xg_weight: float = 0.5,
    ) -> None:
        self.xi = float(xi)
        self.l2_reg = float(l2_reg)
        self.max_goals = int(max_goals)
        self.xg_weight = float(xg_weight)
        self._model = BivariatePoissonModel(
            xg_weight=self.xg_weight,
            time_decay_xi=self.xi,
            reg_lambda=self.l2_reg,
            max_goals=self.max_goals,
        )
        self.lambda3: float = self._model.lambda3
        self.diag_inflation: float = self._model.diag_inflation

    def fit(
        self,
        home: Sequence[str],
        away: Sequence[str],
        home_goals: Sequence[float],
        away_goals: Sequence[float],
        days_ago: Sequence[float] | None = None,
        *,
        home_xg: Sequence[float] | None = None,
        away_xg: Sequence[float] | None = None,
        iterations: int = 25,
    ) -> "DiagonalBivariatePoisson":
        ref = dt.date(2026, 12, 1)
        n = len(home)
        obs: list[MatchObservation] = []
        rows = zip(home, away, home_goals, away_goals,
                   days_ago if days_ago is not None else reversed(range(n)),
                   home_xg if home_xg is not None else [None] * n,
                   away_xg if away_xg is not None else [None] * n, strict=True)
        for h, a, hg, ag, age, hxg, axg in rows:
            d_ago = max(0, round(float(age)))
            obs.append(MatchObservation(
                home=str(h), away=str(a), home_goals=float(hg), away_goals=float(ag),
                date=ref - dt.timedelta(days=d_ago),
                home_xg=float(hxg) if hxg is not None and math.isfinite(float(hxg)) else None,
                away_xg=float(axg) if axg is not None and math.isfinite(float(axg)) else None,
            ))
        self._model.fit(obs, as_of=ref, iterations=iterations)
        self.lambda3 = self._model.lambda3
        self.diag_inflation = self._model.diag_inflation
        return self

    def score_matrix(self, home: str, away: str, *, neutral: bool = False) -> Any:
        lh, la = self._model.predict_lambdas(home, away, neutral=neutral)
        mat = bivariate_poisson_matrix(
            lh,
            la,
            lambda3=self._model.lambda3,
            diag_inflation=self._model.diag_inflation,
            max_goals=self.max_goals,
        )
        try:
            import numpy as np  # type: ignore[import-not-found]

            return np.asarray(mat, dtype=float)
        except ModuleNotFoundError:
            return mat

    def predict_1x2(self, home: str, away: str, *, neutral: bool = False) -> Any:
        pred = self._model.predict_match(home, away, neutral=neutral)["1x2"]
        vec = [pred["home"], pred["draw"], pred["away"]]
        try:
            import numpy as np  # type: ignore[import-not-found]

            return np.asarray(vec, dtype=float)
        except ModuleNotFoundError:
            return vec
