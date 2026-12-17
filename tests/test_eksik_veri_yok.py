"""Denetim Y27: eksik listesi gelmeyen maç NORMAL değil VERI_YOK sayılır, rapor veri durumunu söyler."""

from __future__ import annotations

import importlib.util
from pathlib import Path

from quantfoot.data.avrupa_eksik_hakem import classify_card_and_injury_signal, extract_official_and_injuries

ROOT = Path(__file__).resolve().parents[1]


def _script():
    spec = importlib.util.spec_from_file_location("avrupa_eksik_hakem_cli", ROOT / "scripts" / "avrupa_eksik_hakem.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_summary_without_injury_blocks_is_unknown_not_normal():
    info = extract_official_and_injuries({"gameInfo": {}})
    assert info["injuries_reported"] is False
    sig = classify_card_and_injury_signal(None, info["injuries"], injuries_reported=info["injuries_reported"])
    assert sig["injury_signal"] == "VERI_YOK"
    assert sig["card_signal"] == "VERI_YOK"


def test_reported_empty_team_lists_are_normal():
    summary = {"injuries": [{"team": {"displayName": "A"}, "injuries": []},
                            {"team": {"displayName": "B"}, "injuries": []}]}
    info = extract_official_and_injuries(summary)
    assert info["injuries_reported"] is True and info["injuries"] == {}
    sig = classify_card_and_injury_signal(None, info["injuries"], injuries_reported=True)
    assert sig["injury_signal"] == "NORMAL"


def test_default_without_flag_treats_empty_as_unknown_and_lists_as_data():
    assert classify_card_and_injury_signal(None, {})["injury_signal"] == "VERI_YOK"
    two = {"A": [{"player": "x"}, {"player": "y"}]}
    assert classify_card_and_injury_signal(None, two)["injury_signal"] == "DIKKAT"


def test_report_states_data_status_and_warns_when_source_is_empty():
    cli = _script()
    rows = [{"name": "A - B", "league": "eng.1", "referee": None, "injuries_reported": False,
             "signals": {"card_signal": "VERI_YOK", "injury_signal": "VERI_YOK"}}]
    durum = cli.veri_durumu(rows, {"referees": {}, "seen_event_ids": []})
    assert durum == {"mac": 1, "hakemi_bilinen": 0, "eksik_verisi_olan": 0, "defterdeki_hakem": 0, "defterdeki_mac": 0}
    md = cli._render_md(rows, durum)
    assert "hakemi bilinen `0/1`" in md and "VERI_YOK" in md and "Uyarı" in md
