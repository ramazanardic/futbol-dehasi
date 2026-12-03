import csv
import datetime as dt
import json

import pytest

from quantfoot.evaluation.clv_ledger import load_ledger, record_daily_picks, summarize_clv_ledger, update_closing_lines, verified_coupon_closings
from quantfoot.evaluation.clv_tracker import clv_significance


@pytest.mark.parametrize("observations", [[], [.12], [.12, -.02], [.12] * 12])
def test_inadequate_or_degenerate_samples_do_not_claim_inference(observations):
    report = clv_significance(observations)
    assert report.n == len(observations)
    assert report.p_value_one_sided is None
    assert report.t_stat is None
    assert report.ci_95_low is None and report.ci_95_high is None
    assert report.min_n_for_95pct_power is None


def test_grouping_treats_correlated_legs_as_one_inferential_unit():
    values = [.12, .13, .11] * 4
    report = clv_significance(values, groups=[42] * len(values))
    assert report.n == 12
    assert report.n_units == 1
    assert report.mean_clv == pytest.approx(.12)
    assert report.p_value_one_sided is None


def test_bootstrap_resamples_units_and_not_rows():
    base = [-.2, -.1, -.04, 0, .04, .06, .08, .1, .12, .14, .16, .19]
    report = clv_significance(base, groups=list(range(len(base))), seed=7)
    many_from_first = clv_significance(base + [-.2] * 12, groups=list(range(len(base))) + [0] * 12, seed=7)
    assert report.n_units == many_from_first.n_units == len(base)
    assert report.p_value_one_sided == many_from_first.p_value_one_sided
    assert report.ci_95_low == pytest.approx(many_from_first.ci_95_low)
    assert report.ci_95_high == pytest.approx(many_from_first.ci_95_high)


def test_same_pick_across_two_exports_counts_once_and_preserves_both_source_rows(tmp_path):
    day = "2026-11-26"
    folder = tmp_path / day
    folder.mkdir()
    fields = ["nesine_kodu", "secim_adi", "nesine_oran", "olasilik", "mac"]
    row = [42, "MS 1", 2.0, .57, "A - B"]
    with (folder / "mac_tahminleri.csv").open("w", newline="") as fh:
        rows = csv.writer(fh)
        rows.writerow(fields)
        rows.writerow(row)
    stem = "kupon_2x_2200"
    decision = f"{day}T19:00:00+00:00"
    kickoff = f"{day}T20:00:00+00:00"
    observed = f"{day}T18:59:00+00:00"
    with (folder / "kuponlar.csv").open("w", newline="") as fh:
        rows = csv.writer(fh)
        rows.writerow(fields + ["kupon", "kupon_no", "decision_utc", "kickoff_iso", "odds_observed_at", "odds_source"])
        rows.writerow(row + [stem, 1, decision, kickoff, observed, "nesine_bulletin"])
    leg = dict(code=42, match=row[-1], name=row[1], key="ms|1", odds=2.0, p=.57, kickoff_iso=kickoff,
               odds_observed_at=observed, odds_source="nesine_bulletin",
               opening_reference={"source": "Pinnacle", "at": observed, "fair_prob": .55})
    (folder / f"{stem}.json").write_text(json.dumps(dict(decision_utc=decision, coupons=[{"legs":[leg]}])))

    def snapshot(clock, prob):
        time = f"{day}T{clock}:00+00:00"
        return {"generated_at": time, "matches": [{
            "code": 42, "home": "A", "away": "B", "reference": "Pinnacle",
            "kickoff_iso": f"{day}T20:00:00+00:00", "nesine_captured_utc": time,
            "ref_fetched_utc": time, "selections": [
                {"name": "MS 1", "key": "ms|1", "odds": 2.0, "fair_prob": prob,
                 "direct": True, "clv_ref_source": "Pinnacle"}],
        }]}

    (folder / "nesine_global.json").write_text(json.dumps(snapshot("18:59", .55)))
    now = dt.datetime.fromisoformat(f"{day}T19:00:00+00:00")
    ledger = tmp_path / "clv_defteri.jsonl"
    assert record_daily_picks(tmp_path, day, now=now)["added"] == 2
    close = snapshot("19:55", .62)
    assert update_closing_lines(ledger, close, now=dt.datetime.fromisoformat(f"{day}T20:00:00+00:00"))["updated_closing"] == 2
    assert not verified_coupon_closings(ledger, now=dt.datetime.fromisoformat(f"{day}T22:59:59+03:00"))
    closed = verified_coupon_closings(ledger, now=dt.datetime.fromisoformat(f"{day}T23:00:00+03:00"), date=day)
    assert len(closed) == 1 and closed[0]["clv"] == pytest.approx(.24)
    assert closed[0]["steam_delta_p"] == pytest.approx(.07)
    records = load_ledger(ledger)
    coupon = records[closed[0]["id"]]
    coupon["clv"] = .99
    from quantfoot.evaluation.clv_ledger import save_ledger
    save_ledger(tmp_path / "tampered.jsonl", records)
    assert not verified_coupon_closings(tmp_path / "tampered.jsonl", now=dt.datetime.fromisoformat(f"{day}T23:00:00+03:00"))
    summary = summarize_clv_ledger(ledger)
    assert summary["total_entries"] == summary["n_verified"] == len(load_ledger(ledger)) == 2
    assert summary["n_duplicate_verified"] == 1
    assert summary["n_with_closing_clv"] == summary["clv_report"]["n"] == summary["clv_report"]["n_units"] == 1
    assert summary["clv_report"]["p_value_one_sided"] is None


def test_small_sample_ledger_cli_renders_no_significance(tmp_path, monkeypatch, capsys):
    import sys
    from pathlib import Path

    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parents[1] / "scripts"))
    import clv_defteri

    report = clv_significance([.12])
    monkeypatch.setattr(clv_defteri, "ai_name", lambda: "test")
    monkeypatch.setattr(clv_defteri, "ai_area", lambda: tmp_path)
    monkeypatch.setattr(clv_defteri, "summarize_clv_ledger", lambda _: {
        "total_entries": 1, "n_with_closing_clv": 1, "n_settled": 0, "n_unverified": 0,
        "n_duplicate_verified": 0, "clv_report": report.__dict__, "corp_calibration": None,
    })
    monkeypatch.setattr(sys, "argv", ["clv_defteri.py", "--ozet"])
    assert clv_defteri.main() == 0
    out = capsys.readouterr().out
    assert "İstatistiksel çıkarım yok" in out
    assert "p=" not in out
