"""Denetim O51: geçmiş maç zenginleştirmesi bugünün değil maç tarihinin sezonunu kullanır."""

import pandas as pd

from quantfoot.data.soccerdata_bridge import SoccerDataClient, SoccerDataResult


def _client(calls):
    c = SoccerDataClient.__new__(SoccerDataClient)

    def understat_team_xg(league, season, *, summarize=True, force_cache=False, asof=None):
        calls.append(("understat", season, force_cache))
        return SoccerDataResult(source="Understat", ok=True, data=pd.DataFrame())

    def understat_player_stats(league, season, *, force_cache=False):
        calls.append(("players", season, force_cache))
        return SoccerDataResult(source="Understat", ok=True, data=pd.DataFrame())

    def espn_schedule(league, season, *, force_cache=False):
        calls.append(("espn", season, force_cache))
        return SoccerDataResult(source="ESPN", ok=True, data=pd.DataFrame())

    c.understat_team_xg, c.understat_player_stats, c.espn_schedule = understat_team_xg, understat_player_stats, espn_schedule
    return c


def test_gecmis_mac_kendi_sezonunu_ve_onbellegi_kullanir():
    calls = []
    ctx = _client(calls).enrich_match("Arsenal", "Chelsea", "E0", date="2024-03-02", sources=("understat", "espn"))
    assert ctx.season == "2324"
    assert ("understat", "2324", True) in calls and ("espn", "2324", True) in calls


def test_yaklasan_mac_onbellegi_tazeler():
    calls = []
    _client(calls).enrich_match("Arsenal", "Chelsea", "E0", sources=("espn",))
    assert calls and all(fc is False for _, _, fc in calls)


def test_acik_sezon_ve_onbellek_secimi_korunur():
    calls = []
    ctx = _client(calls).enrich_match("Arsenal", "Chelsea", "E0", season="2223", date="2024-03-02",
                                      sources=("espn",), force_cache=False)
    assert ctx.season == "2223" and calls == [("espn", "2223", False)]
