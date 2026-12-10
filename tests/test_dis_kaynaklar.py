"""Club Elo view and archive update (21 Nov)."""

from __future__ import annotations

import datetime as dt
import importlib.util
from pathlib import Path
import sys

import pandas as pd

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
TSI = dt.timezone(dt.timedelta(hours=3))


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_elo_table_from_archive_and_view(tmp_path, monkeypatch):
    el = _load("elo_gorus")
    rows = [{"HomeElo": 1600, "AwayElo": 1600, "FTResult": r} for r in "H" * 45 + "D" * 30 + "A" * 25 for _ in range(4)]
    rows += [{"HomeElo": 1800, "AwayElo": 1600, "FTResult": r} for r in "H" * 70 + "D" * 20 + "A" * 10 for _ in range(4)]
    pd.DataFrame(rows).to_csv(tmp_path / "m.csv", index=False)
    t = el.calibrate(tmp_path / "m.csv", tmp_path / "t.json")
    assert set(t["rows"]) == {"0", "200"} and t["rows"]["0"][:3] == [0.45, 0.30, 0.25]
    monkeypatch.setattr(el, "TABLE", tmp_path / "t.json")
    el._table.cache_clear()
    p1, px, p2 = el.probs_1x2(100)
    assert abs(p1 - 0.575) < 1e-9 and abs(px - 0.25) < 1e-9 and abs(p1 + px + p2 - 1) < 1e-9
    (tmp_path / "elo.csv").write_text("Rank,Club,Country,Level,Elo,From,To\n1,Arsenal,ENG,1,1800,x,y\n2,Chelsea,ENG,1,1600,x,y\n",
                                      encoding="utf-8")
    monkeypatch.setattr(el, "RATINGS", tmp_path / "elo.csv")
    el.ratings.cache_clear()
    v = el.match_view({"home": "Arsenal", "away": "Chelsea"})
    assert abs(v["MS 1"] - 0.70) < 1e-9 and abs(v["ÇŞ X2"] - 0.30) < 1e-9
    assert el.match_view({"home": "Unknown FC", "away": "Chelsea"}) is None


def test_archive_update_appends_only_new_matches(tmp_path):
    ar = _load("arsiv_guncelle")
    cols = ["Division", "MatchDate", "MatchTime", "HomeTeam", "AwayTeam", "FTHome", "FTAway", "FTResult", "HTHome", "HTAway",
            "OddHome"]
    (tmp_path / "m.csv").write_text(",".join(cols) + "\nE0,2026-08-21,,Arsenal,Coventry,3.0,0.0,H,2.0,0.0,1.5\n", encoding="utf-8")
    season = tmp_path / "season_2627"
    season.mkdir()
    season.joinpath("E0.csv").write_text(
        "Div,Date,Time,HomeTeam,AwayTeam,FTHG,FTAG,FTR,HTHG,HTAG,HTR,AvgH\n"
        "E0,21/08/2026,20:00,Arsenal,Coventry,3,0,H,2,0,H,1.5\n"
        "E0,22/08/2026,15:00,Hull,Man United,2,0,H,2,0,H,4.2\n"
        "E0,30/11/2026,15:00,Hull,Arsenal,,,,,,,3.1\n", encoding="utf-8")
    before = (tmp_path / "m.csv").read_text(encoding="utf-8")
    assert ar.update(tmp_path / "m.csv", tmp_path) == 1
    after = (tmp_path / "m.csv").read_text(encoding="utf-8")
    assert after.startswith(before) and "2026-08-22" in after          # old rows untouched, only the new one added
    assert ar.update(tmp_path / "m.csv", tmp_path) == 0                  # idempotent
