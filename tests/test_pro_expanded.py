from datetime import datetime, timedelta, timezone
import pytest

from quantfoot.evaluation import ileri_kayit as ik
from quantfoot.evaluation import pro_expanded as px

NOW = datetime(2026, 12, 12, 20, tzinfo=timezone.utc)
KO = NOW + timedelta(hours=2)

def fixture(tmp_path):
    root = tmp_path / "odds"
    path = root / "new_leagues" / "USA.csv"
    path.parent.mkdir(parents=True)
    head = "Country,League,Season,Date,Time,Home,Away,HG,AG,Res"
    rows = [f"USA,MLS,2026,{i:02d}/12/2026,18:00,North City,South Town,2,1,H" for i in range(1, 11)]
    rows += [
        "USA,MLS,2026,10/12/2026,18:00,North City,South Town,2,1,H",  # duplicate
        "USA,MLS,2026,12/12/2026,18:00,North City,South Town,9,0,H",  # forecast day
        "USA,MLS,2025,11/12/2026,18:00,North City,South Town,9,0,H",  # wrong season
        "USA,MLS Next Pro,2026,11/12/2026,18:00,North City,South Town,9,0,H",  # wrong league
    ]
    path.write_text("\n".join([head, *rows]), encoding="utf-8")
    refs = {"full_utc": ik.iso(NOW - timedelta(hours=1)), "references": [
        {"source": "Betfair Borsası (football-data)", "league": "USA MLS", "home": "North City",
         "away": "South Town", "kickoff_utc": ik.iso(KO), "fetched_utc": ik.iso(NOW - timedelta(hours=1))}
    ]}
    ledger = ik.Ledger(tmp_path / "ledger")
    ledger.append("tahminler", [{"id": "native", "home": "North City", "away": "South Town", "lig": None,
                               "kickoff_utc": ik.iso(KO), "kayit_utc": ik.iso(NOW)}])
    return ledger, root, refs, path

def stub(league, name, season, matches, _profiles, _avgs, batch, **opts):
    assert (league, name, season) == ("USA", "USA MLS", "2026")
    assert len(matches) == 10 and max(m.date.day for m in matches) == 10
    assert all(m.home_xg is None and m.away_xg is None for m in matches)
    assert not opts["use_kapanis"] and opts["market_weight"] == 0
    return {"latest_result_date": "2026-12-10", "fixtures": [
        {"id": f.match_id, "kickoff_utc": f.kickoff_utc,
         "forecast": {"1x2": {"home": .6, "draw": .25, "away": .15}}} for f in batch]}

def test_calendar_history_and_prematch_append_only(tmp_path, monkeypatch):
    ledger, root, refs, _ = fixture(tmp_path)
    monkeypatch.setattr(px, "forecast_from_league_data", stub)
    seen = NOW + timedelta(seconds=2)
    result = px.record(ledger, root, refs, NOW, lambda: seen, "rev")
    assert result["added"] == 1
    [saved] = ledger.read("pro_golge")
    assert saved["id"] == "native" and saved["pro"]["MS 1"] == .6 and saved["kayit_utc"] == ik.iso(seen)
    assert saved["veri_kesimi_utc"] == ik.iso(NOW) and saved["son_egitim_tarihi"] == "2026-12-10"
    assert len(saved["kaynak_sha256"]) == 64 and saved["kaynak_gozlem_utc"] == refs["full_utc"]
    assert ledger.read("pro") == []
    assert px.record(ledger, root, refs, NOW, lambda: seen, "rev")["added"] == 0

@pytest.mark.parametrize("scenario", ["future", "old", "kickoff", "source", "ambiguous", "bad_history"])
def test_unsafe_or_unverifiable_inputs_do_not_record(tmp_path, monkeypatch, scenario):
    ledger, root, refs, path = fixture(tmp_path)
    monkeypatch.setattr(px, "forecast_from_league_data", stub)
    seen = NOW + timedelta(seconds=2)
    if scenario == "future": refs["full_utc"] = ik.iso(NOW + timedelta(minutes=1))
    if scenario == "old": refs["full_utc"] = ik.iso(NOW - timedelta(days=4))
    if scenario == "kickoff": seen = KO
    if scenario == "source": refs["references"][0]["source"] = "unknown"
    if scenario == "ambiguous":
        ledger.append("tahminler", [{**ledger.read("tahminler")[0], "id": "ambiguous"}])
    if scenario == "bad_history":
        path.write_text(path.read_text() + "\nUSA,MLS,2026,04/12/2026,18:00,North City,South Town,5,0,H\n")
    assert px.record(ledger, root, refs, NOW, lambda: seen, "rev")["added"] == 0
    assert ledger.read("pro_golge") == []
