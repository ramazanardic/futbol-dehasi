#!/usr/bin/env python3
"""Banko P ≥ 0,70 bandı hâlâ tutuyor mu? Son sonuçlarla kalibrasyon kontrolü (kural onarımı, 28 Kas 2026).

İki bağımsız kanıt:

A. **Pazar (arşiv):** data/matches.csv kapanış 1X2 ve 2,5 Alt/Üst oranlarından marjı orantılı atılmış P. Her bantta
   ortalama P ile gerçekleşen isabet karşılaştırılır. Varsayılan pencere: bu sezon (2026-07-01 →); kıyas: 2021-07-01 →.
B. **Yapay zekâ bacakları (isteğe bağlı):** yalnız etkin AI'ın `--ai-tarih` sürüm denetimindeki, sonucu
   Nesine'den doğrulanmış seçimleri; P bandına ve kurala uygunluğa göre isabet.

    python scripts/banko_bant_kontrol.py [--json reports/research/banko_bant_kontrol.json]

Bu bir rapor betiğidir; kupon kurallarını değiştirmez.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
import math
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from quantfoot.paths import ai_area

ARCHIVE = ROOT / "data" / "matches.csv"
BANDS = ((0.60, 0.65), (0.65, 0.70), (0.70, 0.75), (0.75, 0.80), (0.80, 0.85), (0.85, 1.01))


def _wilson(k: int, n: int, z: float = 1.96) -> tuple[float | None, float | None]:
    if n == 0:
        return (None, None)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (round(c - h, 4), round(c + h, 4))


def _band_table(p: pd.Series, won: pd.Series) -> list[dict]:
    out = []
    for lo, hi in BANDS:
        m = (p >= lo) & (p < hi)
        n = int(m.sum())
        k = int(won[m].sum())
        out.append({"bant": f"{lo:.2f}-{min(hi, 1.0):.2f}", "n": n, "ort_p": round(float(p[m].mean()), 4) if n else None,
                    "isabet": round(k / n, 4) if n else None, "ci95": _wilson(k, n),
                    "fark": round(k / n - float(p[m].mean()), 4) if n else None})
    m = p >= 0.70
    n = int(m.sum())
    k = int(won[m].sum())
    out.append({"bant": "≥0.70 (toplam)", "n": n, "ort_p": round(float(p[m].mean()), 4) if n else None,
                "isabet": round(k / n, 4) if n else None, "ci95": _wilson(k, n),
                "fark": round(k / n - float(p[m].mean()), 4) if n else None})
    return out


def market_check(archive: Path = ARCHIVE, since: str = "2026-07-01") -> dict:
    d = pd.read_csv(archive, low_memory=False,
                    usecols=["Division", "MatchDate", "FTHome", "FTAway", "OddHome", "OddDraw", "OddAway", "Over25", "Under25"])
    d = d[d["MatchDate"].astype(str) >= since].dropna(subset=["FTHome", "FTAway"])
    res: dict = {"pencere": since, "mac": len(d)}
    x = d.dropna(subset=["OddHome", "OddDraw", "OddAway"])
    x = x[(x[["OddHome", "OddDraw", "OddAway"]] > 1.0).all(axis=1)]
    inv = 1 / x[["OddHome", "OddDraw", "OddAway"]]
    pr = inv.div(inv.sum(axis=1), axis=0)
    p = pd.concat([pr["OddHome"], pr["OddAway"]], ignore_index=True)
    won = pd.concat([(x["FTHome"] > x["FTAway"]), (x["FTAway"] > x["FTHome"])], ignore_index=True).astype(int)
    res["ms_1_2"] = _band_table(p, won)
    y = d.dropna(subset=["Over25", "Under25"])
    y = y[(y[["Over25", "Under25"]] > 1.0).all(axis=1)]
    inv = 1 / y[["Over25", "Under25"]]
    pr = inv.div(inv.sum(axis=1), axis=0)
    tot = y["FTHome"] + y["FTAway"]
    p = pd.concat([pr["Over25"], pr["Under25"]], ignore_index=True)
    won = pd.concat([(tot > 2.5), (tot < 2.5)], ignore_index=True).astype(int)
    res["alt_ust_25"] = _band_table(p, won)
    return res


def ai_check(rows_path: Path | None = None) -> dict | None:
    if rows_path is None or not rows_path.exists():
        return None
    rows = json.loads(rows_path.read_text(encoding="utf-8"))
    if not isinstance(rows, list):
        raise ValueError("Denetim satırları bir JSON listesi olmalı")
    valid = [r for r in rows if isinstance(r, dict) and
             (type(r.get("won")) is bool or type(r.get("won")) is int and r["won"] in (0, 1))]
    if not valid:
        return None
    df = pd.DataFrame(valid).reindex(columns=["p", "won", "ihlal", "surum"])
    df["p"] = pd.to_numeric(df["p"], errors="coerce")
    df = df[df["p"].between(0, 1, inclusive="both")].copy()
    if df.empty:
        return None
    df["won"] = df["won"].astype(int)
    hard = ("yasak_aile", "beraberlik", "oran>", "oran<")  # denetim etiketleri (P bandı ihlalleri hariç)
    df["kurala_uygun"] = df["ihlal"].apply(lambda v: not any(str(x).startswith(hard) for x in (v if isinstance(v, list) else [])))
    out = {"secim": len(df), "hepsi": _band_table(df["p"], df["won"])}
    k = df[df["kurala_uygun"]]
    out["kurala_uygun_aile_oran"] = _band_table(k["p"], k["won"])
    out["yeni_surum"] = _band_table(df[df["surum"].astype(str).str.startswith("yeni")]["p"],
                                    df[df["surum"].astype(str).str.startswith("yeni")]["won"])
    return out


def to_md(rep: dict) -> str:
    def tbl(rows: list[dict]) -> list[str]:
        lines = ["| Bant | n | Ort. P | İsabet | %95 GA | Fark |", "|---|---|---|---|---|---|"]
        for r in rows:
            if not r["n"]:
                continue
            lines.append(f"| {r['bant']} | {r['n']} | {r['ort_p']:.3f} | {r['isabet']:.3f} | {r['ci95'][0]:.3f}–{r['ci95'][1]:.3f} | {r['fark']:+.3f} |")
        return lines
    L = ["# Banko P ≥ 0,70 bant kontrolü", ""]
    for m in rep["pazar"].values():
        L += [f"## A. Pazar — {m['pencere']} → ({m['mac']} maç)", "", "### MS 1 / MS 2 (marjsız kapanış P)", *tbl(m["ms_1_2"]),
              "", "### 2,5 Alt / Üst", *tbl(m["alt_ust_25"]), ""]
    if rep.get("ai"):
        a = rep["ai"]
        L += [f"## B. Yapay zekâ seçimleri ({a['secim']} sonuçlu seçim)", "", "### Hepsi", *tbl(a["hepsi"]), "",
              "### Yasak aile/oran ihlali olmayanlar", *tbl(a["kurala_uygun_aile_oran"]), "",
              "### Yeni sürüm (≥23 Kas)", *tbl(a["yeni_surum"]), ""]
    return "\n".join(L) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--json")
    ap.add_argument("--md")
    ap.add_argument("--ai-tarih", type=dt.date.fromisoformat, help="Etkin AI'ın denetim günü (YYYY-AA-GG)")
    a = ap.parse_args()
    rows = ai_area() / a.ai_tarih.isoformat() / "surum_denetimi" / "rows.json" if a.ai_tarih else None
    rep = {"pazar": {"bu_sezon": market_check(since="2026-07-01"), "son_5_sezon": market_check(since="2021-07-01")},
           "ai": ai_check(rows)}
    md = to_md(rep)
    print(md)
    if a.json:
        Path(a.json).write_text(json.dumps(rep, ensure_ascii=False, indent=2, allow_nan=False), encoding="utf-8")
    if a.md:
        Path(a.md).write_text(md, encoding="utf-8")


if __name__ == "__main__":
    main()
