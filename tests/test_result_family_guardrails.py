"""Cross-check independent rules for goal result families and market-specific statistics."""
import numpy as np
import pytest

from quantfoot.evaluation.settlement import settle_result, settle_selection, BetResult
from quantfoot.markets.goal_markets import goal_probability
from quantfoot.markets.corners_cards import CardDistribution, CornerDistribution
from quantfoot.markets.families import bet_family
from quantfoot.settings import FAMILY_VALUE_RULES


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


def test_canonical_21_families_map_and_goal_settlement_agrees_with_an_independent_oracle():
    covered = set()
    state = [(h, a, j, k) for h in range(4) for a in range(4) for j in range(4) for k in range(4)]
    for h, a, j, k in state:
        H, A = h + j, a + k
        G = H + A
        draw = lambda x, y: "1" if x > y else "2" if x < y else "0"
        cases = (
            ("MS 1", H > A), ("ÇŞ 1X", H >= A), ("2.5 Üst", G > 2),
            ("KG Var", min(H, A) > 0), ("Ev 1.5 Üst", H > 1), ("6+ Gol", G >= 6),
            ("İY 1", h > a), ("İY 0.5 Üst", h+a > 0),
            ("2Y 2", k > j), ("2Y 1.5 Alt", j+k <= 1),
            ("İki Yarıda KG Var", min(h, a, j, k) > 0),
            ("Ev İki Yarıda Gol", h > 0 and j > 0), ("Tek", bool(G % 2)),
            ("Hnd(+1) 1", H + 1 > A), ("MS 1 & 2.5 Üst", H > A and G > 2),
            ("İY/MS 1/2", h > a and H < A), ("Fark Ev 2", H-A == 2),
            ("Skor 1-1", H == A == 1), ("İY Skor 0-0 & Skor 1-0", h == a == 0 and H == 1 and A == 0),
        )
        point = np.zeros((4,4,4,4))
        point[h,a,j,k] = 1.0
        for name, expected in cases:
            covered.add(bet_family(name))
            assert goal_probability(name, point) == float(expected)
            assert settle_selection(name, (h, a), (H, A)) is expected
        for halves in (f"{x}/{y}" for x in "102" for y in "102"):
            assert goal_probability(f"İY/MS {halves}", point) == float(halves == f"{draw(h,a)}/{draw(H,A)}")
        assert settle_selection("İlk Gol Yok", (h, a), (H,A)) is (G == 0)
        covered.add(bet_family("İlk Gol Yok"))
    corn = np.zeros((8,8))
    corn[6,4] = 1.
    assert CornerDistribution(corn).prob("Korner 9.5 Üst") == 1.0
    assert settle_selection("Korner 9.5 Üst", (1, 0), (2, 0), corners=(6,4)) is True
    covered.add(bet_family("Korner 9.5 Üst"))
    assert settle_selection("Kart 4.5 Üst", (1, 0), (2, 0), yellows=(2,2), reds=(1,0)) is True
    covered.add(bet_family("Kart 4.5 Üst"))
    assert covered == set(FAMILY_VALUE_RULES) - {"Diğer"}
    assert settle_result("Ev -0.25", {"completed":True, "ft90":(1,1)}) == BetResult.HALF_LOSS
