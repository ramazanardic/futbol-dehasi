import pytest

from season2627_joint_meta import OBJECTIVE, joint_decisions


def data():
    base="Yari Motoru (piyasa)"
    out={}
    for market in [*OBJECTIVE,"4:over_5.5"]:
        rows={}
        for i in range(1,9):
            week=f"2026-{i:02d}"
            # Earlier weeks favor the fixed mixture; the seventh reverses.
            raw=[10,9.,3.,4.,10.,4.,5.]
            mix=[10,2. if i<7 else 20.,2.,6.,10.,4.,5.]
            rows[week]=(raw,mix)
        out[market]=[dict(reference=base,weeks={w:r[0] for w,r in rows.items()}),
                     dict(reference=base+" + TimesFM15",weeks={w:r[1] for w,r in rows.items()})]
    return out


def test_whole_distribution_selection_is_common_and_causal():
    decisions,markets=joint_decisions(data(),"price")
    assert len(decisions)==8
    assert decisions[6]["selected"]=="Yari Motoru (piyasa) + TimesFM15"
    assert decisions[6]["history_n"]==60
    assert all(m[6]["candidate"][0]==20. for m in markets.values())
    assert all([r["selected"] for r in m]==[r["selected"] for r in decisions]
               for m in markets.values())


def test_different_market_sample_rejected():
    rows=data()
    for r in rows["4:over_5.5"]:
        r["weeks"]["2026-01"][0]=9
    with pytest.raises(ValueError,match="Cross-market sample"):
        joint_decisions(rows,"price")


def test_missing_objective_rejected():
    rows=data()
    del rows["11:1x2"]
    with pytest.raises(ValueError,match="Missing objective"):
        joint_decisions(rows,"price")
