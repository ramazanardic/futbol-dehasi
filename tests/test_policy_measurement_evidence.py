"""The market-threshold decision must be separate from holdout evaluation."""

import numpy as np
import pytest

import pazar_politikasi_olcum as policy


def sample(p, hits, n=200):
    return np.full(n, p), np.r_[np.ones(hits), np.zeros(n - hits)]


def test_threshold_cannot_rise_to_unobserved_band_after_failure():
    p, y = sample(0.72, 120)
    threshold, _, state = policy.pick_threshold(p, y, p, y, (0.70, 0.75))
    assert threshold is None
    assert state == "kotu"


def test_holdout_cannot_select_a_different_threshold():
    lo_p, lo_good = sample(0.72, 144)
    _, lo_bad = sample(0.72, 100)
    hi_p, hi_good = sample(0.80, 160)
    p = np.r_[lo_p, hi_p]
    train, holdout = np.r_[lo_good, hi_good], np.r_[lo_bad, hi_good]
    threshold, why, state = policy.pick_threshold(p, train, p, holdout, (0.70, 0.75))
    assert threshold is None
    assert state == "kotu"
    assert "0.70" in " ".join(why)


def test_missing_holdout_is_unverified_not_a_released_threshold():
    p, y = sample(0.74, 148)
    threshold, _, state = policy.pick_threshold(p, y, p[:0], y[:0], (0.70, 0.75))
    assert threshold is None
    assert state == "az_ornek"


def test_band_excludes_invalid_numeric_rows_and_missing_outcomes():
    p = np.array([.8, np.inf, 1.2, .9, np.nan])
    y = np.array([1., 1., 1., -1., 0.])
    assert policy.band_stats(p, y, .7)["n"] == 1


def test_cache_without_both_periods_does_not_overwrite_policy(tmp_path, monkeypatch):
    cache = tmp_path / "cache.npz"
    destination = tmp_path / "policy.json"
    destination.write_text('{"original": true}')
    zeros = np.zeros((1, 1))
    np.savez(cache, date=["2025-01-01"], sel=["MS 1"], P=zeros, Y=zeros, goals=np.zeros((1, 4)), div=["E0"])
    monkeypatch.setattr(policy, "CACHE", cache)
    monkeypatch.setattr(policy, "OUT_JSON", destination)
    with pytest.raises(ValueError, match="iki dönem"):
        policy.main()
    assert destination.read_text(encoding="utf-8") == '{"original": true}'


def test_insufficient_market_cannot_overwrite_previous_policy(tmp_path, monkeypatch):
    import json

    cache = tmp_path / "cache.npz"
    destination = tmp_path / "policy.json"
    previous = {"banko_min_p": None, "hedef_min_p": .85, "kapali_ligler": ["E0"]}
    destination.write_text(json.dumps({"secimler": {"MS 1": previous, "absent": previous}}))
    n = 200
    np.savez(cache, date=["2024-12-01"] * n + ["2025-08-01"] * n, sel=["MS 1"],
             P=np.full((2 * n, 1), .8), Y=np.full((2 * n, 1), -1),
             goals=np.zeros((2 * n, 4)), div=["E0"] * (2 * n))
    for attr, path in {"CACHE": cache, "OUT_JSON": destination,
                       "OUT_RAW": tmp_path / "raw.json", "OUT_MD": tmp_path / "summary.md"}.items():
        monkeypatch.setattr(policy, attr, path)
    policy.main()
    entries = json.loads(destination.read_text(encoding="utf-8"))["secimler"]
    assert entries["MS 1"] == entries["absent"] == previous
    row = json.loads((tmp_path / "raw.json").read_text(encoding="utf-8"))["satirlar"][0]
    assert (row["n"], row["isabet"], row["ort_p"], row["durum"]) == (0, None, None, ["az_ornek", "az_ornek"])
