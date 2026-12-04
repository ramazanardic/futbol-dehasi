from datetime import datetime, timezone
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import kupon_calisma_kaydi as rk


def test_checkout_records_commit_and_reports_local_code_changes(tmp_path):
    def git(*args):
        return subprocess.run(["git", "-C", str(tmp_path), *args], check=True, capture_output=True, text=True)
    assert rk.checkout(tmp_path)["commit"] is None
    git("init")
    (tmp_path / "scripts").mkdir()
    code = tmp_path / "scripts" / "coupon.py"
    code.write_text("print(1)")
    git("add", ".")
    git("-c", "user.name=test", "-c", "user.email=test@example.invalid", "commit", "-m", "test")
    sha = git("rev-parse", "HEAD").stdout.strip()
    assert rk.checkout(tmp_path) == {"commit": sha, "tracked_inputs_dirty": False}
    (tmp_path / "tahminler").mkdir()
    (tmp_path / "tahminler" / "own.csv").touch()
    assert not rk.checkout(tmp_path)["tracked_inputs_dirty"]
    code.write_text("print(2)")
    assert rk.checkout(tmp_path) == {"commit": sha, "tracked_inputs_dirty": True}


def test_handoff_fingerprints_inputs_and_never_claims_version_when_changed():
    now = datetime(2026, 12, 4, 5, tzinfo=timezone.utc)
    sha = "a" * 40
    assert rk.digest({"b": 1, "a": 2}) == rk.digest({"a": 2, "b": 1})
    assert rk.digest({"a": float("nan")}) is None
    inputs = rk.setup_input([{"code": 1}], {}, {}, {"hedef": 5})
    assert len(inputs["analysis_sha256"]) == 64
    info = rk.make_record(start={"commit": sha, "tracked_inputs_dirty": False},
                          end={"commit": "b"*40, "tracked_inputs_dirty": False},
                          inputs=inputs, profile="chatgbttahmin", mode="banko", date="2026-12-04",
                          family="karma", target=5, decision=now,
                          legs=[{"odds_observed_at": now.isoformat(), "reference_members": [{"at": now.isoformat()}]}])
    assert info["checkout"]["state"] == "changed_during_run"
    assert info["nesine_observations"]["last_utc"] == now.isoformat()
    assert "sürüm değişti" in rk.markdown(info)
