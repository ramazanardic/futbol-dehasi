"""O17: tek taraflı en iyi 2.5 Üst oranından olasılık; 1/oran mı, geçmiş yıllarda öğrenilen düzeltme mi?

Panel (``quantfoot.models.kapanis_site.over25_probability``) Alt fiyatı yokken 1/en iyi Üst oranını kullanır.
Bu betik o kararın ölçümünü tekrarlanabilir kılar. Arşivde (data/matches.csv) en iyi Üst oranı ve ortalama
Üst/Alt oranı olan her maç için, her test yılında yalnız önceki yıllardan öğrenilen iki düzeltme denenir:

* kayma: logit(1/oran) + c, c önceki yılların log-loss'unu en aza indiren sabit;
* ölçek: (1/oran) x k, k önceki yıllarda ortalama (marjı atılmış ortalama Üst) / (1/en iyi Üst).

Başvuru olarak iki taraflı ortalama oranın marjı atılmış (power) olasılığı da verilir; sitede bu fiyat yoktur.
Fark, gün kümeli bootstrap ile sınanır. Çıktı: reports/research/ust_tek_taraf.{json,md}.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize_scalar

from quantfoot.models.kapanis_motoru import devig_power_batch

KOK = Path(__file__).resolve().parents[1]
SUTUNLAR = ["MatchDate", "FTHome", "FTAway", "Over25", "Under25", "MaxOver25"]
ALT, UST = 0.03, 0.97  # over25_probability ile aynı sınırlar


def _ll(p: np.ndarray, y: np.ndarray) -> np.ndarray:
    return -(y * np.log(p) + (1 - y) * np.log(1 - p))


def _logit(p):
    return np.log(p / (1 - p))


def _sig(z):
    return 1 / (1 + np.exp(-z))


def hazirla(df: pd.DataFrame) -> pd.DataFrame:
    d = df[SUTUNLAR].dropna()
    d = d[(d.MaxOver25 > 1.01) & (d.Over25 > 1.01) & (d.Under25 > 1.01)].copy()
    d["y"] = ((d.FTHome + d.FTAway) > 2.5).astype(float)
    d["yil"] = pd.to_datetime(d.MatchDate).dt.year
    d["p_bir"] = (1 / d.MaxOver25).clip(ALT, UST)
    d["p_iki"] = devig_power_batch(d[["Over25", "Under25"]].to_numpy(float))[:, 0]
    return d[np.isfinite(d.p_iki)]


def olc(d: pd.DataFrame, n_boot: int = 2000, seed: int = 7) -> dict:
    yillar = sorted(d.yil.unique())
    satirlar, parcalar = [], []
    for yil in yillar[1:]:
        tr, te = d[d.yil < yil], d[d.yil == yil]
        c = minimize_scalar(lambda c: _ll(_sig(_logit(tr.p_bir) + c), tr.y).mean(),
                            bounds=(-1, 1), method="bounded").x
        k = float((tr.p_iki / tr.p_bir).mean())
        p = {"bir": te.p_bir.to_numpy(), "kayma": _sig(_logit(te.p_bir.to_numpy()) + c),
             "olcek": (te.p_bir.to_numpy() * k).clip(ALT, UST), "iki": te.p_iki.to_numpy()}
        y = te.y.to_numpy()
        ll = {a: _ll(v, y) for a, v in p.items()}
        satirlar.append({"yil": int(yil), "n": len(te), "c": round(float(c), 4), "k": round(k, 4),
                         **{f"ll_{a}": round(float(v.mean()), 5) for a, v in ll.items()},
                         "ort_p_bir": round(float(p["bir"].mean()), 4), "gercek": round(float(y.mean()), 4)})
        parcalar.append(pd.DataFrame({"gun": te.MatchDate.to_numpy(),
                                      **{f"fark_{a}": ll[a] - ll["bir"] for a in ("kayma", "olcek", "iki")}}))
    t = pd.concat(parcalar)
    g = t.groupby("gun").agg(["sum", "count"])
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(g), (n_boot, len(g)))
    farklar = {}
    for a in ("kayma", "olcek", "iki"):
        s, n = g[(f"fark_{a}", "sum")].to_numpy(), g[(f"fark_{a}", "count")].to_numpy()
        bs = s[idx].sum(1) / n[idx].sum(1)
        farklar[a] = {"ortalama": float(t[f"fark_{a}"].mean()), "ga95": [float(x) for x in np.percentile(bs, [2.5, 97.5])],
                      "p_tek_yon": float(np.mean(bs >= 0))}
    anlamli = farklar["kayma"]["ga95"][1] < 0 or farklar["olcek"]["ga95"][1] < 0
    return {"mac": int(len(t)), "gun": int(len(g)), "yillar": satirlar, "fark_bire_gore": farklar,
            "karar": "duzeltme" if anlamli else "1/oran",
            "kalibrasyon_bir_eksi_gercek": round(float((d.p_bir - d.y).mean()), 4)}


def md(sonuc: dict) -> str:
    s = ["# Tek taraflı 2.5 Üst: 1/en iyi oran mı, düzeltme mi?", "",
         f"Test: {sonuc['mac']} maç, {sonuc['gun']} gün; her yıl yalnız önceki yıllardan öğrenilen düzeltme.", "",
         "| Yıl | Maç | 1/oran | kayma | ölçek | iki taraf (başvuru) |", "|---|---|---|---|---|---|"]
    for r in sonuc["yillar"]:
        s.append(f"| {r['yil']} | {r['n']} | {r['ll_bir']:.5f} | {r['ll_kayma']:.5f} | {r['ll_olcek']:.5f} | {r['ll_iki']:.5f} |")
    s += ["", "1/orana göre log-loss farkı (eksi = daha iyi), gün kümeli bootstrap %95 aralığı:", ""]
    for a, f in sonuc["fark_bire_gore"].items():
        s.append(f"- {a}: {f['ortalama']:+.5f} [{f['ga95'][0]:+.5f}, {f['ga95'][1]:+.5f}]")
    s += ["", f"1/oran ortalamada gerçek orandan {sonuc['kalibrasyon_bir_eksi_gercek']:+.4f} yüksek.",
          f"Karar: **{sonuc['karar']}** (düzeltme yalnız aralık tamamen sıfırın altındaysa).", ""]
    return "\n".join(s)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--arsiv", default=str(KOK / "data" / "matches.csv"))
    ap.add_argument("--cikti", default=str(KOK / "reports" / "research" / "ust_tek_taraf"))
    a = ap.parse_args()
    sonuc = olc(hazirla(pd.read_csv(a.arsiv, usecols=SUTUNLAR, low_memory=False)))
    Path(a.cikti + ".json").write_text(json.dumps(sonuc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    Path(a.cikti + ".md").write_text(md(sonuc), encoding="utf-8")
    print(md(sonuc))


if __name__ == "__main__":
    main()
