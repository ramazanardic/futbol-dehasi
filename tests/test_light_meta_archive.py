from hashlib import sha256
import io
import zipfile

import pytest

from light_meta_archive import put_once, verified_zip


def test_append_only_path(tmp_path):
    p=tmp_path/"sub"/"record"
    put_once(p,b"original")
    put_once(p,b"original")
    with pytest.raises(ValueError,match="overwrite"):
        put_once(p,b"altered")
    assert p.read_bytes()==b"original"


def test_verified_zip_rejects_wrong_digest_and_extra_files():
    b=io.BytesIO()
    with zipfile.ZipFile(b,"w") as z:
        z.writestr("forward.json","{}")
    raw=b.getvalue()
    meta={"digest":"sha256:"+sha256(raw).hexdigest()}
    assert verified_zip(raw,meta,"forward.json")==b"{}"
    with pytest.raises(ValueError,match="digest"):
        verified_zip(raw+b"x",meta,"forward.json")
    with pytest.raises(ValueError,match="contents"):
        verified_zip(raw,meta,"policy.json")
