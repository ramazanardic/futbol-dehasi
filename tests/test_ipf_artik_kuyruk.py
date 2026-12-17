"""O28: IPF artığı katı olmayan modda loglanır; omni 10 gol üstü kuyruğu atmak yerine sınıra katlar."""

import logging

import numpy as np

from quantfoot.markets import omni_markets, tail_goals
from quantfoot.markets.tail_goals import DEFAULT_RHO, league_tail_regime, regime_score_matrix


def _prior(n=8):
    g = np.arange(n)
    return np.outer(np.exp(-1.3) * 1.3 ** g, np.exp(-1.1) * 1.1 ** g)


def test_tutarsiz_kotalar_katı_olmayan_modda_uyarir(caplog):
    with caplog.at_level(logging.WARNING, logger="quantfoot.markets.tail_goals"):
        out = tail_goals.rake_score_matrix_to_markets(_prior(), ou_lines=[(1.5, .4), (2.5, .7)])
    assert np.isclose(out.sum(), 1.0)
    assert any("oturmadı" in r.getMessage() for r in caplog.records)


def test_tutarli_kotalar_uyarmaz(caplog):
    with caplog.at_level(logging.WARNING, logger="quantfoot.markets.tail_goals"):
        tail_goals.rake_score_matrix_to_markets(_prior(), p_1x2=[.45, .27, .28], ou_lines=[(2.5, .5)])
    assert not caplog.records


def test_kuyruk_katlama_marjlari_korur():
    m = np.random.default_rng(0).random((15, 15))
    m /= m.sum()
    f = omni_markets._fold_tail(m, 11)
    assert f.shape == (11, 11) and np.isclose(f.sum(), 1.0)
    hh, aa = np.indices(m.shape)
    fh, fa = np.indices(f.shape)
    for line in (0.5, 2.5, 4.5, 9.5):
        assert np.isclose(m[hh + aa > line].sum(), f[fh + fa > line].sum())
    # Ev sahibi galibiyeti yalnız iki taraf da 10'u aşınca değişebilir.
    both = m[(hh >= 10) & (aa >= 10)].sum()
    assert abs(m[hh > aa].sum() - f[fh > fa].sum()) <= both + 1e-12
    assert omni_markets._fold_tail(f, 11) is f


def test_omni_tek_tarafli_macta_girdi_tablosunu_birebir_verir():
    cn, al, sk = league_tail_regime(None)
    m = regime_score_matrix(4.0, 0.5, alpha_nb=al, rho=DEFAULT_RHO, shared_kappa=sk, com_nu=cn, max_goals=14)
    hh, aa = np.indices(m.shape)
    b = omni_markets.compute_omni_markets(4.0, 0.5, league=None)
    assert abs(b.ft_1x2["1"] - m[hh > aa].sum()) < 6e-5
    assert abs(b.ft_ou["4.5 Üst"] - m[hh + aa > 4.5].sum()) < 6e-5
