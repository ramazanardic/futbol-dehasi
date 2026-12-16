import json
import subprocess

import pytest

import reconcile_ledger as cli
from quantfoot.evaluation import ileri_kayit as r


@pytest.mark.parametrize(("name", "claim"), [
    ("polymarket_golge", lambda n: {"bucket_15m": str(n), "kickoff_utc": "2026-12-16T22:00:00Z",
                                    "home": "Home", "away": "Away"}),
    ("uyari", lambda n: {"anahtar": f"fixture-{n}"}),
])
def test_restore_is_append_only_and_idempotent(tmp_path, name, claim):
    ledger = tmp_path / "main"
    backup = tmp_path / "pending"
    a, b = (x / "2026-12" / f"{name}.jsonl" for x in (ledger, backup))
    a.parent.mkdir(parents=True)
    b.parent.mkdir(parents=True)
    def line(n, price):
        return json.dumps({**claim(n), "price": price}) + "\n"
    first = line(1, 3)
    a.write_text(first, encoding="utf-8")
    b.write_text(line(1, 2) + line(2, 4) + line(2, 4), encoding="utf-8")
    assert r.restore_pending_appends(backup, ledger, name) == 1
    assert a.read_text(encoding="utf-8") == first + line(2, 4)
    assert r.restore_pending_appends(backup, ledger, name) == 0



def test_snapshot_then_restore_survives_a_parallel_commit(tmp_path, monkeypatch):
    monkeypatch.setattr(cli, "ROOT", tmp_path)
    ledger = tmp_path / "data" / "ileri_kayit"
    backup = tmp_path / "pending"
    path = ledger / "2026-12" / "uyari.jsonl"
    path.parent.mkdir(parents=True)
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    subprocess.run(["git", "config", "core.autocrlf", "false"], cwd=tmp_path, check=True)
    subprocess.run(["git", "config", "user.name", "Offline Test"], cwd=tmp_path, check=True)
    subprocess.run(["git", "config", "user.email", "offline@example.invalid"], cwd=tmp_path, check=True)
    def commit():
        subprocess.run(["git", "add", "--", str(path)], cwd=tmp_path, check=True)
        subprocess.run(["git", "commit", "-qm", "ledger"], cwd=tmp_path, check=True)
    original = b'{"anahtar":"original"}\n'
    path.write_bytes(original)
    commit()
    path.write_bytes(original + b'{"anahtar":"this-run"}\n')
    assert cli.snapshot(ledger, backup, "uyari") == 1
    path.write_bytes(original + b'{"anahtar":"parallel-run"}\n')
    commit()
    assert r.restore_pending_appends(backup, ledger, "uyari") == 1
    assert path.read_bytes() == original + b'{"anahtar":"parallel-run"}\n{"anahtar":"this-run"}\n'
