import math
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import ai_cikti_dogrula as csvcheck
import gunluk_tahmin as daily
import nesine_kupon as build
from quantfoot.coupons.coupon_rules import leg_decision

STEM = "kupon_2x_0800"


def saved_case(mode):
    picks = [{"code": code, "name": "MS 1", "match": f"Home {code} - Away {code}", "selection": "1",
              "odds": 1.51 if mode == "risk" else 1.40, "reference": "Pinnacle", "direct": True,
              "offered": True, "p": .68 if mode == "risk" else .82,
              "league": "İngiltere Premier Lig"} for code in (range(1, 4) if mode == "risk" else range(1, 3))]
    if mode == "yuksek_oran":
        picks = [{"code": 1, "match": "A - B", "name": "İY/MS 1/1", "odds": 3.6, "p": .30, "direct": True,
                  "offered": True, "reference": "Pinnacle"}]
    if mode == "banko":
        for p in picks:
            p["p_before_rules"], p["p"] = p["p"], leg_decision(p).p_cal
    c = {"legs": picks, "nesine_odds": round(math.prod(p["odds"] for p in picks), 2),
         "probability": math.prod(p["p"] for p in picks)}
    kept, _ = build.apply_mode_guard([c], mode)
    assert len(kept) == 1 and c["guard"]["ok"], c["guard"]
    meta = {STEM: {"mode": mode, "target": 1.8, "hard_min_odds": 1.20, "coupons": [c]}}
    rows = [{"kupon": STEM, "kupon_no": "1", "nesine_kodu": str(p["code"]), "secim_adi": p["name"],
             "mac": p["match"], "nesine_oran": str(p["odds"]), "olasilik": f"{p['p']:.4f}",
             "kupon_toplam_oran": str(c["nesine_odds"]), "kupon_tutma_olasiligi": f"{c['probability']:.4f}",
             "kural_oncesi_olasilik": str(p["p_before_rules"]) if "p_before_rules" in p else ""} for p in picks]
    return rows, meta


def verdicts(rows, meta):
    a = csvcheck.audit_coupon_rows(rows, metadata_by_stem=meta)[0]
    b = daily.audit_coupons(rows, metadata_by_stem=meta)["coupons"][0]
    return a, b


@pytest.mark.parametrize("mode", ["banko", "risk", "yuksek_oran"])
def test_export_and_daily_audit_match_recorded_mode_and_final_probability(mode):
    rows, meta = saved_case(mode)
    for report in verdicts(rows, meta):
        assert report["ihlaller"] == []
        assert report["tutma_olasiligi"] == float(rows[0]["kupon_tutma_olasiligi"])


def test_inflated_probability_is_rejected_in_csv_and_json_even_when_the_two_agree():
    rows, meta = saved_case("banko")
    rows[0]["olasilik"] = ".95"
    rows[0]["kural_oncesi_olasilik"] = ".50"
    meta[STEM]["coupons"][0]["legs"][0].update(p=.95, p_before_rules=.50)
    for report in verdicts(rows, meta):
        assert any("hesaplanan" in m for m in report["ihlaller"])


@pytest.mark.parametrize("field", ["olasilik", "kupon_tutma_olasiligi", "kupon_toplam_oran"])
def test_tampered_risk_export_is_rejected_even_if_banko_threshold_passes(field):
    rows, meta = saved_case("risk")
    rows[0][field] = ".95" if field != "kupon_toplam_oran" else "8.00"
    for report in verdicts(rows, meta):
        assert any("eşleşmedi" in m for m in report["ihlaller"])


def test_missing_mode_cannot_be_guessed_when_there_is_a_publication_record():
    rows, meta = saved_case("banko")
    meta[STEM].pop("mode")
    meta[STEM]["decision_utc"] = "2026-12-04T01:00:00+00:00"
    for report in verdicts(rows, meta):
        assert any("modu" in m for m in report["ihlaller"])


def test_recent_csv_cannot_silently_fall_back_to_legacy_without_json():
    rows, _ = saved_case("banko")
    for row in rows:
        row["decision_utc"] = "2026-12-04T01:00:00+00:00"
    assert any("JSON" in m for m in csvcheck.audit_coupon_rows(rows)[0]["ihlaller"])


def test_real_csv_export_passes_both_audits(tmp_path):
    import json
    from ai_tahmin import coupon_rows
    _, meta = saved_case("risk")
    day = "2026-12-04"
    folder = tmp_path / day
    folder.mkdir()
    obj = meta[STEM]
    obj["decision_utc"] = "2026-12-04T06:00:00+00:00"
    for p in obj["coupons"][0]["legs"]:
        p.update(kickoff="2026-12-04 11:00", kickoff_iso="2026-12-04T08:00:00+00:00",
                 market="Maç Sonucu", odds_source="nesine_bulletin", odds_observed_at="2026-12-04T05:59:00+00:00")
    (folder / f"{STEM}.json").write_text(json.dumps(obj), encoding="utf-8")
    exported = coupon_rows(day, tmp_path)
    assert len(exported) == 3
    for report in verdicts(exported, meta):
        assert not report["ihlaller"]
