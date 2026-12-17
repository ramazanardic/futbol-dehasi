"""Denetim K5: korner/kart pazarında Alt ile Üst aynı dağılımdan gelmeli (toplam 1)."""

import numpy as np
import pandas as pd
import pytest
from scipy.stats import poisson

from quantfoot.markets import korner_kart_piyasa as kk
from quantfoot.markets.market_book import _assemble_book


class _Sahte(kk.KornerKartModel):
    def __init__(self):
        self.corner_ratio, self.total_corner_ratio = 1.4, 1.15

    def expected(self, X):
        n = len(X)
        return {"hc": np.full(n, 6.2), "ac": np.full(n, 3.9), "hk": np.full(n, 1.6), "ak": np.full(n, 2.6)}


def _joint():
    pm = [poisson.pmf(range(8), lam) for lam in (0.65, 0.5, 0.8, 0.65)]
    j = np.einsum("a,b,c,d->abcd", *pm)
    return j / j.sum()


def test_line_probs_gives_complements_from_same_distribution():
    p = _Sahte().line_probs(pd.DataFrame(index=[0])).iloc[0]
    for k in [k for k in p.index if k.endswith(" Üst")]:
        assert p[k] + p[k.removesuffix("Üst") + "Alt"] == pytest.approx(1.0)
    assert p["Korner 1"] + p["Korner X"] + p["Korner 2"] == pytest.approx(1.0)
    assert p["Beklenen ev korner"] + p["Beklenen dep korner"] == pytest.approx(p["Beklenen korner"])


@pytest.mark.parametrize("eski_bicim", [False, True])
def test_book_pairs_sum_to_one_with_calibrated_model(eski_bicim):
    cal = _Sahte().line_probs(pd.DataFrame(index=[0])).iloc[0].to_dict()
    if eski_bicim:  # yalnız Üst ve 1/2 veren eski kayıtlar da tutarlı tamamlanmalı
        cal = {k: v for k, v in cal.items() if k.endswith("Üst") or k in ("Korner 1", "Korner 2", "Beklenen korner")}
    book = _assemble_book(_joint(), division="E0", calibrated_corner_card=cal)
    for fam in ("18. Korner", "19. Kart"):
        mk = book[fam]
        for k, v in mk.items():
            alt = k.removesuffix("Üst") + "Alt"
            if k.endswith(" Üst") and alt in mk:
                assert v + mk[alt] == pytest.approx(1.0), k
    c = book["18. Korner"]
    assert "Korner X" not in c
    assert c["Korner 1"] + c["Korner 0"] + c["Korner 2"] == pytest.approx(1.0)
    assert c["Korner Hnd Ev -0.5"] == pytest.approx(c["Korner 1"])
    assert c["Korner Hnd Dep +0.5"] == pytest.approx(1.0 - c["Korner 1"])
    assert c["Korner 9.5 Üst"] == pytest.approx(cal["Korner 9.5 Üst"])


def test_bet_builder_distribution_matches_book_totals():
    cal = _Sahte().line_probs(pd.DataFrame(index=[0])).iloc[0].to_dict()
    book = _assemble_book(_joint(), division="E0", calibrated_corner_card=cal)
    dist = book["_modeller"]["corners"]
    for line in (7.5, 9.5, 11.5):
        assert dist.prob(f"Korner {line} Üst") == pytest.approx(book["18. Korner"][f"Korner {line} Üst"], abs=1e-5)  # kuyruk kesimi farkı
