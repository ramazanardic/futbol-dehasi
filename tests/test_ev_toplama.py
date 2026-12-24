import datetime as dt
import gzip
import json

from quantfoot.data import ev_toplama as ET

UTC = dt.timezone.utc


def _payload():
    return {"d": [
        {"C": 101, "ST": "MS", "D": "20261216", "HT": "Ev", "AT": "Dep", "L": "Türkiye Süper Lig", "X": 1,
         "ES": [{"T": 1, "H": 2, "A": 1}, {"T": 2, "H": 1, "A": 0}, {"T": 3, "H": 2, "A": 1}]},
        {"C": 102, "ST": "Başlamadı.", "D": "20261216", "HT": "A", "AT": "B", "L": "Lig", "ES": []},
        {"C": 103, "ST": "Ert.", "D": "20261216", "HT": "C", "AT": "D", "L": "Lig", "ES": []},
        {"C": 104, "ST": "MS", "D": "20261216", "HT": "Arsenal W", "AT": "Chelsea W", "L": "WSL",
         "ES": [{"T": 2, "H": 0, "A": 0}, {"T": 3, "H": 1, "A": 0}]},
        {"C": 105, "ST": "MS", "D": "20261216", "HT": "E", "AT": "F", "L": "Kadınlar Süper Ligi",
         "ES": [{"T": 2, "H": 0, "A": 0}, {"T": 3, "H": 1, "A": 0}]},
        {"C": 106, "ST": "UZT", "D": "20261216", "HT": "G", "AT": "H", "L": "Kupa",
         "ES": [{"T": 1, "H": 2, "A": 1}, {"T": 2, "H": 0, "A": 1}, {"T": 3, "H": 1, "A": 1}]},
    ]}


def test_sonuc_satirlari_90_dakika_ilk_yari_ve_kadin_futbolu_disi():
    rows = {r["kod"]: r for r in ET.sonuc_satirlari(_payload(), "2026-12-16")}
    assert set(rows) == {101, 103, 106}  # başlamamış ve kadın maçları yok
    assert rows[101]["ms"] == [2, 1] and rows[101]["iy"] == [1, 0] and rows[101]["ham"] == {"D": "20261216", "X": 1}
    assert rows[103]["st"] == "Ert." and "ms" not in rows[103]
    assert rows[106]["ms"] == [1, 1]  # uzatma skoru değil 90 dakika
    assert rows[101]["gun"] == "2026-12-16"


def test_sonuc_yalniz_yeni_ya_da_degisen_yazilir(tmp_path):
    now = dt.datetime(2026, 12, 17, 12, tzinfo=UTC)
    rows = ET.sonuc_satirlari(_payload(), "2026-12-16")
    assert ET.sonuc_yaz(tmp_path, rows, now) == 3
    assert ET.sonuc_yaz(tmp_path, rows, now) == 0
    p = _payload()
    p["d"][2]["ST"] = "İpt."
    assert ET.sonuc_yaz(tmp_path, ET.sonuc_satirlari(p, "2026-12-16"), now) == 1
    saved = ET.satirlar(tmp_path, ET.SONUC)
    assert [r["kod"] for r in saved] == [101, 103, 106, 103] and saved[-1]["st"] == "İpt."
    assert (tmp_path / "nesine_sonuc" / "2026-12" / "2026-12-16.jsonl").exists()


def test_sonuc_gunleri_ilk_doldurma_sonra_seyrek():
    now = dt.datetime(2026, 12, 17, 12, tzinfo=UTC)
    ilk = ET.sonuc_gunleri(now, {})
    assert ilk[0] == "2026-12-03" and ilk[-1] == "2026-12-17" and len(ilk) == 15
    yerel = {"dolduruldu": "x", "son_sonuc": "2026-12-17T11:50:00Z", "son_geriye": "2026-12-17T10:00:00Z"}
    assert ET.sonuc_gunleri(now, yerel) == []
    yerel["son_sonuc"] = "2026-12-17T11:00:00Z"
    assert ET.sonuc_gunleri(now, yerel) == ["2026-12-16", "2026-12-17"]
    yerel["son_geriye"] = "2026-12-17T05:00:00Z"
    assert ET.sonuc_gunleri(now, yerel) == ["2026-12-14", "2026-12-15", "2026-12-16", "2026-12-17"]


def _kayit(kok, rows, durum):
    (kok / "2026-12").mkdir(parents=True, exist_ok=True)
    with (kok / "2026-12" / "2026-12-17.jsonl").open("w", encoding="utf-8") as fh:
        for r in rows:
            fh.write(json.dumps(r) + "\n")
    (kok / "durum.json").write_text(json.dumps(durum), encoding="utf-8")


def test_tur_kapanis_teyidi_ve_sonuc(tmp_path):
    nk = tmp_path / "nesine_kayit"
    kok = tmp_path / "ev"
    ko = "2026-12-17T15:00:00Z"
    _kayit(nk, [{"t": "2026-12-17T10:00:00Z", "kod": 7, "ko": ko, "home": "A", "away": "B", "lig": "Lig",
                 "x12": [2.0, 3.2, 3.5]}], {"son_tur_utc": "2026-12-17T14:57:00Z", "yakin": [7]})
    calls = []

    def fetch(day):
        calls.append(day)
        return _payload()

    yerel: dict = {}
    t1 = dt.datetime(2026, 12, 17, 14, 58, tzinfo=UTC)
    out = ET.tur(kok, nk, yerel, t1, fetch=fetch)
    assert out["teyit"] == 0 and out["sonuc"] == 3 and len(calls) == 15 and yerel["dolduruldu"]
    assert yerel["gorulen"]["7"]["son"] == "2026-12-17T14:57:00Z"
    # maç başladı: tek teyit satırı
    t2 = dt.datetime(2026, 12, 17, 15, 10, tzinfo=UTC)
    (nk / "durum.json").write_text(json.dumps({"son_tur_utc": "2026-12-17T15:07:00Z", "yakin": []}))
    out = ET.tur(kok, nk, yerel, t2, fetch=fetch)
    assert out["teyit"] == 1 and out["sonuc_gun"] == 0
    assert ET.tur(kok, nk, yerel, t2, fetch=fetch)["teyit"] == 0
    teyit = ET.satirlar(kok, ET.TEYIT)
    assert teyit == [{"kod": 7, "ko": ko, "son_gorulme": "2026-12-17T14:57:00Z", "dk": 3.0}]


def test_tur_ag_hatasi_doldurmayi_tamamlanmis_saymaz(tmp_path):
    def fetch(day):
        if day == "2026-12-10":
            raise ConnectionError("x")
        return _payload()

    yerel: dict = {}
    out = ET.tur(tmp_path / "ev", tmp_path / "nk", yerel, dt.datetime(2026, 12, 17, 12, tzinfo=UTC), fetch=fetch)
    assert out["hata"] == ["2026-12-10: ConnectionError: x"] and "dolduruldu" not in yerel


def test_tur_bicimi_bozuk_ya_da_bos_yaniti_hata_sayar(tmp_path):
    """Akışın biçimi değişirse tur "başarılı, 0 maç" deyip günü kapatmamalı."""
    yerel = {"dolduruldu": "2026-12-16T12:00:00Z", "son_geriye": "2026-12-17T11:59:00Z"}
    now = dt.datetime(2026, 12, 17, 12, tzinfo=UTC)
    out = ET.tur(tmp_path / "ev", tmp_path / "nk", yerel, now, fetch=lambda day: {"data": [1], "ok": True})
    assert len(out["hata"]) == 2 and "data, ok" in out["hata"][0] and "son_sonuc" not in yerel
    # Bugün henüz maç olmayabilir; dün boş gelirse hatadır ve gün unutulmaz.
    out = ET.tur(tmp_path / "ev", tmp_path / "nk", yerel, now, fetch=lambda day: {"d": []})
    assert [h[:10] for h in out["hata"]] == ["2026-12-16"] and yerel["eksik_gunler"] == ["2026-12-16"]
    out = ET.tur(tmp_path / "ev", tmp_path / "nk", yerel, now + dt.timedelta(minutes=30), fetch=lambda day: _payload())
    assert "hata" not in out and "eksik_gunler" not in yerel


def test_bilgisayar_kapaliyken_kacan_gunler_sorulur():
    now = dt.datetime(2026, 12, 24, 12, tzinfo=UTC)
    durum = {"dolduruldu": "2026-12-01T12:00:00Z", "son_sonuc": "2026-12-18T20:00:00Z", "son_geriye": "2026-12-18T20:00:00Z"}
    assert ET.sonuc_gunleri(now, durum) == [
        "2026-12-23", "2026-12-24", "2026-12-22", "2026-12-21", "2026-12-20", "2026-12-19", "2026-12-18"]
    durum["son_sonuc"] = "2026-10-01T00:00:00Z"
    assert len(ET.sonuc_gunleri(now, durum)) == ET.GERIYE_GUN + 1
    taze = {"dolduruldu": "x", "son_sonuc": "2026-12-24T11:59:00Z", "son_geriye": "2026-12-24T11:59:00Z",
            "eksik_gunler": ["2026-12-20"]}
    assert ET.sonuc_gunleri(now, taze) == []
    taze["son_sonuc"] = "2026-12-24T11:00:00Z"
    assert ET.sonuc_gunleri(now, taze) == ["2026-12-23", "2026-12-24", "2026-12-20"]


def test_eski_gunler_sikistirilir(tmp_path):
    now = dt.datetime(2026, 12, 17, 12, tzinfo=UTC)
    ET.sonuc_yaz(tmp_path, ET.sonuc_satirlari(_payload(), "2026-12-10"), now)
    p = _payload()
    for m in p["d"]:
        m["D"], m["C"] = "20261210", m["C"] + 1000
    ET.sonuc_yaz(tmp_path, ET.sonuc_satirlari(p, "2026-12-10"), now)
    ET.sikistir(tmp_path, now)
    gz = tmp_path / "nesine_sonuc" / "2026-12" / "2026-12-10.jsonl.gz"
    assert gz.exists() and (tmp_path / "nesine_sonuc" / "2026-12" / "2026-12-16.jsonl").exists()
    with gzip.open(gz, "rt", encoding="utf-8") as fh:
        assert len(fh.read().splitlines()) == 3


def test_betik_yerel_durumu_saklar_ve_oran_kaydi_hatada_durmaz(tmp_path, monkeypatch):
    import importlib.util
    import subprocess
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    spec = importlib.util.spec_from_file_location("ev_toplama_betik", root / "scripts" / "ev_toplama.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    monkeypatch.setattr(ET, "fetch_results", lambda day: _payload())
    monkeypatch.setattr(mod.time, "sleep", lambda s: None)
    yerel = tmp_path / "yerel" / "durum.json"
    assert mod.main(["--kok", str(tmp_path / "ev"), "--nesine-kayit", str(tmp_path / "nk"), "--yerel", str(yerel)]) == 0
    assert json.loads(yerel.read_text(encoding="utf-8"))["dolduruldu"]
    assert len(ET.satirlar(tmp_path / "ev", ET.SONUC)) == 3
    ozet = json.loads((tmp_path / "ev" / "son_tur.json").read_text(encoding="utf-8"))
    assert ozet["sonuc"] == 3 and ozet["dolduruldu"] and "hata" not in ozet

    def kopuk(day):
        raise OSError("ağ yok")

    monkeypatch.setattr(ET, "fetch_results", kopuk)
    monkeypatch.setattr(ET, "sonuc_gunleri", lambda now, durum: ["2026-12-17"])
    assert mod.main(["--kok", str(tmp_path / "ev"), "--nesine-kayit", str(tmp_path / "nk"), "--yerel", str(yerel)]) == 0
    ozet = json.loads((tmp_path / "ev" / "son_tur.json").read_text(encoding="utf-8"))
    assert ozet["hata"] == ["2026-12-17: OSError: ağ yok"]

    spec = importlib.util.spec_from_file_location("oran_kaydi_betik", root / "scripts" / "oran_kaydi.py")
    ok = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ok)

    def zaman_asimi(*a, **k):
        raise subprocess.TimeoutExpired("x", 1)

    monkeypatch.setattr(ok.subprocess, "run", zaman_asimi)
    assert ok.ek_toplama(dt.datetime(2026, 12, 17, tzinfo=UTC)) == "ek veri: TimeoutExpired"


def test_tur_sure_dolunca_kalan_gunleri_sonraki_tura_birakir(tmp_path):
    now = dt.datetime(2026, 12, 17, 12, tzinfo=UTC)
    zaman = iter(range(0, 10_000, 50))  # her sorgu 50 sn sürüyor gibi
    yerel: dict = {}
    out = ET.tur(tmp_path / "ev", tmp_path / "nk", yerel, now, fetch=lambda day: _payload(),
                 saat=lambda: next(zaman), sure_sn=180)
    assert out["ertelenen"] == 15 - 3 and "dolduruldu" not in yerel and yerel["son_sonuc"]
    # Sonraki tur okunmuş eski günleri atlar; yarıda kalan doldurma sonunda tamamlanır.
    sorulan: list[str] = []

    def kayit(day):
        sorulan.append(day)
        return _payload()

    for _ in range(6):
        if yerel.get("dolduruldu"):
            break
        zaman = iter(range(0, 10_000, 50))
        ET.tur(tmp_path / "ev", tmp_path / "nk", yerel, now, fetch=kayit, saat=lambda: next(zaman), sure_sn=180)
    assert yerel.get("dolduruldu") and "dolan_gunler" not in yerel
    eski = [d for d in sorulan if d < "2026-12-16"]
    assert len(eski) == len(set(eski)) == 13 - 3


def test_sonuc_kanitlari_drops_conflicts_and_records_half_time_sighting(tmp_path):
    def row(kod, t, ms, iy=None, st="MS", gun="2026-12-12"):
        r = {"kod": kod, "gun": gun, "st": st, "es": [], "home": "A", "away": "B", "lig": "L", "t": t, "ms": ms}
        if iy:
            r["iy"] = iy
        return r

    day = tmp_path / ET.SONUC / "2026-12" / "2026-12-12.jsonl"
    day.parent.mkdir(parents=True)
    rows = [row(1, "2026-12-12T19:00:00+00:00", [2, 1]), row(1, "2026-12-12T19:30:00+00:00", [2, 1], [1, 0]),
            row(2, "2026-12-12T19:00:00+00:00", [1, 1]), row(2, "2026-12-12T19:30:00+00:00", [2, 1]),
            row(3, "2026-12-12T19:00:00+00:00", [0, 0], st="ERT"),
            {**row(4, "2026-12-12T19:00:00+00:00", [1, 0]), "lig": "Kadınlar Ligi"}]
    day.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
    got = ET.sonuc_kanitlari(tmp_path)
    assert set(got) == {"1"}
    assert got["1"]["ft"] == [2, 1] and got["1"]["ht"] == [1, 0]
    assert got["1"]["ilk_gorulme"] == "2026-12-12T19:00:00+00:00"
    assert got["1"]["ht_gorulme"] == "2026-12-12T19:30:00+00:00"
