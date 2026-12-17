import datetime as dt

from quantfoot.data.oto_arastirma import espn_ozet_basliklari

NOW = dt.datetime(2026, 12, 17, 12, 0, tzinfo=dt.timezone.utc)


def _kadro(ad, n, dizilis="4-3-3"):
    return {"team": {"displayName": ad}, "formation": dizilis,
            "roster": [{"starter": i < n, "athlete": {"displayName": f"{ad} O{i}"}} for i in range(n + 5)]}


def _haber(gun, kategoriler, baslik="Başlık"):
    return {"published": f"2026-12-{gun:02d}T10:00:00Z", "headline": baslik,
            "links": {"web": {"href": f"https://espn.com/{gun}"}},
            "categories": [{"description": k} for k in kategoriler]}


def test_bos_ya_da_bozuk_ozet_hicbir_sey_uydurmaz():
    assert espn_ozet_basliklari(None, NOW) == {}
    assert espn_ozet_basliklari({"rosters": "x", "news": None}, NOW) == {}


def test_ilk_11_yalniz_iki_takim_da_aciklaninca():
    tam = espn_ozet_basliklari({"header": {"id": "9"}, "rosters": [_kadro("A", 11), _kadro("B", 11, "3-5-2")]}, NOW)
    assert tam["muhtemel_11"].startswith("Açıklanan ilk 11")
    assert "A (4-3-3): A O0" in tam["muhtemel_11"] and "B (3-5-2)" in tam["muhtemel_11"]
    assert "gameId/9" in tam["kaynak"]
    eksik = espn_ozet_basliklari({"rosters": [_kadro("A", 11), _kadro("B", 0)]}, NOW)
    assert "muhtemel_11" not in eksik


def test_haberler_takim_etiketi_ve_tarih_penceresi():
    ozet = {"rosters": [_kadro("Arsenal", 0), _kadro("Chelsea", 0)], "news": {"articles": [
        _haber(16, ["Soccer", "Arsenal"], "Yeni"),
        _haber(5, ["Arsenal"], "Eski"),                 # 7 günden eski
        _haber(16, ["Liverpool"], "Başka takım"),
        _haber(18, ["Chelsea"], "Gelecek tarihli"),     # kontrol anından sonra
        _haber(15, ["Chelsea"], "Daha eski"),
    ]}}
    out = espn_ozet_basliklari(ozet, NOW)
    assert out["haberler"] == ("ESPN: 2026-12-16 Yeni (https://espn.com/16) | "
                               "2026-12-15 Daha eski (https://espn.com/15)")
