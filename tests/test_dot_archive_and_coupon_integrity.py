"""Archive and pre-publication regressions verified after the first repair."""
import json

import pandas as pd
import pytest


def _archive(tmp_path):
    p = tmp_path / "matches.csv.gz"
    rows = [
        ("2004-08-14", "2004/05", "england/1-premierleague", "A", "B", 4, 0, 4, 0, "FT", "", "openfootball"),
        ("2004-08-15", "2004/05", "england/1-premierleague", "C", "D", 0, 0, 0, 0, "FT", "", "openfootball"),
        ("2025-04-04", "2024/25", "test/league", "E", "F [awarded]", 3, 0, 1, 0, "FT", "", "openfootball"),
        ("2025-04-05", "2024/25", "test/league", "G", "H", 2, 1, 1, 0, "AET", "", "openfootball"),
        ("2025-04-06", "2024/25", "test/league", "I", "J", 1, 1, 2, 0, "FT", "", "openfootball"),
        ("2025-04-31", "2024/25", "test/league", "K", "L", 1, 1, 0, 0, "FT", "", "openfootball"),
        ("2025-04-07", "2024/25", "test/league", "M", "N", 2, 1, 1, 0, "FT", "", "openfootball"),
        ("2025-04-07", "2024/25", "test/league", "M", "N", 2, 1, 1, 0, "FT", "", "openfootball"),
        ("2025-04-08", "2024/25", "test/league", "O", "P", 2, 1, 1, 0, "FT", "", "openfootball"),
        ("2025-04-08", "2024/25", "test/league", "O", "P", 1, 2, 1, 0, "FT", "", "openfootball"),
    ]
    pd.DataFrame(rows, columns=("tarih sezon yarisma ev dep hg ag iy_ev iy_dep durum ham_skor kaynak").split()).to_csv(p, index=False)
    return p


def test_archive_half_rate_reader_drops_untrusted_score_and_conflicts(tmp_path, monkeypatch):
    import arsiv_yari_oranlari as rates
    monkeypatch.setattr(rates, "CODES", {"sample": (("england/1-premierleague", "test/league"), "Test")})
    actual = rates.load(_archive(tmp_path))
    assert set(actual.ev) == {"C", "M"} and len(actual) == 2


def test_archive_fill_cannot_import_bad_half_times(tmp_path, monkeypatch):
    import mac_detay_doldur as md
    monkeypatch.setattr(md, "ARSIV", _archive(tmp_path))
    rows = md.load_source("arsiv", None, {"england/1-premierleague": "E0", "test/league": "XX"})
    assert [r["h"] for r in rows] == ["C", "M"]


def test_source_parser_rejects_administrative_score_as_normal_match():
    from quantfoot.data.arsiv import parse_football_txt, espn_rows
    rows = parse_football_txt("= 2024/25\n[2025-05-19]\nAAAA v BBBB  3-0 [awarded]\nCCCC v DDDD  1-0 (0-0)")
    assert [r["ev"] for r in rows] == ["CCCC"]
    common = dict(l="1", s="2025-premier", d="2025-05-19", h="A", a="B", hg=2, ag=1)
    es = espn_rows([dict(common, st="HT"), dict(common, st="FT")])
    assert [r["durum"] for r in es] == ["FT"]


def test_espn_result_import_does_not_promote_live_or_et_to_90(tmp_path):
    import arsiv_guncelle as ag
    p = tmp_path / "espn.jsonl"
    row = dict(l="eng.1", d="2025-01-01", h="A", a="B", hg=2, ag=1)
    p.write_text("\n".join(json.dumps(dict(row, st=s)) for s in ["FT", "HT", "AET", "PEN", "Cancel"]))
    assert list(ag._espn_rows_from_recent(p, {"espn/eng.1"}).durum) == ["FT"]


def test_hole_filler_uses_teams_not_only_score(tmp_path):
    import arsiv_delik_doldur as fill
    base = pd.DataFrame([dict(Division="G1", MatchDate="2025-05-01", HomeTeam="Asteras",
                              AwayTeam="Panathinaikos", FTHome=1, FTAway=0)])
    text = ("Div,Date,HomeTeam,AwayTeam,FTHG,FTAG\n"
            "G1,01/05/2025,Asteras,Panathinaikos,1,0\n"
            "G1,01/05/2025,PAOK,AEK,1,0\n")
    files = [tmp_path / f"f{i}.csv" for i in range(2)]
    for f in files:
        f.write_text(text)
    assert list(fill.missing_rows(base, files).HomeTeam) == ["PAOK"]


@pytest.mark.parametrize("name", ["TÜRKİYE KADINLAR LİGİ", "Türkiye Kadınlar Ligi"])
def test_turkish_womens_competition_does_not_slip_past_filter(name):
    from quantfoot.strategy.coupon_builder import is_uncalibrated_competition
    assert is_uncalibrated_competition(name)


def test_risk_filter_rejects_a_diagnosed_trap_even_if_all_other_limits_pass():
    from types import SimpleNamespace
    from nesine_kupon import filter_pools_for_mode
    policy = SimpleNamespace(name="risk", max_leg_odds=2.10, sharp_only=False)
    leg = dict(name="MS 1", odds=1.70, p=.82, p_low=.74, diagnosis_ok=False)
    assert filter_pools_for_mode([[leg]], policy) == []
    assert filter_pools_for_mode([[dict(leg, diagnosis_ok=True)]], policy)


def test_banko_csv_uses_supplied_league_for_policy():
    from ai_cikti_dogrula import audit_coupon_rows
    legs = [dict(kupon="kupon_X", kupon_no="1", nesine_kodu=str(i), secim_adi="3.5 Alt",
                 mac=f"Match {i}", nesine_oran="1.45", olasilik=".83",
                 lig="Portekiz Liga Portugal", fiyat_kaynagi="Pinnacle") for i in range(2)]
    issues = audit_coupon_rows(legs)[0]["ihlaller"]
    assert any("P1" in issue and "kapalı" in issue for issue in issues)


def test_archive_csv_ingestion_ignores_non_playable_prices_but_keeps_handicap_line():
    import arsiv_guncelle as ag
    raw = pd.DataFrame([{"OddHome": 1.0, "Under25": -.25, "Over25": 1.7,
                         "PSCHome": float("inf"), "HandiSize": -.25, "HandiHome": 0.0}])
    row = ag._numeric(raw).iloc[0]
    assert pd.isna(row.OddHome) and pd.isna(row.Under25) and pd.isna(row.PSCHome) and pd.isna(row.HandiHome)
    assert row.HandiSize == -.25 and row.Over25 == 1.7


def test_current_model_csv_contains_no_unplayable_prices():
    import arsiv_guncelle as ag
    df = pd.read_csv(ag.ARCHIVE, usecols=list(ag.ODDS_COLS), low_memory=False)
    odds = df.stack().dropna()
    assert (odds > 1).all() and (odds < float("inf")).all()
