#!/usr/bin/env python3
"""Tahmin piyasası (Polymarket) maç önü fiyatlarının tahmine katkısını sızıntısız ölçer.

Girdi: ``scripts/poly_tarihce_topla.py`` çıktısı (yalnız başlamadan önceki fiyatlar) ve arşivdeki kapanış
oranları (``data/matches.csv`` Pinnacle açılış/kapanış, ``data/arsiv/keskin_borsa_2527.csv.gz`` Betfair borsası).
Sonuç Polymarket'in kendi çözümünden gelir; arşivle eşleşen maçlarda arşiv skoruyla da karşılaştırılır.

Ölçülenler (düşük log-loss daha iyi):
  1. Polymarket tek başına, başlamadan 24 s / 6 s / 1 s / 5 dk önce; hacim gruplarına göre.
  2. Aynı maçlarda Pinnacle kapanışı, Betfair kapanışı ve Polymarket; karışım ağırlığı zamana göre ayrılmış
     ilk yarıda seçilip ikinci yarıda sınanır (geleceği görmeden).
  3. Erken sinyal: Polymarket'in maç önü fiyatı Pinnacle kapanışına Pinnacle'ın erken fiyatından daha mı yakın?
  4. Ayrışma: Polymarket ile Pinnacle 5 puandan fazla ayrıştığında hangisi haklı?
"""

from __future__ import annotations

import argparse
import datetime as dt
import gzip
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from quantfoot.data.fixture_identity import fixture_similarity  # noqa: E402
from quantfoot.data.fixture_scope import excluded  # noqa: E402

EPS = 1e-6


def ll(p: np.ndarray, y: np.ndarray) -> float:
    return float(-np.mean(np.log(np.clip((p * y).sum(axis=1), EPS, 1))))


def brier(p: np.ndarray, y: np.ndarray) -> float:
    return float(np.mean(((p - y) ** 2).sum(axis=1)))


def devig(odds: list[float]) -> list[float] | None:
    try:
        inv = [1.0 / float(o) for o in odds]
    except (TypeError, ValueError, ZeroDivisionError):
        return None
    if any(not math.isfinite(x) or x <= 0 for x in inv):
        return None
    s = sum(inv)
    return [x / s for x in inv] if 0.9 < s < 1.3 else None


def poly_probs(row: dict, off: str, keys: tuple[str, ...], max_age: float) -> list[float] | None:
    vals = []
    for k in keys:
        f = (row.get("fiyat") or {}).get(k) or {}
        p, age = f.get(off), f.get(f"{off}_yas_dk")
        if p is None or age is None or age > max_age or not 0.0 < p < 1.0:
            return None
        vals.append(p)
    if len(keys) == 1:
        return [vals[0], 1.0 - vals[0]]
    s = sum(vals)
    return [v / s for v in vals] if 0.85 <= s <= 1.15 else None


def outcome(row: dict, keys: tuple[str, ...]) -> list[float] | None:
    res = row.get("sonuc") or {}
    if len(keys) == 1:
        r = res.get(keys[0])
        return None if r not in (0.0, 1.0) else [r, 1.0 - r]
    y = [res.get(k) for k in keys]
    return y if all(v in (0.0, 1.0) for v in y) and sum(y) == 1 else None


def load_poly(path: Path) -> list[dict]:
    rows = []
    with gzip.open(path, "rt", encoding="utf-8") as fd:
        for line in fd:
            r = json.loads(line)
            if excluded(r):
                continue
            rows.append(r)
    return rows


def load_archive() -> pd.DataFrame:
    m = pd.read_csv(ROOT / "data" / "matches.csv", low_memory=False)
    m = m[m["MatchDate"] >= "2024-12-01"].copy()
    m["date"] = pd.to_datetime(m["MatchDate"]).dt.date
    m = m.rename(columns={"HomeTeam": "ev", "AwayTeam": "dep"})
    keep = ["date", "Division", "ev", "dep", "FTHome", "FTAway", "PSHome", "PSDraw", "PSAway", "PSCHome", "PSCDraw",
            "PSCAway", "PSCOver25", "PSCUnder25", "PSOver25", "PSUnder25"]
    m = m[keep]
    b = pd.read_csv(ROOT / "data" / "arsiv" / "keskin_borsa_2527.csv.gz", low_memory=False)
    b["date"] = pd.to_datetime(b["tarih"]).dt.date
    b = b[["date", "ev", "dep", "hg", "ag", "bfeh", "bfed", "bfea", "bfech", "bfecd", "bfeca", "bfec_o25", "bfec_u25"]]
    return m, b


def match_rows(poly: list[dict], arch: pd.DataFrame, cols: tuple[str, str] = ("ev", "dep")) -> dict[int, pd.Series]:
    by_date: dict[dt.date, list[int]] = defaultdict(list)
    for i, d in enumerate(arch["date"]):
        by_date[d].append(i)
    out: dict[int, pd.Series] = {}
    for j, r in enumerate(poly):
        ko = dt.datetime.fromisoformat(r["kickoff_utc"])
        best, best_s = None, 0.0
        for d in {ko.date(), (ko - dt.timedelta(hours=6)).date(), (ko + dt.timedelta(hours=6)).date()}:
            for i in by_date.get(d, []):
                a = arch.iloc[i]
                s = min(fixture_similarity(r["home"], str(a[cols[0]])), fixture_similarity(r["away"], str(a[cols[1]])))
                if s > best_s:
                    best, best_s = a, s
        if best is not None and best_s >= 0.8:
            out[j] = best
    return out


def score_line(name: str, p: np.ndarray, y: np.ndarray) -> str:
    return f"| {name} | {len(y)} | {ll(p, y):.4f} | {brier(p, y):.4f} |"


def blend_oos(a: np.ndarray, b: np.ndarray, y: np.ndarray, order: np.ndarray) -> tuple[float, float, float, float]:
    """Logaritmik havuz karışımı; ağırlık ilk yarıda seçilir, ikinci yarıda sınanır."""
    idx = np.argsort(order)
    half = len(idx) // 2
    tr, te = idx[:half], idx[half:]

    def mix(w: float, rows: np.ndarray) -> np.ndarray:
        lp = (1 - w) * np.log(np.clip(a[rows], EPS, 1)) + w * np.log(np.clip(b[rows], EPS, 1))
        e = np.exp(lp)
        return e / e.sum(axis=1, keepdims=True)

    grid = np.linspace(0, 1, 21)
    w = float(grid[int(np.argmin([ll(mix(g, tr), y[tr]) for g in grid]))])
    return w, ll(a[te], y[te]), ll(mix(w, te), y[te]), float(len(te))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--poly", type=Path, required=True)
    ap.add_argument("--rapor", type=Path, default=None)
    ap.add_argument("--max-yas", type=float, default=30.0, help="Fiyat noktasının en çok yaşı (dk)")
    args = ap.parse_args(argv)

    poly = load_poly(args.poly)
    arch, bf = load_archive()
    out: list[str] = ["# Polymarket maç önü fiyatlarının ölçümü", "",
                      f"Polymarket kapanmış maç: {len(poly)}. Fiyatlar başlama saatinden önce; sonuç Polymarket çözümü.", ""]

    # 1) Polymarket tek başına
    out += ["## 1. Polymarket tek başına (1X2)", "", "| Zaman | Maç | Log-loss | Brier |", "|---|---:|---:|---:|"]
    for off, lab in (("-1440", "24 saat önce"), ("-360", "6 saat önce"), ("-60", "1 saat önce"), ("-5", "5 dk önce")):
        P, Y = [], []
        for r in poly:
            p, y = poly_probs(r, off, ("H", "D", "A"), args.max_yas), outcome(r, ("H", "D", "A"))
            if p and y:
                P.append(p), Y.append(y)
        if P:
            out.append(score_line(lab, np.array(P), np.array(Y)))
    out.append("")

    out += ["## 1b. Hacme göre (5 dk önce, 1X2)", "", "| Hacim (USD) | Maç | Log-loss | Brier |", "|---|---:|---:|---:|"]
    buckets = ((0, 10_000), (10_000, 50_000), (50_000, 250_000), (250_000, float("inf")))
    for lo, hi in buckets:
        P, Y = [], []
        for r in poly:
            v = r.get("volume_usd") or 0.0
            if not lo <= v < hi:
                continue
            p, y = poly_probs(r, "-5", ("H", "D", "A"), args.max_yas), outcome(r, ("H", "D", "A"))
            if p and y:
                P.append(p), Y.append(y)
        if P:
            out.append(score_line(f"{lo:,.0f}-{hi:,.0f}", np.array(P), np.array(Y)))
    out.append("")

    # 2) Pinnacle ve Betfair ile aynı maçlarda
    pm_match = match_rows(poly, arch)
    bf_match = match_rows(poly, bf)
    out += [f"Arşiv eşleşmesi: Pinnacle (matches.csv) {len(pm_match)}, Betfair borsası {len(bf_match)} maç.", ""]

    def head_to_head(title: str, matched: dict[int, pd.Series], odds_cols: tuple[str, ...], keys: tuple[str, ...],
                     score_cols: tuple[str, str], off: str) -> None:
        A, B, Y, T, bad = [], [], [], [], 0
        for j, a in matched.items():
            r = poly[j]
            ref = devig([a.get(c) for c in odds_cols])
            p = poly_probs(r, off, keys, args.max_yas)
            y = outcome(r, keys)
            if not (ref and p and y):
                continue
            hg, ag = a.get(score_cols[0]), a.get(score_cols[1])
            if pd.notna(hg) and pd.notna(ag):
                if len(keys) == 3:
                    ay = [float(hg > ag), float(hg == ag), float(hg < ag)]
                elif keys == ("O25",):
                    ay = [float(hg + ag > 2.5), float(hg + ag <= 2.5)]
                else:
                    ay = y
                if ay != y:
                    bad += 1
                    continue
            A.append(ref), B.append(p), Y.append(y), T.append(r["kickoff_utc"])
        if len(Y) < 30:
            out.append(f"### {title}: yetersiz örnek ({len(Y)})\n")
            return
        A, B, Y = np.array(A), np.array(B), np.array(Y)
        w, ll_a, ll_mix, nte = blend_oos(A, B, Y, np.array(T))
        out.extend([f"### {title}", "", "| Kaynak | Maç | Log-loss | Brier |", "|---|---:|---:|---:|",
                    score_line(odds_cols[0][:-4] if odds_cols[0].endswith("Home") else odds_cols[0], A, Y),
                    score_line(f"Polymarket ({off} dk)", B, Y),
                    score_line("Eşit karışım", (A + B) / 2, Y), "",
                    f"Zaman ayrımlı sınama: ilk yarıda seçilen Polymarket ağırlığı {w:.2f}; ikinci yarıda ({int(nte)} maç) "
                    f"referans {ll_a:.4f} → karışım {ll_mix:.4f} (fark {ll_mix - ll_a:+.4f}). "
                    f"Sonucu arşivle çelişen {bad} maç dışarıda.", ""])
        # Ayrışma
        gap = np.abs(A - B).max(axis=1)
        sel = gap >= 0.05
        if sel.sum() >= 20:
            out.append(f"Ayrışma ≥5 puan: {int(sel.sum())} maç; referans {ll(A[sel], Y[sel]):.4f}, "
                       f"Polymarket {ll(B[sel], Y[sel]):.4f}.\n")

    head_to_head("1X2: Pinnacle kapanış vs Polymarket 5 dk önce", pm_match, ("PSCHome", "PSCDraw", "PSCAway"),
                 ("H", "D", "A"), ("FTHome", "FTAway"), "-5")
    head_to_head("1X2: Pinnacle kapanış vs Polymarket 1 saat önce", pm_match, ("PSCHome", "PSCDraw", "PSCAway"),
                 ("H", "D", "A"), ("FTHome", "FTAway"), "-60")
    head_to_head("1X2: Pinnacle erken (PS) vs Polymarket 6 saat önce", pm_match, ("PSHome", "PSDraw", "PSAway"),
                 ("H", "D", "A"), ("FTHome", "FTAway"), "-360")
    head_to_head("1X2: Betfair borsa kapanış vs Polymarket 5 dk önce", bf_match, ("bfech", "bfecd", "bfeca"),
                 ("H", "D", "A"), ("hg", "ag"), "-5")
    head_to_head("Ü/A 2,5: Pinnacle kapanış vs Polymarket 5 dk önce", pm_match, ("PSCOver25", "PSCUnder25"),
                 ("O25",), ("FTHome", "FTAway"), "-5")
    head_to_head("Ü/A 2,5: Betfair kapanış vs Polymarket 5 dk önce", bf_match, ("bfec_o25", "bfec_u25"),
                 ("O25",), ("hg", "ag"), "-5")

    # 3) Erken sinyal: Polymarket erken fiyatı Pinnacle kapanışını Pinnacle erken fiyatından iyi mi tahmin ediyor?
    D_ps, D_pm, n = [], [], 0
    for j, a in pm_match.items():
        close = devig([a.get(c) for c in ("PSCHome", "PSCDraw", "PSCAway")])
        early = devig([a.get(c) for c in ("PSHome", "PSDraw", "PSAway")])
        p = poly_probs(poly[j], "-360", ("H", "D", "A"), 90.0) or poly_probs(poly[j], "-1440", ("H", "D", "A"), 240.0)
        if close and early and p:
            D_ps.append(np.abs(np.array(early) - np.array(close)).sum())
            D_pm.append(np.abs(np.array(p) - np.array(close)).sum())
            n += 1
    if n >= 30:
        D_ps, D_pm = np.array(D_ps), np.array(D_pm)
        out += ["## 3. Erken sinyal (kapanışa uzaklık, düşük iyi)", "",
                f"{n} maç: Pinnacle erken fiyatı {D_ps.mean():.4f}, Polymarket 6-24 s önce {D_pm.mean():.4f}; "
                f"Polymarket daha yakın olan maç oranı %{100 * (D_pm < D_ps).mean():.1f}.", ""]
        # Yön: Polymarket erken fiyatının Pinnacle erkenden farkı kapanış hareketini öngörüyor mu?
        mv, sg = [], []
        for j, a in pm_match.items():
            close = devig([a.get(c) for c in ("PSCHome", "PSCDraw", "PSCAway")])
            early = devig([a.get(c) for c in ("PSHome", "PSDraw", "PSAway")])
            p = poly_probs(poly[j], "-360", ("H", "D", "A"), 90.0) or poly_probs(poly[j], "-1440", ("H", "D", "A"), 240.0)
            if close and early and p:
                mv.extend(np.array(close) - np.array(early))
                sg.extend(np.array(p) - np.array(early))
        mv, sg = np.array(mv), np.array(sg)
        big = np.abs(sg) >= 0.02
        if big.sum() >= 20:
            hit = float(np.mean(np.sign(mv[big]) == np.sign(sg[big])))
            out.append(f"Polymarket Pinnacle erkenden ≥2 puan ayrıştığında kapanış aynı yöne gitti: %{100 * hit:.1f} "
                       f"({int(big.sum())} taraf); korelasyon {np.corrcoef(mv, sg)[0, 1]:.3f}.\n")

    text = "\n".join(out)
    print(text)
    if args.rapor:
        args.rapor.parent.mkdir(parents=True, exist_ok=True)
        args.rapor.write_text(text + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
