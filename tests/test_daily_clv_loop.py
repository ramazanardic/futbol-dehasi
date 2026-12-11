"""Unit tests for the closed-loop Daily Calibration & CLV Tracker."""

from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.evaluation.daily_clv_loop import DailyCalibrationLoop, compute_clv_1x2  # noqa: E402


class TestDailyCalibrationCLVLoop(unittest.TestCase):
    def setUp(self):
        clock = patch("quantfoot.evaluation.daily_clv_loop._utc_now_iso", return_value="2026-11-01T00:00:00Z")
        self.clock = clock.start()
        self.addCleanup(clock.stop)

    def test_compute_clv_1x2_positive_when_closing_moves_toward_model_pick(self) -> None:
        # Opening sharp odds imply ~45% home, model estimates 55% home, closing sharp shortens toward home (~52%)
        clv = compute_clv_1x2(
            opening_odds=[2.15, 3.45, 3.65],
            closing_odds=[1.88, 3.60, 4.40],
            model_1x2={"home": 0.55, "draw": 0.25, "away": 0.20},
        )
        self.assertEqual(clv["best_model_side"], "home")
        self.assertGreater(clv["best_model_clv_pp"], 0.04)
        self.assertGreater(clv["best_model_clv_rel"], 0.08)

        # Reject non-finite or <= 1.01 odds
        with self.assertRaises(ValueError):
            compute_clv_1x2([1.0, 3.5, 4.0], [1.9, 3.5, 4.0])
        with self.assertRaises(ValueError):
            compute_clv_1x2([2.0, float("nan"), 4.0], [1.9, 3.5, 4.0])

    def test_record_preserve_opening_settle_and_summary(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            loop = DailyCalibrationLoop(
                ledger_path=Path(td) / "ledger.jsonl",
                state_path=Path(td) / "state.json",
            )
            rec = loop.record_forecast(
                match_id="m-101",
                date="2026-12-09",
                kickoff_utc="2026-12-09T20:00:00Z",
                league="Premier League",
                home="Arsenal",
                away="Chelsea",
                model_1x2={"home": 0.56, "draw": 0.24, "away": 0.20},
                components={
                    "dixon_coles_1x2": {"home": 0.54, "draw": 0.25, "away": 0.21},
                    "pi_ratings_1x2": {"home": 0.52, "draw": 0.26, "away": 0.22},
                },
                opening_sharp_odds=[1.90, 3.60, 4.20],
            )
            self.assertEqual(rec["opening_sharp_odds"], [1.9, 3.6, 4.2])

            # Re-recording must NOT overwrite original opening odds or timestamp
            rec2 = loop.record_forecast(
                match_id="m-101",
                date="2026-12-09",
                kickoff_utc="2026-12-09T20:00:00Z",
                league="Premier League",
                home="Arsenal",
                away="Chelsea",
                model_1x2={"home": 0.58, "draw": 0.23, "away": 0.19},
                opening_sharp_odds=[1.75, 3.80, 4.80],
            )
            self.assertEqual(rec2["opening_sharp_odds"], [1.9, 3.6, 4.2])
            self.assertEqual(rec2["recorded_at_utc"], rec["recorded_at_utc"])

            self.assertEqual(rec2["model_1x2"], rec["model_1x2"])
            self.assertEqual(rec2["revisions"][0]["model_1x2"]["home"], 0.58)

            # Closing odds -> positive CLV
            upd = loop.update_closing_odds("m-101", [1.74, 3.85, 4.85])
            self.assertIsNotNone(upd["clv"])
            self.assertGreater(upd["clv"]["best_model_clv_pp"], 0.0)

            # Settle finished score -> proper scoring metrics computed
            settled = loop.settle_result("m-101", 2, 1)
            self.assertEqual(settled["metrics"]["outcome"], 0)
            self.assertLess(settled["metrics"]["ensemble"]["rps"], 0.25)
            self.assertIn("dixon_coles", settled["metrics"]["components"])

            summary = loop.summary()
            self.assertEqual(summary["total_records"], 1)
            self.assertEqual(summary["settled_count"], 1)
            self.assertEqual(summary["clv_tracked_count"], 1)
            self.assertGreater(summary["mean_best_clv_pp"], 0.0)
            self.assertEqual(summary["positive_clv_rate"], 1.0)
            self.assertIn("dixon_coles", summary["component_rps"])

    def test_recalibrate_guardrail_blocks_small_sample_and_promotes_improvement(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            loop = DailyCalibrationLoop(
                ledger_path=Path(td) / "ledger.jsonl",
                state_path=Path(td) / "state.json",
            )
            # Too few settled matches -> never promotes
            loop.record_forecast(
                match_id="small-1",
                date="2026-12-01",
                kickoff_utc="2026-12-01T20:00:00Z",
                league="Test",
                home="A",
                away="B",
                model_1x2=[0.5, 0.3, 0.2],
            )
            loop.settle_result("small-1", 1, 0)
            res_small = loop.recalibrate(min_settled=10)
            self.assertFalse(res_small["promoted"])
            self.assertIn("insufficient_settled", res_small["reason"])

            # Seed 24 settled matches where dixon_coles is sharp & accurate while gas_poisson is noisy,
            # and overconfident ensemble benefits from temperature calibration + weight re-balancing.
            for idx in range(24):
                outcome = idx % 3
                if outcome == 0:
                    hg, ag = 2, 0
                    good = [0.68, 0.20, 0.12]
                    noisy = [0.34, 0.33, 0.33]
                    overconf = [0.95, 0.03, 0.02] if idx % 4 != 0 else [0.05, 0.05, 0.90]
                elif outcome == 1:
                    hg, ag = 1, 1
                    good = [0.22, 0.56, 0.22]
                    noisy = [0.35, 0.30, 0.35]
                    overconf = [0.04, 0.92, 0.04] if idx % 4 != 0 else [0.90, 0.05, 0.05]
                else:
                    hg, ag = 0, 2
                    good = [0.12, 0.20, 0.68]
                    noisy = [0.33, 0.33, 0.34]
                    overconf = [0.02, 0.03, 0.95] if idx % 4 != 0 else [0.90, 0.05, 0.05]
                mid = f"cal-{idx}"
                loop.record_forecast(
                    match_id=mid,
                    date=f"2026-11-{(idx % 28) + 1:02d}",
                    kickoff_utc=f"2026-11-{(idx % 28) + 1:02d}T20:00:00Z",
                    league="Test League",
                    home=f"H{idx}",
                    away=f"A{idx}",
                    model_1x2=overconf,
                    components={
                        "dixon_coles_1x2": good,
                        "gas_poisson_1x2": noisy,
                    },
                )
                loop.settle_result(mid, hg, ag)

            res = loop.recalibrate(min_settled=15, shrink_toward_prior=0.25)
            self.assertTrue(res["promoted"], f"Expected promotion, got: {res}")
            self.assertLess(res["candidate_log_loss"], res["baseline_log_loss"])
            self.assertGreater(
                res["state"]["weights"]["dixon_coles"],
                res["state"]["weights"]["gas_poisson"],
            )
            self.assertTrue((Path(td) / "state.json").exists())

    def test_cli_runner_status_and_settlement(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            ledger = Path(td) / "cli_ledger.jsonl"
            state = Path(td) / "cli_state.json"
            loop = DailyCalibrationLoop(ledger_path=ledger, state_path=state)
            loop.record_forecast(
                match_id="cli-1",
                date="2026-12-09",
                kickoff_utc="2026-12-09T20:00:00Z",
                league="Super Lig",
                home="Galatasaray",
                away="Fenerbahce",
                model_1x2=[0.46, 0.28, 0.26],
                opening_sharp_odds=[2.20, 3.40, 3.40],
            )
            proc = subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "scripts" / "gunluk_kalibrasyon_dongusu.py"),
                    "--ledger",
                    str(ledger),
                    "--state",
                    str(state),
                    "--closing-odds",
                    "cli-1",
                    "2.05",
                    "3.50",
                    "3.70",
                    "--settle-match",
                    "cli-1",
                    "2",
                    "1",
                    "--status",
                ],
                capture_output=True,
                text=True,
                check=True,
                env={"PYTHONPATH": str(ROOT / "src")},
            )
            payload = json.loads(proc.stdout)
            self.assertEqual(payload["summary"]["settled_count"], 1)
            self.assertGreater(payload["summary"]["mean_best_clv_pp"], 0.0)


if __name__ == "__main__":
    unittest.main()


def test_live_recording_excludes_started_and_unverified_fixtures(tmp_path, monkeypatch, capsys):
    import gunluk_kalibrasyon_dongusu as runner

    forecast = {"1x2": {"home": .5, "draw": .3, "away": .2}}
    future = "2026-12-11T12:00:00+00:00"
    now = "2026-12-11T12:00:00+03:00"
    monkeypatch.setattr("quantfoot.evaluation.daily_clv_loop._utc_now_iso", lambda: now)
    fixtures = [
        {"id": str(i), "state": phase, "kickoff_utc": kickoff, "forecast": forecast}
        for i, (phase, kickoff) in enumerate([
            ("pre", future), ("in", future), ("post", future), ("pre", now),
            ("pre", "2026-12-11T08:59:00Z"), ("pre", None), ("pre", "invalid"),
            ("pre", "2026-12-11T14:00:00"), ("unknown", future)])
    ]
    monkeypatch.setattr(runner, "fetch_live_fixtures", lambda date_iso: {"fixtures": fixtures})
    path = tmp_path / "ledger"
    runner.main(["--record-live", "--ledger", str(path)])
    result = json.loads(capsys.readouterr().out)
    assert result["recorded_live"] == 1 and result["skipped_outside_prematch"] == 8
    assert json.loads(path.read_text())["match_id"] == "0"


def test_closed_forecast_is_immutable(tmp_path, monkeypatch):
    import pytest
    from quantfoot.evaluation.daily_clv_loop import ForecastWindowClosed

    monkeypatch.setattr("quantfoot.evaluation.daily_clv_loop._utc_now_iso", lambda: "2026-12-11T09:00:00Z")
    ledger = tmp_path / "records.jsonl"
    loop = DailyCalibrationLoop(ledger_path=ledger)
    args = dict(match_id="m", date="2026-12-11", home="A", away="B", league="E0",
                kickoff_utc="2026-12-11T12:00:00Z")
    loop.record_forecast(**args, model_1x2=[.5,.3,.2])
    loop.settle_result("m", 2, 0)
    before = ledger.read_bytes()
    with pytest.raises(ForecastWindowClosed):
        loop.record_forecast(**args, model_1x2=[.9,.05,.05])
    assert ledger.read_bytes() == before
