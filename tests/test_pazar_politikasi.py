"""29 Kas (Ramazan t277u/t281u): çifte şans, 0.5 Alt, 1.5 Alt sistemden tamamen kalktı; pazar politikası; tekli liste."""

from __future__ import annotations

import csv
import importlib
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.coupons import pazar_politikasi as PP  # noqa: E402
from quantfoot.coupons.coupon_rules import hard_banned_reason, leg_decision  # noqa: E402

REMOVED = ["0.5 Alt", "1.5 Alt", "İY 0.5 Alt", "İY 1.5 Alt", "2Y 0.5 Alt", "2Y 1.5 Alt", "Ev 0.5 Alt", "Ev 1.5 Alt",
           "Dep 0.5 Alt", "Dep 1.5 Alt", "Ev İY 0.5 Alt", "Dep İY 1.5 Alt", "MS 1 & 1.5 Alt", "MS 2 & 1.5 Alt",
           "İY 1 & İY 1.5 Alt", "1.5 Alt & KG Yok", "ÇŞ 1X", "ÇŞ 12", "ÇŞ X2", "İY ÇŞ 1X", "İY ÇŞ X2", "İY ÇŞ 12",
           "Çifte Şans 1-X", "DEĞİL(MS 0)", "DEĞİL(MS 1)", "DEĞİL(MS 2)"]
KEPT = ["2.5 Alt", "3.5 Alt", "4.5 Alt", "11.5 Alt", "1.5 Üst", "0.5 Üst", "İY 0.5 Üst", "MS 1 & 1.5 Üst", "MS 1",
        "2Y KG Yok", "Korner 11.5 Alt", "Korner 7.5 Üst", "DEĞİL(Ev En Az Bir Yarıyı Kazanır)", "İY 2.5 Alt"]


@pytest.mark.parametrize("name", REMOVED)
def test_removed_everywhere(name):
    assert PP.user_removed_reason(name)
    assert hard_banned_reason(name)
    assert not leg_decision({"name": name, "p": 0.95, "odds": 1.30}).ok
    assert PP.policy_reason(name, 0.99, banko=False) and PP.policy_reason(name, 0.99, banko=True)


@pytest.mark.parametrize("name", KEPT)
def test_not_removed(name):
    assert PP.user_removed_reason(name) is None


def test_policy_file_rules():
    pol = json.loads((ROOT / "data" / "calibration" / "pazar_politikasi.json").read_text(encoding="utf-8"))
    sec = pol["secimler"]
    assert sec["3.5 Alt"]["banko_min_p"] >= 0.75 and sec["3.5 Alt"]["yalniz_olculen_lig"]
    for line in ("10.5", "11.5", "12.5", "13.5"):
        assert sec[f"Korner {line} Alt"]["banko_min_p"] is None  # korner Alt banko'dan çıktı
    for name, e in sec.items():
        if PP.user_removed_reason(name):
            assert e["banko_min_p"] is None and e["hedef_min_p"] is None
        for k in ("banko_min_p", "hedef_min_p"):
            assert e[k] is None or (k == "banko_min_p" and e[k] >= 0.70) or (k == "hedef_min_p" and e[k] >= 0.60)
    # politika yalnız sıkılaştırır
    assert PP.policy_reason("3.5 Alt", 0.72, "İngiltere Premier Lig", banko=True)
    assert PP.policy_reason("Korner 11.5 Alt", 0.85, banko=True)
    assert PP.policy_reason("Bilinmeyen Pazar 9", 0.80, banko=True) is None


def _write(path, cols, rows):
    with path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in cols})


def test_validator_exit_1_on_removed_main_pick(tmp_path):
    mod = importlib.import_module("ai_cikti_dogrula")
    _write(tmp_path / "mac_tahminleri.csv", mod.MATCH_COLS,
           [{"mac": "A - B", "ana_secim_pazar": "Çifte Şans", "ana_secim": "1X", "secim_adi": "ÇŞ 1X"}])
    rep = mod.validate_dir(tmp_path)
    assert not rep["ok"] and any("kaldırılan pazar" in e for e in rep["hatalar"])
    _write(tmp_path / "mac_tahminleri.csv", mod.MATCH_COLS,
           [{"mac": "A - B", "ana_secim_pazar": "İY Alt/Üst", "ana_secim": "Alt", "secim_adi": "İY 1.5 Alt"}])
    assert not mod.validate_dir(tmp_path)["ok"]


def test_validator_flags_removed_coupon_leg():
    mod = importlib.import_module("ai_cikti_dogrula")
    assert any("kaldırıldı" in x for x in mod.leg_rule_issues("1.5 Alt", 1.30, 0.80))
    assert any("kaldırıldı" in x or "çifte" in x for x in mod.leg_rule_issues("İY ÇŞ 1X", 1.30, 0.80))


def _leg(code, name, p, odds):
    return {"code": code, "match": f"T{code} - U{code}", "league": "L", "kickoff": "2026-11-29 20:00", "name": name,
            "p": p, "odds": odds}


def test_tekli_list_picks_highest_p_per_match_and_respects_bans():
    TL = importlib.import_module("tekli_liste")
    pools = [
        [_leg(1, "1.5 Alt", 0.95, 1.60), _leg(1, "ÇŞ 1X", 0.90, 1.55), _leg(1, "2.5 Üst", 0.66, 1.70),
         _leg(1, "MS 1 & 1.5 Üst", 0.71, 1.52)],
        [_leg(2, "MS 2", 0.80, 1.45), _leg(2, "3.5 Alt", 0.74, 1.50)],  # 1.45 < 1.50: MS 2 dışarıda
        [_leg(3, "MS 0", 0.90, 3.00), _leg(3, "KG Yok", 0.80, 1.60)],    # beraberlik + KG Yok yasak → maç düşer
        [_leg(4, "İY 0.5 Üst", 0.59, 1.55)],                           # P < 0,60 sert taban
    ]
    rows = TL.build_list(pools, 1.50, 5)
    assert [r["name"] for r in rows] == ["3.5 Alt", "MS 1 & 1.5 Üst"]
    assert rows[1]["alternatifler"][0]["name"] == "2.5 Üst"
    md = TL.to_markdown("2026-11-29", 1.50, rows, 5)
    assert "ÇŞ" not in md.split("| # |")[1] and "1.5 Alt" not in md.split("| # |")[1]
    assert TL.build_list(pools, 1.50, 1)[0]["name"] == "3.5 Alt"


def test_combo_probability_is_joint_not_product():
    from quantfoot.markets.goal_markets import goal_probability
    from quantfoot.markets.omni_markets import compute_omni_markets
    j = compute_omni_markets(1.7, 1.0, league="e0").joint
    ms1, o15, combo = (goal_probability(n, j) for n in ("MS 1", "1.5 Üst", "MS 1 & 1.5 Üst"))
    assert combo <= min(ms1, o15) + 1e-9
    assert abs(combo - ms1 * o15) > 0.005  # ortak skor dağılımından; bağımsız çarpım değil


def test_validator_applies_market_policy_to_banko_legs():
    mod = importlib.import_module("ai_cikti_dogrula")
    assert any("pazar politikası" in x for x in mod.leg_rule_issues("Korner 11.5 Alt", 1.30, 0.80))
    assert any("pazar politikası" in x for x in mod.leg_rule_issues("3.5 Alt", 1.30, 0.72))
    assert any("pazar politikası" in x for x in mod.leg_rule_issues("3.5 Alt", 1.30, 0.78))
    assert not any("pazar politikası" in x for x in mod.leg_rule_issues("3.5 Alt", 1.30, 0.78, league="İngiltere Premier Lig"))


# ---------------------------------------------------------------- 29 Kas t285: takım golü Üst açıldı
TEAM_OVER = ["Ev 0.5 Üst", "Ev 1.5 Üst", "Ev 2.5 Üst", "Dep 0.5 Üst", "Dep 1.5 Üst", "Dep 2.5 Üst"]
STILL_BANNED = ["Ev 2.5 Alt", "Dep 2.5 Alt", "Ev Gol Atar", "Dep Gol Atamaz", "Ev İY 0.5 Üst", "Dep İY 0.5 Üst",
                "MS 1 & Ev 1.5 Üst", "KG Var", "KG Yok", "DEĞİL(Ev İki Yarıda Gol)", "Ev İki Yarıda Gol",
                "İlk Gol Ev", "Hnd(-1) 1", "MS 0", "ÇŞ 1X", "Ev 1.5 Alt", "Dep 0.5 Alt"]


@pytest.mark.parametrize("name", TEAM_OVER)
def test_team_over_open_at_070(name):
    assert hard_banned_reason(name) is None
    assert leg_decision({"name": name, "p": 0.80, "odds": 1.40}).ok
    assert not leg_decision({"name": name, "p": 0.80, "odds": 1.85}).ok  # banko oran 1,20–1,80
    for banko in (True, False):
        assert PP.policy_reason(name, 0.69, banko=banko)  # her modda P ≥ 0,70
        assert PP.policy_reason(name, 0.80, banko=banko) is None


@pytest.mark.parametrize("name", STILL_BANNED)
def test_other_team_goal_and_bans_unchanged(name):
    from quantfoot.coupons.coupon_rules import is_draw_leg
    assert hard_banned_reason(name) or is_draw_leg(name) or not leg_decision({"name": name, "p": 0.95, "odds": 1.40}).ok


def test_team_over_policy_thresholds_and_closed_leagues():
    pol = json.loads((ROOT / "data" / "calibration" / "pazar_politikasi.json").read_text(encoding="utf-8"))["secimler"]
    for n in ("Ev 0.5 Üst", "Ev 1.5 Üst", "Dep 0.5 Üst", "Dep 1.5 Üst"):
        assert pol[n]["banko_min_p"] >= 0.70 and pol[n]["hedef_min_p"] >= 0.70
    assert "G1" in pol["Ev 1.5 Üst"]["kapali_ligler"]
    assert "Ev 2.5 Üst" not in pol and "Dep 2.5 Üst" not in pol  # az örnek: mevcut kural (P ≥ 0,70)
    assert PP.policy_reason("Ev 1.5 Üst", 0.80, "Yunanistan Süper Lig", banko=True)  # G1 kapalı
    assert PP.policy_reason("Ev 1.5 Üst", 0.80, "İngiltere Premier Lig", banko=True) is None


def test_validator_accepts_team_over_rejects_low_p():
    mod = importlib.import_module("ai_cikti_dogrula")
    assert mod.leg_rule_issues("Ev 1.5 Üst", 1.40, 0.78) == []
    assert mod.leg_rule_issues("Ev 1.5 Üst", 1.40, 0.66)
    assert mod.leg_rule_issues("Ev 2.5 Alt", 1.40, 0.80)



# ---------------------------------------------------------------- 29 Kas t287u: KG Var banko dışı P ≥ 0,60
def test_kg_var_open_outside_banko_only():
    from quantfoot.coupons.coupon_rules import mode_banned_reason
    assert mode_banned_reason("KG Var", banko=False) is None
    assert mode_banned_reason("KG Var", banko=True)
    assert not leg_decision({"name": "KG Var", "p": 0.90, "odds": 1.40}).ok  # banko yasak
    for n in ("KG Yok", "MS 1 & KG Var", "2.5 Üst & KG Var", "2Y KG Var", "İY KG Var", "MS 0", "ÇŞ 1X", "Hnd(-1) 1"):
        assert mode_banned_reason(n, banko=False), n
    assert PP.policy_reason("KG Var", 0.59, banko=False)
    assert PP.policy_reason("KG Var", 0.62, banko=False) is None
    mod = importlib.import_module("ai_cikti_dogrula")
    assert mod.leg_rule_issues("KG Var", 1.50, 0.80)  # banko doğrulayıcısı: yasak


def test_tekli_list_allows_kg_var():
    TL = importlib.import_module("tekli_liste")
    rows = TL.build_list([[_leg(7, "KG Var", 0.64, 1.60), _leg(7, "2.5 Üst", 0.61, 1.65)]], 1.50, 3)
    assert rows[0]["name"] == "KG Var"


def test_banko_guard_lets_direct_team_over_through_at_070():
    from quantfoot.strategy import kupon_modu as KM
    leg = {"name": "Ev 1.5 Üst", "p": 0.71, "odds": 1.50, "market": "Ev Alt/Üst", "selection": "1.5 Üst", "direct": True}
    assert KM.leg_mode_ok(leg, "banko")
    assert not KM.leg_mode_ok({**leg, "direct": False}, "banko")  # banko'da yalnız doğrudan fiyatla (21 Kas kuralı)
