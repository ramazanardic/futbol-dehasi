"""ilk11_piyasa_testi: rotation features use earlier XIs only; price shift keeps probabilities valid."""

import numpy as np

import ilk11_piyasa_testi as t


def _rec(i, home_xi, away_xi):
    return {"id": str(i), "date": f"2024-01-{i + 1:02d}T15:00Z", "hid": "H", "aid": "A",
            "home_xi": [[p, "G" if p == "h0" else "CD"] for p in home_xi],
            "away_xi": [[p, "G" if p == "a0" else "F"] for p in away_xi]}


def test_rotation_features_count_missing_regulars_without_look_ahead():
    regular_h = [f"h{i}" for i in range(11)]
    regular_a = [f"a{i}" for i in range(11)]
    recs = [_rec(i, regular_h, regular_a) for i in range(6)]
    rotated = ["h0"] + [f"x{i}" for i in range(1, 11)]   # ten regulars rested, same goalkeeper
    recs.append(_rec(6, rotated, regular_a))
    feats = t.rotation_features(recs)
    assert [f["id"] for f in feats] == ["5", "6"]       # needs five earlier XIs
    first, last = feats
    assert first["home_missing"] == 0 and first["home_xi_reg"] == 1.0
    assert abs(last["home_missing"] - 10) < 1e-9 and last["home_miss_DEF"] == last["home_missing"]
    assert last["home_gk_change"] == 0.0 and last["away_missing"] == 0
    assert abs(last["home_xi_reg"] - 1 / 11) < 1e-9


def test_position_groups_and_price_shift():
    assert [t.position_group(p) for p in ("G", "CD-L", "RB", "DM", "AM-R", "LW", "F", "")] == \
        ["GK", "DEF", "DEF", "MID", "MID", "FWD", "FWD", "MID"]
    base = np.array([[0.5, 0.3, 0.2]])
    up = t.shift_1x2(base, np.array([[1.0]]), np.array([0.2]))
    assert np.isclose(up.sum(), 1.0) and up[0, 0] > 0.5 and up[0, 2] < 0.2
    assert np.allclose(t.shift_1x2(base, np.array([[0.0]]), np.array([0.2])), base)


def test_join_keeps_halftime_from_the_same_ordered_fixture():
    import pandas as pd

    prices = {k: 2.0 for k in t.OPEN_1X2 + t.CLOSE_1X2 + t.OPEN_OU + t.CLOSE_OU}
    rows = [dict(prices, MatchDate="2026-12-16", Division="E0", HomeTeam=h, AwayTeam=a,
                 FTHome=1, FTAway=1, FTResult="D", HTHome=ht[0], HTAway=ht[1])
            for h, a, ht in [("Arsenal", "Chelsea", (1, 0)), ("Everton", "Fulham", (0, 1))]]
    fixture = {"date": "2026-12-16T19:00:00Z", "hg": 1, "ag": 1, "home": "Everton", "away": "Fulham"}
    joined = t.join_prices([fixture], pd.DataFrame(rows), "E0")
    assert [(r["hth"], r["hta"]) for r in joined] == [(0, 1)]
    assert t.join_prices([fixture], pd.DataFrame(rows + [dict(rows[1], HTHome=1, HTAway=0)]), "E0") == []
