"""Hedef oranlı kupon eniyileyicisi: P tabanı, bacak sayısı, aile çeşitliliği, ulaşılamazsa kurmama."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

from quantfoot.coupons.target_optimizer import (
    TARGET_ODDS_HARD_MIN_P,
    TARGET_ODDS_PREFER_MIN_P,
    comparison_markdown,
    diversity_markdown,
    family_diversity,
    filter_pools,
    plan_target_coupon,
    unreachable_message,
)
from quantfoot.settings import TARGET_ODDS_HARD_MIN_P as S_HARD
import nesine_kupon as NK  # noqa: E402


def _leg(code, name, p, odds, home="A", away="B", market=None):
    market = market or name.split()[0]
    return {"code": code, "name": name, "selection": name, "market": market, "p": p, "p_low": p,
            "odds": odds, "mbs": 1, "kickoff": "2026-11-29 18:00",
            "match": f"{home} - {away}", "home": home, "away": away, "ev": p * odds - 1}


def _best(pools, target, *, max_legs, min_legs=1):
    return NK.best_coupon(pools, target, max_legs, min_legs)


def test_constants_match_settings_and_kurallar():
    assert TARGET_ODDS_HARD_MIN_P == 0.60 == S_HARD
    assert TARGET_ODDS_PREFER_MIN_P == 0.65
    txt = (ROOT / "KURALLAR.md").read_text(encoding="utf-8")
    assert "P ≥ 0,60" in txt and "P ≥ 0,65" in txt and "P ≥ 0,70" in txt
    assert "Banko kuponun P ≥ 0,70 kuralı değişmez" in txt


def test_filter_pools_drops_below_floor():
    pools = [[_leg(1, "MS 1", 0.72, 1.30), _leg(1, "İY 0.5 Alt", 0.55, 1.40)],
             [_leg(2, "MS 2", 0.53, 1.50)]]
    kept = filter_pools(pools, 0.60)
    assert len(kept) == 1 and [x["name"] for x in kept[0]] == ["MS 1"]


def test_optimizer_picks_highest_p_not_default_ou_and_reports_families():
    # aynı maç: MS 1 P=0.78 daha iyi; 2.5 Alt P=0.70 — varsayılan Alt/Üst olmamalı
    pools = [
        [_leg(1, "2.5 Alt", 0.70, 1.40, market="AÜ"), _leg(1, "MS 1", 0.78, 1.35, market="MS"),
         _leg(1, "Korner 9.5 Alt", 0.66, 1.45, market="Korner")],
        [_leg(2, "MS 2", 0.74, 1.40, market="MS"), _leg(2, "2.5 Üst", 0.62, 1.55, market="AÜ")],
        [_leg(3, "İY 0.5 Üst", 0.71, 1.33, market="İY"), _leg(3, "MS 1", 0.68, 1.50, market="MS")],
        [_leg(4, "2Y KG Yok", 0.73, 1.36, market="2YKG")],
        [_leg(5, "MS 1", 0.76, 1.32, market="MS")],
    ]
    # 1.35*1.40*1.33*1.36*1.32 ≈ 4.52; hedef 3.0 rahat
    plan = plan_target_coupon(pools, 3.0, 5, 5, exact=True, banko=False, best_fn=_best)
    assert not plan["unreachable"] and plan["coupon"] is not None
    names = [leg["name"] for leg in plan["coupon"]["legs"]]
    assert "MS 1" in names  # maç 1'de Alt/Üst yerine daha yüksek P
    assert "2.5 Alt" not in names
    assert plan["used_floor"] == pytest.approx(0.65)
    div = family_diversity(filter_pools(pools, 0.65), plan["coupon"]["legs"])
    row1 = next(r for r in div if r["secim"] in names and "A - B" in r["mac"])
    aileler = {d["aile"] for d in div[0]["degerlendirilen"]}
    assert len(div[0]["degerlendirilen"]) >= 2  # birden fazla aile yarıştı
    md = "\n".join(diversity_markdown(div))
    assert "değerlendirilen" in md.lower() and "varsayılan alt/üst yok" in md.lower()


def test_exact_five_legs_compares_neighbors_and_prints_total_p():
    pools = [[_leg(i, "MS 1", 0.72, 1.40, home=f"E{i}", away=f"D{i}")] for i in range(6)]
    plan = plan_target_coupon(pools, 5.0, 5, 5, exact=True, banko=False, best_fn=_best)
    # 1.40^5 ≈ 5.38, 1.40^4 ≈ 3.84 < 5 → 4 bacak hedefe yetmez, 5 ve 6 yeter
    assert plan["coupon"] is not None and len(plan["coupon"]["legs"]) == 5
    by_n = {r["bacak"]: r for r in plan["alternatives"]}
    assert 4 in by_n and 5 in by_n and 6 in by_n
    assert by_n[4]["kuruldu"] is False
    assert by_n[5]["kuruldu"] is True and by_n[5]["p"] == pytest.approx(0.72 ** 5, rel=1e-9)
    text = "\n".join(comparison_markdown(plan["alternatives"]))
    assert "Toplam P" in text and "5" in text


def test_hard_floor_blocks_sub_060_and_does_not_build_if_unreachable():
    # yalnız P=0.55 bacaklarla hedefe ulaşılırdı; taban 0.60 ile kurulmamalı
    pools = [[_leg(i, "İY 0.5 Alt", 0.55, 1.80, home=f"E{i}", away=f"D{i}")] for i in range(5)]
    plan = plan_target_coupon(pools, 8.0, 5, 5, exact=True, banko=False, best_fn=_best)
    assert plan["unreachable"] is True and plan["coupon"] is None
    assert "%60" in plan["warning"] and "yazılmadı" in plan["warning"]
    assert "daha geniş" in plan["warning"].lower() or "zaman penceresi" in plan["warning"]
    assert "İY 0.5 Alt" in plan["warning"] or "55" in plan["warning"] or "sabah" in plan["warning"].lower()


def test_prefer_065_then_fallback_to_060():
    # 0.65 ile 3 bacak 1.3^3=2.197 < 3 hedef; 0.62 x 1.5 üçlü 3.375 ≥ 3
    high = [_leg(i, "MS 1", 0.70, 1.20, home=f"H{i}", away=f"Y{i}") for i in range(2)]  # 1.20^2 < 3
    mid = [_leg(10 + i, "MS 2", 0.62, 1.50, home=f"M{i}", away=f"Z{i}") for i in range(4)]
    pools = [[x] for x in high + mid]
    plan = plan_target_coupon(pools, 3.0, 3, 3, exact=True, banko=False, best_fn=_best)
    assert not plan["unreachable"]
    assert plan["used_floor"] == pytest.approx(0.60)
    assert all(leg["p"] + 1e-12 >= 0.60 for leg in plan["coupon"]["legs"])
    assert "sert taban" in plan["warning"]


def test_banko_stays_at_070_and_rejects_065():
    pools = [[_leg(i, "MS 1", 0.66, 1.50, home=f"E{i}", away=f"D{i}")] for i in range(5)]
    plan = plan_target_coupon(pools, 3.0, 2, 5, exact=False, banko=True, best_fn=_best, banko_p=0.70)
    assert plan["unreachable"] is True and plan["coupon"] is None
    # 0.72 banko geçer
    pools = [[_leg(i, "MS 1", 0.72, 1.50, home=f"E{i}", away=f"D{i}")] for i in range(5)]
    plan = plan_target_coupon(pools, 3.0, 2, 5, exact=False, banko=True, best_fn=_best, banko_p=0.70)
    assert not plan["unreachable"] and plan["used_floor"] == pytest.approx(0.70)


def test_nesine_cli_flags_and_kupon_kur_pass_through():
    import argparse
    import kupon_kur as KK
    src = Path(NK.__file__).read_text(encoding="utf-8") if hasattr(NK, "__file__") else (ROOT / "scripts" / "nesine_kupon.py").read_text()
    assert "--bacak" in src and "--en-fazla-bacak" in src
    ksrc = (ROOT / "scripts" / "kupon_kur.py").read_text(encoding="utf-8")
    assert "--bacak" in ksrc and "--en-fazla-bacak" in ksrc
    # kupon_kur help includes the flags
    ap_src = ksrc
    assert "nesine_kupon --bacak" in ap_src or "--bacak" in ap_src
