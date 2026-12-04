"""Money report: does any kind of bet actually earn on Nesine? (user, 26 Nov: "sistem kazandırmıyor").

    QUANTFOOT_AI=claudetahmin python scripts/getiri_raporu.py      # -> tahminler/<ai>/takip/getiri.md

Over every settled day (the AI's own folder plus the shared archive up to 19 Nov) it settles each selection that
meets the leg rule (Nesine odds >= 1.20, probability >= 50 %) at 1 unit and reports hit rate and return per unit
by expected value (probability x Nesine odds - 1), probability band and price type, and the played coupons of the
ledger (stake, payout, net). Agreement between sampled returns and estimated value alone does not validate
probabilities. Archived quotes are hypothetical, and missing timing evidence is labelled.
"""

from __future__ import annotations

import collections
import csv
import json
import math
from dataclasses import dataclass
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from quantfoot.data.fixture_time import fixture_teams, recorded_kickoff, result_matches_fixture  # noqa: E402
from quantfoot.evaluation.forecast_timing import aware_timestamp, forecast_timing  # noqa: E402
from quantfoot.paths import ai_area  # noqa: E402
from quantfoot.evaluation.settlement import (  # noqa: E402
    BetResult, decimal_odds, money_amount, receipt_status, recorded_coupon_payout, stake_sensitive_market,
)

BANDS = ((0.03, "EV ≥ +3 %"), (0.0, "EV 0 … +3 %"), (-0.05, "EV −5 … 0 %"), (-0.10, "EV −10 … −5 %"), (-9.0, "EV < −10 %"))


def ev_band(ev: float) -> str:
    return next(lbl for lo, lbl in BANDS if ev >= lo)


def day_dirs(area: Path) -> list[Path]:
    found = {}
    for base in (ROOT / "reports" / "daily", area):
        for p in base.iterdir() if base.exists() else []:
            if re.fullmatch(r"\d{4}-\d{2}-\d{2}", p.name) and (p / "takip_sonuc.json").exists() and (p / "takip_kayit.json").exists():
                found[p.name] = p
    return [found[k] for k in sorted(found)]


def _hypothetical_rows(days: list[Path], field: str):
    """Use the first proven prematch quote per fixture/market, preserving a labelled legacy cohort."""
    groups = collections.defaultdict(list)
    timing_fields = ("tahmin_zamani", "predicted_at", "decision_utc", "published_at",
                     "placed_at", "created_at", "recorded_at", "recorded")
    for day in sorted(days):
        store = json.loads((day / "takip_kayit.json").read_text(encoding="utf-8"))
        results = json.loads((day / "takip_sonuc.json").read_text(encoding="utf-8"))
        for code, result in results.items():
            row = store.get(code)
            if (not isinstance(result, dict) or result.get("completed") is not True
                    or result.get("result_conflict") or not isinstance(row, dict)
                    or not result_matches_fixture(row, result)):
                continue
            timed = dict(row)
            if row.get("recorded") and not row.get("recorded_at"):
                timed["recorded_at"] = row["recorded"]
            timing = forecast_timing(timed, day.name)
            kickoff = recorded_kickoff(timed)
            stamps = [aware_timestamp(timed[k]) for k in timing_fields if timed.get(k) not in (None, "")]
            if timing == "late" or (kickoff and any(stamp >= kickoff for stamp in stamps if stamp)):
                continue
            decision = max(stamps) if stamps and all(stamps) else None
            teams = fixture_teams(row.get("home"), row.get("away"))
            # Unknown metadata can describe history, never certify a prospective result.
            timing = "prematch" if timing == "prematch" and decision and kickoff and teams else "unknown"
            identity = (code, kickoff, teams) if kickoff and teams else (code, day.name)
            outcomes, quotes = result.get(field), row.get("s")
            if not isinstance(outcomes, dict) or not isinstance(quotes, dict):
                continue
            for name, state in outcomes.items():
                if not isinstance(name, str) or not isinstance(quote := quotes.get(name), (tuple, list)):
                    continue
                identity_key = (identity, " ".join(name.casefold().split()))
                groups[identity_key].append((timing, decision, name, quote, state))
    for candidates in groups.values():
        if len({json.dumps(row[-1], sort_keys=True) for row in candidates}) != 1:
            continue  # Contradictory duplicate outcomes are not counted.
        prematch = [row for row in candidates if row[0] == "prematch"]
        chosen = min(prematch, key=lambda row: row[1]) if prematch else candidates[0]
        same_capture = [row for row in (prematch or candidates) if row[:2] == chosen[:2]]
        if any(row[3] != chosen[3] for row in same_capture):
            continue  # Conflicting prices at equally trusted capture times.
        yield chosen[0], chosen[2], chosen[3], chosen[4]


def selection_returns(days: list[Path], *, timing_counts: dict | None = None) -> dict[str, dict[str, list[float]]]:
    """{view: {group: [n, units returned, wins]}}; values are hypothetical."""
    out: dict[str, dict] = {v: collections.defaultdict(lambda: [0, 0.0, 0]) for v in ("ev", "p", "fiyat")}
    for timing, name, v, won in _hypothetical_rows(days, "won"):
        if len(v) < 3 or stake_sensitive_market(name) or type(won) is not bool:
            continue
        try:
            p, odds, direct = float(v[0]), float(v[1]), type(v[2]) in (int, bool) and v[2] == 1
        except (TypeError, ValueError, OverflowError):
            continue
        if not 1.20 <= odds < math.inf or not 0.50 <= p <= 1.0:
            continue
        if timing_counts is not None:
            timing_counts[timing] = timing_counts.get(timing, 0) + 1
        ret = (odds - 1) if won else -1.0
        lo = min(90, int(p * 10) * 10)
        for view, key in (("ev", ev_band(p * odds - 1)), ("p", f"%{lo}–{lo + 10}"), ("fiyat", "borsa" if direct else "model")):
            g = out[view][key]
            g[0] += 1
            g[1] += ret
            g[2] += won
    return out


def stake_sensitive_returns(days: list[Path], *, timing_counts: dict | None = None) -> dict[str, tuple[int, float]]:
    """Special markets have economic ROI, not binary accuracy or estimated-EV bands."""
    totals = collections.defaultdict(lambda: [0, 0.0])
    for timing, name, quote, state in _hypothetical_rows(days, "stake_settlements"):
        if not stake_sensitive_market(name) or len(quote) < 2:
            continue
        odds = decimal_odds(quote[1])
        if odds is None or odds < 1.20:
            continue
        try:
            profit = BetResult(state).net_return(odds)
        except (ValueError, TypeError):
            continue
        if timing_counts is not None:
            timing_counts[timing] = timing_counts.get(timing, 0) + 1
        totals[state][0] += 1
        totals[state][1] += profit
    return {key: tuple(amounts) for key, amounts in totals.items()}


@dataclass
class LedgerSummary:
    n: int = 0
    settled_n: int = 0
    won: int = 0
    stake: float = 0.0
    payout: float = 0.0
    open_n: int = 0
    open_stake: float = 0.0
    unknown_n: int = 0
    unknown_stake: float = 0.0


def ledger(area: Path, shared_dir: Path | None = None) -> LedgerSummary:
    out = LedgerSummary()
    roots = [area / "defter", *([shared_dir] if shared_dir else [])]
    sources = sorted({f.resolve() for root in roots for f in root.glob("placed_bets_*.csv")
                      if f.is_file() and f.resolve().parent == root.resolve()})
    coupons = collections.defaultdict(list)
    for f in sources:
        with f.open(encoding="utf-8-sig") as fh:
            for row in csv.DictReader(fh):
                if (coupon_id := (row.get("coupon_id") or "").strip()):
                    coupons[coupon_id].append(row)
    for rows in coupons.values():
        out.n += 1
        confirmed = recorded_coupon_payout(rows)
        if confirmed:
            state, stake, pay = confirmed
            out.settled_n += 1
            out.won += state == "win"
            out.stake += stake
            out.payout += pay
            continue
        states = {receipt_status(r.get("coupon_screen")) for r in rows if (r.get("coupon_screen") or "").strip()}
        stakes = {money_amount(r.get("stake_tl")) for r in rows if (r.get("stake_tl") or "").strip()}
        payments = {money_amount(r.get("payout_tl")) for r in rows if (r.get("payout_tl") or "").strip()}
        stake = next(iter(stakes)) if len(stakes) == 1 else None
        if states == {"open"} and payments <= {0.0}:
            out.open_n += 1
            out.open_stake += stake or 0
        else:
            out.unknown_n += 1
            out.unknown_stake += stake or 0
    return out


def to_markdown(days: list[Path], sel: dict, led: LedgerSummary, special: dict | None = None,
                *, timing_counts: dict | None = None) -> str:
    names = {"ev": "Beklenen değere göre", "p": "Olasılığa göre", "fiyat": "Fiyat türüne göre"}
    md = ["# Getiri raporu — hangi bahis gerçekten kazandırıyor?", "",
          f"Sonuçlanmış günler: {', '.join(d.name for d in days)}. Her seçim 1 birim, Nesine oranıyla (oran ≥ 1,20, "
          "olasılık ≥ %50). Bu tablolar varsayımsal getiridir, gerçekleşen ödeme değildir.", "",
          "Başlangıç sonrası olduğu bilinen tahminler dışarıda. Zamanı veya maç kimliği doğrulanamayan "
          "eski kayıtlar da bu tablolarda yer alabilir; bunlar maç öncesi başarı kanıtı değildir.", ""]
    if timing_counts is not None:
        md += [f"Zaman/maç kimliği mevcut: {timing_counts.get('prematch', 0)} seçim; "
               f"doğrulanamayan eski kayıt: {timing_counts.get('unknown', 0)} seçim (tüm varsayımsal tablolar).", ""]
    if led.n:
        md += [f"**Oynanan kuponlar (defter):** {led.n} kupon; {led.settled_n} kesin sonuç, {led.won} kazanç · "
               f"kesin sonuç tutarı {led.stake:,.2f} TL · geri gelen {led.payout:,.2f} TL · "
               f"gerçekleşen net **{led.payout - led.stake:+,.2f} TL**",
               f"Açık: {led.open_n} kupon ({led.open_stake:,.2f} TL bilinen tutar); "
               f"sonuç/ödeme belirsiz: {led.unknown_n} kupon ({led.unknown_stake:,.2f} TL bilinen tutar).", ""]
    for view in ("ev", "p", "fiyat"):
        md += [f"## {names[view]}", "", "| Grup | Seçim | İsabet | Birim başına getiri |", "|---|---:|---:|---:|"]
        order = [lbl for _, lbl in BANDS] if view == "ev" else sorted(sel[view])
        for key in order:
            if key in sel[view]:
                c, r, w = sel[view][key]
                md.append(f"| {key} | {c} | %{100 * w / c:.1f} | %{100 * r / c:+.1f} |")
        md.append("")
    if special:
        count = sum(n for n, _ in special.values())
        net = sum(profit for _, profit in special.values())
        md += ["## İade ve yarım sonuç içerebilen pazarlar", "",
               f"Geçmiş tahmin testi: {count} tekil seçim (oran ≥ 1,20; olasılık eşiği uygulanmaz), "
               f"1 birim üzerinden net {net:+.2f}, ROI {net / count:+.1%}. "
               "Bu satır oynanmış bahis ödemesi değildir.", "",
               "| Sonuç | Seçim | Net birim |", "|---|---:|---:|"]
        labels = {"win": "Tam kazanç", "loss": "Tam kayıp", "push": "İade",
                  "half_win": "Yarım kazanç", "half_loss": "Yarım kayıp"}
        md += [f"| {labels[state]} | {n} | {profit:+.2f} |" for state, (n, profit) in sorted(special.items())]
        md.append("")
    md += ["Getirinin beklenen değere yakın olması tek başına modelin doğruluğunu kanıtlamaz. "
           "Örneklem büyüklüğü, zamana göre ayrılmış doğrulama ve güven aralığı ayrıca değerlendirilmelidir.", ""]
    return "\n".join(md)


def main() -> None:
    area = ai_area(ROOT)
    days = day_dirs(area)
    out = area / "takip" / "getiri.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    timing_counts: dict[str, int] = {}
    selections = selection_returns(days, timing_counts=timing_counts)
    special = stake_sensitive_returns(days, timing_counts=timing_counts)
    out.write_text(to_markdown(days, selections, ledger(area, ROOT / "reports" / "ledger"), special,
                               timing_counts=timing_counts), encoding="utf-8")
    print(f"{len(days)} gün -> {out}")


if __name__ == "__main__":
    main()
