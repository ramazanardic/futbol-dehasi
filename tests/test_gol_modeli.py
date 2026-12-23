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
    np.testing.assert_allclose(son[6:], [*a, *b])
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
