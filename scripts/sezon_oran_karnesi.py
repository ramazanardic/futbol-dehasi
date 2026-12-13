"""2026/27 MS 1X2 açılış oranları için kronolojik karşılaştırma."""
import argparse
from pathlib import Path
import sys

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from quantfoot.data.fixture_scope import excluded
from quantfoot.markets.devig import devig  # noqa: E402
from quantfoot.models.season_market_form import SeasonMarketForm  # noqa: E402

from quantfoot.models.pi_ratings import PiRatingsModel
from quantfoot.models.kapanis_motoru import MIN_EDGE, MAX_EDGE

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
        ratings = PiRatingsModel()
        for day, batch in frame.groupby("day", sort=True):
            updates = []
            results = []
            for row in batch.to_dict("records"):
                if excluded(row) or excluded({"league": path.stem}):
                    continue
                home, away = row["HomeTeam"], row["AwayTeam"]
                result = row.get("FTR")
                if result in ("H", "D", "A") and pd.notna(row.get("FTHG")) and pd.notna(row.get("FTAG")):
                    results.append((home, away, row["FTHG"], row["FTAG"]))
                avg = quotes(row, "Avg")
                if result not in ("H", "D", "A") or avg is None:
                    continue
                market, anchor, form = model.predict(home, away, day, avg, quotes(row, "BFE"))
                y = "HDA".index(result)
                updates.append((home, away, day, anchor, y))
                offered = quotes(row, "B365")
                if offered is None:
                    continue
                independent = ratings.predict_match(home, away)["1x2"]
                pi = np.array([independent[key] for key in ("home", "draw", "away")])
                blend = market ** 0.90 * pi ** 0.10
                blend /= blend.sum()
                closing = quotes(row, "AvgC")
                closing_p = devig(closing, method="power").probabilities if closing is not None else [np.nan] * 3
                for side, price in enumerate(offered):
                    records.append((day, path.stem, home, away, side, price, float(side == y),
                                    market[side], anchor[side], form[side], closing_p[side], pi[side], blend[side]))
            for result_row in results:
                ratings.update(*result_row)
            for update in updates:
                model.observe(*update)
    return pd.DataFrame(records, columns="day league home away side price win market anchor form closing pi blend".split())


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


def frozen_blend(frame, split):
    """Fit convex weights on pre-split matches only, then score the frozen model."""
    names = ["market", "form", "pi"]
    ordered = frame.sort_values(["day", "league", "home", "away", "side"])
    train = ordered[ordered.day < split]
    test = ordered[ordered.day >= split]
    if train.empty or test.empty:
        return []
    # Each match contributes one log probability, the probability of its observed outcome.
    true_probs = train.loc[train.win == 1, names].to_numpy()
    candidates = [(m / 20, f / 20, (20 - m - f) / 20)
                  for m in range(20, -1, -1) for f in range(20 - m, -1, -1)]
    weights = min(candidates, key=lambda w: -np.log(np.maximum(true_probs @ w, 1e-12)).mean())
    predictions = test[names].to_numpy() @ weights
    lines = ["## Sabit ağırlıklı modelin dönem dışı testi", "",
             f"Eğitim {len(train)//3} maç, test {len(test)//3} maç. Eğitimde log-loss en düşük olacak şekilde "
             f"%5 adımlarla seçilen ağırlıklar: piyasa %{100*weights[0]:.0f}, form %{100*weights[1]:.0f}, "
             f"Pi %{100*weights[2]:.0f}. Test döneminde bu ağırlıklar sabit kalır. "
             "Takım formu ve Pi reytingleri yalnız önceki günlerin sonuçlarıyla güncellenir.", "",
             "| Model | Maç | MS isabeti | Brier (1X2) | Log-loss |",
             "|---|---:|---:|---:|---:|"]
    actual = test.win.to_numpy().reshape(-1, 3)
    for label, v in (("Açılış piyasası", test.market.to_numpy()), ("Öğrenilmiş karışım", predictions)):
        probs = v.reshape(-1, 3)
        hit = (probs.argmax(axis=1) == actual.argmax(axis=1)).mean()
        brier = np.square(probs - actual).sum(axis=1).mean()
        loss = -np.log(np.maximum(probs[actual == 1], 1e-12)).mean()
        lines.append(f"| {label} | {len(probs)} | {hit:.1%} | {brier:.5f} | {loss:.5f} |")
    return lines + [""]


def report(frame, split):
    if frame.empty:
        raise ValueError("No eligible completed fixtures")
    lines = ["# 2026/27 maç sonu 1X2 oran karnesi", "",
             f"{frame.day.min()} – {frame.day.max()} · {len(frame)//3} maç · {frame.league.nunique()} lig. Son dönem {split} tarihinde başlar.",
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
    lines.extend(["## Bağımsız takım gücü deneyi · 1,80 ≤ oran < 5,00", "",
                  "Pi reytingi her ligde sezon başında sıfırdan başlar ve sadece önceki günlerin skorlarını kullanır. "
                  "Karma tahmin, açılış piyasasına %10 Pi ağırlığı ekler (logaritmik havuz). "
                  "Brier ve piyasa farkı aynı sonuç adaylarından hesaplanır. Getiri için maç başına en fazla bir seçim, "
                  f"beklenen getiri aralığı [{MIN_EDGE:.0%}, {MAX_EDGE:.0%}). Kapanış yalnızca ölçümde kullanılır.",
                  "", "| Dönem | Model | Brier | Fark %95 aralık | Seçim | İsabet | Getiri | Kapanış değeri |",
                  "|---|---|---:|---|---:|---:|---:|---:|"])
    for label, part in (("İlk", frame[frame.day < split]), ("Son", frame[frame.day >= split])):
        band = part[part.price.between(1.8, 5, inclusive="left")]
        if band.empty:
            continue
        baseline = (band.market - band.win) ** 2
        for column, title in (("market", "Piyasa"), ("pi", "Pi"), ("blend", "Karma")):
            loss = (band[column] - band.win) ** 2
            interval = weekly_interval(band, loss - baseline) if column != "market" else "—"
            ranked = band.assign(edge=band.price * band[column] - 1)
            picks = (ranked[ranked.edge.between(MIN_EDGE, MAX_EDGE, inclusive="left")]
                     .sort_values(["edge", "side"], ascending=[False, True])
                     .drop_duplicates(["day", "league", "home", "away"]))
            metrics = "— | — | —"
            if len(picks):
                clv = (picks.price * picks.closing - 1).dropna()
                closing = f"{clv.mean():+.1%} ({len(clv)})" if len(clv) else "—"
                metrics = f"{picks.win.mean():.1%} | {(picks.price * picks.win - 1).mean():+.1%} | {closing}"
            lines.append(f"| {label} | {title} | {loss.mean():.6f} | {interval} | {len(picks)} | {metrics} |")
    lines.append("")
    lines.extend(frozen_blend(frame, split))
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
