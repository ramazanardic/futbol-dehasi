"""2026/27 chronological paired replay, not an independently timestamped blind test."""
from __future__ import annotations

import argparse
from collections import defaultdict, Counter
from dataclasses import replace
from datetime import date
from functools import lru_cache
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd

from quantfoot.data.fixture_scope import excluded
from quantfoot.data.shot_xg_lineup import elo_to_1x2
from quantfoot.evaluation.walk_forward import _online_update
from quantfoot.models import kapanis_motoru as km, yari_motoru as ym
from quantfoot.models.bivariate_poisson import BivariatePoissonModel
from quantfoot.models.dynamic_gas_poisson import DynamicGASPoissonModel
from quantfoot.models.pi_ratings import PiRatingsModel
from quantfoot.models.market_ratings import MarketRatingsModel, market_coverage
from quantfoot.models.xg_dixon_coles import HybridXGDixonColes, MatchObservation
from quantfoot.models.timesfm_signal import TimesFMBackend, CHECKPOINT, REVISION
from quantfoot.predictor import MatchForecastInput, predict_match
from timesfm_family_research import History, values, actuals, rates, probability_vectors, goal_events, FAMILIES, LIMITS
from timesfm_shadow import LEAGUES, block_intervals
from timesfm_market_research import valid_odds, half_valid

START="2026-07-01"
END="2026-12-14"
HISTORY="2019-07-01"
HIST_PRICE=("PSHome","PSDraw","PSAway","PSOver25","PSUnder25")
NEW_PRICE=("BFEH","BFED","BFEA","BFE>2.5","BFE<2.5")
PRIMARY="TimesFM"
WEIGHT=.15


def identity(r):
    return str(r["MatchDate"])[:10],str(r["HomeTeam"]),str(r["AwayTeam"])


def load(path, exchange, league, *, end=END):
    f=pd.read_csv(path,low_memory=False)
    f=f[(f.Division==league)&(f.MatchDate>=HISTORY)&(f.MatchDate<end)]
    rows={}
    audit=Counter()
    for r in f.to_dict("records"):
        if excluded(r) or pd.isna(r["HomeTeam"]) or pd.isna(r["AwayTeam"]):
            continue
        k=identity(r)
        if k in rows:
            raise ValueError(f"Duplicate archive fixture {league} {k}")
        if values(r) is not None:
            rows[k]=r
    # Current source supplies verified completed-season scores and historical pre-closing quotes.
    # Never substitute current prices from the main archive or use future fixtures.
    p=exchange/f"{league}.csv"
    fresh={}
    if p.exists():
        d=pd.read_csv(p,encoding="latin-1",low_memory=False)
        if "Date" in d:
            d["MatchDate"]=pd.to_datetime(d.Date,dayfirst=True,errors="coerce").dt.strftime("%Y-%m-%d")
            names=dict(FTHG="FTHome",FTAG="FTAway",HTHG="HTHome",HTAG="HTAway",
                       HC="HomeCorners",AC="AwayCorners",HY="HomeYellow",AY="AwayYellow",HR="HomeRed",AR="AwayRed")
            for x in d.to_dict("records"):
                if pd.isna(x["MatchDate"]) or not START<=x["MatchDate"]<end or excluded(x):
                    continue
                if pd.isna(x.get("HomeTeam")) or pd.isna(x.get("AwayTeam")):
                    continue
                r={**x,**{v:x.get(k) for k,v in names.items()},"Division":league}
                if values(r) is None:
                    continue
                k=identity(r)
                if k in fresh:
                    raise ValueError(f"Duplicate current fixture {league} {k}")
                fresh[k]=r
                if k in rows:
                    old=rows[k]
                    if (old["FTHome"],old["FTAway"])!=(r["FTHome"],r["FTAway"]):
                        raise ValueError(f"Conflicting archive result {league} {k}")
                    if half_valid(old) and half_valid(r) and (old["HTHome"],old["HTAway"])!=(r["HTHome"],r["HTAway"]):
                        raise ValueError(f"Conflicting half result {league} {k}")
                    # Canonical current source supplies available values; archive fills explicit absent fields only.
                    rows[k]={**old,**{a:b for a,b in r.items() if pd.notna(b)}}
                    audit["current_matched"]+=1
                else:
                    # Do not introduce a second match under an alias. Count unmatched current rows separately.
                    audit["current_unmatched_archive"]+=1
    # Exclude same-team duplicate daily appearances; no ambiguous identities in histories.
    days=Counter((day,t) for day,h,a in rows for t in (h,a))
    valid={}
    for k,r in rows.items():
        day,h,a=k
        if h==a or days[day,h]>1 or days[day,a]>1:
            audit["ambiguous_team_day"]+=1
            continue
        quote=fresh.get(k) if day>=START else r
        cols=NEW_PRICE if day>=START else HIST_PRICE
        odds=[quote.get(c) for c in cols] if quote else []
        if len(odds)==5 and valid_odds(odds[:3]) and valid_odds(odds[3:]):
            r["_price"]=list(map(float,odds))
        else:
            r["_price"]=None
        valid[k]=r
    return valid,dict(audit)


def grid(g):
    g=np.asarray(g,dtype=float)
    if g.ndim!=2 or g.shape[0]!=g.shape[1] or not np.isfinite(g).all() or (g<-1e-10).any():
        raise ValueError("Invalid score matrix")
    if g.shape[0]>ym.N:
        if g[:ym.N,:ym.N].sum()<.999:
            raise ValueError("Large score tail")
        g=g[:ym.N,:ym.N]
    if g.shape[0]<ym.N:
        g=np.pad(g,((0,ym.N-g.shape[0]),(0,ym.N-g.shape[0])))
    g=np.maximum(g,0.)
    if not .999<=g.sum()<=1.001:
        raise ValueError("Invalid score mass")
    return g/g.sum()


@lru_cache(maxsize=1)
def joint_labels():
    h,a,h1,a1=np.indices((ym.N,)*4)
    keep=(h>=h1)&(a>=a1)
    spec=goal_events(h1[keep],a1[keep],h[keep]-h1[keep],a[keep]-a1[keep])
    return keep,{f"{f}:{m}":(n,np.asarray(y)) for (f,m),(n,y) in spec.items()}


def project(g,table):
    keep,spec=joint_labels()
    w=ym.joint(grid(g),table)[keep]
    if not np.isclose(w.sum(),1.):
        raise ValueError("Joint mass mismatch")
    return {m:np.bincount(y,weights=w,minlength=n).tolist() for m,(n,y) in spec.items()}


def full_only(m):
    f,k=m.split(":",1)
    return int(f) in (1,2,3,4,5,8,9,10,20) or (f,k) in (("6","odd_even"),("7","btts")) or (
        f=="14" and not any(x in k for x in ("first","second","both_halves")))


def loss(p,y):
    p=np.asarray(p,dtype=float)
    if p.ndim!=1 or y>=len(p) or not np.isfinite(p).all() or (p<-1e-9).any() or not np.isclose(p.sum(),1,atol=1e-5):
        raise ValueError("Invalid forecast distribution")
    p=np.clip(p,0,1);p=p/p.sum()
    return np.array([-np.log(max(p[y],1e-12)),((p-np.eye(len(p))[y])**2).sum(),float(p.argmax()==y)])


class Scores:
    """Pair each reference only with predictions on exactly the same fixture and event."""
    def __init__(self):
        self.data=defaultdict(lambda:defaultdict(lambda:np.zeros(7)))
    def add(self,day,market,reference,p,q,y):
        w=date.fromisoformat(day).isocalendar()[:2]
        a,b=loss(p,y),loss(q,y)
        self.data[market,reference][w]+=np.r_[1,a,b]
    def output(self):
        out=[]
        for (market,ref),weeks in sorted(self.data.items()):
            s=sum(weeks.values());n=int(s[0])
            out.append(dict(market=market,reference=ref,n=n,timesfm=(s[1:4]/n).tolist(),
                            comparison=(s[4:7]/n).tolist(),weeks={f"{y}-{w:02d}":v.tolist() for (y,w),v in weeks.items()}))
        return out


def elo_update(rating,h,a,hg,ag):
    ph=1/(1+10**((rating[a]-rating[h]-65)/400))
    change=20*((1. if hg>ag else .5 if hg==ag else 0.)-ph)
    rating[h]+=change;rating[a]-=change


def fit_half(rows,price_grids,league):
    past=[(k,r) for k,r in rows.items() if k[0]<START and half_valid(r)]
    if not past:
        raise RuntimeError("No past halftime records")
    days=np.array([int(k[0][:4])-(int(k[0][5:7])<7) for k,r in past])
    goals=[np.array([r[c] for k,r in past]) for c in ("FTHome","FTAway","HTHome","HTAway")]
    selected=[(k,r) for k,r in past if k in price_grids]
    extra=dict(grids=np.stack([price_grids[k] for k,r in selected]),
               grid_ft_home=np.array([r["FTHome"] for k,r in selected]),
               grid_ft_away=np.array([r["FTAway"] for k,r in selected])) if selected else {}
    return ym.fit_params(*goals,days,np.array([league]*len(past)),**extra)


def replay(rows,league,backend,*,prediction_sink=None):
    keys=sorted(rows)
    quotes=[k for k in keys if rows[k]["_price"] is not None]
    price_grids={}
    for i in range(0,len(quotes),256):
        batch=quotes[i:i+256]
        odds=np.array([rows[k]["_price"] for k in batch])
        p=km.devig_power_batch(odds[:,:3])
        ou=km.devig_power_batch(odds[:,3:])[:,0]
        price_grids.update(zip(batch,km.score_grid_from_market(p,ou)))
    prm=fit_half(rows,price_grids,league)
    table=prm.table(league)
    default=ym.default_params().table(None)
    history=History()
    previous=[]
    rating=defaultdict(lambda:1500.)
    models=None;month=None
    counts=Counter();scores=Scores()
    by_day=defaultdict(list)
    for k in keys:
        by_day[k[0]].append(k)
    for day,batch in by_day.items():
        pending=[]
        for k in batch:
            _,h,a=k;r=rows[k];v=values(r)
            g=price_grids.get(k)
            obs=MatchObservation(h,a,float(r["FTHome"]),float(r["FTAway"]),date.fromisoformat(day))
            if g is not None:
                x,y=np.indices(g.shape)
                obs=replace(obs,market_home_rate=float((g*x).sum()),market_away_rate=float((g*y).sum()))
            pending.append((obs,v))
            if day<START:
                continue
            counts["eligible"]+=1
            if g is not None: counts["with_preclose_prices"]+=1
            if v["h1"] is None or v["h2"] is None:
                counts["missing_halves"]+=1
                continue
            if history.series(h,a,"h1") is None or history.series(h,a,"h2") is None:
                counts["missing_timesfm_history"]+=1
                continue
            if len(previous)<100:
                counts["insufficient_fit_history"]+=1
                continue
            if models is None or month!=day[:7]:
                asof=previous[-1].date
                models=(HybridXGDixonColes().fit(previous,as_of=asof),
                        BivariatePoissonModel().fit(previous,as_of=asof,iterations=22),
                        DynamicGASPoissonModel().fit(previous,as_of=asof),
                        PiRatingsModel().fit(previous,as_of=asof),
                        MarketRatingsModel().fit(previous,as_of=asof) if market_coverage(previous)>=.30 else None)
                month=day[:7]
            dc,bp,gas,pi,mr=models
            first_rates=rates(history.series(h,a,"h1"),backend,4.)
            second_rates=rates(history.series(h,a,"h2"),backend,4.)
            base_vec,pure_vec,recent_vec=[probability_vectors(x+y,"goals") for x,y in zip(first_rates,second_rates)]
            # Keep native full-match score matrices. For extended half markets use a shared pre-season Yari table.
            parts={"Dixon-Coles":dc.predict(h,a),"Bivariate Poisson":bp.predict_match(h,a),
                   "GAS-Poisson":gas.predict_match(h,a,match_date=obs.date),"Pi Ratings":pi.predict_match(h,a)}
            if mr is not None: parts["Market Ratings"]=mr.predict_match(h,a)
            first=predict_match(MatchForecastInput(h,a,league,match_date=obs.date,home_elo=rating[h],away_elo=rating[a]),
                                dc_model=dc,bp_model=bp,gas_model=gas,pi_model=pi,mr_model=mr,
                                include_score_matrix=True,skip_legacy_htft=True)["markets"]
            stat=grid(first["matrix"])
            refs={"Ilk Motor (replay)":project(stat,table)}
            native=first["first_half"]
            refs["Ilk Motor (native first half)"]={"11:1x2":[native["1x2"][x] for x in ("home","draw","away")],
                       "11:over_0.5":[1-native["over_0_5"],native["over_0_5"]],
                       "11:over_1.5":[1-native["over_1_5"],native["over_1_5"]]}
            refs.update({n:project(p["matrix"],table) for n,p in parts.items()})
            refs["Yari Motoru (stat)"]=project(ym.apply_score_factors(stat,prm.score_factors),table)
            ep=elo_to_1x2(rating[h],rating[a])
            refs["Causal Elo (local)"]={"1:1x2":[ep[x] for x in ("home","draw","away")]}
            if g is not None:
                refs["Kapanis Motoru (preclose)"]={m:p for m,p in project(g,default).items() if full_only(m)}
                refs["Yari Motoru (piyasa)"]=project(ym.apply_score_factors(g,prm.score_factors),table)
                raw=1/np.array(r["_price"],float)
                refs["Basit piyasa"]={"1:1x2":(raw[:3]/raw[:3].sum()).tolist(),
                                      "4:over_2.5":[raw[4]/raw[3:].sum(),raw[3]/raw[3:].sum()]}
            counts["goal_predictions"]+=1
            if g is not None: counts["paired_price_and_timesfm"]+=1
            y=actuals(v)["goals"]
            if prediction_sink is not None:
                # Full outcome vectors, not precomputed losses: a mixture must be scored after mixing.
                from season2627_weighted_meta import export_row
                prediction_sink(export_row(league,day,h,a,y,refs,pure_vec,base_vec))
            for m,cls in y.items():
                base=np.array(base_vec[m]);pure=np.array(pure_vec[m])
                p=(1-WEIGHT)*base+WEIGHT*pure
                scores.add(day,m,"Uzun ortalama",p,base,cls)
                scores.add(day,m,"Son 5 karma",p,(1-WEIGHT)*base+WEIGHT*np.array(recent_vec[m]),cls)
                for name,q in refs.items():
                    if m not in q: continue
                    ref=np.array(q[m])
                    # Primary comparison = same existing 15% history hybrid against each motor.
                    scores.add(day,m,name,p,ref,cls)
                    scores.add(day,m,name+" vs pure TimesFM",pure,ref,cls)
                    # Separately ask whether adding TimesFM to each actual motor helps it.
                    scores.add(day,m,name+" + TimesFM15",(1-WEIGHT)*ref+WEIGHT*pure,ref,cls)
        # Release all observations only after the day's forecasts. No current-match price in MR history.
        for obs,v in pending:
            if models is not None: _online_update(models[2],models[3],obs)
            previous.append(obs);history.add(obs.home,obs.away,v)
            elo_update(rating,obs.home,obs.away,obs.home_goals,obs.away_goals)
    return dict(counts),scores.output()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--league",choices=LEAGUES,required=True)
    p.add_argument("--csv",type=Path,default=Path("data/matches.csv"))
    p.add_argument("--exchange",type=Path,default=Path("data/global_odds/latest/season_2627"))
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--predictions",type=Path,default=None)
    a=p.parse_args()
    rows,audit=load(a.csv,a.exchange,a.league)
    if a.predictions is None:
        counts,detail=replay(rows,a.league,TimesFMBackend(context=64))
    else:
        a.predictions.parent.mkdir(parents=True,exist_ok=True)
        with a.predictions.open("w",encoding="utf-8") as fh:
            counts,detail=replay(rows,a.league,TimesFMBackend(context=64),
                                 prediction_sink=lambda row:fh.write(json.dumps(row,allow_nan=False)+"\n"))
    report={"league":a.league,"status":"historical_replay_only","start":START,"end_exclusive":END,
            "checkpoint":CHECKPOINT,"revision":REVISION,"archive_sha256":hashlib.sha256(a.csv.read_bytes()).hexdigest(),
            "audit":audit,"counts":counts,"detail":detail,
            "exchange_sha256":hashlib.sha256((a.exchange/f"{a.league}.csv").read_bytes()).hexdigest() if (a.exchange/f"{a.league}.csv").exists() else None,
            "limitations":["No independent historical timestamp; no ROI or production approval.",
                           "Price models use Betfair preclose; history models do not use current match prices.",
                           "Initial engine uses causal local Elo, monthly fit and default fusion; not live ClubElo or archived weights.",
                           "Extended half markets use common pre-season half distribution; not native initial component half predictions.",
                           "Market Ratings uses prior quotes only. No archived pre-match availability/lineup or current xG.",
                           "Unmatched archive rows excluded, not guessed. Goal timing only highest scoring half."]}
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(report,allow_nan=False)+"\n")
    print(json.dumps({k:v for k,v in report.items() if k!="detail"},ensure_ascii=False))
    print("paired market/reference rows:",len(detail))


if __name__=="__main__":
    main()
