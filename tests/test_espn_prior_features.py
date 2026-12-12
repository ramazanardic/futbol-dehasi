from copy import deepcopy

from quantfoot.evaluation.settlement import parse_espn_score_evidence


def game():
    teams = [{"homeAway": s, "team": {"id": str(11+i), "displayName": n}, "score": "0"}
             for i, (s, n) in enumerate((("home", "Alpha"), ("away", "Beta")))]
    def play(i, team, period, kind=70):
        return {"play": {"id": str(i), "team": {"id": str(team)}, "period": {"number": period}, "type": {"id": str(kind)}}}
    player = {"athlete": {"id": "100"}, "starter": True, "stats": [
        {"name": "totalShots", "value": 1.0, "displayValue": "1"},
        {"name": "shotsOnTarget", "value": 2},
        {"name": "totalGoals", "value": True},
        {"name": "goalAssists", "value": 0},
        {"name": "totalPasses", "value": 12, "displayValue": "11"},
    ]}
    return {
        "header": {"id": "99", "competitions": [{"id": "99", "competitors": teams,
                    "status": {"type": {"name": "STATUS_FULL_TIME", "completed": True, "state": "post"}}}]},
        "boxscore": {"teams": [{**r, "statistics": [{"name": "totalShots", "displayValue": "2"}]} for r in teams]},
        "commentary": [play(101, 11, 1), play(102, 11, 2), play(103, 12, 1), play(104, 12, 1),
                       play(104, 12, 1), play(105, 11, 2, 97)],
        "rosters": [{**teams[0], "roster": [player]}],
    }


def test_prior_features_use_real_periods_and_player_field_validation():
    r = parse_espn_score_evidence(game(), "99")
    assert r["completed"] is True
    assert r["prior_performance"] == {
        "shots_by_half": {"iy": [1, 2], "2y": [1, 0]},
        "players": [{"id": "100", "team_id": "11", "side": "home", "stats": {"shots": 1, "assists": 0}}],
    }


def test_incomplete_and_conflicting_timeline_does_not_create_zero_shots():
    payload = game()
    payload["commentary"] = payload["commentary"][:3]
    assert "shots_by_half" not in parse_espn_score_evidence(payload, "99")["prior_performance"]
    payload = game()
    conflict = deepcopy(payload["commentary"][3])
    conflict["play"]["period"]["number"] = 2
    payload["commentary"].append(conflict)
    assert "shots_by_half" not in parse_espn_score_evidence(payload, "99")["prior_performance"]


def test_no_player_stats_for_wrong_fixture_or_nonregulation():
    payload = game()
    assert "prior_performance" not in parse_espn_score_evidence(payload, "98")
    state = payload["header"]["competitions"][0]["status"]["type"]
    for name in ("STATUS_SCHEDULED", "STATUS_FINAL_AET", "STATUS_FINAL_PEN"):
        state["name"] = name
        assert "prior_performance" not in parse_espn_score_evidence(payload, "99")
