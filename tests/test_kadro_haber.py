
from quantfoot.markets import kadro_haber as kh

EFFECTS = {"own_GK": 0.0, "opp_GK": 0.06, "own_DEF": 0.0, "opp_DEF": 0.03,
           "own_MID": 0.0, "opp_MID": 0.0, "own_FWD": 0.0, "opp_FWD": 0.0}


def test_position_groups_and_weights():
    assert kh.position_group("Kaleci") == "GK"
    assert kh.position_group("Stoper") == "DEF"
    assert kh.position_group("Sağ Bek") == "DEF"
    assert kh.position_group("Ön Libero") == "MID"
    assert kh.position_group("Merkez Orta Saha") == "MID"
    assert kh.position_group("Santrafor") == "FWD"
    assert kh.regular_weight({"importance": "GK1+CORE"}) == 1.0
    assert kh.regular_weight({"importance": "BENCH"}) == 0.0
    assert kh.regular_weight({"importance": "UNKNOWN", "pos": "Kaleci"}) == kh.UNKNOWN_GK_WEIGHT


def test_load_effects_shrinks_noisy_estimates():
    eff = kh.load_effects()
    assert eff["opp_GK"] > 0.04          # 6,3 ± 2,2 -> neredeyse olduğu gibi
    assert -0.010 < eff["own_MID"] < -0.005   # -1,0 ± 0,7 -> yaklaşık üçte ikisine küçülür


def test_adjust_moves_toward_team_facing_weakened_defence():
    probs = {"1": 0.45, "X": 0.27, "2": 0.28, "U2.5": 0.52, "A2.5": 0.48}
    res = kh.adjust(probs, {"GK": 0, "DEF": 0, "MID": 0, "FWD": 0}, {"GK": 1, "DEF": 1, "MID": 0, "FWD": 0}, EFFECTS)
    assert res["shift"]["1"] > 0.01
    assert res["shift"]["2"] < 0
    assert res["shift"]["U2.5"] > 0
    none = kh.adjust(probs, dict.fromkeys(kh.GROUPS, 0.0), dict.fromkeys(kh.GROUPS, 0.0), EFFECTS)
    assert abs(none["shift"]["1"]) < 1e-12


