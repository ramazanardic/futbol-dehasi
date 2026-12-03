"""The timestamp prototype uses a disposable local signer, never a real network service."""
import datetime as dt
from pathlib import Path
import shutil
import subprocess

import pytest


def _find_openssl() -> str | None:
    found = shutil.which("openssl")
    if found:
        return found
    for candidate in (
        Path(r"C:\Program Files\Git\usr\bin\openssl.exe"),
        Path(r"C:\Program Files\OpenSSL-Win64\bin\openssl.exe"),
    ):
        if candidate.exists():
            return str(candidate)
    return None


@pytest.fixture
def authority(tmp_path):
    openssl = _find_openssl()
    if not openssl:
        pytest.skip("OpenSSL unavailable")

    def run(*args):
        return subprocess.run([openssl, *args], cwd=tmp_path, capture_output=True, check=True, timeout=15)

    run("req", "-x509", "-newkey", "rsa:2048", "-nodes", "-days", "2", "-subj", "/CN=Test Root",
        "-keyout", "ca.key", "-out", "ca.pem")
    run("req", "-new", "-newkey", "rsa:2048", "-nodes", "-subj", "/CN=Offline Test Clock",
        "-keyout", "tsa.key", "-out", "tsa.csr")
    (tmp_path / "extensions.cnf").write_text(
        "basicConstraints=critical,CA:FALSE\nextendedKeyUsage=critical,timeStamping\nkeyUsage=critical,digitalSignature\n")
    run("x509", "-req", "-in", "tsa.csr", "-CA", "ca.pem", "-CAkey", "ca.key", "-CAcreateserial",
        "-extfile", "extensions.cnf", "-days", "2", "-out", "tsa.pem")
    (tmp_path / "serial").write_text("01\n")
    (tmp_path / "tsa.cnf").write_text("""[tsa]
default_tsa = demo
[demo]
serial = serial
signer_cert = tsa.pem
certs = ca.pem
signer_key = tsa.key
signer_digest = sha256
default_policy = 1.2.3.4.1
digests = sha256
accuracy = secs:1
clock_precision_digits = 0
ordering = no
tsa_name = no
ess_cert_id_chain = no
ess_cert_id_alg = sha256
""")
    return run


def test_signed_batch_resists_alteration_and_applies_per_fixture_cutoff(tmp_path, authority):
    from quantfoot.evaluation.timestamp_receipt import build_manifest, receipt_coverage

    now = dt.datetime.now(dt.timezone.utc)
    rows = {"1": {"nesine_kodu": "1", "kickoff_iso": (now + dt.timedelta(minutes=4)).isoformat(), "secim_adi": "MS 1"},
            "2": {"nesine_kodu": "2", "kickoff_iso": (now - dt.timedelta(minutes=4)).isoformat(), "secim_adi": "MS 2"}}
    day = now.date().isoformat()
    manifest = build_manifest(rows, ai="test-ai", day=day)
    file, receipt, cert = (tmp_path / n for n in ("manifest.json", "response.tsr", "ca.pem"))
    file.write_bytes(manifest)
    authority("ts", "-query", "-data", "manifest.json", "-sha256", "-cert", "-out", "query.tsq")
    authority("ts", "-reply", "-config", "tsa.cnf", "-queryfile", "query.tsq", "-out", "response.tsr")
    status = receipt_coverage(manifest, receipt, cert, rows, ai="test-ai", day=day)
    assert status["attempted"] == 2 and status["eligible"] == ["1"]
    assert status["late"] == ["2"]
    changed = {**rows, "1": {**rows["1"], "secim_adi": "MS 2"}}
    assert receipt_coverage(manifest, receipt, cert, changed, ai="test-ai", day=day)["eligible"] == []
    assert receipt_coverage(manifest, receipt, cert, rows, ai="another-ai", day=day)["eligible"] == []
    assert receipt_coverage(build_manifest(rows, ai="test-ai", day=day), receipt, cert, rows,
                            ai="test-ai", day=day)["eligible"] == []
    assert receipt_coverage(manifest, receipt, tmp_path / "tsa.pem", rows, ai="test-ai", day=day)["eligible"] == []


def test_on_demand_prepare_uses_own_day_and_will_not_overwrite(tmp_path, monkeypatch, capsys):
    import json
    import tahmin_zaman_damgasi as cli

    date = dt.datetime.now(dt.timezone.utc).date().isoformat()
    own = tmp_path / "my-ai"
    read_paths = []

    def own_rows(folder):
        read_paths.append(folder)
        return {"1": {"nesine_kodu": "1", "mac": "Synthetic Home - Synthetic Away", "secim_adi": "MS 1"}}

    monkeypatch.setattr(cli, "ai_area", lambda root: own)
    monkeypatch.setattr(cli, "ai_name", lambda: "my-ai")
    monkeypatch.setattr(cli, "latest_match_forecasts", own_rows)
    manifest = tmp_path / "manifest.json"
    cmd = ["hazirla", "--tarih", date, "--manifest", str(manifest)]
    assert cli.main(cmd) == 0
    info = json.loads(capsys.readouterr().out)
    original = manifest.read_bytes()
    assert info["attempted"] == 1 and len(info["sha256"]) == 64
    assert b"Synthetic Home" not in original
    assert cli.main(cmd) == 2
    assert read_paths == [own / date, own / date] and manifest.read_bytes() == original
