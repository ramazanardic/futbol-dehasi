"""Offline replay integrity checks."""

import pandas as pd
import motor_kor_test as blind


def test_replay_input_keeps_confirmed_duplicates_once_and_rejects_ambiguous_pairs():
    model_rows = pd.DataFrame([
        ("2026-10-01", "E0", "Alpha", "Beta", 2, 1, 1, 1, 2.0),
        ("2026-10-01", "E0", "Alpha", "Beta", 2, 1, 1, 1, 2.0),
        ("2026-10-02", "E0", "Alpha", "Beta", 2, 1, 1, 1, 2.0),
        ("2026-10-02", "E0", "Alpha", "Beta", 1, 1, 1, 1, 2.0),
        ("2026-10-03", "E0", "Alpha", "Beta", 2, 1, 1, 1, 2.0),
        ("2026-10-03", "E0", "Alpha", "Beta", 2, 1, 1, 1, 2.3),
    ], columns=["MatchDate", "Division", "HomeTeam", "AwayTeam", "FTHome", "FTAway", "HTHome", "HTAway", "PSHome"])
    for rows in (model_rows, model_rows.iloc[::-1]):
        assert blind._replay_matches(rows).MatchDate.tolist() == ["2026-10-01"]
