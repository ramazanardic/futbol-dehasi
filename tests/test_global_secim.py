import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for p in (ROOT / "src", ROOT / "scripts"):
    sys.path.insert(0, str(p))

from quantfoot.data import sharp_sources as S  # noqa: E402
from quantfoot.evaluation import ileri_kayit as IK  # noqa: E402
from quantfoot.markets import global_fiyat as GF  # noqa: E402

NOW = "2026-12-18T12:00:00+00:00"


def _book(key, x12, ou=None, upd="2026-12-18T11:55:00Z"):
    m = [{"key": "h2h", "last_update": upd, "outcomes": [
        {"name": "Ev", "price": x12[0]}, {"name": "Draw", "price": x12[1]}, {"name": "Dep", "price": x12[2]}]}]
    if ou:
        m.append({"key": "totals", "last_update": upd, "outcomes": [
            {"name": "Over", "point": 2.5, "price": ou[0]}, {"name": "Under", "point": 2.5, "price": ou[1]}]})
    return {"key": key, "last_update": upd, "markets": m}


def _event(books, home="Ev", away="Dep"):
    return {"home_team": home, "away_team": away, "commence_time": "2026-12-18T12:30:00Z",
            "sport_title": "EPL", "bookmakers": books}


def test_best_prices_skip_exchanges_and_stale():
    ev = _event([_book("pinnacle", [1.60, 4.2, 6.0], [1.9, 2.0]),
                 _book("williamhill", [1.70, 4.0, 5.5], [1.95, 1.9]),
                 _book("betfair_ex_eu", [1.90, 4.6, 7.0], [2.1, 2.1]),
                 _book("onexbet", [2.50, 4.0, 5.0], upd="2026-12-17T01:00:00Z")])
    b = S.best_bookmaker_prices(ev, fetched_utc=NOW)
    assert b["x12"] == [1.7, 4.2, 6.0] and b["x12_buro"] == ["williamhill", "pinnacle", "pinnacle"]
    assert b["pinnacle_x12"] == [1.6, 4.2, 6.0] and b["ou25"] == [1.95, 2.0]
    assert S.best_bookmaker_prices(_event([_book("williamhill", [1.7, 4, 5.5])]), fetched_utc=NOW) is None
    refs = S.parse_the_odds_api_events([ev], fetched_utc=NOW)
    assert refs[0]["source"] == "Pinnacle (TheOddsAPI)" and refs[0]["en_iyi"]["x12"][0] == 1.7
    assert "williamhill" in S._ODDS_API_BOOKMAKERS and len(S._ODDS_API_BOOKMAKERS.split(",")) <= 10
    soft = set(S._ODDS_API_SOFT_BOOKS.split(","))
    assert not soft & {k for k, _, _ in S._ODDS_API_SHARP_ORDER}


def test_rule_and_settlement():
    best = {"pinnacle_x12": [1.60, 4.2, 6.0], "x12": [1.72, 4.3, 6.1], "x12_buro": ["a", "b", "c"],
            "pinnacle_ou25": [2.2, 1.72], "ou25": [2.25, 1.85], "ou25_buro": ["d", "e"]}
    picks = GF.secimler(best)
    assert [p["secim"] for p in picks] == ["MS 1", "2.5 Alt"]
    assert all(p["oran"] >= 1.30 and p["adil_p"] >= 0.55 and p["fark"] > 0 for p in picks)
    assert "MS 1" not in [p["secim"] for p in GF.secimler({**best, "pinnacle_x12": [1.15, 8, 15], "x12": [1.25, 8, 15]})]
    assert "MS 1" not in [p["secim"] for p in GF.secimler({**best, "x12": [1.58, 4.3, 6.1]})]  # adil oranın altı
    assert GF.sonuc("MS 1", [2, 1]) == 1 and GF.sonuc("2.5 Alt", [2, 1]) == 0 and GF.sonuc("MS X", None) is None


def test_ledger_rows_and_report(tmp_path):
    import global_secim_karnesi as K
    import ileri_kayit as script

    now = dt.datetime(2026, 12, 18, 12, 0, tzinfo=dt.timezone.utc)
    rec = {"id": "202612181230-ev-dep", "kickoff_utc": "2026-12-18T12:30:00+00:00", "home": "Ev", "away": "Dep"}
    best = {"pinnacle_x12": [1.60, 4.2, 6.0], "x12": [1.72, 4.3, 6.1], "x12_buro": ["a", "b", "c"],
            "fetched_utc": "2026-12-18T11:58:00+00:00"}
    group = [{"kickoff_utc": rec["kickoff_utc"], "home": "Ev", "away": "Dep", "en_iyi": best}]
    rows = script.global_secim_satirlari(rec, group, now)
    assert [r["secim"] for r in rows] == ["MS 1"] and rows[0]["id"] == rec["id"]
    late = dt.datetime(2026, 12, 18, 12, 40, tzinfo=dt.timezone.utc)
    assert script.global_secim_satirlari(rec, group, late) == []  # fiyat maç başladıktan sonraya kalmaz
    women = {**rec, "home": "Ev Kadın", "away": "Dep Kadın"}
    assert script.global_secim_satirlari(women, group, now) == []

    led = IK.Ledger(tmp_path)
    led.append("tahminler", [{**rec, "kayit_utc": "2026-12-18T11:00:00+00:00"}])
    led.append("global_secim", rows)
    led.append("sonuclar", [{"id": rec["id"], "kickoff_utc": rec["kickoff_utc"], "kayit_utc": "2026-12-18T15:00:00+00:00",
                             "durum": "FT", "ft": [2, 0], "ht": [1, 0]}])
    o = K.run(led, dt.datetime(2026, 12, 18, 16, 0, tzinfo=dt.timezone.utc))
    assert o["toplam"]["secim"] == 1 and o["toplam"]["tuttu"] == 1 and o["toplam"]["getiri"] == 0.72
    assert "tuttu" in K.write_md(o)
    json.dumps(o)
