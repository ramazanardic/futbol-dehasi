"""4 Aralık: açık pazar aileleri, sayısal pazar eşikleri ve tekli liste."""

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

REOPENED = ["0.5 Alt", "1.5 Alt", "İY 0.5 Alt", "İY 1.5 Alt", "2Y 0.5 Alt", "2Y 1.5 Alt", "Ev 0.5 Alt", "Ev 1.5 Alt",
           "Dep 0.5 Alt", "Dep 1.5 Alt", "Ev İY 0.5 Alt", "Dep İY 1.5 Alt", "MS 1 & 1.5 Alt", "MS 2 & 1.5 Alt",
           "İY 1 & İY 1.5 Alt", "1.5 Alt & KG Yok", "ÇŞ 1X", "ÇŞ 12", "ÇŞ X2", "İY ÇŞ 1X", "İY ÇŞ X2", "İY ÇŞ 12",
           "Çifte Şans 1-X", "DEĞİL(MS 0)", "DEĞİL(MS 1)", "DEĞİL(MS 2)"]
KEPT = ["2.5 Alt", "3.5 Alt", "4.5 Alt", "11.5 Alt", "1.5 Üst", "0.5 Üst", "İY 0.5 Üst", "MS 1 & 1.5 Üst", "MS 1",
        "2Y KG Yok", "Korner 11.5 Alt", "Korner 7.5 Üst", "DEĞİL(Ev En Az Bir Yarıyı Kazanır)", "İY 2.5 Alt"]


@pytest.mark.parametrize("name", REOPENED)
def test_reopened_everywhere(name):
    assert PP.user_removed_reason(name) is None
    assert hard_banned_reason(name) is None
    assert leg_decision({"name": name, "p": 0.95, "odds": 1.30}).ok
    assert PP.policy_reason(name, 0.99, banko=False) is None
    assert PP.policy_reason(name, 0.99, banko=True) is None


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
    # politika yalnız sıkılaştırır; banko modu hedef eşiğinden daha gevşek olamaz
    assert PP.policy_reason("3.5 Alt", 0.72, "İngiltere Premier Lig", banko=True)
    assert PP.policy_reason("Korner 11.5 Alt", 0.85, banko=True) is None
    assert PP.policy_reason("Korner 12.5 Alt", 0.75, banko=True)
    assert PP.policy_reason("Korner 12.5 Alt", 0.85, banko=True) is None
    assert PP.policy_reason("Korner 13.5 Alt", 0.75, banko=True)
    assert PP.policy_reason("Bilinmeyen Pazar 9", 0.80, banko=True) is None


def test_combo_probability_is_joint_not_product():
    from quantfoot.markets.goal_markets import goal_probability
    from quantfoot.markets.omni_markets import compute_omni_markets
    j = compute_omni_markets(1.7, 1.0, league="e0").joint
    ms1, o15, combo = (goal_probability(n, j) for n in ("MS 1", "1.5 Üst", "MS 1 & 1.5 Üst"))
    assert combo <= min(ms1, o15) + 1e-9
    assert abs(combo - ms1 * o15) > 0.005  # ortak skor dağılımından; bağımsız çarpım değil


# ---------------------------------------------------------------- 29 Kas t285: takım golü Üst açıldı
TEAM_OVER = ["Ev 0.5 Üst", "Ev 1.5 Üst", "Ev 2.5 Üst", "Dep 0.5 Üst", "Dep 1.5 Üst", "Dep 2.5 Üst"]
REOPENED_TEAM_AND_OTHER_MARKETS = ["Ev 2.5 Alt", "Dep 2.5 Alt", "Ev Gol Atar", "Dep Gol Atamaz", "Ev İY 0.5 Üst", "Dep İY 0.5 Üst",
                "MS 1 & Ev 1.5 Üst", "KG Var", "KG Yok", "DEĞİL(Ev İki Yarıda Gol)", "Ev İki Yarıda Gol",
                "İlk Gol Ev", "Hnd(-1) 1", "MS 0", "ÇŞ 1X", "Ev 1.5 Alt", "Dep 0.5 Alt"]


@pytest.mark.parametrize("name", TEAM_OVER)
def test_team_over_open_at_070(name):
    assert hard_banned_reason(name) is None
    assert leg_decision({"name": name, "p": 0.80, "odds": 1.40}).ok
    assert leg_decision({"name": name, "p": 0.80, "odds": 2.40}).ok
    for banko in (True, False):
        assert PP.policy_reason(name, 0.69, banko=banko)  # her modda P ≥ 0,70
        assert PP.policy_reason(name, 0.80, banko=banko) is None


@pytest.mark.parametrize("name", REOPENED_TEAM_AND_OTHER_MARKETS)
def test_other_team_goal_and_markets_are_open(name):
    assert hard_banned_reason(name) is None
    assert leg_decision({"name": name, "p": .99, "odds": 1.40}).ok


def test_team_over_thresholds_survive_but_league_bans_do_not():
    pol = json.loads((ROOT / "data" / "calibration" / "pazar_politikasi.json").read_text(encoding="utf-8"))["secimler"]
    for n in ("Ev 0.5 Üst", "Ev 1.5 Üst", "Dep 0.5 Üst", "Dep 1.5 Üst"):
        assert pol[n]["banko_min_p"] >= 0.70 and pol[n]["hedef_min_p"] >= 0.70
    assert "G1" in pol["Ev 1.5 Üst"]["kapali_ligler"]
    assert "Ev 2.5 Üst" not in pol and "Dep 2.5 Üst" not in pol  # az örnek: mevcut kural (P ≥ 0,70)
    assert PP.policy_reason("Ev 1.5 Üst", 0.80, "Yunanistan Süper Lig", banko=True) is None
    assert PP.policy_reason("Ev 1.5 Üst", 0.80, "İngiltere Premier Lig", banko=True) is None


# ---------------------------------------------------------------- 29 Kas t287u: KG Var banko dışı P ≥ 0,60
def test_kg_var_open_in_both_modes():
    from quantfoot.coupons.coupon_rules import mode_banned_reason
    assert mode_banned_reason("KG Var", banko=False) is None
    assert mode_banned_reason("KG Var", banko=True) is None
    assert leg_decision({"name": "KG Var", "p": 0.90, "odds": 1.40}).ok
    for n in ("KG Yok", "MS 1 & KG Var", "2.5 Üst & KG Var", "2Y KG Var", "İY KG Var", "MS 0", "ÇŞ 1X", "Hnd(-1) 1"):
        assert mode_banned_reason(n, banko=False) is None, n
    assert PP.policy_reason("KG Var", 0.59, banko=False)
    assert PP.policy_reason("KG Var", 0.62, banko=False) is None


def test_banko_guard_lets_direct_team_over_through_at_070():
    from quantfoot.strategy import kupon_modu as KM
    leg = {"name": "Ev 1.5 Üst", "p": 0.71, "odds": 1.50, "market": "Ev Alt/Üst", "selection": "1.5 Üst", "direct": True}
    assert KM.leg_mode_ok(leg, "banko")
    assert not KM.leg_mode_ok({**leg, "direct": False}, "banko")  # banko'da yalnız doğrudan fiyatla (21 Kas kuralı)
