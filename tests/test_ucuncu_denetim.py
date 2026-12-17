"""Üçüncü denetimin düzelttiği hatalar: fiyat seçimi (tazelik, kaynak sırası, bozuk fiyat), tek değer eşiği,
football-data fiyat zamanı ve miktar tavanı."""

from __future__ import annotations

import datetime as dt
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import fetch_global_odds as fgo  # noqa: E402
import gunun_maclari as G  # noqa: E402
from quantfoot.markets import nesine_deger as nd  # noqa: E402
from quantfoot.models import kapanis_motoru as km  # noqa: E402

NOW = dt.datetime(2026, 12, 12, 12, 0, tzinfo=dt.timezone.utc)
KO = "2026-12-12T18:00:00+00:00"


def _ref(source, minutes_old, x12=(2.0, 3.5, 4.0), ou=(1.9, 1.95), n_books=None):
    r = {"source": source, "home": "Galatasaray", "away": "Fenerbahce", "kickoff_utc": KO,
         "fetched_utc": (NOW - dt.timedelta(minutes=minutes_old)).isoformat(), "x12": list(x12),
         "ou": [2.5, list(ou)] if ou else None}
    if n_books:
        r["n_books"] = n_books
    return r


# ------------------------------------------------------------------------------------------------ bozuk fiyat
@pytest.mark.parametrize("odds, ok", [
    ([1.37, 5.3, 1.39], False),   # 11 Ara FCSB–Sepsi (football-data BFE)
    ([1.01, 1.01, 1.01], False),  # Otelul–Petrolul
    ([2.0, 3.5, 4.0], True),
    ([2.06, 3.4, 3.7], True),     # Pinnacle marjı
    ([1.9, 1.95], True),
    ([3.0, 3.0], False),          # toplam 0,67: tek yanlı fiyat
])
def test_makul_marj(odds, ok):
    assert nd.makul_marj(odds) is ok
    assert fgo._sane(odds) is ok


def test_marj_bounds_same_in_fetcher_and_package():
    # fetch_global_odds paket kurmadan çalışır; sınırlar elle kopyalandı, burada eşit kalır.
    assert (nd.MARJ_ALT, nd.MARJ_UST) == (0.97, 1.12)
    assert fgo._sane([1 / 0.4, 1 / 0.3, 1 / 0.42])  # toplam 1,12
    assert not fgo._sane([1 / 0.4, 1 / 0.3, 1 / 0.43])


def test_sharp_fair_ignores_broken_price():
    assert nd.sharp_fair({"x12": [1.37, 5.3, 1.39], "ou": [2.5, [1.9, 1.95]]}) .keys() == {"2,5 Üst", "2,5 Alt"}


# ------------------------------------------------------------------------------------------------ kaynak sırası
def test_football_data_ranks_after_live_exchanges():
    assert nd.source_rank("Pinnacle (TheOddsAPI)") == 0
    assert nd.source_rank("Smarkets (borsa)") == nd.source_rank("Matchbook (borsa)") == 1
    assert nd.source_rank("Betfair Borsası (football-data)") == 2
    assert nd.source_rank("Pinnacle (football-data)") == 2
    assert nd.source_rank("Bet365") == 3


def test_head_prefers_live_exchange_over_football_data_even_with_more_books():
    fd = _ref("Betfair Borsası (football-data)", 30, n_books=4)
    mb = _ref("Matchbook (borsa)", 30)
    assert G.head_of([fd, mb], NOW) is mb


def test_head_prefers_fresh_exchange_over_stale_pinnacle():
    pin = _ref("Pinnacle (TheOddsAPI)", 5 * 60)
    sm = _ref("Smarkets (borsa)", 20, ou=None)
    assert G.head_of([pin, sm], NOW) is sm


def test_head_prefers_pinnacle_when_both_fresh_and_newest_when_all_stale():
    pin = _ref("Pinnacle (TheOddsAPI)", 60)
    sm = _ref("Smarkets (borsa)", 10)
    assert G.head_of([sm, pin], NOW) is pin
    old_pin = _ref("Pinnacle (TheOddsAPI)", 9 * 60)
    old_sm = _ref("Smarkets (borsa)", 4 * 60)
    assert G.head_of([old_pin, old_sm], NOW) is old_sm


def test_broken_price_is_not_a_sharp_price():
    assert not G._sharp_x12({"x12": [1.21, 2.22, 2.92]})  # Sion–Basel, toplam 1,62
    assert G._ou25({"ou": [2.5, [1.2, 1.3]]}) is None
    assert G._ou25({"ou": [2.5, [1.9, 1.95]]}) == [1.9, 1.95]


# ------------------------------------------------------------------------------------------------ değer eşiği
def test_value_list_and_match_pick_use_one_threshold():
    assert nd.MIN_EV == km.MIN_EDGE and nd.MAX_EV == km.MAX_EDGE  # tek kaynak: selection_policy
    probs = {"MS 1": 0.52, "MS X": 0.25, "MS 2": 0.23}
    # Kural dosyası nötr: pozitif avantajlı her seçim (MS 1 %5, MS 2 %61) listeye girer; MS X avantajsız.
    picks = km.select_picks(probs, {"MS 1": 2.02, "MS X": 3.6, "MS 2": 7.0})
    assert {p.market for p in picks["degerli"]} == {"MS 1", "MS 2"}


def test_pick_kelly_follows_the_stake_policy():
    p = km._pick("MS 1", 0.7, 2.0)  # ham Kelly %40, kural dosyasında kesir/tavan yok
    assert p.kelly_fraction == pytest.approx(0.4)


def test_value_bets_drop_price_without_timestamp():
    m = {"home": "Galatasaray", "away": "Fenerbahce", "kickoff_utc": KO, "odds": {"MS 1": 2.3}}
    ref = _ref("Pinnacle (TheOddsAPI)", 10, x12=(2.0, 3.6, 4.2))
    ref["quote_members"] = [{"source": ref["source"], "at": ref["fetched_utc"]}]
    assert nd.value_bets([m], [ref], now=NOW)
    ref.pop("fetched_utc")
    assert nd.value_bets([m], [ref], now=NOW) == []


# ------------------------------------------------------------------------------------------------ football-data zamanı
def test_fd_price_time_uses_last_modified():
    now = dt.datetime(2026, 12, 13, 12, 0, tzinfo=dt.timezone.utc)
    assert fgo.fd_price_time("Fri, 11 Dec 2026 15:20:00 GMT", now) == "2026-12-11T15:20:00+00:00"
    assert fgo.fd_price_time(None, now) == now.isoformat(timespec="seconds")
    assert fgo.fd_price_time("bozuk", now) == now.isoformat(timespec="seconds")
    assert fgo.fd_price_time("Sun, 20 Dec 2026 15:20:00 GMT", now) == now.isoformat(timespec="seconds")


def test_football_data_rows_carry_file_time_and_skip_broken_anchor(tmp_path, monkeypatch):
    monkeypatch.setattr(fgo, "OUT", tmp_path)
    csv_text = (
        "Div,Date,Time,HomeTeam,AwayTeam,BFEH,BFED,BFEA,B365H,B365D,B365A,BFE>2.5,BFE<2.5\n"
        "E0,21/11/2026,15:00,Arsenal,Chelsea,1.85,3.70,4.50,1.80,3.60,4.33,1.9,1.95\n"
        "E0,21/11/2026,17:30,Spurs,Everton,1.37,5.30,1.39,1.80,3.60,4.33,1.9,1.95\n"
    )

    def fake_get(url, **params):
        body = csv_text if ("fixtures.csv" in url and "new_league" not in url) else "Country,League,Date,Time,Home,Away\n"
        return SimpleNamespace(status_code=200, content=body.encode(), raise_for_status=lambda: None,
                               headers={"Last-Modified": "Fri, 20 Nov 2026 14:00:00 GMT"})

    monkeypatch.setattr(fgo, "_get", fake_get)
    refs = fgo.football_data()
    assert [r["home"] for r in refs] == ["Arsenal"]
    assert refs[0]["fetched_utc"] == "2026-11-20T14:00:00+00:00"


# ------------------------------------------------------------------------------------------------ miktar
def test_stake_caps_recomputed_after_elimination():
    from quantfoot.strategy.bahis_miktari import miktar_ekle

    rows = [{"home": f"H{i}", "away": f"A{i}", "kickoff_utc": KO, "fair_prob": 0.6, "nesine_odds": 2.0}
            for i in range(8)]
    kw = dict(katsayi=0.25, secim_tavan=0.02, mac_tavan=0.02, gun_tavan=0.10, adim=0.0025)
    full = miktar_ekle(rows, **kw)
    assert sum(r["miktar_pay"] for r in full) <= 0.10 + 1e-9
    kept = miktar_ekle(full[:2], **kw)  # 6'sı elendi: kalanlar gün tavanıyla küçülmez
    assert all(r["miktar_pay"] == pytest.approx(0.02) for r in kept)
    assert full[0]["miktar_pay"] < kept[0]["miktar_pay"]
