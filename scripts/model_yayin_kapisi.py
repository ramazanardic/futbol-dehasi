#!/usr/bin/env python3
"""Check a football-model release against GitHub-published pre-match evidence."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from quantfoot.evaluation.yayin_kapisi import _stamp, digest, evaluate  # noqa: E402

ROOTS = ("src/quantfoot/models", "src/quantfoot/markets", "src/quantfoot/settings.py",
         "data/calibration", "data/lig_yari_oranlari.csv", "data/lig_oranlari.csv",
         "scripts/nesine_global.py")
RELEASE = "data/model_release"
PLAN_FIELDS = ("schema", "baseline_revision", "candidate_revision", "primary_probe", "plan_utc",
               "baseline_training_end_utc", "candidate_training_end_utc", "batch_names")
GIT_SHA = re.compile(r"[0-9a-f]{40}")
RUN_ID = re.compile(r"[1-9][0-9]{0,19}")


def _git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, check=True, capture_output=True).stdout


def _ref(sha):
    if not isinstance(sha, str) or GIT_SHA.fullmatch(sha) is None:
        raise ValueError("a full Git commit SHA is required")
    return sha


def fingerprint(sha):
    entries = _git("ls-tree", "-r", "-z", _ref(sha), "--", *ROOTS)
    entries = b"\0".join(entry for entry in entries.split(b"\0")
                         if not entry.endswith(b"\tdata/calibration/elo_1x2.json"))
    if not entries:
        raise ValueError("no protected model files in Git tree")
    return digest(entries.decode("utf-8"))


def _read(text):
    def pairs(items):
        out = {}
        for name, value in items:
            if name in out:
                raise ValueError(f"duplicate JSON key: {name}")
            out[name] = value
        return out
    return json.loads(text, object_pairs_hook=pairs,
                      parse_constant=lambda v: (_ for _ in ()).throw(ValueError(f"invalid JSON value: {v}")))


def _run(repo, run_id, token):
    if (not RUN_ID.fullmatch(str(run_id)) or
            re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repo) is None or not token):
        raise ValueError("invalid GitHub receipt, repository or missing CI token")
    url = f"https://api.github.com/repos/{repo}/actions/runs/{run_id}"
    req = Request(url, headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"})
    with urlopen(req, timeout=15) as response:
        return _read(response.read())


def _receipt(repo, base, run_id, path, token):
    details = _run(repo, run_id, token)
    if (details.get("event") != "push" or details.get("head_branch") != "main"
            or details.get("path") != ".github/workflows/ci-tests.yml"
            or str(details.get("id")) != str(run_id)
            or (details.get("head_repository") or {}).get("full_name", "").casefold() != repo.casefold()):
        raise ValueError("receipt is not from a main push on the expected GitHub workflow")
    sha = _ref(details.get("head_sha"))
    _git("merge-base", "--is-ancestor", sha, _ref(base))
    return _read(_git("show", f"{sha}:{path}")), _stamp(details["created_at"])


def verify_publication(frozen, receipts, *, repo, base, token):
    plan, published = _receipt(repo, base, receipts["plan_run"], f"{RELEASE}/plan.json", token)
    if plan != {key: frozen[key] for key in PLAN_FIELDS} or _stamp(plan["plan_utc"]) > published:
        raise ValueError("the locked release plan does not match")
    if not isinstance(receipts["batches"], list) or not receipts["batches"]:
        raise ValueError("pre-match receipts required")
    observed = {}
    coupons = []
    paths = set()
    for receipt in receipts["batches"]:
        name = receipt["name"]
        if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9_-]{1,48}", name) or name in paths:
            raise ValueError("duplicate or invalid batch name")
        paths.add(name)
        batch, published_batch = _receipt(repo, base, receipt["run"], f"{RELEASE}/batches/{name}.json", token)
        if batch.get("plan_sha256") != digest(plan) or not isinstance(batch.get("fixtures"), list):
            raise ValueError("batch not tied to the locked plan")
        for row in batch["fixtures"]:
            code = row["code"]
            if code in observed or not published <= _stamp(row["decision_utc"]) <= published_batch < _stamp(row["kickoff_iso"]):
                raise ValueError("duplicate fixture or late publication receipt")
            observed[code] = row
        batch_codes = {row["code"] for row in batch["fixtures"]}
        for row in batch.get("coupons", []):
            if not published <= _stamp(row["decision_utc"]) <= published_batch:
                raise ValueError("invalid coupon publication chronology")
            if any(leg["code"] not in batch_codes for arm in ("baseline", "candidate") for leg in row[arm]):
                raise ValueError("coupon cannot reference a fixture outside its published batch")
            times = {_stamp(x["kickoff_iso"]) for x in batch["fixtures"]}
            if not times or published_batch >= min(times):
                raise ValueError("coupon batch receipt must precede all its fixtures")
            coupons.append(row)
    if sorted(paths) != sorted(plan["batch_names"]):
        raise ValueError("all planned batch names are required, with no substitutions")
    if sorted(map(digest, coupons)) != sorted(map(digest, frozen.get("coupons", []))):
        raise ValueError("coupon decisions differ from the published batches")
    expected = {row["code"]: row for row in frozen["fixtures"]}
    if len(expected) != len(frozen["fixtures"]) or observed != expected:
        raise ValueError("evaluation cohort differs from published forecast batches")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--base", required=True)
    ap.add_argument("--head", required=True)
    ap.add_argument("--repo", default="ramazanardic/futbol-dehasi")
    ap.add_argument("--fingerprint", action="store_true", help="print the two model tree fingerprints and exit")
    ap.add_argument("--report", type=Path)
    args = ap.parse_args()
    try:
        base, head = map(_ref, (args.base, args.head))
        revisions = fingerprint(base), fingerprint(head)
        if args.fingerprint:
            print(json.dumps(dict(zip(("baseline_revision", "candidate_revision"), revisions, strict=True))))
            return 0
        if revisions[0] == revisions[1]:
            print("Model yayın kapısı: korunan tahmin kodu/kalibrasyon değişmedi.")
            return 0
        root = ROOT / RELEASE
        frozen = _read((root / "frozen.json").read_bytes())
        results = _read((root / "results.json").read_bytes())
        receipts = _read((root / "receipts.json").read_bytes())
        verify_publication(frozen, receipts, repo=args.repo, base=base, token=os.getenv("GH_TOKEN"))
        report = evaluate(frozen, results, revisions=revisions)
        report["published_before_kickoff"] = True
        if args.report:
            args.report.write_text(json.dumps(report, ensure_ascii=False, allow_nan=False, indent=2) + "\n", encoding="utf-8")
        for family, info in report["families"].items():
            print(f"{family}: {info['state']} ({info['paired']}/{info['planned']})")
        print(f"Yayın uygun: {report['eligible']}; birincil ölçüm iyileşti: {report['primary_superior']}")
        return 0 if report["eligible"] else 1
    except (OSError, subprocess.CalledProcessError, ValueError, KeyError, TypeError, AttributeError) as exc:
        print(f"Model yayın kapısı: KAPALI ({exc})", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
