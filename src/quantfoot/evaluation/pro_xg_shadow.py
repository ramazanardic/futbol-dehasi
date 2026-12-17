"""Research-only, pre-match Pro 1X2 and goal markets with vs without historical xG."""
import math
import time
from collections import Counter
from dataclasses import replace

from quantfoot.data.fixture_time import fixture_time
from quantfoot.data.open_matchday import forecast_from_league_data
from quantfoot.evaluation import ileri_kayit as ik
from quantfoot.evaluation.performans_paneli import KEYS, _pair_decision, _valid_vector
from quantfoot.evaluation.pro_forward import goal_probabilities

MARKETS = ("1X2", "MS X", *ik.SHARED_GOAL_KEYS)
MIN_TEAM_XG = 3
BUDGET_SECONDS = 25


def _fits_window(base, stamp):
    peer = {"kickoff_utc": base["kickoff_utc"], "kayit_utc": ik.iso(stamp)}
    return fixture_time(base["kayit_utc"]) <= stamp and _pair_decision(base, peer) is not None


def league_order(jobs, rows):
    """Jobs with the fewest recorded control rows first (stable).

    The run stops after ``BUDGET_SECONDS``; in a fixed order the leagues at the end of the list were never reached
    (audit O49). Starting with the least covered league lets every league get its turn over successive runs."""
    counts = Counter(row.get("lig") for row in rows)
    return sorted(jobs, key=lambda job: counts[job[0]])


def record(ledger, jobs, clock, version):
    """Keep the existing Pro untouched; fit only a no-xG control on the same history."""
    rows_before = ledger.read("pro_xg")
    existing = {row["id"] for row in rows_before}
    added = 0
    start = time.monotonic()
    for league, season, matches, fixtures, baseline in league_order(jobs, rows_before):
        if time.monotonic() - start >= BUDGET_SECONDS:
            break
        coverage = Counter(team for m in matches if m.home_xg is not None and m.away_xg is not None
                           for team in (m.home, m.away))
        seen = clock()
        eligible = [f for f in fixtures if f.match_id in baseline and f.match_id not in existing
                    and min(coverage[f.home], coverage[f.away]) >= MIN_TEAM_XG
                    and _fits_window(baseline[f.match_id], seen)]
        if not eligible:
            continue
        stripped = [replace(m, home_xg=None, away_xg=None, xg_source=None) for m in matches]
        result = forecast_from_league_data(league, league, season, stripped, {}, {}, eligible, limit=len(eligible),
                                           use_kapanis=False, auto_calibrate=False, market_weight=0.0)
        stamp = clock()
        rows = []
        eligible_ids = {f.match_id for f in eligible}
        for f in result["fixtures"]:
            mid = f["id"]
            if mid not in eligible_ids or mid in existing:
                continue
            base = baseline[mid]
            if not _fits_window(base, stamp) or f["kickoff_utc"] != base["kickoff_utc"]:
                continue
            probs = f["forecast"]["1x2"]
            row = {"id": mid, "kickoff_utc": base["kickoff_utc"], "kayit_utc": ik.iso(stamp),
                   "pro_kayit_utc": base["kayit_utc"], "lig": league, "surum": version,
                   "pro_surum": base["surum"], "tam_xg_gecmisi": sum(coverage.values()) // 2,
                   "egitim_mac": len(matches),
                   "kontrol": dict(zip(KEYS, (probs[k] for k in ("home", "draw", "away")))),
                   "kontrol_gol": goal_probabilities(f["forecast"])}
            if _valid_vector(row, "kontrol") is None:
                continue
            rows.append(row)
            existing.add(mid)
        added += ledger.append("pro_xg", rows)
    return added


def _binary(a, b, value):
    if not all(type(p) in (int, float) and math.isfinite(p) and 0 <= p <= 1 for p in (a, b)):
        return None
    return [a, 1-a], [b, 1-b], int(not value)


def scored(joined, pro, control):
    groups = {market: [] for market in MARKETS}
    for j in joined:
        mid = j.tahmin["id"]
        a, b = pro.get(mid), control.get(mid)
        if not a or not b or b.get("pro_kayit_utc") != a.get("kayit_utc") or b.get("pro_surum") != a.get("surum"):
            continue
        when = _pair_decision(a, b)
        kickoff = fixture_time(j.tahmin.get("kickoff_utc"))
        if (when is None or kickoff is None or fixture_time(a.get("kickoff_utc")) != kickoff
                or not _fits_window(a, fixture_time(b["kayit_utc"]))
                or ik.result_known_at(j.sonuc, kickoff=kickoff) is None):
            continue
        pa, pb = _valid_vector(a, "pro"), _valid_vector(b, "kontrol")
        idx = ik._index(KEYS, j.ft, None)
        if pa is None or pb is None or idx is None:
            continue
        groups["1X2"].append((pa, pb, idx))
        groups["MS X"].append(_binary(pa[1], pb[1], idx == 1))
        for market in ik.SHARED_GOAL_KEYS:
            val = ik.outcome(market, j.ft, None)
            ga, gb = a.get("pro_gol"), b.get("kontrol_gol")
            if val is not None and isinstance(ga, dict) and isinstance(gb, dict):
                hit = _binary(ga.get(market), gb.get(market), val)
                if hit:
                    groups[market].append(hit)
    return groups


def report(ledger):
    t, s, p, c = ledger.read_canonical("tahminler", "sonuclar", "pro", "pro_xg")
    groups = scored(ik.join(t, s, []), ik.prematch(p), ik.prematch(c))
    lines = ["# Pro: xG katkısı", "",
             f"{len(ik.prematch(c))} maç önü kontrol kaydı; {len(groups['1X2'])} tamamlanan ortak maç.", "",
             "Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. "
             "Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.",
             "Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. "
             "Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.",
             "Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.", "",
             "| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |",
             "|---|---:|---:|---:|---:|"]
    for market, rows in groups.items():
        first, second = ik.Score(), ik.Score()
        if not rows:
            lines.append(f"| {market} | 0 | - | - | - |")
            continue
        for a, b, i in rows:
            first.add(a, i)
            second.add(b, i)
        x, y = first.row(), second.row()
        n = len(rows)
        lines.append(f"| {market} | {n} | {round(x['isabet']*n)} / {round(y['isabet']*n)} | "
                     f"{x['logloss']:.5f} / {y['logloss']:.5f} | {x['brier']:.5f} / {y['brier']:.5f} |")
    return "\n".join(lines) + "\n"
