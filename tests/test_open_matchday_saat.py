from quantfoot.data.open_matchday import fixture_kickoff_utc, parse_fixtures_csv


def test_fikstur_saati_sabit_utc_arti_bir():
    # Kaynağın kendi odds_fixtures kickoff_utc'siyle doğrulandı: 21:00 → 20:00Z (Chelsea–Aston Villa, 21 Ara 2026).
    assert fixture_kickoff_utc("2026-12-21", "21:00") == "2026-12-21T20:00:00Z"
    assert fixture_kickoff_utc("2026-08-22", "15:00") == "2026-08-22T14:00:00Z"  # yazın da aynı sabit fark
    assert fixture_kickoff_utc("2027-01-01", "00:30") == "2026-12-31T23:30:00Z"  # gün geriye geçer
    assert fixture_kickoff_utc("2026-12-21", "") is None
    assert fixture_kickoff_utc("2026-12-21", "TBC") is None
    assert fixture_kickoff_utc("2026-13-40", "12:00") is None
    [fx] = parse_fixtures_csv("gw,date,time,home,away\n16,2026-12-19,13:30,Brentford,Newcastle\n")
    assert (fx.time, fx.kickoff_utc) == ("13:30", "2026-12-19T12:30:00Z")
