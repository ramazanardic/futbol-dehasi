"""Collect optional lineup pairs from a frozen analysis or score them offline."""
import argparse
from collections import Counter
from contextlib import redirect_stdout
from datetime import date, datetime, timedelta, timezone
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from quantfoot.evaluation.lineup_shadow import METHOD, attach_post_lineup_market, freeze, score
from quantfoot.evaluation.forecast_timing import aware_timestamp


def collect(payload, state, *, fetch, starters, research, clock, limit=12):
    """Another entry point for neutral cohort collection; no coupon required."""
    from post_lineup_recheck import confirmed_xi, first_seen

    if not isinstance(payload, dict) or not isinstance(payload.get("matches"), list):
        raise ValueError("Geçersiz analiz paketi")
    built = aware_timestamp(payload.get("generated_at"))
    early = clock()
    if built is None or not timedelta() < early - built <= timedelta(hours=3):
        return {"method": METHOD, "counts": {"unusable_analysis_clock": 1}, "pairs": []}
    counts = Counter()
    candidates = []
    rows = payload["matches"]
    codes = Counter(str(m.get("code")) for m in rows if isinstance(m, dict))
    for m in rows:
        if not isinstance(m, dict):
            continue
        code, kickoff = str(m.get("code", "")), aware_timestamp(m.get("kickoff_iso"))
        if not kickoff or not timedelta() < kickoff - early <= timedelta(minutes=75):
            continue
        counts["within_window"] += 1
        if not code.isascii() or not code.isdecimal() or codes[code] != 1 or not m.get("home") or not m.get("away"):
            counts["fixture_unverified"] += 1
            continue
        r = m.get("research") or {}
        event = str(r.get("espn_event") or "")
        capture = aware_timestamp(m.get("nesine_captured_utc"))
        if (m.get("status") != "fiyatlandı" or not capture or capture > built
                or not m.get("reference_members") or not m.get("mu_home") or not m.get("mu_away")):
            counts["baseline_unverified"] += 1
            continue
        if not event:
            counts["espn_missing"] += 1
            continue
        if any((v or {}).get("lineup_announced") for v in (r.get("teams") or {}).values()):
            counts["lineup_already_in_baseline"] += 1
            continue
        candidates.append((kickoff, code, event, m))
    pairs = []
    counts["candidates"] = len(candidates)
    counts["deferred_due_to_limit"] = max(0, len(candidates) - limit)
    for kickoff, _, event, m in sorted(candidates)[:limit]:
        if clock() >= kickoff:
            counts["late"] += 1
            continue
        try:
            summary = fetch(event)
            observed = clock()
            xi = confirmed_xi(summary, event, kickoff, starters)
            if xi is None or observed >= kickoff:
                counts["lineup_unverified"] += 1
                continue
            first = first_seen(state, m, kickoff, xi, observed)
            res = research(event, summary=summary)
            pair = freeze({**m, "analysis_generated_at": built.isoformat()}, xi, res, first, observed, clock())
        except (KeyError, TypeError, AttributeError, ValueError, OSError):
            counts["source_unusable"] += 1
            continue
        if pair is None:
            counts["pair_unverified"] += 1
        else:
            pairs.append(pair)
    counts["recorded"] = len(pairs)
    return {"method": METHOD, "counts": dict(counts), "pairs": pairs}


def enrich_market(report, matches, now):
    """Append one fresh, unambiguous third arm; retain all original pairs."""
    matches = [m for m in matches if isinstance(m, dict)]
    counts = Counter(str(m.get("code")) for m in matches)
    index = {str(m.get("code")): m for m in matches if counts[str(m.get("code"))] == 1}
    out = [attach_post_lineup_market(row, index.get(row["code"]), now) or row for row in report["pairs"]]
    return {**report, "pairs": out, "counts": {**report["counts"],
            "market_recorded": sum("post_market" in row for row in out),
            "market_unverified": sum("post_market" not in row for row in out)}}


def collect_file(input_path, state_path, output_path, limit, market_date=None):
    from filelock import FileLock
    from kupon_kontrol import _save_alert_state
    from quantfoot.data import match_research as mr

    if len({input_path.resolve(), state_path.resolve(), output_path.resolve()}) != 3:
        raise ValueError("Analiz, durum ve çıktı ayrı dosyalarda olmalıdır")
    payload = json.loads(input_path.read_text(encoding="utf-8"))
    with FileLock(str(state_path) + ".lock", timeout=15):
        with output_path.open("x", encoding="utf-8") as handle:
            try:
                state = json.loads(state_path.read_text(encoding="utf-8")) if state_path.exists() else {}
                if not isinstance(state, dict):
                    raise ValueError("Geçersiz kadro gözlem durumu")
                report = collect(payload, state, fetch=mr._summary, starters=mr._starters,
                                 research=mr.research, clock=lambda: datetime.now(timezone.utc), limit=limit)
                if market_date is not None:
                    fresh = []
                    if report["pairs"]:
                        from nesine_global import analyze_day

                        try:
                            with redirect_stdout(sys.stderr):
                                fresh, _, _ = analyze_day(
                                    market_date, verbose=False, with_research=False,
                                    match_codes={int(row["code"]) for row in report["pairs"]},
                                    use_weather=False, with_web_research=False)
                        except (OSError, RuntimeError, ValueError):
                            report["counts"]["market_source_unavailable"] = 1
                    report = enrich_market(report, fresh, datetime.now(timezone.utc))
                _save_alert_state(state_path, state)
                json.dump(report, handle, ensure_ascii=True, allow_nan=False)
            except Exception:
                output_path.unlink(missing_ok=True)
                raise
    return {"method": METHOD, "counts": report["counts"]}



def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tahmin", type=Path, nargs="+")
    parser.add_argument("--sonuc", type=Path)
    parser.add_argument("--analiz", type=Path, help="Kaydedilmiş maç önü nesine_global.json; kupon gerekmez")
    parser.add_argument("--durum", type=Path, help="Aynı pilotta yeniden kullanılacak ilk kadro gözlem kaydı")
    parser.add_argument("--golge-dosya", type=Path, help="Yeni yerel tahmin paketi")
    parser.add_argument("--piyasa-tarihi", type=date.fromisoformat, help="Üçüncü kol için taze 1X2 fiyatı alınacak bahis günü")
    parser.add_argument("--sinir", type=int, default=12, help="Bir turda en çok 20 aday")
    args = parser.parse_args()
    try:
        if args.analiz is not None:
            if args.tahmin or args.sonuc or not args.durum or not args.golge_dosya or not 1 <= args.sinir <= 20:
                raise ValueError("Toplama için --analiz, --durum, --golge-dosya ve 1–20 aday gerekir")
            data = collect_file(args.analiz, args.durum, args.golge_dosya, args.sinir, args.piyasa_tarihi)
            print(json.dumps(data, ensure_ascii=False, allow_nan=False))
            return
        if not args.tahmin or not args.sonuc or args.durum or args.golge_dosya or args.piyasa_tarihi:
            raise ValueError("Ölçüm için yalnız --tahmin ve --sonuc gerekir")
        pairs = []
        for path in args.tahmin:
            obj = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(obj, dict) or not isinstance(obj.get("pairs"), list):
                raise ValueError("Geçersiz tahmin paketi")
            pairs.extend(obj["pairs"])
        results = json.loads(args.sonuc.read_text(encoding="utf-8"))
        if not isinstance(results, list):
            raise ValueError("Sonuç dosyası bir liste olmalıdır")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(score(pairs, results), ensure_ascii=False, allow_nan=False))


if __name__ == "__main__":
    main()
