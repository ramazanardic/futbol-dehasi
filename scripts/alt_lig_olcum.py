#!/usr/bin/env python3
"""Pinnacle alt liglerde daha mı zayıf? Lig kademesine göre ölçüm (2019-22 eğitim, 2023+ test).

Kademe başına: (1) Pinnacle erken fiyatı + Bet365 sapması + Elo farkıyla kurulan lojistik birleşim, Pinnacle erken
fiyatını log-loss'ta geçiyor mu; (2) piyasa en yüksek oranı ile Pinnacle adil oranı arasındaki %2+ değer seçimlerinin
getirisi ve kapanışa göre kazancı (CLV). Sonuç: reports/research/alt_lig.json.
"""

from __future__ import annotations

import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from quantfoot.models.kapanis_motoru import devig_power_batch  # noqa: E402

TIERS = {"üst": {"E0", "D1", "SP1", "I1", "F1"}, "orta": {"E1", "N1", "P1", "B1", "T1", "SC0", "G1"}}
REQ = ["PSHome", "PSDraw", "PSAway", "PSCHome", "PSCDraw", "PSCAway", "OddHome", "OddDraw", "OddAway",
       "MaxHome", "MaxDraw", "MaxAway", "FTHome", "FTAway", "HomeElo", "AwayElo"]


def main() -> int:
    d = pd.read_csv(ROOT / "data" / "matches.csv", low_memory=False, parse_dates=["MatchDate"])
    d = d[d.MatchDate >= "2019-07-01"].dropna(subset=REQ).reset_index(drop=True)
    tier = np.where(d.Division.isin(TIERS["üst"]), "üst", np.where(d.Division.isin(TIERS["orta"]), "orta", "alt"))
    y = np.select([d.FTHome > d.FTAway, d.FTHome == d.FTAway], [0, 1], 2)
    po = devig_power_batch(d[REQ[0:3]].to_numpy(float))
    pc = devig_power_batch(d[REQ[3:6]].to_numpy(float))
    pb = devig_power_batch(d[REQ[6:9]].to_numpy(float))
    mx = d[REQ[9:12]].to_numpy(float)
    X = np.column_stack([np.log(po[:, 0] / po[:, 1]), np.log(po[:, 2] / po[:, 1]),
                         np.log(pb[:, 0] / pb[:, 1]) - np.log(po[:, 0] / po[:, 1]),
                         np.log(pb[:, 2] / pb[:, 1]) - np.log(po[:, 2] / po[:, 1]), (d.HomeElo - d.AwayElo) / 400])
    tr = (d.MatchDate < "2023-01-01").to_numpy()
    te = ~tr
    out = {}
    for t in ("üst", "orta", "alt"):
        m = tier == t
        lr = LogisticRegression(max_iter=2000).fit(X[tr & m], y[tr & m])
        p = lr.predict_proba(X[te & m])
        yy = y[te & m]
        r = np.arange(len(yy))
        diff = -np.log(p[r, yy]) + np.log(po[te & m][r, yy])
        ev = mx[te & m] * po[te & m] - 1
        idx = np.argwhere((ev >= 0.02) & (ev < 0.5) & (mx[te & m] >= 1.3))
        win = yy[idx[:, 0]] == idx[:, 1]
        oo = mx[te & m][idx[:, 0], idx[:, 1]]
        prof = np.where(win, oo - 1, -1.0)
        clv = oo * pc[te & m][idx[:, 0], idx[:, 1]] - 1
        out[t] = {"ligler": sorted(set(d.Division[m])), "n_test": int(len(yy)),
                  "logloss_pinnacle_erken": round(float(-np.log(po[te & m][r, yy]).mean()), 5),
                  "logloss_pinnacle_kapanis": round(float(-np.log(pc[te & m][r, yy]).mean()), 5),
                  "birlesim_farki": [round(float(diff.mean()), 5), round(float(1.96 * diff.std() / np.sqrt(len(diff))), 5)],
                  "pinnacle_marj_medyan": round(float(np.median((1 / d.loc[te & m, REQ[0:3]]).sum(axis=1) - 1)), 4),
                  "deger_n": int(len(idx)), "deger_getiri": [round(float(prof.mean()), 4),
                                                            round(float(1.96 * prof.std() / np.sqrt(len(idx))), 4)],
                  "deger_clv": [round(float(clv.mean()), 4), round(float(1.96 * clv.std() / np.sqrt(len(idx))), 4)]}
        print(t, out[t])
    (ROOT / "reports" / "research" / "alt_lig.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
