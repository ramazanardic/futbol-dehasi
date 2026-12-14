import numpy as np
import pandas as pd
import pytest
from ml_footbayes_shadow import draw_grid


def test_joint_draws_preserve_dependence_and_reject_missing():
    d=pd.DataFrame(dict(fixture_id=[1]*500,home_goals=[0]*250+[2]*250,away_goals=[0]*250+[2]*250))
    g=draw_grid(d,1)
    assert np.isclose(g[0,0,0],.5) and np.isclose(g[0,2,2],.5)
    assert g[0,0,2]==0
    with pytest.raises(ValueError):
        draw_grid(d,2)
