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
        [_leg(3, "MS 0", 0.90, 3.00), _leg(3, "KG Var", 0.80, 1.60)],    # beraberlik + KG yasak → maç düşer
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
    assert not any("pazar politikası" in x for x in mod.leg_rule_issues("3.5 Alt", 1.30, 0.78))
