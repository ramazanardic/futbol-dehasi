"""Nesine aylık arşivinde sıra, içerik, yeniden başlatma ve geriye dönük ölçüm."""

import gzip
import shutil
from pathlib import Path

import pytest

import defter_ekleme_denetimi as guard
import gec_fiyat_olcum as late
import ileri_kayit as cli
from quantfoot.evaluation import ileri_kayit as ik

ROW = {"id": "ç", "kickoff_utc": "2026-12-19T20:00:00Z"}


def _stream(root):
    return guard._assemble({p.relative_to(root).as_posix(): p.read_bytes() for p in root.glob("*/nesine.jsonl*")})


def test_rotation_threshold_append_order_and_duplicates(tmp_path, monkeypatch):
    ledger = ik.Ledger(tmp_path)
    ledger.append("nesine", [ROW])
    raw = ledger.path("nesine", "2026-12")
    original = raw.read_bytes()
    assert ledger.compress_nesine("2026-12") == []
    monkeypatch.setattr(ik, "NESINE_ROTATE_BYTES", len(original))
    before = _stream(tmp_path)
    assert cli.main(["--adim", "sikistir", "--kok", str(tmp_path), "--rapor", str(tmp_path / "reports"),
                     "--simdi", "2026-12-19T20:00:00Z"]) == 0
    assert not raw.exists() and _stream(tmp_path) == before
    archive = raw.with_suffix(".jsonl.gz")
    prefix = archive.read_bytes()
    ledger.append("nesine", [ROW])
    assert ledger.compress_nesine("2026-12") == [raw, archive]
    assert archive.read_bytes().startswith(prefix)
    assert gzip.decompress(archive.read_bytes()) == original * 2
    assert ledger.compress_nesine("2026-12") == []
    ledger.append("nesine", [dict(ROW, id="new")])
    expected = [ROW, ROW, dict(ROW, id="new")]
    assert ledger.read("nesine") == late.kayitlar("nesine.jsonl", tmp_path) == expected
    assert guard.compare(before, _stream(tmp_path)) == ([], 0)


def test_month_boundary_leaves_other_files_untouched(tmp_path):
    ledger = ik.Ledger(tmp_path)
    jan = dict(ROW, kickoff_utc="2026-12-31T21:00:00Z")
    ledger.append("nesine", [ROW, jan])
    ledger.append("fiyatlar", [ROW])
    assert cli.main(["--adim", "sikistir", "--kok", str(tmp_path), "--rapor", str(tmp_path / "reports"),
                     "--simdi", "2026-12-31T21:00:00Z"]) == 0
    assert not ledger.path("nesine", "2026-12").exists()
    assert ledger.path("nesine", "2027-01").exists()
    assert ledger.path("fiyatlar", "2026-12").exists()
    assert ledger.read("nesine") == [ROW, jan]


def test_interruption_after_publish_is_recoverable(tmp_path, monkeypatch):
    ledger = ik.Ledger(tmp_path)
    ledger.append("nesine", [ROW])
    raw = ledger.path("nesine", "2026-12")
    unlink = Path.unlink

    def stop(path, *args, **kwargs):
        if path == raw:
            raise OSError("stop")
        return unlink(path, *args, **kwargs)

    with monkeypatch.context() as m:
        m.setattr(Path, "unlink", stop)
        with pytest.raises(OSError, match="stop"):
            ledger.compress_nesine("2027-01")
    assert raw.exists() and ledger.read("nesine") == [ROW]
    ledger.append("nesine", [dict(ROW, id="after")])
    assert ledger.read("nesine") == [ROW, dict(ROW, id="after")]
    assert not list(tmp_path.rglob("*.tmp"))


def test_corruption_does_not_overwrite_inputs(tmp_path, monkeypatch):
    ledger = ik.Ledger(tmp_path)
    ledger.append("nesine", [ROW])
    raw = ledger.path("nesine", "2026-12")
    archive = raw.with_suffix(".jsonl.gz")
    original = raw.read_bytes()
    archive.write_bytes(b"bad gzip")
    with pytest.raises(gzip.BadGzipFile):
        ledger.compress_nesine("2027-01")
    assert archive.read_bytes() == b"bad gzip" and raw.read_bytes() == original
    archive.unlink()
    monkeypatch.setattr(gzip, "decompress", lambda _: b"bad")
    with pytest.raises(OSError, match="doğrulanamadı"):
        ledger.compress_nesine("2027-01")
    assert not archive.exists() and raw.read_bytes() == original
    assert not list(tmp_path.rglob("*.tmp"))


def test_real_partition_byte_roundtrip_in_sandbox(tmp_path):
    root = Path(__file__).resolve().parents[1] / "data" / "ileri_kayit"
    parts = sorted(root.glob("????-??/nesine.jsonl"))
    if not parts:
        return  # clean install or immediately after rotation
    source = parts[-1]
    folder = tmp_path / source.parent.name
    folder.mkdir()
    for p in source.parent.glob("nesine.jsonl*"):
        shutil.copyfile(p, folder / p.name)
    before = _stream(tmp_path)
    assert ik.Ledger(tmp_path).compress_nesine("9999-12")
    assert _stream(tmp_path) == before
