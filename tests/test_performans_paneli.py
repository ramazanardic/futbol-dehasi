from quantfoot.evaluation import ileri_kayit as ik
from quantfoot.evaluation.performans_paneli import KEYS, comparison, movements


def test_training_uses_only_results_known_before_prediction():
    joined, pro = [], {}
    for mid, hour in [('a', '10'), ('b', '14')]:
        ko = f'2026-12-11T{hour}:30:00Z'
        t = {'id': mid, 'kayit_utc': ko.replace(':30', ':00'), 'kickoff_utc': ko,
             'kapanis': dict(zip(KEYS, [.6, .2, .2]))}
        pro[mid] = {**t, 'pro': dict(zip(KEYS, [.2, .4, .4]))}
        joined.append(ik.Joined(t, {'ft': [1, 0], 'kayit_utc': '2026-12-11T18:00:00Z'}, None))
    initial = comparison(joined, pro)['Öğrenen karışım']
    joined[0].sonuc['kayit_utc'] = '2026-12-11T13:00:00Z'
    assert comparison(joined[::-1], pro)['Öğrenen karışım']['logloss'] < initial['logloss']


def test_movements_ignore_postkickoff_and_sort_observations():
    t = {'id': 'a', 'home': 'A', 'away': 'B', 'kickoff_utc': '2026-12-11T19:00:00Z'}
    rows = [{**t, 'kayit_utc': f'2026-12-11T{h}:00:00Z', 'oranlar': {'MS X': o}}
            for h, o in [(18, 3), (19, 4), (12, 2)]]
    [change] = movements(rows, {'a': t})
    assert (change['ilk'], change['son'], change['yuzde']) == (2, 3, 50)


def test_movements_uses_board_observation_and_same_fixture():
    t = {'id': 'a', 'home': 'A', 'away': 'B', 'kickoff_utc': '2026-12-11T19:00:00Z'}
    first = {**t, 'kayit_utc': '2026-12-11T14:00:00Z', 'oranlar': {'MS X': 2.0}}
    last = {**t, 'kayit_utc': '2026-12-11T18:01:00Z', 'bulten_gozlem_utc': '2026-12-11T18:00:00Z',
            'bulten_kickoff_utc': t['kickoff_utc'], 'oranlar': {'MS X': 3.0}}
    bad = {**last, 'kayit_utc': '2026-12-11T18:50:00Z', 'bulten_gozlem_utc': '2026-12-11T18:49:00Z',
           'bulten_kickoff_utc': '2026-12-11T19:15:00Z', 'oranlar': {'MS X': 4.0}}
    [change] = movements([first, last, bad], {'a': t})
    assert change['son'] == 3.0 and change['son_utc'] == '2026-12-11T18:00:00+00:00'
