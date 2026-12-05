from datetime import date, timedelta

import pandas as pd
import pytest

from quantfoot.evaluation.matchday_triplet import HISTORY_COLUMNS, History
from quantfoot.evaluation.v35_ablation import ArchiveAblation, paired_report


def archive(extra=()):
    teams = "Alder Briar Cedar Dogwood".split()
    rng = [(h, a) for h in teams for a in teams if h != a]
    rows = []
    for i in range(125):
        h, a = rng[i % len(rng)]
        day = (date(2025, 7, 1) + timedelta(days=i)).isoformat()
        hg, ag = (i % 5) // 2, (i % 7) // 2
        rows.append([day, "2025/26", "test/league", h, a, hg, ag, 0, 0, "FT", "", "test"])
    return History(pd.DataFrame(rows + list(extra), columns=HISTORY_COLUMNS))


def test_archive_is_strictly_past_and_binds_league():
    decision = "2025-11-28T09:00:00+03:00"
    kickoff = "2025-11-28T20:00:00+03:00"
    kw = dict(decision=decision, kickoff=kickoff, bulletin_league="test/league")
    plain = ArchiveAblation(archive()).predict("Alder", "Briar", **kw)
    contaminated = ArchiveAblation(archive([
        ["2025-11-28", "2025/26", "test/league", "Alder", "Briar", 10, 0, 0, 0, "FT", "", "test"],
        ["2025-11-29", "2025/26", "test/league", "Alder", "Briar", 10, 0, 0, 0, "FT", "", "test"],
    ])).predict("Alder", "Briar", **kw)
    assert plain == contaminated
    assert plain["train_before"] == "2025-11-28"
    assert plain["league_games"] == 125
    assert set(plain["stages"]) == {"archive_poisson", "dixon_coles", "elo", "form"}
    for markets in plain["markets"].values():
        for p in markets.values():
            assert sum(p) == pytest.approx(1)
    assert ArchiveAblation(archive()).predict("Alder", "Briar", **{**kw, "bulletin_league": "unknown"}) is None
    assert ArchiveAblation(archive()).predict("Alder", "Briar", **{**kw, "decision": kickoff}) is None


def test_deltas_use_identical_matches_and_quarantine_conflicts():
    good = {"window":"T60","market":"1x2","outcome":0,"fixture_id":"1",
            "p":{"dixon_coles":[.5,.25,.25],"form":[.6,.2,.2]}}
    missing = {**good,"fixture_id":"2","p":{"form":[.9,.05,.05]}}
    conflict = {**good,"fixture_id":"3"}
    out = paired_report([good, good, missing, conflict, {**conflict,"outcome":1}, conflict,
                         {**good,"window":"T24"}])
    assert out["promotion_allowed"] is False
    t60 = out["groups"]["T60"]["1x2"]
    assert t60["eligible"] == 2
    assert t60["conflicting"] == 1
    assert t60["missing"]["xg"] == 2
    pair = t60["pairs"]["dixon_coles->form"]
    assert pair["n"] == 1
    assert pair["candidate_minus_baseline"]["log_loss"] < 0
    assert sum(x["n"] for x in pair["candidate"]["calibration"]) == 1
    assert out["groups"]["T24"]["1x2"]["eligible"] == 1


def test_bad_vectors_and_outcome_do_not_get_scores():
    row = {"window":"T24","market":"ft_btts","outcome":True,"fixture_id":"1",
           "p":{"sharp_market":[.5,.5],"combined":[.7,.6]}}
    report = paired_report([row, {**row,"outcome":0}])
    assert report["rejected"]["invalid"] == 1
    pair = report["groups"]["T24"]["ft_btts"]["pairs"]["sharp_market->combined"]
    assert pair["n"] == 0
    assert pair["candidate_minus_baseline"]["brier"] is None




def test_retrospective_is_separated_from_real_pregame_windows():
    from quantfoot.evaluation.v35_ablation import archive_walk_forward
    tested = archive_walk_forward(archive(), competition="test/league", start="2025-10-20", end="2025-10-22")
    assert tested["targets"] == 3
    markets = tested["groups"]["archive_date_only"]
    assert markets["1x2"]["pairs"]["elo->dixon_coles"]["n"] == 3
    assert markets["ft_btts"]["pairs"]["dixon_coles->form"]["n"] == 3
    assert markets["1x2"]["missing"]["sharp_market"] == 3
    assert tested["promotion_allowed"] is False




def test_xg_pairs_use_same_training_rows_and_reject_future_receipt():
    h = archive()
    def metadata(i, row, hour=9):
        seen = f"2025-11-28T{hour:02}:00:00+03:00"
        return {"competition": row.yarisma, "date": row.tarih, "home": row.ev, "away": row.dep,
                "source": "fixture-provider", "source_match_id": str(i),
                "available_at": seen, "observed_at": seen, "home_npxg": row.hg + .3,
                "away_npxg": row.ag + .6}
    records = [metadata(i,r) for i,r in enumerate(h.rows.itertuples())]
    kw = dict(decision="2025-11-28T09:00:00+03:00", kickoff="2025-11-28T20:00:00+03:00",
              bulletin_league="test/league")
    solo = ArchiveAblation(h, xg_rows=records).predict("Alder", "Briar", **kw)
    future = metadata(999, next(h.rows.itertuples()), 10)
    future["home_npxg"] += 1
    with_future = ArchiveAblation(h, xg_rows=[*records, future]).predict("Alder", "Briar", **kw)
    assert solo == with_future
    assert solo["xg_training"]["league_games"] == 125
    assert solo["stages"]["xg"] != solo["stages"]["dc_xg_control"]
    blocked = ArchiveAblation(h, xg_rows=[metadata(i,r,10) for i,r in enumerate(h.rows.itertuples())])
    assert "xg" not in blocked.predict("Alder", "Briar", **kw)["stages"]
