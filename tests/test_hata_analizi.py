"""Hata analizi: neden etiketleri, beklenen-gerçek kıyası ve kalıp işareti."""

from __future__ import annotations

import json

from quantfoot.evaluation import hata_analizi as HA
from quantfoot.evaluation import ileri_kayit as IK


def _ledger(tmp_path, n: int, won_every: int, ev: float, keskin: str = "Pinnacle (TheOddsAPI)",
            fiyat_saat: str = "16:00", tur: str = "motor_deger"):
    led = IK.Ledger(tmp_path)
    tah, fiy, sec, son = [], [], [], []
    for i in range(n):
        mid = f"m{i}"
        ko = f"2026-12-{1 + i % 9:02d}T18:00:00+00:00"
        tah.append({"id": mid, "kickoff_utc": ko, "kayit_utc": f"2026-12-{1 + i % 9:02d}T{fiyat_saat}:00+00:00",
                    "fetched_utc": f"2026-12-{1 + i % 9:02d}T{fiyat_saat}:00+00:00", "lig": "T1",
                    "x12": [2.0, 3.6, 4.0], "ou25": [1.9, 1.9]})
        fiy.append({"id": mid, "kickoff_utc": ko, "kayit_utc": f"2026-12-{1 + i % 9:02d}T17:50:00+00:00",
                    "fetched_utc": f"2026-12-{1 + i % 9:02d}T17:50:00+00:00", "x12": [2.0, 3.6, 4.0],
                    "ou25": [1.9, 1.9]})
        sec.append({"id": mid, "kickoff_utc": ko, "kayit_utc": f"2026-12-{1 + i % 9:02d}T17:00:00+00:00",
                    "secim": "2.5 Üst", "oran": 1.6, "adil_p": 0.5, "ev": ev, "keskin": keskin, "tur": tur})
        won = i % won_every == 0
        son.append({"id": mid, "kickoff_utc": ko, "ft": [2, 1] if won else [0, 0], "ht": [1, 0] if won else [0, 0]})
    led.append("tahminler", tah)
    led.append("fiyatlar", fiy)
    led.append("secimler", sec)
    led.append("sonuclar", son)
    return led


def test_nedenler_varyans_ve_negatif_ev():
    assert HA.nedenler({"ev": 0.03, "clv": 0.02, "fiyat_yasi_saat": 0.5, "keskin": "Pinnacle",
                        "beklenen_p": 0.55}) == ["varyans"]
    n = HA.nedenler({"ev": -0.1, "clv": -0.1, "fiyat_yasi_saat": 5, "keskin": "Smarkets (borsa)",
                     "beklenen_p": 0.3})
    assert n == ["negatif_ev", "kapanis_aleyhte", "eski_fiyat", "borsa_fiyati", "uzun_oran"]


def test_pazar_ve_bantlar():
    assert HA.pazar_ailesi("İY/MS 2/1") == "İY/MS"
    assert HA.pazar_ailesi("MS 1") == "MS"
    assert HA.pazar_ailesi("İY X") == "İY"
    assert HA.oran_bandi(1.30) == "1.00–1.50" and HA.oran_bandi(7.0) == "5.00+"
    assert HA.ev_bandi(None) == "bilinmiyor" and HA.ev_bandi(-0.2) == "EV < −%5"


def test_kalip_isaretlenir_ve_kural_degismez(tmp_path):
    # 40 seçim, adil %50 ama yalnız 1/4'ü tuttu, Nesine oranı kapanışa göre değersiz -> kalıp
    led = _ledger(tmp_path / "d", 40, 4, ev=-0.2)
    a = HA.yaz(led, tmp_path / "H.md", tmp_path / "h.json")
    assert a["toplam"]["sonuclanan"] == 40 and a["toplam"]["tutan"] == 10
    kal = {(k["boyut"], k["deger"]) for k in a["kaliplar"] if k["durum"] == "kalip"}
    assert ("pazar", "2.5 Üst") in kal and ("ev_bandi", "EV < −%5") in kal
    assert a["neden_dagilimi"]["negatif_ev"] == 30
    md = (tmp_path / "H.md").read_text(encoding="utf-8")
    assert "otomatik değişiklik yapılmadı" in md and "Tekrarlayan hata kalıpları" in md
    json.loads((tmp_path / "h.json").read_text(encoding="utf-8"))


def test_az_ornek_kalip_sayilmaz(tmp_path):
    led = _ledger(tmp_path / "d", 10, 4, ev=0.05, fiyat_saat="10:00")
    a = HA.analiz(led)
    assert all(k["durum"] != "kalip" for k in a["kaliplar"] if k["boyut"] != "fiyat_yasi")
    assert all(r["nedenler"] and "eski_fiyat" in r["nedenler"] for r in a["son_gun_kayiplar"])


def test_bos_defter(tmp_path):
    a = HA.yaz(IK.Ledger(tmp_path / "yok"), tmp_path / "H.md", tmp_path / "h.json")
    assert a["toplam"]["sonuclanan"] == 0
    assert "Henüz sonuçlanmış değerli seçim yok" in (tmp_path / "H.md").read_text(encoding="utf-8")


def test_pas_tercihleri_ayri_sayilir(tmp_path):
    # En güvenli tercihler (Pas) kalıp ve neden hesabına girmez, ayrı özetlenir.
    led = _ledger(tmp_path / "d", 40, 4, ev=-0.2, tur="en_guvenli")
    a = HA.yaz(led, tmp_path / "H.md", tmp_path / "h.json")
    assert a["toplam"]["sonuclanan"] == 0 and not a["neden_dagilimi"]
    assert not [k for k in a["kaliplar"] if k["durum"] == "kalip"]
    assert a["pas"]["sonuclanan"] == 40 and a["pas"]["kayip"] == 30
    md = (tmp_path / "H.md").read_text(encoding="utf-8")
    assert "## Pas tercihleri (oynanmaz)" in md and "Kayıtlı 40, sonuçlanan 40, tutan 10" in md


def test_same_selection_counted_once_but_type_breakdowns_remain(tmp_path):
    led = _ledger(tmp_path / "d", 2, 2, ev=-0.2)
    originals = led.read("secimler")
    led.append("secimler", [
        {**p, "tur": "deger", "oran": 2.20} for p in originals
    ] + [
        {**p, "tur": "uyari", "oran": 3.50} for p in originals
    ])
    # A different market on the same fixture is not a duplicate.
    led.append("secimler", [{**originals[0], "tur": "uyari", "secim": "MS 1", "oran": 1.8}])

    a = HA.analiz(led, min_n=3)
    assert a["toplam"]["sonuclanan"] == 3
    assert a["toplam"]["tutan"] == 2
    assert round(a["toplam"]["kar"], 2) == 1.0
    assert a["neden_dagilimi"]["negatif_ev"] == 1
    assert a["son_gun_ozet"]["sonuclanan"] == 1
    by_market = {(x["boyut"], x["deger"]): x for x in a["kaliplar"]}
    assert by_market["pazar", "2.5 Üst"]["sonuclanan"] == 2
    assert by_market["pazar", "2.5 Üst"]["durum"] == "izleniyor"
    assert by_market["tur", "deger"]["sonuclanan"] == 2
    assert by_market["tur", "motor_deger"]["sonuclanan"] == 2
    assert by_market["tur", "uyari"]["sonuclanan"] == 3


def test_report_keeps_raw_records_and_excludes_legacy_women_but_not_mens_youth(tmp_path):
    led = _ledger(tmp_path / "d", 2, 2, ev=-0.2)
    tah = led.read("tahminler")
    led.append("tahminler", [
        {**tah[0], "home": "Arsenal Women", "away": "Chelsea Women"},
        {**tah[1], "home": "Arsenal U21", "away": "Chelsea U21"},
    ])
    assert len(led.read("secimler")) == 2
    report = HA.analiz(led)
    assert report["toplam"]["sonuclanan"] == 1
    assert report["toplam"]["tutan"] == 0
    assert report["son_gun_kayiplar"][0]["id"] == "m1"
