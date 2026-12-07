import datetime as dt
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import ai_tahmin as at
import bahis_aileleri as ba
from gunluk_analiz import best_pick

@pytest.fixture(autouse=True)
def _isolated_export(monkeypatch, tmp_path):
    original = at.match_rows

    def isolated(*args, **kwargs):
        kwargs.setdefault("area", tmp_path)
        return original(*args, **kwargs)

    monkeypatch.setattr(at, "match_rows", isolated)


NOW = dt.datetime(2026, 12, 4, 10, tzinfo=dt.timezone.utc)


def _selection(name="MS 1", p=.70, odds=1.4, ev=-.02):
    return dict(name=name, market="Pazar", selection="Seçim", fair_prob=p, odds=odds, ev=ev, direct=True)


def _match(age=1):
    return dict(code=404, home="A", away="B", league="İngiltere Premier Lig",
                kickoff="2026-12-04 20:00", kickoff_iso="2026-12-04T20:00:00+03:00",
                status="fiyatlandı", reference="Pinnacle",
                ref_fetched_utc=(NOW - dt.timedelta(hours=age)).isoformat(),
                fair_1x2=[.70, .20, .10], mu_home=1.8, mu_away=.85,
                score_dist={"ft": {"2-0": .12, "1-1": .18, "1-0": .15}},
                selections=[_selection()])


@pytest.mark.parametrize("age", [48, -1, None])
def test_future_fixtures_do_not_publish_stale_or_unverified_prices(age):
    m = _match(age or 1)
    if age is None:
        del m["ref_fetched_utc"]
    row, = at.match_rows("2026-12-04", [m], now=NOW)
    assert not any(row[k] for k in ("olasilik_1", "en_olasi_skor", "ana_secim", "guven", "analiz_parmak_izi"))
    assert row["not"]


def test_export_score_is_the_probability_mode():
    row, = at.match_rows("2026-12-04", [_match()], now=NOW)
    assert row["en_olasi_skor"] == "1-1 (0.180)"
    assert row["olasilik_1"] == "0.7000"


def test_malformed_optional_probability_does_not_abort_the_export():
    m = _match()
    m["selections"] = [_selection(odds=1.5), _selection("2.5 Üst", "broken", 2.0)]  # 5 Ara: EV tabanını geçen fiyat
    assert best_pick(m)[0]["name"] == "MS 1"
    assert ba.top_five(m)[0]["name"] == "MS 1"
    assert at.match_rows("2026-12-04", [m], now=NOW)


@pytest.mark.parametrize("odds", [float("nan"), float("inf"), True, "1.4"])
def test_family_suitability_rejects_invalid_odds(odds):
    m = _match()
    m["selections"] = [_selection(odds=odds)]
    assert all(not f["suitable"] for f in ba.family_table(m))


def test_selection_cannot_inherit_freshness_from_newer_match_reference():
    m = _match()
    m["selections"][0]["ref_fetched_utc"] = (NOW - dt.timedelta(hours=4)).isoformat()
    row, = at.match_rows("2026-12-04", [m], now=NOW)
    assert row["olasilik_1"] == "0.7000"
    assert not row["ana_secim"] and not row["analiz_parmak_izi"]
    assert row["en_yuksek_5_olasilik"] == "Doğrulanmış olasılık yok"
