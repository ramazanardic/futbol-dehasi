"""Pure-Python Score-Driven Dynamic GAS-Poisson Football Model (Koopman & Lit 2019).

Generalized Autoregressive Score (GAS) state-space model for football goal intensities:
  log(lambda_home,t) = mu_h + alpha_{h,t} - beta_{a,t}
  log(lambda_away,t) = mu_a + alpha_{a,t} - beta_{h,t}

After each match, latent attack (alpha) and defense (beta) states evolve via the
scaled Poisson score gradient with AR(1) mean-reversion (phi) and off-season decay:
  alpha_{h,t+1} = phi_t * alpha_{h,t} + kappa_att * (y_h - lambda_h) / sqrt(lambda_h + eps)
  beta_{a,t+1}  = phi_t * beta_{a,t}  - kappa_def * (y_h - lambda_h) / sqrt(lambda_h + eps)

Unlike static window refits, GAS-Poisson tracks rapid mid-season regime shifts
(manager changes, form surges, tactical tightenings) in O(N) time with zero future leakage.
Pure Python + ``math`` (zero external dependencies).
"""

from __future__ import annotations

from dataclasses import dataclass, field
import datetime as dt
import math
from typing import Any, Sequence

from quantfoot.config import DEFAULT_CONFIG
from quantfoot.models.xg_dixon_coles import (
    DEFAULT_MAX_GOALS,
    MatchObservation,
    derive_markets_from_matrix,
    score_matrix,
)

_GAS_CFG = DEFAULT_CONFIG.gas_poisson


@dataclass
class DynamicGASPoissonModel:
    """Koopman & Lit (2019) score-driven dynamic attack/defense Poisson model."""

    kappa_att: float = _GAS_CFG.kappa_att
    kappa_def: float = _GAS_CFG.kappa_def
    phi: float = _GAS_CFG.phi
    offseason_days: int = _GAS_CFG.offseason_days
    offseason_reversion: float = _GAS_CFG.offseason_reversion
    offseason_ramp_days: int = 14
    xg_weight: float = _GAS_CFG.xg_weight
    goal_cap: float = _GAS_CFG.goal_cap
    rho: float = _GAS_CFG.rho
    max_goals: int = DEFAULT_MAX_GOALS

    mu_home: float = _GAS_CFG.mu_home
    mu_away: float = _GAS_CFG.mu_away
    attack: dict[str, float] = field(default_factory=dict)
    defense: dict[str, float] = field(default_factory=dict)
    last_played: dict[str, dt.date] = field(default_factory=dict)
    games_played: dict[str, int] = field(default_factory=dict)

    def _effective_goals(self, m: MatchObservation) -> tuple[float, float]:
        gh = min(self.goal_cap, max(0.0, float(m.home_goals)))
        ga = min(self.goal_cap, max(0.0, float(m.away_goals)))
        if m.home_xg is not None and m.away_xg is not None:
            w = max(0.0, min(1.0, self.xg_weight))
            eh = (1.0 - w) * gh + w * min(self.goal_cap, max(0.0, float(m.home_xg)))
            ea = (1.0 - w) * ga + w * min(self.goal_cap, max(0.0, float(m.away_xg)))
            return eh, ea
        return gh, ga

    def _gap_factor(self, team: str, current_date: dt.date | None) -> float:
        """State shrink owed for the days since the team's last match (1.0 when unknown or same day)."""
        prev = self.last_played.get(team)
        if prev is None or current_date is None:
            return 1.0
        gap = max(0, (current_date - prev).days)
        if gap >= self.offseason_days:
            return self.offseason_reversion
        weekly = self.phi ** (gap / 7.0) if gap > 0 else 1.0
        # Sezon arası küçülmesine son ``offseason_ramp_days`` günde log ölçeğinde doğrusal geçiş: önceden 44. günde
        # ~0,91, 45. günde birden 0,65'ti (bir günlük fark takım gücünü %30 siliyordu).
        start = self.offseason_days - max(0, self.offseason_ramp_days)
        if gap <= start or self.offseason_ramp_days <= 0:
            return weekly
        t = (gap - start) / float(self.offseason_ramp_days)
        at_start = self.phi ** (start / 7.0) if start > 0 else 1.0
        return math.exp((1.0 - t) * math.log(at_start) + t * math.log(max(1e-9, self.offseason_reversion)))

    def _revert_for_gap(self, team: str, current_date: dt.date) -> None:
        if team not in self.last_played:
            self.attack.setdefault(team, 0.0)
            self.defense.setdefault(team, 0.0)
            return
        decay = self._gap_factor(team, current_date)
        self.attack[team] *= decay
        self.defense[team] *= decay

    def team_state(self, team: str, match_date: dt.date | None = None) -> tuple[float, float]:
        decay = self._gap_factor(team, match_date)
        return (self.attack.get(team, 0.0) * decay, self.defense.get(team, 0.0) * decay)

    def expected_goals(
        self, home: str, away: str, *, neutral: bool = False, match_date: dt.date | None = None
    ) -> tuple[float, float]:
        """Pre-match goal rates. With ``match_date`` the states first get the same gap decay that the
        next ``update`` applies, so a forecast after a break is not made from stale ratings."""
        ah, dh = self.team_state(home, match_date)
        aa, da = self.team_state(away, match_date)
        if neutral:
            base = 0.5 * (self.mu_home + self.mu_away)
            lh = math.exp(max(-2.2, min(2.2, base + ah - da)))
            la = math.exp(max(-2.2, min(2.2, base + aa - dh)))
        else:
            lh = math.exp(max(-2.2, min(2.2, self.mu_home + ah - da)))
            la = math.exp(max(-2.2, min(2.2, self.mu_away + aa - dh)))
        return round(max(0.15, min(5.5, lh)), 4), round(max(0.15, min(5.5, la)), 4)

    def update(self, match: MatchObservation) -> tuple[float, float]:
        """Strictly online one-step update: returns pre-match expected goals, then updates states."""
        self._revert_for_gap(match.home, match.date)
        self._revert_for_gap(match.away, match.date)

        lh, la = self.expected_goals(match.home, match.away, neutral=match.neutral)
        yh, ya = self._effective_goals(match)

        # Scaled Poisson score (inverse sqrt Fisher info stabilization)
        score_h = max(-2.5, min(2.5, (yh - lh) / math.sqrt(lh + 0.35)))
        score_a = max(-2.5, min(2.5, (ya - la) / math.sqrt(la + 0.35)))

        # Faster initial learning for newly seen teams, settling to kappa_att/kappa_def
        nh = self.games_played.get(match.home, 0)
        na = self.games_played.get(match.away, 0)
        boost_h = 1.0 + 0.65 * math.exp(-nh / 6.0)
        boost_a = 1.0 + 0.65 * math.exp(-na / 6.0)

        w = max(0.25, min(2.0, float(match.weight)))
        self.attack[match.home] = max(
            -1.4, min(1.4, self.attack[match.home] + w * self.kappa_att * boost_h * score_h)
        )
        self.defense[match.away] = max(
            -1.4, min(1.4, self.defense[match.away] - w * self.kappa_def * boost_a * score_h)
        )
        self.attack[match.away] = max(
            -1.4, min(1.4, self.attack[match.away] + w * self.kappa_att * boost_a * score_a)
        )
        self.defense[match.home] = max(
            -1.4, min(1.4, self.defense[match.home] - w * self.kappa_def * boost_h * score_a)
        )

        # Smooth online update of league scoring baselines (non-neutral matches)
        if not match.neutral:
            lr_mu = 0.025
            self.mu_home = max(-0.4, min(1.0, self.mu_home + lr_mu * score_h))
            self.mu_away = max(-0.6, min(0.9, self.mu_away + lr_mu * score_a))

        self.last_played[match.home] = match.date
        self.last_played[match.away] = match.date
        self.games_played[match.home] = nh + 1
        self.games_played[match.away] = na + 1
        return lh, la

    def fit(
        self,
        matches: Sequence[MatchObservation],
        *,
        as_of: dt.date | None = None,
    ) -> "DynamicGASPoissonModel":
        """Fit chronologically with zero future leakage."""
        valid = sorted(
            (m for m in matches if as_of is None or m.date <= as_of),
            key=lambda m: (m.date, m.home, m.away),
        )
        self.attack = {}
        self.defense = {}
        self.last_played = {}
        self.games_played = {}
        if not valid:
            return self

        # Initialize league log-baselines from first 15 matches (or all if small)
        init_slice = valid[: max(6, min(20, len(valid)))]
        h_vals = [self._effective_goals(m)[0] for m in init_slice]
        a_vals = [self._effective_goals(m)[1] for m in init_slice]
        self.mu_home = math.log(max(0.6, min(2.8, sum(h_vals) / len(h_vals))))
        self.mu_away = math.log(max(0.5, min(2.4, sum(a_vals) / len(a_vals))))

        for m in valid:
            self.update(m)
        return self

    def predict_match(
        self,
        home: str,
        away: str,
        *,
        neutral: bool = False,
        match_date: dt.date | None = None,
    ) -> dict[str, Any]:
        lh, la = self.expected_goals(home, away, neutral=neutral, match_date=match_date)
        mat = score_matrix(lh, la, rho=self.rho, max_goals=self.max_goals)
        markets = derive_markets_from_matrix(mat, lh, la, rho=self.rho)
        return {
            "home": home,
            "away": away,
            "lambda_home": lh,
            "lambda_away": la,
            **markets,
        }
