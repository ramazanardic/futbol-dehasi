from datetime import date, timedelta

import numpy as np
import pytest

import season2627_weighted_meta as wm


def test_constrained_mixture_uses_signal_without_exceeding_caps():
    # Best component is the last (signal), deliberately favor it over baseline.
    x=np.tile([.2,.21,.19,.18,.16,.15,.14,.9],(200,1))
    prior=wm.baseline_weights("stat","TimesFM")
    w=wm.fit_weights(x,np.ones(len(x)),prior,"stat")
    assert np.isclose(w.sum(),1)
    assert np.min(w)>=0
    assert w[0]>=.70-1e-7
    assert 0<w[-1]<=.15+1e-7
    p=np.tile([.4,.6],(len(w),1));p[-1]=[.9,.1]
    assert np.isclose((w@p).sum(),1)
    price=wm.fit_weights(x,np.ones(len(x)),wm.baseline_weights("price","TimesFM"),"price")
    assert price[0]>=.85-1e-7


def fixture(day,index=0,missing_mr=False):
    actual={m:0 for m in wm.OBJECTIVE}
    q={m:[1/k]*k for m,k in wm.OBJECTIVE.items()}
    names=set(wm.BASE.values())|set(wm.STAT)
    if missing_mr: names.remove("Market Ratings")
    return wm.export_row("E0",day,f"H{index}","A",actual,{n:q for n in names},q,q)


def test_unavailable_market_rating_uses_explicit_baseline():
    r=fixture("2026-09-07",missing_mr=True)
    assert "Market Ratings" not in r["candidates"]
    for route in wm.BASE:
        assert np.allclose(wm.distribution(r,"Market Ratings","1:1x2",route),
                           wm.distribution(r,wm.BASE[route],"1:1x2",route))


def test_rolling_fits_only_prior_weeks(monkeypatch):
    monkeypatch.setattr(wm,"MIN_GLOBAL",6)
    monkeypatch.setattr(wm,"MIN_LOCAL",6)
    start=date(2026,8,17)
    rows=[fixture((start+timedelta(weeks=i)).isoformat()) for i in range(9)]
    r=wm.run_route(rows,"stat")
    assert r["development"]==7 and r["evaluation"]==2
    assert [x["history_n"] for x in r["weights"]]==[7,8]
    assert r["weights"][0]["latest_history"]=="2026-09-28"
    assert r["weights"][1]["latest_history"]=="2026-10-05"
    assert all(x["n"]==2 for x in r["metrics"])
    assert len(r["composite_objective"])==7
    assert all(x["n"]==2 and abs(x["relative_gain_pct"])<1e-8 for x in r["composite_objective"])


def test_mismatched_joint_market_rejected():
    r=fixture("2026-09-07")
    with pytest.raises(ValueError,match="Joint market coverage"):
        wm.export_row("E0","2026-09-07","H","A",r["actual"],{wm.BASE["stat"]:{}},
                      r["candidates"]["TimesFM"],r["candidates"]["LongMean"])
