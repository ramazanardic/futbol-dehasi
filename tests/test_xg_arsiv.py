import csv
import datetime as dt
import gzip
import json
import types

import pytest

from quantfoot.data import xg_arsiv as X


def _m(i, day, h, a, hg, ag, hx, ax, done=True):
    return {"id": str(i), "isResult": done, "datetime": f"{day} 20:00:00", "h": {"title": h}, "a": {"title": a},
            "goals": {"h": str(hg), "a": str(ag)}, "xG": {"h": str(hx), "a": str(ax)}}


def test_parse_dates_keeps_only_finished_valid():
    dates = [_m(1, "2024-08-17", "Manchester United", "Fulham", 1, 0, 2.04, 0.43),
             _m(2, "2024-08-18", "Arsenal", "Wolverhampton Wanderers", 2, 0, 1.2, 0.3, done=False),
             {**_m(3, "2024-08-18", "Everton", "Brighton", 0, 3, 0.5, 1.6), "xG": {"h": None, "a": "1"}},
             "bozuk"]
    rows = X.parse_dates(dates, "EPL", 2024)
    assert [r["us_id"] for r in rows] == ["1"]
    assert rows[0]["ev_xg"] == 2.04 and rows[0]["hg"] == 1 and rows[0]["tarih"] == "2024-08-17"


def test_dates_from_html_old_format():
    blob = json.dumps([_m(9, "2019-08-09", "Liverpool", "Norwich", 4, 1, 2.2, 1.1)]).replace("'", "\\'")
    enc = "".join(f"\\x{ord(c):02x}" if c in '{}[]":,' else c for c in blob)
    html = f"<script>var datesData = JSON.parse('{enc}');</script>"
    assert X.parse_dates(X.dates_from_html(html), "EPL", 2019)[0]["ev"] == "Liverpool"


def test_team_map_votes_and_attach():
    rows, fd = [], []
    base = dt.date(2024, 8, 10)
    teams = [("Manchester United", "Man United"), ("Wolverhampton Wanderers", "Wolves"),
             ("Newcastle United", "Newcastle"), ("Nottingham Forest", "Nott'm Forest")]
    k = 0
    for i, (uh, fh) in enumerate(teams):
        for j, (ua, fa) in enumerate(teams):
            if i == j:
                continue
            day = base + dt.timedelta(days=7 * k)
            k += 1
            rows.append({"tarih": day.isoformat(), "lig": "EPL", "sezon": 2024, "us_id": str(k), "ev": uh, "dep": ua,
                         "hg": k % 4, "ag": (k * 3) % 5, "ev_xg": 1.0, "dep_xg": 1.0})
            # football-data bazen bir gün sonra yazar
            fd.append({"div": "E0", "date": (day + dt.timedelta(days=k % 2)).isoformat(), "home": fh, "away": fa,
                       "hg": k % 4, "ag": (k * 3) % 5})
    stats = X.attach_fd_names(rows, fd)
    assert stats["eslesen"] == len(rows)
    assert {(r["ev"], r["ev_fd"]) for r in rows} >= {("Wolverhampton Wanderers", "Wolves"),
                                                    ("Nottingham Forest", "Nott'm Forest")}
    look = X.team_lookup(rows)
    r0 = rows[0]
    assert look[("E0", r0["tarih"], r0["ev_fd"], r0["dep_fd"])] == (1.0, 1.0)


def test_unmatched_team_stays_blank():
    rows = [{"tarih": "2024-08-10", "lig": "RFPL", "sezon": 2024, "us_id": "1", "ev": "Zzz Tiny", "dep": "Qqq Other",
             "hg": 9, "ag": 9, "ev_xg": 1.0, "dep_xg": 1.0}]
    stats = X.attach_fd_names(rows, [{"div": "RUS", "date": "2024-08-10", "home": "Spartak Moscow",
                                      "away": "CSKA Moscow", "hg": 1, "ag": 0}])
    assert stats["eslesen"] == 0 and rows[0]["div"] == "" and rows[0]["ev_fd"] == ""


def test_write_read_merge_roundtrip(tmp_path):
    p = tmp_path / "x.csv.gz"
    a = X.parse_dates([_m(1, "2024-08-17", "A", "B", 1, 0, 1.5, 0.5)], "EPL", 2024)
    b = X.parse_dates([_m(1, "2024-08-17", "A", "B", 1, 0, 1.7, 0.5), _m(2, "2024-08-18", "C", "D", 0, 0, .2, .3)],
                      "EPL", 2024)
    X.write_xg(X.merge(a, b), p)
    first = p.read_bytes()
    got = X.read_xg(p)
    assert len(got) == 2 and got[0]["ev_xg"] == 1.7
    X.write_xg(got, p)
    assert p.read_bytes() == first  # aynı içerik aynı bayt


class _Resp:
    def __init__(self, code, payload=None, text=""):
        self.status_code, self._p, self.headers = code, payload, {"Content-Type": "text/html"}
        self.text = json.dumps(payload) if payload is not None else text

    def json(self):
        if self._p is None:
            raise ValueError
        return self._p


class _Session:
    def __init__(self, ajax):
        self.ajax, self.calls = ajax, []

    def get(self, url, headers=None, timeout=None):
        self.calls.append((url, headers))
        if "getLeagueData" in url:
            return self.ajax
        return _Resp(503, text="We will come back soon")


def test_fetch_uses_ajax_headers_and_reports_failure():
    s = _Session(_Resp(200, {"dates": [_m(1, "2024-08-17", "A", "B", 1, 0, 1.5, 0.5)], "teams": {}}))
    rows, status = X.fetch_league_season(s, "EPL", 2024)
    assert status == "tamam" and len(rows) == 1
    assert s.calls[0][0].endswith("/league/EPL/2024")  # önce sayfa (çerez + eski biçim)
    url, hdr = s.calls[1]
    assert url.endswith("/getLeagueData/EPL/2024") and hdr["X-Requested-With"] == "XMLHttpRequest"
    assert hdr["Referer"].endswith("/league/EPL/2024")
    rows, status = X.fetch_league_season(_Session(_Resp(404)), "EPL", 2024)
    assert rows == [] and "404" in status and "veri yok" in status
    rows, status = X.fetch_league_season(_Session(_Resp(200, None, text="<html>bakım</html>")), "EPL", 2024)
    assert rows == [] and "JSON değil" in status


def test_current_season():
    assert X.current_season(dt.date(2026, 12, 11)) == 2026
    assert X.current_season(dt.date(2026, 3, 1)) == 2025


def test_shots_to_matches_sums_xg_and_uses_home_away_column():
    import pandas as pd

    from quantfoot.data.xg_arsiv import shots_to_matches

    shots = pd.DataFrame({
        "match_id": [1.0, 1.0, 1.0, 2.0, 2.0, 3.0],
        "date": ["2023-08-12 14:00:00"] * 3 + ["2023-08-13 16:30:00"] * 2 + ["bozuk"],
        "home_team": ["Arsenal"] * 3 + ["Chelsea"] * 2 + ["X"],
        "away_team": ["Fulham"] * 3 + ["Liverpool"] * 2 + ["Y"],
        "home_goals": [2.0] * 3 + [1.0] * 2 + [0.0],
        "away_goals": [0.0] * 3 + [1.0] * 2 + [0.0],
        "season": [2023.0] * 6,
        "h_a": ["h", "h", "a", None, None, "h"],
        "home_away": [None, None, None, "a", "a", None],
        "xG": [0.5, 0.25, 0.1, 0.3, 0.2, 0.1],
    })
    rows = {r["us_id"]: r for r in shots_to_matches(shots, "EPL")}
    assert set(rows) == {"1", "2"}  # bozuk tarihli maç atlanır
    assert rows["1"]["ev_xg"] == 0.75 and rows["1"]["dep_xg"] == 0.1 and rows["1"]["tarih"] == "2023-08-12"
    assert rows["2"]["ev_xg"] == 0.0 and rows["2"]["dep_xg"] == 0.5  # ev sahibinin şutu yok -> 0
    assert rows["2"]["hg"] == 1 and rows["2"]["sezon"] == 2023


def test_fetch_wfr_league_reads_rds(tmp_path):
    pyreadr = pytest.importorskip("pyreadr")
    import pandas as pd

    from quantfoot.data.xg_arsiv import fetch_wfr_league

    shots = pd.DataFrame({"match_id": [7.0, 7.0], "date": ["2020-01-01 15:00:00"] * 2, "home_team": ["A", "A"],
                          "away_team": ["B", "B"], "home_goals": [1.0, 1.0], "away_goals": [0.0, 0.0],
                          "season": [2019.0, 2019.0], "h_a": ["h", "a"], "xG": [0.4, 0.2]})
    f = tmp_path / "x.rds"
    pyreadr.write_rds(str(f), shots)

    class _S:
        def get(self, url, **kw):
            assert "worldfootballR_data" in url and "Serie_A_shot_data.rds" in url
            return types.SimpleNamespace(status_code=200, content=f.read_bytes())

    rows, status = fetch_wfr_league(_S(), "Serie_A")
    assert status == "tamam (arşiv)" and len(rows) == 1 and rows[0]["ev_xg"] == 0.4


def _xg_file(tmp_path):
    rows = []
    teams = [("Manchester United", "Fulham"), ("Arsenal", "Wolverhampton Wanderers"), ("Fulham", "Arsenal"),
             ("Wolverhampton Wanderers", "Manchester United"), ("Arsenal", "Manchester United"),
             ("Fulham", "Wolverhampton Wanderers")]
    for i, (h, a) in enumerate(teams):
        day = (dt.date(2026, 8, 15) + dt.timedelta(days=7 * i)).isoformat()
        rows.append({"tarih": day, "lig": "EPL", "sezon": 2026, "us_id": str(i), "ev": h, "dep": a, "hg": i % 3,
                     "ag": 1, "ev_xg": 1.0 + i / 10, "dep_xg": 0.5, "div": "", "ev_fd": "", "dep_fd": ""})
    path = tmp_path / "xg.csv.gz"
    X.write_xg(rows, path)
    om = {"Manchester United": "Man Utd", "Fulham": "Fulham FC", "Arsenal": "Arsenal FC",
          "Wolverhampton Wanderers": "Wolves"}
    results = [{"date": r["tarih"], "home": om[r["ev"]], "away": om[r["dep"]], "ft_home": str(r["hg"]),
                "ft_away": str(r["ag"])} for r in rows]
    return path, results


def test_real_xg_lookup_maps_first_engine_names(tmp_path, monkeypatch):
    path, results = _xg_file(tmp_path)
    out = X.real_xg_lookup("ENG_1_premier-league", results, path=path)
    assert len(out) == 6
    assert out[("2026-08-15", "Man Utd", "Fulham FC")] == (1.0, 0.5)
    assert X.real_xg_lookup("TUR_1_super-lig", results, path=path) == {}  # Understat'ta yok
    monkeypatch.setenv("QUANTFOOT_GERCEK_XG", "0")
    assert X.real_xg_lookup("ENG_1_premier-league", results, path=path) == {}


def test_first_engine_uses_real_xg_when_matched(tmp_path, monkeypatch):
    from quantfoot.data import open_matchday as OM

    path, results = _xg_file(tmp_path)
    monkeypatch.setattr(X, "XG_FILE", path)
    head = "date,home,away,ft_home,ft_away,home_shots,away_shots,home_target,away_target\n"
    body = "".join(f"{r['date']},{r['home']},{r['away']},{r['ft_home']},{r['ft_away']},10,10,4,4\n" for r in results)
    obs, _, _ = OM.parse_results_csv(head + body, league_code="ENG_1_premier-league")
    assert obs[0].home_xg == 1.0 and obs[0].away_xg == 0.5
    proxy = OM.estimate_shot_proxy_xg(10, 4)
    obs, _, _ = OM.parse_results_csv(head + body, league_code="TUR_1_super-lig")
    assert obs[0].home_xg == proxy


def test_empty_understat_payload_is_not_a_success():
    session = _Session(_Resp(200, {"dates": [], "teams": {}}))
    rows, status = X.fetch_league_season(session, "EPL", 2026)
    assert rows == []
    assert not status.startswith("tamam")


def test_real_xg_rejects_shifted_wrong_score_and_conflicting_rows(tmp_path):
    path, results = _xg_file(tmp_path)
    rows = X.read_xg(path)
    for r, obs in zip(rows, results):
        obs.update(home=r["ev"], away=r["dep"])
    first, second, third = rows[:3]
    first["tarih"] = "2026-08-16"
    second["hg"] += 1
    rows.append(dict(third, us_id="conflict", ev_xg=third["ev_xg"] + 1))
    X.write_xg(rows, path)

    result = X.real_xg_lookup("E0", results, path=path)
    assert set(result) == {(r["date"], r["home"], r["away"]) for r in results[3:]}


def test_real_xg_tracks_archive_and_fallback_sources(tmp_path, monkeypatch):
    from quantfoot.data import open_matchday as OM

    path, results = _xg_file(tmp_path)
    first, second = results[:2]
    original = X.read_xg(path)[0]
    first.update(home=original["ev"], away=original["dep"])
    X.write_xg([original], path)
    fallback = tmp_path / "fd.csv.gz"
    with gzip.open(fallback, "wt", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, X.FD_XG_FIELDS)
        writer.writeheader()
        writer.writerow(dict(tarih=second["date"], div="E0", sezon="2627", ev=second["home"], dep=second["away"],
                             hg=second["ft_home"], ag=second["ft_away"], ev_xg=1.2, dep_xg=0.8,
                             kaynak="football-data"))
    monkeypatch.setattr(X, "XG_FILE", path)
    monkeypatch.setattr(X, "FD_XG_FILE", fallback)
    head = "date,home,away,ft_home,ft_away,home_shots,away_shots,home_target,away_target\n"
    body = "".join(f"{r['date']},{r['home']},{r['away']},{r['ft_home']},{r['ft_away']},10,10,4,4\n"
                   for r in (first, second, results[2]))
    obs, _, _ = OM.parse_results_csv(head + body, league_code="E0")
    assert [o.xg_source for o in obs] == ["understat", "football-data", "shot_proxy"]
    assert (obs[1].home_xg, obs[1].away_xg) == (1.2, 0.8)


def test_football_data_xg_requires_exact_identity_and_finite_values(tmp_path, monkeypatch):
    d = "2026-10-10"
    names = [("Alpha", "Bravo"), ("Charlie", "Delta"), ("Echo", "Foxtrot"), ("Golf", "Hotel")]
    results = [dict(date=d, home=h, away=a, ft_home=1, ft_away=0) for h, a in names]
    rows = [dict(tarih=d, div="T1", ev=h, dep=a, hg=1, ag=0, ev_xg=1.2, dep_xg=0.8)
            for h, a in names]
    rows[0]["tarih"] = "2026-10-11"
    rows[1]["ag"] = 2
    rows[2]["ev_xg"] = float("nan")
    rows.append(rows[3].copy())  # A duplicate copy is not conflicting evidence.
    monkeypatch.setattr(X, "_cached_fd_xg", lambda path: rows)
    out = X.sourced_xg_lookup("T1", results, path=tmp_path / "empty", fd_xg_path=tmp_path / "fd")
    assert out == {(d, "Golf", "Hotel"): (1.2, 0.8, "football-data")}
    rows.append(dict(rows[3], dep_xg=0.9))
    assert not X.sourced_xg_lookup("T1", results, path=tmp_path / "empty", fd_xg_path=tmp_path / "fd")


def test_team_summary_separates_xg_sources_and_compares_same_matches(monkeypatch):
    from quantfoot.data import open_matchday as OM

    monkeypatch.setattr(X, "sourced_xg_lookup", lambda *_: {
        ("2026-08-01", "Alpha", "Bravo"): X.SourcedXG(1.2, 0.5, "understat"),
        ("2026-08-08", "Alpha", "Bravo"): X.SourcedXG(0.8, 0.7, "football-data"),
    })
    _, profiles, _ = OM.parse_results_csv(
        "date,home,away,ft_home,ft_away,home_shots,away_shots\n"
        "2026-08-01,Alpha,Bravo,2,0,,\n"
        "2026-08-08,Alpha,Bravo,1,0,,\n"
        "2026-08-15,Alpha,Bravo,1,0,10,3\n"
        "2026-08-22,Alpha,Bravo,8,0,,\n", league_code="E0",
    )
    stats = OM._team_stats(profiles["Alpha"])
    assert stats["gf_pg"] == 3.0
    assert stats["proxy_xg_pg"] == 1.15
    assert stats["finishing_delta"] == -0.15
    assert {k: v["matches"] for k, v in stats["xg_by_source"].items()} == {
        "understat": 1, "football-data": 1, "shot_proxy": 1,
    }
    assert stats["xg_by_source"]["understat"]["goals_for_pg"] == 2.0


def test_cards_and_corners_use_only_actual_observation_counts():
    from quantfoot.data import open_matchday as OM

    head = "date,home,away,ft_home,ft_away,home_corners,away_corners,home_yellow,away_yellow,home_red,away_red\n"
    known = "2026-08-01,Alpha,Bravo,1,0,2,3,2,1,0,0\n"
    sparse = "".join(f"2026-08-{i:02},Alpha,Bravo,1,0,,,20,20,,\n" for i in range(2, 12))
    _, baseline, avgs0 = OM.parse_results_csv(head + known)
    _, profiles, avgs = OM.parse_results_csv(head + known + sparse)
    assert avgs["cards_per_match"] == avgs0["cards_per_match"] == 3.0
    assert profiles["Alpha"].cards_matches == profiles["Alpha"].corners_matches == 1
    assert profiles["Alpha"].total_cards_pg == 2.0  # An explicitly observed zero red is valid.
    assert OM.estimate_corners_and_cards(profiles["Alpha"], profiles["Bravo"], avgs) == (
        OM.estimate_corners_and_cards(baseline["Alpha"], baseline["Bravo"], avgs0)
    )
