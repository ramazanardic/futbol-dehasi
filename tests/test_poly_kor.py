import datetime as dt

from quantfoot.evaluation import ileri_kayit as ik, poly_kor as trial

NOW = ik.utc("2026-12-16T18:00:00Z")
KO = ik.iso(NOW+dt.timedelta(hours=2))


def inputs():
    fixture = {"id": "a", "home": "Arsenal", "away": "Chelsea", "kickoff_utc": KO, "kayit_utc": ik.iso(NOW)}
    ref = {**fixture, "source": "Smarkets (borsa)", "fetched_utc": ik.iso(NOW), "x12": [2, 3.5, 4],
           "ou": [2.5, [2.0, 1.9]]}
    sides = {side: {"bid_usd": 220, "ask_usd": 220} for side in ("HOME", "DRAW", "AWAY")}
    poly = {**ref, "source": "Polymarket (borsa)", "x12": [2.5, 3.2, 3.5],
            "x12_spread": .025, "ou": [2.5, [1.8, 2.2]], "ou_spread": .02,
            "polymarket_meta": {"liquidity_usd": 5000, "side_depth": sides,
                                "ou25_depth": {"bid_usd": 200, "ask_usd": 210},
                                "side_whales": {"DRAW": {"count": 2, "net_buy_usd": 5500}},
                                "steam": {"DRAW": {"delta_1h": .05}}}}
    return fixture, ref, poly


def test_same_fixture_price_and_flow_are_separately_frozen_and_scored():
    fixture, ref, poly = inputs()
    rows = trial.freeze([fixture], [ref], [poly], NOW)
    [saved] = rows
    assert saved["markets"]["1X2"]["base"] != saved["markets"]["1X2"]["price"]
    assert saved["markets"]["1X2"]["flow"][1] > saved["markets"]["1X2"]["price"][1]
    assert "flow" not in saved["markets"]["2.5"]
    grade = trial.summary({"a":saved}, [fixture], [{"id": "a", "kickoff_utc": KO, "ft": [1, 1],
                                             "kayit_utc": "2026-12-16T22:00Z"}])
    assert grade["MS X + ak\u0131\u015f"]["flow"]["n"] == grade["2.5"]["price"]["n"] == 1


def test_odds_must_match_exact_time_be_fresh_and_have_depth():
    fixture, ref, poly = inputs()
    for bad in ({**poly, "kickoff_utc": ik.iso(ik.utc(KO)+dt.timedelta(minutes=1))},
                {**poly, "away": "Chelsea U21"}, {**poly, "fetched_utc": ik.iso(NOW-dt.timedelta(minutes=46))},
                {**poly, "polymarket_meta": {"liquidity_usd": 8000}}, {**poly, "x12_spread": .09, "ou_spread": .09}):
        assert trial.freeze([fixture], [ref], [bad], NOW) == []
    assert trial.freeze([fixture], [ref], [poly,{**poly,"x12":[3, 3, 3]}], NOW) == []
    assert trial.freeze([fixture], [ref], [poly], ik.utc(KO)) == []


def test_flow_is_not_inferred_from_volume_or_stale_history():
    fixture, ref, poly = inputs()
    poly["polymarket_meta"]["steam"]["DRAW"]["stale_history"] = 1
    [row] = trial.freeze([fixture], [ref], [poly], NOW)
    assert "flow" not in row["markets"]["1X2"]


def test_valid_direct_totals_can_be_compared_without_three_way_poly_quote():
    fixture, ref, poly = inputs()
    poly["x12"] = None
    poly["x12_spread"] = None
    [row] = trial.freeze([fixture], [ref], [poly], NOW)
    assert set(row["markets"]) == {"2.5"}
    assert row["markets"]["2.5"]["base"] != row["markets"]["2.5"]["price"]


def test_liquidity_arm_scales_poly_weight_and_shallow_market_has_none():
    fixture, ref, poly = inputs()
    # Sığ piyasa (hacim taban kapının altında): likidite kolu yok, sabit kollar sürer.
    [shallow] = trial.freeze([fixture], [ref], [poly], NOW)
    assert "liquidity" not in shallow["markets"]["1X2"]
    assert shallow["akilli_para"]["likidite_agirligi"] == 0.0
    deep_sides = {side: {"bid_usd": 40_000, "ask_usd": 40_000} for side in ("HOME", "DRAW", "AWAY")}
    deep = {**poly, "x12_spread": .01,
            "polymarket_meta": {**poly["polymarket_meta"], "volume_usd": 400_000, "side_depth": deep_sides,
                                "steam": {"DRAW": {"delta_24h": .03, "delta_6h": .02, "delta_1h": .01}}}}
    [row] = trial.freeze([fixture], [ref], [deep], NOW)
    arms = row["markets"]["1X2"]
    assert row["version"] == "poly-price-flow-v2"
    assert trial.POLY_WEIGHT < arms["liquidity_weight"] <= trial.POLY_WEIGHT_MAX
    base, price, liq = arms["base"], arms["price"], arms["liquidity"]
    assert abs(liq[0] - base[0]) > abs(price[0] - base[0])  # derin piyasada Polymarket'e daha çok ağırlık
    assert row["akilli_para"]["momentum"]["DRAW"]["tutarli"] is True
    assert row["akilli_para"]["sapma"]["poly_keskin"]["HOME"] < 0
    grade = trial.summary({"a": row}, [fixture], [{"id": "a", "kickoff_utc": KO, "ft": [2, 0],
                                                   "kayit_utc": "2026-12-16T22:00Z"}])
    assert grade["1X2 + likidite"]["liquidity"]["n"] == 1
