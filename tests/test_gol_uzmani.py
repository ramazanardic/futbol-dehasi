import datetime as dt

import numpy as np
import pandas as pd
import pytest

from quantfoot.models import gol_uzmani as g


def test_joint_model_preserves_probability_bounds_and_learns():
    base = np.tile([0.55, 0.6, 0.42], (100, 1))
    x = g.design(base, np.zeros(100), np.zeros((100, 9)))
    np.testing.assert_allclose(g.predict(base, x, np.zeros((15, 3))), base)
    y = g.EVENTS[[0] * 10 + [1] * 10 + [2] * 10 + [3] * 70]
    output = g.predict(base, x, g.fit(base, x, y))
    assert output[0, 2] > 0.42
    assert (g.cells(output) > 0).all()
    assert np.all(output[:, 2] <= output[:, :2].min(axis=1))
    with pytest.raises(ValueError):
        g.cells([[0.8, 0.8, 0.2]])


def test_history_and_forecast_guardrails(monkeypatch):
    now = dt.datetime(2026, 12, 19, tzinfo=dt.timezone.utc)
    ko = now + dt.timedelta(hours=2)

    def matches(days, home="Alpha"):
        return pd.DataFrame(
            [
                dict(
                    Division="E0",
                    HomeTeam=home,
                    AwayTeam="Beta",
                    MatchDate=now.date() - dt.timedelta(days=d),
                    FTHome=2,
                    FTAway=1,
                )
                for d in days
            ]
        )

    assert not g.history(matches([3], "Alpha (W)"))
    args = ("E0", "Alpha", "Beta")
    assert g.form(g.history(matches(range(-1, 6))), *args, now.date()) is None
    index = g.history(matches(range(-1, 7)))
    assert g.form(index, *args, now.date()) == g.form(g.history(matches(range(2, 7))), *args, now.date())
    params = dict(weights=np.zeros((15, 3)).tolist(), through="2026-12-18", leagues=["E0"])
    monkeypatch.setattr(g, "resources", lambda: (params, index))
    book = dict(zip(g.LABELS, [0.55, 0.6, 0.42]))
    full = {**book, "MS 1": 0.4, "MS 2": 0.3}
    assert g.forecast(*args, now, ko, full) == pytest.approx(book)
    assert g.forecast(*args, now, ko, book) == {}
    assert g.forecast(*args, ko, ko, full) == {}
    assert g.forecast("E0", "Alpha (W)", "Beta", now, ko, full) == {}
    params["through"] = "2026-12-19"
    assert g.forecast(*args, now, ko, full) == {}
