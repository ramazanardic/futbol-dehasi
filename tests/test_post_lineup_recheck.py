from datetime import datetime, timedelta, timezone
import importlib.util
from pathlib import Path
import sys

import pytest

spec = importlib.util.spec_from_file_location("post_lineup_recheck",
    Path(__file__).resolve().parents[1] / "scripts" / "post_lineup_recheck.py")
R = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = R
spec.loader.exec_module(R)

NOW = datetime(2026, 12, 4, 19, tzinfo=timezone.utc)
KO = NOW + timedelta(hours=1)
KEY = "1|MS 1|0"
LEG = {"code": 1, "match": "A - B", "key": KEY, "p_raw": .66, "p": .61}
FIX = {"code": 1, "home": "A", "away": "B", "kickoff_iso": KO.isoformat(), "research": {"espn_event": "5"}}


def test_both_teams_and_kickoff_are_required():
    def hdr(time):
        return {"header": {"id": "5", "competitions": [{"date": time.isoformat(), "competitors": [
            {"homeAway": "home", "team": {"id": "A"}}, {"homeAway": "away", "team": {"id": "B"}}]}]}}
    starts = lambda _, team: [{"id": team + str(i)} for i in range(11)]
    both = R.confirmed_xi(hdr(KO), "5", KO, starts)
    assert both and len(both) == 2
    assert R.confirmed_xi(hdr(KO - timedelta(days=1)), "5", KO, starts) is None
    assert R.confirmed_xi(hdr(KO), "7", KO, starts) is None
    assert R.confirmed_xi(hdr(KO), "5", KO, lambda _, t: starts(_, t)[:10] if t == "A" else starts(_, t)) is None
    assert R.confirmed_xi(hdr(KO), "5", KO, lambda *_: [{"id": "x"}] * 11) is None
    assert R.confirmed_xi(hdr(KO), "5", KO, lambda *_: [{"id": str(i)} for i in range(11)]) is None


def price(minutes=1, *, key=KEY, p=.57, ref_minutes=None, **overrides):
    stamp = (NOW + timedelta(minutes=minutes)).isoformat()
    ref = (NOW + timedelta(minutes=minutes if ref_minutes is None else ref_minutes)).isoformat()
    source = "Smarkets (borsa)"
    return {**FIX, "status": "fiyatlandı", "nesine_captured_utc": stamp,
            "selections": [{"key": key, "direct": True, "fair_prob": p, "odds": 1.65,
                            "clv_ref_source": source, "reference_members": [{"source": source, "at": ref}]}],
            **overrides}


def test_compare_raw_to_raw_without_rewriting_leg():
    result = R.compare_leg(LEG, KO, NOW, NOW + timedelta(minutes=2), price())
    assert result["status"] == "refreshed"
    assert result["old_p"] == .66 and result["new_p"] == .57
    assert result["delta_pp"] == -9
    assert LEG["p"] == .61


@pytest.mark.parametrize("fresh", [
    price(-1), price(ref_minutes=-1), price(ref_minutes=3), price(ref_minutes=1.5), price(key="2|MS 1|0"),
    price(p=float("nan")), price(home="Wrong"),
    price(status="Nesine-only"), price(3), price(selections=[]),
])
def test_inadequate_prices_never_compare(fresh):
    result = R.compare_leg(LEG, KO, NOW, NOW + timedelta(minutes=2), fresh)
    assert result["status"] != "refreshed"
    assert result["new_p"] is None


def test_no_compare_during_match_or_if_original_probability_not_same_layer():
    assert R.compare_leg(LEG, KO, NOW, KO, price())["status"] != "refreshed"
    assert R.compare_leg({**LEG, "p_raw": None}, KO, NOW, NOW + timedelta(minutes=2), price())["new_p"] is None


def test_first_seen_only_reused_for_same_confirmed_xi():
    state = {}
    ids = (tuple("a" + str(i) for i in range(11)), tuple("b" + str(i) for i in range(11)))
    assert R.first_seen(state, FIX, KO, ids, NOW) == NOW
    assert R.first_seen(state, FIX, KO, ids, NOW + timedelta(minutes=2)) == NOW
    revised = (("new", *ids[0][1:]), ids[1])
    assert R.first_seen(state, FIX, KO, revised, NOW + timedelta(minutes=4)) == NOW + timedelta(minutes=4)


@pytest.mark.parametrize("complete", [True, False])
def test_opt_in_command_batches_only_confirmed_active_legs(tmp_path, monkeypatch, complete):
    import json
    import kupon_kontrol as K
    import nesine_global as N
    from quantfoot.data import match_research as M

    now = datetime.now(timezone.utc)
    kickoff = now + timedelta(minutes=60)
    date = now.date().isoformat()
    folder = tmp_path / date
    folder.mkdir()
    monkeypatch.setattr(K, "AREA", tmp_path)
    monkeypatch.setattr(K, "DAILY", tmp_path)
    monkeypatch.setattr(K, "active_coupons", lambda _: {"valid"})
    leg = {**LEG, "selection": "MS 1", "coupons": ["valid #1"], "kickoff_iso": kickoff.isoformat()}
    fixture = {**FIX, "kickoff_iso": kickoff.isoformat()}
    monkeypatch.setattr(K, "coupon_legs", lambda _: {"current": leg,
        "old": {**leg, "code": 2, "coupons": ["old #1"]}})
    (folder / "nesine_global.json").write_text(json.dumps({"matches": [fixture]}))
    placed = folder / "kupon_valid.json"
    placed.write_text("original")
    monkeypatch.setattr(M, "_summary", lambda _: {"header": {"id": "5", "competitions": [{
        "date": kickoff.isoformat(), "competitors": [{"homeAway": "home", "team": {"id": "A"}},
        {"homeAway": "away", "team": {"id": "B"}}]}]}})
    monkeypatch.setattr(M, "_starters", lambda _, t: [{"id": t + str(i)}
        for i in range(11 if complete or t == "A" else 10)])
    calls = []

    def analyze(day, **kw):
        calls.append(kw["match_codes"])
        stamp = datetime.now(timezone.utc).isoformat()
        fresh = price(kickoff_iso=kickoff.isoformat(), nesine_captured_utc=stamp)
        fresh["selections"][0]["reference_members"][0]["at"] = stamp
        return [fresh], {}, []

    monkeypatch.setattr(N, "analyze_day", analyze)
    report, = K.cmd_ilk11(date)
    assert report["status"] == ("refreshed" if complete else "lineup_unverified")
    assert calls == ([{1}] if complete else [])
    assert placed.read_text() == "original"


def test_price_refresh_is_not_attributed_to_players_and_requires_exact_sharp_source():
    result = R.compare_leg(LEG, KO, NOW, NOW + timedelta(minutes=2), price())
    assert result["comparison_kind"] == "market_refresh"
    assert result["player_impact_measured"] is False
    fake = price()
    fake["selections"][0]["clv_ref_source"] = "Pinnacle not an approved source"
    fake["selections"][0]["reference_members"][0]["source"] = fake["selections"][0]["clv_ref_source"]
    rejected = R.compare_leg(LEG, KO, NOW, NOW + timedelta(minutes=2), fake)
    assert rejected["status"] != "refreshed"


def test_same_reference_evidence_required_for_an_alert_comparison():
    p = price()
    correct = {"source": p["selections"][0]["clv_ref_source"], "fair_prob": LEG["p_raw"],
               "at": (NOW - timedelta(minutes=10)).isoformat()}
    for opening, expected in [(None, False), (correct, True), ({**correct, "fair_prob": .95}, False),
                              ({**correct, "source": "Matchbook (borsa)"}, False)]:
        report = R.compare_leg({**LEG, "opening_reference": opening}, KO, NOW, NOW + timedelta(minutes=2), p)
        assert report["same_reference_source"] is expected
        assert report["status"] == "refreshed"
