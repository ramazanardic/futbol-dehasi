"""Money report: does any kind of bet actually earn on Nesine? (user, 26 Nov: "sistem kazandırmıyor").

    QUANTFOOT_AI=claudetahmin python scripts/getiri_raporu.py      # -> tahminler/<ai>/takip/getiri.md

Over every settled day (the AI's own folder plus the shared archive up to 19 Nov) it settles each selection that
meets the leg rule (Nesine odds >= 1.20, probability >= 50 %) at 1 unit and reports hit rate and return per unit
by expected value (probability x Nesine odds - 1), probability band and price type, and the played coupons of the
ledger (stake, payout, net). A return near the expected value means the probabilities are right and the price
decides the result; only bets whose Nesine odds pay more than the true odds can earn over time.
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


def selection_returns(days: list[Path]) -> dict[str, dict[str, list[float]]]:
    """{view: {group: [n, units returned, wins]}}."""
    out: dict[str, dict] = {v: collections.defaultdict(lambda: [0, 0.0, 0]) for v in ("ev", "p", "fiyat")}
    for d in days:
        store = json.loads((d / "takip_kayit.json").read_text(encoding="utf-8"))
        res = json.loads((d / "takip_sonuc.json").read_text(encoding="utf-8"))
        for code, r in res.items():
            if not isinstance(r, dict) or r.get("completed") is not True or r.get("result_conflict") or code not in store:
                continue
            for name, won in (r.get("won") or {}).items():
                v = store[code]["s"].get(name)
                if not isinstance(v, (tuple, list)) or len(v) < 3 or stake_sensitive_market(name):
                    continue
                try:
                    p, odds, direct = float(v[0]), float(v[1]), type(v[2]) in (int, bool) and v[2] == 1
                except (TypeError, ValueError, OverflowError):
                    continue
                if type(won) is not bool or not 1.20 <= odds < math.inf or not 0.50 <= p <= 1.0:
                    continue
                ret = (odds - 1) if won else -1.0
                lo = int(p * 10) * 10
                for view, key in (("ev", ev_band(p * odds - 1)), ("p", f"%{lo}–{lo + 10}"), ("fiyat", "borsa" if direct else "model")):
                    g = out[view][key]
                    g[0] += 1
                    g[1] += ret
                    g[2] += bool(won)
    return out


def stake_sensitive_returns(days: list[Path]) -> dict[str, tuple[int, float]]:
    """Special markets have economic ROI, not a binary accuracy or estimated-EV band."""
    totals = collections.defaultdict(lambda: [0, 0.0])
    for day in days:
        store = json.loads((day / "takip_kayit.json").read_text(encoding="utf-8"))
        results = json.loads((day / "takip_sonuc.json").read_text(encoding="utf-8"))
        for code, result in results.items():
            if result.get("completed") is not True or result.get("result_conflict"):
                continue
            quotes = (store.get(code) or {}).get("s") or {}
            for name, state in (result.get("stake_settlements") or {}).items():
                quote = quotes.get(name)
                if not stake_sensitive_market(name) or not isinstance(quote, (tuple, list)) or len(quote) < 2:
                    continue
                odds = decimal_odds(quote[1])
                if odds is None or odds < 1.20:
                    continue
                try:
                    profit = BetResult(state).net_return(odds)
                except ValueError:
                    continue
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
    sources = {f.name: f for f in sorted(shared_dir.glob("placed_bets_*.csv"))} if shared_dir else {}
    sources.update({f.name: f for f in sorted((area / "defter").glob("placed_bets_*.csv"))})
    coupons = collections.defaultdict(list)
    for f in sources.values():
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


def to_markdown(days: list[Path], sel: dict, led: LedgerSummary, special: dict | None = None) -> str:
    names = {"ev": "Beklenen değere göre", "p": "Olasılığa göre", "fiyat": "Fiyat türüne göre"}
    md = ["# Getiri raporu — hangi bahis gerçekten kazandırıyor?", "",
          f"Sonuçlanmış günler: {', '.join(d.name for d in days)}. Her seçim 1 birim, Nesine oranıyla (oran ≥ 1,20, "
          "olasılık ≥ %50).", ""]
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
               f"Geçmiş tahmin testi: {count} tekil seçim, 1 birim üzerinden net {net:+.2f}, ROI {net / count:+.1%}. "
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
    out.write_text(to_markdown(days, selection_returns(days), ledger(area, ROOT / "reports" / "ledger"), stake_sensitive_returns(days)), encoding="utf-8")
    print(f"{len(days)} gün -> {out}")


if __name__ == "__main__":
    main()
