"""Prospective, research-only calibration. No pick or policy imports."""
import datetime as dt
import math
from collections import defaultdict
from statistics import fmean

from quantfoot.evaluation import ileri_kayit as ik
from quantfoot.evaluation.ileri_piyasa import MARKETS, _values, verified_at

VERSION = "meta-v1"
MIN_TRAIN = 50
MIN_REVIEW = 1000
BANDS = (1, 1.3, 1.5, 1.8, 2.2, 3, 5, 10, math.inf)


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
                or not verified_at({**row, "kiyas_utc": ik.iso(at)})):
            return {}
    except (KeyError, TypeError, ValueError):
        return {}
    out = {}
    for market, keys in MARKETS.items():
        p = _prob(row, "motor_p", keys)
        odds = _values(row, "oranlar", keys, min_value=1.00001, max_value=math.inf)
        if p and odds and (q := ik.devig_power(odds)):
            out[market] = {"motor": p, "nesine": q, "oranlar": odds}
    return out


def _result(row, fixture, before):
    try:
        ko = ik.utc(fixture["kickoff_utc"])
        return (ik.utc(row["kickoff_utc"]) == ko and ko < ik.utc(row["kayit_utc"]) < before)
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
            k = ik._index(MARKETS[market], result["ft"], result.get("ht"))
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


def record(ledger, clock, revision):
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
                observed = ik.utc(row["kayit_utc"])
            except (ValueError, TypeError, KeyError):
                continue
            if mid not in latest or observed >= ik.utc(latest[mid]["kayit_utc"]):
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
        markets = {}
        for name, data in snapshot(row, fixture, now).items():
            if name in saved[mid]:
                continue
            extra = _pro(pro.get(mid, {}), ko, now) if name == "MS" else None
            cohort = history[name, bool(extra)]
            if extra and len(cohort) < MIN_TRAIN:
                cohort, extra = history[name, False], None
            markets[name] = blend(data, extra, cohort, fixture.get("lig"))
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
            item = (day, data, k)
            samples[key].append(item)
            i = max(range(len(data["meta"])), key=data["meta"].__getitem__)
            odds = data["oranlar"][i]
            band = next((a, b) for a, b in zip(BANDS, BANDS[1:]) if a <= odds < b)
            bands[key, band].append(item)
    return len(seen), samples, bands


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
    lines.extend(["", "## Meta modelin en olası sonucuna göre oran bantları", "",
                  "Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.", "",
                  "| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |",
                  "|---|---|---|---|---:|---:|---:|"])
    for ((market, state, pro), (low, high)), sample in sorted(bands.items()):
        m = metrics(sample, "meta")
        label = f"{low:g}+" if math.isinf(high) else f"{low:g}–{high:g}"
        lines.append(f"| {market} | {state} | {'Evet' if pro else 'Hayır'} | {label} | "
                     f"{len(sample)} | {m['isabet']:.1%} | {m['ece']:.4f} |")
    lines.extend(["", "## Üretim değerlendirmesi", ""])
    eligible = []
    for (market, state, pro), sample in sorted(samples.items()):
        if state != "deneysel" or len(sample) < MIN_REVIEW:
            continue
        meta = metrics(sample, "meta")
        for field in ["motor", "nesine"] + (["pro"] if pro else []):
            ci = comparison(sample, field)
            ref = metrics(sample, field)
            if ci is None or ci[1] >= 0 or meta["brier"] >= ref["brier"] or meta["ece"] > ref["ece"]:
                break
        else:
            eligible.append(market + (" (Pro dahil)" if pro else " (Pro hariç)"))
    lines.append("Elle inceleme adayı olan gruplar " + ", ".join(eligible) if eligible else
                 "Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.")
    return "\n".join(lines) + "\n"
