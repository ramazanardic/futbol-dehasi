from quantfoot.markets.kadro_onem import TeamHistory, missing_importance, position_group


def _hist(players, n=8, minutes=90):
    h = TeamHistory()
    for _ in range(n):
        h.add({p: minutes for p in players})
    return h


XI = [f"p{i}" for i in range(11)]
POS = {"p0": "Goalkeeper", **{f"p{i}": "Centre-Back" for i in (1, 2, 3, 4)},
       **{f"p{i}": "Central Midfield" for i in (5, 6, 7)}, **{f"p{i}": "Centre-Forward" for i in (8, 9, 10)},
       "g2": "Goalkeeper", "s1": "Centre-Forward"}


def test_position_groups():
    assert [position_group(x) for x in ("Goalkeeper", "Centre-Back", "Left-Back", "Defensive Midfield",
                                        "Right Winger", "Centre-Forward", "Kaleci", "Stoper", "", None)] == \
        ["GK", "DEF", "DEF", "MID", "FWD", "FWD", "GK", "DEF", "MID", "MID"]


def test_short_history_returns_none():
    assert missing_importance(_hist(XI, n=3), XI, {}, POS) is None


def test_full_xi_has_no_missing():
    f = missing_importance(_hist(XI), XI, {p: 1e6 for p in XI}, POS, prev_gk="p0")
    assert f["eksik_sure"] == 0 and f["eksik_deger"] == 0 and f["kilit_eksik"] == 0 and f["kaleci_degisti"] == 0


def test_star_missing_weighs_more_than_cheap_player():
    vals = {p: 1e6 for p in XI}
    vals["p9"] = 50e6
    star = missing_importance(_hist(XI), [p for p in XI if p != "p9"] + ["s1"], vals, POS)
    cheap = missing_importance(_hist(XI), [p for p in XI if p != "p3"] + ["s1"], vals, POS)
    assert star["eksik_sure"] == cheap["eksik_sure"] == 1.0
    assert star["eksik_deger"] > 5 * cheap["eksik_deger"]
    assert star["deger_FWD"] > 0 and star["deger_DEF"] == 0 and cheap["deger_DEF"] > 0
    assert star["kilit_eksik"] == 1.0 and cheap["kilit_eksik"] == 0.0


def test_new_goalkeeper_flag():
    xi = ["g2"] + XI[1:]
    f = missing_importance(_hist(XI), xi, {p: 1e6 for p in XI}, POS, prev_gk="p0")
    assert f["kaleci_degisti"] == 1.0 and f["deger_GK"] > 0


def test_history_window_and_decay():
    h = TeamHistory()
    for i in range(15):
        h.add({"old": 90} if i < 5 else {"new": 90})
    s = h.shares()
    assert "old" not in s and abs(s["new"] - 1.0) < 1e-9
    h2 = TeamHistory()
    for i in range(10):
        h2.add({"a": 90} if i % 2 else {"a": 0})
    assert 0.4 < h2.shares()["a"] < 0.6
