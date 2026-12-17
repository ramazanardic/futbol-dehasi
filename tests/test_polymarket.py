"""Polymarket futbol çekicisi, 90 dk filtresi, ek pazarlar, steam ve consensus testleri."""

from __future__ import annotations

import datetime as dt
import json
from pathlib import Path

from quantfoot.data.polymarket import (
    append_shadow_snapshot,
    is_non_90m_market,
    parse_event_to_reference,
    parse_match_teams,
)
from quantfoot.markets.nesine_uyari import direct_fair, mesaj
from quantfoot.models.consensus_engine import SourceQuote, _provider, liquidity_weighted_consensus


def _sample_event(*, title: str = "Arsenal vs Chelsea", league: str = "epl", volume: float = 120_000.0) -> tuple[dict, dict]:
    ko = (dt.datetime(2026, 12, 16, 19, 0, tzinfo=dt.timezone.utc)).isoformat()
    ev = {
        "id": "ev-1",
        "slug": "epl-arsenal-vs-chelsea-2026-12-16",
        "title": title,
        "seriesSlug": league,
        "gameStartTime": ko,
        "volume": volume,
        "volume24hr": 45_000.0,
        "liquidity": 25_000.0,
        "markets": [
            {"question": "Will Arsenal win?", "groupItemTitle": "Arsenal", "conditionId": "cid-h",
             "outcomes": '["Yes","No"]', "clobTokenIds": '["tok-h-y","tok-h-n"]', "volume": 50_000},
            {"question": "Will Arsenal vs Chelsea end in a draw?", "groupItemTitle": "Draw", "conditionId": "cid-d",
             "outcomes": '["Yes","No"]', "clobTokenIds": '["tok-d-y","tok-d-n"]', "volume": 30_000},
            {"question": "Will Chelsea win?", "groupItemTitle": "Chelsea", "conditionId": "cid-a",
             "outcomes": '["Yes","No"]', "clobTokenIds": '["tok-a-y","tok-a-n"]', "volume": 40_000},
            {"question": "Arsenal vs Chelsea: O/U 2.5", "outcomes": '["Over","Under"]',
             "clobTokenIds": '["tok-ou25-o","tok-ou25-u"]', "volume": 20_000},
            {"question": "Arsenal vs Chelsea: Both Teams to Score", "outcomes": '["Yes","No"]',
             "clobTokenIds": '["tok-btts-y","tok-btts-n"]', "volume": 15_000},
            {"question": "Arsenal vs Chelsea: Over/Under 3.5", "outcomes": '["Over","Under"]',
             "clobTokenIds": '["tok-ou35-o","tok-ou35-u"]', "volume": 10_000},
            {"question": "Will Arsenal advance to semi-finals?", "outcomes": '["Yes","No"]',
             "clobTokenIds": '["tok-adv-y","tok-adv-n"]', "volume": 80_000},
        ],
    }
    books = {
        "tok-h-y": {"bids": [{"price": "0.51", "size": "5000"}], "asks": [{"price": "0.53", "size": "5000"}]},
        "tok-d-y": {"bids": [{"price": "0.24", "size": "4000"}], "asks": [{"price": "0.26", "size": "4000"}]},
        "tok-a-y": {"bids": [{"price": "0.22", "size": "4000"}], "asks": [{"price": "0.24", "size": "4000"}]},
        "tok-ou25-o": {"bids": [{"price": "0.57", "size": "3000"}], "asks": [{"price": "0.59", "size": "3000"}]},
        "tok-ou25-u": {"bids": [{"price": "0.41", "size": "3000"}], "asks": [{"price": "0.43", "size": "3000"}]},
        "tok-btts-y": {"bids": [{"price": "0.54", "size": "2000"}], "asks": [{"price": "0.56", "size": "2000"}]},
        "tok-btts-n": {"bids": [{"price": "0.44", "size": "2000"}], "asks": [{"price": "0.46", "size": "2000"}]},
        "tok-ou35-o": {"bids": [{"price": "0.33", "size": "1500"}], "asks": [{"price": "0.35", "size": "1500"}]},
        "tok-ou35-u": {"bids": [{"price": "0.65", "size": "1500"}], "asks": [{"price": "0.67", "size": "1500"}]},
    }
    return ev, books


def test_parse_match_teams_and_non_90m_guard():
    assert parse_match_teams("EPL: Arsenal vs. Chelsea") == ("Arsenal", "Chelsea")
    assert parse_match_teams("Real Madrid vs Barcelona - More Markets") == ("Real Madrid", "Barcelona")
    assert is_non_90m_market("Will Real Madrid advance to the Final?")
    assert is_non_90m_market("Premier League Winner 2026-27")
    assert not is_non_90m_market("Arsenal vs Chelsea")


def test_parse_event_extracts_1x2_ou25_and_direct_fair_markets():
    now = dt.datetime(2026, 12, 16, 12, 0, tzinfo=dt.timezone.utc)
    ev, books = _sample_event()
    ref = parse_event_to_reference(ev, books, now=now)
    assert ref is not None
    assert ref["source"] == "Polymarket (borsa)"
    assert len(ref["x12"]) == 3
    assert abs(sum(1.0 / o for o in ref["x12"]) - 1.0) < 0.005
    assert ref["x12_spread"] == 0.02
    assert ref["ou"] is not None and ref["ou"][0] == 2.5
    assert ref["polymarket_meta"]["volume_usd"] == 120_000.0
    assert ref["polymarket_meta"]["condition_ids"] == ["cid-h", "cid-d", "cid-a"]

    df = direct_fair(ref)
    assert "KG Var" in df and "KG Yok" in df
    assert "3.5 Üst" in df and "3.5 Alt" in df
    assert abs(df["KG Var"] - 0.55) < 0.01


def test_team_total_lines_do_not_overwrite_match_totals():
    """Canlı hata (Bayern–Werder): takım toplamı satırları sonradan gelip maç 2,5 / 3,5 fiyatını eziyordu."""
    now = dt.datetime(2026, 12, 16, 12, 0, tzinfo=dt.timezone.utc)
    ev, books = _sample_event()
    ev["markets"] += [
        {"question": "Arsenal vs Chelsea: Chelsea O/U 2.5", "outcomes": '["Over","Under"]',
         "clobTokenIds": '["tok-t25-o","tok-t25-u"]', "volume": 20_000},
        {"question": "Arsenal vs Chelsea: Arsenal O/U 3.5", "outcomes": '["Over","Under"]',
         "clobTokenIds": '["tok-t35-o","tok-t35-u"]', "volume": 20_000},
    ]
    books.update({
        "tok-t25-o": {"bids": [{"price": "0.09", "size": "3000"}], "asks": [{"price": "0.11", "size": "3000"}]},
        "tok-t25-u": {"bids": [{"price": "0.89", "size": "3000"}], "asks": [{"price": "0.91", "size": "3000"}]},
        "tok-t35-o": {"bids": [{"price": "0.05", "size": "3000"}], "asks": [{"price": "0.07", "size": "3000"}]},
        "tok-t35-u": {"bids": [{"price": "0.93", "size": "3000"}], "asks": [{"price": "0.95", "size": "3000"}]},
    })
    ref = parse_event_to_reference(ev, books, now=now)
    assert abs(1.0 / ref["ou"][1][0] - 0.58) < 0.01
    assert abs(direct_fair(ref)["3.5 Üst"] - 0.34) < 0.01


def test_rejects_womens_illiquid_and_wide_spread():
    now = dt.datetime(2026, 12, 16, 12, 0, tzinfo=dt.timezone.utc)
    ev_w, books = _sample_event(title="Arsenal Women vs Chelsea Women")
    assert parse_event_to_reference(ev_w, books, now=now) is None

    ev_low, _ = _sample_event(volume=500.0)
    ev_low["liquidity"] = 100.0
    assert parse_event_to_reference(ev_low, books, now=now) is None

    ev_wide, books_wide = _sample_event()
    books_wide["tok-h-y"] = {"bids": [{"price": "0.45", "size": "500"}], "asks": [{"price": "0.55", "size": "500"}]}
    assert parse_event_to_reference(ev_wide, books_wide, now=now) is None


def test_consensus_engine_recognizes_polymarket_as_secondary_exchange():
    assert _provider("Polymarket (borsa)") == "polymarket"
    res = liquidity_weighted_consensus([
        SourceQuote(source="Matchbook (borsa)", odds=(1.92, 3.85, 4.35), age_hours=0.2, spread=0.02),
        SourceQuote(source="Polymarket (borsa)", odds=(1.94, 3.80, 4.30), age_hours=0.1, spread=0.02),
    ])
    assert res.usable_for_betting is True
    assert res.reason == "coklu_borsa_konsensus"
    assert set(res.sources_used) == {"Matchbook (borsa)", "Polymarket (borsa)"}


def test_append_shadow_snapshot_deduplicates_within_15m_bucket(tmp_path: Path):
    now = dt.datetime(2026, 12, 16, 12, 5, tzinfo=dt.timezone.utc)
    ev, books = _sample_event()
    ref = parse_event_to_reference(ev, books, now=now)
    assert ref is not None
    out1 = append_shadow_snapshot([ref], ledger_root=tmp_path, now=now)
    out2 = append_shadow_snapshot([ref], ledger_root=tmp_path, now=now + dt.timedelta(minutes=5))
    assert out1 is not None and out1 == out2
    lines = out1.read_text(encoding="utf-8").strip().splitlines()
    assert len(lines) == 1
    row = json.loads(lines[0])
    assert row["home"] == "Arsenal" and row["volume_usd"] == 120_000.0


def test_nesine_uyari_mesaj_includes_polymarket_telemetry():
    now = dt.datetime(2026, 12, 16, 15, 0, tzinfo=dt.timezone.utc)
    txt = mesaj({
        "home": "Arsenal", "away": "Chelsea", "league": "EPL", "code": "123",
        "kickoff_utc": "2026-12-16T19:00:00+00:00", "selection": "MS 1",
        "nesine_odds": 2.05, "fair_odds": 1.92, "ev": 0.068,
        "sharp_source": "Matchbook (borsa) + Polymarket (borsa)",
        "kaynak_kalite": "coklu_borsa_konsensus", "miktar_pay": 0.01,
        "polymarket_volume_usd": 120_000.0, "polymarket_steam_1h": 0.038,
    }, now)
    assert "Polymarket: hacim $120,000" in txt
    assert "1s steam +%3,8" in txt


def test_game_kickoff_overrides_listing_time_and_accepts_market_evidence():
    now = dt.datetime(2026, 12, 16, 12, tzinfo=dt.timezone.utc)
    ev, books = _sample_event()
    kickoff = ev["gameStartTime"]
    ev.update(startTime="2026-12-15T19:00:00Z", gameStartTime=kickoff)
    assert parse_event_to_reference(ev, books, now=now)["kickoff_utc"] == kickoff
    ev.pop("gameStartTime")
    ev["markets"][0]["gameStartTime"] = kickoff
    assert parse_event_to_reference(ev, books, now=now)["kickoff_utc"] == kickoff
    ev["markets"][1]["gameStartTime"] = "2026-12-16T19:30:00Z"
    assert parse_event_to_reference(ev, books, now=now) is None


def test_date_without_clock_or_end_date_does_not_make_kickoff():
    now = dt.datetime(2026, 12, 16, 12, tzinfo=dt.timezone.utc)
    ev, books = _sample_event()
    ev.update(gameStartTime=None, startTime="2026-12-17T12:15:00Z",
              eventDate="2026-12-17", endDate="2026-12-17T22:00:00Z")
    assert parse_event_to_reference(ev, books, now=now) is None
    ev.update(eventDate=None, gameStartTime="2026-12-16T19:00:00")
    assert parse_event_to_reference(ev, books, now=now) is None


def test_binary_books_follow_labels_and_preserve_yes_token():
    now = dt.datetime(2026, 12, 16, 12, tzinfo=dt.timezone.utc)
    ev, books = _sample_event()
    expected = parse_event_to_reference(ev, books, now=now)
    for idx in (0, 3, 4):
        m = ev["markets"][idx]
        for key in ("outcomes", "clobTokenIds"):
            m[key] = json.dumps(json.loads(m[key])[::-1])
    ref = parse_event_to_reference(ev, books, now=now)
    assert ref == expected
    ev["markets"][4]["outcomes"] = '["Unclear","Yes"]'
    assert "KG Var" not in direct_fair(parse_event_to_reference(ev, books, now=now))


def test_conflicting_same_slot_rejected_exact_duplicate_allowed():
    now = dt.datetime(2026, 12, 16, 12, tzinfo=dt.timezone.utc)
    ev, books = _sample_event()
    expected = parse_event_to_reference(ev, books, now=now)
    ev["markets"].append(dict(ev["markets"][0]))
    assert parse_event_to_reference(ev, books, now=now) == expected
    ev["markets"][-1].update(conditionId="rid-h2", clobTokenIds='["tok-h2-y","tok-h2-n"]')
    books["tok-h2-y"] = {"bids": [{"price": "0.49", "size": "100"}],
                         "asks": [{"price": "0.51", "size": "100"}]}
    assert parse_event_to_reference(ev, books, now=now) is None


def test_excludes_women_markers_before_team_labels_are_shortened():
    now = dt.datetime(2026, 12, 16, 12, tzinfo=dt.timezone.utc)
    ev, books = _sample_event(title="Arsenal (Women) vs Chelsea (W)")
    assert parse_event_to_reference(ev, books, now=now) is None
    ev, books = _sample_event()
    ev["isWomen"] = True
    assert parse_event_to_reference(ev, books, now=now) is None


def test_whale_trade_parser_requires_matching_asset_direction_and_time(monkeypatch):
    from quantfoot.data import polymarket as pm

    now = dt.datetime(2026, 12, 16, 20, tzinfo=dt.timezone.utc)
    row = {"asset": "home-yes", "conditionId": "cid-home", "outcome": "Yes", "side": "BUY",
           "timestamp": now.timestamp() - 60, "price": ".6", "size": "10000"}
    data = [row, {**row, "side": "SELL", "size": "4000"}, {**row, "asset": "home-no", "outcome": "No"},
            {**row, "asset": "draw-yes"}, {**row, "conditionId": "cid-draw"}, {**row, "side": ""},
            {**row, "timestamp": now.timestamp() + 30}, {**row, "outcome": "No"}]
    monkeypatch.setattr(pm, "_request_json", lambda *args, **kwargs: data)
    assert pm.fetch_whale_trades(None, "cid-home", "home-yes", now=now, min_cash_usd=2000) == {
        "count": 2, "total_usd": 8400., "net_buy_usd": 3600., "max_trade_usd": 6000.}


def test_v2_trade_tape_reads_taker_token_condition_and_signed_cash(monkeypatch):
    from quantfoot.data import polymarket as pm
    now = dt.datetime(2026, 12, 16, 20, tzinfo=dt.timezone.utc)
    seen = {}

    def fetch(session, method, url, **kwargs):
        seen.update(url=url, **kwargs["params"])
        base = {"condition_id": "condition", "token_id": "yes-asset", "outcome": "Yes",
                "timestamp": int(now.timestamp()) - 60, "price": .5}
        return {"data": [{**base, "side": "BUY", "size": 12000},
                         {**base, "side": "SELL", "size": 6000},
                         {**base, "side": "BUY", "token_id": "no-asset", "size": 50000}]}

    monkeypatch.setattr(pm, "_request_json", fetch)
    out = pm.fetch_whale_trades(None, "condition", "yes-asset", now=now)
    assert seen["url"].endswith("/v2/trades") and seen["condition"] == "condition"
    assert seen["taker_only"] == "true" and "market" not in seen
    assert out["count"] == 2 and out["net_buy_usd"] == 3000


def test_totals_only_polymarket_quotes_require_explicit_research_opt_in():
    now = dt.datetime(2026, 12, 16, 12, 0, tzinfo=dt.timezone.utc)
    event, books = _sample_event()
    event["markets"] = [event["markets"][3]]
    assert parse_event_to_reference(event, books, now=now) is None
    quote = parse_event_to_reference(event, books, now=now, allow_totals_only=True)
    assert quote["x12"] is None and quote["ou"][0] == 2.5
    assert quote["polymarket_meta"]["ou25_depth"]["bid_usd"] > 100


def test_polymarket_ranks_with_live_exchanges_after_measurement():
    from quantfoot.markets.nesine_deger import source_rank

    assert source_rank("Polymarket (borsa)") == 1
    assert source_rank("Betfair Borsası (football-data)") == 2
    assert source_rank("Smarkets (borsa)") == 1
    assert source_rank("Pinnacle (TheOddsAPI)") == 0


def _three_way_event(home: str, away: str, slug: str = "cdr-rea-rma-2026-12-16") -> tuple[dict, dict]:
    ko = dt.datetime(2026, 12, 16, 19, 0, tzinfo=dt.timezone.utc).isoformat()
    ev = {
        "id": "ev-x", "slug": slug, "title": f"{home} vs. {away}", "seriesSlug": "copa-del-rey",
        "gameStartTime": ko, "volume": 150_000.0, "liquidity": 60_000.0,
        "markets": [
            {"question": f"Will {home} win on 2026-12-16?", "groupItemTitle": home, "conditionId": "c-h",
             "outcomes": '["Yes","No"]', "clobTokenIds": '["h-y","h-n"]', "volume": 50_000},
            {"question": f"Will {home} vs. {away} end in a draw?", "groupItemTitle": f"Draw ({home} vs. {away})",
             "conditionId": "c-d", "outcomes": '["Yes","No"]', "clobTokenIds": '["d-y","d-n"]', "volume": 20_000},
            {"question": f"Will {away} win on 2026-12-16?", "groupItemTitle": away, "conditionId": "c-a",
             "outcomes": '["Yes","No"]', "clobTokenIds": '["a-y","a-n"]', "volume": 80_000},
        ],
    }
    books = {
        "h-y": {"bids": [{"price": "0.06", "size": "9000"}], "asks": [{"price": "0.07", "size": "9000"}]},
        "d-y": {"bids": [{"price": "0.10", "size": "9000"}], "asks": [{"price": "0.11", "size": "9000"}]},
        "a-y": {"bids": [{"price": "0.83", "size": "9000"}], "asks": [{"price": "0.84", "size": "9000"}]},
    }
    return ev, books


def test_teams_sharing_a_word_still_get_a_full_1x2_board():
    now = dt.datetime(2026, 12, 16, 12, 0, tzinfo=dt.timezone.utc)
    for home, away in (("Real Ávila CF", "Real Madrid CF"), ("Manchester United FC", "Manchester City FC"),
                       ("Sporting CP", "Sporting de Gijón")):
        ev, books = _three_way_event(home, away)
        rec = parse_event_to_reference(ev, books, now=now)
        assert rec is not None, (home, away)
        assert rec["x12"][2] < rec["x12"][1] < rec["x12"][0]  # deplasman favori; ev ve deplasman karışmadı


def test_soccer_tags_come_from_tag_ids_and_are_queried_as_tag_id():
    from quantfoot.data import polymarket as pm

    class _Sess:
        def get(self, url, params=None, timeout=None):
            class R:
                status_code = 200

                @staticmethod
                def json():
                    return [
                        {"sport": "epl", "tags": "1,100639,100350,82,306", "primaryTagId": 306},
                        {"sport": "cricpakt20cup", "name": "National T20 Cup", "tags": "1,100639,517,104074"},
                        {"sport": "nba", "tags": "1,100639,28,745"},
                    ]
            return R()

    tags = pm.fetch_sports_tags(_Sess())
    assert tags[0] == pm.SOCCER_TAG_ID
    assert {"82", "306"} <= set(tags)
    assert not {"1", "100639", "517", "104074", "28", "745"} & set(tags)
    assert pm.tag_params("306") == {"tag_id": "306"}
    assert pm.tag_params("soccer") == {"tag_slug": "soccer"}


def test_halftime_sub_event_merges_and_props_events_are_not_matches():
    from quantfoot.data.polymarket import merge_sub_events

    ev, books = _three_way_event("Arsenal FC", "Chelsea FC", slug="epl-ars-che-2026-12-16")
    ht = {"id": "ht", "slug": "epl-ars-che-2026-12-16-halftime-result", "title": "Arsenal FC vs. Chelsea FC - Halftime Result",
          "markets": [
              {"question": "Arsenal FC leading at halftime?", "groupItemTitle": "Arsenal FC",
               "outcomes": '["Yes","No"]', "clobTokenIds": '["ht-h","ht-hn"]', "volume": 9000},
              {"question": "Arsenal FC vs. Chelsea FC: Draw at halftime?", "groupItemTitle": "Draw",
               "outcomes": '["Yes","No"]', "clobTokenIds": '["ht-d","ht-dn"]', "volume": 9000},
              {"question": "Chelsea FC leading at halftime?", "groupItemTitle": "Chelsea FC",
               "outcomes": '["Yes","No"]', "clobTokenIds": '["ht-a","ht-an"]', "volume": 9000}]}
    first = {"id": "fs", "slug": "epl-ars-che-2026-12-16-first-team-to-score",
             "title": "Arsenal FC vs. Chelsea FC - First Team to Score", "markets": []}
    merged = merge_sub_events([ev, ht, first])
    assert list(merged) == ["epl-ars-che-2026-12-16"]
    books.update({
        "ht-h": {"bids": [{"price": "0.05", "size": "5000"}], "asks": [{"price": "0.06", "size": "5000"}]},
        "ht-d": {"bids": [{"price": "0.40", "size": "5000"}], "asks": [{"price": "0.41", "size": "5000"}]},
        "ht-a": {"bids": [{"price": "0.53", "size": "5000"}], "asks": [{"price": "0.54", "size": "5000"}]},
    })
    rec = parse_event_to_reference(merged["epl-ars-che-2026-12-16"], books,
                                   now=dt.datetime(2026, 12, 16, 12, 0, tzinfo=dt.timezone.utc))
    assert rec is not None and rec["x12"] is not None
    assert set(rec["markets"]["Half-Time Result"]) == {"HOME|Arsenal FC", "DRAW|Draw", "AWAY|Chelsea FC"}


def test_price_history_uses_data_api_v2_and_reads_new_shape(monkeypatch):
    import datetime as dt
    from quantfoot.data import polymarket as pm
    now = dt.datetime(2026, 12, 17, 18, 0, tzinfo=dt.timezone.utc)
    t = int(now.timestamp())
    seen = {}

    def fake(session, method, url, params=None, **kw):
        seen["url"], seen["params"] = url, params
        return {"data": [
            {"timestamp": t - 24 * 3600, "price": 0.40, "resolution_seconds": 300},
            {"timestamp": t - 6 * 3600, "price": 0.45, "resolution_seconds": 300},
            {"timestamp": t - 3600, "price": 0.48, "resolution_seconds": 300},
            {"timestamp": t - 60, "price": 0.50, "resolution_seconds": 0},
        ], "pagination": {"has_more": False, "next_cursor": None}}

    monkeypatch.setattr(pm, "_request_json", fake)
    out = pm.fetch_price_history_deltas(object(), "123", now=now)
    assert seen["url"].endswith("data-api.polymarket.com/v2/prices-history")
    assert seen["params"]["token_id"] == "123" and "market" not in seen["params"]
    assert out["delta_1h"] == 0.02 and out["delta_6h"] == 0.05 and out["delta_24h"] == 0.10


def test_price_history_parser_drops_settlement_and_out_of_window_points():
    from quantfoot.data.polymarket import parse_price_history
    data = {"data": [{"timestamp": 100, "price": 0.3}, {"timestamp": 200, "price": 0.6},
                     {"timestamp": 300, "price": 1.0}, {"timestamp": 50, "price": 0.2}]}
    assert parse_price_history(data, start_ts=90, end_ts=400) == [(100.0, 0.3), (200.0, 0.6)]
    assert parse_price_history({"history": []}) == []
