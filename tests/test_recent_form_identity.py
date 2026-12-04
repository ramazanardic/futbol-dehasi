from quantfoot.data import recent_form as form


def rows(team, scores=(0, 1, 2, 3), start=1):
    return [form._row(f"2026-11-{i:02d}", team, f"Opponent {i}", g, 0, "espn")
            for i, g in enumerate(scores, start)]


def test_recent_form_is_invariant_to_pool_input_order():
    matches = rows("Dundee", (0, 0, 0, 3))
    forward = form.team_form(form.resolve_team("Dundee", form.build_index(matches)),
                             form.build_index(matches), "2026-12-01", last=3)
    inverse_idx = form.build_index(list(reversed(matches)))
    inverse = form.team_form(form.resolve_team("Dundee", inverse_idx), inverse_idx, "2026-12-01", last=3)
    assert forward == inverse
    assert inverse["son"] == "2026-11-04" and inverse["gf"] == 1


def test_dundee_rivals_do_not_share_history_or_fall_back_to_each_other():
    first = rows("Dundee", (1, 1, 1, 1))
    second = rows("Dundee United", (4, 4, 4, 4))
    idx = form.build_index(first + second)
    home = form.resolve_team("Dundee", idx)
    united = form.resolve_team("Dundee Utd", idx)
    assert home != united
    assert form.team_form(home, idx, "2026-12-01")["gf"] == 1
    assert form.team_form(united, idx, "2026-12-01")["gf"] == 4
    assert form.resolve_team("Dundee United", form.build_index(first)) is None


def test_reserve_and_age_group_never_resolve_to_senior_or_another_age():
    idx = form.build_index(rows("Atlas") + rows("Atlas U19"))
    assert form.resolve_team("Jong Atlas", idx) is None
    assert form.resolve_team("Atlas U-21", idx) is None
    assert form.resolve_team("Atlas U-19", idx) != form.resolve_team("Atlas", idx)


def test_ambiguous_candidates_are_not_resolved_by_input_order():
    idx = form.build_index(rows("Springfield East") + rows("Springfield West"))
    assert form.resolve_team("Springfield", idx) is None


def test_adjacent_day_same_score_is_not_proof_of_duplicate_match():
    original = rows("Atlas", (1,))[0]
    clone = {**original, "day":"2026-11-02"}
    assert len(form.dedupe([original, clone])) == 2


def test_conflicting_same_day_scores_are_excluded_not_averaged():
    row = rows("Atlas", (1,))[0]
    conflicting = {**row, "hg": 3, "src": "nesine"}
    assert form.dedupe([row, conflicting]) == []
