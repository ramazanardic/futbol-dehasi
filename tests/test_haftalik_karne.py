"""Haftalık karne: geçen haftanın ileri kayıt özeti (reports/ileri_kayit/HAFTALIK.md)."""

from __future__ import annotations

import datetime as dt
import importlib.util
import json
from pathlib import Path

from quantfoot.evaluation import haftalik_karne as HK
from quantfoot.evaluation import ileri_kayit as IK

ROOT = Path(__file__).resolve().parents[1]
UTC = dt.timezone.utc
MON = dt.datetime(2026, 12, 14, 3, 0, tzinfo=UTC)  # pazartesi 06:00 TSİ


def _ledger(tmp_path: Path) -> IK.Ledger:
    led = IK.Ledger(tmp_path / "defter")

    def tahmin(mid, ko, lig="Test"):
        return {"id": mid, "kickoff_utc": ko, "kayit_utc": (IK.utc(ko) - dt.timedelta(days=1)).isoformat(),
                "lig": lig, "kapanis": {"MS 1": 0.5, "MS X": 0.3, "MS 2": 0.2}}

    t = [tahmin("a", "2026-12-08T18:00:00+00:00"),   # bu hafta
         tahmin("b", "2026-12-12T15:00:00+00:00"),   # bu hafta
         tahmin("c", "2026-12-13T20:30:00+00:00"),   # pazar 23:30 TSİ: bu hafta, sonuç yok
         tahmin("d", "2026-12-14T09:00:00+00:00"),   # yeni hafta: girmez
         tahmin("e", "2026-12-01T18:00:00+00:00")]   # önceki hafta: yalnız toplama girer
    led.append("tahminler", t)
    # Kapanış: adil MS 1 olasılığı ~0,5 (marjsız 2.0 / 3.5 / 6.0'a yakın).
    led.append("fiyatlar", [{"id": x["id"], "kickoff_utc": x["kickoff_utc"], "x12": [1.90, 3.30, 5.80],
                             "kayit_utc": (IK.utc(x["kickoff_utc"]) - dt.timedelta(minutes=59)).isoformat(),
                             "fetched_utc": (IK.utc(x["kickoff_utc"]) - dt.timedelta(hours=1)).isoformat()}
                            for x in t])
    led.append("sonuclar", [{"id": "a", "kickoff_utc": t[0]["kickoff_utc"], "ft": [2, 0], "ht": [1, 0]},
                            {"id": "b", "kickoff_utc": t[1]["kickoff_utc"], "ft": [0, 1], "ht": [0, 0]},
                            {"id": "e", "kickoff_utc": t[4]["kickoff_utc"], "ft": [1, 0], "ht": [0, 0]}])

    def sec(mid, tur, oran, adil=0.55, secim="MS 1", lig="Süper Lig", saat="2026-12-08T10:00:00+00:00"):
        ko = next(x["kickoff_utc"] for x in t if x["id"] == mid)
        return {"id": mid, "kickoff_utc": ko, "kayit_utc": saat, "tur": tur, "secim": secim, "oran": oran,
                "adil_p": adil, "ev": adil * oran - 1, "lig_adi": lig}

    led.append("secimler", [sec("a", "deger", 2.3), sec("a", "motor_deger", 2.3),  # aynı seçim: bir kez oynanır
                            sec("a", "en_guvenli", 1.8, adil=0.5),
                            sec("b", "deger", 2.4, lig="Premier Lig"), sec("c", "deger", 2.2, lig="La Liga"),
                            sec("d", "deger", 2.5), sec("e", "deger", 2.1, lig="Premier Lig", saat="2026-12-01T10:00:00Z"),
                            sec("b", "yari_deger", 4.0, adil=0.3, secim="İY 1")])
    led.append("uyari", [{**sec("b", "uyari", 2.5, lig="Premier Lig", saat="2026-12-12T13:00:00+00:00"),
                          "miktar_pay": 0.01},
                         {"id": None, "kickoff_utc": "2026-12-09T18:00:00+00:00", "tur": "uyari", "secim": "MS 2",
                          "oran": 3.0, "adil_p": 0.4}])
    return led


def test_gecen_hafta_is_previous_monday_to_sunday_tsi():
    s, e = HK.gecen_hafta(MON)
    assert (s.isoformat(), e.isoformat()) == ("2026-12-07T00:00:00+03:00", "2026-12-14T00:00:00+03:00")
    # Pazar gece yarısından önce (TSİ) hâlâ bir önceki hafta tamamlanmış son haftadır.
    s2, _ = HK.gecen_hafta(dt.datetime(2026, 12, 13, 20, 59, tzinfo=UTC))
    assert s2.date() == dt.date(2026, 11, 30)


def test_kelly_counts_each_match_selection_once_and_skips_no_edge():
    picks = [{"id": "x", "secim": "MS 1", "oran": 2.3, "adil_p": 0.55, "kickoff_utc": "2026-12-08T18:00:00+00:00",
              "kar": 1.3, "tuttu": True},
             {"id": "y", "secim": "MS 1", "oran": 1.5, "adil_p": 0.5, "kickoff_utc": "2026-12-08T18:00:00+00:00",
              "kar": -1.0, "tuttu": False},
             {"id": "z", "secim": "MS 1", "oran": 2.3, "adil_p": 0.55, "kickoff_utc": "2026-12-08T18:00:00+00:00",
              "kar": -1.0, "tuttu": False, "lig_disi": True}]
    out = HK.kelly_ekle(picks)
    full = (0.55 * 2.3 - 1) / 1.3  # ham Kelly, tavan yok (kural dosyası nötr)
    assert abs(out[0]["kelly_pay"] - full) < 1e-3 and abs(out[0]["kelly_kar"] - out[0]["kelly_pay"] * 1.3) < 1e-9
    assert out[1]["kelly_pay"] == 0.0 and out[1]["kelly_kar"] == 0.0
    assert out[2]["kelly_pay"] == 0.0  # dışlanan lig oynanmaz
    o = HK.ozet(out)
    assert o["kelly_bahis"] == 1 and abs(o["kelly_getiri"] - 1.3) < 1e-9
    assert len(HK.tekil([{"id": "a", "secim": "MS 1", "kayit_utc": "2"}, {"id": "a", "secim": "MS 1",
                                                                       "kayit_utc": "1", "tur": "ilk"}])) == 1


def test_render_week_sections(tmp_path):
    led = _ledger(tmp_path)
    s, e = HK.gecen_hafta(MON)
    text = HK.render(HK.veri(led), s, e, MON)
    assert text.startswith("# Haftalık karne\n\nÜretildi: 2026-12-14 06:00 TSİ\n")
    assert "Kapsam: 7 Aralık 2026 pazartesi – 13 Aralık 2026 pazar" in text
    assert "|" not in text  # tablo yok
    assert "- Kayıtlı maç: 3; sonucu doğrulanan 2, sonuç bekleyen ya da ESPN'de bulunamayan 1." in text
    week = text.split("## Bu hafta: değerli seçimler")[1].split("##")[0]
    # a (MS 1 tuttu, deger+motor_deger tek), b MS 1 kaybetti, b İY 1 kaybetti (yarı), c bekliyor; d ve e girmez.
    assert "- Seçim: 4; sonuçlanan 3: 1 kazanan, 2 kaybeden; sonuç bekleyen 1." in week
    assert "kâr −0,70 birim" in week  # +1,3 − 1 − 1
    assert "Çeyrek Kelly: 4 bahis, sonuçlanan 3" in week
    assert "CLV'si pozitif seçim oranı" in week
    motor = text.split("## Motor dökümü")[1].split("##")[0]
    assert "Kapanış Motoru (değerli seçim): 1 seçim, 1 sonuçlandı" in motor
    pas = text.split("## Pas tercihleri")[1].split("##")[0]
    assert "Maç başına en güvenli tercih: 1 seçim, 1 sonuçlandı" in pas
    assert "Yarı Motoru (İY, İY/MS değerli seçim): 1 seçim, 1 sonuçlandı (0 tuttu, 1 kaybetti)" in motor
    assert "CLV yok" in motor.split("Yarı Motoru")[1].split("\n")[0]
    assert "İlk motor" in motor and "ölçülmüyor" in motor
    uy = text.split("## Nesine gecikme uyarıları")[1].split("##")[0]
    assert "- Uyarı: 2; deftere eşlenemeyen (ölçülemeyen) 1." in uy
    assert "1 seçim, 1 sonuçlandı (0 tuttu, 1 kaybetti)" in uy
    lig = text.split("## Lig karnesi")[1].split("##")[0]
    assert "En iyi:" in lig and "Dışlanan lig: yok" in lig
    tum = text.split("## Başlangıçtan bugüne")[1].split("##")[0]
    assert "- Seçim: 6;" in tum  # + d (bekliyor) + e
    assert "Henüz karar için erken" in text.split("## Yorum")[1]


def test_empty_week_and_missing_ledger_do_not_invent(tmp_path):
    s, e = HK.gecen_hafta(MON)
    text = HK.render(HK.veri(IK.Ledger(tmp_path / "yok")), s, e, MON)
    assert "Bu hafta ileri kayıtta maç yok" in text and "- Değerli seçim yok." in text
    assert "- Uyarı yok." in text and "kâr" not in text.split("## Yorum")[0].split("## Başlangıçtan")[1]


def test_yorum_reflects_evidence():
    base = {"sonuclanan": 10}
    assert HK._yorum({"clv_n": 50, "clv": 0.05, "clv_ci": 0.02}, base).startswith("Henüz karar için erken")
    assert "yeniyor" in HK._yorum({"clv_n": 300, "clv": 0.03, "clv_ci": 0.01}, base)
    assert "kaybediyor" in HK._yorum({"clv_n": 300, "clv": -0.03, "clv_ci": 0.01}, base)
    assert "ayırt edilemiyor" in HK._yorum({"clv_n": 300, "clv": 0.01, "clv_ci": 0.02}, base)


def test_yaz_ignores_timestamp_only_changes(tmp_path):
    led, out = _ledger(tmp_path), tmp_path / "HAFTALIK.md"
    assert HK.yaz(led, out, MON)
    first = out.read_text(encoding="utf-8")
    assert not HK.yaz(led, out, MON + dt.timedelta(hours=1))
    assert out.read_text(encoding="utf-8") == first
    assert HK.yaz(led, out, MON + dt.timedelta(days=7))  # yeni hafta: yeni kapsam


def test_script_writes_given_path(tmp_path):
    spec = importlib.util.spec_from_file_location("haftalik_karne_script", ROOT / "scripts" / "haftalik_karne.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)  # type: ignore[union-attr]
    _ledger(tmp_path)
    out = tmp_path / "r" / "HAFTALIK.md"
    assert mod.main(["--defter", str(tmp_path / "defter"), "--cikti", str(out), "--simdi", "2026-12-14T03:00Z"]) == 0
    assert "Kapsam: 7 Aralık 2026" in out.read_text(encoding="utf-8")
    assert mod.DEFAULT_OUT == ROOT / "reports" / "ileri_kayit" / "HAFTALIK.md"


def test_workflow_schedule_and_backup():
    wf = (ROOT / ".github" / "workflows" / "haftalik-karne.yml").read_text(encoding="utf-8")
    assert 'cron: "41 2 * * 1"' in wf and "workflow_dispatch:" in wf and "group: haftalik-karne" in wf
    assert "python scripts/haftalik_karne.py" in wf and "git add reports/ileri_kayit/HAFTALIK.md" in wf
    spec = importlib.util.spec_from_file_location("cron_yedek", ROOT / "scripts" / "cron_yedek.py")
    cy = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cy)  # type: ignore[union-attr]
    gun, saat, dakika = cy.HAFTALIK["haftalik-karne.yml"]
    # Yedek, pazar gece yarısından (21:00 UTC) sonra ve 05:00 UTC'den (08:00 TSİ) en az 2 saat önce devreye girer.
    assert gun == 0 and 0 <= saat * 60 + dakika <= 3 * 60
    assert json.dumps(cy.HAFTALIK)  # düz veri
