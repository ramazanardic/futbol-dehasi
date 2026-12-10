from datetime import date

import numpy as np
import pandas as pd
import pytest

from quantfoot.markets.market_reliability import high_odds_pick_ok
from sezon_oran_karnesi import evaluate


@pytest.mark.parametrize("odds,model,sharp", [
    (float("nan"), .4, .4), (3., float("nan"), .4), (3., .4, float("nan")),
    (3., 1.2, 1.2), (float("inf"), .4, .4),
])
def test_high_odds_rejects_invalid_inputs(odds, model, sharp):
    assert not high_odds_pick_ok("İY 1", model, odds, p_sharp=sharp)[0]


def test_only_prior_dates_inform_season_form(tmp_path):
    rows = []
    for day, away in [(1, "B"), (1, "C"), (2, "D"), (3, "E")]:
        rows.append(dict(Date=f"{day:02d}/08/2026", HomeTeam="A", AwayTeam=away, FTR="H",
                         AvgH=2, AvgD=3, AvgA=4, B365H=2, B365D=3, B365A=4))
    path = tmp_path / "E0.csv"
    pd.DataFrame(rows).to_csv(path, index=False)
    a = evaluate(tmp_path, date(2026, 8, 2))
    assert len(a) == 9
    np.testing.assert_allclose(a.form[:6], a.market[:6])
    assert a.form[6] > a.market[6]
    rows[0]["FTR"] = "A"
    pd.DataFrame(rows).to_csv(path, index=False)
    b = evaluate(tmp_path, date(2026, 8, 2))
    np.testing.assert_allclose(a.form[:6], b.form[:6])
    assert b.form[6] < a.form[6]


def test_score_model_accepts_sliced_match_history():
    from quantfoot.models.bivariate_poisson import DiagonalBivariatePoisson

    teams = pd.Series(["A", "B"], index=[300, 301])
    goals = pd.Series([1., 2.], index=teams.index)
    model = DiagonalBivariatePoisson().fit(teams, teams[::-1], goals, goals[::-1],
                                           days_ago=goals, home_xg=goals, iterations=1)
    assert model.score_matrix("A", "B").sum() == pytest.approx(1)
