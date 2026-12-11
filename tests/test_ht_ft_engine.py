"""İY/MS in the main engine output: consistent with the final 1X2 and with game-state reversals."""

from __future__ import annotations

import pytest

from quantfoot.predictor import HT_FT_LABELS, MatchForecastInput, format_forecast_markdown, predict_match


def _forecast(**kw):
    base = dict(home="A", away="B", league="E0", home_xg=1.6, away_xg=1.1,
                sharp_1x2_odds=(2.0, 3.6, 4.0), sharp_ou25_odds=(1.9, 1.95))
    base.update(kw)
    return predict_match(MatchForecastInput(**base))


def test_ht_ft_sums_to_one_and_matches_final_1x2():
    res = _forecast()
    htft = res["markets"]["ht_ft"]
    assert tuple(htft) == HT_FT_LABELS
    assert sum(htft.values()) == pytest.approx(1.0, abs=1e-4)
    c = res["calibrated_1x2"]
    for side, key in (("1", "home"), ("X", "draw"), ("2", "away")):
        assert sum(htft[f"{h}/{side}"] for h in "1X2") == pytest.approx(c[key], abs=2e-4)


def test_reversals_follow_the_favourite():
    home_fav = _forecast(sharp_1x2_odds=(1.5, 4.4, 7.0), home_xg=2.0, away_xg=0.8)["markets"]["ht_ft"]
    away_fav = _forecast(sharp_1x2_odds=(7.0, 4.4, 1.5), home_xg=0.8, away_xg=2.0)["markets"]["ht_ft"]
    # A favourite coming back from behind is likelier than the underdog doing so.
    assert home_fav["2/1"] > home_fav["1/2"]
    assert away_fav["1/2"] > away_fav["2/1"]
    # Archive level: reversals are a few percent, never a coin flip.
    for p in (home_fav["2/1"], away_fav["1/2"]):
        assert 0.015 < p < 0.07


def test_markdown_shows_ht_ft():
    md = format_forecast_markdown(_forecast())
    assert "İY/MS" in md and "2/1" in md


@pytest.mark.parametrize("home,away", [(0.6, 0.6), (1.6, 1.1), (1.1, 1.6), (3.4, 0.4), (0.4, 3.4), (2.6, 2.5)])
def test_joint_matches_both_published_markets(home, away):
    markets = _forecast(home_xg=home, away_xg=away, sharp_1x2_odds=None, sharp_ou25_odds=None)["markets"]
    cells = markets["ht_ft"]
    assert min(cells.values()) >= 0
    for side, key in zip("1X2", ("home", "draw", "away")):
        assert sum(cells[f"{side}/{f}"] for f in "1X2") == pytest.approx(markets["first_half"]["1x2"][key], abs=1e-9)
        assert sum(cells[f"{h}/{side}"] for h in "1X2") == pytest.approx(markets["1x2"][key], abs=1e-9)


def test_headline_probabilities_never_show_double_chance():
    # AGENTS.md: Çifte Şans is never offered; it stays only in the full market list.
    out = _forecast()
    assert out["top_probabilities"]
    assert not any("Çifte" in row["outcome"] for row in out["top_probabilities"])
    assert "double_chance" in out["markets"]
