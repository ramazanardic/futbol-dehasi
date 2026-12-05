from datetime import datetime, timedelta, timezone

from quantfoot.evaluation.lineup_shadow import freeze, score

NOW = datetime(2026, 12, 4, 19, tzinfo=timezone.utc)
KO = NOW + timedelta(hours=1)
BEFORE = NOW - timedelta(minutes=15)
XI = tuple(tuple(f"{side}{i}" for i in range(11)) for side in ("a", "b"))


def fields():
    market = {"code": 7, "status": "fiyatlandı", "mu_home": 1.50, "mu_away": 1.0,
              "kickoff_iso": KO.isoformat(), "research": {"espn_event": "9"},
              "nesine_captured_utc": BEFORE.isoformat(), "analysis_generated_at": BEFORE.isoformat(),
              "reference_members": [{"source": "Smarkets (borsa)", "at": BEFORE.isoformat()}]}
    proof = {"source": "espn", "event_id": "9", "valid_historical_xis": 5, "current_xi_complete": True}
    research = {"espn_event": "9", "teams": {"home": {"lineup_evidence": proof, "top_scorer_missing": True},
                                              "away": {"lineup_evidence": proof.copy()}}}
    return market, research


def result(**kwargs):
    return {"code": 7, "kickoff_iso": KO.isoformat(), "completed": True, "status": "MS",
            "ht": [0, 0], "ft90": [0, 1], "result_observed_at": (KO + timedelta(hours=2)).isoformat()} | kwargs


def test_paired_signal_changes_only_the_expected_goal_rate_and_scores_once():
    match, research = fields()
    pair = freeze(match, XI, research, NOW, NOW, NOW)
    assert pair["base_mu"] == [1.5, 1.0]
    assert pair["lineup_mu"][0] < pair["base_mu"][0]
    assert pair["lineup_mu"][1] == 1.0
    assert pair["lineup_p"][2] > pair["base_p"][2]
    report = score([pair, pair], [result(), result()])
    assert report["scored"] == report["shifted_scored"] == 1
    assert report["mean_logloss_delta"] < 0
    assert not report["promotion_allowed"]


def test_pair_rejects_post_kickoff_price_after_first_seen_and_bad_coverage():
    m, research = fields()
    assert freeze(m, XI, research, NOW, NOW, KO) is None
    assert freeze({**m, "nesine_captured_utc": NOW.isoformat()}, XI, research, NOW, NOW, NOW) is None
    assert freeze({**m, "analysis_generated_at": KO.isoformat()}, XI, research, NOW, NOW, NOW) is None
    research["teams"]["away"]["lineup_evidence"]["valid_historical_xis"] = 2
    assert freeze(m, XI, research, NOW, NOW, NOW) is None


def test_invalid_predictions_wrong_kickoffs_and_conflicting_results_do_not_score():
    m, research = fields()
    pair = freeze(m, XI, research, NOW, NOW, NOW)
    assert score([{**pair, "base_p": [.9, .05, .05]}], [result()])["invalid_pairs"] == 1
    assert score([pair], [result(kickoff_iso=(KO + timedelta(minutes=1)).isoformat())])["missing_final_result"] == 1
    assert score([pair], [result(), result(ft90=[1, 0])])["conflicting_fixtures"] == 1
    assert score([pair], [result(status="UZ")])["scored"] == 0
    assert score([], [])["mean_brier_delta"] is None


def test_manual_shadow_uses_the_same_confirmed_summary_and_does_not_touch_coupon(tmp_path, monkeypatch):
    import json
    import kupon_kontrol as K
    import nesine_global as N
    from quantfoot.data import match_research as M

    now = datetime.now(timezone.utc)
    ko, before = now + timedelta(minutes=60), now - timedelta(minutes=15)
    date = now.date().isoformat()
    m, research = fields()
    m.update(kickoff_iso=ko.isoformat(), nesine_captured_utc=before.isoformat(), home="A", away="B")
    m["reference_members"][0]["at"] = before.isoformat()
    folder = tmp_path / date
    folder.mkdir()
    (folder / "nesine_global.json").write_text(json.dumps({"generated_at": before.isoformat(), "matches": [m]}))
    coupon = folder / "kupon_active.json"
    coupon.write_text("untouched")
    monkeypatch.setattr(K, "AREA", tmp_path)
    monkeypatch.setattr(K, "DAILY", tmp_path)
    monkeypatch.setattr(K, "active_coupons", lambda _: {"active"})
    leg = {"code": 7, "match": "A - B", "selection": "MS 1", "p_raw": .6, "coupons": ["active #1"],
           "kickoff_iso": ko.isoformat(), "key": "k"}
    monkeypatch.setattr(K, "coupon_legs", lambda _: {"selection": leg})
    summary = {"header": {"id": "9", "competitions": [{"date": ko.isoformat(), "competitors": [
        {"homeAway": "home", "team": {"id": "a"}}, {"homeAway": "away", "team": {"id": "b"}}]}]}}
    monkeypatch.setattr(M, "_summary", lambda _: summary)
    monkeypatch.setattr(M, "_starters", lambda _, team: [{"id": team+str(i)} for i in range(11)])

    def get_research(event, *, summary):
        assert event == "9" and summary is original_summary
        return research

    original_summary = summary
    monkeypatch.setattr(M, "research", get_research)
    monkeypatch.setattr(N, "analyze_day", lambda *a, **k: ([], {}, []))
    out = tmp_path / "frozen.json"
    K.cmd_ilk11(date, shadow_out=out)
    packet = json.loads(out.read_text())
    assert packet["checked_fixtures"] == len(packet["pairs"]) == 1
    assert coupon.read_text() == "untouched"
    import pytest
    with pytest.raises(FileExistsError):
        K.cmd_ilk11(date, shadow_out=out)


def test_offline_cli_empty_input_reports_no_measurement(tmp_path):
    import json
    from pathlib import Path
    import subprocess
    import sys

    packet, finals = tmp_path / "pairs.json", tmp_path / "finals.json"
    packet.write_text('{"pairs":[]}')
    finals.write_text("[]")
    script = Path(__file__).resolve().parents[1] / "scripts" / "kadro_etki.py"
    run = subprocess.run([sys.executable, str(script), "--tahmin", str(packet), "--sonuc", str(finals)],
                         cwd=tmp_path, check=True, capture_output=True, text=True)
    report = json.loads(run.stdout)
    assert report["scored"] == 0 and report["mean_logloss_delta"] is None


def test_neutral_collection_records_without_coupons_and_reports_exclusions():
    from kadro_etki import collect
    match, research = fields()
    match.update(home="A", away="B")
    summary = {"header": {"id": "9", "competitions": [{"date": KO.isoformat(), "competitors": [
        {"homeAway": "home", "team": {"id": "a"}}, {"homeAway": "away", "team": {"id": "b"}}]}]}}
    calls = []
    def fetch(event):
        calls.append(event)
        return summary
    payload = {"generated_at": BEFORE.isoformat(), "matches": [
        match, {**match, "code": 8, "research": {}},
        {**match, "code": 10, "kickoff_iso": (NOW - timedelta(minutes=1)).isoformat()},
        {**match, "code": 11}, {**match, "code": 11},
    ]}
    state = {}
    got = collect(payload, state, fetch=fetch,
                  starters=lambda _, t: [{"id": t+str(i)} for i in range(11)],
                  research=lambda _, **kw: research, clock=lambda: NOW)
    assert calls == ["9"]
    assert got["counts"] == {"within_window": 4, "espn_missing": 1, "fixture_unverified": 2,
                             "candidates": 1, "deferred_due_to_limit": 0, "recorded": 1}
    assert len(got["pairs"]) == len(state) == 1
    newer = NOW + timedelta(minutes=3)
    newer_payload = {"generated_at": (NOW + timedelta(minutes=1)).isoformat(), "matches": [match]}
    retry = collect(newer_payload, state, fetch=fetch,
                    starters=lambda _, t: [{"id": t+str(i)} for i in range(11)],
                    research=lambda _, **kw: research, clock=lambda: newer)
    assert retry["counts"]["pair_unverified"] == 1
    assert not retry["pairs"]


def test_same_fixture_post_xi_market_is_compared_on_same_result_only():
    from quantfoot.evaluation.lineup_shadow import attach_post_lineup_market

    match, research = fields()
    match.update(home="A", away="B")
    pair = freeze(match, XI, research, NOW, NOW, NOW)
    when = NOW + timedelta(minutes=3)
    fresh = {**match, "nesine_captured_utc": when.isoformat(), "ref_1x2": [2, 4, 4],
             "ref_1x2_members": [{"source": "Smarkets (borsa)", "at": when.isoformat()}]}
    triple = attach_post_lineup_market(pair, fresh, when)
    assert triple["post_market"]["p"] == [0.5, 0.25, 0.25]
    actual = result(home="A", away="B")
    report = score([triple], [actual])
    assert report["market_comparison"]["scored"] == 1
    assert report["market_comparison"]["lineup_minus_market_logloss"] < 0
    assert report["market_comparison"]["lineup_minus_base_logloss"] == report["mean_logloss_delta"]
    assert score([triple], [{**actual, "away": "Wrong"}])["market_comparison"]["scored"] == 0
    assert score([pair], [actual])["market_comparison"]["scored"] == 0
    assert score([{**triple, "post_market": {**triple["post_market"], "p": [.4, .3, .3]}}],
                 [actual])["market_comparison"]["scored"] == 0

    for wrong in (
        {"away": "Other"}, {"code": 8}, {"kickoff_iso": (KO + timedelta(minutes=1)).isoformat()},
        {"ref_1x2": [True, 4, 4]}, {"ref_1x2": [float("nan"), 4, 4]},
        {"ref_1x2_members": [{"source": "Nesine", "at": when.isoformat()}]},
        {"ref_1x2_members": [{"source": "Smarkets (borsa)", "at": BEFORE.isoformat()}]},
        {"ref_1x2_members": [{"source": "Smarkets (borsa)", "at": (when + timedelta(seconds=1)).isoformat()}]},
    ):
        assert attach_post_lineup_market(pair, {**fresh, **wrong}, when) is None
    assert attach_post_lineup_market(pair, fresh, KO) is None
    assert attach_post_lineup_market(pair, fresh, when + timedelta(minutes=11)) is None


def test_neutral_collection_refuses_duplicate_market_rows():
    from kadro_etki import enrich_market

    match, research = fields()
    match.update(home="A", away="B")
    pair = freeze(match, XI, research, NOW, NOW, NOW)
    when = NOW + timedelta(minutes=2)
    current = {**match, "nesine_captured_utc": when.isoformat(), "ref_1x2": [2, 4, 4],
               "ref_1x2_members": [{"source": "Smarkets (borsa)", "at": when.isoformat()}]}
    packet = {"pairs": [pair], "counts": {"recorded": 1}}
    assert enrich_market(packet, [current], when)["counts"]["market_recorded"] == 1
    duplicate = enrich_market(packet, [current, current], when)
    assert duplicate["pairs"] == [pair]
    assert duplicate["counts"]["market_unverified"] == 1
    assert "post_market" not in packet["pairs"][0]


def test_market_opt_in_collection_targets_only_confirmed_pairs(tmp_path, monkeypatch):
    import json
    import kadro_etki as KT
    import nesine_global as NG

    now = datetime.now(timezone.utc)
    start = now - timedelta(minutes=2)
    before = start - timedelta(minutes=15)
    kickoff = now + timedelta(minutes=30)
    m, research = fields()
    m.update(home="A", away="B", kickoff_iso=kickoff.isoformat(),
             nesine_captured_utc=before.isoformat(), analysis_generated_at=before.isoformat(),
             reference_members=[{"source": "Smarkets (borsa)", "at": before.isoformat()}])
    pair = freeze(m, XI, research, start, start, start)
    current = {**m, "nesine_captured_utc": now.isoformat(), "ref_1x2": [2, 4, 4],
               "ref_1x2_members": [{"source": "Smarkets (borsa)", "at": now.isoformat()}]}
    calls = []
    monkeypatch.setattr(KT, "collect", lambda *a, **kw: {"pairs": [pair], "counts": {"recorded": 1}})

    def refresh(day, **kwargs):
        calls.append((day, kwargs))
        return [current], {}, []

    monkeypatch.setattr(NG, "analyze_day", refresh)
    source, state, output = (tmp_path / name for name in ("analysis.json", "state.json", "pairs.json"))
    source.write_text("{}")
    result = KT.collect_file(source, state, output, 12, market_date=now.date())
    assert result["counts"]["market_recorded"] == 1
    assert calls == [(now.date(), {"verbose": False, "with_research": False, "match_codes": {7},
                                  "use_weather": False, "with_web_research": False})]
    assert json.loads(output.read_text())["pairs"][0]["post_market"]["p"] == [0.5, .25, .25]
    assert source.read_text() == "{}"
