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

def test_single_fixture_features_match_batch_and_ignore_same_or_future_days():
    import pandas as pd
    from advanced_ml_shadow import KEY, FEATURES, clean, features
    from advanced_ml_count_markets import CORNER, prepare
    from ml_count_history_ablation import count_history
    from ml_count_ensemble_shadow import single_fixture_features

    rows = [dict(Division="E0", MatchDate=f"2026-12-{d:02d}", HomeTeam="Alpha", AwayTeam="Beta",
                 FTHome=2, FTAway=1, HTHome=1, HTAway=1, HomeCorners=5, AwayCorners=3)
            for d in range(1, 8)]
    raw = pd.DataFrame(rows)
    prior = raw.iloc[:5]
    baseline = single_fixture_features(prior, "corners", "E0", "2026-12-06T20:00:00Z", "Alpha", "Beta")
    batch = clean(raw)
    goals = features(batch)
    counts, names = count_history(prepare(raw, batch, CORNER), CORNER)
    expected = goals.merge(counts, on=KEY).loc[lambda x: x.MatchDate == pd.Timestamp("2026-12-06")]
    pd.testing.assert_frame_equal(baseline, expected[FEATURES + names].reset_index(drop=True))
    noisy = raw.copy()
    noisy.loc[5:, ["FTHome", "HomeCorners"]] = 999
    noisy = pd.concat([noisy, noisy.loc[[5]].assign(AwayTeam="Another Club")], ignore_index=True)
    same = single_fixture_features(noisy, "corners", "E0", "2026-12-06T00:01:00Z", "Alpha", "Beta")
    pd.testing.assert_frame_equal(baseline, same)
    assert "FTHome" not in baseline.columns and "result" not in baseline.columns
    with pytest.raises(ValueError, match="Invalid research fixture"):
        single_fixture_features(raw, "corners", "E0", "2026-12-06", "Alpha Women", "Beta")
