"""Football Pi-Ratings (Constantinou & Fenton 2013, Journal of Quantitative Analysis in Sports).

Maintains SEPARATE **Home** and **Away** strength ratings for each team and
updates both venues with diminishing logarithmic returns on blowout scorelines.
Pure Python + ``math``, zero external dependencies.
"""

from __future__ import annotations

from dataclasses import dataclass, field
import datetime as dt
import math
from typing import Any, Sequence

from quantfoot.config import DEFAULT_CONFIG
from quantfoot.models.xg_dixon_coles import MatchObservation, derive_markets_from_matrix, score_matrix


def _psi(rating: float, c: float = 3.0) -> float:
    if rating == 0.0:
        return 0.0
    sign = 1.0 if rating > 0.0 else -1.0
    return sign * (10.0 ** (abs(rating) / c) - 1.0)


def _weighted_error(error: float, c: float = 3.0) -> float:
    if error == 0.0:
        return 0.0
    sign = 1.0 if error > 0.0 else -1.0
    return sign * c * math.log10(1.0 + abs(error))


@dataclass
class PiRatingsModel:
    """Constantinou & Fenton (2013) Home/Away Pi-Rating system for football."""

    lam: float = DEFAULT_CONFIG.pi_ratings.lam
    gamma: float = DEFAULT_CONFIG.pi_ratings.gamma
    c: float = DEFAULT_CONFIG.pi_ratings.c
    base_total_goals: float = DEFAULT_CONFIG.pi_ratings.base_total_goals
    home_ratings: dict[str, float] = field(default_factory=dict)
    away_ratings: dict[str, float] = field(default_factory=dict)
    matches_processed: int = 0

    def get_rating(self, team: str) -> tuple[float, float]:
        return self.home_ratings.get(team, 0.0), self.away_ratings.get(team, 0.0)

    def overall_rating(self, team: str) -> float:
        rh, ra = self.get_rating(team)
        return 0.5 * (rh + ra)

    def expected_goal_diff(self, home: str, away: str, *, neutral: bool = False) -> float:
        if neutral:
            rh = self.overall_rating(home)
            ra = self.overall_rating(away)
            return _psi(rh, self.c) - _psi(ra, self.c)
        rh = self.home_ratings.get(home, 0.0)
        ra = self.away_ratings.get(away, 0.0)
        return _psi(rh, self.c) - _psi(ra, self.c) + 0.28

    def update(
        self,
        home: str,
        away: str,
        home_goals: float,
        away_goals: float,
        *,
        neutral: bool = False,
    ) -> float:
        """Process one match chronologically and return the pre-match prediction error."""
        rh_h, rh_a = self.get_rating(home)
        ra_h, ra_a = self.get_rating(away)

        exp_gd = self.expected_goal_diff(home, away, neutral=neutral)
        actual_gd = float(home_goals) - float(away_goals)
        err = actual_gd - exp_gd
        w_err = _weighted_error(err, self.c)

        delta_main = self.lam * w_err
        delta_cross = self.lam * self.gamma * w_err

        if neutral:
            half = 0.5 * (delta_main + delta_cross)
            self.home_ratings[home] = rh_h + half
            self.away_ratings[home] = rh_a + half
            self.home_ratings[away] = ra_h - half
            self.away_ratings[away] = ra_a - half
        else:
            self.home_ratings[home] = rh_h + delta_main
            self.away_ratings[home] = rh_a + delta_cross
            self.away_ratings[away] = ra_a - delta_main
            self.home_ratings[away] = ra_h - delta_cross

        self.matches_processed += 1
        return err

    def fit(
        self,
        matches: Sequence[MatchObservation],
        *,
        as_of: dt.date | None = None,
        xg_blend: float = DEFAULT_CONFIG.pi_ratings.xg_blend,
    ) -> "PiRatingsModel":
        """Fit chronologically (oldest ``date`` first) strictly on matches ``<= as_of``."""
        self.home_ratings = {}
        self.away_ratings = {}
        self.matches_processed = 0
        self.base_total_goals = DEFAULT_CONFIG.pi_ratings.base_total_goals
        valid = [m for m in matches if as_of is None or m.date <= as_of]
        ordered = sorted(valid, key=lambda m: m.date)
        totals: list[float] = []
        for m in ordered:
            hg = float(m.home_goals)
            ag = float(m.away_goals)
            if m.home_xg is not None and m.away_xg is not None:
                w = max(0.0, min(1.0, xg_blend))
                hg = (1.0 - w) * hg + w * float(m.home_xg)
                ag = (1.0 - w) * ag + w * float(m.away_xg)
            self.update(m.home, m.away, hg, ag, neutral=m.neutral)
            totals.append(float(m.home_goals) + float(m.away_goals))
        if totals:
            self.base_total_goals = max(1.8, min(3.6, sum(totals) / len(totals)))
        return self

    def predict_lambdas(self, home: str, away: str, *, neutral: bool = False) -> tuple[float, float]:
        exp_gd = max(-2.8, min(2.8, self.expected_goal_diff(home, away, neutral=neutral)))
        total = max(abs(exp_gd) + 0.55, self.base_total_goals)
        lh = max(0.18, 0.5 * (total + exp_gd))
        la = max(0.18, 0.5 * (total - exp_gd))
        return round(lh, 4), round(la, 4)

    def predict_match(self, home: str, away: str, *, neutral: bool = False) -> dict[str, Any]:
        lh, la = self.predict_lambdas(home, away, neutral=neutral)
        mat = score_matrix(lh, la, rho=-0.09)
        markets = derive_markets_from_matrix(mat, lh, la, rho=-0.09)
        rh_h, rh_a = self.get_rating(home)
        ra_h, ra_a = self.get_rating(away)
        return {
            "home": home,
            "away": away,
            "expected_gd": round(self.expected_goal_diff(home, away, neutral=neutral), 4),
            "home_pi_home": round(rh_h, 4),
            "home_pi_away": round(rh_a, 4),
            "away_pi_home": round(ra_h, 4),
            "away_pi_away": round(ra_a, 4),
            "lambda_home": lh,
            "lambda_away": la,
            **markets,
        }

    def leaderboard(self, *, top_n: int = 20) -> list[dict[str, Any]]:
        teams = sorted(set(self.home_ratings) | set(self.away_ratings))
        rows = [
            {
                "team": t,
                "overall": round(self.overall_rating(t), 4),
                "home": round(self.home_ratings.get(t, 0.0), 4),
                "away": round(self.away_ratings.get(t, 0.0), 4),
            }
            for t in teams
        ]
        rows.sort(key=lambda r: r["overall"], reverse=True)
        return rows[:top_n]
