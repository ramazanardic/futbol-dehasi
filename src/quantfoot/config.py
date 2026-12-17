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

    # xi 0.0018 -> 0.003 (half-life ~230 days): walk-forward vs Pinnacle closing, 22 leagues,
    # validation seasons 2021/22-2022/23: RPS gap 3.44% -> 3.32% (scripts/model_piyasa_karsilastirma.py).
    xi: float = 0.003
    xg_weight: float = 0.60
    prior_strength: float = 4.0
    max_goal_credit: float = 4.5
    # Terfi eden takım öncülü (yalnız en üst ligde, geçen sezon ligde olmayan takıma; open_matchday işaretler).
    # Ölçüm: 11 üst lig, 2021/22-2024/25, ilk 12 haftada terfi eden takımın maçı (1002 maç), yalnız o sezonun
    # maçlarıyla kurulan model: 1X2 log kaybı işaretsiz 1,0200 -> işaretli 1,0119 (fark -0,0080 ± 0,0034).
    # Sezon ortalaması (-0,13/+0,05) öncül olarak denendi, daha az kazandırdı (-0,0047): büzülme öncülü kısmen
    # uyguladığından daha güçlü öncül daha iyi oturuyor (scripts/terfi_oncul_olcum.py).
    promoted_attack_prior: float = -0.18
    promoted_defense_prior: float = 0.18
    home_adv: float = 0.24
    rho: float = -0.10
    league_log_rate: float = math.log(1.30)
    max_goals: int = 10


@dataclass(frozen=True)
class MarketRatingsConfig:
    """Defaults for the market-implied ratings model (quantfoot.models.market_ratings).

    Chosen on validation seasons 2021/22-2022/23 (22 leagues, 15,621 matches) against the Pinnacle
    closing price: RPS gap 3.44% (goals-only Dixon-Coles) -> 1.59%. Fast decay and light shrinkage
    only pay off because implied rates are far less noisy than goals; on goals alone they hurt.
    """

    xi: float = 0.012
    prior_strength: float = 0.3
    market_weight: float = 0.80
    min_coverage: float = 0.30
    ensemble_prior_weight: float = 0.85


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
    # Ridge toward the prior weights (not uniform). Chosen on 2021/22 -> 2022/23 walk-forward predictions.
    log_pool_l2: float = 0.0005
    log_pool_steps: int = 120

    def fundamental_weights(self) -> dict[str, float]:
        return {
            "dixon_coles": self.dixon_coles_weight,
            "bivariate_poisson": self.bivariate_poisson_weight,
            "gas_poisson": self.gas_poisson_weight,
            "pi_ratings": self.pi_ratings_weight,
        }


@dataclass(frozen=True)
class BivariatePoissonConfig:
    """Defaults for Karlis & Ntzoufras (2003) Diagonal-Inflated Bivariate Poisson model."""

    xg_weight: float = 0.60
    time_decay_xi: float = 0.0018
    reg_lambda: float = 0.06
    goal_cap: float = 4.5
    max_goals: int = 10
    home_adv: float = 0.24
    intercept: float = 0.22
    lambda3: float = 0.12
    diag_inflation: float = 0.02


@dataclass(frozen=True)
class PiRatingsConfig:
    """Defaults for Constantinou & Fenton (2013) Home/Away Pi-Ratings."""

    lam: float = 0.035
    gamma: float = 0.70
    c: float = 3.0
    base_total_goals: float = 2.65
    xg_blend: float = 0.45


@dataclass(frozen=True)
class FusionConfig:
    """Weight of the sharp price in the final forecast when one is available (quantfoot.predictor).

    Walk-forward, 22 leagues, 2023/24-2024/25, 15,445 matches with a Pinnacle opening price
    (reports/research/model_vs_piyasa.md): pooling any model into the opening price raises RPS
    (w_model 0 -> 0.2025, 0.10 -> 0.2026, 0.55 -> 0.2034), and the pooling test puts the model weight at
    0.00 [0.00, 0.03]; 0.97 sits at the upper end of that interval. Confirmed line-ups do not justify a
    larger model share: on 10,267 big-five matches the starting XI adds nothing to the closing price and
    about a quarter of the opening-to-closing improvement to the opening price
    (reports/research/ilk11_piyasa.md), so the remedy for an early price is a fresh price after line-ups.
    The engine audit (reports/research/motor_denetimi.md) measured the old 0.90 against the closing
    price: it moved the draw from 26.0% to 26.5% (actual 26.3%) and raised the log-loss.
    """

    market_weight: float = 0.97
    max_market_weight: float = 0.97


@dataclass(frozen=True)
class QuantFootConfig:
    """Top-level immutable configuration bundle."""

    dixon_coles: DixonColesConfig = field(default_factory=DixonColesConfig)
    market_ratings: MarketRatingsConfig = field(default_factory=MarketRatingsConfig)
    bivariate_poisson: BivariatePoissonConfig = field(default_factory=BivariatePoissonConfig)
    gas_poisson: GASPoissonConfig = field(default_factory=GASPoissonConfig)
    pi_ratings: PiRatingsConfig = field(default_factory=PiRatingsConfig)
    calibration: CalibrationConfig = field(default_factory=CalibrationConfig)
    fusion: FusionConfig = field(default_factory=FusionConfig)


DEFAULT_CONFIG = QuantFootConfig()
