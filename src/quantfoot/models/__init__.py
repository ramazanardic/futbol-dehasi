"""Predictive football models, state-space ratings, GAP ratings, Weibull copula, and calibration."""

from __future__ import annotations

from importlib import import_module

_EXPORTS: dict[str, tuple[str, str]] = {
    "BivariatePoissonModel": ("quantfoot.models.bivariate_poisson", "BivariatePoissonModel"),
    "CausalRatingEngine": ("quantfoot.models.ratings", "CausalRatingEngine"),
    "DiagonalBivariatePoisson": ("quantfoot.models.bivariate_poisson", "DiagonalBivariatePoisson"),
    "DynamicGASPoissonModel": ("quantfoot.models.dynamic_gas_poisson", "DynamicGASPoissonModel"),
    "FootballGlicko2": ("quantfoot.models.glicko2", "FootballGlicko2"),
    "FundamentalEnsemble": ("quantfoot.models.ensemble", "FundamentalEnsemble"),
    "GASPoissonModel": ("quantfoot.models.gas_poisson", "GASPoissonModel"),
    "HybridXGDixonColes": ("quantfoot.models.xg_dixon_coles", "HybridXGDixonColes"),
    "KalmanPoissonModel": ("quantfoot.models.kalman", "KalmanPoissonModel"),
    "OrderedLogit3Class": ("quantfoot.models.ordinal", "OrderedLogit3Class"),
    "PYRAMID_DIVISIONS": ("quantfoot.models.pyramid", "PYRAMID_DIVISIONS"),
    "PiRatingsModel": ("quantfoot.models.pi_ratings", "PiRatingsModel"),
    "TimeDecayedDixonColes": ("quantfoot.models.dixon_coles", "TimeDecayedDixonColes"),
    "WheatcroftGAPRatings": ("quantfoot.models.gap_ratings", "WheatcroftGAPRatings"),
    "apply_dirichlet": ("quantfoot.models.ensemble", "apply_dirichlet"),
    "apply_temperature": ("quantfoot.models.ensemble", "apply_temperature"),
    "fit_dirichlet_odir": ("quantfoot.models.ensemble", "fit_dirichlet_odir"),
    "fit_temperature_scaling": ("quantfoot.models.ensemble", "fit_temperature_scaling"),
    "frank_copula_score_matrix": ("quantfoot.models.weibull_copula", "frank_copula_score_matrix"),
    "weibull_alpha_table": ("quantfoot.models.weibull_copula", "weibull_alpha_table"),
    "weibull_count_pmf": ("quantfoot.models.weibull_copula", "weibull_count_pmf"),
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
