import datetime as dt
from types import SimpleNamespace

import pytest

from quantfoot.evaluation import signal_attribution as sa
from quantfoot.markets.high_odds_engine import analyze_close_match


def _row(day, home="A", **extra):
    return {"Date": day, "HomeTeam": home, "AwayTeam": "B", "FTHG": "2", "FTAG": "1",
            "BFEH": "2.2", "BFED": "3.3", "BFEA": "3.4", **extra}


def test_archive_uses_no_unstamped_closing_or_secondary_market(monkeypatch):
    rows = [_row("03/10/26", BFECH="1.10", BFECD="15", BFECA="20", AHh="-1",
                 BFEAHH="1.7", BFEAHA="2.6", **{"BFE>2.5": "1.8", "BFE<2.5": "2.1"}),
            _row("02/10/26", home="C"), _row("03/10/26", home="D")]
    monkeypatch.setattr(sa, "load_division_rows", lambda *_, **__: rows)
    monkeypatch.setattr(sa, "build_xg_match_view", lambda *_, **__: None, raising=False)
    monkeypatch.setattr(sa, "build_half_split_view", lambda *_, **__: None, raising=False)

    records = []
    def inspect(record, **kwargs):
        records.append(record)
        return analyze_close_match(record, **kwargs)

    monkeypatch.setattr(sa, "analyze_close_match", inspect)
    report = sa.run_causal_signal_attribution(("E0",), min_prior_matches=1)
    assert report.evaluated_matches == 2
    assert records and all(r.get("steam_1x2") is None and not r.get("ref_ah") and not r.get("kickoff_iso") for r in records)
    assert not any(s.signal_name in {"directional_steam", "ah_anchor", "squad_unit_edge"} for s in report.signals)
    old = report.overall_model_brier
    rows[0].update(BFECH="20", BFECD="18", BFECA="1.14")
    assert sa.run_causal_signal_attribution(("E0",), min_prior_matches=1).overall_model_brier == old


def test_attribution_pairs_full_model_with_each_single_signal_removed(monkeypatch):
    rows = [_row("03/10/26")]
    monkeypatch.setattr(sa, "load_division_rows", lambda *_, **__: rows)
    monkeypatch.setattr(sa, "build_xg_match_view", lambda *_, **__: None, raising=False)
    monkeypatch.setattr(sa, "build_half_split_view", lambda *_, **__: None, raising=False)

    def predict(record, *, disabled_signals=frozenset()):
        p = (.60, .20, .20)
        if disabled_signals == {"xg_structural"}:
            p = (.52, .24, .24)
        elif disabled_signals == {"finishing_luck"}:
            p = (.65, .18, .17)
        return SimpleNamespace(is_close_match=True, model_1x2=dict(zip(("MS 1", "MS 0", "MS 2"), p)),
                               reasons=(), applied_signals=("xg_structural", "finishing_luck"))
    monkeypatch.setattr(sa, "analyze_close_match", predict)
    report = sa.run_causal_signal_attribution(("E0",), min_prior_matches=0)
    by = {s.signal_name: s for s in report.signals}
    assert by["xg_structural"].brier_improvement > 0 > by["finishing_luck"].brier_improvement


def test_engine_disables_one_signal_without_removing_its_siblings():
    match = {"fair_1x2": [.42, .28, .30], "research": {"xg_intelligence": {
        "xg_mu_home": 1.9, "xg_mu_away": .8, "home": {"matches": 12, "finishing_luck": 1.},
        "away": {"matches": 12, "finishing_luck": 0.}}}}
    both = analyze_close_match(match)
    no_xg = analyze_close_match(match, disabled_signals={"xg_structural"})
    no_luck = analyze_close_match(match, disabled_signals={"finishing_luck"})
    assert {"xg_structural", "finishing_luck"} <= set(both.applied_signals)
    assert "finishing_luck" in no_xg.applied_signals and "xg_structural" in no_luck.applied_signals
    assert both.model_1x2 != no_xg.model_1x2 != no_luck.model_1x2


def test_unavailable_inputs_do_not_learn_weights(tmp_path, monkeypatch):
    monkeypatch.setattr(sa, "load_division_rows", lambda *_, **__: [_row("02/10/26", BFEH="", AvgH="2.2")])
    report = sa.run_causal_signal_attribution(("E0",), min_prior_matches=0)
    assert report.evaluated_matches == 0 and report.overall_market_brier is None
    assert "ölçülemedi" in sa.render_attribution_markdown(report)
    stale = tmp_path / "old.json"
    stale.write_text('{"recommended_weights":{"xg_weight_cap":0.9}}')
    assert sa.load_signal_weights(stale) == sa.BASELINE_SIGNAL_WEIGHTS


def test_attribution_artifact_cannot_overwrite_legacy_production_weights(tmp_path, monkeypatch):
    monkeypatch.setattr(sa, "load_division_rows", lambda *_, **__: [])
    production = tmp_path / "signal_weights.json"
    production.write_text("old calibration")
    monkeypatch.setattr(sa, "DEFAULT_WEIGHTS_PATH", production)
    report = sa.run_causal_signal_attribution(("E0",))
    with pytest.raises(ValueError, match="research-only"):
        sa.save_signal_weights(report, production)
    assert production.read_text() == "old calibration"
    target = sa.save_signal_weights(report, tmp_path / "research.json")
    assert '"research_only": true' in target.read_text()
    assert sa.load_signal_weights(target) == sa.BASELINE_SIGNAL_WEIGHTS


def test_causal_half_profiles_exclude_undated_and_fractional_scores():
    from quantfoot.markets.match_intelligence import compute_team_half_profiles

    def score(day, home, ht, ft):
        return {"Date": day, "HomeTeam": home, "AwayTeam": "B", "FTHG": ft, "FTAG": 1, "HTHG": ht, "HTAG": 0}

    valid = score("01/10/26", "A", 1, 2)
    rows = [valid, score("", "NoDate", 1, 2), score("01/10/26", "Fraction", 1.5, 2),
            score("02/10/26", "SameDay", 1, 2)]
    cutoff = dt.date(2026, 10, 2)
    assert compute_team_half_profiles(rows, as_of=cutoff) == compute_team_half_profiles([valid], as_of=cutoff)
