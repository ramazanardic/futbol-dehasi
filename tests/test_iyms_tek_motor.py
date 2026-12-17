"""İY/MS ve yarı pazarları tek kaynaktan: Yarı Motoru'nun koşullu tablosu.

Aynı maç sonu skor tablosu verildiğinde panel (İlk Motor), Kapanış köprüsü, omni pazar motoru ve değer taraması
aynı İY/MS, İY satırı ve iki yarı KG olasılığını vermeli (denetim K2: önceden 2/1 motorlar arasında %14 farklıydı).
"""

from __future__ import annotations

import numpy as np
import pytest

from quantfoot import predictor as P
from quantfoot.markets.omni_markets import compute_omni_markets
from quantfoot.models import kapanis_site
from quantfoot.models import yari_motoru as ym
from quantfoot.models.kapanis_motoru import devig_power_batch, score_grid_from_market
from quantfoot.models.xg_dixon_coles import score_matrix

SITE_LABELS = {lab: lab.replace("0", "X") for lab in ym.HTFT_LABELS}


@pytest.fixture(scope="module")
def grid() -> np.ndarray:
    return np.asarray(score_matrix(1.55, 1.05, rho=-0.05, max_goals=10), dtype=float)


@pytest.mark.parametrize("league,division", [("E0", "E0"), ("eng.1", "E0"), ("Türkiye Süper Lig", "T1"),
                                              ("TUR_1_super-lig", "T1"), ("Premier League", "E0"),
                                              ("bilinmeyen lig", None), (None, None), ("", None)])
def test_resolve_division(league, division):
    assert ym.resolve_division(league) == division


def test_every_path_gives_the_same_htft_for_the_same_grid(grid):
    yari = ym.predict_from_grid(grid / grid.sum(), division="E0")
    site = ym.site_half_markets(grid, division="E0")
    pred = P._half_markets_from_grid(grid.tolist(), "E0")
    omni = compute_omni_markets(1.55, 1.05, league="E0", ft_matrix=grid)
    for lab in ym.HTFT_LABELS:
        p = yari[f"İY/MS {lab}"]
        assert site["ht_ft"][SITE_LABELS[lab]] == pytest.approx(p, abs=1e-12)
        assert pred["ht_ft"][SITE_LABELS[lab]] == pytest.approx(p, abs=1e-12)
        assert omni.ht_ft[lab] == pytest.approx(p, abs=1e-4)
    for side, key in (("home", "İY 1"), ("draw", "İY X"), ("away", "İY 2")):
        assert pred["first_half"]["1x2"][side] == pytest.approx(yari[key], abs=1e-12)
    assert omni.btts["1Y ve 2Y KG Var"] == pytest.approx(yari["İki Yarıda KG Var"], abs=1e-4)
    assert omni.ht_ou["İY 0.5 Alt"] == pytest.approx(yari["İY Skor 0-0"], abs=1e-4)


def test_htft_keeps_the_full_time_result_and_sums_to_one(grid):
    site = ym.site_half_markets(grid, division="T1")["ht_ft"]
    g = grid / grid.sum()
    ms = {"1": np.tril(g, -1).sum(), "X": np.trace(g), "2": np.triu(g, 1).sum()}
    assert sum(site.values()) == pytest.approx(1.0, abs=1e-12)
    for res, p in ms.items():
        assert sum(v for k, v in site.items() if k.endswith("/" + res)) == pytest.approx(p, abs=1e-12)


def test_predictor_ht_ft_comes_from_yari_motoru():
    res = P.predict_match(P.MatchForecastInput(home="A", away="B", league="E0", home_xg=1.7, away_xg=1.0,
                                               sharp_1x2_odds=(2.1, 3.4, 3.6), sharp_ou25_odds=(1.9, 1.95)))
    mk = res["markets"]
    assert set(mk["ht_ft"]) == set(SITE_LABELS.values())
    assert sum(mk["ht_ft"].values()) == pytest.approx(1.0, abs=1e-9)
    c = res["calibrated_1x2"]
    assert sum(v for k, v in mk["ht_ft"].items() if k.endswith("/1")) == pytest.approx(c["home"], abs=1e-3)
    # İY satırları İY/MS satır toplamlarıyla aynı dağılımdan
    assert sum(v for k, v in mk["ht_ft"].items() if k.startswith("1/")) == pytest.approx(
        mk["first_half"]["1x2"]["home"], abs=1e-9)


def test_kapanis_bridge_reads_full_time_and_half_markets_from_their_factored_grids():
    """Maç sonu alt/üst maç sonu çarpanlı tablodan, İY/MS yarı çarpanlı tablodan (Yarı Motoru ile aynı)."""
    out = kapanis_site.kapanis_site_forecast((1.62, 4.2, 5.4), 1.55, division="E0")
    prm = ym.load_params()
    p1x2 = devig_power_batch(np.array([[1.62, 4.2, 5.4]]))
    raw = score_grid_from_market(p1x2, np.array([kapanis_site.over25_probability(1.55)]))[0]
    full = ym.predict_from_grid(ym.apply_score_factors(raw, prm.full_score_factors), division="E0", params=prm)
    yari = ym.predict_from_grid(ym.apply_score_factors(raw, prm.score_factors), division="E0", params=prm)
    mk = out["markets"]
    for line in ("3.5", "4.5", "5.5"):
        assert mk["over_under"][line]["over"] == pytest.approx(full[f"{line} Üst"], abs=1e-6)
    assert mk["ht_ft"]["2/1"] == pytest.approx(yari["İY/MS 2/1"], abs=1e-12)


def test_kapanis_bridge_uses_the_league_first_half_share():
    t1 = kapanis_site.kapanis_site_forecast((2.6, 3.3, 2.8), 1.9, division="T1")["markets"]["ht_ft"]
    code = kapanis_site.kapanis_site_forecast((2.6, 3.3, 2.8), 1.9, division="TUR_1_super-lig")["markets"]["ht_ft"]
    pooled = kapanis_site.kapanis_site_forecast((2.6, 3.3, 2.8), 1.9)["markets"]["ht_ft"]
    assert code == t1
    assert t1["X/X"] != pytest.approx(pooled["X/X"], abs=1e-6)


def test_panel_passes_the_league_code_to_the_bridge(monkeypatch):
    import datetime as dt

    from quantfoot.data import open_matchday as om
    from quantfoot.data.open_matchday import MatchObservation

    seen = {}
    real = kapanis_site.kapanis_site_forecast

    def spy(*args, **kwargs):
        seen.update(kwargs)
        return real(*args, **kwargs)

    monkeypatch.setattr(kapanis_site, "kapanis_site_forecast", spy)
    teams = ["A", "B", "C", "D"]
    base = dt.date(2025, 8, 1)
    obs = [MatchObservation(h, a, (i + r) % 3, (i + 2 * r) % 2, base + dt.timedelta(days=7 * r + i))
           for r in range(4) for i, h in enumerate(teams) for a in teams if a != h]
    fx = om.OpenMatchdayFixture(gw=None, date="2026-01-10", time="15:00", home="A", away="B",
                                sharp_1x2_odds=(1.9, 3.5, 4.2), over25_odds=1.9)
    om.forecast_from_league_data("TUR_1_super-lig", "Türkiye Süper Lig", "2526", obs, {},
                                 {"goals_per_match": 2.6}, [fx], auto_calibrate=False)
    assert seen.get("division") == "TUR_1_super-lig"


def test_halves_btts_value_scan_uses_the_shared_joint():
    from quantfoot.strategy.value import evaluate_halves_btts_value

    p = compute_omni_markets(1.7, 1.3, league="E0").btts["1Y ve 2Y KG Var"]
    fair = 1.0 / p
    opps = evaluate_halves_btts_value(1.7, 1.3, league_slug="E0", offered_both_halves=[fair * 1.3, 1.01],
                                      min_ev=0.0, max_odds=100.0)
    both = [o for o in opps if o.market == "Both-Halves BTTS"]
    assert both and both[0].model_prob == pytest.approx(p, abs=1e-9)
