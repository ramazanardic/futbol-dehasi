import numpy as np
import pandas as pd

import pazar_karnesi as pk


def test_market_masks_partition_and_settle_like_ledger():
    names, ev, groups = pk.build_markets()
    col = {n: i for i, n in enumerate(names)}
    valid = pk.ym._VALID
    for g, members in groups.items():
        total = ev[[col[n] for n in members]].sum(axis=0)
        assert (total[valid] == 1).all(), g  # her geçerli skorda tam bir seçenek
    # MS 3-2, İY 0-1: İY/MS 2/1, iki yarıda KG var değil (İY ev golü yok), 5.5 Üst, 2Y 3-1
    y = pk.outcome_matrix(pd.DataFrame({"FTHome": [3], "FTAway": [2], "HTHome": [0], "HTAway": [1]}), ev)[0]
    assert y[col["İY/MS 2/1"]] == 1 and y[col["İY/MS 1/1"]] == 0
    assert y[col["İki yarıda KG Var"]] == 0 and y[col["Her iki yarıda gol"]] == 1
    assert y[col["5.5 Üst"]] == 0 and y[col["4.5 Üst"]] == 1
    assert y[col["2Y skoru diğer"]] == 1 and y[col["İY skoru 0-1"]] == 1
    assert y[col["En çok gol 2Y"]] == 1


def test_metrics_reward_information_over_naive():
    rng = np.random.default_rng(0)
    p = rng.uniform(0.05, 0.6, 4000)
    y = (rng.uniform(size=p.size) < p).astype(float)
    q = np.full_like(p, y.mean())
    m = pk.binary_metrics(p, y, q)
    assert m["brier_beceri"] > 0 and m["auc"] > 0.6 and m["fark_saf"][2] < 0
    assert abs(m["sapma"][0]) < 0.02 and m["ece"] < 0.03
    flat = pk.binary_metrics(q, y, q)
    assert abs(flat["brier_beceri"]) < 1e-9


def test_family_groups_nesine_names():
    assert pk.family("İY/MS 2/1") == "İY/MS"
    assert pk.family("2.5 Üst") == "2.5 Alt/Üst"
    assert pk.family("İY 1.5 Alt") == "İY 1.5 Alt/Üst"
    assert pk.family("MS 1 + KG Var") == "MS + KG"
    assert pk.family("6+ Gol") == "Gol aralığı"
    assert pk.family("Hnd(+1) X") == "Hnd(+1)"
    assert pk.family("Skor 2-1") == "Kesin skor"
    assert pk.family("2Y KG Yok") == "2Y KG"


def test_btts_fit_is_shift_only_on_short_history():
    rng = np.random.default_rng(1)
    p = rng.uniform(0.3, 0.7, 1000)
    y = (rng.uniform(size=p.size) < p).astype(float)
    a, _ = pk.fit_btts_calibration(p, y)
    assert a == 1.0  # az geçmişte eğim oynak, yalnız kayma
    p = rng.uniform(0.3, 0.7, pk.KG_EGIM_EN_AZ + 2000)
    z = np.log(p / (1 - p))
    q = 1 / (1 + np.exp(-(0.8 * z + 0.1)))
    y = (rng.uniform(size=p.size) < q).astype(float)
    a, b = pk.fit_btts_calibration(p, y)
    assert abs(a - 0.8) < 0.15 and abs(b - 0.1) < 0.05


def test_btts_calibration_uses_only_earlier_seasons():
    from quantfoot.models.kapanis_motoru import market_probabilities, score_grid_from_market

    rng = np.random.default_rng(2)
    n = 600
    priced = pd.DataFrame({
        "season": np.repeat([2020, 2021, 2022], n // 3),
        "PSHome": rng.uniform(1.6, 3.2, n), "PSDraw": rng.uniform(3.1, 3.8, n), "PSAway": rng.uniform(2.2, 5.0, n),
        "PSOver25": rng.uniform(1.7, 2.3, n), "PSUnder25": rng.uniform(1.6, 2.2, n),
    })
    p1 = 1 / priced[["PSHome", "PSDraw", "PSAway"]].to_numpy()
    p1 /= p1.sum(axis=1, keepdims=True)
    raw = score_grid_from_market(p1, btts_calibration=None)
    goals = rng.integers(0, 3, (n, 2))
    priced["FTHome"], priced["FTAway"] = goals[:, 0], goals[:, 1]
    grids, w = pk.btts_calibrated_grids(priced, raw, 2021)
    # 2021 ve sonrası sonuçları değiştirmek katsayıyı değiştirmemeli (sızıntı yok)
    later = priced.copy()
    later.loc[later.season >= 2021, ["FTHome", "FTAway"]] = 0
    _, w2 = pk.btts_calibrated_grids(later, raw, 2021)
    assert w == w2
    assert w[0] == 1.0  # 200 maçlık geçmiş: yalnız kayma
    # test sezonu düzeltilir, sonraki sezona dokunulmaz, tablolar olasılık olarak kalır
    s = priced.season.to_numpy()
    assert np.allclose(grids[s == 2022], raw[s == 2022])
    assert not np.allclose(grids[s == 2021], raw[s == 2021])
    assert np.allclose(grids.sum(axis=(1, 2)), 1, atol=1e-6)
    kg = market_probabilities(grids)["KG Var"]
    hist_rate = ((priced.FTHome > 0) & (priced.FTAway > 0))[s < 2021].mean()
    assert abs(kg[s < 2021].mean() - hist_rate) < 0.02

def test_missing_pinnacle_prices_fall_back_whole_row():
    df = pd.DataFrame({
        "PSHome": [2.0, np.nan, 2.1, np.nan], "PSDraw": [3.4, np.nan, 3.3, np.nan],
        "PSAway": [3.9, np.nan, 3.6, np.nan], "PSOver25": [1.9, np.nan, np.nan, np.nan],
        "PSUnder25": [1.95, np.nan, np.nan, np.nan],
        "OddHome": [1.9, 2.2, 2.0, 2.5], "OddDraw": [3.3, 3.2, 3.2, 3.1], "OddAway": [3.8, 3.4, 3.5, np.nan],
        "Over25": [1.85, 1.8, 1.9, 2.0], "Under25": [1.9, 2.0, 1.85, 1.8],
    })
    out = pk.fill_missing_prices(df)
    assert list(out.fiyat) == ["Pinnacle", "Yedek", "Yedek", "Yok"]
    assert out.loc[0, "PSHome"] == 2.0  # Pinnacle varken dokunulmaz
    assert out.loc[2, "PSHome"] == 2.0 and out.loc[2, "PSOver25"] == 1.9  # beşi birden yedekten, karışmaz
    assert out.loc[3, pk.PS_COLS].isna().all()


def test_both_halves_over_15_market_is_scored():
    names, ev, _ = pk.build_markets()
    col = {n: i for i, n in enumerate(names)}
    i = col["İki yarıda 1.5 Üst"]
    assert ev[i, 2, 2, 1, 1] and not ev[i, 3, 1, 3, 0] and not ev[i, 1, 1, 0, 0]


def test_combined_markets_follow_live_names_and_settle():
    names, ev, groups = pk.build_markets()
    col = {n: i for i, n in enumerate(names)}
    for g in ("MS + 1.5", "MS + 2.5", "MS + 3.5", "MS + 4.5", "1.5 + KG", "2.5 + KG", "3.5 + KG"):
        assert g in groups
    y = pk.outcome_matrix(pd.DataFrame({"FTHome": [2], "FTAway": [1], "HTHome": [1], "HTAway": [0]}), ev)[0]
    for name, hit in (("ÇŞ 12 + 1.5 Üst", 1), ("ÇŞ 12 + KG Yok", 0), ("ÇŞ X2 + 2.5 Üst", 0), ("MS 1 + 2.5 Üst", 1),
                      ("2.5 Üst + KG Var", 1), ("MS 1 + 3.5 Alt", 1), ("3.5 Alt + KG Yok", 0)):
        assert y[col[name]] == hit, name


def test_full_time_only_markets_split_from_half_markets():
    names, ev, _ = pk.build_markets()
    ft = dict(zip(names, pk.full_time_only(ev)))
    assert ft["MS skoru 1-0"] and ft["2.5 Üst"] and ft["MS 1 + 2.5 Üst"] and ft["Gol aralığı 0-1"]
    assert not ft["İY 1"] and not ft["2Y 1.5 Üst"] and not ft["İY/MS 1/1"] and not ft["İki yarıda KG Var"]


def test_season_end_shift_is_walk_forward_and_touches_only_single_goal_markets():
    names = ["KG Var", "2.5 Üst", "1.5 Üst", "3.5 Üst", "MS 1 + KG Var"]
    n = 3000
    season = np.repeat([2020, 2021, 2022], n // 3)
    son = np.tile(np.r_[np.ones(500, bool), np.zeros(500, bool)], 3)
    P = np.full((n, len(names)), 0.5)
    Y = np.zeros((n, len(names)))
    Y[son, :] = (np.arange(son.sum()) % 10 < 6)[:, None]  # sezon sonunda %60 gerçekleşiyor
    out, info = pk.season_end_shift(P, Y, names, son, season)
    assert info["KG Var"]["2020/21"] == 0.0  # öncesi yok: kaydırma yok
    assert info["KG Var"]["2022/23"] > info["KG Var"]["2021/22"] > 0
    assert (out[season == 2020] == 0.5).all()
    assert (out[(season == 2022) & son, 0] > 0.5).all() and (out[~son] == 0.5).all()
    assert (out[:, 4] == 0.5).all()  # kombine pazar değişmez


def test_help_survives_narrow_console_encoding(monkeypatch):
    # Windows konsolu (cp1254) "−" yazamıyordu; --help UnicodeEncodeError ile çöküyordu.
    import io
    import sys

    import pytest

    out = io.TextIOWrapper(io.BytesIO(), encoding="cp1254")
    monkeypatch.setattr(sys, "stdout", out)
    with pytest.raises(SystemExit) as exc:
        pk.main(["--help"])
    assert exc.value.code == 0
