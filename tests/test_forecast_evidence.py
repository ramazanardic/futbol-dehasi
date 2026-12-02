import csv
import datetime as dt
import json

import pytest

from quantfoot.evaluation.clv_ledger import (
    load_ledger, record_daily_picks, summarize_clv_ledger, update_closing_lines,
)

DAY = "2026-11-26"
OPEN = dt.datetime.fromisoformat(DAY + "T19:00:00+00:00")
KICK = DAY + "T20:00:00+00:00"


def payload(stamp, *, source="Pinnacle", key="ms:1", p=.55, direct=True, kickoff=KICK):
    return {"generated_at": stamp, "matches": [{
        "code": 42, "nesine_captured_utc": stamp, "kickoff_iso": kickoff, "home": "A", "away": "B",
        "reference": source, "ref_fetched_utc": stamp,
        "selections": [{"name": "MS 1", "key": key, "odds": 2.,
                        "fair_prob": p, "direct": direct, "clv_ref_source": source if direct else None}],
    }]}


@pytest.fixture
def forecast(tmp_path):
    day = tmp_path / DAY
    day.mkdir()
    rows = day / "mac_tahminleri.csv"
    with rows.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["nesine_kodu", "secim_adi", "nesine_oran", "olasilik", "mac"])
        w.writerow([42, "MS 1", 2, .57, "A - B"])
    ng = day / "nesine_global.json"
    ng.write_text(json.dumps(payload(DAY + "T18:55:00+00:00")))
    return tmp_path, ng, tmp_path / "clv_defteri.jsonl"


def test_old_csv_may_not_be_backfilled_as_prematch(forecast):
    root, _, _ = forecast
    result = record_daily_picks(root, DAY, now=OPEN + dt.timedelta(hours=1))
    assert result["added"] == 0


def test_model_probability_never_becomes_market_quote(forecast):
    root, ng, ledger = forecast
    ng.write_text(json.dumps(payload(DAY + "T18:55:00+00:00", direct=False)))
    assert record_daily_picks(root, DAY, now=OPEN)["added"] == 1
    row = next(iter(load_ledger(ledger).values()))
    assert row["p_model"] == .57 and row["p_open_sharp"] is None
    assert len(row["forecast_sha256"]) == 64
    assert update_closing_lines(ledger, payload(DAY + "T19:55:00+00:00"))["updated_closing"] == 0


@pytest.mark.parametrize("stamp, kwargs", [
    ("20:00", {}),
    ("20:05", {}),
    ("19:55", {"source": "Betfair"}),
    ("19:55", {"key": "alt-line:1"}),
    ("19:55", {"kickoff": DAY + "T21:00:00+00:00"}),
    ("19:55", {"direct": False}),
    ("18:56", {}),
    ("19:21", {}),
])
def test_unverified_close_is_rejected(forecast, stamp, kwargs):
    root, _, ledger = forecast
    assert record_daily_picks(root, DAY, now=OPEN)["added"] == 1
    bad = payload(DAY + "T" + stamp + ":00+00:00", p=.62, **kwargs)
    assert update_closing_lines(ledger, bad)["updated_closing"] == 0
    assert summarize_clv_ledger(ledger)["n_with_closing_clv"] == 0


def test_verified_close_is_latest_and_forecast_is_frozen(forecast):
    root, ng, ledger = forecast
    assert record_daily_picks(root, DAY, now=OPEN)["added"] == 1
    ng.write_text(json.dumps(payload(DAY + "T19:05:00+00:00", p=.59)))
    assert record_daily_picks(root, DAY, now=OPEN + dt.timedelta(minutes=6))["added"] == 0
    assert update_closing_lines(ledger, payload(DAY + "T19:58:00+00:00", p=.62))["updated_closing"] == 1
    assert update_closing_lines(ledger, payload(DAY + "T19:55:00+00:00", p=.61))["updated_closing"] == 0
    row = next(iter(load_ledger(ledger).values()))
    assert row["p_open_sharp"] == .55 and row["clv"] == .24 and row["steam_delta_p"] == .07


def test_legacy_values_are_retained_but_excluded(forecast):
    _, _, ledger = forecast
    ledger.write_text(json.dumps({"id": "legacy", "clv": .24, "won": True,
                                  "p_model": .57, "flat_pnl": 1.}))
    summary = summarize_clv_ledger(ledger)
    assert summary["n_unverified"] == 1
    assert summary["n_with_closing_clv"] == summary["n_settled"] == 0
    assert load_ledger(ledger)["legacy"]["clv"] == .24


def test_invalid_final_score_does_not_settle_or_lower_roi(forecast):
    from quantfoot.evaluation.clv_ledger import settle_ledger

    root, _, ledger = forecast
    assert record_daily_picks(root, DAY, now=OPEN)["added"] == 1
    assert settle_ledger(ledger, {42: {"completed": True, "ht": [3, 0], "ft90": [2, 1]}})["settled"] == 0
    assert summarize_clv_ledger(ledger)["flat_roi"] is None
