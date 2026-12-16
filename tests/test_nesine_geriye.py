import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import nesine_geriye_doldur as N  # noqa: E402


def _ev(kod, home, away, kickoff, w, ou_w=None):
    ev = {"id": kod, "home": home, "away": away, "kickoff": kickoff, "mbc": 1,
          "ms": {"o": [x + 0.05 if x else x for x in w], "w": w}}
    if ou_w:
        ev["ou25"] = {"o": [x + 0.04 for x in ou_w], "w": ou_w}
    return ev


def test_window_tsi_days():
    a, b = N.window("2026-12-04", "2026-12-10")
    assert a.isoformat() == "2026-12-03T21:00:00+00:00"
    assert b.isoformat() == "2026-12-10T21:00:00+00:00"


def test_build_rows_uses_wodd_and_orders_ou25_over_under():
    start, end = N.window("2026-12-05", "2026-12-05")
    snaps = [
        {"updated": "2026-12-05T07:00:00+00:00",
         "events": [_ev(1, "Chelsea", "Liverpool", "2026-12-05T12:30:00+00:00", [2.9, 3.3, 1.8], [2.2, 1.35])]},
        {"updated": "2026-12-05T10:00:00+00:00",
         "events": [_ev(1, "Chelsea", "Liverpool", "2026-12-05T12:30:00+00:00", [2.89, 3.31, 1.81], [2.18, 1.35])]},
        {"updated": "2026-12-05T13:00:00+00:00",   # başladıktan sonra: yazılmaz
         "events": [_ev(1, "Chelsea", "Liverpool", "2026-12-05T12:30:00+00:00", [9.0, 9.0, 9.0])]},
    ]
    refs = [{"home": "Chelsea", "away": "Liverpool FC", "kickoff_utc": "2026-12-05T12:30:00+00:00"}]
    rows = N.build_rows(snaps, refs, start, end)
    assert [r["kayit_utc"][:16] for r in rows] == ["2026-12-05T07:00", "2026-12-05T10:00"]
    last = rows[-1]
    assert last["x12"] == [2.89, 3.31, 1.81]          # wodd, iddaa.com'un 'o' değeri değil
    assert last["ou25"] == [1.35, 2.18]               # [Üst, Alt]
    assert last["son"] is True and rows[0]["son"] is False
    assert last["dk_once"] == 150
    assert last["eslesme"] == "global_odds"
    assert last["id"] == "202612051230-chelsea-liverpool-fc"


def test_build_rows_window_and_unmatched_id():
    start, end = N.window("2026-12-05", "2026-12-05")
    snaps = [{"updated": "2026-12-04T20:00:00+00:00", "events": [
        _ev(2, "Mardin 1969 Spor", "Sarıyer", "2026-12-05T14:00:00+00:00", [1.6, 3.21, 3.56]),
        _ev(3, "Göztepe", "Kocaelispor", "2026-12-06T17:00:00+00:00", [1.9, 3.1, 3.9]),   # pencere dışı
        _ev(4, "Eksik", "Oran", "2026-12-05T15:00:00+00:00", [1.5, None, 4.0]),           # bozuk oran
    ]}]
    rows = N.build_rows(snaps, [], start, end)
    assert len(rows) == 1
    r = rows[0]
    assert r["nesine_kod"] == 2 and r["eslesme"] == "yok" and r["ou25"] is None
    assert r["id"] == "202612051400-mardin-1969-spor-sariyer"


def test_backfill_checks_scope_before_price_research(monkeypatch):
    start, end = N.window("2026-12-05", "2026-12-05")
    ev = _ev(3, "Home", "Away", "2026-12-05T12:30:00+00:00", [2.9, 3.3, 1.8]) | {"league": "Liga Femenina"}
    monkeypatch.setattr(N, "pair_ref", lambda *a: (_ for _ in ()).throw(AssertionError("scope checked too late")))
    assert N.build_rows([{"updated": "2026-12-05T07:00:00+00:00", "events": [ev]}], [], start, end) == []
