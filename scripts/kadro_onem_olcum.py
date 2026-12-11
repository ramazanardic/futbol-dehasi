"""Eksik oyuncunun önemi (piyasa değeri + süre + mevki) fiyata bir şey katıyor mu? Araştırma, tahmini değiştirmez.

Veri: transfermarkt-datasets (github.com/dcaribou/transfermarkt-datasets, CC0) hazır CSV'leri; maç, ilk 11, oyuncu
süreleri ve tarihli piyasa değerleri. Ham dosyalar ``data/cache/tm_datasets/`` altında önbelleğe alınır (git'e girmez).
Fiyatlar ``data/matches.csv`` (Pinnacle erken ``PS*`` ve kapanış ``PSC*``).

Sorular (2021-07-01 öncesinde öğren, sonrasında ölç):
1. Gol: eksik önem, erken / kapanış fiyatının ima ettiği gol oranını düzeltiyor mu (log-olabilirlik)?
2. 1X2: aynı düzeltme RPS'i iyileştiriyor mu?
3. Hareket: erken fiyattan kapanışa ev sahibi olasılığındaki hareketi önceden tahmin ediyor mu (örneklem dışı R²)?
4. Uyarı: "kilit oyuncu eksik ve fiyat henüz kıpırdamadı" durumunda erken fiyattan oynamak kapanışa karşı değer
   (CLV) ve gerçek getiri üretiyor mu?
Her soru iki ölçüyle yapılır: yalnız süre payı (eski ölçü) ve süre + piyasa değeri (yeni ölçü).

    python scripts/kadro_onem_olcum.py            # indir (önbellekli) + ölç
Çıktı: reports/research/kadro_onem.json
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import datetime as dt
import difflib
import io
import json
from pathlib import Path
import re
import sys
import zipfile

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.stats import poisson

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.markets.kadro_onem import GROUPS, TeamHistory, missing_importance, position_group  # noqa: E402
from quantfoot.models.market_ratings import implied_goal_rates  # noqa: E402

R2 = "https://pub-e682421888d945d684bcae8890b0ec20.r2.dev/data"
CACHE = ROOT / "data" / "cache" / "tm_datasets"
OUT = ROOT / "reports" / "research" / "kadro_onem.json"
TABLES = ("games", "game_lineups", "appearances", "player_valuations", "players")
DIV = {"GB1": "E0", "ES1": "SP1", "IT1": "I1", "L1": "D1", "FR1": "F1", "NL1": "N1", "PO1": "P1", "BE1": "B1",
       "TR1": "T1", "SC1": "SC0", "GR1": "G1", "RU1": "RUS", "DK1": "DEN"}
SPLIT = "2021-07-01"
OPEN_1X2, CLOSE_1X2 = ["PSHome", "PSDraw", "PSAway"], ["PSCHome", "PSCDraw", "PSCAway"]
OPEN_OU, CLOSE_OU = ["PSOver25", "PSUnder25"], ["PSCOver25", "PSCUnder25"]


# --------------------------------------------------------------------------- veri
def load_table(name: str) -> pd.DataFrame:
    import requests

    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / f"{name}.csv.gz"
    if not path.exists():
        r = requests.get(f"{R2}/{name}.csv.gz", timeout=300)
        if r.status_code == 200 and len(r.content) > 1000:
            path.write_bytes(r.content)
        else:  # tek tek dosya yoksa tam paketten
            zpath = CACHE / "transfermarkt-datasets.zip"
            if not zpath.exists():
                z = requests.get(f"{R2}/transfermarkt-datasets.zip", timeout=900)
                z.raise_for_status()
                zpath.write_bytes(z.content)
            with zipfile.ZipFile(zpath) as zf:
                member = next(m for m in zf.namelist() if Path(m).name in (f"{name}.csv", f"{name}.csv.gz"))
                raw = zf.read(member)
                path.write_bytes(raw if member.endswith(".gz") else _gz(raw))
    return pd.read_csv(path, low_memory=False)


def _gz(raw: bytes) -> bytes:
    import gzip

    buf = io.BytesIO()
    with gzip.GzipFile(fileobj=buf, mode="wb", mtime=0) as g:
        g.write(raw)
    return buf.getvalue()


def build_features(tables: dict[str, pd.DataFrame]) -> pd.DataFrame:
    """Her lig maçı için iki takımın eksik önem ölçüleri (yalnız önceki maçların süreleri, maç gününden önceki
    son piyasa değeri)."""
    games = tables["games"]
    games = games[games.competition_id.isin(DIV)].copy()
    games["date"] = pd.to_datetime(games.date).dt.strftime("%Y-%m-%d")
    lu = tables["game_lineups"]
    lu = lu[lu["type"].astype(str).str.contains("start", case=False)]
    xi = {(g, c): set(map(str, grp.player_id)) for (g, c), grp in lu.groupby(["game_id", "club_id"])}
    lu_pos = dict(zip(lu.player_id.astype(str), lu.position.astype(str)))
    players = tables["players"]
    pos = {str(p): str(s) if isinstance(s, str) else str(q)
           for p, s, q in zip(players.player_id, players.get("sub_position", players.position), players.position)}
    pos = {**lu_pos, **pos}
    app = tables["appearances"]
    app = app.assign(date=pd.to_datetime(app.date).dt.strftime("%Y-%m-%d"))
    mins = {(g, c): dict(zip(grp.player_id.astype(str), grp.minutes_played.astype(float)))
            for (g, c), grp in app.groupby(["game_id", "player_club_id"])}
    club_games: dict[int, list[tuple[str, int]]] = defaultdict(list)
    for (g, c), _ in mins.items():
        club_games[c].append(g)
    gdate = dict(zip(app.game_id, app.date))
    val = tables["player_valuations"].copy()
    val["date"] = pd.to_datetime(val.date).dt.strftime("%Y-%m-%d")
    val = val.sort_values("date")
    vhist: dict[str, tuple[list[str], list[float]]] = {}
    for p, grp in val.groupby("player_id"):
        vhist[str(p)] = (grp.date.tolist(), grp.market_value_in_eur.astype(float).tolist())

    def value_on(p: str, day: str) -> float:
        h = vhist.get(p)
        if not h:
            return 0.0
        i = int(np.searchsorted(h[0], day, side="left")) - 1  # maç gününden ÖNCEKİ son değer
        return h[1][i] if i >= 0 else 0.0

    # takım başına kronolojik süreç: her maçta önce ölç, sonra geçmişe ekle
    feat: dict[tuple[int, int], dict] = {}
    target = set(zip(games.game_id, games.home_club_id)) | set(zip(games.game_id, games.away_club_id))
    for club, glist in club_games.items():
        glist = sorted(set(glist), key=lambda g: (gdate.get(g, ""), g))
        hist, prev_gk = TeamHistory(), None
        for g in glist:
            day = gdate.get(g, "")
            if (g, club) in target and (g, club) in xi and len(xi[(g, club)]) == 11:
                regs = {p for p, s in hist.shares().items()}
                values = {p: value_on(p, day) for p in regs}
                f_new = missing_importance(hist, xi[(g, club)], values, pos, prev_gk)
                f_old = missing_importance(hist, xi[(g, club)], {p: 1.0 for p in regs}, pos, prev_gk)
                if f_new and f_old:
                    feat[(g, club)] = {**f_new, "eski_sure": f_old["eksik_sure"],
                                       **{f"eski_{k}": f_old[f"sure_{k}"] for k in GROUPS}}
            hist.add(mins[(g, club)])
            gk = next((p for p in xi.get((g, club), ()) if position_group(pos.get(p)) == "GK"), None)
            prev_gk = gk or prev_gk
    rows = []
    for r in games.itertuples():
        fh, fa = feat.get((r.game_id, r.home_club_id)), feat.get((r.game_id, r.away_club_id))
        if not fh or not fa:
            continue
        rows.append({"game_id": r.game_id, "div": DIV[r.competition_id], "date": r.date,
                     "home_tm": r.home_club_name, "away_tm": r.away_club_name,
                     "hg": r.home_club_goals, "ag": r.away_club_goals,
                     **{f"h_{k}": v for k, v in fh.items()}, **{f"a_{k}": v for k, v in fa.items()}})
    return pd.DataFrame(rows)


# --------------------------------------------------------------------------- fiyatlarla birleştirme
def _norm(s: str) -> str:
    s = str(s).lower()
    s = re.sub(r"\b(football club|futbol kulübü|fc|cf|ac|sc|club|de|calcio|sporting clube de|sport lisboa e)\b", " ", s)
    return re.sub(r"[^a-z0-9]+", "", s)


def _sim(a: str, b: str) -> float:
    na, nb = _norm(a), _norm(b)
    if not na or not nb:
        return 0.0
    if na in nb or nb in na:
        return 0.95
    return difflib.SequenceMatcher(None, na, nb).ratio()


def join_prices(feat: pd.DataFrame, matches: pd.DataFrame) -> pd.DataFrame:
    """Aynı lig, ±1 gün, aynı skor; takım adı oylamayla eşlenir (her TM adı en çok eşleştiği football-data adına)."""
    md = matches[matches.Division.isin(set(DIV.values()))].copy()
    md = md.dropna(subset=["FTHome", "FTAway"])
    idx: dict[tuple, list[int]] = defaultdict(list)
    for i, r in zip(md.index, md.itertuples()):
        d = dt.date.fromisoformat(str(r.MatchDate)[:10])
        for s in (-1, 0, 1):
            idx[(r.Division, (d + dt.timedelta(days=s)).isoformat(), int(r.FTHome), int(r.FTAway))].append(i)
    votes: dict[tuple[str, str], Counter] = defaultdict(Counter)
    cand_of = {}
    for r in feat.itertuples():
        cands = idx.get((r.div, r.date, int(r.hg), int(r.ag)), [])
        if not cands:
            continue
        cand_of[r.Index] = cands
        if len(cands) == 1:
            m = md.loc[cands[0]]
            votes[(r.div, r.home_tm)][m.HomeTeam] += 1
            votes[(r.div, r.away_tm)][m.AwayTeam] += 1
    name = {k: c.most_common(1)[0][0] for k, c in votes.items() if c.most_common(1)[0][1] >= 3}
    out = []
    for r in feat.itertuples():
        h, a = name.get((r.div, r.home_tm)), name.get((r.div, r.away_tm))
        hit = [i for i in cand_of.get(r.Index, []) if md.at[i, "HomeTeam"] == h and md.at[i, "AwayTeam"] == a]
        if len(hit) != 1:
            continue
        m = md.loc[hit[0]]
        out.append({**r._asdict(), "res": m.FTResult, **{c: m[c] for c in OPEN_1X2 + CLOSE_1X2 + OPEN_OU + CLOSE_OU}})
    return pd.DataFrame(out).drop(columns=["Index"], errors="ignore")


# --------------------------------------------------------------------------- analiz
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


MEASURES = {
    "sure": lambda df, s: [df[f"{s}_eski_{g}"] for g in GROUPS],
    "sure_deger": lambda df, s: [df[f"{s}_eski_{g}"] for g in GROUPS] + [df[f"{s}_deger_{g}"] for g in GROUPS]
    + [df[f"{s}_kilit_eksik"], df[f"{s}_kaleci_degisti"]],
}


def goal_model(df: pd.DataFrame, x12, ou, measure: str):
    p1, po = fair(df[x12].to_numpy(float)), fair(df[ou].to_numpy(float))
    lh, la = implied_goal_rates(p1[:, 0], p1[:, 2], po[:, 0])
    f = MEASURES[measure]
    Xh = np.column_stack(f(df, "h") + f(df, "a"))  # ev golü: kendi eksiği (hücum) + rakip eksiği (savunma)
    Xa = np.column_stack(f(df, "a") + f(df, "h"))
    return lh, la, Xh, Xa


def fit_goals(lh, la, Xh, Xa, gh, ga, m) -> np.ndarray:
    def nll(b):
        mh, ma = np.log(lh[m]) + Xh[m] @ b, np.log(la[m]) + Xa[m] @ b
        return (np.exp(mh) - gh[m] * mh).sum() + (np.exp(ma) - ga[m] * ma).sum() + 2.0 * (b ** 2).sum()

    return minimize(nll, np.zeros(Xh.shape[1]), method="L-BFGS-B").x


def test_price(df: pd.DataFrame, x12, ou, measure: str, rng) -> dict:
    df = df.dropna(subset=x12 + ou)
    lh, la, Xh, Xa = goal_model(df, x12, ou, measure)
    gh, ga = df.hg.to_numpy(float), df.ag.to_numpy(float)
    tr = (df.date < SPLIT).to_numpy()
    te = ~tr
    b = fit_goals(lh, la, Xh, Xa, gh, ga, tr)
    ll = lambda a, c: poisson.logpmf(gh[te], a) + poisson.logpmf(ga[te], c)  # noqa: E731
    mh, ma = lh * np.exp(Xh @ b), la * np.exp(Xa @ b)
    d_goal = ll(mh[te], ma[te]) - ll(lh[te], la[te])
    # 1X2: düzeltilmiş gol oranlarının ev/dep olasılığındaki değişimini fiyata uygula (oran olarak)
    y = df.res.map({"H": 0, "D": 1, "A": 2}).to_numpy()
    base = fair(df[x12].to_numpy(float))
    adj = _shift_by_rates(base, lh, la, mh, ma)
    d_rps = rps(adj[te], y[te]) - rps(base[te], y[te])
    return {"n_test": int(te.sum()), "gol_loglik_fark": round(float(d_goal.mean()), 5), "gol_ci95": _ci(d_goal, rng),
            "rps_fiyat": round(float(rps(base[te], y[te]).mean()), 5), "rps_fark": round(float(d_rps.mean()), 5),
            "rps_ci95": _ci(d_rps, rng), "katsayi": np.round(b, 3).tolist()}


def _probs(lh, la, n=11):
    k = np.arange(n)
    ph, pa = poisson.pmf(k[None, :], lh[:, None]), poisson.pmf(k[None, :], la[:, None])
    joint = ph[:, :, None] * pa[:, None, :]
    home = np.tril(np.ones((n, n)), -1)
    return np.stack([(joint * home).sum((1, 2)), np.trace(joint, axis1=1, axis2=2), (joint * home.T).sum((1, 2))], 1)


def _shift_by_rates(base, lh, la, mh, ma):
    p0, p1 = _probs(lh, la), _probs(mh, ma)
    adj = base * p1 / np.clip(p0, 1e-9, None)
    return adj / adj.sum(1, keepdims=True)


def test_move(df: pd.DataFrame, measure: str) -> dict:
    """Erken -> kapanış: ev sahibi adil olasılığının logit hareketini ölçülerle tahmin (örneklem dışı R²)."""
    df = df.dropna(subset=OPEN_1X2 + CLOSE_1X2)
    po, pc = fair(df[OPEN_1X2].to_numpy(float)), fair(df[CLOSE_1X2].to_numpy(float))
    move = np.log(pc[:, 0] / pc[:, 2]) - np.log(po[:, 0] / po[:, 2])
    f = MEASURES[measure]
    X = np.column_stack([np.ones(len(df))] + [a - h for h, a in zip(f(df, "h"), f(df, "a"))])
    tr = (df.date < SPLIT).to_numpy()
    beta = np.linalg.lstsq(X[tr], move[tr], rcond=None)[0]
    pred = X[~tr] @ beta
    resid = move[~tr] - pred
    r2 = 1 - (resid ** 2).sum() / ((move[~tr] - move[tr].mean()) ** 2).sum()
    return {"n_test": int((~tr).sum()), "r2_orneklem_disi": round(float(r2), 4),
            "korelasyon": round(float(np.corrcoef(pred, move[~tr])[0, 1]), 3)}


def test_alert_move(df: pd.DataFrame, measure: str, top: float = 0.10) -> dict:
    """"Kilit eksik, fiyat henüz kıpırdamadı": hareket tahmini en büyük %10'luk dilimdeyse (eşik eğitimden),
    tahmin edilen yöne erken fiyattan oyna; kapanışa karşı CLV ve gerçek getiri."""
    df = df.dropna(subset=OPEN_1X2 + CLOSE_1X2)
    po = fair(df[OPEN_1X2].to_numpy(float))
    pc = fair(df[CLOSE_1X2].to_numpy(float))
    move = np.log(pc[:, 0] / pc[:, 2]) - np.log(po[:, 0] / po[:, 2])
    f = MEASURES[measure]
    X = np.column_stack([np.ones(len(df))] + [a - h for h, a in zip(f(df, "h"), f(df, "a"))])
    tr = (df.date < SPLIT).to_numpy()
    beta = np.linalg.lstsq(X[tr], move[tr], rcond=None)[0]
    pred = X @ beta - beta[0]
    thr = float(np.quantile(np.abs(pred[tr]), 1 - top))
    sel = (~tr) & (np.abs(pred) >= thr)
    side = np.where(pred > 0, 0, 2)
    rows = np.arange(len(df))
    o = df[OPEN_1X2].to_numpy(float)[rows, side][sel]
    clv = o * pc[rows, side][sel] - 1
    y = df.res.map({"H": 0, "D": 1, "A": 2}).to_numpy()
    ret = np.where(y[sel] == side[sel], o - 1, -1.0)
    moved = np.sign(move[sel]) == np.sign(pred[sel])
    return {"secim": int(sel.sum()), "hareket_yonu_tuttu_%": round(100 * float(moved.mean()), 1),
            "ort_clv_%": round(100 * float(clv.mean()), 2), "clv_pozitif_%": round(100 * float((clv > 0).mean()), 1),
            "getiri_%": round(100 * float(ret.mean()), 2)}


def test_alert(df: pd.DataFrame, measure: str) -> dict:
    """Erken fiyata göre ölçü-düzeltmeli değer >= %3 olan 1X2 seçimi: kapanışa karşı CLV ve gerçek getiri."""
    df = df.dropna(subset=OPEN_1X2 + CLOSE_1X2 + OPEN_OU)
    lh, la, Xh, Xa = goal_model(df, OPEN_1X2, OPEN_OU, measure)
    gh, ga = df.hg.to_numpy(float), df.ag.to_numpy(float)
    tr = (df.date < SPLIT).to_numpy()
    b = fit_goals(lh, la, Xh, Xa, gh, ga, tr)
    base = fair(df[OPEN_1X2].to_numpy(float))
    adj = _shift_by_rates(base, lh, la, lh * np.exp(Xh @ b), la * np.exp(Xa @ b))
    odds_o, fair_c = df[OPEN_1X2].to_numpy(float), fair(df[CLOSE_1X2].to_numpy(float))
    y = df.res.map({"H": 0, "D": 1, "A": 2}).to_numpy()
    ev = adj * odds_o - 1
    pick = ev.argmax(1)
    rows = np.arange(len(df))
    sel = (~tr) & (ev[rows, pick] >= 0.03)
    if not sel.any():
        return {"secim": 0}
    o = odds_o[rows, pick][sel]
    clv = o * fair_c[rows, pick][sel] - 1          # erken oranın kapanış adil olasılığına göre değeri
    ret = np.where(y[sel] == pick[sel], o - 1, -1.0)
    return {"secim": int(sel.sum()), "test_mac": int((~tr).sum()), "ort_clv_%": round(100 * float(clv.mean()), 2),
            "clv_pozitif_%": round(100 * float((clv > 0).mean()), 1), "getiri_%": round(100 * float(ret.mean()), 2)}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.parse_args(argv)
    tables = {t: load_table(t) for t in TABLES}
    print({t: len(df) for t, df in tables.items()}, flush=True)
    feat = build_features(tables)
    matches = pd.read_csv(ROOT / "data" / "matches.csv", low_memory=False)
    df = join_prices(feat, matches)
    df = df[df.date >= "2012-07-01"].sort_values("date").reset_index(drop=True)
    rng = np.random.default_rng(0)
    res: dict = {"kaynak": "transfermarkt-datasets (CC0) + data/matches.csv Pinnacle", "ozellik_mac": len(feat),
                 "fiyatla_eslesen": len(df), "ayrim": SPLIT, "ligler": df["div"].value_counts().to_dict(),
                 "tarih": [df.date.min(), df.date.max()]}
    for meas in MEASURES:
        res[meas] = {"erken": test_price(df, OPEN_1X2, OPEN_OU, meas, rng),
                     "kapanis": test_price(df, CLOSE_1X2, CLOSE_OU, meas, rng),
                     "hareket": test_move(df, meas), "uyari": test_alert(df, meas),
                     "uyari_hareket": test_alert_move(df, meas)}
    # kilit oyuncu eksikliğinin ham etkisi (tanımlayıcı)
    k = df.dropna(subset=CLOSE_1X2)
    res["kilit_eksik_oran_%"] = round(100 * float(((k.h_kilit_eksik + k.a_kilit_eksik) > 0).mean()), 1)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(res, indent=1, ensure_ascii=False, default=str) + "\n", encoding="utf-8")
    print(json.dumps(res, indent=1, ensure_ascii=False, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
