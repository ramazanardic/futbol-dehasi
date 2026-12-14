from quantfoot.data.fixture_scope import excluded
from quantfoot.evaluation.ileri_kayit import Ledger
from quantfoot.markets import nesine_deger as nd


def test_fixture_scope_labels():
    for league in ("KADINLAR", "Kadın Süper Ligi", "Women's Super League", "NWSL", "Frauen-Bundesliga",
                   "Ligue Féminine", "Serie A Femminile", "Liga MX Femenil", "UEFA UWCL", "eng.w.1"):
        assert excluded({"lig": league}), league
    for suffix in ("(K)", "(W)", "Ladies", "W", "Women U19"):
        assert excluded({"away": "Chelsea " + suffix})
    assert excluded({"gender": "female"})
    assert excluded({"isWomen": True})
    for comp in ("espn/esp.copa_de_la_reina", "espn/fifa.shebelieves", "milli/2019 FIFA Women's World Cup",
                 "espn/conmebol.america.femenina", "espn/global.arnold.clark_cup", "espn/global.pinatar_cup"):
        assert excluded({"yarisma": comp}), comp
    for name in ("Wolverhampton", "Sheffield Wednesday", "Chelsea", "FC Frauenfeld"):
        assert not excluded({"league": "K League", "home": name})


def test_nesine_scope_before_market_selection():
    event = {"HN": "A", "AN": "B", "LC": 1, "C": 3,
             "MA": [{"MTID": nd.PRE_MS, "OCA": [{"N": n, "O": n+1} for n in (1, 2, 3)]}]}
    payload = {"sg": {"EA": [event, dict(event, LC=2, C=4), dict(event, HN="A (K)", C=5)],
                      "LA": [{"LID": 1, "N": "Bundesliga"}, {"LID": 2, "N": "Almanya Kadınlar Bundesliga"}]}}
    for closed in (False, True):
        rows = nd.parse_prebulten(payload, include_closed=closed)
        assert [str(r["code"]) for r in rows] == ["3"]


def test_canonical_scope_filters_dependencies_without_deleting_archive(tmp_path):
    ledger = Ledger(tmp_path)
    rows = [{"id": i, "kickoff_utc": "2026-12-13T11:00:00Z"} for i in ("w", "m")]
    ledger.append("tahminler", [dict(rows[0], home="A (K)"), dict(rows[1], home="A")])
    ledger.append("fiyatlar", rows)
    for group in ledger.read_canonical("tahminler", "fiyatlar"):
        assert [r["id"] for r in group] == ["m"]
    assert len(ledger.read("fiyatlar")) == 2
