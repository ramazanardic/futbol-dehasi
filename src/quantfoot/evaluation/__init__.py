"""Proper scoring rules, walk-forward backtesting, and visual reporting."""

from __future__ import annotations

from importlib import import_module

_EXPORTS: dict[str, tuple[str, str]] = {
    "betting_metrics": ("quantfoot.evaluation.metrics", "betting_metrics"),
    "binary_ece": ("quantfoot.evaluation.metrics", "binary_ece"),
    "binary_log_loss_vec": ("quantfoot.evaluation.metrics", "binary_log_loss_vec"),
    "bootstrap_mean_ci": ("quantfoot.evaluation.metrics", "bootstrap_mean_ci"),
    "classwise_ece": ("quantfoot.evaluation.metrics", "classwise_ece"),
    "generate_backtest_charts": ("quantfoot.evaluation.reporting", "generate_backtest_charts"),
    "multiclass_brier": ("quantfoot.evaluation.metrics", "multiclass_brier"),
    "multiclass_log_loss": ("quantfoot.evaluation.metrics", "multiclass_log_loss"),
    "ranked_probability_score": ("quantfoot.evaluation.metrics", "ranked_probability_score"),
    "run_pinnacle_soft_backtest": ("quantfoot.evaluation.backtest", "run_pinnacle_soft_backtest"),
    "run_walk_forward_backtest": ("quantfoot.evaluation.backtest", "run_walk_forward_backtest"),
    "simulate_kelly_equity": ("quantfoot.evaluation.metrics", "simulate_kelly_equity"),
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
