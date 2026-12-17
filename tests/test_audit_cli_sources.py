"""Shared safeguards for script-only evaluation and bulletin paths."""
import datetime as dt
import sys

import gunluk_elo_xg as E

import korner_kart_olcum as K
import pandas as pd
import pytest
import yari_tahmin as Y

from quantfoot.data.avrupa_eksik_hakem import scan_europe_leagues


def test_unseen_league_baseline_does_not_look_at_test_scores():
    train = pd.DataFrame({"Division": ["A", "A", "B"], "hc": [7, 5, 5], "ac": [4, 3, 3]})
    test = pd.DataFrame({"Division": ["A", "New"], "hc": [2, 10], "ac": [3, 5]})
    rule = K.LINES["Korner 9.5 Üst"]
    base = K.league_baseline(train, test, rule)
    assert list(base) == [.5, 1 / 3]
    assert list(K.league_baseline(train, test.assign(hc=99), rule)) == list(base)


def test_bulletin_keeps_aged_prices_and_deduplicates_by_trusted_source():
    now = dt.datetime(2026, 12, 16, 12, tzinfo=dt.timezone.utc)
    base = {"source": "Matchbook (borsa)", "league": "E0", "home": "Chelsea", "away": "Liverpool",
            "kickoff_utc": "2026-12-16T15:00:00Z", "fetched_utc": "2026-12-16T11:45:00Z",
            "x12": [2.10, 3.40, 3.60], "ou": [2.5, [1.90, 2.00]]}
    odds_api = base | {"source": "Pinnacle (TheOddsAPI)"}
    stale = base | {"home": "Everton", "fetched_utc": "2026-12-16T08:00:00Z"}
    rejected = odds_api | {"home": "Brighton", "quote_members": [{"at": "2026-12-16T08:00:00Z"}]}
    pinnacle = odds_api | {"quote_members": [{"at": "2026-12-16T11:40:00Z"}]}
    rows = Y.bulletin_references([base, stale, rejected, pinnacle], now, ["E0"])
    # Fiyat yaşı sınırı yok (kural dosyası nötr): eski fiyatlar da girer; aynı maçta en taze kaynak seçilir.
    by_home = {ref["home"]: (ref, totals) for _, ref, totals in rows}
    assert set(by_home) == {"Chelsea", "Everton", "Brighton"}
    ref, totals = by_home["Chelsea"]
    assert ref["source"] == pinnacle["source"] and totals == [1.90, 2.00]


def test_strict_europe_distinguishes_unavailable_and_empty_scoreboards():
    class Scoreboard:
        def __init__(self, payload):
            self.payload = payload

        def get(self, *_args, **_kwargs):
            return self

        def raise_for_status(self):
            return None

        def json(self):
            return self.payload

    args = dict(leagues=["eng.1"], dates=["20261216"], strict=True)
    with pytest.raises(RuntimeError, match="ESPN"):
        scan_europe_leagues(**args, session=Scoreboard({"unexpected": []}))
    rows, _ = scan_europe_leagues(**args, session=Scoreboard({"events": []}))
    assert rows == []


def test_clubelo_empty_response_preserves_last_successful_snapshot(tmp_path, monkeypatch):
    path = tmp_path / "clubelo_fallback.json"
    previous = '{"ratings":{"example":1500}}'
    path.write_text(previous, encoding="utf-8")
    monkeypatch.setattr(E, "ELO_PATH", path)
    monkeypatch.setattr(E, "fetch_clubelo_ratings", lambda **_kwargs: {})
    monkeypatch.setattr(sys, "argv", ["gunluk_elo_xg", "--understat-atla", "--date", "2026-12-16"])
    assert E.main() == 1
    assert path.read_text(encoding="utf-8") == previous
