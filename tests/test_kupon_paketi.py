from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import gunluk_tahmin as daily
import kupon_paketi as pack
import nesine_kupon as engine
from kupon_dosyalari import meets_total, recorded_floor_violations


@pytest.mark.parametrize(("family", "yes", "no"), [
    ("iyx", "İY 0", "MS X"),
    ("msx", "MS X", "İY 0"),
    ("iki_yari_kg", "İki Yarıda KG Var", "KG Var"),
    ("yuksek_gol", "3.5 Üst", "İY 1.5 Üst"),
    ("iyms_donus", "İY/MS 1/2", "İY/MS 2/2"),
    ("iyms_devam", "İY/MS 0/2", "İY/MS 0/0"),
])
def test_exact_market_families(family, yes, no):
    assert engine.in_family(yes, family)
    assert not engine.in_family(no, family)


def test_odds_threshold_is_strict_and_not_rounded():
    assert not meets_total([1.50, 1.20], 1.80, True)
    assert meets_total([1.49, 1.21], 1.80, True)
    assert meets_total([1.50, 1.20], 1.80)
    assert recorded_floor_violations({"target": 1.80, "strict_target": True}, 1.8, [1.50, 1.20])


def leg(code, odds=1.25, p=.82, goals=2.5):
    return {"code": code, "key": "1", "name": "MS 1", "odds": odds, "p": p, "mbs": 1,
            "kickoff": f"2026-12-06 1{code}:00", "match": f"A{code} - B{code}",
            "mu_home": goals - 1, "mu_away": 1.0}


def test_solver_continues_past_equal_total():
    pools = [[leg(1, 1.2, .9)], [leg(2, 1.5, .9)], [leg(3, 1.51, .8)]]
    result = engine.best_coupon(pools, 1.8, 2, 2, strict_target=True)
    assert {x["code"] for x in result["legs"]} == {1, 3}


def test_highest_goals_uses_best_feasible_group():
    pools = [[leg(1, 1.2, goals=5)], [leg(2, 1.2, goals=4)], [leg(3, 1.4, goals=3)],
             [leg(4, 2.0, goals=2)]]
    c = engine.highest_goal_coupon(pools, lambda rows: engine.best_coupon(rows, 1.6, 2, 2))
    assert 3 in {row["code"] for row in c["legs"]}
    assert 4 not in {row["code"] for row in c["legs"]}


def test_default_daily_command_and_legacy_explicit_target(capsys):
    assert daily.main(["--kuru", "--ai", "chatgbttahmin", "--tarih", "2026-12-06", "--yalniz", "kupon"]) == 0
    out = capsys.readouterr().out
    assert out.count("--adet-kupon 2") == 3 and out.count("--adet-kupon 1") == 6
    assert out.count("--hedef-ustu") == 3 and "kupon, denetim" in out
    assert out.count("--bacak 5") == 3 and out.count("--min-olasilik 0.6") == 3
    assert all(f"--min-oran {q}" in out for q in ("1.21", "1.51", "1.81"))
    assert daily.main(["--kuru", "--ai", "chatgbttahmin", "--tarih", "2026-12-06",
                       "--yalniz", "kupon", "--hedef", "2.5"]) == 0
    assert "--hedef 2.5" in capsys.readouterr().out


def test_package_reports_all_12_and_only_unique_valid_coupons(tmp_path):
    coupon = engine._summary([leg(i) for i in range(1, 6)])
    packets = [("first", {"mode": "banko", "family": "karma", "strict_target": True,
                          "target": 1.20, "coupons": [coupon, coupon]})]
    pack.write_package(tmp_path, "2026-12-06", packets, None)
    report = (tmp_path / "kupon_paketi.md").read_text(encoding="utf-8")
    assert report.count("## ") == 12 and report.count("**Onaylı kupon yok:**") == 11
    assert report.count("(first.md)") == 1


@pytest.mark.parametrize("threshold", [1.20, 1.50, 1.80])
def test_ordinary_odds_and_probability_are_per_leg(threshold):
    assert pack.ordinary_leg_ok(threshold + .01, .60, threshold)
    assert not pack.ordinary_leg_ok(threshold, .90, threshold)
    assert not pack.ordinary_leg_ok(threshold + .01, .599999, threshold)
    assert not pack.ordinary_leg_ok(threshold + .01, None, threshold)


def test_package_cannot_fill_ordinary_slot_with_short_or_below_floor_coupon(tmp_path):
    valid = [leg(i, odds=1.55) for i in range(1, 6)]
    bad = [
        engine._summary(valid[:4]),
        engine._summary([*valid[:4], leg(5, odds=1.50)]),
        engine._summary([*valid[:4], leg(5, odds=1.55, p=.59)]),
    ]
    payload = {"mode": "banko", "family": "karma", "strict_target": True,
               "target": 1.50, "coupons": bad}
    pack.write_package(tmp_path, "2026-12-06", [("bad", payload)], None)
    report = (tmp_path / "kupon_paketi.md").read_text(encoding="utf-8")
    assert "(bad.md)" not in report
    assert report.count("**Onaylı kupon yok:**") == 12


@pytest.mark.parametrize("ai", ["claudetahmin", "geminitahmin", "antigravitytahmin", "chatgbttahmin", "grokbottahmin"])
def test_every_profile_uses_same_normal_and_special_commands(ai, capsys):
    assert daily.main(["--kuru", "--ai", ai, "--tarih", "2026-12-06", "--yalniz", "kupon"]) == 0
    out = capsys.readouterr().out
    assert out.count("--min-olasilik 0.6") == 3
    assert "--aile iyms_donus" in out and "--aile iki_yari_kg" in out


def test_exact_score_research_keeps_low_probability_and_excludes_started():
    from kupon_adaylari import exact_score_candidates

    snapshot = {"matches": [{"code": 1, "kickoff": "17.00", "score_dist": {"ft": {"0-0": .12, "1-0": .19}}},
                            {"code": 2, "kickoff": "12.00", "score_dist": {"ft": {"1-0": .99}}}]}
    scope = [{"kod": "1", "durum": "maç önü", "mac": "A - B"},
             {"kod": "2", "durum": "başlama saati geçti; maç önü dışı", "mac": "C - D"}]
    rows = [{"code": c, "direct": True, "flags": []} for c in ("1", "2")]
    assert exact_score_candidates(snapshot, scope, rows) == [(.19, "17.00", "A - B", "1-0")]


def test_failed_audit_report_has_12_passes_and_no_old_coupon(tmp_path):
    pack.write_package(tmp_path, "2026-12-06", [], "Canlı fiyat denetimi geçilmedi.")
    report = (tmp_path / "kupon_paketi.md").read_text(encoding="utf-8")
    assert report.count("Canlı fiyat denetimi geçilmedi.") == 12
