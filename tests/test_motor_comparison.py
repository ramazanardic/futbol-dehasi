import datetime as dt
import pandas as pd
import gunun_maclari as G
from quantfoot.data import engine_archive as ea
from motor_kor_test import weight

DAY = dt.date(2026, 12, 14)


def fixtures():
    return pd.DataFrame(
        [(pd.Timestamp(2026, 12, d), "T1", "Gaziantep", "Besiktas", 1, 2) for d in range(1, 7)], columns=ea.FIELDS
    )


def test_resolve_boundaries():
    b = dict(home="Gaziantep FK", away="Beşiktaş", league="Türkiye Süper Ligi")
    groups = {"T1": fixtures()}
    assert ea.resolve(b, groups)[0] == ("T1", "Gaziantep", "Besiktas")
    assert ea.resolve(dict(b, league="Türkiye 1. Lig"), groups)[1] == "lig_yok"
    assert ea.resolve(dict(b, away="Beşiktaş U21"), groups)[1] == "takim_belirsiz"
    assert ea.resolve(b, {"T1": fixtures().head(3)})[1] == "dort_mac_yok"
    assert ea.identify("Besiktas", {"Beşiktaş FK", "Besiktas FC"}, "T1") is None


def test_extra_history(tmp_path):
    directory = tmp_path / "arsiv"
    directory.mkdir()
    frame = pd.DataFrame(
        [
            ("2026-12-12", "A", "B", "FT"),
            ("2026-12-13", "Women FC", "B", "FT"),
            ("2026-12-14", "C", "D", "FT"),
            ("2026-12-11", "E", "F", "NS"),
        ],
        columns=["tarih", "ev", "dep", "durum"],
    )
    frame.assign(yarisma="IDN", hg=2, ag=0).to_csv(directory / "maclar.csv.gz", index=False)
    assert list(ea.history(tmp_path, DAY)["IDN"].HomeTeam) == ["A"]


def test_daily_all_and_limit(monkeypatch, tmp_path):
    monkeypatch.setattr(ea, "history", lambda *args: {"T1": fixtures()})
    monkeypatch.setattr(G, "ROOT", tmp_path)
    args = G.build_parser().parse_args([])
    ctx = G.Ctx(args=args, day=DAY, now=dt.datetime(2026, 12, 14, 9, tzinfo=dt.timezone.utc))
    b = dict(
        home="Gaziantep FK",
        away="Beşiktaş",
        league="Türkiye Süper Ligi",
        kickoff_utc="2026-12-14T17:00:00Z",
        odds={"MS 1": 2, "MS X": 3, "MS 2": 4},
    )
    ctx.extra["bulten"] = [dict(b, code=i, home="Unknown " + str(i)) for i in range(27)]
    ctx.extra["bulten"] += [
        dict(b, code=30),
        dict(b, code=31, women=True),
        dict(b, code=32, kickoff_utc="2026-12-14T08:00:00Z"),
    ]
    m = G.Match(
        home=b["home"],
        away=b["away"],
        kickoff_utc=b["kickoff_utc"],
        league="T1",
        source="test",
        x12=[2, 3, 4],
        ou25=None,
        fetched_utc="2026-12-14T08:45:00Z",
    )
    m.kapanis = {"MS 1": 0.6, "MS X": 0.2, "MS 2": 0.2}
    ctx.matches = [m]
    G.st_ilk_motor(ctx)
    assert len(ctx.extra["ilk_motor_atlanan"]) == 27
    (row,) = ctx.extra["ilk_motor_maclar"]
    assert row["kod"] == 30 and row["karsilastirma"]["MS"]["durum"] == "farklı"
    m.fetched_utc = "2026-12-14T01:00:00Z"
    G.st_ilk_motor(ctx)
    assert not ctx.extra["ilk_motor_maclar"][0]["karsilastirma"]
    args.en_fazla = 1
    G.st_ilk_motor(ctx)
    assert len(ctx.extra["ilk_motor_atlanan"]) + len(ctx.extra["ilk_motor_maclar"]) == 1


def test_same_day_and_weights():
    past = [(DAY - dt.timedelta(days=i), 1, 2) for i in range(5, 0, -1)]
    polluted = past + [(DAY, 100, 0)]
    assert ea.rates(past, past, past, DAY) == ea.rates(polluted, polluted, polluted, DAY)
    p = pd.DataFrame(dict(ilk=[0.7] * 120, piyasa=[0.2] * 120, sonuc=[0] * 120))
    assert weight(p) == 0 and weight(p.assign(sonuc=1)) == 0.5 and weight(p.head()) == 0


def test_gol_modeli_sizinti_yok_ve_elo_yonu():
    past = [(DAY - dt.timedelta(days=i), 1, 1) for i in range(9, 0, -1)]
    esit, guclu = ea.rates(past, past, past, DAY), ea.rates(past, past, past, DAY, 200)
    assert guclu[0] > esit[0] and guclu[1] < esit[1]
    assert ea.rates(past[:3], past, past, DAY) is None
    g = fixtures()
    kirli = pd.concat([g, g.tail(3).assign(MatchDate=pd.Timestamp(DAY), FTHome=9, FTAway=0)])
    assert ea.estimate(g, "Gaziantep", "Besiktas", DAY) == ea.estimate(kirli, "Gaziantep", "Besiktas", DAY)


def test_report_hides_unlisted(tmp_path):
    import json

    args = G.build_parser().parse_args(["--cikti", str(tmp_path)])
    ctx = G.Ctx(args=args, day=DAY, now=dt.datetime(2026, 12, 14, 9, tzinfo=dt.timezone.utc))
    ctx.matches = [
        G.Match(
            home="Unlisted",
            away="Second",
            kickoff_utc="2026-12-14T14:00:00Z",
            league="T1",
            source="test",
            x12=[2, 3, 4],
            ou25=None,
            fetched_utc="2026-12-14T08:00:00Z",
        )
    ]
    ctx.extra["ilk_bulten"] = []
    G.st_rapor(ctx, [])
    assert json.loads((tmp_path / "rapor.json").read_text())["maclar"] == []
    assert len(ctx.matches) == 1


def test_independent_halves_and_provenance():
    g = fixtures()
    full, half = ea.estimate_with_halves(g, "Gaziantep", "Besiktas", DAY, division="T1")
    assert abs(full["MS 1"] + full["MS X"] + full["MS 2"] - 1.0) < 1e-6
    assert abs(half["İY 1"] + half["İY X"] + half["İY 2"] - 1.0) < 1e-6
    assert abs(half["2Y 1"] + half["2Y X"] + half["2Y 2"] - 1.0) < 1e-6
    assert ea.resolve({"home": "A", "away": "B", "league": "İngiltere Premier Lig Haftalık Bahisler"}, {}) == (
        None,
        "ozel_bahis",
    )
    cmp_h = ea.compare_halves(half, {"İY 1": 0.4, "İY X": 0.35, "İY 2": 0.25}, {"İY 1": 2.2, "İY X": 2.8, "İY 2": 3.5})
    assert "İY" in cmp_h and cmp_h["İY"]["durum"] in ("aynı", "farklı")
    m = G.Match(
        home="Gaziantep",
        away="Besiktas",
        kickoff_utc="2026-12-14T17:00:00Z",
        league="T1",
        source="Pinnacle",
        x12=[2.1, 3.3, 3.4],
        ou25=[1.9, 1.9],
        fetched_utc="2026-12-14T08:00:00Z",
    )
    rep = G.report_match(m, dt.datetime(2026, 12, 14, 9, tzinfo=dt.timezone.utc))
    assert rep["veri_kaynaklari"]["yari"]["bagimsiz_uc_motor_onayi_sayilir_mi"] is False
    assert rep["veri_kaynaklari"]["korner_kart"]["resmi_kasa_onayi"] is False


def test_new_archive_aliases_and_cross_country_corner_guard(monkeypatch, tmp_path):
    ukr = pd.DataFrame(
        [(pd.Timestamp(2026, 11, d), "wiki/ukrayna", "Obolon Kyiv", "Epitsentr Kamianets-Podilskyi", 1, 1)
         for d in range(1, 6)],
        columns=ea.FIELDS,
    )
    uga = pd.DataFrame(
        [(pd.Timestamp(2026, 11, d), "world/africa/uganda/ug1", "Police FC", "BUL FC", 2, 0)
         for d in range(1, 6)]
        + [(pd.Timestamp(2026, 11, d), "world/africa/uganda/ug1", "KCCA FC", "Gaddafi Modern FC", 1, 0)
           for d in range(6, 11)],
        columns=ea.FIELDS,
    )
    groups = {"wiki/ukrayna": ukr, "world/africa/uganda/ug1": uga}
    assert ea.resolve({"home": "Obolon Kiev", "away": "Epicentr Dunaivtsi", "league": "Ukrayna Premier Ligi"}, groups)[0] == (
        "wiki/ukrayna", "Obolon Kyiv", "Epitsentr Kamianets-Podilskyi"
    )
    assert ea.resolve({"home": "Uganda Police", "away": "Bul", "league": "Uganda Premier Ligi"}, groups)[0] == (
        "world/africa/uganda/ug1", "Police FC", "BUL FC"
    )
    assert ea.resolve({"home": "Kampala C.", "away": "Gaddafi", "league": "Uganda Premier Ligi"}, groups)[0] == (
        "world/africa/uganda/ug1", "KCCA FC", "Gaddafi Modern FC"
    )

    from quantfoot.markets import korner_kart_piyasa as kk

    d = tmp_path / "data"
    d.mkdir()
    pd.DataFrame([
        dict(MatchDate="2026-10-01", Division="I1", HomeTeam="Parma", AwayTeam="Verona", FTHome=1, FTAway=1),
        dict(MatchDate="2026-10-02", Division="I1", HomeTeam="Milan", AwayTeam="Parma", FTHome=2, FTAway=0),
    ]).to_csv(d / "matches.csv", index=False)
    monkeypatch.setattr(G, "ROOT", tmp_path)
    monkeypatch.setattr(kk, "prepare", lambda frame: frame)
    monkeypatch.setattr(kk, "team_state", lambda frame: {"teams": {"Parma": {}, "Verona": {}, "Milan": {}}})
    monkeypatch.setattr(kk, "load", lambda: object())
    args = G.build_parser().parse_args([])
    ctx = G.Ctx(args=args, day=DAY, now=dt.datetime(2026, 12, 14, 9, tzinfo=dt.timezone.utc))
    ctx.matches = [G.Match(home="Parma", away="Verona", league=None, source="test",
                           kickoff_utc="2026-12-14T15:00:00Z", x12=[2.0, 3.3, 3.5], ou25=None,
                           nesine_lig="Endonezya 1. Lig")]
    assert "0 maç (arşivde takımı bulunmayan 1)" == G.st_korner_kart(ctx)
    assert ctx.matches[0].korner_kart == {}


def test_multi_code_fc_leagues_merge_and_estimate():
    fc_j2 = pd.DataFrame(
        [(pd.Timestamp(2026, 11, d), "fc/japan2", "Albirex Niigata", "Blaublitz Akita", 2, 1)
         for d in range(1, 6)],
        columns=ea.FIELDS,
    )
    bl3 = pd.DataFrame(
        [(pd.Timestamp(2026, 11, d), "openligadb/bl3", "Dynamo Dresden", "Hansa Rostock", 1, 0)
         for d in range(1, 4)],
        columns=ea.FIELDS,
    )
    fc_g3 = pd.DataFrame(
        [(pd.Timestamp(2026, 11, d), "fc/germany3", "Dynamo Dresden", "Hansa Rostock", 1, 0)
         for d in range(4, 7)],
        columns=ea.FIELDS,
    )
    groups = {"fc/japan2": fc_j2, "openligadb/bl3": bl3, "fc/germany3": fc_g3}
    assert ea.resolve({"home": "Albirex Niigata", "away": "Blaublitz Akita", "league": "Japonya J2 Ligi"}, groups)[0] == (
        "fc/japan2", "Albirex Niigata", "Blaublitz Akita"
    )
    pair, reason = ea.resolve({"home": "Dynamo Dresden", "away": "Hansa Rostock", "league": "Almanya 3. Lig"}, groups)
    assert reason is None and pair == ("fc/germany3|openligadb/bl3", "Dynamo Dresden", "Hansa Rostock")
    merged = groups[pair[0]]
    assert len(merged) == 6
    probs = ea.estimate(merged, "Dynamo Dresden", "Hansa Rostock", DAY)
    assert abs(probs["MS 1"] + probs["MS X"] + probs["MS 2"] - 1.0) < 1e-6


def test_odc_and_spelling_alias_leagues_resolve():
    odc_uae = pd.DataFrame(
        [(pd.Timestamp(2025, 4, d), "odc/united-arab-emirates", "Al Ain", "Shabab Al Ahli", 2, 1)
         for d in range(1, 6)],
        columns=ea.FIELDS,
    )
    rsa = pd.DataFrame(
        [(pd.Timestamp(2026, 11, d), "espn/rsa.1", "Mamelodi Sundowns", "Orlando Pirates", 1, 0)
         for d in range(1, 6)],
        columns=ea.FIELDS,
    )
    tha = pd.DataFrame(
        [(pd.Timestamp(2026, 11, d), "fc/thai1", "Buriram United", "Bangkok United", 2, 0)
         for d in range(1, 6)],
        columns=ea.FIELDS,
    )
    groups = {"odc/united-arab-emirates": odc_uae, "espn/rsa.1": rsa, "fc/thai1": tha}
    assert ea.resolve({"home": "Al Ain", "away": "Shabab Al Ahli", "league": "BAE - Arap Körfez Ligi"}, groups)[0] == (
        "odc/united-arab-emirates", "Al Ain", "Shabab Al Ahli"
    )
    assert ea.resolve({"home": "Mamelodi Sundowns", "away": "Orlando Pirates", "league": "Güney Afrika Premier Lig"}, groups)[0] == (
        "espn/rsa.1", "Mamelodi Sundowns", "Orlando Pirates"
    )
    assert ea.resolve({"home": "Buriram United", "away": "Bangkok United", "league": "Tayland 1.Lig"}, groups)[0] == (
        "fc/thai1", "Buriram United", "Bangkok United"
    )
