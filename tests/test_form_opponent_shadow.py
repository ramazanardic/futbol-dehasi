import datetime as dt

import numpy as np

from form_opponent_shadow import adjusted_rates, observations, strength


def test_opponent_and_venue_normalization():
    home, away = observations(3, 1, 1.5, 1., (1., 1.), (1., 2.), 0.)
    assert np.allclose(home, (2., 1.))
    assert np.allclose(away, (1., 2.))
    home, away = observations(3, 1, 1.5, 1., (1., 1.), (1., 2.), 1.)
    assert np.allclose(home, (1., 1.))
    assert np.allclose(away, (1., 2.))
    assert adjusted_rates((1., 1.), (1., 1.), (1.5, 1.)) == (1.5, 1.)


def test_strength_ignores_same_day_and_future():
    day = dt.date(2026, 1, 10)
    history = [(day - dt.timedelta(days=i), 1., 1.) for i in range(1, 5)]
    assert strength(history, day) == (1., 1.)
    assert strength(history + [(day, 10., 10.), (day + dt.timedelta(days=1), 20., 20.)], day) == (1., 1.)
    assert strength(history[:3], day) is None
