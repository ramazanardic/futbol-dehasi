"""Kabul kapısı: terfi yalnız holdout CI kuralını geçen adaylara."""

from __future__ import annotations

import numpy as np
import pytest

from quantfoot.evaluation.kabul_kapisi import (
    decide,
    decide_from_summary,
    evaluate_gfi_etki_report,
    paired_diff_ci,
)


def test_better_candidate_promotes_when_ci_clears_zero():
    rng = np.random.default_rng(0)
    y = rng.binomial(1, 0.55, size=800)
    # Baz gürültülü, aday gerçeğe daha yakın.
    p_base = np.clip(0.55 + rng.normal(0, 0.25, size=800), 0.02, 0.98)
    p_cand = np.clip(0.55 + rng.normal(0, 0.05, size=800), 0.02, 0.98)
    d = decide(p_base, p_cand, y, fixtures=list(range(len(y))), n_boot=400, seed=1)
    assert d.promote is True
    assert d.logloss is not None and d.logloss.improved_ci
    assert d.n == 800


def test_worse_candidate_is_rejected():
    rng = np.random.default_rng(1)
    y = rng.binomial(1, 0.5, size=800)
    p_true = np.clip(0.5 + rng.normal(0, 0.05, size=800), 0.02, 0.98)
    p_noise = np.clip(0.5 + rng.normal(0, 0.35, size=800), 0.02, 0.98)
    d = decide(p_true, p_noise, y, fixtures=list(range(len(y))), n_boot=400, seed=2)
    assert d.promote is False
    assert "log-loss" in d.reason


def test_small_sample_rejected():
    y = np.array([1, 0, 1, 0, 1])
    d = decide(np.full(5, 0.6), np.full(5, 0.61), y)
    assert d.promote is False
    assert "yetersiz" in d.reason


def test_ci_crossing_zero_is_not_promotion():
    # Aynı tahmin: fark 0, aralık 0'ı içerir (veya tek noktada 0).
    y = np.ones(400)
    p = np.full(400, 0.7)
    d = decide(p, p, y, fixtures=list(range(len(y))), n_boot=200, seed=3)
    assert d.promote is False


def test_banko_slice_worsening_blocks_promotion():
    rng = np.random.default_rng(4)
    n = 600
    y = rng.binomial(1, 0.5, size=n)
    p_base = np.clip(rng.uniform(0.4, 0.85, size=n), 0.02, 0.98)
    p_cand = p_base.copy()
    # Genel olarak hafif daha iyi, banko diliminde bilinçli boz.
    mask = p_base >= 0.70
    p_cand[~mask] = np.clip(y[~mask] * 0.7 + 0.15, 0.02, 0.98)
    p_cand[mask] = np.clip(1.0 - y[mask], 0.02, 0.98)
    d = decide(p_base, p_cand, y, fixtures=list(range(len(y))), n_boot=300, seed=5, banko_min_n=30)
    if mask.sum() >= 30:
        # Ya genel kural ya da banko kuralı reddeder; banko bozulması yeter.
        assert d.promote is False


def test_rare_event_small_banko_slice_does_not_block_if_overall_passes():
    rng = np.random.default_rng(6)
    y = rng.binomial(1, 0.08, size=1000)
    p_base = np.clip(0.08 + rng.normal(0, 0.12, size=1000), 0.01, 0.6)
    p_cand = np.clip(0.08 + rng.normal(0, 0.02, size=1000), 0.01, 0.6)
    d = decide(p_base, p_cand, y, fixtures=list(range(len(y))), n_boot=400, seed=7)
    # P neredeyse asla 0.70 olmaz; dilim şart değil.
    assert d.banko is not None and d.banko["n"] < 100
    assert "dilim yetersiz" in (d.banko.get("not") or "")
    assert d.promote is True


def test_summary_without_ci_never_promotes():
    base = {"n": 1164, "logloss": 0.6236, "brier": 0.2162}
    better = {"n": 1164, "logloss": 0.6219, "brier": 0.2155}
    worse = {"n": 1164, "logloss": 0.6316, "brier": 0.2201}
    d_ok = decide_from_summary(base, better, source="ozet-iyi")
    d_bad = decide_from_summary(base, worse, source="ozet-kotu")
    assert d_ok.promote is False and "bekletildi" in d_ok.reason
    assert d_bad.promote is False and "kötüleşiyor" in d_bad.reason


def test_summary_banko_worsening_rejects():
    base = {"n": 1164, "logloss": 0.6236, "brier": 0.2162}
    cand = {"n": 1164, "logloss": 0.6219, "brier": 0.2155}
    d = decide_from_summary(
        base,
        cand,
        banko_base={"n": 337, "logloss": 0.5769, "brier": 0.1937},
        banko_cand={"n": 337, "logloss": 0.5794, "brier": 0.1949},
        source="p_lig_gol",
    )
    assert d.promote is False
    assert "banko" in d.reason


def test_gfi_etki_payload_rejects_all_mixes():
    payload = {
        "hepsi": {
            "p": {"n": 1164, "logloss": 0.6236, "brier": 0.2162},
            "p_lig": {"n": 1164, "logloss": 0.6316, "brier": 0.2201},
            "p_lig_gol": {"n": 1164, "logloss": 0.6219, "brier": 0.2155},
        },
        "P>=0.70": {
            "p": {"n": 337, "logloss": 0.5769, "brier": 0.1937},
            "p_lig": {"n": 337, "logloss": 0.5884, "brier": 0.1991},
            "p_lig_gol": {"n": 337, "logloss": 0.5794, "brier": 0.1949},
        },
    }
    dec = evaluate_gfi_etki_report(payload)
    assert dec and all(d.promote is False for d in dec)
    by = {d.source.split(":")[-1]: d for d in dec}
    assert "kötüleşiyor" in by["p_lig"].reason
    assert "banko" in by["p_lig_gol"].reason


def test_paired_diff_ci_zero_for_identical():
    y = np.array([1, 0, 1, 0, 1, 0] * 20)
    p = np.full(y.shape, 0.4)
    m = paired_diff_ci(p, p, y, kind="logloss", n_boot=100, seed=0)
    assert m.diff == pytest.approx(0.0, abs=1e-12)
    assert m.ci_low <= 0 <= m.ci_high or (m.ci_low == m.ci_high == 0)


def test_compact_legacy_summary_never_authorizes_promotion(tmp_path):
    import importlib.util
    import json
    from pathlib import Path

    sp = importlib.util.spec_from_file_location(
        "research_gate_cli", Path(__file__).resolve().parents[1] / "scripts" / "kabul_kapisi.py"
    )
    cli = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(cli)
    report = tmp_path / "summary.json"
    report.write_text(json.dumps({"gate": [{"promote": True, "n": 300, "reason": "summary only",
                                           "extra": {"inference_unit": "fixture", "n_fixtures": 300}}]}),
                      encoding="utf-8")
    [decision] = cli.run_from_walkforward(report)
    assert decision.promote is False and decision.extra["prior_research_claim"] is True
    assert "terfi yok" in decision.reason
