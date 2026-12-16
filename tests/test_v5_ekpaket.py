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
        "game_start_time": "2026-12-17T18:00:00Z",
    }
    parsed = parse_kalshi_market(raw_dollar)
    assert parsed is not None
    assert parsed["prob"] == 0.56
    assert parsed["spread"] == 0.02

    pm_rows = [{"title": "Arsenal vs Chelsea - Arsenal to win", "yes_prob": 0.58, "kickoff_utc": raw_dollar["game_start_time"]}]
    confirmed = cross_confirm_polymarket([parsed], pm_rows, max_prob_diff=0.04, min_kalshi_volume=100)
    assert len(confirmed) == 1
    assert confirmed[0]["consensus_prob"] == 0.57

    # Fark eşiği aşarsa çift borsa onayı çıkmamalı
    noisy = cross_confirm_polymarket([parsed], [{"title": "Arsenal vs Chelsea - Arsenal to win", "yes_prob": 0.70, "kickoff_utc": raw_dollar["game_start_time"]}])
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
        "gameInfo": {"officials": [{"fullName": "Michael Oliver", "position": {"name": "Referee"}}]},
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


def test_kalshi_filters_unrelated_and_untradeable_rows():
    from quantfoot.markets.kalshi_client import is_soccer_market

    base = {"ticker": "KXEPLGAME-ARS-CHE", "title": "Will Arsenal win the soccer match vs Chelsea?",
            "yes_bid_dollars": ".54", "yes_ask_dollars": ".56", "volume_24h_fp": "200.00"}
    assert is_soccer_market(base)
    assert parse_kalshi_market(base)["volume"] == 200
    for title in ("yes UCLA", "NFL Football: Jets vs Bills", "NCAA College Football", "Arsenal Frauen soccer"):
        assert not is_soccer_market({"ticker": "UNKNOWN", "title": title})
    assert not is_soccer_market({**base, "ticker": "KXMVECROSSCATEGORY-123", "title": "yes UCLA; EPL soccer"})
    for fields in ({"yes_bid_dollars": ".0034", "yes_ask_dollars": "1.0"}, {"volume_24h_fp": "0"},
                   {"yes_bid_dollars": None, "yes_ask_dollars": None, "last_price_dollars": ".51"}):
        assert parse_kalshi_market({**base, **fields}) is None
    legacy = {**base, "yes_bid_dollars": None, "yes_ask_dollars": None, "yes_bid": 1, "yes_ask": 3}
    assert parse_kalshi_market(legacy)["prob"] == .02


def test_kalshi_cross_checks_clock_proposition_and_affirmative_side():
    title = "Arsenal vs Chelsea - Arsenal to win"
    k = {"ticker": "KXEPLGAME-ARS-CHE", "title": title, "prob": .55, "volume": 200,
         "spread": .04, "kickoff_utc": "2026-12-17T18:00:00Z"}
    p = {"title": title, "yes_prob": .57, "kickoff_utc": "2026-12-17T21:00:00+03:00"}
    assert len(cross_confirm_polymarket([k], [p])) == 1
    assert not cross_confirm_polymarket([k], [p | {"kickoff_utc": None, "close_time": k["kickoff_utc"]}])
    assert not cross_confirm_polymarket([k], [p | {"kickoff_utc": "2026-12-18T18:00:00Z"}])
    assert not cross_confirm_polymarket([k], [p | {"outcome": "No"}])
    assert not cross_confirm_polymarket([k], [p | {"title": "Arsenal vs Chelsea - Arsenal to score"}])
    assert not cross_confirm_polymarket([k, k | {"ticker": "other"}], [p])


def test_role_and_regulation_status_gate_referee_ledger():
    from types import SimpleNamespace
    from quantfoot.data.avrupa_eksik_hakem import scan_europe_leagues

    officials = [{"fullName": "Line Judge", "position": {"name": "Assistant Referee"}},
                 {"fullName": "Main Judge", "position": {"name": "Referee"}}]
    assert extract_official_and_injuries({"gameInfo": {"officials": officials}})["referee"] == "Main Judge"
    assert extract_official_and_injuries({"gameInfo": {"officials": officials[:1]}})["referee"] is None
    ids = {"1": ("STATUS_FULL_TIME", False), "2": ("STATUS_FULL_TIME_ET", False),
           "3": ("STATUS_CANCELED", False), "4": ("STATUS_FULL_TIME", True)}

    def reply(url, **kwargs):
        if url.endswith("/scoreboard"):
            data = {"events": [{"id": ident, "competitions": [{"wasSuspended": suspended, "status": {
                "type": {"name": name, "state": "post", "completed": True}}}]} for ident, (name, suspended) in ids.items()]}
        else:
            data = {"gameInfo": {"officials": officials}, "keyEvents": [{"type": {"text": "Yellow Card"}}]}
        return SimpleNamespace(json=lambda: data, raise_for_status=lambda: None)

    upcoming, ledger = scan_europe_leagues(["2026-12-16"], leagues=("eng.1",), session=SimpleNamespace(get=reply))
    assert not upcoming and ledger["seen_event_ids"] == ["1"]
    assert ledger["referees"]["Main Judge"]["yellow"] == 1


def test_clubelo_canonical_key_and_understat_escaped_apostrophe():
    fresh = parse_clubelo_csv("Club,Elo\nRams Basaksehir,1700\nArsenal de Sarandi,1600\n")
    merged = merge_clubelo_fallback({"ratings": {"bueyueksehir": 1666.0, "arsenal": 1900.0}}, fresh, "2026-12-16")
    assert merged["ratings"] == {"arsenal": 1900, "bueyueksehir": 1700, "arsenal sarandi": 1600}
    from_html = parse_understat_teams_html(r"""var teamsData = JSON.parse('{"one":{"title":"Équipe d\'Ouest","history":[{"scored":1,"missed":0,"xG":1.1,"xGA":0.4}]}}');""", "EPL")
    assert from_html[0]["team"] == "Équipe d'Ouest"
