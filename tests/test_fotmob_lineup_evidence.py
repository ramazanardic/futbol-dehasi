import pytest

from quantfoot.data import arastirma_notu as notes, fotmob


@pytest.mark.parametrize(("lineup_type", "problem", "expected"), [
    ("official", None, "aciklandi"),
    ("confirmed", None, "aciklandi"),
    ("standard", None, "tahmini"),
    ("official", "short", "tahmini"),
    ("official", "duplicate", "tahmini"),
    ("official", "same_player_both_teams", "tahmini"),
    ("official", "missing_id", "tahmini"),
])
def test_offline_lineup_parser_does_not_feed_active_notes(lineup_type, problem, expected):
    home = [{"name": f"Home {i}", "id": i + 1} for i in range(11)]
    away = [{"name": f"Away {i}", "playerId": i + 20} for i in range(11)]
    if problem == "short":
        away.pop()
    if problem == "duplicate":
        away[-1]["playerId"] = away[-2]["playerId"]
    if problem == "same_player_both_teams":
        away[-1]["playerId"] = home[0]["id"]
    if problem == "missing_id":
        away[-1].pop("playerId")
    parsed = fotmob.parse_details({"content": {"lineup": {"lineupType": lineup_type,
        "homeTeam": {"starters": home}, "awayTeam": {"starters": away}}}})
    assert fotmob.confirmed_starting_xis(parsed) == (expected == "aciklandi")
    got = notes.from_match({"code": 1, "home": "A", "away": "B", "research": {"fotmob": parsed}}, "2026-12-04")
    assert {t["muhtemel_11"]["durum"] for t in got["takimlar"].values()} == {None}
