import json

import pytest

from test_coupon_publish_integrity import _book, source


def test_archived_string_code_cannot_repeat_current_numeric_leg(source):
    nk, _, _ = source
    candidate = {"code": 42, "key": "main-1", "name": "MS 1"}
    previous = {**candidate, "code": "42"}
    assert nk.drop_conflicts([[candidate]], [previous]) == []


def test_risk_final_guard_enforces_batch_exposure_for_distinct_selections(source):
    nk, _, _ = source
    legs = [{"code": i, "name": "MS 1", "match": f"A{i} - B{i}", "odds": 1.51, "reference": "Pinnacle",
             "direct": True, "offered": True, "p": .68, "league": "İngiltere Premier Lig"} for i in (1, 2, 3)]
    overlapping = [{**legs[0], "code": "1", "name": "3.5 Alt", "p": .78},
                   {**legs[1], "code": 4}, {**legs[2], "code": 5}]
    coupons = [{"legs": group, "nesine_odds": 3.44, "probability": .31} for group in (legs, overlapping)]
    kept, notes = nk.apply_mode_guard(coupons, "risk")
    assert len(kept) == 1
    assert notes and "açık kuponda" in notes[0]


def test_high_odds_cli_can_build_a_guard_approved_below_point_six_selection(source, monkeypatch):
    nk, rows, area = source
    for row in rows:
        row["selections"][0].update(name="İY/MS 1/1", market="İlk Yarı / Maç Sonucu", selection="1/1",
                                    odds=3.6, fair_prob=.30, ev=.08)
    monkeypatch.setattr(nk, "read_bulletin_odds", lambda: (_book(nk, rows), {}))
    saved = nk.main(["--hedef", "3.5", "--adet", "1", "--mod", "yuksek_oran"])
    assert saved is not None and saved.is_relative_to(area)
    assert json.loads(saved.read_text())["coupons"][0]["legs"][0]["p"] == pytest.approx(.30)
    assert nk.main(["--hedef", "3.5", "--adet", "1", "--mod", "yuksek_oran", "--min-olasilik", ".60"]) is None


def test_research_only_switch_cannot_enter_live_builder(source, monkeypatch, capsys):
    nk, _, _ = source
    def never(*args, **kwargs):
        pytest.fail("research-only switch reached publication pipeline")
    monkeypatch.setattr(nk, "analyze_day", never)
    with pytest.raises(SystemExit, match="2"):
        nk.main(["--hedef", "3.5", "--mod", "risk", "--model-bacak", "--aile-ev-kapali"])
    assert "araştırma" in capsys.readouterr().err
