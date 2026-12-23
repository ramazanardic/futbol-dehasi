"""Karne ekranı: sayılar ileri kayıt raporuyla aynı, bekleyen gizlenmez, kadın maçı girmez. Pencere kapanış kapısı ve
kaynak lig adları. Ağa çıkmaz; geçici defter kullanılır."""

from __future__ import annotations

import datetime as dt
import re
import threading
import time

import pytest

from quantfoot.evaluation import ileri_kayit as IK
from quantfoot.uygulama import karne, kopru, ligler, motor, pencere

NOW = dt.datetime(2026, 12, 23, 6, 0, tzinfo=dt.timezone.utc)


@pytest.fixture(autouse=True)
def yerel_durum(tmp_path, monkeypatch):
    monkeypatch.setenv("FUTBOL_DEHASI_VERI", str(tmp_path / "durum"))
    monkeypatch.setattr(karne, "_BELLEK", {})


def _tahmin(ev, dep, ko, ms, ust=None, yari=True):
    kapanis = dict(zip(("MS 1", "MS X", "MS 2"), ms))
    if ust is not None:
        kapanis.update({"1.5 Üst": 0.8, "2.5 Üst": ust, "3.5 Üst": 0.3, "KG Var": 0.55})
    r = {"id": f"{ko[:16].translate({45: None, 84: None, 58: None})}-{ev}-{dep}".lower(), "home": ev, "away": dep,
         "kickoff_utc": ko, "kayit_utc": "2026-12-20T00:00:00+00:00", "kapanis": kapanis, "lig": None}
    if yari:
        r["yari"] = {"İY 1": 0.3, "İY X": 0.5, "İY 2": 0.2, "2Y 1": 0.5, "2Y X": 0.3, "2Y 2": 0.2,
                     **{f"İY/MS {x}": (0.3 if x == "1/1" else 0.0875) for x in IK.HTFT}}
    return r


def _sonuc(t, ft, ht):
    return {"id": t["id"], "kickoff_utc": t["kickoff_utc"], "kayit_utc": "2026-12-22T23:30:00+00:00", "durum": "FT",
            "ft": ft, "ht": ht, "kaynak": "LiveScore", "livescore_event": t["id"]}


@pytest.fixture
def defter(tmp_path, monkeypatch):
    d = IK.Ledger(tmp_path / "defter")
    a = _tahmin("Konyaspor", "Bursaspor", "2026-12-22T17:00:00+00:00", (0.7, 0.2, 0.1), 0.6)
    b = _tahmin("Braga", "Porto", "2026-12-22T19:00:00+00:00", (0.2, 0.3, 0.5), 0.45)
    c = _tahmin("Luton", "Barnet", "2026-12-22T18:00:00+00:00", (0.6, 0.25, 0.15))       # gol fiyatı yok
    e = _tahmin("Zamalek", "Smouha", "2026-12-22T16:00:00+00:00", (0.5, 0.3, 0.2), 0.5)  # sonuç bekliyor
    f = _tahmin("Ajax", "Twente", "2026-12-21T21:30:00+00:00", (0.4, 0.3, 0.3), 0.7)     # TSİ'de 22 Aralık 00:30
    g = _tahmin("Genk", "Gent", "2026-12-21T18:00:00+00:00", (0.4, 0.3, 0.3), 0.7)       # 21 Aralık
    k = _tahmin("Arsenal Women", "Chelsea Women", "2026-12-22T18:00:00+00:00", (0.9, 0.05, 0.05), 0.9)
    d.append("tahminler", [a, b, c, e, f, g, k])
    d.append("sonuclar", [_sonuc(a, [2, 1], [1, 0]), _sonuc(b, [1, 1], [0, 0]), _sonuc(c, [0, 1], None),
                          _sonuc(f, [3, 0], [1, 0]), _sonuc(g, [0, 0], [0, 0]), _sonuc(k, [0, 1], [0, 0])])
    d.append("secimler", [{"id": e["id"], "kickoff_utc": e["kickoff_utc"], "secim": "MS 1", "oran": 1.9,
                           "lig_adi": "Mısır Premier Lig, PO", "kayit_utc": e["kayit_utc"], "tur": "en_guvenli"}])
    monkeypatch.setattr(motor, "ILERI_KAYIT", d.root)
    return d


def test_sayilar_gunluk_raporla_ayni(defter, tmp_path):
    IK.write_reports(defter, tmp_path / "rapor")
    veri = karne.tablo()
    assert sorted(veri["gunler"]) == ["2026-12-21", "2026-12-22"]
    for gun in veri["gunler"]:
        md = (tmp_path / "rapor" / "gunluk" / f"{gun}.md").read_text(encoding="utf-8")
        k = karne.gun_karnesi(veri, gun, NOW)
        sayilar = re.search(r"Kayıtlı maç: (\d+), sonucu doğrulanan: (\d+), .*?: (\d+)\.", md).groups()
        assert (k["kayitli"], k["dogrulanan"], k["bekleyen"]) == tuple(map(int, sayilar))
        for p in k["pazarlar"]:
            satir = re.search(rf"^\| (?:Kapanış|Yarı) \| {re.escape(p['ad'])} \| (\d+) \| %([\d.]+) ", md, re.M)
            assert satir, p
            assert (p["n"], f"{100 * p['dogru'] / p['n']:.1f}") == (int(satir[1]), satir[2]), (gun, p["ad"])


def test_varsayilan_dun_beklenen_ve_bekleyen(defter):
    k = karne.gun_karnesi(karne.tablo(), None, NOW)
    assert k["gun"] == k["dun"] == "2026-12-22"
    assert (k["kayitli"], k["dogrulanan"], k["bekleyen"]) == (5, 4, 1)
    assert k["bekleme"]["dogrulanmadi"] == 1
    ms = k["pazarlar"][0]
    assert (ms["ad"], ms["n"], ms["dogru"]) == ("MS (1X2)", 4, 2)
    assert ms["beklenen"] == pytest.approx(0.7 + 0.5 + 0.6 + 0.4)
    bekleyen = next(m for m in k["maclar"] if m["ev"] == "Zamalek")
    assert bekleyen["ft"] is None and bekleyen["ms"]["tuttu"] is None and bekleyen["lig"] == "Mısır Premier Lig"
    assert not any("Women" in m["ev"] for m in k["maclar"])
    # En güvenli söylenip tutmayan önce; tutanlar ve bekleyenler listede yok
    ps = [y["p"] for y in k["yanilan"]]
    assert ps == sorted(ps, reverse=True) and not any(y["tuttu"] for y in k["yanilan"])
    assert not any(y["ev"] == "Zamalek" for y in k["yanilan"])
    assert k["donem"]["pazarlar"]["MS (1X2)"]["yargi"] == "orneklem_kucuk"


def test_guven_dilimleri(defter):
    d = karne.tablo()["donem"]["dilimler"]
    ms = {o["ad"]: o for o in d["MS (1X2)"]}
    # Genk 0,4 (0-0, tutmadı), Ajax 0,4 (tuttu) | Braga 0,5 (tutmadı) | Luton 0,6 (tutmadı) | Konyaspor 0,7 (tuttu)
    assert {ad: (o["dogru"], o["n"]) for ad, o in ms.items()} == {
        "%50'den az": (1, 2), "%50–60": (0, 1), "%60–70": (0, 1), "%70–80": (1, 1), "Toplam": (2, 5)}
    assert ms["Toplam"]["beklenen"] == pytest.approx(2.6)
    for pazar, satirlar in d.items():  # dilimler toplamı, tüm dönem tablosuyla aynı
        o = karne.tablo()["donem"]["pazarlar"][pazar]
        assert (satirlar[-1]["n"], satirlar[-1]["dogru"]) == (o["n"], o["dogru"])
        assert sum(s["n"] for s in satirlar[:-1]) == o["n"]
        assert all(s["alt"] <= s["dogru"] / s["n"] <= s["ust"] for s in satirlar)


def test_yargi_orneklem_ve_sans():
    o = {"n": 400, "dogru": 200, "beklenen": 205.0, "sapma": 10.0}
    assert karne._yargi(o)["yargi"] == "sans"
    assert karne._yargi({**o, "dogru": 180})["yargi"] == "eksik"
    assert karne._yargi({**o, "dogru": 230})["yargi"] == "fazla"
    assert karne._yargi({**o, "n": 299, "dogru": 150})["yargi"] == "orneklem_kucuk"


def test_defter_degismeden_yeniden_hesaplanmaz(defter, monkeypatch):
    api = kopru.Api(simdi=lambda: NOW, ag=False)
    assert api.karne()["yenileniyor"] is False
    monkeypatch.setattr(karne, "hesapla", lambda kok: pytest.fail("defter değişmedi"))
    assert api.karne("2026-12-21")["dogrulanan"] == 1
    karne._BELLEK.clear()  # uygulama yeniden açıldı: diskten
    assert api.karne()["dogrulanan"] == 4


def test_defter_buyuyunce_yenilenir(defter):
    api = kopru.Api(simdi=lambda: NOW, ag=False)
    olaylar = []
    api._it = lambda ad, veri: olaylar.append(ad)
    assert api.karne()["dogrulanan"] == 4
    e = next(r for r in defter.read("tahminler") if r["home"] == "Zamalek")
    defter.append("sonuclar", [_sonuc(e, [1, 0], [0, 0])])
    ilk = api.karne()
    assert (ilk["dogrulanan"], ilk["yenileniyor"]) == (4, True)
    for _ in range(300):
        if olaylar:
            break
        time.sleep(0.02)
    assert olaylar == ["karne"]
    son = api.karne()
    assert (son["dogrulanan"], son["yenileniyor"]) == (5, False)


def test_kayitsiz_gun_bos_doner(defter):
    k = karne.gun_karnesi(karne.tablo(), "2026-12-01", NOW)
    assert k["kayitli"] == 0 and k["maclar"] == [] and all(p["n"] == 0 for p in k["pazarlar"])


# ------------------------------------------------------------------------------------------------ pencere kapanışı
class _Win:
    def __init__(self):
        self.cagri, self.kapandi = [], threading.Event()
        self.surer, self.birak = threading.Event(), threading.Event()

    def evaluate_js(self, kod):
        if kod == "uzun":
            self.surer.set()
            self.birak.wait(5)
        self.cagri.append(kod)
        return kod

    def run_js(self, kod):
        self.cagri.append(kod)

    def destroy(self):
        self.kapandi.set()


def test_kapanista_js_cagrilmaz():
    win = _Win()
    kapi = pencere.KapanisKapisi(win)
    assert win.evaluate_js("a") == "a"
    assert kapi.kapaniyor() is True  # süren çağrı yok: hemen kapanır
    assert win.evaluate_js("b") is None and win.run_js("c") is None
    assert win.cagri == ["a"]


def test_suren_cagri_bitmeden_pencere_kapanmaz():
    win = _Win()
    kapi = pencere.KapanisKapisi(win)
    t = threading.Thread(target=win.evaluate_js, args=("uzun",), daemon=True)
    t.start()
    assert win.surer.wait(5)
    assert kapi.kapaniyor() is False  # kapanış ertelenir, arayüz iş parçacığı beklemez
    assert not win.kapandi.wait(0.1)
    win.birak.set()
    assert win.kapandi.wait(5)
    assert kapi.kapaniyor() is True


def test_takilan_cagri_kapanisi_engellemez():
    win = _Win()
    kapi = pencere.KapanisKapisi(win, en_fazla_sn=0.05)
    threading.Thread(target=win.evaluate_js, args=("uzun",), daemon=True).start()
    assert win.surer.wait(5)
    assert kapi.kapaniyor() is False
    assert win.kapandi.wait(5) and kapi.kapaniyor() is True
    win.birak.set()


# ------------------------------------------------------------------------------------------------ lig adları
def test_kaynak_lig_kimligi():
    assert motor.lig_adi("uae1-games") == "BAE - Arap Körfez Ligi"
    assert motor.lig_adi("37704623") == motor.lig_adi("egypt-1") == "Mısır Premier Lig"
    assert motor.lig_adi("99999999") is None and motor.lig_adi("xyz9-games") is None
    assert ligler.asamasiz("Yunanistan Kupası, PO") == "Yunanistan Kupası"
    assert ligler.asamasiz("İngiltere Ulusal Lig, Güney") == "İngiltere Ulusal Lig, Güney"


def _espn(ad, lig_no, ev, dep):
    return {"id": "1", "uid": f"s:600~l:{lig_no}~e:1", "date": "2026-12-22T18:00Z", "name": f"{dep} at {ev}",
            "season": {"slug": "regular-season"},
            "competitions": [{"altGameNote": ad, "competitors": [
                {"homeAway": "home", "team": {"displayName": ev}}, {"homeAway": "away", "team": {"displayName": dep}}]}]}


def test_espn_yarisma_adi_ve_isaretsiz_kadin_ligi(monkeypatch):
    monkeypatch.setattr(motor, "_espn_payload", lambda day: {"events": [
        _espn("Greek Super League", 3955, "Olympiacos", "AEK Athens"),
        _espn("Coupe de France, Round of 64", 3952, "Lens", "Nantes"),
        _espn("Première Ligue", 20955, "Toulouse", "Paris Saint-Germain"),
        _espn("Copa de la Reina, Round of 16", 20381, "Levante", "Valencia")]})
    olaylar = motor.espn_gunu(dt.date(2026, 12, 22))
    assert [(o["lig"], o["kadin"]) for o in olaylar] == [
        ("Greek Super League", False), ("Coupe de France", False), ("Première Ligue", True), ("Copa de la Reina", True)]
