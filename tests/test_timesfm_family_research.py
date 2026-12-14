import numpy as np

from timesfm_family_research import (
    FAMILIES, History, actuals, asian, observed, probability_vectors, score_rows, values,
)
from timesfm_family_forward import settle, PROTOCOL
from timesfm_forward import utc
from quantfoot.models.timesfm_signal import REVISION


def test_all_twenty_families_explicitly_accounted_for():
    goals=probability_vectors([.8,.5,.9,.6],"goals")
    corners=probability_vectors([5.,4.],"corners")
    cards=probability_vectors([2.,3.],"cards")
    markets={**goals,**corners,**cards}
    assert {int(k.split(":")[0]) for k in markets}==set(FAMILIES)-{16,17}
    assert all(np.isclose(sum(p),1) and min(p)>=0 for p in markets.values())
    summary=score_rows([])
    assert len(summary)==20
    assert [x["id"] for x in summary if x["status"]=="blocked"]==[16,17]


def test_asian_stake_categories_and_joint_score():
    assert [int(asian(np.asarray(0),line)) for line in (-.5,-.25,0.,.25,.5)]==[0,1,2,3,4]
    actual=observed("goals",(1,0,0,1))
    assert actual["1:1x2"]==1
    assert actual["13:htft"]==1
    assert actual["9:home_ah_-0.25"]==1
    assert actual["9:asian_over_2.25"]==1
    assert actual["20:1x2_total_2.5"]==2
    assert actual["15:highest_scoring_half"]==1


def test_missing_counts_and_history_are_not_zero():
    v=values(dict(FTHome=2,FTAway=1,HTHome=1,HTAway=0,HomeYellow=1,AwayYellow=2))
    assert v["corners"] is None and v["cards"] is None
    assert set(actuals(v))=={"goals"}
    h=History()
    for _ in range(24):
        h.add("A","B",dict(h1=(1,0),h2=(0,1),corners=None,cards=None))
    assert h.series("A","B","h1") is not None
    assert h.series("A","B","corners") is None
    h.add("A","B",dict(h1=None))
    assert h.series("A","B","h1") is None


def test_forward_family_rejects_late_upload_and_keeps_first():
    p=probability_vectors([.8,.5,.9,.6],"goals")
    models={k:dict(baseline=v,timesfm=v,recent5=v) for k,v in p.items()}
    row=dict(league="E0",home="A",away="B",kickoff_utc="2026-12-16T20:00:00Z",
             recorded_utc="2026-12-16T10:00:00Z",history_before="2026-12-16",
             probabilities={"goals":models})
    report=dict(protocol=PROTOCOL,revision=REVISION,weight=.15,predictions=[row])
    k=("E0","A","B",utc(row["kickoff_utc"]).isoformat())
    outcomes={k:{"goals":observed("goals",(1,0,0,1))}}
    assert settle([(report,utc("2026-12-16T19:00:00Z"),1)],outcomes)["unique_pre_match"]==0
    result=settle([(report,utc("2026-12-16T11:00:00Z"),1),(report,utc("2026-12-16T12:00:00Z"),2)],outcomes)
    assert result["unique_pre_match"]==result["matched_results"]==1
    assert result["families"][0]["sample_min"]==1
    assert result["families"][17]["status"]=="no_evaluable_data"


def test_extended_submarkets_match_outcomes():
    p=probability_vectors([.8,.5,.9,.6],"goals")
    y=observed("goals",(2,0,1,1))
    assert len([k for k in p if k.startswith("9:")])==76
    assert p.keys()==y.keys()
    assert y["14:home_score_both_halves"]==1
    assert y["14:home_win_both_halves"]==0
    assert y["7:both_halves_btts"]==0
    assert y["11:score_0_3_other"]==8
    assert y["20:1x2_btts"]==1
    assert y["9:asian_under_4.25"]==3
    assert y["9:away_ah_2.0"]==2


def test_player_coverage_only_counts_verified_explicit_facts():
    from timesfm_player_coverage import audit
    k="2026-12-16T20:00:00Z"
    t=dict(id="a",lig="E0",home="A",away="B",kickoff_utc=k)
    r=dict(id="a",kickoff_utc=k,kayit_utc="2026-12-17T00:00:00Z",espn_event="1",
           gecmis_performans=dict(kaynak="ESPN",espn_event="1",gozlem_utc="2026-12-16T23:00:00Z",
                                  players=[dict(id="123",team_id="12",side="home",stats=dict(goals=0,shots=3))]))
    class L:
        def read_canonical(self,*kinds):
            return [[t],[r]]
    d=audit(L())
    assert d["fields"]["goals"]["observations"]==1
    assert d["fields"]["assists"]["observations"]==0
    assert d["fields"]["shots"]["players_with_8_distinct_match_days"]==0
    r["gecmis_performans"]["espn_event"]="2"
    assert audit(L())["fields"]["goals"]["observations"]==0


def test_forward_v3_uses_fresh_ledger_not_stale_reference_prices():
    from timesfm_family_forward import plan_fixtures, archive_names
    now=utc("2026-12-14T10:00:00Z")
    ko="2026-12-14T17:30:00Z"
    refs=[dict(league="I1",home="Atalanta",away="Genoa",kickoff_utc=ko,
               fetched_utc="2026-12-11T12:00:00Z"),
          dict(home="Atalanta BC",away="Genoa",kickoff_utc=ko,fetched_utc="2026-12-14T09:00:00Z")]
    row=dict(id="one",lig="I1",home="Atalanta BC",away="Genoa",kickoff_utc=ko,
             fetched_utc="2026-12-14T08:00:00Z",kayit_utc="2026-12-14T09:00:00Z")
    class L:
        def read_canonical(self,*args):
            return [[row,dict(row,id="stale",fetched_utc="2026-12-11T08:00:00Z"),
                     dict(row,id="unknown",lig=None),dict(row,id="women",women=True)]]
    fixtures,audit=plan_fixtures(refs,L(),now)
    assert len(fixtures)==1
    assert fixtures[0]["ledger_id"]=="one"
    assert archive_names(fixtures[0],{"Atalanta","Genoa"})==("Atalanta","Genoa")
    assert audit["reference_not_fresh"]==1
    assert audit["ledger_not_fresh"]==1
    assert archive_names(dict(home="Unknown club",away="Genoa"),{"Atalanta","Genoa"}) is None


def test_forward_v3_result_requires_evidence():
    from timesfm_family_forward import result_values
    ko="2026-12-14T17:30:00Z"
    t=dict(id="one",lig="I1",home="Atalanta",away="Genoa",kickoff_utc=ko)
    r=dict(id="one",kickoff_utc=ko,kayit_utc="2026-12-14T20:00:00Z",ft=[1,0],ht=[0,0],
           stats=dict(stats_regulation=True,status="FT",corners=[4,3],yellows=[1,1],reds=[0,0]))
    class L:
        def read_canonical(self,*args): return [[t],[r]]
    assert not result_values(L())
    r["espn_event"]="123"
    outcomes=result_values(L())
    assert outcomes[("I1","Atalanta","Genoa",utc(ko).isoformat())]["goals"]["1:1x2"]==0
    r["stats"]["status"]="AET"
    assert "corners" not in next(iter(result_values(L()).values()))
