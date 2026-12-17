"""Eşli karne karşılaştırması: şans payı içindeki fark geçer, anlamlı kötüleşme düşürür."""

from __future__ import annotations

import json

import numpy as np
import pytest

import karne_kiyas as kk


def _save(path, P, Y, gun, names, groups):
    mac = np.array([f"{g}|{i}" for i, g in enumerate(gun)])
    np.savez_compressed(path, P=P, Y=Y.astype(np.int8), gun=gun, mac=mac, names=np.array(names),
                        gruplar=json.dumps(groups))


def _data(n=6000, seed=3):
    rng = np.random.default_rng(seed)
    p = rng.dirichlet([3, 2, 2.5], size=n)
    y = np.array([rng.choice(3, p=r) for r in p])
    Y = np.eye(3)[y]
    gun = np.array([f"2025-01-{1 + i % 28:02d}" for i in range(n)])
    return p, Y, gun


def test_true_probabilities_beat_a_flattened_copy(tmp_path):
    p, Y, gun = _data()
    names, groups = ["MS 1", "MS X", "MS 2"], {"MS": ["MS 1", "MS X", "MS 2"]}
    flat = 0.5 * p + 0.5 / 3
    _save(tmp_path / "a.npz", flat, Y, gun, names, groups)
    _save(tmp_path / "b.npz", p, Y, gun, names, groups)
    res = kk.compare(kk.load(tmp_path / "a.npz"), kk.load(tmp_path / "b.npz"))
    assert res["gecti"] and res["toplam"]["karar"] == "iyileşti"
    back = kk.compare(kk.load(tmp_path / "b.npz"), kk.load(tmp_path / "a.npz"))
    assert not back["gecti"] and "MS" in back["kotulesen"]
    assert kk.main([str(tmp_path / "a.npz"), str(tmp_path / "b.npz")]) == 0


def test_tiny_change_is_noise_and_identical_files_do_not_pass(tmp_path):
    p, Y, gun = _data()
    names, groups = ["MS 1", "MS X", "MS 2"], {"MS": ["MS 1", "MS X", "MS 2"]}
    q = np.clip(p + np.random.default_rng(1).normal(0, 1e-4, p.shape), 1e-6, None)
    q /= q.sum(1, keepdims=True)
    _save(tmp_path / "a.npz", p, Y, gun, names, groups)
    _save(tmp_path / "b.npz", q, Y, gun, names, groups)
    res = kk.compare(kk.load(tmp_path / "a.npz"), kk.load(tmp_path / "b.npz"))
    assert res["kotulesen"] == [] and res["toplam"]["karar"] == "aynı" and not res["gecti"]


def test_clustered_standard_error_counts_same_day_matches_together():
    d = np.r_[np.full(50, 1.0), np.full(50, -1.0)]
    m, se_one_day_each = kk.clustered_mean(d, np.arange(100).astype(str))
    _, se_two_days = kk.clustered_mean(d, np.r_[np.zeros(50), np.ones(50)].astype(str))
    assert m == pytest.approx(0.0)
    assert se_two_days > se_one_day_each


def test_mismatched_matches_are_refused(tmp_path):
    p, Y, gun = _data(200)
    names, groups = ["MS 1", "MS X", "MS 2"], {"MS": ["MS 1", "MS X", "MS 2"]}
    _save(tmp_path / "a.npz", p, Y, gun, names, groups)
    _save(tmp_path / "b.npz", p[1:], Y[1:], gun[1:], names, groups)
    with pytest.raises(SystemExit):
        kk.compare(kk.load(tmp_path / "a.npz"), kk.load(tmp_path / "b.npz"))


def test_float_residue_on_a_reweighted_market_is_not_a_worsening(tmp_path):
    """Yeniden tartılan pazarda 1e-12 düzeyi tartım artığı SH≈0 ile 'kötüleşti' sayılmamalı."""
    p, Y, gun = _data()
    names, groups = ["MS 1", "MS X", "MS 2"], {"MS": ["MS 1", "MS X", "MS 2"]}
    q = p * (1 + 1e-12)
    _save(tmp_path / "a.npz", p, Y, gun, names, groups)
    _save(tmp_path / "b.npz", q, Y, gun, names, groups)
    res = kk.compare(kk.load(tmp_path / "a.npz"), kk.load(tmp_path / "b.npz"))
    assert res["kotulesen"] == [] and res["pazarlar"] == {}


def test_grubu_olmayan_tek_pazar_toplama_girer(tmp_path):
    rng = np.random.default_rng(5)
    n = 8000
    p = rng.uniform(0.3, 0.7, n)
    y = (rng.uniform(size=n) < p).astype(float)
    gun = np.array([f"2025-02-{1 + i % 28:02d}" for i in range(n)])
    names, groups = ["KG Var"], {}
    _save(tmp_path / "a.npz", np.full((n, 1), 0.5), y[:, None], gun, names, groups)
    _save(tmp_path / "b.npz", p[:, None], y[:, None], gun, names, groups)
    res = kk.compare(kk.load(tmp_path / "a.npz"), kk.load(tmp_path / "b.npz"))
    assert res["toplam"]["karar"] == "iyileşti" and res["gecti"]
