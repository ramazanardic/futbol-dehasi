import datetime as dt
import json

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
