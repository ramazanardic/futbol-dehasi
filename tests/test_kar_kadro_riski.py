"""5 Ara (Ramazan onayı): kâra göre seçim, sabah kadro riski, dar bant büzmesi, ağırlıklı eksik endeksi, iki ayak (ağ yok)."""

from __future__ import annotations

import datetime as dt
import importlib
import json
from pathlib import Path
import sys

import pytest

from quantfoot import settings as S
from quantfoot.coupons import coupon_rules as CR
from quantfoot.data import free_absences as FA
from quantfoot.data import iki_ayak as IA
from quantfoot.data.kadro_kontrol import (
    ABSENCE_INDEX_VETO,
    kadro_karar,
    sabah_kadro_riski,
    weighted_absence_index,
)

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))


def _sharp(*sels, **kw):
    return {"status": "fiyatlandı", "reference": "Pinnacle", "league": "İngiltere Premier Lig",
            "selections": [dict(market="P", selection="S", direct=True, **s) for s in sels], **kw}


def _rec(**kw):
    base = FA._empty_rec("T", "test")
    base.update(kw)
    return base


# ---------------------------------------------------------------- 1. kâra göre seçim
def test_value_floor_constant_is_a_tightening():
    assert S.VALUE_PICK_MIN_EV == -0.03
    assert S.VALUE_PICK_MIN_EV > -0.10  # eski türev tabanından sıkı


def test_best_pick_says_no_value_instead_of_picking_negative_ev():
    ga = importlib.import_module("gunluk_analiz")
    pick, why = ga.best_pick(_sharp(dict(name="MS 1", fair_prob=0.74, odds=1.25, ev=-0.075)))
    assert pick is None and why.startswith("uygun değer yok")
    pick, _ = ga.best_pick(_sharp(dict(name="MS 1", fair_prob=0.74, odds=1.36, ev=0.006)))
    assert pick is not None and pick["ev"] >= S.VALUE_PICK_MIN_EV


def test_shadow_pick_only_on_request_and_labelled():
    ga = importlib.import_module("gunluk_analiz")
    m = _sharp(dict(name="MS 1", fair_prob=0.74, odds=1.25, ev=-0.075),
               dict(name="2.5 Alt", fair_prob=0.66, odds=1.30, ev=-0.142))
    assert ga.best_pick(m)[0] is None  # varsayılan (kupon/bildirim) davranışı değişmez
    pick, why = ga.best_pick(m, shadow=True)
    assert pick["name"] == "MS 1" and pick["ev"] < S.VALUE_PICK_MIN_EV
    assert "değer bahsi değil" in why
    # P tabanının altındaki seçim gölge olarak da seçilmez
    assert ga.best_pick(_sharp(dict(name="MS 1", fair_prob=0.50, odds=1.80, ev=-0.10)), shadow=True)[0] is None


def test_shadow_pick_passes_confidence_gate_but_is_labelled(monkeypatch):
    ga = importlib.import_module("gunluk_analiz")
    monkeypatch.setattr(ga, "main_pick_floor", lambda m, note=None: (None, "düşük güven: kupona alınmaz"))
    m = _sharp(dict(name="MS 1", fair_prob=0.74, odds=1.25, ev=-0.075))
    assert ga.best_pick(m) == (None, "düşük güven: kupona alınmaz")  # kupon/bildirim yolu değişmez
    pick, why = ga.best_pick(m, shadow=True)
    assert pick["name"] == "MS 1" and "kupona alınmaz" in why and "düşük güven" in why


def test_best_pick_ranks_by_probability_and_value_together():
    ga = importlib.import_module("gunluk_analiz")
    m = _sharp(dict(name="MS 1", fair_prob=0.74, odds=1.36, ev=0.006),
               dict(name="2.5 Alt", fair_prob=0.70, odds=1.55, ev=0.085))
    # eski 0,35·EV ağırlığı MS 1'i seçerdi; P + EV eşit ağırlıkta 2.5 Alt (daha kârlı) seçilir
    assert ga.best_pick(m)[0]["name"] == "2.5 Alt"


def test_tekli_list_drops_negative_value_and_says_so():
    tl = importlib.import_module("tekli_liste")
    leg = {"code": 1, "match": "A - B", "league": "L", "name": "MS 1", "p": 0.72, "odds": 1.25,
           "kickoff_iso": "2026-12-05T20:00:00+03:00"}
    assert tl.build_list([[leg]], 1.20, 5) == []
    ok = {**leg, "odds": 1.45}
    assert [r["name"] for r in tl.build_list([[leg, ok]], 1.20, 5)] == ["MS 1"]
    md = tl.to_markdown("2026-12-05", 1.20, [], 5)
    assert "uygun değer yok" in md and "kural gevşetilmedi" in md


def test_deep_fallback_respects_value_floor():
    dt_mod = importlib.import_module("derin_tahmin")
    row = {"legs": [{"name": "2.5 Alt", "p": 0.67, "odds": 1.38, "verdict": "✓"}]}
    assert dt_mod._safe_direct_fallback(row, "İngiltere Premier Lig") is None
    row["legs"][0]["odds"] = 1.50
    assert dt_mod._safe_direct_fallback(row, "İngiltere Premier Lig")["name"] == "2.5 Alt"


# ---------------------------------------------------------------- 2. sabah kadro riski
def test_doubtful_keeper_vetoes_dependent_side_only():
    research = {"tm_absences": {"home": _rec(injuries=[{"name": "Kaleci", "importance": "GK1+CORE", "state": "doubt"}])}}
    v = kadro_karar(research, "MS 1")
    assert v["karar"] == "veto" and "kaleci şüpheli" in v["gerekce"]
    assert kadro_karar(research, "MS 2")["karar"] == "uyari"


def test_doubtful_key_player_vetoes_and_overs_depend_on_both_sides():
    research = {"tm_absences": {"away": _rec(injuries=[{"name": "Forvet", "importance": "TOP_SCORER(9G)+CORE", "state": "doubt"}])}}
    assert kadro_karar(research, "2.5 Üst")["karar"] == "veto"
    assert kadro_karar(research, "MS 2")["karar"] == "veto"
    assert kadro_karar(research, "MS 1")["karar"] == "uyari"
    bench = {"tm_absences": {"away": _rec(injuries=[{"name": "Yedek", "importance": "BENCH", "state": "doubt"}])}}
    assert kadro_karar(bench, "MS 2")["karar"] == "onay"


def test_note_doubts_and_rotation_veto_without_absence_feed():
    note = {"takimlar": {"ev": {"supheli": [{"oyuncu": "X", "rol": "MID", "onem": 2}]}, "dep": {}}}
    v = kadro_karar(None, "MS 1", note=note)
    assert v["karar"] == "veto" and "önemli oyuncu şüpheli" in v["gerekce"]
    rot = {"takimlar": {"ev": {}, "dep": {"rotasyon": {"avrupa_maci": "UEFA Avrupa Ligi", "dinlenme_gun": 3}}}}
    assert kadro_karar(None, "MS 2", note=rot)["karar"] == "veto"
    assert kadro_karar(None, "MS 1", note=rot)["karar"] == "veri_yok"  # rakibin rotasyonu MS 1'i elemez


def test_rotation_from_espn_rest_days_and_competition():
    euro = {"teams": {"home": {"rest_days": 3.0, "last_competition": "UEFA Champions League"}}}
    assert kadro_karar(euro, "MS 1")["karar"] == "veto"
    unknown = {"teams": {"home": {"rest_days": 3.0}}}
    u = kadro_karar(unknown, "MS 1")
    assert u["karar"] == "uyari" and "bilinmiyor" in u["gerekce"]
    league = {"teams": {"home": {"rest_days": 3.0, "last_competition": "English Premier League"}}}
    assert kadro_karar(league, "MS 1")["karar"] == "veri_yok"
    rested = {"teams": {"home": {"rest_days": 6.0, "last_competition": "UEFA Champions League"}}}
    assert kadro_karar(rested, "MS 1")["karar"] == "veri_yok"


def test_conflicting_predicted_lineups_veto_and_official_xi_skips_morning_checks():
    xi = [f"Oyuncu {c}" for c in "ABCDEFGHIJK"]
    other = xi[:7] + ["Yeni W", "Yeni X", "Yeni Y", "Yeni Z"]
    note_conflict = {"takimlar": {"ev": {"muhtemel_11": {
        "durum": "tahmini", "kaynak": "kaynak_a", "oyuncular": xi,
        "kaynaklar": [{"kaynak": "kaynak_b", "oyuncular": other}],
    }}, "dep": {}}}
    v = kadro_karar({}, "MS 1", note=note_conflict)
    assert v["karar"] == "veto" and "çelişkili" in v["gerekce"]
    note_same = {"takimlar": {"ev": {"muhtemel_11": {
        "durum": "tahmini", "kaynak": "kaynak_a", "oyuncular": xi,
        "kaynaklar": [{"kaynak": "kaynak_b", "oyuncular": xi}],
    }}, "dep": {}}}
    assert kadro_karar({}, "MS 1", note=note_same)["karar"] == "veri_yok"
    # FotMob proje genelinde kapalı: research['fotmob'] içeriği çelişki kaynağı olarak okunmaz
    note_single = {"takimlar": {"ev": {"muhtemel_11": {"durum": "tahmini", "kaynak": "web", "oyuncular": xi}}, "dep": {}}}
    research_fm = {"fotmob": {"lineup_type": "predicted", "home_lineup": {"starters": other}}}
    assert kadro_karar(research_fm, "MS 1", note=note_single)["karar"] == "veri_yok"
    flagged = {"takimlar": {"ev": {"muhtemel_11": {"durum": "tahmini", "celiski": "iki kaynak farklı kaleci"}}, "dep": {}}}
    assert kadro_karar(None, "MS 1", note=flagged)["karar"] == "veto"
    confirmed = {"tm_absences": {"home": _rec(lineup_confirmed=True,
                                              injuries=[{"name": "K", "importance": "GK1", "state": "doubt"}])}}
    assert kadro_karar(confirmed, "MS 1")["karar"] == "onay"


def test_best_pick_applies_morning_veto():
    ga = importlib.import_module("gunluk_analiz")
    m = _sharp(dict(name="MS 1", fair_prob=0.74, odds=1.40, ev=0.036),
               research={"teams": {"home": {"rest_days": 2.5, "last_competition": "UEFA Europa League"}}})
    assert ga.best_pick(m)[0] is None
    m2 = _sharp(dict(name="MS 1", fair_prob=0.74, odds=1.40, ev=0.036))
    pick, why = ga.best_pick(m2)
    assert pick is not None and "kadro verisi yok" in why  # veri yoksa sessizce geçilmez


# ---------------------------------------------------------------- 3. dar bant kalibrasyon
def test_selection_bias_shrink_amounts_and_monotonicity():
    f = CR.selection_bias_shrink
    assert f(0.62, "MS 1") == pytest.approx(CR.SELECTION_BIAS_BAND_SHRINK)
    for p in (0.55, 0.70, 0.80):
        assert f(p, "MS 1") == pytest.approx(0.0, abs=1e-12)
    assert CR.SELECTION_BIAS_BAND_SHRINK < f(0.675, "MS 1") < 0
    assert f(0.80, "KG Var") == pytest.approx(-0.012)
    assert f(0.80, "Ev İY 0.5 Üst") == pytest.approx(-0.007)
    assert f(0.62, "KG Var") == pytest.approx(CR.SELECTION_BIAS_BAND_SHRINK)  # büyüğü alınır, toplanmaz
    grid = [0.50 + i / 1000 for i in range(300)]
    for name in ("MS 1", "KG Var", "Dep İY 0.5 Alt"):
        vals = [p + f(p, name) for p in grid]
        assert all(b >= a - 1e-12 for a, b in zip(vals, vals[1:])), name  # P sırası bozulmaz
        assert all(f(p, name) <= 0 for p in grid)  # asla yükseltmez


def test_leg_decision_applies_selection_bias_shrink():
    leg = {"code": 1, "match": "A - B", "name": "KG Var", "odds": 1.40, "p": 0.80}
    base = CR.calibrate_p(0.80, "KG Var")
    assert CR.leg_decision(leg).p_cal == pytest.approx(base - 0.012)


# ---------------------------------------------------------------- 4. ağırlıklı eksik endeksi
def test_weighted_absence_index_uses_minutes_and_value():
    rec = _rec(injuries=[
        {"name": "A", "min_pct": 80, "mv_eur": 20_000_000},   # 0.8 × 1.15
        {"name": "B", "min_pct": 30},                         # 0.3 × 1.0
        {"name": "C", "importance": "UNKNOWN"},               # tartılamaz
        {"name": "D", "min_pct": 90, "state": "doubt"},       # şüpheli: endekse girmez
    ])
    assert weighted_absence_index(rec) == pytest.approx(0.8 * 1.15 + 0.3)


def test_weighted_index_gate_vetoes_depleted_side_and_count_rule_is_kept():
    core = [{"name": f"P{i}", "min_pct": 80, "importance": "CORE"} for i in range(4)]
    research = {"tm_absences": {"home": _rec(injuries=core)}}
    assert weighted_absence_index(research["tm_absences"]["home"]) >= ABSENCE_INDEX_VETO
    v = kadro_karar(research, "MS 1")
    assert v["karar"] == "veto" and "ağırlıklı eksik endeksi" in v["gerekce"]
    assert kadro_karar(research, "MS 2")["karar"] == "uyari"
    # sayı bazlı uyarılar sürer (ek kapı, gevşetme yok)
    two_def = {"tm_absences": {"home": _rec(def_core_out=2)}}
    assert kadro_karar(two_def, "MS 1")["karar"] == "uyari"
    assert sabah_kadro_riski(two_def, "MS 1")["veto"] == []


# ---------------------------------------------------------------- 5. iki ayaklı kupa bağlamı
KO = dt.datetime(2026, 12, 10, 21, 0, tzinfo=dt.timezone.utc)


def _h2h(home_goals_first_leg_host, away_goals_first_leg_visitor, *, round_name="Round of 16"):
    # ilk ayakta bugünkü deplasman takımı (20) ev sahibiydi
    return {"response": [{
        "fixture": {"id": 77, "date": "2026-12-03T20:00:00+00:00", "status": {"short": "FT"}},
        "league": {"id": 3, "season": 2026, "round": round_name},
        "teams": {"home": {"id": 20}, "away": {"id": 10}},
        "goals": {"home": home_goals_first_leg_host, "away": away_goals_first_leg_visitor},
    }]}


def test_first_leg_is_read_from_the_home_teams_perspective():
    leg = IA.first_leg_from_h2h(_h2h(0, 3), home_id=10, away_id=20, league_id=3, season=2026,
                                round_name="Round of 16", kickoff=KO)
    assert leg["durum"] == "rovans" and leg["ev_toplam"] == 3 and leg["dep_toplam"] == 0 and leg["fark"] == 3
    assert IA.first_leg_from_h2h(_h2h(0, 3, round_name="Group A"), home_id=10, away_id=20, league_id=3,
                                 season=2026, round_name="Round of 16", kickoff=KO) is None


def test_second_leg_veto_for_leader_and_overs_only():
    res = {"iki_ayak": {"durum": "rovans", "ev_toplam": 3, "dep_toplam": 0, "fark": 3}}
    assert IA.iki_ayak_karar(res, "MS 1")["karar"] == "veto"
    assert IA.iki_ayak_karar(res, "2.5 Üst")["karar"] == "veto"
    assert IA.iki_ayak_karar(res, "KG Var")["karar"] == "veto"
    assert IA.iki_ayak_karar(res, "MS 2")["karar"] == "uyari"
    assert IA.iki_ayak_karar(res, "2.5 Alt")["karar"] == "uyari"
    close = {"iki_ayak": {"durum": "rovans", "fark": -1}}
    assert IA.iki_ayak_karar(close, "MS 2")["karar"] == "onay"
    assert IA.iki_ayak_karar({"iki_ayak": {"durum": "veri_yok", "neden": "x"}}, "MS 1")["karar"] == "veri_yok"
    assert IA.iki_ayak_karar({}, "MS 1")["karar"] == "yok"


def test_attach_second_legs_flags_missing_data_and_uses_cache_without_network(tmp_path, monkeypatch):
    monkeypatch.setattr(IA.requests, "get", lambda *a, **k: (_ for _ in ()).throw(AssertionError("network")))
    cup = {"code": 5, "home": "Alfa", "away": "Beta", "league": "UEFA Şampiyonlar Ligi",
           "kickoff_iso": KO.isoformat(), "kickoff": "2026-12-11 00:00"}
    league = {**cup, "code": 6, "league": "İngiltere Premier Lig"}
    assert IA.attach_second_legs([cup, league], [], cache_dir=tmp_path) == {5: {"durum": "veri_yok",
                                                                                 "neden": "API-Football fikstürü eşleşmedi"}}
    row = {"id": 1, "home": "Alfa", "away": "Beta", "kickoff": KO.isoformat(), "home_id": 10, "away_id": 20,
           "league_id": 3, "season": 2026, "round": "Round of 16", "league": "UEFA Champions League"}
    # anahtar/kota yok (pytest) → veri_yok, ağ yok
    assert IA.attach_second_legs([cup], [row], cache_dir=tmp_path)[5]["durum"] == "veri_yok"
    (tmp_path / "af_h2h_10_20_3_2026.json").write_text(json.dumps(_h2h(0, 3)), encoding="utf-8")
    ctx = IA.attach_second_legs([cup], [row], cache_dir=tmp_path)[5]
    assert ctx["durum"] == "rovans" and ctx["fark"] == 3


def test_best_pick_applies_second_leg_veto():
    ga = importlib.import_module("gunluk_analiz")
    m = _sharp(dict(name="MS 1", fair_prob=0.74, odds=1.40, ev=0.036),
               research={"iki_ayak": {"durum": "rovans", "ev_toplam": 4, "dep_toplam": 0, "fark": 4}})
    assert ga.best_pick(m)[0] is None
