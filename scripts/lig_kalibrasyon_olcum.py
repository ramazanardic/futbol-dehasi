"""Lig bazlı yeniden kalibrasyon deneyi (Faz 4): Pinnacle kapanışının lig yanlılığı düzeltilebilir mi?

    python scripts/lig_kalibrasyon_olcum.py

Taban: Pinnacle kapanışı 1X2 (power devig). Düzeltme: ``q_k ∝ exp(log p_k / T + b_k)`` (sıcaklık ``T``, ev ve
beraberlik kayması; deplasman 0). Her ayın başında yalnız önceki ``--pencere`` günle yeniden kestirilir (zaman
kapısı). Kollar: ham fiyat, genel düzeltme, lig düzeltmesi (en az 800 eğitim maçı) ve küçültülmüş lig düzeltmesi
(lig ve genel parametrelerin ``n/(n+2000)`` ağırlıklı ortası). Aynı maçlarda log-loss, Brier, RPS. Çıktı:
``reports/research/lig_kalibrasyon_olcum.{json,md}``.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from quantfoot.evaluation.zaman_kapisi import egitim_kesimi_dogrula  # noqa: E402
from quantfoot.models.kapanis_motoru import devig_power_batch  # noqa: E402

OUT = ROOT / "reports" / "research" / "lig_kalibrasyon_olcum"
SIFIR = np.array([1.0, 0.0, 0.0])
MIN_LIG = 800
KUCULTME = 2000.0


def uygula(p: np.ndarray, th: np.ndarray) -> np.ndarray:
    z = np.log(np.clip(p, 1e-12, 1)) / th[0] + np.array([th[1], th[2], 0.0])
    z -= z.max(1, keepdims=True)
    e = np.exp(z)
    return e / e.sum(1, keepdims=True)


def kestir(p: np.ndarray, y: np.ndarray) -> np.ndarray:
    def kayip(th: np.ndarray) -> float:
        q = uygula(p, th)
        return float(-np.mean(np.log(q[np.arange(len(y)), y] + 1e-12))) + 1e-3 * float(np.sum((th - SIFIR) ** 2))

    r = minimize(kayip, SIFIR, method="L-BFGS-B", bounds=[(0.7, 1.4), (-0.3, 0.3), (-0.3, 0.3)])
    return r.x


def metrik(q: np.ndarray, y: np.ndarray) -> dict[str, float]:
    oh = np.eye(3)[y]
    cq, co = np.cumsum(q, 1)[:, :2], np.cumsum(oh, 1)[:, :2]
    return {"n": int(len(y)), "log_loss": round(float(-np.mean(np.log(q[np.arange(len(y)), y] + 1e-12))), 6),
            "brier": round(float(np.mean(np.sum((q - oh) ** 2, 1))), 6),
            "rps": round(float(np.mean(np.sum((cq - co) ** 2, 1) / 2)), 6)}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--bas", default="2022-01-01")
    ap.add_argument("--pencere", type=int, default=730)
    args = ap.parse_args(argv)
    df = pd.read_csv(ROOT / "data" / "matches.csv", low_memory=False, parse_dates=["MatchDate"])
    x = df[["PSCHome", "PSCDraw", "PSCAway"]].to_numpy(float)
    ok = np.all(np.isfinite(x) & (x > 1), 1)
    df = df[ok].reset_index(drop=True)
    P = devig_power_batch(x[ok])
    Y = np.where(df.FTHome > df.FTAway, 0, np.where(df.FTHome == df.FTAway, 1, 2))
    aylar = pd.date_range(pd.Timestamp(args.bas), df.MatchDate.max() + pd.offsets.MonthBegin(1), freq="MS")
    kollar = {k: np.zeros_like(P) for k in ("ham", "genel", "lig", "lig_kucultulmus")}
    test_maske = np.zeros(len(df), bool)
    son_param: dict[str, list[float]] = {}
    for bas, bit in zip(aylar[:-1], aylar[1:], strict=True):
        te = (df.MatchDate >= bas) & (df.MatchDate < bit)
        tr = (df.MatchDate < bas) & (df.MatchDate >= bas - pd.Timedelta(days=args.pencere))
        if not te.any() or tr.sum() < 3000:
            continue
        egitim_kesimi_dogrula(df.MatchDate[tr], bas, etiket="lig kalibrasyonu")
        g = kestir(P[tr.to_numpy()], Y[tr.to_numpy()])
        test_maske |= te.to_numpy()
        kollar["ham"][te.to_numpy()] = P[te.to_numpy()]
        kollar["genel"][te.to_numpy()] = uygula(P[te.to_numpy()], g)
        for lig in df.Division[te].unique():
            tl = (te & (df.Division == lig)).to_numpy()
            trl = (tr & (df.Division == lig)).to_numpy()
            n = int(trl.sum())
            th = kestir(P[trl], Y[trl]) if n >= MIN_LIG else g
            w = n / (n + KUCULTME) if n >= MIN_LIG else 0.0
            kollar["lig"][tl] = uygula(P[tl], th)
            kollar["lig_kucultulmus"][tl] = uygula(P[tl], w * th + (1 - w) * g)
            son_param[lig] = [round(float(v), 4) for v in th]
        son_param["_genel"] = [round(float(v), 4) for v in g]
    y = Y[test_maske]
    sonuc = {"tarih": dt.date.today().isoformat(), "bas": args.bas, "pencere_gun": args.pencere,
             "kollar": {k: metrik(v[test_maske], y) for k, v in kollar.items()},
             "lig_logloss": {}, "son_parametreler_T_bev_bber": son_param}
    for lig in sorted(df.Division[test_maske].unique()):
        m = test_maske & (df.Division == lig).to_numpy()
        if m.sum() >= 300:
            sonuc["lig_logloss"][lig] = {k: metrik(v[m], Y[m])["log_loss"] for k, v in kollar.items()}
    ham = sonuc["kollar"]["ham"]["log_loss"]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.with_suffix(".json").write_text(json.dumps(sonuc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    iyi = sum(1 for v in sonuc["lig_logloss"].values() if v["lig_kucultulmus"] < v["ham"])
    md = [f"# Lig bazlı kalibrasyon deneyi ({sonuc['tarih']})", "",
          f"Test: {args.bas} sonrası {len(y)} maç, aylık yeniden kestirim, {args.pencere} gün pencere.", "",
          "| Kol | Log-loss | Fark (ham) | Brier | RPS |", "|---|---:|---:|---:|---:|"]
    for k, v in sonuc["kollar"].items():
        md.append(f"| {k} | {v['log_loss']:.6f} | {v['log_loss'] - ham:+.6f} | {v['brier']:.6f} | {v['rps']:.6f} |")
    md += ["", f"Küçültülmüş lig düzeltmesi {len(sonuc['lig_logloss'])} ligin {iyi} tanesinde hamdan iyi (≥300 test maçı)."]
    OUT.with_suffix(".md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
