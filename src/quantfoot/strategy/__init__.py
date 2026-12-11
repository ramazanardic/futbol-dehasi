"""Value detection, correlated Kelly portfolio optimization, CLV filters, and QuantFoot-v6 coupon builder."""

from __future__ import annotations

from importlib import import_module

_EXPORTS: dict[str, tuple[str, str]] = {
    "BetOpportunity": ("quantfoot.strategy.value", "BetOpportunity"),
    "CLVPreservationFilter": ("quantfoot.strategy.clv_filter", "CLVPreservationFilter"),
    "adaptive_kelly_stake": ("quantfoot.strategy.kelly", "adaptive_kelly_stake"),
    "baker_mchale_kelly_fraction": ("quantfoot.strategy.kelly", "baker_mchale_kelly_fraction"),
    "bayesian_log_odds_blend": ("quantfoot.strategy.value", "bayesian_log_odds_blend"),
    "evaluate_1x2_value": ("quantfoot.strategy.value", "evaluate_1x2_value"),
    "evaluate_halves_btts_value": ("quantfoot.strategy.value", "evaluate_halves_btts_value"),
    "evaluate_multimarket_value": ("quantfoot.strategy.value", "evaluate_multimarket_value"),
    "kelly_fraction": ("quantfoot.strategy.kelly", "kelly_fraction"),
    "maclean_doubling_before_halving": ("quantfoot.strategy.kelly", "maclean_doubling_before_halving"),
    "optimize_correlated_kelly": ("quantfoot.strategy.kelly", "optimize_correlated_kelly"),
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
