import numpy as np
from ml_goal_ensemble_shadow import fit_weights, observed_probabilities, NAMES


def test_weight_simplex_and_reference():
    opts=[("a","x",2),("b","y",2)]
    q=np.full((len(NAMES),20,2),.3)
    q[0]=.8
    w=fit_weights(q,opts)
    assert np.isclose(w.sum(),1)
    assert (w>=0).all()
    assert w[0]>.99


def test_observed_probabilities():
    opts=[("Maç Sonucu","MS 1",2)]
    states=np.array([[0,0,1,0],[0,0,0,1]])
    p=np.array([[.7],[.2]])
    assert np.allclose(observed_probabilities(p,states,opts),[[.7],[.8]])
