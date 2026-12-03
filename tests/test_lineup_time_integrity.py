import datetime as dt

from quantfoot.markets.lineup_xg import assess_motivation_risk, compute_team_xg_profiles


def test_date_only_profile_does_not_read_same_day_or_undated_rows():
    date = dt.date(2026, 12, 3)
    known = {"date": "2026-12-02", "home": "A", "away": "B", "home_xg": 0.9, "away_xg": 1.1}
    later = {**known, "date": "2026-12-03", "home_xg": 4.5}
    unknown = {**known, "date": "?", "away": "C"}
    assert compute_team_xg_profiles([known, later, unknown], as_of=date) == compute_team_xg_profiles([known], as_of=date)


def test_uppercase_turkish_motivation_preserves_title_and_dead_rubber_tokens():
    assert assess_motivation_risk("ŞAMPİYONLUK YARIŞI", "HEDEFSİZ").regime == "one_sided"
    assert assess_motivation_risk("HEDEFSİZ", "ELENDİ").regime == "dead_rubber"
