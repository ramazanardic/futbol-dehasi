import datetime as dt

import pytest

from quantfoot.evaluation.goal_triplet import freeze_goals, goal_scorecard
from test_matchday_triplet import CAPTURE, KO, NOW, REV, archive, final, match
from quantfoot.evaluation.matchday_triplet import History


def sample(family="ft_btts", **overrides):
    labels = ("KG Var", "KG Yok") if family == "ft_btts" else ("2.5 Üst", "2.5 Alt")
    current = match(derivatives_priced=True, selections=[{"name": name, "fair_prob": p,
                    "reference_members": [{"at": CAPTURE.isoformat()}]} for name, p in zip(labels, [.65, .35])])
    quote = {**match(), "market": family, "source": "Smarkets (borsa)", "origin": "direct_two_way",
             "odds": [2., 2.], "quote_at": CAPTURE.isoformat(), "captured_at": CAPTURE.isoformat(), **overrides}
    return current, quote


def capture(m, quotes):
    return freeze_goals([m], quotes, History(archive()), now=NOW, generated=CAPTURE, revision=REV)


@pytest.mark.parametrize("scope", ["ft_ou_2_5", "ft_btts"])
def test_separate_three_way_goal_scorecards_and_odds_free_baseline(scope):
    m, q = sample(scope)
    r, = capture(m, [q])["records"]
    r2, = capture(m, [{**q, "odds": [1.6, 2.45]}])["records"]
    assert r["p"]["independent_football"] == r2["p"]["independent_football"]
    assert r["p"]["sharp_market"] == .5
    card = goal_scorecard([r,r], [final()])["markets"][scope]
    assert card["scored"] == 1 and card["metrics"]["current_model"]["brier"] == pytest.approx(.35**2)
    assert goal_scorecard([r], [final(away="Wrong")])["markets"][scope]["scored"] == 0
    assert goal_scorecard([r], [final(), final(ft90=[0, 0])])["markets"][scope]["counts"]["conflict"] == 1


@pytest.mark.parametrize("override", [
    {"source": "Nesine"}, {"origin": "derived_from_1x2"}, {"away": "Wrong"},
    {"odds": [2.]}, {"quote_at": (NOW-dt.timedelta(minutes=16)).isoformat()},
    {"kickoff_iso": (KO+dt.timedelta(minutes=1)).isoformat()},
])
def test_goal_comparison_without_direct_fresh_identical_fixture_has_no_record(override):
    m,q = sample(**override)
    assert capture(m,[q])["records"] == []
    assert capture(m,[q,q])["records"] == []


def test_no_substitute_from_another_market():
    m,q = sample()
    assert capture(m, [{**q, "market":"ft_ou_2_5"}])["records"] == []
    assert capture(m, [])["records"] == []


def test_cli_uses_goal_packet_reader(tmp_path, capsys):
    import json
    from mac_onu_uc_karsilastirma import _exclusive_json, main

    m, q = sample()
    batch = capture(m, [q])
    packet, result = tmp_path / "packet.json", tmp_path / "res.json"
    _exclusive_json(packet, batch)
    result.write_text(json.dumps([final()]))
    main(["olc", "--kayit", str(packet), "--sonuc", str(result)])
    report = json.loads(capsys.readouterr().out)
    assert report["markets"]["ft_btts"]["scored"] == 1
    assert report["markets"]["ft_btts"]["metrics"]["current_model"]["calibration"]["0.6-0.8"]["observed_rate"] == 1
    assert report["markets"]["ft_ou_2_5"]["scored"] == 0
