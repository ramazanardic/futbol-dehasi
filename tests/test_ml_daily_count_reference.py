import unittest

from ml_count_forward_preflight import DAILY_COUNT_OPTIONS, daily_reference_surface


class DailyCountReferenceTests(unittest.TestCase):
    def test_selects_raw_cards_only_and_preserves_values(self):
        keys = DAILY_COUNT_OPTIONS["cards"]
        row = {key: (index + 1) / 20 for index, key in enumerate(keys)}
        row.update({"Kart Puanı 45.5 Üst": .9, "Kırmızı Kart Var": .2, "Beklenen kart": 4.5})
        identity = {"family": "cards", "fixture": "synthetic"}
        out = daily_reference_surface(row, expected_identity=identity)
        self.assertEqual(len(keys), 11)
        self.assertEqual(out["probabilities"], {key: row[key] for key in keys})
        self.assertEqual(out["identity"], identity)

    def test_refuses_missing_or_invalid_probabilities(self):
        row = dict.fromkeys(DAILY_COUNT_OPTIONS["corners"], .3)
        self.assertEqual(len(row), 14)
        identity = {"family": "corners"}
        row.pop("Korner 1")
        with self.assertRaisesRegex(ValueError, "missing"):
            daily_reference_surface(row, expected_identity=identity)
        row["Korner 1"] = float("nan")
        with self.assertRaisesRegex(ValueError, "probability"):
            daily_reference_surface(row, expected_identity=identity)


def test_shipped_lightgbm_emits_all_frozen_overlap_options_for_synthetic_fixture():
    from quantfoot.markets import korner_kart_piyasa as model

    row = model.live_row({"teams": {}, "leagues": {}}, "Synthetic Home", "Synthetic Away", "E0",
                         [2.1, 3.4, 3.5], [1.95, 1.95])
    output = model.load().line_probs(row).iloc[0].to_dict()
    for family, catalog in DAILY_COUNT_OPTIONS.items():
        surface = daily_reference_surface(output, expected_identity={"family": family})
        assert list(surface["probabilities"]) == list(catalog)
        assert all(surface["probabilities"][key] == output[key] for key in catalog)
