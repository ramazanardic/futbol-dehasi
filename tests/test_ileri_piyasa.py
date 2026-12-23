from quantfoot.evaluation.ileri_kayit import Ledger, write_reports
from quantfoot.evaluation.ileri_piyasa import summarize


def test_same_snapshot_first_valid_full_market_and_score():
    base = {"id": "a", "kickoff_utc": "2026-12-12T12:00Z",
            "model_fiyat_utc": "2026-12-12T10:00Z", "model_ou25_kullanildi": True,
            "model_ou25_utc": "2026-12-12T10:00Z", "bulten_gozlem_utc": "2026-12-12T10:10Z"}
    p = {"İY 1": 0.7, "İY X": 0.2, "İY 2": 0.1}
    odds = {"İY 1": 4, "İY X": 1.6, "İY 2": 5}
    good = {**base, "kayit_utc": "2026-12-12T10:12Z", "kiyas_utc": "2026-12-12T10:12Z", "motor_p": p, "oranlar": odds}
    pairs = summarize([
        {**good, "motor_p": {"İY 1": 0.95}},  # incomplete snapshot
        {**good, "kayit_utc": "2026-12-12T12:00Z"},  # not pregame
        {**good, "model_fiyat_utc": "2026-12-12T06:00Z"},  # too stale
        {**good, "model_ou25_utc": "2026-12-12T06:00Z"},  # stale secondary price
        {**good, "kiyas_utc": "2026-12-12T12:00Z", "kayit_utc": "2026-12-12T10:12Z"},  # late processing
        {**good, "kiyas_utc": "2026-12-12T10:14Z", "kayit_utc": "2026-12-12T10:14Z", "motor_p": {"İY 1": 0.1, "İY X": 0.2, "İY 2": 0.7}},
        good,
    ], [{"id": "a", "kickoff_utc": base["kickoff_utc"], "ft": [1, 1], "ht": [1, 0]}])
    assert pairs["İY"]["dogrulanmis"]["motor"]["n"] == 1
    assert pairs["İY"]["dogrulanmis"]["motor"]["isabet"] == 1
    assert pairs["İY"]["dogrulanmis"]["nesine"]["isabet"] == 0
    assert pairs["İY"]["dogrulanmis"]["bantlar"][7]["n"] == 1
    assert pairs["2Y"]["dogrulanmis"]["motor"]["n"] == 0


def test_legacy_separate_and_existing_report_job(tmp_path):
    ledger = Ledger(tmp_path / "data")
    base = {"id": "a", "kickoff_utc": "2026-12-12T12:00Z"}
    ledger.append("nesine", [{**base, "kayit_utc": "2026-12-12T10:30Z",
                             "oranlar": {"MS 1": 2, "MS X": 3, "MS 2": 4},
                             "motor_p": {"MS 1": 0.5, "MS X": 0.3, "MS 2": 0.2}}])
    ledger.append("sonuclar", [{**base, "ft": [1, 0]}])
    summary = summarize(ledger.read("nesine"), ledger.read("sonuclar"))
    assert summary["MS"]["dogrulanmis"]["motor"]["n"] == 0
    assert summary["MS"]["eski"]["motor"]["n"] == 1
    out = tmp_path / "reports"
    assert out / "PIYASA.md" in write_reports(ledger, out)
    assert "PIYASA.md" in (out / "GENEL.md").read_text()
    assert not write_reports(ledger, out)


def test_extended_markets_and_outcome_settlement():
    from quantfoot.evaluation import ileri_kayit as ik

    assert ik.outcome("KG Var", [2, 1], [1, 0]) is True
    assert ik.outcome("Ev 2.5 Üst", [3, 0], [1, 0]) is True
    assert ik.outcome("2-3 Gol", [2, 1], [1, 0]) is True
    assert ik.outcome("En Çok Gol 2Y", [2, 1], [1, 0]) is True
    assert ik.outcome("MS 1 + KG Var", [2, 1], [1, 0]) is True
    assert ik.outcome("2.5 Üst + KG Yok", [2, 1], [1, 0]) is False
    base = {
        "id": "b",
        "kickoff_utc": "2026-12-12T12:00Z",
        "model_fiyat_utc": "2026-12-12T10:00Z",
        "model_ou25_kullanildi": True,
        "model_ou25_utc": "2026-12-12T10:00Z",
        "bulten_gozlem_utc": "2026-12-12T10:10Z",
        "kayit_utc": "2026-12-12T10:12Z",
        "kiyas_utc": "2026-12-12T10:12Z",
        "motor_p": {"KG Var": 0.6, "KG Yok": 0.4, "0-1 Gol": 0.25, "2-3 Gol": 0.45, "4-5 Gol": 0.25, "6+ Gol": 0.05},
        "oranlar": {"KG Var": 1.60, "KG Yok": 2.20, "0-1 Gol": 3.5, "2-3 Gol": 2.0, "4-5 Gol": 3.5, "6+ Gol": 15.0},
    }
    res = summarize([base], [{"id": "b", "kickoff_utc": base["kickoff_utc"], "ft": [2, 1], "ht": [1, 0]}])
    assert res["KG"]["dogrulanmis"]["motor"]["n"] == 1
    assert res["KG"]["dogrulanmis"]["motor"]["isabet"] == 1
    assert res["Gol Aralığı"]["dogrulanmis"]["motor"]["n"] == 1
    assert res["Gol Aralığı"]["dogrulanmis"]["motor"]["isabet"] == 1


def test_verified_quote_rejects_either_provider_kickoff_mismatch():
    base = {"id": "a", "kickoff_utc": "2026-12-12T12:00Z",
            "model_fiyat_utc": "2026-12-12T10:00Z", "bulten_gozlem_utc": "2026-12-12T10:10Z",
            "kayit_utc": "2026-12-12T10:12Z", "kiyas_utc": "2026-12-12T10:12Z",
            "model_kickoff_utc": "2026-12-12T12:00:00+00:00",
            "bulten_kickoff_utc": "2026-12-12T15:00:00+03:00",
            "motor_p": {"MS 1": .6, "MS X": .2, "MS 2": .2},
            "oranlar": {"MS 1": 1.8, "MS X": 3.3, "MS 2": 4.0}}
    outcome = [{"id": "a", "kickoff_utc": base["kickoff_utc"], "ft": [2, 1]}]
    assert summarize([base], outcome)["MS"]["dogrulanmis"]["motor"]["n"] == 1
    extra = summarize([{**base, "kiyas_utc": "2026-12-12T10:13Z"}], outcome)
    assert extra["MS"]["dogrulanmis"]["motor"]["n"] == 0
    for key in ("bulten_kickoff_utc", "model_kickoff_utc"):
        for bad in (None, "2026-12-12T12:10Z"):
            audit = summarize([{**base, key: bad}], outcome)
            assert audit["MS"]["dogrulanmis"]["motor"]["n"] == 0
            assert audit["MS"]["eski"]["motor"]["n"] == 0


def test_market_report_rejects_closed_and_stale_inputs_even_with_complete_vector():
    base = {"id": "a", "kickoff_utc": "2026-12-12T12:00Z", "kayit_utc": "2026-12-12T10:12Z",
            "kiyas_utc": "2026-12-12T10:12Z", "model_fiyat_utc": "2026-12-12T10:00Z",
            "bulten_gozlem_utc": "2026-12-12T10:10Z",
            "oranlar": {"MS 1": 2, "MS X": 3, "MS 2": 4},
            "motor_p": {"MS 1": .5, "MS X": .3, "MS 2": .2}}
    outcome = [{"id": "a", "kickoff_utc": base["kickoff_utc"], "ft": [1, 0]}]
    for bad in ({"pazar_durum": {"MS": "kapalı"}}, {"fiyat_eski": True}):
        assert summarize([{**base, **bad}], outcome)["MS"]["dogrulanmis"]["motor"]["n"] == 0
    assert summarize([base], outcome)["MS"]["dogrulanmis"]["motor"]["n"] == 1


def test_nesine_probability_is_proportional_not_power():
    import math

    base = {"id": "a", "kickoff_utc": "2026-12-12T12:00Z"}
    odds = {"MS 1": 1.16, "MS X": 4.18, "MS 2": 6.82}
    inv = sum(1 / o for o in odds.values())
    fair = {k: 1 / o / inv for k, o in odds.items()}
    row = {**base, "kayit_utc": "2026-12-12T10:30Z", "oranlar": odds, "motor_p": fair}
    s = summarize([row], [{**base, "ft": [1, 0]}])["MS"]["eski"]
    # Motor, Nesine'nin orantılı olasılığını birebir söylüyorsa iki taraf da aynı puanı almalı.
    assert math.isclose(s["motor"]["logloss"], s["nesine"]["logloss"], abs_tol=1e-6)
