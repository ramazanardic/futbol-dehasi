"""Elo ad çözümleme: adaş ve yedek takımlar başka kulübün puanını almamalı."""

def test_clubelo_resolve_keeps_namesakes_and_reserves_apart():
    from quantfoot.data.elo_context import resolve_clubelo_rating

    ratings = {"barcelona": 2010.5, "barcelona guayaquil": 1576.7, "benfica": 1868.0}
    assert resolve_clubelo_rating("Barcelona SC", ratings) == 1576.7
    assert resolve_clubelo_rating("Benfica B", ratings) is None
    assert resolve_clubelo_rating("Benfica", ratings) == 1868.0
    assert resolve_clubelo_rating("FC Barcelona", ratings) == 2010.5


# Denetim K1: tek uzun kelime yetiyordu, "Sporting KC" Sporting CP'nin reytingini alıyordu.
_K1_MAP = {
    "sporting": 1838.4, "sporting kansas city": 1464.3, "royal pari": 1457.4, "nizhny novgorod": 1396.0,
    "atletico": 1760.6, "atletico goianiense": 1569.8, "braga": 1720.3, "raith rovers": 1560.9,
    "blau weiss linz": 1616.0, "tigres uanl": 1650.9, "universitatea cluj": 1624.4, "estudiantes": 1512.5,
}


def test_short_token_keeps_namesakes_apart():
    from quantfoot.data.elo_context import resolve_clubelo_rating as r

    assert r("Sporting KC", _K1_MAP) == 1464.3
    assert r("Pari NN", _K1_MAP) == 1396.0
    assert r("Atletico GO", _K1_MAP) == 1569.8
    no_alias = {k: v for k, v in _K1_MAP.items() if k not in ("sporting kansas city", "nizhny novgorod")}
    assert r("Sporting KC", no_alias) is None  # bilinmiyor, başka kulübün reytingi değil
    assert r("Pari NN", no_alias) is None
    assert r("Atletico XY", _K1_MAP) is None  # genel kelime tek başına yetmez


def test_abbreviations_still_resolve():
    from quantfoot.data.elo_context import resolve_clubelo_rating as r

    assert r("Sp Braga", _K1_MAP) == 1720.3
    assert r("Raith Rvs", _K1_MAP) == 1560.9
    assert r("BW Linz", _K1_MAP) == 1616.0
    assert r("U.A.N.L.- Tigres", _K1_MAP) == 1650.9
    assert r("U. Cluj", _K1_MAP) == 1624.4
    assert r("Estudiantes L.P.", _K1_MAP) == 1512.5
