import numpy as np
from ml_kumo_controls import aggregate


def test_aggregate_uses_only_passed_context():
    x=np.ones((2,2,4,10))
    z=aggregate(x)
    assert z.shape==(2,20)
    assert np.allclose(z,1)
    x[1]*=2
    assert np.allclose(aggregate(x)[0],z[0])
