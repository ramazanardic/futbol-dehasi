"""Faz 6 fiyatsız motor gölge kaydı: veri birleştirme, sızıntısız tahmin, yalnız ekleme ve rapor."""

from __future__ import annotations

import datetime as dt
import json
import pickle

import numpy as np
import pandas as pd
import pytest

from quantfoot.evaluation import faz6_golge as F
from quantfoot.evaluation import ileri_kayit as ik
from quantfoot.features.ozellik_katmani import katman_sutunlari, ozellik_tablosu
from quantfoot.models.stacking import StackMeta

TAKIMLAR = [f"Takim {c}" for c in "ABCDEFGHIJ"]


def _maclar(n_gun: int = 60, son: str = "2026-12-10") -> pd.DataFrame:
    rng = np.random.default_rng(3)
    gunler = pd.date_range(end=son, periods=n_gun, freq="3D")
    rows = []
    for g in gunler:
        sira = rng.permutation(TAKIMLAR)
        for i in range(0, len(sira), 2):
            rows.append({"Division": "E0", "MatchDate": g, "HomeTeam": sira[i], "AwayTeam": sira[i + 1],
                         "FTHome": int(rng.poisson(1.5)), "FTAway": int(rng.poisson(1.1)),
                         "HTHome": 0, "HTAway": 0})
    return pd.DataFrame(rows)


class _Sabit:
    def __init__(self, p):
        self.p = np.asarray(p, float)

    def predict_proba(self, X):
        return np.tile(self.p, (len(X), 1))


@pytest.fixture(scope="module")
def paket():
    m = _maclar()
    oz, durum = ozellik_tablosu(m, durum_dondur=True)
    istat = [c for k in F.ISTAT_KATMANLARI for c in katman_sutunlari(oz.columns, k)]
    rng = np.random.default_rng(1)
    p3 = rng.dirichlet([3, 2, 2], 400)
    p2 = rng.dirichlet([2, 2], 400)
    y3, y2 = rng.integers(0, 3, 400), rng.integers(0, 2, 400)
    return {"surum": F.SURUM, "egitim_siniri": "2026-12-10", "istat": istat, "durum": durum,
            "gbm_1x2": _Sabit([0.45, 0.27, 0.28]), "gbm_ou": _Sabit([0.48, 0.52]),
            "meta_1x2": StackMeta().fit([p3, p3[::-1]], y3), "meta_ou": StackMeta().fit([p2, p2[::-1]], y2),
            "dc_gecmis": m[["Division", "MatchDate", "HomeTeam", "AwayTeam", "FTHome", "FTAway"]], "olcum": {}}


def test_ozellik_durumu_ve_paket_pickle_ile_yazilip_okunur(paket, tmp_path):
    yol = tmp_path / "p.pkl"
    F.paket_yaz({**paket, "_dc": {"E0": object()}}, yol)
    geri = F.paket_oku(yol)
    assert "_dc" not in geri and geri["egitim_siniri"] == "2026-12-10"
    mac = {"Division": "E0", "MatchDate": pd.Timestamp("2026-12-12"), "HomeTeam": "Takim A", "AwayTeam": "Takim B"}
    assert geri["durum"].ozellik(mac)["gc_elo_fark"] == pytest.approx(paket["durum"].ozellik(mac)["gc_elo_fark"])
    with yol.open("wb") as fh:
        pickle.dump({**geri, "surum": "eski"}, fh)
    with pytest.raises(ValueError):
        F.paket_oku(yol)


def test_guncel_maclar_sezon_dosyasindaki_yeni_maci_ekler_tekrari_atar(tmp_path):
    klasor = tmp_path / "season_2627"
    klasor.mkdir()
    pd.DataFrame([
        {"Div": "E0", "Date": "10/12/2026", "HomeTeam": "Takim A", "AwayTeam": "Takim B", "FTHG": 9, "FTAG": 9},
        {"Div": "E0", "Date": "14/12/2026", "HomeTeam": "Takim C", "AwayTeam": "Takim D", "FTHG": 2, "FTAG": 1,
         "HC": 7, "AC": 3},
        {"Div": "E0", "Date": "20/12/2026", "HomeTeam": "Takim E", "AwayTeam": "Takim F", "FTHG": None, "FTAG": None},
    ]).to_csv(klasor / "E0.csv", index=False)
    eski = pd.DataFrame([{"Division": "E0", "MatchDate": "2026-12-10", "HomeTeam": "Takim A", "AwayTeam": "Takim B",
                          "FTHome": 1, "FTAway": 0}])
    out = F.guncel_maclar(eski, tmp_path)
    assert len(out) == 2
    assert out.iloc[0]["FTHome"] == 1  # matches.csv önceliklidir
    yeni = out.iloc[1]
    assert yeni["MatchDate"] == pd.Timestamp("2026-12-14") and yeni["HomeCorners"] == 7


def test_tahmin_egitim_siniri_gunu_icin_uretilmez_sonrasi_icin_gecerli_olasilik(paket):
    assert F.tahmin(paket, "E0", "Takim A", "Takim B", "2026-12-10") is None
    p = F.tahmin(paket, "E0", "Takim A", "Takim B", "2026-12-12")
    assert p is not None
    for motor in ("dc", "dc_gbm"):
        assert sum(p[motor][k] for k in F.MS) == pytest.approx(1.0, abs=2e-4)
        assert 0 < p[motor][F.UST] < 1
    assert F.tahmin(paket, "E0", "Takim A", "Bilinmeyen", "2026-12-12") is None
    assert F.tahmin(paket, "XX", "Takim A", "Takim B", "2026-12-12") is None


def _yaz(ledger, kind, rows):
    ledger.append(kind, rows)


def _defter(tmp_path):
    ledger = ik.Ledger(tmp_path / "defter")
    ko1, ko2, gecmis = "2026-12-12T15:00:00+00:00", "2026-12-12T18:00:00+00:00", "2026-12-11T15:00:00+00:00"
    _yaz(ledger, "tahminler", [
        {"id": "m1", "home": "Takım A", "away": "Takim B", "kickoff_utc": ko1, "kayit_utc": "2026-12-12T08:00:00+00:00",
         "kapanis": {"MS 1": 0.5, "MS X": 0.25, "MS 2": 0.25, "2.5 Üst": 0.55}},
        {"id": "m2", "home": "Takim C", "away": "Hayali FK", "kickoff_utc": ko2, "kayit_utc": "2026-12-12T08:00:00+00:00"},
        {"id": "m3", "home": "Takim E", "away": "Takim F", "kickoff_utc": gecmis, "kayit_utc": "2026-12-11T08:00:00+00:00"},
    ])
    _yaz(ledger, "pro", [
        {"id": "m1", "lig": "E0", "kickoff_utc": ko1, "kayit_utc": "2026-12-12T08:05:00+00:00",
         "pro": {"MS 1": 0.4, "MS X": 0.3, "MS 2": 0.3}},
        {"id": "m2", "lig": "E0", "kickoff_utc": ko2, "kayit_utc": "2026-12-12T08:05:00+00:00",
         "pro": {"MS 1": 0.4, "MS X": 0.3, "MS 2": 0.3}},
        {"id": "m3", "lig": "E0", "kickoff_utc": gecmis, "kayit_utc": "2026-12-11T08:05:00+00:00",
         "pro": {"MS 1": 0.4, "MS X": 0.3, "MS 2": 0.3}},
    ])
    return ledger


def test_record_yalniz_baslamamis_eslesen_maci_bir_kez_ekler(paket, tmp_path):
    ledger = _defter(tmp_path)
    now = dt.datetime(2026, 12, 12, 9, tzinfo=dt.timezone.utc)
    tani: dict[str, int] = {}
    assert F.record(ledger, paket, now, lambda: now, "abc", diagnostics=tani) == 1
    assert tani["takim_eslesmedi"] == 1 and tani["aday"] == 2
    satir, = ledger.read(F.KIND)
    assert satir["id"] == "m1" and satir["ev"] == "Takim A" and satir["model"] == F.SURUM
    assert satir["egitim_siniri"] == "2026-12-10" and set(satir) >= {"dc", "dc_gbm", "kayit_utc"}
    assert F.record(ledger, paket, now, lambda: now, "abc") == 0  # yalnız ekleme: ikinci kayıt yok
    assert len(ledger.read(F.KIND)) == 1


def test_record_baslama_saatine_yetismeyen_tahmini_yazmaz(paket, tmp_path):
    ledger = _defter(tmp_path)
    now = dt.datetime(2026, 12, 12, 9, tzinfo=dt.timezone.utc)
    gec = dt.datetime(2026, 12, 12, 15, tzinfo=dt.timezone.utc)
    assert F.record(ledger, paket, now, lambda: gec, None) == 0


def test_record_egitim_sinirindan_once_baslayan_maci_yazmaz(paket, tmp_path):
    ledger = _defter(tmp_path)
    now = dt.datetime(2026, 12, 12, 9, tzinfo=dt.timezone.utc)
    tani: dict[str, int] = {}
    assert F.record(ledger, {**paket, "egitim_siniri": "2026-12-12"}, now, lambda: now, None, diagnostics=tani) == 0
    assert tani["egitim_siniri_sonrasi_degil"] == 1


def test_rapor_ortak_maclarda_dort_motoru_karsilastirir(paket, tmp_path):
    ledger = _defter(tmp_path)
    now = dt.datetime(2026, 12, 12, 9, tzinfo=dt.timezone.utc)
    F.record(ledger, paket, now, lambda: now, None)
    assert "Henüz sonuçlanan ortak maç yok" in F.report(ledger)
    _yaz(ledger, "sonuclar", [{"id": "m1", "durum": "FT", "ft": [2, 1], "ht": [1, 0],
                               "kickoff_utc": "2026-12-12T15:00:00+00:00", "kayit_utc": "2026-12-12T17:10:00+00:00"}])
    ornek = F.ortak_ornek(ledger)
    assert len(ornek) == 1 and ornek[0]["y1"] == 0 and ornek[0]["y2"] == 1
    assert ornek[0]["pro_ust"] is None and ornek[0]["kapanis_ust"] == 0.55
    md = F.report(ledger)
    assert "| dc + dc_gbm + pro + kapanis | 1 | pro |" in md
    assert "| dc + dc_gbm + kapanis | 1 | kapanis |" in md
    assert "üretime" in md.lower()


def test_defter_turu_kayitli_ve_satirlar_json(paket, tmp_path):
    assert F.KIND in ik.KINDS
    ledger = _defter(tmp_path)
    now = dt.datetime(2026, 12, 12, 9, tzinfo=dt.timezone.utc)
    F.record(ledger, paket, now, lambda: now, None)
    yol = ledger.path(F.KIND, "2026-12")
    assert all(json.loads(s)["id"] for s in yol.read_text(encoding="utf-8").splitlines())
