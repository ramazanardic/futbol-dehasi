"""Deep-researched main pick for every not-started match of a day (user request, 20 Nov: "sıfırdan baştan araştır").

    python scripts/derin_tahmin.py --tarih 2026-11-20

Run after scripts/nesine_global.py (and scripts/ai_tahmin.py) for the same day, in the AI's own folder. Per match:

1. candidates: DIRECT-price selections at the leg floor (Nesine odds >= 1.20, calibrated global probability >= 55 %),
   ranked by calibrated EV = p × Nesine odds − 1, at most --aday of them — model-derived selections are not used
   (20 Nov: 51 % realised for 62 % predicted);
2. each candidate is settled on both teams' recent games with scripts/derin_arastirma.py (team half profiles, H2H,
   European fixture, absences, weather);
3. evidence is a FILTER: candidates the teams' history contradicts (verdict ⚠) are dropped; the main pick is the
   survivor with the highest calibrated EV, and only if EV >= settings.PICK_MIN_EV (22 Nov audit: picking the most
   probable selection ignores the price — Nesine's margin makes most of them negative-value). No value = no pick.

Output in tahminler/<ai>/<date>/: derin_tahminler.md / .json, and mac_tahminleri.csv's main-pick columns are
replaced by the researched pick (note column: verdict and team-history rate), so the next-day evaluation scores it.
"""

from __future__ import annotations

import argparse
import concurrent.futures as cf
import csv
import datetime as dt
import json
import io
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import derin_arastirma as dr  # noqa: E402

sys.path.insert(0, str(dr.ROOT / "src"))
from quantfoot.data.disabled_sources import discard_fotmob_snapshot
from quantfoot.data.fixture_time import fixture_time, recorded_kickoff  # noqa: E402
from filelock import FileLock  # noqa: E402
from quantfoot.evaluation.research_binding import match_basis  # noqa: E402
from quantfoot.paths import atomic_write_text, atomic_write_json  # noqa: E402

AREA = dr.AREA
TSI = dr.TSI
MIN_ODDS = 1.20
_WINDOW = re.compile(r"^([01]\d|2[0-3]):[0-5]\d-([01]\d|2[0-3]):[0-5]\d$")


def candidates(m: dict, n: int, calibration: dict | None = None) -> list[dict]:
    """Direct-price selections at the leg floor; probability = the global one corrected by the settled-history
    calibration, the same number the coupon builder and the family table use (21 Nov)."""
    from quantfoot.evaluation.auto_learn import calibrated_probability
    from quantfoot.markets.market_diagnosis import diagnose_selection
    from gunluk_analiz import main_pick_floor
    min_p, _ = main_pick_floor(m)
    if min_p is None:
        return []
    cal = calibration if calibration is not None else _calibration()
    res = m.get("research") or {}
    teams = res.get("teams") or {}
    tm = res.get("tm_absences") or {}
    ua = res.get("user_absences") or {}
    has_diag = (
        m.get("mu_home") is not None
        or m.get("mu_away") is not None
        or bool(teams)
        or bool(tm)
        or bool(ua)
        or bool(res.get("flags"))
    )
    p_over25 = next((float(x["fair_prob"]) for x in m.get("selections") or [] if x.get("name") == "2.5 Üst"), None)
    mot_reg = res.get("motivation_regime") or {}
    dead_rubber = bool(mot_reg.get("dead_rubber"))
    if not dead_rubber and isinstance(res.get("motivation"), dict):
        from quantfoot.markets.lineup_xg import assess_motivation_risk
        dead_rubber = assess_motivation_risk(res["motivation"].get("home"), res["motivation"].get("away")).dead_rubber
    ref_card_z = (res.get("referee_profile") or {}).get("card_zscore") if isinstance(res.get("referee_profile"), dict) else res.get("referee_card_zscore")
    cons_disp = m.get("consensus_dispersion") or {}
    consensus_kl = cons_disp.get("max_kl_divergence") if isinstance(cons_disp, dict) else None
    has_diag = has_diag or bool(m.get("steam_1x2")) or consensus_kl is not None or dead_rubber or ref_card_z is not None
    diag_ctx = {
        "mu_home": m.get("mu_home"),
        "mu_away": m.get("mu_away"),
        "fair_1x2": m.get("fair_1x2"),
        "p_over25": p_over25,
        "reference": m.get("reference"),
        "league": m.get("league"),
        "direct": True,
        "teams": teams,
        "flags": res.get("flags") or [],
        "steam_1x2": m.get("steam_1x2"),
        "consensus_gap": m.get("consensus_gap"),
        "consensus_kl": consensus_kl,
        "home_gk1_out": bool((tm.get("home") or {}).get("gk1_out") or (ua.get("home") or {}).get("gk_out") or (teams.get("home") or {}).get("gk1_out")),
        "away_gk1_out": bool((tm.get("away") or {}).get("gk1_out") or (ua.get("away") or {}).get("gk_out") or (teams.get("away") or {}).get("gk1_out")),
        "home_top_scorer_out": bool((tm.get("home") or {}).get("top_scorer_out") or (teams.get("home") or {}).get("top_scorer_out")),
        "away_top_scorer_out": bool((tm.get("away") or {}).get("top_scorer_out") or (teams.get("away") or {}).get("top_scorer_out")),
        "dead_rubber": dead_rubber,
        "referee_card_zscore": ref_card_z,
    }
    sels = []
    for s in m.get("selections") or []:
        if not s.get("direct"):
            continue  # Bu liste yalnız doğrudan doğrulanmış fiyatları karşılaştırır.
        p = calibrated_probability(s["fair_prob"], True, cal)
        if has_diag:
            diag = diagnose_selection(s.get("name"), p, diag_ctx, for_coupon=False)
            if not diag.ok:
                continue
            if diag.residual_adjustment < 0:
                p = min(1.0, max(0.0, p + float(diag.residual_adjustment)))
        if s["odds"] >= MIN_ODDS and p >= min_p:
            sels.append((s, p))
    sels.sort(key=lambda x: -(x[1] * x[0]["odds"]))
    return [{"name": s["name"], "label": f"{s['market']}: {s['selection']}", "market": s["market"], "selection": s["selection"],
             "p": p, "odds": s["odds"], "key": s.get("key"), "ev": round(p * s["odds"] - 1.0, 4), "coupons": []} for s, p in sels[:n]]


def _calibration() -> dict:
    from quantfoot.evaluation.auto_learn import load_live_calibration
    return load_live_calibration() or {}


def leg_ev(x: dict) -> float:
    """Calibrated EV of a leg (p already carries the settled-history correction)."""
    return float(x["p"]) * float(x["odds"]) - 1.0


def choose(legs: list[dict], min_ev: float | None = None) -> dict | None:
    """Main pick = highest calibrated EV among candidates the teams' history does not contradict, EV >= min_ev.

    Evidence only filters (⚠ out); among equal EV the better-evidenced one wins (✓ before ~ before untested).
    Picking by probability alone ignored the odds (audit 21 Nov), so a match without value gets no pick."""
    from quantfoot.markets.families import leg_min_ev
    from quantfoot.settings import PICK_MIN_EV

    def floor(x: dict) -> float:  # default: the stricter of the pick floor and the leg's bet-family floor
        return max(PICK_MIN_EV, leg_min_ev(x.get("name", ""))) if min_ev is None else min_ev

    ok = [x for x in legs if not x["verdict"].startswith("⚠") and x.get("odds") and leg_ev(x) >= floor(x)]
    rank = lambda x: 0 if x["verdict"].startswith("✓") else 1 if x["verdict"].startswith("~") else 2  # noqa: E731
    return max(ok, key=lambda x: (round(leg_ev(x), 6), -rank(x))) if ok else None


def parse_window(window: str | None) -> str | None:
    """Validate '--saat HH:MM-HH:MM' (argparse type). Crossing midnight ('22:00-02:00') is allowed."""
    if window is None:
        return None
    w = window.strip()
    if not _WINDOW.match(w):
        raise argparse.ArgumentTypeError(f"--saat biçimi SS:DD-SS:DD olmalı (ör. 06:00-10:00 ya da 22:00-02:00): {window!r}")
    return w


def in_window(kickoff: str, window: str | None) -> bool:
    """Kick-off 'YYYY-MM-DD HH:MM' inside 'HH:MM-HH:MM' (both ends included); no window = every match.
    A window whose start is after its end crosses midnight: '22:00-02:00' = 22:00–23:59 or 00:00–02:00."""
    if not window:
        return True
    lo, hi = parse_window(window).split("-")
    stamp = fixture_time(kickoff, legacy_istanbul=True)
    if stamp is None:
        return False
    t = stamp.astimezone(TSI).strftime("%H:%M")
    return lo <= t <= hi if lo <= hi else (t >= lo or t <= hi)


def research_day(date: str, n_cand: int, workers: int = 2, window: str | None = None,
                 *, all_upcoming: bool = False) -> list[dict]:
    data = discard_fotmob_snapshot(json.loads((AREA / date / "nesine_global.json").read_text(encoding="utf-8")))
    now = dt.datetime.now(TSI)
    cutoff = now if all_upcoming else now + dt.timedelta(minutes=5)
    todo = [m for m in data["matches"]
            if (m.get("status") == "fiyatlandı" or (all_upcoming and m.get("price_tier") != "ozel_bahis"))
            and (ko := recorded_kickoff(m)) is not None and ko > cutoff and in_window(ko, window)]

    def one(m):
        legs = candidates(m, n_cand) if m.get("status") == "fiyatlandı" else []
        row = dr.research_match(m, legs) if (legs or all_upcoming) else {"code": m["code"], "match": f"{m['home']} - {m['away']}",
                                                         "kickoff": m["kickoff"], "kickoff_iso": m.get("kickoff_iso"),
                                                         "league": m["league"], "legs": [], "espn": False}
        cand = {x["name"]: x for x in legs}
        for x in row["legs"]:
            c = cand[x["name"]]
            x.update({"label": c["label"], "market": c["market"], "sel": c["selection"], "key": c.get("key")})
        row["analiz_parmak_izi"] = match_basis(m)
        row["pick"] = choose(row["legs"])
        row["dropped"] = [x for x in row["legs"] if x["verdict"].startswith("⚠")]
        return row

    rows = []
    with cf.ThreadPoolExecutor(workers) as ex:
        for i, row in enumerate(ex.map(one, todo), 1):
            rows.append(row)
            if i % 10 == 0:
                print(f"{i}/{len(todo)} maç araştırıldı", flush=True)
    return sorted(rows, key=lambda r: r["kickoff"])


def keep_notes(old_rows: list[dict], rows: list[dict]) -> int:
    """Carry the hand-made research (web / preview notes) into a fresh run, so a rerun never erases it (21 Nov).

    The notes are free text: they are shown, but they never set or override a verdict or a history rate (22 Nov
    audit) — a verdict comes only from the measured team history of this run."""
    old = {(str(r["code"]), x["label"]): (r, x) for r in old_rows for x in r.get("legs") or [] if x.get("web")}
    n = 0
    for r in rows:
        for x in r.get("legs") or []:
            hit = old.get((str(r["code"]), x["label"]))
            if not hit:
                continue
            orow, ox = hit
            x["web"] = ox["web"]
            r["web"] = True
            if orow.get("onizleme"):
                r["onizleme"] = orow["onizleme"]
            n += 1
        r["pick"], r["dropped"] = choose(r.get("legs") or []), [x for x in r.get("legs") or [] if x["verdict"].startswith("⚠")]
    return n


NO_VALUE_NOTE = "derin araştırma: değerli tercih yok (EV < taban) — en olası tercih korundu, değer bahsi değil"
FALLBACK_ALT_NOTE = "derin araştırma: önceki tercih geçmişle çelişti — en güvenli doğrudan alternatif seçildi, değer bahsi değil"


def _safe_direct_fallback(row: dict, league: str | None) -> dict | None:
    """Önceki tercih geçmişle çelişirse (⚠), ≥%62 ve politika eşiğine uyan en güvenli doğrudan alternatife geç."""
    from quantfoot.coupons.pazar_politikasi import policy_reason
    from quantfoot.settings import VALUE_PICK_MIN_EV

    cands = []
    for x in row.get("legs") or []:
        verdict = str(x.get("verdict") or "")
        if verdict.startswith("⚠"):
            continue
        odds = x.get("odds")
        prob = x.get("p")
        name = x.get("name")
        if odds is None or prob is None or not name:
            continue
        try:
            odds_f, prob_f = float(odds), float(prob)
        except (TypeError, ValueError):
            continue
        if odds_f < MIN_ODDS or prob_f < 0.62:
            continue
        if prob_f * odds_f - 1 < VALUE_PICK_MIN_EV:
            continue  # 5 Ara: yedek de kâr tabanına uyar; geçen yoksa "uygun değer yok"
        if policy_reason(name, prob_f, league, banko=False) is not None:
            continue
        rank = 2 if verdict.startswith("✓") else 1 if verdict.startswith("~") else 0
        cands.append((rank, prob_f, leg_ev(x), x))
    if not cands:
        return None
    return max(cands, key=lambda item: (item[0], item[1], item[2]))[3]


def update_table(date: str, rows: list[dict], *, lock_held: bool = False) -> int:
    """Replace only matched, unstarted snapshots, under the same lock as the base export."""
    path = AREA / date / "mac_tahminleri.csv"
    if not path.exists():
        return 0
    if lock_held:
        return _update_table(path, date, rows)
    with FileLock(str(path.parent / ".kupon_csv.lock"), timeout=30):
        return _update_table(path, date, rows)


def _update_table(path: Path, date: str, rows: list[dict]) -> int:
    with path.open(encoding="utf-8-sig", newline="") as fh:
        table = list(csv.DictReader(fh))
    by = {str(r["code"]): r for r in rows if isinstance(r, dict) and r.get("code") is not None}
    n = 0
    changed = []
    for t in table:
        r = by.get(str(t.get("nesine_kodu")))
        if (not r or not (basis := t.get("analiz_parmak_izi")) or r.get("analiz_parmak_izi") != basis
                or (kickoff := recorded_kickoff(r)) is None):
            continue
        # Prefer an absolute schedule when available; legacy table clocks belong to the TSİ betting day.
        if t.get("kickoff_iso") or t.get("kickoff_utc"):
            if recorded_kickoff(t) != kickoff:
                continue
        elif t.get("saat"):
            try:
                clock = dt.time.fromisoformat(t["saat"])
            except ValueError:
                continue
            match_day = dt.date.fromisoformat(date) + dt.timedelta(days=int(clock.hour < 7))
            recorded = dt.datetime.combine(match_day, clock, tzinfo=TSI)
            if kickoff != recorded:
                continue
        if kickoff <= dt.datetime.now(TSI):
            continue
        pk = r.get("pick")
        dropped_names = {(x.get("name") or "").strip() for x in r.get("dropped") or []}
        if pk:
            hist = "-" if pk.get("mean") is None else f"%{100 * pk['mean']:.0f}"
            t.update({"ana_secim_pazar": pk["market"], "ana_secim": pk["sel"], "nesine_oran": pk["odds"], "secim_adi": pk["name"],
                      "olasilik": f"{pk['p']:.4f}", "not": f"derin araştırma: {pk['verdict']} (takım geçmişi {hist})"})
        elif (t.get("secim_adi") or "").strip() and t["secim_adi"].strip() not in dropped_names:
            # No value pick (EV floor): keep the most probable selection ai_tahmin wrote (apply_research_picks'
            # documented fallback), flagged, so every match still has a graded prediction (22 Nov live test: the EV
            # floor blanked all 431 main picks and the next-day evaluation had nothing to score).
            t["not"] = NO_VALUE_NOTE
        elif (alt := _safe_direct_fallback(r, t.get("lig"))) is not None:
            alt_sel = alt.get("sel") or alt.get("selection") or ""
            t.update({"ana_secim_pazar": alt.get("market") or "", "ana_secim": alt_sel, "nesine_oran": alt["odds"],
                      "secim_adi": alt["name"], "olasilik": f"{float(alt['p']):.4f}", "not": FALLBACK_ALT_NOTE})
        else:
            t.update({"ana_secim_pazar": "", "ana_secim": "", "nesine_oran": "", "olasilik": "", "secim_adi": "",
                      "not": "derin araştırma: uygun borsa fiyatlı tercih yok ya da geçmiş çürüttü"})
        changed.append(t)
        n += 1
    if not n:
        return 0
    fh = io.StringIO(newline="")
    cols = list(table[0]) + ([] if "secim_adi" in table[0] else ["secim_adi"])
    w = csv.DictWriter(fh, fieldnames=cols)
    w.writeheader()
    w.writerows(table)
    atomic_write_text(path, fh.getvalue(), encoding="utf-8-sig")
    from quantfoot.evaluation.forecast_evidence import capture_match_forecasts
    capture_match_forecasts(path.parent, changed)
    return n


def to_markdown(date: str, rows: list[dict]) -> str:
    from bahis_aileleri import format_top_five

    pct = lambda x: "-" if x is None else f"%{100 * x:.0f}"  # noqa: E731
    with_pick = [r for r in rows if r["pick"]]
    md = [f"# {date} — sıfırdan derin araştırma ({dt.datetime.now(TSI):%H:%M} TSİ)", "",
          f"{len(rows)} başlamamış global fiyatlı maç · {len(with_pick)} maçta ana tercih · "
          f"{sum(1 for r in rows if r.get('espn'))} maçta ESPN takım geçmişi · {sum(len(r['dropped']) for r in rows)} aday "
          "takım geçmişi çürüttüğü için elendi.", "",
          "Kurallar: yalnız borsa fiyatlı seçimler (oran ≥ 1,20, kalibre olasılık ≥ %55); her aday iki takımın son ~15 maçında "
          "test edildi; ⚠ alan aday elendi; kalanlardan kalibre beklenen değeri (olasılık × oran − 1) en yüksek olan, "
          "en az +%2 ise ana tercih. Değer yoksa ana tercih yok.", "",
          "| Saat | Lig | Maç | Ana tercih | Oran | Olasılık | Takım geçmişi | İşaret | Elenen | En yüksek 5 aile olasılığı |", "|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        pk = r["pick"]
        top = format_top_five(r.get("en_yuksek_5"))
        dropped = "; ".join(f"{x['label']} ({pct(x['mean'])})" for x in r["dropped"]) or "-"
        if pk:
            md.append(f"| {r['kickoff'][11:16]} | {r['league']} | {r['match']} | {pk['label']} | {pk['odds']:.2f} | {pct(pk['p'])} | "
                      f"{pct(pk.get('mean'))} | {pk['verdict']} | {dropped} | {top} |")
        else:
            md.append(f"| {r['kickoff'][11:16]} | {r['league']} | {r['match']} | — | | | | | {dropped} | {top} |")
    md += ["", "Ayrıntı (takım profilleri, aralarındaki maçlar, eksikler, hava): derin_tahminler_ayrinti.md", ""]
    return "\n".join(md)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--tarih", default=dt.datetime.now(TSI).date().isoformat())
    ap.add_argument("--aday", type=int, default=5, help="Maç başına test edilecek en çok aday")
    ap.add_argument("--workers", type=int, default=2, choices=range(1, 9), metavar="1..8",
                    help="Eşzamanlı takım geçmişi araştırması; 4 önerilir, ESPN hız limiti korunur")
    ap.add_argument("--saat", type=parse_window,
                    help="Yalnız bu başlama saatleri, ör. 06:00-10:00; gece yarısını geçebilir: 22:00-02:00")
    ap.add_argument("--tum-istatistikler", action="store_true", help="Aday fiyatı olmasa da başlamamış maçın takım geçmişini araştır")
    args = ap.parse_args()
    rows = research_day(args.tarih, args.aday, workers=args.workers, window=args.saat,
                        all_upcoming=args.tum_istatistikler)
    import footballcharts_gecmis as fc
    import openligadb_gecmis as ol
    import openmatchday_gecmis as om
    import wiki_gecmis as wg
    ms = {str(m["code"]): m for m in json.loads((AREA / args.tarih / "nesine_global.json").read_text(encoding="utf-8"))["matches"]}
    rows = [r for r in rows if (m := ms.get(str(r["code"]))) and r.get("analiz_parmak_izi")
            and r["analiz_parmak_izi"] == match_basis(m)]  # the bulletin may have changed during research
    for r in rows:  # leagues ESPN lacks: Football Charts (half scores), Open Matchday, else the Wikipedia table
        if (r.get("legs") or args.tum_istatistikler) and str(r["code"]) in ms and (
                not r.get("espn") or (args.tum_istatistikler and not all((r.get("games") or {}).values()))):
            r.setdefault("teams", {})
            m = ms[str(r["code"])]
            if ol.research(r, m) or fc.research(r, m) or om.research(r, m) or wg.research(r, m):
                r["pick"], r["dropped"] = choose(r["legs"]), [x for x in r["legs"] if x["verdict"].startswith("⚠")]
    out = AREA / args.tarih
    from bahis_aileleri import top_five

    calibration = _calibration()
    for row in rows:
        row["en_yuksek_5"] = top_five(ms[str(row["code"])], calibration)
    with FileLock(str(out / ".kupon_csv.lock"), timeout=30):
        if (out / "derin_tahminler.json").exists():  # carry hand-made notes, not previous prices/verdicts
            keep_notes(json.loads((out / "derin_tahminler.json").read_text(encoding="utf-8")), rows)
        atomic_write_json(out / "derin_tahminler.json", rows, indent=1, default=str)
        n = update_table(args.tarih, rows, lock_held=True)
    (out / "derin_tahminler.md").write_text(to_markdown(args.tarih, rows), encoding="utf-8")
    detail_rows = rows if args.tum_istatistikler else [r for r in rows if r["legs"]]
    (out / "derin_tahminler_ayrinti.md").write_text(dr.to_markdown(args.tarih, detail_rows), encoding="utf-8")
    import bahis_aileleri
    bahis_aileleri.build_day(args.tarih, window=args.saat)  # every bet family of every match, with probabilities -> bahis_aileleri.md
    import simulasyon
    simulasyon.write_day(args.tarih, 20000)  # market / simulation / history side by side -> simulasyon.md
    import ai_tahmin
    ai_tahmin.record_clv(out, ai_tahmin._read(out / "mac_tahminleri.csv"), list(ms.values()), dt.datetime.now(TSI))
    print(f"{len(rows)} maç araştırıldı, {sum(1 for r in rows if r['pick'])} ana tercih; mac_tahminleri.csv'de {n} satır "
          f"güncellendi -> {out / 'derin_tahminler.md'}")


if __name__ == "__main__":
    main()
