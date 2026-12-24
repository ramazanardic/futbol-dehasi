import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import global_fiyat_karnesi as g  # noqa: E402


def test_power_devig_sums_to_one():
    p = g.power_devig([1.9, 3.6, 4.4])
    assert abs(p.sum() - 1) < 1e-9 and p[0] > p[2]
    assert g.power_devig([1.0, 2.0]) is None


def test_secimler_and_run():
    rows = []
    for i in range(40):
        d = pd.Timestamp("2022-01-01") + pd.Timedelta(days=60 * i)
        rows.append(dict(MatchDate=d, Division="E0", FTHome=2, FTAway=0, PSHome=1.6, PSDraw=4.0, PSAway=6.0,
                         PSCHome=1.55, PSCDraw=4.1, PSCAway=6.5, MaxHome=1.75, MaxDraw=4.1, MaxAway=6.2,
                         PSOver25=1.9, PSUnder25=2.0, PSCOver25=1.9, PSCUnder25=2.0, MaxOver25=1.95, MaxUnder25=2.05))
    d = g.secimler(pd.DataFrame(rows))
    assert set(d.pazar) == {"MS", "2.5"} and np.isfinite(d.kapanis).all()
    o = g.run(d, 1.30)
    t = o["isabetli"]["0.00"]["test"]
    assert t["secim"] > 0 and t["isabet"] == 1.0 and t["getiri"] > 0
    assert "Global en iyi oranla" in g.write_md(o)


def test_hata_payi_ayni_gunu_tek_kume_sayar():
    x = pd.DataFrame({"tarih": ["a", "a", "b", "b"], "getiri": [1.0, 1.0, -1.0, -1.0]})
    ayri = x.assign(tarih=list("abcd"))
    assert g.gun_kumeli_se(x) > 1.5 * g.gun_kumeli_se(ayri) > 0
    assert g.gun_kumeli_se(x[x.tarih == "a"]) == 0.0


def test_pinnacle_fiyati_olmayan_mac_olcume_girmez(monkeypatch, tmp_path):
    import pazar_karnesi as pk

    gorulen = []
    arsiv = pd.DataFrame({"fiyat": ["Pinnacle", "Yedek", "Yok"]})
    monkeypatch.setattr(pk, "load_archive", lambda: arsiv)
    monkeypatch.setattr(g, "secimler", lambda a: gorulen.append(list(a.fiyat)) or a)
    monkeypatch.setattr(g, "run", lambda d, taban: {})
    monkeypatch.setattr(g, "write_md", lambda o: "x")
    monkeypatch.setattr(g, "ROOT", tmp_path)
    monkeypatch.setattr(g, "OUT_JSON", tmp_path / "a.json")
    monkeypatch.setattr(g, "OUT_MD", tmp_path / "a.md")
    assert g.main([]) == 0 and gorulen == [["Pinnacle"]]
