import numpy as np
from ml_season_goal_reference import conditional_masks
from quantfoot.models import yari_motoru as ym


def test_conditional_projection_normalized_and_score_consistent():
    from advanced_ml_all_markets import catalog
    opts=[x for x in catalog() if x[1] in ("MS 1","MS 0","MS 2")]
    assert len(opts)==3
    masks=conditional_masks(opts,ym.binomial_table(.45))
    assert np.allclose(masks.sum(axis=-1),1)
    assert np.isclose(masks[2,0,[x[1] for x in opts].index("MS 1")],1)
