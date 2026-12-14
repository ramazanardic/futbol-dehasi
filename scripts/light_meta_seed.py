"""Lightweight LongMean challenger: fixed seed policy and outcome-free prematch forecasts.

Research-only. The live-state monthly fit is anchored to calendar month, rather
than to the first retrospectively eligible fixture. This is a new forward
implementation, not a claim of exact historical V3 parity.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import replace
from datetime import date
from hashlib import sha256
import json
from pathlib import Path
from statistics import fmean

import numpy as np

from season2627_all_motor_replay import (
    load, grid, project, fit_half, elo_update, values, History, km, ym,
    MatchObservation, HybridXGDixonColes, BivariatePoissonModel,
    DynamicGASPoissonModel, PiRatingsModel, MarketRatingsModel, market_coverage,
    _online_update, MatchForecastInput, predict_match, probability_vectors,
)
from season2627_weighted_meta import LEAGUES, BASE, names_for, learn, read_rows

PROTOCOL="light-meta-seed-v1"
SOURCE_RUN=49288233250
HISTORY_END="2026-12-14"
NAMES=names_for("stat","LongMean")


def canonical(obj):
    return (json.dumps(obj,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n").encode()


def validate_weights(w):
    w=np.asarray(w,float)
    if w.shape!=(len(NAMES),) or not np.isfinite(w).all() or (w<0).any() or not np.isclose(w.sum(),1,atol=1e-9):
        raise ValueError("Invalid weights")
    if w[0]<.70-1e-7 or w[-1]>.15+1e-7:
        raise ValueError("Weight cap violated")
    return w/w.sum()


def seed(root):
    rows=read_rows(root)
    if len(rows)!=2321:
        raise ValueError("Frozen source must have 2321 matches")
    files=sorted(root.glob("*-predictions.jsonl"))
    g,local=learn(rows,"stat","LongMean")
    return dict(protocol=PROTOCOL,source_run=SOURCE_RUN,history_end_exclusive=HISTORY_END,
                training_n=len(rows),names=list(NAMES),global_weights=validate_weights(g).tolist(),
                league_weights={lg:validate_weights(w).tolist() for lg,w in sorted(local.items())},
                source_sha256={p.name:sha256(p.read_bytes()).hexdigest() for p in files},
                update_rule="fixed_seed_only",model_refit="calendar_month_anchor_prior_days_only")


def policy_weights(policy,league):
    if (policy.get("protocol")!=PROTOCOL or policy.get("names")!=list(NAMES)
            or policy.get("update_rule")!="fixed_seed_only"):
        raise ValueError("Incompatible frozen seed")
    if league not in LEAGUES:
        raise ValueError("Out of scope league")
    return validate_weights(policy["league_weights"].get(league,policy["global_weights"]))


def mean_rates(series):
    if series is None:
        raise ValueError("Insufficient venue history")
    means=[fmean(s) for s in series]
    return [float(np.clip((means[i]+means[i+1])/2,.02,4.)) for i in (0,2)]


class State:
    def __init__(self,rows,league,cutoff):
        if league not in LEAGUES or any(k[0]>=cutoff for k in rows):
            raise ValueError("History must precede record day")
        self.league=league
        self.cutoff=cutoff
        self.history=History()
        self.rating=defaultdict(lambda:1500.)
        self.names=set()
        price_grids={}
        quotes=[k for k in sorted(rows) if rows[k]["_price"] is not None]
        for i in range(0,len(quotes),256):
            batch=quotes[i:i+256]
            odds=np.array([rows[k]["_price"] for k in batch])
            p=km.devig_power_batch(odds[:,:3])
            ou=km.devig_power_batch(odds[:,3:])[:,0]
            price_grids.update(zip(batch,km.score_grid_from_market(p,ou)))
        self.prm=fit_half(rows,price_grids,league)
        self.table=self.prm.table(league)
        previous=[]
        subsequent=[]
        anchor=cutoff[:7]+"-01"
        for k,r in sorted(rows.items()):
            day,h,a=k
            obs=MatchObservation(h,a,float(r["FTHome"]),float(r["FTAway"]),date.fromisoformat(day))
            g=price_grids.get(k)
            if g is not None:
                x,y=np.indices(g.shape)
                obs=replace(obs,market_home_rate=float((g*x).sum()),market_away_rate=float((g*y).sum()))
            (previous if day<anchor else subsequent).append(obs)
            self.history.add(h,a,values(r))
            elo_update(self.rating,h,a,obs.home_goals,obs.away_goals)
            self.names.update((h,a))
        if len(previous)<100:
            raise ValueError("Insufficient model fit history")
        asof=previous[-1].date
        self.models=(HybridXGDixonColes().fit(previous,as_of=asof),
                     BivariatePoissonModel().fit(previous,as_of=asof,iterations=22),
                     DynamicGASPoissonModel().fit(previous,as_of=asof),
                     PiRatingsModel().fit(previous,as_of=asof),
                     MarketRatingsModel().fit(previous,as_of=asof) if market_coverage(previous)>=.30 else None)
        for obs in subsequent:
            _online_update(self.models[2],self.models[3],obs)
        self.training_n=len(previous)+len(subsequent)
        self.last_history=max(k[0] for k in rows)

    def predict(self,home,away,kickoff_day,policy):
        if home==away or not {home,away}<=self.names or kickoff_day<self.cutoff:
            raise ValueError("Unknown teams or past forecast")
        first=mean_rates(self.history.series(home,away,"h1"))
        second=mean_rates(self.history.series(home,away,"h2"))
        dc,bp,gas,pi,mr=self.models
        md=date.fromisoformat(kickoff_day)
        refs={"Dixon-Coles":project(dc.predict(home,away)["matrix"],self.table),
              "Bivariate Poisson":project(bp.predict_match(home,away)["matrix"],self.table),
              "GAS-Poisson":project(gas.predict_match(home,away,match_date=md)["matrix"],self.table),
              "Pi Ratings":project(pi.predict_match(home,away)["matrix"],self.table)}
        native=predict_match(MatchForecastInput(home,away,self.league,match_date=md,
                            home_elo=self.rating[home],away_elo=self.rating[away]),
                            dc_model=dc,bp_model=bp,gas_model=gas,pi_model=pi,mr_model=mr,
                            include_score_matrix=True,skip_legacy_htft=True)["markets"]
        stat=grid(native["matrix"])
        refs["Ilk Motor (replay)"]=project(stat,self.table)
        baseline=project(ym.apply_score_factors(stat,self.prm.score_factors),self.table)
        refs[BASE["stat"]]=baseline
        refs["Market Ratings"]=project(mr.predict_match(home,away)["matrix"],self.table) if mr is not None else baseline
        refs["LongMean"]=probability_vectors(first+second,"goals")
        w=policy_weights(policy,self.league)
        candidate={}
        for m,p in baseline.items():
            vectors=np.stack([np.asarray(refs[n][m],float) for n in NAMES])
            if not np.isfinite(vectors).all() or (vectors<0).any() or not np.allclose(vectors.sum(axis=1),1,atol=1e-7):
                raise ValueError("Invalid component distribution")
            q=w@vectors
            candidate[m]=(q/q.sum()).tolist()
        control={m:(.85*np.asarray(p,float)+.15*np.asarray(refs["LongMean"][m],float)).tolist()
                 for m,p in baseline.items()}
        return dict(baseline=baseline,candidate=candidate,control=control,weights=w.tolist(),
                    market_ratings_available=mr is not None)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    args=p.parse_args()
    policy=seed(args.input)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_bytes(canonical(policy))
    print(json.dumps({"policy_sha256":sha256(args.output.read_bytes()).hexdigest(),
                     "training_n":policy["training_n"],"global_weights":dict(zip(NAMES,policy["global_weights"])),
                     "local_leagues":len(policy["league_weights"])}))


if __name__=="__main__":
    main()
