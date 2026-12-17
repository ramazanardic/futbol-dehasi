"""Prospective, research-only calibration. Does not create or approve picks."""
import datetime as dt
import json
import math
from collections import defaultdict
from functools import lru_cache
from statistics import fmean

from quantfoot.evaluation import ileri_kayit as ik
from quantfoot.evaluation.ileri_piyasa import MARKETS, _values, offered_odds, verified_at
from quantfoot.evaluation.settlement import needs_halftime_score
from quantfoot.markets.selection_policy import MIN_ODDS

VERSION = "meta-v1"
MIN_TRAIN = 50
MIN_REVIEW = 1000
BANDS = tuple(sorted({1.0, float(MIN_ODDS), 1.3, 1.5, 1.8, 2.2, 3.0, 5.0, 10.0, math.inf}))


def _normalize(xs):
    total = sum(xs)
    return [x / total for x in xs]


def _candidates(p, pro):
    # These are alternative calibrations of ONE signal, not independent votes.
    out = {"motor": p}
    for name, power in (("yumuşak", 0.85), ("keskin", 1.15)):
        out[name] = _normalize([x**power for x in p])
    if pro:
        out["pro"] = pro
    return out


def _prob(row, field, keys):
    p = _values(row, field, keys, min_value=0, max_value=1)
    return _normalize(p) if p and abs(sum(p) - 1) <= 0.005 else None


def _pro(row, kickoff, stamp):
    try:
        saved = ik.utc(row["kayit_utc"])
        if (ik.utc(row["kickoff_utc"]) == kickoff and saved <= stamp < kickoff
                and dt.date.fromisoformat(row["son_egitim_tarihi"]) < saved.astimezone(dt.timezone.utc).date()):
            return _prob(row, "pro", MARKETS["MS"])
    except (KeyError, TypeError, ValueError):
        pass
    return None


def snapshot(row, fixture, at):
    """Reject mismatched fixtures and stale inputs even if the source was once fresh."""
    try:
        stamp = verified_at(row)
        ko = ik.utc(fixture["kickoff_utc"])
        if (not stamp or not row.get("nesine_kod") or row.get("fiyat_eski")
                or ko != ik.utc(row["kickoff_utc"])
                or any(ik.utc(row[key]) != ko for key in ("bulten_kickoff_utc", "model_kickoff_utc") if key in row)
                or not stamp <= at < ko
                or not ik.utc(row["kayit_utc"]) <= at or not ik.utc(fixture["kayit_utc"]) <= at
                or not verified_at({**row, "kiyas_utc": ik.iso(at), "kayit_utc": ik.iso(at)})):
            return {}
    except (KeyError, TypeError, ValueError):
        return {}
    out = {}
    for market, keys in MARKETS.items():
        p = _prob(row, "motor_p", keys)
        odds = offered_odds(row, market, keys)
        if p and odds and (q := ik.devig_power(odds)):
            out[market] = {"motor": p, "nesine": q, "oranlar": odds}
    return out


def _result(row, fixture, before, *, needs_half=False):
    try:
        ko = ik.utc(fixture["kickoff_utc"])
        if ik.utc(row["kickoff_utc"]) != ko:
            return False
        known = ik.result_known_at(row, needs_half=needs_half, kickoff=ko)
        return known is not None and known < before
    except (KeyError, TypeError, ValueError):
        return False


def _loss(p, k):
    return -math.log(max(p[k], 1e-12))


def train(fixtures, boards, pros, results, cutoff):
    """First eligible quote per fixture/market, with separate matched Pro cohort."""
    groups = defaultdict(list)
    seen = set()
    valid = ((verified_at(row), row) for row in boards)
    for stamp, row in sorted(((t, r) for t, r in valid if t), key=lambda item: item[0]):
        mid = row.get("id")
        fixture, result = fixtures.get(mid), results.get(mid)
        if not fixture or not result or not _result(result, fixture, cutoff):
            continue
        try:
            at = max(stamp, ik.utc(row["kayit_utc"]))
        except (ValueError, KeyError, TypeError):
            continue
        ko = ik.utc(fixture["kickoff_utc"])
        for market, data in snapshot(row, fixture, at).items():
            keys = MARKETS[market]
            if any(needs_halftime_score(key) for key in keys) and not _result(result, fixture, cutoff, needs_half=True):
                continue
            k = ik._index(keys, result["ft"], result.get("ht"))
            if k is None:
                continue
            pro = _pro(pros.get(mid, {}), ko, at) if market == "MS" else None
            for extra in ([None, pro] if pro else [None]):
                key = (market, bool(extra))
                if (mid, key) in seen:
                    continue
                seen.add((mid, key))
                preds = _candidates(data["motor"], extra)
                groups[key].append((fixture.get("lig"), {n: _loss(v, k) for n, v in preds.items()}))
    return groups


def blend(data, pro, history, league):
    """Conservative exponential weights on paired log loss, with partial league pooling."""
    candidates = _candidates(data["motor"], pro)
    local = [loss for lg, loss in history if league and lg == league]
    weights = {"motor": 1.0}
    if len(history) >= MIN_TRAIN:
        share = len(local) / (len(local) + 200)
        scores = {}
        for name in candidates:
            global_loss = fmean(loss[name] for _, loss in history)
            local_loss = fmean(loss[name] for loss in local) if local else global_loss
            scores[name] = (1 - share) * global_loss + share * local_loss
        rate = math.sqrt(len(history))
        raw = {n: math.exp(-rate * (v - min(scores.values()))) for n, v in scores.items()}
        weights = {n: x / sum(raw.values()) for n, x in raw.items()}
    meta = [sum(weights[n] * candidates[n][i] for n in weights) for i in range(len(data["motor"]))]
    return {**data, "meta": meta, "pro": pro, "agirlik": weights, "n": len(history), "lig_n": len(local),
            "durum": "deneysel" if len(history) >= MIN_TRAIN else "yetersiz_ornek"}


def initial_forecaster(root):
    """Use the daily İlk Motor's own archive model, never a bookmaker price."""
    from quantfoot.data.engine_archive import estimate_with_halves, history, resolve
    from quantfoot.data.oto_arastirma import load_elo_map

    @lru_cache(maxsize=2)
    def inputs(day, as_of):
        elo = {}
        try:
            through = json.loads((root / "clubelo_fallback.json").read_text(encoding="utf-8"))["through_date"]
            if dt.date.fromisoformat(through) < day:
                elo = load_elo_map(root)
        except (OSError, ValueError, TypeError, KeyError):
            pass
        return history(root, day, as_of), elo

    def predict(fixture, as_of):
        day = as_of.astimezone(ik.TSI).date()
        groups, elo = inputs(day, as_of)
        pair, _ = resolve({**fixture, "league": fixture.get("lig_adi") or fixture.get("lig")}, groups)
        if not pair:
            return {}
        div, home, away = pair
        group = groups[div]
        for team in (home, away):
            latest = group.loc[(group.HomeTeam == team) | (group.AwayTeam == team), "MatchDate"].max()
            if not hasattr(latest, "date") or not 0 < (day - latest.date()).days <= 90:
                return {}
        full, half = estimate_with_halves(group, home, away, day, elo, division=div)
        return {**full, **half}

    return predict


def record(ledger, clock, revision, *, initial=None, observed=None):
    fixtures, rows, pro, settled = ledger.read_canonical("tahminler", "nesine", "pro", "sonuclar")
    fixtures, pro = ik.prematch(fixtures), ik.prematch(pro)
    known = {r["id"]: r for r in settled}
    saved = defaultdict(set)
    for row in ledger.read_canonical("meta_golge")[0]:
        if row.get("model") == VERSION:
            saved[row["id"]].update(row["pazarlar"])
    now = clock()
    cutoff = now.astimezone(ik.TSI).replace(hour=0, minute=0, second=0, microsecond=0)
    history = train(fixtures, rows, pro, known, cutoff)
    latest = {}
    for row in rows:
        mid = row["id"]
        if mid in fixtures and mid not in known:
            try:
                recorded_at = ik.utc(row["kayit_utc"])
            except (ValueError, TypeError, KeyError):
                continue
            if mid not in latest or recorded_at >= ik.utc(latest[mid]["kayit_utc"]):
                latest[mid] = row
    omitted = defaultdict(list)
    batch = []
    for mid, fixture in fixtures.items():
        ko = ik.utc(fixture["kickoff_utc"])
        if ko <= now or mid in known:
            continue
        row = latest.get(mid)
        if not row or not row.get("bulten_kickoff_utc") or not row.get("model_kickoff_utc"):
            omit = "zaman_kaniti_yok"
            omitted[omit].append(mid)
            continue
        if observed is not None and row.get("bulten_gozlem_utc") != ik.iso(observed):
            omitted["bu_turun_bulteni_yok"].append(mid)
            continue
        available = {n: d for n, d in snapshot(row, fixture, now).items() if n not in saved[mid]}
        first = {}
        if initial and available:
            try:
                first = initial({**fixture, "lig_adi": row.get("lig_adi") or fixture.get("lig_adi")}, now)
            except (OSError, ValueError, TypeError, KeyError):
                omitted["ilk_motor_girdi_hatasi"].append(mid)
            if not first:
                omitted["ilk_motor_verisi_yok"].append(mid)
        markets = {}
        for name, data in available.items():
            extra = _pro(pro.get(mid, {}), ko, now) if name == "MS" else None
            cohort = history[name, bool(extra)]
            if extra and len(cohort) < MIN_TRAIN:
                cohort, extra = history[name, False], None
            markets[name] = blend(data, extra, cohort, fixture.get("lig"))
            if p := _prob({"ilk": first}, "ilk", MARKETS[name]):
                markets[name]["ilk"] = p
        if not markets:
            omit = "onceden_kayitli" if saved[mid] else "tam_taze_pazar_yok"
            omitted[omit].append(mid)
            continue
        stamp = clock()
        if not snapshot(row, fixture, stamp) or stamp < now:
            omit = "sure_doldu"
            omitted[omit].append(mid)
            continue
        batch.append({"model_fiyat_utc": row["model_fiyat_utc"], "model_ou25_utc": row.get("model_ou25_utc"),
                      "bulten_gozlem_utc": row["bulten_gozlem_utc"], "id": mid, "model": VERSION, "surum": revision, "kickoff_utc": ik.iso(ko),
                      "kayit_utc": ik.iso(stamp), "egitim_siniri": ik.iso(cutoff),
                      "nesine_kod": row["nesine_kod"], "kiyas_utc": row["kiyas_utc"],
                      "lig": fixture.get("lig"), "pazarlar": markets})
    return {"kayit": ledger.append("meta_golge", batch), "atlanan": dict(omitted)}


def comparison(sample, reference):
    """Paired log-loss difference, resampling whole match days."""
    import numpy as np

    days = defaultdict(list)
    for day, data, k in sample:
        days[day].append(_loss(data["meta"], k) - _loss(data[reference], k))
    if len(days) < 30:
        return None
    blocks = np.array([(sum(v), len(v)) for _, v in sorted(days.items())])
    rng = np.random.default_rng(15)
    indices = rng.integers(len(days), size=(2000, len(days)))
    total, n = blocks[indices].sum(axis=1).T
    return np.quantile(total / n, [0.025, 0.975])


def metrics(sample, field):
    score = ik.Score()
    bins = defaultdict(list)
    for _, data, k in sample:
        p = data[field]
        score.add(p, k)
        i = max(range(len(p)), key=p.__getitem__)
        bins[min(9, int(10 * p[i]))].append(p[i] - (i == k))
    return {**score.row(), "ece": sum(abs(sum(v)) for v in bins.values()) / len(sample)}


def _fresh_frozen_row(row):
    """Verify source age when the three forecasts were frozen, not only when fetched."""
    if not row.get("nesine_kod"):
        return False
    checks = {**row, "model_ou25_kullanildi": bool(row.get("model_ou25_utc"))}
    compared = verified_at(checks)
    saved = row.get("kayit_utc")
    frozen = verified_at({**checks, "kiyas_utc": saved})
    return bool(compared and frozen and compared <= frozen)


def _three_way_valid(market, data):
    n = len(MARKETS[market])
    for field in ("ilk", "motor", "nesine", "oranlar"):
        vector = data.get(field)
        if not isinstance(vector, (list, tuple)) or len(vector) != n:
            return False
        if not all(isinstance(x, (float, int)) and not isinstance(x, bool) and math.isfinite(x) for x in vector):
            return False
        if field == "oranlar":
            if not all(x > 1 for x in vector):
                return False
        elif not all(0 <= x <= 1 for x in vector) or abs(sum(vector) - 1) > 0.005:
            return False
    return True


def evaluate(ledger):
    raw, settled, fixtures = ledger.read_canonical("meta_golge", "sonuclar", "tahminler")
    fixtures = ik.prematch(fixtures)
    results = {r["id"]: r for r in settled}
    samples, bands = defaultdict(list), defaultdict(list)
    seen = set()
    for row in sorted(raw, key=lambda r: r["kayit_utc"]):
        mid = row["id"]
        if mid not in fixtures or row.get("model") != VERSION:
            continue
        ko = ik.utc(fixtures[mid]["kickoff_utc"])
        if not (ik.utc(row["egitim_siniri"]) <= ik.utc(row["kayit_utc"]) < ko == ik.utc(row["kickoff_utc"])):
            continue
        day = ko.astimezone(ik.TSI).date()
        verified = _fresh_frozen_row(row)
        for name, data in row["pazarlar"].items():
            if name not in MARKETS or (mid, name) in seen:
                continue
            seen.add((mid, name))
            result = results.get(mid)
            if not result or not _result(result, fixtures[mid], dt.datetime.max.replace(tzinfo=dt.timezone.utc)):
                continue
            k = ik._index(MARKETS[name], result["ft"], result.get("ht"))
            if k is None:
                continue
            key = (name, data["durum"], bool(data["pro"]))
            item = (day, {**data, "_taze_uc": verified}, k)
            samples[key].append(item)
            i = max(range(len(data["meta"])), key=data["meta"].__getitem__)
            odds = data["oranlar"][i]
            band = next((a, b) for a, b in zip(BANDS, BANDS[1:]) if a <= odds < b)
            bands[key, band].append(item)
    return len(seen), samples, bands


def _top_price_index(data, field):
    p = data[field]
    selected = max(range(len(p)), key=p.__getitem__)
    return selected if data["oranlar"][selected] >= MIN_ODDS else None


def odds_accuracy(sample, field):
    n = right = 0
    for _, data, result in sample:
        selected = _top_price_index(data, field)
        if selected is not None:
            n += 1
            right += selected == result
    return n, right, n - right


def _priced_pair(sample, field, reference):
    return [row for row in sample if all(_top_price_index(row[1], key) is not None
                                          for key in (field, reference))]


def _accuracy_improved(sample, reference):
    paired = _priced_pair(sample, "meta", reference)
    if len(paired) < MIN_REVIEW or len({row[0] for row in paired}) < 30:
        return False
    _, correct, _ = odds_accuracy(paired, "meta")
    _, reference_correct, _ = odds_accuracy(paired, reference)
    return correct > reference_correct and odds_accuracy(sample, "meta")[0] >= odds_accuracy(sample, reference)[0]


def _accuracy_rows(samples):
    by_market = defaultdict(list)
    for (market, _, _), sample in samples.items():
        by_market[market].extend(sample)
    for market, sample in sorted(by_market.items()):
        rows = [(title, sample, field, len(sample)) for title, field in
                (("Meta", "meta"), ("Temel motor", "motor"), ("Nesine", "nesine"))]
        for title, label, field in (("İlk Motor", "Temel motor (aynı maçlar)", "ilk"),
                                    ("Pro", "Temel motor (Pro ile aynı maçlar)", "pro")):
            paired = [item for item in sample if item[1].get(field)]
            if paired:
                priced = _priced_pair(paired, field, "motor")
                rows.extend([(title, priced, field, len(paired)), (label, priced, "motor", len(paired))])
        for title, cohort, field, denominator in rows:
            n, right, wrong = odds_accuracy(cohort, field)
            hit = f"{right / n:.1%}" if n else "—"
            yield f"| {market} | {title} | {n} | {right} | {wrong} | {hit} | {n / denominator:.1%} |"


def _three_way_report(samples):
    all_counts = defaultdict(int)
    common = defaultdict(list)
    fields = ("ilk", "motor", "nesine")
    for (market, _, _), sample in samples.items():
        for item in sample:
            data = item[1]
            if data.get("_taze_uc"):
                all_counts[market] += 1
                if _three_way_valid(market, data):
                    common[market].append(item)
    lines = ["", "## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)", "",
             "Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. "
             "Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. "
             "Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. "
             "Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. "
             "Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.", "",
             "| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |",
             "|---|---:|---:|---:|---:|---:|---:|"]
    priced = ["", f"### Üçünün de en olası seçimi ≥ {MIN_ODDS:g} olan ortak maçlar", "",
              "| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |",
              "|---|---:|---:|---:|---:|"]
    if not all_counts:
        lines.append("| — | 0/0 | — | — | — | — | — |")
    for market, total in sorted(all_counts.items()):
        sample = common[market]
        n = len(sample)
        if not n:
            lines.append(f"| {market} | 0/{total} | — | — | — | — | — |")
            continue
        values = [metrics(sample, field) for field in fields]
        correct = " | ".join(f"{round(v['isabet'] * n)}/{n}" for v in values)
        logloss = " / ".join(f"{v['logloss']:.4f}" for v in values)
        brier = " / ".join(f"{v['brier']:.4f}" for v in values)
        lines.append(f"| {market} | {n}/{total} | {correct} | {logloss} | {brier} |")
        cohort = [item for item in sample if all(_top_price_index(item[1], key) is not None for key in fields)]
        count = len(cohort)
        hits = " | ".join(f"{odds_accuracy(cohort, key)[1]}/{count}" if count else "—" for key in fields)
        priced.append(f"| {market} | {count} | {hits} |")
    return lines + priced


def report(ledger):
    n, samples, bands = evaluate(ledger)
    lines = ["# Meta model · ileriye dönük denetim", "",
             f"{VERSION} · {len(MARKETS)} pazar ailesi · {n} tekil maç-pazar kaydı · "
             f"{sum(map(len, samples.values()))} sonuçlanan kayıt.", "",
             "Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. "
             "Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.", "",
             "## Aynı maçlarda karşılaştırma", "",
             "Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. "
             "Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. "
             "30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.", "",
             "| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |",
             "|---|---|---|---:|---|---:|---:|---:|---|"]
    for (market, state, pro), sample in sorted(samples.items()):
        for field in ["meta", "motor", "nesine"] + (["pro"] if pro else []):
            m = metrics(sample, field)
            ci = comparison(sample, field) if field != "meta" else None
            delta = "—" if ci is None else f"[{ci[0]:+.4f}, {ci[1]:+.4f}]"
            lines.append(f"| {market} | {state} | {'Evet' if pro else 'Hayır'} | {len(sample)} | {field} | "
                         f"{m['logloss']:.4f} | {m['brier']:.4f} | {m['ece']:.4f} | {delta} |")
    lines.extend(["", "## İlk Motor ve piyasa motoru (yalnız ortak maçlar)", "",
                  "| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |",
                  "|---|---:|---:|---:|---:|---:|"])
    matched = defaultdict(list)
    for (market, _, _), sample in samples.items():
        matched[market].extend(item for item in sample if item[1].get("ilk"))
    for market, sample in sorted(matched.items()):
        if sample:
            first, base = metrics(sample, "ilk"), metrics(sample, "motor")
            lines.append(f"| {market} | {len(sample)} | {first['logloss']:.4f} | {base['logloss']:.4f} | "
                         f"{first['brier']:.4f} | {base['brier']:.4f} |")
    lines.extend(_three_way_report(samples))
    lines.extend(["", "## Meta modelin en olası sonucuna göre oran bantları", "",
                  "Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.", "",
                  "| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |",
                  "|---|---|---|---|---:|---:|---:|"])
    for ((market, state, pro), (low, high)), sample in sorted(bands.items()):
        m = metrics(sample, "meta")
        label = f"{low:g}+" if math.isinf(high) else f"{low:g}–{high:g}"
        lines.append(f"| {market} | {state} | {'Evet' if pro else 'Hayır'} | {label} | "
                     f"{len(sample)} | {m['isabet']:.1%} | {m['ece']:.4f} |")
    lines.extend(["", f"## Gerçek Nesine oranı ≥ {MIN_ODDS:g}: doğru, yanlış ve kapsama", "",
                  "Her motorun en olası sonucu alınır; bu sonuç eşik altındaysa alternatif seçilmez. "
                  "İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin fiyatı eşik üstündeyken "
                  "aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.", "",
                  "| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |",
                  "|---|---|---:|---:|---:|---:|---:|"])
    lines.extend(_accuracy_rows(samples))
    lines.extend(["", "## Üretim değerlendirmesi", "",
                  "Kalibrasyon ve olasılık kalitesine ek olarak, 1,25+ ortak örnekte isabet artmalı ve kapsama düşmemeli.", ""])
    eligible = []
    for (market, state, pro), sample in sorted(samples.items()):
        if state != "deneysel" or len(sample) < MIN_REVIEW:
            continue
        meta = metrics(sample, "meta")
        for field in ["motor", "nesine"] + (["pro"] if pro else []):
            ci = comparison(sample, field)
            ref = metrics(sample, field)
            if (ci is None or ci[1] >= 0 or meta["brier"] >= ref["brier"] or meta["ece"] > ref["ece"]
                    or not _accuracy_improved(sample, field)):
                break
        else:
            eligible.append(market + (" (Pro dahil)" if pro else " (Pro hariç)"))
    lines.append("Elle inceleme adayı olan gruplar " + ", ".join(eligible) if eligible else
                 "Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.")
    return "\n".join(lines) + "\n"
