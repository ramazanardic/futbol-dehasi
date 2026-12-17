"""Regression tests for v29 final audit repairs (O02-O47)."""

from __future__ import annotations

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


def test_o21_kadro_karar_combo_and_negation_are_notes():
    from quantfoot.data.kadro_kontrol import kadro_karar

    res_home_gk = {"tm_absences": {"home": {"gk1_out": True, "source": "tm"}, "away": {"gk1_out": False, "source": "tm"}}}
    res_away_gk = {"tm_absences": {"home": {"gk1_out": False, "source": "tm"}, "away": {"gk1_out": True, "source": "tm"}}}

    assert kadro_karar(res_home_gk, "MS 1 & 2.5 Üst")["karar"] == "uyari"
    assert kadro_karar(res_away_gk, "MS 1 & 2.5 Üst")["karar"] == "uyari"

    assert kadro_karar(res_home_gk, "DEĞİL(MS 1)")["karar"] == "uyari"
    assert kadro_karar(res_away_gk, "DEĞİL(MS 1)")["karar"] == "uyari"

    assert kadro_karar(res_home_gk, "DEĞİL(2.5 Üst)")["karar"] == "uyari"
    assert kadro_karar(res_home_gk, "DEĞİL(2.5 Alt)")["karar"] == "uyari"


def test_o02_o03_metrics_normalization_and_student_t():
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
