from timesfm_wyscout_players import extract_match, score


def example():
    m=dict(wyId=1,status="Played",duration="Regular",dateutc="2018-01-01 12:00:00",
           teamsData={str(t):dict(side=side,hasFormation=1,score=int(t==1),
                                  formation=dict(lineup=[dict(playerId=t*100+i) for i in range(1,12)]))
                      for t,side in ((1,"home"),(2,"away"))})
    e=[dict(id=1,matchId=1,matchPeriod="1H",teamId=1,playerId=101,
            eventName="Shot",subEventName="Shot",tags=[dict(id=101)],eventSec=60),
       dict(id=2,matchId=1,matchPeriod="1H",teamId=1,playerId=101,
            eventName="Pass",subEventName="Simple pass",tags=[],eventSec=30)]
    return m,e


def test_wyscout_verified_goal_and_explicit_starters():
    m,e=example()
    r=extract_match(m,e)
    assert len(r["starters"])==22
    assert r["starters"][101]=={"goals":1,"shots":1,"passes":1}
    assert r["starters"][201]=={"goals":0,"shots":0,"passes":0}
    assert extract_match(m,e[1:]) is None
    assert extract_match(m,e+e) is None


def test_wyscout_does_not_use_same_day_results():
    m,e=example()
    r=extract_match(m,e)
    class Fake:
        def forecast(self,series):
            return [sum(x)/len(x) for x in series],None,None
    assert not score([r]*9,Fake())["markets"]
    rows=[dict(r,date=f"2018-01-{i:02d}") for i in range(1,10)]
    d=score(rows,Fake())
    assert d["markets"]["goals:0.5"]["n"]==22
    assert d["markets"]["goals:0.5"]["positives"]==1
