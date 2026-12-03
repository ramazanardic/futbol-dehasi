#!/usr/bin/env python3
"""Read-only, cross-AI historical audit: independently settle matches and coupon legs.

This is an evidence audit, not a prediction generator. It NEVER trusts a CSV's own
"TUTTU" field as the actual outcome; it does not edit predictions or place bets.

Usage: python scripts/ai_history_audit.py [--root .] [--out reports/audits]
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import math
import re
import subprocess
import sys
import unicodedata
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from quantfoot.evaluation.forecast_timing import aware_timestamp, forecast_timing  # noqa: E402
from quantfoot.evaluation.settlement import settle_selection  # noqa: E402
from quantfoot.markets.market_diagnosis import classify_family  # noqa: E402

AIS = ("antigravitytahmin", "chatgbttahmin", "claudetahmin",
       "geminitahmin", "grokbottahmin")
TSI = dt.timezone(dt.timedelta(hours=3))
STAMP = re.compile(r"^\d{4}-\d{2}-\d{2}$")
SCORE = re.compile(r"^\s*(\d+)\s*[-:]\s*(\d+)")
MISSING = {"", "?", "-", "none", "null", "nan"}


def number(value):
    if value is None or str(value).strip().lower() in MISSING:
        return None
    try:
        value = float(str(value).strip().replace(",", "."))
        return value if math.isfinite(value) else None
    except (ValueError, TypeError):
        return None


def rows(path):
    if not path.is_file():
        return []
    with path.open(encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def normal(name):
    s = unicodedata.normalize("NFKD", str(name or "").casefold().replace("ı", "i"))
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def score(value):
    m = SCORE.match(str(value or ""))
    return [int(m.group(1)), int(m.group(2))] if m else None


def canonical_selection(row, coupon=False):
    """Strict legacy conversion; never infer an unspecified market."""
    raw = str(row.get("secim_adi") or row.get("ana_tahmin")
              or row.get("tercih") or row.get("ana_secim")
              or row.get("secim") or row.get("name") or row.get("selection")
              or row.get("sel") or "").strip()
    market = str(row.get("ana_secim_pazar") or row.get("bahis_ailesi")
                 or row.get("pazar") or "").strip()
    if not raw:
        return None
    htft_labels = {"iyms", "iy ms", "ht ft", "ilk yari mac sonucu"}
    expressed = re.fullmatch(
        r"(?:İY\s*/?\s*MS|IY\s*/?\s*MS|HT\s*/?\s*FT|İlk\s+Yarı\s*/?\s*Maç\s+Sonucu)\s+(.+)",
        raw, re.I,
    )
    if expressed or normal(market) in htft_labels:
        token = expressed.group(1) if expressed else raw
        result = re.fullmatch(r"([012Xx])\s*/\s*([012Xx])", token.strip())
        if not result:
            return None
        a,b = (x.upper().replace("X","0") for x in result.groups())
        return f"İY/MS {a}/{b}"
    if raw in {"1", "2", "0", "X"} and market in ("Maç Sonucu", "MS"):
        return "MS " + ("0" if raw == "X" else raw)
    if raw in {"Var", "Yok"} and "Karşılıklı Gol" in market:
        if re.search(r"(?:1\s*\.\s*Yarı|İlk Yarı)", market, re.I):
            return "İY KG " + raw
        if re.search(r"(?:2\s*\.\s*Yarı|İkinci Yarı)", market, re.I):
            return "2Y KG " + raw
        return "KG " + raw
    if raw.startswith("ÇŞ"):
        return "ÇŞ " + re.sub(r"[^12X]", "", raw[2:])
    if raw.startswith(("1-X", "X-2", "1-2")) and market.startswith("Çifte"):
        return "ÇŞ " + raw.replace("-", "")
    if re.fullmatch(r"\d+[,.]5\s+(Alt|Üst)", raw):
        return raw.replace(",", ".")
    if re.fullmatch(r"MS\s+[12X0]", raw):
        return raw.replace("X", "0")
    return raw


def group_market(name):
    if not name:
        return "tanımsız"
    if name.startswith("MS "):
        return "MS"
    if name.startswith("KG "):
        return "KG"
    if name.startswith("ÇŞ "):
        return "Çifte şans"
    if re.fullmatch(r"\d+[.]5 (Alt|Üst)", name):
        return "Gol alt/üst"
    if name.startswith(("Ev ", "Dep ")):
        return "Takım golü"
    if name.startswith("İY/MS "):
        return "İY/MS"
    if name.startswith(("İY ", "2Y ")):
        return "Yarı"
    return "Diğer"


def add_reference(target, date, code, match, ht, ft, source):
    def score_pair(raw):
        if not isinstance(raw,(list,tuple)) or len(raw)!=2 or any(isinstance(v,bool) for v in raw):
            return None
        numeric = [number(v) for v in raw]
        if any(v is None or v < 0 or not v.is_integer() for v in numeric):
            return None
        return list(map(int,numeric))

    ft,ht = score_pair(ft),score_pair(ht)
    if ft is None:
        return
    if ht is not None and (ht[0] > ft[0] or ht[1] > ft[1]):
        ht = None
    target[(date, str(code))] = {"match": match, "ht": ht, "ft": ft, "source": source}


def load_references(root):
    refs = {}
    for p in sorted((root / "degerlendirme").glob("????-??-??.json")):
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
        except (ValueError, OSError):
            continue
        day = data.get("date") or p.stem
        for code, m in (data.get("matches") or {}).items():
            if not isinstance(m, dict) or m.get("is_live") is True or m.get("is_finished") is False:
                continue
            status = normal(m.get("status"))
            if status and status not in {"ft", "full time", "bitti", "finished", "completed", "final"}:
                continue
            add_reference(refs, day, code, m.get("match"), m.get("ht"), m.get("ft"), str(p.relative_to(root)))
    # Early historical results precede the cross-AI scoreboards.
    p = root / "reports/ledger/nov18_audit_results.json"
    if p.is_file():
        data = json.loads(p.read_text(encoding="utf-8"))
        for m in data.get("matches", []):
            if not isinstance(m, dict) or m.get("is_finished") is not True or m.get("is_live") is True or m.get("status") != "FT":
                continue
            ft = ([m["ft_h"], m["ft_a"]] if m.get("ft_h") is not None and m.get("ft_a") is not None else None)
            ht = ([m["ht_h"], m["ht_a"]] if m.get("ht_h") is not None and m.get("ht_a") is not None else None)
            if ft is not None:
                add_reference(refs, "2026-11-18", m.get("event_id") or "legacy_" + str(m.get("idx")),
                              (str(m.get("home")) + " - " + str(m.get("away"))), ht, ft,
                              str(p.relative_to(root)))
    return refs


def index_reference(refs):
    by_name = defaultdict(list)
    for (day, code), record in refs.items():
        by_name[(day, normal(record["match"]))].append((code, record))
    return by_name


def resolve_reference(refs, by_name, day, row):
    raw_code = str(row.get("nesine_kodu") or row.get("kod") or row.get("code")
                   or row.get("match_id") or "").strip()
    # Exact Nesine ID wins; synthetic MBS codes are NOT authentic IDs.
    if raw_code.isdigit() and (day, raw_code) in refs:
        return refs[(day, raw_code)], "exact_code"
    name = normal(row.get("mac") or row.get("match"))
    choices = by_name.get((day, name), [])
    if len(choices) == 1:
        return choices[0][1], "unique_name"
    return None, "ambiguous_name" if len(choices) > 1 else "no_reference"


@lru_cache(maxsize=200_000)
def _grade_cached(name, ht, ft):
    try:
        return settle_selection(name, ht, ft)
    except (KeyError, TypeError, ValueError, IndexError):
        return None


def evaluate_selection(name, reference):
    if not name or reference is None:
        return None
    ht, ft = reference["ht"], reference["ft"]
    if ht is None:
        # Never guess half-time/first-goal outcomes from the full-time result.
        if re.search(r"\b(?:İY|2Y|İYMS|Yarı\w*)\b", name, re.I):
            return None
        if group_market(name) not in {"MS", "KG", "Gol alt/üst", "Çifte şans", "Takım golü"}:
            return None
        ht = [0, 0]
    return _grade_cached(name, tuple(ht), tuple(ft))


def first_git_publication(root, relpath):
    """Git date is a lower-confidence publication bound, NOT row-level proof."""
    try:
        p = subprocess.run(["git", "log", "--reverse", "--diff-filter=A", "--format=%cI",
                            "--", str(relpath)], cwd=root, text=True, capture_output=True,
                           timeout=12, check=True)
        dates = [x.strip() for x in p.stdout.splitlines() if x.strip()]
        return dates[0] if dates else None
    except (FileNotFoundError, OSError, subprocess.SubprocessError):
        return None


def row_kickoff(row, day):
    date = row.get("tarih") or day
    time = row.get("saat") or row.get("saat_tsi")
    if not time or not re.fullmatch(r"\d\d:\d\d", str(time)):
        return None
    try:
        return dt.datetime.fromisoformat(str(date)[:10] + "T" + str(time)).replace(tzinfo=TSI)
    except ValueError:
        return None


def summary(items):
    settled = [r for r in items if r.get("won") is not None]
    with_p = [r for r in settled if r.get("p") is not None]
    with_price = [r for r in settled if r.get("odds") is not None and r["odds"] > 1]
    gains = sum((r["odds"] - 1 if r["won"] else -1) for r in with_price)
    cal_gap = ((sum(r["won"] for r in with_p) - sum(r["p"] for r in with_p)) / len(with_p)
               if with_p else None)
    return {
        "rows": len(items), "settled": len(settled),
        "wins": sum(r["won"] is True for r in settled),
        "hit_rate": sum(r["won"] is True for r in settled) / len(settled) if settled else None,
        "priced_n": len(with_price), "flat_units": round(gains, 4),
        "flat_roi": round(gains / len(with_price), 6) if with_price else None,
        "calibration_gap": round(cal_gap, 6) if cal_gap is not None else None,
        "negative_ev_winners": sum(r["won"] is True and r.get("ev") is not None and r["ev"] < 0 for r in settled),
        "positive_ev_losers": sum(r["won"] is False and r.get("ev") is not None and r["ev"] > 0 for r in settled),
        "no_reference": sum(r.get("reference_status") in {"no_reference", "ambiguous_name"} for r in items),
        "unresolved": len(items) - len(settled),
    }


def audit_prediction_file(root, refs, nameindex, ai, day, path):
    prediction_rows = rows(path)
    published = first_git_publication(root, path.relative_to(root))
    pub_dt = None
    if published:
        try:
            pub_dt = dt.datetime.fromisoformat(published)
        except ValueError:
            pass
    predictions = []
    one_x_two = []
    quality = Counter()
    quality["raw_rows"] = len(prediction_rows)
    scores_mismatched = []
    statuses_mismatched = []
    for row in prediction_rows:
        select = canonical_selection(row)
        if not select:
            quality["no_main_selection"] += 1
        match, how = resolve_reference(refs, nameindex, day, row)
        quality["join_" + how] += 1
        p = number(row.get("olasilik") if row.get("olasilik") else row.get("kalibre_olasilik_pct"))
        if row.get("kalibre_olasilik_pct") and not row.get("olasilik") and p is not None:
            p /= 100
        odds = number(row.get("nesine_oran") or row.get("oran"))
        if p is not None and not 0 <= p <= 1:
            quality["invalid_probability"] += 1
            p = None
        if odds is not None and odds <= 1:
            quality["invalid_odds"] += 1
            odds = None
        ko = row_kickoff(row, day)
        if ko and pub_dt:
            quality["published_after_kickoff" if pub_dt > ko else "file_published_before_kickoff"] += 1
        elif ko and not pub_dt:
            quality["no_git_provenance"] += 1
        timing = forecast_timing(row, day)
        quality["prediction_timing_" + timing] += 1
        if timing == "late":
            continue
        # Score the 1X2 probability triple even when the AI did not recommend
        # a main bet. Otherwise blank main picks hide model forecasting errors.
        vector = [number(row.get(k)) for k in ("olasilik_1", "olasilik_X", "olasilik_2")]
        if match is not None and all(pv is not None for pv in vector):
            if all(0 <= pv <= 1 for pv in vector) and abs(sum(vector) - 1) <= 0.02:
                ft = match["ft"]
                actual = [ft[0] > ft[1], ft[0] == ft[1], ft[0] < ft[1]]
                probability_actual = next(pv for pv, y in zip(vector, actual) if y)
                one_x_two.append({"brier": sum((pv - int(y)) ** 2 for pv, y in zip(vector, actual)),
                                  "logloss": -math.log(max(1e-9, probability_actual))})
            else:
                quality["invalid_1x2"] += 1
        won = evaluate_selection(select, match)
        if select and match is not None and won is None:
            quality["ungradeable_market"] += 1
        claim_score = score(row.get("gerceklesen_skor"))
        if claim_score and match is not None and claim_score != match["ft"]:
            scores_mismatched.append({"match": row.get("mac"), "claimed": claim_score,
                                     "reference": match["ft"], "source": match["source"]})
        claimed_status = str(row.get("durum") or "").upper()
        if claimed_status in ("TUTTU", "YATTI") and won is not None:
            if (claimed_status == "TUTTU") != won:
                statuses_mismatched.append({"match": row.get("mac"), "selection": select,
                                            "claimed": claimed_status, "actual": bool(won)})
        ev = p * odds - 1 if p is not None and odds is not None else None
        predictions.append({"match": row.get("mac"), "selection": select,
                            "market": group_market(select), "p": p, "odds": odds, "ev": ev,
                            "won": won, "reference_status": how, "source": match["source"] if match else None})
    return {"file": str(path.relative_to(root)), "first_git_commit": published,
            "quality": dict(quality), "metrics": summary(predictions),
            "by_market": {k: summary([x for x in predictions if x["market"] == k])
                          for k in sorted({x["market"] for x in predictions})},
            "scores_mismatched": scores_mismatched, "statuses_mismatched": statuses_mismatched,
            "one_x_two": {
                "n": len(one_x_two),
                "brier": round(sum(v["brier"] for v in one_x_two) / len(one_x_two), 6) if one_x_two else None,
                "logloss": round(sum(v["logloss"] for v in one_x_two) / len(one_x_two), 6) if one_x_two else None,
            },
            "predictions": predictions}


def _quoted_price_timing(row, day):
    observed = [row.get(key) for key in ("odds_observed_at", "nesine_odds_utc", "oran_zamani", "nesine_oran_zamani")
                if row.get(key)]
    if not observed:
        return "unknown"
    if row.get("odds_source") == "nesine_bulletin":
        kickoff = aware_timestamp(row.get("kickoff_iso"))
        decision = aware_timestamp(row.get("decision_utc"))
        prices = [aware_timestamp(stamp) for stamp in observed]
        if kickoff and any(t is not None and t >= kickoff for t in prices):
            return "late"
        if not (row.get("odds_observed_at") and kickoff and decision
                and all(t is not None and t <= decision < kickoff for t in prices)):
            return "unknown"
        return "prematch"
    clock = {key:row.get(key) for key in ("kickoff_iso","kickoff_utc","kickoff","baslama_zamani","ko","tarih","saat","saat_tsi")}
    status = [forecast_timing({**clock,"recorded_at":stamp},day) for stamp in observed]
    return "late" if "late" in status else "prematch" if all(x=="prematch" for x in status) else "unknown"


def audit_coupons(root, refs, nameindex, ai, day, path):
    data = rows(path)
    coupons = defaultdict(list)
    used_match = defaultdict(set)
    for number_in_file,r in enumerate(data,1):
        cid = str(r.get("kupon_adi") or r.get("kupon") or r.get("kupon_id") or "").strip()
        cno = str(r.get("kupon_no") or "").strip()
        key = cid + (" #" + cno if cno else "") if cid else f"<unidentified:{number_in_file}>"
        ref, how = resolve_reference(refs, nameindex, day, r)
        name = canonical_selection(r, coupon=True)
        timing = forecast_timing(r, day)
        won = None if timing == "late" or not cid else evaluate_selection(name, ref)
        match_id = str(r.get("nesine_kodu") or normal(r.get("mac")))
        odds = number(r.get("nesine_oran") or r.get("oran"))
        coupons[key].append({"match": str(r.get("mac") or ""), "selection": name,
                             "won": won, "reference_status": how, "prediction_timing": timing,
                             "price_timing": _quoted_price_timing(r,day),
                             "odds": odds if odds is not None and odds>1 else None,
                             "p": number(r.get("olasilik") or r.get("p_kalibre")),
                             "declared_leg_count": number(r.get("toplam_bacak") or r.get("bacak_sayisi")),
                             "claimed_status": r.get("ayak_durumu"),
                             "source": ref["source"] if ref else None})
        if match_id:
            used_match[match_id].add(key)
    out = []
    for cid, legs in sorted(coupons.items()):
        known = all(x["won"] is not None for x in legs)
        declared = {x["declared_leg_count"] for x in legs if x["declared_leg_count"] is not None}
        coherent = not declared or declared == {len(legs)}
        known = known and coherent
        odds = [x["odds"] for x in legs]
        p = [x["p"] for x in legs]
        claimed = Counter(str(x.get("claimed_status") or "") for x in legs)
        price_states = {x["price_timing"] for x in legs}
        price_timing = "late" if "late" in price_states else "prematch" if price_states == {"prematch"} else "unknown"
        product = math.prod(odds) if coherent and all(x is not None for x in odds) else None
        if product is not None and not math.isfinite(product):
            product = None
        proved = known and product is not None and price_timing == "prematch" and all(
            x["prediction_timing"] == "prematch" for x in legs)
        out.append({"coupon": cid, "legs": len(legs), "matched_legs": sum(x["won"] is not None for x in legs),
                    "status": ("won" if all(x["won"] for x in legs) else "lost") if known else "unverified",
                    "odds_product": round(product, 4) if product is not None else None,
                    "independent_p_product": round(math.prod(p), 6) if coherent and all(x is not None and 0 <= x <= 1 for x in p) else None,
                    "price_timing": price_timing, "prematch_price_proven": proved,
                    "claimed_leg_statuses": dict(claimed),
                    "losers": [x["match"] + " | " + str(x["selection"]) for x in legs if x["won"] is False]})
    n_cross = sum(1 for uses in used_match.values() if len(uses) > 1)
    return {"file": str(path.relative_to(root)), "rows": len(data), "coupons": out,
            "summary": {"coupons": len(out), "verified": sum(x["status"] != "unverified" for x in out),
                        "won": sum(x["status"] == "won" for x in out),
                        "outcome_and_prices_complete": sum(x["status"] != "unverified" and x["odds_product"] is not None for x in out),
                        "outcome_and_prematch_price_proven": sum(x["prematch_price_proven"] for x in out),
                        "reused_matches": n_cross,
                        "max_coupons_using_same_match": max((len(v) for v in used_match.values()), default=0)}}


def audit_market_prices(root, refs, nameindex, day, path):
    """Settle ALL priced selections, not only the single main CSV pick.

    A priced selection is not evidence that a bet was advised or placed.
    All selections for one match are correlated; family counts are NOT
    independent trial counts. Retain match counts by family for context.
    """
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (ValueError, OSError, MemoryError) as exc:
        return {"file": str(path.relative_to(root)), "error": type(exc).__name__}
    games = data.get("matches") or []
    match_count = len(games)
    counters = Counter()
    buckets = defaultdict(lambda: {"n": 0, "settled": 0, "won": 0, "p_sum": 0.0, "paired_won": 0,
                                    "p_n": 0, "priced": 0, "units": 0.0,
                                    "negative_ev_winners": 0, "positive_ev_losers": 0,
                                    "match_ids": set()})
    for game in games:
        code = game.get("code")
        match_name = game.get("match") or f"{game.get('home', '')} - {game.get('away', '')}"
        ref, how = resolve_reference(refs, nameindex, day, {
            "nesine_kodu": code, "mac": match_name})
        counters["matches"] += 1
        counters["match_join_" + how] += 1
        for sel in game.get("selections") or []:
            if not isinstance(sel, dict):
                continue
            name = sel.get("name")
            if not name:
                counters["selections_no_name"] += 1
                continue
            counters["selections_total"] += 1
            family = classify_family(str(name)) or group_market(str(name))
            direct = "direct" if sel.get("direct") is True else (
                "derived" if sel.get("direct") is False else "unknown")
            p = number(sel.get("fair_prob"))
            price = number(sel.get("odds"))
            if p is not None and not 0 <= p <= 1:
                counters["invalid_probabilities"] += 1
                p = None
            w = evaluate_selection(str(name), ref)
            for key in (family, "DIRECT:" + direct):
                group = buckets[key]
                group["n"] += 1
                if w is None:
                    continue
                if p is not None:
                    group["p_sum"] += p
                    group["p_n"] += 1
                    group["paired_won"] += int(w)
                group["settled"] += 1
                group["won"] += bool(w)
                group["match_ids"].add(str(code) if code is not None else normal(match_name))
                if price is not None and price > 1:
                    group["priced"] += 1
                    group["units"] += price - 1 if w else -1
                    if p is not None:
                        ev = p * price - 1
                        group["negative_ev_winners"] += bool(w and ev < 0)
                        group["positive_ev_losers"] += bool(not w and ev > 0)
            if w is not None:
                counters["settled_selections"] += 1
            else:
                counters["unsettled_selections"] += 1
    summarized = {}
    for family, group in buckets.items():
        n = group["settled"]
        priced = group["priced"]
        summarized[family] = {
            "total_choices": group["n"], "settled_choices": n,
            "distinct_matches": len(group["match_ids"]),
            "hits": group["won"],
            "hit_rate": round(group["won"] / n, 6) if n else None,
            "avg_predicted": round(group["p_sum"] / group["p_n"], 6) if group["p_n"] else None,
            "paired_probability_n": group["p_n"],
            "paired_hit_rate": round(group["paired_won"] / group["p_n"], 6) if group["p_n"] else None,
            "flat_roi": round(group["units"] / priced, 6) if priced else None,
            "negative_ev_winners": group["negative_ev_winners"],
            "positive_ev_losers": group["positive_ev_losers"],
        }
    return {"file": str(path.relative_to(root)), "matches": match_count,
            "coverage": dict(counters), "families": summarized,
            "caution": "Same-match choices are highly correlated; raw fair_prob may differ from final calibrated P."}


def audit_alternative_coupons(root, refs, nameindex, day, directory):
    """Examine supplementary JSON coupon proposals without double-counting CSV.

    An array of market candidates is NOT a set of tickets. Only objects with
    concrete non-empty legs under named coupons/tickets qualify. Neither
    the name of a file nor its simulation labels establish an actual bet.
    """
    files = []
    for path in sorted(directory.glob("*.json")):
        stem = path.stem.lower()
        if not (("kupon" in stem or "coupon" in stem or stem == "kasa_koruma_plani")
                and path.stat().st_size <= 8_000_000):
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError, MemoryError):
            continue
        if not isinstance(data, dict):
            continue
        records = data.get("coupons") or data.get("tickets") or []
        if isinstance(records, dict):
            iterator = [(str(k), v) for k, v in records.items()]
        elif isinstance(records, list):
            iterator = [(str(i + 1), v) for i, v in enumerate(records)]
        else:
            continue
        proposals = []
        for key, proposal in iterator:
            if not isinstance(proposal, dict) or not isinstance(proposal.get("legs"), list) or not proposal["legs"]:
                continue
            graded = []
            for leg in proposal["legs"]:
                if not isinstance(leg, dict):
                    continue
                ref, how = resolve_reference(refs, nameindex, day, leg)
                sel = canonical_selection(leg, coupon=True)
                won = evaluate_selection(sel, ref)
                graded.append({"code": leg.get("code") or leg.get("nesine_kodu"),
                               "name": sel, "match": leg.get("match"),
                               "odds": number(leg.get("odds") or leg.get("nesine_oran")),
                               "won": won, "match_status": how})
            if not graded:
                continue
            full = all(leg["won"] is not None for leg in graded)
            proposals.append({
                "id": str(proposal.get("coupon_id") or proposal.get("kupon") or
                          proposal.get("title") or key),
                "n_legs": len(graded),
                "settled_legs": sum(x["won"] is not None for x in graded),
                "status": ("won" if all(x["won"] for x in graded) else "lost") if full else "unverified",
                "losing_legs": [str(x["match"]) + " | " + str(x["name"])
                                for x in graded if x["won"] is False and x["match"]],
                "legs": graded,
            })
        if proposals:
            files.append({"file": str(path.relative_to(root)),
                          "proposals": proposals,
                          "count": len(proposals),
                          "scored": sum(p["status"] != "unverified" for p in proposals),
                          "won": sum(p["status"] == "won" for p in proposals),
                          "warning": "Alternative proposal formats may overlap standard CSV; do not add counts."})
    return files

def audit_placed_ledger(root):
    out = {}
    for path in sorted((root / "reports/ledger").glob("placed_bets_*.csv")):
        tickets = defaultdict(list)
        for r in rows(path):
            tickets[(r.get("coupon_id") or "").strip()].append(r)
        seen, complete, stakes, payouts = 0, 0, 0.0, 0.0
        uncertain, ticket_details = [], []
        reused = defaultdict(set)
        for cid, legs in tickets.items():
            if not cid:
                uncertain.append({"ticket": cid, "reason": "missing_id"})
                continue
            seen += 1
            for leg in legs:
                key = str(leg.get("nesine_code") or leg.get("event_id") or normal(leg.get("match")))
                if key and key not in ("None", "nan"):
                    reused[key].add(cid)
            stakes_by_leg = {n for r in legs if (n := number(r.get("stake_tl"))) is not None}
            stake = next(iter(stakes_by_leg)) if len(stakes_by_leg) == 1 else None
            payout_values = {number(r.get("payout_tl")) for r in legs if number(r.get("payout_tl")) is not None}
            payout = next(iter(payout_values)) if len(payout_values) == 1 else None
            counts = {n for r in legs if (n := number(r.get("n_legs"))) is not None}
            recorded_leg_count = next(iter(counts)) if len(counts) == 1 else None
            coherent = (recorded_leg_count is not None and recorded_leg_count == len(legs)
                        and all(str(r.get("selection") or "").strip() not in ("", "?") for r in legs))
            screen_states = {normal(r.get("coupon_screen"))
                             for r in legs if str(r.get("coupon_screen") or "").strip()}
            # An unfinalized ticket can have a zero/blank interim payout.
            # Do NOT treat this as a financial loss before settlement.
            unsettled = bool(screen_states & {"bekliyor", "acik", "canli"})
            odds = [number(r.get("odds")) for r in legs]
            all_odds = (math.prod(odds) if odds and all(o is not None and o > 1 for o in odds)
                        else None)
            screen_status = "/".join(sorted(screen_states)) if screen_states else "unknown"
            terminal = {"kazandi", "tuttu", "yatti", "kaybetti", "iade", "iptal", "kismi iade"}
            complete_record = (coherent and stake is not None and stake > 0 and payout is not None and payout >= 0
                               and len(screen_states) == 1 and screen_states <= terminal and not unsettled)
            consistent = True
            if complete_record:
                if screen_status in {"kazandi","tuttu"}:
                    consistent = payout > 0
                elif screen_status in {"yatti","kaybetti"}:
                    consistent = payout == 0
                elif screen_status in {"iade","iptal"}:
                    consistent = math.isclose(payout,stake,rel_tol=0,abs_tol=.01)
                else:
                    consistent = 0 < payout < stake
            is_verified_record = complete_record and consistent
            details = {"ticket": cid, "legs": len(legs), "expected_legs": recorded_leg_count,
                       "stake_tl": stake, "recorded_payout_tl": payout,
                       "recorded_total_odds": number(legs[0].get("total_odds")),
                       "recomputed_leg_odds_product": round(all_odds, 4) if all_odds is not None else None,
                       "status_from_screen": screen_status,
                       "settled_for_cash_flow": is_verified_record}
            if not is_verified_record:
                reason = ("pending_settlement" if unsettled else "payout_status_conflict" if complete_record
                          else "incomplete_legs_or_stake_or_payout")
                uncertain.append({"ticket": cid, "reason": reason,
                                  "rows": len(legs), "expected_legs": recorded_leg_count,
                                  "stake": stake, "payout": payout})
                details["exclusion"] = reason
            else:
                complete += 1
                stakes += stake
                payouts += payout  # payout is repeated on EACH LEG; count it once per coupon
                details["net_tl"] = round(payout - stake, 2)
            ticket_details.append(details)
        out[path.name] = {"ticket_ids": seen, "fully_specified_with_payout": complete,
                          "ticket_details": ticket_details,
                          "reused_match_keys": sum(len(ids) > 1 for ids in reused.values()),
                          "most_reused_matches": sorted(
                              ({"match_key": k, "coupon_count": len(ids)} for k, ids in reused.items() if len(ids) > 1),
                              key=lambda x: -x["coupon_count"])[:10],
                          "known_stakes_tl": round(stakes, 2),
                          "known_payouts_tl": round(payouts, 2),
                          "known_net_tl": round(payouts - stakes, 2),
                          "excluded": uncertain,
                          "caution": "Transcribed screenshots are NOT independently verified transactions."}
    return out



def shared_scorecards(root):
    """Secondary coverage: reports whose raw AI predictions are not in Git.

    Never merge these with independently regenerated counts. They may be
    interim, and originate from the same shared score pipeline.
    """
    out = {}
    for path in sorted((root / "degerlendirme").glob("????-??-??.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        for ai, entry in (data.get("ais") or {}).items():
            if ai not in AIS or not isinstance(entry, dict):
                continue
            out.setdefault(ai, {})[str(data.get("date") or path.stem)] = {
                "source": str(path.relative_to(root)),
                "as_of": data.get("score_snapshot_tsi") or data.get("built"),
                "interim": data.get("status") == "interim",
                "graded": entry.get("main_picks"),
                "hits": entry.get("hits"),
                "flat_units": entry.get("flat_return"),
                "coupons_graded": len(entry.get("coupons") or []),
                "coupons_won": sum(x.get("won") is True for x in entry.get("coupons") or []),
                "caution": "Shared secondary scoreboard, not raw prediction reprocessing."
            }
    return out

def run(root):
    refs = load_references(root)
    nameindex = index_reference(refs)
    historical_shared = shared_scorecards(root)
    output = {"method": {
        "settlement": "Archived external result scores + shared goal-market settlement parser",
        "joining": "exact numeric Nesine code first; else unique normalized match name for the same date",
        "publication": "Earliest Git commit is a file-level upper bound on publication time, not proof of per-row pre-match creation",
        "scope": "Standard prediction and coupon CSVs, all available global market pricing, supplemental JSON coupon proposals and screen-transcribed placed-bet ledger",
        "caution": "This is a historical audit, not a live forward test or proof of profitability."},
        "reference_matches": len(refs), "ais": {}, "placed_ledger": audit_placed_ledger(root),
        "secondary_shared_scorecards": historical_shared}
    for ai in AIS:
        area = root / "tahminler" / ai
        entries = {}
        all_preds = []
        for directory in sorted(area.glob("????-??-??")):
            if not directory.is_dir() or not STAMP.fullmatch(directory.name):
                continue
            day = directory.name
            mp = directory / "mac_tahminleri.csv"
            cp = directory / "kuponlar.csv"
            predict = audit_prediction_file(root, refs, nameindex, ai, day, mp) if mp.exists() else None
            coupons = audit_coupons(root, refs, nameindex, ai, day, cp) if cp.exists() else None
            if predict:
                all_preds.extend(predict.pop("predictions"))
            market_file = directory / "nesine_global.json"
            market_prices = audit_market_prices(root, refs, nameindex, day, market_file) if market_file.is_file() else None
            alternative_coupons = audit_alternative_coupons(root, refs, nameindex, day, directory)
            entries[day] = {"predictions": predict, "coupons": coupons,
                            "market_prices": market_prices, "alternative_coupons": alternative_coupons}
        one_x_two_by_day = [v["predictions"]["one_x_two"] for v in entries.values() if v["predictions"]]
        n_1x2 = sum(v["n"] for v in one_x_two_by_day)
        overall_1x2 = {
            "n": n_1x2,
            "brier": round(sum(v["brier"] * v["n"] for v in one_x_two_by_day if v["n"]) / n_1x2, 6) if n_1x2 else None,
            "logloss": round(sum(v["logloss"] * v["n"] for v in one_x_two_by_day if v["n"]) / n_1x2, 6) if n_1x2 else None,
        }
        output["ais"][ai] = {"dates": entries, "overall": summary(all_preds),
                             "one_x_two": overall_1x2,
                             "available_prediction_files": sum(v["predictions"] is not None for v in entries.values())}
    return output


def render(report):
    out = ["# Beş yapay zekânın tüm erişilebilir geçmişine ilişkin veri ve tahmin denetimi", "",
           "Sonuçlar yalnızca bağımsız skor referansı bulunan maçlar için puanlandı.",
           "Eski CSV'lerdeki TUTTU/YATTI etiketleri ve yazılı skorlar, referans kabul edilmedi.",
           "Git'e sonradan yüklenen maç tahminleri ileriye dönük performans kanıtı değildir.", "",
           "## Ana tercih özeti", "",
           "| Yapay zekâ | Ham kayıt | Sonuçlanan tercih | Doğru | İsabet | 1 birim ROI | Kazanan negatif EV | Kaybeden pozitif EV |",
           "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for ai, info in report["ais"].items():
        m = info["overall"]
        hit = f"%{100 * m['hit_rate']:.1f}" if m["hit_rate"] is not None else "-"
        roi = f"%{100 * m['flat_roi']:+.1f}" if m["flat_roi"] is not None else "-"
        out.append(f"| {ai} | {m['rows']} | {m['settled']} | {m['wins']} | {hit} | {roi} | {m['negative_ev_winners']} | {m['positive_ev_losers']} |")
    out += ["", "## Ham verisi GitHub'da bulunmayan / ikincil ortak skor raporları", "",
            "Buradaki skorlar ham CSV'den yeniden hesaplanmadı. Günler ve yöntemler farklıdır; "
            "yukarıdaki ana tahmin tablosuna EKLENMEZ. Ara raporlar geçici olabilir.", "",
            "| AI | Gün | Raporlanan doğru / puanlanan | 1 birim getiri | Durum |",
            "|---|---|---:|---:|---|"]
    for ai, dates in report["secondary_shared_scorecards"].items():
        for day, x in dates.items():
            if x["graded"] is None:
                continue
            status = "ara" if x["interim"] else "dosyadaki"
            out.append(f"| {ai} | {day} | {x['hits']}/{x['graded']} | "
                       f"{x['flat_units'] if x['flat_units'] is not None else '-'} | {status} |")
    out += ["", "## Tüm maçların 1X2 olasılık kalitesi (ana seçim olmayanlar dahil)", "",
            "| Yapay zekâ | Sonucu bilinen 1X2 dağılımı | Brier (düşük iyi) | Log-loss (düşük iyi) |",
            "|---|---:|---:|---:|"]
    for ai, info in report["ais"].items():
        one = info["one_x_two"]
        brier = f"{one['brier']:.4f}" if one["brier"] is not None else "-"
        loss = f"{one['logloss']:.4f}" if one["logloss"] is not None else "-"
        out.append(f"| {ai} | {one['n']} | {brier} | {loss} |")
    out += ["", "## Veri kalitesi, tarihe göre", ""]
    for ai, info in report["ais"].items():
        out += [f"### {ai}", ""]
        if not info["dates"]:
            out.append("- Ham tarihli dosya yok; yokluk başarısızlık değildir.")
            continue
        for day, entry in info["dates"].items():
            p = entry["predictions"]
            c = entry["coupons"]
            if p:
                q = p["quality"]
                out.append(f"- {day}: {q.get('raw_rows', 0)} satır; {p['metrics']['settled']} sonuçlanabilen ana tercih; "
                           f"{q.get('no_main_selection', 0)} boş ana tercih; "
                           f"{q.get('join_unique_name', 0)} yalnız isim eşleşmesi; "
                           f"{q.get('published_after_kickoff', 0)} satırın başlama saati Git'te ilk yayından önce; "
                           f"{len(p['scores_mismatched'])} skor ve {len(p['statuses_mismatched'])} TUTTU/YATTI çelişkisi.")
            if c:
                cs = c["summary"]
                out.append(f"  Kupon: {cs['coupons']} kupon, {cs['verified']} doğrulanabilir, "
                           f"{cs['won']} kazanan, {cs['reused_matches']} kuponlar arası tekrarlanan maç. "
                           f"Maç önü karar ve fiyat zamanı kanıtı: {cs['outcome_and_prematch_price_proven']}.")
        out.append("")
    out += ["## Tüm fiyatlanan bahis pazarları (yalnız ana seçimler değil)", "",
            "Bu tarama nesine_global.json kayıtlarındaki bütün sunulan pazarları kapsar. "
            "Aynı maçın farklı bahisleri bağımsız değildir. Ham fair_prob son kupon kalibrasyonu değildir.", ""]
    for ai, info in report["ais"].items():
        for day, entry in info["dates"].items():
            market = entry.get("market_prices")
            if not market:
                continue
            if market.get("error"):
                out.append(f"- {ai} {day}: fiyatlama dosyası okunamadı ({market['error']}).")
                continue
            q = market["coverage"]
            out.append(f"- {ai} {day}: {market['matches']} bülten maçı, "
                       f"{q.get('selections_total', 0)} pazar seçimi, "
                       f"{q.get('settled_selections', 0)} skorla karara bağlanabilen seçim.")
            groups = [(name, rec) for name, rec in market["families"].items()
                      if not name.startswith("DIRECT:") and rec["settled_choices"] >= 30]
            groups.sort(key=lambda x: x[1]["settled_choices"], reverse=True)
            for name, rec in groups[:8]:
                roi = f"%{100 * rec['flat_roi']:+.1f}" if rec["flat_roi"] is not None else "-"
                out.append(f"  - {name}: {rec['hits']}/{rec['settled_choices']} tercih; "
                           f"{rec['distinct_matches']} farklı maç; varsayımsal ROI {roi}.")
    out += ["", "## Alternatif JSON kupon taslakları (CSV kuponlardan ayrı)", "",
            "Yalnızca legs içeren kupon/ticket taslakları notlanır. "
            "Aynı taslağın farklı dosyalarda tekrarı olabilir; toplamlar birleştirilmez. "
            "Bunlar oynanmış kupon kanıtı değildir.", ""]
    for ai, info in report["ais"].items():
        for day, entry in info["dates"].items():
            files = entry.get("alternative_coupons") or []
            for obj in files:
                out.append(f"- {ai} {day} / {obj['file'].split('/')[-1]}: "
                           f"{obj['count']} taslak; {obj['scored']} sonucu bilinen; "
                           f"{obj['won']} tam isabet.")
    out += ["", "## Gerçekten oynandığı bildirilen arşiv kayıtları", "",
            "Yalnız placed_bets dosyaları; öneri kuponları bunlara dahil edilmez. "
            "Ekran aktarımı ödeme sisteminden bağımsız kanıt değildir.", ""]
    for filename, item in report["placed_ledger"].items():
        out.append(f"- {filename}: {item['ticket_ids']} kimlikli kupon; "
                   f"{item['fully_specified_with_payout']} kapanmış/ödemesi kayıtlı; "
                   f"{len(item['excluded'])} eksik, açık veya belirsiz; "
                   f"{item['reused_match_keys']} maç birden fazla kuponda.")
        for ticket in item["ticket_details"]:
            net = (f"{ticket['net_tl']:+.2f} TL" if "net_tl" in ticket else "hesaplanamaz")
            out.append(f"  - {ticket['ticket']}: {ticket['legs']} bacak, "
                       f"durum: {ticket['status_from_screen']}, "
                       f"tutar: {ticket['stake_tl'] if ticket['stake_tl'] is not None else '-'} TL, "
                       f"net: {net}.")
        if item["fully_specified_with_payout"]:
            out.append(f"  - Yalnız tam sonuçlu kayıtlarda toplam: "
                       f"{item['known_stakes_tl']:.2f} TL tutar, "
                       f"{item['known_payouts_tl']:.2f} TL ödeme, "
                       f"{item['known_net_tl']:+.2f} TL net. "
                       f"Eksik/açık kuponlar hariç; tüm günün toplamı değil.")
    out += ["", "## Güvenlik ve yöntem", "",
            "- Sonucu bilinmeyen maç kayıp sayılmaz; aynı kuponun ödemesi her bacakta tekrar sayılmaz.",
            "- Tahmini kaybeden ama pozitif EV olan seçim ile tutan ama negatif EV olan seçim ayrıştırılır.",
            "- Kalibrasyon ve strateji değişiklikleri, sonuç sonrası seçilmiş aynı maçlarla değil bağımsız ileri dönemle onaylanır.",
            "- Kupon tahminleri, ekran görüntülerinden aktarılmış oynanmış kupon kayıtlarından ayrıdır.", ""]
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", type=Path, default=ROOT)
    ap.add_argument("--out", type=Path, default=None,
                    help="Output folder. Default: reports/audits relative to the repository.")
    args = ap.parse_args(argv)
    root = args.root.resolve()
    out = args.out or (root / "reports/audits")
    if not out.is_absolute():
        out = root / out
    report = run(root)
    out.mkdir(parents=True, exist_ok=True)
    (out / "ai_history_audit.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    (out / "ai_history_audit.md").write_text(render(report), encoding="utf-8")
    total_choices = sum((entry.get("market_prices") or {}).get("coverage", {}).get("selections_total", 0)
                        for a in report["ais"].values() for entry in a["dates"].values())
    print(f"Audited {sum(v['overall']['rows'] for v in report['ais'].values())} prediction rows "
          f"and {total_choices} priced-market selections; results: {out / 'ai_history_audit.md'}")


if __name__ == "__main__":
    main()
