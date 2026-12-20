"""Fixed-clock, per-market precision@k on the frozen forecast ledger."""
from __future__ import annotations

import datetime as dt
import math
from html import escape
from collections import defaultdict
from dataclasses import dataclass

from quantfoot.evaluation import ileri_kayit as ik
from quantfoot.evaluation.kor_pazar import _verified_pairs
from quantfoot.evaluation.metrics import wilson_interval
from quantfoot.markets.selection_policy import MAX_SHARP_AGE_H

# A separate list per event. Never replace a rare positive with its common complement.
CLOSING = ("MS 1", "MS X", "MS 2", "2.5 Üst", "KG Var", "2.5 Üst & KG Var",
           *(f"MS {side} & 2.5 Üst" for side in "1X2"))
HALVES = ("İY 1", "İY X", "İY 2", "İY 1.5 Üst", "İY KG Var", "İki Yarıda KG Var", "5.5 Üst",
          *(f"İY {side} & İY 1.5 Üst" for side in "1X2"), *(f"İY/MS {s}" for s in ik.HTFT))
MARKETS = {**dict.fromkeys(CLOSING, "Kapanış"), **dict.fromkeys(HALVES, "Yarı")}
HOURS = (12, 18)
DEPTHS = (1, 3, 5, 10)


@dataclass(frozen=True)
class Candidate:
    mid: str
    p: float
    kickoff: dt.datetime
    stamp: dt.datetime


def rankings(records, *, now):
    """The candidate list has no dependency on results, even for missing HT or conflicting scores."""
    groups = defaultdict(list)
    first = ik.prematch(r for r in records if isinstance(r.get("markets"), dict) and r["markets"])
    for mid, row in first.items():
        try:
            ko = ik.utc(row["kickoff_utc"]).astimezone(ik.TSI)
            stamp = ik.utc(row["kayit_utc"])
            model_ko = ik.utc(row.get("model_kickoff_utc", row["kickoff_utc"]))
            if abs(ko - model_ko) > dt.timedelta(minutes=5):
                continue
            stamps = [ik.utc(row["fetched_utc"])]
            if row.get("ou25") is not None or row.get("ou25_fetched_utc") is not None:
                stamps.append(ik.utc(row["ou25_fetched_utc"]))
        except (KeyError, TypeError, ValueError):
            continue
        if any(not dt.timedelta(0) <= stamp - t <= dt.timedelta(hours=MAX_SHARP_AGE_H) for t in stamps):
            continue
        for hour in HOURS:
            cutoff = ko.replace(hour=hour, minute=0, second=0, microsecond=0)
            if not (stamp <= cutoff <= now and cutoff < min(ko, model_ko)):
                continue
            for label, motor in MARKETS.items():
                book = row["markets"].get(motor)
                p = book.get(label) if isinstance(book, dict) else None
                if type(p) in (int, float) and math.isfinite(p) and 0 <= p <= 1:
                    groups[hour, label, ko.date()].append(Candidate(mid, p, ko, stamp.astimezone(ik.TSI)))
    return {key: sorted(rows, key=lambda x: (-x.p, x.kickoff, x.mid)) for key, rows in groups.items()}


def summarize(groups, results):
    """Accumulate only complete candidate pools for each K. Unknown grades retain their slots."""
    stats = defaultdict(list)
    baselines = defaultdict(list)
    for (hour, label, _day), rows in sorted(groups.items()):
        graded = []
        for item in rows:
            result = results.get(item.mid, {})
            won = ik.outcome(label, result.get("ft"), result.get("ht"))
            graded.append((item.p, won))
        for k in DEPTHS:
            if len(rows) >= k:
                key = (hour, label, k)
                stats[key].extend(graded[:k])
                baselines[key].extend(w for _, w in graded if w is not None)
    output = {}
    for key, picks in stats.items():
        known = [(p, w) for p, w in picks if w is not None]
        n = len(known)
        hits = sum(w for _, w in known)
        pool = baselines[key]
        output[key] = dict(selected=len(picks), n=n, hits=hits,
                           rate=hits / n if n else None,
                           expected=sum(p for p, _ in known) / n if n else None,
                           brier=sum((p - w)**2 for p, w in known) / n if n else None,
                           base=sum(pool) / len(pool) if pool else None,
                           interval=wilson_interval(hits, n) if n else None)
    return output


def _pct(value):
    return "—" if value is None else f"%{100*value:.1f}"


def render(records, results, *, now=None):
    records = list(records)
    now = now or dt.datetime.now(dt.timezone.utc)
    groups = rankings(records, now=now)
    verified = {row["id"]: result for row, result in _verified_pairs(records, results)}
    stats = summarize(groups, verified)
    lines = [
        "# Günlük tahmin sıralaması", "",
        "Her pazar kendi içinde sıralanır. Örneğin 5.5 Üst için yalnızca en az altı gol çıkan maçlar isabettir. "
        "Yüzdeler seçilen maçlardaki başarıyı gösterir. Oran ve getiri ölçülmez.", "",
        "TSİ 12.00 ve 18.00 listeleri bağımsızdır. Her biri o saatte kaydı bulunan, aynı gün daha sonra "
        "başlayacak maçları içerir. Aynı maç iki listede de bulunabilir. Satırları toplamayın.", "",
        "İlk maç önü tahmini kullanılır. Eşitlikte önce başlama saati, sonra maç kimliği belirleyicidir. "
        "K aday yoksa gün o K için sayılmaz. Sonucu eksik maçın yerine alt sıradan maç alınmaz.", "",
        "İsabet, tahmin ortalaması ve Brier yalnız doğrulanmış seçimlere aittir. Havuz, aynı günlerdeki "
        "tüm doğrulanmış adaylarda olayın gerçekleşme sıklığıdır. Düşük Brier daha iyidir. "
        "Wilson aralığı yaklaşık %95 düzeyindedir ve aynı gündeki maçların bağımlılığını hesaba katmaz.", "",
        "MS, KG ve 2.5 pazarları Kapanış motorundan, 5.5 ve yarı pazarları Yarı motorundan alınır. "
        "Önceden kaydı olmayan birleşik pazarlar için geçmişe tahmin yazılmaz.", "",
    ]
    if not stats:
        return "\n".join(lines + ["Henüz uygun maç yok.", ""])
    for hour in HOURS:
        dates = [day for h, _, day in groups if h == hour]
        if not dates:
            continue
        lines += [f"## {hour}.00 • {min(dates)} – {max(dates)}", "",
                  "| Pazar | İlk | Gün | Seçim | Eksik | Tutan / ölçülen | İsabet | Wilson | Tahmin | Havuz | Brier |",
                  "|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|"]
        for label in MARKETS:
            for k in DEPTHS:
                r = stats.get((hour, label, k))
                if not r:
                    continue
                count, n = r["selected"], r["n"]
                ci = " – ".join(map(_pct, r["interval"])) if n else "—"
                loss = f"{r['brier']:.4f}" if n else "—"
                lines.append(f"| {label} | {k} | {count//k} | {count} | {count-n} | {r['hits']} / {n} | "
                             f"{_pct(r['rate'])} | {ci} | {_pct(r['expected'])} | {_pct(r['base'])} | {loss} |")
        lines += ["", f"### {max(dates)} • {hour}.00 listesinin ayrıntıları", "",
                  "Sıralama ilk tahmin anındaki olasılığa dayanır. Güncel fiyat veya maç durumu göstermez. "
                  "Saatler TSİ, maç kimliğindeki tarih ve saat UTC olabilir.", ""]
        for label in MARKETS:
            items = groups.get((hour, label, max(dates)), [])
            if not items:
                continue
            lines += [f"<details><summary>{escape(label)} • {len(items)} aday</summary>", "",
                      "| Sıra | Maç kimliği | Kayıt | Başlama | Tahmin | Sonuç |",
                      "|---:|---|---:|---:|---:|---|"]
            for rank, item in enumerate(items[:max(DEPTHS)], 1):
                score = verified.get(item.mid, {})
                outcome = ik.outcome(label, score.get("ft"), score.get("ht"))
                status = "Eksik" if outcome is None else ("Tuttu" if outcome else "Tutmadı")
                name = escape(item.mid).replace("|", "&#124;").replace("\n", " ")
                lines.append(f"| {rank} | {name} | {item.stamp:%d.%m %H.%M} | {item.kickoff:%H.%M} | "
                             f"{_pct(item.p)} | {status} |")
            lines += ["", "</details>", ""]
    lines.extend(_shadow(records, verified, now))
    return "\n".join(lines)


def _shadow(records, verified, now):
    """Compare the models on identical prematch pools, without filling missing results."""
    from quantfoot.models.gol_uzmani import LABELS, NAME

    first = ik.prematch(r for r in records if isinstance(r.get("markets"), dict) and r["markets"])
    engines = ("Kapanış", NAME)
    pools = {engine: [] for engine in engines}
    for row in first.values():
        books = row["markets"]
        if not all(isinstance(books.get(m), dict) and all(
                type(books[m].get(k)) in (float, int) and 0 <= books[m][k] <= 1
                for k in LABELS) for m in engines):
            continue
        for engine in engines:
            book = {k: books[engine][k] for k in LABELS}
            pools[engine].append(dict(row, markets={"Kapanış": book}))
    groups = [rankings(pools[m], now=now) for m in engines]
    if not groups[0]:
        return []
    stats = [summarize(g, verified) for g in groups]
    lines = ["## Gol uzmanı · gölge karşılaştırması", "",
             "İki model aynı maç havuzundan seçer. İlk değer Kapanış, ikinci değer adaydır. "
             "Eksik sonuçlar isabet hesabına girmez. Canlı seçimler değişmez.", "",
             "| TSİ | Pazar | İlk K | Seçim/model | İsabet / sonuçlanan | Brier |",
             "|---|---|---:|---:|---|---|"]
    for key, row in sorted(stats[0].items()):
        hour, label, k = key
        pair = [s[key] for s in stats]
        hits = " · ".join(f"{r['hits']}/{r['n']}" for r in pair)
        loss = " · ".join(f"{r['brier']:.4f}" if r["n"] else "—" for r in pair)
        lines.append(f"| {hour} | {label} | {k} | {row['selected']} | {hits} | {loss} |")
    lines.extend(["", "Birleşik pazarda günlük ilk beşin doğrulanan sonuçları", "",
                  "| TSİ | Model | Tuttu | Yalnız üst | 1-1 | İkisi de olmadı |",
                  "|---|---|---:|---:|---:|---:|"])
    for hour in HOURS:
        for engine, group in zip(engines, groups):
            counts = [0]*4
            for (h, label, _), items in group.items():
                if h != hour or label != LABELS[2] or len(items) < 5:
                    continue
                for item in items[:5]:
                    ft = verified.get(item.mid, {}).get("ft")
                    if ft is not None:
                        counts[int(ik.outcome(LABELS[0], ft, None)) + 2*int(ik.outcome(LABELS[1], ft, None))] += 1
            lines.append(f"| {hour} | {engine} | {counts[3]} | {counts[1]} | {counts[2]} | {counts[0]} |")
    lines.extend(_selective(groups[0], verified))
    lines.extend(_paired_joint(groups[0], first, verified))
    return lines + [""]


# Frozen 90th percentiles from eligible pre-July 2026 archive predictions.
_LIMITS = {"2.5 Üst": .61684461, "KG Var": .59395319, "2.5 Üst & KG Var": .48432210}


def _selective(groups, verified):
    """Forward-only shadow test. The decision to pass never sees the final score."""
    by_market = defaultdict(list)
    for (hour, label, day), items in groups.items():
        if label in _LIMITS and len(items) >= 5 and dt.date(2026, 12, 21) <= day < dt.date(2027, 7, 1):
            by_market[hour, label].append(items[:5])
    if not by_market:
        return []
    lines = ["", "### İlk beşten eleme deneyi", "",
             "21 Aralık 2026 ile 30 Haziran 2027 arasında iki motorun ortak havuzu kullanılır. "
             "Kapanış için Temmuz 2026 öncesi arşivin %90 dilim sınırı sabittir. "
             "Beşten az aday bulunan gün sayılmaz. Sonucu beklenen maçın yeri doldurulmaz.", "",
             "| TSİ | Pazar | Eşik | Gün | Pas günü | Tümü isabet/sonuç | Kalan | Kalan isabet/sonuç |",
             "|---|---|---:|---:|---:|---:|---:|---:|"]
    for (hour, label), days in sorted(by_market.items()):
        limit = _LIMITS[label]
        kept = [[item for item in day if item.p >= limit] for day in days]

        def grade(batches, market):
            scores = [ik.outcome(market, verified.get(item.mid, {}).get("ft"), None)
                      for batch in batches for item in batch]
            return f"{scores.count(True)}/{len(scores)-scores.count(None)}"

        lines.append(f"| {hour} | {label} | {limit:.2%} | {len(days)} | {kept.count([])} | "
                     f"{grade(days, label)} | {sum(map(len, kept))} | {grade(kept, label)} |")
    return lines


def _paired_joint(groups, first, verified):
    """Only compare fully settled pairs of equal-size lists. Never backfill an unknown pick."""
    from quantfoot.models.gol_uzmani import LABELS, NAME, joint_rank

    stats = defaultdict(lambda: [0] * 8)
    for (hour, label, day), items in groups.items():
        if label != LABELS[2] or len(items) < 3 or not dt.date(2026, 12, 21) <= day < dt.date(2027, 7, 1):
            continue
        books = [first[item.mid]["markets"] for item in items]
        try:
            scores = joint_rank(*[[[book[m][k] for k in LABELS] for book in books] for m in ("Kapanış", NAME)])
        except ValueError:
            # A malformed probability triple invalidates the entire comparison for this pool.
            continue
        order = sorted(range(len(items)), key=lambda i: (-scores[i], items[i].kickoff, items[i].mid))
        quota = sum(item.p >= _LIMITS[label] for item in items[:5])
        for title, size in (("İlk 3", 3), ("İlk 5", 5), ("Eleme", quota)):
            if len(items) < (3 if title == "İlk 3" else 5) or size == 0:
                continue
            left = {item.mid for item in items[:size]}
            right = {items[i].mid for i in order[:size]}
            a = stats[hour, title]
            a[0] += 1
            grades = {mid: ik.outcome(label, verified.get(mid, {}).get("ft"), None) for mid in left | right}
            if None in grades.values():
                continue
            a[1] += 1
            a[2] += size
            a[3] += len(right - left)
            a[4] += sum(grades[mid] for mid in left)
            a[5] += sum(grades[mid] for mid in right)
            a[6] += sum(grades[mid] for mid in left - right)
            a[7] += sum(grades[mid] for mid in right - left)
    if not stats:
        return []
    lines = ["", "### Üst ve KG Var için eşit sayıda seçim", "",
             "Her kayıp türünde iki tahminden yüksek olan alınır. Toplam risk küçükten büyüğe sıralanır. "
             "Elemede iki liste de Kapanış ilk beşinde eşiği geçen maç sayısı kadar seçim yapar. "
             "İki listede de tüm sonuçların doğrulandığı günler puanlanır. "
             "İlk değer Kapanış, ikinci değer kayıp riskine göre sıralamadır.", "",
             "| TSİ | Liste | Tam gün / seçimli gün | Seçim/model | Değişen | İsabet | Çıkan / giren isabet |",
             "|---|---|---:|---:|---:|---:|---:|"]
    for (hour, title), a in sorted(stats.items()):
        lines.append(f"| {hour} | {title} | {a[1]}/{a[0]} | {a[2]} | {a[3]} | {a[4]} / {a[5]} | {a[6]} / {a[7]} |")
    return lines
