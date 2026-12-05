import datetime as dt
import json

import pandas as pd
import pytest

from mac_onu_uc_karsilastirma import _exclusive_json, main
from quantfoot.evaluation.matchday_triplet import HISTORY_COLUMNS, METHOD, History, freeze, scorecard

NOW = dt.datetime(2026, 12, 4, 19, tzinfo=dt.timezone.utc)
KO = NOW + dt.timedelta(hours=1)
CAPTURE = NOW - dt.timedelta(minutes=2)
REV = "a" * 40


def archive(fake_goals=15):
    common = {"sezon": "26", "yarisma": "L", "iy_ev": 0, "iy_dep": 0,
              "durum": "FT", "ham_skor": "", "kaynak": "test"}
    rows = []
    for i in range(100):
        rows.append(dict(common, tarih=(NOW.date() - dt.timedelta(days=i+1)).isoformat(),
                         ev="North" if i % 2 else "Other", dep="South" if i % 2 else "Third", hg=2, ag=1))
    rows.append(dict(common, tarih=NOW.date().isoformat(), ev="North", dep="South", hg=fake_goals, ag=1))
    return pd.DataFrame(rows, columns=HISTORY_COLUMNS)


def match(**changes):
    return dict({"code": 10, "home": "North", "away": "South", "kickoff_iso": KO.isoformat(),
                 "status": "fiyatlandı", "fair_1x2": [.60, .25, .15], "ref_1x2": [2, 4, 4],
                 "nesine_captured_utc": CAPTURE.isoformat(),
                 "ref_1x2_members": [{"source": "Smarkets (borsa)", "at": CAPTURE.isoformat()}]}, **changes)


def freeze_now(matches, history=None):
    return freeze(matches, history or History(archive()), now=NOW, generated=CAPTURE, revision=REV)


def final(**changes):
    return dict({"code": 10, "home": "North", "away": "South", "kickoff_iso": KO.isoformat(),
                 "status": "MS", "completed": False, "regulation_verified": True, "ft90": [2, 1],
                 "observed_at": (KO + dt.timedelta(hours=2)).isoformat()}, **changes)


def test_history_has_no_odds_input_or_same_day_leak():
    a, = freeze_now([match()])["records"]
    b, = freeze_now([match(ref_1x2=[3, 2, 6])], History(archive(fake_goals=9)))["records"]
    assert a["p"]["independent_football"] == b["p"]["independent_football"]
    assert a["history"]["training_sha256"] == b["history"]["training_sha256"]
    assert a["p"]["sharp_market"] != b["p"]["sharp_market"]


@pytest.mark.parametrize("changes, why", [
    ({"kickoff_iso": NOW.isoformat()}, "already_started"),
    ({"away": "Unknown"}, "history_unavailable"),
    ({"ref_1x2_members": [{"source": "Nesine", "at": CAPTURE.isoformat()}]}, "market_unverified"),
    ({"ref_1x2_members": [{"source": "Smarkets (borsa)", "at": (NOW - dt.timedelta(minutes=16)).isoformat()}]},
     "market_unverified"),
    ({"ref_1x2_members": [{"source": "Smarkets (borsa)", "at": NOW.isoformat()}]}, "market_unverified"),
    ({"fair_1x2": [.7, .3, .3]}, "model_unavailable"),
])
def test_cannot_freeze_unverified_or_late_rows(changes, why):
    d = freeze_now([match(**changes)])
    assert d["records"] == [] and d["counts"][why] == 1


def test_grades_all_three_on_same_verified_fixture_only():
    row, = freeze_now([match()])["records"]
    r = scorecard([row, row], [final()])
    assert r["scored"] == 1
    assert all(v["correct"] == 1 and v["log_loss"] > 0 for v in r["metrics"].values())
    assert not r["promotion_allowed"]
    assert scorecard([row], [final(away="Not South")])["scored"] == 0
    assert scorecard([row], [final(), final(ft90=[0, 1])])["counts"]["conflict"] == 1
    assert scorecard([{**row, "market_source": "changed"}], [final()])["counts"]["invalid_record"] == 1
    assert freeze_now([match(), match()])["counts"]["identity_unverified"] == 2


def test_cli_scores_and_snapshot_cannot_be_overwritten(tmp_path, capsys):
    p,q=tmp_path/"freeze.json",tmp_path/"results.json"
    _exclusive_json(p, freeze_now([match()]))
    q.write_text(json.dumps([final()]))
    with pytest.raises(FileExistsError):
        _exclusive_json(p, {"method": METHOD, "records": []})
    main(["olc","--kayit",str(p),"--sonuc",str(q)])
    assert json.loads(capsys.readouterr().out)["scored"] == 1
