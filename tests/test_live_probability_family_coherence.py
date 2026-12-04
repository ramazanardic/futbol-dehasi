"""Regression tests for published probability families (no live feeds)."""
from datetime import datetime, timezone
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import nesine_global as ng
from quantfoot.data.nesine import NesineEvent, NesineSelection


def _price(names, source, **kwargs):
    e = NesineEvent(100, "Example City", "Example Town", datetime(2026, 12, 3, 18, tzinfo=timezone.utc), 7,
                    [NesineSelection(i, "Market", name, name, 2.) for i, name in enumerate(names)])
    ref = {"x12": [1.32, 5.1, 8], "source": source, **kwargs}
    try:
        out = ng.price_event(e, ref, "İngiltere Premier Lig")
        return out, {r["name"]: r for r in out["selections"]}
    finally:
        ng.PRICED.pop(e.code, None)


def test_local_reference_keeps_result_and_double_chance_coherent():
    out, rows = _price(["MS 1", "MS 0", "MS 2", "ÇŞ 1X", "ÇŞ X2"], "Nesine (yerel, düşük güven)")
    p = lambda name: rows[name]["fair_prob"]
    assert sum(p(n) for n in ("MS 1", "MS 0", "MS 2")) == pytest.approx(1, abs=.00002)
    assert p("ÇŞ 1X") == pytest.approx(p("MS 1") + p("MS 0"), abs=.00002)
    assert p("ÇŞ X2") == pytest.approx(1 - p("MS 1"), abs=.00002)
    assert ng.classify_price_tier(ng.NESINE_ONLY_STATUS, out["reference"]) == "dusuk_guven"


def test_contradictory_direct_subsets_abstain_with_source_diagnostic():
    out, rows = _price(["MS 2", "İY/MS 1/2", "İki Yarıda KG Var", "KG Var"],
                       "Pinnacle", ou=[2.5, [1.9, 1.9]],
                       markets={"Half-time/Full-time": {"HOME_AWAY": .18},
                                "Both Teams to Score in First Half / Second Half": {"YES_YES": .55},
                                "Both Teams To Score": {"YES": .45, "NO": .55}})
    assert set(rows) == {"MS 2", "KG Var"}
    assert out["direct_subset_conflicts"]["İY/MS 1/2"][0]["bound_market"] == "MS 2"
    assert out["direct_subset_conflicts"]["İki Yarıda KG Var"][0]["quoted_probability"] == .55


def test_consistent_direct_nested_price_is_not_relabelled():
    out, rows = _price(["MS 2", "İY/MS 1/2"], "Pinnacle", ou=[2.5, [1.9, 1.9]],
                       markets={"Half-time/Full-time": {"HOME_AWAY": .06}})
    assert rows["İY/MS 1/2"]["direct"] and rows["İY/MS 1/2"]["fair_prob"] == .06
    assert not out["direct_subset_conflicts"]
