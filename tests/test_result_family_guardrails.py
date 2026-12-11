"""Cross-check independent rules for goal result families and market-specific statistics."""
import numpy as np
import pytest

from quantfoot.evaluation.settlement import settle_selection
from quantfoot.markets.corners_cards import CardDistribution


@pytest.mark.parametrize("reds,normal,home,away", [
    ([1, 0], True, True, False), ([0, 1], True, False, True), ([0, 0], False, False, False),
])
def test_red_only_uses_its_own_evidence(reds, normal, home, away):
    result = dict(reds=reds)
    for name, expected in (("Kırmızı Kart Var", normal), ("Ev Kırmızı Kart Var", home),
                           ("Dep Kırmızı Kart Var", away), ("Kırmızı Kart Yok", not normal)):
        assert settle_selection(name, (0, 0), (1, 0), stats=result) is expected
        assert settle_selection(name, (0, 0), (1, 0), stats={}) is None
        point = np.zeros((1, 1, 2, 2))
        point[0, 0, *reds] = 1.0
        assert CardDistribution(point).prob(name) == float(expected)
    assert settle_selection("Kart 0.5 Üst", (0, 0), (1, 0), stats=result) is None


@pytest.mark.parametrize("kind", ["İY Korner 4.5 Üst", "Korner 8.5 Üst"])
def test_inconsistent_corner_splits_are_not_settled(kind):
    # HT home > FT home even though the total of both teams can still be lower.
    assert settle_selection(kind, (1, 0), (2, 1), corners=(5, 6), corners_ht=(6, 0)) is None
    assert settle_selection(kind, (1, 0), (2, 1), corners=(5, 6), corners_ht=(3, 2)) is True


@pytest.mark.parametrize("result", [
    {"status": "ABD"}, {"status": "STATUS_ABANDONED"}, {"result_conflict": True},
    {"status": " CANC "}, {"status": "LIVE"},
])
def test_unsettled_or_conflicted_results_cannot_become_binary_grades(result):
    assert settle_selection("MS 1", (0, 0), (2, 0), stats=result) is None
    assert settle_selection("Kırmızı Kart Var", (0, 0), (2, 0), stats={**result, "reds": (1, 0)}) is None


