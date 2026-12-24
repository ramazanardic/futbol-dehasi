"""Otomatik ön araştırma ve kadro risk kapısı birim testleri."""

from __future__ import annotations

import datetime as dt
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import gunun_maclari as G  # noqa: E402
from quantfoot.data import oto_arastirma as OA  # noqa: E402


def _make_archive(tmp_path: Path) -> Path:
    data_dir = tmp_path / "data"
    data_dir.mkdir(parents=True)
    rows = []
    teams = ["Arsenal", "Chelsea", "Liverpool", "Everton", "Fulham", "Brentford"]
    day0 = dt.date(2026, 8, 15)
    for i in range(30):
        d = day0 + dt.timedelta(days=3 * i)
        h = teams[i % len(teams)]
        a = teams[(i + 1) % len(teams)]
        rows.append({
            "MatchDate": d.isoformat(), "Division": "E0", "HomeTeam": h, "AwayTeam": a,
            "FTHome": 2, "FTAway": 1, "FTResult": "H",
            "HomeShots": 15, "AwayShots": 8, "HomeTarget": 6, "AwayTarget": 3,
            "HomeCorners": 6, "AwayCorners": 4, "HomeYellow": 2, "AwayYellow": 2, "HomeRed": 0, "AwayRed": 0,
        })
    # Gelecek tarihli maç (sızıntı olmamalı!)
    rows.append({
        "MatchDate": "2026-12-15", "Division": "E0", "HomeTeam": "Arsenal", "AwayTeam": "Chelsea",
        "FTHome": 9, "FTAway": 9, "FTResult": "D",
        "HomeShots": 30, "AwayShots": 30, "HomeTarget": 15, "AwayTarget": 15,
        "HomeCorners": 12, "AwayCorners": 12, "HomeYellow": 5, "AwayYellow": 5, "HomeRed": 0, "AwayRed": 0,
    })
    pd.DataFrame(rows).to_csv(data_dir / "matches.csv", index=False)
    return data_dir


def test_build_auto_research_fills_verified_fields_without_future_leakage(tmp_path):
    data_dir = _make_archive(tmp_path)
    day = dt.date(2026, 11, 20)
    now = dt.datetime(2026, 11, 20, 10, 0, tzinfo=dt.timezone.utc)
    m = SimpleNamespace(
        key="1800-arsenal-chelsea", home="Arsenal", away="Chelsea", league="E0",
        korner_kart={"Beklenen korner": 10.2},
        eksikler={"ev": {"kaynak": "FPL", "liste": ["Saka [TOP_SCORER] – sakat"], "kritik": True}},
    )
    auto, kadro = OA.build_auto_research([m], day, now, data_root=data_dir, allow_network=False)
    rec = auto[m.key]
    ar = rec["arastirma"]
    assert "Arsenal son" in ar["form"] and "9-9" not in ar["form"]
    assert "iç saha" in ar["ic_dis"] and "deplasman" in ar["ic_dis"]
    assert "E0 (" in ar["lig_durumu"] and "E0 (" in ar["lig_istatistik"]
    assert "Arsenal" in ar["aralarindaki"] and "9-9" not in ar["aralarindaki"]
    assert "Şut vekili" in ar["gol_beklentisi"] and "10.2" in ar["gol_beklentisi"]
    assert "son maç" in ar["fikstur"]
    assert "Saka" in ar["sakat_cezali"]
    assert "hakem" not in ar  # uydurma yok
    assert rec["kaynaklar"]
    assert "rest_days" in kadro[m.key]["teams"]["home"]


def test_eski_arsiv_guncel_form_diye_yazilmaz(tmp_path):
    """24 Ara 2026: Dodoma'nın "güncel formu" hazirandan, Teuta'nınki eylülden kalmaydı."""
    data_dir = _make_archive(tmp_path)  # son maçlar: Arsenal 10 Kasım, Chelsea 29 Ekim
    m = SimpleNamespace(key="k", home="Arsenal", away="Chelsea", league="E0", korner_kart=None, eksikler=None)

    def arastir(gun):
        now = dt.datetime.combine(gun, dt.time(10), tzinfo=dt.timezone.utc)
        auto, kadro = OA.build_auto_research([m], gun, now, data_root=data_dir, allow_network=False)
        return auto["k"]["arastirma"], kadro["k"]["teams"]

    basliklar = {"form", "ic_dis", "fikstur", "gol_beklentisi"}
    ar, takim = arastir(dt.date(2026, 12, 10))  # Arsenal tam 30 gün, Chelsea 42 gün
    assert all("Arsenal" in ar[b] for b in basliklar) and "Chelsea son" not in ar["form"]
    assert all("Chelsea" not in ar[b] for b in basliklar - {"form"}) and set(takim) == {"home"}
    ar, takim = arastir(dt.date(2026, 12, 11))
    assert not basliklar & set(ar) and not takim
    assert "2026 Arsenal 2-1 Chelsea" in ar["aralarindaki"]  # tam tarihli geçmiş kalır


def test_st_oto_arastirma_preserves_existing_values(tmp_path, monkeypatch):
    ref_path = tmp_path / "references.json"
    ref_path.write_text(json.dumps({
        "generated_utc": "2026-12-12T09:30:00+00:00",
        "references": [{
            "home": "Arsenal", "away": "Chelsea", "kickoff_utc": "2026-12-12T15:00:00+00:00",
            "source": "Pinnacle (TheOddsAPI)", "league": "E0",
            "x12": [1.80, 3.80, 4.40], "ou": [2.5, [1.85, 2.00]],
            "fetched_utc": "2026-12-12T09:30:00+00:00",
            "quote_members": [{"at": "2026-12-12T09:30:00+00:00"}],
            "ou_quote_members": [{"at": "2026-12-12T09:30:00+00:00"}],
        }],
    }), encoding="utf-8")
    out_dir = tmp_path / "out"
    out_dir.mkdir()
    args = G.build_parser().parse_args(["--referans", str(ref_path), "--git-yok", "--cikti", str(out_dir)])
    ctx = G.Ctx(args=args, now=dt.datetime(2026, 12, 12, 10, 0, tzinfo=dt.timezone.utc), day=dt.date(2026, 12, 12))
    G.st_mac_listesi(ctx)
    tpl = G.research_template(ctx)
    tpl["maclar"][0]["arastirma"]["form"] = "Kullanıcı özel formu"
    (out_dir / "arastirma.json").write_text(json.dumps(tpl, ensure_ascii=False), encoding="utf-8")

    monkeypatch.setattr(
        "quantfoot.data.oto_arastirma.build_auto_research",
        lambda *a, **k: (
            {ctx.matches[0].key: {"arastirma": {"form": "OTOMATİK FORM", "fikstur": "3 gün önce maç"},
                                  "kaynaklar": ["Test kaynağı"]}},
            {ctx.matches[0].key: {"tm_absences": {}, "teams": {}}},
        ),
    )
    note = G.st_oto_arastirma(ctx)
    assert "1 başlık otomatik dolduruldu" in note
    saved = json.loads((out_dir / "arastirma.json").read_text(encoding="utf-8"))
    assert saved["maclar"][0]["arastirma"]["form"] == "Kullanıcı özel formu"
    assert saved["maclar"][0]["arastirma"]["fikstur"] == "3 gün önce maç"


def test_st_oto_arastirma_keeps_explicit_not_found(tmp_path, monkeypatch):
    """Araştırmacının bilerek yazdığı "bulunamadı" sonraki çalıştırmada doldurulmaz; boş başlık doldurulur."""
    monkeypatch.setattr(OA, "_fetch_espn_scoreboard", lambda *_: [])
    now = dt.datetime(2026, 12, 24, 3, tzinfo=dt.timezone.utc)
    ctx = G.Ctx(args=G.build_parser().parse_args(["--git-yok", "--cikti", str(tmp_path)]), now=now, day=now.date())
    ctx.extra["bulten"] = [{"code": 1, "home": "Alfa", "away": "Beta", "league": "Mısır Premier Lig",
                           "kickoff_utc": "2026-12-24T15:00:00Z", "odds": {"MS 1": 1.5}}]
    tpl = G.research_template(ctx)
    yazilan = {"korner_kart_faul": "bulunamadı", "lig_istatistik": "Bulunamadı.", "hakem": "doğrulanamadı", "form": " "}
    tpl["maclar"][0]["arastirma"].update(yazilan)
    (tmp_path / "arastirma.json").write_text(json.dumps(tpl, ensure_ascii=False), encoding="utf-8")
    key = G._research_fixtures(ctx)[0].key
    monkeypatch.setattr(OA, "build_auto_research", lambda *a, **k: (
        {key: {"arastirma": dict.fromkeys(yazilan, "OTOMATİK"), "kaynaklar": []}}, {}))
    assert "1 başlık otomatik dolduruldu" in G.st_oto_arastirma(ctx)
    ar = json.loads((tmp_path / "arastirma.json").read_text(encoding="utf-8"))["maclar"][0]["arastirma"]
    assert {k: ar[k] for k in yazilan} == {**yazilan, "form": "OTOMATİK"}


def test_espn_archive_headings_are_checked_against_match_league(tmp_path):
    from quantfoot.data import espn_istatistik as E

    def rows(team, code, n=20):
        return [{"olay": f"{team}{code}{i}", "tarih": f"2026-12-{i + 1:02d}", "saat_utc": "18:00", "lig_kodu": code,
                 "lig": code, "ev": team, "dep": f"Rakip {i}", "ev_gol": 1, "dep_gol": 0, "ev_sut": 9, "dep_sut": 5,
                 "ev_korner": 5, "dep_korner": 4} for i in range(n)]

    data = _make_archive(tmp_path)
    E.yaz(rows("Al Ittihad", "ksa.1") + rows("Goztepe", "tur.1"),
          data / "arsiv" / E.DOSYA.name)
    now = dt.datetime(2026, 12, 24, 3, tzinfo=dt.timezone.utc)

    def bul(home, away, nesine_lig=None, **kw):
        m = SimpleNamespace(key="m", home=home, away=away, league=None, nesine_lig=nesine_lig, korner_kart={}, eksikler={})
        return OA.build_auto_research([m], now.date(), now, data_root=data, allow_network=False, engine_groups={}, **kw)[0]["m"]

    misir = bul("El-Ittihad", "Modern Sport FC", "Mısır Premier Lig")
    assert not {"korner_kart_faul", "lig_istatistik"} & set(misir["arastirma"]) and not misir["kaynaklar"]
    goz = bul("Göztepe", "Bilinmeyen", "Türkiye Süper Ligi")["arastirma"]
    assert "Goztepe son 10" in goz["korner_kart_faul"] and goz["lig_istatistik"].startswith("tur.1")
    assert "lig_istatistik" not in bul("Göztepe", "Bilinmeyen")["arastirma"]  # maçın ligi bilinmiyor
    assert bul("Göztepe", "Bilinmeyen", lig_adlari={"m": "Türkiye Süper Ligi"})["arastirma"] == goz


def test_resolve_teams_blocks_cross_country_false_matches():
    rows = [
        {"MatchDate": pd.Timestamp("2026-10-01"), "Division": "I1", "HomeTeam": "Parma", "AwayTeam": "Verona"},
        {"MatchDate": pd.Timestamp("2026-10-02"), "Division": "E0", "HomeTeam": "Tottenham", "AwayTeam": "Arsenal"},
        {"MatchDate": pd.Timestamp("2026-10-03"), "Division": "E1", "HomeTeam": "Hull", "AwayTeam": "Leeds"},
        {"MatchDate": pd.Timestamp("2026-10-04"), "Division": "G1", "HomeTeam": "Kifisia", "AwayTeam": "OFI Crete"},
    ]
    df = pd.DataFrame(rows)
    # Endonezya'dan Arema -> İtalya'dan Parma'ya bağlanmamalı (ne lig=None iken ne nesine_league ile)
    assert OA._resolve_teams(df, "PSIM Yogyakarta", "Arema", None) == (None, None, None)
    assert OA._resolve_teams(df, "Parma", "Arsenal", None) == (None, None, None)
    assert OA._resolve_teams(df, "Parma", "Verona", None, nesine_league="Endonezya 1. Lig") == (None, None, "IDN")
    # Aynı ülke havuzu (E0 + E1 İngiltere kupa maçı) ve aynı lig eşleşmeleri çalışmalı
    assert OA._resolve_teams(df, "Hull City", "Tottenham", "E0") == ("Hull", "Tottenham", "E0")
    assert OA._resolve_teams(df, "Kifisia FC", "OFI Crete", None) == ("Kifisia", "OFI Crete", "G1")


def test_common_score_archive_is_shared_without_treating_sample_as_full_season(tmp_path, monkeypatch):
    from quantfoot.data import engine_archive

    root = _make_archive(tmp_path)
    dates = pd.date_range("2026-11-20", periods=6)
    youth = pd.DataFrame({
        "MatchDate": dates, "Division": "verified/pt.u23",
        "HomeTeam": "Benfica U23", "AwayTeam": "Estoril U23", "FTHome": 2, "FTAway": 1,
    })
    monkeypatch.setattr(engine_archive, "history", lambda *_: {"verified/pt.u23": youth})
    fixture = G.Match("Benfica U23", "Estoril U23", "2026-12-15T15:00:00Z", None, "Nesine", [], None,
                      nesine_lig="Portekiz U23 Next Gen Ligi")
    now = dt.datetime(2026, 12, 15, 10, tzinfo=dt.timezone.utc)
    archive, kadro = OA.build_auto_research([fixture], now.date(), now, data_root=root, allow_network=False)
    note = archive[fixture.key]
    assert note["arastirma"]["form"].startswith("Arşivdeki sonuç örneği")
    assert "lig_durumu" not in note["arastirma"] and "fikstur" not in note["arastirma"]
    assert "doğrulanmadı" not in note["arastirma"]["form"] and "veri" not in note["arastirma"]["form"]
    assert not kadro[fixture.key]["teams"]


def test_research_archive_team_ambiguity_is_not_resolved_by_list_order():
    assert OA.match_archive_team("Racing Cordoba", ["Racing Cordoba", "Racing Cordoba FC"]) == "Racing Cordoba"
    similar = ["Cordoba Racing", "Cordoba Athletic"]
    assert OA.match_archive_team("Cordoba", similar) is None
    assert OA.match_archive_team("Cordoba", list(reversed(similar))) is None
    assert OA.match_archive_team("Cordoba U20", ["Cordoba", "Cordoba U21"]) is None


def test_espn_research_requires_same_ordered_teams_and_near_clock():
    good = {"id": "A", "home": "Alpha Town", "away": "Beta United", "utc": "2026-12-16T19:05:00Z"}
    wrong = {**good, "id": "B", "utc": "2026-12-16T18:00:00Z", "venue": "Different stadium"}
    no_stamp = {**good, "id": "C", "utc": None}
    def match(rows):
        return OA._match_espn("Alpha Town", "Beta United", rows, kickoff="2026-12-16T19:00:00Z")
    assert match([wrong, no_stamp, good]) == good
    assert match([wrong, no_stamp]) is None
    assert match([good, {**good, "id": "D", "utc": "2026-12-16T19:08:00Z"}]) is None
    assert match([{**good, "home": good["away"], "away": good["home"]}]) is None


def test_daily_research_uses_verified_youth_archive_only_for_exact_bulletin_identity(tmp_path, monkeypatch):
    from quantfoot.data import rfef_fixture_evidence as rfef

    monkeypatch.setattr(OA, "_fetch_espn_scoreboard", lambda *_: [])
    now = dt.datetime(2026, 12, 16, 3, tzinfo=dt.timezone.utc)
    args = G.build_parser().parse_args(["--git-yok", "--cikti", str(tmp_path)])
    ctx = G.Ctx(args=args, now=now, day=now.date())
    row = {"code": 3382042, "home": "RC Celta de Vigo U19", "away": "Real Oviedo U19",
           "league": rfef.LEAGUE, "kickoff_utc": "2026-12-16T11:00:00Z", "odds": {"MS 1": 1.5}}
    ctx.extra["bulten"] = [row]
    assert "1/1 maçta" in G.st_oto_arastirma(ctx)
    saved = json.loads((tmp_path / "arastirma.json").read_text(encoding="utf-8"))["maclar"][0]
    assert saved["arastirma"]["form"].startswith("Arşivdeki sonuç örneği")
    assert "Futbolme" in " ".join(saved["kaynaklar"])
    assert not saved["arastirma"]["muhtemel_11"] and not saved["arastirma"]["gol_beklentisi"]
    assert not list(ctx.extra["kadro_research"].values())[0]["teams"]

    match = G._research_fixtures(ctx)[0]
    assert not rfef.exact_bulletin_rows([match, match], [row])
    assert not rfef.exact_bulletin_rows([match], [row, {**row, "code": 444}])
    assert not rfef.exact_bulletin_rows([match], [{**row, "kickoff_utc": "2026-12-16T11:01:00Z"}])


def test_daily_research_adds_official_copa_referee_without_lineup_or_veto(tmp_path, monkeypatch):
    from quantfoot.data import rfef_referees

    monkeypatch.setattr(OA, "_fetch_espn_scoreboard", lambda *_: [])
    now = dt.datetime(2026, 12, 16, 4, 20, tzinfo=dt.timezone.utc)
    args = G.build_parser().parse_args(["--git-yok", "--cikti", str(tmp_path)])
    ctx = G.Ctx(args=args, now=now, day=now.date())
    ctx.extra["bulten"] = [{"code": 3425437, "home": "Girona", "away": "Alaves", "league": rfef_referees.LEAGUE,
                           "kickoff_utc": "2026-12-16T18:00:00Z", "odds": {"MS 1": 1.5}}]
    assert "1/1 maçta" in G.st_oto_arastirma(ctx)
    saved = json.loads((tmp_path / "arastirma.json").read_text(encoding="utf-8"))["maclar"][0]
    assert saved["arastirma"]["hakem"] == "Javier Alberola (RFEF resmî atama)"
    assert rfef_referees.SOURCE in saved["kaynaklar"]
    assert not saved["arastirma"]["muhtemel_11"] and not saved["arastirma"]["sakat_cezali"]


def test_archive_does_not_override_conflicting_scores_or_merge_leagues(tmp_path):
    data = tmp_path / "data"
    season = data / "global_odds" / "latest" / "season_2627"
    season.mkdir(parents=True)
    pd.DataFrame([
        dict(MatchDate="2026-09-10", Division="E0", HomeTeam="Arsenal", AwayTeam="Chelsea", FTHome=2, FTAway=1),
        dict(MatchDate="2026-09-10", Division="Cup", HomeTeam="Arsenal", AwayTeam="Chelsea", FTHome=0, FTAway=0),
        dict(MatchDate="2026-09-11", Division="E0", HomeTeam="Arsenal", AwayTeam="Chelsea", FTHome=1, FTAway=0),
    ]).to_csv(data / "matches.csv", index=False)
    pd.DataFrame([
        dict(Date="10/09/2026", Div="E0", HomeTeam="Arsenal", AwayTeam="Chelsea", FTHG=1, FTAG=1),
        dict(Date="11/09/2026", Div="E0", HomeTeam="Arsenal", AwayTeam="Chelsea", FTHG=1, FTAG=0),
    ]).to_csv(season / "E0.csv", index=False)
    got = OA.load_archive_history(data, before_day=dt.date(2026, 12, 16))
    assert list(zip(got.Division, got.MatchDate.dt.day, got.FTHome, got.FTAway)) == [
        ("Cup", 10, 0, 0), ("E0", 11, 1, 0),
    ]


def test_understat_native_columns_only_feed_recent_linked_league_rows(tmp_path):
    data = _make_archive(tmp_path)
    (data / "xg").mkdir()
    native = [
        dict(tarih=f"2026-11-{d:02d}", div=div, us_id=f"{div}-{d}", ev="Arsenal", dep="Chelsea",
             ev_fd="Arsenal", dep_fd="Chelsea", ev_xg=hx, dep_xg=0.5)
        for d in (3, 8, 13) for div, hx in (("E0", 1.75), ("SP1", 8.0))
    ]
    native += [dict(native[0], tarih="2025-09-01", us_id="old", ev_xg=6.0),
               dict(native[0], tarih="2026-12-12", us_id="future", ev_xg=9.0),
               dict(native[0], tarih="2026-11-18", us_id="bad", ev_xg="inf")]
    pd.DataFrame(native).to_csv(data / "xg" / "understat_maclar.csv.gz", index=False)
    fixture = SimpleNamespace(key="xg", home="Arsenal", away="Chelsea", league="E0", korner_kart={}, eksikler={})
    day = dt.date(2026, 12, 12)
    now = dt.datetime(2026, 12, 12, 10, tzinfo=dt.timezone.utc)
    report, _ = OA.build_auto_research([fixture], day, now, data_root=data, allow_network=False)
    metric = report["xg"]["arastirma"]["gol_beklentisi"]
    assert "Arsenal son 3 gerçek xG 1.75" in metric
    assert "Şut vekili" not in metric


def test_football_data_xg_fills_when_understat_is_silent(tmp_path):
    from quantfoot.data.xg_arsiv import fd_xg_yenile

    data = _make_archive(tmp_path)
    kok = tmp_path / "kaynak" / "season_2627"
    kok.mkdir(parents=True)
    satir = "E0,{:02d}/11/2026,Arsenal,Chelsea,2,1,{},{},14,9\n"
    dosya = kok / "E0.csv"
    baslik = "Div,Date,HomeTeam,AwayTeam,FTHG,FTAG,HxG,AxG,HS,AS\n"
    # 18 Kasım satırında xG sütununa şut sayısı yazılmış: xG sayılmaz.
    dosya.write_text(baslik + "".join(satir.format(d, 1.75, 0.5) for d in (3, 8, 13)) + satir.format(18, 14, 9))
    hedef = data / "xg" / "fd_xg_maclar.csv.gz"
    assert fd_xg_yenile(tmp_path / "kaynak", hedef) == {"satir": 3, "yeni": 3}
    ilk = hedef.read_bytes()
    assert fd_xg_yenile(tmp_path / "kaynak", hedef)["yeni"] == 0 and hedef.read_bytes() == ilk
    # Kaynak düzeltince satır girer.
    dosya.write_text(dosya.read_text().replace(satir.format(18, 14, 9), satir.format(18, 1.35, 0.7)))
    assert fd_xg_yenile(tmp_path / "kaynak", hedef) == {"satir": 4, "yeni": 1}
    fixture = SimpleNamespace(key="xg", home="Arsenal", away="Chelsea", league="E0", korner_kart={}, eksikler={})
    report, _ = OA.build_auto_research([fixture], dt.date(2026, 12, 12), dt.datetime(2026, 12, 12, 10, tzinfo=dt.timezone.utc),
                                       data_root=data, allow_network=False)
    metric = report["xg"]["arastirma"]["gol_beklentisi"]
    assert "Arsenal son 4 gerçek xG 1.65" in metric and "Şut vekili" not in metric


def test_espn_scoreboard_uses_http_get(monkeypatch, tmp_path):
    from quantfoot.data import web_research as web

    expected = {"events": [{"id": "123"}]}

    def fake_get(self, name, url, params, ttl, kind="json"):
        assert self.timeout == 8
        assert name == "ESPN scoreboard" and url == web.ESPN_SB
        assert params == {"dates": "20261216"} and ttl == 5400 and kind == "json"
        return expected

    monkeypatch.delenv("PYTEST_CURRENT_TEST", raising=False)
    monkeypatch.setenv("QF_WEB_RESEARCH", "1")
    monkeypatch.setattr(web, "CACHE", tmp_path)
    monkeypatch.setattr(web.Http, "get", fake_get)
    assert OA._fetch_espn_scoreboard(dt.date(2026, 12, 16)) == expected
