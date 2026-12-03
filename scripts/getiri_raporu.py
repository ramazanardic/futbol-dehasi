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
            if not r.get("completed") or code not in store:
                continue
            for name, won in (r.get("won") or {}).items():
                v = store[code]["s"].get(name)
                if not v:
                    continue
                p, odds, direct = float(v[0]), float(v[1]), bool(v[2])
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
    status_key = lambda v: (v or "").strip().casefold().replace("i\u0307", "i").replace("ı", "i")
    def amount(v):
        try:
            n = float(str(v).replace(",", "."))
            return n if math.isfinite(n) and n >= 0 else None
        except (TypeError, ValueError):
            return None

    sources = {f.name: f for f in sorted(shared_dir.glob("placed_bets_*.csv"))} if shared_dir else {}
    sources.update({f.name: f for f in sorted((area / "defter").glob("placed_bets_*.csv"))})
    for f in sources.values():
        coupons = collections.defaultdict(list)
        with f.open(encoding="utf-8-sig") as fh:
            for row in csv.DictReader(fh):
                if row.get("coupon_id"):
                    coupons[row["coupon_id"]].append(row)
        for rows in coupons.values():
            out.n += 1
            def status(v):
                v = status_key(v)
                if v in {"tuttu", "kazandi"}: return "won"
                if v in {"yatti", "kaybetti"}: return "lost"
                if v in {"iade", "iptal", "void"}: return "refund"
                if v in {"bekliyor", "açik", "open", "pending"}: return "open"
                return "unknown"
            statuses = {status(r["coupon_screen"]) for r in rows if (r.get("coupon_screen") or "").strip()}
            stakes = {n for r in rows if (n := amount(r.get("stake_tl"))) is not None and n > 0}
            payments = {n for r in rows if (n := amount(r.get("payout_tl"))) is not None}
            s = next(iter(stakes)) if len(stakes) == 1 else None
            pay = next(iter(payments)) if len(payments) == 1 else None
            st = next(iter(statuses)) if len(statuses) == 1 else "unknown"
            if st == "open" and len(payments) <= 1 and pay in (None, 0):
                out.open_n += 1
                out.open_stake += s or 0
            elif s is not None and len(payments) <= 1 and (
                (st == "lost" and pay in (None, 0)) or
                (st == "won" and pay is not None and pay > 0) or
                (st == "refund" and pay is not None and math.isclose(pay, s, abs_tol=.01))
            ):
                out.settled_n += 1
                out.won += st == "won"
                out.stake += s
                out.payout += pay or 0
            else:
                out.unknown_n += 1
                out.unknown_stake += s or 0
    return out


def to_markdown(days: list[Path], sel: dict, led: LedgerSummary) -> str:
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
    md += ["Getiri, beklenen değere yakınsa olasılıklar doğrudur ve sonucu fiyat belirler: Nesine oranı gerçek oranın "
           "altındaysa (EV < 0) bahis uzun vadede kaybettirir. Çok bacaklı kuponda bu eksik her bacakta çarpılır.", ""]
    return "\n".join(md)


def main() -> None:
    area = ai_area(ROOT)
    days = day_dirs(area)
    out = area / "takip" / "getiri.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(to_markdown(days, selection_returns(days), ledger(area, ROOT / "reports" / "ledger")), encoding="utf-8")
    print(f"{len(days)} gün -> {out}")


if __name__ == "__main__":
    main()
