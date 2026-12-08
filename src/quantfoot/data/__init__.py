"""Data loading, hygiene, live ESPN/OddsMath/Transfermarkt intelligence, and box-score xG estimation."""

from __future__ import annotations

from importlib import import_module

_EXPORTS: dict[str, tuple[str, str]] = {
    "BoxScoreXGModel": ("quantfoot.data.xg_proxy", "BoxScoreXGModel"),
    "DEFAULT_LEAGUES": ("quantfoot.data.loader", "DEFAULT_LEAGUES"),
    "LEAGUE_NAMES": ("quantfoot.data.loader", "LEAGUE_NAMES"),
    "LiveFixture": ("quantfoot.data.live_espn", "LiveFixture"),
    "SOCCERDATA_LEAGUES": ("quantfoot.data.soccerdata_bridge", "SOCCERDATA_LEAGUES"),
    "SoccerDataClient": ("quantfoot.data.soccerdata_bridge", "SoccerDataClient"),
    "SoccerDataMatchContext": ("quantfoot.data.soccerdata_bridge", "SoccerDataMatchContext"),
    "SoccerDataResult": ("quantfoot.data.soccerdata_bridge", "SoccerDataResult"),
    "TM_LEAGUE_MAP": ("quantfoot.data.absences", "TM_LEAGUE_MAP"),
    "american_to_decimal": ("quantfoot.data.live_espn", "american_to_decimal"),
    "annotate_club_absences": ("quantfoot.data.absences", "annotate_club_absences"),
    "build_side_alerts": ("quantfoot.data.absences", "build_side_alerts"),
    "configure_soccerdata": ("quantfoot.data.soccerdata_bridge", "configure_soccerdata"),
    "evaluate_hourly_weather": ("quantfoot.data.weather", "evaluate_hourly_weather"),
    "fetch_api_football_references": ("quantfoot.data.api_football", "fetch_api_football_references"),
    "fetch_club_squad_stats": ("quantfoot.data.absences", "fetch_club_squad_stats"),
    "fetch_espn_slate": ("quantfoot.data.live_espn", "fetch_espn_slate"),
    "fetch_matchday_absences": ("quantfoot.data.absences", "fetch_matchday_absences"),
    "fetch_matchday_weather": ("quantfoot.data.weather", "fetch_matchday_weather"),
    "fetch_oddsmath_day": ("quantfoot.data.oddsmath", "fetch_oddsmath_day"),
    "fetch_oddsmath_event_odds": ("quantfoot.data.oddsmath", "fetch_oddsmath_event_odds"),
    "fetch_oddsmath_references": ("quantfoot.data.oddsmath", "fetch_oddsmath_references"),
    "fetch_oddspapi_references": ("quantfoot.data.oddspapi", "fetch_oddspapi_references"),
    "fetch_the_odds_api_slate": ("quantfoot.data.live_espn", "fetch_the_odds_api_slate"),
    "fetch_tm_league": ("quantfoot.data.absences", "fetch_tm_league"),
    "format_tm_absence_brief": ("quantfoot.data.absences", "format_tm_absence_brief"),
    "load_international_history": ("quantfoot.data.live_espn", "load_international_history"),
    "load_matches": ("quantfoot.data.loader", "load_matches"),
    "load_season_history_overrides": ("quantfoot.data.loader", "load_season_history_overrides"),
    "load_tipsaudit": ("quantfoot.data.loader", "load_tipsaudit"),
    "match_event_to_oddsmath": ("quantfoot.data.oddsmath", "match_event_to_oddsmath"),
    "merge_match_history": ("quantfoot.data.soccerdata_bridge", "merge_match_history"),
    "normalize_international_team": ("quantfoot.data.live_espn", "normalize_international_team"),
    "normalize_match_history_df": ("quantfoot.data.soccerdata_bridge", "normalize_match_history_df"),
    "oddsmath_to_reference": ("quantfoot.data.oddsmath", "oddsmath_to_reference"),
    "POPULAR_OPEN_MATCHDAY_LEAGUES": ("quantfoot.data.open_matchday", "POPULAR_LEAGUES"),
    "backtest_open_matchday_league": ("quantfoot.data.open_matchday", "backtest_open_matchday_league"),
    "estimate_shot_proxy_xg": ("quantfoot.data.open_matchday", "estimate_shot_proxy_xg"),
    "fetch_clubelo_ratings": ("quantfoot.data.elo_context", "fetch_clubelo_ratings"),
    "fetch_open_matchday_catalog": ("quantfoot.data.open_matchday", "fetch_open_matchday_catalog"),
    "forecast_open_matchday_league": ("quantfoot.data.open_matchday", "forecast_open_matchday_league"),
    "load_local_absences": ("quantfoot.data.elo_context", "load_local_absences"),
    "parse_open_matchday_results_csv": ("quantfoot.data.open_matchday", "parse_results_csv"),
    "resolve_clubelo_rating": ("quantfoot.data.elo_context", "resolve_clubelo_rating"),
    "resolve_tm_league_codes": ("quantfoot.data.absences", "resolve_tm_league_codes"),
    "summarize_understat_teams": ("quantfoot.data.soccerdata_bridge", "summarize_understat_teams"),
    "supported_sources": ("quantfoot.data.soccerdata_bridge", "supported_sources"),
    "to_quantfoot_division": ("quantfoot.data.soccerdata_bridge", "to_quantfoot_division"),
    "to_soccerdata_league": ("quantfoot.data.soccerdata_bridge", "to_soccerdata_league"),
    "understat_to_player_profiles": ("quantfoot.data.soccerdata_bridge", "understat_to_player_profiles"),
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
