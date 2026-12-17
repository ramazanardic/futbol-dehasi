"""O17: tek taraflı Üst ölçümü tekrarlanabilir; yalnız anlamlı iyileşme düzeltme kararı verir."""

import numpy as np
import pandas as pd

import ust_tek_taraf_olcum as u


def _arsiv(yanlilik: float, n_gun: int = 400, seed: int = 3) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    gunler = pd.date_range("2021-01-01", periods=n_gun, freq="4D")
    rows = []
    for g in gunler:
        for _ in range(12):
            p = rng.uniform(0.35, 0.7)
            goller = 3 if rng.random() < p else 1
            ust, alt = 1 / (p * 1.03), 1 / ((1 - p) * 1.03)
            rows.append({"MatchDate": g.strftime("%Y-%m-%d"), "FTHome": goller, "FTAway": 0, "Over25": ust,
                         "Under25": alt, "MaxOver25": 1 / min(0.97, p + yanlilik)})
    return pd.DataFrame(rows)


def test_hazirla_and_two_sided_probability_sums_to_one():
    d = u.hazirla(_arsiv(0.0))
    assert set(d.yil) == {2021, 2022, 2023, 2024, 2025}
    assert d.p_iki.between(0, 1).all()
    assert abs(d.p_iki.mean() - (1 / d.MaxOver25).mean()) < 0.02


def test_unbiased_best_price_keeps_one_over_odds():
    sonuc = u.olc(u.hazirla(_arsiv(0.0)), n_boot=300)
    assert sonuc["karar"] == "1/oran"
    assert [r["yil"] for r in sonuc["yillar"]] == [2022, 2023, 2024, 2025]


def test_strong_bias_is_learned_from_past_years():
    sonuc = u.olc(u.hazirla(_arsiv(0.08)), n_boot=300)
    assert sonuc["karar"] == "duzeltme"
    assert all(r["c"] < 0 for r in sonuc["yillar"])
    assert sonuc["fark_bire_gore"]["kayma"]["ga95"][1] < 0
    assert "Karar" in u.md(sonuc)
