import csv
import gzip
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("arsiv_ozet", ROOT / "scripts" / "arsiv_ozet.py")
summary = importlib.util.module_from_spec(spec)
spec.loader.exec_module(summary)


def _write(path, header, rows):
    with gzip.open(path, "wt", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(header)
        writer.writerows(rows)


def test_regenerate_archive_summary_preserves_build_provenance_and_input(tmp_path, capsys):
    source = tmp_path / "maclar.csv.gz"
    header = ["tarih", "sezon", "yarisma", "tur", "ev", "dep", "iy_ev", "iy_dep", "kaynak"]
    _write(source, header, [
        ("2026-08-08", "2026/27", "lig1", "lig", "A", "B", "0", "0", "espn"),
        ("", "2025/26", "lig1", "lig", "B", "C", "", "", "wikipedia"),
        ("2025-08-14", "2025/26", "kupa1", "kupa", "A", "C", "0", "", "espn"),
    ])
    _write(tmp_path / "oyuncular.csv.gz", ["kaynak"], [("wiki",)])
    _write(tmp_path / "oyuncu_kunye.csv.gz", ["oyuncu"], [("Örnek",)])
    existing = tmp_path / "ozet.json"
    old = {"mac": 1, "tarihsiz_mac": 0, "kaynak_ham_satir": {"espn": 45},
           "tekrar_ayiklanan": {"dis_tekrar": 3}}
    existing.write_text(json.dumps(old), encoding="utf-8")
    before = source.read_bytes()

    cli = ["--arsiv", str(source)]
    assert summary.main([*cli, "--kontrol"]) == 1
    assert "tarihsiz_mac" in capsys.readouterr().err
    assert json.loads(existing.read_text(encoding="utf-8")) == old
    assert summary.main([*cli, "--yaz"]) == 0
    result = json.loads(existing.read_text(encoding="utf-8"))
    assert result["mac"] == 3 and result["takim"] == 3
    assert result["tarihsiz_mac"] == 1 and result["iy_skoru_olan_mac"] == 1
    assert result["yil_araligi"] == ["2025", "2026"]
    assert result["kaynaga_gore_mac"] == {"espn": 2, "wikipedia": 1}
    assert result["turlere_gore_yarisma"] == {"kupa": 1, "lig": 1}
    assert result["yarisma_sezon_cifti"] == 3
    assert result["oyuncu_satiri"] == result["oyuncu_kunye"] == 1
    assert all(result[key] == old[key] for key in summary.PROVENANCE_FIELDS)
    assert source.read_bytes() == before
    assert summary.main([*cli, "--kontrol"]) == 0


def test_invalid_archive_cannot_overwrite_existing_summary(tmp_path, capsys):
    source = tmp_path / "maclar.csv.gz"
    _write(source, ["tarih"], [("2026-08-08",)])
    old = tmp_path / "ozet.json"
    old.write_text('{"mac": 77}', encoding="utf-8")
    assert summary.main(["--arsiv", str(source), "--yaz"]) == 2
    assert "sütunları" in capsys.readouterr().err
    assert old.read_text(encoding="utf-8") == '{"mac": 77}'


def test_committed_archive_summary_matches_actual_tables():
    assert summary.summary_differences(summary.ARCHIVE) == []
