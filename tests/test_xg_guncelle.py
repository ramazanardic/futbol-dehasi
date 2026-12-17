"""scripts/xg_guncelle.py: Understat okunamazsa iş başarısız görünür."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import xg_guncelle as XG  # noqa: E402


def test_success_needs_at_least_one_understat_league_season():
    assert XG.basarili({"EPL/2025": "tamam, 150 maç", "EPL/2024": "getLeagueData HTTP 503, 0 maç"})
    assert not XG.basarili({"EPL/2025": "getLeagueData HTTP 503, 0 maç"})
    # arşiv okundu ama Understat kapalı: güncel veri yok, başarısız
    assert not XG.basarili({"EPL/arsiv": "tamam (arşiv), 3800 maç", "EPL/2025": "getLeagueData hata: Timeout, 0 maç"})
    # yalnız arşiv istendi (--sezon boş)
    assert XG.basarili({"EPL/arsiv": "tamam (arşiv), 3800 maç"})
    assert not XG.basarili({"EPL/arsiv": "arşiv HTTP 404, 0 maç"})


def test_main_exit_code_follows_success(monkeypatch, capsys):
    monkeypatch.setattr(XG, "update", lambda *a, **k: {"durum": {"EPL/2025": "getLeagueData HTTP 503, 0 maç"}})
    assert XG.main(["--sezon", "2025", "--lig", "EPL"]) == 1
    assert "::error" in capsys.readouterr().out
    monkeypatch.setattr(XG, "update", lambda *a, **k: {"durum": {"EPL/2025": "tamam, 10 maç"}})
    assert XG.main(["--sezon", "2025", "--lig", "EPL"]) == 0


def test_maintenance_warning_exits_zero_only_when_requested_and_archive_exists(monkeypatch, capsys, tmp_path):
    bakim = {"EPL/2025": "sayfa HTTP 200; getLeagueData HTTP 200 ama JSON değil: '/css/errors.css'",
             "La_liga/2025": "sayfa HTTP 503; getLeagueData HTTP 503"}
    monkeypatch.setattr(XG, "update", lambda *a, **k: {"durum": bakim})
    arsiv = tmp_path / "understat_maclar.csv.gz"
    arsiv.write_bytes(b"abc")
    monkeypatch.setattr(XG, "XG_FILE", arsiv)
    assert XG.main(["--bakimda-uyar", "--sezon", "2025"]) == 0
    assert "::warning" in capsys.readouterr().out
    assert XG.main(["--sezon", "2025"]) == 1
    arsiv.unlink()
    assert XG.main(["--bakimda-uyar", "--sezon", "2025"]) == 1


def test_understat_bakim_sayfasi_hata_degil_uyari():
    import importlib.util
    from pathlib import Path

    yol = Path(__file__).resolve().parents[1] / "scripts" / "xg_guncelle.py"
    spec = importlib.util.spec_from_file_location("xg_guncelle_t", yol)
    xg = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(xg)
    bakim = "sayfa HTTP 200; getLeagueData HTTP 200 ama JSON değil [bakım sayfası] (text/html, 26719 bayt): '<!DOCTYPE'"
    assert xg.bakimda_mi({"EPL/2026": bakim, "La_liga/2026": bakim})
    assert not xg.bakimda_mi({"EPL/2026": "sayfa HTTP 200; getLeagueData HTTP 200 ama JSON değil (text/html)"})
    assert not xg.bakimda_mi({"EPL/2026": bakim, "La_liga/2026": "tamam"})
