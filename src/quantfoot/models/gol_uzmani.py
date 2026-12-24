"""Shadow model for over 2.5, both teams scoring, and their intersection."""

from __future__ import annotations

from collections import defaultdict
from datetime import date
from functools import lru_cache
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import softmax

from quantfoot.data.arsiv import team_key
from quantfoot.data.fixture_scope import excluded, kadin_disi

ROOT = Path(__file__).resolve().parents[3]
PARAMS = ROOT / "data/calibration/gol_uzmani.json"
NAME = "Gol uzmanı v1 (gölge)"
LABELS = ("2.5 Üst", "KG Var", "2.5 Üst & KG Var")
# Rows: neither, over only (3-0 etc.), BTTS only (1-1), both.
EVENTS = np.array([[0, 0, 0], [1, 0, 0], [0, 1, 0], [1, 1, 1]], float)
WINDOWS = ((5, False), (15, False), (10, True))


def cells(probabilities):
    over, btts, joint = np.atleast_2d(probabilities).T
    out = np.column_stack((1 - over - btts + joint, over - joint, btts - joint, joint))
    if not np.isfinite(out).all() or (out < -1e-8).any():
        raise ValueError("Inconsistent goal probabilities")
    return out.clip(1e-12, 1)


def history(frame):
    """Keep dates for a point-in-time lookup. Never use a match's own final statistics."""
    result = defaultdict(list)
    cols = ["MatchDate", "Division", "HomeTeam", "AwayTeam", "FTHome", "FTAway"]
    df = kadin_disi(frame).dropna(subset=cols).drop_duplicates(cols[:4], keep=False)
    for day, league, home, away, h, a in df[cols].itertuples(index=False, name=None):
        if not (0 <= h <= 30 and 0 <= a <= 30 and int(h) == h and int(a) == a):
            continue
        day = pd.Timestamp(day).date().toordinal()
        result[league, team_key(home)].append((day, True, h, a))
        result[league, team_key(away)].append((day, False, a, h))
    return {k: sorted(v, reverse=True) for k, v in result.items()}


def form(index, league, home, away, day):
    """Shrink short samples. Keep at least one full calendar day clear of kickoff."""
    limit = day.toordinal()
    teams = []
    for name in (home, away):
        rows = []
        for d, venue, gf, ga in index.get((league, team_key(name)), ()):
            if d < limit - 240:
                break
            if d <= limit - 2:
                rows.append((venue, gf, ga))
        teams.append(rows)
    if min(map(len, teams)) < 5:
        return None
    features = []
    for size, split in WINDOWS:
        attack, defence, blank, clean = [], [], [], []
        for is_home, rows in zip((True, False), teams):
            sample = [(f, a) for v, f, a in rows if not split or v == is_home][:size]
            den = len(sample) + 5
            attack.append(sum(min(f, 5) - 1.4 for f, _ in sample) / den)
            defence.append(sum(min(a, 5) - 1.4 for _, a in sample) / den)
            blank.append(sum((f == 0) - 0.27 for f, _ in sample) / den)
            clean.append(sum((a == 0) - 0.27 for _, a in sample) / den)
        outlook = [attack[0] + defence[1], attack[1] + defence[0]]
        features.extend([sum(outlook), min(outlook), max(blank[0] + clean[1], blank[1] + clean[0])])
    return features


def design(base, gap, forms):
    """Common market inputs plus venue, scoring balance and shutout risk."""
    over, btts, both = np.asarray(base).T
    return np.column_stack((np.ones(len(over)), over - 0.5, btts - 0.5, both - 0.4, np.abs(gap), np.square(gap), forms))


def predict(base, x, weights):
    # Each specialist tilts only cells where its event occurs. Normalise once.
    return softmax(np.log(cells(base)) + (x @ weights) @ EVENTS.T, axis=1) @ EVENTS


def fit(base, x, y):
    """Regularised joint likelihood with the Kapanış forecasts as offsets."""
    from scipy.special import log_softmax

    offsets = np.log(cells(base))
    targets = (y[:, 0] + 2 * y[:, 1]).astype(int)

    def objective(flat):
        w = flat.reshape(-1, 3)
        lp = log_softmax(offsets + (x @ w) @ EVENTS.T, axis=1)
        loss = -lp[np.arange(len(y)), targets].sum() + 50 * flat.dot(flat)
        grad = x.T @ (np.exp(lp) @ EVENTS - y) + 100 * w
        return loss, grad.ravel()

    res = minimize(objective, np.zeros(x.shape[1] * 3), jac=True, method="L-BFGS-B")
    if not res.success:
        raise RuntimeError(res.message)
    return res.x.reshape(-1, 3)


@lru_cache(maxsize=1)
def _matches():
    return pd.read_csv(
        ROOT / "data/matches.csv", usecols=["MatchDate", "Division", "HomeTeam", "AwayTeam", "FTHome", "FTAway"]
    )


@lru_cache(maxsize=1)
def resources():
    model = json.loads(PARAMS.read_text(encoding="utf-8"))
    return model, history(_matches())


@lru_cache(maxsize=None)
def _havuz(league):
    """Ligin arşivdeki son bir yıllık takım adları."""
    df = _matches()
    df = df[df.Division == league]
    gun = pd.to_datetime(df.MatchDate, errors="coerce")
    df = df[gun > gun.max() - pd.Timedelta(days=365)]
    return tuple(sorted({*df.HomeTeam.dropna(), *df.AwayTeam.dropna()}))


@lru_cache(maxsize=4096)
def arsiv_adi(league, name):
    """Canlı kayıttaki borsa/ESPN adı -> matches.csv adı ("Athletic Bilbao" -> "Ath Bilbao"); yoksa ``None``."""
    from quantfoot.data.engine_archive import identify

    return identify(name, _havuz(league), league)


def forecast(league, home, away, observed, kickoff, book, neden=None):
    """No fallback probability when the training horizon, price or team is unknown.

    ``neden`` (Counter) verilirse atlanan maçın nedeni sayılır; ligi kapsam dışı olan maç sayılmaz."""
    def atla(why):
        if neden is not None:
            neden[why] += 1
        return {}

    if not all((home, away, league)) or observed >= kickoff or excluded(dict(league=league, home=home, away=away)):
        return {}
    model, index = resources()
    if observed.date() <= date.fromisoformat(model["through"]) or league not in model["leagues"]:
        return {}
    if any(k not in book for k in (*LABELS, "MS 1", "MS 2")):
        return atla("olasilik_yok")
    names = arsiv_adi(league, home), arsiv_adi(league, away)
    if not all(names) or names[0] == names[1]:
        return atla("takim_bulunamadi")
    features = form(index, league, *names, observed.date())
    if features is None:
        return atla("gecmis_yetersiz")
    base = np.array([[book[k] for k in LABELS]])
    x = design(base, [book["MS 1"] - book["MS 2"]], [features])
    p = predict(base, x, np.asarray(model["weights"]))[0]
    if not np.isfinite(p).all():
        return atla("sayisal")
    return dict(zip(LABELS, p.tolist()))


def joint_rank(base, shadow):
    """Lower score after taking the larger estimate for each disjoint failure.

    This is a ranking criterion, not a calibrated probability. The two forecasts
    share inputs and their agreement is not independent evidence.
    """
    first, second = cells(base), cells(shadow)
    if first.shape != second.shape:
        raise ValueError("Forecast pools must match")
    return 1 - np.maximum(first[:, :3], second[:, :3]).sum(axis=1)
