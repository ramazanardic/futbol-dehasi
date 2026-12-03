"""Regression tests for v29 final audit repairs (O02-O47)."""

from __future__ import annotations

import importlib
import json
from pathlib import Path
import sys
import threading

import numpy as np
import pytest
from scipy.stats import t as student_t

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))


def test_o02_o03_metrics_normalization_student_t_and_brier_identity():
    from quantfoot.evaluation.clv_tracker import brier_decomposition
    from quantfoot.evaluation.metrics import betting_metrics, multiclass_log_loss

    # O03: rows summing to 1.02 must be normalized cleanly for log-loss
    unnorm = np.array([[0.51, 0.30, 0.21], [0.20, 0.32, 0.50]])
    ll = multiclass_log_loss(unnorm, np.array([0, 2]))
    assert np.isfinite(ll) and ll > 0.0

    # O02: betting_metrics uses Student-t df=n-1 and avoids fake certainty at n=1
    m1 = betting_metrics(np.array([0.25]))
    assert m1["t_stat"] == 0.0 and m1["p_value"] == 1.0

    rets = np.array([0.40, -0.10, 0.30, 0.20])
    m4 = betting_metrics(rets)
    expected_p = float(student_t.sf(m4["t_stat"], df=len(rets) - 1))
    assert m4["p_value"] == pytest.approx(expected_p, abs=1e-12)

    # O02: continuous probabilities within bins still satisfy Brier == MCB - DSC + UNC
    y_true = np.array([1, 0, 1, 1, 0, 0, 1, 0, 1, 0], dtype=float)
    y_prob = np.array([0.82, 0.88, 0.84, 0.19, 0.11, 0.14, 0.56, 0.44, 0.71, 0.35], dtype=float)
    dec = brier_decomposition(y_true, y_prob, n_bins=5)
    assert dec.brier == pytest.approx(dec.mcb - dec.dsc + dec.unc, abs=1e-5)


def test_o13_omni_ht_1x2_matches_joint_marginal():
    from quantfoot.markets.omni_markets import compute_omni_markets

    bundle = compute_omni_markets(1.65, 1.15)
    assert bundle.joint is not None
    mat_1h = bundle.joint.sum(axis=(2, 3))
    p1 = float(np.sum(np.tril(mat_1h, -1)))
    px = float(np.trace(mat_1h))
    p2 = float(np.sum(np.triu(mat_1h, 1)))
    assert bundle.ht_1x2["İY 1"] == pytest.approx(round(p1, 4), abs=1e-4)
    assert bundle.ht_1x2["İY 0"] == pytest.approx(round(px, 4), abs=1e-4)
    assert bundle.ht_1x2["İY 2"] == pytest.approx(round(p2, 4), abs=1e-4)


def test_o19_atomic_write_thread_local_session_and_corrupt_cache(tmp_path):
    from quantfoot.data.match_dossier import CachedHttp
    from quantfoot.data.web_research import Http
    from quantfoot.paths import atomic_write_json

    out_file = tmp_path / "sub" / "state.json"
    atomic_write_json(out_file, {"ok": True, "n": 3}, indent=1)
    assert json.loads(out_file.read_text(encoding="utf-8")) == {"ok": True, "n": 3}
    assert not list(out_file.parent.glob("*.tmp"))

    # Corrupt cache file in CachedHttp is bypassed cleanly without crashing
    cache_dir = tmp_path / "dossier_cache"
    ch = CachedHttp(cache_dir=cache_dir, fetch=lambda url, params, headers: (200, {"fresh": True}))
    ch._path("https://example.test", {}).write_text("{corrupt", encoding="utf-8")
    assert ch.get("https://example.test", {}) == {"fresh": True}

    # web_research.Http uses distinct requests.Session objects per worker thread
    h = Http(cache_dir=tmp_path / "wr_cache")
    sessions: list[object] = []
    lock = threading.Lock()
    barrier = threading.Barrier(3)

    def _grab():
        s = h.s
        with lock:
            sessions.append(s)
        barrier.wait(timeout=5)

    threads = [threading.Thread(target=_grab) for _ in range(3)]
    try:
        for th in threads:
            th.start()
        for th in threads:
            th.join(timeout=5)
        assert len(sessions) == 3
        assert len({id(s) for s in sessions}) == 3
    finally:
        for s in sessions:
            s.close()


def test_o21_kadro_karar_combo_and_negation():
    from quantfoot.data.kadro_kontrol import kadro_karar

    res_home_gk = {"tm_absences": {"home": {"gk1_out": True, "source": "tm"}, "away": {"gk1_out": False, "source": "tm"}}}
    res_away_gk = {"tm_absences": {"home": {"gk1_out": False, "source": "tm"}, "away": {"gk1_out": True, "source": "tm"}}}

    assert kadro_karar(res_home_gk, "MS 1 & 2.5 Üst")["karar"] == "veto"
    assert kadro_karar(res_away_gk, "MS 1 & 2.5 Üst")["karar"] == "uyari"

    assert kadro_karar(res_home_gk, "DEĞİL(MS 1)")["karar"] == "uyari"
    assert kadro_karar(res_away_gk, "DEĞİL(MS 1)")["karar"] == "veto"

    assert kadro_karar(res_home_gk, "DEĞİL(2.5 Üst)")["karar"] == "veto"
    assert kadro_karar(res_home_gk, "DEĞİL(2.5 Alt)")["karar"] == "uyari"


def test_o24_fotmob_missing_red_cards_stay_none():
    from quantfoot.data.fotmob import parse_details

    parsed = parse_details({})
    assert parsed["red"] == [None, None]


def test_o30_canli_tarama_survives_corrupt_json(tmp_path):
    ct = importlib.import_module("canli_tarama")
    (tmp_path / "on_bulten.json").write_text("{broken json", encoding="utf-8")
    (tmp_path / "durum.json").write_text("{broken json", encoding="utf-8")

    pre = ct.load_prematch(tmp_path, 1_700_000_000.0, fetch=lambda *_a, **_kw: None)
    assert pre == {}

    class _Args:
        fotmob_detay = 0
        min_ev = 0.05
        canli_rezerv = 100.0
        kupon_limit_oran = 0.2

    def _fake_fetch(url, params=None, timeout=12.0):
        if "live" in url:
            return {"sg": {"EA": [{"TYPE": 1, "C": 1001, "HN": "A", "AN": "B", "MA": [{"MTID": 53, "MS": 1, "OCA": [{"N": 1, "O": 1.8}, {"N": 2, "O": 3.5}, {"N": 3, "O": 4.2}]}]}]}}
        return {}

    fresh, stats = ct.scan_once(_Args(), tmp_path, fetch=_fake_fetch)
    assert fresh == []
    assert stats["nesine_live"] == 1


def test_o35_api_football_429_and_errors_not_cached(monkeypatch, tmp_path):
    from quantfoot.data.api_football import fetch_api_football_references
    from quantfoot.data.free_absences import fetch_af_fixtures

    calls: list[str] = []

    class _Resp:
        def __init__(self, status_code: int, payload: dict):
            self.status_code = status_code
            self._payload = payload

        def json(self):
            return self._payload

        def raise_for_status(self):
            if self.status_code >= 400:
                raise RuntimeError(f"HTTP {self.status_code}")

    class _Budget:
        def spend(self, n=1, what=""):
            return True

    def _fake_get_429(url, params=None, headers=None, timeout=20):
        calls.append(f"{url}:{params}")
        return _Resp(429, {"errors": {"requests": "limit reached"}})

    monkeypatch.setattr("quantfoot.data.api_football.requests.get", _fake_get_429)
    cache_dir = tmp_path / "af_cache"
    refs = fetch_api_football_references(["2026-12-03", "2026-12-04"], api_key="k", budget=_Budget(), cache_dir=cache_dir)
    assert refs == []
    assert len(calls) == 1  # stops immediately on 429 without looping to second date
    assert not list(cache_dir.glob("odds_refs_*.json"))

    # free_absences.fetch_af_fixtures does not cache API-Football errors payload
    monkeypatch.setattr(
        "quantfoot.data.free_absences.requests.get",
        lambda *a, **kw: _Resp(200, {"errors": {"plan": "quota exceeded"}, "response": []}),
    )
    abs_cache = tmp_path / "abs_cache"
    rows = fetch_af_fixtures("2026-12-03", budget=_Budget(), key="k", cache_dir=abs_cache)
    assert rows == []
    assert not (abs_cache / "af_fixtures_2026-12-03.json").exists()


def test_o36_o38_o40_shared_devig_and_red_xg_constants():
    from quantfoot.markets import inplay, inplay_engine
    from quantfoot.markets.devig import devig
    from quantfoot.markets.goal_tail_fit import devig2

    p_central = devig([1.90, 1.90], method="power").probabilities
    assert devig2((1.90, 1.90)) == pytest.approx(float(p_central[0]), abs=1e-12)
    assert inplay.devig_power([1.90, 1.90]) == pytest.approx([float(p_central[0]), float(p_central[1])], abs=1e-12)

    assert inplay_engine.RED_OWN_ATTACK_MULT == inplay.RED_SELF
    assert inplay_engine.RED_OPP_ATTACK_MULT == inplay.RED_OPP


def test_v30_comma_closed_corner_and_empty_league_35_under():
    ai_cikti_dogrula = importlib.import_module("ai_cikti_dogrula")
    from quantfoot.coupons.coupon_rules import leg_decision
    from quantfoot.coupons.pazar_politikasi import policy_reason

    # 1) Closed corner market rejects both dot and comma forms in every gate
    for name in ("Korner 9.5 Üst", "Korner 9,5 Üst"):
        assert policy_reason(name, 0.85, "İngiltere Premier Lig", banko=True)
        assert policy_reason(name, 0.85, "İngiltere Premier Lig", banko=False)
        assert not leg_decision({"code": 1, "match": "A - B", "name": name, "odds": 1.35, "p": 0.85,
                                 "league": "İngiltere Premier Lig"}).ok
        assert ai_cikti_dogrula.leg_rule_issues(name, 1.35, 0.85, league="İngiltere Premier Lig")

    # 2) Empty/None/unknown league must reject 3.5 Alt in banko; measured league accepts
    for name in ("3.5 Alt", "3,5 Alt"):
        for bad_league in (None, "", "Bilinmeyen Lig"):
            assert policy_reason(name, 0.85, bad_league, banko=True)
            assert not leg_decision({"code": 2, "match": "C - D", "name": name, "odds": 1.35, "p": 0.85,
                                     "league": bad_league}).ok
            assert ai_cikti_dogrula.leg_rule_issues(name, 1.35, 0.85, league=bad_league)
        assert policy_reason(name, 0.85, "İngiltere Premier Lig", banko=True) is None
