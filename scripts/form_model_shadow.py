"""Price-free chronological shadow test of the archive form-rate component.

Existing local men's results only. No external downloads, production calibration,
price selection, or claims about the full predictor. Select a single configuration
on 2024/25 and 2025/26, then report fixed 2026/27 holdout through Dec 13.
"""
from __future__ import annotations

import argparse
from collections import defaultdict, deque
from pathlib import Path
import json
import sys

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from quantfoot.data.engine_archive import rates
from quantfoot.data.fixture_scope import is_women_match
from quantfoot.models.kapanis_motoru import _grid, DEFAULT_RHO

# Explicit male senior professional league codes. No guessed leagues.
CODES = set("E0 E1 E2 E3 EC SC0 SC1 SC2 SC3 D1 D2 I1 I2 SP1 SP2 F1 F2 N1 B1 P1 T1 G1".split())
COLS = ["Division", "MatchDate", "HomeTeam", "AwayTeam", "FTHome", "FTAway"]
KEYS = COLS[:4]
CONFIGS = {
    "baseline": (25, 180, 6),
    "short_90": (25, 90, 6),
    "long_360": (25, 360, 6),
    "recent_12": (12, 180, 6),
    "history_40": (40, 180, 6),
    "shrink_3": (25, 180, 3),
    "shrink_12": (25, 180, 12),
    "short_strong_shrink": (12, 90, 12),
}


def form_rates(hg, ag, lg, day, config):
    n, decay, shrink = config
    games = [g for g in lg if g[0] < day][-400:]
    if not games:
        return None
    h, a = np.mean([g[1:] for g in games], axis=0)
    avg = max(.7, (h + a) / 2)
    def form(history):
        recent = [g for g in history if g[0] < day][-n:]
        if len(recent) < 4:
            return None
        weights = np.exp([-((day-g[0]).days)/decay for g in recent])
        gf, ga = np.average([g[1:] for g in recent], axis=0, weights=weights)
        count = len(recent)
        return (gf*count+shrink*avg)/(count+shrink), (ga*count+shrink*avg)/(count+shrink)
    home, away = form(hg), form(ag)
    if home is None or away is None:
        return None
    return (min(4.2, max(.2, h*home[0]*away[1]/avg**2)),
            min(4.2, max(.2, a*away[0]*home[1]/avg**2)))


def clean(raw):
    d = raw.copy()
    d = d.dropna(subset=COLS)
    for c in ("FTHome", "FTAway"):
        d[c] = pd.to_numeric(d[c], errors="coerce")
    d = d.dropna(subset=["FTHome", "FTAway"])
    d = d[np.isfinite(d.FTHome) & np.isfinite(d.FTAway)
          & (d.FTHome >= 0) & (d.FTAway >= 0)
          & (d.FTHome % 1 == 0) & (d.FTAway % 1 == 0)]
    d = d[d.Division.isin(CODES)].copy()
    d = d[~np.array([is_women_match(div, h, a) for div,h,a in zip(d.Division,d.HomeTeam,d.AwayTeam)], dtype=bool)]
    d = d[d.HomeTeam != d.AwayTeam]
    d = d.drop_duplicates(COLS)
    d = d[~d.duplicated(KEYS, keep=False)].copy()
    # Quarantine both fixtures when a named team has two same-day appearances.
    appearances = pd.concat([d[["Division","MatchDate","HomeTeam"]].rename(columns={"HomeTeam":"Team"}),
                             d[["Division","MatchDate","AwayTeam"]].rename(columns={"AwayTeam":"Team"})])
    bad = set(map(tuple, appearances[appearances.duplicated(keep=False)].to_numpy()))
    d = d[[((div,day,h) not in bad and (div,day,a) not in bad)
           for div,day,h,a in d[KEYS].itertuples(index=False,name=None)]].copy()
    return d.sort_values(KEYS).reset_index(drop=True)


def load(data_root=ROOT, end="2026-12-14"):
    history = pd.read_csv(data_root/"data/matches.csv", usecols=COLS, low_memory=False)
    history["MatchDate"] = pd.to_datetime(history.MatchDate, errors="coerce")
    history = history[(history.MatchDate >= "2020-01-01") & (history.MatchDate < "2026-07-01")]
    parts = [history]
    rename = dict(Div="Division", Date="MatchDate", FTHG="FTHome", FTAG="FTAway")
    for path in sorted((data_root/"data/global_odds/latest/season_2627").glob("*.csv")):
        d = pd.read_csv(path, encoding_errors="replace", low_memory=False).rename(columns=rename)
        if not set(COLS).issubset(d):
            continue
        d = d[COLS].copy()
        d["MatchDate"] = pd.to_datetime(d.MatchDate, dayfirst=True, format="mixed", errors="coerce")
        parts.append(d[(d.MatchDate >= "2026-07-01") & (d.MatchDate < end)])
    raw = pd.concat(parts, ignore_index=True)
    d = clean(raw)
    d["season"] = d.MatchDate.dt.year - (d.MatchDate.dt.month < 7)
    assert {2024,2025,2026}.issubset(set(d.season))
    return d, len(raw)


def replay(df):
    rows = []
    for div, part in df.groupby("Division"):
        league = deque(maxlen=400)
        teams = defaultdict(lambda: deque(maxlen=40))
        for stamp, games in part.groupby("MatchDate", sort=True):
            day = stamp.date()
            for x in games.itertuples():
                if x.season < 2024:
                    continue
                home, away = teams[x.HomeTeam], teams[x.AwayTeam]
                pred = {name: form_rates(home, away, league, day, cfg) for name,cfg in CONFIGS.items()}
                if any(v is None for v in pred.values()):
                    continue
                reference = rates(home, away, league, day)
                assert reference is not None and np.allclose(pred["baseline"], reference, atol=1e-10, rtol=1e-10)
                rows.append((x.Index,pred))
            for x in games.itertuples():
                league.append((day,x.FTHome,x.FTAway))
                teams[x.HomeTeam].append((day,x.FTHome,x.FTAway))
                teams[x.AwayTeam].append((day,x.FTAway,x.FTHome))
    return rows


def measure(d, means):
    g = _grid(means[:,0], means[:,1], DEFAULT_RHO)
    assert np.isfinite(g).all() and (g >= 0).all() and np.allclose(g.sum(axis=(1,2)), 1)
    h,a = np.indices(g.shape[1:])
    outcome = 1-np.sign(d.FTHome.to_numpy()-d.FTAway.to_numpy()).astype(int)
    p = np.stack([g[:,h>a].sum(1),g[:,h==a].sum(1),g[:,h<a].sum(1)],axis=1)
    y = np.eye(3)[outcome]
    result = {"MS": (-np.log(np.clip(p[np.arange(len(d)),outcome],1e-12,1)), ((p-y)**2).sum(1))}
    total = d.FTHome.to_numpy()+d.FTAway.to_numpy()
    for name, mask, target in [
        ("O0.5", h+a>=1, total>=1), ("O1.5",h+a>=2,total>=2),
        ("O2.5",h+a>=3,total>=3), ("O3.5",h+a>=4,total>=4),
        ("O4.5",h+a>=5,total>=5), ("O5.5",h+a>=6,total>=6),
        ("BTTS",(h>0)&(a>0),(d.FTHome.to_numpy()>0)&(d.FTAway.to_numpy()>0)),
        ("HomeO1.5",h>=2,d.FTHome.to_numpy()>=2),("AwayO1.5",a>=2,d.FTAway.to_numpy()>=2),
    ]:
        q = g[:,mask].sum(1)
        q = np.clip(q,1e-12,1-1e-12)
        result[name] = (-np.where(target,np.log(q),np.log1p(-q)),(q-target)**2)
    return result


def weekly_interval(delta, dates):
    frame = pd.DataFrame({"d":delta,"week":dates.dt.to_period("W-SUN").astype(str).to_numpy()})
    blocks = frame.groupby("week").d.agg(["sum","size"]).to_numpy()
    if len(blocks) < 12:
        return None
    rng = np.random.default_rng(20261214)
    ix = rng.integers(0,len(blocks),size=(5000,len(blocks)))
    samples = blocks[ix].sum(axis=1)
    return [float(v) for v in np.quantile(samples[:,0]/samples[:,1],[.025,.975])]


def run():
    df, raw = load()
    rows = replay(df)
    d = df.loc[[i for i,_ in rows]].reset_index(drop=True)
    val = d.season.isin([2024,2025]).to_numpy()
    test = (d.season == 2026).to_numpy()
    assert val.sum() > 1000 and test.sum() > 500
    results = {}
    for name in CONFIGS:
        means = np.asarray([p[name] for _,p in rows])
        results[name] = measure(d,means)
    def objective(name, mask):
        return float(np.mean([results[name][k][0][mask].mean() for k in ("MS","O2.5","BTTS")]))
    validation = {name:objective(name,val) for name in CONFIGS}
    chosen = min(CONFIGS,key=lambda name: (validation[name],name))
    # Holdout metrics only for baseline and the single validation-selected candidate.
    report = {}
    for family in results["baseline"]:
        bll,bb = results["baseline"][family]
        cll,cb = results[chosen][family]
        delta = (cll-bll)[test]
        report[family] = {
            "baseline_logloss":float(bll[test].mean()), "candidate_logloss":float(cll[test].mean()),
            "delta_logloss":float(delta.mean()),
            "baseline_brier":float(bb[test].mean()), "candidate_brier":float(cb[test].mean()),
            "weekly_95_ci_logloss_delta":weekly_interval(delta,d.loc[test,"MatchDate"]),
        }
    return {"scope":"price-free archive form rates; not complete first engine; no current Elo, odds or HT requirement",
            "raw_source_rows":raw,"clean_rows":len(df),"common_validation_matches":int(val.sum()),
            "common_holdout_matches":int(test.sum()),
            "holdout_leagues":{str(k):int(v) for k,v in d.loc[test].Division.value_counts().items()},
            "validation_objective_logloss":validation,"selected_config":chosen,"config":CONFIGS[chosen],
            "holdout_objective_baseline":objective("baseline",test),
            "holdout_objective_candidate":objective(chosen,test),"holdout":report,
            "limitations":"Retrospective chronological holdout, not prospective blind forecasts. Exact provider names only; not all leagues. Weekly intervals exploratory, no multiple-comparison correction. No automatic promotion."}


def prospective(data_root, data_sha):
    """Pre-match snapshot from already collected fixtures, never a historical replay."""
    import datetime as dt
    from zoneinfo import ZoneInfo

    now = dt.datetime.now(dt.timezone.utc)
    london = ZoneInfo("Europe/London")
    cutoff = now.astimezone(london).date()
    assert cutoff >= dt.date(2026, 12, 14)
    df, _ = load(data_root, end=cutoff.isoformat())
    assert (df.MatchDate.dt.date < cutoff).all()
    fixtures = pd.read_csv(data_root/"data/global_odds/latest/fixtures.csv",
                           usecols=["Div","Date","Time","HomeTeam","AwayTeam"], dtype=str).dropna()
    fixtures = fixtures.drop_duplicates()
    fixtures = fixtures[fixtures.Div.isin(CODES)]
    rows = []
    rejected = defaultdict(int)
    for f in fixtures.itertuples(index=False):
        if is_women_match(f.Div, f.HomeTeam, f.AwayTeam) or f.HomeTeam == f.AwayTeam:
            rejected["scope"] += 1
            continue
        try:
            naive = dt.datetime.strptime(f"{f.Date} {f.Time}", "%d/%m/%Y %H:%M")
        except ValueError:
            try:
                naive = dt.datetime.strptime(f"{f.Date} {f.Time}", "%d/%m/%y %H:%M")
            except ValueError:
                rejected["bad_time"] += 1
                continue
        local = naive.replace(tzinfo=london)
        if local.utcoffset() != local.replace(fold=1).utcoffset():
            rejected["ambiguous_time"] += 1
            continue
        kickoff = local.astimezone(dt.timezone.utc)
        if not now+dt.timedelta(minutes=15) < kickoff <= now+dt.timedelta(days=7):
            rejected["outside_future_window"] += 1
            continue
        rows.append((f.Div,f.HomeTeam,f.AwayTeam,kickoff))
    counts = defaultdict(int)
    for div,h,a,kickoff in rows:
        for team in (h,a):
            counts[(div,team,kickoff.astimezone(london).date())] += 1
    predictions = []
    for div,h,a,kickoff in rows:
        day = kickoff.astimezone(london).date()
        if any(counts[(div,t,day)] != 1 for t in (h,a)):
            rejected["ambiguous_fixture"] += 1
            continue
        league = df[df.Division == div].sort_values("MatchDate")
        lg = [(x.MatchDate.date(), x.FTHome,x.FTAway) for x in league.itertuples()]
        def history(team):
            return [(x.MatchDate.date(),x.FTHome,x.FTAway) if x.HomeTeam == team
                    else (x.MatchDate.date(),x.FTAway,x.FTHome)
                    for x in league[(league.HomeTeam == team)|(league.AwayTeam == team)].itertuples()]
        hg, ag = history(h), history(a)
        if min(len(hg),len(ag)) < 4 or any((cutoff-t[-1][0]).days > 90 for t in (hg,ag)):
            rejected["missing_or_stale_team_history"] += 1
            continue
        # Candidate frozen before this batch; no validation or outcome-based selection here.
        params = {"baseline": CONFIGS["baseline"], "candidate": (25,180,12)}
        grids = {}
        for name,cfg in params.items():
            mu = form_rates(hg,ag,lg,day,cfg)
            assert mu is not None
            grid = _grid(np.array([mu[0]]),np.array([mu[1]]),DEFAULT_RHO)[0]
            assert np.isfinite(grid).all() and (grid >= 0).all() and np.isclose(grid.sum(),1)
            grids[name] = {"means":list(map(float,mu)), "score_grid":grid.tolist()}
        predictions.append({"division":div,"home":h,"away":a,"kickoff_utc":kickoff.isoformat(),
                            "fixture_date":day.isoformat(),"models":grids})
    published = dt.datetime.now(dt.timezone.utc)
    assert all(dt.datetime.fromisoformat(r["kickoff_utc"]) > published for r in predictions)
    return {"kind":"prospective_shadow_v1","captured_utc":now.isoformat(),"generated_utc":published.isoformat(),
            "data_commit":data_sha,"history_end_exclusive":cutoff.isoformat(),"candidate_config":[25,180,12],
            "baseline_config":[25,180,6],"predictions":predictions,"rejected":dict(rejected),
            "limitations":"Existing fixture snapshot only, exact names, no odds inputs. No outcomes or performance claim. Future fixture postponements and identity conflicts must be excluded during settlement."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--prospective-root", type=Path)
    parser.add_argument("--data-sha")
    args = parser.parse_args()
    if args.prospective_root and not args.data_sha:
        parser.error("--data-sha required for prospective snapshot")
    result = prospective(args.prospective_root, args.data_sha) if args.prospective_root else run()
    args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8")
    if args.prospective_root:
        print("FORM_PROSPECTIVE_SUMMARY "+json.dumps({k:v for k,v in result.items() if k!="predictions"} | {"predictions":len(result["predictions"])},ensure_ascii=False))
    else:
        print("FORM_SHADOW_RESULT "+json.dumps(result,ensure_ascii=False))
