"""Kupon / kasa politikası: oynamadan önce EV, marj maliyeti, aynı maç maruziyeti, pay dağıtımı ve risk.
Hiçbir zaman bahis yapmaz. Olasılıklar keskin/marjsız kaynaktan gelmelidir (Nesine değil).

    # verilen kuponları denetle + kasayı dağıt + risk
    python scripts/kupon_politikasi.py --bacaklar kupon.csv --kasa 250 --gunluk-limit-oran 1.0 --kupon-limit-oran 0.2
    # adaylardan en çok 5 kupon kur (aynı maç tek kuponda) + dağıt
    python scripts/kupon_politikasi.py --adaylar adaylar.csv --kasa 250 --adet 5
    # çevrimdışı hedef simülasyonu: bütçe hesabında 100 TL ayrılır
    python scripts/kupon_politikasi.py --adaylar adaylar.csv --kasa 250 --hedef-kat 10 --canli-rezerv 100
    # geçmiş kuponlarda çift maruziyet / bacak sayısı
    python scripts/kupon_politikasi.py --gecmis nesine_kupon_gecmisi.csv

CSV sütunları: match_id,selection,odds,prob[,prob_sd][,coupon]  (odds = Nesine oranı, prob = adil olasılık)
--canli-rezerv yalnız bu çevrimdışı simülasyonun bütçesini ayırır; canlı ayarı değiştirmez.
"""

from __future__ import annotations

import argparse
import math
from dataclasses import replace
from pathlib import Path
import sys

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from quantfoot import settings as S  # noqa: E402
from quantfoot.coupons.pazar_politikasi import user_removed_reason  # noqa: E402
from quantfoot.strategy import kupon_modu as KM  # noqa: E402
from quantfoot.strategy.accumulator_policy import (  # noqa: E402
    CouponEvaluation,
    ExposureBook,
    Leg,
    PolicyConfig,
    allocate_budget,
    build_daily_portfolio,
    check_coupon,
    plan_metrics,
    risk_report,
    search_target_plan,
)


def audit_history(path: Path) -> str:
    g = pd.read_csv(path)
    per = g.groupby("coupon_id").size()
    c = g.groupby("match").coupon_id.nunique()
    dup = c[c > 1].sort_values(ascending=False)
    lines = [f"Kupon: {per.size}, bacak: {len(g)}, kupon başı bacak ortalama {per.mean():.1f} (en çok {per.max()})",
             f"Birden çok kupona giren maç: {len(dup)} / {len(c)}"]
    lines += [f"  {m}: {n} kupon" for m, n in dup.head(10).items()]
    over = int((per > PolicyConfig().max_legs).sum())
    lines.append(f"Politika tavanını ({PolicyConfig().max_legs} bacak) aşan kupon: {over}")
    return "\n".join(lines)


_META_STR_COLS = {
    "match_id": str,
    "selection": str,
    "offered": str,
    "sharp_ref": str,
    "direct": str,
    "tier": str,
    "reference": str,
    "league": str,
}


def read_legs(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path, dtype=_META_STR_COLS, keep_default_na=False)
    missing = {"match_id", "selection", "odds", "prob"} - set(df.columns)
    if missing:
        raise SystemExit(f"{path}: eksik sütun {sorted(missing)}")
    return df


def to_legs(df: pd.DataFrame) -> list[Leg]:
    out = []
    for i, r in enumerate(df.itertuples(), start=2):
        code, name = str(r.match_id).strip(), str(r.selection).strip()
        try:
            odds, prob = float(r.odds), float(r.prob)
            sd = float(getattr(r, "prob_sd", 0.0) or 0.0)
        except (ValueError, TypeError, OverflowError):
            raise ValueError(f"CSV satır {i}: geçersiz oran veya olasılık") from None
        if not (code and name and all(math.isfinite(x) for x in (odds, prob, sd))
                and odds > 1 and 0 < prob < 1 and 0 <= sd <= 1):
            raise ValueError(f"CSV satır {i}: geçersiz maç, seçim, oran veya olasılık")
        out.append(Leg(code, name, odds, prob, sd))
    return out


def describe(ev: CouponEvaluation, name: str) -> list[str]:
    out = [f"== {name}: {ev.n_legs} bacak, oran {ev.odds:.2f}, tutma %{ev.prob * 100:.1f}, EV {ev.ev:+.1%}, "
           f"marj maliyeti %{ev.margin_drag * 100:.1f}"]
    out += [f"   {l.match_id} {l.selection}: oran {l.odds:.2f}, p %{l.prob * 100:.1f}, EV {l.ev:+.1%}" for l in ev.legs]
    return out


def risk_lines(coupons, stakes, kasa: float) -> list[str]:
    if sum(stakes) <= 0:
        return ["Risk: pay yok → risk yok."]
    r = risk_report(coupons, stakes, kasa)
    s = risk_report(coupons, stakes, kasa, prob_haircut=0.05)
    lines = [f"Toplam pay {r['stake_total']:.0f} TL (kasanın %{r['stake_frac'] * 100:.0f}'i).",
             f"Bugün: hepsini kaybetme olasılığı %{r['p_lose_all_today'] * 100:.1f}, zarar olasılığı %{r['p_loss_today'] * 100:.1f}, "
             f"beklenen kâr {r['exp_pnl_today']:+.1f} TL, kötü %5 senaryo {r['p5_pnl_today']:+.0f} TL.",
             f"Bu kasa oranlarıyla 30 gün tekrarlanırsa (model olasılıkları): medyan kasa {r['median_end']:.0f} TL, "
             f"kasanın yarıya düşme olasılığı %{r['p_half'] * 100:.0f}, batma (en küçük payı karşılayamama) %{r['p_ruin'] * 100:.0f}, "
             f"medyan en büyük düşüş %{r['median_max_dd'] * 100:.0f}.",
             f"Stres (her bacak olasılığı %5 düşük): medyan kasa {s['median_end']:.0f} TL, batma %{s['p_ruin'] * 100:.0f}."]
    if r["log_growth"] < 0:
        lines.append("UYARI: Bu dağıtım uzun vadede kasayı küçültür (beklenen log-büyüme negatif = aşırı bahis). "
                     "Kelly payları daha küçük ama kasayı büyüten paylardır.")
    return lines


def _active_exposure() -> dict:
    from quantfoot.paths import QuantfootAIError, ai_area
    try:
        return KM.open_exposure(ai_area())
    except QuantfootAIError:  # explicitly offline, no active AI selected
        return {}


def _parse_opt_bool(val: Any) -> bool | None:
    if val is None:
        return None
    if isinstance(val, bool) or type(val).__name__ == "bool_":
        return bool(val)
    if isinstance(val, (int, float)):
        if isinstance(val, float) and math.isnan(val):
            return None
        if val == 0:
            return False
        if val == 1:
            return True
    s = str(val).strip().lower()
    if not s:
        return None
    if s in {"1", "1.0", "true", "evet", "yes"}:
        return True
    if s in {"0", "0.0", "false", "hayir", "hayır", "no"}:
        return False
    return None


def _extract_leg_meta(df: pd.DataFrame) -> dict[tuple[str, str], dict[str, Any]]:
    meta: dict[tuple[str, str], dict[str, Any]] = {}
    bool_cols = ("offered", "sharp_ref", "direct")
    str_cols = ("tier", "reference", "league")
    present_bool = [c for c in bool_cols if c in df.columns]
    present_str = [c for c in str_cols if c in df.columns]
    if not present_bool and not present_str:
        return meta
    for r in df.itertuples(index=False):
        code = str(getattr(r, "match_id", "")).strip()
        sel = str(getattr(r, "selection", "")).strip()
        if not (code and sel):
            continue
        info: dict[str, Any] = {}
        for c in present_bool:
            b = _parse_opt_bool(getattr(r, c, None))
            if b is not None:
                info[c] = b
        for c in present_str:
            v = str(getattr(r, c, "") or "").strip()
            if v:
                info[c] = v
        if info:
            meta[(code, sel)] = info
    return meta


def _guard_payload(leg: Leg, leg_meta: dict[tuple[str, str], dict[str, Any]] | None = None) -> dict:
    payload = {"code": leg.match_id, "name": leg.selection, "odds": leg.odds, "p": leg.prob}
    if leg_meta:
        extra = leg_meta.get((leg.match_id, leg.selection))
        if extra:
            payload.update(extra)
    return payload


def mode_guard(coupons, mode: str, *, exposure=None, leg_meta=None) -> None:
    """Use the same gate for standard and target candidates before allocating."""
    exposure = _active_exposure() if exposure is None else exposure
    for ev in coupons:
        for leg in ev.legs:
            if why := user_removed_reason(leg.selection):
                ev.reasons.append(f"{mode} kuralı: {why}")
        if mode != "kapali":
            res = KM.guard_legs([_guard_payload(l, leg_meta) for l in ev.legs], mode, open_exposure=exposure)
            ev.reasons.extend(f"{mode} kuralı: {e}" for e in res.errors)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bacaklar", type=Path)
    ap.add_argument("--adaylar", type=Path)
    ap.add_argument("--gecmis", type=Path)
    ap.add_argument("--kasa", type=float, default=0.0)
    ap.add_argument("--gunluk-limit-oran", type=float, default=S.STAKE_DAILY_FRAC)
    ap.add_argument("--kupon-limit-oran", type=float, default=S.STAKE_COUPON_FRAC)
    ap.add_argument("--max-mac", type=int, default=PolicyConfig().max_legs)
    ap.add_argument("--min-ev", type=float, default=S.MIN_COUPON_EV)
    ap.add_argument("--adet", type=int, default=5)
    ap.add_argument("--kelly", action="store_true", help="bütçeyi doldurma; yalnız kesirli Kelly payı")
    ap.add_argument("--hedef-kat", type=float, default=0.0)
    ap.add_argument("--canli-rezerv", type=float, default=0.0)
    ap.add_argument("--mod", choices=("banko", "risk", "kapali"), default="banko",
                    help="Kupon modu koruyucusu (strategy/kupon_modu.py): banko varsayılan; risk yalnız kullanıcı "
                         "isterse; kapali = yalnız EV politikası (araştırma)")
    args = ap.parse_args()
    if args.gecmis:
        print(audit_history(args.gecmis))
        return
    if bool(args.bacaklar) == bool(args.adaylar):
        ap.error("--bacaklar veya --adaylar seçeneklerinden yalnız biri gerekli")
    if args.hedef_kat and not args.adaylar:
        ap.error("--hedef-kat yalnız --adaylar ile kullanılır")
    kasa = args.kasa
    if not (all(math.isfinite(x) for x in (kasa, args.canli_rezerv, args.hedef_kat,
                                          args.gunluk_limit_oran, args.kupon_limit_oran, args.min_ev))
            and kasa >= 0 and 0 <= args.canli_rezerv <= kasa and args.hedef_kat >= 0
            and math.isfinite(kasa * args.hedef_kat)
            and 0 <= args.gunluk_limit_oran <= 1 and 0 <= args.kupon_limit_oran <= 1
            and 1 <= args.max_mac <= S.RISK_MAX_LEGS and 1 <= args.adet <= 50):
        ap.error("geçersiz kasa, rezerv, oran sınırı veya adet")
    oyun_kasasi = kasa - args.canli_rezerv
    daily_tl = min(kasa * args.gunluk_limit_oran, oyun_kasasi)
    ticket_tl = min(kasa * args.kupon_limit_oran, daily_tl)
    pol = KM.policy(args.mod) if args.mod != "kapali" else None
    max_legs = min(args.max_mac, pol.max_legs) if pol else args.max_mac
    total_limit = S.BANKO_MAX_TOTAL_ODDS - 1e-9 if args.mod == "banko" else PolicyConfig().max_coupon_odds
    cfg = PolicyConfig(max_legs=max_legs, min_legs=pol.min_legs if pol else 1,
                       min_coupon_ev=args.min_ev, max_coupon_odds=total_limit,
                       max_stake_frac=ticket_tl / oyun_kasasi if oyun_kasasi else 0.0,
                       max_daily_frac=daily_tl / oyun_kasasi if oyun_kasasi else 0.0)
    exposure = _active_exposure()

    leg_meta: dict[tuple[str, str], dict] = {}

    def eligible(c):
        mode_guard([c], args.mod, exposure=exposure, leg_meta=leg_meta)
        return not c.reasons

    def allowed(leg):
        return not user_removed_reason(leg.selection) and (pol is None or (
            (pol.max_leg_odds is None or leg.odds <= pol.max_leg_odds)
            and KM.leg_mode_ok(_guard_payload(leg, leg_meta), args.mod)))

    try:
        if args.bacaklar:
            df = read_legs(args.bacaklar)
            leg_meta = _extract_leg_meta(df)
            groups = df.groupby("coupon", sort=False) if "coupon" in df.columns else [("kupon", df)]
            book = ExposureBook(oyun_kasasi, cfg)
            coupons, names = [], []
            for name, part in groups:
                ev = check_coupon(to_legs(part), cfg)
                repeats = book.conflicts(ev.legs)
                if repeats:
                    ev.reasons.append("aynı maç başka kuponda: " + ", ".join(repeats))
                if eligible(ev):
                    for leg in ev.legs:
                        book.match_count[leg.match_id] = book.match_count.get(leg.match_id, 0) + 1
                coupons.append(ev)
                names.append(str(name))
        else:
            df = read_legs(args.adaylar)
            leg_meta = _extract_leg_meta(df)
            cands = [leg for leg in to_legs(df) if allowed(leg)]
            coupons = [c for c, _ in build_daily_portfolio(cands, oyun_kasasi, n_coupons=args.adet, cfg=cfg)]
            mode_guard(coupons, args.mod, exposure=exposure, leg_meta=leg_meta)
            names = [f"kupon {i + 1}" for i in range(len(coupons))]
    except (ValueError, OSError) as exc:
        ap.error(str(exc))
    stakes = allocate_budget(coupons, oyun_kasasi, cfg, fill_budget=not args.kelly)
    kelly = allocate_budget(coupons, oyun_kasasi, cfg, fill_budget=False)
    print("ÇEVRİMDIŞI POLİTİKA SİMÜLASYONU — canlı Nesine oranı doğrulanmadı, bahis önerisi değil.")
    print(f"Kasa {kasa:.0f} TL · canlı rezerv {args.canli_rezerv:.0f} TL · maç öncesi bütçe "
          f"{daily_tl:.0f} TL · kupon başı en çok {ticket_tl:.0f} TL")
    for ev, name, st, kl in zip(coupons, names, stakes, kelly):
        print("\n".join(describe(ev, name)))
        if st > 0:
            print(f"   SİMÜLASYON: kurallı aday — varsayımsal pay {st:.0f} TL (yalnız kesirli Kelly: {kl:.0f} TL)")
        else:
            print("   SİMÜLASYON: aday elendi" if ev.reasons or ev.ev < cfg.min_coupon_ev else "   SİMÜLASYON: pay 5 TL altında → aday elendi")
            for w in ev.reasons:
                print(f"   - {w}")
    if not any(s > 0 for s in stakes):
        print("\n+EV kupon yok → önerilen toplam pay 0 TL.")
    else:
        print("\nRisk (Monte Carlo, ortak bacaklar tek değişken):")
        print("\n".join("  " + x for x in risk_lines(coupons, stakes, kasa)))
    if args.hedef_kat and args.adaylar:
        target = args.hedef_kat * kasa
        target_cfg = replace(cfg, max_daily_frac=daily_tl / kasa if kasa else 0,
                             max_stake_frac=ticket_tl / kasa if kasa else 0)
        plan = search_target_plan(cands, kasa, args.hedef_kat, reserve=args.canli_rezerv, cfg=target_cfg,
                                  max_coupons=args.adet, coupon_guard=eligible)
        print(f"\n## Hedef katlama: {args.hedef_kat:g} kat → gün sonu kasa ≥ {target:.0f} TL "
              f"(toplam tavan {daily_tl:.0f} TL, kupon başı tavan {ticket_tl:.0f} TL, rezerv hariç)")
        if plan is None:
            print("Uygun +EV kupon yok → hedef planı kurulamaz, pay 0 TL.")
            return
        for i, (c, st) in enumerate(zip(plan.coupons, plan.stakes), 1):
            print("\n".join(describe(c, f"hedef kupon {i} — pay {st:.0f} TL")))
        print(f"Hedefe ulaşma olasılığı %{plan.p_reach * 100:.1f} (üst sınır E[kasa]/hedef = %{plan.markov_bound * 100:.1f}); "
              f"bütün kupon parasını kaybetme %{plan.p_lose_all * 100:.1f}; beklenen gün sonu kasa {plan.exp_final:.0f} TL.")
        kp = plan_metrics(coupons, kelly, kasa, target, args.canli_rezerv, n_sims=40000)
        print(f"Karşılaştırma — kesirli Kelly planı (toplam {sum(kelly):.0f} TL): hedefe ulaşma %{kp.p_reach * 100:.1f}, "
              f"hepsini kaybetme %{kp.p_lose_all * 100:.1f}, beklenen kasa {kp.exp_final:.0f} TL.")
        print("Not: Bunlar model senaryolarıdır; sermaye güvenliği veya hedefe ulaşma garantisi yoktur.")


if __name__ == "__main__":
    main()
