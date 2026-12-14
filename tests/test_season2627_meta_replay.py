import numpy as np
import pytest

from season2627_meta_replay import options, route_weeks, aggregate


def test_no_current_week_selection():
    weeks={}
    for i in range(1,9):
        weeks[f"2026-{i:02d}"]=(10,{"base":np.array([10.,4.,5.]),
                                  "other":np.array([2. if i<7 else 20.,3.,6.])})
    decisions=route_weeks("base",weeks)
    assert all(r["selected"]=="base" for r in decisions[:6])
    assert decisions[6]["selected"]=="other"
    assert decisions[6]["history_n"]==60
    assert decisions[6]["candidate"][0]==20.
    assert aggregate(decisions)["n"]==80


def test_common_sample_check():
    a="Kapanis Motoru (preclose)"
    b="Yari Motoru (piyasa)"
    rows=[dict(reference=x,weeks={"2026-30":[10,7.,3.,5.,6.,2.,6.]}) for x in (a,b)]
    rows.extend(dict(reference=x+" + TimesFM15",weeks={"2026-30":[10,5.,2.,7.,6.,2.,6.]}) for x in (a,b))
    base,weekly=options(rows,"1:1x2","price")
    assert base==a and weekly["2026-30"][0]==10
    rows[1]["weeks"]["2026-30"][0]=9
    with pytest.raises(ValueError,match="Non-common weekly sample"):
        options(rows,"1:1x2","price")


def test_no_switch_on_tiny_history():
    w={"2026-01":(100,{"base":np.array([80.,40.,30.]),"other":np.array([1.,1.,99.])}),
       "2026-02":(10,{"base":np.array([9.,4.,5.]),"other":np.array([1.,1.,9.])})}
    assert all(r["selected"]=="base" for r in route_weeks("base",w))
