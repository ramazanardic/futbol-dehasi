import pytest

from quantfoot.evaluation.leg_grading import grade
from quantfoot.evaluation.settlement import settle_selection


@pytest.mark.parametrize("name, expected", [("İki Yarıda KG Var", True), ("KGKG", True),
    ("ÇŞ 1X & 2.5 Üst", True), ("Ev Gol Atar", True), ("Dep Gol Yemez", False),
    ("4-5 Gol", True), ("Skor 2-2", True), ("İlk Gol Yok", False), ("İlk Gol Ev", None)])
def test_completed_leg_canonical_markets_match_shared_grader(name, expected):
    result = {"state": "bitti", "status": "FT", "ht": [1, 1], "ft": [2, 2]}
    assert settle_selection(name, result["ht"], result["ft"]) is expected
    assert grade({"name": name}, result) is expected


def test_missing_halftime_does_not_block_full_time_stats_or_invent_a_half():
    r = {"state": "bitti", "status": "FT", "ft": [3, 0], "corners": [6, 4], "yellows": [3, 3], "reds": [0, 0]}
    assert grade({"name": "Korner 9.5 Üst"}, r) is True
    assert grade({"name": "Kart 4.5 Üst"}, r) is True
    assert grade({"name": "İY/MS 1/1"}, r) is None
    assert grade({"name": "Ev İki Yarıda Gol"}, r) is None
    assert grade({"name": "MS 1"}, r) is True
    assert grade({"name": "İlk Gol Ev"}, r) is True


def test_extra_time_without_regulation_score_is_not_settled_as_full_time():
    r = {"state": "bitti", "ft": [2, 1], "ht": [1, 1], "status": "AET"}
    assert grade({"name": "MS 1"}, r) is None
    assert grade({"name": "MS 0"}, {**r, "ft90": [1, 1]}) is True
    assert grade({"name": "Korner 8.5 Üst"}, {**r, "ft90": [1, 1], "corners": [7, 6]}) is None


def test_short_canonical_name_does_not_override_market_phase():
    r = {"state": "bitti", "status": "FT", "ht": [1, 0], "ft": [3, 1]}
    assert grade({"name": "2.5 Üst", "market": "1. Yarı 2.5 Gol Alt/Üst", "sel": "Üst"}, r) is False
    assert grade({"name": "2.5 Üst", "market": "Uzt. Dahil 2.5 Gol Alt/Üst", "sel": "Üst"}, r) is None


def test_provider_extra_time_finisher_does_not_promote_display_score(monkeypatch):
    from quantfoot.evaluation.leg_grading import fetch_result
    from quantfoot.data import fotmob

    kickoff = "2026-11-28T19:00:00Z"
    fixture = {"id": 51, "home": "A", "away": "B", "finished": True, "ongoing": False,
               "hg": 2, "ag": 1, "utc": kickoff, "home_id": 11, "away_id": 22}
    monkeypatch.setattr(fotmob, "parse_details", lambda _: {"score": [2, 1], "red": [None, 0]})
    class Fake:
        def details(self, *a, **kw):
            return {"general": {"matchId": 51, "matchTimeUTCDate": kickoff,
                                "homeTeam": {"id": 11, "name": "A"}, "awayTeam": {"id": 22, "name": "B"}},
                    "header": {"status": {"finished": True, "reason": {"short": "AET"}}},
                    "content": {"matchFacts": {"events": {"events": [
                        {"type": "Half", "halfStrShort": "HT", "homeScore": 1, "awayScore": 1},
                        {"type": "Half", "halfStrShort": "FT", "homeScore": 2, "awayScore": 1},
                    ]}}}}
    r = fetch_result({"code": 123, "home": "A", "away": "B", "kickoff_iso": kickoff}, Fake(), [fixture])
    assert r["status"] == "AET" and r.get("ft") is None and "reds" not in r
    assert grade({"name": "MS 1"}, r) is None


def test_half_comparison_tie_requires_a_real_halftime_score():
    assert settle_selection("En Çok Gol Eşit", None, (0, 0)) is None
