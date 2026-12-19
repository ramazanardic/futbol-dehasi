from repo_denetimi import audit


def scan(root, content):
    for name, text in content.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return audit(root, set(content))


def test_missing_targets_and_unused_cli_are_distinct(tmp_path):
    files = {
        "docs/guide.md": "[ok](../README.md#help) [bad](missing.md) [remote](https://example.org) [local](#help)",
        "README.md": "[folder](scripts/)",
        "scripts/manual.py": "print('ok')",
        "scripts/README.md": "manual.py",
        ".github/workflows/run.yml": "run: python scripts/absent.py",
        "docs/research/past.md": "python scripts/deleted.py",
    }
    errors, review = scan(tmp_path, files)
    assert len(errors) == 2
    assert any("missing.md" in e for e in errors)
    assert any("absent.py" in e for e in errors)
    assert len(review) == 1 and "manual.py" in review[0]
    assert (tmp_path / "scripts/manual.py").exists()


def test_archive_pairs_and_empty_records(tmp_path):
    base = "degerlendirme/2026-11-18"
    files = {base + ".json": '{"ais": {}, "matches": {}}'}
    errors, _ = scan(tmp_path, files)
    assert len(errors) == 2
    files[base + ".md"] = "Özet"
    files[base + ".json"] = '{"matches":{"1":{}}}'
    assert scan(tmp_path, files) == ([], [])


def test_workflow_and_helper_are_referenced(tmp_path):
    files = {
        ".github/workflows/run.yml": "run: python scripts/start.py",
        "scripts/start.py": "import helper",
        "scripts/helper.py": "pass",
    }
    assert scan(tmp_path, files) == ([], [])


def test_research_archive_pairs_and_module_map(tmp_path):
    files = {"docs/research/2026-11-degerlendirme/2026-11-20.md": "Özet",
             "src/quantfoot/models/model.py": "pass",
             "src/quantfoot/models/__init__.py": "",
             "docs/KOD_HARITASI.md": "# Kod haritası"}
    errors, _ = scan(tmp_path, files)
    assert len(errors) == 2
    assert any("eksik modül" in error for error in errors)
    assert any("eş dosyası eksik" in error for error in errors)
    files["docs/research/2026-11-degerlendirme/2026-11-20.json"] = '{"matches": [1]}'
    files["docs/KOD_HARITASI.md"] = "[model](../src/quantfoot/models/model.py)"
    assert scan(tmp_path, files) == ([], [])
