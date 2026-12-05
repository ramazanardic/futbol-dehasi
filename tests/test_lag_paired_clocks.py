"""A lag claim needs a new comparable Nesine price observation."""
import datetime as dt

import nesine_global as ng


def test_lag_requires_fresh_nesine_observation_after_sharp_move():
    now = dt.datetime.now(dt.timezone.utc)
    old = (now - dt.timedelta(minutes=45)).isoformat()
    new = (now - dt.timedelta(minutes=2)).isoformat()
    kickoff = (now + dt.timedelta(hours=1)).isoformat()
    previous = {"ts": old, "nesine_clock": "bulletin_receipt", "m": {"7": {"kickoff_iso": kickoff, "s": {
        "1|MS 1|0": [1.9, .52, "Pinnacle", old],
    }}}}
    match = {"code": 7, "status": "fiyatlandı", "kickoff_iso": kickoff, "nesine_captured_utc": old,
             "selections": [{"direct": True, "key": "1|MS 1|0", "odds": 1.9, "fair_prob": .63,
                             "reference_members": [{"source": "Pinnacle", "at": new}]}]}
    assert ng.lagging_selections([previous], [match]) == []
    match["nesine_captured_utc"] = (now - dt.timedelta(minutes=1)).isoformat()
    assert len(ng.lagging_selections([previous], [match])) == 1
