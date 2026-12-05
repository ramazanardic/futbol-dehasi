"""Write this AI's OWN predictions of a betting day into tahminler/<QUANTFOOT_AI>/.

    python scripts/ai_tahmin.py --tarih 2026-11-20

The user compares AIs (claudetahmin, geminitahmin, antigravitytahmin, chatgbttahmin, grokbottahmin). Code, algorithms and
data sources are shared, but every AI produces its own predictions (user rule, 20 Nov): this area is never copied
from the shared reports (reports/daily, which other AIs' runs also write). Instead:

  * the match predictions come from a fresh analysis run made here (nesine_global.analyze_day: live Nesine bulletin,
    sharp global prices, research), and
  * the coupons are the ones this AI (`QUANTFOOT_AI`) builds with scripts/nesine_kupon.py, which writes them ONLY into
    this area (one JSON/Markdown pair per build), never into the shared reports.

Output per day, in the common format of tahminler/README.md:
  mac_tahminleri.csv  one row per Nesine match: 1X2 probabilities, expected goals, most likely score and the main
                      pick (the most probable bettable selection under the coupon rules, gunluk_analiz.best_pick)
  kuponlar.csv        one row per coupon leg of this AI's latest coupon file for each target, family and mode
Rows of matches that have kicked off are frozen, so later runs never change a prediction after the fact.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import io
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from filelock import FileLock
from quantfoot.paths import atomic_write_text, atomic_write_json
from quantfoot.evaluation.research_binding import match_basis
from quantfoot.data.nesine import BETTING_DAY_START, betting_day
from quantfoot.data.fixture_time import recorded_kickoff, fixture_time
from quantfoot.evaluation.forecast_evidence import capture_match_forecasts
from kupon_dosyalari import coupon_group, latest_coupons
from gunluk_analiz import best_pick, fresh_price_export, report_decision, valid_probability, valid_score_dist  # noqa: E402
import nesine_global as ng  # noqa: E402

TSI = ng.TSI
ROOT = Path(__file__).resolve().parents[1]
AREA = ng.DAILY  # tahminler/<QUANTFOOT_AI>/ (required)

MATCH_COLS = ["tarih", "saat", "lig", "mac", "nesine_kodu", "olasilik_1", "olasilik_X", "olasilik_2",
              "beklenen_gol_ev", "beklenen_gol_dep", "en_olasi_skor", "ana_secim_pazar", "ana_secim",
              "nesine_oran", "olasilik", "fiyat_kaynagi", "guven", "not", "secim_adi", "en_yuksek_5_olasilik", "kickoff_iso", "analiz_parmak_izi",
              "model_ms_en_olasi", "model_ms_olasilik", "tekli_aday_etiket", "tekli_aday_adi",
              "tekli_aday_olasilik", "tekli_aday_oran", "tekli_aday_basa_bas", "tekli_aday_gerekce"]
COUPON_COLS = ["tarih", "kupon_turu", "kupon", "kupon_no", "kupon_toplam_oran", "kupon_tutma_olasiligi", "saat", "mac",
               "nesine_kodu", "pazar", "secim", "nesine_oran", "olasilik", "secim_adi", "kural_oncesi_olasilik",
               "kickoff_iso", "decision_utc", "odds_observed_at", "odds_source"]


def _pct(x) -> str:
    return "" if x is None else f"{float(x):.4f}"


def _read(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open(encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def own_analysis(date: str) -> list[dict]:
    """Claude's own run of the shared pipeline (no files of the shared reports are read or written)."""
    matches, _, _ = ng.analyze_day(dt.date.fromisoformat(date), verbose=False)
    return matches


def _top_score(code, m: dict | None = None) -> str:
    if m is not None and m.get("derivatives_priced") is False:
        return ""
    ft = ((m or {}).get("score_dist") or {}).get("ft")
    if ft is None and (priced := ng.PRICED.get(int(code))):
        ft = ng.score_distributions(priced["joint"])["ft"]
    dist = valid_score_dist(ft)
    if not dist:
        return ""
    key, probability = max(dist.items(), key=lambda item: item[1])
    return f"{key} ({probability:.3f})"


def kickoff_date(kickoff: str | None, fallback: str) -> str:
    """Takvim günü = Nesine'nin başlama zamanı (ESD/MD) — bahis günü değil.

    Nesine bülteni bir "bahis günü"nü 07:00'den ertesi sabah 06:59'a kadar verir; 00:00 sonrası maçlar ertesi
    takvim gününe aittir (22 Kas denetimi: 23 Kas 00:00–04:10 maçları 22 Kas diye yazılmıştı).
    """
    ko = (kickoff or "").strip()
    try:
        return dt.date.fromisoformat(ko[:10]).isoformat()
    except ValueError:
        return fallback


def _forecast_kickoff(row: dict, date: str) -> dt.datetime | None:
    if any(row.get(key) for key in ("kickoff_iso", "kickoff_utc", "ko", "kickoff")):
        return recorded_kickoff(row)
    try:
        clock = dt.time.fromisoformat(row.get("saat") or "")
        if clock.tzinfo is not None:
            return None
        betting_date = dt.date.fromisoformat(date)
        local_date = betting_date + dt.timedelta(days=clock < BETTING_DAY_START)
        return fixture_time(dt.datetime.combine(local_date, clock, tzinfo=TSI))
    except (TypeError, ValueError):
        return None


def _same_forecast_match(old: dict, m: dict, date: str) -> bool:
    return (_forecast_kickoff(old, date) == recorded_kickoff(m)
            and (not old.get("mac") or old.get("mac") == f"{m['home']} - {m['away']}"))


def match_rows(date: str, matches: list[dict], frozen: dict[str, dict] | None = None,
               now: dt.datetime | None = None, area: Path = AREA) -> list[dict]:
    from bahis_aileleri import format_top_five, top_five
    from quantfoot.data import arastirma_notu as AN
    from quantfoot.evaluation.auto_learn import load_live_calibration

    calibration = load_live_calibration() or {}
    frozen = frozen or {}
    now = now or dt.datetime.now(TSI)
    notes = AN.load_day(date, root=area / "arastirma", matches=matches)
    rows = []
    in_bulletin = {str(m["code"]) for m in matches}
    for m in sorted(matches, key=lambda x: x["kickoff"]):
        tier = m.get("price_tier") or ng.classify_price_tier(m["status"], m.get("reference"))
        if tier == "ozel_bahis":
            continue
        kickoff = recorded_kickoff(m)
        if kickoff is None:
            continue
        if kickoff <= now:
            previous = frozen.get(str(m["code"]))
            if previous and _same_forecast_match(previous, m, date):
                rows.append({**previous, "tarih": kickoff_date(m["kickoff"], date)})
            continue
        has_price = m["status"] in ("fiyatlandı", ng.NESINE_ONLY_STATUS)
        priced = has_price and fresh_price_export(m, now)
        f = m.get("fair_1x2") if priced else None
        if not isinstance(f, (tuple, list)) or len(f) != 3 or not all(valid_probability(p) for p in f):
            f = [None] * 3
        current = ({**m, "selections": [
            s for s in m.get("selections") or [] if isinstance(s, dict) and fresh_price_export(m, now, s)
        ]} if priced else None)
        note = notes.get(str(m["code"]))
        if not priced:
            pick, why = None, ("fiyat eski veya doğrulanamadı" if has_price else "global fiyat yok")
        elif note is not None:
            pick, why = best_pick(current, note=note, shadow=True)
        else:
            pick, why = best_pick(current, shadow=True)  # 5 Ara: değer yoksa etiketli gölge tercih (isabet takibi)
        if priced and pick is None:  # 5 Ara (Ramazan): fiyatı olan her maça en olası tercih, etiketli
            top = top_five(current, calibration)
            sel = next((s for s in current["selections"] if top and s.get("name") == top[0]["name"]), None)
            if sel is not None:
                pick = {**sel, "fair_prob": top[0]["p"]}
                why = f"en olası seçim — değer bahsi değil, kupona alınmaz ({why})"
        decision = report_decision(current, now, note=note)
        rows.append({
            "tarih": kickoff_date(m["kickoff"], date), "saat": m["kickoff"][11:16], "lig": m["league"], "mac": f"{m['home']} - {m['away']}",
            "nesine_kodu": m["code"], "kickoff_iso": m["kickoff_iso"], "analiz_parmak_izi": match_basis(m) if priced and current["selections"] == (m.get("selections") or []) else None, "olasilik_1": _pct(f[0]), "olasilik_X": _pct(f[1]), "olasilik_2": _pct(f[2]),
            "beklenen_gol_ev": m.get("mu_home") if priced else "", "beklenen_gol_dep": m.get("mu_away") if priced else "",
            "en_olasi_skor": _top_score(m["code"], m) if priced else "",
            "ana_secim_pazar": pick["market"] if pick else "", "ana_secim": pick["selection"] if pick else "",
            "nesine_oran": pick["odds"] if pick else "", "olasilik": _pct(pick["fair_prob"]) if pick else "",
            "fiyat_kaynagi": (m.get("reference") or "") if priced else "",
            "guven": {"keskin": "yüksek", "global_buro": "orta", "dusuk_guven": "düşük"}.get(tier, "") if priced else "",
            "not": "" if pick and not why else (why or ""),
            "en_yuksek_5_olasilik": format_top_five(top_five(current, calibration) if priced else []),
            "secim_adi": pick.get("name", "") if pick else "",  # legacy settlement field
            "model_ms_en_olasi": decision["model_ms"], "model_ms_olasilik": _pct(decision["model_ms_p"]),
            "tekli_aday_etiket": decision["tekli_durum"], "tekli_aday_adi": decision["tekli_adi"],
            "tekli_aday_olasilik": _pct(decision["tekli_p"]), "tekli_aday_oran": decision["tekli_oran"],
            "tekli_aday_basa_bas": _pct(decision["tekli_basa_bas"]), "tekli_aday_gerekce": decision["tekli_gerekce"],
        })
    # Preserve only genuinely started, missing fixtures; a changed identity isn't "missing".
    rows += [r for code, r in frozen.items() if code not in in_bulletin
             and (kickoff := _forecast_kickoff(r, date)) is not None and kickoff <= now]
    return sorted(rows, key=lambda r: (r.get("tarih") or "", r.get("saat") or ""))


def coupon_files(date: str, area: Path = AREA) -> list[Path]:
    """This AI's coupon files of the day (written by nesine_kupon.py into this area), latest per target, family and mode."""
    latest = latest_coupons(area / date)
    return [latest[k] for k in sorted(latest, key=lambda g: (g[1] != "karma", g[1], float(g[0].rstrip("x")), g[2]))]


def coupon_rows(date: str, area: Path = AREA, *, packets: dict[Path, dict] | None = None) -> list[dict]:
    if packets is None:
        packets = {f: json.loads(f.read_text(encoding="utf-8")) for f in coupon_files(date, area)}
    rows = []
    for f, data in packets.items():
        for i, c in enumerate(data.get("coupons", []), 1):
            for leg in c["legs"]:
                rows.append({"tarih": kickoff_date(leg.get("kickoff"), date), "kupon_turu": coupon_group(f)[1], "kupon": f.stem, "kupon_no": i, "kupon_toplam_oran": c["nesine_odds"],
                             "kupon_tutma_olasiligi": _pct(c["probability"]), "saat": leg["kickoff"][11:16],
                             "mac": leg["match"], "nesine_kodu": leg["code"], "pazar": leg["market"],
                             "secim": leg["selection"], "nesine_oran": leg["odds"], "olasilik": _pct(leg["p"]),
                             "kural_oncesi_olasilik": leg.get("p_before_rules", ""), "secim_adi": leg.get("name", ""),
                             "kickoff_iso": leg.get("kickoff_iso", ""), "decision_utc": data.get("decision_utc", ""),
                             "odds_observed_at": leg.get("odds_observed_at", ""), "odds_source": leg.get("odds_source", "")})
    return rows


def _write(path: Path, cols: list[str], rows: list[dict]) -> None:
    fh = io.StringIO(newline="")
    w = csv.DictWriter(fh, fieldnames=cols)
    w.writeheader()
    w.writerows(rows)
    atomic_write_text(path, fh.getvalue(), encoding="utf-8-sig")  # BOM: Excel


def record_clv(out: Path, picks: list[dict], matches: list[dict], now: dt.datetime) -> dict:
    """Record verified market probability movement (not monetary CLV)."""
    from quantfoot.evaluation.clv_ledger import CLOSING_WINDOW, MAX_REF_AGE, _utc, direct_quote_identity

    path = out / "tahmin_clv.json"
    clv = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    by = {str(m["code"]): m for m in matches}
    now = _utc(now)
    if now is None:
        return clv
    for r in picks:
        name, code = (r.get("secim_adi") or "").strip(), str(r.get("nesine_kodu") or "")
        m = by.get(code)
        kickoff = _utc(m.get("kickoff_iso")) if m else None
        if not (name and kickoff and now < kickoff and r.get("olasilik") and r.get("mac") == f"{m.get('home')} - {m.get('away')}"):
            continue
        picks_for_market = [s for s in (m.get("selections") or []) if s.get("name") == name]
        if len(picks_for_market) != 1:
            continue
        s = picks_for_market[0]
        source, quote_time = direct_quote_identity(m, s)
        stamp = quote_time.isoformat() if quote_time else None
        p = s.get("fair_prob")
        if not (m.get("status") == "fiyatlandı" and s.get("direct") is True and s.get("key")
                and ng.is_sharp_source(source) and quote_time
                and dt.timedelta(0) <= now - quote_time <= MAX_REF_AGE
                and isinstance(p, (float, int)) and 0 < p < 1):
            continue
        key = f"{code}|{name}"
        rec = clv.get(key, {})
        if rec.get("provenance_v") != 2:
            clv[key] = dict(provenance_v=2, match=r["mac"], pick=name, p_pick=float(r["olasilik"]),
                            first_seen=now.astimezone(TSI).isoformat(timespec="seconds"), kickoff_utc=kickoff.isoformat(),
                            p_market_open=p, market_open_at=stamp, market_source=source, market_key=s["key"])
        elif (rec["market_source"] == source and rec["market_key"] == s["key"] and rec["match"] == r["mac"]
              and _utc(rec["kickoff_utc"]) == kickoff and kickoff - CLOSING_WINDOW <= quote_time
              and quote_time > max(_utc(rec["first_seen"]), _utc(rec.get("close_seen") or rec["market_open_at"]))):
            rec.update(p_close=p, close_seen=stamp)
    out.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(clv, ensure_ascii=False, indent=1), encoding="utf-8")
    return clv


def clv_summary(clv: dict) -> dict:
    d = [v["p_close"] - v["p_market_open"] for v in clv.values()
         if v.get("provenance_v") == 2 and v.get("p_close") is not None and v.get("p_market_open") is not None]
    return {"n": len(d), "mean": sum(d) / len(d) if d else None, "positive": sum(1 for x in d if x > 0)}


def refresh_coupon_csv(date: str, area: Path = AREA) -> None:
    out = area / date
    out.mkdir(parents=True, exist_ok=True)
    with FileLock(str(out / ".kupon_csv.lock"), timeout=30):
        _write(out / "kuponlar.csv", COUPON_COLS, coupon_rows(date, area))


def _archive_withdrawn(out: Path, old: list[dict], new: list[dict], date: str) -> None:
    """Keep the original row outside all current recommendation and grading tables."""
    live = {(str(r["nesine_kodu"]), _forecast_kickoff(r, date), r.get("mac")) for r in new}
    withdrawn = [r for r in old if (str(r["nesine_kodu"]), _forecast_kickoff(r, date), r.get("mac")) not in live]
    if not withdrawn:
        return
    path = out / "mac_tahminleri_arsiv.json"
    archive = json.loads(path.read_text(encoding="utf-8")) if path.exists() else []
    seen = {json.dumps(r, sort_keys=True) for r in archive}
    for r in withdrawn:
        key = json.dumps(r, sort_keys=True)
        if key not in seen:
            archive.append(r)
            seen.add(key)
    atomic_write_json(path, archive, indent=1)


def export(date: str, matches: list[dict] | None = None, area: Path = AREA,
           now: dt.datetime | None = None) -> tuple[int, int]:
    """``matches``: an analysis this AI just ran (e.g. inside nesine_kupon.py); None = run one now."""
    out = area / date
    matches = own_analysis(date) if matches is None else matches
    out.mkdir(parents=True, exist_ok=True)
    with FileLock(str(out / ".kupon_csv.lock"), timeout=30):
        before = _read(out / "mac_tahminleri.csv")
        frozen = {r["nesine_kodu"]: r for r in before}
        m = match_rows(date, matches, frozen, now, area=area)
        c = coupon_rows(date, area)
        _archive_withdrawn(out, before, m, date)
        _write(out / "mac_tahminleri.csv", MATCH_COLS, m)
        _write(out / "kuponlar.csv", COUPON_COLS, c)
        if area == AREA:
            apply_research_picks(date, lock_held=True)
            m = _read(out / "mac_tahminleri.csv")
        capture_match_forecasts(out, m, now=now)
        record_clv(out, m, matches, now or dt.datetime.now(TSI))
    return len(m), len(c)

def apply_research_picks(date: str, *, lock_held: bool = False) -> None:
    """Replay the last researched choice only on matching inputs; never rewrite research artifacts."""
    try:
        rows = json.loads((AREA / date / "derin_tahminler.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return
    if isinstance(rows, list):
        import derin_tahmin as dtah
        dtah.update_table(date, rows, lock_held=lock_held)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--tarih", default=betting_day())
    ap.add_argument("--hazir-bulten", action="store_true", help="Kendi klasöründeki kaydedilmiş bülteni kullan")
    args = ap.parse_args()
    matches = None
    if args.hazir_bulten:
        path = AREA / args.tarih / "nesine_global.json"
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if data["date"] != args.tarih or not isinstance(data["matches"], list):
                raise ValueError("bülten tarihi veya maç listesi geçersiz")
            matches = data["matches"]
        except (OSError, ValueError, KeyError, TypeError) as exc:
            ap.error(f"Bülten okunamadı ({path}): {exc}")
    n_m, n_c = export(args.tarih, matches)
    print(f"{ng.AI_NAME} {args.tarih}: {n_m} maç tahmini, {n_c} kupon bacağı -> {AREA / args.tarih}")


if __name__ == "__main__":
    main()
