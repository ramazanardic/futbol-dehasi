"""Oran kayması modeli: girdiler, sızıntısız eğitim, kaydet/yükle, sinyal."""

from __future__ import annotations

import numpy as np
import pandas as pd

from quantfoot.markets import oran_kaymasi as ok


def _synthetic(n=3000, seed=1):
    rng = np.random.default_rng(seed)
    ph = rng.uniform(0.25, 0.6, n)
    pd_ = np.full(n, 0.27)
    pa = 1 - ph - pd_
    soft_tilt = rng.normal(0, 0.03, n)  # yumuşak büro sapması; kapanış bu yöne kayar
    close_h = np.clip(ph - soft_tilt, 0.05, 0.9)
    close_a = 1 - close_h - pd_
    m = 1.03
    df = pd.DataFrame({
        "MatchDate": pd.date_range("2019-08-01", periods=n, freq="6h"),
        "PSHome": 1 / (ph * m), "PSDraw": 1 / (pd_ * m), "PSAway": 1 / (pa * m),
        "PSCHome": 1 / (close_h * 1.02), "PSCDraw": 1 / (pd_ * 1.02), "PSCAway": 1 / (close_a * 1.02),
        "OddHome": 1 / ((ph + soft_tilt) * 1.06), "OddDraw": 1 / (pd_ * 1.06), "OddAway": 1 / ((pa - soft_tilt) * 1.06),
        "HomeElo": 1600 + rng.normal(0, 80, n), "AwayElo": 1600 + rng.normal(0, 80, n),
        "Form5Home": rng.integers(0, 15, n), "Form5Away": rng.integers(0, 15, n),
    })
    df["MaxHome"], df["MaxDraw"], df["MaxAway"] = df.OddHome * 1.04, df.OddDraw * 1.04, df.OddAway * 1.04
    return df


def test_features_have_no_future_columns():
    X = ok.frame_features(_synthetic(50), "MS")
    assert not any(c.startswith("PSC") for c in X.columns)
    assert len(X) == 50 and np.isfinite(X["lo_0"]).all()


def test_training_uses_only_past_and_learns_direction(tmp_path):
    df = _synthetic()
    split = str(df.MatchDate.iloc[2000].date())
    model = ok.train(df, "MS", split)
    te = df[df.MatchDate >= split]
    pred = model.predict(ok.frame_features(te, "MS"))
    y = ok.frame_target(te, "MS")
    assert np.corrcoef(pred[:, 0], y[:, 0])[0, 1] > 0.3
    sub = tmp_path / "oran_ğüşıöç"
    model.save(sub)
    ms0_path = sub / "ms_0.txt"
    ms0_path.write_bytes(ms0_path.read_text(encoding="utf-8").replace("\n", "\r\n").encode("utf-8"))
    loaded = ok.load("MS", sub)
    assert np.allclose(loaded.predict(ok.frame_features(te.head(5), "MS")), pred[:5])
    sig = loaded.signals(ok.frame_features(te.head(3), "MS"))
    assert set(sig[0]) == {"MS 1", "MS X", "MS 2"}
    assert {v["sinyal"] for s in sig for v in s.values()} <= {"erken al", "bekle", "nötr"}


def test_live_features_without_elo():
    X = ok.live_features([2.1, 3.4, 3.6], {"B365": [2.0, 3.3, 3.5], "BFE": [2.15, 3.5, 3.7]})
    assert X.shape[0] == 1 and np.isnan(X["elo"].iloc[0])
    # A few books' maximum is not the market maximum the model was trained on: left empty unless given.
    assert np.isnan(X["gap_best_0"].iloc[0])
    X = ok.live_features([2.1, 3.4, 3.6], {"B365": [2.0, 3.3, 3.5]}, best=[2.2, 3.6, 3.8])
    assert np.isfinite(X["gap_best_0"].iloc[0])
    expected = ok.build_features(np.array([[2.1, 3.4, 3.6]]), np.array([[2.0, 3.3, 3.5]]), np.array([[2.2, 3.6, 3.8]]))
    assert X["gap_best_0"].iloc[0] == expected["gap_best_0"].iloc[0]


def test_trained_model_predicts_without_market_maximum():
    df = _synthetic()
    model = ok.train(df, "MS", str(df.MatchDate.iloc[2000].date()))
    X = ok.live_features([2.1, 3.4, 3.6], {"B365": [2.0, 3.3, 3.5]})
    assert np.isfinite(model.predict(X)).all()


def test_two_way_prices_do_not_compare_over_probability_to_home_elo():
    two_way = ok.build_features(np.array([[2., 2.]]), np.array([[1.9, 1.9]]), None, np.array([200.]))
    assert np.isnan(two_way.elo_gap.iloc[0]) and two_way.elo.iloc[0] == 200
    three_way = ok.build_features(np.array([[2., 3., 4.]]), np.array([[2., 3., 4.]]), None, np.array([200.]))
    assert np.isfinite(three_way.elo_gap.iloc[0])
