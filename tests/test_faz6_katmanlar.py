"""Faz 6: stacking meta modeli, sınırlı LLM düzeltmesi ve güven kademesi."""

from __future__ import annotations

import datetime as dt
import math

import numpy as np
import pandas as pd
import pydantic
import pytest

from quantfoot.models.guven_kademesi import KademeEsikleri, esikleri_ogren, kademe, wilson_alt
from quantfoot.models.llm_baglam import MAX_FARK, BaglamFaktoru, BaglamRaporu, sinirli_duzeltme
from quantfoot.models.stacking import walk_forward_stack

T0 = dt.datetime(2026, 12, 20, 18, 0, tzinfo=dt.timezone.utc)


def _sentetik(n: int = 6000, seed: int = 3):
    rng = np.random.default_rng(seed)
    gercek = rng.dirichlet([3, 2, 2], size=n)
    y = np.array([rng.choice(3, p=p) for p in gercek])
    iyi = 0.8 * gercek + 0.2 / 3
    gurultu = rng.dirichlet([2, 2, 2], size=n)
    tarih = pd.Series(pd.date_range("2022-01-01", periods=n, freq="4h"))
    return tarih, gercek, iyi, gurultu, y


def test_stack_iyi_tabani_secer_ve_eksikte_alt_kume_kullanir() -> None:
    tarih, gercek, iyi, gurultu, y = _sentetik()
    gurultu[-200:] = np.nan  # son satırlarda bir taban eksik
    p, kume = walk_forward_stack(tarih, {"iyi": iyi, "gurultu": gurultu}, y, bas="2022-06-01", adim_ay=1,
                                 min_egitim=500)
    ok = np.isfinite(p).all(1)
    assert ok.sum() > 3000
    ll = -np.mean(np.log(p[ok][np.arange(ok.sum()), y[ok]]))
    assert ll < np.log(3) - 0.02  # tekdüze tahminden belirgin iyi
    assert kume[-1] == "iyi" and kume[np.flatnonzero(ok)[0]] == "iyi+gurultu"
    assert not np.isfinite(p[tarih < pd.Timestamp("2022-06-01")]).any()


def test_stack_gelecek_hedefi_gecmisi_degistirmez() -> None:
    tarih, _g, iyi, gurultu, y = _sentetik(3000)
    a, _ = walk_forward_stack(tarih, {"iyi": iyi, "g": gurultu}, y, bas="2022-03-01", adim_ay=1, min_egitim=300)
    y2 = y.copy()
    y2[-300:] = 0
    b, _ = walk_forward_stack(tarih, {"iyi": iyi, "g": gurultu}, y2, bas="2022-03-01", adim_ay=1, min_egitim=300)
    son_blok = tarih >= tarih.iloc[-300] - pd.Timedelta(days=40)
    np.testing.assert_allclose(a[~son_blok.to_numpy()], b[~son_blok.to_numpy()])


def _faktor(**ek) -> BaglamFaktoru:
    d = {"tur": "kadro_krizi", "etkilenen": "ev", "yon": -1, "siddet": 3, "kaynak_url": "https://ornek.org/haber",
         "kaynak_zamani": T0 - dt.timedelta(hours=5)}
    d.update(ek)
    return BaglamFaktoru(**d)


def test_llm_duzeltmesi_sinirli() -> None:
    rapor = BaglamRaporu(mac="A-B", faktorler=[_faktor(), _faktor(), _faktor(etkilenen="gol", yon=1)])
    r = sinirli_duzeltme((0.5, 0.27, 0.23), 0.55, rapor, T0)
    assert abs(r["kayma_taraf"]) <= 0.15 + 1e-12
    assert max(abs(a - b) for a, b in zip(r["p1x2"], (0.5, 0.27, 0.23), strict=True)) <= MAX_FARK + 1e-12
    assert r["p1x2"][0] < 0.5 and sum(r["p1x2"]) == pytest.approx(1.0)
    assert 0.55 < r["p_ust25"] <= 0.55 + MAX_FARK + 1e-12
    assert not r["pas"]


def test_llm_t60_sonrasi_ve_kaynaksiz_faktor_yok_sayilir() -> None:
    gec = _faktor(kaynak_zamani=T0 - dt.timedelta(minutes=30))
    r = sinirli_duzeltme((0.5, 0.27, 0.23), None, BaglamRaporu(mac="A-B", faktorler=[gec], no_bet=True), T0)
    assert r["p1x2"] == pytest.approx((0.5, 0.27, 0.23)) and len(r["yok_sayilan"]) == 1 and r["pas"]
    with pytest.raises(pydantic.ValidationError):
        _faktor(kaynak_url="kaynak yok")
    with pytest.raises(pydantic.ValidationError):
        _faktor(siddet=7)


def test_kademe_esikleri_ve_kurallar() -> None:
    rng = np.random.default_rng(1)
    p = rng.uniform(0.3, 0.95, 20000)
    isabet = rng.random(20000) < p
    e = esikleri_ogren(p, isabet)
    assert 0.75 <= e.A < 0.85 and e.B <= e.A and e.C <= e.B
    assert kademe(0.9, e) == "A"
    assert kademe(0.9, e, konformal_tekil=False) == "B"
    assert kademe(0.9, e, pas=True) == "PAS"
    assert kademe(0.4, e) == "PAS"
    assert kademe(0.9, KademeEsikleri()) == "PAS"
    assert wilson_alt(80, 100) < 0.8 and math.isclose(wilson_alt(0, 0), 0.0)
