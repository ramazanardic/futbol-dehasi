"""ilk11_zamanlama_olcum: erken fiyat kabul anından önce ve aynı kaynaktan, kapanış başlamadan önce seçilir."""

import ilk11_zamanlama_olcum as t
import piyasa_verimsizligi as pv

EFF = {"own_GK": 0.0, "opp_GK": 0.06, "own_DEF": 0.0, "opp_DEF": 0.03, "own_MID": 0.0, "opp_MID": 0.0,
       "own_FWD": 0.0, "opp_FWD": 0.0}


def _kadro(mid="m1", lig="eng.2", home="A FC", away="B FC"):
    return {"id": mid, "kayit_utc": "2026-12-12T14:10:00+00:00", "kickoff_utc": "2026-12-12T15:00:00+00:00",
            "ilk11_kabul_utc": "2026-12-12T13:45:00+00:00", "espn_lig": lig, "home": home, "away": away,
            "gecmis": {"ev": 10, "dep": 10},
            "eksik_grup": {"ev": {"GK": 1.0, "DEF": 0.0, "MID": 0.0, "FWD": 0.0},
                           "dep": {"GK": 0.0, "DEF": 0.0, "MID": 0.0, "FWD": 0.0}}}


def _fiyat(mid, saat, kaynak, x12, ou=(1.9, 1.9)):
    return {"id": mid, "fetched_utc": f"2026-12-12T{saat}:00+00:00", "kaynak": kaynak, "x12": list(x12),
            "ou25": list(ou)}


def test_prices_are_split_at_lineup_acceptance_and_same_source():
    f = [_fiyat("m1", "11:00", "S", (2.0, 3.5, 4.0)), _fiyat("m1", "13:30", "S", (2.1, 3.4, 3.8)),
         _fiyat("m1", "13:40", "M", (9.0, 9.0, 1.2)),  # başka kaynak: erken fiyat olamaz
         _fiyat("m1", "14:50", "S", (2.3, 3.4, 3.3)), _fiyat("m1", "15:10", "S", (5.0, 3.0, 1.8))]  # başladıktan sonra
    rows = t.eslestir([_kadro()], f, EFF)
    assert len(rows) == 1
    r = rows[0]
    assert r["fiyat_once_utc"].startswith("2026-12-12T13:30") and r["kapanis_utc"].startswith("2026-12-12T14:50")
    assert r["p1"]["1"] < r["p0"]["1"]  # ev sahibinin kalecisi eksik: rakibin gol oranı artar


def test_women_matches_and_short_history_are_excluded():
    f = [_fiyat(m, s, "S", (2.0, 3.5, 4.0)) for m in ("w", "h") for s in ("13:00", "14:30")]
    kisa = _kadro("h")
    kisa["gecmis"] = {"ev": 3, "dep": 10}
    rows = t.eslestir([_kadro("w", lig="eng.w.1", home="A FC Women", away="B FC Women"), kisa], f, EFF)
    assert rows == []


def test_multiple_comparison_adjustments_are_monotone_and_bounded():
    p = [0.01, 0.04, 0.03, 0.5]
    h, b = pv.holm(p), pv.bh(p)
    assert all(0 <= x <= 1 for x in h + b)
    assert h[0] == 0.04 and abs(h[3] - 0.5) < 1e-12
    assert all(hi >= bi - 1e-12 for hi, bi in zip(h, b))  # Holm, BH'den daha temkinli
