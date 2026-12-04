import numpy as np
import pytest

from quantfoot.evaluation import joint_score_experiment as js
from quantfoot.markets import yuksek_oran_modeli as ym


def test_joint_uses_impossible_state_support_and_keeps_every_event_consistent():
    ones = np.ones((1, 3))
    got = js.joint_score([1.7], [1.1], [.44], [.43], ones, np.array([[1.3, 1., .8]]))
    htft = got["htft"][0].reshape(3, 3)
    ft = got["ft_grid"][0]
    ht = got["ht_grid"][0]
    assert htft.sum() == pytest.approx(1.)
    assert ft.sum() == pytest.approx(1.)
    assert ht.sum() == pytest.approx(1.)
    assert htft.sum(axis=0) == pytest.approx([np.tril(ft, -1).sum(), np.trace(ft), np.triu(ft, 1).sum()])
    assert htft.sum(axis=1) == pytest.approx([np.tril(ht, -1).sum(), np.trace(ht), np.triu(ht, 1).sum()])
    assert htft[0, 2] != pytest.approx(htft[0, :].sum() * htft[:, 2].sum(), abs=.01)
    assert got["both_kg"][0] <= min(ht[1:, 1:].sum(), got["kg2"][0])
    assert got["six"][0] == pytest.approx(ft[np.indices(ft.shape).sum(axis=0) >= 6].sum())
    assert ft.shape == (2 * ym.MAXG + 1,) * 2


def test_top_k_never_counts_other_as_exact_score():
    p = np.array([[.2, .1, .7], [.3, .4, .3]])
    assert js.exact_top_k(p, np.array([2, 1]), 1) == .5
    assert js.exact_top_k(p, np.array([2, 1]), 3) == .5


def test_week_block_interval_for_constant_differences():
    report = js.week_block_delta(np.full(16, -.03), np.repeat(np.arange(8), 2))
    assert report["delta"] == pytest.approx(-.03)
    assert report["weeks"] == 8
    assert report["low95"] is report["high95"] is None
