import datetime as dt

import pytest

from quantfoot.data import espn_istatistik as E
from quantfoot.data.espn_lig import _KUPA, _adlar, mac_kitasi, mac_ligi
from quantfoot.data.ulke import lig_ulkesi, yarisma_ulkesi


def _durum(bitti=True, ad="STATUS_FULL_TIME"):
    return {"type": {"completed": bitti, "name": ad if bitti else "STATUS_SCHEDULED"}}


def _olay(oid, tarih, ev="Al Hilal", dep="Al Nassr", eg=2, dg=1, bitti=True, ad="STATUS_FULL_TIME"):
    return {"id": oid, "date": f"{tarih}T18:00Z", "status": _durum(bitti, ad),
            "competitions": [{"date": f"{tarih}T18:00Z", "status": _durum(bitti, ad), "competitors": [
                {"homeAway": "home", "score": str(eg), "team": {"id": "1", "displayName": ev}},
                {"homeAway": "away", "score": str(dg), "team": {"id": "2", "displayName": dep}}]}]}


def _ozet(slug="ksa.1", ad="Saudi Pro League", sut=(14, 9), isabet=(6, 3), korner=(7, 4), sari=(2, 3), faul=12,
          skor=("2", "1"), ev=(1, 1), dep=(0, 1), durum="STATUS_FULL_TIME"):
    def stats(i):
        return [{"name": "totalShots", "displayValue": str(sut[i])}, {"name": "shotsOnTarget", "displayValue": str(isabet[i])},
                {"name": "wonCorners", "displayValue": str(korner[i])}, {"name": "yellowCards", "displayValue": str(sari[i])},
                {"name": "redCards", "displayValue": "0"}, {"name": "foulsCommitted", "displayValue": str(faul)}]
    return {"header": {"league": {"slug": slug, "name": ad}, "competitions": [{"status": _durum(ad=durum), "competitors": [
        {"homeAway": "home", "score": skor[0], "team": {"id": "1"},
         "linescores": [{"displayValue": str(x)} for x in ev]},
        {"homeAway": "away", "score": skor[1], "team": {"id": "2"},
         "linescores": [{"displayValue": str(x)} for x in dep]}]}]},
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
    h = E.arastirma_basliklari(arsiv, "Al Hilal", "Bilinmeyen FC", dt.date(2026, 12, 1), "Suudi Arabistan Pro Lig")
    assert "Al Hilal son 10 maç" in h["korner_kart_faul"] and "kart adedi" in h["korner_kart_faul"]
    assert h["lig_istatistik"].startswith("Saudi Pro League (20 maç") and "korner 11.0" in h["lig_istatistik"]
    assert E.arastirma_basliklari(arsiv, "Yok FC", "Hiç FC", dt.date(2026, 12, 1)) == {}


def test_belirsiz_ad_yanlis_takima_baglanmaz():
    satirlar = [E.ozet_satiri(_olay(str(i), "2026-11-01", ev, "Rakip"), _ozet()) for i, ev in enumerate(
        ("FC America CFL Spurs", "Tottenham Hotspur", "Manchester United", "Manchester", "Al Hilal", "Al Hilal Omdurman"))]
    a = E.Arsiv(satirlar)
    assert a.takim_bul("Spurs") is None  # yalnız alt küme benzerliği, kısa ad
    assert a.takim_bul("Tottenham") == "Tottenham Hotspur"
    assert a.takim_bul("Man Utd") == "Manchester United" and a.takim_bul("Al-Hilal") == "Al Hilal"


def test_butun_sayilari_sifir_gelen_mac_istatistiksiz_sayilir(tmp_path):
    r = E.ozet_satiri(_olay("1", "2026-12-12"), _ozet(sut=(0, 0), isabet=(0, 0), korner=(0, 0), sari=(0, 0), faul=0))
    assert (r["ev_gol"], r["dep_gol"], r["bitis"]) == (2, 1, "FT") and r["ev_sut"] == r["dep_korner"] == ""
    # 24 Aralık öncesi yazılmış satır okunurken de temizlenir; kanıtsız ilk yarı bilinmiyor sayılır.
    yol = tmp_path / "e.csv.gz"
    eski = E.ozet_satiri(_olay("1", "2026-12-12"), _ozet())
    E.yaz([{**eski, "bitis": "", **{k: 0.0 for k in E._STAT_SUTUN}, "iy_ev": 0, "iy_dep": 0}], yol)
    [r] = E.oku(yol)
    assert r["ev_sut"] == r["iy_ev"] == r["iy_dep"] == "" and r["ev_gol"] == "2"


def test_uzatmada_90_dakika_skoru_ve_bitis_yazilir():
    uzatma = _ozet("esp.copa_del_rey", "Copa del Rey", skor=("2", "4"), ev=(1, 0, 1, 0), dep=(0, 1, 1, 2), durum="STATUS_FINAL_AET")
    r = E.ozet_satiri(_olay("5", "2026-12-16", eg=2, dg=4, ad="STATUS_FINAL_AET"), uzatma)
    assert (r["ev_gol"], r["dep_gol"], r["bitis"]) == (1, 1, "AET")
    assert E.ozet_satiri(_olay("5", "2026-12-16", eg=2, dg=4, ad="STATUS_FINAL_AET"), None) is None


def test_onar_yalniz_uzatmaya_gidebilen_eski_satirlari_yeniden_okur(tmp_path):
    yol = tmp_path / "e.csv.gz"
    eski = {**E.ozet_satiri(_olay("5", "2026-12-16", eg=2, dg=4), None), "bitis": ""}
    E.yaz([{**eski, "lig_kodu": "esp.copa_del_rey"}, {**eski, "olay": "6", "lig_kodu": "esp.1"},
           {**eski, "olay": "7", "lig_kodu": "eng.fa"}], yol)
    uzatma = _ozet("esp.copa_del_rey", skor=("2", "4"), ev=(1, 0, 1, 0), dep=(0, 1, 1, 2), durum="STATUS_FINAL_AET")
    istenen = []

    def get(url, params):
        istenen.append(params["event"])
        return uzatma if params["event"] == "5" else {"header": {}}

    s = E.onar(yol=yol, get=get, bekle=0)
    assert sorted(istenen) == ["5", "7"] and s["skoru_degisen"] == s["onarilan"] == s["kanitsiz"] == 1 and s["kalan"] == 0
    r = {x["olay"]: x for x in E.oku(yol)}
    assert (r["5"]["ev_gol"], r["5"]["dep_gol"], r["5"]["bitis"]) == ("1", "1", "AET")
    assert r["6"]["bitis"] == "" and r["7"]["bitis"] == "?"
    assert E.onar(yol=yol, get=get, bekle=0)["sorulan"] == 0


def test_takim_macin_ulkesinde_aranir():
    """Bülten denetimi (24 Ara 2026): ad bütün dünyada aranınca Ekvador'un Barcelona'sına İspanya'nınki yazılıyordu."""
    def mac(i, lig, ev, dep="Rakip"):
        return {**E.ozet_satiri(_olay(str(i), f"2026-11-{i % 28 + 1:02d}", ev, dep), _ozet()), "lig_kodu": lig}

    a = E.Arsiv([mac(1, "esp.1", "Barcelona"), mac(2, "sco.1", "Rangers"), mac(3, "ksa.1", "Al Hilal"),
                 mac(4, "fifa.friendly", "Chile"), mac(5, "bra.1", "Santos"), mac(6, "mex.1", "Santos", "Toluca"),
                 mac(7, "conmebol.libertadores", "Santos", "Boca"), mac(8, "club.friendly", "Auckland City"),
                 mac(9, "ned.1", "NEC Nijmegen"), mac(11, "esp.2", "Deportivo"), mac(10, "caf.champions", "Al Hilal Omdurman")])
    assert a.takim_bul("Barcelona", "SP1") == a.takim_bul("Barcelona", "İspanya La Liga") == "Barcelona"
    assert a.takim_bul("Barcelona (Ekv)", "Libertadores Kupası") is None
    assert a.takim_bul("Carrick Rangers", "Kuzey İrlanda Premiership") is None
    assert a.takim_bul("U. Chile", "Şili Kupası") is None and a.takim_bul("NEC", "Uganda Premier Ligi") is None
    assert a.takim_bul("AL Hilal (Sdn)", "Afrika (CAF) Şampiyonlar Ligi") != "Al Hilal"  # Suudi kulüp
    assert a.takim_bul("Auckland City", "Yeni Zelanda Premiership") == "Auckland City"  # ülkesi bilinmiyor, ad tek
    assert a.takim_bul("Deportivo Maritimo", "İspanya 3. Federasyon") is None
    assert a.takim_bul("Santos") is None  # iki ülkede geçiyor, lig verilmedi
    assert [r["olay"] for r, _ in a.maclari("Santos", "Santos", "Brezilya Serie A")] == ["7", "5"]
    assert [r["olay"] for r, _ in a.maclari("Santos", "Santos", "Meksika P. Ligi")] == ["6"]


GUN = dt.date(2026, 12, 24)


def _maclar(ev, lig, n=4, *, gun_once=10, korner=(7, 4)):
    """``ev`` takımının ``lig`` yarışmasında ``n`` istatistikli maçı; en yenisi ``gun_once`` gün önce."""
    return [E.ozet_satiri(_olay(f"{ev}-{lig}-{i}", (GUN - dt.timedelta(days=gun_once + i)).isoformat(), ev, f"Rakip {i}"),
                          _ozet(lig, lig, korner=korner)) for i in range(n)]


@pytest.fixture(scope="module")
def dunya():
    """Gerçek arşivde yanlış eşleşen adların oynadığı yarışmalarla küçük arşiv."""
    return E.Arsiv(sum((_maclar(t, lig) for t, lig in (
        ("Al Ittihad", "ksa.1"), ("Al Ittihad", "afc.champions"), ("Sport", "bra.2"), ("Egypt", "caf.nations"),
        ("Al-Rayyan SC", "afc.cup"), ("Al Ain", "afc.champions"), ("Al Ahly", "caf.champions"), ("Rijeka", "uefa.europa"),
        ("Goztepe", "tur.1"), ("Besiktas", "tur.1"), ("Besiktas", "uefa.europa"), ("Kocaelispor", "tur.1"),
    )), []))


@pytest.mark.parametrize("ad, yanlis, ligler", [
    ("El-Ittihad", "Al Ittihad", ("Mısır Premier Lig", "Afrika (CAF) Konfederasyon Kupası")),
    ("Modern Sport FC", "Sport", ("Mısır Premier Lig", "Afrika (CAF) Konfederasyon Kupası")),
    ("Telecom Egypt", "Egypt", ("Mısır 2. Lig",)),
    ("AL Rayan", "Al-Rayyan SC", ("Suudi Arabistan 2. Lig, 1. Grup",)),
])
def test_baska_ulkenin_takimina_baglanmaz(dunya, ad, yanlis, ligler):
    assert yanlis in dunya.takimlar
    for lig in ligler:
        assert dunya.takim_bul(ad, lig) is None and dunya.takim_ortalamalari(ad, GUN, lig=lig) is None
        assert "korner_kart_faul" not in E.arastirma_basliklari(dunya, ad, "Bilinmeyen", GUN, lig)


@pytest.mark.parametrize("ad, takim", [("Göztepe", "Goztepe"), ("Beşiktaş", "Besiktas"), ("Kocaelispor", "Kocaelispor")])
def test_dogru_eslesme_surer(dunya, ad, takim):
    for lig in ("Türkiye Süper Ligi", "T1", "Türkiye Kupası"):
        assert dunya.takim_bul(ad, lig) == takim
        assert f"{takim} son" in E.arastirma_basliklari(dunya, ad, "Bilinmeyen", GUN, lig)["korner_kart_faul"]


def test_yalniz_kita_kupasindan_bilinen_dogru_takim_surer(dunya):
    assert dunya.takim_bul("HNK Rijeka", "Hırvatistan 1. HNL") == "Rijeka"
    assert dunya.takim_bul("Al Ain FC", "BAE - Arap Körfez Ligi") == "Al Ain"
    assert dunya.takim_bul("Beşiktaş", "UEFA Avrupa Ligi") == "Besiktas"
    assert dunya.takim_bul("Al Ahly", "Afrika (CAF) Şampiyonlar Ligi") == "Al Ahly"


def test_lig_istatistigi_kupadan_degil_macin_liginden():
    a = E.Arsiv(_maclar("Besiktas", "tur.1", 20, gun_once=30, korner=(6, 4))
                + _maclar("Besiktas", "uefa.europa", 20, gun_once=1, korner=(1, 1))
                + _maclar("Ratchaburi FC", "afc.cup", 20, gun_once=1))
    assert a.takim_ortalamalari("Besiktas", GUN)["lig_kodu"] == "uefa.europa"  # son maçı kupada

    def lig(ev, etiket):
        return E.arastirma_basliklari(a, ev, "Bilinmeyen", GUN, etiket).get("lig_istatistik")

    assert lig("Beşiktaş", "Türkiye Süper Ligi").startswith("tur.1 (20 maç") and "korner 10.0" in lig("Beşiktaş", "T1")
    assert lig("Beşiktaş", "UEFA Avrupa Ligi").startswith("uefa.europa (20 maç")
    assert lig("Beşiktaş", "Türkiye Kupası") is None and lig("Beşiktaş", None) is None
    assert "Ratchaburi FC son" in E.arastirma_basliklari(a, "Ratchaburi", "Bilinmeyen", GUN, "Tayland 1. Lig")["korner_kart_faul"]
    assert lig("Ratchaburi", "Tayland 1. Lig") is None


def test_macin_yarismasi_ve_kitasi():
    assert mac_ligi("E0") == "eng.1" and mac_ligi("espn/nca.1") == "nca.1"
    assert mac_ligi("İskoçya Lig Kupası") == "sco.cis"  # LEAGUES bunu SC0'a bağlar
    assert mac_ligi("Danimarka Kupası") is mac_ligi("Tayland 1. Lig") is mac_ligi("") is mac_ligi(None) is None
    assert "egy" in mac_kitasi("Afrika (CAF) Şampiyonlar Ligi") and "ksa" in mac_kitasi("AFC Şampiyonlar Ligi 2")
    assert "tur" in mac_kitasi("UEFA Avrupa Ligi") and mac_kitasi("Türkiye Süper Ligi") is mac_kitasi("Hazırlık") is None
    for ad, kod in {**_adlar(), **_KUPA}.items():  # yarışma, adındaki ülkeyle çelişmez
        assert None in (lig_ulkesi(ad), yarisma_ulkesi(kod)) or lig_ulkesi(ad) == yarisma_ulkesi(kod), ad


def test_ligi_bilinmeyen_macta_benzer_ad_rakiple_dogrulanir(dunya):
    assert dunya.mac_takimlari("El-Ittihad", "FC Masr") == (None, None)
    assert E.arastirma_basliklari(dunya, "El-Ittihad", "FC Masr", GUN) == {}
    assert dunya.mac_takimlari("El-Ittihad", "Rakip 0", "Suudi Arabistan Pro Lig")[0] == "Al Ittihad"
    assert dunya.mac_takimlari("Besiktas", "Eskisehirspor") == ("Besiktas", None)  # ad birebir
    a = E.Arsiv(_maclar("Rijeka", "uefa.europa") + _maclar("Hajduk Split", "uefa.europa.conf_qual"))
    assert a.mac_takimlari("HNK Rijeka", "HNK Hajduk Split") == ("Rijeka", "Hajduk Split")
    assert a.mac_takimlari("HNK Rijeka", "Bilinmeyen") == (None, None)


def test_bas_harfi_tutmayan_ve_iki_tarafa_birden_uyan_takim_baglanmaz():
    a, lig = E.Arsiv(_maclar("SK Tirana", "uefa.europa.conf_qual")), "Arnavutluk Süper Ligi"
    assert a.takim_bul("D. Tirana", lig) is None  # Dinamo
    assert a.mac_takimlari("D. Tirana", "KF Tirana", lig) == (None, "SK Tirana")
    assert a.mac_takimlari("KF Tirana", "FK Tirana", lig) == (None, None)


def test_eski_ortalama_guncel_diye_yazilmaz(dunya):
    assert "Goztepe son" in E.arastirma_basliklari(dunya, "Göztepe", "Bilinmeyen", GUN, "T1")["korner_kart_faul"]
    assert E.arastirma_basliklari(dunya, "Göztepe", "Bilinmeyen", GUN + dt.timedelta(days=21), "T1") == {}
