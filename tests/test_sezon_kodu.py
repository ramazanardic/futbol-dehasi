"""Denetim Y26: sezon kodu tarihe göre tek yerden gelir; sabit "2627" kalmadı."""

import datetime as dt
import logging
from pathlib import Path

import pytest

from quantfoot.data import match_dossier, oto_arastirma, web_research
from quantfoot.data.sezon import season_code, season_codes, season_start

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize(
    "gun, kod",
    [("2026-12-17", "2627"), ("2027-06-30", "2627"), ("2027-07-01", "2728"), ("1999-08-01", "9900"), ("2099-07-01", "9900")],
)
def test_sezon_kodu(gun, kod):
    assert season_code(dt.date.fromisoformat(gun)) == kod


def test_eski_adlar_ayni_fonksiyon():
    assert match_dossier.season_code is season_code
    assert oto_arastirma._season_code is season_code
    assert oto_arastirma.season_start is season_start


def test_pencere_sezon_sinirini_asar():
    gunler = [dt.date(2027, 8, 10) - dt.timedelta(days=i) for i in range(1, 121)]
    assert season_codes(gunler) == ["2627", "2728"]
    assert season_codes([dt.date(2026, 12, 1)]) == ["2627"]


def test_sabit_sezon_kodu_yok():
    for rel in ("open_matchday.py", "web_research.py", "oto_arastirma.py"):
        assert '"2627"' not in (ROOT / "src/quantfoot/data" / rel).read_text(encoding="utf-8")
        assert "_2627" not in (ROOT / "src/quantfoot/data" / rel).read_text(encoding="utf-8")


def test_open_matchday_iki_sezonu_ceker(monkeypatch):
    istenen = []

    class Http:
        def get(self, name, url, params=None, ttl=0, kind="json"):
            istenen.append(url)
            if "contents/data" in url:
                return [{"name": "E0", "type": "dir"}]
            return None

    monkeypatch.setattr(web_research.RF, "parse_espn_day", lambda p: [])
    web_research.refresh_pool("2027-08-10", Http(), max_new_days=0)
    om = [u for u in istenen if "results_" in u]
    assert [u.rsplit("_", 1)[1] for u in om] == ["2627.csv", "2728.csv"]


def test_sezon_klasoru_yoksa_uyarir(tmp_path, caplog):
    with caplog.at_level(logging.WARNING, logger="quantfoot.data.oto_arastirma"):
        oto_arastirma.load_archive_history(tmp_path, before_day=dt.date(2026, 12, 17))
    assert any("season_2627" in r.getMessage() for r in caplog.records)
