"""Dördüncü denetim (11 Ara gece): düzeltilen hataların kalıcı testleri."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def test_package_exports_all_resolve():
    import quantfoot

    for name in quantfoot.__all__:
        assert getattr(quantfoot, name) is not None


def test_one_sided_motivation_credits_the_side_with_the_goal():
    from quantfoot.markets.lineup_xg import assess_motivation_risk

    # Ev hem "şampiyon" hem "garantiledi" içeriyor: hedefsiz taraf ev, hedefi olan deplasman.
    res = assess_motivation_risk("Şampiyonluğu garantiledi", "küme düşme hattında")
    assert res.regime == "one_sided"
    assert "dep hedef maçı" in res.flags[0]


def test_unknown_sharp_source_is_not_called_exchange():
    from quantfoot.evaluation.hata_analizi import nedenler

    assert "borsa_fiyati" not in nedenler({"ev": 0.05, "keskin": "bilinmiyor"})
    assert "borsa_fiyati" not in nedenler({"ev": 0.05})
    assert "borsa_fiyati" in nedenler({"ev": 0.05, "keskin": "Smarkets (borsa)"})


@pytest.mark.parametrize("args", [["--dry-run"], ["--light"], ["--light", "8", "x"]])
def test_fetch_global_odds_rejects_unknown_arguments(args):
    out = subprocess.run([sys.executable, str(ROOT / "scripts" / "fetch_global_odds.py"), *args],
                         capture_output=True, text=True, timeout=60, env={"PYTHONPATH": str(ROOT / "src"),
                                                                          "PATH": "/usr/bin:/bin"})
    assert out.returncode != 0
    assert "kullanım" in out.stderr


def test_espn_null_close_odds_do_not_crash():
    from quantfoot.data import live_fixtures as lf

    item = {"moneyline": {"home": {"close": None}, "draw": {"close": None}, "away": {"close": None}},
            "homeTeamOdds": {"moneyLine": -150}, "awayTeamOdds": {"moneyLine": 400}, "drawOdds": {"moneyLine": 260}}
    assert lf._extract_espn_odds({"odds": [item]}) is not None
