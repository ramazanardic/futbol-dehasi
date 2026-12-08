"""Market devigging, Asian handicap pricing, Skellam, overdispersed tail goals, and Omni-Market engine."""

from __future__ import annotations

from importlib import import_module

_EXPORTS: dict[str, tuple[str, str]] = {
    "BetBuilderQuote": ("quantfoot.markets.bet_builder", "BetBuilderQuote"),
    "BookmakerQuote": ("quantfoot.markets.consensus", "BookmakerQuote"),
    "CardDistribution": ("quantfoot.markets.corners_cards", "CardDistribution"),
    "CornerCardRatings": ("quantfoot.markets.corners_cards", "CornerCardRatings"),
    "CornerDistribution": ("quantfoot.markets.corners_cards", "CornerDistribution"),
    "DevigResult": ("quantfoot.markets.devig", "DevigResult"),
    "GoalTimingModel": ("quantfoot.markets.goal_timing", "GoalTimingModel"),
    "HTFT_OUTCOMES": ("quantfoot.markets.omni_markets", "HTFT_OUTCOMES"),
    "HalvesBttsSummary": ("quantfoot.markets.halves_btts", "HalvesBttsSummary"),
    "LineMovementSignal": ("quantfoot.markets.line_movement", "LineMovementSignal"),
    "OmniMarketBundle": ("quantfoot.markets.omni_markets", "OmniMarketBundle"),
    "Outcome": ("quantfoot.markets.goal_markets", "Outcome"),
    "PlayerProfile": ("quantfoot.markets.player_markets", "PlayerProfile"),
    "SharpConsensus": ("quantfoot.markets.consensus", "SharpConsensus"),
    "SharpSoftEdge": ("quantfoot.markets.line_movement", "SharpSoftEdge"),
    "SyntheticCoherenceReport": ("quantfoot.markets.consensus", "SyntheticCoherenceReport"),
    "TailGoalSummary": ("quantfoot.markets.tail_goals", "TailGoalSummary"),
    "adaptive_kelly_from_consensus": ("quantfoot.markets.consensus", "adaptive_kelly_from_consensus"),
    "analyze_line_movement": ("quantfoot.markets.line_movement", "analyze_line_movement"),
    "asian_handicap": ("quantfoot.markets.goal_markets", "asian_handicap"),
    "asian_total": ("quantfoot.markets.goal_markets", "asian_total"),
    "backtest_sharp_soft_and_steam": ("quantfoot.markets.line_movement", "backtest_sharp_soft_and_steam"),
    "benchmark_consensus_on_season_2627": ("quantfoot.markets.consensus", "benchmark_consensus_on_season_2627"),
    "book_overround": ("quantfoot.markets.devig", "book_overround"),
    "build_market_book": ("quantfoot.markets.market_book", "build_market_book"),
    "check_synthetic_coherence": ("quantfoot.markets.consensus", "check_synthetic_coherence"),
    "com_poisson_pmf": ("quantfoot.markets.tail_goals", "com_poisson_pmf"),
    "compute_halves_btts": ("quantfoot.markets.halves_btts", "compute_halves_btts"),
    "compute_omni_markets": ("quantfoot.markets.omni_markets", "compute_omni_markets"),
    "devig": ("quantfoot.markets.devig", "devig"),
    "devig_batch": ("quantfoot.markets.devig", "devig_batch"),
    "draw_no_bet": ("quantfoot.markets.goal_markets", "draw_no_bet"),
    "expected_ah_ev": ("quantfoot.markets.pricing", "expected_ah_ev"),
    "fit_tail_rates_from_markets": ("quantfoot.markets.tail_goals", "fit_tail_rates_from_markets"),
    "goal_probability": ("quantfoot.markets.goal_markets", "goal_probability"),
    "half_model_params": ("quantfoot.markets.halves_btts", "half_model_params"),
    "half_timing_profile": ("quantfoot.markets.halves_btts", "half_timing_profile"),
    "invert_ah_ou_1x2": ("quantfoot.markets.pricing", "invert_ah_ou_1x2"),
    "league_baseline": ("quantfoot.markets.corners_cards", "league_baseline"),
    "league_tail_params": ("quantfoot.markets.tail_goals", "league_tail_params"),
    "league_tail_regime": ("quantfoot.markets.tail_goals", "league_tail_regime"),
    "matrix_1x2": ("quantfoot.markets.tail_goals", "matrix_1x2"),
    "matrix_ah_home_win_share": ("quantfoot.markets.tail_goals", "matrix_ah_home_win_share"),
    "matrix_ah_outcomes": ("quantfoot.markets.tail_goals", "matrix_ah_outcomes"),
    "matrix_over_probability": ("quantfoot.markets.tail_goals", "matrix_over_probability"),
    "negative_binomial_score_matrix": ("quantfoot.markets.tail_goals", "negative_binomial_score_matrix"),
    "precision_weighted_consensus": ("quantfoot.markets.consensus", "precision_weighted_consensus"),
    "price_all_markets": ("quantfoot.markets.pricing", "price_all_markets"),
    "price_asian_markets": ("quantfoot.markets.goal_markets", "price_asian_markets"),
    "price_bet_builder": ("quantfoot.markets.bet_builder", "price_bet_builder"),
    "price_goal_markets": ("quantfoot.markets.goal_markets", "price_goal_markets"),
    "price_player_markets": ("quantfoot.markets.player_markets", "price_player_markets"),
    "regime_score_matrix": ("quantfoot.markets.tail_goals", "regime_score_matrix"),
    "settle_asian_handicap": ("quantfoot.markets.pricing", "settle_asian_handicap"),
    "sharp_soft_edge": ("quantfoot.markets.line_movement", "sharp_soft_edge"),
    "skellam_probabilities": ("quantfoot.markets.pricing", "skellam_probabilities"),
    "summarize_tail_goals": ("quantfoot.markets.tail_goals", "summarize_tail_goals"),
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


# Eagerly bind symbols whose names collide with a submodule (e.g. quantfoot.markets.devig)
# so importing the submodule first never shadows the re-exported function with the module object.
try:
    from quantfoot.markets.devig import devig as devig
except ImportError:
    pass
