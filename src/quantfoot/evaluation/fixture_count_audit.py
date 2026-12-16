"""Count explicitly reviewed duplicate fixtures without changing the ledger."""
import argparse
import json
from collections import defaultdict
from pathlib import Path

from quantfoot.data.fixture_identity import fixture_key
from quantfoot.data.fixture_scope import excluded
from quantfoot.data.fixture_time import fixture_time
from quantfoot.evaluation import ileri_kayit as ik
from quantfoot.evaluation.psl_archive_research import _utc


def _provider_identity_conflict(ids, results, predictions):
    event_ids = defaultdict(set)
    source_pairs = defaultdict(set)
    for mid in ids:
        kickoff = _utc(predictions[mid]["kickoff_utc"])
        for row in results.get(mid, ()):
            if row.get("ft") is None:
                continue
            if _utc(row["kickoff_utc"]) != kickoff:
                return True
            for provider in ("espn_event", "livescore_event"):
                if not row.get(provider):
                    continue
                event_ids[provider].add(str(row[provider]))
                if provider == "espn_event":
                    if "espn_kickoff_utc" in row and fixture_time(row["espn_kickoff_utc"]) != kickoff:
                        return True
                    names = {"home": row.get("espn_ev"), "away": row.get("espn_dep")}
                else:
                    names = row.get("kaynak_takimlar") or {}
                if isinstance(names, dict) and (pair := fixture_key(names)):
                    source_pairs[provider].add(pair)
    return any(len(values) > 1 for values in (*event_ids.values(), *source_pairs.values()))


def _reviewed_result_status(ids, results, predictions):
    if _provider_identity_conflict(ids, results, predictions):
        return {"status": "provider_identity_conflict", "score": None}
    # Validate each row on its original ID. The normal ledger intentionally
    # drops a shared event across IDs; that must not hide disagreement here.
    scores = {}
    for mid in ids:
        rows = results.get(mid, ())
        if any(row.get("result_conflict") for row in rows):
            return {"status": "score_conflict", "score": None}
        votes = {tuple(valid[mid]["ft"]) for row in rows if (valid := ik.verified_results([row], predictions))}
        if len(votes) > 1:
            return {"status": "score_conflict", "score": None}
        if votes:
            scores[mid] = votes.pop()
    if len(scores) < 2:
        return {"status": "one_record_only" if scores else "pending_result", "score": None}
    unique = set(scores.values())
    return {"status": "agree", "score": list(unique.pop())} if len(unique) == 1 else {
        "status": "score_conflict", "score": None
    }


def audit(predictions, proof, *, as_of, results=()):
    """Collapse only reviewed ID pairs with exact kickoff and side-specific names.

    Other duplicate candidates remain separate; the resulting count is not proof
    that all retained IDs refer to different physical matches.
    """
    cutoff = _utc(as_of)
    if proof.get("purpose") != "research_only_not_an_engine_input":
        raise ValueError("unexpected_proof_scope")
    observed = _utc(proof["public_fixture_evidence_read_utc"])
    selected = ik.prematch(row for row in predictions if not excluded(row)
                          and row.get("kayit_utc") and _utc(row["kayit_utc"]) <= cutoff)
    pinned = {row["id"]: row for row in proof["matches"]}
    retained = set(selected)
    suppressed = {}
    reviewed_results = {}
    observed_results = defaultdict(list)
    for row in results:
        mid = row.get("id")
        if mid not in selected or excluded(row):
            continue
        try:
            if _utc(row["kayit_utc"]) <= cutoff:
                _utc(row["kickoff_utc"])
                known = ik.result_known_at(row)
                if known is not None and known <= cutoff:
                    observed_results[mid].append(row)
        except (KeyError, ValueError, TypeError):
            continue
    blocked, withheld = 0, 0
    claimed = set()
    for group in proof["confirmed_duplicate_id_examples"]:
        ids = group["fixture_rows"]
        if len(ids) != 2 or len(set(ids)) != 2 or claimed.intersection(ids) or not group.get("sources"):
            raise ValueError("invalid_reviewed_identity_group")
        claimed.update(ids)
        if not set(ids) <= selected.keys():
            continue
        if observed >= cutoff:
            withheld += 1
            continue
        kickoff = _utc(group["kickoff_utc"])
        for mid in ids:
            row, original = selected[mid], pinned[mid]
            if (_utc(row["kickoff_utc"]) != kickoff or _utc(original["kickoff_utc"]) != kickoff
                    or (row.get("home"), row.get("away")) != (original["home"], original["away"])
                    or (row.get("lig_adi") and row["lig_adi"] != original.get("stored_league_label"))):
                blocked += 1
                break
        else:
            keep, other = sorted(ids, key=lambda mid: (_utc(selected[mid]["kayit_utc"]), mid))
            suppressed[other] = keep
            retained.remove(other)
            reviewed_results[keep] = _reviewed_result_status(ids, observed_results, selected)

    return {"raw_fixture_ids": len(selected), "count_after_verified_dedup": len(retained),
            "verified_duplicates": len(suppressed), "blocked_groups": blocked, "withheld_groups": withheld,
            "retained_ids": sorted(retained), "suppressed_ids": suppressed, "reviewed_results": reviewed_results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", type=Path)
    parser.add_argument("proof", type=Path)
    parser.add_argument("--as-of", required=True)
    args = parser.parse_args()
    ledger = ik.Ledger(args.ledger)
    (predictions,) = ledger.read_canonical("tahminler")
    raw_results = ledger.read("sonuclar")
    result = audit(predictions, json.loads(args.proof.read_text(encoding="utf8")),
                   as_of=args.as_of, results=raw_results)
    cutoff = _utc(args.as_of)
    raw_forecasts = ik.prematch(row for row in ledger.read("tahminler")
                               if (stamp := fixture_time(row.get("kayit_utc"))) is not None and stamp <= cutoff)
    warnings = []
    ik.verified_results((row for row in raw_results
                         if (stamp := fixture_time(row.get("kayit_utc"))) is not None and stamp <= cutoff),
                        raw_forecasts, identity_warnings=warnings)
    result["rejected_identity_claims_with_verified_alternative"] = warnings
    # These are existing verified outcomes only; never move a result across IDs.
    (verified,) = ledger.read_canonical("sonuclar")
    settled = {row["id"] for row in verified if ik.result_known_at(row) is not None
               and ik.result_known_at(row) <= _utc(args.as_of)}
    result["suppressed_ids_with_result"] = sorted(settled.intersection(result["suppressed_ids"]))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
