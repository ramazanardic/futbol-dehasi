"""Does the confirmed starting XI add information to Pinnacle's opening or closing prices?

Research script (no effect on forecasts). It downloads ESPN starting XIs for the big five leagues,
computes per-team rotation features from earlier matches only, joins them to ``data/matches.csv``
and asks two questions on seasons it was not fitted on:

1. 1X2: does a shift by "regulars missing", "XI regularity" and "new goalkeeper" improve the
   RPS of the opening and of the closing price?
2. Goals: how much does each missing regular, by position group, move the goal rate implied by
   the price (opening 1X2 + over/under 2.5)?

Usage::

    python scripts/ilk11_piyasa_testi.py                # fetch (cached) + analyse
    python scripts/ilk11_piyasa_testi.py --no-fetch     # analyse cached XIs only

Writes ``reports/research/ilk11_piyasa.json``. ESPN responses are cached under
``data/cache/espn_ilk11/`` (git-ignored); only the starters' ids and positions are kept.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict, deque
import concurrent.futures as cf
import datetime as dt
import json
from pathlib import Path
import sys
import time

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.stats import poisson

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.models.market_ratings import implied_goal_rates  # noqa: E402

ESPN = "https://site.api.espn.com/apis/site/v2/sports/soccer"
LEAGUES = {"eng.1": "E0", "esp.1": "SP1", "ger.1": "D1", "ita.1": "I1", "fra.1": "F1"}
CACHE = ROOT / "data" / "cache" / "espn_ilk11"
OUT = ROOT / "reports" / "research" / "ilk11_piyasa.json"
WINDOW = 10          # earlier league matches that define a "regular"
DECAY = 0.85         # weight of a match one step further back
REGULAR = 0.5        # weighted start share from which a player counts as a regular
SPLIT = "2022-07-01"  # fit before, evaluate from
GROUPS = ("GK", "DEF", "MID", "FWD")
OPEN_1X2, CLOSE_1X2 = ["PSHome", "PSDraw", "PSAway"], ["PSCHome", "PSCDraw", "PSCAway"]
OPEN_OU, CLOSE_OU = ["PSOver25", "PSUnder25"], ["PSCOver25", "PSCUnder25"]


# --------------------------------------------------------------------------- fetch
def _get(session, url: str, tries: int = 4):
    import requests

    for i in range(tries):
        try:
            r = session.get(url, timeout=20)
            if r.status_code == 200:
                return r.json()
        except (requests.RequestException, ValueError):
            pass
        time.sleep(1.5 * (i + 1))
    return None


def fetch(league: str, start: dt.date, end: dt.date, workers: int = 8) -> Path:
    """Cache completed matches and both starting XIs of one league as JSON lines."""
    import requests

    CACHE.mkdir(parents=True, exist_ok=True)
    session = requests.Session()
    out = CACHE / f"{league}.jsonl"
    done = {json.loads(line)["id"] for line in out.open()} if out.exists() else set()
    days = [start + dt.timedelta(days=i) for i in range((end - start).days)]
    events: dict[str, dict] = {}
    with cf.ThreadPoolExecutor(workers) as ex:  # the scoreboard serves one day per request
        for board in ex.map(lambda d: _get(session, f"{ESPN}/{league}/scoreboard?dates={d:%Y%m%d}"), days):
            for ev in (board or {}).get("events", []):
                comp = ev["competitions"][0]
                if ev["id"] in done or not comp.get("status", {}).get("type", {}).get("completed"):
                    continue
                t = {x["homeAway"]: x for x in comp["competitors"]}
                events[ev["id"]] = {"id": ev["id"], "date": ev["date"],
                                    "home": t["home"]["team"]["displayName"], "away": t["away"]["team"]["displayName"],
                                    "hid": t["home"]["team"]["id"], "aid": t["away"]["team"]["id"],
                                    "hg": t["home"].get("score"), "ag": t["away"].get("score")}

    def lineup(ev: dict) -> dict | None:
        summary = _get(session, f"{ESPN}/{league}/summary?event={ev['id']}")
        rec = dict(ev)
        for team in (summary or {}).get("rosters", []):
            rec[team.get("homeAway") + "_xi"] = [[p["athlete"]["id"], (p.get("position") or {}).get("abbreviation", "")]
                                                 for p in team.get("roster", []) if p.get("starter")]
        return rec if len(rec.get("home_xi", [])) == 11 and len(rec.get("away_xi", [])) == 11 else None

    with out.open("a") as fh, cf.ThreadPoolExecutor(workers) as ex:
        for rec in ex.map(lineup, events.values()):
            if rec:
                fh.write(json.dumps(rec) + "\n")
    return out


# --------------------------------------------------------------------------- features
def position_group(abbr: str) -> str:
    p = (abbr or "").upper()
    if p in ("G", "GK"):
        return "GK"
    if p.startswith(("CD", "LB", "RB", "LWB", "RWB", "SW", "D")) and not p.startswith("DM"):
        return "DEF"
    if p.startswith(("F", "CF", "LW", "RW", "ST", "S")):
        return "FWD"
    return "MID"


def rotation_features(records: list[dict]) -> list[dict]:
    """Per-match features from each team's previous ``WINDOW`` XIs only (no look-ahead)."""
    history: dict[str, deque] = defaultdict(lambda: deque(maxlen=WINDOW))
    positions: dict[str, Counter] = defaultdict(Counter)
    out = []
    for rec in sorted(records, key=lambda r: r["date"]):
        feats: dict[str, float] = {}
        for side, team in (("home", rec["hid"]), ("away", rec["aid"])):
            past = history[team]
            xi = {pid for pid, _ in rec[side + "_xi"]}
            gk = next((pid for pid, pos in rec[side + "_xi"] if position_group(pos) == "GK"), None)
            if len(past) >= 5:
                w = DECAY ** np.arange(len(past) - 1, -1, -1.0)
                w /= w.sum()
                share: dict[str, float] = defaultdict(float)
                for wi, (starters, _) in zip(w, past):
                    for pid in starters:
                        share[pid] += wi
                core = sum(sorted(share.values(), reverse=True)[:11])
                missing = {g: 0.0 for g in GROUPS}
                for pid, v in share.items():
                    if pid not in xi and v >= REGULAR:
                        missing[positions[pid].most_common(1)[0][0]] += v
                feats[side + "_missing"] = sum(missing.values())
                feats[side + "_xi_reg"] = sum(share.get(pid, 0.0) for pid in xi) / max(core, 1e-9)
                feats[side + "_gk_change"] = float(gk is not None and past[-1][1] not in (None, gk) and share.get(gk, 0) < REGULAR)
                for g in GROUPS:
                    feats[f"{side}_miss_{g}"] = missing[g]
            past.append((xi, gk))
            for pid, pos in rec[side + "_xi"]:
                positions[pid][position_group(pos)] += 1
        if len(feats) == 14:
            out.append({**rec, **feats})
    return out


def _half_score(row) -> tuple[int | None, int | None]:
    try:
        raw = (row.get("HTHome"), row.get("HTAway"))
        result = tuple(int(x) for x in raw)
        if all(x == n and 0 <= n <= ft for x, n, ft in zip(raw, result, (row.FTHome, row.FTAway))):
            return result
    except (TypeError, ValueError, OverflowError):
        pass
    return None, None


def join_prices(feats: list[dict], matches: pd.DataFrame, division: str) -> list[dict]:
    """Match ESPN rows to football-data rows by date (±1 day), score and team-name similarity."""
    from quantfoot.data.fixture_identity import fixture_similarity

    md = matches[matches.Division == division]
    dates = pd.to_datetime(md.MatchDate)
    rows = []
    for rec in feats:
        try:
            hg, ag = int(rec["hg"]), int(rec["ag"])
        except (TypeError, ValueError):
            continue
        day = pd.Timestamp(rec["date"][:10])
        cand = md[(abs(dates - day) <= pd.Timedelta(days=1)) & (md.FTHome == hg) & (md.FTAway == ag)]
        if cand.empty:
            continue
        ranked = sorted(
            ((min(fixture_similarity(rec["home"], h), fixture_similarity(rec["away"], a)), i)
             for i, (h, a) in enumerate(zip(cand.HomeTeam, cand.AwayTeam))
             if isinstance(h, str) and isinstance(a, str)),
            reverse=True,
        )
        if not ranked or ranked[0][0] < .84 or (len(ranked) > 1 and ranked[0][0] - ranked[1][0] < .04):
            continue
        row = cand.iloc[ranked[0][1]]
        hth, hta = _half_score(row)
        rows.append({**{k: v for k, v in rec.items() if k.startswith(("home_", "away_")) and not k.endswith("_xi")},
                     "date": row.MatchDate, "div": division, "res": row.FTResult, "hg": row.FTHome, "ag": row.FTAway,
                     "hth": hth, "hta": hta,
                     **{c: row[c] for c in OPEN_1X2 + CLOSE_1X2 + OPEN_OU + CLOSE_OU}})
    return rows


# --------------------------------------------------------------------------- analysis
def fair(odds: np.ndarray) -> np.ndarray:
    p = 1.0 / odds
    return p / p.sum(axis=1, keepdims=True)


def rps(p: np.ndarray, y: np.ndarray) -> np.ndarray:
    cum = np.cumsum(p, 1)[:, :2]
    obs = np.cumsum(np.eye(3)[y], 1)[:, :2]
    return ((cum - obs) ** 2).sum(1) / 2


def _ci(v: np.ndarray, rng) -> list[float]:
    boot = [v[rng.integers(0, len(v), len(v))].mean() for _ in range(2000)]
    return [round(float(x), 5) for x in np.percentile(boot, [2.5, 97.5])]


def shift_1x2(base: np.ndarray, X: np.ndarray, beta: np.ndarray) -> np.ndarray:
    s = X @ beta
    logit = np.log(base) + np.stack([s, np.zeros_like(s), -s], 1)
    p = np.exp(logit - logit.max(1, keepdims=True))
    return p / p.sum(1, keepdims=True)


def test_1x2(df: pd.DataFrame, cols: list[str], rng) -> dict:
    X = np.column_stack([df.away_missing - df.home_missing, df.home_xi_reg - df.away_xi_reg,
                         df.away_gk_change - df.home_gk_change])
    y = df.res.map({"H": 0, "D": 1, "A": 2}).to_numpy()
    tr = (df.date < SPLIT).to_numpy()
    base = fair(df[cols].to_numpy(float))

    def nll(b):
        p = shift_1x2(base[tr], X[tr], b)
        return -np.log(p[np.arange(tr.sum()), y[tr]]).mean() + 1e-3 * (b ** 2).sum()

    beta = minimize(nll, np.zeros(3), method="L-BFGS-B").x
    d = rps(shift_1x2(base[~tr], X[~tr], beta), y[~tr]) - rps(base[~tr], y[~tr])
    return {"n_test": int((~tr).sum()), "rps_price": round(float(rps(base[~tr], y[~tr]).mean()), 5),
            "rps_delta": round(float(d.mean()), 5), "ci95": _ci(d, rng),
            "beta": dict(zip(["regulars_missing", "xi_regularity", "new_goalkeeper"], np.round(beta, 4).tolist()))}


def test_goals(df: pd.DataFrame, x12: list[str], ou: list[str], rng) -> dict:
    p1, po = fair(df[x12].to_numpy(float)), fair(df[ou].to_numpy(float))
    lh, la = implied_goal_rates(p1[:, 0], p1[:, 2], po[:, 0])
    own = lambda side: [df[f"{side}_miss_{g}"] for g in GROUPS]  # noqa: E731
    Xh, Xa = np.column_stack(own("home") + own("away")), np.column_stack(own("away") + own("home"))
    gh, ga = df.hg.to_numpy(float), df.ag.to_numpy(float)
    tr = (df.date < SPLIT).to_numpy()

    def nll(b, m):
        mh, ma = np.log(lh[m]) + Xh[m] @ b, np.log(la[m]) + Xa[m] @ b
        return (np.exp(mh) - gh[m] * mh).sum() + (np.exp(ma) - ga[m] * ma).sum() + (b ** 2).sum()

    beta = minimize(nll, np.zeros(8), args=(tr,), method="L-BFGS-B").x
    full = minimize(nll, np.zeros(8), args=(np.ones_like(tr),), method="L-BFGS-B").x
    mu_h, mu_a = lh * np.exp(Xh @ full), la * np.exp(Xa @ full)
    se = np.sqrt(np.diag(np.linalg.inv((Xh * mu_h[:, None]).T @ Xh + (Xa * mu_a[:, None]).T @ Xa)))
    te = ~tr
    ll = lambda a, b: poisson.logpmf(gh[te], a) + poisson.logpmf(ga[te], b)  # noqa: E731
    d = ll(lh[te] * np.exp(Xh[te] @ beta), la[te] * np.exp(Xa[te] @ beta)) - ll(lh[te], la[te])
    names = [f"own_{g}" for g in GROUPS] + [f"opp_{g}" for g in GROUPS]
    return {"n_test": int(te.sum()), "goal_loglik_delta": round(float(d.mean()), 5), "ci95": _ci(d, rng),
            "pct_goal_rate_per_missing_regular": {n: [round(100 * float(np.expm1(v)), 1), round(100 * float(s), 1)]
                                                  for n, v, s in zip(names, full, se)}}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--no-fetch", action="store_true")
    ap.add_argument("--start", default="2019-08-01")
    ap.add_argument("--end", default="2025-06-15")
    args = ap.parse_args()
    matches = pd.read_csv(ROOT / "data" / "matches.csv", low_memory=False)
    rows = []
    for league, division in LEAGUES.items():
        path = CACHE / f"{league}.jsonl"
        if not args.no_fetch:
            path = fetch(league, dt.date.fromisoformat(args.start), dt.date.fromisoformat(args.end))
        if not path.exists():
            continue
        rows += join_prices(rotation_features([json.loads(line) for line in path.open()]), matches, division)
    df = pd.DataFrame(rows)
    rng = np.random.default_rng(0)
    result = {"matches": len(df), "leagues": sorted(df["div"].unique().tolist()), "split": SPLIT}
    for label, x12, ou in (("opening", OPEN_1X2, OPEN_OU), ("closing", CLOSE_1X2, CLOSE_OU)):
        sub = df.dropna(subset=x12 + ou)
        result[label] = {"1x2": test_1x2(sub, x12, rng), "goals": test_goals(sub, x12, ou, rng)}
    both = df.dropna(subset=OPEN_1X2 + CLOSE_1X2)
    move = np.log(fair(both[CLOSE_1X2].to_numpy(float))[:, 0] / fair(both[OPEN_1X2].to_numpy(float))[:, 0])
    result["corr_open_to_close_move_vs_missing_diff"] = round(float(np.corrcoef(move, both.away_missing - both.home_missing)[0, 1]), 3)
    OUT.write_text(json.dumps(result, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=1))


if __name__ == "__main__":
    main()
