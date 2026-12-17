"""Denetim O49: xG gölgesi zaman bütçesi listenin sonundaki ligleri hep atlamaz."""

from quantfoot.evaluation import pro_xg_shadow


def _job(lig):
    return (lig, "2627", [], [], {})


def test_en_az_kaydi_olan_lig_once():
    jobs = [_job("A"), _job("B"), _job("C")]
    rows = [{"lig": "A"}, {"lig": "A"}, {"lig": "B"}]
    assert [j[0] for j in pro_xg_shadow.league_order(jobs, rows)] == ["C", "B", "A"]


def test_esitlikte_sira_korunur():
    jobs = [_job("A"), _job("B"), _job("C")]
    assert [j[0] for j in pro_xg_shadow.league_order(jobs, [])] == ["A", "B", "C"]


def test_butce_dolunca_sonraki_calismada_atlanan_lig_basa_gecer(monkeypatch):
    calls = []

    class Ledger:
        def __init__(self):
            self.rows = []

        def read(self, name):
            return list(self.rows)

        def append(self, name, rows):
            self.rows.extend(rows)
            return len(rows)

    def fake_forecast(league, *args, **kwargs):
        calls.append(league)
        return {"fixtures": []}

    class Fixture:
        def __init__(self, mid):
            self.match_id, self.home, self.away = mid, "H", "A"

    class Match:
        home, away, home_xg, away_xg = "H", "A", 1.0, 1.0

    ticks = iter([0.0, 0.0, 999.0])
    monkeypatch.setattr(pro_xg_shadow.time, "monotonic", lambda: next(ticks, 999.0))
    monkeypatch.setattr(pro_xg_shadow, "forecast_from_league_data", fake_forecast)
    monkeypatch.setattr(pro_xg_shadow, "_fits_window", lambda base, stamp: True)
    monkeypatch.setattr(pro_xg_shadow, "replace", lambda m, **kw: m)
    jobs = [(lig, "2627", [Match()] * 3, [Fixture(lig + "1")], {lig + "1": {}}) for lig in ("A", "B")]
    ledger = Ledger()
    ledger.rows = [{"id": "x", "lig": "A"}]
    pro_xg_shadow.record(ledger, jobs, lambda: None, "v")
    assert calls == ["B"]
