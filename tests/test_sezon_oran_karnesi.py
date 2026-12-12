from datetime import date

import numpy as np
import pandas as pd
import pytest

from sezon_oran_karnesi import evaluate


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


def test_pi_signal_only_depends_on_previous_days_scores(tmp_path):
    rows = [dict(Date=day, HomeTeam="A", AwayTeam=team, FTR="H", FTHG=2, FTAG=0,
                 AvgH=2, AvgD=3, AvgA=4, B365H=2, B365D=3, B365A=4)
            for day, team in [("01/08/2026", "B"), ("01/08/2026", "C"), ("02/08/2026", "D")]]
    path = tmp_path / "E0.csv"
    pd.DataFrame(rows).to_csv(path, index=False)
    a = evaluate(tmp_path, date(2026, 8, 2))
    rows[0].update(AvgH=4, AvgA=2)
    pd.DataFrame(rows).to_csv(path, index=False)
    b = evaluate(tmp_path, date(2026, 8, 2))
    np.testing.assert_allclose(a.pi, b.pi)
    np.testing.assert_allclose(a.pi[:3], a.pi[3:6])
    assert a.pi[6] > a.pi[0]
    np.testing.assert_allclose(a.blend.to_numpy().reshape(-1, 3).sum(axis=1), 1)
