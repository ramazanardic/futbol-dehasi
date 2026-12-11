import datetime as dt

from quantfoot.markets import kadro_haber as kh

EFFECTS = {"own_GK": 0.0, "opp_GK": 0.06, "own_DEF": 0.0, "opp_DEF": 0.03,
           "own_MID": 0.0, "opp_MID": 0.0, "own_FWD": 0.0, "opp_FWD": 0.0}


def _league(fetched: str, injuries: dict) -> dict:
    clubs = {"1": {"club_id": "1", "name": "Alpha FC"}, "2": {"club_id": "2", "name": "Beta United"}}
    return {"ok": True, "fetched_utc": fetched, "clubs": clubs, "injuries": injuries, "suspensions": {}}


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


def test_news_needs_two_snapshots():
    p = {"name": "Kaleci Bir", "pos": "Kaleci", "reason": "Diz", "mv_eur": 1e6, "is_gk": True}
    a = _league("2026-12-01T00:00:00+00:00", {})
    b = _league("2026-12-02T00:00:00+00:00", {"1": [p]})
    c = _league("2026-12-03T00:00:00+00:00", {"1": [p]})
    flap = _league("2026-12-03T00:00:00+00:00", {})
    out = kh.news_confirmed(a, b, c)
    assert [(e["club"], e["change"], e["name"]) for e in out] == [("Alpha FC", "out", "Kaleci Bir")]
    assert kh.news_confirmed(a, b, flap) == []          # bir görüntüde görünüp kaybolan sayılmaz
    back = kh.news_confirmed(c, a, a)
    assert [e["change"] for e in back] == ["back"]


def test_find_match_rejects_name_of_other_club():
    after = dt.datetime(2026, 12, 1, tzinfo=dt.timezone.utc)
    refs = [{"home": "FC St. Gallen", "away": "Grasshopper Club Zurich", "kickoff_utc": "2026-12-02T18:00:00Z"},
            {"home": "FC Zurich", "away": "FC Basel", "kickoff_utc": "2026-12-03T18:00:00Z"}]
    rivals = ["FC Zürich", "Grasshopper Club Zürich", "FC St. Gallen 1879", "FC Basel 1893"]
    ref, side = kh.find_match("FC Zürich", refs, set(), after, rivals=rivals)
    assert ref["home"] == "FC Zurich" and side == "home"


def test_signal_status_depends_on_price_time():
    ref = {"home": "Alpha", "away": "Beta", "kickoff_utc": "2026-12-03T18:00:00+00:00",
           "fetched_utc": "2026-12-02T10:00:00+00:00", "x12": [2.1, 3.4, 3.6], "ou": [2.5, [1.95, 1.9]]}
    ev = [{"club": "Beta", "name": "K", "pos": "Kaleci", "is_gk": True, "importance": "GK1+CORE", "change": "out"},
          {"club": "Beta", "name": "S", "pos": "Stoper", "importance": "CORE", "change": "out"}]
    news_at = dt.datetime(2026, 12, 2, 12, tzinfo=dt.timezone.utc)
    sig = kh.signals_for_match(ref, {"away": ev}, EFFECTS, news_at)
    sels = {s.selection: s for s in sig}
    assert "1" in sels and sels["1"].status == "fiyatlanmamış_olabilir"
    assert sels["1"].news_prob > sels["1"].price_prob
    later = kh.signals_for_match({**ref, "fetched_utc": "2026-12-02T13:00:00+00:00"}, {"away": ev}, EFFECTS, news_at)
    assert all(s.status == "fiyat_sonra" for s in later)
