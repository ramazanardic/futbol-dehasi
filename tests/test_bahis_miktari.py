"""Bahis miktarı kuralı: çeyrek Kelly, seçim/maç/gün tavanı, aşağı yuvarlama."""

from __future__ import annotations

import pytest

from quantfoot.strategy import bahis_miktari as B

KO = "2026-12-11T19:00:00+00:00"


def _row(home, away, p, o, ko=KO):
    return {"home": home, "away": away, "kickoff_utc": ko, "fair_prob": p, "nesine_odds": o}


def test_ham_pay_quarter_kelly_and_caps():
    assert B.ham_pay(0.5, 2.1) == pytest.approx(0.25 * (0.05 / 1.1))
    assert B.ham_pay(0.6, 2.5) == B.SECIM_TAVAN
    assert B.ham_pay(0.4, 2.0) == 0.0 and B.ham_pay(None, 2.0) == 0.0 and B.ham_pay(0.5, 1.0) == 0.0


def test_match_and_day_caps_and_rounding():
    rows = B.miktar_ekle([_row("A", "B", 0.5, 2.2), _row("A", "B", 0.55, 1.95), _row("C", "D", 0.3, 3.5)], kasa=1000)
    ab = rows[0]["miktar_pay"] + rows[1]["miktar_pay"]
    assert ab <= B.MAC_TAVAN + 1e-9
    assert all(abs(r["miktar_pay"] / B.ADIM - round(r["miktar_pay"] / B.ADIM)) < 1e-6 for r in rows)
    assert rows[2]["miktar_tl"] == int(rows[2]["miktar_pay"] * 1000)
    many = B.miktar_ekle([_row(f"H{i}", f"A{i}", 0.6, 2.5) for i in range(10)])
    assert sum(r["miktar_pay"] for r in many) <= B.GUN_TAVAN + 1e-9
    other_day = B.miktar_ekle([_row(f"H{i}", f"A{i}", 0.6, 2.5, ko=f"2026-12-{10 + i % 2}T19:00:00+00:00")
                               for i in range(10)])
    assert sum(r["miktar_pay"] for r in other_day) == pytest.approx(10 * B.SECIM_TAVAN)


def test_small_edge_is_pass_and_text():
    r = B.miktar_ekle([_row("A", "B", 0.5, 2.005)])[0]
    assert r["miktar_pay"] == 0 and "Pas" in B.metin(r)
    r = B.miktar_ekle([_row("A", "B", 0.5, 2.2)], kasa=2000)[0]
    assert "%2.00" in B.metin(r) and "40 TL" in B.metin(r)
