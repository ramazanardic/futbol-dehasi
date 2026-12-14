import numpy as np
import pytest
from ml_kumo_shadow import tables, CONTEXT


def test_disjoint_related_history():
    x=np.arange(2*2*4*CONTEXT).reshape(2,2,4,CONTEXT)
    task,past=tables(x,[7,9])
    assert task.task_id.tolist()==[7,9]
    assert past.groupby("task_id").size().tolist()==[20,20]
    assert np.array_equal(past[past.task_id==7].first_scored,x[0,:,0,:].reshape(-1))
    assert past[past.task_id==7].lag.tolist()==list(range(10,0,-1))*2
    with pytest.raises(ValueError):
        tables(x,[7,7])
