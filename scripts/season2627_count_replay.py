"""Season replay of LightGBM, rating distributions and TimesFM on common count observations."""
from __future__ import annotations

import argparse
from collections import defaultdict, Counter
import json
from pathlib import Path
import numpy as np

from quantfoot.markets import korner_kart_piyasa as kk
from quantfoot.markets.corners_cards import CornerCardRatings, CornerDistribution, CardDistribution, league_baseline
from quantfoot.models.timesfm_signal import TimesFMBackend, CHECKPOINT, REVISION
from timesfm_corner_research import prepare
from timesfm_family_research import History, values, observed, rates, probability_vectors
from timesfm_shadow import LEAGUES
from season2627_all_motor_replay import START, END, Scores, WEIGHT, identity


def to_binary(p):
    return [1-float(p),float(p)]


def lightgbm_vectors(p,kind):
    fam=18 if kind=="corners" else 19
    labels={"total":"Korner" if fam==18 else "Kart",
            "home":"Ev Korner" if fam==18 else "Ev Kart",
            "away":"Dep Korner" if fam==18 else "Dep Kart"}
    lines={"total":(8.5,9.5,10.5,11.5) if fam==18 else (2.5,3.5,4.5,5.5),
           "home":(3.5,4.5,5.5) if fam==18 else (.5,1.5,2.5),
           "away":(3.5,4.5,5.5) if fam==18 else (.5,1.5,2.5)}
    out={}
    for group,ls in lines.items():
        for l in ls:
            out[f"{fam}:{group}_over_{l}"]=to_binary(p[f"{labels[group]} {l} Üst"])
    if fam==18:
        h,a=float(p["Korner 1"]),float(p["Korner 2"])
        out["18:more"]=[h,1-h-a,a]
    return out


def ratings_vectors(rt,h,a,lg,kind):
    e=rt.expected(h,a,lg)
    if kind=="corners":
        model=CornerDistribution.from_expectations(e["corners_home"],e["corners_away"],lg)
        f=18;prefix="Korner"
    else:
        b=league_baseline(lg)
        model=CardDistribution.from_expectations(e["yellow_home"],e["yellow_away"],e["red_home"],e["red_away"],b[6])
        f=19;prefix="Kart"
    d={}
    total=(8.5,9.5,10.5,11.5) if f==18 else (2.5,3.5,4.5,5.5)
    team=(3.5,4.5,5.5) if f==18 else (.5,1.5,2.5)
    for grp,lab,ls in (("total",prefix,total),("home","Ev "+prefix,team),("away","Dep "+prefix,team)):
        for l in ls:
            d[f"{f}:{grp}_over_{l}"]=to_binary(model.prob(f"{lab} {l} Üst"))
    d[f"{f}:more"]=[model.prob(f"{prefix} {s}") for s in ("1","0","2")]
    return d


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    full,priced,audit=prepare(Path("data/matches.csv"),Path("data/global_odds/latest/season_2627"))
    model=kk.train(priced,START,"2025-07-01")
    test=priced[(priced.MatchDate>=START)&(priced.MatchDate<END)]
    probs=model.line_probs(test)
    by_key={(r.Division,*identity(r._asdict())):probs.loc[r.Index].to_dict()
            for r in test.itertuples()}
    hists=defaultdict(History)
    ratings=defaultdict(CornerCardRatings)
    results=defaultdict(Scores)
    counts=defaultdict(Counter)
    backend=TimesFMBackend(context=64)
    for day,batch in full.groupby("MatchDate",sort=True):
        pending=[]
        for r in batch.to_dict("records"):
            v=values(r)
            if v is None: continue
            lg,h,away=r["Division"],r["HomeTeam"],r["AwayTeam"]
            pending.append((lg,h,away,r,v))
            if not START<=day<END: continue
            counts[lg]["eligible"]+=1
            price=by_key.get((lg,day,h,away))
            for kind,cap in (("corners",22.),("cards",12.)):
                if v[kind] is None:
                    counts[lg]["missing_"+kind+"_outcome"]+=1
                    continue
                s=hists[lg].series(h,away,kind)
                if s is None:
                    counts[lg]["missing_"+kind+"_history"]+=1
                    continue
                base,fm,rec=rates(s,backend,cap)
                bs,ts,rs=[probability_vectors(x,kind) for x in (base,fm,rec)]
                refs={"Uzun ortalama":bs,"Son 5 karma":{m:(1-WEIGHT)*np.array(bs[m])+WEIGHT*np.array(rs[m]) for m in bs},
                      "Korner/Kart rating (current constants)":ratings_vectors(ratings[lg],h,away,lg,kind)}
                if price is not None:
                    refs["Korner/Kart LightGBM (refit)"]=lightgbm_vectors(price,kind)
                y=observed(kind,v[kind])
                counts[lg][kind+"_predictions"]+=1
                for m,cls in y.items():
                    hybrid=(1-WEIGHT)*np.array(bs[m])+WEIGHT*np.array(ts[m])
                    for ref,vec in refs.items():
                        if m not in vec: continue
                        q=np.array(vec[m])
                        results[lg].add(day,m,ref,hybrid,q,cls)
                        if ref not in ("Uzun ortalama","Son 5 karma"):
                            results[lg].add(day,m,ref+" + TimesFM15",(1-WEIGHT)*q+WEIGHT*np.array(ts[m]),q,cls)
        for lg,h,away,r,v in pending:
            hists[lg].add(h,away,v)
            rt=ratings[lg]
            cv=v["corners"] or (np.nan,np.nan)
            yh,ya=r.get("HomeYellow",np.nan),r.get("AwayYellow",np.nan)
            rt.update(h,away,lg,*cv,float(yh) if yh is not None else np.nan,float(ya) if ya is not None else np.nan)
    a.output.mkdir(parents=True,exist_ok=True)
    for lg in LEAGUES:
        d={"league":lg,"status":"count_replay_only","counts":dict(counts[lg]),"detail":results[lg].output(),
           "checkpoint":CHECKPOINT,"revision":REVISION,"audit":audit,
           "limitations":["Raw yellow+red counts, not bookmaker points.","LightGBM refit before July 2026.",
                          "Rating distribution uses existing constants with unverified vintage; diagnostic only."]}
        (a.output/f"{lg}-counts.json").write_text(json.dumps(d,allow_nan=False)+"\n")
    print(json.dumps({lg:dict(c) for lg,c in counts.items()},indent=2))


if __name__=="__main__":
    main()
