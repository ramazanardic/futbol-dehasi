"""scripts/gunun_maclari.py: maç listesi, kaynak birleştirme, takım eşleştirme ve adım hatasına dayanıklılık."""

import datetime as dt
import json
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import gunun_maclari as G  # noqa: E402

NOW = dt.datetime(2026, 12, 11, 14, 0, tzinfo=dt.timezone.utc)


def _ref(home, away, ko, source="Matchbook (borsa)", x12=(2.1, 3.4, 3.6), ou=(2.5, [1.9, 1.95]), **kw):
    row = {"home": home, "away": away, "kickoff_utc": ko, "source": source, "x12": list(x12),
           "ou": [ou[0], list(ou[1])] if ou else None, "fetched_utc": "2026-12-11T12:00:00+00:00", **kw}
    if "TheOddsAPI" in source:
        member = {"source": source, "at": row["fetched_utc"]}
        row.setdefault("quote_members", [member])
        row.setdefault("ou_quote_members", [member] if ou else [])
    return row


def _ctx(tmp_path, refs, **over):
    path = tmp_path / "references.json"
    path.write_text(json.dumps({"generated_utc": "2026-12-11T12:00:00+00:00", "references": refs}), encoding="utf-8")
    args = G.build_parser().parse_args(["--referans", str(path), "--git-yok", "--cikti", str(tmp_path / "out")])
    for k, v in over.items():
        setattr(args, k, v)
    return G.Ctx(args=args, now=NOW, day=dt.date(2026, 12, 11))


def test_same_match_merges_sources_and_short_names():
    a = _ref("Jong AZ Alkmaar", "NAC Breda", "2026-12-11T19:00:00+00:00")
    b = _ref("Jong AZ Alkmaar", "NAC", "2026-12-11T19:00:00+00:00", source="Smarkets (borsa)")
    c = _ref("Admira Wacker", "Floridsdorfer AC", "2026-12-11T17:30:00+00:00")
    d = _ref("FC Flyeralarm Admira", "Floridsdorfer AC", "2026-12-11T17:30:00+00:00")
    e = _ref("Jong AZ Alkmaar", "NAC Breda", "2026-12-12T19:00:00+00:00")  # başka gün
    assert G.same_match(a, b) and G.same_match(c, d)
    assert not G.same_match(a, e) and not G.same_match(a, c)
    assert len(G.group_references([a, b, c, d, e])) == 3


def test_match_list_keeps_today_unstarted_and_prefers_sharpest_source(tmp_path):
    refs = [
        _ref("Elche CF", "Sevilla", "2026-12-11T20:00:00+00:00", ou=None),
        _ref("Elche", "Sevilla FC", "2026-12-11T20:00:00+00:00", source="Pinnacle (TheOddsAPI)",
             x12=(2.5, 3.2, 3.0), ou=None, league="SP1"),
        _ref("Elche CF", "Sevilla", "2026-12-11T20:00:00+00:00", source="Smarkets (borsa)", ou=(2.5, [2.0, 1.85])),
        _ref("Udinese", "Frosinone", "2026-12-11T10:00:00+00:00"),  # başlamış
        _ref("Genk", "Leuven", "2026-12-12T19:45:00+00:00"),  # yarın
        _ref("Bad", "Odds", "2026-12-11T20:00:00+00:00", x12=(0, 3, 3)),
    ]
    ctx = _ctx(tmp_path, refs)
    note = G.st_mac_listesi(ctx)
    assert len(ctx.matches) == 1 and ctx.skipped_started == 1
    m = ctx.matches[0]
    assert m.source.startswith("Pinnacle") and m.x12 == [2.5, 3.2, 3.0]
    assert m.ou25 == [2.0, 1.85]  # 2.5 fiyatı başka kaynaktan tamamlanır
    assert m.league == "SP1" and "1 maç" in note


def test_best_team_rejects_one_shared_word():
    names = {"Real Salt Lake": {}, "Udinese Calcio": {}, "Fortuna Sittard": {}}
    assert G.best_team("Al-Salt SC", names) is None
    assert G.best_team("Fortuna Düsseldorf", names) is None
    assert G.best_team("Udinese", names) == "Udinese Calcio"
    assert G.best_team("Jong Ajax", {"Ajax Amsterdam": {}}) is None  # yedek takım A takımına eşleşmez


def test_failed_stage_does_not_stop_the_rest_and_is_reported(tmp_path):
    ctx = _ctx(tmp_path, [_ref("Elche CF", "Sevilla", "2026-12-11T20:00:00+00:00")])

    def boom(_ctx):
        raise RuntimeError("Nesine kapalı")

    stages = [("mac_listesi", G.st_mac_listesi), ("deger", boom), ("kapanis", G.st_kapanis), ("yari", G.st_yari),
              ("tam_dosya", G.st_tam_dosya)]
    done = G.run_stages(ctx, stages, log=lambda *_: None)
    assert [s.status for s in done] == ["tamam", "hata", "tamam", "tamam", "atlandı"]
    m = ctx.matches[0]
    assert abs(sum(m.kapanis[k] for k in ("MS 1", "MS X", "MS 2")) - 1) < 1e-6 and "İY/MS 2/1" in m.yari
    path = G.st_rapor(ctx, done)
    text = path.read_text(encoding="utf-8")
    assert "## Eksik kalanlar" in text and "deger (hata): RuntimeError: Nesine kapalı" in text
    assert "Nesine: bülten oranı yok" in text  # gerçek bülten oranı yoksa öneri verilmez
    assert json.loads((path.parent / "rapor.json").read_text(encoding="utf-8"))["maclar"][0]["home"] == "Elche CF"


def test_value_stage_uses_saved_bulletin_and_low_price_still_needs_value(tmp_path):
    ctx = _ctx(tmp_path, [_ref("Elche CF", "Sevilla", "2026-12-11T20:00:00+00:00", source="Pinnacle (TheOddsAPI)",
                               x12=(1.25, 6.0, 12.0), ou=(2.5, [1.9, 1.95]))])
    G.st_mac_listesi(ctx)
    G.st_kapanis(ctx)
    bulten = {"sg": {"EA": [{"TYPE": 1, "C": 1, "HN": "Elche", "AN": "Sevilla", "LN": "İspanya",
                             "ESD": "2026-12-11T23:00:00+03:00",
                             "MA": [{"MTID": 1, "MS": 1, "OCA": [{"N": 1, "O": 1.20}, {"N": 2, "O": 6.5},
                                                                  {"N": 3, "O": 14.0}]}]}]}}
    path = tmp_path / "bulten.json"
    path.write_text(json.dumps(bulten), encoding="utf-8")
    ctx.args.bulten = path
    G.st_deger(ctx)
    m = ctx.matches[0]
    assert m.nesine["MS 1"] == 1.20
    # Sabit alt oran yok: 1,20'lik MS 1 aday olur, ama beklenen değeri negatif olduğu için önerilmez.
    assert m.tercih["en_olasi"]["market"] == "MS 1"
    assert all(p["market"] != "MS 1" for p in m.tercih.get("degerli") or [])


def test_match_without_goal_price_gets_no_goal_markets_or_goal_picks(tmp_path):
    ctx = _ctx(tmp_path, [_ref("Elche CF", "Sevilla", "2026-12-11T20:00:00+00:00", source="Pinnacle (TheOddsAPI)",
                               x12=(2.1, 3.4, 3.6), ou=None)])
    G.st_mac_listesi(ctx)
    G.st_kapanis(ctx)
    G.st_yari(ctx)
    m = ctx.matches[0]
    assert m.ou25 is None
    assert set(m.kapanis) == {"MS 1", "MS X", "MS 2"}
    assert "İY 1" in m.yari and "İY/MS 2/1" in m.yari
    assert not any(w in k for k in m.yari for w in ("Üst", "Alt", "KG", "Skor"))
    bulten = {"sg": {"EA": [{"TYPE": 1, "C": 1, "HN": "Elche", "AN": "Sevilla", "LN": "İspanya",
                             "ESD": "2026-12-11T23:00:00+03:00",
                             "MA": [{"MTID": 12, "MS": 1, "OCA": [{"N": 1, "O": 1.40}, {"N": 2, "O": 3.20}]}]}]}}
    path = tmp_path / "bulten.json"
    path.write_text(json.dumps(bulten), encoding="utf-8")
    ctx.args.bulten = path
    G.st_deger(ctx)
    picks = [ctx.matches[0].tercih.get("en_olasi")] + list(ctx.matches[0].tercih.get("degerli") or [])
    assert all(p is None or p["market"].startswith("MS ") for p in picks)


def test_research_template_then_merge_into_report(tmp_path):
    """İlk çalıştırma araştırma şablonunu yazar; yapay zekâ doldurunca rapor araştırmayı motorlarla birleştirir."""
    ctx = _ctx(tmp_path, [_ref("Elche CF", "Sevilla", "2026-12-11T20:00:00+00:00"),
                          _ref("Legia Warszawa", "Pogoń Szczecin", "2026-12-11T19:30:00+00:00")])
    stages = [("mac_listesi", G.st_mac_listesi), ("kapanis", G.st_kapanis), ("arastirma", G.st_arastirma)]
    done = G.run_stages(ctx, stages, log=lambda *_: None)
    assert done[-1].status == "atlandı"
    report = G.st_rapor(ctx, done)
    tpl_path = report.parent / "arastirma.json"
    tpl = json.loads(tpl_path.read_text(encoding="utf-8"))
    assert [e["id"] for e in tpl["maclar"]] == ["2230-legia-warszawa-pogon-szczecin", "2300-elche-cf-sevilla"]
    assert set(tpl["maclar"][0]["arastirma"]) == set(G.ARASTIRMA_BASLIKLARI) and "MS 1 %" in tpl["maclar"][0]["motor"]
    assert "Web araştırması eksik maçlar (2/2)" in report.read_text(encoding="utf-8")

    legia = tpl["maclar"][0]
    legia["arastirma"] = {k: "bulunamadı" for k in G.ARASTIRMA_BASLIKLARI}
    legia["arastirma"]["form"] = "Son 5: G G B M G"
    legia["yorum"] = "Araştırma ev sahibini destekliyor."
    legia["kaynaklar"] = ["Ekstraklasa - ekstraklasa.org - 11.12"]
    tpl["maclar"][1]["mac"] = "Elche - Sevilla FC"  # yazım farkı: ad benzerliğiyle yine eşleşir
    tpl["maclar"][1]["id"] = "eski-kimlik"
    tpl["maclar"][1]["arastirma"]["hakem"] = "bulunamadı"
    tpl_path.write_text(json.dumps(tpl, ensure_ascii=False), encoding="utf-8")

    ctx2 = _ctx(tmp_path, [_ref("Elche CF", "Sevilla", "2026-12-11T20:00:00+00:00"),
                           _ref("Legia Warszawa", "Pogoń Szczecin", "2026-12-11T19:30:00+00:00")])
    done2 = G.run_stages(ctx2, stages, log=lambda *_: None)
    assert done2[-1].status == "tamam" and done2[-1].note.startswith("tam 0, eksik başlıklı 2")
    text = G.st_rapor(ctx2, done2).read_text(encoding="utf-8")
    assert f"- Araştırma ({len(G.ARASTIRMA_BASLIKLARI)} başlığın 1 tanesinde bilgi bulundu):" in text
    assert "  - Güncel form: Son 5: G G B M G" in text and "Araştırma yorumu: Araştırma ev sahibini" in text
    assert "Web araştırması eksik maçlar (2/2)" in text
    # doldurulmuş araştırma korunur, yeni maç eklenmediği için dosyaya dokunulmaz
    kept = json.loads(tpl_path.read_text(encoding="utf-8"))
    assert kept["maclar"][0]["arastirma"]["form"] == "Son 5: G G B M G" and len(kept["maclar"]) == 2


def test_research_file_never_overwritten_when_corrupt(tmp_path):
    ctx = _ctx(tmp_path, [_ref("Elche CF", "Sevilla", "2026-12-11T20:00:00+00:00")])
    (tmp_path / "out").mkdir()
    bad = tmp_path / "out" / "arastirma.json"
    bad.write_text("{yarım", encoding="utf-8")
    done = G.run_stages(ctx, [("mac_listesi", G.st_mac_listesi), ("arastirma", G.st_arastirma)],
                        log=lambda *_: None)
    assert done[-1].status == "hata"
    G.st_rapor(ctx, done)
    assert bad.read_text(encoding="utf-8") == "{yarım"


def test_score_predictions_in_report_full_and_both_halves(tmp_path):
    """Her maçın altında en olası 5 maç sonu, 3 ilk yarı, 3 ikinci yarı skoru; motorun skor tablosuyla aynı."""
    from quantfoot.models import yari_motoru as ym

    ctx = _ctx(tmp_path, [_ref("Heracles Almelo", "FC Volendam", "2026-12-11T19:00:00+00:00",
                               x12=(1.40, 5.20, 7.40), ou=(2.5, [1.70, 2.25]))])
    done = G.run_stages(ctx, [("mac_listesi", G.st_mac_listesi), ("kapanis", G.st_kapanis), ("yari", G.st_yari)],
                        log=lambda *_: None)
    assert done[-1].status == "tamam" and "skor tahmini 1 maç" in done[-1].note
    s = ctx.matches[0].skorlar
    assert [len(s["ms"]), len(s["iy"]), len(s["2y"])] == [5, 3, 3] and s["dusuk_guven"] is False
    for rows in (s["ms"], s["iy"], s["2y"]):
        probs = [r["olasilik"] for r in rows]
        assert probs == sorted(probs, reverse=True) and all(0 < p < 1 for p in probs)
    grid = ym.score_grid([1.40, 5.20, 7.40], [1.70, 2.25], full_time=True)  # maç sonu skoru: kendi çarpanı
    best = max(((h, a) for h in range(grid.shape[0]) for a in range(grid.shape[1])), key=lambda c: grid[c])
    assert s["ms"][0]["skor"] == f"{best[0]}-{best[1]}"
    assert s["ms"][0]["olasilik"] == pytest.approx(round(float(grid[best]), 4))
    # maç sonu pazarları aynı tablodan
    assert ctx.matches[0].kapanis["5.5 Üst"] == pytest.approx(float(grid[ym._TOT >= 6].sum()), abs=1e-9)
    text = G.st_rapor(ctx, done).read_text(encoding="utf-8")
    line = next(x for x in text.splitlines() if x.startswith("- Skor tahmini: "))
    assert line.startswith(f"- Skor tahmini: MS {s['ms'][0]['skor']} %") and " · İY " in line and " · 2Y " in line
    assert "güven düşük" not in line
    saved = json.loads((tmp_path / "out" / "rapor.json").read_text(encoding="utf-8"))
    assert saved["maclar"][0]["skorlar"]["iy"] == s["iy"]


def test_match_without_goal_price_still_gets_half_scores_marked_low_confidence(tmp_path):
    ctx = _ctx(tmp_path, [_ref("KAS Eupen", "KAA Gent II", "2026-12-11T19:00:00+00:00", x12=(1.47, 5.4, 7.3),
                               ou=None)])
    G.st_mac_listesi(ctx)
    note = G.st_yari(ctx)
    m = ctx.matches[0]
    assert "2.5 fiyatı olmayan 1 maçta düşük güven" in note
    assert len(m.skorlar["iy"]) == 3 and len(m.skorlar["2y"]) == 3 and m.skorlar["dusuk_guven"] is True
    assert not any("Skor" in k for k in m.yari)  # gol pazarı tercih listesine yine girmez
    assert G.score_line(m.skorlar).endswith("(2.5 fiyatı yok: gol sayısı MS fiyatından türetildi, güven düşük)")


def test_stale_match_prices_are_flagged_in_report(tmp_path):
    fresh = _ref("Elche CF", "Sevilla", "2026-12-11T20:00:00+00:00")
    old = _ref("Genk", "Leuven", "2026-12-11T19:45:00+00:00")
    old["fetched_utc"] = "2026-12-11T07:02:00+00:00"
    nostamp = _ref("Udinese", "Frosinone", "2026-12-11T19:45:00+00:00")
    del nostamp["fetched_utc"]
    ctx = _ctx(tmp_path, [fresh, old, nostamp])
    note = G.st_mac_listesi(ctx)
    assert "fiyatı 2 saatten eski 2 maç" in note
    assert {m.home for m in G.stale_matches(ctx)} == {"Genk", "Udinese"}
    text = G.st_rapor(ctx, [G.Stage("mac_listesi", "tamam", note)]).read_text(encoding="utf-8")
    assert "Fiyatı 2 saatten eski maçlar (2/3)" in text and "oran-tazele.yml" in text
    assert "10:02 TSİ, 7.0 sa önce: ESKİ" in text and "zaman damgası yok" in text
    assert "Elche CF - Sevilla" not in text.split("Fiyatı 2 saatten eski maçlar")[1].split("\n")[0]


def test_odds_refresh_workflow_is_a_free_self_restarting_loop():
    """oran-tazele: cron'a güvenmez, kendini yeniden başlatır; yalnız fiyat değişince yazar.

    The Odds API anahtarı yalnız kapanış fiyatı için verilir: harcama aylık hıza bağlı
    (sharp_sources.odds_api_allowance, tests/test_odds_api_kapanis.py), lig listeleri çalıştırıcıda önbellekte."""
    wf = (ROOT / ".github" / "workflows" / "oran-tazele.yml").read_text(encoding="utf-8")
    assert "workflow_dispatch:" in wf and "gh workflow run oran-tazele.yml --ref main" in wf
    assert "if: ${{ !cancelled() }}" in wf and "actions: write" in wf
    assert "group: oran-tazele" in wf and "cancel-in-progress: false" in wf
    assert wf.count("THE_ODDS_API_KEY: ${{ secrets.THE_ODDS_API_KEY }}") == 1  # yalnız fiyat adımında
    assert "ODDS_API_CACHE_DIR: ${{ runner.temp }}/the_odds_api" in wf
    assert 'fetch_global_odds.py --light "$PENCERE_SAAT"' in wf
    job = int(wf.split("timeout-minutes: ")[1].split()[0])
    step = int(wf.split("timeout-minutes: ")[2].split()[0])
    sure = int(wf.split('SURE_DK: "')[1].split('"')[0])
    aralik = int(wf.split('ARALIK_DK: "')[1].split('"')[0])
    assert sure < step < job < 360 and 15 <= aralik <= 60
    assert wf.index("git add data/global_odds/latest/{references,fetch_log}.json") < wf.index("git diff --cached --quiet")
    assert wf.count('fetch_global_odds.py --light "$PENCERE_SAAT"') == 1
    assert 'fetch_global_odds.py --reconcile-refresh "$backup"' in wf
    assert 'if [ "$saglikli_tur" -eq 0 ]' in wf


def test_main_exits_nonzero_when_a_stage_failed_but_still_writes_report(tmp_path, monkeypatch):
    def fake_stages(ctx, *a, **k):
        return [G.Stage("mac_listesi", "tamam", ""), G.Stage("deger", "hata", "RuntimeError: Nesine kapalı")]

    written = []
    monkeypatch.setattr(G, "run_stages", fake_stages)
    monkeypatch.setattr(G, "st_rapor", lambda ctx, stages: written.append(stages) or (tmp_path / "rapor.md"))
    assert G.main(["--git-yok", "--cikti", str(tmp_path)]) == 1 and written

    monkeypatch.setattr(G, "run_stages", lambda ctx, *a, **k: [G.Stage("mac_listesi", "tamam", "")])
    assert G.main(["--git-yok", "--cikti", str(tmp_path)]) == 0


def _priced_match(tmp_path, fetched="2026-12-11T13:30:00+00:00"):
    ctx = _ctx(tmp_path, [_ref("Rayo Majadahonda", "Huesca", "2026-12-11T18:00:00+00:00", fetched_utc=fetched)])
    G.st_mac_listesi(ctx)
    G.st_kapanis(ctx)
    m = ctx.matches[0]
    m.nesine_ad = ["Majadahonda", "Huesca"]
    m.nesine = {"MS 1": 2.40, "MS X": 3.30, "2.5 Alt": 1.70}
    m.tercih = {"en_olasi": {"market": "2.5 Alt", "probability": 0.52, "odds": 1.70, "edge": -0.1},
                "degerli": [{"market": "MS 1", "probability": 0.47, "odds": 2.40, "edge": 0.13}]}
    ctx.value_rows = [{"home": "Majadahonda", "away": "Huesca", "selection": "MS 1", "nesine_odds": 2.4, "ev": 0.13}]
    return ctx, m


def test_stale_price_drops_the_pick(tmp_path):
    ctx, m = _priced_match(tmp_path, fetched="2026-12-11T07:02:00+00:00")  # 7 saat önce: 11 Ara Majadahonda
    note = G.st_eleme(ctx)
    assert m.tercih == {} and "eski" in m.elenen[0]["neden"] and "1 maçın" in note
    assert "Fiyat eski: Nesine kıyası yapılmadı" in G.render(ctx, [])


def test_research_contradiction_drops_only_named_picks(tmp_path):
    ctx, m = _priced_match(tmp_path)
    m.arastirma = {"basliklar": {}, "eksik": [], "celisen": G.celisen_secimler({"celisen_secimler": ["ms 1"]})}
    G.st_eleme(ctx)
    assert m.tercih["degerli"] == [] and m.tercih["en_olasi"]["market"] == "2.5 Alt"
    assert ctx.value_rows == [] and m.elenen == [{"secim": "MS 1", "neden": "araştırma motorla çelişiyor"}]


def test_research_contradiction_all_and_text_forms(tmp_path):
    assert G.celisen_secimler({"celisen_secimler": "2,5 Üst; MS 2"}) == ["2.5 üst", "ms 2"]
    assert G.celisen_secimler({"celisen_secimler": ["yok"]}) == [] and G.celisen_secimler(None) == []
    ctx, m = _priced_match(tmp_path)
    m.arastirma = {"celisen": ["hepsi"]}
    G.st_eleme(ctx)
    assert m.tercih == {"en_olasi": None, "degerli": []} and ctx.value_rows == []


def test_research_template_has_contradiction_field(tmp_path):
    ctx, _ = _priced_match(tmp_path)
    tpl = G.research_template(ctx)
    assert tpl["maclar"][0]["celisen_secimler"] == [] and "celisen_secimler" in tpl["nasil"]


def test_score_line_without_goal_price_says_derived():
    s = {"ms": [{"skor": "1-0", "olasilik": 0.12}], "iy": [], "2y": [], "dusuk_guven": True}
    assert "MS fiyatından türetildi" in G.score_line(s)


def test_verified_fixture_aliases_group_without_nesine_and_keep_england_separate():
    ko = "2026-12-12T15:00:00+00:00"
    for a, b in (
        (_ref("Al-Ettifaq", "Al-Hazem Saudi Club", ko), _ref("Al-Ettifaq", "Al Hazm", ko)),
        (_ref("Stade Lavallois", "USL Dunkerque", ko), _ref("Laval", "Dunkerque", ko)),
        (_ref("KAA Gent", "Sint-Truidense VV", ko), _ref("Gent", "St Truiden", ko)),
        (_ref("FC Porto", "Club Football Estrela", ko), _ref("FC Porto", "Estrela Amadora", ko)),
        (_ref("Olympique Lyonnais", "Olympique Marseille", ko), _ref("Lyon", "Marseille", ko)),
        (_ref("AZ Alkmaar", "NEC Nijmegen", ko), _ref("AZ Alkmaar", "NEC", ko)),
        (_ref("FC Red Bull Salzburg", "RZ Pellets WAC", ko), _ref("Salzburg", "Wolfsberger AC", ko)),
        (_ref("SC Lokeren-Temse", "Club NXT", ko), _ref("SC Lokeren-Temse", "Club Brugge B", ko)),
    ):
        assert G.same_match(a, b), f"Birleşmedi: {a} vs {b}"
    assert not G.same_match(_ref("SC Lokeren-Temse", "Club NXT", ko), _ref("SC Lokeren-Temse", "Club Brugge", ko))
    assert not G.same_match(_ref("Sheff Utd", "Burnley", ko), _ref("Peterborough United", "Barnsley", ko))


def test_st_sakatlar_ignores_foreign_homonym_matches(tmp_path, monkeypatch):
    ctx = _ctx(tmp_path, [
        _ref("Club Social y Deportivo Camioneros", "Arsenal de Sarandi", "2026-12-11T20:00:00+00:00"),
        _ref("Arsenal", "Chelsea", "2026-12-11T20:00:00+00:00"),
    ])
    G.st_mac_listesi(ctx)
    fake_fpl = {
        "Arsenal": {"name": "Arsenal", "injuries": [{"name": "Saka", "importance": "TOP_SCORER", "reason": "Thigh"}],
                    "suspensions": [], "gk1_out": False, "top_scorer_out": True},
        "Chelsea": {"name": "Chelsea", "injuries": [], "suspensions": [], "gk1_out": False, "top_scorer_out": False},
    }
    monkeypatch.setattr("quantfoot.data.free_absences.fetch_fpl", lambda *a, **k: fake_fpl)
    monkeypatch.setattr("quantfoot.data.free_absences.merge_records", lambda r: r)
    note = G.st_sakatlar(ctx)
    assert "2 takım" in note
    by_pair = {(m.home, m.away): m for m in ctx.matches}
    assert by_pair[("Club Social y Deportivo Camioneros", "Arsenal de Sarandi")].eksikler == {}
    assert "ev" in by_pair[("Arsenal", "Chelsea")].eksikler


def test_st_deger_picks_yari_value_and_labels_extended_model_candidates(tmp_path):
    ctx = _ctx(tmp_path, [_ref("Elche CF", "Sevilla", "2026-12-11T20:00:00+00:00",
                               fetched_utc="2026-12-11T13:30:00+00:00",
                               source="Pinnacle (TheOddsAPI)", x12=(2.10, 3.40, 3.60), ou=(2.5, [1.85, 2.00]))])
    G.st_mac_listesi(ctx)
    G.st_kapanis(ctx)
    G.st_yari(ctx)
    m = ctx.matches[0]
    p_iy1 = m.yari["İY 1"]
    p_kg = m.kapanis["KG Var"]
    bulten = {"sg": {"EA": [{"TYPE": 1, "C": 777, "HN": "Elche", "AN": "Sevilla", "LN": "İspanya",
                             "ESD": "2026-12-11T23:00:00+03:00",
                             "MA": [
                                 {"MTID": 1, "MS": 1, "OCA": [{"N": 1, "O": 2.05}, {"N": 2, "O": 3.30}, {"N": 3, "O": 3.40}]},
                                 {"MTID": 5, "MS": 1, "OCA": [
                                     {"N": 1, "O": 3.20}, {"N": 2, "O": 14.0}, {"N": 3, "O": 28.0},
                                     {"N": 4, "O": 5.00}, {"N": 5, "O": 4.80}, {"N": 6, "O": 7.00},
                                     {"N": 7, "O": 26.0}, {"N": 8, "O": 14.0}, {"N": 9, "O": 5.20},
                                 ]},
                                 {"MTID": 7, "MS": 1, "OCA": [{"N": 1, "O": round(1.12 / p_iy1, 2)}, {"N": 2, "O": 2.00}, {"N": 3, "O": 3.40}]},
                                 {"MTID": 38, "MS": 1, "OCA": [{"N": 1, "O": round(1.14 / p_kg, 2)}, {"N": 2, "O": 1.70}]},
                             ]}]}}
    path = tmp_path / "bulten.json"
    path.write_text(json.dumps(bulten), encoding="utf-8")
    ctx.args.bulten = path
    note = G.st_deger(ctx)
    assert "yarı değer" in note and "ek model adayı" in note
    assert any(p["market"] == "İY 1" for p in m.tercih["degerli"])
    assert any(p["market"] == "KG Var" for p in m.model_adaylari)
    txt = G.render(ctx, [])
    assert "Ek pazar adayları (Model tahmini, çoklu büro doğrulaması yok)" in txt


def test_st_eleme_keeps_pick_on_gk1_absence_and_adds_warning_note(tmp_path):
    # Keskin kapanış fiyatı kadro haberini içerir; eksik kaleci seçimi elemez, yalnız not düşer.
    ctx, m = _priced_match(tmp_path)
    picks, rows = list(m.tercih["degerli"]), list(ctx.value_rows)
    ctx.extra["kadro_research"] = {
        m.key: {"tm_absences": {"home": {"source": "fpl", "gk1_out": True}}, "teams": {}},
    }
    G.st_eleme(ctx)
    assert m.tercih["degerli"] == picks and picks
    assert [r["selection"] for r in ctx.value_rows] == [r["selection"] for r in rows]
    assert not m.elenen
    assert any("1. kaleci eksik" in n for n in m.notlar)


def test_report_excludes_pas_comparisons(tmp_path):
    ctx, match = _priced_match(tmp_path)
    assert G.report_match(match, ctx.now)["karar"] == "DEĞER"
    match.tercih["degerli"] = []
    row = G.report_match(match, ctx.now)
    assert row["tercih"]["en_olasi"] and row["karar"] == "PAS" and not row["onayli_secimler"]


def test_low_odds_need_no_fixed_floor_and_double_chance_and_odd_even_pass_the_same_filter(tmp_path):
    from quantfoot.models.kapanis_motoru import select_picks

    assert [p.market for p in select_picks({"MS 1": .95}, {"MS 1": 1.24})["degerli"]] == ["MS 1"]
    ctx, match = _priced_match(tmp_path)
    match.tercih = {"degerli": [
        {"market": key, "odds": odds, "edge": .06}
        for key, odds in (("MS 1", 1.25), ("MS X", 1.24), ("ÇŞ 1X", 1.25), ("İY Tek", 1.25))
    ]}
    assert [p["market"] for p in G.report_match(match, ctx.now)["onayli_secimler"]] == [
        "MS 1", "MS X", "ÇŞ 1X", "İY Tek"]


def test_research_template_adds_new_topics_and_all_market_families_to_existing_match(tmp_path):
    ctx, match = _priced_match(tmp_path)
    old = {"maclar": [{"id": match.key, "mac": match.title, "arastirma": {"form": "korunmalı"}}]}
    row = G.research_template(ctx, old)["maclar"][0]
    assert row["arastirma"]["form"] == "korunmalı"
    assert {"devre_performansi", "taktik_eslesme", "korner_kart_faul", "oran_hareketi"} <= row["arastirma"].keys()
    assert set(row["pazar_incelemesi"]) == {str(n) for n in range(1, 21)}
    assert "pazar_incelemesi" not in old["maclar"][0]


def test_open_bulletin_without_sharp_price_still_researchable_but_women_excluded(tmp_path):
    ctx = _ctx(tmp_path, [])
    common = {"away": "Beta", "kickoff_utc": "2026-12-11T18:00:00+00:00", "odds": {"MS 1": 1.25}}
    ctx.extra["bulten"] = [
        {**common, "code": 10, "home": "Alpha", "league": "Erkek Süper Lig"},
        {**common, "code": 11, "home": "Gamma", "league": "Women's Super League"},
    ]
    out = G.st_rapor(ctx, [])
    rows = json.loads((out.parent / "arastirma.json").read_text(encoding="utf-8"))["maclar"]
    assert [row["mac"] for row in rows] == ["Alpha - Beta"]
    assert rows[0]["motor"] == ""
    assert json.loads((out.parent / "rapor.json").read_text())["maclar"] == []


def test_approval_rechecks_prices_and_exposes_missing_research(tmp_path):
    ctx, m = _priced_match(tmp_path)
    row = G.report_match(m, ctx.now)
    assert row["veri_kalitesi"]["eksik_basliklar"]
    assert row["veri_kalitesi"]["incelenen_aile"] == 0
    assert row["veri_kalitesi"]["bagimsiz_piyasa_oyu"] == 1
    for field, bad in (("x12", [1.51, 3.64, 3.22]), ("source", "Nesine"),
                       ("fetched_utc", "bozuk"), ("fetched_utc", "2026-12-11T14:01:00Z"), ("kickoff_utc", ctx.now.isoformat())):
        original = getattr(m, field)
        setattr(m, field, bad)
        row = G.report_match(m, ctx.now)
        assert row["karar"] == "PAS" and row["veri_kalitesi"]["fiyat_sorunlari"]
        assert "Adil oranın üstündeki Nesine seçenekleri" not in G.render(ctx, [])
        setattr(m, field, original)


def test_goal_reference_must_be_valid_and_fresh_separately(tmp_path):
    ctx, m = _priced_match(tmp_path)
    m.tercih["degerli"].append({"market": "2.5 Alt", "odds": 1.7, "edge": .08})
    assert len(G.report_match(m, ctx.now)["onayli_secimler"]) == 2
    for field, bad in (("ou25", [1.12, 2.77]), ("ou25", None), ("ou25_source", "Nesine"),
                       ("ou25_fetched_utc", None), ("ou25_fetched_utc", "2026-12-11T11:59:00Z")):
        original = getattr(m, field)
        setattr(m, field, bad)
        row = G.report_match(m, ctx.now)
        assert [p["market"] for p in row["onayli_secimler"]] == ["MS 1"]
        assert "2.5" in row["veri_kalitesi"]["fiyat_sorunlari"]
        setattr(m, field, original)


def test_research_missing_marker_can_be_retried():
    assert not G._research_found("Bulunamadı.")
    assert not G._research_found("Doğrulanamadı")
    assert G._research_found("Kulüp: sakat oyuncu yok.")


def test_research_alias_requires_same_kickoff_and_unique_identity():
    m = G.Match("Elche CF", "Sevilla", "2026-12-11T20:00:00Z", None, "Nesine", [], None)
    row = {"mac": "Elche - Sevilla FC", "baslama_tsi": "11.12 23:00"}
    assert G.find_research(m, [row]) is row
    assert G.find_research(m, [{**row, "baslama_tsi": "12.12 23:00"}]) is None
    assert G.find_research(m, [row, row.copy()]) is None


def test_confidence_rankings_compare_markets_without_promoting_model_only(tmp_path):
    ctx, m = _priced_match(tmp_path)
    m.nesine_yari["İY X"] = 1.45
    m.tercih["degerli"].append({"market": "İY X", "odds": 1.45, "edge": .08, "probability": .75})
    m.nesine_ek["Korner 8.5 Üst"] = 1.25
    m.model_adaylari = [{"market": "Korner 8.5 Üst", "odds": 1.25, "edge": .12, "probability": .90}]
    m.korner_kart["Korner 8.5 Üst"] = .90
    ranked = G.confidence_rankings(ctx.matches, ctx.now)
    assert [p["market"] for p in ranked["onayli_secimler"]] == ["İY X", "MS 1"]
    assert [p["market"] for p in ranked["model_tahminleri"]] == ["Korner 8.5 Üst"]
    m.tercih["degerli"] = []
    assert "Fiyat kontrolünden geçen seçenek yok." in G.render(ctx, [])
    m.nesine_ek.clear()
    assert not G.confidence_rankings(ctx.matches, ctx.now)["model_tahminleri"]


def test_two_motor_comparison_excludes_half_and_derived_fallback(tmp_path):
    ctx, m = _priced_match(tmp_path)
    ctx.extra["ilk_motor_maclar"] = [{"keskin_mac_anahtari": m.key, "eslesme": "güncel",
                                    "olasiliklar": {"3.5 Alt": .75, "İY X": .95}}]
    m.nesine_ek["3.5 Alt"] = 1.25
    m.nesine_yari["İY X"] = 1.30
    m.kapanis = {"3.5 Alt": .73, "İY X": .98}
    m.yari = {"İY X": .98, "3.5 Alt": .73}
    m.kapanis_yerel_pazarlar = []
    assert G.comparable_two_motors(ctx) == []
    m.kapanis_yerel_pazarlar = ["3.5 Alt", "İY X"]
    [row] = G.comparable_two_motors(ctx)
    assert row["olasiliklar"] == {"ilk": .75, "kapanis": .73}
    assert not row["onayli"]
    m.tercih["degerli"].append({"market": "İY X", "odds": 1.3, "edge": .1, "probability": .98})
    assert [row["market"] for row in G.comparable_two_motors(ctx)] == ["3.5 Alt"]
    ctx.extra["ilk_motor_maclar"][0]["eslesme"] = "çoklu"
    assert G.comparable_two_motors(ctx) == []


def test_strongest_shared_matches_rank_every_fixture_without_fixed_floor():
    def row(home, market, first, closing, approved=True):
        return dict(home=home, away="X", kickoff_utc="2026-12-11T20:00:00Z", market=market,
                    onayli=approved, edge=.1, olasiliklar={"ilk": first, "kapanis": closing})
    picks = [row("A", "MS 1", .91, .60), row("A", "2.5 Alt", .89, .71), row("B", "MS 1", .70, .70),
             row("C", "MS 1", .40, .90), row("D", "MS 1", .95, .90, False)]
    assert [(r["home"], r["market"]) for r in G.strongest_shared_matches(picks)] == [
        ("A", "2.5 Alt"), ("B", "MS 1"), ("C", "MS 1")]
    assert [r["home"] for r in G.strongest_shared_matches(picks[3:])] == ["C"]
    assert len(G.strongest_shared_matches([row(str(i), "MS 1", .30, .65) for i in range(8)])) == 8


def test_shared_model_shortlist_separates_approval_and_keeps_unique_fixtures():
    def row(home, market, p, approved=False):
        return dict(home=home, away="X", kickoff_utc="2026-12-11T20:00:00Z", market=market,
                    onayli=approved, edge=.1 if approved else None, olasiliklar={"ilk": p, "kapanis": .95})
    rows = [row("Onaylı", "MS 1", .95, True), row("A", "MS 1", .60),
            row("A", "2.5 Alt", .61), row("B", "MS X", .599999)]
    shortlist = G.strongest_shared_matches(rows, approved=False)
    assert [(r["home"], r["market"]) for r in shortlist] == [("A", "2.5 Alt"), ("B", "MS X")]
    assert [r["home"] for r in G.strongest_shared_matches(rows)] == ["Onaylı"]
    assert len(G.strongest_shared_matches([row(str(i), "MS 1", .60) for i in range(9)], approved=False)) == 9
    assert G.strongest_shared_matches(rows[:1], approved=False) == []


def test_report_match_recognizes_two_exchange_consensus_from_grouped_quotes(tmp_path):
    refs = [
        _ref("Elche CF", "Sevilla", "2026-12-11T20:00:00+00:00", source="Smarkets (borsa)", x12=(2.10, 3.40, 3.60)),
        _ref("Elche CF", "Sevilla", "2026-12-11T20:00:00+00:00", source="Matchbook (borsa)", x12=(2.12, 3.38, 3.58)),
    ]
    for ref in refs:
        ref["x12_spread"] = .02
    ctx = _ctx(tmp_path, refs)
    G.st_mac_listesi(ctx)
    rep = G.report_match(ctx.matches[0], NOW)
    assert rep["konsensus_kapisi"]["kullanilabilir"] is True
    assert rep["konsensus_kapisi"]["neden"] == "coklu_borsa_konsensus"
    assert rep["konsensus_kapisi"]["kaynak_sayisi"] == 2

    (tmp_path / "single").mkdir()
    ctx_single = _ctx(tmp_path / "single", [refs[0]])
    G.st_mac_listesi(ctx_single)
    rep_s = G.report_match(ctx_single.matches[0], NOW)
    assert rep_s["konsensus_kapisi"]["kullanilabilir"] is False
    assert rep_s["konsensus_kapisi"]["neden"] == "tek_borsa_fiyati"

    del refs[1]["x12_spread"]
    (tmp_path / "unknown").mkdir()
    missing = _ctx(tmp_path / "unknown", refs)
    G.st_mac_listesi(missing)
    report_missing = G.report_match(missing.matches[0], NOW)
    assert not report_missing["konsensus_kapisi"]["kullanilabilir"]
    assert report_missing["konsensus_kapisi"]["yalniz_tani"] is True


def test_report_markdown_hides_stake_and_shows_single_exchange_warning(tmp_path):
    bulten = {"sg": {"EA": [{"TYPE": 1, "C": 1, "HN": "Elche CF", "AN": "Sevilla", "LN": "İspanya",
                             "ESD": "2026-12-11T23:00:00+03:00",
                             "MA": [{"MTID": 1, "MS": 1, "OCA": [{"N": 1, "O": 2.40}, {"N": 2, "O": 3.40},
                                                                  {"N": 3, "O": 3.00}]}]}]}}
    bpath = tmp_path / "b.json"
    bpath.write_text(json.dumps(bulten), encoding="utf-8")
    ctx = _ctx(tmp_path, [_ref("Elche CF", "Sevilla", "2026-12-11T20:00:00+00:00",
                               source="Smarkets (borsa)", x12=(2.10, 3.60, 3.70))], bulten=bpath)
    done = G.run_stages(ctx, [("mac_listesi", G.st_mac_listesi), ("kapanis", G.st_kapanis), ("deger", G.st_deger)],
                        log=lambda *_: None)
    assert ctx.value_rows and ctx.value_rows[0]["kaynak_kalite"] == "tek_borsa_fiyati"
    md = G.st_rapor(ctx, done).read_text(encoding="utf-8")
    assert "Kelly" not in md and "kasanın" not in md and "miktar:" not in md
    assert "Kaynak kapısı: tek borsa kaynağı" in md
    assert "⚠ tek borsa" in md


def _guven_maci(**kapanis):
    m = G.Match("Elche CF", "Sevilla", "2026-12-11T20:00:00Z", "SP1", "Pinnacle", [1.6, 4.0, 6.0], [1.9, 1.95])
    m.kapanis = {"MS 1": 0.62, "MS X": 0.23, "MS 2": 0.15, "2.5 Üst": 0.5, "2.5 Alt": 0.5, "KG Var": 0.45,
                 "KG Yok": 0.55, **kapanis}
    return m


def test_guven_kademesi_adimi(tmp_path, monkeypatch):
    cfg = {"pazarlar": {"MS": {"A": 0.74, "B": 0.66, "C": 0.56, "konformal_q80": 0.5},
                        "2.5": {"A": None, "B": 0.7, "C": 0.6, "konformal_q80": 0.55},
                        "KG": {"A": None, "B": None, "C": 0.58, "konformal_q80": 0.5}}}
    path = tmp_path / "guven.json"
    path.write_text(json.dumps(cfg), encoding="utf-8")
    monkeypatch.setattr(G, "GUVEN_YOLU", path)
    ctx = _ctx(tmp_path, [])
    m = _guven_maci()
    ctx.matches = [m]
    assert "1 maç" in G.st_guven(ctx)
    assert m.guven["MS"] == {"secim": "MS 1", "olasilik": 0.62, "kademe": "C"}
    assert m.guven["2.5"]["kademe"] == "PAS" and m.guven["KG"]["kademe"] == "PAS"
    m.arastirma = {"celisen": G.celisen_secimler({"celisen_secimler": ["MS 1"]}), "baglam": None}
    G.st_guven(ctx)
    assert m.guven["MS"]["kademe"] == "PAS" and m.guven["MS"]["neden"] == "araştırma/bağlam"


def test_baglam_ozeti_pas_ve_onizleme():
    m = _guven_maci()
    entry = {"baglam": {"risk": "yuksek", "faktorler": [
        {"tur": "kadro_krizi", "etkilenen": "ev", "yon": -1, "siddet": 2, "kaynak_url": "https://ornek.org/a",
         "kaynak_zamani": "2026-12-11T10:00:00+00:00"}]}}
    o = G.baglam_ozeti(entry, m)
    assert o["pas"] and o["onizleme"]["MS 1"] < 0.62 and o["onizleme"]["kullanilan_faktor"] == 1
    assert "gecersiz" in G.baglam_ozeti({"baglam": {"risk": "felaket"}}, m)
    assert G.baglam_ozeti({}, m) is None


def test_render_shows_likeliest_only_as_information_not_a_pick(tmp_path):
    ctx, match = _priced_match(tmp_path)
    match.tercih["degerli"] = []
    txt = G.render(ctx, [])
    assert "En güvenli" not in txt and "en güvenli" not in txt
    assert "Adil oranın üstünde Nesine seçeneği yok. En olası" in txt
    assert "Adil oranın üstündeki Nesine seçenekleri" not in txt


def test_requested_goal_and_half_markets_come_from_one_distribution(tmp_path):
    """İY/MS (9), yarı golleri, iki yarıda KG / 1.5 Üst Yarı Motoru'nun yarı tablosundan; gol aralığı, alt/üst ve MS
    skoru aynı motorun maç sonu tablosundan (ayrı skor çarpanı)."""
    from quantfoot.models import yari_motoru as ym

    x12, ou = (2.10, 3.40, 3.60), [1.95, 1.90]
    ctx = _ctx(tmp_path, [_ref("Elche CF", "Sevilla", "2026-12-11T20:00:00+00:00", x12=x12, ou=(2.5, ou))])
    done = G.run_stages(ctx, [("mac_listesi", G.st_mac_listesi), ("kapanis", G.st_kapanis), ("yari", G.st_yari)],
                        log=lambda *_: None)
    m = ctx.matches[0]
    params = ym.load_params()
    grid = ym.score_grid(list(x12), ou, params, full_time=True)
    tot = np.add.outer(np.arange(ym.N), np.arange(ym.N))
    for key, mask in (("0-1 Gol", tot <= 1), ("4-5 Gol", (tot >= 4) & (tot <= 5)), ("6+ Gol", tot >= 6),
                      ("5.5 Üst", tot > 5.5), ("4.5 Üst", tot > 4.5)):
        assert m.yari[key] == pytest.approx(grid[mask].sum(), abs=1e-9)
    assert sum(m.yari[k] for k in ("0-1 Gol", "2-3 Gol", "4-5 Gol", "6+ Gol")) == pytest.approx(1.0, abs=1e-9)
    assert m.skorlar["ms"][0]["olasilik"] == pytest.approx(grid.max(), abs=1e-4)
    assert sum(v for k, v in m.yari.items() if k.startswith("İY/MS ")) == pytest.approx(1.0, abs=1e-9)
    assert m.yari["İki Yarıda 1.5 Üst"] < min(m.yari["İY 1.5 Üst"], m.yari["2Y 1.5 Üst"])
    text = G.st_rapor(ctx, done).read_text(encoding="utf-8")
    iyms = next(x for x in text.splitlines() if x.startswith("- İY/MS: "))
    assert iyms.count("%") == 9
    gol = next(x for x in text.splitlines() if x.startswith("- Gol (Yarı Motoru): "))
    assert all(k in gol for k in G.GOL_SHOW)
    kombine = next(x for x in text.splitlines() if x.startswith("- Kombine: "))
    assert all(k in kombine for k in G.KOMBINE_SHOW)
    for key, mask in (("ÇŞ 12 + 1.5 Üst", (tot > 1.5) & (np.arange(ym.N)[:, None] != np.arange(ym.N))),
                      ("2.5 Üst + KG Var", (tot > 2.5) & (np.arange(ym.N)[:, None] > 0) & (np.arange(ym.N) > 0)),
                      ("MS 1 + 1.5 Alt", (tot < 1.5) & (np.arange(ym.N)[:, None] > np.arange(ym.N)))):
        assert m.kapanis[key] == pytest.approx(grid[mask].sum(), abs=1e-9)
    assert m.kapanis["0-1 Gol"] == pytest.approx(m.kapanis["1.5 Alt"], abs=1e-12)
    yari = next(x for x in text.splitlines() if x.startswith("- Yarı Motoru: "))
    assert all(k in yari for k in ("İY KG Var", "2Y KG Var", "İki Yarıda 1.5 Üst", "İki Yarıda KG Var"))


def test_beraberlik_kademesi_adimi(tmp_path, monkeypatch):
    cfg = {"kademeler": [{"ad": "aday", "dilim": 0.4, "esik": 0.27, "gecmis_gercek": 0.30},
                         {"ad": "güçlü aday", "dilim": 0.2, "esik": 0.29, "gecmis_gercek": 0.32},
                         {"ad": "en güçlü aday", "dilim": 0.1, "esik": 0.30, "gecmis_gercek": 0.33}]}
    path = tmp_path / "beraberlik.json"
    path.write_text(json.dumps(cfg), encoding="utf-8")
    monkeypatch.setattr(G, "BERABERLIK_YOLU", path)
    ctx = _ctx(tmp_path, [])
    a, b, c = _guven_maci(**{"MS X": 0.31}), _guven_maci(**{"MS X": 0.28}), _guven_maci()
    ctx.matches = [a, b, c]
    assert "2 beraberlik adayı" in G.st_beraberlik(ctx)
    assert a.beraberlik["kademe"] == "en güçlü aday" and a.beraberlik["gecmis_gercek"] == 0.33
    assert b.beraberlik["kademe"] == "aday" and c.beraberlik == {}
    assert G.beraberlik_kademesi(0.29, cfg)["kademe"] == "güçlü aday"


def test_sezon_sonu_adimi_yalniz_tek_gol_pazarlarini_kaydirir(tmp_path, monkeypatch):
    import pandas as pd

    t = ["Elche CF", "Sevilla", "Getafe", "Osasuna"]
    pairs = [(a, b) for a in t for b in t if a != b and (a, b) != ("Elche CF", "Sevilla")]
    days = pd.date_range("2026-09-01", periods=len(pairs), freq="7D").strftime("%Y-%m-%d")
    arsiv = pd.DataFrame({"Division": "SP1", "MatchDate": days, "HomeTeam": [p[0] for p in pairs],
                          "AwayTeam": [p[1] for p in pairs], "FTHome": 1})
    path = tmp_path / "sezon_sonu.json"
    path.write_text(json.dumps({"kaydirma": {"KG Var": 0.2, "2.5 Üst": 0.1}}), encoding="utf-8")
    monkeypatch.setattr(G, "SEZON_SONU_YOLU", path)
    from quantfoot.features import sezon_sonu as ss

    monkeypatch.setattr(ss, "EN_AZ_OYNANAN", 3)
    monkeypatch.setattr(G, "_SEZON_ONBELLEK", {"arsiv": arsiv, "kaydirma": {"KG Var": 0.2, "2.5 Üst": 0.1}})
    ctx = _ctx(tmp_path, [])
    son = _guven_maci(**{"MS 1 + KG Var": 0.3})
    erken = G.Match("Getafe", "Osasuna", "2026-12-11T20:00:00Z", "E0", "Pinnacle", [2.0, 3.4, 3.8], [1.9, 1.95])
    erken.kapanis = dict(son.kapanis)
    ctx.matches = [son, erken]
    assert "1 maç" in G.st_sezon_sonu(ctx)
    assert son.sezon_sonu["kalan"] == 1 and son.kapanis["KG Var"] > 0.45
    assert abs(son.kapanis["KG Var"] + son.kapanis["KG Yok"] - 1) < 1e-12 and son.kapanis["2.5 Üst"] > 0.5
    assert son.kapanis["MS 1 + KG Var"] == 0.3 and son.kapanis["MS 1"] == 0.62  # kombine ve MS aynı
    assert erken.sezon_sonu == {} and erken.kapanis["KG Var"] == 0.45  # başka lig: eşlenmedi, değişmedi
    assert G.sezon_sonu_kaydirmasi("SP1", "2026-09-01", "Getafe", "Osasuna") is None  # sezon başı


# ------------------------------------------------------------------- eski 2.5 fiyatı, gün süzgeci, en az oran
def _nesine_mac(kod, ev, dep, esd, ms, au=(1.70, 1.75)):
    return {"TYPE": 1, "C": kod, "HN": ev, "AN": dep, "LN": "İspanya", "ESD": esd, "MA": [
        {"MTID": 1, "MS": 1, "OCA": [{"N": i, "O": o} for i, o in enumerate(ms, 1)]},
        {"MTID": 12, "MS": 1, "OCA": [{"N": i, "O": o} for i, o in enumerate(au, 1)]}]}


def test_stale_goal_price_is_shown_as_old_but_never_selected(tmp_path):
    ko = "2026-12-11T20:00:00+00:00"
    taze = _ref("Elche CF", "Sevilla", ko, ou=None, fetched_utc="2026-12-11T13:30:00+00:00")
    eski = _ref("Elche CF", "Sevilla", ko, source="Smarkets (borsa)", fetched_utc="2026-12-11T09:00:00+00:00")
    bpath = tmp_path / "b.json"
    bpath.write_text(json.dumps({"sg": {"EA": [_nesine_mac(1, "Elche CF", "Sevilla", "2026-12-11T23:00:00",
                                                           (2.0, 3.2, 3.3), (1.70, 9.0))]}}), encoding="utf-8")
    ctx = _ctx(tmp_path, [taze, eski], bulten=bpath)
    G.st_mac_listesi(ctx)
    G.st_kapanis(ctx)
    G.st_yari(ctx)
    [m] = ctx.matches
    assert m.ou25 == [1.9, 1.95] and m.price_age_h(NOW) == 0.5 and m.gol_yasi_h(NOW) == 5 and not m.gol_taze(NOW)
    assert "KG Var" in m.kapanis and "2.5 Üst" in m.kapanis
    G.st_deger(ctx)  # Nesine 2.5 Üst oranı 9.0: taze fiyatla açıkça "değerli" olurdu
    secilen = [m.tercih.get("en_olasi"), *m.tercih.get("degerli", []), *m.model_adaylari]
    assert not any("Üst" in p["market"] or "Alt" in p["market"] for p in secilen if p)
    assert G.report_match(m, NOW)["veri_kalitesi"]["fiyat_sorunlari"].keys() == {"2.5"}
    md = G.render(ctx, [])
    assert "5.0 sa önce: ESKİ, gol pazarları yalnız bilgi" in md and "2.5 fiyatı yok" not in md


def test_value_list_keeps_only_the_report_day_and_prints_the_time(tmp_path):
    refs = [_ref("Elche CF", "Sevilla", "2026-12-11T20:00:00+00:00", x12=(2.10, 3.60, 3.70)),
            _ref("Getafe", "Osasuna", "2026-12-13T20:00:00+00:00", x12=(2.10, 3.60, 3.70))]
    bpath = tmp_path / "b.json"
    bpath.write_text(json.dumps({"sg": {"EA": [
        _nesine_mac(1, "Elche CF", "Sevilla", "2026-12-11T23:00:00", (2.40, 3.40, 3.00)),
        _nesine_mac(2, "Getafe", "Osasuna", "2026-12-13T23:00:00", (2.40, 3.40, 3.00))]}}), encoding="utf-8")
    ctx = _ctx(tmp_path, refs, bulten=bpath)
    done = G.run_stages(ctx, [("mac_listesi", G.st_mac_listesi), ("kapanis", G.st_kapanis), ("deger", G.st_deger)],
                        log=lambda *_: None)
    assert {r["home"] for r in ctx.value_rows} == {"Elche CF"}
    assert "başka günlerde 1 daha" in done[-1].note
    assert "- 23:00 Elche CF - Sevilla: MS 1 @ 2.40" in G.render(ctx, done)


def test_low_odds_are_left_out_of_the_probability_lists(tmp_path):
    ctx, m = _priced_match(tmp_path)
    m.nesine["MS 1"] = 1.15
    m.tercih["degerli"] = [{"market": "MS 1", "probability": 0.95, "odds": 1.15, "edge": 0.09}]
    assert not G.confidence_rankings(ctx.matches, ctx.now, G.EN_AZ_ORAN)["onayli_secimler"]
    assert G.confidence_rankings(ctx.matches, ctx.now)["onayli_secimler"]
    assert "@ 1.15 (olasılık %95.00)" not in G.render(ctx, [])
    ctx.args.en_az_oran = 1.0
    assert "@ 1.15 (olasılık %95.00)" in G.render(ctx, [])
    satir = {"home": "A", "away": "B", "kickoff_utc": "x", "market": "MS 1", "onayli": True,
             "olasiliklar": {"ilk": .9, "kapanis": .9}}
    assert [r["odds"] for r in G.strongest_shared_matches([{**satir, "odds": 1.1}, {**satir, "home": "C", "odds": 1.3}],
                                                          en_az_oran=1.2)] == [1.3]


def test_diverged_branch_still_reads_current_prices(tmp_path, monkeypatch):
    import subprocess as sp

    from quantfoot.data import uzak_veri

    monkeypatch.setattr(G, "_run", lambda *a, **k: sp.CompletedProcess([], 128, "", "fatal: Not possible to fast-forward"))
    monkeypatch.setattr(G, "OUT_ROOT", tmp_path / "gunluk")
    monkeypatch.setattr(uzak_veri, "al", lambda kok, hedef, *a, **k: [uzak_veri.FIYAT])
    ctx = _ctx(tmp_path, [])
    ctx.args.git_yok, ctx.args.oran_tazele, ctx.args.referans = False, 0, str(G.REFS)
    assert "ayrıca okundu" in G.st_guncelle(ctx)
    assert ctx.args.referans == str(tmp_path / "uzak_veri" / uzak_veri.FIYAT)
    ctx.args.referans = str(G.REFS)
    monkeypatch.setattr(uzak_veri, "al", lambda *a, **k: [])
    with pytest.raises(RuntimeError, match="fast-forward"):
        G.st_guncelle(ctx)
