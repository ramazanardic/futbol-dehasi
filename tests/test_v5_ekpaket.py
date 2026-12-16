"""v5 ek paket (Kalshi, ClubElo+Understat, Avrupa Eksik/Hakem) çevrimdışı testleri."""

from __future__ import annotations

import json

from quantfoot.data.avrupa_eksik_hakem import (
    classify_card_and_injury_signal,
    extract_official_and_injuries,
    update_referee_ledger,
)
from quantfoot.data.clubelo_understat import (
    merge_clubelo_fallback,
    parse_clubelo_csv,
    parse_understat_teams_html,
)
from quantfoot.markets.kalshi_client import cross_confirm_polymarket, parse_kalshi_market


def test_kalshi_parse_dollars_and_cross_confirm():
    raw_dollar = {
        "ticker": "KXEPL-ARS-CHE",
        "event_ticker": "KXEPL",
        "title": "Arsenal vs Chelsea - Arsenal to win",
        "yes_bid_dollars": "0.5500",
        "yes_ask_dollars": "0.5700",
        "volume_24h": 450,
    }
    parsed = parse_kalshi_market(raw_dollar)
    assert parsed is not None
    assert parsed["prob"] == 0.56
    assert parsed["spread"] == 0.02

    pm_rows = [{"title": "Arsenal vs Chelsea - Arsenal to win", "prob": 0.58}]
    confirmed = cross_confirm_polymarket([parsed], pm_rows, max_prob_diff=0.04, min_kalshi_volume=100)
    assert len(confirmed) == 1
    assert confirmed[0]["consensus_prob"] == 0.57

    # Fark eşiği aşarsa çift borsa onayı çıkmamalı
    noisy = cross_confirm_polymarket([parsed], [{"title": "Arsenal vs Chelsea - Arsenal to win", "prob": 0.70}])
    assert noisy == []


def test_clubelo_csv_and_fallback_merge():
    csv_sample = "Rank,Club,Country,Level,Elo,From,To\n1,Arsenal,ENG,1,1912.4,2026-12-15,2026-12-16\n"
    parsed = parse_clubelo_csv(csv_sample)
    assert parsed["arsenal"] == 1912.4

    existing = {"clubs": 2, "ratings": {"arsenal": 1873.7, "al hilal": 1872.7}}
    merged = merge_clubelo_fallback(existing, parsed, as_of_date="2026-12-16")
    assert merged["ratings"]["arsenal"] == 1912.4
    assert merged["ratings"]["al hilal"] == 1872.7  # Yerel kulüp korunur
    assert merged["clubs"] == 2


def test_understat_teams_parse_and_luck_signal():
    sample = {
        "1": {
            "title": "Lucky FC",
            "history": [
                {"scored": 3, "missed": 0, "xG": 0.8, "xGA": 1.2, "pts": 3, "xpts": 0.9},
                {"scored": 2, "missed": 0, "xG": 0.7, "xGA": 1.1, "pts": 3, "xpts": 0.8},
                {"scored": 2, "missed": 0, "xG": 0.8, "xGA": 1.0, "pts": 3, "xpts": 1.0},
            ],
        }
    }
    encoded = json.dumps(sample).encode("utf-8").decode("ascii")
    html = f"&lt;script&gt;var teamsData = JSON.parse('{encoded}');&lt;/script&gt;"
    rows = parse_understat_teams_html(html, league="EPL")
    assert len(rows) == 1
    assert rows[0]["team"] == "Lucky FC"
    assert rows[0]["regresyon_sinyali"] == "ASIRI_SANSLI"


def test_avrupa_eksik_hakem_extract_and_ledger():
    summary = {
        "gameInfo": {"officials": [{"fullName": "Michael Oliver"}]},
        "injuries": [
            {
                "team": {"displayName": "Real Madrid"},
                "injuries": [
                    {"athlete": {"displayName": "P1"}, "status": "Out", "shortComment": "Knee"},
                    {"athlete": {"displayName": "P2"}, "status": "Out", "shortComment": "Hamstring"},
                    {"athlete": {"displayName": "P3"}, "status": "Out", "shortComment": "Suspended"},
                    {"athlete": {"displayName": "P4"}, "status": "Out", "shortComment": "Ankle"},
                ],
            }
        ],
        "keyEvents": [
            {"type": {"text": "Yellow Card"}},
            {"type": {"text": "Yellow Card"}},
            {"type": {"text": "Yellow Card"}},
            {"type": {"text": "Yellow Card"}},
            {"type": {"text": "Yellow Card"}},
            {"type": {"text": "Red Card"}},
        ],
    }
    info = extract_official_and_injuries(summary)
    assert info["referee"] == "Michael Oliver"
    assert info["yellow_cards"] == 5 and info["red_cards"] == 1

    ledger = update_referee_ledger(
        {},
        [
            {"event_id": "1", "referee": "Michael Oliver", "yellow_cards": 5, "red_cards": 1},
            {"event_id": "2", "referee": "Michael Oliver", "yellow_cards": 5, "red_cards": 0},
            {"event_id": "3", "referee": "Michael Oliver", "yellow_cards": 5, "red_cards": 0},
        ],
    )
    sig = classify_card_and_injury_signal(ledger["referees"]["Michael Oliver"], info["injuries"])
    assert sig["card_signal"] == "YUKSEK_KART"
    assert sig["injury_signal"] == "KRITIK_EKSIK"
