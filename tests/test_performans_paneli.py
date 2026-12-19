from quantfoot.evaluation import ileri_kayit as ik
from quantfoot.evaluation.performans_paneli import KEYS, comparison, movements, recent_movements


def test_training_uses_only_results_known_before_prediction():
    joined, pro = [], {}
    for mid, hour in [('a', 10), ('b', 14)]:
        ko = f'2026-12-11T{hour + 2:02}:30:00Z'
        t = {'id': mid, 'kayit_utc': f'2026-12-11T{hour:02}:00:00Z', 'kickoff_utc': ko,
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


def _paired_forecasts():
    t = {'id': 'fixture', 'kickoff_utc': '2026-12-11T19:00:00Z', 'kayit_utc': '2026-12-11T17:00:00Z',
         'fetched_utc': '2026-12-11T16:58:00Z', 'kapanis': dict(zip(KEYS, [.6, .2, .2]))}
    p = {**t, 'kayit_utc': '2026-12-11T17:04:00Z', 'pro': dict(zip(KEYS, [.2, .4, .4]))}
    j = ik.Joined(t, {'ft': [1, 0], 'kayit_utc': '2026-12-11T22:00:00Z'}, None)
    return j, p


def test_paired_motor_comparison_does_not_accept_different_decision_windows():
    j, p = _paired_forecasts()
    assert comparison([j], {'fixture': p})['Pro']['n'] == 1
    delayed = {**p, 'kayit_utc': '2026-12-11T17:55:00Z'}
    assert all(v['n'] == 0 for v in comparison([j], {'fixture': delayed}).values())


def test_paired_motor_comparison_respects_fixed_lead_and_input_times():
    j, p = _paired_forecasts()
    later = ik.Joined({**j.tahmin, 'kayit_utc': '2026-12-11T18:36:00Z'}, j.sonuc, None)
    p2 = {**p, 'kayit_utc': '2026-12-11T18:37:00Z'}
    assert not comparison([later], {'fixture': p2})['Kapanış']['n']
    future = ik.Joined({**j.tahmin, 'ou25_fetched_utc': '2026-12-11T17:01:00Z'}, j.sonuc, None)
    assert not comparison([future], {'fixture': p})['Kapanış']['n']


def test_goal_market_pairing_uses_only_same_market_and_valid_window():
    from quantfoot.evaluation.performans_paneli import goal_comparison

    j, p = _paired_forecasts()
    j.tahmin['kapanis'].update({'2.5 Üst': .4, 'KG Var': .7, 'Ev 1.5 Üst': .55})
    p['pro_gol'] = {'2.5 Üst': .65, 'KG Var': .4, 'Dep 1.5 Üst': .3}
    j.sonuc['ft'] = [2, 1]
    result = goal_comparison([j], {'fixture': p})
    assert result['2.5 Üst']['Pro']['n'] == result['2.5 Üst']['Kapanış']['n'] == 1
    assert result['2.5 Üst']['Pro']['isabet'] == 1 and result['2.5 Üst']['Kapanış']['isabet'] == 0
    assert result['KG Var']['Pro']['isabet'] == 0 and result['KG Var']['Kapanış']['isabet'] == 1
    assert result['Ev 1.5 Üst']['Pro']['n'] == result['Dep 1.5 Üst']['Kapanış']['n'] == 0
    later = {**p, 'kayit_utc': '2026-12-11T17:15:00Z'}
    assert goal_comparison([j], {'fixture': later})['KG Var']['Pro']['n'] == 0


def test_pair_uses_separately_frozen_closing_when_first_snapshot_is_much_older():
    j, p = _paired_forecasts()
    p["kayit_utc"] = "2026-12-11T17:35:00Z"
    p["kap_eszamanli"] = {"id": "fixture", "kickoff_utc": j.tahmin["kickoff_utc"],
                          "x12_kickoff_utc": j.tahmin["kickoff_utc"],
                          "kayit_utc": p["kayit_utc"], "fetched_utc": "2026-12-11T17:32:00Z",
                          "kapanis": dict(zip(KEYS, [.2, .3, .5]))}
    scores = comparison([j], {'fixture': p})
    assert scores['Kapanış']['n'] == 1 and scores['Kapanış']['isabet'] == 0
    p["kap_eszamanli"]["fetched_utc"] = "2026-12-11T17:36:00Z"
    assert comparison([j], {'fixture': p})['Kapanış']['n'] == 0


def test_kucuk_orneklemde_ustunluk_etiketi_konmaz():
    j, p = _paired_forecasts()
    gap = comparison([j], {'fixture': p})['Pro']['kapanisa_gore']
    assert gap['n'] == 1 and 'karar' not in gap
    from quantfoot.evaluation.performans_paneli import MIN_CLAIM_N, paired_gap

    few = paired_gap([-0.2] * 50 + [-0.1] * 50, list(range(100)))
    assert few['karar'].startswith('örneklem küçük') and few['ust'] < 0
    days = [i // 5 for i in range(MIN_CLAIM_N)]
    better = paired_gap([-0.05 + 0.01 * (i % 3) for i in range(MIN_CLAIM_N)], days)
    assert better['karar'].startswith('Pro daha iyi') and better['alt'] < better['fark'] < better['ust'] < 0
    mixed = paired_gap([(-1) ** i * 0.3 for i in range(MIN_CLAIM_N)], days)
    assert mixed['karar'].startswith('fark belirsiz') and mixed['alt'] < 0 < mixed['ust']


def test_recent_movements_keeps_latest_days_and_largest_changes():
    rows = [{"gun": g, "yuzde": y} for g, y in
            [("2026-12-01", 9), ("2026-12-03", 8), ("2026-12-02", 7), ("2026-12-03", 6), ("2026-12-04", 5)]]
    assert recent_movements(rows, days=2, per_day=1) == [rows[1], rows[4]]
    assert recent_movements([]) == []
