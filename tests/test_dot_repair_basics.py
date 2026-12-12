import csv
from pathlib import Path

import pytest

from quantfoot.data.oddsmath import _norm_team, _team_sim, is_youth_or_reserve_match
ROOT = Path(__file__).resolve().parents[1]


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


def test_manual_dispatch_config_never_interpolates_input_in_run_script():
    text = (ROOT / ".github/workflows/global-odds.yml").read_text()
    refs = [s.strip() for s in text.splitlines() if "github.event.inputs.light" in s]
    assert refs and all(s.startswith("LIGHT_WINDOW:") for s in refs)
    assert text.count('--light "$LIGHT_WINDOW"') == 1  # retry reconciles saved prices without refetching
    assert '--reconcile-refresh "$backup"' in text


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
