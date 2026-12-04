"""Probability guards do not rewrite any price, forecast or odds."""
from quantfoot.data.probability_consistency import btts_conflicts, canonical_btts


def test_impossible_both_halves_is_refused_instead_of_lowered():
    rows = [{"name": "İki Yarıda KG Var", "fair_prob": .02546, "odds": 16},
            {"name": "2Y KG Var", "fair_prob": .02444, "odds": 14},
            {"name": "KG Var", "fair_prob": .08949, "odds": 4}]
    assert btts_conflicts(rows) == {"İki Yarıda KG Var": ["2Y KG Var"]}
    assert rows[0] == {"name": "İki Yarıda KG Var", "fair_prob": .02546, "odds": 16}


def test_equivalent_market_aliases_and_complements_have_same_guard():
    rows = [{"name": "İY KG Var & 2Y KG Var", "fair_prob": .1},
            {"name": "2. Yarı KG Yok", "fair_prob": .95}]
    assert btts_conflicts(rows) == {"İki Yarıda KG Var": ["2Y KG Var"]}
    assert canonical_btts("DEĞİL(2. Yarı KG Yok)") == ("2Y KG Var", False)


def test_missing_parent_is_not_fabricated_and_rounding_does_not_veto():
    rows = [{"name": "İki Yarıda KG Var", "fair_prob": .10001},
            {"name": "2Y KG Var", "fair_prob": .1}, {"name": "İY KG Var", "fair_prob": None}]
    assert btts_conflicts(rows) == {}


def test_conflicting_duplicate_prices_are_detected_separately():
    rows = [{"name": "2Y KG Var", "fair_prob": .25},
            {"name": "2Y KG Yok", "fair_prob": .72}]
    assert btts_conflicts(rows) == {"2Y KG Var": ["2Y KG Var"]}
