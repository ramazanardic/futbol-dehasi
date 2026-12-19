"""Denetim Y20 ve O22: yedeğe düşme ve atlanan aylar artık sessiz değil."""

from __future__ import annotations

import warnings

import numpy as np
import pandas as pd
import pytest

from quantfoot.evaluation import backtest
from quantfoot.models import dc_walk_forward as dcw


def _lig(n_ay: int, ilk_ay: str = "2020-01-01", takimlar: int = 8) -> pd.DataFrame:
    rng = np.random.default_rng(7)
    adlar = [f"T{i}" for i in range(takimlar)]
    satirlar = []
    for ay in pd.date_range(ilk_ay, periods=n_ay, freq="MS"):
        for g in range(4):
            gun = ay + pd.Timedelta(days=7 * g)
            sira = rng.permutation(adlar)
            for h, a in zip(sira[::2], sira[1::2], strict=True):
                satirlar.append(("L1", gun, h, a, int(rng.poisson(1.5)), int(rng.poisson(1.1))))
    return pd.DataFrame(satirlar, columns=["Division", "MatchDate", "HomeTeam", "AwayTeam", "FTHome", "FTAway"])


def test_xg_proxy_fallback_warns_and_is_labelled():
    df = pd.DataFrame(
        {
            "MatchDate": pd.to_datetime(["2019-12-01", "2019-12-08"]),
            "HomeTarget": [5.0, np.nan],
            "AwayTarget": [2.0, 3.0],
            "FTHome": [1, 0],
            "FTAway": [0, 2],
            **{k: [10, 9] for k in ("HomeShots", "AwayShots", "HomeCorners", "AwayCorners", "HomeRed", "AwayRed")},
        }
    )
    # Başlangıçtan önce yalnız iki maç var: model kurulamaz, yedeğe düşülür.
    with pytest.warns(RuntimeWarning, match="yedeği"):
        h, a, kaynak = backtest._fit_causal_xg_proxies(df, df, pd.Timestamp("2020-01-01"))
    assert kaynak == backtest.XG_PROXY_FALLBACK
    np.testing.assert_allclose(h, [1.5, 4.2 * 0.30])
    np.testing.assert_allclose(a, [0.6, 0.9])


def test_xg_proxy_model_path_is_labelled(monkeypatch):
    class _Model:
        def __init__(self, alpha):
            pass

        def fit(self, raw, max_date):
            return self

        def transform(self, df):
            return np.ones(len(df)), np.zeros(len(df))

    monkeypatch.setattr(backtest, "BoxScoreXGModel", _Model)
    df = pd.DataFrame({"HomeTarget": [1.0], "AwayTarget": [1.0]})
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        _, _, kaynak = backtest._fit_causal_xg_proxies(df, df, pd.Timestamp("2020-01-01"))
    assert kaynak == backtest.XG_PROXY_MODEL


def test_dc_lig_oof_counts_months_without_enough_training():
    lig = _lig(6)
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        out = dcw.dc_lig_oof(lig, "2020-02-01", min_egitim=10_000)
    assert out.isna().all().all()
    assert out.attrs["atlanan"]["az_egitim_ayi"] == 5
    assert set(out.attrs["atlanan"]) == set(dcw.ATLAMA_NEDENLERI)


def test_dc_lig_oof_warns_and_counts_failed_fits(monkeypatch):
    from quantfoot.models import xg_dixon_coles

    class _Bozuk:
        def fit(self, obs, as_of):
            raise np.linalg.LinAlgError("tekil matris")

    monkeypatch.setattr(xg_dixon_coles, "HybridXGDixonColes", _Bozuk)
    lig = _lig(4)
    with pytest.warns(RuntimeWarning, match=r"L1 2020-0[34]-01 ayı için model kurulamadı"):
        out = dcw.dc_lig_oof(lig, "2020-03-01", min_egitim=10)
    assert out.attrs["atlanan"]["kurulamayan_ay"] == 2
    assert out.isna().all().all()


def test_dc_lig_oof_counts_new_teams():
    lig = _lig(4)
    son = lig["MatchDate"].max()
    yeni = pd.DataFrame([("L1", son, "Yeni", "T0", 1, 1)], columns=lig.columns)
    lig = pd.concat([lig, yeni], ignore_index=True)
    out = dcw.dc_lig_oof(lig, "2020-04-01", min_egitim=10)
    assert out.attrs["atlanan"]["yeni_takim_maci"] == 1
    assert out.loc[lig.index[-1]].isna().all()
    assert out.drop(index=lig.index[-1]).loc[lig["MatchDate"] >= "2020-04-01"].notna().all().all()


def test_dc_oof_sums_skips_over_leagues(monkeypatch):
    def _sahte(lig_df, bas, pencere_gun):
        out = pd.DataFrame(np.nan, index=lig_df.index, columns=list(dcw.SUTUNLAR))
        out.attrs["atlanan"] = {**dict.fromkeys(dcw.ATLAMA_NEDENLERI, 0), "kurulamayan_ay": 1, "az_egitim_ayi": 2}
        return out

    class _Havuz:
        def __init__(self, max_workers):
            pass

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

        def map(self, f, isler):
            return [_sahte(*i) for i in isler]

    monkeypatch.setattr(dcw, "ProcessPoolExecutor", _Havuz)
    a, b = _lig(2), _lig(2)
    b["Division"] = "L2"
    maclar = pd.concat([a, b], ignore_index=True)
    with pytest.warns(RuntimeWarning, match="2 lig-ayında"):
        out = dcw.dc_oof(maclar, "2020-02-01", pencere_gun=60)
    assert out.attrs["atlanan"]["kurulamayan_ay"] == 2
    assert out.attrs["atlanan"]["az_egitim_ayi"] == 4
    assert out.index.equals(maclar.index)
