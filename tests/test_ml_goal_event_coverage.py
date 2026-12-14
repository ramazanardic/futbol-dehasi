from ml_goal_event_coverage import minute, validate_events, reconcile_events


def event(t="45+2", side="A", half="1"):
    return {"dakika": t, "gol_takim": side, "ilk_yari": half, "hg": "1", "ag": "0",
            "oyuncu": "Player", "asist": ""}


def test_minute_preserves_stoppage_and_rejects_extra_time():
    assert minute("45+2") == (45, 2)
    assert minute("90+8") == (90, 8)
    assert minute("91") is None
    assert minute("20+1") is None
    assert minute("unknown") is None


def test_event_reconciliation():
    assert validate_events([event()], (1, 0), (1, 0), "A", "B")[0] == "verified_event_sequence"
    assert validate_events([event(side="B")], (1, 0), (1, 0), "A", "B")[0] == "score_reconciliation_failed"
    assert validate_events([event(half="0")], (1, 0), (1, 0), "A", "B")[0] == "half_flag_mismatch"
    assert validate_events([], (1, 0), (1, 0), "A", "B")[0] == "event_count_mismatch"
    assert validate_events([], (0, 0), (0, 0), "A", "B")[0] == "verified_no_goal"


def source(name, **kwargs):
    return dict(event(**kwargs), yarisma=name, ev="A", dep="B")


def test_two_sources_agree_on_timing_but_not_player_identity():
    a = source("a")
    b = dict(source("b"), oyuncu="Other")
    status, seq = reconcile_events([a, b], (1, 0), (1, 0), "A", "B")
    assert status == "reconciled_timing_only"
    assert seq == [((45, 2), 0, "", "")]


def test_conflicting_complete_source_is_rejected():
    a, b = source("a"), source("b", t="44")
    assert reconcile_events([a, b], (1, 0), (1, 0), "A", "B")[0] == "conflicting_event_identity"


def test_partial_sources_never_construct_unverified_sequence():
    a = dict(source("a"), hg="2")
    b = dict(source("b", t="43"), hg="2")
    assert reconcile_events([a, b], (2, 0), (2, 0), "A", "B")[0] == "no_complete_event_identity"


def test_partial_corroboration_and_same_minute_multiplicity():
    a = dict(source("a"), hg="2")
    b = dict(a, oyuncu="Other")
    partial = dict(source("b"), hg="2")
    status, seq = reconcile_events([a, b, partial], (2, 0), (2, 0), "A", "B")
    assert status == "reconciled_timing_only"
    assert len(seq) == 2
