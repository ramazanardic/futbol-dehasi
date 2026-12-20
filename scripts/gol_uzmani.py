"""Evaluate the three goal markets chronologically and fit the shadow model."""

import json
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.data.fixture_scope import kadin_disi
from quantfoot.models import yari_motoru as ym
from quantfoot.models.kapanis_motoru import market_probabilities
from pazar_karnesi import load_archive, btts_calibrated_grids
from yari_motoru_backtest import priced_grids, fit_upto

LABELS = ("2.5 Üst", "KG Var", "2.5 Üst + KG Var")


def baseline():
    """Replay the benchmark with KG and score factors trained before each July."""
    df = kadin_disi(load_archive()).dropna(subset=["Division", "HomeTeam", "AwayTeam"])
    df = df.drop_duplicates(["MatchDate", "Division", "HomeTeam", "AwayTeam"], keep=False)
    priced, raw = priced_grids(df)
    chunks = []
    for year in sorted(priced.season.unique())[1:]:
        grids, _ = btts_calibrated_grids(priced, raw, year)
        params = fit_upto(df, priced, grids, year)
        mask = priced.season == year
        grid = ym.apply_score_factors(grids[mask], params.full_score_factors)
        probs = market_probabilities(grid)
        chunk = priced.loc[mask].copy()
        for label in (*LABELS, "MS 1", "MS 2"):
            chunk[label] = probs[label]
        chunks.append(chunk)
        print(year, len(chunk), flush=True)
    import pandas as pd

    return pd.concat(chunks, ignore_index=True)


def evaluate(priced, archive):
    """Each specialist sees only earlier seasons' out-of-sample forecasts."""
    from quantfoot.models import gol_uzmani as model
    from quantfoot.evaluation.metrics import bootstrap_means

    index = model.history(archive)
    features = [model.form(index, r.Division, r.HomeTeam, r.AwayTeam, r.MatchDate.date()) for r in priced.itertuples()]
    keep = np.array([v is not None for v in features])
    rows = priced.loc[keep].reset_index(drop=True)
    base = rows[list(LABELS)].to_numpy()
    design = model.design(base, (rows["MS 1"] - rows["MS 2"]).to_numpy(), [v for v in features if v is not None])
    h, a = rows.FTHome.to_numpy(), rows.FTAway.to_numpy()
    y = model.EVENTS[(h + a > 2).astype(int) + 2 * ((h > 0) & (a > 0))]
    years = rows.season.to_numpy()
    dates = rows.MatchDate.to_numpy()
    candidate = np.full_like(base, np.nan)
    for year in sorted(set(years[years >= 2023])):
        tr, te = years < year, years == year
        weights = model.fit(base[tr], design[tr], y[tr])
        candidate[te] = model.predict(base[te], design[te], weights)
    mask = years >= 2023
    lines = [
        "# Gol uzmanı v1 · geçmiş sezon deneyi",
        "",
        f"Son maç günümüz {rows.MatchDate.max():%d.%m.%Y}. 2023/24 sezonundan itibaren "
        f"{int(mask.sum())} maç karşılaştırıldı. Fiyatı uygun {int((priced.season >= 2023).sum())} maç arasından "
        "iki taraf için en az beş geçmiş karşılaşması olanlar alındı.",
        "",
        "Her temmuzda hem referansın KG ve skor düzeltmesi hem uzman katsayıları önceki sezonlardan öğrenilir. "
        "Fiyatlar arşivdeki Pinnacle, eksikse aynı satırdaki genel oranlardır. Canlı saatleri taklit etmez. "
        "Maçlar tarihe göre ayrıldı. Gün bazında eşli bootstrap için 2.000 tekrar kullanıldı.",
        "",
        "Her çiftte ilk değer Kapanış, ikinci değer adaydır. Brier ve log kaybında küçük değer daha iyi. "
        "Fark aday eksi Kapanış. İlk %10 her modelin aynı sezon içindeki kendi sıralamasıdır. "
        "Getiri ölçülmedi. Otomatik terfi yok.",
        "",
        "| Dönem | Pazar | Maç | Brier | Δ Brier ve %95 aralık | Log kaybı | İlk %10 isabet |",
        "|---|---|---:|---|---|---|---|",
    ]
    for yr in [None, *sorted(set(years[mask]))]:
        sel = mask if yr is None else years == yr
        for j, label in enumerate(LABELS):
            truth = y[sel, j]
            pair = np.array([base[sel, j], candidate[sel, j]]).clip(1e-10, 1 - 1e-10)
            errors = (pair - truth) ** 2
            diff = errors[1] - errors[0]
            lo, hi = np.quantile(bootstrap_means(diff, dates[sel]), [0.025, 0.975])
            ll = -(truth * np.log(pair) + (1 - truth) * np.log1p(-pair)).mean(axis=1)
            hits = []
            for pred in pair:
                indices = []
                for season in np.unique(years[sel]):
                    pool = np.flatnonzero(years[sel] == season)
                    indices.extend(pool[np.argsort(-pred[pool], kind="stable")[: max(1, len(pool) // 10)]])
                hits.append(truth[indices].mean())
            lines.append(
                f"| {yr or 'Tümü'} | {label} | {len(truth)} | "
                f"{errors[0].mean():.5f} / {errors[1].mean():.5f} | {diff.mean():+.5f} [{lo:+.5f}, {hi:+.5f}] | "
                f"{ll[0]:.5f} / {ll[1]:.5f} | {hits[0]:.1%} / {hits[1]:.1%} |"
            )
    lines.extend(
        [
            "",
            "## Birleşik pazarın hata dağılımı",
            "",
            "Aynı örneklemde tahmini en az %50 olan maçlar. 1-1 yalnız KG, 3-0 gibi skorlar yalnız üst kazandırır.",
            "",
            "| Motor | Seçim | Tuttu | Sadece üst | 1-1 | İkisi de olmadı |",
            "|---|---:|---:|---:|---:|---:|",
        ]
    )
    for title, pred in [("Kapanış", base), ("Aday", candidate)]:
        selected = y[mask & (pred[:, 2] >= 0.5)]
        counts = np.bincount((selected[:, 0] + 2 * selected[:, 1]).astype(int), minlength=4)
        lines.append(f"| {title} | {len(selected)} | {counts[3]} | {counts[1]} | {counts[2]} | {counts[0]} |")
    from quantfoot.evaluation.gol_deneyi import compare

    lines.extend(compare(rows, archive, base, design, y, candidate))
    data = {
        "through": str(rows.MatchDate.max().date()),
        "leagues": sorted(set(rows.Division)),
        "weights": model.fit(base, design, y).round(10).tolist(),
    }
    return data, "\n".join(lines) + "\n"


if __name__ == "__main__":
    from quantfoot.models.gol_uzmani import PARAMS
    import pandas as pd

    data, report = evaluate(baseline(), pd.read_csv(ROOT / "data/matches.csv", low_memory=False))
    PARAMS.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    (ROOT / "reports/research/gol_uzmani.md").write_text(report, encoding="utf-8")
