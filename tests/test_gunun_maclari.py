"""scripts/gunun_maclari.py: maç listesi, kaynak birleştirme, takım eşleştirme ve adım hatasına dayanıklılık."""

import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import gunun_maclari as G  # noqa: E402

NOW = dt.datetime(2026, 12, 11, 14, 0, tzinfo=dt.timezone.utc)


def _ref(home, away, ko, source="Matchbook (borsa)", x12=(2.1, 3.4, 3.6), ou=(2.5, [1.9, 1.95]), **kw):
    return {"home": home, "away": away, "kickoff_utc": ko, "source": source, "x12": list(x12),
            "ou": [ou[0], list(ou[1])] if ou else None, "fetched_utc": "2026-12-11T12:00:00+00:00", **kw}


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


def test_loose_tm_match_needs_opponent_in_same_league():
    tm = {"Legia Varşova": {"league_code": "PL1"}, "Pogon Szczecin": {"league_code": "PL1"},
          "Fortuna Sittard": {"league_code": "NL1"}, "1.FC Köln": {"league_code": "L1"}}
    assert G.match_tm_clubs("Legia Warszawa", "Pogon Szczecin", tm) == {"ev": "Legia Varşova", "dep": "Pogon Szczecin"}
    assert G.match_tm_clubs("Viktoria Köln", "Fortuna Düsseldorf", tm) == {"ev": None, "dep": None}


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
    assert "Tercih: bülten oranı yok" in text  # gerçek bülten oranı yoksa öneri verilmez
    assert json.loads((path.parent / "rapor.json").read_text(encoding="utf-8"))["maclar"][0]["home"] == "Elche CF"


def test_value_stage_uses_saved_bulletin_and_never_picks_below_min_odds(tmp_path):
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
    picks = [m.tercih.get("en_guvenli")] + list(m.tercih.get("degerli") or [])
    assert all(p is None or (p["odds"] >= G.MIN_ODDS and p["market"] != "MS 1") for p in picks)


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
    picks = [ctx.matches[0].tercih.get("en_guvenli")] + list(ctx.matches[0].tercih.get("degerli") or [])
    assert all(p is None or p["market"].startswith("MS ") for p in picks)


def test_injury_refresh_uses_firecrawl_and_warns_when_it_cannot(tmp_path, monkeypatch):
    import subprocess

    import pytest

    calls = []

    def fake_run(cmd, timeout=900):
        calls.append(cmd)
        return subprocess.CompletedProcess(cmd, 0, stdout=stdout, stderr="")

    monkeypatch.setattr(G, "_run", fake_run)
    ctx = _ctx(tmp_path, [])
    # anahtar yoksa: çekim denenmez, uyarı verilir (adım düşer, rapor "Eksik kalanlar"a yazar), son kayıtla devam
    monkeypatch.delenv("FIRECRAWL_API_KEY", raising=False)
    stdout = ""
    with pytest.raises(RuntimeError, match="son sakat dosyaları"):
        G.st_sakat_ice(ctx)
    assert calls == []
    # anahtar varsa: sakat_cek.py Firecrawl API'si ile o an çalışır
    monkeypatch.setenv("FIRECRAWL_API_KEY", "x")
    stdout = "ligler (1): TR1\nTR1: kulüp 18, sakat 20, cezalı 3, kredi 2\nkadro sayfası 0/0\ntoplam kredi 2; başarısız: -"
    assert G.st_sakat_ice(ctx).startswith("ligler (1): TR1")
    assert calls[-1][-1].endswith("sakat_cek.py")
    # kredi bitmişse (402): sakat_cek uyarıp 0 döner, burada uyarı olarak raporlanır
    stdout = "ligler (1): TR1\n::warning title=sakatlar::Firecrawl kredisi bitti (402); TR1 ve kalan ligler yenilenemedi."
    with pytest.raises(RuntimeError, match="kredisi bitti"):
        G.st_sakat_ice(ctx)
    # --html-dir verildiyse API değil kayıtlı sayfalar okunur
    ctx.args.html_dir = tmp_path
    stdout = "ligler (0): \nkadro sayfası 0/0"
    G.st_sakat_ice(ctx)
    assert calls[-1][-2:] == ["--html-dir", str(tmp_path)]
