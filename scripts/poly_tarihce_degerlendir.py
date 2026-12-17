#!/usr/bin/env python3
"""Tahmin piyasası (Polymarket) maç önü fiyatlarının tahmine katkısını sızıntısız ölçer.

Girdi: ``scripts/poly_tarihce_topla.py`` çıktısı (yalnız başlamadan önceki fiyatlar) ve arşivdeki kapanış
oranları (``data/matches.csv`` Pinnacle açılış/kapanış, ``data/arsiv/keskin_borsa_2527.csv.gz`` Betfair borsası).
Sonuç Polymarket'in kendi çözümünden gelir; arşivle eşleşen maçlarda arşiv skoruyla da karşılaştırılır.

Ölçülenler (düşük log-loss daha iyi):
  1. Polymarket tek başına, başlamadan 24 s / 6 s / 1 s / 5 dk önce; hacim gruplarına göre.
  2. Aynı maçlarda Pinnacle ve Betfair borsası (erken ve kapanış) ile Polymarket; karışım ağırlığı zamana göre
     ayrılmış ilk yarıda seçilip ikinci yarıda sınanır (geleceği görmeden). Ayrışan maçlarda hangisi haklı.
  3. Erken sinyal: Polymarket'in maç önü fiyatı Pinnacle kapanışına Pinnacle'ın erken fiyatından daha mı yakın?
  4. Betfair kapanışına göre eşli fark (hacim dilimleri), beraberlik/favori sapması ve kalibrasyon.
  5. Erken sinyal Betfair ile: Polymarket'in football-data Betfair fiyatından farkı kapanış yönünü öngörüyor mu?
  6. Kalshi (saatlik fiyat): tek başına, aynı maçlarda Polymarket ve Betfair kapanışıyla; karışım ve eşli fark.

    python scripts/poly_tarihce_degerlendir.py      # reports/research/polymarket_olcum.md
"""

from __future__ import annotations

import argparse
import functools
import datetime as dt
import gzip
import json
import math
import re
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


@functools.lru_cache(maxsize=None)
def _sim(a: str, b: str) -> float:
    return fixture_similarity(a, b)


def match_rows(poly: list[dict], arch: pd.DataFrame, cols: tuple[str, str] = ("ev", "dep")) -> dict[int, pd.Series]:
    by_date: dict[dt.date, list[tuple[int, str, str]]] = defaultdict(list)
    for i, (d, h, a) in enumerate(zip(arch["date"], arch[cols[0]].astype(str), arch[cols[1]].astype(str))):
        by_date[d].append((i, h, a))
    out: dict[int, pd.Series] = {}
    for j, r in enumerate(poly):
        ko = dt.datetime.fromisoformat(r["kickoff_utc"])
        best, best_s = None, 0.0
        for d in {ko.date(), (ko - dt.timedelta(hours=6)).date(), (ko + dt.timedelta(hours=6)).date()}:
            for i, h, a in by_date.get(d, []):
                s1 = _sim(r["home"], h)
                if s1 <= best_s:
                    continue
                s = min(s1, _sim(r["away"], a))
                if s > best_s:
                    best, best_s = i, s
        if best is not None and best_s >= 0.8:
            out[j] = arch.iloc[best]
    return out


def _iso(v) -> dt.datetime | None:
    try:
        t = dt.datetime.fromisoformat(str(v).replace("Z", "+00:00"))
    except ValueError:
        return None
    return t if t.tzinfo else t.replace(tzinfo=dt.timezone.utc)


def _kalshi_women(r: dict) -> bool:
    """Kadın ligleri (AGENTS.md): seri adı/kodu ya da başlık kadınları gösteriyorsa dışarıda."""
    ticker = str(r.get("series") or "")
    if re.search(r"W(GAME)?$", ticker) or re.search(r"(NWSL|WSL|WOMEN|FEMIN|LIGAF|WDBBL)", ticker, re.I):
        return True
    return excluded({"name": " ".join(str(r.get(k) or "") for k in ("title", "series_title")), "home": str(r.get("yes_sub_title") or "")})


def _num(v):
    try:
        x = float(v)
    except (TypeError, ValueError):
        return None
    if x > 1.0:
        x /= 100.0
    return x if 0.0 < x < 1.0 else None


def _kalshi_price(c: dict) -> float | None:
    bid, ask, last = _num(c.get("bid")), _num(c.get("ask")), _num(c.get("p"))
    if bid is not None and ask is not None and 0 <= ask - bid <= 0.10:
        return (bid + ask) / 2
    return last


def load_kalshi(path: Path, poly: list[dict]) -> list[dict]:
    """Kalshi GAME piyasalarını (ev/beraberlik/deplasman ayrı piyasalar) Polymarket biçiminde maç kaydına çevirir.

    Başlama saati aynı maçın Polymarket kaydından alınır (Kalshi zaman alanları maç bitişine göre); eşleşmeyen
    maçlar dışarıda kalır, böylece fiyat noktaları başlamadan öncedir.
    """
    events: dict[str, list[dict]] = defaultdict(list)
    with gzip.open(path, "rt", encoding="utf-8") as fd:
        for line in fd:
            r = json.loads(line)
            if _kalshi_women(r):
                continue
            events[r.get("event_ticker")].append(r)
    by_date: dict[dt.date, list[int]] = defaultdict(list)
    for j, p in enumerate(poly):
        by_date[dt.datetime.fromisoformat(p["kickoff_utc"]).date()].append(j)
    out = []
    for ev, mk in events.items():
        tie = [m for m in mk if str(m.get("yes_sub_title", "")).strip().lower() in ("tie", "draw")]
        teams = [m for m in mk if m not in tie]
        if len(tie) != 1 or len(teams) != 2:
            continue
        ref = _iso(mk[0].get("occurrence_datetime") or mk[0].get("expected_expiration_time"))
        if ref is None:
            continue
        t1, t2 = str(teams[0].get("yes_sub_title")), str(teams[1].get("yes_sub_title"))
        best, best_s, swap = None, 0.0, False
        for d in {ref.date(), (ref - dt.timedelta(days=1)).date()}:
            for j in by_date.get(d, []):
                p = poly[j]
                s_a = min(_sim(p["home"], t1), _sim(p["away"], t2))
                s_b = min(_sim(p["home"], t2), _sim(p["away"], t1))
                if max(s_a, s_b) > best_s:
                    best, best_s, swap = j, max(s_a, s_b), s_b > s_a
        if best is None or best_s < 0.8:
            continue
        p = poly[best]
        home_m, away_m = (teams[1], teams[0]) if swap else (teams[0], teams[1])
        ko = dt.datetime.fromisoformat(p["kickoff_utc"])
        rec = {"kickoff_utc": p["kickoff_utc"], "home": p["home"], "away": p["away"], "poly_j": best,
               "volume": sum(float(m.get("volume") or 0) for m in mk), "fiyat": {}, "sonuc": {}}
        for key, m in (("H", home_m), ("D", tie[0]), ("A", away_m)):
            res = str(m.get("result", "")).lower()
            rec["sonuc"][key] = 1.0 if res == "yes" else 0.0 if res == "no" else None
            f = {}
            mum = sorted((c for c in m.get("mum") or [] if c.get("t")), key=lambda c: c["t"])
            for off in (-1440, -360, -60, 0):
                cut = ko.timestamp() + off * 60
                prev = [c for c in mum if c["t"] <= cut]
                for c in reversed(prev):
                    pr = _kalshi_price(c)
                    if pr is not None:
                        f[str(off)] = pr
                        f[f"{off}_yas_dk"] = (cut - c["t"]) / 60.0
                        break
            rec["fiyat"][key] = f
        out.append(rec)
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
    ap.add_argument("--poly", type=Path, default=ROOT / "data" / "arsiv" / "polymarket_mac_oncesi.jsonl.gz")
    ap.add_argument("--rapor", type=Path, default=ROOT / "reports" / "research" / "polymarket_olcum.md")
    ap.add_argument("--max-yas", type=float, default=30.0, help="Fiyat noktasının en çok yaşı (dk)")
    ap.add_argument("--kalshi", type=Path, default=ROOT / "data" / "arsiv" / "kalshi_mac_oncesi.jsonl.gz",
                    help="Kalshi tarihçesi (yoksa 6. bölüm atlanır)")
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

    # 4) Betfair ile ek sınamalar (Pinnacle kapanışı arşivde 2026-02 sonrası yok)
    for off in ("-60", "-360", "-1440"):
        head_to_head(f"1X2: Betfair borsa kapanış vs Polymarket {off} dk", bf_match, ("bfech", "bfecd", "bfeca"),
                     ("H", "D", "A"), ("hg", "ag"), off)
    head_to_head("1X2: Betfair borsa erken vs Polymarket 6 saat önce", bf_match, ("bfeh", "bfed", "bfea"),
                 ("H", "D", "A"), ("hg", "ag"), "-360")

    def paired(off: str, max_age: float):
        rows = []
        for j, a in bf_match.items():
            close = devig([a.get(c) for c in ("bfech", "bfecd", "bfeca")])
            p = poly_probs(poly[j], off, ("H", "D", "A"), max_age)
            y = outcome(poly[j], ("H", "D", "A"))
            if close and p and y:
                rows.append((poly[j], np.array(close), np.array(p), np.array(y)))
        return rows

    pr = paired("-5", args.max_yas)
    if len(pr) >= 100:
        out += ["## 4. Polymarket 5 dk önce, Betfair kapanışına göre (eşli)", "",
                "| Hacim (USD) | Maç | Betfair LL | Polymarket LL | Fark |", "|---|---:|---:|---:|---:|"]
        for lo, hi in buckets:
            sel = [(c, p, y) for r, c, p, y in pr if lo <= (r.get("volume_usd") or 0.0) < hi]
            if len(sel) >= 50:
                C, P, Y = (np.array(x) for x in zip(*sel))
                out.append(f"| {lo:,.0f}-{hi:,.0f} | {len(sel)} | {ll(C, Y):.4f} | {ll(P, Y):.4f} | {ll(P, Y) - ll(C, Y):+.4f} |")
        C = np.array([c for _, c, _, _ in pr]); P = np.array([p for _, _, p, _ in pr]); Y = np.array([y for *_, y in pr])
        out += ["", f"Beraberlik ortalaması: Betfair {C[:, 1].mean():.3f}, Polymarket {P[:, 1].mean():.3f}, gerçek {Y[:, 1].mean():.3f}.",
                f"Favori ortalaması: Betfair {C.max(axis=1).mean():.3f}, Polymarket {P[np.arange(len(P)), C.argmax(axis=1)].mean():.3f}, "
                f"gerçek {Y[np.arange(len(Y)), C.argmax(axis=1)].mean():.3f}.", ""]
        out += ["Kalibrasyon (Polymarket olasılık dilimi, tüm taraflar):", "",
                "| Dilim | Taraf | Polymarket ort. | Betfair ort. | Gerçek |", "|---|---:|---:|---:|---:|"]
        pf, cf_, yf = P.ravel(), C.ravel(), Y.ravel()
        for lo, hi in ((0, .1), (.1, .2), (.2, .3), (.3, .4), (.4, .5), (.5, .6), (.6, .7), (.7, .8), (.8, 1.01)):
            m = (pf >= lo) & (pf < hi)
            if m.sum() >= 30:
                out.append(f"| {lo:.1f}-{min(hi, 1):.1f} | {int(m.sum())} | {pf[m].mean():.3f} | {cf_[m].mean():.3f} | {yf[m].mean():.3f} |")
        out.append("")
        gap = np.abs(C - P).max(axis=1)
        for g in (0.03, 0.05, 0.08):
            m = gap >= g
            if m.sum() >= 20:
                out.append(f"Ayrışma ≥{int(g * 100)} puan: {int(m.sum())} maç, Betfair {ll(C[m], Y[m]):.4f}, "
                           f"Polymarket {ll(P[m], Y[m]):.4f}, ortalama {ll((C[m] + P[m]) / 2, Y[m]):.4f}.")
        out.append("")

    # 5) Erken sinyal Betfair ile: Polymarket'in Betfair erkenden farkı Betfair kapanış hareketini öngörüyor mu?
    out += ["## 5. Erken sinyal (Betfair erken → kapanış)", ""]
    for off, age in (("-1440", 240.0), ("-360", 180.0), ("-60", 60.0)):
        mv, sg, de, dp = [], [], [], []
        for j, a in bf_match.items():
            close = devig([a.get(c) for c in ("bfech", "bfecd", "bfeca")])
            early = devig([a.get(c) for c in ("bfeh", "bfed", "bfea")])
            p = poly_probs(poly[j], off, ("H", "D", "A"), age)
            if close and early and p:
                close, early, p = np.array(close), np.array(early), np.array(p)
                mv.extend(close - early); sg.extend(p - early)
                de.append(np.abs(early - close).sum()); dp.append(np.abs(p - close).sum())
        if len(de) < 50:
            continue
        mv, sg = np.array(mv), np.array(sg)
        line = (f"Polymarket {off} dk, {len(de)} maç: kapanışa uzaklık Betfair erken {np.mean(de):.4f}, Polymarket {np.mean(dp):.4f}; "
                f"korelasyon {np.corrcoef(mv, sg)[0, 1]:.3f}")
        for th in (0.02, 0.04):
            big = np.abs(sg) >= th
            if big.sum() >= 20:
                line += f"; ≥{int(th * 100)} puan ayrışınca aynı yön %{100 * np.mean(np.sign(mv[big]) == np.sign(sg[big])):.1f} ({int(big.sum())} taraf)"
        out.append(line + ".")
    out.append("")

    # 6) Kalshi: saatlik fiyat; başlama saati aynı maçın Polymarket kaydından
    if args.kalshi and args.kalshi.exists():
        ks = load_kalshi(args.kalshi, poly)
        out += ["## 6. Kalshi", "", f"Polymarket kaydıyla eşleşen Kalshi maçı: {len(ks)} (fiyatlar saatlik, en çok 60 dk eski).", "",
                "| Zaman | Maç | Log-loss | Brier |", "|---|---:|---:|---:|"]
        for off, lab in (("-1440", "24 saat önce"), ("-360", "6 saat önce"), ("-60", "1 saat önce"), ("0", "son saat")):
            P, Y = [], []
            for r in ks:
                pr, y = poly_probs(r, off, ("H", "D", "A"), 60.0), outcome(r, ("H", "D", "A"))
                if pr and y:
                    P.append(pr), Y.append(y)
            if P:
                out.append(score_line(lab, np.array(P), np.array(Y)))
        out.append("")

        def trio(title: str, k_off: str, p_off: str, ref_cols: tuple[str, ...] | None) -> None:
            K, Pm, R, Y, T = [], [], [], [], []
            for r in ks:
                j = r["poly_j"]
                kp = poly_probs(r, k_off, ("H", "D", "A"), 60.0)
                pp = poly_probs(poly[j], p_off, ("H", "D", "A"), max(args.max_yas, 60.0))
                y, py = outcome(r, ("H", "D", "A")), outcome(poly[j], ("H", "D", "A"))
                if not (kp and pp and y) or y != py:
                    continue
                if ref_cols:
                    a = bf_match.get(j)
                    ref = devig([a.get(c) for c in ref_cols]) if a is not None else None
                    if not ref:
                        continue
                    R.append(ref)
                K.append(kp), Pm.append(pp), Y.append(y), T.append(r["kickoff_utc"])
            if len(Y) < 30:
                out.append(f"### {title}: yetersiz örnek ({len(Y)})\n")
                return
            K, Pm, Y, T = np.array(K), np.array(Pm), np.array(Y), np.array(T)
            d = np.log(np.clip((K * Y).sum(1), EPS, 1)) - np.log(np.clip((Pm * Y).sum(1), EPS, 1))
            lines = [f"### {title}", "", "| Kaynak | Maç | Log-loss | Brier |", "|---|---:|---:|---:|"]
            if ref_cols:
                R = np.array(R)
                lines.append(score_line("Betfair kapanış", R, Y))
            lines += [score_line(f"Kalshi ({k_off} dk)", K, Y), score_line(f"Polymarket ({p_off} dk)", Pm, Y), ""]
            lines.append(f"Eşli fark (Polymarket − Kalshi log-loss): {np.mean(d):+.4f} ± {np.std(d, ddof=1) / math.sqrt(len(d)):.4f} (1 SH).")
            if ref_cols:
                w, a0, a1, n = blend_oos(R, K, Y, T)
                lines.append(f"Betfair kapanışına Kalshi karışımı: ilk yarıda seçilen ağırlık {w:.2f}; ikinci yarıda ({int(n)} maç) "
                             f"{a0:.4f} → {a1:.4f} (fark {a1 - a0:+.4f}).")
            else:
                w, a0, a1, n = blend_oos(Pm, K, Y, T)
                lines.append(f"Polymarket'e Kalshi karışımı: ilk yarıda seçilen ağırlık {w:.2f}; ikinci yarıda ({int(n)} maç) "
                             f"{a0:.4f} → {a1:.4f} (fark {a1 - a0:+.4f}).")
            gap = np.abs(K - Pm).max(axis=1)
            sel = gap >= 0.04
            if sel.sum() >= 20:
                lines.append(f"Kalshi ile Polymarket ≥4 puan ayrışınca ({int(sel.sum())} maç): Kalshi {ll(K[sel], Y[sel]):.4f}, "
                             f"Polymarket {ll(Pm[sel], Y[sel]):.4f}.")
            out.extend(lines + [""])

        trio("Kalshi son saat vs Polymarket 1 saat önce", "0", "-60", None)
        trio("Kalshi 6 saat önce vs Polymarket 6 saat önce", "-360", "-360", None)
        trio("Kalshi son saat, Polymarket 5 dk önce ve Betfair kapanış", "0", "-5", ("bfech", "bfecd", "bfeca"))
        trio("Kalshi 6 saat önce, Polymarket 6 saat önce ve Betfair kapanış", "-360", "-360", ("bfech", "bfecd", "bfeca"))

    text = "\n".join(out)
    print(text)
    if args.rapor:
        args.rapor.parent.mkdir(parents=True, exist_ok=True)
        args.rapor.write_text(text + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
