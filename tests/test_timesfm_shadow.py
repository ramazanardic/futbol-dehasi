from datetime import date, timedelta
import math

import pytest

from quantfoot.models.timesfm_signal import forecast_signal, histories
from quantfoot.models.xg_dixon_coles import MatchObservation
from timesfm_shadow import blend, candidate, losses, form_ratio, load, verified_xg, block_intervals


def sample():
    day = date(2025, 1, 1)
    return [MatchObservation("A", "B", float(i % 3), 1., day + timedelta(days=i))
            for i in range(30)]


def test_history_cutoff_and_order():
    rows = sample()
    day = rows[25].date
    s = histories(rows[::-1], "A", "B", day, context=24, minimum=24)
    assert s[0] == [m.home_goals for m in rows[1:25]]
    assert s[1] == s[0]
    assert s[2] == s[3] == [1.] * 24
    assert histories(rows, "A", "B", rows[23].date, minimum=24) is None


def test_missing_xg_and_neutral_and_duplicates():
    rows = sample()
    cutoff = date(2026, 1, 1)
    assert histories(rows, "A", "B", cutoff, target="xg") is None
    assert histories(rows, "B", "A", cutoff) is None
    with pytest.raises(ValueError, match="Duplicate"):
        histories(rows + [rows[0]], "A", "B", cutoff)


class FakeBackend:
    def forecast(self, series):
        return [2., 4., 1., 3.], [0.] * 4, [5.] * 4


def test_signal_and_probability_consistency():
    s = forecast_signal([[1.]] * 4, FakeBackend())
    assert (s.home_rate, s.away_rate) == (3., 2.)
    p = candidate(s.home_rate, s.away_rate)
    q = blend(p, candidate(1., 1.))
    assert math.isclose(sum(q["1x2"]), 1.)
    assert 0 <= q["over_5.5"] <= q["over_2.5"] <= 1
    assert all(math.isfinite(v) for v in losses(q, 4, 2).values())


def test_invalid_backend():
    class Invalid:
        def forecast(self, series):
            return [float("nan")] * 4, [0.] * 4, [1.] * 4
    with pytest.raises(ValueError, match="Nonfinite"):
        forecast_signal([[1.]] * 4, Invalid())


def test_verified_xg_requires_same_score_and_unambiguous_values():
    row = dict(div="E0", ev_fd="A", dep_fd="B", tarih="2026-01-02", hg=2, ag=1, ev_xg=1.5, dep_xg=0.7)
    idx = verified_xg([row])
    assert idx[("E0", date(2026, 1, 1), "A", "B", 2, 1)] == (1.5, 0.7)
    assert ("E0", date(2026, 1, 1), "A", "B", 0, 1) not in idx
    assert not verified_xg([row, dict(row, ev_xg=3.0)])


def test_half_data_and_scope(tmp_path):
    csv = tmp_path / "matches.csv"
    csv.write_text("Division,MatchDate,HomeTeam,AwayTeam,FTHome,FTAway,HTHome,HTAway\n"
                   "E0,2026-01-01,A,B,3,2,1,2\n"
                   "E0,2026-01-02,A,B,1,0,2,0\n"
                   "E0,2026-01-03,A Women,B Women,1,0,0,0\n")
    start, end = date(2026, 1, 1), date(2026, 2, 1)
    audit = {}
    a = load(csv, "E0", start, end, target="first_half", audit=audit)
    b = load(csv, "E0", start, end, target="second_half")
    assert len(a) == len(b) == 1
    assert (a[0].home_goals, a[0].away_goals) == (1, 2)
    assert (b[0].home_goals, b[0].away_goals) == (2, 0)
    assert audit["missing_half_dates"] == [date(2026, 1, 2)]


def test_form_control_and_bootstrap():
    assert form_ratio(2, 2) == 1
    assert form_ratio(10, 1) == 1.3
    assert form_ratio(0, 3) == 0.7
    blocks = {((2026, i), "metric"): [-0.1, -0.1] for i in range(1, 11)}
    assert block_intervals(blocks)["metric"]["ci95"] == pytest.approx([-0.1, -0.1])
    assert block_intervals({((2026, 1), "metric"): [-1]})["metric"]["ci95"] is None


def test_weight_learning_uses_only_development():
    from timesfm_weight_research import evaluate, fit_weight
    dev = [{"date": "2026-01-01", "home": str(i), "away": "B",
            "goals": [1, 1] if i % 2 else [1, 0],
            "probabilities": {"baseline": {"btts": .5},
                              "timesfm": {"btts": .9 if i % 2 else .1},
                              "rolling_mean": {"btts": .5}}}
           for i in range(120)]
    test = [dict(r, date="2026-09-01", goals=[1, 0] if i % 2 else [1, 1])
            for i,r in enumerate(dev)]
    assert fit_weight(dev, "timesfm", "btts") == .35
    assert fit_weight(dev[:20], "timesfm", "btts") == 0
    result = evaluate(dev, test, "btts", ("timesfm", "rolling_mean", 1.))
    assert result["weight"] == .35
    assert result["delta_vs_baseline"] > 0
    assert result["ci_vs_baseline"] is None


def test_real_xg_audit_uses_archive_without_imputation(tmp_path):
    from quantfoot.data.xg_arsiv import write_xg
    csv = tmp_path / "matches.csv"
    csv.write_text("Division,MatchDate,HomeTeam,AwayTeam,FTHome,FTAway\n"
                   "E0,2026-01-01,A,B,2,1\n"
                   "E0,2026-01-02,B,A,0,0\n")
    archive = tmp_path / "xg.csv.gz"
    write_xg([dict(lig="EPL", sezon=2025, us_id="1", ev="A", dep="B",
                   tarih="2026-01-01", hg=2, ag=1, ev_xg=1.4, dep_xg=.8,
                   div="E0", ev_fd="A", dep_fd="B")], archive)
    audit = {}
    obs = load(csv, "E0", date(2025, 1, 1), date(2027, 1, 1),
               target="xg", audit=audit, xg_path=archive)
    assert obs[0].home_xg == 1.4
    assert obs[1].home_xg is None
    assert audit["xg_source_last"] == "2026-01-01"
    assert audit["xg_matched_dates"] == [date(2026, 1, 1)]


def test_market_reference_validates_price_and_half_score():
    from timesfm_market_research import valid_odds, half_valid
    assert valid_odds([2.0, 3.5, 4.0])
    assert valid_odds([1.9, 1.9])
    assert not valid_odds([2.5, 2.5])
    assert not valid_odds([1.0, 4.0, 5.0])
    assert not valid_odds([float("nan"), 2.0])
    assert half_valid(dict(FTHome=2, FTAway=1, HTHome=1, HTAway=0))
    assert not half_valid(dict(FTHome=2, FTAway=1, HTHome=3, HTAway=0))
    assert not half_valid(dict(FTHome=2, FTAway=1, HTHome=0.5, HTAway=0))


def test_market_reference_keeps_adjusted_candidate_relative_to_original_baseline():
    from timesfm_market_research import attach
    from collections import defaultdict
    from quantfoot.models.yari_motoru import default_params
    p = {"1x2": [.5,.3,.2], "btts": .4}
    q = {"1x2": [.53,.285,.185], "btts": .43}
    row = dict(date="2026-01-01",home="A",away="B",goals=[1,1],
               probabilities={"baseline":p,"baseline_plus_adjusted_timesfm":q,
                              "baseline_plus_adjusted_recent5":q})
    idx = defaultdict(dict)
    idx["E0"][("2026-01-01","A","B")] = dict(FTHome=1,FTAway=1,PSCHome=2.,
                                            PSCDraw=3.5,PSCAway=4.,PSCOver25=1.9,PSCUnder25=1.9)
    out = attach([row],idx,"E0","goals",default_params())[0]["probabilities"]
    assert out["baseline_plus_adjusted_timesfm"]["1x2"] == pytest.approx([.7,.2,.1])
    assert out["baseline_plus_adjusted_timesfm"]["btts"] == pytest.approx(.6)
    assert out["fundamental_reference"] == p
    assert sum(out["baseline"]["1x2"]) == pytest.approx(1.)


def test_exchange_source_is_separate_and_checks_scores(tmp_path):
    from collections import defaultdict
    from timesfm_market_research import attach, exchange_index
    from quantfoot.models.yari_motoru import default_params
    season = tmp_path / "season_2627"
    season.mkdir()
    (season / "E0.csv").write_text(
        "Div,Date,HomeTeam,AwayTeam,FTHG,FTAG,HxG,AxG,BFECH,BFECD,BFECA,BFEC>2.5,BFEC<2.5\n"
        "E0,01/09/2026,A,B,1,1,1.2,0.8,2,3.5,4,1.9,1.9\n")
    exchange, audit = exchange_index(tmp_path)
    assert audit[0]["finite_xg_rows"] == 1
    assert audit[0]["last_xg"] == "2026-09-01"
    idx = defaultdict(dict)
    idx["E0"][("2026-09-01","A","B")] = dict(FTHome=1,FTAway=1)
    p = {"1x2": [.5,.3,.2], "btts": .4}
    row = dict(date="2026-09-01",home="A",away="B",goals=[1,1],
               probabilities={"baseline":p,"baseline_plus_adjusted_timesfm":p,
                              "baseline_plus_adjusted_recent5":p})
    assert not attach([row],idx,"E0","goals",default_params())
    result=attach([row],idx,"E0","goals",default_params(),source="betfair_exchange",exchange=exchange)
    assert len(result)==1
    assert sum(result[0]["probabilities"]["baseline"]["1x2"]) == pytest.approx(1.)
    idx["E0"][("2026-09-01","A","B")]["FTHome"]=2
    row["goals"]=[2,1]
    assert not attach([row],idx,"E0","goals",default_params(),source="betfair_exchange",exchange=exchange)


def test_fd_short_history_excludes_future_and_missing_matches():
    from timesfm_fd_xg_audit import series_before, finite_pair
    rows = {("2026-09-01","A","C"):(2,1,(1.2,.8)),
            ("2026-09-02","D","B"):(0,1,(.3,1.1)),
            ("2026-09-03","C","A"):(0,1,(.7,1.5)),
            ("2026-09-04","B","D"):(1,1,(1.6,.9)),
            ("2026-09-05","A","B"):(9,9,(9.,9.))}
    expected=[[1.2,1.5],[.3,.9],[1.1,1.6],[.8,.7]]
    assert series_before(rows,"A","B","2026-09-05",minimum=2)==expected
    assert series_before(rows,"A","B","2026-09-05",venue=True,minimum=2) is None
    rows["2026-09-03","C","A"]=(0,1,None)
    assert series_before(rows,"A","B","2026-09-05",minimum=2) is None
    assert finite_pair(0,1)==(0.,1.)
    assert finite_pair(float("nan"),1) is None
    assert finite_pair(-.1,1) is None


def test_fd_snapshot_excludes_conflicts_and_invalid_rows(tmp_path):
    from timesfm_fd_xg_audit import load_snapshot
    p=tmp_path/"season_2627"
    p.mkdir()
    (p/"E0.csv").write_text("Div,Date,HomeTeam,AwayTeam,FTHG,FTAG,HxG,AxG\n"
                           "E0,01/09/2026,A,B,2,1,1.2,.8\n"
                           "E0,01/09/2026,A,B,2,1,1.3,.8\n"
                           "E0,02/09/2026,C,D,1,1,,.5\n"
                           "E0,03/09/2026,A Women,B Women,1,1,.5,.5\n"
                           "E0,14/12/2026,A,B,1,1,.5,.5\n")
    idx,conflicts,provenance=load_snapshot(tmp_path)
    assert conflicts["E0"]==1
    assert idx["E0"]=={("2026-09-02","C","D"):(1,1,None)}
    assert len(provenance[0]["sha256"])==64


def test_forward_artifact_time_and_first_record():
    from timesfm_forward import approved_rows, settle, utc, PROTOCOL, REVISION, key
    ko="2026-12-16T20:00:00+00:00"
    p=candidate(1.5,1.)
    row=dict(league="E0",home="A",away="B",kickoff_utc=ko,
             recorded_utc="2026-12-16T10:00:00+00:00",history_before="2026-12-16",
             probabilities={"baseline":p,"goal_timesfm":p,"goal_mean":p,
                            "xg_timesfm":p,"xg_mean":p})
    report=dict(protocol=PROTOCOL,revision=REVISION,weight=.15,predictions=[row])
    assert not list(approved_rows(report,utc("2026-12-16T19:00:00+00:00"),1))
    assert not list(approved_rows(report,utc("2026-12-16T09:00:00+00:00"),1))
    valid=list(approved_rows(report,utc("2026-12-16T11:00:00+00:00"),1))
    assert len(valid)==1
    later=dict(report,predictions=[dict(row,probabilities={"baseline":candidate(7.,7.)})])
    result=settle([(later,utc("2026-12-16T12:00:00+00:00"),2),
                   (report,utc("2026-12-16T11:00:00+00:00"),1)],{key(row):(2,1)})
    assert result["unique_pre_match"]==result["settled"]==1
    assert result["summary"]["xg"]["n"]==1
    assert result["primary_gate"]=="insufficient"


def test_forward_fixture_scope_and_time():
    from timesfm_forward import fixtures, utc
    now=utc("2026-12-16T10:00:00Z")
    r=dict(league="E0",home="A",away="B",kickoff_utc="2026-12-16T20:00:00Z",
           fetched_utc="2026-12-16T09:00:00Z")
    assert len(fixtures([r,r],now))==1
    assert not fixtures([dict(r,home="A Women")],now)
    assert not fixtures([dict(r,kickoff_utc="2026-12-16T11:00:00Z")],now)
    assert not fixtures([dict(r,fetched_utc="2026-12-16T11:00:00Z")],now)
    assert not fixtures([r,dict(r,kickoff_utc="2026-12-16T21:00:00Z")],now)


def test_backend_large_and_partial_batches_preserve_order():
    import numpy as np
    from quantfoot.models.timesfm_signal import TimesFMBackend

    class Fake:
        def forecast(self, *, horizon, inputs):
            assert horizon == 1 and len(inputs) == 4
            q = np.asarray([np.full((1,10), row[-1]) for row in inputs])
            return q[:,:,0],q

    backend=TimesFMBackend(context=64)
    backend.model=Fake()
    seq=[[float(i)]*8 for i in range(11)]
    means,low,high=backend.forecast(seq)
    assert list(means)==list(range(11))
    assert list(low)==list(high)==list(means)
