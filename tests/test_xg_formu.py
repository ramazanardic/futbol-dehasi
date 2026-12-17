"""xG formu: sızıntısız zaman çizelgesi, bayatlık sınırı, kaydırma ve canlı bağlantının fiyatı bozmaması."""
from __future__ import annotations

import datetime as dt

import numpy as np
import pytest

from quantfoot.markets import xg_formu as xf


def _rows(n: int = 10) -> list[tuple]:
    start = dt.date(2025, 8, 1)
    out = []
    for i in range(n):
        d = (start + dt.timedelta(days=7 * i)).isoformat()
        out.append((d, "E0", "Arsenal", "Chelsea", 2.0, 0.5))  # Arsenal her maçta +1,5 xG
    return out


def test_form_uses_only_matches_before_the_day():
    rows = _rows()
    rows[-1] = rows[-1][:4] + (6.0, 0.0)  # son maç çok farklı: maç günü onu görmemeli
    tl = xf.zaman_cizelgesi(rows)
    last = tl[("E0", "Arsenal")][0][-1]
    # Maç günü o günün maçı sayılmaz: bir önceki maçın formu kullanılır.
    before = xf.form_farki("E0", "Arsenal", "Chelsea", last, tl=tl)
    after = xf.form_farki("E0", "Arsenal", "Chelsea",
                          (dt.date.fromisoformat(last) + dt.timedelta(days=1)).isoformat(), tl=tl)
    assert before == pytest.approx(3.0)
    assert after > 3.5
    # Yeterli geçmiş (en az MIN_AGIRLIK) yokken form yok.
    first_days = tl[("E0", "Arsenal")][0][:3]
    assert xf.form_farki("E0", "Arsenal", "Chelsea", first_days[2], tl=tl) is None


def test_stale_form_is_ignored():
    tl = xf.zaman_cizelgesi(_rows())
    last = dt.date.fromisoformat(tl[("E0", "Arsenal")][0][-1])
    far = (last + dt.timedelta(days=xf.MAX_GUN + 5)).isoformat()
    assert xf.form_farki("E0", "Arsenal", "Chelsea", far, tl=tl) is None


def test_kaydir_keeps_rows_without_form_and_sums_to_one():
    p = np.array([[0.5, 0.3, 0.2], [0.4, 0.3, 0.3]])
    q = xf.kaydir(p, np.array([np.nan, 2.0]), katsayi=0.05)
    np.testing.assert_allclose(q[0], p[0])
    assert q[1, 0] > p[1, 0] and q[1, 2] < p[1, 2]
    np.testing.assert_allclose(q.sum(axis=1), 1.0)
    np.testing.assert_allclose(xf.kaydir(p, None), p)


def test_katsayi_ogren_needs_enough_rows():
    p = np.tile([0.45, 0.28, 0.27], (100, 1))
    assert xf.katsayi_ogren(p, np.ones(100), np.zeros(100, dtype=int)) == 0.0


def test_katsayi_ogren_recovers_sign():
    rng = np.random.default_rng(0)
    n = 6000
    p = np.tile([0.45, 0.28, 0.27], (n, 1))
    f = rng.normal(0, 1, n)
    true = xf.kaydir(p, f, katsayi=0.2)
    y = np.array([rng.choice(3, p=row) for row in true])
    k = xf.katsayi_ogren(p, f, y)
    assert 0.1 < k < 0.3


def test_canli_kaydir_never_breaks_prediction(monkeypatch):
    p = np.array([[0.5, 0.3, 0.2]])
    q, f = xf.canli_kaydir(p, None, None, None, None)
    np.testing.assert_allclose(q, p)
    assert f is None

    def boom(*a, **k):
        raise RuntimeError("xG dosyası okunamadı")

    monkeypatch.setattr(xf, "canli_fark", boom)
    q, f = xf.canli_kaydir(p, "E0", "Arsenal", "Chelsea", "2026-01-01")
    np.testing.assert_allclose(q, p)
    assert f is None


def test_takim_adi_requires_a_unique_safe_match():
    tl = xf.zaman_cizelgesi(_rows() + [("2025-08-02", "E0", "Man City", "Man United", 1.0, 1.0)])
    assert xf.takim_adi("E0", "Arsenal", tl=tl) == "Arsenal"
    assert xf.takim_adi("E0", "Tottenham", tl=tl) is None
