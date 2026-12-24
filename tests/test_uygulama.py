"""Masaüstü uygulaması: köprü (Api) ve motor yolu; ağsız, depo verisi yerinde kullanılır."""

from __future__ import annotations

import datetime as dt
import json
import subprocess
import sys
import time
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import gunun_maclari as gm  # noqa: E402
from quantfoot.uygulama import kopru, motor, otomatik  # noqa: E402
from quantfoot.uygulama.logolar import Logolar  # noqa: E402

NOW = dt.datetime(2026, 12, 19, 9, 0, tzinfo=dt.timezone.utc)
GUN = dt.date(2026, 12, 19)
PNG = b"\x89PNG\r\n\x1a\n" + b"0" * 32


@pytest.fixture(autouse=True)
def yerel_durum(tmp_path, monkeypatch):
    monkeypatch.setenv("FUTBOL_DEHASI_VERI", str(tmp_path / "durum"))
    monkeypatch.setenv("QF_WEB_RESEARCH", "0")


def _ref(home, away, league, saat, x12, ou=None):
    ko = dt.datetime.combine(GUN, dt.time(saat), tzinfo=gm.TSI).astimezone(dt.timezone.utc)
    r = {"source": "Pinnacle (test)", "league": league, "home": home, "away": away,
         "kickoff_utc": ko.isoformat(), "fetched_utc": (NOW - dt.timedelta(hours=1)).isoformat(), "x12": x12}
    if ou:
        r["ou"] = [2.5, ou]
    return r


@pytest.fixture
def referans(tmp_path):
    path = tmp_path / "references.json"
    path.write_text(json.dumps({"generated_utc": NOW.isoformat(), "references": [
        _ref("Konyaspor", "Eyupspor", "T1", 17, [1.36, 5.6, 13.0], [1.85, 2.05]),
        _ref("Arsenal Women", "Chelsea Women", "WSL", 18, [2.1, 3.5, 3.4], [1.9, 1.95]),
    ]}), encoding="utf-8")
    return path


def _gm_tam(referans: Path) -> dict[str, gm.Match]:
    """gunun_maclari'nın kendi akışı (aynı adımlar, aynı sıra): karşılaştırma tabanı."""
    ctx = motor.yeni_ctx(GUN, NOW, referans)
    gm.run_stages(ctx, [s for s in gm.STAGES if s[0] in ("mac_listesi", "kapanis", "yari")], lambda *_: None)
    return {m.key: m for m in ctx.matches}


# ------------------------------------------------------------------------------------------------ kadın kuralı
@pytest.mark.parametrize("ev, dep", [("Arsenal Women", "Chelsea Women"), ("Barcelona Femenino", "Real Madrid Femenino"),
                                     ("Galatasaray Kadın", "Fenerbahçe Kadın")])
def test_yazilan_kadin_maci_reddedilir_motor_calismaz(ev, dep, monkeypatch):
    monkeypatch.setattr(motor, "fiyatli_analiz", lambda *a, **k: pytest.fail("motor çalışmamalı"))
    monkeypatch.setattr(motor, "ilk_motor_analiz", lambda *a, **k: pytest.fail("motor çalışmamalı"))
    api = kopru.Api(simdi=lambda: NOW, ag=False)
    assert api.kapsam_denetle(ev, dep)["uygun"] is False
    kimlik = api.elle_analiz(ev, dep)
    for _ in range(200):
        d = api.is_durumu(kimlik)
        if d["durum"] != "calisiyor":
            break
        time.sleep(0.02)
    assert d["durum"] == "reddedildi" and d["kapsam_disi"] is True
    assert "Kadın futbolu" in d["hata"]
    assert api.gecmis() == []


def test_dogrulanamayan_mac_analiz_edilmez():
    with pytest.raises(motor.KapsamDisi, match="doğrulanamadığı"):
        motor.elle_analiz("Qwxyz United", "Zzyq Rovers", NOW, ag=False,
                          referans=ROOT / "tests" / "_olmayan_referans.json")


# ------------------------------------------------------------------------------------------------ motor eşitliği
def test_liste_kadin_macini_atlar_ve_olasiliklar_gunun_maclari_ile_ayni(referans):
    liste = motor.gun_listesi(GUN, NOW, referans=referans, espn=False)
    adlar = [(r["ev"], r["dep"]) for r in liste["maclar"]]
    assert ("Konyaspor", "Eyupspor") in adlar
    assert not any("Women" in ev or "Women" in dep for ev, dep in adlar)
    tam = _gm_tam(referans)
    for r in liste["maclar"]:
        m = tam[r["anahtar"]]
        assert r["ms"] == [motor.yuzde(m.kapanis[k]) for k in ("MS 1", "MS X", "MS 2")]
        assert r["ust25"] == motor.yuzde(m.kapanis["2.5 Üst"])


def test_ayni_saatte_iki_macta_gorunen_takim_isaretlenir():
    def satir(ev, dep, saat):
        return {"ev": ev, "dep": dep, "baslama_utc": f"2026-12-24T{saat}:00+00:00"}

    satirlar = [satir("Baku Sporting", "Cabrayil", "11:00"), satir("Baku Sporting", "Ganjabasar", "11:00"),
                satir("Cabrayil", "Zira", "15:00")]
    motor._cakisma_isaretle(satirlar)
    assert [r["cakisma"] for r in satirlar] == ["Baku Sporting - Ganjabasar", "Baku Sporting - Cabrayil", None]


def test_fiyatli_analiz_gunun_maclari_ile_ayni(referans):
    tam = _gm_tam(referans)
    anahtar = next(k for k, m in tam.items() if m.home == "Konyaspor")
    s = motor.fiyatli_analiz(GUN, anahtar, NOW, referans=referans, ag=False)
    m = tam[anahtar]
    assert s["motor"] == "Kapanış + Yarı Motoru"
    for k in ("MS 1", "MS X", "MS 2", "2.5 Üst", "KG Var"):
        assert s["ana"][k] == motor.yuzde(m.kapanis[k]), k
    iy = {o["ad"]: o["p"] for a in s["aileler"] for o in a["secenekler"]}
    for k in ("İY 1", "İY X", "İY 2"):
        assert iy[k] == pytest.approx(m.yari[k], abs=1e-6)
    durumlar = {a["no"]: a["durum"] for a in s["aileler"]}
    assert len(durumlar) == 20 and durumlar["16"] != "hesaplandı" and durumlar["1"] == "hesaplandı"
    assert durumlar["9"] == "hesaplandı" and durumlar["3"] == "hesaplandı"


def test_ilk_motor_engine_archive_ile_ayni():
    from quantfoot.data import engine_archive as ea

    s = motor.ilk_motor_analiz("Galatasaray", "Fenerbahce", GUN, NOW, ag=False)
    div, h, a = motor.arsiv_takimlari("Galatasaray", "Fenerbahce", GUN, NOW)
    probs, _ = ea.estimate_with_halves(motor._arsiv_gruplari(GUN, NOW)[div], h, a, GUN, division=div)
    assert s["motor"] == "İlk Motor"
    for k in ("MS 1", "MS X", "MS 2", "2.5 Üst", "KG Var"):
        assert s["ana"][k] == motor.yuzde(probs[k]), k


# ------------------------------------------------------------------------------------------------ köprü
def test_gecmis_kaydet_ac_sil():
    api = kopru.Api(simdi=lambda: NOW, ag=False)
    sonuc = {"kimlik": "abc123", "mac": {"ev": "A", "dep": "B"}, "motor": "İlk Motor", "ana": {},
             "olusturma_utc": NOW.isoformat()}
    api._gecmise_yaz(sonuc)
    assert [g["kimlik"] for g in api.gecmis()] == ["abc123"]
    assert api.gecmis_ac("abc123")["mac"]["ev"] == "A"
    assert api.gecmis_ac("../x") is None and api.gecmis_sil("../x") is False
    assert api.gecmis_sil("abc123") is True and api.gecmis() == []


def test_takim_arama_takma_ad(monkeypatch):
    api = kopru.Api(simdi=lambda: NOW, ag=False)
    api._takimlar = [{"anahtar": motor._sade(ad), "ad": ad, "not": "arşivde"}
                     for ad in ("Galatasaray", "Fenerbahce", "Barcelona", "Gaziantep")]
    assert api.takim_ara("cimbom")[0]["ad"] == "Galatasaray"
    assert api.takim_ara("barça")[0]["ad"] == "Barcelona"
    assert {t["ad"] for t in api.takim_ara("ga")} == {"Galatasaray", "Gaziantep"}
    assert api.takim_ara("x") == []
    assert "baglan" not in dir(api) and "logolar" not in dir(api)  # js_api'ye yalnız kamusal yöntemler açılır


def test_yenile_yerel_degisiklikte_cekmez(monkeypatch):
    cagrilar = []

    def sahte_run(cmd, **kw):
        cagrilar.append(cmd)
        cikti = " M data/x.csv\n"
        return subprocess.CompletedProcess(cmd, 0, stdout=cikti if kw.get("text") else cikti.encode(), stderr="")

    monkeypatch.setattr(otomatik.subprocess, "run", sahte_run)
    r = kopru.Api(simdi=lambda: NOW, ag=False).yenile()
    assert r["tamam"] is True and "yerel değişiklik" in r["mesaj"]  # yalnız fiyat dosyası ayrıca okundu
    assert not any(k in c for c in cagrilar for k in ("pull", "merge", "reset", "checkout", "stash"))


def test_logo_sirasi_marka_onbellek_espn_yer_tutucu(tmp_path):
    marka = tmp_path / "marka"
    (marka / "logolar" / "takim").mkdir(parents=True)
    (marka / "logolar" / "takim" / "galatasaray.png").write_bytes(PNG)
    indirilen = []

    def indirici(url):
        indirilen.append(url)
        return PNG

    lg = Logolar(marka, onbellek=tmp_path / "onbellek", indirici=indirici)
    assert lg.takim("Galatasaray SK").startswith("data:image/png;base64,") and lg.kaynak["Galatasaray SK"] == "marka"
    url = "https://a.espncdn.com/i/teamlogos/soccer/500/83.png"
    assert lg.takim("Barcelona", url) and lg.kaynak["Barcelona"] == "espn"
    assert lg.takim("Barcelona", url) and lg.kaynak["Barcelona"] == "onbellek" and len(indirilen) == 1
    assert lg.takim("Bilinmeyen FK", "https://kotu.example.com/x.png") is None and indirilen == [url]
    assert lg.kaynak["Bilinmeyen FK"] == "yok"
