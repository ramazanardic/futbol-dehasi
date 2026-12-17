"""Konformal tahmin kümelerinin ileri yürüyen ölçümü (Faz 4).

    python scripts/konformal_olcum.py

Taban olasılık: Pinnacle kapanışı (power devig; Kapanış Motoru'nun girdisi). Her gün kümeler yalnız önceki
günlerin sonuçlarıyla kurulur (``KayanKonformal``). İlk ``--isinma`` maç yalnız kalibrasyona girer. Ölçülenler:
hedef ve gerçekleşen kapsama, ortalama küme boyu, tek elemanlı küme oranı ve tek elemanlı kümelerin isabeti;
genel ve lig bazlı (Mondrian) eşik ayrı. Çıktı: ``reports/research/konformal_olcum.{json,md}``.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from quantfoot.evaluation.konformal import KayanKonformal  # noqa: E402
from quantfoot.models.kapanis_motoru import devig_power_batch  # noqa: E402

OUT = ROOT / "reports" / "research" / "konformal_olcum"
ALPHALAR = (0.10, 0.20, 0.30)


def veri() -> pd.DataFrame:
    df = pd.read_csv(ROOT / "data" / "matches.csv", low_memory=False, parse_dates=["MatchDate"])
    x12 = df[["PSCHome", "PSCDraw", "PSCAway"]].to_numpy(float)
    ou = df[["PSCOver25", "PSCUnder25"]].to_numpy(float)
    ok = np.all(np.isfinite(x12) & (x12 > 1), 1)
    df = df[ok].copy()
    df[["p1", "px", "p2"]] = devig_power_batch(x12[ok])
    ou = ou[ok]
    ok_ou = np.all(np.isfinite(ou) & (ou > 1), 1)
    po = np.full(len(df), np.nan)
    po[ok_ou] = devig_power_batch(ou[ok_ou])[:, 0]
    df["pust"] = po
    df["y"] = np.where(df.FTHome > df.FTAway, 0, np.where(df.FTHome == df.FTAway, 1, 2))
    df["yo"] = np.where(df.FTHome + df.FTAway > 2.5, 0, 1)
    return df.sort_values(["MatchDate", "Division"], kind="stable").reset_index(drop=True)


def olc(df: pd.DataFrame, pcols: list[str], ycol: str, *, isinma: int, mondrian: bool) -> dict:
    kk = KayanKonformal()
    sayac = {a: {"n": 0, "kapsama": 0, "boy": 0, "tek": 0, "tek_isabet": 0} for a in ALPHALAR}
    gorulen = 0
    for _, gun in df.groupby("MatchDate", sort=True):
        P = gun[pcols].to_numpy(float)
        Y = gun[ycol].to_numpy(int)
        G = gun["Division"].tolist() if mondrian else [None] * len(gun)
        if gorulen >= isinma:
            for p, y, g in zip(P, Y, G, strict=True):
                for a in ALPHALAR:
                    kume = kk.kume(p, a, g)
                    if kume is None:
                        continue
                    s = sayac[a]
                    s["n"] += 1
                    s["kapsama"] += int(y in kume)
                    s["boy"] += len(kume)
                    if len(kume) == 1:
                        s["tek"] += 1
                        s["tek_isabet"] += int(kume[0] == y)
        for p, y, g in zip(P, Y, G, strict=True):
            kk.sonuc_ekle(p, int(y), g)
        gorulen += kk.gunu_kapat()
    out = {}
    for a, s in sayac.items():
        n = max(s["n"], 1)
        out[f"{a:.2f}"] = {"hedef_kapsama": round(1 - a, 2), "n": s["n"], "kapsama": round(s["kapsama"] / n, 4),
                           "ort_boy": round(s["boy"] / n, 3), "tek_oran": round(s["tek"] / n, 4),
                           "tek_isabet": round(s["tek_isabet"] / max(s["tek"], 1), 4)}
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--isinma", type=int, default=4000)
    args = ap.parse_args(argv)
    df = veri()
    dou = df[df.pust.notna()].copy()
    dou["pal"] = 1 - dou.pust
    sonuc = {"tarih": dt.date.today().isoformat(), "taban": "Pinnacle kapanışı (power devig)", "mac_1x2": len(df),
             "mac_ou25": len(dou), "isinma": args.isinma,
             "1x2_genel": olc(df, ["p1", "px", "p2"], "y", isinma=args.isinma, mondrian=False),
             "1x2_lig": olc(df, ["p1", "px", "p2"], "y", isinma=args.isinma, mondrian=True),
             "ou25_genel": olc(dou, ["pust", "pal"], "yo", isinma=args.isinma, mondrian=False),
             "ou25_lig": olc(dou, ["pust", "pal"], "yo", isinma=args.isinma, mondrian=True)}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.with_suffix(".json").write_text(json.dumps(sonuc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    md = [f"# Konformal tahmin kümeleri ({sonuc['tarih']})", "",
          f"Taban: {sonuc['taban']}. 1X2: {len(df)} maç, 2,5: {len(dou)} maç; ilk {args.isinma} maç yalnız kalibrasyon.",
          "Her gün yalnız önceki günlerin sonuçlarıyla; kayan pencere 4.000 (lig 1.500, en az 300).", "",
          "| Pazar | Eşik | Hedef | Kapsama | Ort. küme | Tek sonuçlu | Tek sonuç isabeti | n |",
          "|---|---|---:|---:|---:|---:|---:|---:|"]
    for anahtar, ad in (("1x2_genel", "1X2"), ("1x2_lig", "1X2"), ("ou25_genel", "2,5"), ("ou25_lig", "2,5")):
        for v in sonuc[anahtar].values():
            md.append(f"| {ad} | {'lig' if anahtar.endswith('lig') else 'genel'} | {v['hedef_kapsama']:.0%} | "
                      f"{v['kapsama']:.1%} | {v['ort_boy']:.2f} | {v['tek_oran']:.1%} | {v['tek_isabet']:.1%} | {v['n']} |")
    OUT.with_suffix(".md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
