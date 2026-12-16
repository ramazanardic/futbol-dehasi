"""Faz 5 ablasyonu: her özellik katmanının örneklem dışı katkısı (walk-forward LightGBM, 1X2 ve 2,5).

    python scripts/ozellik_ablasyon.py                # önce scripts/ozellik_uret.py çalışmış olmalı
    python scripts/ozellik_ablasyon.py --bas 2024-01-01

Setler birikimlidir: güç → +form → +yarı → +lig/yorgunluk → +açılış piyasası. Hepsi T-60 uyumludur (kapanış fiyatı
ve hareketi hiçbir sette yok). Karşılaştırma ortak maçlarda: Pinnacle kapanışı (üst sınır) ve açılış piyasası.
"Favori yanılgısı" tablosu, açılış favorisinin olasılık dilimine göre modelin ve piyasanın kalibrasyonunu gösterir.
Çıktı: ``reports/research/ozellik_ablasyon.{json,md}`` ve tahminler ``ozellik_cache/ablasyon_oof.pkl``.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path
import sys
import time

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from quantfoot.features.ozellik_katmani import katman_sutunlari  # noqa: E402
from quantfoot.models.kapanis_motoru import devig_power_batch  # noqa: E402
from quantfoot.models.ozellik_gbm import walk_forward_gbm  # noqa: E402

CACHE = ROOT / "reports" / "research" / "ozellik_cache"
OUT = ROOT / "reports" / "research" / "ozellik_ablasyon"


def metrik(p: np.ndarray, y: np.ndarray) -> dict[str, float]:
    p = np.clip(p, 1e-12, 1)
    oh = np.eye(p.shape[1])[y]
    pmax = p.max(1)
    dogru = (p.argmax(1) == y).astype(float)
    kova = np.minimum((pmax * 10).astype(int), 9)
    ece = sum(abs(dogru[kova == b].mean() - pmax[kova == b].mean()) * (kova == b).mean()
              for b in range(10) if (kova == b).any())
    return {"log_loss": round(float(-np.mean(np.log(p[np.arange(len(y)), y]))), 5),
            "brier": round(float(np.mean(np.sum((p - oh) ** 2, 1))), 5), "ece": round(float(ece), 5)}


def setler(cols: list[str]) -> dict[str, list[str]]:
    guc = katman_sutunlari(cols, "guc")
    form = katman_sutunlari(cols, "form")
    yari = katman_sutunlari(cols, "yari")
    lig = katman_sutunlari(cols, "lig")
    piyasa = [c for c in katman_sutunlari(cols, "piyasa") if c.startswith("pz_ac_")]
    return {"guc": guc, "guc+form": guc + form, "guc+form+yari": guc + form + yari,
            "tum_istatistik": guc + form + yari + lig, "tum_istatistik+acilis_piyasa": guc + form + yari + lig + piyasa}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--bas", default="2023-01-01")
    ap.add_argument("--adim-ay", type=int, default=6)
    args = ap.parse_args(argv)
    tablo = pd.read_pickle(CACHE / "ozellikler.pkl")
    tablo = tablo.sort_values("MatchDate", kind="stable").reset_index(drop=True)
    y1 = np.where(tablo.FTHome > tablo.FTAway, 0, np.where(tablo.FTHome == tablo.FTAway, 1, 2))
    y2 = ((tablo.FTHome + tablo.FTAway) > 2.5).astype(int).to_numpy()
    kp = devig_power_batch(tablo[["PSCHome", "PSCDraw", "PSCAway"]].to_numpy(float))
    kou = devig_power_batch(tablo[["PSCOver25", "PSCUnder25"]].to_numpy(float))
    ac = tablo[["pz_ac_1", "pz_ac_x", "pz_ac_2"]].to_numpy(float)
    acou = np.column_stack([1 - tablo.pz_ac_ust25, tablo.pz_ac_ust25]).astype(float)
    oof: dict[str, dict[str, np.ndarray]] = {"1x2": {}, "ust25": {}}
    sureler = {}
    for ad, cs in setler(list(tablo.columns)).items():
        t0 = time.time()
        oof["1x2"][ad] = walk_forward_gbm(tablo.MatchDate, tablo[cs], y1, bas=args.bas, adim_ay=args.adim_ay)
        oof["ust25"][ad] = walk_forward_gbm(tablo.MatchDate, tablo[cs], y2, bas=args.bas, adim_ay=args.adim_ay)
        sureler[ad] = round(time.time() - t0, 1)
        print(ad, len(cs), "özellik", sureler[ad], "sn", flush=True)
    pd.to_pickle({"oof": oof, "index": tablo.index.to_numpy()}, CACHE / "ablasyon_oof.pkl")
    test = (tablo.MatchDate >= args.bas).to_numpy()
    sonuc: dict = {"tarih": dt.date.today().isoformat(), "bas": args.bas, "adim_ay": args.adim_ay,
                   "ozellik_sayisi": {k: len(v) for k, v in setler(list(tablo.columns)).items()}, "pazarlar": {}}
    for pazar, y, kapanis, acilis in (("1x2", y1, kp, ac), ("ust25", y2, kou[:, ::-1], acou)):
        ortak = test & np.isfinite(kapanis).all(1) & np.isfinite(acilis).all(1)
        for p in oof[pazar].values():
            ortak &= np.isfinite(p).all(1)
        satir = {"n": int(ortak.sum()), "piyasa_pinnacle_kapanis": metrik(kapanis[ortak], y[ortak]),
                 "piyasa_acilis": metrik(acilis[ortak], y[ortak])}
        for ad, p in oof[pazar].items():
            satir[ad] = metrik(p[ortak], y[ortak])
        sonuc["pazarlar"][pazar] = satir
    # Favori yanılgısı: açılış favorisinin olasılığına göre gerçekleşen kazanma oranı
    ortak = test & np.isfinite(ac).all(1) & np.isfinite(oof["1x2"]["tum_istatistik"]).all(1)
    fav = np.where(ac[:, 0] >= ac[:, 2], 0, 2)
    pf = ac[np.arange(len(ac)), fav]
    mf = oof["1x2"]["tum_istatistik"][np.arange(len(ac)), fav]
    kazandi = (y1 == fav).astype(float)
    dilimler = []
    for lo, hi in ((0.0, 0.45), (0.45, 0.55), (0.55, 0.65), (0.65, 0.75), (0.75, 1.01)):
        m = ortak & (pf >= lo) & (pf < hi)
        if m.sum() >= 100:
            dilimler.append({"dilim": f"{lo:.2f}-{min(hi, 1):.2f}", "n": int(m.sum()),
                             "piyasa_acilis": round(float(pf[m].mean()), 4), "model": round(float(mf[m].mean()), 4),
                             "gerceklesen": round(float(kazandi[m].mean()), 4)})
    sonuc["favori_dilimleri"] = dilimler
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.with_suffix(".json").write_text(json.dumps(sonuc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    md = [f"# Faz 5 özellik ablasyonu ({sonuc['tarih']})", "",
          f"Walk-forward LightGBM, {args.bas} sonrası {args.adim_ay} aylık bloklar, yalnız önceki maçlarla eğitim. "
          "Bütün setler T-60 uyumlu. Düşük değer iyi.", ""]
    for pazar, satir in sonuc["pazarlar"].items():
        md += [f"## {pazar} ({satir['n']} ortak maç)", "", "| Set | Özellik | Log-loss | Brier | ECE |",
               "|---|---:|---:|---:|---:|"]
        for ad, v in satir.items():
            if ad == "n":
                continue
            md.append(f"| {ad} | {sonuc['ozellik_sayisi'].get(ad, '-')} | {v['log_loss']:.5f} | {v['brier']:.5f} | "
                      f"{v['ece']:.5f} |")
        md.append("")
    md += ["## Favori yanılgısı (açılış favorisi)", "", "| Favori olasılığı | n | Piyasa | Model (istatistik) | Gerçekleşen |",
           "|---|---:|---:|---:|---:|"]
    for d in dilimler:
        md.append(f"| {d['dilim']} | {d['n']} | {d['piyasa_acilis']:.1%} | {d['model']:.1%} | {d['gerceklesen']:.1%} |")
    OUT.with_suffix(".md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
