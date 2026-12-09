"""Centralized, immutable default hyperparameters for the QuantFoot Pro 5-model engine.

All models and calibration routines accept explicit keyword overrides while drawing
their baseline defaults from this single source of truth.
"""

from __future__ import annotations

from dataclasses import dataclass, field
import math


@dataclass(frozen=True)
class DixonColesConfig:
    """Defaults for Hybrid Goals + xG Time-Decayed Dixon-Coles."""

    xi: float = 0.0018
    xg_weight: float = 0.60
    prior_strength: float = 4.0
    max_goal_credit: float = 4.5
    promoted_attack_prior: float = -0.18
    promoted_defense_prior: float = 0.18
    home_adv: float = 0.24
    rho: float = -0.10
    league_log_rate: float = math.log(1.30)
    max_goals: int = 10


@dataclass(frozen=True)
class GASPoissonConfig:
    """Defaults for Koopman & Lit (2019) Dynamic GAS-Poisson state-space model."""

    kappa_att: float = 0.085
    kappa_def: float = 0.080
    phi: float = 0.985
    offseason_days: int = 45
    offseason_reversion: float = 0.65
    xg_weight: float = 0.55
    goal_cap: float = 4.5
    rho: float = -0.08
    mu_home: float = math.log(1.48)
    mu_away: float = math.log(1.18)


@dataclass(frozen=True)
class CalibrationConfig:
    """Defaults for out-of-sample walk-forward ensemble calibration."""

    dixon_coles_weight: float = 0.35
    bivariate_poisson_weight: float = 0.25
    gas_poisson_weight: float = 0.25
    pi_ratings_weight: float = 0.15
    min_train_matches: int = 28
    refit_every: int = 15
    min_temperature: float = 0.90
    max_temperature: float = 1.35
    rps_guardrail_tolerance: float = 0.0005
    log_pool_l2: float = 0.02
    log_pool_steps: int = 120

    def fundamental_weights(self) -> dict[str, float]:
        return {
            "dixon_coles": self.dixon_coles_weight,
            "bivariate_poisson": self.bivariate_poisson_weight,
            "gas_poisson": self.gas_poisson_weight,
            "pi_ratings": self.pi_ratings_weight,
        }


@dataclass(frozen=True)
class QuantFootConfig:
    """Top-level immutable configuration bundle."""

    dixon_coles: DixonColesConfig = field(default_factory=DixonColesConfig)
    gas_poisson: GASPoissonConfig = field(default_factory=GASPoissonConfig)
    calibration: CalibrationConfig = field(default_factory=CalibrationConfig)


DEFAULT_CONFIG = QuantFootConfig()
