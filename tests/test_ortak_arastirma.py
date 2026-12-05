"""Ortak araştırma alanı: şema, yazma yetkisi, uydurma kalkanı, birleştirme ve hatta bağlama (ağ YOK)."""

from __future__ import annotations

import copy
import datetime as dt
import json
import sys
from pathlib import Path

import pytest

from quantfoot.data import arastirma_notu as AN
from quantfoot.data import ortak_arastirma as ORT
from quantfoot.data.kadro_kontrol import kadro_karar, sabah_kadro_riski

ROOT = Path(__file__).resolve().parents[1]
_KO_DT = dt.datetime.now(ORT.TSI) + dt.timedelta(hours=4)
DAY = _KO_DT.date().isoformat()
KO = _KO_DT.isoformat(timespec="seconds")
MATCH = {"code": 3400001, "home": "Alfa FK", "away": "Beta SK", "league": "Test Lig", "kickoff_iso": KO,
         "price_tier": "keskin"}
CLAUDE = {"QUANTFOOT_AI": "claudetahmin"}
GEMINI = {"QUANTFOOT_AI": "geminitahmin"}

PAGE_A = ("Alfa FK haberleri. " + "Takım bu hafta yoğun çalıştı ve hazırlıklarını tamamladı. " * 20
          + "Teknik direktör açıkladı: kaleci Ahmet Yılmaz sakatlığı nedeniyle cumartesi günkü maçta forma giyemeyecek. "
          + "Orta saha oyuncusu Mehmet Kaya ise antrenmana katılmadı ve durumu belirsiz. " + "Diğer haberler. " * 30)
PAGE_B = ("Beta SK son dakika. " + "Kulüp açıklaması bugün yayımlandı ve taraftarlara duyuruldu. " * 20
          + "Goalkeeper Ahmet Yilmaz has been ruled out of Saturday's game with a thigh injury. " + "More news. " * 30)


def ts(hours_ago: float = 1.0) -> str:
    return (dt.datetime.now(ORT.TSI) - dt.timedelta(hours=hours_ago)).isoformat(timespec="seconds")


def fact(alan="eksik_oyuncu", takim="ev", deger=None, url="https://alfa.example.com/haber",
         alinti="kaleci Ahmet Yılmaz sakatlığı nedeniyle cumartesi günkü maçta forma giyemeyecek", hours_ago=1.0):
    return {"alan": alan, "takim": takim,
            "deger": deger if deger is not None else {"oyuncu": "Ahmet Yılmaz", "durum": "oynamiyor", "onem": 3},
            "kaynak_url": url, "alinti": alinti, "erisim_zamani": ts(hours_ago)}


def doc(ai="claudetahmin", olgular=None, bulunamayan=None):
    return {"surum": 1, "tarih": DAY, "ai": ai, "olusturma_zamani": ts(0.5),
            "mac": {"nesine_kodu": MATCH["code"], "ev": MATCH["home"], "deplasman": MATCH["away"],
                    "kickoff_iso": KO, "lig": MATCH["league"]},
            "olgular": olgular if olgular is not None else [fact()],
            "bulunamayan_alanlar": bulunamayan if bulunamayan is not None else []}


def fake_fetch(pages: dict[str, tuple[int, str]]):
    def f(url):
        return pages.get(url, (0, ""))
    return f


FULL_BUL = ["supheli_oyuncu", "kaleci_durumu", "tahmini_ilk11", "avrupa_kupa_yuku"]


# ---------------------------------------------------------------- şema
@pytest.mark.parametrize("bad_key", ["tercih", "olasilik", "oran", "ev_kazanir", "tahmin", "p", "ev"])
def test_forbidden_keys_rejected_anywhere(bad_key):
    d = doc()
    d["olgular"][0]["deger"][bad_key] = 0.7
    assert any("yasak anahtar" in e for e in ORT.validate_doc(d, DAY))
    d2 = doc()
    d2[bad_key] = "MS 1"
    assert any("yasak anahtar" in e for e in ORT.validate_doc(d2, DAY))


def test_match_identity_ev_allowed_and_valid_doc_passes():
    assert ORT.validate_doc(doc(), DAY) == []


@pytest.mark.parametrize("field,value,msg", [
    ("kaynak_url", None, "kaynak_url"), ("kaynak_url", "ftp://x.com/a", "kaynak_url"), ("alinti", None, "alinti"),
    ("alinti", "kısa", "alinti"), ("erisim_zamani", None, "erisim_zamani"), ("alan", "tahmin_alani", "alan"),
])
def test_fact_missing_source_or_quote_rejected(field, value, msg):
    d = doc()
    if value is None:
        d["olgular"][0].pop(field)
    else:
        d["olgular"][0][field] = value
    assert any(msg in e for e in ORT.validate_doc(d, DAY))


def test_access_time_window():
    d = doc(olgular=[fact(hours_ago=-3)])
    assert any("gelecekte" in e for e in ORT.validate_doc(d, DAY))
    fixed_day = "2026-12-05"
    now = dt.datetime(2026, 12, 5, 12, tzinfo=ORT.TSI)
    old = fact()
    old["erisim_zamani"] = "2026-11-20T10:00:00+03:00"
    d_old = {**doc(olgular=[old]), "tarih": fixed_day}
    assert any("günden eski" in e for e in ORT.validate_doc(d_old, fixed_day, now=now))


def test_fotmob_url_rejected_in_ortak_arastirma():
    fm_fact = fact(url="https://www.fotmob.com/matches/alfa-vs-beta/12345")
    errs = ORT.validate_doc(doc(olgular=[fm_fact]), DAY)
    assert any("FotMob" in e for e in errs)


# ---------------------------------------------------------------- yazma yetkisi
def test_write_own_and_refuse_others(tmp_path):
    p = ORT.write_own(doc(), tmp_path, environ=CLAUDE)
    assert p == tmp_path / DAY / str(MATCH["code"]) / "claudetahmin.json"
    with pytest.raises(PermissionError):
        ORT.write_own(doc(ai="geminitahmin"), tmp_path, environ=CLAUDE)
    assert not (tmp_path / DAY / str(MATCH["code"]) / "geminitahmin.json").exists()
    bad = doc()
    bad["olgular"][0]["oran"] = 1.5
    with pytest.raises(ValueError):
        ORT.write_own(bad, tmp_path, environ=CLAUDE)


def test_cli_yaz_refuses_other_ai(tmp_path, monkeypatch):
    sys.path.insert(0, str(ROOT / "scripts"))
    import ortak_arastirma as CLI

    f = tmp_path / "g.json"
    f.write_text(json.dumps(doc(ai="geminitahmin")), encoding="utf-8")
    monkeypatch.setenv("QUANTFOOT_AI", "claudetahmin")
    with pytest.raises(SystemExit) as e:
        CLI.main(["--tarih", DAY, "--yaz", str(f), "--kok", str(tmp_path / "kok")])
    assert "yazılmadı" in str(e.value)


# ---------------------------------------------------------------- doğrulayıcı
def test_quote_normalization_and_fuzzy():
    assert ORT.quote_found("KALECİ ahmet yilmaz SAKATLIĞI nedeniyle", PAGE_A)[0]
    assert ORT.quote_found("kaleci Ahmet Yılmaz sakatligi nedeniyle cumartesi gunku macta forma giyemeyecek!", PAGE_A)[0]
    assert not ORT.quote_found("kaleci Ahmet Yılmaz ilk 11'de sahaya çıkacak ve maça hazır görünüyor", PAGE_A)[0]


def test_verification_statuses(tmp_path):
    good = fact()
    fake = fact(alinti="Ahmet Yılmaz takımla birlikte tam antrenman yaptı ve maça hazır", url="https://alfa.example.com/haber")
    blocked = fact(url="https://blocked.example.com/x")
    js = fact(url="https://js.example.com/x")
    ORT.write_own(doc(olgular=[good, fake, blocked, js]), tmp_path, environ=CLAUDE)
    pages = {"https://alfa.example.com/haber": (200, PAGE_A), "https://blocked.example.com/x": (403, ""),
             "https://js.example.com/x": (200, "<div id=app></div>")}
    rep = ORT.run_verification(DAY, tmp_path, fetch=fake_fetch(pages))
    st = [f["durum"] for f in rep["dosyalar"][0]["olgular"]]
    assert st == ["dogrulandi", "alinti_bulunamadi", "erisilemedi", "erisilemedi"]
    assert (tmp_path / DAY / "dogrulama.md").read_text(encoding="utf-8").count("KIRMIZI") == 1
    # çevrimdışı tekrar: önceki çevrimiçi sonuçlar korunur
    rep2 = ORT.run_verification(DAY, tmp_path, online=False)
    assert [f["durum"] for f in rep2["dosyalar"][0]["olgular"]] == st


def test_cli_dogrula_exit_code(tmp_path, monkeypatch):
    sys.path.insert(0, str(ROOT / "scripts"))
    import ortak_arastirma_dogrula as DOG

    ORT.write_own(doc(), tmp_path, environ=CLAUDE)
    assert DOG.main(["--tarih", DAY, "--cevrimdisi", "--kok", str(tmp_path)]) == 0
    p = tmp_path / DAY / str(MATCH["code"]) / "claudetahmin.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    d["olgular"][0]["tahmin"] = "MS 1"  # elle bozulmuş dosya
    p.write_text(json.dumps(d), encoding="utf-8")
    assert DOG.main(["--tarih", DAY, "--cevrimdisi", "--kok", str(tmp_path)]) == 1


def test_cached_fetch_uses_cache(tmp_path):
    calls = []

    def f(url):
        calls.append(url)
        return 200, PAGE_A
    assert ORT.cached_fetch("https://a.example.com/1", f, tmp_path)[0] == 200
    assert ORT.cached_fetch("https://a.example.com/1", f, tmp_path)[1] == PAGE_A
    assert len(calls) == 1


# ---------------------------------------------------------------- birleştirme
def _setup(tmp_path, docs_by_ai, pages):
    for ai, d in docs_by_ai.items():
        ORT.write_own(d, tmp_path, environ={"QUANTFOOT_AI": ai})
    ORT.run_verification(DAY, tmp_path, fetch=fake_fetch(pages))
    return ORT.day_summaries(DAY, [MATCH], tmp_path)[str(MATCH["code"])]


PAGES = {"https://alfa.example.com/haber": (200, PAGE_A), "https://beta.example.org/news": (200, PAGE_B)}
F_B = dict(url="https://beta.example.org/news",
           alinti="Goalkeeper Ahmet Yilmaz has been ruled out of Saturday's game with a thigh injury")


def test_merge_confirmed_by_two_domains(tmp_path):
    s = _setup(tmp_path, {"claudetahmin": doc(olgular=[fact(), fact(**F_B)], bulunamayan=FULL_BUL)}, PAGES)
    assert [f["etiket"] for f in s["olgular"]] == ["teyitli"]
    assert s["durum"] == "tam" and s["arastirildi"]


def test_merge_confirmed_by_two_ais_and_single_source(tmp_path):
    s = _setup(tmp_path, {"claudetahmin": doc(), "geminitahmin": doc(ai="geminitahmin")}, PAGES)
    assert s["olgular"][0]["etiket"] == "teyitli" and s["olgular"][0]["ai_sayisi"] == 2
    assert s["durum"] == "kismen"  # çekirdek alanlar kapsanmadı: araştırıldı sayılmaz
    s1 = _setup(tmp_path / "b", {"claudetahmin": doc()}, PAGES)
    assert s1["olgular"][0]["etiket"] == "tek_kaynak"
    assert "hava_zemin" in s1["kapsam"]["hic_bakilmadi"]


def test_merge_conflict_and_newer_news_wins(tmp_path):
    playing = fact(deger={"oyuncu": "Ahmet Yilmaz", "durum": "oynuyor"},
                   alinti="Orta saha oyuncusu Mehmet Kaya ise antrenmana katılmadı", hours_ago=0.5)
    s = _setup(tmp_path, {"claudetahmin": doc(), "geminitahmin": doc(ai="geminitahmin", olgular=[playing])}, PAGES)
    assert s["durum"] == "celiski" and s["celiski"][0]["durumlar"] == ["oynamiyor", "oynuyor"]
    old_out = fact(hours_ago=30)
    s2 = _setup(tmp_path / "b", {"claudetahmin": doc(olgular=[old_out]),
                                 "geminitahmin": doc(ai="geminitahmin", olgular=[playing])}, PAGES)
    assert not s2["celiski"]
    assert s2["olgular"][0]["deger"]["durum"] == "oynuyor"


def test_fabricated_fact_never_merged(tmp_path):
    fake = fact(alinti="kaleci Ahmet Yılmaz kırmızı kart cezası nedeniyle iki maç oynayamayacak")
    s = _setup(tmp_path, {"claudetahmin": doc(olgular=[fake], bulunamayan=FULL_BUL)}, PAGES)
    assert s["olgular"] == [] and s["sayilar"]["alinti_bulunamadi"] == 1 and not s["arastirildi"]


# ---------------------------------------------------------------- hatta bağlama
def test_overlay_into_note_and_morning_filter(tmp_path):
    doubt = fact(alan="supheli_oyuncu", deger={"oyuncu": "Mehmet Kaya", "onem": 2},
                 alinti="Orta saha oyuncusu Mehmet Kaya ise antrenmana katılmadı ve durumu belirsiz")
    cup_day = (dt.date.fromisoformat(DAY) - dt.timedelta(days=2)).isoformat()
    cup = fact(alan="avrupa_kupa_yuku", deger={"yarisma": "UEFA Konferans Ligi", "mac_tarihi": cup_day},
               alinti="Takım bu hafta yoğun çalıştı ve hazırlıklarını tamamladı")
    _setup(tmp_path, {"claudetahmin": doc(olgular=[fact(), fact(**F_B), doubt, cup],
                                          bulunamayan=["tahmini_ilk11", "kaleci_durumu"])}, PAGES)
    notes = AN.load_day(DAY, tmp_path / "ai_notlari", matches=[copy.deepcopy(MATCH)], ortak_root=tmp_path)
    n = notes[str(MATCH["code"])]
    ev = n["takimlar"]["ev"]
    assert ev["kesin_eksik"][0]["oyuncu"] == "Ahmet Yılmaz" and ev["kesin_eksik"][0]["onem"] == 3
    assert ev["supheli"][0]["oyuncu"] == "Mehmet Kaya"
    assert ev["rotasyon"]["dinlenme_gun"] == 2 and ev["rotasyon"]["avrupa_maci"] == "UEFA Konferans Ligi"
    assert len(AN.source_domains(n)) >= 2
    assert AN.validate(n) == [] and AN.matches_fixture(n, MATCH)
    assert AN.is_researched(n) and AN.is_sourced_research(n, MATCH)
    assert AN.has_full_research(copy.deepcopy(MATCH), n)
    risk = sabah_kadro_riski({}, "MS 1", note=n)
    assert any("Mehmet Kaya" in v for v in risk["veto"]) and any("Avrupa/kupa" in v for v in risk["veto"])
    assert kadro_karar({}, "MS 1", note=n)["karar"] == "veto"


def test_overlay_keeps_ai_note_and_unreachable_only_warns(tmp_path):
    ai_root = tmp_path / "ai_notlari"
    own = AN.empty_note(DAY, MATCH["code"], MATCH["home"], MATCH["away"], KO, MATCH["league"])
    own = AN.merge_patch(own, {"hakem": {"ad": "Hakem X"}}, who="claudetahmin")
    AN.save(own, DAY, ai_root)
    blocked = fact(url="https://blocked.example.com/x")
    _setup(tmp_path, {"claudetahmin": doc(olgular=[blocked])}, {"https://blocked.example.com/x": (403, "")})
    n = AN.load_day(DAY, ai_root, matches=[copy.deepcopy(MATCH)], ortak_root=tmp_path)[str(MATCH["code"])]
    assert n["hakem"]["ad"] == "Hakem X" and n["takimlar"]["ev"]["kesin_eksik"] == []
    risk = sabah_kadro_riski({}, "MS 1", note=n)
    assert risk["veto"] == [] and any("doğrulanamadı" in w for w in risk["uyari"])
    assert kadro_karar({}, "MS 1", note=n)["karar"] == "uyari"


def test_empty_shell_not_counted_researched(tmp_path):
    _setup(tmp_path, {"claudetahmin": doc(olgular=[], bulunamayan=list(ORT.ALANLAR))}, PAGES)
    n = AN.load_day(DAY, tmp_path / "x", matches=[copy.deepcopy(MATCH)], ortak_root=tmp_path)[str(MATCH["code"])]
    assert not AN.is_researched(n)
    assert not AN.has_full_research(copy.deepcopy(MATCH), n)


def test_other_fixture_ignored(tmp_path):
    _setup(tmp_path, {"claudetahmin": doc()}, PAGES)
    other = {**MATCH, "home": "Gama FK"}
    assert AN.load_day(DAY, tmp_path / "x", matches=[other], ortak_root=tmp_path) == {}


# ---------------------------------------------------------------- liste komutu
def test_liste_skips_no_match(tmp_path):
    sys.path.insert(0, str(ROOT / "scripts"))
    import ortak_arastirma as CLI

    _setup(tmp_path, {"claudetahmin": doc(olgular=[fact(), fact(**F_B)], bulunamayan=FULL_BUL)}, PAGES)
    ms = [MATCH, {**MATCH, "code": 3400002, "home": "C", "away": "D", "price_tier": "dusuk_guven"},
          {**MATCH, "code": 3400003, "home": "E", "away": "F", "price_tier": "global_buro",
           "selections": [{"fair_prob": 0.74, "odds": 1.30}]},
          {"code": 9, "home": "Özel", "away": "", "price_tier": "ozel_bahis"}]
    rows = CLI.list_rows(DAY, ms, oncelik=True, root=tmp_path)
    assert [r["kod"] for r in rows] == ["3400001", "3400003", "3400002"]
    assert rows[0]["durum"] == "tam" and rows[1]["aday"] and rows[2]["durum"] == "arastirilmadi"
