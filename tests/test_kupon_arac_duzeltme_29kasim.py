"""29 Kas 20 oranlık kupon sırasında bulunan üç araç hatasının regresyon testleri.

1. plan_target_coupon ↔ best_coupon bacak sayısı argüman sözleşmesi (20x hedef 'ULAŞILAMADI' hatası).
2. Referans fiyat yaşı: üst sınır 3 saat, tüm akışlarda yalnız daraltılabilir.
3. Canlı bülten: canlı oran her iki yönde esas, Nesine'de olmayan seçim düşer ve sayılır.
"""

from __future__ import annotations

import datetime as dt
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

import nesine_kupon as NK

from quantfoot.coupons.target_optimizer import (
    compare_leg_counts,
    filter_pools,
    plan_target_coupon,
)

TSI = dt.timezone(dt.timedelta(hours=3))


def _leg(code, name, p, odds):
    return {"code": code, "name": name, "selection": name, "market": name.split()[0], "p": p, "p_low": p,
            "odds": odds, "mbs": 1, "kickoff": f"2026-11-29 {12 + code % 10:02d}:00",
            "match": f"Ev{code} - Dep{code}", "home": f"Ev{code}", "away": f"Dep{code}", "ev": p * odds - 1}


def _pools_20x():
    # 14 maç, ~1,22–1,42 oranlı, P 0,66–0,76 bacaklar: 20x yalnız ~10+ bacakla ulaşılabilir.
    out = []
    for i in range(14):
        odds = 1.22 + 0.015 * i
        p = 0.76 - 0.007 * i
        out.append([_leg(i + 1, "MS 1", p, round(odds, 3)), _leg(i + 1, "İY 0.5 Üst", p - 0.02, round(odds - 0.02, 3))])
    return out


def test_best_coupon_reaches_20x_with_low_odds_legs():
    c = NK.best_coupon(_pools_20x(), 20.0, 14, 2)
    assert c is not None and c["nesine_odds"] >= 20.0 and 9 <= len(c["legs"]) <= 14


def test_plan_target_coupon_accepts_best_coupon_directly_20x():
    """Eski hata: best_fn konumsal (min, max) çağrılıyordu; best_coupon (max, min) beklediğinden en çok bacak = 2
    okunup 20x 'ULAŞILAMADI' dönüyordu. Şimdi best_coupon doğrudan verilebilir ve sonuç doğrudan çağrıyla aynı."""
    pools = _pools_20x()
    plan = plan_target_coupon(pools, 20.0, 2, 14, exact=False, banko=False, best_fn=NK.best_coupon)
    assert plan["unreachable"] is False, plan["warning"]
    c = plan["coupon"]
    assert c["nesine_odds"] >= 20.0 and 2 <= len(c["legs"]) <= 14
    direct = NK.best_coupon(filter_pools(pools, plan["used_floor"]), 20.0, 14, 2)
    assert abs(c["probability"] - direct["probability"]) < 1e-12
    assert all(leg["p"] >= plan["used_floor"] - 1e-12 for leg in c["legs"])
    # bacak karşılaştırması tam bacak sayılarıyla doğru çalışıyor
    rows = {r["bacak"]: r for r in plan["alternatives"]}
    assert rows[2]["kuruldu"] is False and any(r["kuruldu"] for r in rows.values())
    for r in rows.values():
        if r["kuruldu"]:
            assert len(r["kupon"]["legs"]) == r["bacak"]


def test_plan_target_coupon_respects_max_legs_for_20x():
    pools = _pools_20x()
    plan = plan_target_coupon(pools, 20.0, 2, 6, exact=False, banko=False, best_fn=NK.best_coupon)
    assert plan["unreachable"] is True and "en çok 6 bacak" in plan["warning"]


def test_best_fn_contract_violation_is_loud():
    def wrong(pools, target, *, max_legs, min_legs=1):  # sözleşmeyi bozan (sınırı yok sayan) eniyileyici
        return NK.best_coupon(pools, target, 14, 1)
    with pytest.raises(ValueError, match="sözleşme"):
        compare_leg_counts(_pools_20x(), 20.0, [3], wrong)


def _match(age_h: float, now: dt.datetime):
    sels = [{"key": "1|MS 1|0", "market": "Maç Sonucu", "selection": "1", "name": "MS 1", "odds": 1.30,
             "fair_prob": 0.80, "ev": 0.04, "mbs": 1, "direct": True}]
    fetched = (now - dt.timedelta(hours=age_h)).astimezone(dt.UTC).isoformat()
    return {"status": "fiyatlandı", "reference": "Smarkets (borsa)", "kickoff_iso": "2026-11-29T20:00:00+03:00",
            "kickoff": "2026-11-29 20:00", "code": 1, "league": "L", "home": "Alpha", "away": "Beta",
            "selections": sels, "ref_fetched_utc": fetched}


def test_price_age_fixed_cap_and_stricter_user_limit():
    now = dt.datetime(2026, 11, 29, 12, 0, tzinfo=TSI)
    kw = {"min_odds": 1.2, "min_prob": 0.5, "allow_espn": False, "market_calibration": None, "direct_only": True,
          "mode": "banko"}
    assert NK.MAX_PRICE_AGE_H == 3.0
    assert NK.candidates([_match(6.0, now)], now, **kw) == []                       # varsayılan: 6 saatlik fiyat yok
    fresh = NK.candidates([_match(1.0, now)], now, **kw)
    assert fresh and abs(fresh[0][0]["ref_age_h"] - 1.0) < 0.01
    assert NK.candidates([_match(3.0, now)], now, **kw)
    assert NK.candidates([_match(3.0 + 1 / 3600, now)], now, **kw) == []
    assert NK.candidates([_match(1.1, now)], now, max_price_age_h=1.0, **kw) == []
    with pytest.raises(ValueError, match="en fazla 3 saat"):
        NK.candidates([_match(6.0, now)], now, max_price_age_h=8.0, **kw)
    assert NK.fmt_ref_age(6.0).startswith("⚠") and not NK.fmt_ref_age(1.0).startswith("⚠")
    line = NK.reference_age_line([_match(6.0, now), _match(1.0, now)], now, 3.0)
    assert "en genç 1.0 sa" in line and "en yaşlı 6.0 sa" in line and "1/2 maç" in line


@pytest.mark.parametrize("bad", ["0", "-1", "3.0001", "8", "24", "25", "nan", "inf"])
def test_max_fiyat_yasi_flag_bounds(bad, capsys):
    with pytest.raises(SystemExit):
        NK.main(["--hedef", "5", "--max-fiyat-yasi", bad])


def test_kupon_kur_and_rehber_document_flag():
    assert "--max-fiyat-yasi" in (ROOT / "scripts" / "kupon_kur.py").read_text(encoding="utf-8")
    rehber = (ROOT / "KUPON_REHBERI.md").read_text(encoding="utf-8")
    assert "--max-fiyat-yasi" in rehber and "gh workflow run global-odds.yml" in rehber


def test_wrapper_rejects_stale_limit_before_network_or_single_list(monkeypatch, capsys):
    import kupon_kur
    import tekli_liste
    def unexpected(*args, **kwargs):
        raise AssertionError("İstek ağ çağrısından önce reddedilmeli.")
    monkeypatch.setattr(kupon_kur.af, "day_fixtures", unexpected)
    monkeypatch.setattr(tekli_liste, "run", unexpected)
    for arguments in (["--hedef", "5"], ["--tekli"]):
        monkeypatch.setattr(sys, "argv", ["kupon_kur.py", "--max-fiyat-yasi", "8", *arguments])
        with pytest.raises(SystemExit) as failure:
            kupon_kur.main()
        assert failure.value.code == 2
    assert "en fazla 3 saat" in capsys.readouterr().err


def test_single_list_refuses_extended_limit_before_fetch(monkeypatch):
    import nesine_global as ng
    import tekli_liste
    def unexpected(*args, **kwargs):
        raise AssertionError("İstek ağ çağrısından önce reddedilmeli.")
    monkeypatch.setattr(ng, "analyze_day", unexpected)
    with pytest.raises(ValueError, match="en fazla 3 saat"):
        tekli_liste.run("2026-12-04", 1.20, 3, max_price_age_h=8.0)
