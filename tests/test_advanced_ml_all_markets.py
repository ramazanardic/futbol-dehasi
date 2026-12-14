import numpy as np

from advanced_ml_all_markets import catalog, view, event_classes, class_templates, group
from advanced_ml_count_markets import event, options


def test_all_goal_catalog_options_are_settleable():
    states = np.array([[0, 0, 0, 0], [1, 0, 1, 2], [2, 1, 2, 1], [7, 0, 0, 0]])
    g = view(states)
    items = catalog()
    assert len(items) >= 300
    assert len(items) == len(set(items))
    for family, name, k in items:
        y = event_classes(family, name, k, g)
        assert y.shape == (len(states),)
        assert ((y >= 0) & (y < k)).all()


def test_asian_quarter_and_draw_no_bet_settlement():
    g = view([[0, 0, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1]])
    np.testing.assert_array_equal(event_classes("Asya Handikabı", "Ev -0.25", 5, g), [1, 4, 0])
    np.testing.assert_array_equal(event_classes("Asya Handikabı", "Ev +0.25", 5, g), [3, 4, 0])
    np.testing.assert_array_equal(event_classes("Beraberlikte İade", "DNB Ev", 5, g), [2, 4, 0])


def test_templates_normalized_and_disjoint():
    states = np.array([[0, 0, 0, 0], [1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 1, 0]])
    s, classes, t = class_templates(states)
    np.testing.assert_allclose(t.sum(1), 1)
    assert np.all(t[np.not_equal(classes[:, None], group(s)[None, :])] == 0)


def test_count_events_and_internal_card_points():
    c = np.array([[8, 3], [4, 4], [2, 6]])
    k = np.array([[2, 1, 1, 0], [1, 1, 0, 0], [0, 2, 0, 1]])
    for kind, states in (("corners", c), ("cards", k)):
        for name in options(kind):
            assert event(name, states, kind).shape == (3,)
    np.testing.assert_array_equal(event("Korner 1", c, "corners"), [True, False, False])
    np.testing.assert_array_equal(event("Korner 0", c, "corners"), [False, True, False])
    np.testing.assert_array_equal(event("Korner 2", c, "corners"), [False, False, True])
    np.testing.assert_array_equal(event("Kart Puanı 45.5 Üst", k, "cards"), [True, False, False])
    np.testing.assert_array_equal(event("Ev Kırmızı Kart Var", k, "cards"), [True, False, False])
