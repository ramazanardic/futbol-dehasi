"""QuantFoot: Quantitative Football Prediction & Value Betting Engine."""

from __future__ import annotations

from importlib import import_module

_EXPORTS: dict[str, tuple[str, str]] = {
    # QuantFoot Pro (Zero-Dependency 5-Model Engine)
    "DEFAULT_CONFIG": ("quantfoot.config", "DEFAULT_CONFIG"),
    "DailyCalibrationLoop": ("quantfoot.evaluation.daily_clv_loop", "DailyCalibrationLoop"),
    "MatchForecastInput": ("quantfoot.predictor", "MatchForecastInput"),
    "WorldClassPredictor": ("quantfoot.predictor", "WorldClassPredictor"),
    "predict_match": ("quantfoot.predictor", "predict_match"),
    # Legacy / Research NumPy-SciPy Exports (kept for backwards compatibility)
    "CausalRatingEngine": ("quantfoot.models.ratings", "CausalRatingEngine"),
    "DiagonalBivariatePoisson": ("quantfoot.models.bivariate_poisson", "DiagonalBivariatePoisson"),
    "TimeDecayedDixonColes": ("quantfoot.models.dixon_coles", "TimeDecayedDixonColes"),
    "devig": ("quantfoot.markets.devig", "devig"),
    "devig_batch": ("quantfoot.markets.devig", "devig_batch"),
    "expected_ah_ev": ("quantfoot.markets.pricing", "expected_ah_ev"),
    "kelly_fraction": ("quantfoot.strategy.kelly", "kelly_fraction"),
    "maclean_doubling_before_halving": ("quantfoot.strategy.kelly", "maclean_doubling_before_halving"),
    "optimize_correlated_kelly": ("quantfoot.strategy.kelly", "optimize_correlated_kelly"),
    "price_all_markets": ("quantfoot.markets.pricing", "price_all_markets"),
    "settle_asian_handicap": ("quantfoot.markets.pricing", "settle_asian_handicap"),
    "skellam_probabilities": ("quantfoot.markets.pricing", "skellam_probabilities"),
}

__all__ = list(_EXPORTS)


def __getattr__(name: str):
    if name in _EXPORTS:
        module_name, attr = _EXPORTS[name]
        value = getattr(import_module(module_name), attr)
        globals()[name] = value
        return value
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


def __dir__() -> list[str]:
    return sorted(set(globals()) | set(__all__))
