"""Results tracking for the Nesine predictions: settle, then measure whether the probabilities are right.

    python scripts/nesine_takip.py sonuc --date 2026-11-19   # fetch results, settle every recorded selection
    python scripts/nesine_takip.py rapor                      # cumulative hit-rate / calibration report

Inputs: reports/daily/<date>/takip_kayit.json (last pre-kick-off prediction per match, written by
nesine_global.py) and the coupons in reports/daily/<date>/kupon_*.json. Results (HT and 90-minute score) come
from Nesine's public live-score feed by event code, ESPN as fallback. Output: takip_sonuc.json per day and
reports/takip/ozet.md (calibration by probability band, by market family, direct vs model, the safest pick
per match, and every coupon built).
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from nesine_global import DAILY, LEGACY_DAILY, PREDICTIONS_FILE, TSI  # noqa: E402

from quantfoot.data.disabled_sources import is_fotmob
from quantfoot.data.fixture_time import EASTERN, ISTANBUL, UTC, fixture_time, provider_dates, recorded_kickoff, result_matches_fixture  # noqa: E402
from quantfoot.data.match_research import espn_events  # noqa: E402
from quantfoot.data.nesine import FINISHED, betting_day, fetch_results as fetch_nesine_results  # noqa: E402
from quantfoot.evaluation.coupon_history import LEGACY_LAST_DAY, recorded_outcomes, settled_coupon_history, valid_number  # noqa: E402
from quantfoot.evaluation.espn_score_cache import (  # noqa: E402
    espn_cache_needs_refresh, refresh_cached_espn_score, safe_cached_espn_score,
)
from quantfoot.evaluation.settlement import (  # noqa: E402
    BetResult, _pair, accumulator_return, decimal_odds, enrich_results_stats, fetch_espn_result, merge_stats,
    money_amount, receipt_status, recorded_coupon_payout, settle_result, settle_selection, stake_sensitive_market)

RESULTS_FILE = "takip_sonuc.json"
OUT = DAILY / "takip" / "ozet.md"  # the AI's own folder




def day_dir(day: str) -> Path:
    """The AI's own folder for the day; days up to 19 Nov 2026 were written to the old shared reports/daily."""
    own = DAILY / day
    return own if own.exists() or day > LEGACY_LAST_DAY or not (LEGACY_DAILY / day).exists() else LEGACY_DAILY / day

def _event_ids(day: str, store: dict) -> dict[str, str]:
    """ESPN event id per recorded match: from the research, else by name/kick-off matching."""
    ids = {code: rec["espn_event"] for code, rec in store.items() if rec.get("espn_event")}
    missing = {c: r for c, r in store.items() if c not in ids}
    if missing:
        from quantfoot.data.match_dossier import select_named_fixture
        kickoffs = {c: recorded_kickoff(r) for c, r in missing.items()}
        dates = provider_dates(kickoffs.values(), (UTC, EASTERN), tolerance_min=45)
        pool = [x for d in dates for x in espn_events(d.strftime("%Y%m%d"))]
        for code, rec in missing.items():
            if kickoffs[code] is None:
                continue
            hit = select_named_fixture(pool, rec["home"], rec["away"], kickoff=kickoffs[code])
            if hit:
                ids[code] = hit["id"]
    return ids


def settle_day(day: str, *, now: dt.datetime | None = None) -> dict:
    from quantfoot.data.arsiv import espn_score_status
    from quantfoot.paths import atomic_write_json

    d = day_dir(day)
    path = d / PREDICTIONS_FILE
    if not path.exists():
        return {}
    store = json.loads(path.read_text(encoding="utf-8"))
    res_path = d / RESULTS_FILE
    results = json.loads(res_path.read_text(encoding="utf-8")) if res_path.exists() else {}
    now = now or dt.datetime.now(UTC)
    d0 = dt.date.fromisoformat(day)
    dates = set(provider_dates((recorded_kickoff(r) for r in store.values()), (ISTANBUL,)))
    dates.update({d0, d0 + dt.timedelta(days=1)})
    nesine = fetch_nesine_results([value.isoformat() for value in sorted(dates)])
    ids = _event_ids(day, store)
    index = []
    for code, forecast in store.items():
        ko = recorded_kickoff(forecast)
        item = {**forecast, "code": code, "date": ko.astimezone(ISTANBUL).date().isoformat() if ko else day}
        if code in ids:
            item["espn_id"] = ids[code]
        index.append(item)
        old = results.get(code) or {}
        trusted_old = (old.get("fixture_verified") is True and old.get("result_source") in {"Nesine", "ESPN"}
                       and not is_fotmob(old.get("source")) and result_matches_fixture(forecast, old, require_evidence=True))
        official = nesine.get(int(code)) if str(code).isdigit() else None
        if official and official.get("result_conflict"):
            results[code] = {"completed": False, "result_conflict": True, "status": official.get("status")}
            continue
        official = official if official and result_matches_fixture(forecast, official, require_evidence=True) else None
        status = (official or {}).get("status")
        if official and status in ("Ksl.", "ABD", "PST", "CANC", "SUSP", "AWD", "WO"):
            results[code] = {"completed": False, "result_conflict": bool(official.get("result_conflict")),
                             "status": status}
            continue

        def final_parts(record, provider):
            phase = record.get("status")
            final = record.get("completed") is True or (provider == "Nesine" and record.get("regulation_verified") is True)
            if (not final or record.get("result_conflict") or not isinstance(phase, str)
                    or (phase not in FINISHED if provider == "Nesine" else espn_score_status(phase) is None)):
                return None
            ft, ht = _pair(record.get("ft90")), _pair(record.get("ht"))
            if ft is None or (ht is not None and any(h > f for h, f in zip(ht, ft, strict=True))):
                return None
            return ft, ht

        result, source = official or {}, "Nesine"
        parts = final_parts(result, source)
        if parts is None or parts[1] is None:
            old_good = trusted_old and old.get("completed") is True and _pair(old.get("ft90")) is not None
            if parts is None and old_good and old.get("result_source") == "Nesine":
                result, parts = old, final_parts(old, "Nesine")
            recent_espn = (old_good and old.get("result_source") == "ESPN" and ko is not None
                           and dt.timedelta(0) <= now - ko <= dt.timedelta(days=3))
            if ((parts is None or parts[1] is None) and code in ids
                    and (not old_good or _pair(old.get("ht")) is None or recent_espn)):
                fresh = fetch_espn_result(ids[code])
                if fresh and result_matches_fixture(forecast, fresh, require_evidence=True):
                    espn_parts = final_parts(fresh, "ESPN")
                    if parts is None and espn_parts is not None:
                        result, source, parts = fresh, "ESPN", espn_parts
                    elif (parts is not None and espn_parts is not None and parts[0] == espn_parts[0]
                          and espn_parts[1] is not None and fresh.get("ht_evidence") == "timeline"
                          and status == "MS" and fresh.get("status") == "FT"):
                        parts = (parts[0], espn_parts[1])
            if (parts is not None and parts[1] is None and old_good and parts[0] == _pair(old.get("ft90"))
                    and source == old.get("result_source") and result.get("status") == old.get("status")):
                parts = (parts[0], _pair(old.get("ht")))
            if parts is None and old_good:
                result, source = old, old.get("result_source")
                parts = final_parts(old, source)
        if parts is None:
            results[code] = {"completed": False, "status": status or "maç kimliği/sonuç bekleniyor"}
            continue
        ft, ht = parts
        result = {**result, "completed": True, "ht": list(ht) if ht is not None else None, "ft90": list(ft),
                  "fixture_verified": True, "result_source": source}
        history = list(old.get("score_revisions") or [])
        prior_scores = _pair(old.get("ft90")), _pair(old.get("ht"))
        if (trusted_old and old.get("status") == result["status"] and old.get("result_source") == source
                and prior_scores == (ft, ht)):
            merge_stats(result, old)
        if old.get("completed") and prior_scores != (ft, ht):
            history.append({"ft90": old.get("ft90"), "ht": old.get("ht"), "source": old.get("result_source")})
        if history:
            result["score_revisions"] = history
        results[code] = result

    enrich_results_stats(results, index, fetch_espn=fetch_espn_result)
    for code, rec in results.items():
        if not rec.get("completed") or code not in store:
            continue
        won, special = {}, {}
        for name in store[code]["s"]:
            try:
                outcome = settle_result(name, rec)
            except (ValueError, KeyError, TypeError):
                continue
            if outcome is None:
                continue
            if stake_sensitive_market(name):
                special[name] = outcome.value
            elif outcome.binary is not None:
                won[name] = outcome.binary
        rec["won"] = won
        if special:
            rec["stake_settlements"] = special
        else:
            rec.pop("stake_settlements", None)
    atomic_write_json(res_path, results)
    done = sum(1 for v in results.values() if v.get("completed"))
    print(f"{day}: {len(store)} maç kayıtlı, {done} sonuçlandı")
    return results


def _family(name: str) -> str:
    n = name.replace("DEĞİL(", "")
    if n.startswith("İY/MS"):
        return "İY/MS"
    if "&" in n:
        return "Kombine (A & B)"
    if "Korner" in n:
        return "Korner"
    if "Kart" in n:
        return "Kart"
    for prefix, fam in (("MS ", "Maç sonucu"), ("ÇŞ ", "Çifte şans"), ("KG", "Karşılıklı gol"), ("İY KG", "İY karşılıklı gol"),
                        ("2Y KG", "2Y karşılıklı gol"), ("İY ", "İlk yarı"), ("2Y ", "İkinci yarı"), ("Ev ", "Ev sahibi golleri"),
                        ("Dep ", "Deplasman golleri"), ("Hnd", "Handikap"), ("İlk Gol", "İlk gol"), ("Tek", "Tek/Çift"), ("Çift", "Tek/Çift")):
        if n.startswith(prefix):
            return fam
    if n[0].isdigit() and ("Üst" in n or "Alt" in n):
        return "Alt/Üst"
    if "Gol" in n:
        return "Gol aralığı"
    return "Diğer"


def _rows(days: list[str]) -> tuple[list[tuple], list[dict]]:
    """(p, won, family, direct, is_safest_pick) per settled selection, and settled coupons."""
    rows, coupons = [], []
    for day in days:
        d = day_dir(day)
        if not (d / RESULTS_FILE).exists():
            continue
        store = json.loads((d / PREDICTIONS_FILE).read_text(encoding="utf-8"))
        results = json.loads((d / RESULTS_FILE).read_text(encoding="utf-8"))
        for code, res in results.items():
            if code not in store:
                continue
            sels = store[code].get("s") or {}
            usable = []
            for name, won in recorded_outcomes(res).items():
                v = sels.get(name)
                if not isinstance(v, (list, tuple)) or len(v) < 3:
                    continue
                p, odds = valid_number(v[0]), valid_number(v[1])
                if p is not None and odds is not None and 0 <= p <= 1 and odds > 1:
                    usable.append((name, p, odds, bool(v[2]), won))
            eligible = [(p, n) for n, p, o, _, _ in usable if o >= 1.20]
            safest = max(eligible)[1] if eligible else None
            rows.extend((p, won, _family(name), direct, name == safest, odds)
                        for name, p, odds, direct, won in usable)
        for c in settled_coupon_history(d, DAILY / day, results):
            coupons.append({"file": f"{day}/{c['file']}", "odds": c["odds"], "p": c["prob"],
                            "won": c["won"], "legs_won": c["legs_won"], "legs": c["legs_total"]})
    return rows, coupons


LEDGER = ROOT / "reports" / "ledger"
NESINE_CACHE = LEDGER / "results_nesine.json"
ALIASES = {"+6 Gol": "6+ Gol"}


def _system_prob(code: str, sel: str, kickoff: str) -> float | None:
    """The system's last pre-kick-off probability for a played leg (betting day 07:00-07:00)."""
    ko = fixture_time(kickoff, legacy_istanbul=True)
    if not code or ko is None:
        return None
    day = betting_day(ko)
    path = day_dir(day) / PREDICTIONS_FILE
    if not path.exists():
        return None
    rec = json.loads(path.read_text(encoding="utf-8")).get(code) or {}
    if any(rec.get(field) for field in ("kickoff_iso", "kickoff_utc", "ko", "kickoff")):
        saved = recorded_kickoff(rec)
        if saved is None or abs((saved - ko).total_seconds()) >= 60:
            return None
    v = (rec.get("s") or {}).get(sel)
    return v[0] if v else None


def played_coupons() -> list[dict]:
    """The user's real coupons (reports/ledger/placed_bets_*.csv), settled leg by leg: Nesine results by event
    code, ESPN by event id; legs the system cannot settle fall back to the result read off the Nesine screen."""
    import csv
    cache = json.loads(NESINE_CACHE.read_text(encoding="utf-8")) if NESINE_CACHE.exists() else {}
    by: dict = {}
    for f in sorted(LEDGER.glob("placed_bets_*.csv")):
        espn_path = LEDGER / f"results_{f.stem.replace('placed_bets_', '')}.json"
        espn_cache = json.loads(espn_path.read_text(encoding="utf-8")) if espn_path.exists() else {}
        rows = list(csv.DictReader(f.open(encoding="utf-8")))
        codes = {r.get("nesine_code") for r in rows if r.get("nesine_code")}
        need = sorted({ko.astimezone(ISTANBUL).date().isoformat() for r in rows if r.get("nesine_code")
                       and (not (cache.get(r["nesine_code"]) or {}).get("completed")
                            or not result_matches_fixture(r, cache.get(r["nesine_code"]) or {}, require_evidence=True))
                       and (ko := recorded_kickoff(r)) is not None})
        if need:
            cache.update({str(k): v for k, v in fetch_nesine_results(need).items() if str(k) in codes})
        checked_espn = set()
        for r in rows:
            res = None
            if r.get("nesine_code"):
                res = cache.get(r["nesine_code"])
            elif eid := r.get("event_id"):
                previous = espn_cache.get(eid)
                binding = result_matches_fixture(r, previous or {}, require_evidence=True)
                if eid not in checked_espn and (not binding or espn_cache_needs_refresh(previous)):
                    checked_espn.add(eid)
                    fresh = fetch_espn_result(eid)
                    if result_matches_fixture(r, fresh or {}, require_evidence=True):
                        espn_cache[eid] = refresh_cached_espn_score(previous if binding else None, fresh)
                res = safe_cached_espn_score(espn_cache.get(eid))
            selection = r.get("selection", "")
            bound = result_matches_fixture(r, res or {}, require_evidence=True)
            outcome = settle_result(ALIASES.get(selection, selection), res) if bound else None
            special = stake_sensitive_market(selection)
            receipt_leg = {"✓": BetResult.WIN, "✗": BetResult.LOSS}.get(r.get("leg_screen")) if not special else None
            conflict = bool(res and res.get("completed") and not bound) or (
                receipt_leg is not None and outcome is not None and outcome is not receipt_leg)
            if receipt_leg is not None:
                outcome = receipt_leg
            c = by.setdefault((f.stem, r["coupon_id"]), {
                "day": f.stem.replace("placed_bets_", "").replace("_", "-"), "id": r["coupon_id"], "placed": r["placed_at"],
                "stake": money_amount(r.get("stake_tl")), "odds": decimal_odds(r.get("total_odds")),
                "n": int(r["n_legs"]) if str(r.get("n_legs") or "").isdigit() else 0, "screen": r.get("coupon_screen") or "", "legs": [], "receipt_rows": []})
            c["receipt_rows"].append(r)
            if r.get("match"):
                c["legs"].append({"match": r["match"], "sel": selection,
                                  "won": outcome.binary if outcome and not special else None,
                                  "settlement": outcome.value if outcome else None, "result_conflict": conflict,
                                  "odds": decimal_odds(r.get("odds")), "stake_sensitive": special,
                                  "p": _system_prob(r.get("nesine_code") or "", selection, r.get("kickoff") or "")})
        if espn_cache:
            espn_path.write_text(json.dumps(espn_cache, ensure_ascii=False, indent=1), encoding="utf-8")
    if cache:
        NESINE_CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=1), encoding="utf-8")
    out = []
    for c in by.values():
        grades = [(BetResult(leg["settlement"]) if leg["settlement"] else None, leg["odds"]) for leg in c["legs"]]
        factor = (None if any(leg["result_conflict"] for leg in c["legs"])
                  else accumulator_return(grades, c["n"], quoted_total=c["odds"]))
        verified = recorded_coupon_payout(c.pop("receipt_rows"))
        official = verified[0] if verified else receipt_status(c["screen"])
        # The whole coupon can have official evidence even if every leg mark is blank.
        # Compare outcomes, not payout amounts: boosts/fees/cash-outs can alter the latter.
        conflict = any(leg["result_conflict"] for leg in c["legs"])
        if factor is not None:
            factor_state = "loss" if factor == 0 else "refund" if abs(factor - 1) <= 1e-9 else "win"
            conflict = conflict or (official in ("loss", "refund", "win") and official != factor_state)
        if conflict:
            factor = None
        c["result_conflict"] = conflict
        labels = {"win": "TUTTU", "loss": "yattı", "refund": "iade", "partial": "kısmi sonuç"}
        c["payout"] = None
        if verified:
            state, c["stake"], c["payout"] = verified
            c["status"] = labels[state]
        elif official in labels:
            c["status"] = f"{labels[official]} (ödeme belirsiz)"
        elif factor is not None:
            c["status"] = "hesaplandı (ödeme doğrulanmadı)"
        else:
            c["status"] = "bekliyor"
        c["projected_payout"] = round(c["stake"] * factor, 2) if c["stake"] is not None and factor is not None else None
        ps = [leg["p"] for leg in c["legs"]]
        c["p"] = (float(np.prod(ps)) if ps and all(p is not None for p in ps) and len(ps) == c["n"]
                  and not any(leg["stake_sensitive"] for leg in c["legs"]) else None)
        out.append(c)
    return out


def _played_section() -> list[str]:
    coupons = played_coupons()
    if not coupons:
        return []
    done = [c for c in coupons if c["payout"] is not None and c["stake"]]
    lines = ["", "## Oynanan kuponlar (gerçek para)", "",
             "Gerçek nete yalnız tutarlı ekran kayıtları girer; standart kombine hesabı ayrı gösterilir.", ""]
    if done:
        stake, pay = sum(c["stake"] for c in done), sum(c["payout"] for c in done)
        lines += [f"**Toplam:** {len(done)} kupon · yatırılan {stake:,.0f} TL · dönen {pay:,.2f} TL · net **{pay - stake:+,.2f} TL** · "
                  f"tutan {sum(c['status'] == 'TUTTU' for c in done)}", "",
                  "| Gün | Kupon | Yatırılan | Dönen | Net | Tutan |", "|---|---|---|---|---|---|"]
        for day in sorted({c["day"] for c in done}):
            b = [c for c in done if c["day"] == day]
            st, py = sum(c["stake"] for c in b), sum(c["payout"] for c in b)
            lines.append(f"| {day} | {len(b)} | {st:,.0f} TL | {py:,.2f} TL | {py - st:+,.2f} TL | {sum(c['status'] == 'TUTTU' for c in b)} |")
        lines += ["", "### Toplam orana göre", "", "| Oran | Kupon | Tutan | Yatırılan | Net |", "|---|---|---|---|---|"]
        for lo, hi, lab in ((0, 7, "≤ 7"), (7, 15, "7–15"), (15, 50, "15–50"), (50, 1e12, "> 50")):
            b = [c for c in done if c["odds"] and lo < c["odds"] <= hi]
            if b:
                st, py = sum(c["stake"] for c in b), sum(c["payout"] for c in b)
                lines.append(f"| {lab} | {len(b)} | {sum(c['status'] == 'TUTTU' for c in b)} | {st:,.0f} TL | {py - st:+,.2f} TL |")
    lines += ["", "### Kupon kupon", "",
              "| Gün | Kupon | Saat | Oran | Tutar | Sistemin ihtimali | Sonuç | Kayıtlı ödeme | Hesaplanan* | İade/yarım/kayıp bacaklar |",
              "|---|---|---|---|---|---|---|---|---|---|"]
    for c in sorted(coupons, key=lambda c: (c["day"], c["placed"])):
        labels = {"loss": "kayıp", "push": "iade", "half_win": "yarım kazanç", "half_loss": "yarım kayıp"}
        bad = "; ".join(f"{leg['match']} {leg['sel']} ({labels[leg['settlement']]})"
                        for leg in c["legs"] if leg["settlement"] in labels)
        actual = "-" if c["payout"] is None else f"{c['payout']:,.2f}"
        projected = ("Çelişki: gösterilmedi" if c.get("result_conflict")
                     else "-" if c["projected_payout"] is None else f"{c['projected_payout']:,.2f}")
        prob = f"%{c['p'] * 100:.2f}" if c["p"] is not None else "-"
        lines.append(f"| {c['day']} | {c['id']} | {c['placed'][11:]} | {c['odds'] or '?'} | {c['stake'] or '?'} | {prob} | "
                     f"{c['status']} | {actual} | {projected} | {bad or '-'} |")
    lines.append("* Hesaplanan tutar yalnız standart kombine varsayımıdır; gerçek ödemenin yerini tutmaz.")
    legs = [(leg["p"], leg["won"]) for c in coupons if not c.get("result_conflict")
            for leg in c["legs"] if leg["p"] is not None and leg["won"] is not None]
    if legs:
        lines += ["", f"Sistemin olasılığı bilinen {len(legs)} oynanan bacak: ortalama tahmin "
                      f"%{np.mean([p for p, _ in legs]) * 100:.1f}, tutan %{np.mean([w for _, w in legs]) * 100:.1f}."]
    return lines


BASELINE_FILE = ROOT / "reports" / "research" / "score_baseline.json"


def score_baseline() -> dict:
    """Naive benchmark: historical frequency of every FT score, HT score and HT/FT result (data/matches.csv,
    2015 onwards). A prediction is only good if it beats this."""
    if BASELINE_FILE.exists():
        return json.loads(BASELINE_FILE.read_text(encoding="utf-8"))
    import pandas as pd
    df = pd.read_csv(ROOT / "data" / "matches.csv", usecols=["MatchDate", "FTHome", "FTAway", "HTHome", "HTAway"]).dropna()
    df = df[df.MatchDate >= "2015-01-01"].astype({"FTHome": int, "FTAway": int, "HTHome": int, "HTAway": int})
    sign = lambda h, a: "1" if h > a else ("0" if h == a else "2")  # noqa: E731
    out = {"n": int(len(df)),
           "ft": (df.FTHome.astype(str) + "-" + df.FTAway.astype(str)).value_counts(normalize=True).round(5).to_dict(),
           "ht": (df.HTHome.astype(str) + "-" + df.HTAway.astype(str)).value_counts(normalize=True).round(5).to_dict(),
           "htft": pd.Series([f"{sign(a, b)}/{sign(c, d)}" for a, b, c, d in zip(df.HTHome, df.HTAway, df.FTHome, df.FTAway)])
           .value_counts(normalize=True).round(5).to_dict()}
    BASELINE_FILE.parent.mkdir(parents=True, exist_ok=True)
    BASELINE_FILE.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    return out


def _score_section(days: list[str]) -> list[str]:
    """Correct-score, HT-score and HT/FT quality against the naive benchmark (log score, top-1 / top-3 hits)."""
    base = score_baseline()
    sign = lambda h, a: "1" if h > a else ("0" if h == a else "2")  # noqa: E731
    rows = {"ft": [], "ht": [], "htft": []}
    for day in days:
        d = day_dir(day)
        store = json.loads((d / PREDICTIONS_FILE).read_text(encoding="utf-8"))
        results = json.loads((d / RESULTS_FILE).read_text(encoding="utf-8"))
        for code, res in results.items():
            dist = (store.get(code) or {}).get("dist")
            if not res.get("completed") or not dist:
                continue
            (h1, a1), (h, a) = res["ht"], res["ft90"]
            actual = {"ft": f"{h}-{a}", "ht": f"{h1}-{a1}", "htft": f"{sign(h1, a1)}/{sign(h, a)}"}
            for k in rows:
                pred = dist[k]
                ranked = list(pred)
                p = pred.get(actual[k], 0.002)
                b = base[k].get(actual[k], 0.002)
                rows[k].append((np.log(p), np.log(b), actual[k] == ranked[0], actual[k] in ranked[:3],
                                pred[ranked[0]], sum(pred[x] for x in ranked[:3])))
    if not rows["ft"]:
        return []
    lines = ["", "## Skor ve İY/MS tahmin kalitesi (temel çizgiye karşı)", "",
             f"Temel çizgi: {base['n']:,} geçmiş maçta her sonucun sıklığı. Log skor farkı > 0 ise model temel çizgiden iyidir.", "",
             "| Tahmin | Maç | Model log skoru | Temel çizgi | Fark | En olası tuttu (beklenen) | İlk 3 tuttu (beklenen) |",
             "|---|---|---|---|---|---|---|"]
    for k, lab in (("ft", "Maç sonu skoru"), ("ht", "İlk yarı skoru"), ("htft", "İY/MS")):
        r = rows[k]
        n = len(r)
        lm, lb = np.mean([x[0] for x in r]), np.mean([x[1] for x in r])
        lines.append(f"| {lab} | {n} | {lm:.3f} | {lb:.3f} | {lm - lb:+.3f} | {sum(x[2] for x in r)}/{n} "
                     f"(%{np.mean([x[4] for x in r]) * 100:.0f}) | {sum(x[3] for x in r)}/{n} (%{np.mean([x[5] for x in r]) * 100:.0f}) |")
    return lines


def _surprises(day: str, top: int = 12) -> list[str]:
    """The day's biggest misses: confident predictions that failed and unlikely ones that happened."""
    d = day_dir(day)
    store = json.loads((d / PREDICTIONS_FILE).read_text(encoding="utf-8"))
    results = json.loads((d / RESULTS_FILE).read_text(encoding="utf-8"))
    rows = []
    for code, res in results.items():
        if not res.get("completed") or code not in store:
            continue
        rec = store[code]
        for name, won in res["won"].items():
            p = rec["s"][name][0]
            if 0.55 <= p and not won:
                src = "düşük güven (Nesine)" if str(rec.get("reference", "")).startswith("Nesine") else str(rec.get("reference", "")).split(" (")[0]
                rows.append((-np.log(1 - p), f"{rec['home']} - {rec['away']}", name, p, src, res))
    rows.sort(key=lambda x: -x[0])
    if not rows:
        return []
    lines = ["", f"## {day}: en büyük hatalar (%55+ verilip tutmayan, en emin olunandan başlayarak)", "",
             "| Maç | Tahmin | Olasılık | Fiyat kaynağı | Skor (İY / MS) |", "|---|---|---|---|---|"]
    seen = set()
    for _, match, name, p, src, res in rows:
        if (match, name) in seen or len(seen) >= top:
            continue
        seen.add((match, name))
        lines.append(f"| {match} | {name} | %{p * 100:.0f} | {src} | {res['ht'][0]}-{res['ht'][1]} / {res['ft90'][0]}-{res['ft90'][1]} |")
    return lines


def _calib_table(rows: list[tuple]) -> list[str]:
    bands = [(0, .2), (.2, .4), (.4, .5), (.5, .6), (.6, .7), (.7, .8), (.8, .9), (.9, 1.01)]
    out = ["| Tahmin edilen olasılık | Seçim | Ortalama tahmin | Gerçekleşen | Fark |", "|---|---|---|---|---|"]
    for lo, hi in bands:
        b = [r for r in rows if lo <= r[0] < hi]
        if b:
            mp, hit = np.mean([r[0] for r in b]), np.mean([r[1] for r in b])
            out.append(f"| %{lo * 100:.0f}–{min(hi, 1) * 100:.0f} | {len(b)} | %{mp * 100:.1f} | %{hit * 100:.1f} | {(hit - mp) * 100:+.1f} puan |")
    return out


def report() -> None:
    days = sorted({p.name for base in (DAILY, LEGACY_DAILY) if base.exists() for p in base.iterdir() if (p / RESULTS_FILE).exists()})
    rows, coupons = _rows(days)
    lines = ["# Nesine tahminleri — sonuç takibi", "",
             f"Günler: {', '.join(days) or '-'} · sonuçlanan seçim: {len(rows)}", "",
             "Doğru kalibre bir sistemde 'gerçekleşen' sütunu 'ortalama tahmin'e yakın olmalıdır.", ""]
    if not rows:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text("\n".join(lines + ["_Henüz sonuçlanan maç yok._"]) + "\n", encoding="utf-8")
        print("Henüz sonuçlanan maç yok.")
        return
    brier = np.mean([(r[0] - r[1]) ** 2 for r in rows])
    lines += [f"Brier skoru (tüm seçimler): {brier:.4f}", "", "## Olasılık bandına göre", ""] + _calib_table(rows)
    lines += ["", "## Fiyat kaynağına göre", "", "| Kaynak | Seçim | Ortalama tahmin | Gerçekleşen |", "|---|---|---|---|"]
    for label, flag in (("Doğrudan borsa fiyatı", True), ("Gol modeli", False)):
        b = [r for r in rows if r[3] == flag]
        if b:
            lines.append(f"| {label} | {len(b)} | %{np.mean([r[0] for r in b]) * 100:.1f} | %{np.mean([r[1] for r in b]) * 100:.1f} |")
    lines += ["", "## Bahis ailesine göre", "", "| Aile | Seçim | Ortalama tahmin | Gerçekleşen | Brier |", "|---|---|---|---|---|"]
    for fam in sorted({r[2] for r in rows}):
        b = [r for r in rows if r[2] == fam]
        lines.append(f"| {fam} | {len(b)} | %{np.mean([r[0] for r in b]) * 100:.1f} | %{np.mean([r[1] for r in b]) * 100:.1f} | "
                     f"{np.mean([(r[0] - r[1]) ** 2 for r in b]):.4f} |")
    safest = [r for r in rows if r[4]]
    if safest:
        lines += ["", "## Maç başına en güvenilir tercih (oran ≥ 1,20)", "",
                  f"{len(safest)} maç: ortalama tahmin %{np.mean([r[0] for r in safest]) * 100:.1f}, "
                  f"tutan %{np.mean([r[1] for r in safest]) * 100:.1f}"]
    lines += ["", "## Kuponlar", ""]
    if coupons:
        lines += ["| Kupon | Oran | Tahmini tutma | Sonuç | Tutan bacak |", "|---|---|---|---|---|"]
        lines += [f"| {c['file']} | {c['odds']:.2f} | %{c['p'] * 100:.1f} | {'TUTTU' if c['won'] else 'yattı'} | {c['legs_won']}/{c['legs']} |"
                  for c in coupons]
    else:
        lines.append("_Sonuçlanmış kupon yok._")
    lines += _score_section(days)
    lines += _surprises(days[-1])
    lines += _played_section()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines[:40]))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("sonuc")
    p.add_argument("--date", default=(dt.datetime.now(TSI).date() - dt.timedelta(days=1)).isoformat())
    sub.add_parser("rapor")
    args = ap.parse_args()
    if args.cmd == "sonuc":
        settle_day(args.date)
    else:
        report()


if __name__ == "__main__":
    main()
