"""Strict input boundaries for parallel form, live, and archive paths."""
from quantfoot.data import arsiv, match_research, recent_form


def test_form_parser_ignores_malformed_rows_without_inventing_scores():
    base = {'ST': 'MS', 'HT': 'Atlas', 'AT': 'Boreal', 'D': '20261202'}
    rows = recent_form.parse_nesine_day({'d': [
        {**base, 'ES': [{'T': 3, 'H': 2}]},
        {**base, 'ES': [{'T': 3, 'H': '?', 'A': 1}]},
        {**base, 'ES': [{'T': 3, 'H': 2, 'A': 1}]},
    ]}, '2026-12-02')
    assert [(r['hg'], r['ag']) for r in rows] == [(2, 1)]


def test_form_and_archive_do_not_merge_distinct_team_prefixes():
    teams = ('United Atlantis', 'United Atlantic')
    rows = [recent_form._row('2026-12-02', t, 'Boreal', 1, 0, 'espn') for t in teams]
    assert len(recent_form.dedupe(rows)) == 2
    archive = [{'tarih': '2026-12-02', 'ev': t, 'dep': 'Boreal', 'hg': 1, 'ag': 0,
                'sezon': '2026', 'kaynak': 'espn'} for t in teams]
    assert len(arsiv.dedupe(archive, {})[0]) == 2


def test_research_filters_future_target_and_incomplete_before_squad_fetch(monkeypatch):
    def game(i, d, status=None):
        return {'id': i, 'gameDate': d, 'gameResult': 'W', 'score': '2-0', 'status': status}
    games = [
        game('future', '2026-12-03T20:00:00Z'),
        game('target', '2026-11-25T20:00:00Z'),
        game('unfinished', '2026-11-28T20:00:00Z', {'type': {'completed': False}}),
        game('past', '2026-11-29T20:00:00Z', {'type': {'completed': True}}),
    ]
    response = {'header': {'competitions': [{'date': '2026-12-02T20:00:00Z', 'competitors': [
        {'homeAway': 'home', 'team': {'id': '1'}}, {'homeAway': 'away', 'team': {'id': '2'}}]}]},
        'lastFiveGames': [{'team': {'id': '1', 'displayName': 'Atlas'}, 'events': games}]}
    calls = []
    def summary(i):
        calls.append(i)
        return response if i == 'target' else {}
    monkeypatch.setattr(match_research, '_summary', summary)
    out = match_research.research('target')['teams']['home']
    assert (out['form'], out['rest_days']) == ('W', 3.0)
    assert calls == ['target', 'past']


def test_research_rejects_explicitly_postponed_game_even_with_placeholder_result():
    from datetime import datetime
    row = {'id': 'postponed', 'gameDate': '2026-12-01T20:00:00Z',
           'status': {'type': {'name': 'STATUS_POSTPONED'}}, 'score': '0-0', 'gameResult': 'D'}
    kickoff = datetime.fromisoformat('2026-12-02T20:00:00+00:00')
    assert match_research._eligible_history([row], 'target', kickoff) == []
