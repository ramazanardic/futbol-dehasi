"""Polymarket bağımsız maç önü + canlı maç para akışı ve steam alarm testleri."""

from __future__ import annotations

import datetime as dt

from quantfoot.data.polymarket import parse_event_to_reference
from quantfoot.markets.polymarket_alarm import (
    AlarmThresholds,
    format_telegram_alert,
    record_alert,
    scan_polymarket_alerts,
)


def _live_event(*, minutes_ago: float = 35.0, ended: bool = False, uma_status: str | None = None, h_bid: str = "0.55", h_ask: str = "0.57") -> tuple[dict, dict]:
    now = dt.datetime(2026, 12, 16, 20, 0, tzinfo=dt.timezone.utc)
    ko = (now - dt.timedelta(minutes=minutes_ago)).isoformat()
    ev = {
        "id": "live-1",
        "slug": "ucl-real-madrid-vs-bayern-2026-12-16",
        "title": "Real Madrid vs Bayern Munich",
        "seriesSlug": "ucl",
        "gameStartTime": ko,
        "ended": ended,
        "live": minutes_ago >= 0 and not ended,
        "score": "1-0",
        "period": "1H",
        "volume": 450_000.0,
        "liquidity": 60_000.0,
        "markets": [
            {"question": "Will Real Madrid win?", "groupItemTitle": "Real Madrid", "conditionId": "c1",
             "umaResolutionStatus": uma_status, "acceptingOrders": True,
             "outcomes": '["Yes","No"]', "clobTokenIds": '["th-y","th-n"]', "volume": 200_000},
            {"question": "Will Real Madrid vs Bayern Munich end in a draw?", "groupItemTitle": "Draw", "conditionId": "c2",
             "umaResolutionStatus": uma_status, "acceptingOrders": True,
             "outcomes": '["Yes","No"]', "clobTokenIds": '["td-y","td-n"]', "volume": 120_000},
            {"question": "Will Bayern Munich win?", "groupItemTitle": "Bayern Munich", "conditionId": "c3",
             "umaResolutionStatus": uma_status, "acceptingOrders": True,
             "outcomes": '["Yes","No"]', "clobTokenIds": '["ta-y","ta-n"]', "volume": 130_000},
        ],
    }
    books = {
        "th-y": {"bids": [{"price": h_bid, "size": "12000"}], "asks": [{"price": h_ask, "size": "2000"}]},
        "td-y": {"bids": [{"price": "0.23", "size": "5000"}], "asks": [{"price": "0.25", "size": "5000"}]},
        "ta-y": {"bids": [{"price": "0.19", "size": "5000"}], "asks": [{"price": "0.21", "size": "5000"}]},
    }
    return ev, books


def test_live_match_parsed_when_enabled_and_rejected_when_ended_or_settled():
    now = dt.datetime(2026, 12, 16, 20, 0, tzinfo=dt.timezone.utc)
    ev, books = _live_event(minutes_ago=35.0)
    assert parse_event_to_reference(ev, books, now=now, include_live=False) is None

    live_ref = parse_event_to_reference(ev, books, now=now, include_live=True)
    assert live_ref is not None
    assert live_ref["polymarket_meta"]["is_live"] is True
    assert live_ref["polymarket_meta"]["elapsed_min"] == 35.0
    assert live_ref["polymarket_meta"]["side_depth"]["HOME"]["imbalance"] > 0.6

    ev_ended, _ = _live_event(minutes_ago=35.0, ended=True)
    assert parse_event_to_reference(ev_ended, books, now=now, include_live=True) is None

    ev_uma, _ = _live_event(minutes_ago=110.0, uma_status="proposed")
    assert parse_event_to_reference(ev_uma, books, now=now, include_live=True) is None

    ev_old, _ = _live_event(minutes_ago=140.0)
    assert parse_event_to_reference(ev_old, books, now=now, include_live=True) is None


def test_live_surge_alert_and_cooldown_with_resurge():
    now = dt.datetime(2026, 12, 16, 20, 0, tzinfo=dt.timezone.utc)
    ev, books = _live_event(minutes_ago=40.0)
    ref = parse_event_to_reference(ev, books, now=now, include_live=True)
    assert ref is not None
    ref["polymarket_meta"]["steam"] = {"HOME": {"delta_5m": 0.075, "delta_15m": 0.090}}
    ref["polymarket_meta"]["side_whales"] = {"HOME": {"count": 2, "total_usd": 9_000.0, "net_buy_usd": 9_000.0, "max_trade_usd": 6_000.0}}
    ref["polymarket_meta"]["open_interest_usd"] = 180_000.0

    state: dict[str, dict] = {}
    alerts = scan_polymarket_alerts([ref], now=now, thresholds=AlarmThresholds(), state=state)
    assert len(alerts) == 1
    assert alerts[0]["mode"] == "LIVE"
    assert "CANLI_5DK_SICRAMA" in alerts[0]["reasons"]
    assert "CANLI_BALINA" in alerts[0]["reasons"]

    msg = format_telegram_alert(alerts[0])
    assert "🔴 CANLI POLYMARKET" in msg
    assert "Real Madrid - Bayern Munich" in msg
    assert "Balina net +$9,000" in msg

    record_alert(state, alerts[0], now)
    # 5 dk sonra aynı kayma tekrar uyarı atmamalı
    assert scan_polymarket_alerts([ref], now=now + dt.timedelta(minutes=5), state=state) == []
    # Ekstra +%6 daha sıçrarsa tekrar uyarı atmalı
    ref["polymarket_meta"]["steam"]["HOME"]["delta_5m"] = 0.155
    assert len(scan_polymarket_alerts([ref], now=now + dt.timedelta(minutes=6), state=state)) == 1


def test_prematch_wall_and_steam_alert():
    now = dt.datetime(2026, 12, 16, 15, 0, tzinfo=dt.timezone.utc)
    ev, books = _live_event(minutes_ago=-180.0)  # 3 saat sonra
    ev["gameStartTime"] = (now + dt.timedelta(hours=3)).isoformat()
    ref = parse_event_to_reference(ev, books, now=now, include_live=True)
    assert ref is not None
    assert ref["polymarket_meta"]["is_live"] is False
    ref["polymarket_meta"]["steam"] = {"HOME": {"delta_1h": 0.042, "delta_6h": 0.068}}
    ref["polymarket_meta"]["side_whales"] = {"HOME": {"count": 1, "total_usd": 7_500.0, "net_buy_usd": 7_500.0, "max_trade_usd": 7_500.0}}

    alerts = scan_polymarket_alerts([ref], now=now)
    assert len(alerts) == 1
    assert alerts[0]["mode"] == "PRE"
    assert {"STEAM_1S", "STEAM_6S", "BALINA_AKISI", "EMIR_DUVARI"}.issubset(set(alerts[0]["reasons"]))
    msg = format_telegram_alert(alerts[0])
    assert "⚡ POLYMARKET PARA AKIŞI" in msg
    assert "Alış duvarı" in msg


def test_non_live_flag_after_scheduled_kickoff_is_not_live():
    now = dt.datetime(2026, 12, 16, 20, 0, tzinfo=dt.timezone.utc)
    ev, books = _live_event()
    ev.update(live=False, period=None, score=None)
    assert parse_event_to_reference(ev, books, now=now, include_live=True) is None


def test_prematch_alarm_does_not_fire_inside_last_fifteen_minutes():
    now = dt.datetime(2026, 12, 16, 20, 0, tzinfo=dt.timezone.utc)
    ev, books = _live_event(minutes_ago=-5)
    ref = parse_event_to_reference(ev, books, now=now)
    assert ref is not None
    ref["polymarket_meta"]["steam"] = {"HOME": {"delta_1h": 0.045}}
    assert scan_polymarket_alerts([ref], now=now) == []
    assert len(scan_polymarket_alerts([ref], now=now - dt.timedelta(minutes=10))) == 1


def test_whale_flow_requires_the_same_outcome_instead_of_match_aggregate():
    now = dt.datetime(2026, 12, 16, 20, 0, tzinfo=dt.timezone.utc)
    ev, books = _live_event(minutes_ago=40)
    ref = parse_event_to_reference(ev, books, now=now, include_live=True)
    pm = ref["polymarket_meta"]
    pm["steam"] = {"DRAW": {"delta_5m": .03}}
    pm["whales"] = {"net_buy_usd": 9_000.0, "max_trade_usd": 9_000.0}
    pm["side_whales"] = {"HOME": pm["whales"]}
    assert scan_polymarket_alerts([ref], now=now) == []
    pm["side_whales"]["DRAW"] = {"net_buy_usd": 4500.0}
    assert scan_polymarket_alerts([ref], now=now)[0]["reasons"] == ["CANLI_BALINA"]
