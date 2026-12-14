import numpy as np
from season2627_all_motor_replay import Scores, project, grid, full_only, loss, elo_update
from season2627_count_replay import lightgbm_vectors
from quantfoot.models import yari_motoru as ym
from season2627_replay_summary import summarize
from collections import defaultdict


def test_projection_of_known_score_and_half():
    g=np.zeros((ym.N,ym.N));g[2,1]=1.
    t=ym.default_params().table(None).copy()
    t[2,1]=0.;t[2,1,1,0]=1.
    p=project(g,t)
    assert p["1:1x2"]==[1.,0.,0.]
    assert p["11:1x2"]==[1.,0.,0.]
    assert p["12:1x2"]==[0.,1.,0.]
    assert p["13:htft"][0]==1.
    assert all(np.isclose(sum(v),1.) for v in p.values())
    assert full_only("1:1x2") and not full_only("11:1x2")
    assert full_only("14:home_clean_sheet") and not full_only("14:home_score_both_halves")


def test_pair_aggregation_preserves_matching_and_weights():
    s=Scores()
    s.add("2026-08-01","1:1x2","A",[.7,.2,.1],[.5,.3,.2],0)
    s.add("2026-08-02","1:1x2","A",[.2,.6,.2],[.2,.5,.3],1)
    t=Scores()
    t.add("2026-08-03","1:1x2","A",[.1,.1,.8],[.1,.3,.6],2)
    r=summarize(s.output()+t.output())[0]
    assert r["n"]==3
    assert np.isclose(r["candidate_logloss"],-np.log([.7,.6,.8]).mean())
    assert r["relative_logloss_improvement_pct"]>0
    assert r["paired_ci95"] is None


def test_local_elo_updates_only_after_call():
    r=defaultdict(lambda:1500.)
    assert r["A"]==r["B"]
    elo_update(r,"A","B",2,0)
    assert r["A"]>1500>r["B"]
    assert np.isclose(r["A"]+r["B"],3000.)


def test_lightgbm_card_market_count():
    p={}
    for line in (2.5,3.5,4.5,5.5):
        p[f"Kart {line} Üst"]=.5
    for side in ("Ev","Dep"):
        for line in (.5,1.5,2.5):
            p[f"{side} Kart {line} Üst"]=.4
    q=lightgbm_vectors(p,"cards")
    assert len(q)==10 and q["19:home_over_1.5"]==[.6,.4]
    assert "19:more" not in q
