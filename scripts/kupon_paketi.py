"""The common 12-slot coupon package. Only audited publications fill slots."""
from __future__ import annotations

import math
from decimal import Decimal
from pathlib import Path

from quantfoot.settings import TARGET_ODDS_HARD_MIN_P
from quantfoot.paths import atomic_write_text
from kupon_dosyalari import meets_total


# family, odds threshold, per-leg ordinary tier, number of slots, visible label
PACKAGE = (
    ("karma", 1.20, True, 2, "Her tercih > 1,20"),
    ("karma", 1.50, True, 2, "Her tercih > 1,50"),
    ("karma", 1.80, True, 2, "Her tercih > 1,80"),
    ("iyx", 1.20, False, 1, "İlk yarı beraberlik"),
    ("msx", 1.20, False, 1, "Maç sonu beraberlik"),
    ("iki_yari_kg", 1.20, False, 1, "Her iki yarıda karşılıklı gol"),
    ("yuksek_gol", 1.20, False, 1, "En çok gol beklenen maçlar"),
    ("iyms_donus", 1.20, False, 1, "İY/MS 1/2 veya 2/1"),
    ("iyms_devam", 1.20, False, 1, "İY/MS 1/1, 2/2, 0/2 veya 0/1"),
)


def ordinary_leg_ok(odds, probability, threshold):
    """One strict Nesine price and an unrounded, calibrated probability."""
    return (isinstance(odds, (int, float)) and not isinstance(odds, bool) and math.isfinite(odds)
            and Decimal(str(odds)) > Decimal(str(threshold))
            and isinstance(probability, (int, float)) and not isinstance(probability, bool)
            and TARGET_ODDS_HARD_MIN_P <= probability <= 1.0)


def package_commands(python: str, builder: str, date: str) -> list[list[str]]:
    return [
        [python, builder, "--hedef", f"{target:g}", "--tarih", date, "--mod", "banko",
         *(["--bacak", "5", "--min-oran", f"{Decimal(str(target)) + Decimal('0.01'):.2f}"]
           if strict else ["--en-fazla-bacak", "5"]),
         "--adet-kupon", str(n), "--", "--aile", family,
         *(["--hedef-ustu", "--min-olasilik", str(TARGET_ODDS_HARD_MIN_P)] if strict else [])]
        for family, target, strict, n, _ in PACKAGE
    ]


def write_package(day: Path, date: str, packets: list[tuple[str, dict]], failure: str | None) -> None:
    """Report this run's 12 slots, never silently fill gaps from an older run."""
    from nesine_kupon import in_family

    lines = [f"# {date} | 12 kuponluk paket", "",
             "Yalnız bu çalıştırmada canlı denetimden geçen taslaklar. Ortak olasılık maçların bağımsızlığını varsayar.", "",
             "[Tüm türler için araştırma ve aday sıralaması](bahis_turu_adaylari.md)", ""]
    groups = {(p["family"], p["target"], p.get("strict_target", False)): (stem, p["coupons"])
              for stem, p in packets if p.get("mode") == "banko"}
    seen: set = set()
    for family, target, strict, count, label in PACKAGE:
        stem, coupons = groups.get((family, target, strict), ("", []))
        candidates = []
        for index, coupon in enumerate(coupons, 1):
            legs = coupon["legs"]
            ids = frozenset((str(leg["code"]), leg["key"]) for leg in legs)
            prices = [leg["odds"] for leg in legs]
            if (not 2 <= len(legs) <= 5 or len({code for code, _ in ids}) != len(legs)
                    or not all(in_family(leg["name"], family) for leg in legs)
                    or (strict and (len(legs) != 5 or not all(
                        ordinary_leg_ok(leg["odds"], leg.get("p"), target) for leg in legs)))
                    or not meets_total(prices, target, strict) or ids in seen):
                continue
            seen.add(ids)
            candidates.append((index, coupon, math.prod(prices)))
        for slot in range(count):
            lines.append(f"## {label}" + (f" ({slot + 1}/{count})" if count > 1 else ""))
            if slot >= len(candidates):
                reason = failure or ("Kalan seçimlerle ikinci ayrı kupon doğrulanmadı." if slot and candidates
                                     else ("Tam beş maç, tekil oran, olasılık ve mevcut banko kapılarından geçen kupon yok." if strict
                                           else "Bu sepet için araştırma, fiyat ve portföy kapılarından geçen kupon yok."))
                lines.extend([f"**Onaylı kupon yok:** {reason}", ""])
                continue
            index, coupon, total = candidates[slot]
            lines.extend([
                f"[Kupon {index} ve denetim ayrıntıları]({stem}.md)",
                f"Toplam oran {total:.4g} · ortak P %{coupon['probability'] * 100:.1f}"
                f" · beklenen getiri %{coupon['ev'] * 100:+.1f}.",
            ])
            for leg in coupon["legs"]:
                risk = (leg.get("arastirma") or {}).get("durum")
                risk_text = " · araştırma uyarısı" if risk == "uyari" else ""
                goal = (f" · model gol beklentisi {leg['mu_home'] + leg['mu_away']:.2f}"
                        if family == "yuksek_gol" else "")
                lines.append(f"- {leg['kickoff']} · {leg['match']} · {leg['name']}"
                             f" · {leg['odds']:.2f} · P %{leg['p'] * 100:.1f}{goal}{risk_text}")
            lines.append("")
    atomic_write_text(day / "kupon_paketi.md", "\n".join(lines) + "\n")
