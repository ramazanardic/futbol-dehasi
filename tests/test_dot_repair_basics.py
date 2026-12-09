import csv
import datetime as dt
import re
from pathlib import Path

import pytest

from quantfoot.coupons.coupon_rules import same_kickoff_window
from quantfoot.coupons.pazar_politikasi import policy_reason, user_removed_reason
from quantfoot.data.oddsmath import _norm_team, _team_sim, is_youth_or_reserve_match
from quantfoot.markets import korner_banko
from quantfoot.markets.market_calibration import nesine_league_to_division

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("name", ["0,5 Alt", "İY 1,5 Alt", "MS 1 & 1,5 Alt"])
def test_formerly_removed_goal_market_handles_comma(name):
    assert user_removed_reason(name) is None


def test_division_accepts_code_and_dated_label_only():
    assert nesine_league_to_division("E0") == "E0"
    assert nesine_league_to_division("İngiltere Premier Lig, 2026/27") == "E0"
    assert nesine_league_to_division("İngiltere Premier Lig, Kadınlar") is None


@pytest.mark.parametrize("line", [9.5, 10.5, 13.5])
def test_corner_under_is_available_if_calibration_allows(line, monkeypatch):
    name = f"Korner {line} Alt"
    monkeypatch.setattr(korner_banko, "flag_on", lambda: True)
    monkeypatch.setattr(korner_banko, "valid_selections", lambda: frozenset({name}))
    assert korner_banko.banko_name_allowed(name)
    assert policy_reason(name, .85, "E0", banko=True, policy={}) is None


@pytest.mark.parametrize("a,b", [("Real Madrid", "Atletico Madrid"), ("PSV Eindhoven", "FC Eindhoven"),
                                ("FC Barcelona", "FC Barcelona B"), ("FC Barcelona", "FC Barcelona (w)"),
                                ("Barcelona U19", "Barcelona U21")])
def test_different_teams_have_distinct_identity(a, b):
    assert _norm_team(a) != _norm_team(b)
    assert _team_sim(a, b) == 0


def test_team_identity_keeps_turkish_letters_and_real_reserves():
    assert _norm_team("Iğdır FK") == _norm_team("Igdir")
    assert not is_youth_or_reserve_match("Türkiye 1. Lig", "Gençlerbirliği", "Boluspor")
    assert is_youth_or_reserve_match("Örnek Lig", "Bayern Münih II", "Başka Kulüp")
    assert not is_youth_or_reserve_match("İtalya Serie B", "Bari", "Venezia")


def test_kickoff_comparison_uses_istanbul_and_time_only_alignment():
    assert same_kickoff_window("2026-11-29T12:00:00Z", "2026-11-29 15:00", minutes=0)
    assert same_kickoff_window("15:00", "2026-11-29 15:00", minutes=0)
    assert not same_kickoff_window("2026-11-30T15:00:00+03:00", "2026-11-29 15:00", minutes=60)


def test_manual_dispatch_config_never_interpolates_input_in_run_script():
    text = (ROOT / ".github/workflows/global-odds.yml").read_text()
    refs = [s.strip() for s in text.splitlines() if "github.event.inputs.light" in s]
    assert refs and all(s.startswith("LIGHT_WINDOW:") for s in refs)
    assert text.count('--light "$LIGHT_WINDOW"') == 2


@pytest.mark.skipif(
    not (ROOT / "data/matches.csv").exists(),
    reason="data/matches.csv archive is not tracked in this repo",
)
def test_verified_wolves_halftime_in_main_data():
    with (ROOT / "data/matches.csv").open(encoding="utf-8", newline="") as stream:
        rows = [r for r in csv.DictReader(stream) if (r["Division"],r["MatchDate"],r["HomeTeam"],r["AwayTeam"]) ==
                ("E0","2022-03-10","Wolves","Watford")]
    assert len(rows) == 1
    r = rows[0]
    assert tuple(float(r[k]) for k in ("HTHome", "HTAway", "FTHome", "FTAway")) == (3, 0, 4, 0)
