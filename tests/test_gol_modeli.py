import datetime as dt
import math

import numpy as np
import pandas as pd
import pytest

import ilk_motor_gol
from quantfoot.data import engine_archive as ea
from quantfoot.models import gol_modeli as gol

DAY = dt.date(2026, 12, 14)
TAKIM = ["A", "B", "C", "D"]


def lig(fiyatli=True):
    rng = np.random.default_rng(3)
    satir = []
    for g in range(40):
        ev, dep = rng.permutation(TAKIM)[:2]
        fiyat = (1.6, 1.1) if fiyatli else (math.nan, math.nan)
        satir.append((pd.Timestamp(DAY) - pd.Timedelta(days=80 - g), "X1", ev, dep, *map(int, rng.poisson(1.4, 2)), *fiyat))
    return pd.DataFrame(satir, columns=ea.FIELDS + ea.FIYAT)


def test_fiyattan_gol_yonu_ve_eksik_fiyat():
    nan = math.nan
    g = gol.fiyattan_gol([[1.5, 4.5, 7], [2.7, 3.3, 2.7], [2.7, 3.3, 2.7], [nan] * 3],
                         [[1.7, 2.2], [1.7, 2.2], [nan, nan], [1.7, 2.2]])
    assert g[0, 0] > 1.5 > g[0, 1]
    assert g[1, 0] == pytest.approx(g[1, 1], abs=0.01)
    assert np.isfinite(g[2]).all() and np.isnan(g[3]).all()


def test_ayni_gun_ve_sonrasi_girmez():
    g = lig()
    ek = g.tail(3).assign(MatchDate=pd.Timestamp(DAY), FTHome=9, FTAway=0, PiyasaEv=4.0)
    assert ea.estimate(g, "A", "B", DAY) == ea.estimate(pd.concat([g, ek]), "A", "B", DAY)


def test_egitim_ve_canli_ayni_girdiyi_uretir():
    g = lig()
    son = ilk_motor_gol.oynat(("X1", g))[-1]
    ev, dep, gun = g.HomeTeam.iloc[-1], g.AwayTeam.iloc[-1], g.MatchDate.iloc[-1].date()
    durum = gol.LigDurumu()
    for t, _, *r in g.iloc[:-1].itertuples(index=False, name=None):
        durum.ekle(t.date(), *r)
    a, b = durum.girdi(ev, dep, gun)[1]
    assert son[:4] == ("X1", g.MatchDate.iloc[-1], ev, dep)
    np.testing.assert_allclose(son[8:], [*a, *b])
    assert len(a) == len(b) == len(gol.GIRDILER)


def test_kayitli_model_girdileri_kodla_ayni():
    pytest.importorskip("lightgbm")
    assert gol._duzeltici().feature_name() == list(gol.GIRDILER)


def test_model_yoksa_dogrusal_taban(monkeypatch):
    durum = gol.LigDurumu()
    for t, _, *r in lig(fiyatli=False).itertuples(index=False, name=None):
        durum.ekle(t.date(), *r)
    girdi = durum.girdi("A", "B", DAY)
    monkeypatch.setattr(gol, "_duzeltici", lambda: None)
    beklenen = [ea.gol_beklentisi(k, x) for k, x in zip(ea._gol_katsayilari(), girdi[0], strict=True)]
    assert gol.beklenti(girdi) == pytest.approx(beklenen)


def test_fiyat_sutunu_olmayan_arsiv():
    g = lig(fiyatli=False)
    assert ea.estimate(g[ea.FIELDS], "A", "B", DAY) == ea.estimate(g, "A", "B", DAY) is not None


def test_gecmis_fiyatlar(tmp_path):
    assert ea._gecmis_fiyatlar(tmp_path).empty
    pd.DataFrame([("2026-12-01", "E0", "A", "B", 1.5, 4.5, 7, 1.7, 2.2), ("2026-12-02", "E0", "B", "A", *[None] * 5)],
                 columns=[*ea.FIELDS[:4], "OddHome", "OddDraw", "OddAway", "Over25", "Under25"]
                 ).to_csv(tmp_path / "matches.csv", index=False)
    f = ea._gecmis_fiyatlar(tmp_path)
    assert len(f) == 1 and f.PiyasaEv[0] > f.PiyasaDep[0]


def _tablo(ev=1.6, dep=1.2):
    from quantfoot.models.kapanis_motoru import DEFAULT_RHO, _grid

    return _grid(np.array([ev, 0.4]), np.array([dep, 2.9]), DEFAULT_RHO)


def test_kg_duzeltmesi_ms_ve_alt_ustu_degistirmez():
    from quantfoot.models.kapanis_motoru import market_probabilities

    m = _tablo()
    once, sonra = market_probabilities(m), market_probabilities(gol.kg_duzelt(m, (0.1, 0.9)))
    for k in ("MS 1", "MS X", "MS 2", "1.5 Üst", "2.5 Üst"):
        np.testing.assert_allclose(once[k], sonra[k], atol=1e-9)
    p = once["KG Var"]
    np.testing.assert_allclose(sonra["KG Var"], 1 / (1 + np.exp(-(0.1 + 0.9 * np.log(p / (1 - p))))), atol=1e-6)
    np.testing.assert_allclose(gol.kg_duzelt(m, (0.0, 1.0)), m, atol=1e-9)


def test_guncel_seviye_yalniz_taze_dosyada_uygulanir(monkeypatch):
    monkeypatch.setattr(gol, "_duzeltme_katsayilari", lambda: ((0.0, 1.0), (0.0, 1.0)))
    monkeypatch.setattr(gol, "_seviye_dosyasi", lambda: {"gun": DAY.isoformat(), "gercek": 5400, "beklenen": 5000})
    assert 1.05 < gol.seviye_carpani(DAY) < 1.08
    assert gol.seviye_carpani(DAY + dt.timedelta(days=11)) == gol.seviye_carpani(DAY - dt.timedelta(days=1)) == 1.0
    monkeypatch.setattr(gol, "_seviye_dosyasi", dict)
    assert gol.seviye_carpani(DAY) == 1.0


def test_seviye_serisi_yalniz_onceki_gunleri_kullanir():
    gun = pd.Series(pd.to_datetime(["2026-10-01", "2026-10-02", "2026-10-02", "2026-12-14"]))
    s = ilk_motor_gol.seviye_serisi(gun, np.array([300.0, 0, 0, 0]), np.array([200.0, 1, 1, 1]))
    assert s[0] == 0 and s[1] == s[2] == pytest.approx(math.log(500 / 400)) and s[3] == 0


def test_kayitli_katsayilarda_son_duzeltme_var():
    (_, e), (_, k) = gol._duzeltme_katsayilari()
    assert 0 <= e <= 1.5 and 0.5 <= k <= 1.2
