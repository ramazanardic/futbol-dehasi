"""2026/27 MS 1X2 açılış oranları için kronolojik karşılaştırma."""
import argparse
from pathlib import Path
import sys

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from quantfoot.markets.devig import devig  # noqa: E402
from quantfoot.models.season_market_form import SeasonMarketForm  # noqa: E402

BANDS = [(1, 1.8), (1.8, 2.5), (2.5, 3.5), (3.5, 5), (5, np.inf)]


def quotes(row, prefix):
    odds = pd.to_numeric([row.get(prefix + s) for s in "HDA"], errors="coerce")
    return odds if np.isfinite(odds).all() and (odds > 1).all() else None


def evaluate(folder, as_of):
    records = []
    for path in sorted(folder.glob("*.csv")):
        frame = pd.read_csv(path, encoding="utf-8-sig")
        frame["day"] = pd.to_datetime(frame.Date, dayfirst=True, errors="raise").dt.date
        frame = frame[frame.day <= as_of].drop_duplicates()
        if frame.duplicated(["day", "HomeTeam", "AwayTeam"]).any():
            raise ValueError(f"Conflicting fixture rows: {path}")
        model = SeasonMarketForm()
        for day, batch in frame.groupby("day", sort=True):
            updates = []
            for row in batch.to_dict("records"):
                result = row.get("FTR")
                avg = quotes(row, "Avg")
                if result not in ("H", "D", "A") or avg is None:
                    continue
                home, away = row["HomeTeam"], row["AwayTeam"]
                market, anchor, form = model.predict(home, away, day, avg, quotes(row, "BFE"))
                y = "HDA".index(result)
                updates.append((home, away, day, anchor, y))
                offered = quotes(row, "B365")
                if offered is None:
                    continue
                closing = quotes(row, "AvgC")
                closing_p = devig(closing, method="power").probabilities if closing is not None else [np.nan] * 3
                for side, price in enumerate(offered):
                    records.append((day, path.stem, home, away, side, price, float(side == y),
                                    market[side], anchor[side], form[side], closing_p[side]))
            for update in updates:
                model.observe(*update)
    return pd.DataFrame(records, columns="day league home away side price win market anchor form closing".split())


def weekly_interval(rows, values):
    # Resample calendar weeks together, preserving same-match and matchday correlations.
    blocks = pd.DataFrame({"week": pd.to_datetime(rows.day).dt.to_period("W"), "v": values})
    weeks = blocks.groupby("week").v.agg(["sum", "count"])
    if len(weeks) < 2:
        return "—"
    idx = np.random.default_rng(2627).integers(len(weeks), size=(2000, len(weeks)))
    means = weeks["sum"].to_numpy()[idx].sum(1) / weeks["count"].to_numpy()[idx].sum(1)
    low, high = np.quantile(means, [0.025, 0.975])
    return f"[{low:+.5f}, {high:+.5f}]"


def report(frame, split):
    if frame.empty:
        raise ValueError("No eligible completed fixtures")
    lines = ["# 2026/27 maç sonu 1X2 oran karnesi", "",
             f"{frame.day.min()} – {frame.day.max()} · {len(frame)//3} maç · {frame.league.nunique()} lig.",
             "", "Oran bantları Bet365 açılış fiyatıdır (alt sınır dahil). Piyasa kıyası marjı temizlenmiş "
             "ortalama açılıştır. Konsensüs bunu varsa Betfair Exchange açılışıyla eşit log ağırlığında birleştirir. "
             "Form adayı geçmiş maçların beklenenden sapmasını kullanır (60 günlük yarı ömür, 20 maçlık öncül). "
             "Aynı günün tüm tahminleri günün sonuçlarından önce üretilir.", ""]
    for label, part in (("İlk dönem", frame[frame.day < split]), ("Son dönem", frame[frame.day >= split])):
        lines.extend([f"## {label} · {len(part)//3} maç", "",
                      "| Oran | Sonuç adayı | İsabet | Piyasa Brier | Konsensüs Brier | Form Brier | Form − piyasa %95 aralık |",
                      "|---|---:|---:|---:|---:|---:|---|"])
        for lo, hi in BANDS:
            rows = part[(part.price >= lo) & (part.price < hi)]
            if rows.empty:
                continue
            losses = rows[["market", "anchor", "form"]].sub(rows.win, axis=0).pow(2)
            interval = weekly_interval(rows, losses.form - losses.market)
            lines.append(f"| {lo:g}–{hi:g} | {len(rows)} | {rows.win.mean():.1%} | "
                         f"{losses.market.mean():.5f} | {losses.anchor.mean():.5f} | {losses.form.mean():.5f} | {interval} |")
        focus = part[part.price.between(1.8, 5, inclusive="left")].copy()
        lines.extend(["", "1,80–5,00 aralığında beklenen getirisi pozitif en iyi tek seçim/maç. "
                      "Kapanış değeri, alınan açılış oranı × marjsız ortalama kapanış olasılığı − 1.",
                      "", "| Seçim yöntemi | Seçim | İsabet | Birim getiri | Getiri %95 aralığı (ondalık) | Kapanış değeri (n) |",
                      "|---|---:|---:|---:|---|---:|"])
        for column, name in (("market", "Piyasa"), ("form", "Sezon formu")):
            focus["edge"] = focus.price * focus[column] - 1
            picks = (focus[focus.edge > 0].sort_values(["edge", "side"], ascending=[False, True])
                     .drop_duplicates(["day", "league", "home", "away"]))
            if picks.empty:
                lines.append(f"| {name} | 0 | — | — | — | — |")
                continue
            pnl = picks.price * picks.win - 1
            clv = (picks.price * picks.closing - 1).dropna()
            closing_label = f"{clv.mean():+.1%} ({len(clv)})" if len(clv) else "—"
            lines.append(f"| {name} | {len(picks)} | {picks.win.mean():.1%} | {pnl.mean():+.1%} | "
                         f"{weekly_interval(picks, pnl)} | {closing_label} |")
        lines.append("")
    lines.append("Brier düşük oldukça olasılıklar daha isabetlidir. Bant isabeti o banttaki tüm sonuçların "
                 "gerçekleşme sıklığıdır. Kısa dönem haftalık aralıklar keşif amaçlıdır. Arşiv açılış "
                 "fiyatlarının eşzamanlı alınabildiği ve işlemin gerçekleştiği doğrulanmamıştır.")
    return "\n".join(lines)


if __name__ == "__main__":
    from datetime import date

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--as-of", type=date.fromisoformat, default=date.today())
    parser.add_argument("--split", type=date.fromisoformat, default=date(2026, 11, 1))
    args = parser.parse_args()
    print(report(evaluate(ROOT / "data/global_odds/latest/season_2627", args.as_of), args.split))
