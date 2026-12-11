"""Elo ad çözümleme: adaş ve yedek takımlar başka kulübün puanını almamalı."""

def test_clubelo_resolve_keeps_namesakes_and_reserves_apart():
    from quantfoot.data.elo_context import resolve_clubelo_rating

    ratings = {"barcelona": 2010.5, "barcelona guayaquil": 1576.7, "benfica": 1868.0}
    assert resolve_clubelo_rating("Barcelona SC", ratings) == 1576.7
    assert resolve_clubelo_rating("Benfica B", ratings) is None
    assert resolve_clubelo_rating("Benfica", ratings) == 1868.0
    assert resolve_clubelo_rating("FC Barcelona", ratings) == 2010.5
