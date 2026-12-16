"""Piyasa bilgili korner/kart modeli: geçmişe bakış, olasılık tutarlılığı, kaydet/yükle."""

from __future__ import annotations

import numpy as np
import pandas as pd

from quantfoot.markets import korner_kart_piyasa as kk


def _synthetic(n=2400, seed=3):
    rng = np.random.default_rng(seed)
    teams = [f"T{i}" for i in range(20)]
    ph = rng.uniform(0.2, 0.7, n)
    pdr = np.full(n, 0.25)
    pa = 1 - ph - pdr
    sup = np.log(ph / pa)
    hc = rng.poisson(np.exp(1.6 + 0.25 * sup))
    ac = rng.poisson(np.exp(1.5 - 0.25 * sup))
    df = pd.DataFrame({
        "Division": "E0", "MatchDate": pd.date_range("2019-08-01", periods=n, freq="12h"), "MatchTime": "15:00",
        "HomeTeam": rng.choice(teams, n), "AwayTeam": rng.choice(teams, n), "FTHome": 1, "FTAway": 1,
        "PSHome": 1 / (ph * 1.03), "PSDraw": 1 / (pdr * 1.03), "PSAway": 1 / (pa * 1.03),
        "OddHome": 1 / (ph * 1.06), "OddDraw": 1 / (pdr * 1.06), "OddAway": 1 / (pa * 1.06),
        "PSOver25": 1.9, "PSUnder25": 1.9, "Over25": 1.85, "Under25": 1.95,
        "HomeCorners": hc, "AwayCorners": ac, "HomeYellow": rng.poisson(1.8, n), "AwayYellow": rng.poisson(2.0, n),
        "HomeRed": 0, "AwayRed": 0,
    })
    return df


def test_history_features_use_only_previous_matches():
    d = kk.prepare(_synthetic(200))
    assert np.isnan(d.h_cf_e.iloc[0]) and np.isnan(d.a_cf_e.iloc[0])  # ilk maçta geçmiş yok
    t = d.HomeTeam.iloc[0]
    later = d[d.HomeTeam == t].iloc[1]
    prev = d[(d.MatchDate < later.MatchDate) & ((d.HomeTeam == t) | (d.AwayTeam == t))]
    own = np.where(prev.HomeTeam == t, prev.hc, prev.ac).astype(float)
    expected = pd.Series(own).ewm(alpha=kk.TEAM_ALPHA).mean().iloc[-1]
    assert abs(later.h_cf_e - expected) < 1e-9


def test_model_learns_supremacy_and_probs_are_consistent(tmp_path):
    d = kk.prepare(_synthetic())
    split = str(d.MatchDate.iloc[1800].date())
    model = kk.train(d, split, str(d.MatchDate.iloc[1400].date()))
    te = d[d.MatchDate >= split]
    probs = model.line_probs(te)
    assert ((probs.filter(like="Üst") >= 0) & (probs.filter(like="Üst") <= 1)).all().all()
    assert (probs["Korner 8.5 Üst"] >= probs["Korner 9.5 Üst"]).all()
    assert (probs["Korner 1"] + probs["Korner 2"] <= 1 + 1e-9).all()
    fav = te.sup > 0.5
    assert probs.loc[fav, "Korner 1"].mean() > probs.loc[te.sup < -0.5, "Korner 1"].mean()
    sub = tmp_path / "şampiyon_ğüşıöç"
    model.save(sub)
    hc_path = sub / "hc.txt"
    hc_path.write_bytes(hc_path.read_text(encoding="utf-8").replace("\n", "\r\n").encode("utf-8"))
    loaded = kk.load(sub)
    assert np.allclose(loaded.line_probs(te.head(5))["Korner 9.5 Üst"], probs.head(5)["Korner 9.5 Üst"])


def test_live_row_unknown_team_is_missing_not_zero():
    d = kk.prepare(_synthetic(300))
    state = kk.team_state(d)
    row = kk.live_row(state, "T1", "Yok FC", "E0", [2.0, 3.4, 3.8], [1.9, 1.9])
    assert np.isfinite(row.h_cf_e.iloc[0]) and np.isnan(row.a_cf_e.iloc[0]) and row.a_n.iloc[0] == 0


def test_shot_foul_and_venue_features_match_team_state():
    raw = _synthetic(400, seed=11)
    rng = np.random.default_rng(12)
    raw["HomeShots"] = rng.integers(5, 22, len(raw)).astype(float)
    raw["AwayShots"] = rng.integers(4, 18, len(raw)).astype(float)
    raw["HomeTarget"] = rng.integers(1, 9, len(raw)).astype(float)
    raw["AwayTarget"] = rng.integers(1, 8, len(raw)).astype(float)
    raw["HomeFouls"] = rng.integers(7, 17, len(raw)).astype(float)
    raw["AwayFouls"] = rng.integers(7, 17, len(raw)).astype(float)
    raw.loc[raw.index[:5], ["HomeShots", "HomeFouls"]] = np.nan
    d = kk.prepare(raw)
    assert np.isnan(d["h_sf_e"].iloc[0])
    # Sentetik son satırdan bir sonraki hayali maç için team_state == prepare'in aynı mantığıyla örtüşür
    last = raw.iloc[-1:]
    d_sub = kk.prepare(raw.iloc[:-1])
    state_before_last = kk.team_state(d_sub)
    row = kk.live_row(state_before_last, last.HomeTeam.iloc[0], last.AwayTeam.iloc[0], "E0", [2.0, 3.5, 3.7], [1.9, 1.9])
    expected_last = d.iloc[-1]
    for col in ("h_cf_e", "a_cf_e", "h_sf_e", "a_sf_e", "h_fl_e", "a_fl_e", "h_venue_cf", "a_venue_cf", "lg_fl"):
        if np.isfinite(expected_last[col]):
            assert np.isclose(row[col].iloc[0], expected_last[col], atol=1e-9), col


def test_league_history_gate_matches_training_features_on_boundary():
    d = pd.DataFrame({"Division": ["E0"] * 51, "HomeTeam": ["A"] * 51, "AwayTeam": ["B"] * 51,
                      "HomeCorners": [5] * 51, "AwayCorners": [4] * 51,
                      "HomeYellow": [2] * 51, "AwayYellow": [1] * 51, "HomeRed": [0] * 51, "AwayRed": [0] * 51})
    d = d.assign(hc=d.HomeCorners, ac=d.AwayCorners, hk=d.HomeYellow, ak=d.AwayYellow)
    train = kk.history_features(d)
    for seen in (49, 50):
        live = kk.team_state(d.iloc[:seen])["leagues"]["E0"]
        for feature in ("lg_c", "lg_y"):
            np.testing.assert_allclose(live[feature], train[feature].iat[seen])
