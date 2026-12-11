"""Total-goal tail correction (MatchForecastInput.goal_dispersion)."""

from __future__ import annotations

import pytest

from quantfoot.predictor import MatchForecastInput, _over25, _tilt_total_goals, predict_match
from quantfoot.models.xg_dixon_coles import score_matrix


def _markets(**kw):
    inp = MatchForecastInput(home="H", away="A", home_xg=1.55, away_xg=1.15, **kw)
    return predict_match(inp)["markets"]


def test_zero_dispersion_is_identity():
    mat = score_matrix(1.4, 1.1, rho=0.0)
    out = _tilt_total_goals(mat, 0.0)
    assert out == [list(map(float, r)) for r in mat]


def test_tilt_narrows_total_around_mean():
    mat = score_matrix(1.5, 1.2, rho=0.0)
    n = len(mat)

    def total(m, t):
        return sum(m[h][a] for h in range(n) for a in range(n) if h + a == t)

    out = _tilt_total_goals(mat, 0.1)
    assert sum(map(sum, out)) == pytest.approx(1.0)
    assert total(out, 0) < total(mat, 0)
    assert sum(total(out, t) for t in range(6, 2 * n)) < sum(total(mat, t) for t in range(6, 2 * n))
    assert total(out, 2) + total(out, 3) > total(mat, 2) + total(mat, 3)


def test_rake_keeps_priced_markets_and_trims_tails():
    odds = dict(sharp_1x2_odds=(2.10, 3.40, 3.70), sharp_ou25_odds=(1.95, 1.90))
    off, on = _markets(goal_dispersion=0.0, **odds), _markets(**odds)
    for k in ("home", "draw", "away"):
        assert on["1x2"][k] == pytest.approx(off["1x2"][k], abs=1e-6)
    assert on["over_under"]["2.5"]["over"] == pytest.approx(off["over_under"]["2.5"]["over"], abs=1e-6)
    assert on["over_under"]["4.5"]["over"] < off["over_under"]["4.5"]["over"]
    assert on["over_under"]["5.5"]["over"] < off["over_under"]["5.5"]["over"]
    assert on["btts"]["yes"] > off["btts"]["yes"]


def test_without_ou_price_over25_is_kept():
    off, on = _markets(goal_dispersion=0.0), _markets()
    assert on["over_under"]["2.5"]["over"] == pytest.approx(off["over_under"]["2.5"]["over"], abs=1e-6)
    assert on["over_under"]["5.5"]["over"] < off["over_under"]["5.5"]["over"]


def test_over25_helper():
    mat = score_matrix(1.3, 1.0, rho=0.0)
    n = len(mat)
    assert _over25(mat) == pytest.approx(sum(mat[h][a] for h in range(n) for a in range(n) if h + a >= 3)
                                         / sum(map(sum, mat)))
