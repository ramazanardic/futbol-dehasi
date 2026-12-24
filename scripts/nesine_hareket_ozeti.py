"""Summarize observed intraday movements for one Istanbul fixture date."""
import argparse
from collections import defaultdict
from datetime import date, datetime, timedelta
from math import isfinite
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from quantfoot.data.fixture_scope import excluded
from quantfoot.evaluation import ileri_kayit as ik, nesine_kayit as nk


def summarize(rows, day):
    paths = defaultdict(dict)
    matches = {}
    for r in rows:
        if excluded(r):
            continue
        try:
            stamp, ko = ik.utc(r["t"]), ik.utc(r["ko"])
        except (TypeError, ValueError, KeyError):
            continue
        if ko.astimezone(ik.TSI).date() != day or stamp >= ko or r.get("kod") is None:
            continue
        key = (r["kod"], ko)
        matches[key] = f"{r.get('home') or '?'} – {r.get('away') or '?'}"
        for market, price in nk.piyasa(r).items():
            if isfinite(price) and price > 1:
                paths[key, market][stamp] = price
    moves = []
    for (key, market), observations in paths.items():
        prices = [price for _, price in sorted(observations.items())]
        changes = [b - a for a, b in zip(prices, prices[1:]) if a != b]
        if not changes:
            continue
        turns = sum(x*y < 0 for x, y in zip(changes, changes[1:]))
        moves.append((max(prices)/min(prices)-1, matches[key], market, prices[0], min(prices),
                      max(prices), prices[-1], turns, max(observations)))
    return len(matches), sorted(moves, reverse=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gun", type=date.fromisoformat, default=datetime.now(ik.TSI).date())
    args = parser.parse_args()
    rows = nk.oku(ROOT / "data/nesine_kayit", (args.gun - timedelta(days=7)).isoformat())
    n, moves = summarize(rows, args.gun)
    if not n:  # bilgisayardaki oran kaydı kapalıyken her gün "0 maç" sayfası birikmesin
        print(f"Nesine oran kaydı yok ({args.gun}); hareket sayfası yazılmadı")
        return
    lines = [f"# Nesine oran hareketleri · {args.gun}", "",
             f"Başlama günü TSİ. Maç öncesi kaydı bulunan {n} maç. Dört ana pazar grubunda oranı değişmiş "
             f"{len(moves)} maç-seçim çifti. Bunların {sum(m[7] > 0 for m in moves)} tanesinde yön değişti.",
             "", "En geniş 20 hareket. Genişlik, gözlenen en yüksek oranın en düşük orana göre yüzde farkıdır. "
             "İlk ve son, arşivde gözlenen fiyatlardır. Son gözlem saati TSİ olarak verilir.", "",
             "| Maç | Seçim | İlk | En düşük | En yüksek | Son | Genişlik | Yön değişimi | Son gözlem |",
             "|---|---|---:|---:|---:|---:|---:|---:|---|"]
    for width, match, market, first, low, high, last, turns, end in moves[:20]:
        lines.append(f"| {match} | {market} | {first:.2f} | {low:.2f} | {high:.2f} | {last:.2f} | "
                     f"{width:.1%} | {turns} | {end.astimezone(ik.TSI):%d.%m %H:%M} |")
    out = ROOT / "reports/ileri_kayit/nesine_hareket" / f"{args.gun}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
