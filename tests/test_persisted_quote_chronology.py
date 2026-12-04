import pytest

from test_coupon_mode_parity import STEM, saved_case, verdicts


@pytest.mark.parametrize("mode", ["banko", "risk", "yuksek_oran"])
@pytest.mark.parametrize(("override", "valid"), [
    ({}, True),
    ({"decision_utc": "2026-12-04T10:00:00+00:00"}, False),
    ({"odds_observed_at": "2026-12-04T07:30:00+00:00"}, False),
    ({"odds_observed_at": "2026-12-04T06:00:00"}, False),
    ({"kickoff_iso": ""}, False),
    ({"odds_source": "bespoke-snapshot"}, False),
    ({"odds_source": ""}, False),
    ({"decision_utc": ""}, False),
    ({"decision_utc": "2026-12-04T07:00:00+00:00"}, False),
])
def test_offline_audits_reject_impossible_modern_evidence_even_if_both_artifacts_agree(mode, override, valid):
    rows, meta = saved_case(mode)
    timing = {"decision_utc": "2026-12-04T06:15:00+00:00",
              "kickoff_iso": "2026-12-04T10:00:00+03:00",
              "odds_observed_at": "2026-12-04T06:15:00Z",
              "odds_source": "nesine_bulletin", **override}
    meta[STEM]["decision_utc"] = timing["decision_utc"]
    for csv_row, leg in zip(rows, meta[STEM]["coupons"][0]["legs"]):
        market = "İlk Yarı / Maç Sonucu" if mode == "yuksek_oran" else "Maç Sonucu"
        selection = "1/1" if mode == "yuksek_oran" else "1"
        leg.update(market=market, selection=selection, kickoff="2026-12-04 10:00")
        csv_row.update(timing, pazar=market, secim=selection, tarih="2026-12-04", saat="10:00")
        leg.update({k: v for k, v in timing.items() if k != "decision_utc"})
    for result in verdicts(rows, meta):
        assert (not result["ihlaller"]) is valid


def test_legacy_clockless_json_is_still_structurally_auditable():
    rows, meta = saved_case("banko")
    for result in verdicts(rows, meta):
        assert not result["ihlaller"]
