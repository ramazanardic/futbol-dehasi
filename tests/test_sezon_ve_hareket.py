from datetime import date

import pandas as pd

from nesine_hareket_ozeti import summarize
from sezon_oran_karnesi import frozen_blend
from quantfoot.evaluation.hata_analizi import motor_hatalari


def test_split_keeps_weights_when_only_test_result_changes():
    rows = []
    for day in (1, 2):
        for side in range(3):
            rows.append(dict(day=date(2026, 11, day), league="L", home="H", away="A", side=side,
                             win=int(side == 0), market=(.4, .3, .3)[side], form=(.5, .3, .2)[side],
                             pi=(.2, .3, .5)[side]))
    frame = pd.DataFrame(rows)
    split = date(2026, 11, 2)
    first = frozen_blend(frame, split)
    frame.loc[frame.day >= split, "win"] = [0, 0, 1]
    second = frozen_blend(frame, split)
    assert first[2] == second[2] and first[-2] != second[-2]


def test_price_round_trip_is_counted_and_kickoff_quote_is_excluded():
    rows = [dict(t=f"2026-12-13T{hour}:00:00Z", ko="2026-12-13T18:00:00Z", kod=1, x12=[x, 3, 4])
            for hour, x in [(14, 2), (15, 3), (16, 3), (17, 2), (18, 6)]]
    n, moves = summarize(rows[::-1], date(2026, 12, 13))
    assert n == 1 and len(moves) == 1 and moves[0][3:8] == (2, 2, 3, 2, 1)


def test_pro_and_half_errors_require_matching_fixture_and_half_score():
    t = dict(id="m", kickoff_utc="2026-12-13T18:00Z", kayit_utc="2026-12-13T12:00Z",
             kapanis={"MS 1": .5, "MS X": .3, "MS 2": .2}, yari={"İY 1": .3, "İY X": .4, "İY 2": .3})
    s = dict(id="m", kickoff_utc=t["kickoff_utc"], ft=[1, 1], ht=None)
    result = motor_hatalari([t], [s], [{**t, "kickoff_utc": "2026-12-13T20:00Z", "pro": t["kapanis"]}])
    assert list(result) == ["Kapanış · MS"]
    assert result["Kapanış · MS"]["kacan_x"] == 1
