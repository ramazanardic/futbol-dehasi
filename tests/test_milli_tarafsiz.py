"""ESPN'den eklenen milli maçlar tarafsız saha bilgisini korumalı."""

import pandas as pd

from quantfoot.data import live_espn as LE


def _event(day, home, away, neutral):
    comp = {"competitors": [{"homeAway": "home", "team": {"displayName": home}, "score": "1"},
                            {"homeAway": "away", "team": {"displayName": away}, "score": "0"}]}
    if neutral is not None:
        comp["neutralSite"] = neutral
    return {"date": f"{day}T18:00Z", "status": {"type": {"name": "STATUS_FULL_TIME"}}, "competitions": [comp]}


def test_espn_sync_keeps_neutral_site(tmp_path, monkeypatch):
    csv = tmp_path / "international_results.csv"
    pd.DataFrame([{"date": "2026-10-01", "home_team": "Turkey", "away_team": "Spain", "home_score": 1,
                   "away_score": 1, "tournament": "Friendly", "city": "x", "country": "y", "neutral": False}]
                 ).to_csv(csv, index=False)
    monkeypatch.setattr(LE, "ensure_file", lambda path, url, refresh=False: csv)
    days = {"20261002": [_event("2026-10-02", "Spain", "Turkey", True)],
            "20261003": [_event("2026-10-03", "Turkey", "Spain", None)]}
    monkeypatch.setattr(LE, "_fetch_espn_day", lambda d: days.get(d, []))
    df = LE.load_international_history(data_dir=tmp_path, sync_through_date="2026-10-03", min_date="2026-01-01")
    got = {r.date.strftime("%m-%d"): bool(r.neutral) for r in df.itertuples()}
    assert got == {"10-01": False, "10-02": True, "10-03": False}


def test_slate_and_senior_history_exclude_out_of_scope_fixtures(tmp_path, monkeypatch):
    normal = _event("2026-10-02", "Spain", "Turkey", True)
    women = _event("2026-10-02", "Spain", "Turkey", True) | {"season": {"slug": "fifa.wwc"}}
    juniors = _event("2026-10-02", "Spain", "Turkey", True) | {"season": {"slug": "uefa.u21"}}
    assert len(LE._parse_espn_events([normal, women], LE.normalize_international_team)) == 1
    csv = tmp_path / "international.csv"
    pd.DataFrame([{"date": "2026-10-01", "home_team": "Turkey", "away_team": "Spain",
                   "home_score": 1, "away_score": 0, "tournament": "Friendly"}]).to_csv(csv, index=False)
    monkeypatch.setattr(LE, "ensure_file", lambda *a, **kw: csv)
    monkeypatch.setattr(LE, "_fetch_espn_day", lambda day: [women, juniors])
    data = LE.load_international_history(data_dir=tmp_path, sync_through_date="2026-10-02", min_date="2026-01-01")
    assert len(data) == 1
    assert LE.normalize_club_team("Barcelona B", {"Barcelona", "Real Madrid"}) == "Barcelona B"
    assert LE.normalize_club_team("Greenford United", {"Greenfjord United", "Greenforrd United"}) == "Greenford United"
