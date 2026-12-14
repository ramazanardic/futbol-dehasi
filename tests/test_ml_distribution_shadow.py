import numpy as np
import pytest
from scipy.stats import poisson

from ml_distribution_shadow import joint_batch, CAP


def test_independent_joint_and_tail_guard():
    p=poisson.pmf(np.arange(CAP+1)[None,None,:],np.ones((2,4,1)))
    j,tail=joint_batch(p)
    np.testing.assert_allclose(j.sum(1),1)
    np.testing.assert_allclose(j[:,0],(p[:,:,0]/p.sum(2)).prod(1))
    assert np.all(tail>=0)
    with pytest.raises(ValueError,match="Truncation guard"):
        joint_batch(p*.5)


def test_joint_rejects_bad_values():
    with pytest.raises(ValueError):
        joint_batch(np.full((1,4,3),np.nan))
