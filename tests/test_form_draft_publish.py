import importlib.util
from pathlib import Path
from types import SimpleNamespace

import pytest

path = Path(__file__).resolve().parents[1] / "scripts" / "form_turet.py"
spec = importlib.util.spec_from_file_location("form_turet_draft", path)
draft = importlib.util.module_from_spec(spec)
spec.loader.exec_module(draft)
DATE = "2026-11-28"


def test_published_archive_is_protected_even_if_absent(tmp_path, monkeypatch):
    published = tmp_path / "published.csv"
    monkeypatch.setattr(draft.rf, "FORM_CSV", published)
    monkeypatch.setattr(draft.wr, "refresh_pool", lambda *a: pytest.fail("must not call sources"))
    with pytest.raises(ValueError, match="Yayımlanmış"):
        draft.build_draft(DATE, published)
    published.write_text("old")
    with pytest.raises(ValueError, match="Yayımlanmış"):
        draft.build_draft(DATE, published)
    assert published.read_text() == "old"


def test_empty_sources_leave_no_file(tmp_path, monkeypatch):
    monkeypatch.setattr(draft.wr, "refresh_pool", lambda *a: ([], {"espn_gun": 0}))
    output = tmp_path / "draft.csv"
    with pytest.raises(ValueError, match="satırı yok"):
        draft.build_draft(DATE, output, http=SimpleNamespace(log=[]))
    assert not output.exists()


def test_draft_tracks_partial_coverage_and_can_never_replace_itself(tmp_path, monkeypatch):
    form = draft.rf
    pool = [form._row(f"2026-11-{i:02d}", "A", "B", 1, 0, "espn") for i in range(1, 6)]
    monkeypatch.setattr(draft.wr, "refresh_pool", lambda *a: (pool, {"espn_gun": 5}))
    output = tmp_path / "draft.csv"
    info = draft.build_draft(DATE, output, http=SimpleNamespace(log=[{"ok": False}]))
    assert info["status"] == "draft_only"
    assert info["failed_requests"] == 1 and info["teams"] == 2
    original = output.read_bytes()
    with pytest.raises(FileExistsError):
        draft.build_draft(DATE, output)
    assert output.read_bytes() == original
