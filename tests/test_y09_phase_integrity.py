from quantfoot.data import arsiv, recent_form


def _event(name, score=('2', '1'), **fields):
    status = {'name': name, 'completed': True, 'state': 'post', **fields}
    return {'id': name, 'date': '2024-07-06T20:00:00Z', 'season': {'slug': 'uefa.euro'},
            'competitions': [{'status': {'type': status}, 'competitors': [
                {'homeAway': side, 'team': {'displayName': team}, 'score': goals}
                for side, team, goals in zip(('home', 'away'), ('Alpha', 'Beta'), score)
            ]}]}


def test_espn_form_accepts_only_explicit_regulation_final_and_integer_score():
    events = [_event('STATUS_FULL_TIME'), _event('STATUS_FINAL_AET'), _event('STATUS_FINAL_PEN'),
              _event('STATUS_ABANDONED'), _event('STATUS_FORFEIT'), _event(None),
              _event('STATUS_FULL_TIME', state='in'), _event('STATUS_FULL_TIME', score=(True, 1)),
              _event('STATUS_FULL_TIME', abbreviation='AET')]
    rows = recent_form.parse_espn_day({'events': events})
    assert [(r['hg'], r['ag']) for r in rows] == [(2, 1)]


def test_official_extra_time_and_penalty_labels_in_compact_archive():
    base = {'d': '2024-07-06', 'l': 1, 's': '2024-x', 'h': 'Alpha', 'a': 'Beta', 'hg': 2, 'ag': 1}
    rows = arsiv.espn_rows([{**base, 'st': s} for s in
                           ('STATUS_FINAL_AET', 'STATUS_FINAL_PEN', 'FT-PENS', 'STATUS_ABANDONED')])
    assert [(r['durum'], r['hg'], r['ag']) for r in rows] == [
        ('AET', None, None), ('PEN', None, None), ('PEN', None, None)]


def test_openfootball_suffix_phase_cannot_be_part_of_team_or_regulation():
    text = 'Portugal  2-2 England (aet, 6-5 pen)'
    row, = arsiv.parse_football_txt(text, '2004', 'uefa-euro')
    assert (row['dep'], row['durum'], row['hg'], row['ag']) == ('England', 'PEN', None, None)


def test_research_keeps_extra_time_for_rest_but_not_regulation_form():
    from quantfoot.data import match_research
    game = {'gameDate': '2024-07-06T20:00:00Z', 'gameResult': 'W', 'score': '2-1'}
    et = dict(game, status={'type': {'name': 'STATUS_FINAL_AET', 'completed': True}})
    compact_tie_win = dict(game, score='2-2')
    assert not match_research._regulation_history(et)
    assert not match_research._regulation_history(compact_tie_win)
    assert match_research._regulation_history(game)


def test_daily_archive_collector_uses_explicit_phase_without_shortdetail():
    import importlib.util
    from pathlib import Path
    file = Path(__file__).resolve().parents[1] / 'scripts' / 'arsiv_espn_tara.py'
    spec = importlib.util.spec_from_file_location('espn_collector_test', file)
    collector = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(collector)
    events = [_event('STATUS_FINAL_AET'), _event('STATUS_FINAL_PEN'),
              _event('STATUS_ABANDONED'), _event(None), _event('STATUS_FULL_TIME')]
    for e in events:
        e['uid'] = 's:600~l:123~e:55'
    assert [r['st'] for r in collector.compact({'events': events})] == ['AET', 'PEN', 'FT']
