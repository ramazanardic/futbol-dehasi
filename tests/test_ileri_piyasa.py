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
