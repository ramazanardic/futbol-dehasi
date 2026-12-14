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
