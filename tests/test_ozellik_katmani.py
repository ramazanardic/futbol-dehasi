"""Faz 5 özellik katmanı: sızıntısızlık, form ağırlığı, puan tablosu, piyasa ve eşleme."""

from __future__ import annotations

import math

import pandas as pd
import pytest

from quantfoot.features.ozellik_katmani import (
    CANLI_ALANLAR,
    OzellikDurumu,
    _gol_dakika_ozeti,
    ozellik_tablosu,
    sezon_kimligi,
    t60_sutunlari,
    takim_eslemesi,
)


def _mac(t: str, ev: str, dep: str, hg: int, ag: int, **ek) -> dict:
    return {"Division": "E0", "MatchDate": t, "HomeTeam": ev, "AwayTeam": dep, "FTHome": hg, "FTAway": ag,
            "HTHome": min(hg, 1), "HTAway": min(ag, 1), "HomeShots": 10, "AwayShots": 8, "HomeTarget": 4,
            "AwayTarget": 3, "HomeCorners": 5, "AwayCorners": 4, **ek}


def _lig() -> pd.DataFrame:
    rows = []
    takimlar = ["A", "B", "C", "D", "E", "F"]
    gun = pd.Timestamp("2024-08-10")
    for tur in range(6):
        for i in range(3):
            ev, dep = takimlar[(i + tur) % 6], takimlar[(5 - i + tur) % 6]
            rows.append(_mac(str((gun + pd.Timedelta(days=7 * tur)).date()), ev, dep, (i + tur) % 3, i % 2,
                             PSHome=2.0, PSDraw=3.4, PSAway=3.8, PSCHome=1.9, PSCDraw=3.5, PSCAway=4.0))
    return pd.DataFrame(rows)


def test_ayni_gun_sonucu_ozelligi_etkilemez() -> None:
    d = OzellikDurumu()
    m1 = _mac("2024-08-10", "A", "B", 5, 0)
    f_once = d.ozellik(_mac("2024-08-10", "A", "C", 0, 0))
    d.sonuc_ekle(m1)
    assert d.ozellik(_mac("2024-08-10", "A", "C", 0, 0)) == pytest.approx(f_once, nan_ok=True)
    d.gun_sonu()
    assert d.ozellik(_mac("2024-08-11", "A", "C", 0, 0))["fm_gf_3_ev"] == 5.0


def test_gelecek_sonuc_degisirse_gecmis_ozellik_degismez() -> None:
    df = _lig()
    a = ozellik_tablosu(df)
    df2 = df.copy()
    df2.loc[df2.index[-3:], ["FTHome", "FTAway"]] = [9, 0]
    b = ozellik_tablosu(df2)
    pd.testing.assert_frame_equal(a, b)  # son günün sonucu kimsenin özelliğine girmez
    df3 = df.copy()
    df3.loc[df3.index[:3], ["FTHome", "FTAway"]] = [9, 0]
    c = ozellik_tablosu(df3)
    pd.testing.assert_frame_equal(a.iloc[:3], c.iloc[:3])
    assert not a.iloc[3:].equals(c.iloc[3:])


def test_form_ustel_agirlik() -> None:
    d = OzellikDurumu()
    for i, g in enumerate([1, 2, 3]):
        d.sonuc_ekle(_mac(f"2024-08-1{i}", "A", f"X{i}", g, 0))
        d.gun_sonu()
    f = d.ozellik(_mac("2024-08-20", "A", "B", 0, 0))
    # en yeni (3) ağırlık 1, sonra 0,85 ve 0,7225
    assert f["fm_gf_3_ev"] == pytest.approx((3 + 0.85 * 2 + 0.7225 * 1) / (1 + 0.85 + 0.7225))
    assert math.isnan(f["fm_gf_3_dep"])


def test_puan_tablosu_ve_hedefsizlik() -> None:
    df = _lig()
    tablo, durum = ozellik_tablosu(df, durum_dondur=True)
    puan = durum.tablolar[("E0", 2024)].puan
    toplam_mac = sum(v[3] for v in puan.values())
    assert toplam_mac == 2 * len(df)
    assert tablo["lg_sira_oran_ev"].dropna().between(1 / 6, 1).all()
    assert set(tablo["lg_hedefsiz_ev"].dropna().unique()) <= {0.0, 1.0}


def test_piyasa_ve_t60() -> None:
    f = OzellikDurumu._piyasa({"PSHome": 2.0, "PSDraw": 3.4, "PSAway": 3.8, "PSCHome": 1.9, "PSCDraw": 3.5,
                               "PSCAway": 4.0})
    assert f["pz_ac_1"] + f["pz_ac_x"] + f["pz_ac_2"] == pytest.approx(1.0)
    assert f["pz_ac_keskin"] == 1.0 and f["pz_hareket_1"] > 0
    yedek = OzellikDurumu._piyasa({"OddHome": 2.0, "OddDraw": 3.3, "OddAway": 3.6})
    assert yedek["pz_ac_keskin"] == 0.0 and math.isnan(yedek["pz_kp_1"])
    cs = t60_sutunlari(["pz_ac_1", "pz_kp_1", "pz_hareket_1", "gc_elo_fark", "Division"])
    assert cs == ["pz_ac_1", "gc_elo_fark"]


def test_canli_alanlar_yalniz_verilince_dolar() -> None:
    d = OzellikDurumu()
    m = _mac("2024-08-10", "A", "B", 0, 0)
    assert all(math.isnan(d.ozellik(m)[k]) for k in CANLI_ALANLAR)
    assert d.ozellik(m, canli={"kh_yagis_mm": 12})["kh_yagis_mm"] == 12.0


def test_gol_dakikasi_ozeti() -> None:
    g = pd.DataFrame({"tarih": ["2024-01-01"] * 3, "ev": ["A"] * 3, "dep": ["B"] * 3, "hg": [2] * 3, "ag": [1] * 3,
                      "dakika": ["3", "45+2", "90+4"], "gol_takim": ["A", "B", "A"]})
    o = _gol_dakika_ozeti(g)[("2024-01-01", "A", "B")]
    assert o == {"erken_ev": 1.0, "erken_dep": 0.0, "gec_ev": 1.0, "gec_dep": 0.0}
    bozuk = g.iloc[:2]  # 2 gol kayıtlı, skor 3 gol: atlanır
    assert _gol_dakika_ozeti(bozuk) == {}


def test_takim_eslemesi_ve_sezon() -> None:
    m = pd.DataFrame([_mac("2024-08-10", "Man United", "Fulham", 1, 0), _mac("2024-08-17", "Brighton", "Man United", 1, 2)])
    diger = pd.DataFrame({"tarih": ["2024-08-10", "2024-08-17"], "ev": ["Manchester United", "Brighton & Hove Albion"],
                          "dep": ["Fulham FC", "Manchester United"], "hg": [1, 1], "ag": [0, 2]})
    e = takim_eslemesi(m, diger, tarih="tarih", ev="ev", dep="dep", hg="hg", ag="ag", en_az_oy=2)
    assert e == {("E0", "Man United"): "Manchester United"}
    assert sezon_kimligi("E0", pd.Timestamp("2025-01-05"), set()) == 2024
    assert sezon_kimligi("NOR", pd.Timestamp("2025-01-05"), {"NOR"}) == 2025
