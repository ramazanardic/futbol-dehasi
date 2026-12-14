import numpy as np
import pytest
from ml_count_ensemble_shadow import blend_weights


def test_blend_prefers_better_reference_and_normalizes():
    q=np.full((3,30,5),.35)
    q[0]=.8
    w=blend_weights(q)
    assert np.isclose(w.sum(),1)
    assert w[0]>.99
    q[1]=.95
    w=blend_weights(q)
    assert w[1]>.99
    with pytest.raises(ValueError):
        blend_weights(q*2)
