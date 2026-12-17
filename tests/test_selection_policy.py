"""Ortak seçim eşikleri (quantfoot.markets.selection_policy)."""


def test_spelled_out_half_markets_take_the_half_edge():
    from quantfoot.markets.selection_policy import HALF_MIN_EDGE, MIN_EDGE, market_min_edge

    for m in ("İY 1.5 Üst", "İlk Yarı 1.5 Üst", "İkinci Yarı 1", "ilk yari X"):
        assert market_min_edge(m) == HALF_MIN_EDGE, m
    for m in ("MS 1", "2.5 Üst", "KG Var", "Yarıyıl Ödülü"):
        assert market_min_edge(m) == MIN_EDGE, m
