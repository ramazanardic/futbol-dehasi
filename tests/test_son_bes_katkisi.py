from datetime import datetime

import pandas as pd
import pytest

from arastirma_sirala import rank, DRAW, FIRST, GOALS
from son_bes_katkisi import prepare, ODDS


def sample():
    def row(day, home, away):
        return dict(MatchDate=f"2025-01-{day:02}", Division="E0", HomeTeam=home, AwayTeam=away,
                    FTHome=2, FTAway=1, HTHome=1, HTAway=1, **dict.fromkeys(ODDS, 2.0))
    return pd.DataFrame([row(i, "A", "C") for i in range(1, 6)] +
                        [row(i, "D", "B") for i in range(1, 6)] + [row(6, "A", "B")])


def test_current_result_cannot_change_features():
    x = sample()
    x.loc[10, ["HTHome", "HTAway", "FTHome", "FTAway"]] = 0
    v = prepare(x).iloc[-1]
    assert v["HomeİY 1.5 Üst"] == v["AwayİY 1.5 Üst"] == 1
    assert v["HomeMS X"] == 0 and v["MS X"] == 1 and v["four"]


def test_invalid_half_is_not_a_zero():
    x = sample()
    x.loc[4, "HTHome"] = 7
    v = prepare(x).iloc[-1]
    assert pd.isna(v["HomeİY 1.5 Üst"]) and not v["four"]
    assert v["Home2.5 Üst"] == 1


def test_four_distinct_previous_fixtures():
    x = sample().drop(9)
    x.loc[4, "AwayTeam"] = "B"
    assert not prepare(x).iloc[-1]["four"]


def test_no_same_day_or_cross_league_leakage():
    x = sample()
    x.loc[4, "MatchDate"] = "2025-01-06"
    x.loc[9, "Division"] = "E1"
    v = prepare(x).query("AwayTeam == 'B' and HomeTeam == 'A'").iloc[0]
    assert pd.isna(v["HomeMS X"]) and pd.isna(v["AwayMS X"])


NOW = datetime.fromisoformat("2026-12-18T11:00:00+03:00")
M = dict(nesine_kod="1", mac="A – B", lig="E0", durum="Programda", saat_tsi="16:00")
R = dict(kod=1, home="A", away="B", lig="E0", ko="2026-12-18T13:00:00Z",
         t="2026-12-18T06:00:00Z", x12=[2, 3, 4], ou25=[2, 2], p={"14|1.5": [3, 2]})


def test_no_form_override_and_future_prices_ignored():
    future = dict(R, t="2026-12-18T10:00:00Z", p={"14|1.5": [5, 1.1]})
    got = rank([dict(M, notlar="Son beş maçın hepsi üst")], [future, R], NOW)
    assert got == rank([M], [R], NOW)
    assert got[DRAW][0][0] == pytest.approx(4 / 13)
    assert got[FIRST][0][0] == pytest.approx(.6)
    assert got[GOALS][0][0] == pytest.approx(2.67406, abs=.0001)


@pytest.mark.parametrize("change", [dict(isWomen=True), dict(home="C"),
                                    dict(ko="2026-12-18T14:00:00Z"), dict(ko="2026-12-18T07:00:00Z")])
def test_unverified_or_ineligible(change):
    assert not any(rank([M], [dict(R, **change)], NOW).values())


def test_close_and_partial_quote():
    later = dict(R, t="2026-12-18T07:00:00Z", p={"14|1.5": None}, x12=[2, None, 3])
    result = rank([M], [R, later], NOW)
    assert not result[DRAW] and not result[FIRST]
    assert result[GOALS]
    assert not any(rank([dict(M, durum="Ertelendi")], [R], NOW).values())
