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


