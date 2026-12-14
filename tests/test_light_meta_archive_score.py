import json
from pathlib import Path
from hashlib import sha256
import io
import zipfile

import pytest

import light_meta_archive_score as score


def make_policy(root, monkeypatch):
    root.mkdir()
    policy=b'{"policy":"test"}\n'
    buf=io.BytesIO()
    with zipfile.ZipFile(buf,"w") as z:
        z.writestr("policy.json",policy)
    raw=buf.getvalue()
    monkeypatch.setattr(score,"POLICY_SHA",sha256(policy).hexdigest())
    meta=dict(id=score.SEED_ARTIFACT,created_at=score.POLICY_PUBLISHED,
              workflow_run={"id":score.SEED_RUN},digest="sha256:"+sha256(raw).hexdigest())
    (root/"policy.json").write_bytes(policy)
    (root/"policy-source.zip").write_bytes(raw)
    (root/"policy-source.json").write_text(json.dumps(meta))


def test_empty_archive_and_tampered_policy(tmp_path,monkeypatch):
    root=tmp_path/"study"
    make_policy(root,monkeypatch)
    assert score.read_archive(root)==[]
    (root/"policy.json").write_text("{}")
    with pytest.raises(ValueError,match="policy identity"):
        score.read_archive(root)


def test_archived_record_zip_and_json_must_match(tmp_path,monkeypatch):
    root=tmp_path/"study"
    make_policy(root,monkeypatch)
    run={"id":123,"run_attempt":1,"head_sha":"abc","head_branch":"research/timesfm-shadow"}
    report=dict(protocol=score.PROTOCOL,policy_sha256=score.POLICY_SHA,model_code_sha=score.MODEL_SHA,
                code_sha="abc",run_id="123",run_attempt="1",predictions=[])
    data=json.dumps(report).encode()
    b=io.BytesIO()
    with zipfile.ZipFile(b,"w") as z:
        z.writestr("forward.json",data)
    raw=b.getvalue()
    artifact=dict(id=456,name="timesfm-forward-record-123-1",created_at="2026-12-16T12:00:00Z",
                  digest="sha256:"+sha256(raw).hexdigest(),workflow_run={"id":123,"head_sha":"abc"})
    d=root/"records"/"123-1-456"
    d.mkdir(parents=True)
    (d/"source.json").write_text(json.dumps(dict(artifact=artifact,run=run)))
    (d/"forward.zip").write_bytes(raw)
    (d/"forward.json").write_bytes(data)
    assert len(score.read_archive(root))==1
    (d/"forward.json").write_text("{}")
    with pytest.raises(ValueError,match="JSON differs"):
        score.read_archive(root)
