import numpy as np
import pytest

from quantfoot.models import yari_motoru as ym
from quantfoot.models.kapanis_motoru import predict_from_odds as kapanis


def _toy_params(score=True):
    rng = np.random.default_rng(0)
    fh = rng.poisson(1.5, 4000)
    fa = rng.poisson(1.1, 4000)
    hh = rng.binomial(fh, 0.44)
    ha = rng.binomial(fa, 0.44)
    season = np.repeat(np.arange(2016, 2024), 500)
    div = np.where(np.arange(4000) % 2, "E0", "T1")
    grids = None
    if score:
        from quantfoot.models.kapanis_motoru import score_grid_from_market

        grids = score_grid_from_market(np.tile([[0.45, 0.27, 0.28]], (400, 1)), np.full(400, 0.5))
    return ym.fit_params(fh, fa, hh, ha, season, div, grids=grids, grid_ft_home=fh[:400] if score else None,
                         grid_ft_away=fa[:400] if score else None)


def test_binomial_table_is_conditional_distribution():
    t = ym.binomial_table(0.44)
    s = t.sum(axis=(2, 3))
    assert np.allclose(s, 1.0)
    assert t[2, 1][3:].sum() == 0 and t[2, 1][:, 2:].sum() == 0  # İY golü MS'yi geçemez


def test_tilt_share_moves_first_half_share():
    t = ym.binomial_table(0.44)
    t2 = ym.tilt_share(t, 0.44, 0.48)
    assert np.allclose(t2, ym.binomial_table(0.48), atol=1e-12)


def test_htft_factors_keep_full_time_score():
    t = ym.binomial_table(0.44)
    f = ym.apply_htft_factors(t, [1, 1, 2, 1, 1, 1, 2, 1, 1])
    assert np.allclose(f.sum(axis=(2, 3)), 1.0)
    assert f[2, 1, 0, 1] > t[2, 1, 0, 1]  # 0-1 devre, 2-1 maç: 2/1 hücresi büyür
    with pytest.raises(ValueError):
        ym.apply_htft_factors(t, [1] * 8)


def test_markets_sum_and_match_kapanis():
    prm = ym.default_params()
    p = ym.predict_from_odds([2.10, 3.40, 3.60], [1.95, 1.90], params=prm)
    k = kapanis([2.10, 3.40, 3.60], [1.95, 1.90])
    assert sum(p[f"İY/MS {x}"] for x in ym.HTFT_LABELS) == pytest.approx(1.0)
    ms1 = p["İY/MS 1/1"] + p["İY/MS 0/1"] + p["İY/MS 2/1"]
    assert ms1 == pytest.approx(k["MS 1"], abs=1e-9)
    assert p["5.5 Üst"] + p["5.5 Alt"] == pytest.approx(1.0)
    assert p["İki Yarıda KG Var"] < min(p["İY KG Var"], p["2Y KG Var"])
    for half in ("İY", "2Y"):
        scores = [k for k in p if k.startswith(f"{half} Skor")]
        assert sum(p[k] for k in scores) == pytest.approx(1.0)
        assert p[f"{half} 1"] + p[f"{half} X"] + p[f"{half} 2"] == pytest.approx(1.0)


def test_second_half_scores_more_than_first():
    p = ym.predict_from_odds([2.10, 3.40, 3.60], [1.95, 1.90], params=ym.default_params())
    assert p["İY Skor 0-0"] > p["2Y Skor 0-0"]


def test_score_factors_keep_sharp_markets():
    prm = _toy_params()
    assert prm.score_factors is not None and prm.score_factors.shape == (ym.N_CELL_GROUPS,)
    k = kapanis([1.80, 3.80, 4.50], [1.70, 2.20])
    p = ym.predict_from_odds([1.80, 3.80, 4.50], [1.70, 2.20], params=prm)
    ms1 = p["İY/MS 1/1"] + p["İY/MS 0/1"] + p["İY/MS 2/1"]
    assert ms1 == pytest.approx(k["MS 1"], abs=1e-6)
    grid = ym.score_grid([1.80, 3.80, 4.50], [1.70, 2.20], prm)
    assert grid[(ym._TOT >= 3)].sum() == pytest.approx(k["2.5 Üst"], abs=1e-6)
    assert grid[ym._BTTS].sum() == pytest.approx(k["KG Var"], abs=1e-6)


def test_params_round_trip_and_league_share():
    prm = _toy_params(score=False)
    back = ym.YariParams.from_json(prm.to_json())
    assert np.allclose(back.counts, prm.counts)
    assert np.allclose(back.table("E0"), prm.table("E0"), atol=1e-6)
    assert set(prm.league_shares) == {"E0", "T1"}
    assert np.allclose(prm.table("YOK").sum(axis=(2, 3)), 1.0)


def test_fit_rejects_bad_half_time():
    with pytest.raises(ValueError):
        ym.fit_params(np.array([1]), np.array([0]), np.array([2]), np.array([0]), np.array([2020]), np.array(["E0"]))


def test_shipped_params_load():
    prm = ym.load_params()
    assert 0.40 < prm.recent_share < 0.48
    p = ym.predict_from_odds([2.50, 3.20, 2.90], [2.00, 1.85])
    assert 0.0 < p["İY/MS 2/1"] < 0.06
    s = ym.summary(p)
    assert set(s) == set(ym.GROUPS)


def test_halftime_forecast_uses_only_remaining_goals():
    from beraberlik_devre_testi import second_half
    odds, total = [1.8, 3.8, 4.2], [1.9, 2.0]
    params = ym.default_params()
    ht = np.array([[2, 0], [0, 1], [0, 0]])
    grid = ym.score_grid(odds, total, params)
    prior, post, valid = second_half(np.repeat(grid[None], len(ht), 0), params.table(), ht)
    assert valid.all() and np.allclose(prior.sum(axis=1), 1)
    for score, expected in zip(ht, post):
        actual = ym.second_half_at_break(odds, total, tuple(score.tolist()), params=params)
        assert list(actual.values()) == pytest.approx(expected)
        assert sum(actual.values()) == pytest.approx(1)
    with pytest.raises(ValueError):
        ym.second_half_at_break(odds, total, (-1, 0))


def test_both_halves_over_15_is_a_proper_subset_market():
    from quantfoot.models import yari_motoru as ym

    p = ym.predict_from_odds([2.1, 3.4, 3.6], [1.95, 1.90])
    assert p["İki Yarıda 1.5 Üst"] + p["İki Yarıda 1.5 Üst Değil"] == pytest.approx(1.0)
    assert 0 < p["İki Yarıda 1.5 Üst"] < min(p["İY 1.5 Üst"], p["2Y 1.5 Üst"])
    assert p["İki Yarıda 1.5 Üst"] < p["3.5 Üst"]  # iki yarıda en az 2 gol ⇒ en az 4 gol


def test_fit_params_girdileri_dogrular():
    """O18: negatif/kesirli gol, uzunluk farkı ve sayıya çevrilemeyen sezon anlamlı hata verir; metin sezon kabul."""
    import numpy as np
    import pytest

    from quantfoot.models.yari_motoru import fit_params

    fh, fa, hh, ha = np.array([2, 1]), np.array([1, 0]), np.array([1, 0]), np.array([0, 0])
    prm = fit_params(fh, fa, hh, ha, np.array(["2023", "2024"]), np.array(["E0", "E0"]))
    assert prm.recent_share > 0
    with pytest.raises(ValueError):
        fit_params(np.array([2, -1]), fa, hh, ha, np.array([2023, 2024]), np.array(["E0", "E0"]))
    with pytest.raises(ValueError):
        fit_params(np.array([2.5, 1]), fa, hh, ha, np.array([2023, 2024]), np.array(["E0", "E0"]))
    with pytest.raises(ValueError):
        fit_params(fh, fa, hh, ha, np.array([2023]), np.array(["E0", "E0"]))
    with pytest.raises(ValueError):
        fit_params(fh, fa, hh, ha, np.array(["23/24", "24/25"]), np.array(["E0", "E0"]))


def test_full_time_score_factors_are_separate_and_round_trip():
    """Maç sonu pazarları ayrı (daha güçlü büzülmüş) skor çarpanıyla; 1X2, 2.5 Üst, KG iki tabloda aynı."""
    prm = _toy_params()
    assert prm.ms_score_factors is not None and prm.ms_score_factors.shape == (ym.N_CELL_GROUPS,)
    assert np.abs(prm.ms_score_factors - 1).max() < np.abs(prm.score_factors - 1).max()  # 175 > 100 önceli
    back = ym.YariParams.from_json(prm.to_json())
    assert np.allclose(back.ms_score_factors, prm.ms_score_factors, atol=1e-5)
    half = ym.score_grid([1.80, 3.80, 4.50], [1.70, 2.20], prm)
    full = ym.score_grid([1.80, 3.80, 4.50], [1.70, 2.20], prm, full_time=True)
    assert not np.allclose(half, full)
    for mask in (ym._H > ym._A, ym._H == ym._A, ym._TOT >= 3, ym._BTTS):
        assert full[mask].sum() == pytest.approx(half[mask].sum(), abs=1e-6)


def test_full_time_factors_fall_back_when_missing():
    prm = _toy_params()
    old = ym.YariParams.from_json({k: v for k, v in prm.to_json().items() if k != "skor_carpani_ms"})
    assert old.ms_score_factors is None and np.allclose(old.full_score_factors, old.score_factors)
    assert np.allclose(ym.score_grid([2.0, 3.4, 3.8], None, old, full_time=True), ym.score_grid([2.0, 3.4, 3.8], None, old))
