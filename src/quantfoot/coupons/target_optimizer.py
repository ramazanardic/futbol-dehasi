"""Hedef oranlı kupon eniyileyicisi: Π oran ≥ hedef, Σ log P en yüksek, KURALLAR kısıtları.

Banko modunda bacak tabanı P ≥ 0,70 kalır. Banko dışı hedef oranlı kuponda sert taban
kalibre P ≥ 0,60, tercih P ≥ 0,65 (Ramazan, 29 Kas 2026). Tabanla hedefe ulaşılamazsa
kupon kurulmaz; daha düşük hedef veya daha geniş zaman penceresi önerilir.
"""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence
from typing import Any

from quantfoot.markets.market_diagnosis import classify_family

# Banko dışı hedef oranlı kupon (KURALLAR.md). Banko eşiği MIN_CALIBRATED_P = 0,70 ayrıdır.
TARGET_ODDS_HARD_MIN_P = 0.60
TARGET_ODDS_PREFER_MIN_P = 0.65
SABAH_DERS = ("29 Kas sabah dersi: Ev İY 0.5 Alt (~%55) ve Iwaki Ev 1.5 Alt (~%53) yattı; "
              "kalibre P < %60 bacak hedef oranlı kupona girmez.")


# Sözleşme (29 Kas düzeltmesi): ``best_fn(pools, target, *, max_legs=..., min_legs=...)`` — yani
# ``nesine_kupon.best_coupon`` imzası ``(pools, target, max_legs, min_legs=1)`` ile birebir. Eskiden burada
# konumsal ``(pools, target, min_legs, max_legs)`` çağrılıyordu; ``best_coupon`` doğrudan verilince en çok
# bacak = min_legs (ör. 2) okunuyor ve 20 hedefi "ULAŞILAMADI" dönüyordu. Artık yalnız anahtar sözcükle çağrılır.
BestFn = Callable[..., dict | None]


def _call_best(best_fn: BestFn, pools: list[list[dict]], target: float, min_legs: int, max_legs: int) -> dict | None:
    """best_fn'i anahtar sözcükle çağır ve dönen kuponun bacak sayısını [min_legs, max_legs] içinde doğrula."""
    coupon = best_fn(pools, target, max_legs=max_legs, min_legs=min_legs)
    if coupon is not None:
        n = len(coupon.get("legs") or [])
        if not (min_legs <= n <= max_legs):
            raise ValueError(f"best_fn {n} bacaklı kupon döndürdü; beklenen {min_legs}–{max_legs} "
                             "(argüman sırası/sözleşme hatası: best_fn(pools, target, max_legs=, min_legs=))")
    return coupon


def filter_pools(pools: Sequence[Sequence[dict]], min_p: float) -> list[list[dict]]:
    """Her maç havuzunda kalibre P'si eşiğin altındaki bacakları çıkarır; boş maç düşer."""
    out: list[list[dict]] = []
    for pool in pools:
        keep = [leg for leg in pool if float(leg.get("p") or 0) + 1e-12 >= min_p]
        if keep:
            out.append(keep)
    return out


def family_diversity(pools: Sequence[Sequence[dict]], legs: Sequence[dict]) -> list[dict[str, Any]]:
    """Seçilen her bacak için o maçta değerlendirilen izinli ailelerin en iyi P'si."""
    by_code = {int(p[0]["code"]): list(p) for p in pools if p}
    rows = []
    for leg in legs:
        code = int(leg["code"])
        considered: dict[str, dict[str, Any]] = {}
        for cand in by_code.get(code, []):
            fam = classify_family(cand.get("name") or cand.get("secim_adi") or "")
            rec = considered.get(fam)
            if rec is None or cand["p"] > rec["p"] + 1e-12:
                considered[fam] = {"aile": fam, "secim": cand.get("name") or cand.get("selection"),
                                   "p": cand["p"], "oran": cand.get("odds")}
        chosen_fam = classify_family(leg.get("name") or leg.get("secim_adi") or "")
        rows.append({
            "mac": leg.get("match") or f"{leg.get('home', '')} - {leg.get('away', '')}",
            "secim": leg.get("name") or leg.get("selection"),
            "aile": chosen_fam,
            "p": leg.get("p"),
            "oran": leg.get("odds"),
            "degerlendirilen": sorted(considered.values(), key=lambda x: -x["p"]),
        })
    return rows


def diversity_markdown(rows: list[dict[str, Any]]) -> list[str]:
    if not rows:
        return []
    lines = ["**Pazar çeşitliliği** (her maçta izinli bütün fiyatlı aileler yarıştı; varsayılan Alt/Üst yok):", ""]
    for r in rows:
        bits = [f"{d['aile']}: {d['secim']} P=%{100 * d['p']:.1f} @ {d['oran']:.2f}" for d in r["degerlendirilen"]]
        lines.append(f"- **{r['mac']}** — seçilen: {r['secim']} ({r['aile']}, P=%{100 * r['p']:.1f}). "
                     f"Değerlendirilen: {'; '.join(bits) if bits else '—'}")
    lines.append("")
    return lines


def compare_leg_counts(pools: list[list[dict]], target: float, counts: Sequence[int], best_fn: BestFn) -> list[dict]:
    """Tam bacak sayıları için hedefe ulaşan en yüksek P'li kuponlar."""
    out = []
    for n in counts:
        if n < 1:
            continue
        c = _call_best(best_fn, pools, target, n, n)
        if c is None:
            out.append({"bacak": n, "kuruldu": False, "oran": None, "p": None})
        else:
            out.append({"bacak": n, "kuruldu": True, "oran": c["nesine_odds"], "p": c["probability"], "kupon": c})
    return out


def comparison_markdown(rows: list[dict]) -> list[str]:
    if not rows:
        return []
    lines = ["**Bacak sayısı karşılaştırması** (aynı hedef, birleşik tutma olasılığı):", "",
             "| Bacak | Kuruldu | Toplam oran | Toplam P |", "|---|---|---|---|"]
    for r in rows:
        if not r["kuruldu"]:
            lines.append(f"| {r['bacak']} | hayır | — | — |")
        else:
            lines.append(f"| {r['bacak']} | evet | {r['oran']:.2f} | %{100 * r['p']:.1f} |")
    lines.append("")
    return lines


def unreachable_message(target: float, hard_p: float, max_legs: int) -> str:
    return (
        f"⚠ HEDEF ULAŞILAMADI: {target:g} oran, bacak başına kalibre P ≥ %{100 * hard_p:.0f} "
        f"ve en çok {max_legs} bacakla kurulamadı. Kupon yazılmadı (kural gevşetilmedi). "
        f"Daha düşük bir hedef dene ya da daha geniş bir zaman penceresindeki maçları dahil et. {SABAH_DERS}"
    )


def plan_target_coupon(
    pools: list[list[dict]],
    target: float,
    min_legs: int,
    max_legs: int,
    *,
    exact: bool,
    banko: bool,
    best_fn: BestFn,
    hard_p: float = TARGET_ODDS_HARD_MIN_P,
    prefer_p: float = TARGET_ODDS_PREFER_MIN_P,
    banko_p: float = 0.70,
) -> dict[str, Any]:
    """Eniyileyici planı. ``unreachable=True`` ise kupon kurulmaz."""
    min_legs = max(int(min_legs), 1)
    max_legs = max(int(max_legs), min_legs)
    if exact:
        min_legs = max_legs = max(min_legs, max_legs) if min_legs == max_legs else max_legs
        # caller already set min=max for exact
    floors = [banko_p] if banko else [prefer_p, hard_p]
    used_floor = None
    coupon = None
    note = ""
    work = pools
    for fl in floors:
        work = filter_pools(pools, fl)
        coupon = _call_best(best_fn, work, target, min_legs, max_legs)
        if coupon is not None:
            used_floor = fl
            if not banko and fl < prefer_p - 1e-12:
                note = (f"Tercih eşiği P ≥ %{100 * prefer_p:.0f} ile hedefe ulaşılamadı; "
                        f"sert taban P ≥ %{100 * fl:.0f} kullanıldı. {SABAH_DERS}")
            break
    if coupon is None:
        return {"unreachable": True, "coupon": None, "used_floor": floors[-1], "warning": unreachable_message(target, floors[-1], max_legs),
                "alternatives": [], "diversity": [], "note": ""}

    if exact:
        lo, hi = max(1, min_legs - 1), max_legs + 1
        counts = [n for n in range(lo, hi + 1)]
    else:
        counts = list(range(min_legs, max_legs + 1))
    # karşılaştırmayı kullanılan tabanda yap
    alts = compare_leg_counts(work, target, counts, best_fn)
    div = family_diversity(work, coupon["legs"])
    warn = note
    # seçilen kuponda tabanın altına inmiş bacak olmamalı; yine de denetle
    weak = [leg for leg in coupon["legs"] if float(leg.get("p") or 0) + 1e-12 < (used_floor or hard_p)]
    if weak:
        return {"unreachable": True, "coupon": None, "used_floor": used_floor, "warning": unreachable_message(target, used_floor or hard_p, max_legs),
                "alternatives": alts, "diversity": div, "note": ""}
    return {"unreachable": False, "coupon": coupon, "used_floor": used_floor, "warning": warn,
            "alternatives": alts, "diversity": div, "note": note}
