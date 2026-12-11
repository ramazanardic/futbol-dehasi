
from quantfoot.evaluation.settlement import settle_selection












def test_half_comparison_tie_requires_a_real_halftime_score():
    assert settle_selection("En Çok Gol Eşit", None, (0, 0)) is None
