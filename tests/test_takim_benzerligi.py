"""Denetim Y23: yalnız genel ön ek paylaşan farklı kulüpler eşleşmemeli; tek takımlık aramalar belirsizse boş döner."""

import pytest

from quantfoot.data.oddsmath import _team_sim, unique_team_match
from quantfoot.data.web_research import RF_MIN_SIM, table_entry


@pytest.mark.parametrize(
    "a, b",
    [
        ("Real Madrid", "Real Sociedad"),
        ("Atletico Mineiro", "Atletico Madrid"),
        ("Dinamo Zagreb", "Dinamo Bucuresti"),
        ("Universidad Catolica", "Universidad de Chile"),
        ("West Brom", "West Ham"),
        ("Sheffield United", "Sheffield Weds"),
    ],
)
def test_farkli_kulupler_esik_altinda(a, b):
    assert _team_sim(a, b) < 0.62


@pytest.mark.parametrize(
    "a, b",
    [
        ("Din. Bucuresti", "Dinamo Bucuresti"),
        ("atletico mg", "atletico mineiro"),
        ("atletico clube portugal", "atletico cp"),
        ("Bayern Munich", "Bayern Munchen"),
        ("Athletic Bilbao", "Athletic Club"),
        ("Real Betis", "Betis"),
        ("Celta", "Celta Vigo"),
        ("sheffield wednesday", "Sheffield Weds"),
        ("Olympiakos", "Olympiacos"),
    ],
)
def test_ayni_kulup_eslesir(a, b):
    assert _team_sim(a, b) >= 0.80


def test_belirsiz_arama_bos_doner():
    lig = ["Guangzhou City", "Guangzhou R&F", "Shanghai Shenhua"]
    assert unique_team_match("Guangzhou", lig, 0.80) is None
    assert unique_team_match("Shanghai Shenhua FC", lig, 0.80) == "Shanghai Shenhua"
    assert unique_team_match("Guangzhou City", lig, 0.80) == "Guangzhou City"
    assert unique_team_match("Real Madrid", ["Real Sociedad", "Getafe"], 0.62) is None


def test_puan_tablosu_yanlis_takima_baglanmaz():
    def satir(t, r):
        return {"team": t, "rank": r, "points": 30 - r, "played": 15, "wins": 9, "draws": 3, "losses": 3, "goal_diff": 5}

    tablo = [satir("Real Sociedad", 1), satir("Getafe", 2)]
    assert table_entry(tablo, "Real Madrid") is None
    assert table_entry(tablo, "Real Sociedad")["rank"] == 1
    assert RF_MIN_SIM == 0.80
