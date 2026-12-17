import datetime as dt
import importlib.util
from pathlib import Path

import numpy as np

spec = importlib.util.spec_from_file_location(
    "gec_fiyat_olcum", Path(__file__).resolve().parents[1] / "scripts" / "gec_fiyat_olcum.py")
G = importlib.util.module_from_spec(spec)
spec.loader.exec_module(G)

T0 = dt.datetime(2026, 12, 12, 10, tzinfo=dt.timezone.utc)


def _t(h):
    return (T0 + dt.timedelta(hours=h)).isoformat()


def test_nesine_yolu_fiyatin_basladigi_ani_verir():
    y = G.NesineYolu()
    y.ekle(T0, (2.0, 3.0, 4.0))
    y.ekle(T0 + dt.timedelta(hours=1), (2.0, 3.0, 4.0))  # değişmedi: yol uzamaz
    y.ekle(T0 + dt.timedelta(hours=2), (1.9, 3.1, 4.2))
    assert len(y.t) == 2
    assert y.an(T0 + dt.timedelta(minutes=90)) == (T0, (2.0, 3.0, 4.0))
    assert y.an(T0 - dt.timedelta(minutes=1)) is None


def test_gec_kalan_fiyat_olayi_global_hareketi_ve_clv_yi_olcer():
    fiyat = [{"id": "m1", "fetched_utc": _t(h), "kaynak": "Matchbook (borsa)", "kickoff_utc": _t(6), "x12": o}
             for h, o in ((0, [2.0, 3.6, 4.0]), (2, [1.6, 4.2, 6.0]), (5, [1.5, 4.5, 7.0]))]
    gyol, ko = G.global_yollar(fiyat)
    nyol, nilk = G.nesine_yollari([{"t": _t(0.5), "kod": 7, "x12": [1.9, 3.2, 3.6]}])
    E = G.olaylar(gyol, ko, nyol, nilk, {"m1": 7}, {"m1": [2, 0]})
    ev = [e for e in E if e["o"] == 0 and e["t"] == T0 + dt.timedelta(hours=2)][0]
    p0, p2 = G.devig_power([2.0, 3.6, 4.0])[0], G.devig_power([1.6, 4.2, 6.0])[0]
    assert np.isclose(ev["hareket"], p2 - p0) and ev["yas_saat"] == 1.5 and ev["oran"] == 1.9
    s = G.ozet([e for e in E if e["o"] == 0 and e["hareket"] is not None and e["hareket"] >= 0.04])
    assert s["n"] == 1 and s["sonuclu"] == 1 and s["getiri"] == 90.0
    assert np.isclose(s["clv"], round(100 * (1.9 * G.devig_power([1.5, 4.5, 7.0])[0] - 1), 1))


def test_kadin_maci_elenir():
    fiyat = [{"id": "m2", "fetched_utc": _t(0), "kaynak": "x", "kickoff_utc": _t(3), "x12": [2, 3, 4],
              "league": "Women's Super League"}]
    gyol, _ = G.global_yollar(fiyat)
    assert not gyol
