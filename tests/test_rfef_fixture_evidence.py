import datetime as dt
from pathlib import Path

from quantfoot.data import rfef_fixture_evidence as evidence

ROOT = Path(__file__).resolve().parents[1] / "data"
DAY = dt.date(2026, 12, 16)
NOW = dt.datetime(2026, 12, 16, tzinfo=dt.timezone.utc)


def test_group_scoped_calendar_distinguishes_the_two_zaragoza_clubs():
    index = evidence.load(ROOT, DAY, NOW)
    a, b = (index[k] for k in ("3382027", "3382032"))
    assert (a["group"], a["home"], a["away"]) == ("3", "Zaragoza-Racing Club", "UD Montecarlo")
    assert (b["group"], b["home"], b["away"]) == ("3", "Real Zaragoza", "C.D. Oberena")
    assert len(index) == 38
    assert {r["group"] for r in index.values()} == set("1234567")


def test_calendar_link_has_no_future_or_rescheduled_evidence():
    frozen = dt.datetime(2026, 12, 15, 22, 23, 22, tzinfo=dt.timezone.utc)
    assert not evidence.load(ROOT, DAY, frozen)
    index = evidence.load(ROOT, DAY, NOW)
    r = index["3382027"]
    fixture = {"code": 3382027, "league": evidence.LEAGUE, "home": r["nesine_home"],
               "away": r["nesine_away"], "kickoff_utc": r["nesine_kickoff_utc"]}
    assert evidence.for_fixture(fixture, index)["grup"] == 3
    assert evidence.for_fixture({**fixture, "home": r["nesine_away"]}, index) is None
    assert evidence.for_fixture({**fixture, "kickoff_utc": "2026-12-16T14:31:00Z"}, index) is None
    assert evidence.for_fixture({**fixture, "league": "İspanya La Liga"}, index) is None


def test_group1_verified_results_are_available_only_for_exact_observed_fixture():
    from quantfoot.data import engine_archive as archive

    frozen = dt.datetime(2026, 12, 15, 22, 23, 22, tzinfo=dt.timezone.utc)
    assert rfef_count(archive.history(ROOT, DAY, frozen)) == 0
    later = dt.datetime(2026, 12, 16, 1, tzinfo=dt.timezone.utc)
    index = evidence.load(ROOT, DAY, later)
    result = archive.history(ROOT, DAY, later)
    assert rfef_count(result) == 104
    matched = []
    for code, r in index.items():
        b = {"code": code, "home": r["nesine_home"], "away": r["nesine_away"], "league": evidence.LEAGUE,
             "kickoff_utc": r["nesine_kickoff_utc"]}
        link, _ = archive.resolve(b, result, rfef_index=index)
        assert archive.resolve(b, result)[0] is None
        assert archive.resolve({**b, "home": b["home"].removesuffix(" U19")}, result, rfef_index=index)[0] is None
        if link:
            matched.append(code)
            div, home, away = link
            assert div == evidence.GROUP1 and home.endswith(" U19") and away.endswith(" U19")
            assert archive.estimate(result[div], home, away, DAY, {})["MS 1"] > 0
    assert len(matched) == 6


def rfef_count(archive):
    return len(archive[evidence.GROUP1]) if evidence.GROUP1 in archive else 0


def test_copa_referee_is_source_timed_and_requires_exact_bulletin_and_display():
    from types import SimpleNamespace

    from quantfoot.data import rfef_referees

    kickoff = "2026-12-16T18:00:00Z"
    match = SimpleNamespace(home="Girona", away="Deportivo Alaves", kickoff_utc=kickoff)
    row = {"code": 3425437, "home": "Girona", "away": "Alaves",
           "league": "İspanya Kral Kupası", "kickoff_utc": kickoff}
    assert evidence.exact_bulletin_rows([match], [row]) == {id(match): row}
    later = NOW + dt.timedelta(hours=4, minutes=20)
    assert rfef_referees.for_fixture(row, DAY, NOW) is None
    assert rfef_referees.for_fixture(row, DAY, later) == "Javier Alberola"
    cup_row = {**row, "code": 3425434, "home": "UE Sant Andreu", "away": "Valencia",
               "kickoff_utc": "2026-12-16T20:00:00Z"}
    cup_match = SimpleNamespace(home="Unió Esportiva Sant Andreu", away="Valencia",
                                kickoff_utc=cup_row["kickoff_utc"])
    assert evidence.exact_bulletin_rows([cup_match], [cup_row]) == {id(cup_match): cup_row}
    assert rfef_referees.for_fixture(row, DAY, dt.datetime.fromisoformat(kickoff)) is None
    assert not evidence.exact_bulletin_rows([match], [row, {**row, "away": "Another team"}])
    for update in ({"league": "İspanya La Liga"}, {"kickoff_utc": "2026-12-16T18:01:00Z"},
                   {"home": "Alaves", "away": "Girona"}, {"code": 3425438}):
        assert not evidence.exact_bulletin_rows([match], [{**row, **update}])
        assert rfef_referees.for_fixture({**row, **update}, DAY, later) is None
