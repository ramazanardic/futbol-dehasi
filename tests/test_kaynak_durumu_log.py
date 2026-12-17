"""Y28: kaynak hatası sessizce boş veriye dönmüyor; uyarı yazılıyor ve çıktı durumunu söylüyor."""

import logging

import pandas as pd
import requests

from quantfoot.data import live_espn as LE
from quantfoot.data import oddsmath as OM
from quantfoot.evaluation import settlement as ST


def _event(day, home, away):
    comp = {"competitors": [{"homeAway": "home", "team": {"displayName": home}, "score": "2"},
                            {"homeAway": "away", "team": {"displayName": away}, "score": "0"}]}
    return {"date": f"{day}T18:00Z", "status": {"type": {"name": "STATUS_FULL_TIME"}}, "competitions": [comp]}


def _milli(tmp_path, monkeypatch, fetch):
    csv = tmp_path / "international_results.csv"
    pd.DataFrame([{"date": "2026-10-01", "home_team": "Turkey", "away_team": "Spain", "home_score": 1,
                   "away_score": 1, "tournament": "Friendly", "city": "x", "country": "y", "neutral": False}]
                 ).to_csv(csv, index=False)
    monkeypatch.setattr(LE, "ensure_file", lambda path, url, refresh=False: csv)
    monkeypatch.setattr(LE, "_fetch_espn_day", fetch)
    return LE.load_international_history(data_dir=tmp_path, sync_through_date="2026-10-03", min_date="2026-01-01")


def test_international_sync_reports_failed_days(tmp_path, monkeypatch, caplog):
    def fetch(d):
        if d == "20261002":
            raise requests.ConnectionError("down")
        return [_event("2026-10-03", "Spain", "Turkey")]
    with caplog.at_level(logging.WARNING, logger=LE.__name__):
        df = _milli(tmp_path, monkeypatch, fetch)
    assert len(df) == 2
    assert df.attrs["kaynak_durumu"] == {"kaynak": "espn", "istenen_gun": 2, "basarisiz_gun": ["20261002"],
                                         "tamam": False}
    assert "1/2 gün alınamadı" in caplog.text


def test_international_sync_clean_run_is_marked_complete(tmp_path, monkeypatch, caplog):
    with caplog.at_level(logging.WARNING, logger=LE.__name__):
        df = _milli(tmp_path, monkeypatch, lambda d: [])
    assert df.attrs["kaynak_durumu"]["tamam"] is True
    assert caplog.text == ""


class _Resp:
    def __init__(self, code, js):
        self.status_code, self._js = code, js

    def json(self):
        return self._js

    def raise_for_status(self):
        if self.status_code != 200:
            raise requests.HTTPError(str(self.status_code))


def test_club_sync_counts_teams_whose_schedule_failed(monkeypatch, caplog):
    hist = pd.DataFrame([{"Division": "E0", "MatchDate": "2026-08-01", "HomeTeam": "Arsenal", "AwayTeam": "Chelsea",
                          "FTHome": 1, "FTAway": 0}])
    teams = {"sports": [{"leagues": [{"teams": [{"team": {"id": "1"}}, {"team": {"id": "2"}}]}]}]}

    def fake_get(url, timeout=10):
        if url.endswith("/teams"):
            return _Resp(200, teams)
        if "/teams/2/" in url:
            raise requests.Timeout("slow")
        return _Resp(200, {"events": []})
    monkeypatch.setattr(LE.requests, "get", fake_get)
    with caplog.at_level(logging.WARNING, logger=LE.__name__):
        out = LE.sync_club_recent_results(hist, divisions=["E0"])
    assert out.attrs["kaynak_durumu"]["basarisiz_takim"] == {"E0": 1}
    assert out.attrs["kaynak_durumu"]["tamam"] is False
    assert "1/2 takımın fikstürü alınamadı" in caplog.text
    assert "kaynak_durumu" not in hist.attrs  # girdi çerçevesi değişmedi


def test_club_sync_failed_team_list_marks_league(monkeypatch):
    hist = pd.DataFrame([{"Division": "E0", "MatchDate": "2026-08-01", "HomeTeam": "A", "AwayTeam": "B",
                          "FTHome": 1, "FTAway": 0}])
    monkeypatch.setattr(LE.requests, "get", lambda url, timeout=10: _Resp(503, {}))
    out = LE.sync_club_recent_results(hist, divisions=["E0"])
    assert out.attrs["kaynak_durumu"]["basarisiz_lig"] == ["E0"]


def test_oddsmath_event_odds_names_failed_markets(caplog):
    class Sess:
        def get(self, url, **kw):
            if "cat_id=%s" % OM.ODDSMATH_CAT_1X2 in url:
                raise requests.ConnectionError("x")
            return _Resp(500, {})
    with caplog.at_level(logging.WARNING, logger=OM.__name__):
        out = OM.fetch_oddsmath_event_odds("9", session=Sess())
    assert out["1x2"] is None
    assert out["kaynak_durumu"]["1x2"] == "hata: ConnectionError"
    assert all(v == "HTTP 500" for k, v in out["kaynak_durumu"].items() if k.startswith("ou"))
    assert len(out["kaynak_durumu"]) == 1 + len(OM.VERIFIED_OU_CATS)
    assert "alınamayan pazarlar" in caplog.text


def test_oddsmath_day_failure_is_logged(monkeypatch, caplog):
    monkeypatch.setattr(OM.requests, "get", lambda *a, **k: _Resp(429, {}))
    with caplog.at_level(logging.WARNING, logger=OM.__name__):
        assert OM.fetch_oddsmath_day("2026-12-17") == []
    assert "HTTP 429" in caplog.text


def test_settlement_stats_fetch_failure_is_logged(caplog):
    results = {"A1": {"completed": True, "status": "MS", "ft90": [1, 0]}}
    matches = [{"code": "A1", "home": "X", "away": "Y", "date": "2026-10-01", "espn_id": "55"}]

    def boom(*a, **k):
        raise RuntimeError("kapalı")
    with caplog.at_level(logging.WARNING, logger=ST.__name__):
        filled = ST.enrich_results_stats(results, matches, fetch_espn=boom, fd_lookup=boom)
    assert filled == 0
    assert "ESPN'den alınamadı" in caplog.text and "football-data'dan alınamadı" in caplog.text
