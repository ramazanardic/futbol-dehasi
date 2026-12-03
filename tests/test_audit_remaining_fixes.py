"""Regression tests for v28 deep-audit repairs."""

from __future__ import annotations

import ast
import importlib
import json
from pathlib import Path
import subprocess
import sys

import numpy as np
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))


def test_k08_script_isolation_and_required_rows(monkeypatch, tmp_path):
    mwa = importlib.import_module("mac_web_arastirma")
    ai_dir = tmp_path / "antigravitytahmin"
    day_dir = ai_dir / "2026-12-03"
    day_dir.mkdir(parents=True)
    target = day_dir / "nesine_global.json"
    target.write_text('{"matches": []}', encoding="utf-8")

    # Isolated rival folder should never be returned even if present
    rival = tmp_path / "claudetahmin" / "2026-12-03"
    rival.mkdir(parents=True)
    (rival / "nesine_global.json").write_text('{"matches": []}', encoding="utf-8")

    monkeypatch.setattr(mwa, "ai_area", lambda _root: ai_dir)
    assert mwa._find("2026-12-03") == target

    # Required --rows without hardcoded grokbottahmin path
    for mod_name in ("gfi_etki_olcumu", "arsiv_oncul_olcumu"):
        r = subprocess.run(
            [sys.executable, str(SCRIPTS / f"{mod_name}.py")],
            capture_output=True,
            text=True,
            check=False,
        )
        assert r.returncode != 0


def test_k17_corner_calibration_and_policy_95_closed():
    cal = json.loads((ROOT / "data" / "calibration" / "korner_kalibrasyon.json").read_text(encoding="utf-8"))
    gecerli = set(cal.get("gecerli") or [])
    elenen = set(cal.get("elenen") or [])
    for line in ("10.5", "11.5", "12.5", "13.5"):
        sel = f"Korner {line} Alt"
        assert sel not in gecerli
        assert sel in elenen

    pol = json.loads((ROOT / "data" / "calibration" / "pazar_politikasi.json").read_text(encoding="utf-8"))
    secimler = pol.get("secimler") or {}
    for side in ("Üst", "Alt"):
        entry = secimler.get(f"Korner 9.5 {side}")
        assert entry is not None
        assert entry["banko_min_p"] is None
        assert entry["hedef_min_p"] is None


def test_o26_pazar_politikasi_mtime_invalidation_and_comma_normalization(tmp_path):
    from quantfoot.coupons import pazar_politikasi as pp

    p = tmp_path / "pol.json"
    p.write_text(json.dumps({"secimler": {"3.5 Alt": {"banko_min_p": 0.75}}}), encoding="utf-8")
    first = pp.load_policy(p)
    assert first["secimler"]["3.5 Alt"]["banko_min_p"] == 0.75

    # Rewrite with changed threshold and ensure mtime invalidates cache
    import os
    st = p.stat()
    p.write_text(json.dumps({"secimler": {"3.5 Alt": {"banko_min_p": 0.80}}}), encoding="utf-8")
    os.utime(p, ns=(st.st_atime_ns, st.st_mtime_ns + 5_000_000))
    second = pp.load_policy(p)
    assert second["secimler"]["3.5 Alt"]["banko_min_p"] == 0.80

    assert pp.user_removed_reason("0,5 Alt") is not None
    assert pp.user_removed_reason("1,5 Alt") is not None


def test_y18_y19_o15_turkish_normalization_and_club_coords():
    from quantfoot.data.weather import resolve_coords
    from quantfoot.markets.club_half_dna import normalize_club_name
    from quantfoot.markets.player_props import _lookup_coords
    from quantfoot.markets.squad_scouting import _pos_group, _team_matches_token

    assert normalize_club_name("İSTANBULSPOR") == "istanbulspor"
    assert resolve_coords("Türkiye Süper Ligi") is not None
    assert resolve_coords("", "İstanbul") is not None
    assert _pos_group("DM") == "M"
    assert _team_matches_token("fc internazionale milano", "inter") is True
    assert _team_matches_token("sc internacional", "inter") is False
    assert _lookup_coords("SC Internacional") is None
    assert _lookup_coords("Sporting Kansas City") is None
    assert _lookup_coords("Paris Saint-Germain") is not None


def test_y22_y23_diagnosis_and_goal_tail_fit():
    from quantfoot.markets.goal_tail_fit import devig2, fit_market
    from quantfoot.markets.market_diagnosis import diagnose_selection, parse_steam_pp, rank_macro_coherent_scores

    assert parse_steam_pp({"flags": ["piyasa 1.5p gol; steam +4.5p"]}) == pytest.approx(4.5)
    assert parse_steam_pp({"flags": ["maçta 5.0p gol var"]}) == pytest.approx(0.0)

    ranked = rank_macro_coherent_scores(
        {"1-0": 0.14, "2-0": 0.10, "1-1": 0.11, "2-1": 0.09, "0-0": 0.08},
        f1x2=(0.60, 0.25, 0.15),
        mu_home=1.7,
        mu_away=0.7,
    )
    order = [r[0] for r in ranked]
    assert len(order) == 5
    assert order.index("2-0") < order.index("1-1")

    d_first = diagnose_selection("İlk Gol Yok", 0.72, {"mu_home": 0.2, "mu_away": 0.2}, for_coupon=True)
    assert d_first.ok is True

    d_hnd = diagnose_selection("Hnd(+2) 1", 0.78, {"mu_home": 1.1, "mu_away": 1.4, "away_gk1_out": True}, for_coupon=True)
    assert d_hnd.ok is True

    p = devig2((1.05, 11.0))
    assert 0.90 < p < 1.0
    fit = fit_market({"1.5": [1.22, 4.20], "2.5": [1.75, 2.15], "3.5": [2.85, 1.42]})
    assert fit is not None and fit["rmse"] >= 0.0 and np.isfinite(fit["rmse"])


def test_o01_weibull_large_lambda_and_small_shape():
    from quantfoot.models.weibull_copula import weibull_count_pmf

    pmf_pois = weibull_count_pmf(7.0, shape_c=1.0, max_n=8)
    assert np.all(np.isfinite(pmf_pois))
    assert pmf_pois.sum() == pytest.approx(1.0, abs=1e-9)
    # Exact truncated Poisson(7) over 0..8 has mean ~5.748 (not 7.653 from clamping bug)
    assert 5.5 < float((pmf_pois * np.arange(9)).sum()) < 6.0

    pmf_small_c = weibull_count_pmf(4.0, shape_c=0.5, max_n=8)
    assert np.all(np.isfinite(pmf_small_c))
    assert np.all(pmf_small_c >= 0.0)
    assert pmf_small_c.sum() == pytest.approx(1.0, abs=1e-9)


def test_o05_ratings_and_gas_offseason_and_one_goal_win():
    from quantfoot.models.gas_poisson import GASPoissonModel
    from quantfoot.models.ratings import CausalRatingEngine

    eng = CausalRatingEngine(elo_k=20.0, offseason_days=60, reversion_factor=0.80)
    t0 = pd.Timestamp("2025-05-01")
    eng.update("TeamA", "TeamB", 1, 0, 1.2, 0.8, 4, 3, 10, 8, t0, neutral=True)
    # Draw against equal 1500 gives 0 delta; 1-0 win must use mult >= 1.0 => delta == 10.0 exactly
    assert eng.get_elo("TeamA") == pytest.approx(1510.0)
    assert eng.get_elo("TeamB") == pytest.approx(1490.0)

    # Offseason reversion in pre-match getter when match_date is supplied
    t_next = pd.Timestamp("2025-08-15")
    assert eng.get_elo("TeamA", match_date=t_next) == pytest.approx(1508.0)

    gas = GASPoissonModel(offseason_days=60, offseason_reversion=0.80)
    gas.att["TeamA"] = 0.5
    gas.last_date["TeamA"] = t0
    lam_same, _ = gas.expected_goals("TeamA", "TeamB", match_date=pd.Timestamp("2025-05-10"))
    lam_off, _ = gas.expected_goals("TeamA", "TeamB", match_date=t_next)
    assert lam_off < lam_same


def test_o07_system_builder_fast_over_12_and_o09_parse_tl():
    from quantfoot.coupons.system_builder import SystemLeg, evaluate_system
    from quantfoot.evaluation.coupon_postmortem import parse_tl

    legs = [SystemLeg(match_id=str(i), match=f"H{i} - A{i}", name="2.5 Üst", odds=1.5 + 0.05 * i, p=0.68) for i in range(14)]
    ev = evaluate_system(legs, sizes=[12, 13, 14], stake_per_col=1.0)
    assert ev.max_payout > ev.total_cost > 0
    assert 0.0 <= ev.p_profit <= 1.0

    assert parse_tl("1.50") == pytest.approx(1.50)
    assert parse_tl("1.010,09 TL") == pytest.approx(1010.09)
    assert parse_tl("1.000 TL") == pytest.approx(1000.0)


def test_o10_o11_o12_o14_o16_o18_markets():
    from quantfoot.markets.consensus import check_synthetic_coherence
    from quantfoot.markets.families import bet_family
    from quantfoot.markets.goal_timing import GoalTimingModel
    from quantfoot.markets.korner_banko import nb_over, parse_selection
    from quantfoot.markets.market_calibration import _complement_key, calibrate_market_probability
    from quantfoot.markets.pricing import price_all_markets

    # O10 bidirectional complement + extra forwarding
    assert _complement_key("4.5 Alt") == "4.5 Üst"
    assert _complement_key("4.5 Üst") == "4.5 Alt"
    cal = {"markets": {"2.5 Üst": {"a": 0.0, "b": 1.0, "c": 0.5}}}
    p_base = calibrate_market_probability("2.5 Üst", 0.5, calibration=cal, extra=0.0)
    p_ext = calibrate_market_probability("2.5 Üst", 0.5, calibration=cal, extra=2.0)
    assert p_ext > p_base

    # O11 families
    assert bet_family("1. Yarı KG Var") == "Yarı KG"
    assert bet_family("1Y ve 2Y KG Var") == "Yarı KG"
    assert bet_family("2Y ÇŞ 10") == "2Y Sonucu"
    assert bet_family("DNB 1") == "Handikap"
    assert bet_family("Ev -0.25") == "Handikap"
    assert bet_family("Ev 1.5 Üst") == "Takım Golleri"

    # O12 no artificial 1.01 floor on losing synthetic DNB
    rep = check_synthetic_coherence((1.40, 3.00, 10.00))
    assert rep.synthetic_dnb_odds["DNB 1"] < 1.0

    # O14 no away_-0.00
    mat = np.ones((4, 4), dtype=float)
    ah_keys = price_all_markets(mat)["asian_handicap_fair_odds"]
    assert "away_+0.00" in ah_keys
    assert "away_-0.00" not in ah_keys

    # O16 comma parse & nb_over(0.0) finite 0.0
    assert parse_selection("Korner 9,5 Üst") == (9.5, "Üst")
    assert float(nb_over(0.0, 1.2, 8.5)[0]) == 0.0

    # O18 reversed goal-timing window
    j = np.zeros((3, 3, 3, 3), dtype=float)
    j[1, 0, 0, 1] = 0.5
    j[0, 0, 0, 0] = 0.5
    gtm = GoalTimingModel.from_joint(j)
    assert gtm.p_goal_between(60.0, 30.0) == 0.0


def test_o25_o29_o31_o32_o43_helpers(tmp_path):
    from quantfoot.data.arastirma_notu import empty_note, merge_patch

    # O25 deduplicates comma vs dot decision names
    note = empty_note("2026-12-03", "101", "A", "B", "2026-12-03T18:00:00+03:00", "E0")
    note["bacak_kararlari"] = [{"secim": "2,5 Üst", "karar": "uyari", "gerekce": "eski", "kaynak": "x"}]
    merged = merge_patch(note, {"bacak_kararlari": [{"secim": "2.5 Üst", "karar": "onay", "gerekce": "yeni"}]})
    assert len(merged["bacak_kararlari"]) == 1
    assert merged["bacak_kararlari"][0]["karar"] == "onay"

    # O29 bahis_aileleri markdown pipe/newline sanitization & offers without key
    ba = importlib.import_module("bahis_aileleri")
    md = ba.to_markdown(
        "2026-12-03",
        [({"kickoff": "2026-12-03 18:00", "match": "A | B", "league": "Lig\n1", "en_yuksek_5": []},
          [{"family": "MS", "suitable": [], "other": [{"label": "Seç|1\n2", "p": None, "odds": None, "reason": "yok"}]}])],
    )
    assert "A / B" in md
    assert "Seç/1 2" in md

    # O31 POSIX path in clubelo_izle
    ce = importlib.import_module("clubelo_izle")
    sub = ROOT / "data" / "global_odds" / "latest" / "clubelo.csv"
    st = ce.inspect(sub)
    assert "\\" not in st["path"]

    # O32 multi-word family coupon group
    kd = importlib.import_module("kupon_dosyalari")
    assert kd.coupon_group(Path("kupon_10x_cift_sanli_1420.json")) == ("10x", "cift_sanli")

    # O43 no duplicate keys in NESINE_TO_CODES AST
    tree = ast.parse((ROOT / "src" / "quantfoot" / "markets" / "league_halves.py").read_text(encoding="utf-8"))
    keys_found: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.AnnAssign) and getattr(node.target, "id", None) == "NESINE_TO_CODES":
            assert isinstance(node.value, ast.Dict)
            keys_found = [k.value for k in node.value.keys if isinstance(k, ast.Constant)]
            break
    assert keys_found
    assert len(keys_found) == len(set(keys_found))
