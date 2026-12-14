import numpy as np
from ml_count_component_reference import dist_for, mask_matrix
from advanced_ml_count_markets import options, event


def test_current_component_masks_match_research_settlement():
    for kind in ("corners","cards"):
        dist = dist_for(kind,"E0")
        opts = options(kind)
        states = np.indices(dist.pmf.shape).reshape(dist.pmf.ndim,-1).T
        matrix = mask_matrix(dist,opts)
        assert matrix.shape == (len(states),len(opts))
        for i,name in enumerate(opts):
            assert np.array_equal(matrix[:,i],event(name,states,kind))
        assert np.isclose(dist.pmf.sum(),1)
