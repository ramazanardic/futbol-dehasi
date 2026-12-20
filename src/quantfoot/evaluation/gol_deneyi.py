"""Season-forward evaluation of shot and xG residuals for the three goal markets."""

from collections import defaultdict

import numpy as np
import pandas as pd
from scipy.special import softmax

from quantfoot.data.arsiv import team_key
from quantfoot.data.fixture_scope import kadin_disi
from quantfoot.evaluation.metrics import bootstrap_means
from quantfoot.markets import xg_formu
from quantfoot.models import gol_uzmani as g


def timeline(matches):
    out = defaultdict(list)
    for day, div, home, away, h, a in matches:
        if not (0 <= h <= 60 and 0 <= a <= 60):
            continue
        d = pd.Timestamp(day).date().toordinal()
        out[div, team_key(home)].append((d, h, a))
        out[div, team_key(away)].append((d, a, h))
    return {key: sorted(rows, reverse=True) for key, rows in out.items()}


def context(index, div, home, away, day, center):
    """Last ten observations. Avoid recent unsettled games and stale sources."""
    result = []
    for team in (home, away):
        sample = []
        for d, f, a in index.get((div, team_key(team)), ()):
            age = day.toordinal() - d
            if age > 240 or len(sample) == 10:
                break
            if age >= 2:
                if not sample and age > 90:
                    return [0.0] * 4
                sample.append((f, a))
        if len(sample) < 5:
            return [0.0] * 4
        result.append((np.mean(sample, axis=0) / center - 1) * len(sample) / (len(sample) + 5))
    left, right = result[0] + result[1][::-1]
    return [left + right, min(left, right), abs(left - right), 1.0]


def extra(rows, archive):
    keys = ["MatchDate", "Division", "HomeTeam", "AwayTeam"]
    clean = kadin_disi(archive).drop_duplicates(keys, keep=False)
    xg = timeline(xg_formu._satirlar(*xg_formu._dosyalar()))
    targets = timeline(clean[keys + ["HomeTarget", "AwayTarget"]].dropna().itertuples(index=False, name=None))
    shots = timeline(clean[keys + ["HomeShots", "AwayShots"]].dropna().itertuples(index=False, name=None))
    values = []
    for r in rows.itertuples():
        args = (r.Division, r.HomeTeam, r.AwayTeam, r.MatchDate.date())
        v = context(xg, *args, 1.4) + context(targets, *args, 4.5) + context(shots, *args, 12)
        values.append(v)
    return np.array(values)


def trees(base, x, y, train, test):
    """Fit one correction per disjoint state against its pre-match probability."""
    from lightgbm import LGBMRegressor

    p = g.cells(base)
    state = (y[:, 0] + 2 * y[:, 1]).astype(int)
    residual = np.eye(4)[state] - p
    corrections = []
    for j in range(4):
        m = LGBMRegressor(
            n_estimators=40,
            learning_rate=0.035,
            num_leaves=5,
            min_child_samples=300,
            reg_lambda=30,
            n_jobs=1,
            random_state=17,
            verbosity=-1,
        )
        m.fit(x[train], residual[train, j])
        corrections.append(m.booster_.predict(x[test], num_threads=1))
    q = p[test]
    tilt = np.column_stack(corrections) / np.maximum(q, 0.05)
    return softmax(np.log(q) + tilt.clip(-0.5, 0.5), axis=1) @ g.EVENTS


def pools(days, k):
    groups = defaultdict(list)
    for i, d in enumerate(days):
        groups[d].append(i)
    return [np.array(ids) for ids in groups.values() if len(ids) >= k]


def picks(groups, prob, k):
    return np.array([ids[np.argsort(-prob[ids], kind="stable")[:k]] for ids in groups])


def interval(diff, days=None):
    lo, hi = np.quantile(bootstrap_means(diff, days), [0.025, 0.975])
    return f"{diff.mean():+.5f} [{lo:+.5f}, {hi:+.5f}]"


def compare(rows, archive, base, design, y, candidate):
    context_values = extra(rows, archive)
    years = rows.season.to_numpy()
    mask = years >= 2023
    rich = np.full_like(base, np.nan)
    tree = np.full_like(base, np.nan)
    thresholds = np.full_like(base, np.nan)
    for year in np.unique(years[mask]):
        tr, te = years < year, years == year
        # Encode only divisions known at the time of training.
        divisions = sorted(set(rows.Division[tr]))
        leagues = np.column_stack([(rows.Division == d).to_numpy() for d in divisions])
        x = np.column_stack((design, context_values, leagues))
        w = g.fit(base[tr], x[tr], y[tr])
        rich[te] = g.predict(base[te], x[te], w)
        tree[te] = trees(base, x, y, tr, te)
        thresholds[te] = np.quantile(base[tr], 0.90, axis=0)
    pred = {"Kapanış": base[mask], "V1": candidate[mask], "Şut ve xG": rich[mask], "LightGBM": tree[mask]}
    days = rows.MatchDate.to_numpy()[mask]
    truth = y[mask]
    lines = [
        "",
        "## Günlük sıralama ve ek veri deneyi",
        "",
        f"Aynı {len(days)} maçın {int(context_values[mask, 3].sum())} tanesinde iki takımın xG geçmişi, "
        f"{int(context_values[mask, 7].sum())} tanesinde isabetli şut geçmişi var. Eksikler işaretlenir. "
        "Her takımın 240 gün içindeki son 10 maçından en az beşi gerekir. Son gözlem en çok 90 günlük olabilir. "
        "Maç günü ve bir önceki gün dışarıda kalır.",
        "",
        "Şut ve xG modeli V1'e lig, toplam şut, isabetli şut ve beklenen gol bilgilerini ekler. "
        "LightGBM aynı girdilerle dört sonuç grubunun tahmin hatasını öğrenir. "
        "Her iki aday yalnızca geçmiş sezonlarda eğitilir. Gün içi fiyat saati ve yayın gecikmesi bilinmiyor. "
        "Bu araştırma canlı öneri üretmez.",
        "",
        "Farklar Kapanış'a göredir. Brier için eksi, isabet için artı daha iyidir. "
        "Aralıklar günlere göre eşli %95 bootstrap aralıklarıdır. Çoklu karşılaştırma düzeltmesi yoktur.",
        "",
        "| Pazar | Model | Brier | Δ Brier ve aralık |",
        "|---|---|---:|---|",
    ]
    for j, label in enumerate(g.LABELS):
        ref = (base[mask, j] - truth[:, j]) ** 2
        for name, values in pred.items():
            loss = (values[:, j] - truth[:, j]) ** 2
            delta = interval(loss - ref, days) if name != "Kapanış" else "—"
            lines.append(f"| {label} | {name} | {loss.mean():.5f} | {delta} |")
    lines += [
        "",
        "Her gün en az K aday olduğunda her motor kendi ilk K maçını seçer. Eşitlikte arşiv sırası korunur.",
        "",
        "| K | Pazar | Model | Gün | İsabet | Oran | Δ isabet ve aralık |",
        "|---:|---|---|---:|---:|---:|---|",
    ]
    for k in (3, 5):
        groups = pools(days, k)
        if not groups:
            continue
        for j, label in enumerate(g.LABELS):
            ref = truth[picks(groups, base[mask, j], k), j].mean(axis=1)
            for name, values in pred.items():
                scores = truth[picks(groups, values[:, j], k), j]
                delta = interval(scores.mean(axis=1) - ref) if name != "Kapanış" else "—"
                lines.append(
                    f"| {k} | {label} | {name} | {len(groups)} | {int(scores.sum())}/{scores.size} | {scores.mean():.2%} | {delta} |"
                )
    lines += [
        "",
        "## Seçim yapmama deneyi",
        "",
        "Kapanış'ın günlük ilk beşinden yalnız önceki sezonlardaki olasılıkların en yüksek %10 sınırına ulaşanlar tutulur. "
        "Alt sıralardan tamamlama yoktur. Daha az maç seçildiği için isabet tek başına üstünlük göstermez.",
        "",
        "| Pazar | Uygun gün | Pas günü | Seçim | İsabet | Oran |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    groups = pools(days, 5)
    if groups:
        for j, label in enumerate(g.LABELS):
            ids = picks(groups, base[mask, j], 5)
            keep = base[mask, j][ids] >= thresholds[mask, j][ids]
            hits = truth[ids[keep], j]
            rate = f"{hits.mean():.2%}" if hits.size else "—"
            lines.append(
                f"| {label} | {len(groups)} | {(~keep.any(axis=1)).sum()} | {hits.size} | {int(hits.sum())} | {rate} |"
            )
    lines.extend(joint_report(days, truth, base[mask], candidate[mask], thresholds[mask, 2]))
    return lines


def joint_report(days, truth, base, shadow, limits):
    """Identical daily slots in each arm. Threshold and rankings never use outcomes."""
    score = g.joint_rank(base, shadow)
    outcome = (truth[:, 0] + 2 * truth[:, 1]).astype(int)
    lines = [
        "",
        "## Birleşik pazarda eşit sayıda seçim",
        "",
        "Her maçta üç ayrı kayıp türü için Kapanış ve V1 tahminlerinden büyük olan alınır. "
        "Toplamı en düşük maçlar önce gelir. Bu sıralama puanı bir olasılık değildir. "
        "İki model aynı fiyatları kullanır.",
        "",
        "Eleme satırında günlük kontenjan Kapanış'ın ilk beşinde sezon eşiğini geçen maç sayısıdır. "
        "Her iki sıralama bu kontenjanı aynı günün tüm adaylarından doldurur. "
        "Kontenjanı sıfır olan günler sayılmaz. Fark aynı günlere göre eşli %95 aralıkla gösterilir. "
        "Değişen sütunu her gün yeni listeye giren maçları sayar.",
        "",
        "| Liste | Yöntem | Gün | Seçim | Değişen | İsabet | Oran | Yalnız üst | 1-1 | Hiçbiri | Δ isabet ve aralık |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|",
    ]
    for name, k in (("İlk 3", 3), ("İlk 5", 5), ("Eleme", 5)):
        groups = pools(days, k)
        if not groups:
            continue
        first = picks(groups, base[:, 2], k)
        second = picks(groups, score, k)
        keep = np.ones_like(first, dtype=bool)
        if name == "Eleme":
            quota = (base[first, 2] >= limits[first]).sum(axis=1)
            keep = np.arange(k)[None, :] < quota[:, None]
        if not keep.any():
            continue
        source, target = first[keep], second[keep]
        changed = len(np.setdiff1d(target, source))
        delta = truth[target, 2] - truth[source, 2]
        for method, ids, swaps, diff in [
            ("Kapanış", source, 0, "—"),
            ("Kayıp riski", target, changed, interval(delta, days[source])),
        ]:
            counts = np.bincount(outcome[ids], minlength=4)
            lines.append(
                f"| {name} | {method} | {keep.any(axis=1).sum()} | {len(ids)} | {swaps} | "
                f"{counts[3]} | {counts[3] / len(ids):.2%} | {counts[1]} | {counts[2]} | {counts[0]} | {diff} |"
            )
    return lines
