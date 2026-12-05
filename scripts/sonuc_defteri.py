"""Sonuç defteri: oynanan kuponları kaydet, biten maçları notla, notlanan bacakları kalıcı deftere ekle.

    python scripts/sonuc_defteri.py kaydet --dosya tahminler/<ai>/<gün>/kupon_5x_1930.json --id A5 --tutar 100
    python scripts/sonuc_defteri.py kaydet --dosya ... --id K2000 --tutar 300 --oran 7.21 --oranlar 3319685=1.69
    python scripts/sonuc_defteri.py notla                # biten maçları Nesine ile doğrula
    python scripts/sonuc_defteri.py ozet                 # defterden kalibrasyon: aile aile tahmin vs gerçekleşen

21 Kasım denetiminin (denetim_topla / denetim_rapor) genelleştirilmiş, repodaki hali. Dosyalar yalnız bu yapay
zekânın klasöründe (``QUANTFOOT_AI``): ``oynanan_kuponlar.json`` (kayıt — kupon modlarının açık maç maruziyeti de
buradan okunur) ve ``defter/bacaklar.csv`` (her sonuçlanan bacak bir kez; kalibrasyon zamanla bununla iyileşir).
Sonuç uydurulmaz: eşleşmeyen maç "eşleşmedi", bitmeyen "bekliyor" kalır. Korner ve kart ancak doğrulanmış istatistik varsa notlanır; aksi durumda bacak belirsiz kalır. API-Football kullanılmaz.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import math
import os
import tempfile
import sys
from collections import defaultdict
from filelock import FileLock
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.evaluation.leg_grading import (  # noqa: E402
    early_decide, grade_outcome, market_family, recorded_leg_result, regulation_phase, regulation_score, stake_sensitive_leg,
)
from quantfoot.evaluation.settlement import (  # noqa: E402
    BetResult, _pair, accumulator_return, decimal_odds, money_amount,
)
from quantfoot.data.fixture_time import (ISTANBUL, UTC, fixture_teams, provider_dates, recorded_kickoff,
                                         result_matches_fixture, teams_from_match)  # noqa: E402
from quantfoot.paths import ai_area  # noqa: E402
from quantfoot.strategy import kupon_modu as KM  # noqa: E402

TSI = dt.timezone(dt.timedelta(hours=3))
LEDGER_COLS = ["graded_at", "date", "coupon_id", "mode", "code", "match", "league", "ko", "market", "sel", "name",
               "family", "odds", "p", "p_market", "live", "won", "ht", "ft", "settlement", "flat_pnl", "grading_version"]
GRADING_VERSION = 2
_PENDING_CORRECTION = "official_correction_pending"
BUCKETS = (0.0, 0.40, 0.55, 0.65, 0.75, 0.85, 1.01)


def ledger_path(area: Path) -> Path:
    return Path(area) / "defter" / "bacaklar.csv"


def _valid_score(score) -> bool:
    return isinstance(score, (list, tuple)) and len(score) == 2 and all(type(g) is int and g >= 0 for g in score)


def _has_final_score(row: dict) -> bool:
    try:
        ft = row.get("ft")
        return _valid_score(json.loads(ft) if isinstance(ft, str) else ft)
    except (TypeError, ValueError):
        return False


def _needs_result(leg: dict) -> bool:
    return recorded_leg_result(leg) is None


def _archived_result(row: dict) -> BetResult | None:
    if not _has_final_score(row):
        return None
    raw = row.get("settlement")
    if raw:
        try:
            outcome = BetResult(raw)
        except (ValueError, TypeError):
            return None
        return outcome if outcome.binary is not None or stake_sensitive_leg(row) else None
    if stake_sensitive_leg(row):
        return None
    won = row.get("won")
    if won == "1" or won is True or (type(won) is int and won == 1):
        return BetResult.WIN
    if won == "0" or won is False or (type(won) is int and won == 0):
        return BetResult.LOSS
    return None


def read_ledger(area: Path) -> list[dict]:
    f = ledger_path(area)
    if not f.exists():
        return []
    with f.open(encoding="utf-8", newline="") as fh:
        return [r for r in csv.DictReader(fh) if _archived_result(r) is not None]


def append_ledger(area: Path, rows: list[dict]) -> int:
    """Yeni sonuçlanan bacakları ekle; (kupon, maç, seçim) zaten defterdeyse tekrar yazma. Eklenen satır sayısı."""
    f = ledger_path(area)
    f.parent.mkdir(parents=True, exist_ok=True)
    with FileLock(str(f) + ".lock", timeout=30):
        return _append_ledger(f, rows)


def _grade_identity(row: dict) -> tuple:
    def score(key):
        value = row.get(key)
        try:
            return _pair(json.loads(value) if isinstance(value, str) else value)
        except (TypeError, ValueError):
            return None

    return score("ft"), score("ht"), row.get("settlement") or (
        outcome.value if (outcome := _archived_result(row)) is not None else None)


def _append_ledger(f: Path, rows: list[dict]) -> int:
    key = lambda r: (r["coupon_id"], str(r["code"]), r["name"])
    raw = []
    if f.exists():
        with f.open(encoding="utf-8", newline="") as fh:
            raw = list(csv.DictReader(fh))
    have = {key(r): r for r in raw
            if _archived_result(r) is not None or r.get("settlement") == _PENDING_CORRECTION}
    new, corrections = {}, []
    for row in rows:
        ident = key(row)
        previous = have.get(ident)
        revised = row.get("official_correction") is True
        pending = row.get("settlement") == _PENDING_CORRECTION
        if ident in new or (not pending and _archived_result(row) is None):
            continue
        if previous is None:
            if not pending:
                new[ident] = row
        elif (revised and _grade_identity(previous) == row.get("replaces_grade")
              and _grade_identity(previous) != _grade_identity(row)):
            corrections.append({"previous": previous, "replacement": row})
            new[ident] = row
    if not new:
        return 0
    if corrections:
        with f.with_name("bacak_duzeltmeleri.jsonl").open("a", encoding="utf-8") as archive:
            for pair in corrections:
                archive.write(json.dumps(pair, ensure_ascii=False) + "\n")
    # The scoring CSV retains exactly one current grade for a corrected leg.
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", newline="", dir=f.parent, delete=False) as fh:
        temp = Path(fh.name)
        w = csv.DictWriter(fh, fieldnames=LEDGER_COLS, extrasaction="ignore")
        w.writeheader()
        w.writerows(r for r in raw if key(r) not in new)
        w.writerows(new.values())
    try:
        os.replace(temp, f)
    finally:
        temp.unlink(missing_ok=True)
    return len(new)


# ------------------------------------------------------------------------------------------------ kaydet

def _source_ticket(path: Path, index: int) -> dict:
    from quantfoot.evaluation.coupon_history import coupon_is_published

    path = Path(path)
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not coupon_is_published(path, data):
        raise ValueError("Kupon yayın grubu tamamlanmamış veya doğrulanmamış")
    if isinstance(data.get("legs"), list):
        return data
    if isinstance(data.get("coupons"), list) and data["coupons"]:
        ticket = data["coupons"][index]
        return {**{k: data[k] for k in ("system", "system_sizes") if k in data}, **ticket}
    raise ValueError(f"{path}: bacak listesi bulunamadı")


def legs_from_file(path: Path, index: int = 0) -> list[dict]:
    """Bilinen kupon dosyası biçimleri: {"legs": [...]}, {"coupons": [{"legs": [...]}]} (nesine_kupon)."""
    return _ticket_legs(_source_ticket(path, index))


def _ticket_legs(ticket: dict) -> list[dict]:
    legs = ticket["legs"]
    out = []
    for leg in legs:
        ko = recorded_kickoff(leg)
        raw_p = leg.get("p") if leg.get("p") is not None else leg.get("probability")
        row = {"code": leg.get("code"), "match": leg.get("match"), "home": leg.get("home"), "away": leg.get("away"),
               "league": leg.get("league"), "ko": ko.astimezone(ISTANBUL).strftime("%Y-%m-%d %H:%M") if ko else "",
               "kickoff_iso": ko.isoformat() if ko else None, "market": leg.get("market"),
               "sel": leg.get("sel") or leg.get("selection"), "name": leg.get("name") or leg.get("selection"),
               "odds": KM._safe_float(leg.get("odds"), math.nan), "p": KM._safe_float(raw_p, 0.0),
               "p_market": leg.get("p_market") or leg.get("market_prob"),
               "live": bool(KM._parse_opt_bool(leg.get("live")))}
        for k in ("offered", "tier", "reference", "sharp_ref", "direct", "key",
                  "p_draw", "p_over25", "p_model", "p_sharp", "red_flags"):
            if k in leg:
                row[k] = leg[k]
        # A file is not a trusted publisher: a supplied boolean cannot prove a source.
        if not KM.is_known_sharp_ref(str(row.get("reference") or "")):
            row["sharp_ref"] = False
        out.append(row)
    return out


def cmd_kaydet(args: argparse.Namespace, area: Path) -> None:
    source = _source_ticket(args.dosya, args.kupon_no - 1)
    legs = _ticket_legs(source)
    system = {key: source[key] for key in ("system", "system_sizes") if key in source}
    if "system_sizes" not in system and source.get("n_cols") and source.get("sizes"):
        system["system_sizes"] = source["sizes"]
    for item in args.oranlar or []:
        code, o = item.split("=", 1)
        for leg in legs:
            if str(leg["code"]) == code.strip():
                leg["odds"] = float(o)
    res = KM.guard_legs(legs, args.mod if args.mod in KM.MODES else "banko", at_selection=False)
    c = KM.register_placed(area, {"id": args.id, "date": args.tarih, "placed_at": dt.datetime.now(TSI).isoformat(timespec="minutes"),
                                  "stake": args.tutar, "odds": args.oran or round(math.prod(l["odds"] for l in legs), 2),
                                  "mode": args.mod, "source": str(args.dosya), "legs": legs,
                                  "guard_ok": res.ok, "guard_errors": res.errors, **system})
    detail = ("sistem ödeme hesabı doğrulanmadı" if _is_system(c) else
              "iade/yarım sonuç içeren kupona basit kazanç tahmini uygulanmaz" if any(stake_sensitive_leg(leg) for leg in legs)
              else KM.honest_line(res, c["stake"]))
    print(f"{c['id']} kaydedildi: {len(legs)} maç, oran {c['odds']:.2f}, {c['stake']:g} TL · {detail}")
    if not res.ok:
        print("⚠ Bu kupon kurallara uymuyor: " + "; ".join(res.errors))


# ------------------------------------------------------------------------------------------------ notla

def _is_system(coupon: dict) -> bool:
    return (coupon.get("system") is True or bool(coupon.get("system_sizes")) or
            str(coupon.get("mode") or "").lower() in {"system", "sistem", "banko_sigorta"})


def coupon_status(legs: list[dict], *, system: bool = False) -> str:
    states = [recorded_leg_result(leg) for leg in legs]
    if system:
        return "sistem ödemesi belirsiz" if states and None not in states else "açık"
    if BetResult.LOSS in states:
        return "kaybetti"
    if not states or None in states:
        return "açık"
    if all(x is BetResult.WIN for x in states):
        return "kazandı"
    if all(x is BetResult.PUSH for x in states):
        return "iade"
    return "düzeltilmiş sonuç"


def _fixture_key(leg: dict):
    return (str(leg.get("code")), recorded_kickoff(leg),
            fixture_teams(leg.get("home"), leg.get("away")) or teams_from_match(leg.get("match")))


def grade_coupons(coupons: list[dict], results: dict) -> list[dict]:
    """Grade only official final scores; save provisional observations without ledger rows."""
    now = dt.datetime.now(TSI).isoformat(timespec="minutes")
    rows = []
    for c in coupons:
        for leg in c.get("legs") or []:
            r = results.get(_fixture_key(leg)) or results.get(leg.get("code")) or results.get(str(leg.get("code")))
            previous = recorded_leg_result(leg)
            if previous is None and leg.get("won") is not None:
                leg["provisional_won"] = leg.pop("won")
            if not r or r.get("result_conflict") or not result_matches_fixture(leg, r):
                continue
            if r.get("state") == "bitti" and not result_matches_fixture(leg, r, require_evidence=True):
                continue
            recheck = leg.get("settlement_recheck") is True
            same_score = False
            if previous is not None or recheck:
                if (r.get("result_source") != "Nesine" or r.get("state") != "bitti"
                        or not result_matches_fixture(leg, r, require_evidence=True)):
                    continue
                # A missing HT on a partial feed is not a correction to a known HT.
                official_half = _pair(r.get("ht"))
                same_score = (previous is not None and _pair(leg.get("ft")) == regulation_score(r)
                              and (official_half == _pair(leg.get("ht")) or r.get("ht") is None))
                if same_score and leg.get("grading_version") == GRADING_VERSION:
                    continue
            else:
                for key in ("settlement", "flat_pnl"):
                    leg.pop(key, None)
                leg["state"] = r.get("state")
            if r.get("state") == "canlı":
                leg["provisional_won"] = early_decide(leg, r)
                continue
            leg.pop("provisional_won", None)
            ft, ht = regulation_score(r), _pair(r.get("ht"))
            if r.get("state") != "bitti" or ft is None:
                continue
            if r.get("ht") is not None and (ht is None or any(h > f for h, f in zip(ht, ft))):
                continue
            outcome = grade_outcome(leg, r)
            if same_score and (outcome is None or outcome is previous):
                # Without full market evidence, keep the old grade unverified; retry later.
                if outcome is not None:
                    leg["grading_version"] = GRADING_VERSION
                continue
            replaces_grade = (_pair(leg.get("ft")), _pair(leg.get("ht")),
                              previous.value if previous is not None else _PENDING_CORRECTION) if (
                                  previous is not None or recheck) else None
            if outcome is None:
                if previous is None:
                    continue
                for key in ("settlement", "won", "flat_pnl"):
                    leg.pop(key, None)
                leg.update(state="resmi istatistik bekleniyor", settlement_recheck=True,
                           ht=list(ht) if ht is not None else None, ft=list(ft))
                won, pnl, settlement = None, None, _PENDING_CORRECTION
            else:
                won = None if stake_sensitive_leg(leg) else outcome.binary
                pnl = outcome.net_return(leg.get("odds"))
                pnl = round(pnl, 8) if pnl is not None else None
                settlement = outcome.value
                leg.pop("settlement_recheck", None)
                leg.update(state="bitti", won=won, ht=list(ht) if ht is not None else None, ft=list(ft),
                           settlement=settlement, flat_pnl=pnl, grading_version=GRADING_VERSION)
            rows.append({"graded_at": now, "date": c.get("date") or str(leg.get("ko", ""))[:10], "coupon_id": c["id"],
                         "mode": c.get("mode", ""), "code": leg.get("code"), "match": leg.get("match"),
                         "league": leg.get("league"), "ko": leg.get("ko"), "market": leg.get("market"), "sel": leg.get("sel"),
                         "name": leg.get("name") or leg.get("sel"), "family": market_family(leg), "odds": leg.get("odds"),
                         "p": leg.get("p"), "p_market": leg.get("p_market"), "live": bool(leg.get("live")),
                         "won": int(won) if won is not None else None, "ht": json.dumps(ht), "ft": json.dumps(ft),
                         "settlement": settlement, "flat_pnl": pnl, "official_correction": previous is not None or recheck,
                         "replaces_grade": replaces_grade, "grading_version": GRADING_VERSION})
        c["status"] = coupon_status(c.get("legs") or [], system=_is_system(c))
    return rows


def summary_lines(coupons: list[dict]) -> list[str]:
    out, staked, back, open_stake, unresolved, settled = [], 0., 0., 0., 0., 0.
    for c in coupons:
        legs = c.get("legs") or []
        is_system = _is_system(c)
        s = coupon_status(legs, system=is_system)
        states = [recorded_leg_result(leg) for leg in legs]
        odds, stake = decimal_odds(c.get("odds")), money_amount(c.get("stake"))
        stake = stake or 0.
        staked += stake
        gross = None if is_system else accumulator_return(list(zip(states, [leg.get("odds") for leg in legs])),
                                                           len(legs), quoted_total=odds)
        if s == "açık":
            open_stake += stake
        elif gross is not None:
            back += round(stake * gross, 2)
            settled += stake
        else:
            unresolved += stake
        shown = ", ".join(f"{states.count(outcome)} {label}" for outcome, label in (
            (BetResult.WIN, "tuttu"), (BetResult.LOSS, "yattı"), (BetResult.PUSH, "iade"),
            (BetResult.HALF_WIN, "yarım kazanç"), (BetResult.HALF_LOSS, "yarım kayıp"), (None, "bekliyor")))
        out.append(f"- {c['id']} ({c.get('mode') or '-'}, {stake:g} TL @ {odds or 0:.2f}): {s.upper()} · {shown}")
    out.append(f"Toplam yatırılan {staked:.0f} TL; hesaplanabilen {settled:.0f} TL → teorik geri dönüş {back:.2f} TL "
               f"(net {back - settled:+.2f} TL); açıkta {open_stake:.0f} TL; ödeme veya türü belirsiz {unresolved:.2f} TL. "
               "Bu hesap ödeme kaydı değildir.")
    return out


def merge_tracking_result(observed: dict, official: dict | None) -> dict:
    """Nesine is final authority; incompatible auxiliary stats cannot settle a leg."""
    from quantfoot.data.nesine import FINISHED

    if official and official.get("result_conflict"):
        return {"state": "resmi sonuç çelişkili", "result_conflict": True}
    status = (official or {}).get("status")
    if status is not None and not isinstance(status, str):
        return {"state": "resmi sonuç bekleniyor"}
    if official and status in {"Ksl.", "ABD", "CANC", "PST", "SUSP", "AWD", "WO"}:
        return {"state": "resmi sonuç bekleniyor", "status": status}
    regulation_only = (official and official.get("regulation_verified") is True
                       and official.get("ht") is None and status in FINISHED)
    if official and (official.get("completed") is True or regulation_only) and (
            status is None or status in FINISHED):
        ft = _pair(official.get("ft90"))
        ht = _pair(official.get("ht"))
        if ft and (official.get("ht") is None or ht is not None and all(h <= f for h, f in zip(ht, ft))):
            obs_half = _pair(observed.get("ht"))
            compatible = (observed.get("state") == "bitti" and not observed.get("result_conflict")
                          and regulation_score(observed) == ft and (ht is None or obs_half in (None, ht)))
            phase = status or "MS"
            phase_compatible = regulation_phase(observed.get("status")) == regulation_phase(phase)
            aux = dict(observed) if compatible and phase_compatible else {}
            evidence = {k: official[k] for k in ("home", "away", "home_aliases", "away_aliases", "kickoff_iso", "fixture_dates") if k in official}
            return {**aux, **evidence, "state": "bitti", "status": phase, "ft": list(ft), "ft90": list(ft),
                    "ht": list(ht) if ht is not None else None, "result_source": "Nesine"}
    return observed if observed.get("state") != "bitti" else {"state": "resmi sonuç bekleniyor"}


def cmd_notla(args: argparse.Namespace, area: Path) -> None:
    from quantfoot.data.nesine import fetch_results
    from quantfoot.evaluation.settlement import enrich_results_stats
    coupons = KM.load_placed(area)
    legs = [leg for c in coupons for leg in c.get("legs", [])]
    pending = [leg for leg in legs if _needs_result(leg)]
    now = dt.datetime.now(UTC)
    recent = [leg for leg in legs if not _needs_result(leg) and (ko := recorded_kickoff(leg))
              and dt.timedelta() <= now - ko
              and (getattr(args, "yeniden_kontrol", False) or now - ko <= dt.timedelta(days=3))]
    if not pending and not recent:
        print("Açık veya yakın tarihte sonuçlanan kupon yok.")
        print("\n".join(summary_lines(coupons)))
        return
    outstanding = [recorded_kickoff(leg) for leg in pending]
    preview_only = getattr(args, "yeniden_kontrol", False)
    official_days = provider_dates([*outstanding, *(recorded_kickoff(leg) for leg in recent)], (ISTANBUL,))
    official = fetch_results([day.isoformat() for day in official_days]) if official_days else {}
    results = {}
    for leg in [*pending, *recent]:
        key = _fixture_key(leg)
        if key in results:
            continue
        code = leg["code"]
        official_result = official.get(int(code)) if str(code).isdigit() else None
        if official_result and not result_matches_fixture(leg, official_result, require_evidence=True):
            official_result = None
        results[key] = merge_tracking_result({}, official_result)
    if not preview_only:
        # Nesine remains mandatory for the score; an independently matched ESPN/
        # football-data boxscore may supply stats missing from that confirmed result.
        for leg in pending:
            key = _fixture_key(leg)
            result = results.get(key) or {}
            if result.get("state") != "bitti":
                continue
            name = str(leg.get("name") or leg.get("sel") or "").casefold()
            if not any(word in name for word in ("korner", "kart")):
                continue
            ko = recorded_kickoff(leg)
            pair = (result.get("home"), result.get("away"))
            if ko is None or not all(pair):
                continue
            evidence = {"code": leg["code"], "home": pair[0], "away": pair[1],
                        "kickoff_iso": ko.isoformat(), "date": ko.astimezone(ISTANBUL).date().isoformat(),
                        "espn_id": leg.get("espn_id")}
            stats_result = {**result, "completed": True}
            enrich_results_stats({leg["code"]: stats_result}, [evidence])
            for field in ("corners", "corners_ht", "yellows", "reds", "stats_source"):
                if field in stats_result:
                    result[field] = stats_result[field]
    if preview_only:
        from copy import deepcopy

        preview = grade_coupons(deepcopy(coupons), results)
        changed = [row for row in preview if row["official_correction"]]
        print(json.dumps({"dogrulanan_degisme": changed, "deftere_yazildi": False}, ensure_ascii=False, indent=2))
        return
    baseline = {c["id"]: c for c in coupons}
    # Network work is outside the lock. Grade only unchanged slips on the now-current registry.
    with KM.placed_registry_lock(area):
        coupons = KM.load_placed(area)
        unchanged = [c for c in coupons if c == baseline.get(c["id"])]
        rows = grade_coupons(unchanged, results)
        n = append_ledger(area, rows)
        KM.save_placed(area, coupons)
    unmatched = sorted({leg.get("match") for leg in pending
                        if not (results.get(_fixture_key(leg)) or {}).get("state")})
    print(f"{len(rows)} bacak sonuçlandı, deftere {n} yeni satır ({ledger_path(area).relative_to(ROOT) if ledger_path(area).is_relative_to(ROOT) else ledger_path(area)}).")
    if unmatched:
        print("Doğrulanmış Nesine sonucu bulunmayan: " + ", ".join(str(x) for x in unmatched))
    print("\n".join(summary_lines(coupons)))


# ------------------------------------------------------------------------------------------------ özet

def calibration_report(rows: list[dict]) -> list[str]:
    def stats(rs):
        n = len(rs)
        if not n:
            return None
        ps = [min(max(float(r["p"]), 1e-4), 1 - 1e-4) for r in rs]
        ys = [int(r["won"]) for r in rs]
        brier = sum((p - y) ** 2 for p, y in zip(ps, ys)) / n
        ll = -sum(y * math.log(p) + (1 - y) * math.log(1 - p) for p, y in zip(ps, ys)) / n
        return n, sum(ps) / n, sum(ys) / n, brier, ll
    economic_rows = [r for r in rows if stake_sensitive_leg(r) and _archived_result(r) is not None]
    rows = [r for r in rows if not stake_sensitive_leg(r) and r.get("won") in (1, 0, "1", "0")
            and r.get("p") not in (None, "", "None")]
    out = ["| Grup | n | Ort. tahmin | Gerçekleşen | Brier | Log-loss |", "|---|---|---|---|---|---|"]
    groups: dict[str, list] = defaultdict(list)
    for r in rows:
        groups["tümü"].append(r)
        groups[f"aile: {r.get('family') or '?'}"].append(r)
        groups[f"mod: {r.get('mode') or '?'}"].append(r)
        p = float(r["p"])
        b = next(f"{lo:.2f}–{hi:.2f}" for lo, hi in zip(BUCKETS, BUCKETS[1:]) if lo <= p < hi)
        groups[f"bant: {b}"].append(r)
    for k in sorted(groups, key=lambda x: (x != "tümü", x)):
        s = stats(groups[k])
        if s:
            out.append(f"| {k} | {s[0]} | %{100 * s[1]:.1f} | %{100 * s[2]:.1f} | {s[3]:.4f} | {s[4]:.4f} |")
    if rows and len(rows) < 200:
        out.append("")
        out.append(f"Not: {len(rows)} bacak az — kalibrasyon kararları için en az ~200 sonuçlanmış bacak gerekir; "
                   "o zamana kadar olasılıklar keskin piyasaya yaslanır (data/calibration/blend_weights.json).")
    if economic_rows:
        outcomes = [_archived_result(r) for r in economic_rows]
        out.append("")
        out.append("İkili isabet hesabına katılmayan pazarlar: " + ", ".join(
            f"{outcomes.count(result)} {label}" for result, label in (
                (BetResult.PUSH, "iade"), (BetResult.HALF_WIN, "yarım kazanç"), (BetResult.HALF_LOSS, "yarım kayıp"),
                (BetResult.WIN, "tam kazanç"), (BetResult.LOSS, "tam kayıp"))))
    return out


def cmd_ozet(args: argparse.Namespace, area: Path) -> None:
    rows = read_ledger(area)
    if not rows:
        print("Defter boş (önce: sonuc_defteri.py notla).")
        return
    print("\n".join(calibration_report(rows)))


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="komut", required=True)
    k = sub.add_parser("kaydet", help="oynanan kuponu kayda ekle")
    k.add_argument("--dosya", type=Path, required=True)
    k.add_argument("--kupon-no", type=int, default=1)
    k.add_argument("--id", required=True)
    k.add_argument("--tutar", type=float, required=True)
    k.add_argument("--oran", type=float, default=None, help="oynanırken toplam oran (varsayılan: bacak çarpımı)")
    k.add_argument("--oranlar", nargs="*", help="oynanırken değişen bacak oranları: <kod>=<oran>")
    k.add_argument("--mod", default="banko", help="banko / risk / canli / eski")
    k.add_argument("--tarih", default=dt.datetime.now(TSI).date().isoformat())
    n = sub.add_parser("notla", help="açık kuponları doğrulanmış Nesine sonucuyla notla")
    n.add_argument("--yeniden-kontrol", action="store_true",
                   help="tüm geçmiş sonuçları karşılaştır; yalnız farkları göster, deftere yazma")
    sub.add_parser("ozet", help="defterden kalibrasyon raporu")
    args = ap.parse_args(argv)
    area = ai_area()
    {"kaydet": cmd_kaydet, "notla": cmd_notla, "ozet": cmd_ozet}[args.komut](args, area)


if __name__ == "__main__":
    main()
