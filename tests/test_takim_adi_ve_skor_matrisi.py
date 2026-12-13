"""Korumalar: Madrid takım adları karışmaz, skor matrisi fiyatlaması bozuk girdiyi reddeder.

Bu testler main'e hiç birleşmemiş iki eski daldan alındı (fix/audit-data-integrity-20261206,
fix/score-probability-guards-20261207); korudukları kod main'de var ama testleri yoktu.
"""

import numpy as np
import pytest

from quantfoot.data.match_dossier import name_similarity
from quantfoot.data.protected_team_names import madrid_team_identity
from quantfoot.markets.pricing import expected_ah_ev, fair_ah_odds, over_under_probability, price_all_markets


@pytest.mark.parametrize("query", ["Atl Madrid", "Ath Madrid", "Atl. Madrid", "Atlético Madrid",
                                   "Club Atlético de Madrid", "Atlético de Madrid SAD"])
def test_atletico_names_match_atletico_not_real(query):
    assert name_similarity(query, "Ath Madrid") == 1
    assert name_similarity(query, "Real Madrid") == 0


@pytest.mark.parametrize("reserve", ["Atl Madrid B", "Atl Madrid U19", "Atl Madrid (K)", "Atl Madrid C"])
def test_madrid_reserve_squads_do_not_cross(reserve):
    assert name_similarity("Atl Madrid", reserve) == 0
    assert name_similarity("Real Madrid", "Real Madrid B") == 0
    assert madrid_team_identity("Real Madrid Castilla") == madrid_team_identity("Real Madrid II")


@pytest.mark.parametrize("matrix", [
    np.zeros((2, 2)), np.empty((0, 2)), np.ones(2),
    np.array([[np.nan, 1.0]]), np.array([[np.inf, 1.0]]), np.array([[-0.2, 1.2]]),
])
def test_score_matrix_pricing_rejects_invalid_mass(matrix):
    for check in (
        price_all_markets,
        lambda m: over_under_probability(m, 2.5),
        lambda m: expected_ah_ev(m, -0.5, 2.0),
        lambda m: fair_ah_odds(m, -0.5),
    ):
        with pytest.raises(ValueError, match="Score matrix"):
            check(matrix)


def test_score_matrix_pricing_handles_large_finite_weights():
    weights = np.full((2, 2), 1e308)
    assert price_all_markets(weights)["1x2"] == pytest.approx({"H": .25, "D": .5, "A": .25})


def test_milan_clubs_and_cross_region_homonyms_never_cross():
    assert name_similarity("Inter Milan", "Internazionale") == 1.0
    assert name_similarity("Inter Milan", "AC Milan") == 0.0
    assert name_similarity("Inter Milan", "Milan") == 0.0
    assert name_similarity("Internazionale", "SC Internacional") == 0.0
    assert name_similarity("Inter", "Inter Miami") == 0.0

    for a, b in (
        ("Arsenal", "Arsenal de Sarandi"),
        ("FC Barcelona", "Barcelona SC"),
        ("1. FC Köln", "Fortuna Köln"),
        ("Hertha BSC", "FC Hertha Wels"),
        ("Aris", "Aris Limassol"),
        ("Olympiacos", "Olympiakos Nicosia"),
        ("Independiente", "Independiente del Valle"),
        ("Hibernian", "Hibernians"),
        ("Manchester United", "Colchester United"),
        ("Manchester United", "United FC"),
    ):
        assert name_similarity(a, b) < 0.80, f"Yanlış eşleşme: {a} vs {b}"


def test_short_dutch_portuguese_and_club_nxt_aliases():
    assert name_similarity("PSV", "PSV Eindhoven") == 1.0
    assert name_similarity("NEC", "NEC Nijmegen") == 1.0
    assert name_similarity("AVS", "AVS Futebol SAD") == 1.0
