"""2020-01-01 başlangıç puanları: yalnız puan/durum taşınır, 2020 öncesi maç satırı taşınmaz."""
from __future__ import annotations

import csv
import datetime as dt
import gzip
import json
from pathlib import Path

import numpy as np
import pandas as pd

from quantfoot.data.elo_context import _canonical_club_key, build_local_elo_from_archive, load_elo_start_ratings
from quantfoot.data.fixture_scope import excluded
from quantfoot.models.baslangic_durumu import durum, milli_baslangic_yukle, yukle
from quantfoot.models.gas_poisson import GASPoissonModel
from quantfoot.models.kalman import KalmanPoissonModel

ROOT = Path(__file__).resolve().parents[1]
COLS = ["tarih", "sezon", "yarisma", "tur", "ev", "dep", "hg", "ag", "iy_ev", "iy_dep", "durum", "ham_skor", "kaynak"]


def _arsiv(tmp_path: Path) -> Path:
    arch = tmp_path / "maclar.csv.gz"
    with gzip.open(arch, "wt", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, COLS)
        w.writeheader()
        for i in range(12):
            d = (dt.date(2021, 8, 1) + dt.timedelta(days=7 * i)).isoformat()
            w.writerow({c: "" for c in COLS} | {"tarih": d, "yarisma": "germany/1-bundesliga", "ev": "SC Freiburg",
                                                "dep": "1. FC Köln", "hg": 1, "ag": 1, "durum": "FT"})
    return arch


def test_elo_baslangic_puani_ilk_maci_belirler(tmp_path):
    arch = _arsiv(tmp_path)
    fr, ko = _canonical_club_key("SC Freiburg"), _canonical_club_key("1. FC Köln")
    duz = build_local_elo_from_archive(arch)
    tohumlu = build_local_elo_from_archive(arch, start_ratings={fr: 1800.0, ko: 1400.0})
    assert abs(duz[fr] - duz[ko]) < 60  # beraberlikler: 1500'den başlayınca ikisi yakın kalır
    assert tohumlu[fr] - tohumlu[ko] > 150  # başlangıç farkı beraberliklerle yavaşça kapanır


def test_elo_baslangic_dosyasi_yoksa_bos(tmp_path):
    assert load_elo_start_ratings(tmp_path / "yok.json") == {}


def test_depodaki_baslangic_dosyalari_puan_tasir_mac_tasimaz():
    elo = json.loads((ROOT / "data" / "elo_baslangic_2020.json").read_text(encoding="utf-8"))
    milli = json.loads((ROOT / "data" / "milli_baslangic_2020.json").read_text(encoding="utf-8"))
    assert set(elo) == {"aciklama", "kaynak_commit", "hesap_bitis", "islenen_mac", "kulup", "ratings"}
    assert set(milli) == {"aciklama", "kaynak_commit", "hesap_bitis", "islenen_mac", "gas", "kalman"}
    assert len(load_elo_start_ratings()) == elo["kulup"] > 1000
    assert all(1000 < v < 2500 for v in elo["ratings"].values())
    # kadın futbolu hiçbir başlangıç puanında yok
    takimlar = list(elo["ratings"]) + list(milli["gas"]["att"]) + list(milli["kalman"]["att"])
    assert not [t for t in takimlar if excluded(t)]


def test_milli_durum_yukleyince_tahmin_ayni():
    gas, kal = GASPoissonModel(), KalmanPoissonModel()
    for i, (h, a, hg, ag) in enumerate([("A", "B", 2, 0), ("B", "C", 1, 1), ("C", "A", 0, 3), ("A", "C", 1, 0)]):
        d = pd.Timestamp("2019-01-01") + pd.Timedelta(days=30 * i)
        gas.update(h, a, hg, ag, match_date=d)
        kal.update(h, a, hg, ag, match_date=d)
    gas2, kal2 = yukle(GASPoissonModel(), durum(gas)), yukle(KalmanPoissonModel(), durum(kal))
    gun = pd.Timestamp("2020-02-01")
    np.testing.assert_allclose(gas2.predict_1x2("A", "B", match_date=gun), gas.predict_1x2("A", "B", match_date=gun),
                               atol=1e-5)
    np.testing.assert_allclose(kal2.predict_1x2("A", "C", match_date=gun), kal.predict_1x2("A", "C", match_date=gun),
                               atol=1e-5)


def test_milli_baslangic_dosyasi_yuklenir(tmp_path):
    gas, kal = GASPoissonModel(), KalmanPoissonModel()
    assert milli_baslangic_yukle(gas, kal)
    assert len(gas.att) > 200 and len(kal.att) > 200
    assert not milli_baslangic_yukle(GASPoissonModel(), path=tmp_path / "yok.json")
