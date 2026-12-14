import json
from pathlib import Path
import unittest

from ml_count_forward_preflight import blend, candidate_weights

POLICY = Path(__file__).resolve().parents[1] / "reports/research/ml_count_forward_candidate_2026_12_14.json"


class CountPreflightTests(unittest.TestCase):
    def test_frozen_policy_blends_joint_count_states(self):
        policy = json.loads(POLICY.read_text(encoding="utf-8"))
        weights = candidate_weights(policy, "corners")
        rows = {"current_ratings": {(1, 2): 1.0}, "logistic_counts": {(2, 1): 1.0},
                "catboost_counts": {(1, 2): .5, (3, 4): .5}}
        result = blend(rows, weights)
        self.assertAlmostEqual(sum(result.values()), 1)
        self.assertAlmostEqual(result[(1, 2)], weights["current_ratings"] + .5 * weights["catboost_counts"])
        self.assertAlmostEqual(result[(2, 1)], weights["logistic_counts"])
        self.assertAlmostEqual(result[(3, 4)], .5 * weights["catboost_counts"])

    def test_components_cannot_hide_missing_mass_or_wrong_keys(self):
        weights = dict(a=.5, b=.5)
        for rows in ({"a": {(0, 0): 1}}, {"a": {(0, 0): 1}, "b": {(0, 0): .99}},
                     {"a": {(0, 0): 1}, "b": {(-1, 0): 1}}, {"a": {(0, 0): 1}, "b": {(0, 0): float("nan")}}):
            with self.assertRaises(ValueError):
                blend(rows, weights)

    def test_changed_policy_flags_or_model_order_fail(self):
        policy = json.loads(POLICY.read_text(encoding="utf-8"))
        for change in ({"production_enabled": True}, {"models": list(reversed(policy["models"]))},
                       {"weights": {**policy["weights"], "cards": [.5, .2, .2]}}):
            with self.assertRaises(ValueError):
                candidate_weights({**policy, **change}, "cards")
