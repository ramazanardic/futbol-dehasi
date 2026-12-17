import datetime as dt
import json

import numpy as np
import pandas as pd
import pytest

from quantfoot.markets import hakem_kart as HK


def _satirlar(n_lig=60, hakem="Sert Hakem", n_hakem=20):
    t0 = pd.Timestamp("2024-08-01")
    rows = [{"Division": "E0", "t": t0 + pd.Timedelta(days=i), "HomeTeam": f"T{i}", "AwayTeam": f"U{i}",
             "Referee": "Normal", "kart": 4.0} for i in range(n_lig)]
    rows += [{"Division": "E0", "t": t0 + pd.Timedelta(days=n_lig + i), "HomeTeam": f"H{i}", "AwayTeam": f"A{i}",
              "Referee": hakem, "kart": 8.0} for i in range(n_hakem)]
    return pd.DataFrame(rows)


def test_tablo_kesimden_sonrasini_almaz():
    df = _satirlar()
    t = HK.tablo_kur(df, kesim="2024-09-15", beta=0.6)
    assert t.lig["E0"][1] == (df.t < "2024-09-15").sum()
    assert "Sert Hakem" not in t.hakem["E0"]


def test_carpan_sinirli_ve_bilinmeyende_bir():
    t = HK.tablo_kur(_satirlar(n_hakem=200), kesim="2030-01-01", beta=5.0)
    assert HK.carpan(t, "E0", "Sert Hakem") == pytest.approx(HK.CARPAN_SINIRI[1])
    assert HK.carpan(t, "E0", "Kimse") == pytest.approx(1.0)
    assert HK.carpan(t, "E0", "") == 1.0
    assert HK.carpan(t, "SP1", "Sert Hakem") == 1.0
    t.beta = 0.0
    assert HK.carpan(t, "E0", "Sert Hakem") == 1.0


def test_buzulme_az_macta_bire_yakin():
    az = HK.tablo_kur(_satirlar(n_hakem=2), kesim="2030-01-01", beta=0.6)
    cok = HK.tablo_kur(_satirlar(n_hakem=40), kesim="2030-01-01", beta=0.6)
    assert 1.0 < HK.carpan(az, "E0", "Sert Hakem") < HK.carpan(cok, "E0", "Sert Hakem")


def test_fikstur_hakemi(tmp_path):
    yol = tmp_path / "fixtures.csv"
    yol.write_text("Div,Date,Time,HomeTeam,AwayTeam,Referee\n"
                   "E0,20/12/2026,15:00,Arsenal,Everton,M  Oliver\n"
                   "E0,20/12/2026,17:30,Chelsea,Fulham,\n", encoding="utf-8")
    assert HK.fikstur_hakemi("E0", "Arsenal", dt.date(2026, 12, 20), yol) == "M Oliver"
    assert HK.fikstur_hakemi("E0", "Chelsea", dt.date(2026, 12, 20), yol) == ""
    assert HK.fikstur_hakemi("E0", "Arsenal", dt.date(2026, 12, 21), yol) == ""
    assert HK.fikstur_hakemi(None, "Arsenal", dt.date(2026, 12, 20), yol) == ""


def test_yukle_sizinti_korumasi(tmp_path):
    t = HK.tablo_kur(_satirlar(), kesim="2025-07-01", beta=0.6)
    yol = tmp_path / "hakem_kart.json"
    yol.write_text(json.dumps(t.to_json()), encoding="utf-8")
    assert HK.yukle(yol, tmp_path, once=dt.date(2025, 6, 1)) is None
    y = HK.yukle(yol, tmp_path, once=dt.date(2025, 8, 1))
    assert y is not None and y.beta == pytest.approx(0.6)
    assert HK.carpan(y, "E0", "Sert Hakem") == pytest.approx(HK.carpan(t, "E0", "Sert Hakem"))
    assert HK.yukle(tmp_path / "yok.json", tmp_path) is None


def test_line_probs_kart_carpani():
    from quantfoot.markets import korner_kart_piyasa as kk

    class Sahte(kk.KornerKartModel):
        def __init__(self):
            self.corner_ratio = self.total_corner_ratio = 0.1

        def expected(self, X):
            n = len(X)
            return {"hc": np.full(n, 5.0), "ac": np.full(n, 4.0), "hk": np.full(n, 2.0), "ak": np.full(n, 2.0)}

    m, X = Sahte(), pd.DataFrame(index=[0, 1])
    taban = m.line_probs(X)
    arti = m.line_probs(X, kart_carpani=np.array([1.0, 1.3]))
    assert arti.loc[0, "Kart 3.5 Üst"] == pytest.approx(taban.loc[0, "Kart 3.5 Üst"])
    assert arti.loc[1, "Kart 3.5 Üst"] > taban.loc[1, "Kart 3.5 Üst"]
    assert arti.loc[1, "Beklenen kart"] == pytest.approx(5.2)
    assert arti.loc[1, "Korner 9.5 Üst"] == pytest.approx(taban.loc[1, "Korner 9.5 Üst"])
    with pytest.raises(ValueError):
        m.line_probs(X, kart_carpani=0.0)

