import numpy as np
import pytest

from light_meta_seed import PROTOCOL, NAMES, State, canonical, mean_rates, policy_weights, validate_weights


def test_policy_caps_and_identity():
    w=[.8,0,.05,0,0,0,.05,.1]
    policy=dict(protocol=PROTOCOL,names=list(NAMES),update_rule="fixed_seed_only",
                global_weights=w,league_weights={})
    assert np.allclose(policy_weights(policy,"E0"),w)
    with pytest.raises(ValueError,match="cap"):
        validate_weights([.6,.4,0,0,0,0,0,0])
    with pytest.raises(ValueError,match="scope"):
        policy_weights(policy,"UNKNOWN")
    assert canonical(policy)==canonical(dict(reversed(list(policy.items()))))


def test_prior_venue_mean_and_missing_history():
    assert mean_rates([[1,3],[2,4],[0,0],[0,0]])==[2.5,.02]
    with pytest.raises(ValueError,match="Insufficient"):
        mean_rates(None)


def test_future_history_rejected_before_model_fit():
    with pytest.raises(ValueError,match="precede"):
        State({("2026-12-14","A","B"):{}}, "E0","2026-12-14")
