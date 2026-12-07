import datetime as dt
import json
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import bahis_aileleri as ba
import gunluk_analiz as ga
import nesine_global as ng
from quantfoot.data.nesine import NesineEvent
from quantfoot.evaluation.research_binding import match_basis


def _selection(name, key="a", p=.70, odds=1.40):
    return dict(key=key, name=name, market="Pazar", selection=name, fair_prob=p, direct=True,
                odds=odds, ev=p * odds - 1)


def test_all_rejected_selections_stay_rejected_even_when_no_alternative():
    m = dict(status="fiyatlandı", league="İngiltere Premier Lig", reference="Pinnacle",
             mu_home=1.5, mu_away=.9, selections=[_selection("KG Var")])
    assert ga.best_pick(m)[0] is None
    assert ba.top_five(m, {}) == []


def test_family_table_uses_exact_offer_and_separates_named_markets():
    wrong = _selection("Korner 8.5 Üst")
    score = _selection("İY Skor 0-0 & Skor 1-0", key="s")
    combo = _selection("İY KG Var & 2Y KG Yok", key="h")
    m = dict(selections=[wrong, score, combo], offered_selections=[
        _selection("MS 1"), score, combo])
    table = {row["family"]: row for row in ba.family_table(m)}
    assert len(ba.NAMED_FAMILIES) == 21
    assert "Korner" not in table
    assert table["Maç Sonucu"]["other"][0]["p"] is None
    assert table["Doğru Skor"]["suitable"][0]["name"] == score["name"]
    assert table["Yarı KG"]["suitable"][0]["name"] == combo["name"]
    assert ba.best_families(list(table.values())) == []  # no club history, not 'en uygun'


def _match():
    now = dt.datetime.now(ng.TSI)
    ko = now + dt.timedelta(hours=3)
    return dict(code=19, home="North", away="South", league="L", status="fiyatlandı",
                kickoff_iso=ko.isoformat(), kickoff=ko.strftime("%Y-%m-%d %H:%M"),
                selections=[_selection("MS 1")])


def test_family_report_never_reuses_wrong_fixture_or_overwrites_concurrent_notes(tmp_path, monkeypatch):
    date = "2026-12-04"
    out = tmp_path / date
    out.mkdir()
    m = _match()
    old = dict(code=19, match="North - Other", analiz_parmak_izi="other", games={"home": ["old"]})
    (out / "nesine_global.json").write_text(json.dumps({"matches": [m]}), encoding="utf-8")
    deep = out / "derin_tahminler.json"
    deep.write_text(json.dumps([old]), encoding="utf-8")
    monkeypatch.setattr(ba.dr, "AREA", tmp_path)
    new = dict(code=19, match="North - South", analiz_parmak_izi=match_basis(m), note="keep")
    def games(checked, row):
        assert row["match"] == new["match"] and "games" not in row
        deep.write_text(json.dumps([new]), encoding="utf-8")  # concurrent research publishes this match
        return None, False
    monkeypatch.setattr(ba, "games_for", games)
    result = ba.build_day(date).read_text(encoding="utf-8")
    assert "North - South" in result and "North - Other" not in result
    assert "Eşlenmiş açık teklifi olmayan aileler" in result
    records = json.loads(deep.read_text(encoding="utf-8"))
    assert records[0]["note"] == "keep" and records[0]["families"]


def test_daily_scores_come_from_current_bulletin_not_code_only_archive(tmp_path, monkeypatch):
    date = "2026-12-04"
    out = tmp_path / date
    out.mkdir()
    m = dict(_match(), reference="Pinnacle", ref_fetched_utc=dt.datetime.now(ng.TSI).isoformat(), score_dist={"ft": {"1-1": .18}, "htft": {"0/0": .23}},
             price_tier="keskin", fair_1x2=[.35,.40,.25], mu_home=1.0, mu_away=1.0)
    (out / "nesine_global.json").write_text(json.dumps({"generated_at": "2026-12-04T10:00:00+03:00","matches": [m]}), encoding="utf-8")
    (out / ng.PREDICTIONS_FILE).write_text(json.dumps({"19":{"dist": {"ft":{"9-9":.33}}}}), encoding="utf-8")
    (tmp_path / "work").mkdir()
    monkeypatch.setattr(ga, "DAILY", tmp_path)
    monkeypatch.setattr(sys, "argv", ["gunluk_analiz.py", "--tarih", date])
    ga.main()
    text = (out / "gunluk_analiz.md").read_text(encoding="utf-8")
    assert "1-1 %18 (kısmi dağılım)" in text and "9-9" not in text
    assert "1-1 %100" not in text


@pytest.mark.parametrize("home,away,other", [
    ("Chelsea", "Arsenal", "Bristol City"),
    ("Chelsea", "Leeds", "Newcastle"),
    ("Austin FC", "Los Angeles FC", "Los Angeles Galaxy"),
])
def test_kickoff_and_one_matching_side_are_not_fixture_identity(home, away, other):
    ko = dt.datetime(2026, 12, 4, 12, tzinfo=dt.timezone.utc)
    e = NesineEvent(1, home, away, ko, 1)
    bad = {"home": home, "away": other, "kickoff": ko}
    correct = dict(bad, away=away)
    assert ng._match(e, [bad])[0] is None
    assert ng._match(e, [correct, bad])[0] is correct


def test_live_both_half_totals_read_verified_line_from_display_caption():
    from quantfoot.data.nesine import translate, load_market_definitions
    from quantfoot.evaluation.settlement import settle_selection
    defs = load_market_definitions()
    selection = translate(528, 1, 0.0, defs, market_name="İki Yarı da 1,5 Alt")
    assert selection == ("İY 1.5 Alt & 2Y 1.5 Alt", False)
    assert translate(528, 2, 0.0, defs, market_name="İki Yarı da 1,5 Alt") == (selection[0], True)
    assert settle_selection(selection[0], (1, 0), (1, 1)) is True
    assert settle_selection(selection[0], (1, 1), (1, 1)) is False
    assert translate(528, 1, 2.5, defs, market_name="İki Yarı da 1,5 Alt") is None
    assert translate(528, 1, 0.0, defs, market_name="İki Yarı da 1,5 Üst") is None
    assert translate(529, 1, 0.0, defs, market_name="İki Yarı da 1,5 Üst") == ("İY 1.5 Üst & 2Y 1.5 Üst", False)


def test_daily_pipeline_explicitly_renders_all_fixture_report():
    import gunluk_tahmin
    bulten = gunluk_tahmin.step_commands("2026-12-04", [2.5])["bulten"]
    assert "--tum-istatistikler" in bulten[0]
    assert Path(bulten[1][1]).name == "gunluk_analiz.py"


def test_nesine_only_families_show_probabilities_but_never_become_recommendations():
    s = _selection("MS 1")
    m = dict(status="düşük güven — global fiyat yok, Nesine oranından (kupona alınmaz)", price_tier="dusuk_guven",
             selections=[s], offered_selections=[s])
    f = ba.family_table(m)
    assert f[0]["suitable"] == [] and f[0]["other"][0]["p"] == s["fair_prob"]
    assert f[0]["other"][0]["research_only"] and ba.best_families(f) == [] and ba.top_five(m) == []
