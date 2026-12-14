"""Representative 20-family research benchmark, not betting selections or production integration."""
from __future__ import annotations

import argparse
from collections import defaultdict
from datetime import date
from itertools import groupby
from functools import lru_cache
import hashlib
import json
from pathlib import Path
from statistics import fmean

import numpy as np
import pandas as pd
from scipy.stats import poisson

from quantfoot.data.fixture_scope import excluded
from quantfoot.models.timesfm_signal import CHECKPOINT, REVISION, TimesFMBackend
from timesfm_shadow import LEAGUES, block_intervals, nonnegative_int

WEIGHT=.15
MINIMUM=24
CONTEXT=64
FAMILIES={1:"Maç Sonucu",2:"Çifte Şans",3:"Beraberlikte İade",4:"Alt/Üst",
          5:"Toplam Gol Aralığı",6:"Tek/Çift",7:"Karşılıklı Gol",8:"Avrupa Handikabı",
          9:"Asya Handikabı / Asya Alt-Üst",10:"Doğru Skor",11:"İlk Yarı",12:"İkinci Yarı",
          13:"İY/MS",14:"Takım Golleri",15:"Gol Zamanı",16:"Golcü",17:"Oyuncu Özel",
          18:"Korner",19:"Kart",20:"Kombine Bahisler"}
LIMITS={2:"Research only, never recommended",6:"Research only, never recommended",
        15:"Highest scoring half only; minute events unavailable",
        16:"Blocked: verified player histories, availability and settlement absent",
        17:"Blocked: verified player histories, availability and settlement absent",
        18:"Raw regulation corner counts; no sharp price comparison",
        19:"Raw yellow plus red count, not provider card points"}


def side(h,a):
    return np.where(h>a,0,np.where(h==a,1,2))


def asian(margin, line):
    """Five stake-outcome categories: loss, half loss, push, half win, win."""
    q=int(round(line*4))
    legs=(q-1,q+1) if q%2 else (q,q)
    return (np.sign(4*margin+legs[0])+np.sign(4*margin+legs[1])+2).astype(int)


def goal_events(h1,a1,h2,a2):
    h,a=h1+h2,a1+a2
    total=h+a
    s=side(h,a)
    kg=((h>0)&(a>0)).astype(int)
    out={(1,"1x2"):(3,s),(3,"home_dnb"):(3,s),(3,"away_dnb"):(3,side(a,h)),
         (5,"total_range"):(4,np.digitize(total,[2,4,6])),
         (6,"odd_even"):(2,total%2),(7,"btts"):(2,kg),
         (10,"score_0_6_other"):(50,np.where((h<=6)&(a<=6),h*7+a,49)),
         (11,"1x2"):(3,side(h1,a1)),(12,"1x2"):(3,side(h2,a2)),
         (13,"htft"):(9,side(h1,a1)*3+s),
         (15,"highest_scoring_half"):(3,side(h1+a1,h2+a2))}
    for label,mask in (("1X",s!=2),("X2",s!=0),("12",s!=1)):
        out[2,label]=(2,mask.astype(int))
    for line in (.5,1.5,2.5,3.5,4.5,5.5,6.5):
        over=(total>line).astype(int)
        out[4,f"over_{line}"]=(2,over)
        if line in (1.5,2.5,3.5,4.5):
            out[20,f"1x2_total_{line}"]=(6,s*2+over)
            out[20,f"btts_total_{line}"]=(4,kg*2+over)
    for line in (-3,-2,-1,1,2,3):
        out[8,f"home_{line}"]=(3,side(h+line,a))
    for q in range(-12,13):
        line=q/4
        out[9,f"home_ah_{line}"]=(5,asian(h-a,line))
        out[9,f"away_ah_{line}"]=(5,asian(a-h,line))
    for q in range(6,19):
        line=q/4
        out[9,f"asian_over_{line}"]=(5,asian(total,-line))
        out[9,f"asian_under_{line}"]=(5,asian(-total,line))
    out[5,"range_2_4"]=(2,((total>=2)&(total<=4)).astype(int))
    out[5,"range_3_5"]=(2,((total>=3)&(total<=5)).astype(int))
    out[6,"first_half_odd_even"]=(2,(h1+a1)%2)
    out[7,"first_half_btts"]=(2,((h1>0)&(a1>0)).astype(int))
    out[7,"second_half_btts"]=(2,((h2>0)&(a2>0)).astype(int))
    out[7,"both_halves_btts"]=(2,((h1>0)&(a1>0)&(h2>0)&(a2>0)).astype(int))
    out[20,"1x2_btts"]=(6,s*2+kg)
    for family,x,y in ((11,h1,a1),(12,h2,a2)):
        out[family,"btts"]=(2,((x>0)&(y>0)).astype(int))
        out[family,"score_0_3_other"]=(17,np.where((x<=3)&(y<=3),x*4+y,16))
        for line in (.5,1.5,2.5):
            out[family,f"over_{line}"]=(2,(x+y>line).astype(int))
    for label,x,y,x1,y1,x2,y2 in (("home",h,a,h1,a1,h2,a2),("away",a,h,a1,h1,a2,h2)):
        for line in (.5,1.5,2.5,3.5):
            out[14,f"{label}_over_{line}"]=(2,(x>line).astype(int))
        for half,goals in (("first",x1),("second",x2)):
            for line in (.5,1.5):
                out[14,f"{label}_{half}_over_{line}"]=(2,(goals>line).astype(int))
        out[14,f"{label}_clean_sheet"]=(2,(y==0).astype(int))
        out[14,f"{label}_win_to_nil"]=(2,((x>0)&(y==0)).astype(int))
        out[14,f"{label}_score_both_halves"]=(2,((x1>0)&(x2>0)).astype(int))
        out[14,f"{label}_win_both_halves"]=(2,((x1>y1)&(x2>y2)).astype(int))
    return out


def count_events(family,h,a):
    lines=(8.5,9.5,10.5,11.5) if family==18 else (2.5,3.5,4.5,5.5)
    team=(3.5,4.5,5.5) if family==18 else (.5,1.5,2.5)
    out={(family,"more"):(3,side(h,a))}
    for line in lines:
        out[family,f"total_over_{line}"]=(2,(h+a>line).astype(int))
    for name,x in (("home",h),("away",a)):
        for line in team:
            out[family,f"{name}_over_{line}"]=(2,(x>line).astype(int))
    return out


def pmf(rate, cap):
    # Last cell represents >=cap; tail is checked before use, not silently discarded.
    if poisson.sf(cap-1,rate)>.005:
        raise ValueError("Excessive truncated probability tail")
    p=poisson.pmf(np.arange(cap+1),rate)
    p[-1]+=poisson.sf(cap,rate)
    return p/p.sum()


@lru_cache(maxsize=3)
def event_masks(kind):
    if kind=="goals":
        return goal_events(*np.indices((13,)*4))
    return count_events(18 if kind=="corners" else 19,*np.indices((41,)*2))


def probability_vectors(rates, kind):
    specs=event_masks(kind)
    if kind=="goals":
        v=[pmf(x,12) for x in rates]
        weights=np.einsum("i,j,k,l->ijkl",*v)
    else:
        weights=np.outer(pmf(rates[0],40),pmf(rates[1],40))
    out={}
    for (family,market),(n,labels) in specs.items():
        p=np.bincount(np.asarray(labels).ravel(),weights=weights.ravel(),minlength=n)
        out[f"{family}:{market}"]=(p/p.sum()).tolist()
    return out


def observed(kind, value):
    args=[np.asarray(x) for x in value]
    specs=goal_events(*args) if kind=="goals" else count_events(18 if kind=="corners" else 19,*args)
    return {f"{f}:{m}":int(y) for (f,m),(_,y) in specs.items()}


def pair(row, h, a):
    x,y=nonnegative_int(row.get(h)),nonnegative_int(row.get(a))
    return None if x is None or y is None else (x,y)


def values(row):
    ft=pair(row,"FTHome","FTAway")
    ht=pair(row,"HTHome","HTAway")
    if ft is None:
        return None
    half=ht is not None and all(x<=y for x,y in zip(ht,ft))
    yh=pair(row,"HomeYellow","AwayYellow")
    rd=pair(row,"HomeRed","AwayRed")
    return {"h1":ht if half else None,"h2":tuple(x-y for x,y in zip(ft,ht)) if half else None,
            "corners":pair(row,"HomeCorners","AwayCorners"),
            "cards":tuple(x+y for x,y in zip(yh,rd)) if yh is not None and rd is not None else None}


def archive(path,league,end):
    f=pd.read_csv(path,low_memory=False)
    f=f[(f.Division==league)&(f.MatchDate>="2019-07-01")&(f.MatchDate<end)]
    out=[]
    seen=set()
    for r in f.to_dict("records"):
        if excluded(r) or pd.isna(r["HomeTeam"]) or pd.isna(r["AwayTeam"]):
            continue
        k=(str(r["MatchDate"])[:10],str(r["HomeTeam"]),str(r["AwayTeam"]))
        if k in seen:
            raise ValueError(f"Duplicate fixture {league} {k}")
        seen.add(k)
        v=values(r)
        if v is not None:
            out.append((*k,v))
    return sorted(out,key=lambda x:x[:3])


class History:
    def __init__(self):
        self.data=defaultdict(list)

    def add(self,h,a,targets):
        for kind,p in targets.items():
            x,y=p if p is not None else (None,None)
            self.data[kind,"home",h,"for"].append(x)
            self.data[kind,"home",h,"against"].append(y)
            self.data[kind,"away",a,"for"].append(y)
            self.data[kind,"away",a,"against"].append(x)

    def series(self,h,a,kind):
        out=[]
        for venue,team,direction in (("home",h,"for"),("away",a,"against"),("away",a,"for"),("home",h,"against")):
            seq=self.data[kind,venue,team,direction][-CONTEXT:]
            missing=max((i for i,x in enumerate(seq) if x is None),default=-1)
            seq=seq[missing+1:]
            if len(seq)<MINIMUM:
                return None
            out.append(seq)
        return out


def rates(series,backend,cap):
    allmeans=fmean(series[0]),fmean(series[1]),fmean(series[2]),fmean(series[3])
    recent=[fmean(x[-5:]) for x in series]
    preds=backend.forecast(series)[0]
    def combine(x):
        return [float(np.clip((x[i]+x[i+1])/2,.02,cap)) for i in (0,2)]
    return combine(allmeans),combine(preds),combine(recent)


def forecast(history,h,a,backend):
    out={}
    first,second=history.series(h,a,"h1"),history.series(h,a,"h2")
    arms={}
    if first is not None and second is not None:
        arms["goals"]=[x+y for x,y in zip(rates(first,backend,4.),rates(second,backend,4.))]
    for kind,cap in (("corners",22.),("cards",12.)):
        s=history.series(h,a,kind)
        if s is not None:
            arms[kind]=rates(s,backend,cap)
    for kind,(baseline,fm,recent) in arms.items():
        base=probability_vectors(baseline,kind)
        ts=probability_vectors(fm,kind)
        mean=probability_vectors(recent,kind)
        out[kind]={m:{"baseline":p,
                      "timesfm":[(1-WEIGHT)*x+WEIGHT*y for x,y in zip(p,ts[m])],
                      "recent5":[(1-WEIGHT)*x+WEIGHT*y for x,y in zip(p,mean[m])]}
                   for m,p in base.items()}
    return out


def actuals(v):
    result={}
    if v.get("h1") is not None and v.get("h2") is not None:
        result["goals"]=observed("goals",v["h1"]+v["h2"])
    for k in ("corners","cards"):
        if v.get(k) is not None:
            result[k]=observed(k,v[k])
    return result


def score_rows(rows):
    acc=defaultdict(lambda:defaultdict(list))
    blocks=defaultdict(lambda:defaultdict(list))
    classes=defaultdict(lambda:defaultdict(int))
    for day,pred,actual in rows:
        week=date.fromisoformat(day).isocalendar()[:2]
        for kind,markets in pred.items():
            if kind not in actual:
                continue
            for m,models in markets.items():
                y=actual[kind][m]
                classes[m][y]+=1
                row={}
                for model,p in models.items():
                    q=np.asarray(p,dtype=float)
                    if not np.isfinite(q).all() or (q<0).any() or not np.isclose(q.sum(),1):
                        raise ValueError(f"Invalid distribution {m}")
                    one=np.eye(len(q))[y]
                    v={"logloss":-float(np.log(max(q[y],1e-12))),
                       "brier":float(((q-one)**2).sum()),"accuracy":float(q.argmax()==y)}
                    row[model]=v
                    for metric,z in v.items():
                        acc[m][model,metric].append(z)
                for cmp in ("baseline","recent5"):
                    for metric,z in row["timesfm"].items():
                        blocks[m][week,cmp+"_"+metric].append(z-row[cmp][metric])
    detail={}
    for m,d in sorted(acc.items()):
        n=len(d["baseline","logloss"])
        detail[m]={"n":n,"class_counts":dict(classes[m]),
                   "metrics":{model:{metric:fmean(v) for (name,metric),v in d.items() if name==model}
                              for model in ("baseline","timesfm","recent5")},
                   "paired_ci":block_intervals(blocks[m])}
    families=[]
    for f,name in FAMILIES.items():
        markets={m:v for m,v in detail.items() if m.startswith(f"{f}:")}
        families.append({"id":f,"family":name,"status":"measured" if markets else "blocked" if f in (16,17) else "no_evaluable_data",
                         "market_count":len(markets),"sample_min":min((x["n"] for x in markets.values()),default=0),
                         "limitation":LIMITS.get(f),"markets":markets})
    return families


def benchmark(path,league,start,end,backend):
    history=History()
    rows=[]
    eligible=0
    for day,group in groupby(archive(path,league,end),key=lambda x:x[0]):
        batch=list(group)
        if day>=start:
            for _,h,a,v in batch:
                eligible+=1
                pred=forecast(history,h,a,backend)
                if pred:
                    rows.append((day,pred,actuals(v)))
        for _,h,a,v in batch:
            history.add(h,a,v)
    return {"eligible":eligible,"with_predictions":len(rows),"families":score_rows(rows)}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--csv",type=Path,default=Path("data/matches.csv"))
    p.add_argument("--league",choices=LEAGUES,required=True)
    p.add_argument("--start",default="2026-09-01")
    p.add_argument("--end",default="2026-12-14")
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    if date.fromisoformat(a.start)>=date.fromisoformat(a.end):
        raise ValueError("Invalid period")
    report=benchmark(a.csv,a.league,a.start,a.end,TimesFMBackend(context=CONTEXT))
    report.update(league=a.league,checkpoint=CHECKPOINT,revision=REVISION,weight=WEIGHT,
                  archive_sha256=hashlib.sha256(a.csv.read_bytes()).hexdigest(),
                  status="exploratory_only",start=a.start,end_exclusive=a.end,
                  caveats=["Long-history Poisson reference, not the full production motor.",
                           "Independent half-goal Poisson joint; tail cells clipped, approximation.",
                           "No odds, no profit estimates, no automated approval.",
                           "Representative markets only, no player or goal-minute simulation.",
                           "Evaluation already seen; weekly CIs descriptive, no multiple-comparison approval."])
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(report,indent=2,allow_nan=False))
    print(json.dumps({k:v for k,v in report.items() if k!="families"}))
    print(json.dumps([{k:v for k,v in f.items() if k!="markets"} for f in report["families"]],ensure_ascii=False))


if __name__=="__main__":
    main()
