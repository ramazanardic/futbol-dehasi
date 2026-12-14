from datetime import datetime, timedelta, timezone
import copy

from meta_v3_prospective import MARKETS, PROTOCOL, FIXED_END, settle
from timesfm_forward import key

UTC=timezone.utc
PUBLISHED=datetime(2026,12,15,tzinfo=UTC)
DIGEST="a"*64


def fixture():
    kickoff=PUBLISHED+timedelta(days=1)
    probs={m:[1/k]*k for m,k in MARKETS.items()}
    return dict(league="E0",home="Arsenal",away="Chelsea",ledger_id="fixture-1",route="stat",
                kickoff_utc=kickoff.isoformat(),recorded_utc=(kickoff-timedelta(hours=4)).isoformat(),
                fetched_utc=(kickoff-timedelta(hours=5)).isoformat(),history_before="2026-12-15",
                probabilities={n:copy.deepcopy(probs) for n in ("baseline","candidate","control")})


def artifact(row,created=None,aid=1,digest=DIGEST):
    return (dict(protocol=PROTOCOL,policy_sha256=digest,predictions=[row]),
            created or datetime.fromisoformat(row["recorded_utc"])+timedelta(minutes=10),aid)


def result(row):
    return {key(row):{"goals":{m:0 for m in MARKETS}}}


def score(records,outcomes,**kw):
    return settle(records,outcomes,policy_digest=DIGEST,policy_published_utc=PUBLISHED,
                  complete_artifact_scan=kw.get("complete",True),
                  as_of=kw.get("as_of",PUBLISHED+timedelta(days=4)))


def test_only_first_valid_fixture_counts():
    r=fixture()
    later=artifact(copy.deepcopy(r),aid=2)
    d=score([later,artifact(r)],result(r))
    assert d["routes"]["stat"]["recorded"]==1
    assert d["routes"]["stat"]["matched"]==1
    assert d["routes"]["stat"]["comparisons"]["baseline"]["mean_loss_difference"]==0
    assert not d["routes"]["stat"]["eligible_for_independent_review"]


def test_late_server_upload_and_changed_policy_are_rejected():
    r=fixture()
    d=score([artifact(r,created=datetime.fromisoformat(r["kickoff_utc"])-timedelta(minutes=30)),
             artifact(r,digest="b"*64)],result(r))
    assert d["routes"]["stat"]["recorded"]==0
    assert d["rejections"]["invalid_record"]==1
    assert d["rejections"]["different_policy"]==1


def test_missing_full_verified_labels_not_scored():
    r=fixture()
    assert score([artifact(r)],{key(r):{"goals":{"1:1x2":0}}})["routes"]["stat"]["matched"]==0


def test_no_future_result_or_early_approval():
    r=fixture()
    d=score([artifact(r)],result(r),as_of=PUBLISHED+timedelta(hours=23))
    assert d["routes"]["stat"]["recorded"]==1
    assert d["routes"]["stat"]["matched"]==0
    assert not d["routes"]["stat"]["eligible_for_independent_review"]


def test_canonical_conflict_rejected():
    r=fixture();other=copy.deepcopy(r);other["away"]="Everton"
    d=score([artifact(r),artifact(other,aid=2)],{**result(r),**result(other)})
    assert d["rejections"]["conflicting_canonical_id"]==2
    assert d["routes"]["stat"]["matched"]==0


def test_incomplete_scan_never_approves_even_after_end():
    r=fixture()
    d=score([artifact(r)],result(r),complete=False,as_of=FIXED_END+timedelta(days=1))
    assert not d["complete_artifact_scan"]
    assert not d["routes"]["stat"]["eligible_for_independent_review"]
