"""Masaüstü uygulamasının kendiliğinden yaptığı işler: git güncelleme (geçici depolarla), önceden hazırlama, öncelik,
ilk 11, kadın kuralı, geçmiş, ayarlar, paralel logo indirme. Ağa çıkmaz; zaman ve motor sahtelenir."""

from __future__ import annotations

import datetime as dt
import json
import subprocess
import threading
import time
from pathlib import Path

import pytest

from quantfoot.uygulama import karne, kopru, motor, otomatik, yollar
from quantfoot.uygulama.logolar import Logolar

NOW = dt.datetime(2026, 12, 19, 9, 0, tzinfo=dt.timezone.utc)
PNG = b"\x89PNG\r\n\x1a\n" + b"0" * 32


@pytest.fixture(autouse=True)
def yerel_durum(tmp_path, monkeypatch):
    monkeypatch.setenv("FUTBOL_DEHASI_VERI", str(tmp_path / "durum"))
    monkeypatch.setenv("FUTBOL_DEHASI_BASLANGIC", str(tmp_path / "baslangic"))
    monkeypatch.setenv("QF_WEB_RESEARCH", "0")
    monkeypatch.setattr(karne, "tablo", lambda: {})  # yeni veri gelince arka planda gerçek defter hesaplanmasın


class SahtePencere:
    def __init__(self) -> None:
        self.olaylar: list[str] = []

    def evaluate_js(self, kod: str) -> None:
        self.olaylar.append(kod)

    def adlar(self) -> list[str]:
        return [k.split("window.uyg.olay(")[1].split(",")[0].strip('"') for k in self.olaylar]


# ------------------------------------------------------------------------------------------------ git
def _git(cwd: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


@pytest.fixture
def depolar(tmp_path, monkeypatch):
    """origin (çıplak), bot (GitHub otomasyonu gibi iter) ve uygulamanın çalıştığı klon."""
    origin, bot, uyg = tmp_path / "origin.git", tmp_path / "bot", tmp_path / "uyg"
    _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(origin))
    _git(tmp_path, "clone", "-q", str(origin), str(bot))
    for d in (bot,):
        _git(d, "config", "user.email", "t@t")
        _git(d, "config", "user.name", "t")
    (bot / "veri.txt").write_text("1\n", encoding="utf-8")
    _git(bot, "add", "veri.txt")
    _git(bot, "commit", "-q", "-m", "ilk")
    _git(bot, "push", "-q", "origin", "HEAD:main")
    _git(tmp_path, "clone", "-q", str(origin), str(uyg))
    monkeypatch.setattr(yollar, "depo_koku", lambda: uyg)
    return origin, bot, uyg


def _bot_iter(bot: Path, icerik: str) -> None:
    (bot / "veri.txt").write_text(icerik, encoding="utf-8")
    _git(bot, "commit", "-q", "-am", "data(oran-tazele)")
    _git(bot, "push", "-q", "origin", "HEAD:main")


def _api_hesapsiz(monkeypatch) -> tuple[kopru.Api, list[str], SahtePencere]:
    api = kopru.Api(simdi=lambda: NOW, ag=False)
    hesaplanan: list[str] = []

    def sahte_hesap(day, now=None, **kw):
        hesaplanan.append(day.isoformat())
        return {"gun": day.isoformat(), "maclar": [], "hazirlanma_utc": NOW.isoformat(), "yeni": True}

    monkeypatch.setattr(motor, "gun_listesi", sahte_hesap)
    pencere = SahtePencere()
    api._baglan(pencere)
    return api, hesaplanan, pencere


def test_yeni_commit_cekilir_liste_onbellegi_gecersiz_ve_yeniden_hesaplanir(depolar, monkeypatch):
    _, bot, uyg = depolar
    api, hesaplanan, pencere = _api_hesapsiz(monkeypatch)
    onbellek = yollar.alt_klasor("liste") / "2026-12-19.json"
    onbellek.write_text("{}", encoding="utf-8")

    r = api._guncelleme_turu("acilis")
    assert r["durum"] == "guncel" and r["yeni"] is False and onbellek.is_file() and hesaplanan == []

    _bot_iter(bot, "2\n")
    r = api._guncelleme_turu("periyodik")
    assert r["durum"] == "guncel" and r["yeni"] is True
    assert (uyg / "veri.txt").read_text(encoding="utf-8") == "2\n"
    assert json.loads(onbellek.read_text(encoding="utf-8"))["yeni"] is True  # eski liste yeni veriyle değişti
    assert hesaplanan == ["2026-12-19", "2026-12-20"]
    assert pencere.adlar().count("liste") == 2 and "durum" in pencere.adlar()
    d = api.otomatik_durum()
    assert d["durum"] == "guncel" and d["kontrol_utc"] == NOW.isoformat(timespec="seconds") and d["veri_utc"]


def test_yerel_degisiklikte_pull_yapilmaz(depolar, monkeypatch):
    _, bot, uyg = depolar
    api, hesaplanan, _ = _api_hesapsiz(monkeypatch)
    _bot_iter(bot, "2\n")
    (uyg / "veri.txt").write_text("elle\n", encoding="utf-8")
    once = _git(uyg, "rev-parse", "HEAD")
    r = api._guncelleme_turu("periyodik")
    assert r["durum"] == "yerel" and "yerel değişiklik" in r["mesaj"]
    assert _git(uyg, "rev-parse", "HEAD") == once and hesaplanan == []
    assert api.yenile()["tamam"] is False


def _fiyat_it(bot: Path, uretim: str) -> None:
    p = bot / "data" / "global_odds" / "latest" / "references.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps({"generated_utc": uretim, "references": []}), encoding="utf-8")
    _git(bot, "add", "-A")
    _git(bot, "commit", "-q", "-m", "data(oran-tazele)")
    _git(bot, "push", "-q", "origin", "HEAD:main")


@pytest.mark.parametrize("yerel", ["commit", "degisiklik"])
def test_gonderilmemis_is_varken_fiyat_ayrica_okunur_dala_dokunulmaz(depolar, monkeypatch, yerel):
    _, bot, uyg = depolar
    api, hesaplanan, _ = _api_hesapsiz(monkeypatch)
    _fiyat_it(bot, "2026-12-19T08:00:00+00:00")
    assert api._guncelleme_turu("acilis")["durum"] == "guncel"
    (uyg / "veri.txt").write_text("elle\n", encoding="utf-8")
    if yerel == "commit":
        _git(uyg, "-c", "user.email=t@t", "-c", "user.name=t", "commit", "-q", "-am", "henüz gönderilmedi")
    once = _git(uyg, "rev-parse", "HEAD")
    _fiyat_it(bot, "2026-12-19T08:30:00+00:00")
    hesaplanan.clear()

    r = api._guncelleme_turu("periyodik")
    assert r["durum"] == ("ayrisma" if yerel == "commit" else "yerel") and r["yeni"] and r["fiyat_ayri"]
    assert _git(uyg, "rev-parse", "HEAD") == once and (uyg / "veri.txt").read_text(encoding="utf-8") == "elle\n"
    assert motor.referanslar()["generated_utc"] == "2026-12-19T08:30:00+00:00" and hesaplanan
    assert motor.yeni_ctx(NOW.date(), NOW).args.referans == str(motor.referans_yolu())
    assert api._guncelleme_turu("periyodik")["yeni"] is False  # aynı fiyat yeniden hesaplatmaz

    # İş gönderilince (ya da geri alınınca) dal yeniden ilerler, ayrı kopya silinir.
    _git(uyg, "reset", "-q", "--hard", "origin/main")
    _fiyat_it(bot, "2026-12-19T09:00:00+00:00")
    assert api._guncelleme_turu("periyodik")["durum"] == "guncel"
    assert not yollar.uzak_veri_klasoru().exists()


def test_durum_gunu_tasir_gun_donunce_degisir():
    an = {"t": dt.datetime(2026, 12, 23, 20, 59, tzinfo=dt.timezone.utc)}
    api = kopru.Api(simdi=lambda: an["t"], ag=False)
    assert api.otomatik_durum()["bugun"] == "2026-12-23"
    an["t"] += dt.timedelta(minutes=1)
    assert (api.otomatik_durum()["bugun"], api.otomatik_durum()["yarin"]) == ("2026-12-24", "2026-12-25")


@pytest.mark.parametrize("metin, kesin", [("Açıklanan ilk 11 (ESPN, 10:00 UTC kontrol): A | B", True),
                                          ("Galatasaray'ın muhtemel ilk 11'i: Uğurcan; ...", False), ("", False)])
def test_haberdeki_muhtemel_11_kesin_sayilmaz(metin, kesin):
    satir = {"anahtar": "x", "baslama_utc": (NOW + dt.timedelta(minutes=60)).isoformat()}
    sonuc = {"arastirma": {"basliklar": [{"anahtar": "muhtemel_11", "metin": metin}]}}
    kayit = otomatik.hazir_yaz(satir, sonuc, NOW - dt.timedelta(minutes=20), False)
    assert kayit["ilk11"] is kesin and otomatik.hazir_gecerli(kayit, satir, NOW, False) is kesin


def test_ag_hatasinda_cevrimdisi_ve_yerel_veriyle_devam(depolar, monkeypatch, tmp_path):
    _, _, uyg = depolar
    _git(uyg, "remote", "set-url", "origin", str(tmp_path / "yok.git"))
    api, hesaplanan, _ = _api_hesapsiz(monkeypatch)
    r = api._guncelleme_turu("acilis")
    d = api.otomatik_durum()
    assert r["durum"] == "cevrimdisi" and d["durum"] == "cevrimdisi" and d["kontrol_utc"] is None
    assert d["veri_utc"] and hesaplanan == []


def test_ayni_anda_tek_git_islemi(depolar, monkeypatch):
    _, _, uyg = depolar
    git = otomatik.Git(uyg)
    cagrilar = []
    monkeypatch.setattr(otomatik.subprocess, "run", lambda *a, **k: cagrilar.append(a) or pytest.fail("git çalışmamalı"))
    with git.kilit:
        assert git.guncelle()["durum"] == "mesgul"
    assert cagrilar == []


def test_kontrol_zamani_acilis_periyodik_uyanis():
    assert otomatik.kontrol_zamani(None, 0, 0, 900) == "acilis"
    assert otomatik.kontrol_zamani(1000, 1000, 1030, 900) is None
    assert otomatik.kontrol_zamani(1000, 1870, 1900, 900) == "periyodik"
    assert otomatik.kontrol_zamani(1000, 1030, 1030 + 3600, 900) == "uyanis"  # 30 sn'lik bekleme bir saat sürdü


# ------------------------------------------------------------------------------------------------ önceden hazırlama
def _satir(anahtar, ev, dep, saat_utc, lig_kodu=None, lig="Diğer ligler", gol=True, ms=(0.5, 0.3, 0.2)):
    ko = NOW.replace(hour=saat_utc)
    return {"anahtar": anahtar, "gun": "2026-12-19", "saat": f"{saat_utc + 3:02d}:00", "baslama_utc": ko.isoformat(),
            "ev": ev, "dep": dep, "lig": lig, "lig_kodu": lig_kodu, "ms": list(ms), "ust25": 0.5 if gol else None,
            "kg": 0.5 if gol else None, "gol_fiyati": gol, "kaynak": "Pinnacle (test)", "eski_fiyat": False}


SATIRLAR = [
    _satir("a", "Alfa Kent", "Beta Spor", 11, gol=False),
    _satir("b", "Galatasaray", "Konyaspor", 13, lig_kodu="T1", lig="Süper Lig"),
    _satir("c", "Gama United", "Delta Rovers", 12),
    _satir("k", "Arsenal Women", "Chelsea Women", 11, lig="WSL"),
    dict(_satir("z", "Zeta FC", "Eta FC", 20), baslama_utc="2026-12-21T20:00:00+00:00"),  # 24 saatlik pencerenin dışında
]


def test_oncelik_sirasi_buyuk_lig_ve_gol_fiyati_once_kadin_ve_pencere_disi_yok():
    sira = [s["anahtar"] for s in otomatik.oncelik_sirasi(SATIRLAR, NOW)]
    assert sira == ["b", "c", "a"]
    markali = otomatik.oncelik_sirasi(SATIRLAR, NOW, markada_var=lambda ad: ad == "Alfa Kent")
    assert [s["anahtar"] for s in markali][:2] == ["b", "a"]


def test_uzak_mac_sona_kalir_ve_fiyat_degisince_arka_planda_yenilenmez():
    uzak = _satir("u", "Galatasaray", "Konyaspor", 20, lig_kodu="T1", lig="Süper Lig")
    assert [s["anahtar"] for s in otomatik.oncelik_sirasi([uzak, *SATIRLAR], NOW)] == ["b", "c", "a", "u"]
    kayit = {"hazirlanma_utc": NOW.isoformat(), "surum": "eski"}
    assert otomatik.uzak_yeterli(kayit, uzak, NOW + dt.timedelta(hours=1))
    assert not otomatik.uzak_yeterli(None, uzak, NOW)
    assert not otomatik.uzak_yeterli(kayit, SATIRLAR[0], NOW)  # yakın maç her değişiklikte yenilenir
    eski = {"hazirlanma_utc": (NOW - dt.timedelta(hours=7)).isoformat()}
    assert not otomatik.uzak_yeterli(eski, uzak, NOW)


@pytest.fixture
def hazirlik(tmp_path, monkeypatch):
    """Listesi dosyada hazır bir Api; motor sahte, ilk 11 durumu elle değiştirilebilir."""
    api = kopru.Api(simdi=lambda: NOW, ag=False)
    api._logolar = Logolar(tmp_path / "marka", onbellek=tmp_path / "logo", indirici=lambda u: None)
    pencere = SahtePencere()
    api._baglan(pencere)
    yollar.json_yaz(api._liste_yolu("2026-12-19"), {"gun": "2026-12-19", "maclar": SATIRLAR})
    yollar.json_yaz(api._liste_yolu("2026-12-20"), {"gun": "2026-12-20", "maclar": []})
    ilk11 = {"var": False}
    monkeypatch.setattr(otomatik, "ilk11_var", lambda ev, dep, ko: ilk11["var"])
    calisan: list[str] = []

    def sahte_analiz(day, anahtar, now=None, **kw):
        s = next(x for x in SATIRLAR if x["anahtar"] == anahtar)
        assert motor.kapsam_nedeni(s["ev"], s["dep"], s["lig"]) is None, "kadın maçı motora girmemeli"
        calisan.append(anahtar)
        return {"tur": "fiyatli", "motor": "Kapanış + Yarı Motoru", "ana": {"MS 1": 0.5},
                "mac": {"gun": s["gun"], "ev": s["ev"], "dep": s["dep"], "anahtar": anahtar},
                "arastirma": {"basliklar": []}, "olusturma_utc": (now or NOW).isoformat(timespec="seconds")}

    monkeypatch.setattr(motor, "fiyatli_analiz", sahte_analiz)
    return api, calisan, ilk11, pencere


def test_hazirlik_sirali_kadin_maci_yok_gecmise_yazmaz(hazirlik):
    api, calisan, _, pencere = hazirlik
    assert api._hazirlik_turu(bekleme=0) == 3
    assert calisan == ["b", "c", "a"] and "k" not in calisan
    assert api.gecmis() == []
    assert set(api.hazir_anahtarlar("2026-12-19")) == {"a", "b", "c"}
    assert pencere.adlar().count("hazir") == 3
    assert api._hazirlik_turu(bekleme=0) == 0 and len(calisan) == 3  # önbellek geçerli: yeniden yapılmaz


def test_hazir_analiz_tiklaninca_aninda_acilir_ve_gecmise_yazilir(hazirlik):
    api, calisan, _, _ = hazirlik
    api._hazirlik_turu(bekleme=0)
    kimlik = api.mac_analizi("2026-12-19", "b")
    d = api.is_durumu(kimlik)
    assert d["durum"] == "tamam" and d["hazirdi"] is True and d["sonuc"]["mac"]["ev"] == "Galatasaray"
    assert len(calisan) == 3
    assert [g["ev"] for g in api.gecmis()] == ["Galatasaray"]


def test_ilk11_gelince_mac_yeniden_analiz_edilir(hazirlik):
    api, calisan, ilk11, _ = hazirlik
    api._hazirlik_turu(bekleme=0)
    ilk11["var"] = True
    assert api._hazirlik_turu(bekleme=0) == 3
    assert calisan[3:] == ["b", "c", "a"]
    assert all(otomatik.hazir_oku(k)["ilk11"] for k in "abc")


def test_ilk11_yaklasirken_espn_icin_yeniden_bakilir(hazirlik):
    api, calisan, _, _ = hazirlik
    s = SATIRLAR[0]  # 11:00 UTC
    eski = NOW - dt.timedelta(minutes=20)
    otomatik.hazir_yaz(s, {"mac": {}, "arastirma": {"basliklar": []}}, eski, False)
    yakin = dt.datetime.fromisoformat(s["baslama_utc"]) - dt.timedelta(minutes=70)
    assert otomatik.hazir_gecerli(otomatik.hazir_oku("a"), s, eski + dt.timedelta(minutes=5), False)
    assert not otomatik.hazir_gecerli(otomatik.hazir_oku("a"), s, yakin, False)


def test_fiyat_degisince_hazir_analiz_eskir(hazirlik):
    api, _, _, _ = hazirlik
    api._hazirlik_turu(bekleme=0)
    yeni = [dict(x, ms=[0.6, 0.25, 0.15]) if x["anahtar"] == "b" else x for x in SATIRLAR]
    yollar.json_yaz(api._liste_yolu("2026-12-19"), {"gun": "2026-12-19", "maclar": yeni})
    assert set(api.hazir_anahtarlar("2026-12-19")) == {"a", "c"}


def test_kullanici_isi_hazirligin_onune_gecer(hazirlik):
    api, calisan, _, _ = hazirlik
    api._kullanici_isi = 1
    t = threading.Thread(target=api._hazirlik_turu, kwargs={"bekleme": 0})
    t.start()
    time.sleep(0.5)
    assert calisan == []
    api._kullanici_isi = 0
    t.join(5)
    assert calisan == ["b", "c", "a"]


def test_oto_arastirma_kapaliyken_hazirlik_yok(hazirlik):
    api, calisan, _, _ = hazirlik
    assert api.ayar_degistir("oto_arastirma", False)["oto_arastirma"] is False
    assert api._hazirlik_turu(bekleme=0) == 0 and calisan == []


# ------------------------------------------------------------------------------------------------ ayarlar
def test_ayarlar_varsayilan_ve_windows_ile_baslat(monkeypatch, tmp_path):
    api = kopru.Api(simdi=lambda: NOW, ag=False)
    a = api.ayarlar_al()
    assert a["guncelleme_dk"] == 15 and a["oto_arastirma"] is True and a["windows_baslat"] is False
    assert Path(a["durum_klasoru"]) == tmp_path / "durum"
    monkeypatch.setattr(otomatik, "_kisayol_olustur", lambda lnk: lnk.write_bytes(b"lnk"))
    assert api.ayar_degistir("windows_baslat", True)["windows_baslat"] is True
    assert (tmp_path / "baslangic" / otomatik.KISAYOL_ADI).is_file()
    assert api.ayar_degistir("windows_baslat", False)["windows_baslat"] is False
    assert not (tmp_path / "baslangic" / otomatik.KISAYOL_ADI).exists()
    assert api.ayar_degistir("guncelleme_dk", 7)["tamam"] is False
    assert api.ayar_degistir("guncelleme_dk", 30)["guncelleme_dk"] == 30
    assert json.loads((tmp_path / "durum" / "ayarlar.json").read_text(encoding="utf-8"))["guncelleme_dk"] == 30


def test_otomasyon_ozeti_son_calisma():
    runs = [{"name": "oran-tazele", "status": "completed", "conclusion": "success", "updated_at": "2026-12-19T09:54Z"},
            {"name": "oran-tazele", "status": "completed", "conclusion": "failure", "updated_at": "2026-12-19T09:20Z"},
            {"name": "ci-tests", "status": "completed", "conclusion": "success"},
            {"name": "ilk11-guncelle", "status": "in_progress", "conclusion": None}]
    ozet = otomatik.otomasyon_ozeti(runs)
    assert [(o["ad"], o["sonuc"]) for o in ozet] == [("oran-tazele", "success"), ("ilk11-guncelle", None)]


# ------------------------------------------------------------------------------------------------ logolar
def test_logolar_paralel_indirilir_marka_ve_onbellek_atlanir(tmp_path):
    marka = tmp_path / "marka"
    (marka / "logolar" / "takim").mkdir(parents=True)
    (marka / "logolar" / "takim" / "galatasaray.png").write_bytes(PNG)
    indirilen = []

    def yavas(url):
        time.sleep(0.2)
        indirilen.append(url)
        return PNG

    lg = Logolar(marka, onbellek=tmp_path / "onbellek", indirici=yavas)
    ciftler = [(f"Takim {i}", f"https://a.espncdn.com/i/teamlogos/soccer/500/{i}.png") for i in range(12)]
    ciftler += [("Galatasaray", "https://a.espncdn.com/i/teamlogos/soccer/500/432.png"), ("Kotu", "https://x.com/a.png")]
    olcum = lg.onceden_indir(ciftler, es=6)
    assert olcum["aday"] == 12 and olcum["indirilen"] == 12 and len(indirilen) == 12
    assert olcum["sn"] < 1.5  # sıralı olsa 12 x 0,2 = 2,4 sn
    assert lg.onceden_indir(ciftler, es=6)["aday"] == 0


# ------------------------------------------------------------------------------------------------ hata mesajları
def test_ham_python_hatasi_gosterilmez_gunluge_yazilir(tmp_path, monkeypatch):
    api = kopru.Api(simdi=lambda: NOW, ag=False)

    def patla(*a, **k):
        raise KeyError("ic_anahtar")

    monkeypatch.setattr(motor, "gun_listesi", patla)
    veri = api.gunun_listesi("2026-12-19")
    assert veri["maclar"] == [] and "KeyError" not in veri["hata"] and "gunluk.txt" in veri["hata"]
    gunluk = (tmp_path / "durum" / "gunluk.txt").read_text(encoding="utf-8")
    assert "Liste hazırlanamadı" in gunluk and "KeyError" in gunluk
    msg = yollar.anlasilir_hata(LookupError("Maç güncel fiyat listesinde yok."), "Analiz")
    assert msg == "Maç güncel fiyat listesinde yok."


# ------------------------------------------------------------------------------------------------ yeni kodla yeniden açılma
def _kod_iter(bot: Path) -> None:
    (bot / "src").mkdir(exist_ok=True)
    (bot / "src" / "kod.py").write_text("yeni = 1\n", encoding="utf-8")
    _git(bot, "add", "src")
    _git(bot, "commit", "-q", "-m", "feat")
    _git(bot, "push", "-q", "origin", "HEAD:main")


@pytest.fixture
def acilabilir(depolar, monkeypatch):
    _, bot, _ = depolar
    api, hesaplanan, pencere = _api_hesapsiz(monkeypatch)
    pencere.kapandi = 0
    pencere.destroy = lambda: setattr(pencere, "kapandi", pencere.kapandi + 1)
    monkeypatch.setattr(otomatik, "kod_calisir", lambda: True)
    monkeypatch.setattr(otomatik, "bosta_sn", lambda: 0.0)
    api._kod_sha = api._git_al().bas()
    return bot, api, hesaplanan, pencere


def test_yalniz_veri_gelince_uygulama_yeniden_acilmaz(acilabilir):
    bot, api, hesaplanan, pencere = acilabilir
    _bot_iter(bot, "2\n")
    api._guncelleme_turu("acilis")
    assert not api._kod_bekliyor and not api._yeniden_ac and pencere.kapandi == 0 and len(hesaplanan) == 2


def test_acilista_yeni_kod_gelince_liste_hesaplanmadan_yeniden_acilir(acilabilir):
    bot, api, hesaplanan, pencere = acilabilir
    _kod_iter(bot)
    api._guncelleme_turu("acilis")
    assert api._yeniden_ac and pencere.kapandi == 1 and hesaplanan == []


def test_acik_uygulama_bilgisayar_bosta_ve_analiz_yokken_yeniden_acilir(acilabilir, monkeypatch):
    bot, api, hesaplanan, pencere = acilabilir
    _kod_iter(bot)
    api._guncelleme_turu("aralik")
    assert "Yeni sürüm indi" in api.otomatik_durum()["mesaj"] and len(hesaplanan) == 2
    _bot_iter(bot, "3\n")  # ardından gelen veri commit'i bekleyen kodu unutturmaz
    api._guncelleme_turu("aralik")
    assert api._kod_bekliyor and not api._acilma_vakti(None) and pencere.kapandi == 0
    monkeypatch.setattr(otomatik, "bosta_sn", lambda: otomatik.BOSTA_SN + 1.0)
    api._kullanici_isi = 1
    assert not api._acilma_vakti(None) and not api._acilma_vakti("acilis")
    api._kullanici_isi = 0
    assert api._acilma_vakti(None)


def test_bozuk_surum_acik_uygulamayi_kapatmaz(acilabilir, monkeypatch):
    bot, api, hesaplanan, pencere = acilabilir
    monkeypatch.setattr(otomatik, "kod_calisir", lambda: False)
    _kod_iter(bot)
    api._guncelleme_turu("acilis")
    assert pencere.kapandi == 0 and not api._yeniden_ac and not api._kod_bekliyor and len(hesaplanan) == 2
    assert "eski sürümle" in api.otomatik_durum()["mesaj"]


def test_yeniden_baslatmada_once_tek_ornek_kilidi_birakilir(monkeypatch):
    from types import SimpleNamespace

    from quantfoot.uygulama import pencere as pencere_mod

    olaylar = []
    k32 = SimpleNamespace(CloseHandle=lambda t: olaylar.append(("kapat", t)))
    monkeypatch.setattr(pencere_mod, "ctypes", SimpleNamespace(windll=SimpleNamespace(kernel32=k32)))
    monkeypatch.setattr(pencere_mod.subprocess, "Popen", lambda a, **k: olaylar.append(("ac", Path(a[1]).name)))
    monkeypatch.setattr(pencere_mod, "_tutamak", 7)
    pencere_mod.yeniden_baslat()
    assert olaylar == [("kapat", 7), ("ac", "uygulama_baslat.pyw")] and pencere_mod._tutamak is None


def test_bosta_suresi_okunur():
    assert otomatik.bosta_sn() >= 0
