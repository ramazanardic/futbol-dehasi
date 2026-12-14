import json
from pathlib import Path

import numpy as np
import pytest

from advanced_ml_count_markets import group, options
from ml_count_ensemble_shadow import fit_count_projection, frozen_single_count_probabilities

POLICY = Path(__file__).resolve().parents[1] / "reports/research/ml_count_forward_candidate_2026_12_14.json"


def test_frozen_single_row_keeps_card_red_information():
    policy = json.loads(POLICY.read_text())
    raw_cards = np.array([[2, 2, 0, 0], [1, 2, 1, 0]])
    projection = fit_count_projection(raw_cards, "cards")
    classes, _ = projection
    catalog = options("cards")
    # Two matches have the same home/away totals, but only one has a red.
    assert group(raw_cards, "cards")[0] == group(raw_cards, "cards")[1]
    ratings = dict.fromkeys(catalog, .2)
    grouped = {name: (classes, [1.0]) for name in ("logistic_counts", "catboost_counts")}
    result = frozen_single_count_probabilities(policy, "cards", projection, grouped, ratings)
    weights = policy["weights"]["cards"]
    expected = .2 * weights[0] + .5 * sum(weights[1:])
    assert len(result) == 51
    assert result["Kırmızı Kart Var"] == pytest.approx(expected)
    assert result["Kart Puanı 45.5 Üst"] == pytest.approx(expected)


def test_single_row_rejects_incorrect_classes_or_mass_and_card_shape():
    policy = json.loads(POLICY.read_text())
    states = np.array([[2, 2], [8, 5]])
    project = fit_count_projection(states, "corners")
    classes, _ = project
    ratings = dict.fromkeys(options("corners"), .4)
    member = {"logistic_counts": (classes[::-1], [.2, .8]), "catboost_counts": (classes, [.4, .6])}
    with pytest.raises(ValueError, match="Class order"):
        frozen_single_count_probabilities(policy, "corners", project, member, ratings)
    member["logistic_counts"] = (classes, [.2, .7])
    with pytest.raises(ValueError, match="mass"):
        frozen_single_count_probabilities(policy, "corners", project, member, ratings)
    with pytest.raises(ValueError, match="state dimensions"):
        fit_count_projection(states, "cards")
