import numpy as np
from ml_tabpfn_shadow import partition, templates_for


def test_partition_and_templates():
    states = np.array([[0,0,0,0],[1,0,0,0],[0,1,0,0],[2,1,1,0],
                       [1,1,1,1],[0,2,1,1],[2,0,3,0],[3,3,0,0],
                       [0,2,0,3]])
    y = partition(states)
    assert np.array_equal(np.sort(y), np.arange(9))
    support, classes, templates = templates_for(states)
    assert np.array_equal(classes, np.arange(9))
    assert np.allclose(templates.sum(axis=1),1)
    assert np.array_equal(templates @ partition(support), classes)
