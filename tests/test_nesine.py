"""Nesine bulletin parsing and market translation (no network)."""

import datetime as dt

import numpy as np
import pytest

from quantfoot.data.nesine import load_market_definitions, market_overrounds, parse_bulletin, translate
from quantfoot.markets.goal_markets import goal_probability

DEFS = load_market_definitions()


@pytest.mark.parametrize(
    "mtid,outcome,sov,expected",
    [
        (1, 2, 0.0, ("MS 0", False)),
        (3, 3, 0.0, ("ÇŞ X2", False)),
        (5, 4, 0.0, ("İY/MS 0/1", False)),
        (12, 2, 2.5, ("2.5 Üst", False)),
        (14, 1, 1.5, ("İY 1.5 Alt", False)),
        (212, 2, 0.5, ("Ev 0.5 Üst", False)),
        (38, 1, 0.0, ("KG Var", False)),
        (43, 4, 0.0, ("6+ Gol", False)),
        (268, 1, -1.0, ("Hnd(-1) 1", False)),
        (414, 2, 0.0, ("MS 1 & KG Yok", False)),
        (343, 6, 0.0, ("MS 2 & 2.5 Üst", False)),
        (295, 2, 0.0, ("Ev İki Yarıda Gol", True)),
        (291, 2, 0.0, ("İlk Gol Yok", False)),
    ],
)
def test_translate_known_markets(mtid, outcome, sov, expected):
    assert translate(mtid, outcome, sov, DEFS) == expected


def test_every_translation_is_priceable():
    joint = np.ones((3, 3, 3, 3)) / 81
    for mtid, d in DEFS.items():
        for oc in d["outcomes"]:
            for sov in (0.0, 0.5, 1.5, 2.5, -1.0):
                tr = translate(mtid, oc, sov, DEFS)
                # corners are priced only from direct exchange quotes, never from the goal grid
                if tr and not tr[0].startswith("İlk Gol") and "Korner" not in tr[0]:
                    goal_probability(tr[0], joint)  # must not raise


def test_parse_minimal_payload():
    ts = int(dt.datetime(2026, 11, 19, 20, 0, tzinfo=dt.timezone.utc).timestamp() * 1000)
    payload = {"sg": {"EA": [{
        "C": 123, "HN": "Ev Takım", "AN": "Dep Takım", "TYPE": 1, "ESD": ts, "LC": 5,
        "MA": [{"MTID": 1, "MS": 1, "MBS": 1, "SOV": 0.0, "OCA": [{"N": 1, "O": 2.0}, {"N": 2, "O": 3.2}, {"N": 3, "O": 3.6}]},
               {"MTID": 12, "MS": 1, "MBS": 1, "SOV": 2.5, "OCA": [{"N": 1, "O": 1.8}, {"N": 2, "O": 1.9}]}],
    }], "LA": [{"LID": 5, "N": "Test Ligi"}]}}
    ev = parse_bulletin(payload)[0]
    assert ev.odds_of("MS 1") == 2.0 and ev.odds_of("2.5 Üst") == 1.9
    m = market_overrounds(payload)
    assert m["Maç Sonucu"]["margin"] == pytest.approx(1 / 2.0 + 1 / 3.2 + 1 / 3.6 - 1)

def _bulletin_odds_fixture(bad, *, status=1, duplicate=False):
    def event(code, prices, market_status=1):
        outcomes = [{"N": n, "O": odd} for n, odd in zip((1, 2, 2 if duplicate and code == 10 else 3), prices)]
        return {"TYPE": 1, "C": code, "ESD": 1796394000000, "HN": "Home", "AN": "Away",
                "MA": [{"MTID": 1, "MS": market_status, "OCA": outcomes}]}
    return {"sg": {"EA": [event(10, [bad, 3.5, 4.5], status), event(11, [2.0, 3.2, 3.6])]}}


@pytest.mark.parametrize("bad", [None, "", "askıda", "NaN", "Infinity", float("nan"), float("inf"), True, 1.0])
def test_invalid_odds_do_not_interrupt_other_bulletin_selections_or_events(bad):
    payload = _bulletin_odds_fixture(bad)
    events = parse_bulletin(payload, DEFS)
    assert [event.code for event in events] == [10, 11]
    assert [s.odds for s in events[0].selections] == [3.5, 4.5]
    assert [s.odds for s in events[1].selections] == [2.0, 3.2, 3.6]
    data = market_overrounds(payload, defs=DEFS)["Maç Sonucu"]
    assert data == {"n": 1, "margin": pytest.approx(1/2 + 1/3.2 + 1/3.6 - 1)}


def test_closed_or_duplicate_outcomes_are_not_counted_in_market_margin():
    assert market_overrounds(_bulletin_odds_fixture(1.5, status=0), defs=DEFS)["Maç Sonucu"]["n"] == 1
    assert market_overrounds(_bulletin_odds_fixture(1.5, duplicate=True), defs=DEFS)["Maç Sonucu"]["n"] == 1


@pytest.mark.parametrize("status", [None, "", "1", 1., True, 2, 0, -1, "missing"])
def test_bulletin_does_not_assume_an_unknown_market_is_open(status):
    payload = _bulletin_odds_fixture(1.65, status=status)
    market = payload["sg"]["EA"][0]["MA"][0]
    if status == "missing":
        market.pop("MS")
    first, second = parse_bulletin(payload, DEFS)
    assert not first.selections and len(second.selections) == 3
    assert market_overrounds(payload, defs=DEFS)["Maç Sonucu"]["n"] == 1
