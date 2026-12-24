import datetime as dt

import pytest

from quantfoot.data import espn_istatistik as E
from quantfoot.data.espn_lig import KITA, Kapsam, _adlar, _BASLANGIC, _KUPA, grup, mac_kapsami


def _olay(oid, tarih, ev="Al Hilal", dep="Al Nassr", eg=2, dg=1, bitti=True):
    return {"id": oid, "date": f"{tarih}T18:00Z", "status": {"type": {"completed": bitti}},
            "competitions": [{"date": f"{tarih}T18:00Z", "status": {"type": {"completed": bitti}}, "competitors": [
                {"homeAway": "home", "score": str(eg), "team": {"id": "1", "displayName": ev}},
                {"homeAway": "away", "score": str(dg), "team": {"id": "2", "displayName": dep}}]}]}


def _ozet(slug="ksa.1", ad="Saudi Pro League", sut=(14, 9), isabet=(6, 3), korner=(7, 4), sari=(2, 3)):
    def stats(i):
        return [{"name": "totalShots", "displayValue": str(sut[i])}, {"name": "shotsOnTarget", "displayValue": str(isabet[i])},
                {"name": "wonCorners", "displayValue": str(korner[i])}, {"name": "yellowCards", "displayValue": str(sari[i])},
                {"name": "redCards", "displayValue": "0"}, {"name": "foulsCommitted", "displayValue": "12"}]
    return {"header": {"league": {"slug": slug, "name": ad}, "competitions": [{"competitors": [
        {"team": {"id": "1"}, "linescores": [{"displayValue": "1"}, {"displayValue": "1"}]},
        {"team": {"id": "2"}, "linescores": [{"displayValue": "0"}, {"displayValue": "1"}]}]}]},
        "boxscore": {"teams": [{"team": {"id": "1"}, "statistics": stats(0)}, {"team": {"id": "2"}, "statistics": stats(1)}]}}


def test_satir_skor_ilk_yari_ve_istatistik():
    r = E.ozet_satiri(_olay("9", "2026-12-12"), _ozet())
    assert r["lig_kodu"] == "ksa.1" and (r["ev_gol"], r["dep_gol"]) == (2, 1) and (r["iy_ev"], r["iy_dep"]) == (1, 0)
    assert r["ev_sut"] == 14 and r["dep_korner"] == 4 and r["ev_sari"] == 2 and r["ev_faul"] == 12


def test_kadin_ligi_ve_bitmemis_mac_alinmaz():
    for slug, ad in (("fra.w.1", "French Première Ligue"), ("usa.w.usl.1", "USL Super League"),
                     ("eng.w.fa", "English Women's FA Cup"), ("mex.w.1", "Mexican Liga BBVA MX Femenil")):
        assert E.ozet_satiri(_olay("1", "2026-12-12"), _ozet(slug, ad)) is None
    assert E.ozet_satiri(_olay("1", "2026-12-12", bitti=False), _ozet()) is None
    assert not E.kadin_mi("ned.2", "Dutch Keuken Kampioen Divisie") and not E.kadin_mi("ksa.1", "Saudi Pro League")


def test_tutarsiz_isabetli_sut_yazilmaz_ozet_yoksa_yalniz_skor():
    r = E.ozet_satiri(_olay("2", "2026-12-12"), _ozet(sut=(3, 9), isabet=(5, 3)))
    assert "ev_isabet" not in r and r["dep_isabet"] == 3
    r = E.ozet_satiri(_olay("3", "2026-12-12"), None)
    assert r["ev_gol"] == 2 and "ev_sut" not in r and "lig_kodu" in r


def test_guncelle_tekil_ag_hatasinda_sessiz(tmp_path):
    yol = tmp_path / "e.csv.gz"
    olaylar = {"20261212": [_olay("1", "2026-12-12"), _olay("2", "2026-12-12", bitti=False)], "20261213": None}

    def get(url, params):
        if url == E.SKOR_TABLOSU:
            ev = olaylar.get(params["dates"])
            return None if ev is None else {"events": ev}
        return _ozet()

    s = E.guncelle(dt.date(2026, 12, 12), dt.date(2026, 12, 13), yol=yol, get=get, bekle=0)
    assert s["yeni"] == 1 and s["gun_okunamadi"] == 1 and s["toplam"] == 1
    s = E.guncelle(dt.date(2026, 12, 12), dt.date(2026, 12, 12), yol=yol, get=get, bekle=0)
    assert s["yeni"] == 0 and len(E.oku(yol)) == 1


def test_arsiv_basliklari_yalniz_onceki_maclar(tmp_path):
    satirlar = []
    for i in range(20):
        g = (dt.date(2026, 11, 1) + dt.timedelta(days=i)).isoformat()
        ev, dep = ("Al Hilal", f"Takim {i}") if i % 2 else (f"Takim {i}", "Al Hilal")
        satirlar.append(E.ozet_satiri(_olay(str(i), g, ev, dep), _ozet()))
    arsiv = E.Arsiv(satirlar)
    once = arsiv.takim_ortalamalari("Al Hilal", dt.date(2026, 11, 5))
    assert once["n"] == 4 and once["son_tarih"] == "2026-11-04"  # 5 Kasım ve sonrası kullanılmaz
    assert arsiv.takim_ortalamalari("Al Hilal", dt.date(2026, 11, 3)) is None  # 3 maçtan az
    h = E.arastirma_basliklari(arsiv, "Al Hilal", "Bilinmeyen FC", dt.date(2026, 12, 1), mac_kapsami("Suudi Arabistan Pro Lig"))
    assert "Al Hilal son 10 maç" in h["korner_kart_faul"] and "kart adedi" in h["korner_kart_faul"]
    assert h["lig_istatistik"].startswith("Saudi Pro League (20 maç") and "korner 11.0" in h["lig_istatistik"]
    assert E.arastirma_basliklari(arsiv, "Yok FC", "Hiç FC", dt.date(2026, 12, 1), mac_kapsami("Mısır 2. Lig")) == {}
    assert E.arastirma_basliklari(arsiv, "Al Hilal", "Hiç FC", dt.date(2026, 12, 1), None) == {}  # lig bilinmiyor


def test_belirsiz_ad_yanlis_takima_baglanmaz():
    satirlar = [E.ozet_satiri(_olay(str(i), "2026-11-01", ev, "Rakip"), _ozet()) for i, ev in enumerate(
        ("FC America CFL Spurs", "Tottenham Hotspur", "Manchester United", "Manchester", "Al Hilal", "Al Hilal Omdurman"))]
    a = E.Arsiv(satirlar)
    assert a.takim_bul("Spurs") is None  # yalnız alt küme benzerliği, kısa ad
    assert a.takim_bul("Tottenham") == "Tottenham Hotspur"
    assert a.takim_bul("Man Utd") == "Manchester United" and a.takim_bul("Al-Hilal") == "Al Hilal"


GUN = dt.date(2026, 12, 24)


def _maclar(ev, lig, n=4, *, gun_once=10, korner=(7, 4), dep="Rakip"):
    """``ev`` takımının ``lig`` yarışmasında ``n`` istatistikli maçı; en yenisi ``gun_once`` gün önce."""
    return [E.ozet_satiri(_olay(f"{ev}-{lig}-{i}", (GUN - dt.timedelta(days=gun_once + i)).isoformat(), ev, f"{dep} {i}"),
                          _ozet(lig, lig, korner=korner)) for i in range(n)]


@pytest.fixture(scope="module")
def dunya():
    """Gerçek arşivde yanlış eşleşen adların oynadığı yarışmalarla küçük arşiv."""
    return E.Arsiv(sum((_maclar(t, lig) for t, lig in (
        ("Al Ittihad", "ksa.1"), ("Al Ittihad", "afc.champions"), ("Sport", "bra.2"), ("Egypt", "caf.nations"),
        ("Al-Rayyan SC", "afc.cup"), ("Al Ahly", "caf.champions"), ("Al Ahly", "esp.joan_gamper"),
        ("Goztepe", "tur.1"), ("Besiktas", "tur.1"), ("Besiktas", "uefa.europa"), ("Kocaelispor", "tur.1"),
    )), []))


@pytest.mark.parametrize("ad, yanlis, ligler", [
    ("El-Ittihad", "Al Ittihad", ("Mısır Premier Lig", "Afrika (CAF) Konfederasyon Kupası")),
    ("Modern Sport FC", "Sport", ("Mısır Premier Lig",)),
    ("Telecom Egypt", "Egypt", ("Mısır 2. Lig", "Afrika (CAF) Şampiyonlar Ligi")),
    ("AL Rayan", "Al-Rayyan SC", ("Suudi Arabistan 2. Lig, 1. Grup",)),
])
def test_baska_ulkenin_takimina_baglanmaz(dunya, ad, yanlis, ligler):
    assert dunya.takim_bul(ad) == yanlis  # yalnız ada bakılırsa hata sürer; lig bilgisi bu yüzden gerekli
    for lig in ligler:
        k = mac_kapsami(lig)
        assert dunya.takim_bul(ad, k) is None and dunya.takim_ortalamalari(ad, GUN, kapsam=k) is None
        assert "korner_kart_faul" not in E.arastirma_basliklari(dunya, ad, "Rakip", GUN, k)
    assert dunya.takim_bul("Al Ittihad", mac_kapsami("Mısır Premier Lig")) is None  # ad birebir aynı olsa da


@pytest.mark.parametrize("ad, takim", [("Göztepe", "Goztepe"), ("Beşiktaş", "Besiktas"), ("Kocaelispor", "Kocaelispor")])
def test_dogru_eslesme_surer(dunya, ad, takim):
    for lig in ("Türkiye Süper Ligi", "T1", "Türkiye Kupası"):
        assert dunya.takim_bul(ad, mac_kapsami(lig)) == takim
        assert f"{takim} son" in E.arastirma_basliklari(dunya, ad, "Rakip", GUN, mac_kapsami(lig))["korner_kart_faul"]


def test_kita_kupasinda_dogrulama(dunya):
    assert dunya.takim_bul("Beşiktaş", mac_kapsami("UEFA Avrupa Ligi")) == "Besiktas"
    assert dunya.takim_bul("Al Ahly", mac_kapsami("Afrika (CAF) Şampiyonlar Ligi")) == "Al Ahly"
    # Mısır ligi arşivde yok, davet turnuvası da İspanyol takımı olduğunu göstermez
    assert dunya.takim_bul("Al Ahly", mac_kapsami("Mısır Premier Lig")) is None
    assert dunya.takim_bul("Al Ahly", mac_kapsami("İspanya La Liga")) is None


def test_lig_istatistigi_kupadan_degil_macin_liginden():
    a = E.Arsiv(_maclar("Besiktas", "tur.1", 20, gun_once=30, korner=(6, 4))
                + _maclar("Besiktas", "uefa.europa", 20, gun_once=1, korner=(1, 1))
                + _maclar("Ratchaburi FC", "afc.cup", 20, gun_once=1))
    assert a.takim_ortalamalari("Besiktas", GUN)["lig_kodu"] == "uefa.europa"  # son maçı kupada

    def lig(ev, etiket):
        return E.arastirma_basliklari(a, ev, "Rakip", GUN, mac_kapsami(etiket)).get("lig_istatistik")

    assert lig("Beşiktaş", "Türkiye Süper Ligi").startswith("tur.1 (20 maç") and "korner 10.0" in lig("Beşiktaş", "T1")
    assert lig("Beşiktaş", "UEFA Avrupa Ligi").startswith("uefa.europa (20 maç")
    assert lig("Beşiktaş", "Türkiye Kupası") is None  # kupa arşivde yok: Süper Lig ortalaması da yazılmaz
    assert lig("Ratchaburi", "Tayland 1. Lig") is None


def test_ayni_adli_iki_ulkenin_maclari_karismaz():
    a = E.Arsiv(_maclar("Santos", "bra.1") + _maclar("Santos", "mex.1") + _maclar("Santos", "conmebol.sudamericana")
                + _maclar("River Plate", "arg.1") + _maclar("River Plate", "uru.1")
                + _maclar("Vitesse", "ned.2") + _maclar("Vitesse", "caf.confed"))

    def ligler(takim, grup_):
        return {r["lig_kodu"] for r, _ in a.maclar(takim, Kapsam(grup_))}

    assert ligler("Santos", "bra") == {"bra.1", "conmebol.sudamericana"} and ligler("Santos", "mex") == {"mex.1"}
    assert ligler("Vitesse", "ned") == {"ned.2"} and len(a.maclar("Santos")) == 12
    assert a.takim_bul("River Plate", mac_kapsami("Libertadores Kupası")) is None  # hangi ülkeninki belli değil


def test_lig_etiketi_kapsami():
    assert mac_kapsami(None, "") is None
    assert mac_kapsami("Tayland 1. Lig") == mac_kapsami("Diğer ligler") == Kapsam()
    assert mac_kapsami(None, "SC2") == Kapsam("sco") and mac_kapsami("Diğer ligler", "E0") == Kapsam("eng", "eng.1")
    assert mac_kapsami("İskoçya Lig Kupası") == Kapsam("sco", "sco.cis")  # LEAGUES bunu SC0'a bağlar
    assert mac_kapsami("Danimarka Kupası") == Kapsam("den") and mac_kapsami("İngiltere Ulusal Lig, Güney") == Kapsam("eng")
    assert mac_kapsami("İngiltere Kadınlar Süper Ligi") == mac_kapsami("E0", "İngiltere Kadınlar Süper Ligi") == Kapsam()
    assert set(_BASLANGIC.values()) == set(KITA) | set(KITA.values())
    # Lig kodu, adın başındaki ülke ya da kıtayla çelişmez
    for ad, lig in {**{a: k.lig for a, k in _adlar().items()}, **_KUPA}.items():
        ulke = next((g for b, g in _BASLANGIC.items() if f"{ad} ".startswith(f"{b} ")), None)
        assert lig is None or ulke is None or grup(lig) == ulke, ad
