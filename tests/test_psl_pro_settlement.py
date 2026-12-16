import hashlib
import json
from pathlib import Path

import pytest

from quantfoot.evaluation import psl_pro_settlement as settle

REPORT = Path(__file__).resolve().parents[1] / "reports/research/psl-pro-paired-2026-12-16.json"
SHA256 = "6beedc30e782222e52dadf0b57b7bf9770ccaef0c76de291126f0fcb0638ff96"
AS_OF = "2026-12-16T18:05:00Z"


def inputs():
    # Synthetic final, not a source-backed result.
    shared = dict(home="Polokwane City", away="Golden Arrows FC", kickoff_utc="2026-12-16T16:00:00Z",
                  observed_utc="2026-12-16T18:00:00Z", status="FT", ft=[1, 1])
    return {"psl": dict(shared, event_id="123", source="https://psl.co.za/matchcentre/detail/123"),
            "espn": dict(shared, event_id="456", source="https://www.espn.com/soccer/match/_/gameId/456")}


def run(rows):
    return settle.score(REPORT.read_bytes(), SHA256, rows, as_of=AS_OF)


def test_paired_single_fixture_is_never_a_promotion():
    out = run(inputs())
    assert out["n_paired"] == 1 and not out["decision_eligible"]
    assert out["forecast_sha256"] == SHA256 and out["ft"] == [1, 1]
    assert out["delta"]["1x2"]["log_loss"] > 0
    assert out["delta"]["1x2"]["brier"] > 0
    assert out["markets"]["2.5 Üst"]["actual"] is False
    assert out["markets"]["KG Var"]["actual"] is True


@pytest.mark.parametrize(("changes", "reason"), [
    ({"ft": [2, 1]}, "score_conflict"),
    ({"status": "AET"}, "not_regular_time_final"),
    ({"home": "Golden Arrows", "away": "Polokwane City"}, "fixture_identity_mismatch"),
    ({"kickoff_utc": "2026-12-16T16:01:00Z"}, "fixture_identity_mismatch"),
    ({"source": "https://www.espn.com/soccer/match/_/gameId/999"}, "unverified_source_identity"),
    ({"observed_utc": "2026-12-16T17:20:00Z"}, "invalid_result_time"),
    ({"observed_utc": "2026-12-16T18:06:00Z"}, "invalid_result_time"),
])
def test_rejects_unusable_evidence(changes, reason):
    rows = inputs()
    rows["espn"].update(changes)
    with pytest.raises(ValueError, match=reason):
        run(rows)


def test_needs_both_sources():
    rows = inputs()
    del rows["espn"]
    with pytest.raises(ValueError, match="pending_second_source"):
        run(rows)


def test_refuses_modified_or_late_forecast():
    blob = REPORT.read_bytes()
    with pytest.raises(ValueError, match="forecast_digest_mismatch"):
        settle.score(blob + b"\n", SHA256, inputs(), as_of=AS_OF)
    data = json.loads(blob)
    data["generated_utc"] = data["kickoff_utc"]
    modified = json.dumps(data).encode()
    with pytest.raises(ValueError, match="forecast_not_frozen_before_kickoff"):
        settle.score(modified, hashlib.sha256(modified).hexdigest(), inputs(), as_of=AS_OF)


def test_blocks_cutoff_between_two_source_observations():
    report = json.loads(REPORT.read_bytes())
    report["paired_input_cutoff_utc"] = "2026-12-16T14:10:00Z"
    modified = json.dumps(report).encode()
    with pytest.raises(ValueError, match="invalid_observation_order"):
        settle.score(modified, hashlib.sha256(modified).hexdigest(), inputs(), as_of=AS_OF)
