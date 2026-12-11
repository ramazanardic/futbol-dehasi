from dataclasses import replace

import pytest

from quantfoot.data import fotmob, live_scan
from quantfoot.markets import inplay
from quantfoot.markets.inplay_engine import from_fotmob_details, reprice_inplay


@pytest.mark.parametrize("clock", ["90+7", "90'+7'"])
def test_added_time_reaches_pricer(clock):
    assert live_scan.parse_minute(clock, 2) == 97
    minute = fotmob.parse_minute({"short": clock})
    assert minute == 97
    raw = {"header": {"status": {"finished": False}, "teams": [{"score": 1}, {"score": 0}]}}
    state = from_fotmob_details(fotmob.parse_details(raw), minute=minute, pre_mu_home=1.6,
                                pre_mu_away=1.1, stoppage=8)
    at_95 = reprice_inplay(replace(state, minute=95))
    at_97 = reprice_inplay(state)
    past_minimum = reprice_inplay(replace(state, minute=99))
    assert at_97.minute == 97
    assert at_95.rem_mu_away > at_97.rem_mu_away > 0
    assert at_97.live_1x2["MS 0"] > 0
    assert past_minimum.next_goal["Gol Olmaz"] < 1
    raw["header"]["status"]["finished"] = True
    ended = from_fotmob_details(fotmob.parse_details(raw), minute=minute, pre_mu_home=1.6, pre_mu_away=1.1)
    final = reprice_inplay(ended)
    assert final.live_1x2 == {"MS 1": 1, "MS 0": 0, "MS 2": 0}
    assert final.top_final_scores == {"1-0": 1}
    assert final.next_goal["Gol Olmaz"] == 1


def test_live_scan_remaining_rates_require_final_status_to_settle():
    state = inplay.LiveState(minute=99, home_goals=1, stoppage=8)
    assert min(inplay.remaining_lambdas(1.6, 1.1, state)[:2]) > 0
    assert inplay.remaining_lambdas(1.6, 1.1, replace(state, finished=True))[:2] == (0, 0)


def test_fotmob_keeps_seconds_when_added_time_clock_is_available():
    assert fotmob.parse_minute({"long": "97:30", "short": "90+7"}) == 97.5
