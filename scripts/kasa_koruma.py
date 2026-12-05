"""Kasa koruma kupon planlayıcı (v4): ağır Nesine marjlı 5–6'lı kombine yerine 2–3 maçlık EV tabanlı kasa koruma kuponları.

    QUANTFOOT_AI=antigravitytahmin python scripts/kasa_koruma.py --tarih 2026-11-23 --kasa 1000

Girdi : tahminler/<QUANTFOOT_AI>/<tarih>/nesine_global.json
Çıktı : tahminler/<QUANTFOOT_AI>/<tarih>/kasa_koruma_plani.md / .json

ASLA bahis oynamaz, para yatırmaz/çekmez; yalnızca kasa disiplinli öneri üretir.
"""

from __future__ import annotations

import argparse
from dataclasses import asdict, replace
import datetime as dt
import json
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

import nesine_kupon as NK  # noqa: E402
from quantfoot.data.disabled_sources import discard_fotmob_snapshot
from quantfoot.data import arastirma_notu as AN
from quantfoot.data.kadro_kontrol import kadro_karar
from quantfoot import settings as S  # noqa: E402
from quantfoot.coupons.coupon_rules import banko_shape_violations, calibrate_p, corner_distance_reason, portfolio_violations, weak_ref_banko_reason  # noqa: E402
from quantfoot.coupons.pazar_politikasi import policy_reason  # noqa: E402
from quantfoot.coupons.system_builder import CapitalShieldPlan, PortfolioExposureGuard, SystemLeg, build_capital_shield_plan  # noqa: E402
from quantfoot.evaluation.self_improve import _build_diag_ctx  # noqa: E402
from quantfoot.markets.market_calibration import calibrate_market_probability, load_market_calibration  # noqa: E402
from quantfoot.markets.market_diagnosis import canonical_name, classify_family, diagnose_selection  # noqa: E402
from quantfoot.markets.market_reliability import (  # noqa: E402
    is_match_result_side,
    ms_prob_after_draw_risk,
    tail_adjust,
)
from quantfoot.paths import ai_area  # noqa: E402
from quantfoot.strategy.coupon_builder import is_uncalibrated_competition  # noqa: E402

TSI = dt.timezone(dt.timedelta(hours=3))


def _price_is_stale(ref_fetched_utc: str | None, now: dt.datetime, max_age_h: float) -> bool:
    age = NK.price_age_hours({"ref_fetched_utc": ref_fetched_utc}, now)
    return age is None or not 0 <= age <= max_age_h


def _reference_sources(match: dict, selection: dict) -> tuple[str, ...]:
    """Validate exact contributors, not just the match headline."""
    owner = selection if "reference_members" in selection else match
    if "reference_members" not in owner:
        refs = (match.get("reference"),)
    else:
        members = owner["reference_members"]
        if not isinstance(members, list) or not members or not all(isinstance(x, dict) for x in members):
            return ()
        refs = tuple(x.get("source") for x in members)
    if not all(isinstance(ref, str) and NK.KM.is_known_sharp_ref(ref) for ref in refs):
        return ()
    return tuple(dict.fromkeys(refs))


def _probability(value) -> float | None:
    try:
        p = float(value)
    except (TypeError, ValueError, OverflowError):
        return None
    return p if 0 <= p <= 1 else None


def run(
    date: str,
    *,
    bankroll_tl: float = 1000.0,
    max_tickets: int = 3,
    legs_per_ticket: int = 3,
    min_ev: float = -0.10,
    min_p: float = 0.70,
    only_upcoming: bool = True,
    max_price_age_h: float = S.MAX_PRICE_AGE_H,
    drawdown_pct: float = 0.0,
) -> tuple[CapitalShieldPlan, Path, Path]:
    date = dt.date.fromisoformat(date).isoformat()
    day_dir = ai_area(ROOT) / date
    ng = discard_fotmob_snapshot(json.loads((day_dir / "nesine_global.json").read_text(encoding="utf-8")))
    if not math.isfinite(min_p) or not math.isfinite(min_ev) or not 0 < max_price_age_h <= S.MAX_PRICE_AGE_H:
        raise ValueError("Kasa koruma eşikleri sonlu ve referans fiyat yaşı varsayılan sınır içinde olmalıdır.")
    # No archived-only or unverifiable live snapshot may carry a suggested stake.
    live, _ = NK.read_bulletin_odds() if only_upcoming else ({}, {})
    now = dt.datetime.now(TSI)
    min_p = max(.70, min_p)
    candidates_by_key = {}
    open_exposure = NK.KM.open_exposure(ai_area(ROOT))
    calibration = load_market_calibration()
    notes = AN.load_day(date, root=day_dir.parent / "arastirma", matches=ng.get("matches") or [])

    candidates: list[SystemLeg] = []
    for m in (ng.get("matches") or []) if live else []:
        if m.get("status") != "fiyatlandı":
            continue
        if is_uncalibrated_competition(m.get("league")):
            continue
        ref = m.get("reference")
        if not isinstance(ref, str) or not NK.KM.is_known_sharp_ref(ref) or open_exposure.get(str(m.get("code")), 0):
            continue
        if only_upcoming:
            try:
                ko = dt.datetime.fromisoformat(m["kickoff_iso"])
                if ko.utcoffset() is None or ko <= now + dt.timedelta(minutes=5):
                    continue
            except (KeyError, TypeError, ValueError):
                continue
            age = NK.price_age_hours(m, now)
            if age is None or not 0 <= age <= max_price_age_h:
                continue
        if m.get("research_block") or m.get("betting_ok") is False:
            continue
        p_over25 = next((_probability(x.get("fair_prob")) for x in m.get("selections") or [] if x.get("name") == "2.5 Üst"), None)
        f1x2 = m.get("fair_1x2")
        p_draw = _probability(f1x2[1]) if isinstance(f1x2, (list, tuple)) and len(f1x2) == 3 else None
        for s in m.get("selections") or []:
            age = NK.price_age_hours(m, now, s)
            if age is None or not 0 <= age <= max_price_age_h or not _reference_sources(m, s):
                continue
            try:
                quote = NK.confirmed_quote(live, int(m["code"]), s.get("key"), ko, now, expected_match=f"{m['home']} - {m['away']}")
                if quote is None:
                    continue
                o = quote.price
                raw_p = _probability(s.get("fair_prob"))
                mbs = int(s.get("mbs") or m.get("mbs") or 1)
                cons_disp = m.get("consensus_dispersion") or {}
                disp_std = float(cons_disp.get("max_prob_std") or 0.0) if isinstance(cons_disp, dict) else 0.0
            except (KeyError, ValueError, TypeError, OverflowError):
                continue
            if not math.isfinite(o) or o < S.MIN_LEG_ODDS or raw_p is None or raw_p <= 0:
                continue
            cname = canonical_name(s.get("name"))
            if not cname or weak_ref_banko_reason(m.get("league"), ref):
                continue
            note = notes.get(str(m.get("code")))
            if AN.matches_fixture(note, m) and AN.leg_verdict(note, cname)["durum"] == "veto":
                continue
            if kadro_karar(m.get("research"), cname)["karar"] == "veto":
                continue
            direct = bool(s.get("direct"))
            if not direct and not s.get("korner_modeli"):
                continue
            if corner_distance_reason(cname, s.get("korner_beklenen"), require=True):
                continue
            p = calibrate_market_probability(cname, raw_p, m.get("league"), calibration, direct=direct)
            p = tail_adjust(cname, p)
            if is_match_result_side(cname) and p_draw is not None:
                p = ms_prob_after_draw_risk(p, p_draw, p_over25)
            diag = diagnose_selection(cname, p, _build_diag_ctx(m, s), for_coupon=True)
            if not diag.ok:
                continue
            if not diag.rehabilitated:
                p = min(p, calibrate_p(p, cname))
            if diag.residual_adjustment < 0:
                p = min(1.0, max(0.0, p + float(diag.residual_adjustment)))
            ev = p * o - 1.0
            if not 0 <= p <= 1 or p < min_p or ev > S.MAX_PLAUSIBLE_EV or policy_reason(cname, p, m.get("league"), banko=True):
                continue
            leg = (
                SystemLeg(
                    match_id=str(m["code"]),
                    match=f"{m.get('home', '')} - {m.get('away', '')}",
                    name=cname,
                    odds=o,
                    p=round(p, 5),
                    mbs=mbs,
                    kickoff=str(m.get("kickoff") or ""),
                    league=str(m.get("league") or ""),
                    consensus_dispersion=disp_std,
                )
            )
            candidates.append(leg)
            candidates_by_key[leg] = (m, s, ko)

    plan = build_capital_shield_plan(
        candidates,
        bankroll_tl=bankroll_tl,
        max_tickets=max_tickets,
        legs_per_ticket=legs_per_ticket,
        min_ev=min_ev,
        min_p=min_p,
        drawdown_pct=drawdown_pct,
    )

    if not live:
        reason = "Canlı Nesine fiyatları doğrulanamadı." if only_upcoming else "Arşiv incelemesi: canlı öneri ve kasa payı yok."
        plan = replace(plan, notes=(*plan.notes, reason))
    evidence = {}
    decision = None
    if plan.tickets:
        confirmation, _ = NK.read_bulletin_odds()
        verified_at = dt.datetime.now(TSI)
        guard = PortfolioExposureGuard(max_coupons_per_match=1, max_coupons_per_selection=1)
        failed = not confirmation
        for ticket in plan.tickets:
            failed |= bool(banko_shape_violations(len(ticket.legs), ticket.total_odds))
            failed |= bool(portfolio_violations(ticket.legs))
            failed |= bool(guard.register_coupon(str(ticket.ticket_no), ticket.legs))
            for leg in ticket.legs:
                m, s, ko = candidates_by_key[leg]
                quote = NK.confirmed_quote(confirmation, int(leg.match_id), s.get("key"), ko, verified_at, expected_match=leg.match)
                age = NK.price_age_hours(m, verified_at, s)
                if quote is None or quote.price != leg.odds or age is None or not 0 <= age <= max_price_age_h:
                    failed = True
                else:
                    evidence[leg] = {"key": s["key"], "reference_sources": list(_reference_sources(m, s)), **NK.quote_fields(quote)}
        if failed or not guard.audit().ok:
            plan = replace(plan, tickets=(), total_staked_tl=0.0, daily_risk_pct=0.0,
                           notes=(*plan.notes, "Son canlı fiyat veya portföy doğrulanamadı; öneri ve kasa payı yok."))
        else:
            decision = verified_at.astimezone(dt.timezone.utc).isoformat()

    lines = [
        f"# {date} — Kasa Koruma Planı ({now:%H:%M} TSİ)",
        "",
        f"- **Kasa:** {plan.bankroll_tl:,.0f} TL · **Günlük toplam risk:** **{plan.total_staked_tl:,.2f} TL (%{plan.daily_risk_pct:.1f})** "
        f"(tavan %10, kupon başına tavan %3)",
        f"- **Filtreler:** v4 `market_diagnosis` temiz · `EV ≥ %{100*min_ev:+.1f}` · `P ≥ %{100*min_p:.0f}` · "
        f"{legs_per_ticket} maç/kupon · **sıfır ortak maç (çapraz çöküş kilidi)**",
        f"- **Elenen ağır Nesine marjlı bacak:** {plan.skipped_low_ev}",
        "",
    ]
    for n in plan.notes:
        lines.append(f"> {n}")
    if plan.notes:
        lines.append("")

    for t in plan.tickets:
        lines += [
            f"## Kupon #{t.ticket_no} — Oran **{t.total_odds:.2f}** · Tutar **{t.stake_tl:.2f} TL** · "
            f"Olası Ödeme **{t.potential_payout_tl:.2f} TL** · P **%{100*t.p_win:.1f}** · EV **%{100*t.ev:+.1f}**",
            "",
            "| Saat | Lig | Maç | Seçim | Oran | Global P | EV | MBS |",
            "|---|---|---|---|---:|---:|---:|---:|",
        ]
        for lg in t.legs:
            ev = lg.p * lg.odds - 1.0
            lines.append(
                f"| {(lg.kickoff or '')[-5:]} | {lg.league or '-'} | {lg.match} | **{lg.name}** | "
                f"{lg.odds:.2f} | %{100*lg.p:.1f} | %{100*ev:+.1f} | {lg.mbs} |"
            )
        lines.append("")

    md_path = day_dir / "kasa_koruma_plani.md"
    json_path = day_dir / "kasa_koruma_plani.json"
    md_path.write_text("\n".join(lines), encoding="utf-8")
    payload = asdict(plan)
    if decision:
        payload["decision_utc"] = decision
        for ticket, record in zip(plan.tickets, payload["tickets"]):
            for leg, row in zip(ticket.legs, record["legs"]):
                row.update(evidence[leg])
    json_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2, allow_nan=False), encoding="utf-8")
    return plan, md_path, json_path


def main() -> None:
    ap = argparse.ArgumentParser(description="Kasa koruma 2–3 maçlık EV tabanlı kupon planlayıcı (v4)")
    ap.add_argument("--tarih", default=dt.datetime.now(TSI).date().isoformat())
    ap.add_argument("--kasa", type=float, default=1000.0, help="Toplam kasa (TL, varsayılan 1000)")
    ap.add_argument("--max-kupon", type=int, default=3)
    ap.add_argument("--bacak", type=int, default=3, help="Kupon başına bacak sayısı (varsayılan 3 — MBS uyumlu)")
    ap.add_argument("--min-ev", type=float, default=-0.10, help="Bacak başına en düşük EV (varsayılan -0.10)")
    ap.add_argument("--min-p", type=float, default=0.70, help="Bacak başına en düşük olasılık (varsayılan 0.70, Ramazan kuralı)")
    ap.add_argument("--drawdown", type=float, default=0.0, help="Mevcut kasa düşüş oranı (ör. 0.12 = %12; >=0.25 devre kesici)")
    ap.add_argument("--tumu", action="store_true", help="Başlamış maçları da dahil et (geriye dönük inceleme için)")
    args = ap.parse_args()
    plan, md_path, _ = run(
        args.tarih,
        bankroll_tl=args.kasa,
        max_tickets=args.max_kupon,
        legs_per_ticket=args.bacak,
        min_ev=args.min_ev,
        min_p=args.min_p,
        only_upcoming=not args.tumu,
        drawdown_pct=args.drawdown,
    )
    print(f"{args.tarih}: {len(plan.tickets)} kasa koruma kuponu ({plan.total_staked_tl:.0f} TL / %{plan.daily_risk_pct:.1f} risk) -> {md_path}")


if __name__ == "__main__":
    main()
