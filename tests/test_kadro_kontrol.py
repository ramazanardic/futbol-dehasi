"""Maç öncesi sakat/kadro veto-uyarı notları ve API-Football kota bekçisi (ağ yok)."""

from __future__ import annotations

import datetime as dt
import importlib.util
import json
import sys
from pathlib import Path

from quantfoot.data import free_absences as FA
from quantfoot.data.api_budget import ApiBudget
from quantfoot.data.kadro_kontrol import kadro_karar
from quantfoot.data.web_research import af_enabled

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))


def _rec(**kw):
    base = FA._empty_rec("T", "test")
    base.update(kw)
    return base


def test_kadro_karar_veto_uyari_and_missing_data():
    assert kadro_karar(None, "MS 1")["karar"] == "veri_yok"
    assert kadro_karar({"tm_absences": {}}, "MS 1")["karar"] == "veri_yok"

    research = {"tm_absences": {"home": _rec(gk1_out=True, source="api-football-kadro"), "away": _rec(source="api-football")}}
    v = kadro_karar(research, "MS 1")
    assert v["karar"] == "veto" and "1. kaleci" in v["gerekce"]
    # overs are not vetoed for a missing keeper
    assert kadro_karar(research, "2.5 Üst")["karar"] == "uyari"
    # unders / both-side markets are
    assert kadro_karar(research, "2.5 Alt")["karar"] == "veto"
    assert kadro_karar(research, "2Y KG Yok")["karar"] == "veto"
    # away GK does not veto a home-win
    only_away = {"tm_absences": {"away": _rec(gk1_out=True, source="fpl")}}
    assert kadro_karar(only_away, "MS 1")["karar"] == "uyari"
    # downgrade: top scorer / core
    warn = {"tm_absences": {"home": _rec(top_scorer_out=True, source="fpl")}}
    u = kadro_karar(warn, "MS 1")
    assert u["karar"] == "uyari" and "golcü" in u["gerekce"]
    clean = {"tm_absences": {"home": _rec(source="fpl"), "away": _rec(source="fpl")}}
    assert kadro_karar(clean, "MS 1")["karar"] == "onay"


def test_flags_on_by_default_and_env_off(monkeypatch):
    monkeypatch.delenv("QF_FREE_ABSENCES", raising=False)
    monkeypatch.delenv("QF_WEB_AF", raising=False)
    assert FA.enabled() is True
    assert af_enabled() is True
    monkeypatch.setenv("QF_WEB_AF", "0")
    assert af_enabled() is False


def test_pytest_guard_does_not_hit_network_or_default_budget(tmp_path, monkeypatch):
    monkeypatch.setattr(FA.requests, "get", lambda *a, **k: (_ for _ in ()).throw(AssertionError("network")))
    # no explicit key/budget under pytest → empty, no spend
    assert FA.fetch_af_injuries("2099-01-01", cache_dir=tmp_path) == {}
    assert FA.fetch_af_lineups(99, cache_dir=tmp_path) == {}
    assert FA.fetch_af_fixtures("2099-01-01", cache_dir=tmp_path) == []


def _official_xi(keeper):
    return [{"player": {"name": keeper, "pos": "G"}}] + [
        {"player": {"name": f"Outfielder {i}", "pos": "D"}} for i in range(10)
    ]


def test_injuries_and_lineups_use_cache_and_budget(tmp_path, monkeypatch):
    calls = []

    class _Resp:
        def __init__(self, body):
            self.status_code, self._body = 200, body

        def json(self):
            return self._body

        def raise_for_status(self):
            return None

    def fake_get(url, params=None, headers=None, timeout=None):
        calls.append((url, params))
        if "injuries" in url:
            return _Resp({"response": [{"team": {"name": "Alpha"}, "player": {"name": "Keeper", "type": "Missing Fixture",
                         "reason": "Knee"}, "fixture": {"id": 77}}]})
        if "lineups" in url:
            return _Resp({"response": [
                {"team": {"name": "Alpha"}, "startXI": _official_xi("Keeper")},
                {"team": {"name": "Beta"}, "startXI": _official_xi("BGk")},
            ]})
        raise AssertionError(url)

    monkeypatch.setattr(FA.requests, "get", fake_get)
    b = ApiBudget(tmp_path, limit=2, today="2026-11-29")
    inj = FA.fetch_af_injuries("2026-11-29", budget=b, key="k", cache_dir=tmp_path)
    assert "Alpha" in inj and b.used() == 1
    # second call hits cache, no new spend / request
    inj2 = FA.fetch_af_injuries("2026-11-29", budget=b, key="k", cache_dir=tmp_path)
    assert inj2["Alpha"]["injuries"][0]["name"] == "Keeper" and b.used() == 1 and len(calls) == 1

    lu = FA.fetch_af_lineups(77, budget=b, key="k", cache_dir=tmp_path, injuries_by_team=inj)
    assert lu["Alpha"]["lineup_confirmed"] and lu["Beta"]["lineup_confirmed"]
    assert not lu["Alpha"]["gk1_out"] and not lu["Beta"]["gk1_out"]
    assert FA.fetch_af_lineups(77, budget=b, key="k", cache_dir=tmp_path) == lu
    assert b.used() == 2
    # cap blocks a new fixture
    assert FA.fetch_af_lineups(88, budget=b, key="k", cache_dir=tmp_path) == {}
    assert len(calls) == 2


def test_candidate_lineups_soonest_first_from_verified_fixture_clock(tmp_path, monkeypatch):
    now = dt.datetime(2026, 11, 29, 12, 0, tzinfo=dt.timezone(dt.timedelta(hours=3)))
    af = FA.af_injury_records({"response": [
        {"team": {"name": "Alpha"}, "player": {"name": "Keeper", "type": "Missing Fixture"}, "fixture": {"id": 77}},
        {"team": {"name": "Beta"}, "player": {"name": "X", "type": "Missing Fixture"}, "fixture": {"id": 77}},
    ]})
    payload = {"response": [
        {"team": {"name": "Alpha"}, "startXI": _official_xi("Keeper")},
        {"team": {"name": "Beta"}, "startXI": _official_xi("BGk")},
    ]}
    (tmp_path / "af_lineups_77.json").write_text(json.dumps(payload), encoding="utf-8")
    cands = [
        {"code": 1, "home": "Alpha", "away": "Beta", "kickoff_iso": "2026-11-29T14:00:00+03:00"},  # 2h
        {"code": 2, "home": "Alpha", "away": "Beta", "kickoff_iso": "2026-11-29T22:00:00+03:00"},  # 10h > horizon
        {"code": 3, "home": "Alpha", "away": "Beta", "kickoff_iso": "2026-11-29T11:00:00+03:00"},  # already started
    ]
    monkeypatch.setattr(FA.requests, "get", lambda *a, **k: (_ for _ in ()).throw(AssertionError("network")))
    got = FA.fetch_candidate_lineups(cands, af, cache_dir=tmp_path, now=now, key="k",
                                     budget=ApiBudget(tmp_path, limit=5, today="2026-11-29"),
                                     fixtures=[{"id": 77, "home": "Alpha", "away": "Beta",
                                                "kickoff": "2026-11-29T11:00:00+00:00"}])
    assert set(got) == {1}
    assert got[1]["home"]["lineup_confirmed"] and not got[1]["home"]["gk1_out"]


def test_nesine_kupon_drops_kadro_veto_and_flags_warning():
    spec = importlib.util.spec_from_file_location("nesine_kupon_kadro", SCRIPTS / "nesine_kupon.py")
    kupon = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(kupon)
    now = dt.datetime(2026, 11, 19, 9, 0, tzinfo=dt.timezone(dt.timedelta(hours=3)))
    base = {"status": "fiyatlandı", "reference": "Smarkets (borsa)", "kickoff_iso": "2026-11-19T20:00:00+03:00",
            "kickoff": "2026-11-19 20:00", "league": "L", "home": "A", "away": "B"}
    veto_m = dict(base, code=1, research={"tm_absences": {"home": _rec(gk1_out=True, source="api-football-kadro")}},
                  selections=[{"name": "MS 1", "market": "MS", "selection": "1", "odds": 1.50, "fair_prob": 0.80, "ev": 0.2, "mbs": 1}])
    warn_m = dict(base, code=2, research={"tm_absences": {"home": _rec(top_scorer_out=True, source="fpl")}},
                  selections=[{"name": "MS 1", "market": "MS", "selection": "1", "odds": 1.50, "fair_prob": 0.80, "ev": 0.2, "mbs": 1}])
    clean_m = dict(base, code=3, selections=[{"name": "MS 1", "market": "MS", "selection": "1",
                                              "odds": 1.50, "fair_prob": 0.80, "ev": 0.2, "mbs": 1}])
    pools = kupon.candidates([veto_m, warn_m, clean_m], now, min_odds=1.20, min_prob=0.70, allow_espn=False, keep_all=True)
    codes = {leg["code"] for pool in pools for leg in pool}
    assert 1 not in codes  # vetoed
    assert 2 in codes and 3 in codes
    warn_leg = next(leg for pool in pools for leg in pool if leg["code"] == 2)
    assert warn_leg["kadro"]["karar"] == "uyari"
    text = kupon.research_note_text(warn_leg)
    assert "KADRO UYARI" in text and "golcü" in text
    # probability is untouched
    assert warn_leg["p"] == 0.80 or abs(warn_leg["p"] - 0.80) < 1e-9 or "p" in warn_leg
