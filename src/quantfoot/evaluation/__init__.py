"""Proper scoring rules, walk-forward backtesting, and visual reporting."""

from __future__ import annotations

from importlib import import_module

_EXPORTS: dict[str, tuple[str, str]] = {
    "BrierDecomposition": ("quantfoot.evaluation.clv_tracker", "BrierDecomposition"),
    "CLVReport": ("quantfoot.evaluation.clv_tracker", "CLVReport"),
    "CORPDecomposition": ("quantfoot.evaluation.clv_tracker", "CORPDecomposition"),
    "DailyCalibrationLoop": ("quantfoot.evaluation.daily_clv_loop", "DailyCalibrationLoop"),
    "LogPoolTestResult": ("quantfoot.evaluation.clv_tracker", "LogPoolTestResult"),
    "betting_metrics": ("quantfoot.evaluation.metrics", "betting_metrics"),
    "binary_ece": ("quantfoot.evaluation.metrics", "binary_ece"),
    "binary_log_loss_vec": ("quantfoot.evaluation.metrics", "binary_log_loss_vec"),
    "bootstrap_mean_ci": ("quantfoot.evaluation.metrics", "bootstrap_mean_ci"),
    "brier_decomposition": ("quantfoot.evaluation.clv_tracker", "brier_decomposition"),
    "classwise_ece": ("quantfoot.evaluation.metrics", "classwise_ece"),
    "clv_significance": ("quantfoot.evaluation.clv_tracker", "clv_significance"),
    "compute_clv": ("quantfoot.evaluation.clv_tracker", "compute_clv"),
    "compute_clv_1x2": ("quantfoot.evaluation.daily_clv_loop", "compute_clv_1x2"),
    "corp_reliability_decomposition": ("quantfoot.evaluation.clv_tracker", "corp_reliability_decomposition"),
    "generate_backtest_charts": ("quantfoot.evaluation.reporting", "generate_backtest_charts"),
    "multiclass_brier": ("quantfoot.evaluation.metrics", "multiclass_brier"),
    "multiclass_log_loss": ("quantfoot.evaluation.metrics", "multiclass_log_loss"),
    "optimal_log_pool_weight": ("quantfoot.evaluation.clv_tracker", "optimal_log_pool_weight"),
    "pav_isotonic": ("quantfoot.evaluation.clv_tracker", "pav_isotonic"),
    "propose_family_calibration_update": ("quantfoot.evaluation.clv_tracker", "propose_family_calibration_update"),
    "ranked_probability_score": ("quantfoot.evaluation.metrics", "ranked_probability_score"),
    "record_daily_picks": ("quantfoot.evaluation.clv_ledger", "record_daily_picks"),
    "run_pinnacle_soft_backtest": ("quantfoot.evaluation.backtest", "run_pinnacle_soft_backtest"),
    "run_walk_forward_backtest": ("quantfoot.evaluation.backtest", "run_walk_forward_backtest"),
    "settle_ledger": ("quantfoot.evaluation.clv_ledger", "settle_ledger"),
    "simulate_kelly_equity": ("quantfoot.evaluation.metrics", "simulate_kelly_equity"),
    "summarize_clv_ledger": ("quantfoot.evaluation.clv_ledger", "summarize_clv_ledger"),
    "update_closing_lines": ("quantfoot.evaluation.clv_ledger", "update_closing_lines"),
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
