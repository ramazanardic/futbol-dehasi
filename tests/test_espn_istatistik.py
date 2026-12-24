import datetime as dt

import pytest

from quantfoot.data import espn_istatistik as E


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
    h = E.arastirma_basliklari(arsiv, "Al Hilal", "Bilinmeyen FC", dt.date(2026, 12, 1))
    assert "Al Hilal son 10 maç" in h["korner_kart_faul"] and "kart adedi" in h["korner_kart_faul"]
    assert "lig_istatistik" not in h  # rakibin ligi bilinmiyor: maçın ligi doğrulanamaz
    h = E.arastirma_basliklari(arsiv, "Al Hilal", "Takim 7", dt.date(2026, 12, 1))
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


def _mac(i, lig, ev, dep, ad=None):
    gun = (dt.date(2026, 12, 20) - dt.timedelta(days=i % 40)).isoformat()
    return {**E.ozet_satiri(_olay(str(i), gun, ev, dep), _ozet()), "lig_kodu": lig, "lig": ad or lig}


@pytest.fixture
def benzer_adlar():
    """24 Ara 2026 bülteninde yanlış takıma bağlanan adlar."""
    ciftler = [("ksa.1", "Al Ittihad", "Al Hilal"), ("bra.2", "Sport", "Goiás"), ("fifa.worldq.caf", "Egypt", "Burkina Faso"),
               ("afc.cup", "Al-Rayyan SC", "Sepahan"), ("uefa.europa.conf_qual", "SK Tirana", "Rijeka"),
               ("tur.1", "Goztepe", "Besiktas"), ("tur.1", "Kocaelispor", "Çorum FK"),
               ("afc.cup", "Ratchaburi FC", "Selangor FC"), ("caf.champions", "Al Ahly", "Young Africans")]
    return E.Arsiv([_mac(20 * n + i, *c) for n, c in enumerate(ciftler) for i in range(20)])


def test_benzer_adli_baska_ulke_takimi_baglanmaz(benzer_adlar):
    a = benzer_adlar
    assert a.takim_bul("El Ittihad SC El Iskandary", "Mısır Premier Lig") is None
    assert a.takim_bul("Modern Sport FC", "Mısır Premier Lig") is None
    assert a.takim_bul("Telecom Egypt", "Mısır 2. Lig") is None
    assert a.takim_bul("AL Rayan", "Suudi Arabistan 2. Lig, 1. Grup") is None  # Suudi ligi arşivde, bu kulüp orada yok
    assert a.takim_bul("AL Rayan", "Katar Yıldızlar Ligi") == "Al-Rayyan SC"
    assert a.takim_bul("D. Tirana", "Arnavutluk Süper Ligi") is None  # Dinamo
    assert a.takim_bul("KF Tirana", "Arnavutluk Süper Ligi") == "SK Tirana"
    for ad, takim in (("Göztepe", "Goztepe"), ("Beşiktaş", "Besiktas"), ("Kocaelispor", "Kocaelispor")):
        assert a.takim_bul(ad, "Türkiye Kupası") == takim


def test_ligi_bilinmeyen_macta_benzer_ad_rakiple_dogrulanir(benzer_adlar):
    a, gun = benzer_adlar, dt.date(2026, 12, 24)
    assert a.mac_takimlari("El-Ittihad", "FC Masr") == (None, None)
    assert E.arastirma_basliklari(a, "El-Ittihad", "FC Masr", gun) == {}
    assert a.mac_takimlari("El-Ittihad", "Al-Hilal") == ("Al Ittihad", "Al Hilal")
    assert a.mac_takimlari("Besiktas", "Eskisehirspor") == ("Besiktas", None)  # ad birebir
    assert a.mac_takimlari("KF Tirana", "FK Tirana", "Arnavutluk Süper Ligi") == (None, None)  # iki takım aynı olamaz


def test_lig_istatistigi_yalniz_macin_kendi_ligi(benzer_adlar):
    a, gun = benzer_adlar, dt.date(2026, 12, 24)
    assert a.mac_ligi("Göztepe", "Çorum FK", gun, "Türkiye Süper Lig") == a.mac_ligi("Göztepe", "Yok", gun, "T1") == "tur.1"
    assert a.mac_ligi("Göztepe", "Çorum FK", gun, "Türkiye Kupası") is None
    assert a.mac_ligi("Göztepe", "Çorum FK", gun + dt.timedelta(days=200), "Türkiye Süper Lig") is None  # eski lig
    assert a.mac_ligi("Al Ahly", "Young Africans", gun, "Afrika (CAF) Şampiyonlar Ligi") == "caf.champions"
    h = E.arastirma_basliklari(a, "Lamphun Warriors", "Ratchaburi FC", gun, "Tayland 1.Lig")
    assert "Ratchaburi FC son 10" in h["korner_kart_faul"] and "lig_istatistik" not in h  # Asya kupası ortalaması değil
