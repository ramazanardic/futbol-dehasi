"""Nesine'den bağımsız Polymarket + Kalshi Para Akışı Radarı ve CLV çevrimdışı testleri."""

from __future__ import annotations

import datetime as dt
import importlib.util
from pathlib import Path

from quantfoot.markets.poly_para_akisi import (
    classify_market_family,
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
            "gameStartTime": "2026-12-17T20:00:00Z",
            "endDate": "2026-12-17T20:00:00Z",
            "markets": [
                {
                    "id": "m1",
                    "question": "Will Arsenal win vs Chelsea?",
                    "outcomes": '["Yes", "No"]',
                    "outcomePrices": '["0.62", "0.38"]', "bestBid": 0.61, "bestAsk": 0.63,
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
                    "outcomePrices": '["0.41", "0.59"]', "bestBid": 0.40, "bestAsk": 0.42,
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
                {"id": "m2", "question": "Arsenal Women win?", "outcomePrices": '["0.55", "0.45"]', "bestBid": 0.54, "bestAsk": 0.56, "volume24hr": 50000}
            ],
        },
        {
            "title": "NFL Super Bowl Winner",
            "slug": "nfl-sb",
            "markets": [
                {"id": "m3", "question": "Chiefs win?", "outcomePrices": '["0.30", "0.70"]', "bestBid": 0.29, "bestAsk": 0.31, "volume24hr": 90000}
            ],
        },
    ]
    parsed = parse_gamma_events(events, now=now)
    assert len(parsed) == 1
    assert parsed[0]["id"] == "m1" and parsed[0]["horizon"] == "MAC"
    assert {r["id"] for r in parse_gamma_events(events, now=now, only_matches=False)} == {"m1", "m_fut"}
    assert classify_market_horizon("UCL", "Arsenal vs Inter", "2026-12-18T19:00:00Z", now=now) == "MAC"


def test_kalshi_dual_confirmation_unlimited_output_and_chunks():
    current = [
        {
            "id": f"m{i}",
            "event_title": f"Premier League: Team{i} vs Rival{i}",
            "question": f"Will Team{i} win vs Rival{i}?",
            "outcome": "Yes",
            "horizon": "MAC",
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

    now = dt.datetime(2026, 12, 16, 10, tzinfo=dt.timezone.utc)
    seen = (now - dt.timedelta(minutes=30)).isoformat()
    prev = {f"m{i}": {"prob": 0.61, "volume_24h": 30000.0, "volume_total": 120000.0, "seen_at": seen}
            for i in range(1, 9)}
    alerts, _ = detect_money_flow(current, prev, min_delta_prob=0.03, min_volume_24h=1000.0, now=now)
    assert len(alerts) == 8
    assert alerts[0]["id"] == "m1" and alerts[0]["kalshi_confirmed"] is True
    score, label = compute_confidence(45000.0, 25000.0, 0.07, 135000.0, kalshi_confirmed=True)
    assert score >= 85 and label == "Yuksek"

    msg = format_telegram_message(alerts, current, include_digest=True)
    assert msg is not None
    assert "CIFT BORSA ONAYI" in msg
    assert "(8 maç, 8 pazar)" in msg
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


def test_only_matches_real_money_and_all_market_families():
    now = dt.datetime(2026, 12, 16, 10, 0, tzinfo=dt.timezone.utc)
    events = [
        {
            "title": "Premier League: Arsenal vs Chelsea",
            "slug": "epl-ars-che",
            "gameStartTime": "2026-12-17T20:00:00Z",
            "endDate": "2026-12-17T20:00:00Z",
            "markets": [
                {
                    "id": "m_ms",
                    "question": "Will Arsenal win vs Chelsea?",
                    "groupItemTitle": "Arsenal",
                    "outcomes": '["Yes", "No"]',
                    "outcomePrices": '["0.62", "0.38"]', "bestBid": 0.61, "bestAsk": 0.63,
                    "volume24hr": 45000,
                    "volumeNum": 60000,
                    "liquidityNum": 30000,
                },
                {
                    "id": "m_skor",
                    "question": "Exact Score: Arsenal 2-1 Chelsea?",
                    "groupItemTitle": "2-1",
                    "outcomes": '["Yes", "No"]',
                    "outcomePrices": '["0.12", "0.88"]', "bestBid": 0.11, "bestAsk": 0.13,
                    "volume24hr": 8000,
                    "volumeNum": 10000,
                    "liquidityNum": 5000,
                },
                {
                    "id": "m_dead",
                    "question": "Will Chelsea win?",
                    "outcomes": '["Yes", "No"]',
                    "outcomePrices": '["0.20", "0.80"]', "bestBid": 0.19, "bestAsk": 0.21,
                    "volume24hr": 200,
                    "volumeNum": 500,
                },
                {
                    "id": "m_dc",
                    "question": "Arsenal or Draw (Double Chance)?",
                    "outcomes": '["Yes", "No"]',
                    "outcomePrices": '["0.80", "0.20"]', "bestBid": 0.79, "bestAsk": 0.81,
                    "volume24hr": 20000,
                    "volumeNum": 30000,
                },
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
                    "outcomePrices": '["0.41", "0.59"]', "bestBid": 0.40, "bestAsk": 0.42,
                    "volume24hr": 180000,
                    "volumeNum": 900000,
                }
            ],
        },
    ]
    parsed = parse_gamma_events(events, now=now, min_volume_24h=5000.0, only_matches=True)
    ids = {r["id"] for r in parsed}
    assert ids == {"m_ms", "m_skor"}  # Sezonluk, ölü ($200) ve Double Chance elendi
    by_id = {r["id"]: r for r in parsed}
    assert by_id["m_ms"]["market_family"] == "MS"
    assert by_id["m_ms"]["is_fresh_money"] is True
    assert by_id["m_skor"]["market_family"] == "SKOR"
    assert classify_market_family("Both Teams to Score?") == "KG"
    assert classify_market_family("Over 2.5 Total Goals?") == "GOL"
    assert classify_market_family("First Half Winner?") == "IY"
    assert classify_market_family("Over 4.5 Yellow Cards?") == "KART"
    assert classify_market_family("Over 9.5 Corners?") == "KORNER"


def test_grouped_output_kalshi_and_cooldown():
    t0 = dt.datetime(2026, 12, 16, 10, 0, tzinfo=dt.timezone.utc)
    t1 = dt.datetime(2026, 12, 16, 11, 0, tzinfo=dt.timezone.utc)
    current = [
        {
            "id": "m1",
            "event_title": "Premier League: Arsenal vs Chelsea",
            "question": "Will Arsenal win vs Chelsea?",
            "short_label": "Arsenal",
            "outcome": "Yes",
            "market_family": "MS",
            "horizon": "MAC",
            "prob": 0.68,
            "volume_24h": 45000.0,
            "volume_total": 60000.0,
            "liquidity": 25000.0,
            "is_fresh_money": True,
            "confidence": 75,
            "confidence_label": "Yuksek",
            "kalshi_confirmed": False,
            "kalshi_prob": None,
            "kalshi_ticker": None,
            "kickoff_utc": "2026-12-17T20:00:00Z",
            "end_date": "2026-12-17T20:00:00Z",
            "url": "",
        },
        {
            "id": "m2",
            "event_title": "Premier League: Arsenal vs Chelsea",
            "question": "Over 2.5 Total Goals?",
            "short_label": "O2.5",
            "outcome": "Yes",
            "market_family": "GOL",
            "horizon": "MAC",
            "prob": 0.54,
            "volume_24h": 15000.0,
            "volume_total": 20000.0,
            "liquidity": 12000.0,
            "is_fresh_money": True,
            "confidence": 68,
            "confidence_label": "Orta",
            "kalshi_confirmed": False,
            "kalshi_prob": None,
            "kalshi_ticker": None,
            "kickoff_utc": "2026-12-17T20:00:00Z",
            "end_date": "2026-12-17T20:00:00Z",
            "url": "",
        },
    ]
    kalshi = [{"ticker": "KXEPL-ARS", "title": current[0]["question"], "prob": 0.66, "volume": 5000.0,
               "kickoff_utc": current[0]["kickoff_utc"]}]
    assert enrich_with_kalshi(current, kalshi) == 1
    assert current[0]["kalshi_confirmed"] is True

    prev = {"m1": {"prob": 0.61, "volume_24h": 30000.0, "volume_total": 45000.0,
                   "seen_at": (t0 - dt.timedelta(minutes=30)).isoformat()}}
    alerts, state = detect_money_flow(current, prev, min_delta_prob=0.03, min_volume_24h=5000.0, now=t0)
    assert len(alerts) == 1
    assert alerts[0]["market_family"] == "MS"

    # 1 saat sonra aynı yönde +1 puan hareket -> 3 saat cooldown engellemeli
    current_small = [dict(current[0], prob=0.69), current[1]]
    alerts_cd, _ = detect_money_flow(current_small, state, min_delta_prob=0.005, min_volume_24h=5000.0, now=t1)
    assert alerts_cd == []

    # 1 saat sonra aynı yönde +3 puan daha kayarsa -> cooldown aşılır, yeniden uyarır
    current_big = [dict(current[0], prob=0.72), current[1]]
    alerts_re, _ = detect_money_flow(current_big, state, min_delta_prob=0.03, min_volume_24h=5000.0, now=t1)
    assert len(alerts_re) == 1

    msg = format_telegram_message(alerts, current, include_digest=True)
    assert msg is not None
    assert "(1 maç, 2 pazar)" in msg
    assert "TAZE PARA" in msg
    assert "CIFT BORSA ONAYI" in msg
    assert "[MS]" in msg and "[GOL]" in msg
    assert compute_confidence(45000.0, 25000.0, 0.07, 60000.0, kalshi_confirmed=True)[0] >= 85
    assert len(split_telegram_chunks(msg, max_len=200)) >= 2


def test_v2_needs_verified_future_kickoff_and_per_market_24h_volume():
    now = dt.datetime(2026, 12, 16, 10, tzinfo=dt.timezone.utc)
    event = {
        "title": "Premier League: Arsenal vs Chelsea", "volume24hr": 100_000,
        "endDate": "2026-12-17T20:00:00Z", "gameStartTime": "2026-12-17T18:00:00Z",
    }
    market = {
        "id": "good", "question": "Will Arsenal win vs Chelsea?", "volume24hr": 5000,
        "outcomes": ["Yes", "No"], "outcomePrices": [0.62, 0.38], "bestBid": 0.61, "bestAsk": 0.63,
    }
    rows = parse_gamma_events([
        {**event, "markets": [market, {**market, "id": "no_market_volume", "volume24hr": None}]},
        {**event, "gameStartTime": None, "markets": [{**market, "id": "no_kickoff"}]},
        {**event, "gameStartTime": "2026-12-16T09:59:00Z", "markets": [{**market, "id": "live"}]},
        {**event, "gameStartTime": "2026-12-19T10:01:00Z", "markets": [{**market, "id": "late"}]},
    ], now=now)
    assert [r["id"] for r in rows] == ["good"]
    assert rows[0]["kickoff_utc"] == "2026-12-17T18:00:00+00:00"
    assert rows[0]["observed_utc"] == now.isoformat()
    prev = {"good": {"prob": 0.5, "seen_at": (now - dt.timedelta(minutes=30)).isoformat()}}
    alerts, _ = detect_money_flow(rows, prev, now=now)
    assert alerts[0]["kickoff_utc"] == rows[0]["kickoff_utc"]
    assert alerts[0]["observed_utc"] == now.isoformat()
    alerts, _ = detect_money_flow(
        [{**rows[0], "volume_24h": 200, "volume_total": 300_000}], prev, now=now,
    )
    assert alerts == []


def test_telegram_shows_each_market_on_its_own_line_under_match():
    common = {
        "event_title": "Arsenal – Chelsea", "outcome": "Yes", "confidence": 70,
        "confidence_label": "Orta", "volume_24h": 5500, "prev_prob": 0.55,
        "prob": 0.62, "delta_prob": 0.07, "comparison_minutes": 30.0,
    }
    markets = [
        dict(common, question="Arsenal kazanır", market_family="MS"),
        dict(common, question="2,5 üst", market_family="GOL"),
        dict(common, event_title="Inter – Milan", question="Karşılıklı gol", market_family="KG"),
    ]
    digest = format_telegram_message([], markets, include_digest=True)
    digest_lines = digest.splitlines()
    assert digest_lines.count("Arsenal – Chelsea") == 1
    arsenal_index = digest_lines.index("Arsenal – Chelsea")
    assert digest_lines[arsenal_index + 1].startswith("• [MS] Arsenal kazanır")
    assert digest_lines[arsenal_index + 2].startswith("• [GOL] 2,5 üst")
    assert "\n\nInter – Milan\n• [KG] Karşılıklı gol" in digest

    alerts = format_telegram_message(markets[:2], [])
    alert_lines = alerts.splitlines()
    arsenal_index = alert_lines.index("Arsenal – Chelsea")
    assert alert_lines[arsenal_index + 1].startswith("• [MS] Arsenal kazanır")
    assert alert_lines[arsenal_index + 2].startswith("• [GOL] 2,5 üst")
    assert "%55,0 → %62,0" in alerts
    assert "30 dk" in alerts


def test_radar_only_calls_fresh_earlier_quotes_instant_movement():
    now = dt.datetime(2026, 12, 16, 12, tzinfo=dt.timezone.utc)
    current = [{"id": "a", "prob": .7, "volume_24h": 8000, "volume_total": 12000}]
    old = {"prob": .5, "volume_total": 5000}
    for stamp in (None, "bad", now.isoformat(), (now + dt.timedelta(minutes=2)).isoformat(),
                  (now - dt.timedelta(minutes=91)).isoformat()):
        alerts, state = detect_money_flow(current, {"a": {**old, "seen_at": stamp}}, now=now)
        assert alerts == []
        assert state["a"]["prob"] == .7 and state["a"]["seen_at"] == now.isoformat()
    for minutes in (1, 30, 90):
        state = {"a": {**old, "seen_at": (now - dt.timedelta(minutes=minutes)).isoformat()}}
        alerts, _ = detect_money_flow(current, state, now=now)
        assert len(alerts) == 1
        assert alerts[0]["comparison_minutes"] == minutes


def _radar_cli():
    spec = importlib.util.spec_from_file_location("poly_radar_cli_test", Path(__file__).resolve().parents[1] / "scripts" / "poly_para_akisi.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_cli_distinguishes_polymarket_outage_from_empty_feed(monkeypatch, capsys, tmp_path):
    import sys
    from types import SimpleNamespace

    import requests

    cli = _radar_cli()

    monkeypatch.setattr(sys, "argv", ["poly_para_akisi.py", "--kalshi-kapali"])
    monkeypatch.setattr(cli, "STATE_PATH", tmp_path / "state.json")
    monkeypatch.setattr(cli, "STATUS_PATH", tmp_path / "status.json")
    cli.STATE_PATH.write_text("{}", encoding="utf-8")
    responses = iter([requests.ConnectionError("network unavailable"), []])

    def get(*args, **kwargs):
        payload = next(responses)
        if isinstance(payload, Exception):
            raise payload
        return SimpleNamespace(raise_for_status=lambda: None, json=lambda: payload)

    monkeypatch.setattr(requests, "Session", lambda: SimpleNamespace(get=get))
    rc = cli.main()
    assert rc != 0
    assert "kaynak hatasi" in capsys.readouterr().out.lower()
    assert cli.main() == 0
    assert "pazari bulunamadi" in capsys.readouterr().out
    assert cli.STATE_PATH.read_text(encoding="utf-8") == "{}"


def test_telegram_counts_acknowledged_chunks_not_http_status(monkeypatch):
    from types import SimpleNamespace

    cli = _radar_cli()

    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "offline-test")
    monkeypatch.setenv("TELEGRAM_CHAT_ID", "offline-test")
    monkeypatch.setattr(cli, "split_telegram_chunks", lambda text: ["a", "b", "c"])
    results = iter([(True, True), (True, False), (False, True)])

    def post(*args, **kwargs):
        http_ok, api_ok = next(results)
        return SimpleNamespace(ok=http_ok, json=lambda: {"ok": api_ok})

    monkeypatch.setattr(cli.requests, "post", post)
    assert cli._send_telegram("test") == (1, 3)


def test_kalshi_radar_keeps_explicit_match_time_across_pages():
    from types import SimpleNamespace

    from quantfoot.markets.poly_para_akisi import fetch_kalshi_for_radar

    calls = []
    kickoff = "2026-12-17T18:00:00Z"

    def get(_url, *, params, **kwargs):
        calls.append(params.get("cursor"))
        row = dict(ticker="EPL-2", title="Premier League: Arsenal vs Chelsea",
                   yes_bid_dollars="0.50", yes_ask_dollars="0.54",
                   close_time="2026-12-17T20:00:00Z", game_start_time=kickoff, volume_24h_fp="100.00")
        page = {"markets": [row], "cursor": ""} if params.get("cursor") else {"markets": [], "cursor": "next"}
        return SimpleNamespace(raise_for_status=lambda: None, json=lambda: page)

    rows = fetch_kalshi_for_radar(session=SimpleNamespace(get=get))
    assert calls == [None, "next"]
    assert len(rows) == 1 and rows[0]["kickoff_utc"] == kickoff


def test_kalshi_radar_does_not_confuse_an_incomplete_feed_with_no_match():
    from types import SimpleNamespace

    import pytest
    import requests

    from quantfoot.markets.poly_para_akisi import RadarSourceError, fetch_kalshi_for_radar

    def get(_url, *, params, **kwargs):
        if params.get("cursor"):
            raise requests.ConnectionError("offline")
        page = {"markets": [], "cursor": "next"}
        return SimpleNamespace(raise_for_status=lambda: None, json=lambda: page)

    with pytest.raises(RadarSourceError, match="Kalshi"):
        fetch_kalshi_for_radar(session=SimpleNamespace(get=get))


def test_soccer_event_token_boundaries_and_shared_scope():
    from quantfoot.markets.poly_para_akisi import is_soccer_event

    assert not is_soccer_event({"title": "Fuel price duel"})
    assert not is_soccer_event({"title": "Football", "gender": "female"})
    assert not is_soccer_event({"title": "FC Bayern Frauen vs Wolfsburg", "category": "Soccer"})
    assert not is_soccer_event({"title": "Football", "tags": [{"label": "Fixtures", "slug": "american-football"}]})
    assert is_soccer_event({"title": "Arsenal U21 vs Chelsea U21", "slug": "uel-ars-che"})


def test_radar_empty_cycle_keeps_prior_snapshot_but_updates_health(monkeypatch, tmp_path):
    import json
    import sys

    cli = _radar_cli()
    monkeypatch.setattr(sys, "argv", ["poly_para_akisi.py"])
    latest = tmp_path / "latest.json"
    latest.write_text('{"fetched_at":"2026-12-16T08:30:00Z"}', encoding="utf-8")
    monkeypatch.setattr(cli, "LATEST_PATH", latest)
    monkeypatch.setattr(cli, "STATUS_PATH", tmp_path / "health.json", raising=False)
    monkeypatch.setattr(cli, "fetch_polymarket_soccer", lambda **kw: [])
    assert cli.main() == 0
    status = json.loads(cli.STATUS_PATH.read_text(encoding="utf-8"))
    assert status["status"] == "no_eligible_markets"
    assert status["last_nonempty_utc"] == "2026-12-16T08:30:00Z"
    assert json.loads(latest.read_text(encoding="utf-8"))["fetched_at"] == status["last_nonempty_utc"]


def test_wide_book_midpoint_is_not_money_flow():
    """Canlı hata: boş defterde 0,001–0,25 orta noktası '5-0 skoru %12,5' gibi saçma olasılık üretiyordu."""
    now = dt.datetime(2026, 12, 16, 10, 0, tzinfo=dt.timezone.utc)
    base = {"outcomes": '["Yes", "No"]', "volume24hr": 9000, "volumeNum": 10000, "liquidityNum": 5000}
    ev = {"title": "Wolfsburg vs Bielefeld", "slug": "w-b", "gameStartTime": "2026-12-17T20:00:00Z",
          "endDate": "2026-12-17T20:00:00Z", "tags": [{"slug": "soccer"}],
          "markets": [{**base, "id": "genis", "question": "Exact Score: Wolfsburg 5-0 Bielefeld?",
                       "outcomePrices": '["0.125", "0.875"]', "bestBid": 0.001, "bestAsk": 0.25},
                      {**base, "id": "dar", "question": "Will Wolfsburg win?",
                       "outcomePrices": '["0.60", "0.40"]', "bestBid": 0.59, "bestAsk": 0.61}]}
    rows = parse_gamma_events([ev], now=now, min_volume_24h=5000)
    assert [r["id"] for r in rows] == ["dar"]
    assert rows[0]["prob"] == 0.6


def test_date_in_question_is_not_exact_score():
    from quantfoot.markets.poly_para_akisi import classify_market_family

    assert classify_market_family("Will Real Madrid CF win on 2026-12-17?") == "MS"
    assert classify_market_family("Will the match end in a draw on 2026-12-20?") == "MS"
    assert classify_market_family("Exact Score: Arsenal 2-1 Chelsea?") == "SKOR"
    assert classify_market_family("Wolfsburg 1 - 4 Bielefeld") == "SKOR"
