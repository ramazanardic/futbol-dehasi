"""Pure-stdlib unit tests for the bookmaker-agnostic QuantFoot Pro forecasting engine."""

from __future__ import annotations

import datetime as dt
import json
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
        self.assertEqual(len(f["forecast"]["ht_ft"]), 9)
        self.assertAlmostEqual(sum(f["forecast"]["ht_ft"].values()), 1, places=4)
        self.assertIsNotNone(f["sharp_1x2_odds"])

    def test_algorithm_audit_regressions(self) -> None:
        from quantfoot.models.bivariate_poisson import BivariatePoissonModel, bivariate_poisson_matrix
        from quantfoot.models.pi_ratings import PiRatingsModel
        from quantfoot.models.xg_dixon_coles import effective_rho, score_matrix

        # 1. No future data leakage when as_of is passed to BivariatePoissonModel & PiRatingsModel
        m_past = MatchObservation("Strong", "Weak", 3, 0, dt.date(2026, 9, 1))
        m_future = MatchObservation("Strong", "Weak", 0, 5, dt.date(2026, 12, 1))
        bp = BivariatePoissonModel().fit([m_past, m_future], as_of=dt.date(2026, 10, 1))
        lh, la = bp.predict_lambdas("Strong", "Weak")
        self.assertGreater(lh, la)

        pi = PiRatingsModel().fit([m_past, m_future], as_of=dt.date(2026, 10, 1))
        self.assertGreater(pi.overall_rating("Strong"), pi.overall_rating("Weak"))

        # 2. Dixon-Coles effective_rho prevents tau collapse on extreme lambdas
        eff_r = effective_rho(5.0, 0.2, -0.35)
        self.assertAlmostEqual(eff_r, -0.19, places=6)
        mat_dc = score_matrix(5.0, 0.2, rho=-0.35)
        self.assertGreater(mat_dc[0][1], 1e-5)

        # 3. Bivariate Poisson diagonal inflation preserves expected goal mean on high-xG matches
        mat_bp = bivariate_poisson_matrix(4.0, 4.0, lambda3=0.5, diag_inflation=0.20, max_goals=14)
        eh = sum(h * mat_bp[h][a] for h in range(len(mat_bp)) for a in range(len(mat_bp)))
        self.assertLess(abs(eh - 4.0), 0.08)

        # 4. api_bridge respects explicit 0.0 for rho and bivariate_lambda3
        proc = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "api_bridge.py"), "predict"],
            input=json.dumps({"home": "A", "away": "B", "home_xg": 1.6, "away_xg": 1.1, "rho": 0.0, "bivariate_lambda3": 0.0}),
            capture_output=True,
            text=True,
            check=True,
        )
        out = json.loads(proc.stdout)
        self.assertEqual(out["markets"]["rho"], 0.0)

        # 5. Backwards-compatible DiagonalBivariatePoisson wrapper for cli.py & test_models.py
        from quantfoot.models.bivariate_poisson import DiagonalBivariatePoisson

        dibp = DiagonalBivariatePoisson(xi=0.002, l2_reg=0.1).fit(
            ["A", "B", "A", "C", "B", "C", "A", "B"],
            ["B", "A", "C", "A", "C", "B", "B", "C"],
            [2, 0, 3, 1, 1, 0, 2, 1],
            [0, 1, 0, 2, 1, 1, 1, 0],
            [40, 35, 30, 25, 20, 15, 10, 5],
        )
        dmat = dibp.score_matrix("A", "C")
        self.assertAlmostEqual(sum(sum(row) for row in dmat), 1.0, places=9)
        p1x2 = dibp.predict_1x2("A", "C")
        self.assertAlmostEqual(sum(p1x2), 1.0, places=9)
        self.assertGreater(p1x2[0], p1x2[2])

    def test_open_matchday_adapter_parsers_ssrf_and_forecast(self) -> None:
        from quantfoot.data.open_matchday import (
            _validate_open_matchday_url,
            estimate_corners_and_cards,
            estimate_shot_proxy_xg,
            forecast_from_league_data,
            parse_fixtures_csv,
            parse_odds_1x2_steam_csv,
            parse_odds_fixtures_csv,
            parse_results_csv,
            validate_league_code,
        )

        # 1. SSRF & League code input validation
        with self.assertRaises(ValueError):
            validate_league_code("../etc/passwd")
        with self.assertRaises(ValueError):
            validate_league_code("ENG_1/../../evil")
        self.assertEqual(validate_league_code("TUR_1_super-lig"), "TUR_1_super-lig")

        with self.assertRaises(ValueError):
            _validate_open_matchday_url("http://raw.githubusercontent.com/oladeeayo/open-matchday/master/build_summary.json")
        with self.assertRaises(ValueError):
            _validate_open_matchday_url("https://evil.example.com/oladeeayo/open-matchday/master/build_summary.json")
        with self.assertRaises(ValueError):
            _validate_open_matchday_url("https://raw.githubusercontent.com/other/repo/master/data.csv")
        self.assertTrue(
            _validate_open_matchday_url(
                "https://raw.githubusercontent.com/oladeeayo/open-matchday/master/data/TUR_1_super-lig/results_2627.csv"
            ).startswith("https://raw.githubusercontent.com/")
        )

        # 2. Calibrated shot-volume proxy xG (empty => None, never 0)
        self.assertIsNone(estimate_shot_proxy_xg(None, None))
        pxg_dom = estimate_shot_proxy_xg(20, 8)
        pxg_weak = estimate_shot_proxy_xg(4, 1)
        self.assertIsNotNone(pxg_dom)
        self.assertIsNotNone(pxg_weak)
        self.assertGreater(pxg_dom, 2.0)
        self.assertLess(pxg_weak, 0.6)

        # 3. Real-schema CSV parsing + team profiles + steam + corners/cards + full DC+BP+Pi league forecast
        teams = ["Alpha", "Beta", "Gamma", "Delta", "Epsilon", "Zeta"]
        rows = [
            "gw,date,time,home,away,ft_home,ft_away,ft_result,ht_home,ht_away,ht_result,"
            "home_shots,away_shots,home_target,away_target,home_fouls,away_fouls,"
            "home_corners,away_corners,home_corners_1h,away_corners_1h,home_corners_2h,away_corners_2h,"
            "home_yellow,away_yellow,home_red,away_red,goal_minutes,source"
        ]
        day = 1
        for i, h in enumerate(teams):
            for j, a in enumerate(teams):
                if i == j:
                    continue
                gh = 2 if i < j else 1
                ga = 0 if i < j else 1
                res_char = "H" if gh > ga else ("A" if ga > gh else "D")
                d_str = f"2026-09-{day:02d}" if day <= 28 else f"2026-10-{(day - 28):02d}"
                day += 1
                rows.append(
                    f"1,{d_str},18:00,{h},{a},{gh},{ga},{res_char},1,0,H,"
                    f"{16 - i},{8 + i},{6 if i < j else 3},{2 if i < j else 4},10,12,"
                    f"{7 if i < j else 4},{4 if i < j else 5},,,,,2,3,0,0,\"12,64\",fixturedl"
                )
        obs, profiles, avgs = parse_results_csv("\n".join(rows), league_code="TST_1_demo")
        self.assertEqual(len(obs), 30)
        self.assertIn("Alpha", profiles)
        self.assertIsNotNone(obs[0].home_xg)
        self.assertGreater(avgs["corners_per_match"], 6.0)

        fx_csv = "gw,date,time,home,away\n10,2026-12-12,18:00,Alpha,Zeta\n"
        fixtures = parse_fixtures_csv(fx_csv)
        self.assertEqual(len(fixtures), 1)

        od_csv = (
            "gw,date,time,home,away,match_id,event_id,kickoff_utc,n_books,home_odds,draw_odds,away_odds,btts_yes,over25,over25_book,update_utc\n"
            "10,2026-12-12,18:00,Alpha,Zeta,TST_alpha_vs_zeta,ev1,2026-12-12T18:00:00Z,20,1.55,4.10,6.20,1.90,1.78,bet365,2026-12-08T10:00:00Z\n"
        )
        odds_map = parse_odds_fixtures_csv(od_csv)
        od = odds_map[("2026-12-12", "Alpha", "Zeta")]
        self.assertEqual(od["n_books"], 20)

        steam_csv = (
            "match_id,event_id,bookmaker,home,draw,away,home_open,draw_open,away_open\n"
            "TST_alpha_vs_zeta,ev1,Betfair,1.50,4.20,6.50,1.70,3.90,5.20\n"
            "TST_alpha_vs_zeta,ev1,Pinnacle,1.52,4.15,6.40,1.68,3.95,5.30\n"
        )
        steam_map = parse_odds_1x2_steam_csv(steam_csv)
        self.assertGreater(steam_map["TST_alpha_vs_zeta"][0], 0.03)  # Home shortened => positive steam

        cc = estimate_corners_and_cards(profiles["Alpha"], profiles["Zeta"], avgs)
        self.assertGreater(cc["expected_corners"]["total"], 6.0)
        self.assertTrue(0.0 < cc["expected_corners"]["over_9_5"] < 1.0)
        self.assertTrue(0.0 < cc["expected_cards"]["over_3_5"] < 1.0)

        from quantfoot.data.open_matchday import OpenMatchdayFixture
        enriched = [
            OpenMatchdayFixture(
                gw=10,
                date="2026-12-12",
                time="18:00",
                home="Alpha",
                away="Zeta",
                kickoff_utc=od["kickoff_utc"],
                match_id=od["match_id"],
                n_books=od["n_books"],
                sharp_1x2_odds=od["sharp_1x2_odds"],
                btts_yes_odds=od["btts_yes_odds"],
                over25_odds=od["over25_odds"],
            )
        ]
        fc_res = forecast_from_league_data(
            "TST_1_demo", "Demo League", "2627", obs, profiles, avgs, enriched, steam_map, limit=5
        )
        self.assertEqual(fc_res["count"], 1)
        self.assertTrue(fc_res["proxy_xg_enabled"])
        f0 = fc_res["fixtures"][0]
        self.assertGreater(f0["forecast"]["1x2"]["home"], 0.55)
        self.assertIn("dynamic_gas_poisson", f0["forecast"]["sources"])
        self.assertIn("pi_ratings", f0["forecast"]["sources"])
        self.assertIn("sharp_market_power_devig", f0["forecast"]["sources"])
        self.assertIsNotNone(f0["forecast"]["model_components"]["gas_poisson_1x2"])
        self.assertGreater(f0["steam_1x2"][0], 0.0)

    def test_dynamic_gas_poisson_regime_shift_and_no_leakage(self) -> None:
        from quantfoot.models.dynamic_gas_poisson import DynamicGASPoissonModel

        base = dt.date(2026, 8, 1)
        # Team "Surge" starts weak, then dominates after matchday 10 (regime shift)
        obs: list[MatchObservation] = []
        for i in range(10):
            obs.append(MatchObservation("Surge", "Steady", 0, 2, base + dt.timedelta(days=i * 7), home_xg=0.5, away_xg=1.9))
        for i in range(10, 22):
            obs.append(MatchObservation("Surge", "Steady", 3, 0, base + dt.timedelta(days=i * 7), home_xg=2.7, away_xg=0.5))

        # Before regime shift: as_of cuts off future matches cleanly (zero leakage)
        gas_early = DynamicGASPoissonModel().fit(obs, as_of=base + dt.timedelta(days=63))
        p_early = gas_early.predict_match("Surge", "Steady")["1x2"]
        self.assertGreater(p_early["away"], p_early["home"])

        # After regime shift: online score-driven state adapts quickly
        gas_late = DynamicGASPoissonModel().fit(obs)
        p_late = gas_late.predict_match("Surge", "Steady")["1x2"]
        self.assertAlmostEqual(p_late["home"] + p_late["draw"] + p_late["away"], 1.0, places=9)
        self.assertGreater(p_late["home"], p_late["away"])

        # Off-season gap decays latent states smoothly toward neutral 0
        att_before = gas_late.team_state("Surge")[0]
        gas_late.update(MatchObservation("Surge", "Steady", 1, 1, base + dt.timedelta(days=260), home_xg=1.2, away_xg=1.2))
        att_after = gas_late.team_state("Surge")[0]
        self.assertLess(abs(att_after), abs(att_before))

    def test_clubelo_aliases_ssrf_and_local_sakatlar_absences(self) -> None:
        from quantfoot.data.elo_context import (
            _validate_clubelo_url,
            load_local_absences,
            resolve_clubelo_rating,
        )

        # Strict SSRF guard
        with self.assertRaises(ValueError):
            _validate_clubelo_url("http://api.clubelo.com/2026-12-08")
        with self.assertRaises(ValueError):
            _validate_clubelo_url("https://evil.example.com/2026-12-08")
        with self.assertRaises(ValueError):
            _validate_clubelo_url("https://api.clubelo.com/../../etc/passwd")
        self.assertEqual(
            _validate_clubelo_url("https://api.clubelo.com/2026-12-08"),
            "https://api.clubelo.com/2026-12-08",
        )

        # Canonical alias & Turkish/European Unicode resolution
        ratings = {
            "man city": 2025.4,
            "paris sg": 1978.0,
            "fenerbahce": 1735.2,
            "bueyueksehir": 1590.5,
            "bayern": 2005.1,
        }
        self.assertAlmostEqual(resolve_clubelo_rating("Manchester City", ratings), 2025.4)
        self.assertAlmostEqual(resolve_clubelo_rating("Paris Saint-Germain", ratings), 1978.0)
        self.assertAlmostEqual(resolve_clubelo_rating("Fenerbahçe SK", ratings), 1735.2)
        self.assertAlmostEqual(resolve_clubelo_rating("İstanbul Başakşehir", ratings), 1590.5)
        self.assertAlmostEqual(resolve_clubelo_rating("FC Bayern München", ratings), 2005.1)

        # Real local data/sakatlar/TR1.json integration (if present in workspace)
        sdir = ROOT / "data" / "sakatlar"
        if (sdir / "TR1.json").is_file():
            # Verify path confinement & PlayerImpact conversion
            absences = load_local_absences("Beşiktaş", league_id="TUR_1_super-lig", data_dir=sdir)
            self.assertIsInstance(absences, tuple)
            for p in absences:
                self.assertIn(p.position, {"GK", "CB", "FB", "DM", "CM", "AM", "W", "ST"})
                self.assertIn(p.status, {"injured", "suspended"})

    def test_oos_learn_league_calibration_and_5_model_predictor(self) -> None:
        from quantfoot.evaluation.walk_forward import learn_league_calibration, walk_forward_benchmark
        from quantfoot.models.bivariate_poisson import BivariatePoissonModel
        from quantfoot.models.dynamic_gas_poisson import DynamicGASPoissonModel
        from quantfoot.models.pi_ratings import PiRatingsModel

        season = self._synthetic_season()
        cal = learn_league_calibration(season, min_train=24, refit_every=12)
        self.assertGreater(cal["oos_evaluated"], 0)
        self.assertAlmostEqual(sum(cal["weights"].values()), 1.0, places=3)
        self.assertTrue(0.75 <= cal["temperature"] <= 1.45)
        for k in ("dixon_coles", "bivariate_poisson", "gas_poisson", "pi_ratings"):
            self.assertIn(k, cal["weights"])
            self.assertIn(k, cal["model_oos_rps"])

        bm = walk_forward_benchmark(season, min_train=24, refit_every=12)
        self.assertIn("gas_poisson", bm["models"])
        self.assertIn("ensemble_auto_calibrated", bm["models"])

        dc = HybridXGDixonColes().fit(season)
        bp = BivariatePoissonModel().fit(season, iterations=20)
        gas = DynamicGASPoissonModel().fit(season)
        pi = PiRatingsModel().fit(season)

        res = predict_match(
            MatchForecastInput(
                home="Alpha",
                away="Zeta",
                league="Demo",
                home_elo=1880.0,
                away_elo=1540.0,
                sharp_1x2_odds=(1.45, 4.30, 7.00),
                home_absences=(PlayerImpact("Key ST", "ST", status="injured", minutes_share=0.9, importance=1.3),),
                temperature=cal["temperature"],
            ),
            dc_model=dc,
            bp_model=bp,
            gas_model=gas,
            pi_model=pi,
            model_weights=cal["weights"],
        )
        self.assertAlmostEqual(sum(res["calibrated_1x2"].values()), 1.0, places=3)
        self.assertAlmostEqual(sum(res["ensemble_weights_used"].values()), 1.0, places=3)
        self.assertIn("dynamic_gas_poisson", res["sources"])
        self.assertIn("club_elo", res["sources"])
        self.assertIsNotNone(res["model_components"]["gas_poisson_1x2"])
        self.assertLess(res["lineup_adjustment"]["home_xg_mult"], 1.0)

    def test_ensemble_agreement_market_edge_schedule_context_and_config(self) -> None:
        from quantfoot.config import DEFAULT_CONFIG
        from quantfoot.data.open_matchday import OpenMatchdayFixture, forecast_from_league_data, parse_results_csv
        from quantfoot.models.dynamic_gas_poisson import DynamicGASPoissonModel

        # 1. Central config matches defaults and is frozen/immutable
        self.assertAlmostEqual(HybridXGDixonColes().xi, DEFAULT_CONFIG.dixon_coles.xi)
        self.assertAlmostEqual(HybridXGDixonColes().xg_weight, DEFAULT_CONFIG.dixon_coles.xg_weight)
        self.assertAlmostEqual(DynamicGASPoissonModel().xg_weight, DEFAULT_CONFIG.gas_poisson.xg_weight)
        with self.assertRaises(Exception):
            DEFAULT_CONFIG.dixon_coles.xi = 0.5  # type: ignore[misc]

        # 2. predict_match returns ensemble_agreement and market_edge_1x2 with bounded Quarter-Kelly
        res = predict_match(
            MatchForecastInput(
                home="Alpha",
                away="Zeta",
                home_xg=2.15,
                away_xg=0.75,
                home_elo=1920.0,
                away_elo=1620.0,
                sharp_1x2_odds=(1.95, 3.60, 4.10),
                # the default price weight (0.97) leaves no edge to report; a lower one exercises the edge path
                market_weight=0.5,
            )
        )
        ag = res["ensemble_agreement"]
        self.assertGreaterEqual(ag["model_count"], 3)
        self.assertTrue(0.0 <= ag["agreement_score"] <= 100.0)
        self.assertIn(ag["verdict"], ("Güçlü Uzlaşı", "Dengeli Uzlaşı", "Model Ayrışması"))

        edge = res["market_edge_1x2"]
        self.assertIsNotNone(edge)
        self.assertIn(edge["best_side"], ("home", "draw", "away"))
        for side in ("home", "draw", "away"):
            self.assertIn("edge_pp", edge[side])
            self.assertIn("ev", edge[side])
            self.assertTrue(0.0 <= edge[side]["quarter_kelly"] <= 0.05)

        # 3. Open-Matchday schedule_context (rest days & congestion) + finishing_delta + matrix_5x5
        rows = [
            "gw,date,time,home,away,ft_home,ft_away,ft_result,ht_home,ht_away,ht_result,"
            "home_shots,away_shots,home_target,away_target,home_fouls,away_fouls,"
            "home_corners,away_corners,home_corners_1h,away_corners_1h,home_corners_2h,away_corners_2h,"
            "home_yellow,away_yellow,home_red,away_red,goal_minutes,source"
        ]
        # Alpha played 3 days before kickoff (2026-12-09), Delta played 7 days before (2026-12-05)
        match_dates = [
            ("2026-11-01", "Alpha", "Beta", 2, 0, 15, 7, 6, 2),
            ("2026-11-04", "Gamma", "Delta", 1, 1, 11, 10, 4, 4),
            ("2026-11-08", "Beta", "Gamma", 2, 1, 13, 9, 5, 3),
            ("2026-11-11", "Delta", "Alpha", 0, 2, 8, 16, 2, 6),
            ("2026-11-15", "Alpha", "Gamma", 3, 1, 17, 8, 7, 3),
            ("2026-11-18", "Beta", "Delta", 1, 0, 12, 8, 4, 2),
            ("2026-11-25", "Delta", "Gamma", 1, 2, 9, 12, 3, 4),
            ("2026-11-28", "Alpha", "Beta", 3, 0, 18, 6, 7, 2),
            ("2026-12-01", "Gamma", "Alpha", 0, 2, 7, 15, 2, 6),
            ("2026-12-05", "Delta", "Beta", 1, 1, 10, 10, 4, 4),
            ("2026-12-05", "Alpha", "Gamma", 2, 0, 16, 8, 6, 3),
            ("2026-12-09", "Beta", "Alpha", 1, 2, 9, 14, 3, 5),
        ]
        for idx, (d_str, h, a, gh, ga, hs, as_, ht, at) in enumerate(match_dates, start=1):
            rc = "H" if gh > ga else ("A" if ga > gh else "D")
            rows.append(
                f"{idx},{d_str},18:00,{h},{a},{gh},{ga},{rc},1,0,H,{hs},{as_},{ht},{at},10,11,6,4,,,,,2,2,0,0,,fixturedl"
            )
        obs, profiles, avgs = parse_results_csv("\n".join(rows), league_code="TST_1_sched")
        fx = [
            OpenMatchdayFixture(
                gw=7,
                date="2026-12-12",
                time="18:00",
                home="Alpha",
                away="Delta",
                sharp_1x2_odds=(1.60, 3.90, 5.80),
            )
        ]
        fc = forecast_from_league_data("TST_1_sched", "Sched Demo", "2627", obs, profiles, avgs, fx, {}, limit=5)
        f0 = fc["fixtures"][0]
        self.assertAlmostEqual(f0["schedule_context"]["home_rest_days"], 3.0)
        self.assertAlmostEqual(f0["schedule_context"]["away_rest_days"], 7.0)
        self.assertGreaterEqual(f0["schedule_context"]["home_matches_14d"], 3)
        self.assertIn("finishing_delta", f0["home_stats"])
        self.assertIn("finishing_delta", f0["away_stats"])
        self.assertEqual(len(f0["forecast"]["matrix_5x5"]), 5)
        self.assertEqual(len(f0["forecast"]["matrix_5x5"][0]), 5)
        self.assertIsNotNone(f0["forecast"]["ensemble_agreement"])
        self.assertIsNotNone(f0["forecast"]["market_edge_1x2"])


if __name__ == "__main__":
    unittest.main()

