from datetime import datetime, timedelta, timezone
from pathlib import Path
import json
import sys
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import fetch_global_odds as fg
import nesine_global as ng
from quantfoot.data.nesine import NesineEvent, NesineSelection
from quantfoot.data.sharp_sources import parse_the_odds_api_events

NOW = datetime(2026, 12, 2, 18, tzinfo=timezone.utc)
KO = NOW + timedelta(hours=2)
RECENT = (NOW - timedelta(minutes=5)).isoformat()


def match(selections=()):
    return NesineEvent(100, "Example City", "Example Town", KO, 7, list(selections))


def quote(**kwargs):
    return {"home": "Example City", "away": "Example Town", "kickoff": KO, "x12": [1.32, 5.1, 8],
            "fetched_utc": RECENT, "source": "Smarkets (borsa)"} | kwargs


def test_fresh_pool_never_admits_invalid_members_before_consensus():
    refs = [quote(), quote(source="Matchbook (borsa)", fetched_utc=None),
            quote(source="Pinnacle", fetched_utc=(NOW - timedelta(hours=4)).isoformat()),
            quote(source="Betfair", fetched_utc=(NOW + timedelta(seconds=5)).isoformat())]
    pool = ng._fresh_reference_pool(refs, NOW)
    assert [r["source"] for r in pool] == ["Smarkets (borsa)"]


def test_numeric_provider_league_does_not_abort_pairing():
    r1 = quote(league=3425)
    assert ng._owners([match()], [r1])[id(r1)] == 100


def test_book_old_update_cannot_be_fresh_or_mislabel_other_markets():
    def book(name, stamp, markets):
        return {"key": name, "last_update": stamp, "markets": markets}
    def market(k, items):
        return {"key": k, "outcomes":[dict(name=n, price=p, **({"point": 2.5} if k=="totals" else {})) for n,p in items]}
    ev = {"home_team":"Example City","away_team":"Example Town","commence_time":KO.isoformat()}
    ev["bookmakers"] = [
        book("pinnacle", (NOW-timedelta(days=1)).isoformat(), [market("h2h",[("Example City",1.32),("Draw",5.1),("Example Town",8)])]),
        book("matchbook", RECENT, [market("h2h",[("Example City",1.34),("Draw",5),("Example Town",8)])]),
        book("betfair_ex_eu", (NOW-timedelta(minutes=9)).isoformat(), [market("totals",[("Over",1.95),("Under",1.95)])]),
    ]
    raw=parse_the_odds_api_events([ev],fetched_utc=NOW.isoformat())[0]
    assert raw["source"]=="Matchbook (TheOddsAPI)"
    price=ng.price_event(match([NesineSelection(1,"Goals","Üst","2.5 Üst",1.8)]),
                         ng._fresh_reference_pool([raw],NOW)[0],"İngiltere Premier Lig")
    q=price["selections"][0]
    assert q["reference_members"]==[{"source":"Betfair (TheOddsAPI)","at":(NOW-timedelta(minutes=9)).isoformat()}]
    assert q["clv_ref_source"] is None  # match headline source differs


def test_corners_only_references_do_not_unlock_derived_goal_markets():
    e = match([NesineSelection(1, "Toplam", "6+", "6+ Gol", 10)])
    r = quote(markets={"Over/Under 9.5 corners":{"OVER|Over":.49,"UNDER|Under":.51}})
    assert ng.price_event(e,r,"İngiltere Premier Lig")["selections"] == []


def test_lineup_staleness_veto_survives_other_flags(monkeypatch):
    e=match()
    monkeypatch.setattr(ng,"espn_events",lambda d:[dict(id="espn",kickoff=KO,home=e.home,away=e.away)] if d=="20261202" else [])
    monkeypatch.setattr(ng,"research",lambda eid: {"teams":{"home":{},"away":{}}})
    monkeypatch.setattr(ng,"motivation",lambda *_: "test")
    monkeypatch.setattr(ng,"staleness_flags",lambda *_: ["global fiyat eski"])
    monkeypatch.setattr(ng,"load_user_absences",lambda: ({},None))
    monkeypatch.setattr(ng.fotmob,"enabled",lambda: False)
    from quantfoot.markets import lineup_xg
    monkeypatch.setattr(lineup_xg,"assess_motivation_risk",lambda *_:SimpleNamespace(
        regime="test",dead_rubber=False,one_sided=False,high_stakes_tight=False,flags=["motivasyon: test"]))
    rec={"code":e.code,"status":"fiyatlandı","ref_fetched_utc":RECENT,"reference":"Smarkets"}
    ng.attach_research([rec],[e],NOW.date(),None)
    assert rec["research_block"]


def test_switching_providers_does_not_create_steam(tmp_path):
    now=datetime.now(timezone.utc)
    at=(now-timedelta(minutes=10)).isoformat()
    prior=(now-timedelta(minutes=35)).isoformat()
    m={"code":1,"status":"fiyatlandı","reference":"Smarkets","ref_fetched_utc":at,
       "kickoff_iso":(now+timedelta(hours=1)).isoformat(),
       "selections":[{"name":"MS 1","key":"test","odds":1.5,"direct":True,"fair_prob":.76,
                      "reference_members":[{"source":"Smarkets","at":at}]}]}
    old={**m,"reference":"Matchbook","ref_fetched_utc":prior,
         "selections":[{**m["selections"][0],"fair_prob":.69,"reference_members":[{"source":"Matchbook","at":prior}]}]}
    ng.record_history(tmp_path,[old])
    assert not ng.lagging_selections(ng._history(tmp_path),[m])


def test_empty_refresh_keeps_prior_snapshot_time_and_payload(tmp_path, monkeypatch):
    p=tmp_path/"references.json"
    old={"references":[quote(fetched_utc=RECENT)],"generated_utc":RECENT,"full_utc":RECENT}
    p.write_text(json.dumps(old,default=str))
    before=p.read_bytes()
    monkeypatch.setattr(fg,"OUT",tmp_path)
    for key in ("smarkets","matchbook","football_data","fetch_season_history","fetch_new_league_history"):
        monkeypatch.setattr(fg,key,lambda **_:[])
    fg.light(2)
    assert p.read_bytes()==before
    monkeypatch.setattr(sys,"argv",["fetch_global_odds.py"])
    fg.main()
    assert p.read_bytes()==before


def test_impossible_goal_quotes_clear_preexisting_grid_and_omit_fits():
    e = match([NesineSelection(1, "MS", "1", "MS 1", 1.8),
               NesineSelection(2, "Goals", "Üst", "3.5 Üst", 2.0),
               NesineSelection(3, "Goals", "6+", "6+ Gol", 8.0)])
    r = quote(ou=[2.5,[2.0,2.0]], markets={"Over/Under 3.5":{"OVER|Over":.8,"UNDER|Under":.2}})
    ng.PRICED[e.code]={"joint":"incorrect old grid"}
    got=ng.price_event(e,r,"İngiltere Premier Lig")
    assert not got["derivatives_priced"] and got["goal_constraint_error"]
    assert [s["name"] for s in got["selections"]]==["MS 1"]
    assert e.code not in ng.PRICED


def test_provider_disagreement_is_not_resurrected_by_a_third_source():
    ref1 = quote(markets={"Both Teams To Score":{"YES|Yes":.7,"NO|No":.3}})
    ref2 = quote(source="Matchbook",markets={"Both Teams To Score":{"YES|Yes":.5,"NO|No":.5}})
    ref3 = quote(source="Betfair",markets={"Both Teams To Score":{"YES|Yes":.65,"NO|No":.35}})
    pooled = ng.consensus_multi([ref1,ref2,ref3])
    assert "Both Teams To Score" not in pooled["markets"]
    assert pooled["goal_market_conflict"]


def test_keep_good_reference_when_cache_file_is_broken(tmp_path, monkeypatch):
    path=tmp_path/"refs.json"
    monkeypatch.setattr(ng,"GLOBAL_FILE",path)
    for content in ("not json", json.dumps({"generated_utc":"2026-12-02T18:00:00","references":[]})):
        path.write_text(content)
        assert ng.global_references()==([],None)


def test_lag_history_preserves_bulletin_receipt_and_never_backdates_reference(tmp_path):
    now = datetime.now(timezone.utc)
    capture = (now - timedelta(minutes=5)).isoformat()
    kickoff = (now + timedelta(hours=1)).isoformat()
    selection = {"key": "1|MS 1|0", "name": "MS 1", "odds": 1.85, "fair_prob": .6, "direct": True,
                 "reference_members": [{"source": "Smarkets (borsa)", "at": capture}]}
    m = {"code": 20, "kickoff_iso": kickoff, "nesine_captured_utc": capture, "status": "fiyatlandı",
         "selections": [selection, {**selection, "key": "1|MS 2|0",
          "reference_members": [{"source": "Smarkets (borsa)", "at": (now - timedelta(minutes=1)).isoformat()}]}]}
    ng.record_history(tmp_path, [m, {**m, "code": 21, "nesine_captured_utc": None}])
    row, = ng._history(tmp_path)
    assert row["ts"] == capture
    assert set(row["m"]) == {"20"}
    assert set(row["m"]["20"]["s"]) == {"1|MS 1|0"}


def test_conflicting_same_snapshot_is_not_saved_as_line_evidence(tmp_path):
    now = datetime.now(timezone.utc)
    capture = (now - timedelta(minutes=1)).isoformat()
    selection = {"key": "1|MS 1|0", "odds": 1.85, "fair_prob": .6, "direct": True,
                 "reference_members": [{"source": "Smarkets (borsa)", "at": capture}]}
    row = {"code": 20, "kickoff_iso": (now + timedelta(hours=1)).isoformat(),
           "nesine_captured_utc": capture, "status": "fiyatlandı",
           "selections": [selection, {**selection, "odds": 1.77}]}
    ng.record_history(tmp_path, [row])
    assert ng._history(tmp_path) == []
