import datetime as dt

from quantfoot.data import espn_istatistik as E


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
    h = E.arastirma_basliklari(arsiv, "Al Hilal", "Bilinmeyen FC", dt.date(2026, 12, 1))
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
