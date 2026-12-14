from ml_goal_event_coverage import minute, validate_events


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
