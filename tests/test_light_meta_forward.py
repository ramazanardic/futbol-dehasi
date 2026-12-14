from datetime import datetime, timezone

import pytest

from light_meta_forward import read_policy, record
from meta_v3_prospective import settle


def test_policy_bytes_are_pinned(tmp_path):
    path=tmp_path/"policy.json"
    path.write_text("{}")
    with pytest.raises(ValueError,match="SHA256 mismatch"):
        read_policy(path)


def test_forward_before_registered_date_rejected(tmp_path):
    with pytest.raises(ValueError,match="Outside"):
        record(tmp_path,{},tmp_path/"out.json",
               clock=lambda:datetime(2026,12,14,tzinfo=timezone.utc))


def test_separate_stat_only_contract_no_approval():
    r=settle([],{},policy_digest="a"*64,
             policy_published_utc="2026-12-14T14:14:59Z",
             complete_artifact_scan=False,as_of="2026-12-16T00:00:00Z",
             protocol="light-meta-forward-v1",routes=("stat",))
    assert r["protocol"]=="light-meta-forward-v1"
    assert set(r["routes"])=={"stat"}
    assert not r["routes"]["stat"]["eligible_for_independent_review"]
