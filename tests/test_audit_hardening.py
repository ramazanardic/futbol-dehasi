"""Pure-stdlib unit tests verifying security, ingestion, rule, evaluation, and parity hardening."""

from __future__ import annotations

import ast
import datetime as dt
import importlib.util
import json
import math
from pathlib import Path
import sys
import tempfile
import types
import unittest

ROOT = Path(__file__).resolve().parents[1]


def _ensure_optional_offline_stubs() -> None:
    """Allow importing pure offline parsing/validation helpers when third-party IO packages are absent."""
    if "requests" not in sys.modules and importlib.util.find_spec("requests") is None:
        stub = types.ModuleType("requests")
        stub.__path__ = []  # mark as package so requests.adapters works

        class RequestException(Exception):
            pass

        class Session:
            def __init__(self) -> None:
                self.headers = {}

            def mount(self, *_args, **_kwargs) -> None:
                pass

            def get(self, *_args, **_kwargs):
                raise RequestException("offline test stub")

        stub.RequestException = RequestException
        stub.Session = Session
        stub.get = lambda *_a, **_k: (_ for _ in ()).throw(RequestException("offline test stub"))

        adapters = types.ModuleType("requests.adapters")

        class HTTPAdapter:
            def __init__(self, *_args, **_kwargs) -> None:
                pass

        adapters.HTTPAdapter = HTTPAdapter
        stub.adapters = adapters
        sys.modules["requests"] = stub
        sys.modules["requests.adapters"] = adapters

    if "filelock" not in sys.modules and importlib.util.find_spec("filelock") is None:
        fl = types.ModuleType("filelock")

        class Timeout(Exception):
            pass

        class FileLock:
            def __init__(self, *_args, **_kwargs) -> None:
                pass

            def __enter__(self):
                return self

            def __exit__(self, *_args):
                return False

        fl.FileLock = FileLock
        fl.Timeout = Timeout
        sys.modules["filelock"] = fl


class TestRepoSyntaxAndGovernance(unittest.TestCase):
    def test_all_python_files_parse_cleanly(self) -> None:
        checked = 0
        for folder in ("src", "scripts", "tests"):
            base = ROOT / folder
            if not base.exists():
                continue
            for path in sorted(base.rglob("*.py")):
                ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
                checked += 1
        self.assertGreater(checked, 80)

    def test_no_nesine_or_rule_gate_files_present(self) -> None:
        self.assertFalse((ROOT / "KURALLAR.md").exists())
        self.assertFalse((ROOT / "KUPON_REHBERI.md").exists())
        self.assertFalse((ROOT / "src" / "quantfoot" / "data" / "nesine.py").exists())

    def test_fotmob_remains_disabled(self) -> None:
        _ensure_optional_offline_stubs()
        from quantfoot.data import fotmob

        self.assertFalse(fotmob.enabled())


class TestSSRFAndDataIngestion(unittest.TestCase):
    def test_ortak_arastirma_blocks_private_loopback_metadata_and_credentials(self) -> None:
        from quantfoot.data import ortak_arastirma as oa

        blocked = [
            "http://127.0.0.1:8080/secret",
            "http://localhost/admin",
            "http://169.254.169.254/latest/meta-data/",
            "http://10.0.0.5/internal",
            "http://192.168.1.1/",
            "http://[::1]/",
            "https://service.internal/data",
            "https://printer.local/status",
            "https://user:pass@example.com/path",
            "file:///etc/passwd",
            "ftp://example.com/file",
        ]
        for url in blocked:
            self.assertFalse(oa._url_ok(url), f"Expected blocked URL: {url}")
            status, body = oa.http_fetch(url)
            self.assertEqual((status, body), (0, ""))

        self.assertTrue(oa._url_ok("https://www.bbc.com/sport/football"))

    def test_sharp_sources_fail_closed_freshness_and_null_last_update(self) -> None:
        _ensure_optional_offline_stubs()
        from quantfoot.data import sharp_sources as ss

        now = dt.datetime(2026, 12, 7, 12, 0, tzinfo=dt.timezone.utc)
        fresh = {"source": "Pinnacle", "fetched_utc": "2026-12-07T11:30:00Z"}
        stale = {"source": "Pinnacle", "fetched_utc": "2026-12-07T01:00:00Z"}
        missing_ts = {"source": "Pinnacle"}
        future_ts = {"source": "Pinnacle", "fetched_utc": "2026-12-07T14:00:00Z"}
        future_5s = {"source": "Betfair", "fetched_utc": "2026-12-07T12:00:05Z"}

        self.assertIsNone(ss.reference_age_hours(missing_ts, now_utc=now))
        self.assertIsNone(ss.reference_age_hours(future_ts, now_utc=now))
        self.assertIsNone(ss.reference_age_hours(future_5s, now_utc=now))
        kept = ss.filter_fresh_references(
            [fresh, stale, missing_ts, future_ts, future_5s],
            max_age_hours=2.0,
            now_utc=now,
        )
        self.assertEqual(kept, [fresh])

    def test_confirmed_result_scores_and_fixture_matching_fail_closed(self) -> None:
        _ensure_optional_offline_stubs()
        from quantfoot.data.fixture_time import result_matches_fixture
        from quantfoot.data.match_results import confirmed_result_scores

        self.assertEqual(
            confirmed_result_scores({"completed": True, "ht": [1, 0], "ft90": [2, 1]}),
            ((1, 0), (2, 1)),
        )
        self.assertIsNone(confirmed_result_scores({"completed": False, "ht": [1, 0], "ft90": [2, 1]}))
        self.assertIsNone(confirmed_result_scores({"completed": True, "result_conflict": True, "ht": [1, 0], "ft90": [2, 1]}))
        # Impossible half-time > full-time score rejected
        self.assertIsNone(confirmed_result_scores({"completed": True, "ht": [3, 0], "ft90": [2, 1]}))

        row = {"match": "Galatasaray - Fenerbahçe", "kickoff_iso": "2026-12-07T17:00:00+00:00"}
        ok_res = {"home": "Galatasaray", "away": "Fenerbahçe", "kickoff_iso": "2026-12-07T17:00:00Z"}
        wrong_team = {"home": "Galatasaray", "away": "Beşiktaş", "kickoff_iso": "2026-12-07T17:00:00Z"}
        wrong_time = {"home": "Galatasaray", "away": "Fenerbahçe", "kickoff_iso": "2026-12-08T17:00:00Z"}
        self.assertTrue(result_matches_fixture(row, ok_res, require_evidence=True))
        self.assertFalse(result_matches_fixture(row, wrong_team))
        self.assertFalse(result_matches_fixture(row, wrong_time))

    def test_leg_grading_guards_disabled_fotmob_and_malformed_iyms(self) -> None:
        if importlib.util.find_spec("numpy") is not None:
            _ensure_optional_offline_stubs()
            from quantfoot.evaluation import leg_grading as lg

            class DisabledFotMob:
                called = False

                @staticmethod
                def enabled() -> bool:
                    return False

                @classmethod
                def details(cls, *_args, **_kwargs):
                    cls.called = True
                    return {}

            fm_list = [
                {
                    "id": 999,
                    "home": "Team Alpha",
                    "away": "Team Beta",
                    "utc": "2026-12-07T18:00:00Z",
                    "finished": True,
                    "ongoing": False,
                    "hg": 2,
                    "ag": 1,
                }
            ]
            out = lg.fetch_result(
                {
                    "code": 123,
                    "match": "Team Alpha - Team Beta",
                    "kickoff_iso": "2026-12-07T18:00:00+00:00",
                },
                DisabledFotMob,
                fm_list,
            )
            self.assertFalse(DisabledFotMob.called)
            self.assertEqual(out.get("state"), "bitti")
        else:
            src = (ROOT / "src" / "quantfoot" / "evaluation" / "leg_grading.py").read_text(encoding="utf-8")
            self.assertIn("callable(enabled_fn) and not enabled_fn()", src)
            self.assertIn("if '/' in sel", src)


class TestRulesAndEvaluationHardening(unittest.TestCase):
    def test_coupon_rules_avoids_double_counting_and_blocks_weak_ref_on_major_league(self) -> None:
        from quantfoot.coupons import coupon_rules as cr
        from quantfoot.markets.market_diagnosis import MarketDiagnosis

        # Explicit weak reference rejected even on major league
        self.assertIsNotNone(cr.weak_ref_banko_reason("İngiltere Premier Lig", "Nesine (fallback)"))
        self.assertIsNone(cr.weak_ref_banko_reason("Japonya J1 Ligi", "Matchbook (borsa)"))
        self.assertIsNone(cr.weak_ref_banko_reason("İngiltere Premier Lig", None))

        # When diagnostic context (mu_home/mu_away) triggers a penalty, calibrate_p and diag_delta
        # are combined via conservative envelope min(cal_delta, diag_delta) instead of double-counting.
        leg = {
            "code": 1,
            "match": "A - B",
            "league": "İngiltere Premier Lig",
            "name": "KG Var",
            "odds": 1.40,
            "p": 0.80,
            "mu_home": 1.6,
            "mu_away": 1.2,
            "direct": True,
        }
        dec = cr.leg_decision(leg)
        cal = cr.default_calibration()
        cal_delta = cr.calibrate_p(0.80, "KG Var", cal) - 0.80
        self.assertLessEqual(dec.p_cal, 0.80)
        # Must not drop more than cal_delta + diag_delta combined
        self.assertGreaterEqual(dec.p_cal, 0.80 + cal_delta - 0.08)

    def test_system_builder_p_profit_for_large_n_is_positive_in_transitional_band(self) -> None:
        from quantfoot.coupons.system_builder import SystemLeg, evaluate_system

        # 14 legs with distinct odds so m=1 hits can be either profitable or losing
        legs = [
            SystemLeg(
                match_id=str(100 + i),
                match=f"T{i} - U{i}",
                league="Test Lig",
                name="2/1",
                odds=10.0 + i * 2.0,
                p=0.15,
            )
            for i in range(14)
        ]
        ev = evaluate_system(legs, [1], stake_per_col=1.0)
        # Unit stake = 1 TL, total_cost = 14 TL. Legs with odds >= 14 win >= 14 TL on m=1.
        self.assertGreater(ev.p_profit, 0.0)
        self.assertLessEqual(ev.p_profit, 1.0)

    def test_auto_learn_degil_classification_and_candidate_isolation(self) -> None:
        from quantfoot.evaluation import auto_learn as al

        self.assertEqual(al.market_family("DEĞİL(İki Yarıda KG Var)"), "Yarı karşılıklı gol")
        self.assertEqual(al.market_family("DEĞİL(MS 1)"), "Maç sonucu")

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            daily = root / "daily"
            daily.mkdir()
            (daily / "2026-12-06.json").write_text(
                json.dumps({"date": "2026-12-06", "ais": {}}), encoding="utf-8"
            )
            rep = root / "report.md"

            al.run_auto_learn(root=root, daily_dir=daily, report_path=rep)
            prod = root / "data" / "calibration" / "live_calibration.json"
            cand = root / "data" / "calibration" / "live_calibration_candidate.json"
            self.assertFalse(prod.exists(), "Production calibration must not be overwritten by default")
            self.assertTrue(cand.exists(), "Candidate calibration should be written instead")

    def test_coupon_postmortem_binom_handles_large_n_without_overflow(self) -> None:
        from quantfoot.evaluation.coupon_postmortem import binom_two_sided_p

        self.assertEqual(binom_two_sided_p(5, 10, 0.5), 1.0)

        p_large = binom_two_sided_p(1000, 2000, 0.5)
        self.assertTrue(math.isfinite(p_large))
        self.assertEqual(p_large, 1.0)

        p_extreme = binom_two_sided_p(1200, 2000, 0.5)
        self.assertTrue(0.0 <= p_extreme < 1e-10)

    def test_markets_devig_export_not_shadowed_by_submodule(self) -> None:
        if importlib.util.find_spec("numpy") is not None:
            import quantfoot.markets.devig  # noqa: F401
            from quantfoot.markets import devig

            self.assertTrue(callable(devig))
            res = devig([1.90, 2.00], method="multiplicative")
            self.assertAlmostEqual(float(res.probabilities.sum()), 1.0, places=9)
        else:
            devig_src = (ROOT / "src" / "quantfoot" / "markets" / "devig.py").read_text(encoding="utf-8")
            self.assertIn("class _DevigModule(types.ModuleType):", devig_src)
            self.assertIn("_mod.__class__ = _DevigModule", devig_src)

            class _CallableMod(types.ModuleType):
                def __call__(self, x: int) -> int:
                    return x + 1

            fake_mod = _CallableMod("fake_devig")
            self.assertTrue(callable(fake_mod))
            self.assertEqual(fake_mod(41), 42)

    def test_aware_timestamp_ordering_across_timezones(self) -> None:
        from quantfoot.evaluation.forecast_timing import aware_timestamp

        # 12:30+03:00 is 09:30Z (earlier than 10:00Z even though "12:30" > "10:00" lexically)
        t_tsi = aware_timestamp("2026-12-07T12:30:00+03:00")
        t_utc = aware_timestamp("2026-12-07T10:00:00Z")
        self.assertIsNotNone(t_tsi)
        self.assertIsNotNone(t_utc)
        self.assertLess(t_tsi, t_utc)

    def test_protected_madrid_names_and_research_offer_binding(self) -> None:
        from quantfoot.data.protected_team_names import madrid_team_identity, protected_team_score
        from quantfoot.evaluation.research_binding import match_basis, selection_basis

        self.assertEqual(madrid_team_identity("Atl. Madrid"), ("atletico madrid", "first"))
        self.assertEqual(madrid_team_identity("Real Madrid Castilla"), ("real madrid", "b"))
        self.assertEqual(protected_team_score("Ath Madrid", "Atlético Madrid"), 1.0)
        self.assertEqual(protected_team_score("Ath Madrid", "Real Madrid"), 0.0)
        self.assertEqual(protected_team_score("Atl Madrid", "Atl Madrid B"), 0.0)
        self.assertIsNone(protected_team_score("Arsenal", "Chelsea"))

        base_match = {
            "code": "101",
            "home": "Arsenal",
            "away": "Chelsea",
            "league": "Premier League",
            "kickoff_iso": "2026-12-08T20:00:00+03:00",
            "selections": [{"key": "ms1", "name": "MS 1", "market": "1x2", "selection": "1", "odds": 1.9, "fair_prob": 0.5}],
            "offered_selections": [{"key": "ms1", "name": "MS 1", "market": "1x2", "selection": "1", "odds": 1.9}],
        }
        changed_offer = {
            **base_match,
            "offered_selections": [{"key": "ms1", "name": "MS 1", "market": "1x2", "selection": "1", "odds": 2.1}],
        }
        b1, b2 = match_basis(base_match), match_basis(changed_offer)
        self.assertIsNotNone(b1)
        self.assertNotEqual(b1, b2)
        self.assertNotEqual(selection_basis(base_match, "ms1"), selection_basis(changed_offer, "ms1"))


class TestEngineAndIntegrityRegressions(unittest.TestCase):
    def test_open_matchday_handles_shotless_league_without_type_error(self) -> None:
        from quantfoot.data import open_matchday as om

        csv_lines = ["date,home,away,ft_home,ft_away"]
        teams = ["Alpha FC", "Beta FC", "Gamma FC", "Delta FC"]
        for i in range(12):
            d = (dt.date(2026, 9, 1) + dt.timedelta(days=i * 7)).isoformat()
            h = teams[i % len(teams)]
            a = teams[(i + 1) % len(teams)]
            csv_lines.append(f"{d},{h},{a},{2 if i % 3 == 0 else 1},{1 if i % 2 == 0 else 0}")
        obs, profiles, league_avgs = om.parse_results_csv("\n".join(csv_lines))
        self.assertIsNone(profiles["Alpha FC"].proxy_xg_for_pg)

        fixtures = [
            om.OpenMatchdayFixture(
                gw=13,
                date="2026-12-12",
                time="15:00",
                home="Alpha FC",
                away="Beta FC",
                kickoff_utc="2026-12-12T15:00:00Z",
            )
        ]
        out = om.forecast_from_league_data(
            "TEST_2_shotless",
            "Test Shotless League",
            "2627",
            obs,
            profiles,
            league_avgs,
            fixtures,
            auto_calibrate=False,
            use_local_absences=False,
        )
        self.assertEqual(len(out["fixtures"]), 1)
        fx = out["fixtures"][0]
        self.assertIsNone(fx["home_stats"]["finishing_delta"])
        self.assertIsNone(fx["away_stats"]["finishing_delta"])

    def test_pi_ratings_fit_is_idempotent(self) -> None:
        from quantfoot.models.pi_ratings import PiRatingsModel
        from quantfoot.models.xg_dixon_coles import MatchObservation

        obs = [
            MatchObservation(home="A", away="B", home_goals=2, away_goals=0, date=dt.date(2026, 9, 1)),
            MatchObservation(home="B", away="A", home_goals=1, away_goals=1, date=dt.date(2026, 9, 8)),
            MatchObservation(home="A", away="C", home_goals=3, away_goals=1, date=dt.date(2026, 9, 15)),
            MatchObservation(home="C", away="B", home_goals=0, away_goals=2, date=dt.date(2026, 9, 22)),
        ]
        model = PiRatingsModel().fit(obs)
        snap1 = (dict(model.home_ratings), dict(model.away_ratings), model.matches_processed)
        model.fit(obs)
        snap2 = (dict(model.home_ratings), dict(model.away_ratings), model.matches_processed)
        self.assertEqual(snap1, snap2)

    def test_bivariate_poisson_cell_prob_matches_matrix_and_uses_default_config(self) -> None:
        from quantfoot.config import DEFAULT_CONFIG
        from quantfoot.models.bivariate_poisson import (
            BivariatePoissonModel,
            bivariate_poisson_cell_prob,
            bivariate_poisson_matrix,
        )

        m = BivariatePoissonModel()
        self.assertEqual(m.xg_weight, DEFAULT_CONFIG.bivariate_poisson.xg_weight)
        self.assertEqual(m.time_decay_xi, DEFAULT_CONFIG.bivariate_poisson.time_decay_xi)
        for diag in (0.0, 0.02, 0.05):
            mat = bivariate_poisson_matrix(1.65, 1.15, lambda3=0.12, diag_inflation=diag, max_goals=10)
            for h in range(5):
                for a in range(5):
                    cell = bivariate_poisson_cell_prob(1.65, 1.15, h, a, lambda3=0.12, diag_inflation=diag)
                    self.assertAlmostEqual(cell, mat[h][a], places=4)

    def test_elo_context_maps_all_sakatlar_leagues_and_does_not_pin_fallback_cache(self) -> None:
        from quantfoot.data import elo_context as ec

        sakat_dir = ROOT / "data" / "sakatlar"
        sakat_codes = {p.stem for p in sakat_dir.glob("*.json")}
        mapped_codes = set(ec.LEAGUE_TO_SAKATLAR_CODE.values())
        self.assertEqual(sakat_codes - mapped_codes, set())

        prev_cache = dict(ec._CLUBELO_CACHE)
        prev_fail = ec._CLUBELO_FAIL_UNTIL
        try:
            ec._CLUBELO_CACHE.clear()
            ec._CLUBELO_FAIL_UNTIL = 9e18  # force fallback path without network
            res = ec.fetch_clubelo_ratings(as_of_date="2026-12-09", allow_local_fallback=True)
            self.assertGreater(len(res), 0)
            self.assertNotIn("2026-12-09", ec._CLUBELO_CACHE)
        finally:
            ec._CLUBELO_CACHE.clear()
            ec._CLUBELO_CACHE.update(prev_cache)
            ec._CLUBELO_FAIL_UNTIL = prev_fail

    def test_no_dead_relative_markdown_links_across_repo(self) -> None:
        import re

        link_re = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
        dead: list[str] = []
        for md in sorted(ROOT.rglob("*.md")):
            if "node_modules" in md.parts or ".aistudio" in md.parts:
                continue
            for match in link_re.finditer(md.read_text(encoding="utf-8")):
                target = match.group(1).strip()
                if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                path_part = target.split("#", 1)[0].split("?", 1)[0]
                if path_part and not (md.parent / path_part).resolve().exists():
                    dead.append(f"{md.relative_to(ROOT)} -> {target}")
        self.assertEqual(dead, [])

    def test_api_bridge_rejects_non_finite_values_and_clamps_limit(self) -> None:
        spec = importlib.util.spec_from_file_location("api_bridge_mod", ROOT / "scripts" / "api_bridge.py")
        assert spec is not None and spec.loader is not None
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)

        for bad in ("NaN", "Infinity", "-Infinity", float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                mod._opt_float(bad, 0.05, 8.0)

        with self.assertRaises(ValueError):
            mod.handle_predict(
                {"home": "A", "away": "B", "home_xg": "NaN", "away_xg": 1.1}
            )
        with self.assertRaises(ValueError):
            mod.handle_predict(
                {
                    "home": "A",
                    "away": "B",
                    "home_xg": 1.4,
                    "away_xg": 1.1,
                    "sharp_1x2_odds": ["NaN", 3.4, 4.2],
                }
            )
        ok = mod.handle_predict({"home": "A", "away": "B", "home_xg": 1.4, "away_xg": 1.1})
        serialized = json.dumps(ok, ensure_ascii=False, allow_nan=False)
        self.assertIn('"match": "A - B"', serialized)

    def test_walk_forward_uses_default_config_and_beta_calibrator_handles_non_finite(self) -> None:
        import inspect
        from quantfoot.config import DEFAULT_CONFIG
        from quantfoot.evaluation import walk_forward as wf
        from quantfoot.models.probability_fusion import BetaCalibrator, _normalize

        sig = inspect.signature(wf.learn_league_calibration)
        self.assertEqual(sig.parameters["min_train"].default, DEFAULT_CONFIG.calibration.min_train_matches)
        self.assertEqual(sig.parameters["refit_every"].default, DEFAULT_CONFIG.calibration.refit_every)

        normed = _normalize([0.5, float("nan"), 0.5])
        self.assertTrue(all(math.isfinite(x) for x in normed))
        self.assertAlmostEqual(sum(normed), 1.0, places=9)

        probs = [0.2, 0.3, 0.4, 0.6, 0.7, 0.8, 0.25, 0.35, 0.65, 0.75, 0.85, 0.15]
        outs = [0, 0, 0, 1, 1, 1, 0, 0, 1, 1, 1, 0]
        cal = BetaCalibrator().fit(probs, outs)
        self.assertGreater(cal.transform_one(0.8), cal.transform_one(0.2))
        with self.assertRaises(ValueError):
            cal.transform_one(float("nan"))

    def test_elo_gorus_uses_https_only_and_dot_repair_guards_missing_archive(self) -> None:
        elo_src = (ROOT / "scripts" / "elo_gorus.py").read_text(encoding="utf-8")
        self.assertNotIn('("https", "http")', elo_src)
        self.assertIn("https://api.clubelo.com/", elo_src)

        dot_src = (ROOT / "tests" / "test_dot_repair_basics.py").read_text(encoding="utf-8")
        self.assertIn("pytest.mark.skipif", dot_src)

    def test_live_fixtures_enforces_https_calendar_dates_and_forwards_ensemble(self) -> None:
        from quantfoot.data import live_fixtures as lf

        with self.assertRaises(ValueError):
            lf._safe_fetch_text("http://site.api.espn.com/apis/site/v2/sports/soccer/eng.1/scoreboard")
        with self.assertRaises(ValueError):
            lf.fetch_live_fixtures(date_iso="2026-02-31")

        sample = {
            "events": [
                {
                    "id": "9001",
                    "date": "2026-12-09T19:00:00Z",
                    "competitions": [
                        {
                            "competitors": [
                                {"homeAway": "home", "team": {"displayName": "Arsenal"}, "records": [{"name": "overall", "summary": "10-2-1"}], "form": "WWDWW"},
                                {"homeAway": "away", "team": {"displayName": "Chelsea"}, "records": [{"name": "overall", "summary": "7-3-3"}], "form": "WDLWW"},
                            ],
                            "status": {"type": {"state": "pre", "shortDetail": "22:00"}},
                            "odds": [{"homeTeamOdds": {"moneyLine": -135}, "drawOdds": {"moneyLine": 280}, "awayTeamOdds": {"moneyLine": 380}}],
                        }
                    ],
                }
            ]
        }
        parsed = lf.parse_espn_league_events(sample, "eng.1", "Premier League", use_local_absences=False)
        self.assertEqual(len(parsed), 1)
        fc = parsed[0]["forecast"]
        self.assertIn("ensemble_agreement", fc)
        self.assertIn("market_edge_1x2", fc)
        self.assertIn("fundamental_1x2", fc)
        self.assertIn("ensemble_weights_used", fc)
        self.assertEqual(len(fc["matrix_5x5"]), 5)

    def test_cli_helpers_handle_malformed_xg_and_non_finite_absences(self) -> None:
        bt_spec = importlib.util.spec_from_file_location("bt_mod", ROOT / "scripts" / "backtest_karsilastir.py")
        assert bt_spec is not None and bt_spec.loader is not None
        bt_mod = importlib.util.module_from_spec(bt_spec)
        bt_spec.loader.exec_module(bt_mod)

        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "sample.csv"
            p.write_text(
                "date,home,away,home_goals,away_goals,home_xg,away_xg\n"
                "2026-10-01,Arsenal,Chelsea,2,1,N/A,1.1\n"
                "2026-10-02,Liverpool,Everton,3,0,2.4,NaN\n",
                encoding="utf-8",
            )
            obs = bt_mod._load_csv(p)
            self.assertEqual(len(obs), 2)
            self.assertIsNone(obs[0].home_xg)
            self.assertEqual(obs[0].away_xg, 1.1)
            self.assertEqual(obs[1].home_xg, 2.4)
            self.assertIsNone(obs[1].away_xg)

        mt_spec = importlib.util.spec_from_file_location("mt_mod", ROOT / "scripts" / "mac_tahmin.py")
        assert mt_spec is not None and mt_spec.loader is not None
        mt_mod = importlib.util.module_from_spec(mt_spec)
        mt_spec.loader.exec_module(mt_mod)

        parsed = mt_mod._parse_absences(["Saka:W:out:1.5"])
        self.assertEqual(parsed[0].minutes_share, 1.0)
        with self.assertRaises(ValueError):
            mt_mod._parse_absences(["Saka:W:out:NaN"])

    def test_deduplicated_calibration_helpers_and_no_dead_leftovers(self) -> None:
        import hashlib

        for script_name in (
            "bahis_aileleri_kalibrasyon.py",
            "pazar_kalibrasyonu.py",
            "karisim_kalibrasyonu.py",
        ):
            src = (ROOT / "scripts" / script_name).read_text(encoding="utf-8")
            self.assertIn("from quantfoot.evaluation.metrics import", src, script_name)

        removed = [
            ROOT / "src" / "quantfoot" / "coupons" / "target_optimizer.py",
            ROOT / "src" / "quantfoot" / "evaluation" / "goal_triplet.py",
            ROOT / "src" / "quantfoot" / "evaluation" / "lineup_shadow.py",
            ROOT / "scripts" / "arsiv_oncul_olcumu.py",
            ROOT / "scripts" / "kalkan_etki_olcumu.py",
            ROOT / "scripts" / "kaynak_etki_olcumu.py",
        ]
        for path in removed:
            self.assertFalse(path.exists(), f"Dead leftover still present: {path}")

        skip = {".git", "node_modules", "__pycache__", ".venv", "dist", ".aistudio", ".pytest_cache", ".playwright-cli"}
        seen: dict[tuple[str, int], Path] = {}
        for p in sorted(ROOT.rglob("*")):
            if not p.is_file() or any(part in skip for part in p.parts):
                continue
            raw = p.read_bytes()
            key = (hashlib.sha256(raw).hexdigest(), len(raw))
            self.assertNotIn(key, seen, f"Exact duplicate files: {seen.get(key)} == {p}")
            seen[key] = p


if __name__ == "__main__":
    unittest.main()



