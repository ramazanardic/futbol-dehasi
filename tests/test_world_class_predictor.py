"""Pure-stdlib unit tests for the bookmaker-agnostic QuantFoot Pro forecasting engine."""

from __future__ import annotations

import datetime as dt
import json
import math
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from quantfoot.data.shot_xg_lineup import (  # noqa: E402
    PlayerImpact,
    compute_lineup_adjustments,
    compute_shot_xg,
    elo_to_1x2,
    parse_clubelo_csv,
    parse_espn_summary,
    parse_statsbomb_events,
    parse_understat_shots,
    summarize_match_shots,
)
from quantfoot.models.probability_fusion import (  # noqa: E402
    BetaCalibrator,
    TemperatureCalibrator,
    brier_score,
    devig_power,
    expected_calibration_error,
    fit_log_pool_weights,
    log_loss,
    log_opinion_pool,
    predictability_profile,
    ranked_probability_score,
)
from quantfoot.models.xg_dixon_coles import (  # noqa: E402
    HybridXGDixonColes,
    MatchObservation,
    asian_handicap_probs,
    derive_match_markets,
    score_matrix,
)
from quantfoot.predictor import MatchForecastInput, format_forecast_markdown, predict_match  # noqa: E402


class TestHybridXGDixonColes(unittest.TestCase):
    def test_score_matrix_and_markets_are_coherent(self) -> None:
        mat = score_matrix(1.75, 1.05, rho=-0.10, max_goals=10)
        total = sum(sum(row) for row in mat)
        self.assertAlmostEqual(total, 1.0, places=10)
        self.assertTrue(all(p >= 0.0 for row in mat for p in row))

        mk = derive_match_markets(1.75, 1.05, rho=-0.10)
        p1x2 = mk["1x2"]["home"] + mk["1x2"]["draw"] + mk["1x2"]["away"]
        self.assertAlmostEqual(p1x2, 1.0, places=10)
        self.assertAlmostEqual(mk["double_chance"]["1X"], mk["1x2"]["home"] + mk["1x2"]["draw"], places=10)
        self.assertAlmostEqual(mk["btts"]["yes"] + mk["btts"]["no"], 1.0, places=10)
        self.assertAlmostEqual(mk["over_under"]["2.5"]["over"] + mk["over_under"]["2.5"]["under"], 1.0, places=10)

        # Quarter-line Asian Handicap probabilities must sum cleanly to 1.0
        ah = asian_handicap_probs(mat, -0.75, side="home")
        self.assertAlmostEqual(ah["win"] + ah["half_win"] + ah["push"] + ah["half_loss"] + ah["loss"], 1.0, places=10)

    def test_fit_recovers_team_strength_and_promoted_prior(self) -> None:
        base = dt.date(2026, 8, 1)
        obs = []
        teams = ["Titans", "Solid", "Mid", "Relegation"]
        # Titans dominate both goals and xG; Relegation struggle
        strength = {"Titans": 2.3, "Solid": 1.5, "Mid": 1.2, "Relegation": 0.7}
        day = 0
        for _ in range(4):
            for h in teams:
                for a in teams:
                    if h == a:
                        continue
                    day += 2
                    hg = max(0.0, strength[h] + 0.35 - 0.35 * strength[a])
                    ag = max(0.0, strength[a] - 0.30 * strength[h] + 0.25)
                    obs.append(
                        MatchObservation(
                            home=h,
                            away=a,
                            home_goals=round(hg),
                            away_goals=round(ag),
                            home_xg=hg,
                            away_xg=ag,
                            date=base + dt.timedelta(days=day),
                        )
                    )
        model = HybridXGDixonColes(xi=0.0015, xg_weight=0.65).fit(obs)
        lam_h, lam_a = model.expected_goals("Titans", "Relegation")
        self.assertGreater(lam_h, lam_a + 0.8)

        # Newly promoted club receives conservative lower prior than average unseen club
        p_att, p_def, _ = model.team_params("NewClub", promoted=True)
        n_att, n_def, _ = model.team_params("NewClub", promoted=False)
        self.assertLess(p_att, n_att)
        self.assertGreater(p_def, n_def)


class TestShotXGAndLineupEngine(unittest.TestCase):
    def test_shot_xg_geometry_and_context_monotonicity(self) -> None:
        close_central = compute_shot_xg(114, 40)
        mid_central = compute_shot_xg(104, 40)
        far_wide = compute_shot_xg(92, 60)
        self.assertGreater(close_central, mid_central)
        self.assertGreater(mid_central, far_wide)
        self.assertEqual(compute_shot_xg(108, 40, situation="penalty"), 0.78)
        self.assertGreater(
            compute_shot_xg(110, 40, big_chance=True),
            compute_shot_xg(110, 40, big_chance=False),
        )
        self.assertLess(
            compute_shot_xg(112, 40, body_part="header"),
            compute_shot_xg(112, 40, body_part="foot"),
        )

        summary = summarize_match_shots(
            [
                {"x": 114, "y": 40, "big_chance": True},
                {"x": 108, "y": 40, "situation": "penalty"},
            ]
        )
        self.assertEqual(summary["shots"], 2.0)
        self.assertGreater(summary["xg"], summary["npxg"])
        self.assertAlmostEqual(summary["xg"] - summary["npxg"], 0.78, places=4)

    def test_lineup_and_fatigue_adjustments_are_directional_and_bounded(self) -> None:
        home_out = [
            PlayerImpact("Star Striker", "ST", status="out", minutes_share=0.95, xg_xa_per90=0.85, importance=1.4),
            PlayerImpact("First GK", "GK", status="out", minutes_share=1.0, importance=1.3),
        ]
        adj = compute_lineup_adjustments(
            home_players=home_out,
            away_players=[],
            home_rest_days=2.0,
            away_rest_days=7.0,
            home_european_midweek=True,
        )
        self.assertLess(adj["home_xg_mult"], 0.90)
        self.assertGreater(adj["away_xg_mult"], 1.08)
        self.assertGreaterEqual(adj["home_xg_mult"], 0.72)
        self.assertLessEqual(adj["away_xg_mult"], 1.28)
        self.assertTrue(adj["home_key_absences"])

    def test_open_data_parsers_statsbomb_understat_espn_clubelo(self) -> None:
        sb = parse_statsbomb_events(
            [
                {
                    "type": {"name": "Starting XI"},
                    "team": {"name": "Arsenal"},
                    "tactics": {"lineup": [{"player": {"name": "Raya"}, "position": {"name": "Goalkeeper"}}]},
                },
                {
                    "type": {"name": "Shot"},
                    "team": {"name": "Arsenal"},
                    "location": [112.0, 41.0],
                    "shot": {"statsbomb_xg": 0.34, "body_part": {"name": "Right Foot"}, "type": {"name": "Open Play"}},
                },
            ]
        )
        self.assertEqual(sb["lineups"]["Arsenal"][0]["name"], "Raya")
        self.assertAlmostEqual(sb["shots"]["Arsenal"]["npxg"], 0.34, places=4)

        us = parse_understat_shots({"h": [{"X": "0.91", "Y": "0.50", "xG": "0.42", "situation": "OpenPlay"}], "a": []})
        self.assertAlmostEqual(us["home"]["xg"], 0.42, places=4)

        espn = parse_espn_summary(
            {
                "rosters": [
                    {
                        "homeAway": "home",
                        "team": {"displayName": "Arsenal"},
                        "roster": [
                            {"starter": True, "athlete": {"displayName": f"P{i}"}, "position": {"abbreviation": "M"}}
                            for i in range(11)
                        ],
                    }
                ]
            }
        )
        self.assertTrue(espn["home"]["confirmed_xi"])

        elos = parse_clubelo_csv("Rank,Club,Country,Level,Elo,From,To\n1,Arsenal,ENG,1,2010.5,2026-12-07,2026-12-08\n")
        self.assertAlmostEqual(elos["arsenal"], 2010.5)
        e1x2 = elo_to_1x2(2000, 1800)
        self.assertAlmostEqual(e1x2["home"] + e1x2["draw"] + e1x2["away"], 1.0, places=10)
        self.assertGreater(e1x2["home"], e1x2["away"])


class TestProbabilityFusionCalibrationAndPredictor(unittest.TestCase):
    def test_devig_power_and_log_opinion_pool_and_weight_learning(self) -> None:
        fair = devig_power([1.70, 3.80, 5.20])
        self.assertAlmostEqual(sum(fair), 1.0, places=10)
        # FLB property: favorite receives slightly higher prob than naive multiplicative
        inv = [1 / 1.70, 1 / 3.80, 1 / 5.20]
        naive_fav = inv[0] / sum(inv)
        self.assertGreater(fair[0], naive_fav)

        fused = log_opinion_pool([[0.60, 0.25, 0.15], [0.50, 0.30, 0.20]], [0.5, 0.5])
        self.assertAlmostEqual(sum(fused), 1.0, places=10)
        self.assertTrue(0.50 < fused[0] < 0.60)

        # Model 0 is accurate, Model 1 is near-uniform noise -> learned weight favors Model 0
        m0 = [[0.72, 0.18, 0.10], [0.15, 0.25, 0.60], [0.68, 0.20, 0.12], [0.12, 0.23, 0.65]] * 10
        m1 = [[0.34, 0.33, 0.33]] * 40
        y = [0, 2, 0, 2] * 10
        weights = fit_log_pool_weights([m0, m1], y, metric="rps")
        self.assertAlmostEqual(sum(weights), 1.0, places=6)
        self.assertGreater(weights[0], 0.70)
        self.assertLess(ranked_probability_score(m0, y), ranked_probability_score(m1, y))

    def test_temperature_and_beta_calibrators_improve_overconfident_forecasts(self) -> None:
        overconf = [[0.95, 0.03, 0.02]] * 14 + [[0.95, 0.03, 0.02]] * 6
        outcomes = [0] * 14 + [1] * 3 + [2] * 3
        before_ll = log_loss(overconf, outcomes)
        tc = TemperatureCalibrator().fit(overconf, outcomes)
        after = [tc.transform_one(p) for p in overconf]
        self.assertGreater(tc.temperature, 1.0)
        self.assertLess(log_loss(after, outcomes), before_ll)
        self.assertLess(brier_score(after, outcomes), brier_score(overconf, outcomes))

        bin_p = [0.90] * 20
        bin_y = [1] * 12 + [0] * 8
        bc = BetaCalibrator().fit(bin_p, bin_y)
        cal_p = [bc.transform_one(p) for p in bin_p]
        self.assertLess(expected_calibration_error(cal_p, bin_y), expected_calibration_error(bin_p, bin_y))

    def test_end_to_end_predict_match_and_cli(self) -> None:
        inp = MatchForecastInput(
            home="Arsenal",
            away="Chelsea",
            league="Premier League",
            home_xg=1.90,
            away_xg=0.95,
            home_elo=1985,
            away_elo=1840,
            sharp_1x2_odds=(1.68, 3.95, 5.10),
            sharp_ou25_odds=(1.82, 2.02),
            home_absences=(PlayerImpact("Key CB", "CB", status="out", minutes_share=0.90),),
            away_rest_days=2.0,
        )
        res = predict_match(inp)
        c = res["calibrated_1x2"]
        self.assertAlmostEqual(c["home"] + c["draw"] + c["away"], 1.0, places=3)
        self.assertGreater(c["home"], c["away"])
        self.assertIn(res["uncertainty"]["tier"], ("Yüksek Güven", "Orta Güven", "Yüksek Belirsizlik"))

        md = format_forecast_markdown(res)
        self.assertIn("Arsenal - Chelsea", md)
        self.assertIn("Tahmin Güveni", md)

        # CLI smoke test
        proc = subprocess.run(
            [
                sys.executable,
                str(ROOT / "scripts" / "mac_tahmin.py"),
                "--home",
                "Arsenal",
                "--away",
                "Chelsea",
                "--home-xg",
                "1.85",
                "--away-xg",
                "1.05",
                "--sharp-1x2",
                "1.72",
                "3.85",
                "4.90",
                "--json",
            ],
            capture_output=True,
            text=True,
            check=True,
        )
        payload = json.loads(proc.stdout)
        self.assertEqual(payload["match"], "Arsenal - Chelsea")
        self.assertGreater(payload["calibrated_1x2"]["home"], 0.45)

    def test_predictability_profile_distinguishes_clear_vs_balanced_match(self) -> None:
        clear = predictability_profile([0.82, 0.12, 0.06], market_1x2=[0.80, 0.13, 0.07])
        even = predictability_profile([0.35, 0.32, 0.33], market_1x2=[0.34, 0.33, 0.33])
        self.assertGreater(clear["confidence_score"], even["confidence_score"])
        self.assertEqual(clear["tier"], "Yüksek Güven")
        self.assertEqual(even["tier"], "Yüksek Belirsizlik")


class TestBivariatePoissonPiRatingsAndWalkForward(unittest.TestCase):
    def _synthetic_season(self) -> list[MatchObservation]:
        base = dt.date(2026, 8, 15)
        teams = ["Alpha", "Beta", "Gamma", "Delta", "Epsilon", "Zeta"]
        strength = {"Alpha": 2.1, "Beta": 1.8, "Gamma": 1.4, "Delta": 1.2, "Epsilon": 0.9, "Zeta": 0.7}
        rows: list[MatchObservation] = []
        day = 0
        for rnd in range(2):
            for i, h in enumerate(teams):
                for j, a in enumerate(teams):
                    if i == j:
                        continue
                    lh = max(0.3, strength[h] + 0.35 - 0.35 * strength[a])
                    la = max(0.3, strength[a] - 0.35 * strength[h] + 0.25)
                    hg = int(round(lh + (0.3 if (i + j + rnd) % 3 == 0 else -0.2)))
                    ag = int(round(la + (0.2 if (i * 2 + j) % 4 == 0 else -0.1)))
                    rows.append(
                        MatchObservation(
                            home=h,
                            away=a,
                            home_goals=max(0, hg),
                            away_goals=max(0, ag),
                            date=base + dt.timedelta(days=day),
                            home_xg=round(lh, 2),
                            away_xg=round(la, 2),
                        )
                    )
                    day += 2
        return rows

    def test_bivariate_poisson_matrix_covariance_and_fit(self) -> None:
        from quantfoot.models.bivariate_poisson import (
            BivariatePoissonModel,
            bivariate_poisson_matrix,
            expected_points_from_matrix,
        )

        indep = bivariate_poisson_matrix(1.5, 1.2, lambda3=0.0, diag_inflation=0.0)
        corr = bivariate_poisson_matrix(1.5, 1.2, lambda3=0.25, diag_inflation=0.0)
        self.assertAlmostEqual(sum(sum(r) for r in corr), 1.0, places=9)
        # Positive shared tempo lambda3 shifts mass toward draws & simultaneous scoring (e.g. 2-2)
        self.assertGreater(corr[2][2], indep[2][2])
        xpts = expected_points_from_matrix(corr)
        self.assertTrue(2.0 <= xpts["home_xpts"] + xpts["away_xpts"] <= 3.001)
        self.assertGreater(xpts["home_xpts"], xpts["away_xpts"])

        season = self._synthetic_season()
        bp = BivariatePoissonModel().fit(season, iterations=20)
        pred = bp.predict_match("Alpha", "Zeta")
        self.assertGreater(pred["1x2"]["home"], pred["1x2"]["away"])
        self.assertEqual(len(pred["matrix_5x5"]), 5)

    def test_pi_ratings_home_away_spillover_and_predictor_integration(self) -> None:
        from quantfoot.models.pi_ratings import PiRatingsModel

        season = self._synthetic_season()
        pi = PiRatingsModel().fit(season)
        board = pi.leaderboard(top_n=6)
        self.assertEqual(board[0]["team"], "Alpha")
        self.assertEqual(board[-1]["team"], "Zeta")
        # Separate Home and Away ratings tracked
        rh, ra = pi.get_rating("Alpha")
        self.assertGreater(rh, 0.0)
        self.assertGreater(ra, 0.0)

        res = predict_match(
            MatchForecastInput(home="Alpha", away="Zeta", home_xg=2.0, away_xg=0.8),
            pi_model=pi,
        )
        self.assertIn("pi_ratings", res["sources"])
        self.assertIn("bivariate_poisson", res["sources"])
        self.assertIsNotNone(res["model_components"]["pi_ratings_1x2"])
        self.assertIsNotNone(res["model_components"]["bivariate_poisson_1x2"])

    def test_walk_forward_benchmark_runs_out_of_sample(self) -> None:
        from quantfoot.evaluation.walk_forward import walk_forward_benchmark

        season = self._synthetic_season()
        report = walk_forward_benchmark(season, min_train=24, refit_every=12)
        self.assertEqual(report["evaluated_matches"], len(season) - 24)
        self.assertIn(report["best_model_by_rps"], report["models"])
        for name in ("dixon_coles", "bivariate_poisson", "pi_ratings", "ensemble_log_pool"):
            m = report["models"][name]
            self.assertTrue(0.0 <= m["rps"] <= 1.0)
            self.assertTrue(0.0 <= m["brier"] <= 2.0)
            self.assertGreater(m["log_loss"], 0.0)

    def test_live_fixtures_parser_and_ssrf_guard(self) -> None:
        from quantfoot.data.live_fixtures import _safe_fetch_text, parse_espn_league_events

        with self.assertRaises(ValueError):
            _safe_fetch_text("http://127.0.0.1:8080/secret")
        with self.assertRaises(ValueError):
            _safe_fetch_text("https://evil.example.com/api")

        sample = {
            "events": [
                {
                    "id": "999001",
                    "date": "2026-12-08T19:45:00Z",
                    "competitions": [
                        {
                            "status": {"type": {"state": "pre", "shortDetail": "19:45 UTC"}},
                            "competitors": [
                                {
                                    "homeAway": "home",
                                    "team": {"displayName": "Arsenal"},
                                    "records": [{"name": "overall", "summary": "11-2-1"}],
                                    "form": "WWWDW",
                                },
                                {
                                    "homeAway": "away",
                                    "team": {"displayName": "Everton"},
                                    "records": [{"name": "overall", "summary": "3-5-6"}],
                                    "form": "LDLDL",
                                },
                            ],
                            "odds": [
                                {
                                    "homeTeamOdds": {"moneyLine": -250},
                                    "drawOdds": {"moneyLine": 380},
                                    "awayTeamOdds": {"moneyLine": 650},
                                }
                            ],
                        }
                    ],
                }
            ]
        }
        parsed = parse_espn_league_events(sample, "eng.1", "Premier League")
        self.assertEqual(len(parsed), 1)
        f = parsed[0]
        self.assertEqual(f["home_team"], "Arsenal")
        self.assertGreater(f["forecast"]["1x2"]["home"], 0.60)
        self.assertIsNotNone(f["sharp_1x2_odds"])


if __name__ == "__main__":
    unittest.main()
