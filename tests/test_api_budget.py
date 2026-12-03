"""API-Football günlük kota bütçesi ve gün önbelleği (ücretsiz plan 100 istek/gün)."""

from __future__ import annotations

import sys
from pathlib import Path

from quantfoot.data import api_football as AF
from quantfoot.data.api_budget import ApiBudget

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))


def test_budget_caps_and_persists(tmp_path):
    b = ApiBudget(tmp_path, limit=3, today="2026-11-22")
    assert b.spend(1, "a") and b.spend(2, "b")
    assert not b.spend(1, "c")
    assert ApiBudget(tmp_path, limit=3, today="2026-11-22").used() == 3
    assert ApiBudget(tmp_path, limit=3, today="2026-11-23").used() == 0  # new day, new counter


class _Resp:
    def __init__(self, body):
        self.status_code, self._body = 200, body

    def json(self):
        return self._body


def test_fetch_respects_budget_and_caches(tmp_path, monkeypatch):
    calls = []

    def fake_get(url, params=None, headers=None, timeout=None):
        calls.append(url)
        if url.endswith("/fixtures"):
            return _Resp({"response": [{"fixture": {"id": 1, "date": "2026-11-22T15:00:00+00:00"},
                                        "league": {"name": "L"}, "teams": {"home": {"name": "A"}, "away": {"name": "B"}}}]})
        return _Resp({"response": [], "paging": {"current": 1, "total": 5}})

    monkeypatch.setattr(AF.requests, "get", fake_get)
    b = ApiBudget(tmp_path, limit=3, today="2026-11-22")
    AF.fetch_api_football_references(["2026-11-22", "2026-11-23"], api_key="k", budget=b, cache_dir=tmp_path)
    assert len(calls) == 3 and b.used() == 3  # 1 fixtures + 2 odds pages, then the cap stops everything


def test_cached_day_is_not_refetched(tmp_path, monkeypatch):
    import json
    (tmp_path / "odds_refs_2026-11-22.json").write_text(json.dumps([{"source": "Pinnacle (API-Football)",
        "home": "A", "away": "B", "kickoff": "x", "kickoff_utc": "2026-11-22T15:00:00+00:00", "x12": [2, 3, 4]}]))
    monkeypatch.setattr(AF.requests, "get", lambda *a, **k: (_ for _ in ()).throw(AssertionError("network")))
    b = ApiBudget(tmp_path, limit=10, today="2026-11-22")
    refs = AF.fetch_api_football_references(["2026-11-22"], api_key="k", budget=b, cache_dir=tmp_path)
    assert len(refs) == 1 and refs[0]["kickoff"].hour == 15 and b.used() == 0


def test_gunluk_tahmin_loads_only_whitelisted_env_keys(tmp_path):
    import gunluk_tahmin as G
    f = tmp_path / ".env"
    f.write_text("API_FOOTBALL_KEY=abc\nOTHER_SECRET=zzz\n")
    env = {}
    assert G.load_env_keys(f, env) == ["API_FOOTBALL_KEY"]
    assert env == {"API_FOOTBALL_KEY": "abc"}
    env2 = {"API_FOOTBALL_KEY": "own"}
    G.load_env_keys(f, env2)
    assert env2["API_FOOTBALL_KEY"] == "own"


def test_empty_day_is_cached_so_quota_is_not_respent(tmp_path, monkeypatch):
    calls = []
    monkeypatch.setattr(AF.requests, "get", lambda url, **k: calls.append(url) or _Resp({"response": []}))
    b = ApiBudget(tmp_path, limit=10, today="2026-11-22")
    for _ in range(3):
        AF.fetch_api_football_references(["2026-11-24"], api_key="k", budget=b, cache_dir=tmp_path)
    assert len(calls) == 1 and b.used() == 1


def test_concurrent_reservations_share_one_limit(tmp_path):
    from concurrent.futures import ThreadPoolExecutor
    from threading import Barrier

    start = Barrier(8)
    def reserve(_):
        budget = ApiBudget(tmp_path, limit=1)
        start.wait()
        return budget.spend()

    with ThreadPoolExecutor(8) as workers:
        assert sum(workers.map(reserve, range(8))) == 1
    assert ApiBudget(tmp_path).used() == 1


def test_dossier_and_default_references_share_cap_and_cache_hits_are_free(tmp_path, monkeypatch):
    from quantfoot.data import api_budget, match_dossier as md
    import pytest

    monkeypatch.setattr(api_budget, "DEFAULT_DIR", tmp_path / "budget")
    monkeypatch.setenv("API_FOOTBALL_MAX_REQ", "2")
    calls = []
    monkeypatch.setattr(AF.requests, "get", lambda *a, **kw: calls.append("refs") or _Resp({"response": []}))
    http = md.CachedHttp(tmp_path / "http", fetch=lambda *a: (200, {"response": [calls.append("dossier")]}))
    api = md.ApiFootball(http, key="k", daily_limit=90)
    AF.fetch_api_football_references(["2026-11-22"], api_key="k")
    api.get("injuries", {"fixture": 1}, 60)
    api.get("injuries", {"fixture": 1}, 60)
    with pytest.raises(md.QuotaExceeded):
        api.get("injuries", {"fixture": 2}, 60)
    assert calls == ["refs", "dossier"] and api.used_today() == 2


def test_malformed_counter_does_not_reopen_quota(tmp_path):
    budget = ApiBudget(tmp_path, limit=10, today="2026-11-22")
    for payload in ('{', '[]', '{"used":-3}', '{"used":true}', '{"used":1,"log":"wrong"}'):
        budget.path.write_text(payload)
        assert budget.remaining() == 0
        assert not budget.spend()
        assert budget.path.read_text() == payload


def test_retained_budget_switches_at_istanbul_midnight(tmp_path, monkeypatch):
    import datetime as dt
    from quantfoot.data import api_budget

    days = iter((dt.date(2026, 11, 22), dt.date(2026, 11, 23)))
    monkeypatch.setattr(api_budget, "_today_tsi", lambda: next(days))
    budget = ApiBudget(tmp_path, limit=1)
    assert budget.spend() and budget.spend()
    assert len(list(tmp_path.glob("butce_*.json"))) == 2
