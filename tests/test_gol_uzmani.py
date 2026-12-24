from collections import Counter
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
    monkeypatch.setattr(g, "arsiv_adi", lambda league, name: name if name in ("Alpha", "Beta") else None)
    book = dict(zip(g.LABELS, [0.55, 0.6, 0.42]))
    full = {**book, "MS 1": 0.4, "MS 2": 0.3}
    assert g.forecast(*args, now, ko, full) == pytest.approx(book)
    neden = Counter()
    assert g.forecast(*args, now, ko, book, neden) == {}
    assert g.forecast("E0", "Alpha", "Gamma", now, ko, full, neden) == {}
    assert g.forecast("XX", "Alpha", "Beta", now, ko, full, neden) == {}  # kapsam dışı lig sayılmaz
    assert neden == {"olasilik_yok": 1, "takim_bulunamadi": 1}
    assert g.forecast(*args, ko, ko, full) == {}
    assert g.forecast("E0", "Alpha (W)", "Beta", now, ko, full) == {}
    params["through"] = "2026-12-19"
    assert g.forecast(*args, now, ko, full) == {}


def test_live_names_resolve_to_archive_names():
    """Defterdeki borsa/ESPN adları football-data arşiv adına bağlanır; başka kulübe asla."""
    from quantfoot.evaluation.ileri_kayit import Ledger

    adlar = {("SP1", "Athletic Bilbao"): "Ath Bilbao", ("P1", "Sporting CP"): "Sp Lisbon",
             ("E0", "Manchester City FC"): "Man City", ("SP1", "RCD Espanyol de Barcelona"): "Espanol",
             ("D1", "Hamburger SV"): "Hamburg", ("SP2", "Celta Fortuna"): "Celta B"}
    assert {k: g.arsiv_adi(*k) for k in adlar} == adlar
    leagues = g.resources()[0]["leagues"]
    names = {(r["lig"], n) for r in Ledger(g.ROOT / "data/ileri_kayit").read("tahminler") if r.get("lig") in leagues
             for n in (r["home"], r["away"])}
    eksik = sorted(k for k in names if not g.arsiv_adi(*k))
    assert len(eksik) <= 0.05 * len(names), eksik


def test_shot_form_uses_only_available_recent_history():
    from quantfoot.evaluation.gol_deneyi import context, timeline

    today = dt.date(2026, 12, 19)

    def sample(ages, div="E0"):
        return [(today - dt.timedelta(days=i), div, "Alpha", "Beta", 6, 3) for i in ages]

    def read(rows):
        return context(timeline(rows), "E0", "Alpha", "Beta", today, 4.5)

    old = sample(range(2, 7))
    assert read(old)[-1] == 1
    assert read(old) == read(old + sample([-1, 0, 1]) + sample([9], "D1"))
    assert read(old[:-1]) == read(sample(range(91, 102))) == [0] * 4
    assert read(sample(range(2, 12))) == read(sample(range(2, 19)))


def test_daily_picks_preserve_ties_skip_short_days_and_never_mix_dates():
    from quantfoot.evaluation.gol_deneyi import pools, picks

    groups = pools([1, 2, 1, 1, 3, 3], 2)
    assert picks(groups, np.array([0.6, 0.95, 0.6, 0.7, 0.4, 0.5]), 2).tolist() == [[3, 0], [5, 4]]


def test_tree_does_not_train_on_holdout_scores():
    from quantfoot.evaluation.gol_deneyi import trees

    rng = np.random.default_rng(42)
    x = rng.normal(size=(1400, 5))
    y = g.EVENTS[(x[:, 0] > 0).astype(int) + 2 * (x[:, 1] > 0).astype(int)]
    base = np.tile([0.54, 0.53, 0.42], (len(y), 1))
    train = np.arange(len(y)) < 1300
    pred = trees(base, x, y, train, ~train)
    y[~train] = 1
    np.testing.assert_allclose(trees(base, x, y, train, ~train), pred)
    assert not np.allclose(base[~train], pred)
    assert (g.cells(pred) > 0).all()


def test_joint_ranking_is_symmetric_and_penalizes_disagreement():
    a, b = [0.7, 0.55, 0.5], [0.55, 0.7, 0.5]
    assert g.joint_rank(a, b)[0] == pytest.approx(0.35)
    assert g.joint_rank(b, a)[0] == pytest.approx(0.35)
    assert g.joint_rank(a, a)[0] == pytest.approx(0.5)
    with pytest.raises(ValueError):
        g.joint_rank([a, a], b)


def test_equal_slots_count_each_failure_once_and_skip_zero_quota():
    from quantfoot.evaluation.gol_deneyi import joint_report

    days = np.repeat([1, 2], 5)
    base = np.repeat([[0.7, 0.55, 0.5]], 10, axis=0)
    shadow = base.copy()
    shadow[0] = [0.55, 0.7, 0.5]
    truth = g.EVENTS[[0, 1, 2, 3, 3] * 2]
    lines = joint_report(days, truth, base, shadow, np.repeat([0.45, 0.55], 5))
    assert any("| Eleme | Kapanış | 1 | 5 | 0 | 2 | 40.00% | 1 | 1 | 1 |" in line for line in lines)
    assert any("| İlk 3 | Kayıp riski | 2 | 6 | 1 | 1 |" in line for line in lines)
