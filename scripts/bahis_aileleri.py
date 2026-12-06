"""Every bet family of a match with its suitable selections and probabilities (user request, 21 Nov: "bir karşılaşmayı
araştırırken tüm bahis ailelerinden hangileri o karşılaşmaya uygun, % ile listele").

Per match and per family (Maç sonucu, Çifte şans, Alt/Üst, Gol aralığı, Karşılıklı gol, İY / 2Y karşılıklı gol,
İlk yarı, İkinci yarı, İY/MS, Ev / Deplasman golleri, Handikap, İlk gol, Tek/Çift, Korner, Kombine …):

* the selections Nesine offers that meet the leg rule (Nesine odds >= 1.20, probability >= 55 %), best first;
  the probability is the global one corrected by the settled-history calibration (auto_learn prob_shift);
* each is settled on both teams' recent games (ESPN half scores; Wikipedia: full-time bets only) -> history rate
  and verdict, the same test the coupon builder uses;
* a family with no suitable selection shows its most probable one, so it is clear why it does not fit.

Families are then ranked by their best selection that history does not contradict ("en uygun aileler").

    python scripts/bahis_aileleri.py --tarih 2026-11-20      # -> tahminler/<ai>/<date>/bahis_aileleri.md
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import math
from pathlib import Path
import sys
from typing import Any

from filelock import FileLock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import derin_arastirma as dr  # noqa: E402
from gunluk_analiz import valid_offered_odds, valid_prices  # noqa: E402

sys.path.insert(0, str(dr.ROOT / "src"))
from quantfoot.evaluation.auto_learn import calibrated_probability, load_live_calibration  # noqa: E402
from quantfoot.markets.market_calibration import calibrate_market_probability, load_market_calibration  # noqa: E402
from quantfoot.markets.families import bet_family  # noqa: E402
from quantfoot.settings import FAMILY_VALUE_RULES  # noqa: E402
from quantfoot.data.fixture_time import recorded_kickoff  # noqa: E402
from quantfoot.evaluation.research_binding import match_basis  # noqa: E402
from quantfoot.paths import atomic_write_json, atomic_write_text  # noqa: E402

MIN_ODDS, MIN_PROB = 1.20, 0.55
FAMILY_ORDER = tuple(FAMILY_VALUE_RULES)  # 21 named families plus the unknown bucket.
NAMED_FAMILIES = tuple(f for f in FAMILY_ORDER if f != "Diğer")


def _offer_identity(row: dict) -> tuple:
    return tuple(row.get(k) for k in ("key", "name", "market", "selection", "odds"))


def _history(name: str, games: dict | None, ft_only: bool) -> tuple[float | None, int, str]:
    if not games or not games.get("home") or not games.get("away"):
        return None, 0, "geçmiş yok"
    if ft_only:
        import wiki_gecmis as wg
        hist = wg.leg_history(name, games["home"], games["away"])
        return hist["mean"], min(hist["home_n"], hist["away_n"]), ""
    hist = dr.leg_history(name, games["home"], games["away"])
    return hist["mean"], min(hist["home_n"], hist["away_n"]), ""


def priced_selections(m: dict, calibration: dict | None = None, *, allow_local: bool = False) -> list[dict]:
    """Calibrate the match's global quotes without applying coupon thresholds."""
    local = m.get("price_tier") == "dusuk_guven" and str(m.get("status") or "").startswith("düşük güven")
    if m.get("status") not in (None, "fiyatlandı") and not (allow_local and local):
        return []
    market_calibration = load_market_calibration()
    selections = []
    offered = {_offer_identity(s) for s in m["offered_selections"]} if "offered_selections" in m else None
    for selection in m.get("selections") or []:
        if not isinstance(selection, dict) or not valid_offered_odds(selection.get("odds")):
            continue
        raw = selection.get("fair_prob")
        if (not isinstance(raw, (int, float)) or isinstance(raw, bool) or not math.isfinite(raw)
                or not 0 <= raw <= 1 or not isinstance(selection.get("name"), str)
                or (offered is not None and _offer_identity(selection) not in offered)):
            continue
        direct = bool(selection.get("direct"))
        p = raw if local else calibrated_probability(raw, direct, calibration)
        if not local:
            p = calibrate_market_probability(selection["name"], p, m.get("league"), market_calibration, direct=direct)
        selections.append({**selection, "p": p, "family": bet_family(selection["name"]), "research_only": local})
    return selections


def top_five(m: dict, calibration: dict | None = None) -> list[dict]:
    """Choose the most probable diagnosis-clean selection in each family, then rank up to five families."""
    from quantfoot.markets.market_diagnosis import diagnose_selection

    if calibration is None:
        calibration = load_live_calibration()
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
    p_over25 = valid_prices(m).get("2.5 Üst")
    diag_ctx = {
        "mu_home": m.get("mu_home"),
        "mu_away": m.get("mu_away"),
        "fair_1x2": m.get("fair_1x2"),
        "p_over25": p_over25,
        "reference": m.get("reference"),
        "league": m.get("league"),
        "teams": teams,
        "flags": res.get("flags") or [],
        "home_gk1_out": bool((tm.get("home") or {}).get("gk1_out") or (ua.get("home") or {}).get("gk_out") or (teams.get("home") or {}).get("gk1_out")),
        "away_gk1_out": bool((tm.get("away") or {}).get("gk1_out") or (ua.get("away") or {}).get("gk_out") or (teams.get("away") or {}).get("gk1_out")),
        "home_top_scorer_out": bool((tm.get("home") or {}).get("top_scorer_out") or (teams.get("home") or {}).get("top_scorer_out")),
        "away_top_scorer_out": bool((tm.get("away") or {}).get("top_scorer_out") or (teams.get("away") or {}).get("top_scorer_out")),
    }
    raw_priced = priced_selections(m, calibration)
    clean_priced = []
    for s in raw_priced:
        if has_diag:
            d = diagnose_selection(s.get("name"), float(s["p"]), {**diag_ctx, "direct": bool(s.get("direct"))}, for_coupon=False)
            if not d.ok:
                continue
        clean_priced.append(s)
    ranked = sorted(clean_priced, key=lambda x: (-x["p"], not x.get("direct"), x["family"], x["name"]))
    best = {}
    for selection in ranked:
        family = selection["family"]
        best.setdefault(family, {"family": family, "name": selection["name"], "p": selection["p"]})
        if len(best) == 5:
            break
    return list(best.values())


def format_top_five(selections: list[dict] | None) -> str:
    if not selections:
        return "Doğrulanmış olasılık yok"
    parts = [f"{x['name']} %{100 * x['p']:.1f}".replace(".", ",") for x in selections]
    return " · ".join(parts).replace("|", "/")


def family_table(m: dict, games: dict | None = None, ft_only: bool = False, calibration: dict | None = None) -> list[dict]:
    """All offered selections grouped by market family, with research eligibility."""
    import wiki_gecmis as wg
    fams: dict[str, list[dict]] = {}
    priced = priced_selections(m, calibration, allow_local=True)
    by_offer: dict[tuple, list[dict]] = {}
    for s in priced:
        by_offer.setdefault(_offer_identity(s), []).append(s)
    seen = set()
    for offer in m.get("offered_selections", priced):
        sig = _offer_identity(offer)
        if sig in seen:
            continue
        seen.add(sig)
        candidates = by_offer.get(sig, [])
        selection = candidates[0] if candidates and all(c == candidates[0] for c in candidates) else {**offer, "p": None}
        family = bet_family(selection.get("name") or "")
        fams.setdefault(family, []).append(selection)
    for label in m.get("untranslated_selections") or []:
        fams.setdefault("Eşlenemeyen Nesine pazarları", []).append(
            {"market": "", "selection": label, "p": None, "odds": None}
        )
    out = []
    for fam in sorted(fams, key=lambda f: FAMILY_ORDER.index(f) if f in FAMILY_ORDER else len(FAMILY_ORDER)):
        sels = sorted(fams[fam], key=lambda x: -(x["p"] or 0))
        rows, rejected = [], []
        for x in sels:
            market = str(x.get("market") or "").strip()
            label = f"{market}: {x.get('selection')}" if market else str(x.get("selection") or "")
            if x.get("research_only"):
                rejected.append({"label": label, "p": x["p"], "odds": x.get("odds"),
                                 "reason": "Yalnız Nesine tahmini; kupon önerisi değil", "research_only": True})
                continue
            if x["p"] is None or not valid_offered_odds(x.get("odds")) or x["odds"] < MIN_ODDS or x["p"] < MIN_PROB:
                reason = ("Pazar eşlemesi yok" if not market else "Doğrulanmış fiyat yok") if x["p"] is None else "Araştırma eşiğinin altında"
                rejected.append({"label": label, "p": x["p"], "odds": x.get("odds") if valid_offered_odds(x.get("odds")) else None, "reason": reason})
                continue
            mean, n, _ = _history(x["name"], games, ft_only)
            hist = {"mean": mean, "home_n": n, "away_n": n}
            verdict = (wg.verdict if ft_only else dr.verdict)(x["p"], hist)
            rows.append({"label": f"{x['market'].strip()}: {x['selection']}", "name": x["name"], "p": x["p"], "odds": x["odds"],
                         "direct": bool(x.get("direct")), "hist": mean, "n": n, "verdict": verdict})
        other = next((x for x in rejected if x["p"] is not None and x["odds"] is not None and x["odds"] >= MIN_ODDS), None) if not rows else None
        out.append({"family": fam, "suitable": rows, "best_other": other, "other": rejected})
    return out


def best_families(table: list[dict], k: int = 3) -> list[tuple[str, dict]]:
    """Families ranked by their most probable suitable selection that history does not contradict."""
    cands = []
    for f in table:
        good = [r for r in f["suitable"] if r["verdict"].startswith(("✓", "~"))]
        if good:
            top = max(good, key=lambda r: (r["verdict"].startswith("✓"), r["p"]))
            cands.append((f["family"], top))
    return sorted(cands, key=lambda c: (-c[1]["verdict"].startswith("✓"), -c[1]["p"]))[:k]


def games_for(m: dict, row: dict) -> tuple[dict | None, bool]:
    """Recent dated games of both teams (verified research row, ESPN, then openfootball)."""
    if (basis := match_basis(m)) and row.get("analiz_parmak_izi") == basis and row.get("games"):
        return row["games"], bool(row.get("games_ft_only"))
    tmp = dr.research_match(m, [])
    if tmp.get("espn") and (tmp.get("games") or {}).get("home"):
        return tmp["games"], False
    import openfootball_gecmis as of
    tmp = {"league": m["league"], "legs": [], "teams": {}}
    if of.research(tmp, m):
        return tmp["games"], False
    return None, False


def to_markdown(date: str, items: list[tuple[dict, list[dict]]]) -> str:
    pct = lambda x: "-" if x is None else f"%{100 * x:.0f}"  # noqa: E731
    md = [f"# {date} — maç başına bütün bahis aileleri ({dt.datetime.now(dr.TSI):%H:%M} TSİ)", "",
          "Nesine’deki açık seçimler ailelerine göre listelenir. Takım geçmişi testi için oran ≥ 1,20 ve olasılık ≥ %55 gerekir. "
          "Takım geçmişi aynı bahsin iki takımın son maçlarında tutma oranını gösterir (ev sahibi evinde, "
          "deplasman deplasmanda). Borsa = doğrudan global fiyat, model = gol modelinden türetilmiş.", ""]
    def _cell(val: Any) -> str:
        return str(val).replace("|", "/").replace("\r", " ").replace("\n", " ")

    ev = lambda p, odds: "—" if p is None or odds is None else f"%{100 * (p * odds - 1):+.1f}"  # noqa: E731
    for row, table in items:
        md += [f"## {_cell(row['kickoff'][11:16])} {_cell(row['match'])} — {_cell(row['league'])}", ""]
        seen = {f["family"] for f in table}
        absent = [f for f in NAMED_FAMILIES if f not in seen]
        if absent:
            md += ["**Eşlenmiş açık teklifi olmayan aileler:** " + ", ".join(absent), ""]
        md += [f"**En yüksek 5 aile olasılığı** · {format_top_five(row.get('en_yuksek_5'))}", ""]
        best = best_families(table)
        if best:
            md += ["**En uygun aileler:** " + " · ".join(f"{_cell(fam)}: {_cell(r['label'])} ({pct(r['p'])}, {r['odds']:.2f}, {_cell(r['verdict'])})"
                                                          for fam, r in best), ""]
        md += ["| Aile | Seçim | Olasılık | Oran | Beklenen değer | Fiyat | Takım geçmişi | İşaret |", "|---|---|---|---|---|---|---|---|"]
        for f in table:
            if f["suitable"]:
                for i, r in enumerate(f["suitable"]):
                    md.append(f"| {_cell(f['family']) if i == 0 else ''} | {_cell(r['label'])} | {pct(r['p'])} | {r['odds']:.2f} | {ev(r['p'], r['odds'])} | "
                              f"{'borsa' if r['direct'] else 'model'} | {pct(r['hist'])} ({r['n']}) | {_cell(r['verdict'])} |")
            for i, r in enumerate(f["other"]):
                odds = f"{r['odds']:.2f}" if r["odds"] is not None else "—"
                md.append(f"| {_cell(f['family']) if i == 0 and not f['suitable'] else ''} | {_cell(r['label'])} | "
                          f"{pct(r['p'])} | {odds} | {'—' if r.get('research_only') else ev(r['p'], r['odds'])} | | | {_cell(r['reason'])} |")
        md.append("")
    return "\n".join(md)


def build_day(date: str, *, window: str | None = None) -> Path:
    from derin_tahmin import in_window
    out = dr.AREA / date
    deep_path = out / "derin_tahminler.json"
    rows = json.loads(deep_path.read_text(encoding="utf-8"))
    ms = {str(m["code"]): m for m in json.loads((out / "nesine_global.json").read_text(encoding="utf-8"))["matches"]}
    cal = load_live_calibration() or {}
    items = []
    by_code = {str(r["code"]): r for r in rows}
    now = dt.datetime.now(dr.TSI)
    for code, m in sorted(ms.items(), key=lambda entry: entry[1]["kickoff"]):
        ko = recorded_kickoff(m)
        if (m.get("price_tier") == "ozel_bahis" or ko is None or ko <= now
                or not in_window(m["kickoff"], window)):
            continue
        basis = match_basis(m)
        prior = by_code.get(code)
        row = dict(prior) if basis and prior and prior.get("analiz_parmak_izi") == basis else {
            "code": m["code"], "kickoff": m["kickoff"], "kickoff_iso": m.get("kickoff_iso"),
            "match": f"{m['home']} - {m['away']}", "league": m["league"], "legs": [], "pick": None,
            "dropped": [], "espn": False, "analiz_parmak_izi": basis,
        }
        games, ft_only = games_for(m, row) if m.get("status") == "fiyatlandı" else (None, False)
        table = family_table(m, games, ft_only, cal)
        row["families"] = table
        row["en_yuksek_5"] = top_five(m, cal)
        items.append((row, table))
    path = out / "bahis_aileleri.md"
    with FileLock(str(out / ".kupon_csv.lock"), timeout=30):
        current = json.loads(deep_path.read_text(encoding="utf-8"))
        current_matches = {str(m["code"]): match_basis(m) for m in json.loads(
            (out / "nesine_global.json").read_text(encoding="utf-8"))["matches"]}
        approved = {str(row["code"]): (row, table) for row, table in items if
                    (basis := row.get("analiz_parmak_izi")) and current_matches.get(str(row["code"])) == basis}
        existing = {str(row["code"]) for row in current}
        for row in current:
            entry = approved.get(str(row["code"]))
            if entry and row.get("analiz_parmak_izi") == entry[0]["analiz_parmak_izi"]:
                row.update(families=entry[1], en_yuksek_5=entry[0]["en_yuksek_5"])
        current.extend(row for code, (row, _) in approved.items() if code not in existing)
        atomic_write_json(deep_path, current, indent=1, default=str)
        atomic_write_text(path, to_markdown(date, list(approved.values())))
    return path


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--tarih", default=dt.datetime.now(dr.TSI).date().isoformat())
    args = ap.parse_args()
    print(f"-> {build_day(args.tarih)}")


if __name__ == "__main__":
    main()
