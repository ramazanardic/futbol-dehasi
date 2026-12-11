import json
from pathlib import Path

from quantfoot.data import understat

FIX = Path(__file__).parent / "fixtures"


def test_understat_embedded_json_and_form():
    teams = {"1": {"title": "Manchester City", "history": [
        {"xG": 2.0, "xGA": 0.5, "scored": 4, "missed": 0}, {"xG": 1.5, "xGA": 1.0, "scored": 3, "missed": 1},
        {"xG": 1.0, "xGA": 0.8, "scored": 3, "missed": 0}]}}
    raw = json.dumps(teams).encode("unicode_escape").decode().replace('"', "\\x22")
    html = f"<script>var teamsData = JSON.parse('{raw}');</script>"
    blobs = understat.extract_json_blobs(html)
    assert blobs["teamsData"]["1"]["title"] == "Manchester City"
    f = understat.team_xg_form(blobs["teamsData"], "Man City")
    assert f["n"] == 3 and f["xg"] == 1.5 and "üstünde" in f["flag"]
    assert understat.extract_json_blobs("<html>We will come back soon</html>") == {}


def test_understat_cutoff_uses_only_valid_previous_days_in_chronological_order():
    import datetime as dt

    def row(when, xg):
        return {"date": when, "xG": xg, "xGA": .8, "scored": 1, "missed": 0}

    teams = {"1": {"title": "Manchester City", "history": [
        row("2026-11-20 15:00:00", 3), row("2026-11-22", 99),
        row("2026-11-21 11:00:00", 99), row("2026-11-18", 5),
        row("2026-11-19", 1), row("2026-11-20 xx", 99),
        row("2026-11-20 17:00:00", "nan"), row(None, 99)]}}
    out = understat.team_xg_form(teams, "Man City", last_n=2, before_day=dt.date(2026, 11, 21))
    assert out["n"] == 2 and out["xg"] == 2
