"""Score one frozen PSL research comparison without fetching or writing any data.

Supply the pinned report bytes, its independently verified SHA-256, and separately
checked PSL and ESPN evidence. This command never trains or promotes a model.
"""
import argparse
import datetime as dt
import hashlib
import json
import math
import re
from pathlib import Path
from urllib.parse import urlsplit

from quantfoot.evaluation.psl_archive_research import _identity, _utc

OUTCOMES = ("home", "draw", "away")


def _evidence(source, row, target, kickoff, as_of):
    event = row.get("event_id")
    url = urlsplit(row.get("source", ""))
    if not isinstance(event, str) or not re.fullmatch(r"[0-9]+", event) or url.scheme != "https":
        raise ValueError("unverified_source_identity")
    if source == "psl":
        valid = url.netloc in {"psl.co.za", "www.psl.co.za"} and re.fullmatch(
            rf"/matchcentre/detail/{event}(?:-[a-z0-9-]+)?/?", url.path
        )
    else:
        valid = url.netloc in {"espn.com", "www.espn.com"} and re.fullmatch(
            rf"/soccer/(?:match|game)/[^?#]*/gameId/{event}(?:/[a-z0-9-]+)?/?", url.path
        )
    if not valid:
        raise ValueError("unverified_source_identity")
    if row.get("status") != "FT":
        raise ValueError("not_regular_time_final")
    if (_utc(row.get("kickoff_utc")) != kickoff
            or _identity(kickoff.date().isoformat(), row.get("home"), row.get("away")) != target):
        raise ValueError("fixture_identity_mismatch")
    observed = _utc(row.get("observed_utc"))
    if not kickoff + dt.timedelta(minutes=90) < observed <= as_of:
        raise ValueError("invalid_result_time")
    ft = row.get("ft")
    if not isinstance(ft, list) or len(ft) != 2 or any(type(x) is not int or x < 0 for x in ft):
        raise ValueError("invalid_final_score")
    return ft, {"source": row["source"], "event_id": event, "observed_utc": observed.isoformat()}


def _metrics(vector, actual):
    if any(type(p) not in {int, float} or not 0.0 <= p <= 1.0 for p in vector):
        raise ValueError("invalid_probability")
    if not math.isclose(sum(vector), 1.0, rel_tol=0.0, abs_tol=1e-6):
        raise ValueError("invalid_probability_sum")
    return {"log_loss": -math.log(max(vector[actual], 1e-15)),
            "brier": sum((p - (i == actual)) ** 2 for i, p in enumerate(vector))}


def score(blob, sha256, evidence, *, as_of):
    digest = hashlib.sha256(blob).hexdigest()
    if digest != sha256:
        raise ValueError("forecast_digest_mismatch")
    report = json.loads(blob)
    if report.get("purpose") != "research_only_no_production_ledger" or report.get("result_known") is not False:
        raise ValueError("unexpected_research_scope")
    ko = _utc(report["kickoff_utc"])
    generated = _utc(report["generated_utc"])
    if generated >= ko:
        raise ValueError("forecast_not_frozen_before_kickoff")
    if not (_utc(report["control_utc"]) < _utc(report["latest_two_source_observation_utc"])
            < _utc(report["paired_input_cutoff_utc"]) <= generated):
        raise ValueError("invalid_observation_order")

    day = ko.date().isoformat()
    target = _identity(day, *report["target"].split("–"))
    arms = report["arms"]
    base = arms["base"]
    if base != arms["control_before_observation"]:
        raise ValueError("failed_pre_observation_control")
    augmented = arms["augmented"]
    if (base["training_rows"], augmented["training_rows"]) != (86, 93) or any(
        dt.date.fromisoformat(arm["latest_training_date"]) >= ko.date() for arm in (base, augmented)
    ):
        raise ValueError("invalid_training_scope")

    if set(evidence) != {"psl", "espn"}:
        raise ValueError("pending_second_source")
    now = _utc(as_of)
    scores, refs = {}, {}
    for source in ("psl", "espn"):
        scores[source], refs[source] = _evidence(source, evidence[source], target, ko, now)
    if scores["psl"] != scores["espn"]:
        raise ValueError("score_conflict")
    home, away = scores["psl"]

    expected = {"1x2": OUTCOMES, **{f"{line} Üst": home + away > line for line in (1.5, 2.5, 3.5, 4.5)},
                "KG Var": min(home, away) > 0, "Ev 1.5 Üst": home >= 2, "Dep 1.5 Üst": away >= 2}
    forecasts = {"base": base["forecast"], "augmented": augmented["forecast"]}
    for f in forecasts.values():
        if set(f) != (set(OUTCOMES) | (expected.keys() - {"1x2"})):
            raise ValueError("unexpected_market_set")
    actual = OUTCOMES[0 if home > away else 1 if home == away else 2]
    markets, delta = {}, {}
    for market, truth in expected.items():
        row = {"actual": actual if market == "1x2" else truth}
        for label, probs in forecasts.items():
            if market == "1x2":
                row[label] = _metrics([probs[k] for k in OUTCOMES], OUTCOMES.index(actual))
            else:
                p = probs[market]
                if type(p) not in {int, float} or not 0.0 <= p <= 1.0:
                    raise ValueError("invalid_probability")
                row[label] = _metrics([1 - p, p], int(truth))
                row[label]["brier"] /= 2  # Standard binary Brier, not the sum over both classes.
        markets[market] = row
        delta[market] = {k: row["augmented"][k] - v for k, v in row["base"].items()}
    return {"forecast_sha256": digest, "target": report["target"], "kickoff_utc": ko.isoformat(),
            "ft": scores["psl"], "evidence": refs, "n_paired": 1, "decision_eligible": False,
            "status": "insufficient_sample", "markets": markets, "delta": delta}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("evidence", type=Path, help="JSON containing psl and espn, each with ordered teams, "
                        "kickoff_utc, observed_utc, source URL, event_id, status and ft.")
    parser.add_argument("--sha256", required=True)
    parser.add_argument("--as-of", required=True)
    args = parser.parse_args()
    try:
        result = score(args.report.read_bytes(), args.sha256, json.loads(args.evidence.read_text(encoding="utf-8")),
                       as_of=args.as_of)
    except (ValueError, TypeError, KeyError, OSError) as exc:
        parser.exit(1, f"{exc}\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
