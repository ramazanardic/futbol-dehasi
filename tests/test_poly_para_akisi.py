"""Nesine'den bağımsız Polymarket + Kalshi Para Akışı Radarı ve CLV çevrimdışı testleri."""

from __future__ import annotations

import datetime as dt

from quantfoot.markets.poly_para_akisi import (
    classify_market_horizon,
    compute_confidence,
    detect_money_flow,
    enrich_with_kalshi,
    format_telegram_message,
    parse_gamma_events,
    split_telegram_chunks,
    summarize_clv_report,
    update_clv_ledger,
)


def test_horizon_split_excludes_women_and_nfl():
    now = dt.datetime(2026, 12, 16, 10, 0, tzinfo=dt.timezone.utc)
    events = [
        {
            "title": "Premier League: Arsenal vs Chelsea",
            "slug": "epl-ars-che",
            "endDate": "2026-12-17T20:00:00Z",
            "markets": [
                {
                    "id": "m1",
                    "question": "Will Arsenal win vs Chelsea?",
                    "outcomes": '["Yes", "No"]',
                    "outcomePrices": '["0.62", "0.38"]',
                    "volume24hr": 45000,
                    "volumeNum": 120000,
                    "liquidityNum": 30000,
                    "active": True,
                    "closed": False,
                }
            ],
        },
        {
            "title": "Premier League Champion 2026-27",
            "slug": "epl-winner-2627",
            "endDate": "2027-05-25T20:00:00Z",
            "markets": [
                {
                    "id": "m_fut",
                    "question": "Will Arsenal win Premier League?",
                    "outcomes": '["Yes", "No"]',
                    "outcomePrices": '["0.41", "0.59"]',
                    "volume24hr": 180000,
                    "volumeNum": 900000,
                    "liquidityNum": 120000,
                }
            ],
        },
        {
            "title": "Women's Super League: Arsenal Women vs Chelsea Women",
            "slug": "wsl-ars-che",
            "markets": [
                {"id": "m2", "question": "Arsenal Women win?", "outcomePrices": '["0.55", "0.45"]', "volume24hr": 50000}
            ],
        },
        {
            "title": "NFL Super Bowl Winner",
            "slug": "nfl-sb",
            "markets": [
                {"id": "m3", "question": "Chiefs win?", "outcomePrices": '["0.30", "0.70"]', "volume24hr": 90000}
            ],
        },
    ]
    parsed = parse_gamma_events(events, now=now)
    assert len(parsed) == 2
    assert parsed[0]["id"] == "m1" and parsed[0]["horizon"] == "MAC"
    assert parsed[1]["id"] == "m_fut" and parsed[1]["horizon"] == "UZUN_VADELI"
    assert classify_market_horizon("UCL", "Arsenal vs Inter", "2026-12-18T19:00:00Z", now=now) == "MAC"


def test_kalshi_dual_confirmation_unlimited_output_and_chunks():
    current = [
        {
            "id": f"m{i}",
            "event_title": f"Premier League: Team{i} vs Rival{i}",
            "question": f"Will Team{i} win vs Rival{i}?",
            "outcome": "Yes",
            "horizon": "MAC" if i <= 5 else "UZUN_VADELI",
            "prob": 0.68,
            "volume_24h": 45000.0,
            "volume_total": 135000.0,
            "liquidity": 25000.0,
            "confidence": 75,
            "confidence_label": "Yuksek",
            "kalshi_confirmed": False,
            "kalshi_prob": None,
            "kalshi_ticker": None,
            "kickoff_utc": "2026-12-17T20:00:00Z",
            "url": "",
        }
        for i in range(1, 9)
    ]
    kalshi = [{"ticker": "KXSOCCER-1", "title": "Will Team1 win vs Rival1?", "prob": 0.66,
               "volume": 5000.0, "kickoff_utc": "2026-12-17T20:00:00Z"}]
    matched = enrich_with_kalshi(current, kalshi)
    assert matched == 1
    assert current[0]["kalshi_confirmed"] is True
    assert current[0]["confidence"] == 85

    prev = {f"m{i}": {"prob": 0.61, "volume_24h": 30000.0, "volume_total": 120000.0} for i in range(1, 9)}
    alerts, _ = detect_money_flow(current, prev, min_delta_prob=0.03, min_volume_24h=1000.0)
    assert len(alerts) == 8
    assert alerts[0]["id"] == "m1" and alerts[0]["kalshi_confirmed"] is True
    score, label = compute_confidence(45000.0, 25000.0, 0.07, 135000.0, kalshi_confirmed=True)
    assert score >= 85 and label == "Yuksek"

    msg = format_telegram_message(alerts, current, include_digest=True)
    assert msg is not None
    assert "CIFT BORSA ONAYI" in msg
    assert "Yaklasan Tek Maclar" in msg
    assert "Uzun Vadeli / Sezon Pazarlari" in msg
    chunks = split_telegram_chunks(msg, max_len=350)
    assert len(chunks) > 1
    assert all(len(c) <= 350 for c in chunks)


def test_clv_ledger_and_weekly_report():
    t0 = dt.datetime(2026, 12, 16, 10, 0, tzinfo=dt.timezone.utc)
    t_close = dt.datetime(2026, 12, 16, 19, 50, tzinfo=dt.timezone.utc)
    alerts = [
        {
            "id": "m1",
            "question": "Will Arsenal win?",
            "horizon": "MAC",
            "prob": 0.60,
            "delta_prob": 0.05,
            "confidence": 82,
            "confidence_label": "Yuksek",
            "kalshi_confirmed": True,
            "kickoff_utc": "2026-12-16T20:00:00Z",
        }
    ]
    ledger = update_clv_ledger([], alerts, [{"id": "m1", "prob": 0.60}], now=t0)
    assert len(ledger) == 1 and ledger[0]["clv"] is None

    ledger = update_clv_ledger(ledger, [], [{"id": "m1", "prob": 0.66, "kickoff_utc": "2026-12-16T20:00:00Z"}], now=t_close)
    assert ledger[0]["clv"] is None
    ledger = update_clv_ledger(ledger, [], [{"id": "m1", "prob": 0.99}], now=t_close + dt.timedelta(minutes=11))
    assert ledger[0]["closing_prob"] == 0.66
    assert ledger[0]["clv"] == 0.06
    report = summarize_clv_report(ledger, days=7, now=t_close + dt.timedelta(minutes=11))
    assert report is not None
    assert "1/1 (%100.0)" in report
    assert "Cift Borsa Onayli" in report


def test_dual_confirmation_requires_same_contract_side_kickoff_and_unique_candidate():
    row = {"id": "one", "question": "Will Arsenal win vs Chelsea?", "outcome": "Yes", "horizon": "MAC",
           "kickoff_utc": "2026-12-17T20:00:00Z", "prob": 0.6}
    match = {"ticker": "a", "title": row["question"], "kickoff_utc": row["kickoff_utc"], "prob": 0.6, "volume": 100}
    for changes in ({"title": "Arsenal vs Chelsea"}, {"title": "Will Arsenal win?"}, {"title": "Will Chelsea win vs Arsenal?"},
                    {"kickoff_utc": "2026-12-18T20:00:00Z"}, {"kickoff_utc": None}):
        assert enrich_with_kalshi([dict(row)], [{**match, **changes}]) == 0
    assert enrich_with_kalshi([{**row, "outcome": "No"}], [match]) == 0
    assert enrich_with_kalshi([dict(row)], [match, {**match, "ticker": "b"}]) == 0
    assert enrich_with_kalshi([dict(row), {**row, "id": "two"}], [match]) == 0


def test_clv_missing_market_and_late_price_are_not_closing_evidence():
    now = dt.datetime(2026, 12, 16, 18, tzinfo=dt.timezone.utc)
    kickoff = "2026-12-16T20:00:00Z"
    alert = {"id": "a", "prob": 0.60, "delta_prob": 0.04, "kickoff_utc": kickoff}
    ledger = update_clv_ledger([], [alert], [{"id": "a", "prob": 0.60}], now=now)
    ledger = update_clv_ledger(ledger, [], [], now=now + dt.timedelta(hours=1))
    assert ledger[0]["clv"] is None
    ledger = update_clv_ledger(ledger, [], [{"id": "a", "prob": 0.99}], now=now + dt.timedelta(hours=2))
    assert ledger[0]["clv"] is None
    assert summarize_clv_report(ledger, now=now + dt.timedelta(hours=2)) is None
    assert update_clv_ledger([], [{**alert, "kickoff_utc": None}], [], now=now) == []
