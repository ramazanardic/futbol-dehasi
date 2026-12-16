"""Zaman kapısı: eğitim ve tahmin girdilerinde geleceğe bakma sızıntısı otomatik durdurulur."""

from __future__ import annotations

import datetime as dt

import numpy as np
import pandas as pd
import pytest

from quantfoot.evaluation.zaman_kapisi import (
    ZamanSizintisi,
    egitim_kesimi_dogrula,
    tahmin_ani_dogrula,
    zaman_damgasi,
)


def test_egitim_kesimi_gecerli_ve_bos():
    assert egitim_kesimi_dogrula([dt.date(2024, 1, 1), dt.date(2024, 1, 2)], dt.date(2024, 1, 3)) == 2
    assert egitim_kesimi_dogrula([], "2024-01-01") == 0


def test_egitim_kesimi_ayni_gun_ve_sonrasi_sizinti():
    with pytest.raises(ZamanSizintisi, match="1 satır"):
        egitim_kesimi_dogrula([dt.date(2024, 1, 1), dt.date(2024, 1, 3)], dt.date(2024, 1, 3))
    with pytest.raises(ZamanSizintisi):
        egitim_kesimi_dogrula(pd.Series(pd.to_datetime(["2024-05-01", "2024-06-01"])), "2024-05-15")


def test_egitim_kesimi_tarihsiz_satir_sizinti_sayilir():
    with pytest.raises(ZamanSizintisi, match="tarihi yok"):
        egitim_kesimi_dogrula([pd.NaT, dt.date(2024, 1, 1)], dt.date(2024, 2, 1))


def test_saat_dilimi_karsilastirmasi_utc_uzerinden():
    # 23:30 TSİ = 20:30 UTC: 21:00 UTC kesiminden öncedir.
    tsi = dt.timezone(dt.timedelta(hours=3))
    assert egitim_kesimi_dogrula([dt.datetime(2024, 1, 1, 23, 30, tzinfo=tsi)], "2024-01-01T21:00:00Z") == 1
    with pytest.raises(ZamanSizintisi):
        egitim_kesimi_dogrula([dt.datetime(2024, 1, 2, 0, 30, tzinfo=tsi)], "2024-01-01T21:00:00Z")
    assert zaman_damgasi("2024-01-01 12:00").tzinfo is not None


def test_tahmin_ani_t60():
    ko = "2026-12-16T19:00:00Z"
    assert tahmin_ani_dogrula("2026-12-16T17:30:00Z", ko, pay_dk=60) == 90
    with pytest.raises(ZamanSizintisi):
        tahmin_ani_dogrula("2026-12-16T18:30:00Z", ko, pay_dk=60)
    with pytest.raises(ZamanSizintisi):
        tahmin_ani_dogrula(ko, ko)  # başlama anında alınan girdi maç öncesi değildir
    with pytest.raises(ValueError):
        tahmin_ani_dogrula(ko, ko, pay_dk=-1)


def test_xg_vekili_kesim_sonrasi_satiri_kullanmaz():
    from quantfoot.data.xg_proxy import BoxScoreXGModel

    rng = np.random.default_rng(0)
    n = 120
    df = pd.DataFrame({"MatchDate": pd.date_range("2023-01-01", periods=n, freq="D")})
    for col in BoxScoreXGModel._REQ_COLS:
        df[col] = rng.integers(1, 15, n)
    df["FTHome"] = rng.integers(0, 4, n)
    df["FTAway"] = rng.integers(0, 4, n)
    model = BoxScoreXGModel().fit(df, max_date="2023-03-15")
    assert model.is_fitted


def test_walk_forward_egitimi_kapidan_gecer(monkeypatch):
    """Walk-forward her yeniden eğitimde kapıyı çağırır ve kesimi tahmin gününe bağlar."""
    import quantfoot.evaluation.walk_forward as wf

    calls: list[tuple[dt.date, dt.date]] = []
    real = wf.egitim_kesimi_dogrula

    def spy(tarihler, kesim, *, etiket):
        tarihler = list(tarihler)
        calls.append((max(tarihler), kesim))
        return real(tarihler, kesim, etiket=etiket)

    monkeypatch.setattr(wf, "egitim_kesimi_dogrula", spy)
    from quantfoot.models.xg_dixon_coles import MatchObservation

    teams = ["A", "B", "C", "D"]
    rng = np.random.default_rng(1)
    matches = []
    day = dt.date(2024, 1, 1)
    for i in range(70):
        h, a = rng.choice(teams, 2, replace=False)
        matches.append(MatchObservation(str(h), str(a), float(rng.integers(0, 4)), float(rng.integers(0, 3)),
                                        day + dt.timedelta(days=i // 2)))
    wf._collect_oos_predictions(matches, min_train=40, refit_every=10, bp_iterations=5)
    assert calls and all(last < cut for last, cut in calls)


def test_ad_anahtari_aksanli_ve_aksansiz_ayni():
    from quantfoot.data.ad_anahtari import bosluklu_anahtar, sikisik_anahtar
    from quantfoot.evaluation.settlement import _norm_team

    assert sikisik_anahtar("Kasımpaşa") == sikisik_anahtar("Kasimpasa") == "kasimpasa"
    assert _norm_team("Beşiktaş") == _norm_team("Besiktas")
    assert bosluklu_anahtar("Atlético-Madrid") == "atletico madrid"
    assert bosluklu_anahtar("Bodø/Glimt") == "bodo glimt"
    assert sikisik_anahtar(None) == ""
