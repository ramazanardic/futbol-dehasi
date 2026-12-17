"""Denetim Y9: devig eksik ya da toplamı bozuk bülteni sessizce adil olasılığa çevirmemeli."""

import numpy as np
import pytest

from quantfoot.data.oddsmath import parse_oddsmath_1x2_payload
from quantfoot.markets.devig import BOOK_SUM_BOUNDS, book_problem, devig
from quantfoot.strategy.value import evaluate_multimarket_value


def test_eksik_1x2_yakalanir():
    assert "3 sonuç" in book_problem([1.8, 2.3], n_outcomes=3)
    with pytest.raises(ValueError, match="3 sonuç"):
        devig([1.8, 2.3], n_outcomes=3)
    # İki yollu pazar geçerli kalır.
    assert devig([1.8, 2.05], n_outcomes=2).probabilities.size == 2


def test_toplam_araligi():
    assert book_problem([2.1, 3.4, 3.6], n_outcomes=3) is None
    assert book_problem([2.2, 3.6, 3.9], n_outcomes=3) is None  # borsa: toplam 0,99
    assert "toplam" in book_problem([4.0, 5.0, 6.0], n_outcomes=3)  # 0,62: kaymış fiyat
    assert "toplam" in book_problem([1.3, 2.0, 2.0], n_outcomes=3)  # 1,77: yanlış eşleme
    with pytest.raises(ValueError, match="toplam"):
        devig([4.0, 5.0, 6.0], strict=True)
    # strict olmadan eski davranış korunur.
    p = devig([4.0, 5.0, 6.0]).probabilities
    assert np.isclose(p.sum(), 1.0)
    assert BOOK_SUM_BOUNDS[0] < 1.0 < BOOK_SUM_BOUNDS[1]


def test_arsiv_bultenleri_aralikta():
    # Arşivde görülen en yüksek marjlı bülten (toplam ~1,20) hâlâ geçerli.
    assert book_problem([1.45, 4.0, 5.5], n_outcomes=3) is None


def test_bozuk_keskin_referans_kullanilmaz():
    m = np.zeros((11, 11))
    m[1, 1] = 0.3
    m[2, 0] = 0.4
    m[0, 2] = 0.3
    iyi = evaluate_multimarket_value(m, offered_1x2=[2.6, 3.4, 3.0], sharp_1x2=[2.5, 3.3, 3.1], min_ev=-1.0)
    bozuk = evaluate_multimarket_value(m, offered_1x2=[2.6, 3.4, 3.0], sharp_1x2=[25.0, 33.0, 31.0], min_ev=-1.0)
    model = evaluate_multimarket_value(m, offered_1x2=[2.6, 3.4, 3.0], min_ev=-1.0)
    one = lambda opps: sorted((o.selection, round(o.model_prob, 6)) for o in opps if o.market == "1X2")  # noqa: E731
    assert one(bozuk) == one(model)
    assert one(iyi) != one(model)


def test_bozuk_acilis_kayma_uretmez():
    canli = {"1": 2.0, "X": 3.4, "2": 3.9}
    payload = {"schema": ["1", "X", "2"], "data": {"Pinnacle": {"live": canli, "first": {"1": 20.0, "X": 34.0, "2": 39.0}}}}
    res = parse_oddsmath_1x2_payload(payload)
    assert res["steam_1x2"] is None
    payload["data"]["Pinnacle"]["first"] = {"1": 2.1, "X": 3.4, "2": 3.6}
    assert parse_oddsmath_1x2_payload(payload)["steam_1x2"] is not None
