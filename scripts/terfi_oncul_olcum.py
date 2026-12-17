"""Terfi eden takım öncülünün etkisi (denetim O4).

Her üst ligde, her sezonun ilk 12 haftasında, yalnız o sezonun önceki maçlarıyla Dixon-Coles kurulur; geçen
sezon ligde olmayan takımın oynadığı haftanın maçları terfi işaretli ve işaretsiz tahmin edilir, 1X2 log kaybı
karşılaştırılır.

    python3 scripts/terfi_oncul_olcum.py            # config öncülü
    python3 scripts/terfi_oncul_olcum.py -0.13 0.05 # başka öncül
"""
import datetime as dt
from pathlib import Path
import sys

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from quantfoot.config import DEFAULT_CONFIG  # noqa: E402
from quantfoot.models.xg_dixon_coles import HybridXGDixonColes, MatchObservation  # noqa: E402

_DC = DEFAULT_CONFIG.dixon_coles
PA = float(sys.argv[1]) if len(sys.argv) > 2 else _DC.promoted_attack_prior
PD = float(sys.argv[2]) if len(sys.argv) > 2 else _DC.promoted_defense_prior
df = pd.read_csv(ROOT / "data" / "matches.csv", usecols=["Division","MatchDate","HomeTeam","AwayTeam","FTHome","FTAway"], low_memory=False).dropna()
df["d"] = pd.to_datetime(df.MatchDate).dt.date
df["s"] = [d.year - (d.month < 7) for d in df.d]
res = {"base": [], "promo": []}
for dv in ["E0","SP1","D1","I1","F1","T1","N1","P1","B1","G1","SC0"]:
    g = df[df.Division == dv]
    for s in range(2021, 2025):
        cur = g[g.s == s].sort_values("d"); prev = g[g.s == s-1]
        if len(cur) < 100 or len(prev) < 100: continue
        new = (set(cur.HomeTeam) | set(cur.AwayTeam)) - (set(prev.HomeTeam) | set(prev.AwayTeam))
        days = sorted(cur.d.unique())
        start = days[0] + dt.timedelta(days=14)
        cps = [start + dt.timedelta(days=7*k) for k in range(12)]
        for cp in cps:
            tr = cur[cur.d < cp]; te = cur[(cur.d >= cp) & (cur.d < cp + dt.timedelta(days=7))]
            te = te[te.HomeTeam.isin(new) | te.AwayTeam.isin(new)]
            if len(tr) < 10 or te.empty: continue
            obs = [MatchObservation(r.HomeTeam, r.AwayTeam, r.FTHome, r.FTAway, r.d) for r in tr.itertuples()]
            m = HybridXGDixonColes(xg_weight=0.0, promoted_attack_prior=PA, promoted_defense_prior=PD).fit(obs, as_of=tr.d.max())
            for r in te.itertuples():
                y = 0 if r.FTHome > r.FTAway else (1 if r.FTHome == r.FTAway else 2)
                for k, flag in (("base", False), ("promo", True)):
                    p = m.predict(r.HomeTeam, r.AwayTeam, home_promoted=flag and r.HomeTeam in new,
                                  away_promoted=flag and r.AwayTeam in new)["1x2"]
                    pv = [p["home"], p["draw"], p["away"]] if isinstance(p, dict) else list(p)
                    res[k].append(-np.log(max(pv[y], 1e-9)))
b, p = np.array(res["base"]), np.array(res["promo"])
d = p - b
print(PA, PD, "n", len(b), "base", b.mean(), "promo", p.mean(), "fark", d.mean(), "+-", d.std()/len(d)**.5)
