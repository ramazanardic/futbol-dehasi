import datetime as dt
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import ai_cikti_dogrula as validator
import gunluk_tahmin as day

NOW = dt.datetime.fromisoformat("2026-12-02T20:00:00+00:00")


def leg(code, *, selection="MS 1", coupon="kupon_a", p=".80", odds="1.30"):
    return {"kupon": coupon, "kupon_no": "1", "nesine_kodu": str(code), "secim_adi": selection,
            "mac": f"Match {code}", "nesine_oran": odds, "olasilik": p}


def test_daily_gate_rejects_empty_live_read_despite_previously_checked_status():
    rows = [leg(1), leg(2)]
    saved = {(row["kupon"], "1", row["nesine_kodu"], row["secim_adi"]):
             {"code": row["nesine_kodu"], "key": "ms|1", "kickoff": (NOW + dt.timedelta(hours=1)).isoformat(),
              "status": "kontrol edildi", "p": .8, "odds": 1.3}
             for row in rows}
    report = day.audit_coupons(rows, live_legs=saved, live_odds={}, now=NOW)
    assert not report["ok"]
    assert all("canlı" in msg.lower() for msg in report["coupons"][0]["ihlaller"])
    assert day.audit_coupons(rows, live_legs=saved, live_odds={1: {"ms|1": 1.3}, 2: {"ms|1": 1.3}},
                             now=NOW)["ok"]


def test_portfolio_failure_blocks_daily_approval():
    rows = [leg(1), leg(2), leg(1, selection="MS 2", coupon="kupon_b"), leg(3, coupon="kupon_b")]
    out = day.audit_coupons(rows, now=NOW)
    assert not out["portfolio"]["ok"]
    assert not out["ok"]


@pytest.mark.parametrize("p", ["NaN", "inf", "110", "%101", "-.05", "0.8%"])
def test_coupon_csv_rejects_nonfinite_out_of_range_or_subthreshold_probability(p):
    out = validator.audit_coupon_rows([leg(1, p=p), leg(2)])[0]
    assert out["ihlaller"]


def test_valid_percent_and_odds_boundary_are_preserved():
    assert validator._p("80%") == pytest.approx(.80)
    assert validator._p("%0,8") == pytest.approx(.008)
    assert validator.audit_coupon_rows([leg(1, p="%70", odds="1,20"), leg(2)])[0]["ihlaller"] == []
    assert validator.audit_coupon_rows([leg(1, p="%70", odds="1,19"), leg(2)])[0]["ihlaller"]
