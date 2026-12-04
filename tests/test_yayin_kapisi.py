import datetime as dt
import importlib.util
from pathlib import Path

import pytest

from quantfoot.evaluation import yayin_kapisi as g
from quantfoot.evaluation.settlement import BetResult, settle_result
from quantfoot.markets.families import bet_family

UTC = dt.timezone.utc
REVISIONS = ("a" * 64, "b" * 64)
START = dt.datetime(2026, 1, 1, 16, tzinfo=UTC)


def _stamp(when):
    return when.isoformat()


def _fixture(i, half, ft, *, strong=False):
    start = START + dt.timedelta(weeks=i // 15)
    names = {"home": f"Home {i}", "away": f"Away {i}"}
    code = str(i + 100)
    result = {**names, "code": code, "kickoff_iso": _stamp(start),
              "observed_utc": _stamp(start + dt.timedelta(hours=2)), "ht": half, "ft90": ft,
              "completed": True, "status": "FT", "corners": [i % 10, 5], "yellows": [i % 6, 2],
              "reds": [0, 0], "source": "espn"}
    base, candidate = {}, {}
    for probe in g.PROBES:
        grade = settle_result(probe, result)
        base[probe] = .5
        candidate[probe] = (.8 if grade is BetResult.WIN else .2) if strong and grade is not None else .5
    for probs in (base, candidate):
        for probe in g._HTFT:
            grade = settle_result(probe, result)
            probs[probe] = (.8 if grade is BetResult.WIN else .025) if probs is candidate and strong else 1 / 9
        for outcome in "102":
            probs[f"MS {outcome}"] = sum(probs[f"İY/MS {a}/{outcome}"] for a in "102")
        probs["İY 0"] = sum(probs[f"İY/MS 0/{b}"] for b in "102")
        probs["Skor 1-1"] = min(probs["Skor 1-1"], probs["MS 0"] * .9)
        probs["İY Skor 0-0"] = min(probs["İY Skor 0-0"], probs["İY 0"] * .9)
    inputs = {"test_features": [i % 3]}
    frozen = {**names, "code": code, "kickoff_iso": _stamp(start), "inputs": inputs,
              "decision_utc": _stamp(start - dt.timedelta(minutes=20)),
              "inputs_utc": _stamp(start - dt.timedelta(minutes=30)), "input_sha256": g.digest(inputs),
              "baseline_input_sha256": g.digest(inputs), "candidate_input_sha256": g.digest(inputs),
              "baseline": base, "candidate": candidate}
    return frozen, result


def _bundle(n, *, strong=False):
    shapes = [([0, 0], [0, 0]), ([1, 0], [1, 1]), ([0, 1], [0, 1]), ([0, 1], [2, 1]), ([0, 0], [0, 1]),
              ([1, 0], [1, 2]), ([0, 1], [1, 1]), ([0, 0], [1, 0]), ([1, 0], [3, 0]), ([1, 1], [3, 3]),
              ([0, 0], [3, 0]), ([3, 0], [4, 1]), ([0, 2], [0, 4]), ([2, 0], [3, 1]), ([1, 0], [1, 0])]
    rows = [_fixture(i, *shapes[i % len(shapes)], strong=strong) for i in range(n)]
    frozen = {"baseline_revision": REVISIONS[0], "candidate_revision": REVISIONS[1],
              "schema": 1, "fixtures": [x[0] for x in rows], "primary_probe": "MS 1",
              "plan_utc": "2025-12-30T00:00:00Z", "baseline_training_end_utc": "2025-12-29T00:00:00Z",
              "candidate_training_end_utc": "2025-12-29T00:00:00Z", "batch_names": ["round1"]}
    return frozen, {"frozen_sha256": g.digest(frozen), "results": [x[1] for x in rows]}


def _run(frozen, scored):
    scored["frozen_sha256"] = g.digest(frozen)
    return g.evaluate(frozen, scored, revisions=REVISIONS)


@pytest.fixture
def quick(monkeypatch):
    for key, value in [("MIN_FIXTURES", 20), ("MIN_WEEKS", 2), ("MIN_CLASS", 1)]:
        monkeypatch.setattr(g, key, value)


def test_panel_covers_21_and_cannot_promote_small_realistic_layout():
    f, r = _bundle(12, strong=True)
    report = _run(f, r)
    assert set(report["families"]) == set(g.CANONICAL_21_FAMILIES)
    assert {bet_family(k) for k in g.PROBES} == set(report["families"])
    assert not report["eligible"] and report["families"]["Maç Sonucu"]["paired"] == 12


def test_strong_primary_with_all_families_tested_can_be_eligible(quick):
    f, r = _bundle(45, strong=True)
    report = _run(f, r)
    assert report["eligible"], {k: v["unapproved_probes"] for k, v in report["families"].items()
                                if v["state"] != "noninferior"}


def test_primary_gain_cannot_hide_rare_family_regression(quick):
    f, r = _bundle(45, strong=True)
    bad = "İki Yarıda KG Var"
    for row in f["fixtures"]:
        row["candidate"][bad] = 0. if row["candidate"][bad] > .5 else min(
            row["candidate"]["İY KG Var"], row["candidate"]["2Y KG Var"])
    report = _run(f, r)
    assert report["primary_superior"] and not report["eligible"]
    assert bad in report["families"]["Yarı KG"]["unapproved_probes"]


def test_dropped_arm_missing_score_and_unsupported_market_do_not_hide(quick):
    f, r = _bundle(45, strong=True)
    f["fixtures"][0]["candidate"]["Skor 1-1"] = None
    for result in r["results"]:
        result.pop("corners")
    report = _run(f, r)
    assert report["probes"]["Korner 8.5 Üst"]["paired"] == 0
    assert report["probes"]["Skor 1-1"]["missing_forecasts"] == 1
    assert report["families"]["Doğru Skor"]["state"] != "noninferior" and not report["eligible"]


@pytest.mark.parametrize("corrupt", ["duplicate", "future input", "late forecast", "mismatched inputs",
                                      "missing arm market", "nan", "invalid range", "training leakage"])
def test_invalid_pre_match_evidence_refused(corrupt):
    f, r = _bundle(2)
    row = f["fixtures"][0]
    if corrupt == "duplicate":
        f["fixtures"].append(row)
    elif corrupt == "future input":
        row["inputs_utc"] = row["kickoff_iso"]
    elif corrupt == "late forecast":
        row["decision_utc"] = row["kickoff_iso"]
    elif corrupt == "mismatched inputs":
        row["candidate_input_sha256"] = "e" * 64
    elif corrupt == "missing arm market":
        row["baseline"].pop("MS 2")
    elif corrupt == "nan":
        row["candidate"]["MS 2"] = float("nan")
    elif corrupt == "training leakage":
        f["candidate_training_end_utc"] = f["plan_utc"]
    else:
        row["candidate"]["MS 2"] = 1.01
    with pytest.raises(ValueError):
        _run(f, r)


@pytest.mark.parametrize("what", ["hash", "wrong result fixture", "wrong kickoff", "pre-match result",
                                  "duplicate result", "bad model revision"])
def test_result_mismatches_are_errors(what):
    f, r = _bundle(3)
    row = r["results"][0]
    versions = REVISIONS
    if what == "hash":
        r["frozen_sha256"] = "1" * 64
    elif what == "wrong result fixture":
        row["away"] = row["home"]
    elif what == "wrong kickoff":
        row["kickoff_iso"] = "2026-01-02T16:00:00Z"
    elif what == "pre-match result":
        row["observed_utc"] = "2026-01-01T15:00:00Z"
    elif what == "duplicate result":
        r["results"].append(row)
    else:
        versions = ("b" * 64, "c" * 64)
    with pytest.raises(ValueError):
        g.evaluate(f, r, revisions=versions)


def test_coupons_separate_from_forecast_metrics_and_reject_stale_prices():
    f, r = _bundle(1)
    row = f["fixtures"][0]
    f["coupons"] = [{"slot": "morning", "decision_utc": row["decision_utc"], "candidate": [],
                     "baseline": [{"code": row["code"], "selection": "MS 0", "odds": 1.2, "source": "nesine",
                                   "quote_utc": row["inputs_utc"], "quote_id": "abc", "status": "open"}]}]
    summary = _run(f, r)["coupons"]
    assert summary["candidate"]["passes"] == 1
    assert summary["baseline"]["all_won_rate"] == 1 and summary["baseline"]["roi"] == pytest.approx(.2)
    r["results"] = []
    assert _run(f, r)["coupons"]["baseline"]["roi"] is None
    f["coupons"][0]["baseline"][0]["quote_utc"] = "2025-01-01T00:00:00Z"
    with pytest.raises(ValueError, match="coupon"):
        _run(f, r)


def _cli():
    path = Path(__file__).resolve().parents[1] / "scripts" / "model_yayin_kapisi.py"
    spec = importlib.util.spec_from_file_location("release_cli_test", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.mark.parametrize("which", ["ok", "late", "missing batch", "changed forecast", "missing fixture"])
def test_published_batch_receipt_enforced(monkeypatch, which):
    cli = _cli()
    f, _ = _bundle(2)
    plan = {key: f[key] for key in cli.PLAN_FIELDS}
    batch = {"plan_sha256": g.digest(plan), "fixtures": f["fixtures"][:]}
    if which == "missing fixture":
        batch["fixtures"] = batch["fixtures"][:1]
    if which == "changed forecast":
        batch["fixtures"][0] = {**batch["fixtures"][0], "candidate": {**batch["fixtures"][0]["candidate"], "MS 0": .7}}
    receipts = {"plan_run": 1, "batches": [{"name": "round1" if which != "missing batch" else "round2", "run": 2}]}
    monkeypatch.setattr(cli, "_receipt", lambda repo, base, run_id, path, token:
                        (plan, g._stamp("2025-12-31T00:00:00Z")) if run_id == 1 else
                        (batch, START if which == "late" else START - dt.timedelta(minutes=10)))
    if which == "ok":
        cli.verify_publication(f, receipts, repo="test/repo", base="test", token="test")
    else:
        with pytest.raises(ValueError):
            cli.verify_publication(f, receipts, repo="test/repo", base="test", token="test")


def test_receipt_must_be_same_repo_main_push_and_read_committed_blob(monkeypatch):
    cli = _cli()
    sha = "a" * 40
    run = {"id": 2, "event": "push", "head_branch": "main", "path": ".github/workflows/ci-tests.yml",
           "head_sha": sha, "head_repository": {"full_name": "test/repo"}, "created_at": "2026-01-01T07:00:00Z"}
    calls = []
    monkeypatch.setattr(cli, "_run", lambda *args: run)
    def git(*args):
        calls.append(args)
        return b'{"x":1}'
    monkeypatch.setattr(cli, "_git", git)
    assert cli._receipt("test/repo", sha, 2, "p.json", "t")[0] == {"x": 1}
    assert calls == [("merge-base", "--is-ancestor", sha, sha), ("show", sha + ":p.json")]
    run["event"] = "pull_request"
    with pytest.raises(ValueError, match="main push"):
        cli._receipt("test/repo", sha, 2, "p.json", "t")


def test_probabilities_must_agree_across_canonical_market_partitions():
    f, r = _bundle(1)
    arm = f["fixtures"][0]["candidate"]
    arm["MS 1"] += .1
    arm["MS 2"] -= .1
    with pytest.raises(ValueError, match="marginals"):
        _run(f, r)


def test_cli_blocks_protected_model_commit_without_any_evidence(tmp_path, monkeypatch, capsys):
    import subprocess
    import sys

    cli = _cli()
    monkeypatch.setattr(cli, "ROOT", tmp_path)

    def git(*args):
        return subprocess.check_output(["git", *args], cwd=tmp_path, text=True).strip()

    git("init", "-q")
    git("config", "user.name", "Testing")
    git("config", "user.email", "test@example.invalid")
    model = tmp_path / "src" / "quantfoot" / "models" / "forecast.py"
    model.parent.mkdir(parents=True)
    model.write_text("weight = 1\n", encoding="utf-8")
    git("add", ".")
    git("commit", "-qm", "base")
    base = git("rev-parse", "HEAD")
    elo = tmp_path / "data" / "calibration" / "elo_1x2.json"
    elo.parent.mkdir(parents=True)
    elo.write_text("{}", encoding="utf-8")
    git("add", ".")
    git("commit", "-qm", "routine Elo refresh")
    data_only = git("rev-parse", "HEAD")
    monkeypatch.setattr(sys, "argv", ["gate", "--base", base, "--head", data_only])
    assert cli.main() == 0
    model.write_text("weight = 2\n", encoding="utf-8")
    git("add", ".")
    git("commit", "-qm", "change protected model")
    head = git("rev-parse", "HEAD")
    monkeypatch.setattr(sys, "argv", ["gate", "--base", base, "--head", head])
    assert cli.main() == 1
    assert "KAPALI" in capsys.readouterr().err


@pytest.mark.parametrize("path", [
    "src/quantfoot/settings.py", "data/lig_yari_oranlari.csv", "data/lig_oranlari.csv"
])
def test_production_tuning_inputs_cannot_change_without_release_evidence(path, tmp_path, monkeypatch):
    import subprocess
    import sys

    cli = _cli()
    monkeypatch.setattr(cli, "ROOT", tmp_path)

    def git(*args):
        return subprocess.check_output(["git", *args], cwd=tmp_path, text=True).strip()

    git("init", "-q")
    git("config", "user.name", "Testing")
    git("config", "user.email", "test@example.invalid")
    source = tmp_path / path
    source.parent.mkdir(parents=True, exist_ok=True)
    source.write_text("before\n", encoding="utf-8")
    git("add", ".")
    git("commit", "-qm", "base")
    base = git("rev-parse", "HEAD")
    source.write_text("after\n", encoding="utf-8")
    git("add", ".")
    git("commit", "-qm", "change")
    head = git("rev-parse", "HEAD")
    assert cli.fingerprint(base) != cli.fingerprint(head)
    monkeypatch.setattr(sys, "argv", ["gate", "--base", base, "--head", head])
    assert cli.main() == 1
