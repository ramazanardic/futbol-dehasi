"""Hybrid Goals + xG Time-Decayed Dixon-Coles model with empirical Bayes shrinkage.

Design combines proven open-source football modeling practices (Dixon & Coles 1997,
time-decayed weighting, Goals/xG target blending to suppress finishing noise,
blowout goal capping, small-sample Bayesian shrinkage, and promoted-team priors).
Implemented in pure Python + ``math`` so it executes identically with or without NumPy.
"""

from __future__ import annotations

from dataclasses import dataclass, field
import datetime as dt
import math
from typing import Any, Sequence

from quantfoot.config import DEFAULT_CONFIG

_DC_CFG = DEFAULT_CONFIG.dixon_coles


@dataclass(frozen=True)
class MatchObservation:
    """Single historical football match for fitting attack/defense ratings."""

    home: str
    away: str
    home_goals: float
    away_goals: float
    date: dt.date
    home_xg: float | None = None
    away_xg: float | None = None
    neutral: bool = False
    weight: float = 1.0
    # Goal rates implied by the match's own margin-free closing prices (quantfoot.models.market_ratings).
    market_home_rate: float | None = None
    market_away_rate: float | None = None
    xg_source: str | None = None


def _tau(h: int, a: int, lam_h: float, lam_a: float, rho: float) -> float:
    """Dixon-Coles low-score correlation adjustment factor."""
    if h == 0 and a == 0:
        return max(1e-9, 1.0 - lam_h * lam_a * rho)
    if h == 0 and a == 1:
        return max(1e-9, 1.0 + lam_h * rho)
    if h == 1 and a == 0:
        return max(1e-9, 1.0 + lam_a * rho)
    if h == 1 and a == 1:
        return max(1e-9, 1.0 - rho)
    return 1.0


def _poisson_pmf_vector(lam: float, max_goals: int) -> list[float]:
    lam = max(1e-6, min(12.0, float(lam)))
    probs = [math.exp(-lam)]
    for k in range(1, max_goals + 1):
        probs.append(probs[-1] * lam / k)
    return probs


def effective_rho(lam_h: float, lam_a: float, rho: float) -> float:
    """Enforce exact Dixon-Coles positivity constraints for tau(0,0), tau(0,1), tau(1,0), tau(1,1)."""
    if not math.isfinite(rho) or rho == 0.0 or lam_h <= 0.0 or lam_a <= 0.0:
        return 0.0
    if rho < 0.0:
        return max(rho, -0.95 / max(lam_h, lam_a, 1e-9))
    return min(rho, 0.95 / max(lam_h * lam_a, 1.0, 1e-9))


def score_matrix(
    lam_h: float,
    lam_a: float,
    *,
    rho: float = -0.10,
    max_goals: int = 10,
) -> list[list[float]]:
    """Compute a strictly non-negative, unit-normalized Dixon-Coles scoreline matrix."""
    lam_h = max(0.05, min(10.0, float(lam_h)))
    lam_a = max(0.05, min(10.0, float(lam_a)))
    rho = effective_rho(lam_h, lam_a, max(-0.35, min(0.25, float(rho))))
    ph = _poisson_pmf_vector(lam_h, max_goals)
    pa = _poisson_pmf_vector(lam_a, max_goals)

    mat: list[list[float]] = []
    total = 0.0
    for h in range(max_goals + 1):
        row: list[float] = []
        for a in range(max_goals + 1):
            val = max(0.0, ph[h] * pa[a] * _tau(h, a, lam_h, lam_a, rho))
            row.append(val)
            total += val
        mat.append(row)
    if total <= 0.0:
        inv = 1.0 / ((max_goals + 1) ** 2)
        return [[inv for _ in range(max_goals + 1)] for _ in range(max_goals + 1)]
    return [[v / total for v in row] for row in mat]


def asian_handicap_probs(mat: Sequence[Sequence[float]], line: float, side: str = "home") -> dict[str, float]:
    """Compute exact win/half-win/push/half-loss/loss probabilities for any 0.25-step Asian Handicap."""
    max_g = len(mat) - 1
    parts = (line - 0.25, line + 0.25) if abs((line * 4) % 2) == 1 else (line,)
    win = half_win = push = half_loss = loss = 0.0
    for h in range(max_g + 1):
        for a in range(max_g + 1):
            p = mat[h][a]
            diff = (h - a) if side == "home" else (a - h)
            if len(parts) == 1:
                margin = diff + parts[0]
                if margin > 1e-9:
                    win += p
                elif margin < -1e-9:
                    loss += p
                else:
                    push += p
            else:
                outcomes = []
                for sub in parts:
                    m = diff + sub
                    outcomes.append(1 if m > 1e-9 else (-1 if m < -1e-9 else 0))
                s = sum(outcomes)
                if s == 2:
                    win += p
                elif s == 1:
                    half_win += p
                elif s == 0:
                    push += p
                elif s == -1:
                    half_loss += p
                else:
                    loss += p
    effective_win = win + 0.5 * half_win
    effective_loss = loss + 0.5 * half_loss
    no_push = effective_win + effective_loss
    fair_prob = effective_win / no_push if no_push > 1e-12 else 0.5
    return {
        "win": win,
        "half_win": half_win,
        "push": push,
        "half_loss": half_loss,
        "loss": loss,
        "fair_prob_ex_push": fair_prob,
    }


DEFAULT_MAX_GOALS = 10


def derive_markets_from_matrix(
    mat: Sequence[Sequence[float]],
    lam_h: float,
    lam_a: float,
    *,
    rho: float = -0.10,
    ht_share: float = 0.44,
) -> dict[str, Any]:
    """Derive a complete, mutually coherent bookmaker-agnostic market probability suite from any score matrix."""
    max_goals = len(mat) - 1
    p_home = p_draw = p_away = 0.0
    p_btts = 0.0
    over_totals = {line: 0.0 for line in (0.5, 1.5, 2.5, 3.5, 4.5, 5.5)}
    home_over = {line: 0.0 for line in (0.5, 1.5, 2.5)}
    away_over = {line: 0.0 for line in (0.5, 1.5, 2.5)}
    scores: list[tuple[str, float]] = []

    for h in range(max_goals + 1):
        for a in range(max_goals + 1):
            p = mat[h][a]
            if h > a:
                p_home += p
            elif h == a:
                p_draw += p
            else:
                p_away += p
            if h >= 1 and a >= 1:
                p_btts += p
            tot = h + a
            for line in over_totals:
                if tot > line:
                    over_totals[line] += p
            for line in home_over:
                if h > line:
                    home_over[line] += p
            for line in away_over:
                if a > line:
                    away_over[line] += p
            scores.append((f"{h}-{a}", p))

    scores.sort(key=lambda item: item[1], reverse=True)

    # First half: independent Poisson split. Fitted on 48,492 archived matches with Pinnacle closing prices,
    # the half-time share is 0.44 and the low-score correlation 0.007 (≈ 0); the former rho * 0.75 put the
    # half-time draw at 42.6% against 40.6% observed (reports/research/motor_denetimi.md).
    ht_share = max(0.35, min(0.55, float(ht_share)))
    ht_mat = score_matrix(lam_h * ht_share, lam_a * ht_share, rho=0.0, max_goals=6)
    ht_h = sum(ht_mat[h][a] for h in range(7) for a in range(7) if h > a)
    ht_d = sum(ht_mat[h][a] for h in range(7) for a in range(7) if h == a)
    ht_a = sum(ht_mat[h][a] for h in range(7) for a in range(7) if h < a)
    ht_o05 = 1.0 - ht_mat[0][0]
    ht_o15 = sum(ht_mat[h][a] for h in range(7) for a in range(7) if h + a >= 2)

    matrix_5x5 = [[round(mat[h][a], 4) for a in range(min(5, max_goals + 1))] for h in range(min(5, max_goals + 1))]

    return {
        "expected_goals": {"home": round(lam_h, 4), "away": round(lam_a, 4), "total": round(lam_h + lam_a, 4)},
        "rho": round(rho, 4),
        "1x2": {"home": p_home, "draw": p_draw, "away": p_away},
        "xpts": {"home": round(3.0 * p_home + p_draw, 4), "away": round(3.0 * p_away + p_draw, 4)},
        "double_chance": {"1X": p_home + p_draw, "12": p_home + p_away, "X2": p_draw + p_away},
        "draw_no_bet": {
            "home": p_home / max(1e-12, p_home + p_away),
            "away": p_away / max(1e-12, p_home + p_away),
        },
        "btts": {"yes": p_btts, "no": 1.0 - p_btts},
        "over_under": {
            f"{line:.1f}": {"over": p_over, "under": 1.0 - p_over}
            for line, p_over in over_totals.items()
        },
        "team_totals": {
            "home": {f"{line:.1f}": {"over": p_o, "under": 1.0 - p_o} for line, p_o in home_over.items()},
            "away": {f"{line:.1f}": {"over": p_o, "under": 1.0 - p_o} for line, p_o in away_over.items()},
        },
        "asian_handicap_home": {
            f"{line:+.2f}": asian_handicap_probs(mat, line, side="home")
            for line in (-1.5, -1.0, -0.75, -0.5, -0.25, 0.0, 0.25, 0.5, 0.75, 1.0, 1.5)
        },
        "first_half": {
            "1x2": {"home": ht_h, "draw": ht_d, "away": ht_a},
            "over_0_5": ht_o05,
            "over_1_5": ht_o15,
        },
        "top_scores": [{"score": s, "prob": p} for s, p in scores[:10]],
        "matrix_5x5": matrix_5x5,
        "matrix": mat,
    }


def derive_match_markets(
    lam_h: float,
    lam_a: float,
    *,
    rho: float = -0.10,
    max_goals: int = DEFAULT_MAX_GOALS,
    ht_share: float = 0.44,
) -> dict[str, Any]:
    """Derive a complete, mutually coherent bookmaker-agnostic market probability suite."""
    mat = score_matrix(lam_h, lam_a, rho=rho, max_goals=max_goals)
    return derive_markets_from_matrix(mat, lam_h, lam_a, rho=rho, ht_share=ht_share)


@dataclass
class HybridXGDixonColes:
    """Time-decayed Dixon-Coles model blending goals and non-penalty xG with Bayesian shrinkage."""

    xi: float = _DC_CFG.xi
    xg_weight: float = _DC_CFG.xg_weight
    prior_strength: float = _DC_CFG.prior_strength
    max_goal_credit: float = _DC_CFG.max_goal_credit
    promoted_attack_prior: float = _DC_CFG.promoted_attack_prior
    promoted_defense_prior: float = _DC_CFG.promoted_defense_prior
    home_adv: float = _DC_CFG.home_adv
    rho: float = _DC_CFG.rho
    league_log_rate: float = _DC_CFG.league_log_rate
    attack: dict[str, float] = field(default_factory=dict)
    defense: dict[str, float] = field(default_factory=dict)
    team_eff_n: dict[str, float] = field(default_factory=dict)
    reference_date: dt.date | None = None

    def _effective_goals(self, goals: float, xg: float | None) -> float:
        capped_g = min(self.max_goal_credit, max(0.0, float(goals)))
        if xg is None or not math.isfinite(xg) or xg < 0.0:
            return capped_g
        capped_xg = min(self.max_goal_credit, float(xg))
        w = max(0.0, min(1.0, self.xg_weight))
        return w * capped_xg + (1.0 - w) * capped_g

    def fit(
        self,
        matches: Sequence[MatchObservation],
        *,
        as_of: dt.date | None = None,
        n_iter: int = 35,
    ) -> "HybridXGDixonColes":
        """Fit time-decayed attack/defense/home-advantage/rho parameters via penalized MLE."""
        valid = [m for m in matches if as_of is None or m.date <= as_of]
        if not valid:
            return self
        ref = as_of or max(m.date for m in valid)
        self.reference_date = ref

        teams = sorted({t for m in valid for t in (m.home, m.away)})
        rows: list[tuple[str, str, float, float, int, int, float, bool]] = []
        tot_w = 0.0
        tot_g = 0.0
        eff_n: dict[str, float] = {t: 0.0 for t in teams}

        for m in valid:
            age = max(0, (ref - m.date).days)
            w = max(1e-6, float(m.weight) * math.exp(-self.xi * age))
            gh = self._effective_goals(m.home_goals, m.home_xg)
            ga = self._effective_goals(m.away_goals, m.away_xg)
            raw_ih = max(0, int(round(m.home_goals)))
            raw_ia = max(0, int(round(m.away_goals)))
            rows.append((m.home, m.away, gh, ga, raw_ih, raw_ia, w, m.neutral))
            tot_w += w
            tot_g += w * (gh + ga)
            eff_n[m.home] += w
            eff_n[m.away] += w

        avg_rate = max(0.4, min(3.5, tot_g / max(1e-9, 2.0 * tot_w)))
        mu = math.log(avg_rate)
        att = {t: 0.0 for t in teams}
        dfn = {t: 0.0 for t in teams}
        hfa = 0.22
        # Light numerical-stability ridge only; empirical-Bayes shrinkage toward
        # the prior is applied once in team_params() to avoid double shrinkage.
        l2 = 0.25

        # Penalized coordinate Newton updates for exact regularized Poisson MLE
        for _ in range(max(5, n_iter)):
            # Update home advantage on non-neutral fixtures
            g_hfa = 0.0
            h_hfa = 0.0
            for h, a, gh, _ga, _ih, _ia, w, neutral in rows:
                if neutral:
                    continue
                lam_h = math.exp(max(-4.0, min(3.0, mu + hfa + att[h] + dfn[a])))
                g_hfa += w * (gh - lam_h)
                h_hfa += w * lam_h
            hfa = max(-0.2, min(0.75, hfa + g_hfa / max(1e-6, h_hfa + 2.0)))

            # Update attack & defense simultaneously per team
            grad_a = {t: -l2 * att[t] for t in teams}
            hess_a = {t: l2 for t in teams}
            grad_d = {t: -l2 * dfn[t] for t in teams}
            hess_d = {t: l2 for t in teams}

            for h, a, gh, ga, _ih, _ia, w, neutral in rows:
                lh = math.exp(max(-4.0, min(3.0, mu + (0.0 if neutral else hfa) + att[h] + dfn[a])))
                la = math.exp(max(-4.0, min(3.0, mu + att[a] + dfn[h])))
                grad_a[h] += w * (gh - lh)
                hess_a[h] += w * lh
                grad_d[a] += w * (gh - lh)
                hess_d[a] += w * lh

                grad_a[a] += w * (ga - la)
                hess_a[a] += w * la
                grad_d[h] += w * (ga - la)
                hess_d[h] += w * la

            for t in teams:
                att[t] = max(-1.6, min(1.6, att[t] + 0.65 * grad_a[t] / max(1e-6, hess_a[t])))
                dfn[t] = max(-1.6, min(1.6, dfn[t] + 0.65 * grad_d[t] / max(1e-6, hess_d[t])))

            # Identifiability centering (mean attack = 0, mean defense = 0)
            mean_a = sum(att.values()) / len(teams)
            mean_d = sum(dfn.values()) / len(teams)
            for t in teams:
                att[t] -= mean_a
                dfn[t] -= mean_d
            mu = max(-0.8, min(1.2, mu + mean_a + mean_d))

        # Fit Dixon-Coles rho on ACTUAL observed discrete match scores (not rounded xG)
        best_rho = -0.10
        best_ll = -1e18
        for step in range(-25, 11):
            cand_rho = step * 0.01
            ll = -2.0 * (cand_rho + 0.10) ** 2  # mild shrinkage prior around -0.10
            for h, a, _gh, _ga, ih, ia, w, neutral in rows:
                if ih > 1 or ia > 1:
                    continue
                lh = math.exp(max(-4.0, min(3.0, mu + (0.0 if neutral else hfa) + att[h] + dfn[a])))
                la = math.exp(max(-4.0, min(3.0, mu + att[a] + dfn[h])))
                eff_r = effective_rho(lh, la, cand_rho)
                tv = _tau(ih, ia, lh, la, eff_r)
                ll += w * math.log(max(1e-9, tv))
            if ll > best_ll:
                best_ll = ll
                best_rho = cand_rho

        self.league_log_rate = mu
        self.home_adv = hfa
        self.rho = best_rho
        self.attack = att
        self.defense = dfn
        self.team_eff_n = eff_n
        return self

    def team_params(self, team: str, *, promoted: bool = False) -> tuple[float, float, float]:
        """Return empirical-Bayes shrunk (attack, defense, effective_sample_size) for a club."""
        if team not in self.attack:
            if promoted:
                return self.promoted_attack_prior, self.promoted_defense_prior, 0.0
            return 0.0, 0.0, 0.0
        n_eff = self.team_eff_n.get(team, 0.0)
        shrink = n_eff / (n_eff + self.prior_strength)
        prior_a = self.promoted_attack_prior if promoted else 0.0
        prior_d = self.promoted_defense_prior if promoted else 0.0
        att = shrink * self.attack[team] + (1.0 - shrink) * prior_a
        dfn = shrink * self.defense[team] + (1.0 - shrink) * prior_d
        return att, dfn, n_eff

    def expected_goals(
        self,
        home: str,
        away: str,
        *,
        neutral: bool = False,
        home_promoted: bool = False,
        away_promoted: bool = False,
    ) -> tuple[float, float]:
        """Predict pre-match expected goals (lambda_home, lambda_away)."""
        ah, dh, _ = self.team_params(home, promoted=home_promoted)
        aa, da, _ = self.team_params(away, promoted=away_promoted)
        hfa = 0.0 if neutral else self.home_adv
        lam_h = math.exp(max(-2.5, min(2.2, self.league_log_rate + hfa + ah + da)))
        lam_a = math.exp(max(-2.5, min(2.2, self.league_log_rate + aa + dh)))
        return lam_h, lam_a

    def predict(
        self,
        home: str,
        away: str,
        *,
        neutral: bool = False,
        home_promoted: bool = False,
        away_promoted: bool = False,
        max_goals: int = 10,
    ) -> dict[str, Any]:
        """Predict full scoreline distribution and coherent market suite."""
        lam_h, lam_a = self.expected_goals(
            home,
            away,
            neutral=neutral,
            home_promoted=home_promoted,
            away_promoted=away_promoted,
        )
        return derive_match_markets(lam_h, lam_a, rho=self.rho, max_goals=max_goals)
