"""Fiyatsız maç skor tablosu düzeltmesi: 1X2 korunur, hedefler tutar, fiyatlı maça dokunulmaz."""

from __future__ import annotations

import json

import numpy as np
import pytest

from quantfoot import predictor as P
from quantfoot.models import fiyatsiz_tablo as ft
from quantfoot.models import yari_motoru as ym
from quantfoot.models.xg_dixon_coles import score_matrix


def _grid(lh: float = 1.5, la: float = 1.1) -> np.ndarray:
    return ym.fit_to_engine_grid(score_matrix(lh, la, rho=0.0))


def _params(sf: bool = True) -> ft.FiyatsizParams:
    f = np.ones(ym.N_CELL_GROUPS)
    f[0] = 0.9  # 0-0 hücresi
    return ft.FiyatsizParams((0.10, 0.85), (0.05, 0.9), f if sf else None)


def _side(g: np.ndarray) -> np.ndarray:
    h, a = np.indices(g.shape)
    return np.array([g[h > a].sum(), g[h == a].sum(), g[h < a].sum()])


def test_correction_keeps_1x2_and_hits_recalibrated_targets():
    g = _grid()
    prm = _params(sf=False)
    out = np.asarray(ft.correct(g, prm))
    assert out.shape == (ym.N, ym.N)
    assert out.sum() == pytest.approx(1.0, abs=1e-12)
    assert np.allclose(_side(out), _side(g), atol=1e-9)
    h, a = np.indices(g.shape)
    logit = lambda p: np.log(p / (1 - p))  # noqa: E731
    o_old, k_old = g[h + a >= 3].sum(), g[(h > 0) & (a > 0)].sum()
    o_new = 1 / (1 + np.exp(-(0.10 + 0.85 * logit(o_old))))
    k_new = 1 / (1 + np.exp(-(0.05 + 0.9 * logit(k_old))))
    assert out[h + a >= 3].sum() == pytest.approx(o_new, abs=1e-6)
    assert out[(h > 0) & (a > 0)].sum() == pytest.approx(k_new, abs=1e-6)


def test_score_factors_move_cells_but_keep_1x2_ou_btts():
    g = _grid()
    base = np.asarray(ft.correct(g, _params(sf=False)))
    out = np.asarray(ft.correct(g, _params(sf=True)))
    h, a = np.indices(g.shape)
    assert np.allclose(_side(out), _side(base), atol=1e-8)
    assert out[h + a >= 3].sum() == pytest.approx(base[h + a >= 3].sum(), abs=1e-6)
    assert out[(h > 0) & (a > 0)].sum() == pytest.approx(base[(h > 0) & (a > 0)].sum(), abs=1e-6)
    assert out[0, 0] != pytest.approx(base[0, 0], abs=1e-6)


def test_identity_params_change_nothing():
    g = _grid()
    out = np.asarray(ft.correct(g, ft.FiyatsizParams((0.0, 1.0), (0.0, 1.0), None)))
    assert np.allclose(out, g, atol=1e-9)


def test_fit_recovers_overconfident_slope():
    rng = np.random.default_rng(3)
    lams = rng.uniform(0.6, 2.2, size=(4000, 2))
    grids = np.stack([_grid(*x) for x in lams])
    # Gerçek goller ortalamaya daha yakın: model eğimi fazla güvenli olmalı (b < 1).
    true = 0.5 * lams + 0.5 * lams.mean(axis=0)
    hg, ag = rng.poisson(true[:, 0]), rng.poisson(true[:, 1])
    prm = ft.fit(grids, hg, ag)
    assert prm.ust25[1] < 1.0
    assert prm.skor_carpani is not None and prm.skor_carpani.shape == (ym.N_CELL_GROUPS,)


def test_json_round_trip_and_missing_file(tmp_path):
    prm = _params()
    p = tmp_path / "f.json"
    p.write_text(json.dumps(prm.to_json()), encoding="utf-8")
    back = ft.load_params(p)
    assert back is not None and np.allclose(back.skor_carpani, prm.skor_carpani)
    assert ft.load_params(tmp_path / "yok.json") is None


def test_disabled_flag_returns_none(monkeypatch):
    monkeypatch.setattr(ft, "ETKIN", False)
    assert ft.correct(_grid(), _params()) is None


class _Takimlar:
    rho, attack = -0.05, {"A": 0.0, "B": 0.0}

    def expected_goals(self, home, away, **_):
        return 1.6, 1.0


def _predict(**kw):
    return P.predict_match(P.MatchForecastInput(home="A", away="B", **kw), dc_model=_Takimlar())


def test_predictor_applies_only_without_price(monkeypatch):
    monkeypatch.setattr(ft, "load_params", lambda path=None: _params())
    unpriced = _predict()
    assert unpriced["unpriced_grid_correction"] is True
    priced = _predict(sharp_1x2_odds=(2.0, 3.5, 4.0), sharp_ou25_odds=(1.9, 1.95))
    assert priced["unpriced_grid_correction"] is False


def test_manual_xg_is_not_pulled_to_the_average(monkeypatch):
    """Düzeltme takım modelinin hatasından öğrenildi; elle girilen xG'ye uygulanınca girilen gol sayısı değişiyordu."""
    monkeypatch.setattr(ft, "load_params", lambda path=None: _params())
    assert _predict(home_xg=2.6, away_xg=1.8)["unpriced_grid_correction"] is False


def test_predictor_unpriced_1x2_unchanged_by_correction(monkeypatch):
    monkeypatch.setattr(ft, "load_params", lambda path=None: None)
    plain = _predict()
    monkeypatch.setattr(ft, "load_params", lambda path=None: _params())
    corr = _predict()
    assert plain["unpriced_grid_correction"] is False
    for k in ("home", "draw", "away"):
        assert corr["calibrated_1x2"][k] == pytest.approx(plain["calibrated_1x2"][k], abs=2e-4)
    assert corr["markets"]["over_under"]["2.5"]["over"] != pytest.approx(
        plain["markets"]["over_under"]["2.5"]["over"], abs=1e-4)
