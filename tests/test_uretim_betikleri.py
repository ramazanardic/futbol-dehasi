"""Denetim O52: Actions'ta çalışan poly_motivasyon.py ve kalshi_tarama.py için duman testleri."""

import datetime as dt
import json

import kalshi_tarama
import poly_motivasyon


def test_poly_motivasyon_yazar_ve_taze_dosyada_atlar(tmp_path, monkeypatch):
    out = tmp_path / "motivasyon.json"
    monkeypatch.setattr(poly_motivasyon, "OUT", out)
    monkeypatch.setattr(poly_motivasyon, "ROOT", tmp_path)
    cagri = []

    def fetch(simdi):
        cagri.append(simdi)
        return [{"takim": "Arsenal", "hedef": "şampiyon", "p": 0.5}], {"olay": 1}

    monkeypatch.setattr(poly_motivasyon, "fetch_uzun_vade", fetch)
    monkeypatch.setattr(poly_motivasyon, "motivasyon_skorlari",
                        lambda s: {"Arsenal": {"skor": 1.0, "hedef": "şampiyon", "p": 0.5}})
    assert poly_motivasyon.main([]) == 0
    veri = json.loads(out.read_text(encoding="utf-8"))
    assert veri["sozlesme"] == 1 and veri["takimlar"]["Arsenal"]["skor"] == 1.0
    assert poly_motivasyon.main([]) == 0
    assert len(cagri) == 1  # taze dosya: ikinci çalışma ağa çıkmaz
    assert poly_motivasyon.main(["--zorla"]) == 0
    assert len(cagri) == 2


def test_poly_motivasyon_bos_sonucta_dosyayi_bozmaz(tmp_path, monkeypatch):
    out = tmp_path / "motivasyon.json"
    eski = {"kontrol_utc": (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=2)).isoformat(), "takimlar": {"X": {}}}
    out.write_text(json.dumps(eski), encoding="utf-8")
    monkeypatch.setattr(poly_motivasyon, "OUT", out)
    monkeypatch.setattr(poly_motivasyon, "fetch_uzun_vade", lambda simdi: ([], {"hata": "yok"}))
    assert poly_motivasyon.main([]) == 0
    assert json.loads(out.read_text(encoding="utf-8")) == eski


def test_kalshi_tarama_yazar_ve_polymarket_bicimlerini_okur(tmp_path, monkeypatch):
    out = tmp_path / "kalshi.json"
    pm = tmp_path / "pm.json"
    pm.write_text(json.dumps({"markets": [{"q": "a"}, "bozuk"]}), encoding="utf-8")
    monkeypatch.setattr(kalshi_tarama, "OUT_PATH", out)
    monkeypatch.setattr(kalshi_tarama, "fetch_kalshi_soccer_markets", lambda strict: [{"ticker": "K1"}])
    goren = {}

    def cross(markets, rows, max_prob_diff, min_kalshi_volume):
        goren.update(rows=rows, diff=max_prob_diff, vol=min_kalshi_volume)
        return [{"ticker": "K1"}]

    monkeypatch.setattr(kalshi_tarama, "cross_confirm_polymarket", cross)
    assert kalshi_tarama.main(["--polymarket-json", str(pm), "--max-diff", "0.05"]) == 0
    veri = json.loads(out.read_text(encoding="utf-8"))
    assert veri["kalshi_soccer_count"] == 1 and veri["confirmed_count"] == 1
    assert goren == {"rows": [{"q": "a"}], "diff": 0.05, "vol": 100.0}
    assert kalshi_tarama._load_polymarket(tmp_path / "yok.json") == []
    (tmp_path / "kotu.json").write_text("{", encoding="utf-8")
    assert kalshi_tarama._load_polymarket(tmp_path / "kotu.json") == []
