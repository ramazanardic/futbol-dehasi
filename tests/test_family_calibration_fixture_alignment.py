"""Cache variant comparisons must use the same fixtures and outcomes."""
from argparse import Namespace
import json
from pathlib import Path
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import bahis_aileleri_kalibrasyon as cal


def _cache():
    return {
        "fixture_key": np.array([["2026-01-01", "E0", "A", "B"],
                                 ["2026-01-01", "E0", "C", "D"]]),
        "date": np.array(["2026-01-01"] * 2),
        "season": np.array([2025, 2025]),
        "sel": np.array(["MS 1", "MS 2"]),
        "P": np.array([[.7, .1], [.2, .6]]),
        "Y": np.array([[1, 0], [0, 1]]),
        "goals": np.array([[1, 0, 1, 0], [0, 1, 0, 2]]),
    }


@pytest.mark.parametrize("change", ["fixture-order", "market-order", "outcome", "score", "legacy"])
def test_compare_rejects_incompatible_caches(change, monkeypatch, tmp_path):
    old, new = _cache(), _cache()
    if change == "fixture-order":
        new["fixture_key"] = new["fixture_key"][::-1]
    elif change == "market-order":
        new["sel"] = new["sel"][::-1]
    elif change == "outcome":
        new["Y"][0, 0] = 0
    elif change == "score":
        new["goals"][0, 2] = 2
    else:
        del new["fixture_key"]
    monkeypatch.setattr(cal, "_load", {"x": old, "y": new}.__getitem__)
    monkeypatch.setattr(cal, "RESEARCH", tmp_path)
    with pytest.raises(SystemExit):
        cal.cmd_compare(Namespace(eski="x", yeni="y"))
    assert not list(tmp_path.iterdir())


def test_compare_preserves_aligned_results(monkeypatch, tmp_path):
    old, new = _cache(), _cache()
    monkeypatch.setattr(cal, "_load", {"x": old, "y": new}.__getitem__)
    monkeypatch.setattr(cal, "RESEARCH", tmp_path)
    cal.cmd_compare(Namespace(eski="x", yeni="y"))
    report = json.loads((tmp_path / "bahis_aileleri_karsilastirma_x_y.json").read_text())
    assert [r["secim"] for r in report] == ["MS 1", "MS 2"]
    assert all(r["d_ll"] == 0 for r in report)
