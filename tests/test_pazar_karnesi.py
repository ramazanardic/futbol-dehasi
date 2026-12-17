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
