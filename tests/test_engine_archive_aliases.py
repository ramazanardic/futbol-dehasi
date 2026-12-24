from datetime import date

import pandas as pd
import pytest

from quantfoot.data import engine_archive as archive


@pytest.mark.parametrize(("league", "code", "home", "away", "official_home", "official_away"), [
    ("Japonya J Ligi", "JAP", "Kashima", "Machida Zelvia", "Kashima Antlers", "Machida"),
    ("Japonya J Ligi", "JAP", "Gamba Osaka", "Kashiwa", "Gamba Osaka", "Kashiwa Reysol"),
    ("Endonezya 1. Lig", "IDN", "Persija Jakarta", "Madura Utd", "Persija", "Madura United FC"),
    ("Vietnam V-Ligi", "odc/vietnam", "Song Lam", "SHB Da Nang", "Song Lam Nghe An", "Đà Nẵng"),
    ("İskoçya Championship", "SC1", "Dunfermline", "G. Morton", "Dunfermline", "Morton"),
    ("İskoçya 2. Lig", "SC3", "Spartans Edinburgh", "Dumbarton", "Spartans", "Dumbarton"),
    ("Güney Afrika Premier Lig", "espn/rsa.1", "Durban City 2024", "Marumo Gallants", "Durban City", "Marumo Gallants"),
])
def test_official_alias_resolves_inside_its_own_competition(league, code, home, away, official_home, official_away):
    today = date(2026, 12, 15)
    rows = [(pd.Timestamp(date(2026, 12, day)), code, official_home, official_away, 1, 0) for day in range(8, 12)]
    data = pd.DataFrame(rows, columns=archive.FIELDS)
    fixture = {"league": league, "home": home, "away": away}
    pair, error = archive.resolve(fixture, {code: data})
    assert error is None and pair == (code, official_home, official_away)
    assert archive.estimate(data, official_home, official_away, today)
    assert archive.resolve(fixture, {code: data.iloc[:3]}) == (None, "dort_mac_yok")
    assert archive.resolve(fixture, {"unrelated": data}) == (None, "lig_yok")


def test_multi_source_scores_count_a_fixture_once_and_quarantine_conflicts():
    league = "Türkiye 1. Lig"
    one, two, _ = archive.LEAGUES[league]
    left = pd.DataFrame([(pd.Timestamp(2026, 10, d), one, "Alpha", "Beta", 2, 1) for d in (1, 8, 15, 22)],
                        columns=archive.FIELDS)
    right = left.copy().assign(Division=two)
    right.loc[3, "FTHome"] = 3
    groups = {one: left, two: right}
    assert archive.resolve({"league": league, "home": "Alpha", "away": "Beta"}, groups) == (None, "dort_mac_yok")
    combined = groups["|".join(archive.LEAGUES[league])]
    assert combined.MatchDate.dt.day.tolist() == [1, 8, 15]
    # The source records remain available for a later source-specific review.
    assert len(groups[one]) == len(groups[two]) == 4


def test_archive_keeps_timed_evidence_but_not_legacy_same_utc_day(tmp_path, monkeypatch):
    from datetime import datetime, timezone

    now = datetime(2026, 12, 15, 22, tzinfo=timezone.utc)
    report_day = date(2026, 12, 16)
    data = pd.DataFrame([
        ("2026-12-14", "E0", "Alpha", "Beta", 1, 0),
        ("2026-12-15", "E0", "Alpha", "Beta", 2, 0),
    ], columns=archive.FIELDS)
    data.to_csv(tmp_path / "matches.csv", index=False)
    checked = pd.DataFrame([("2026-12-15", "E0", "Gamma", "Delta", 1, 0)], columns=archive.FIELDS)
    monkeypatch.setattr(archive, "_VERIFIED_ARCHIVES", [object()])
    monkeypatch.setattr(archive, "_verified_sample", lambda *args: checked)
    assert list(archive.history(tmp_path, report_day, now)["E0"].FTHome) == [1, 1]
    assert list(archive.history(tmp_path, report_day, now)["E0"].HomeTeam) == ["Alpha", "Gamma"]


def _rows(rows):
    import pandas as pd

    df = pd.DataFrame(rows, columns=["MatchDate", "Division", "HomeTeam", "AwayTeam", "FTHome", "FTAway"])
    df["MatchDate"] = pd.to_datetime(df.MatchDate)
    return df


def test_sources_with_different_spellings_merge_into_one_history():
    """17 Ara 2026: aynı maç iki kaynaktan farklı adla geldi; maç iki kez sayıldı, kulübün geçmişi ikiye bölündü."""
    from quantfoot.data import engine_archive as ea

    opp = ["Aue", "Ulm", "Essen", "Verl", "Ingolstadt"]
    a = _rows([(f"2025-08-{d + 1:02d}", "A", "Munich 1860", o, 1, 0) for d, o in enumerate(opp)])
    b = _rows([(f"2025-08-{d + 1:02d}", "B", "TSV 1860 München", o, 1, 0) for d, o in enumerate(opp)])
    # Names that do not look alike need overwhelming fixture evidence: three shared games are not enough.
    few = ea._canonical_parts([a.head(3), b.head(3)])
    assert "TSV 1860 München" in set(few[1].HomeTeam)
    out = ea._canonical_parts([a, b])
    assert set(out[1].HomeTeam) == {"Munich 1860"}
    # A look-alike spelling needs only two shared games.
    c = _rows([(f"2025-08-{d + 1:02d}", "C", "Crewe Alexandra", o, 1, 0) for d, o in enumerate(opp[:2])])
    d = _rows([(f"2025-08-{d + 1:02d}", "D", "Crewe", o, 1, 0) for d, o in enumerate(opp[:2])])
    assert set(ea._canonical_parts([c, d])[1].HomeTeam) == {"Crewe Alexandra"}


def test_coincidental_same_score_does_not_merge_two_clubs():
    """Aynı gün aynı skorla biten iki farklı maç (diğer taraf da farklı) eşleme oyu vermez."""
    from quantfoot.data import engine_archive as ea

    a = _rows([(f"2025-08-{d:02d}", "A", "Barcelona B", f"X{d}", 1, 0) for d in range(1, 9)])
    b = _rows([(f"2025-08-{d:02d}", "B", "Granada CF B", f"Y{d}", 1, 0) for d in range(1, 9)])
    out = ea._canonical_parts([a, b])
    assert "Granada CF B" in set(out[1].HomeTeam)


def test_squads_never_merge_by_normalised_name():
    from quantfoot.data import engine_archive as ea

    a = _rows([("2025-08-01", "A", "Barcelona B", "Verona U19", 1, 0)])
    b = _rows([("2025-09-01", "B", "Barcelona", "Verona U20", 1, 0), ("2025-09-08", "B", "Cádiz CF", "Cádiz", 0, 0)])
    pool = ea._canonical_parts([a, b])
    assert {"Barcelona", "Verona U20"} <= set(pool[1].HomeTeam) | set(pool[1].AwayTeam)


def test_identify_accepts_a_clear_whole_token_short_name_only():
    from quantfoot.data import engine_archive as ea

    assert ea.identify("Crewe Alexandra", {"Crewe", "Crawley Town", "Salford"}, "E3") == "Crewe"
    assert ea.identify("Manchester", {"Manchester City", "Manchester United"}, "E0") is None


@pytest.mark.parametrize("ad,havuz,lig,beklenen", [
    ("Yokohama M.", {"Yokohama FC", "Yokohama F. Marinos"}, "JAP", "Yokohama F. Marinos"),
    ("Yokohama M.", {"Yokohama FC", "Vissel Kobe"}, "fc/japan2", "Yokohama FC"),
    ("Seoul E Land", {"Seoul", "Ulsan HD"}, "fc/korea1", None),
    ("Tochigi City", {"Tochigi SC", "Toyama"}, "fc/japan2", None),
    ("Hong Kong Rangers", {"Hong Kong", "Kitchee"}, "odc/hong-kong", None),
    ("Clyde Bank", {"Clyde", "Elgin"}, "SC3", None),
    ("A. Aachen", {"Alemannia Aachen", "Verl"}, "fc/germany3", "Alemannia Aachen"),
    ("S. Trnava", {"Spartak Trnava", "Slovan Bratislava"}, "wiki/slovakya", "Spartak Trnava"),
    ("R. Sociedad", {"Real Sociedad C", "Real Oviedo"}, "x", None),
    ("Rangers", {"FC Rànger's", "FC Ordino"}, "odc/andorra", "FC Rànger's"),
])
def test_identify_baska_kulube_baglamaz(ad, havuz, lig, beklenen):
    from quantfoot.data import engine_archive as ea

    assert ea.identify(ad, havuz, lig) == beklenen


def test_lig_kodlari_dogru_kademeye_bagli():
    from quantfoot.data import engine_archive as ea

    assert "wiki/ispanya3" in ea.LEAGUES["İspanya Primera RFEF"]
    assert "wiki/ispanya4" in ea.LEAGUES["İspanya Segunda RFEF"]
    assert "İspanya 3. Federasyon" not in ea.LEAGUES and "İngiltere FA Trophy Kupası" not in ea.LEAGUES


def test_espn_sonuclari_yalniz_yeni_ve_90_dakikalik(tmp_path):
    from quantfoot.data import engine_archive as ea

    (tmp_path / "arsiv").mkdir()
    pd.DataFrame([
        ("2026-12-19", "ned.2", "Roda", "Jong Ajax", 2, 1, None),       # ana arşivde yok -> gelir
        ("2026-12-10", "ned.2", "MVV", "Roda", 0, 0, None),              # ana arşivde bir gün farkla var
        ("2026-12-17", "esp.copa_del_rey", "Cadiz", "Gijon", 2, 4, None),  # uzatma olabilir, durumu bilinmiyor
        ("2026-12-17", "esp.copa_del_rey", "Eibar", "Getafe", 0, 1, "FT"),
        ("2026-12-17", "esp.copa_del_rey", "Elche", "Betis", 1, 2, "AET"),
    ], columns=["tarih", "lig_kodu", "ev", "dep", "ev_gol", "dep_gol", "bitis"]).to_csv(
        tmp_path / "arsiv" / "espn_istatistik.csv.gz", index=False)
    var = pd.DataFrame([("2026-12-11", "espn/ned.2", "MVV", "Roda", 0, 0)], columns=ea.FIELDS)
    q = ea._espn_sonuclari(tmp_path, {"espn/ned.2", "espn/esp.copa_del_rey"}, "2023-01-01", var)
    assert sorted(q.HomeTeam) == ["Eibar", "Roda"]
