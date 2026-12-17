"""Bahis miktarı: ham Kelly; kesir, tavan ve yuvarlama kural dosyasından (şu an nötr), parametreyle sınanır."""

from __future__ import annotations

import pytest

from quantfoot.strategy import bahis_miktari as B

KO = "2026-12-11T19:00:00+00:00"


def _row(home, away, p, o, ko=KO):
    return {"home": home, "away": away, "kickoff_utc": ko, "fair_prob": p, "nesine_odds": o}


def test_default_is_raw_kelly_without_caps():
    assert B.ham_pay(0.5, 2.1) == pytest.approx(B.KELLY_KATSAYI * (0.05 / 1.1))
    assert B.ham_pay(0.6, 2.5) == pytest.approx(0.5 / 1.5)
    assert B.ham_pay(0.4, 2.0) == 0.0 and B.ham_pay(None, 2.0) == 0.0 and B.ham_pay(0.5, 1.0) == 0.0
    rows = B.miktar_ekle([_row(f"H{i}", f"A{i}", 0.6, 2.5) for i in range(10)])
    assert sum(r["miktar_pay"] for r in rows) == pytest.approx(10 * round(0.5 / 1.5, 4))


def test_optional_fraction_caps_and_rounding_still_work_when_set():
    assert B.ham_pay(0.5, 2.1, katsayi=0.25) == pytest.approx(0.25 * (0.05 / 1.1))
    assert B.ham_pay(0.6, 2.5, katsayi=0.25, tavan=0.02) == 0.02
    kw = dict(katsayi=0.25, secim_tavan=0.02, mac_tavan=0.02, gun_tavan=0.10, adim=0.0025)
    rows = B.miktar_ekle([_row("A", "B", 0.5, 2.2), _row("A", "B", 0.55, 1.95), _row("C", "D", 0.3, 3.5)],
                         kasa=1000, **kw)
    assert rows[0]["miktar_pay"] + rows[1]["miktar_pay"] <= 0.02 + 1e-9
    assert all(abs(r["miktar_pay"] / 0.0025 - round(r["miktar_pay"] / 0.0025)) < 1e-6 for r in rows)
    assert rows[2]["miktar_tl"] == int(rows[2]["miktar_pay"] * 1000)
    many = B.miktar_ekle([_row(f"H{i}", f"A{i}", 0.6, 2.5) for i in range(10)], **kw)
    assert sum(r["miktar_pay"] for r in many) <= 0.10 + 1e-9


def test_no_edge_text():
    r = B.miktar_ekle([_row("A", "B", 0.5, 1.9)])[0]
    assert r["miktar_pay"] == 0 and "avantaj yok" in B.metin(r)
    r = B.miktar_ekle([_row("A", "B", 0.5, 2.2)], kasa=2000)[0]
    assert r["miktar_tl"] == int(r["miktar_pay"] * 2000) > 0
