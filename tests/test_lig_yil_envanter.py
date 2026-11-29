"""Lig/yıl envanteri: eksik yıllar ve İY sayımı."""

from __future__ import annotations

import pandas as pd

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import lig_yil_envanter as ly  # noqa: E402


def test_inventory_flags_gap_year(tmp_path):
    p = tmp_path / "m.csv"
    rows = []
    for y, n in ((2020, 3), (2022, 2)):  # 2021 eksik
        for i in range(n):
            rows.append(dict(
                Division="E0", MatchDate=f"{y}-08-{i+1:02d}",
                HTHome=1, HTAway=0, FTHome=2, FTAway=1,
            ))
    # 2022'de bir maç İY'siz
    rows[-1]["HTHome"] = None
    pd.DataFrame(rows).to_csv(p, index=False)
    inv = ly.inventory(p)
    assert inv["n_lig"] == 1
    lig = inv["ligler"][0]
    assert lig["division"] == "E0"
    assert lig["eksik_yillar"] == [2021]
    assert lig["n"] == 5
    assert lig["ht"] == 4


def test_render_mentions_excluded_leagues(tmp_path):
    p = tmp_path / "m.csv"
    pd.DataFrame([dict(Division="T1", MatchDate="2026-01-01", HTHome=0, HTAway=0, FTHome=1, FTAway=0)]).to_csv(p, index=False)
    text = ly.render(ly.inventory(p), "2026-11-29")
    assert "HK" in text and "IDN" in text
    assert "boşluk envanteri" in text.lower() or "Lig/yıl" in text
