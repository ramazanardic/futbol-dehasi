"""Fixture pairing is independent of bulletin order and fails closed on ambiguity."""
from datetime import datetime, timedelta, timezone
from pathlib import Path
import sys
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import nesine_global as ng


KO = datetime(2026, 12, 2, 20, tzinfo=timezone.utc)


def event(code, minutes=0, *, home="Example City", away="Test Town"):
    return SimpleNamespace(code=code, kickoff=KO + timedelta(minutes=minutes), home=home, away=away)


def reference(minutes=0, **kwargs):
    return {"kickoff": KO + timedelta(minutes=minutes), "home": "Example City",
            "away": "Test Town", "source": "Pinnacle", "x12": [2.0, 3.0, 4.0], **kwargs}


def test_nearest_identical_team_fixture_wins_in_both_directions():
    exact, wrong = event(1), event(2, -110)
    quoted, earlier = reference(), reference(-110)
    for events in ([wrong, exact], [exact, wrong]):
        assert ng._owners(events, [quoted])[id(quoted)] == exact.code
    for quotes in ([earlier, quoted], [quoted, earlier]):
        assert ng._match(exact, quotes)[0] is quoted


def test_equidistant_fixtures_are_not_guessed():
    quoted = reference()
    earlier, later = event(1, -5), event(2, 5)
    assert id(quoted) not in ng._owners([earlier, later], [quoted])
    assert id(quoted) not in ng._owners([later, earlier], [quoted])
    assert ng._match(event(3), [reference(-5), reference(5)])[0] is None


def test_distinct_same_book_rows_at_same_kickoff_are_ambiguous():
    first, second = reference(provider_id=1), reference(provider_id=2)
    assert ng._match(event(1), [first, second])[0] is None


def test_exact_same_fixture_from_different_books_still_provides_primary():
    first = reference()
    second = {**first, "source": "Smarkets (borsa)"}
    primary = ng._match(event(1), [first, second])[0]
    assert primary is not None and primary is ng._match(event(1), [second, first])[0]


def test_identical_names_and_time_use_exact_competition_when_known():
    exact, unknown = event(1), event(2)
    exact.league_code, unknown.league_code = "league-1", "league-2"
    leagues = {"league-1": "Premier League", "league-2": "Friendly"}
    quoted = reference(league="Premier League")
    assert ng._owners([unknown, exact], [quoted], leagues=leagues)[id(quoted)] == exact.code
    other = reference(league="Friendly")
    assert ng._match(exact, [other, quoted], league="Premier League")[0] is quoted
