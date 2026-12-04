"""Check final priced output after applying real league blends and any source anchors."""
import datetime as dt
import importlib.util
from pathlib import Path

import pytest

from quantfoot.data.nesine import NesineEvent, NesineSelection


@pytest.fixture
def ng():
    scripts = Path(__file__).resolve().parents[1] / "scripts"
    spec = importlib.util.spec_from_file_location("test_ng_price_publication", scripts / "nesine_global.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _price(ng, names, totals):
    kickoff = dt.datetime(2026, 12, 4, 23, tzinfo=dt.timezone.utc)
    events = [NesineSelection(i, n, n, n, 2.0) for i, n in enumerate(names, 1)]
    event = NesineEvent(15, "Arsenal", "Chelsea", kickoff, 1, events)
    ref = {"source": "Nesine (test)", "x12": [2.6, 2.9, 3.2], "ou": [2.5, totals],
           "fetched_utc": "2026-12-04T10:00:00+00:00"}
    return ng.price_event(event, ref, "İngiltere Premier Lig")


def test_rare_incoherent_blended_probability_is_not_published(ng):
    result = _price(ng, ["İki Yarıda KG Var", "2Y KG Var", "KG Var", "MS 1"], [20., 1.03])
    names = {r["name"]: r["fair_prob"] for r in result["selections"]}
    assert result["derivatives_priced"]
    assert "İki Yarıda KG Var" not in names
    assert "2Y KG Var" in names and "MS 1" in names
    assert result["btts_model_conflicts"] == {"İki Yarıda KG Var": ["2Y KG Var"]}


def test_missing_displayed_parent_cannot_hide_a_detectable_contradiction(ng):
    result = _price(ng, ["İki Yarıda KG Var"], [20., 1.03])
    assert not result["selections"]
    assert result["btts_model_conflicts"] == {"İki Yarıda KG Var": ["2Y KG Var"]}


def test_valid_market_kept_with_no_forecast_or_odds_rewrite(ng):
    result = _price(ng, ["İki Yarıda KG Var", "2Y KG Var", "MS 1"], [4., 1.3])
    names = {r["name"]: r for r in result["selections"]}
    assert not result["btts_model_conflicts"]
    assert names["İki Yarıda KG Var"]["fair_prob"] < names["2Y KG Var"]["fair_prob"]
    assert names["İki Yarıda KG Var"]["odds"] == 2.0
