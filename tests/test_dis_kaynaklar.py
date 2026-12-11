"""Club Elo view and archive update (21 Nov)."""

from __future__ import annotations

import datetime as dt
import importlib.util
from pathlib import Path
import sys


SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
TSI = dt.timezone(dt.timedelta(hours=3))


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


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
