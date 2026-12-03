"""Ramazan'ın kupon kuralları — kural onarımı (28 Kasım 2026).

KURALLAR.md'deki her kural burada en az bir testle bağlanır. Bu testler kırılırsa kural gevşetilmiş demektir:
PR birleştirilmez. Kurallar: bacak P ≥ 0,70 · oran ≥ 1,20 · maç başına tek bacak · 2–5 bacak (en çok 6) ·
yasak aileler (beraberlik, maç geneli KG/BTTS, 2Y KG Var, ilk gol, takım golü, İY/MS, İY/2Y, skor, çifte şans
— DEĞİL(MS 0) dahil —, handikap) · izinli: 2Y KG Yok, takımın yarı kazanma pazarları ve toplam korner Alt/Üst
(ölçümle doğrulanmış çizgiler, aynı P/oran kurallarıyla) ·
banko yoksa boş sonuç + dürüst mesaj · varsayılan 20+ oranlı kupon yok · yüksek oran motoru günlük hatta yok.
"""

from __future__ import annotations

import importlib.util
import inspect
import sys
from pathlib import Path

import pytest

from quantfoot import settings as S
from quantfoot.coupons import coupon_rules as R
from quantfoot.strategy import kupon_modu as KM

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))


def _load(name: str):
    spec = importlib.util.spec_from_file_location(f"rk_{name}", SCRIPTS / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _leg(i: int, name: str = "İY 0.5 Üst", odds: float = 1.30, p: float = 0.78, **kw):
    return {"code": i, "match": f"Ev{i} - Dep{i}", "name": name, "odds": odds, "p": p, **kw}


# ---------------------------------------------------------------- 1) bacak P ≥ 0,70

def test_min_leg_probability_default_is_070_not_065():
    assert R.MIN_CALIBRATED_P == pytest.approx(0.70)
    assert inspect.signature(R.leg_decision).parameters["min_p"].default == pytest.approx(0.70)
    kk = _load("kasa_koruma")
    assert inspect.signature(kk.run).parameters["min_p"].default == pytest.approx(0.70)
    nk_src = (SCRIPTS / "nesine_kupon.py").read_text(encoding="utf-8")
    assert "Kademe 3" not in nk_src and "0.65, 0.65" not in nk_src  # 0,65 kademesi geri gelmedi


def test_leg_below_070_rejected_even_if_everything_else_is_fine():
    assert not R.leg_decision(_leg(1, p=0.66)).ok
    assert R.leg_decision(_leg(1, p=0.80)).ok


# ---------------------------------------------------------------- 2) oran ≥ 1,20

@pytest.mark.parametrize("odds,ok", [(1.19, False), (1.20, True), (1.81, True), (2.40, True), (float("inf"), False)])
def test_leg_odds_floor(odds, ok):
    assert R.leg_decision(_leg(1, odds=odds, p=0.85)).ok is ok


def test_settings_banko_odds_floor():
    assert (S.MIN_LEG_ODDS, S.BANKO_MAX_LEG_ODDS) == (1.20, None)


# ---------------------------------------------------------------- 3) maç başına tek bacak

def test_one_leg_per_match_in_coupon():
    cands = [_leg(1, "İY 0.5 Üst", p=0.80), _leg(1, "3.5 Alt", p=0.82), _leg(2), _leg(3)]
    c = R.build_rules_coupon(cands)
    ids = [L.match_id for L in c.legs]
    assert len(ids) == len(set(ids)) == 3


def test_daily_audit_flags_two_legs_from_same_match():
    G = _load("gunluk_tahmin")
    rows = [{"kupon": "k", "kupon_no": "1", "nesine_kodu": "1", "mac": "A - B", "secim_adi": n,
             "nesine_oran": "1.30", "olasilik": "0.80"} for n in ("İY 0.5 Üst", "3.5 Alt")]
    audit = G.audit_coupons(rows)
    assert any("aynı maçtan" in x for x in audit["coupons"][0]["ihlaller"])


# ---------------------------------------------------------------- 4) yasak aileler

BANNED = [
    "MS X", "MS 0", "İY X", "2Y 0",                              # beraberlik
    "KG Var", "KG Yok", "2Y KG Var", "İY KG Var",                # maç geneli KG / BTTS, 2Y KG Var
    "İlk Gol Ev", "Ev İlk Golü Atar",                            # ilk gol
    "Ev 2.5 Alt", "Dep 1.5 Alt", "Ev Gol Atar", "Dep Gol Atamaz",  # takım golü (Üst çizgileri 29 Kas'ta açıldı)
    "Ev İY 0.5 Üst", "MS 1 & Ev 1.5 Üst",                         # İY takım golü ve kombine parça yasak kalır
    "Ev İki Yarıda Gol Atar", "Ev İki Yarıda Gol Atamaz", "DEĞİL(Ev İki Yarıda Gol)",
    "İY/MS 1/1", "İY/MS 2/2", "İY/2Y 1/1",                       # İY/MS, İY/2Y
    "Skor 2-1", "Skor 1-0",                                      # skor
    "Çifte Şans 1-X", "ÇŞ 1X", "Handikap 1 (-1)", "Hnd(-1) 1",   # çifte şans / handikap
    "DEĞİL(MS 0)", "DEĞİL(MS X)", "DEĞİL(MS 1)", "DEĞİL(MS 2)",  # DEĞİL(MS 0) = 12 → çifte şans
    "MS 1 & KG Var", "İY KG Yok & 2Y KG Yok",                    # kombine: yasak parça
]


@pytest.mark.parametrize("name", BANNED)
def test_banned_leg_never_passes_even_at_high_probability(name):
    dec = R.leg_decision(_leg(1, name=name, odds=1.40, p=0.95))
    assert not dec.ok, (name, dec.reasons)


@pytest.mark.parametrize("name", BANNED)
def test_banned_leg_cannot_be_rehabilitated(name):
    dec = R.leg_decision(_leg(1, name=name, odds=1.40, p=0.95, rehabilitated=True))
    assert not dec.ok, (name, dec.reasons)


ALLOWED = ["MS 1", "2.5 Alt", "3.5 Alt", "İY 0.5 Üst",
           "2Y KG Yok", "2. Yarı KG Yok", "MS 1 & 2Y KG Yok",                       # 2Y KG Yok izinli (28 Kas)
           "Ev En Az Bir Yarıyı Kazanır", "Dep Herhangi Bir Yarıyı Kazanır",         # yarı kazanma izinli
           "DEĞİL(Ev En Az Bir Yarıyı Kazanır)", "Dep En Az Bir Yarıyı Kazanamaz",
           "Ev Her İki Yarıyı Kazanır"]


@pytest.mark.parametrize("name", ALLOWED)
def test_plain_allowed_legs_still_pass(name):
    assert R.leg_decision(_leg(1, name=name, odds=1.35, p=0.86, league="İngiltere Premier Lig")).ok, name


# ---------------------------------------------------------------- 6b) toplam korner Alt/Üst izinli banko ailesi (t179u)

def test_total_corner_is_allowed_banko_family_under_same_rules(monkeypatch):
    from quantfoot.markets import korner_banko as K

    monkeypatch.setattr(K, "load_params", lambda path=None: {"etkin": True, "gecerli": ["Korner 8.5 Üst", "Korner 12.5 Alt"]})
    monkeypatch.setenv("QF_KORNER_BANKO", "1")
    assert not R.leg_decision(_leg(1, name="Korner 12.5 Alt", odds=1.40, p=0.85)).ok
    for name in ("Korner 8.5 Üst",):
        assert R.leg_decision(_leg(1, name=name, odds=1.40, p=0.76)).ok, name
        assert not R.leg_decision(_leg(1, name=name, odds=1.40, p=0.69)).ok       # P ≥ 0,70
        assert not R.leg_decision(_leg(1, name=name, odds=1.19, p=0.80)).ok       # oran ≥ 1,20
        assert R.leg_decision(_leg(1, name=name, odds=2.40, p=0.80)).ok
    # ölçümde doğrulanmamış çizgi, ilk yarı korneri ve diğer aileler beyaz listede kalmaz
    assert not R.leg_decision(_leg(1, name="Korner 9.5 Üst", odds=1.40, p=0.80)).ok
    assert not R.leg_decision(_leg(1, name="İY Korner 4.5 Üst", odds=1.40, p=0.80)).ok
    assert not R.leg_decision(_leg(1, name="Kart 3.5 Üst", odds=1.40, p=0.80)).ok
    # kapalıyken (ortam ya da etkin=false) hiçbir korner bacağı geçmez
    monkeypatch.setenv("QF_KORNER_BANKO", "0")
    assert not R.leg_decision(_leg(1, name="Korner 8.5 Üst", odds=1.40, p=0.80)).ok
    monkeypatch.setenv("QF_KORNER_BANKO", "1")
    monkeypatch.setattr(K, "load_params", lambda path=None: {"etkin": False, "gecerli": ["Korner 8.5 Üst"]})
    assert not R.leg_decision(_leg(1, name="Korner 8.5 Üst", odds=1.40, p=0.80)).ok


def test_corner_exception_does_not_open_banned_families(monkeypatch):
    from quantfoot.markets import korner_banko as K

    monkeypatch.setattr(K, "load_params", lambda path=None: {"etkin": True, "gecerli": ["Korner 8.5 Üst"]})
    monkeypatch.setenv("QF_KORNER_BANKO", "1")
    for name in BANNED:
        assert not R.leg_decision(_leg(1, name=name, odds=1.40, p=0.95)).ok, name
    assert not R.leg_decision(_leg(1, name="Korner 8.5 Üst & KG Var", odds=1.60, p=0.90)).ok  # kombine: yasak parça


def test_combo_leg_with_banned_part_rejected():
    assert not R.leg_decision(_leg(1, name="MS 1 & KG Var", odds=1.60, p=0.90)).ok


# ---------------------------------------------------------------- 5) 2–5 bacak, en çok 6

def test_leg_count_limits():
    assert (R.DEFAULT_MIN_LEGS, R.DEFAULT_MAX_LEGS, R.HARD_MAX_LEGS) == (2, 5, 6)
    assert (S.BANKO_MIN_LEGS, S.BANKO_MAX_LEGS, S.BANKO_HARD_MAX_LEGS) == (2, 5, 6)
    pool = [_leg(i) for i in range(10)]
    assert len(R.build_rules_coupon(pool).legs) == 5
    assert len(R.build_rules_coupon(pool, prefer_n=6, max_legs=6).legs) == 6
    assert len(R.build_rules_coupon(pool, prefer_n=10, max_legs=10).legs) == 6
    pol = KM.policy("banko")
    assert (pol.min_legs, pol.max_legs, pol.guard.min_legs, pol.guard.max_legs) == (2, 5, 2, 6)


def test_guard_rejects_single_and_seven_leg_banko():
    good = [_leg(i, "2.5 Alt", 1.28, 0.80, tier="keskin", offered=True) for i in range(7)]
    assert not KM.guard_legs(good[:1]).ok
    assert KM.guard_legs(good[:2]).ok
    assert KM.guard_legs(good[:6]).ok
    assert not KM.guard_legs(good[:7]).ok


# ---------------------------------------------------------------- 6) banko yoksa boş + dürüst mesaj

def test_no_banko_returns_empty_coupon_with_honest_note():
    c = R.build_rules_coupon([_leg(1), _leg(2, "KG Var"), _leg(3, "MS X"), _leg(4, p=0.60)])
    assert c.legs == () and c.short and c.p_win == 0.0
    assert any("kural gevşetilmedi" in n for n in c.notes)


def test_nesine_kupon_has_no_never_say_no_fallback():
    nk = _load("nesine_kupon")
    src = (SCRIPTS / "nesine_kupon.py").read_text(encoding="utf-8")
    assert "kural gevşetilmedi" in nk.HONEST_NO_COUPON.lower() or "Kural gevşetilmedi" in nk.HONEST_NO_COUPON
    assert "asla hayır" not in src.lower()
    assert "fb_sharp" not in src and "fb_c" not in src


def test_kupon_kur_does_not_force_model_legs_or_fallback_rounds():
    src = (SCRIPTS / "kupon_kur.py").read_text(encoding="utf-8")
    assert '"--model-bacak"' not in src
    assert "--yontem" not in src
    assert "dürüst ret" in src


# ---------------------------------------------------------------- 7) varsayılan 20+ oranlı kupon yok

def test_banko_guard_rejects_20_plus_total_odds():
    legs = [_leg(i, "2.5 Alt", 1.80, 0.95, tier="keskin", offered=True) for i in range(6)]  # 1,8^6 ≈ 34
    res = KM.guard_legs(legs)
    assert not res.ok and any("20+" in e for e in res.errors)
    assert S.BANKO_MAX_TOTAL_ODDS == 20.0


def test_nesine_kupon_refuses_20_plus_target_in_banko_without_network(capsys):
    nk = _load("nesine_kupon")
    assert nk.main(["--hedef", "25", "--tarih", "2026-11-28", "--no-pull"]) is None
    assert "20+ oranlı kupon" in capsys.readouterr().out


def test_daily_pipeline_has_no_high_odds_engine_and_low_default_target():
    G = _load("gunluk_tahmin")
    cmds = G.step_commands("2026-11-28", [G.DEFAULT_TARGET], py="py")
    flat = [c[1] for step in cmds.values() for c in step]
    assert not any(x.endswith(("yuksek_oran_motoru.py", "yuksek_oran_analiz.py")) for x in flat)
    assert G.DEFAULT_TARGET < 20
    assert all("--mod" in c and c[c.index("--mod") + 1] == "banko" for c in cmds["kupon"])


def test_unified_engine_removed():
    assert not (ROOT / "src" / "quantfoot" / "coupons" / "unified_engine.py").exists()
    assert not (SCRIPTS / "temiz_kupon.py").exists()


def test_rules_document_exists_and_states_core_rules():
    txt = (ROOT / "KURALLAR.md").read_text(encoding="utf-8").lower()
    for needle in ("0,70", "en az 1,20", "bacak başına tavan kaldırıldı", "maç başına tek bacak", "2–5", "dürüst", "20",
                   "kendi sonucunu yazma yasak", "zayıf ref, banko değil", "yazı-tura",
                   "en az 1,5", "en çok 2", "tek kupona", "0,60", "hedef oranlı"):
        assert needle in txt, needle
    for f in ("AGENTS.md", "CLAUDE.md", "GEMINI.md"):
        assert "KURALLAR.md" in (ROOT / f).read_text(encoding="utf-8"), f


def test_2y_kg_yok_still_needs_p070_and_odds_floor():
    assert R.leg_decision(_leg(1, name="2Y KG Yok", odds=1.35, p=0.86)).ok
    assert not R.leg_decision(_leg(1, name="2Y KG Yok", odds=1.35, p=0.62)).ok
    assert R.leg_decision(_leg(1, name="2Y KG Yok", odds=2.40, p=0.86)).ok


# ---------------------------------------------------------------- 29 Kas post-mortem / Faz 1

def test_settings_one_banko_coupon_per_match():
    assert S.BANKO_MAX_COUPONS_PER_MATCH == 1


def test_dead_rubber_does_not_fire_on_mid_table_production_strings():
    from quantfoot.markets.lineup_xg import assess_motivation_risk

    # Como 1907 – Juventus (29 Kas 2026 notu)
    como = assess_motivation_risk("5./20 (orta sıralar, 26 puan)", "7./20 (orta sıralar, 21 puan)")
    assert como.dead_rubber is False and como.regime != "dead_rubber"
    # Fenerbahçe – Erzurumspor FK
    fb = assess_motivation_risk("6./18 (orta sıralar, 20 puan)", "12./18 (orta sıralar, 14 puan)")
    assert fb.dead_rubber is False
    # R. Sociedad – Sevilla
    soc = assess_motivation_risk("5./20 (orta sıralar, 22 puan)", "9./20 (orta sıralar, 19 puan)")
    assert soc.dead_rubber is False
    # gerçek ölü maç dilimi hâlâ çalışır
    dead = assess_motivation_risk("elendi, hedefsiz", "garantiledi (hedefsiz)")
    assert dead.dead_rubber is True and dead.regime == "dead_rubber"


def test_no_two_coinflip_legs_same_market_and_window():
    a = _leg(1, "MS 2", 2.10, 0.40, kickoff="2026-11-29T09:00:00+03:00")
    b = _leg(2, "MS 2", 2.08, 0.40, kickoff="2026-11-29T09:00:00+03:00")
    c = _leg(3, "MS 2", 2.08, 0.40, kickoff="2026-11-29T17:00:00+03:00")
    assert R.stacked_coinflip_reason([a, b])
    assert R.stacked_coinflip_reason([a, c]) is None  # farklı saat
    # P ≥ 0,50 yığılmaz
    d = _leg(4, "MS 2", 1.79, 0.50, kickoff="2026-11-29T09:00:00+03:00")
    assert R.stacked_coinflip_reason([a, d]) is None


def test_same_match_contradiction_is_detected():
    # MS 1 ve ÇŞ X2 aynı maçta birlikte tutamaz
    a = _leg(1, "MS 1", 1.70, 0.80)
    b = _leg(1, "ÇŞ X2", 1.50, 0.75)
    reason = R.contradiction_reason([a, b])
    assert reason and "çelişen" in reason
    # aynı maçta uyumlu çift (MS 1 + 3.5 Alt) çelişki değil
    assert R.contradiction_reason([_leg(2, "MS 1", 1.40, 0.80), _leg(2, "3.5 Alt", 1.30, 0.80)]) is None


def test_corner_line_must_be_at_least_1_5_from_expectation(monkeypatch):
    from quantfoot.markets import korner_banko as K
    monkeypatch.setattr(K, "load_params", lambda path=None: {"etkin": True, "gecerli": ["Korner 8.5 Üst", "Korner 9.5 Üst"]})
    monkeypatch.setenv("QF_KORNER_BANKO", "1")
    far = _leg(1, "Korner 8.5 Üst", 1.21, 0.76, korner_beklenen=10.46)  # mesafe 1.96
    near = _leg(2, "Korner 9.5 Üst", 1.21, 0.76, korner_beklenen=10.46)  # mesafe 0.96
    assert R.leg_decision(far).ok
    assert not R.leg_decision(near).ok
    assert "1,5" in " ".join(R.leg_decision(near).reasons) or "1.5" in " ".join(R.leg_decision(near).reasons)
    # beklenti yokken tek bacak kararı geçebilir; banko havuz süzgeci require=True ile eledilir
    missing = _leg(3, "Korner 8.5 Üst", 1.21, 0.76)
    assert R.leg_decision(missing).ok
    assert R.corner_distance_reason("Korner 8.5 Üst", None, require=True)


def test_max_two_corner_legs_per_coupon(monkeypatch):
    from quantfoot.markets import korner_banko as K
    monkeypatch.setattr(K, "load_params", lambda path=None: {
        "etkin": True, "gecerli": ["Korner 11.5 Alt", "Korner 8.5 Üst", "Korner 7.5 Üst"],
    })
    monkeypatch.setenv("QF_KORNER_BANKO", "1")
    corners = [
        _leg(1, "Korner 11.5 Alt", 1.21, 0.80, korner_beklenen=9.5),
        _leg(2, "Korner 8.5 Üst", 1.22, 0.79, korner_beklenen=10.2),
        _leg(3, "Korner 7.5 Üst", 1.23, 0.78, korner_beklenen=9.5),
        _leg(4, "MS 1", 1.30, 0.80),
        _leg(5, "3.5 Alt", 1.25, 0.80),
    ]
    c = R.build_rules_coupon(corners)
    n_corner = sum(1 for L in c.legs if L.name.startswith("Korner"))
    assert n_corner <= 2
    assert len(c.legs) >= 2
    assert R.corner_count_reason(corners[:3])  # 3 korner ham hali ihlal


def test_weak_ref_asian_lower_league_is_not_banko():
    hk = _leg(1, "MS 2", 1.77, 0.80, league="Hong Kong Premier Lig", reference="Matchbook (borsa)")
    idn = _leg(2, "MS 2", 1.80, 0.80, league="Endonezya Super Lig", reference="Nesine (yerel)")
    tw = _leg(3, "MS 1", 2.03, 0.80, league="Tayvan Premier Lig", reference="")
    j1 = _leg(4, "MS 1", 1.79, 0.80, league="Japonya J1 Ligi", reference="Matchbook (borsa)")
    e0 = _leg(5, "MS 1", 1.40, 0.80, league="İngiltere Premier Lig", reference="Pinnacle")
    assert not R.leg_decision(hk).ok
    assert R.WEAK_REF_REASON in R.leg_decision(hk).reasons
    assert not R.leg_decision(idn).ok
    assert not R.leg_decision(tw).ok
    # J1 ve büyük ligler ince lig listesinde değil
    assert R.weak_ref_banko_reason("Japonya J1 Ligi", "Matchbook (borsa)") is None
    assert R.leg_decision(j1).ok
    assert R.leg_decision(e0).ok


def test_match_cannot_appear_in_two_banko_coupons():
    c1 = [_leg(10, "MS 1", 1.30, 0.80), _leg(11, "3.5 Alt", 1.25, 0.80)]
    c2 = [_leg(10, "İY 0.5 Üst", 1.28, 0.80), _leg(12, "2.5 Alt", 1.30, 0.80)]
    assert R.match_in_multiple_coupons_reason([c1, c2])
    assert R.match_in_multiple_coupons_reason([c1, [_leg(12, "2.5 Alt", 1.30, 0.80)]]) is None
