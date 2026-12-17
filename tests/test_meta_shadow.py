import datetime as dt

import pytest

from quantfoot.evaluation import meta_shadow as m

NOW = m.ik.utc("2026-12-15T12:00:00Z")
KO = "2026-12-15T15:00:00Z"
STAMP = m.ik.iso(NOW)
FIX = dict(id="a", home="Atlas", away="Boreal", lig="E0", kickoff_utc=KO, kayit_utc=STAMP)
ROW = dict(id="a", nesine_kod=123, kickoff_utc=KO, kayit_utc=STAMP, kiyas_utc=STAMP,
           model_fiyat_utc=STAMP, bulten_gozlem_utc=STAMP, bulten_kickoff_utc=KO, model_kickoff_utc=KO,
           motor_p={"MS 1": .6, "MS X": .2, "MS 2": .2}, oranlar={"MS 1": 1.6, "MS X": 4., "MS 2": 5.})
FT = dict(id="a", kickoff_utc=KO, kayit_utc="2026-12-15T17:00:00Z", ft=[1, 0], durum="FT")
PRO = dict(FIX, son_egitim_tarihi="2026-12-14", pro={"MS 1": .4, "MS X": .3, "MS 2": .3})


@pytest.mark.parametrize("change", [
    dict(bulten_kickoff_utc=STAMP), dict(model_kickoff_utc=STAMP), dict(nesine_kod=None),
    dict(oranlar={"MS 1": 2}), dict(kiyas_utc=KO), dict(model_fiyat_utc=KO),
    dict(model_ou25_kullanildi=True), dict(fiyat_eski=True), dict(kayit_utc=KO),
    dict(motor_p={"MS 1": .6, "MS X": .3, "MS 2": .3}),
])
def test_bad_evidence(change):
    assert not m.snapshot(dict(ROW, **change), FIX, NOW)


def test_first_quote_and_training_cutoff():
    def fit(pro, cutoff):
        return m.train({"a": FIX}, [ROW, ROW], {"a": pro}, {"a": FT}, cutoff)
    assert not fit(PRO, m.ik.utc(FT["kayit_utc"]))
    later = NOW + dt.timedelta(days=1)
    assert len(fit(PRO, later)["MS", True]) == 1
    for bad in (dict(PRO, kayit_utc=KO), dict(PRO, son_egitim_tarihi="2026-12-15"),
                dict(PRO, kickoff_utc=STAMP)):
        assert set(fit(bad, later)) == {("MS", False)}


def test_weights_and_small_sample():
    data = m.snapshot(ROW, FIX, NOW)["MS"]
    losses = [("E0", dict(motor=1., yumuşak=1., keskin=1., pro=.5))] * m.MIN_TRAIN
    pro = [.8, .1, .1]
    assert m.blend(data, pro, losses[:-1], "E0")["meta"] == data["motor"]
    row = m.blend(data, pro, losses, "E0")
    assert sum(row["meta"]) == pytest.approx(1)
    assert row["agirlik"]["pro"] > row["agirlik"]["motor"]
    assert row["lig_n"] == m.MIN_TRAIN


def book(tmp_path, fixture=FIX):
    ledger = m.ik.Ledger(tmp_path)
    for kind, row in [("tahminler", fixture), ("nesine", ROW), ("pro", PRO)]:
        ledger.append(kind, [row])
    return ledger


def test_frozen_once_and_conflicts(tmp_path):
    ledger = book(tmp_path)
    assert m.record(ledger, lambda: NOW, "v")["kayit"] == 1
    assert not m.record(ledger, lambda: NOW, "v")["kayit"]
    assert not ledger.read("secimler")
    assert "0 sonuçlanan" in m.report(ledger)
    ledger.append("sonuclar", [FT])
    assert "1 sonuçlanan" in m.report(ledger)
    assert "1.5–1.8" in m.report(ledger)
    ledger.append("sonuclar", [dict(FT, ft=[0, 0])])
    assert "0 sonuçlanan" in m.report(ledger)


def test_scope_and_late_finish(tmp_path):
    ledger = book(tmp_path / "scope", dict(FIX, league="Women"))
    assert not m.record(ledger, lambda: NOW, "v")["kayit"]
    ticks = iter([NOW, NOW + dt.timedelta(minutes=6)])
    assert not m.record(book(tmp_path / "time"), lambda: next(ticks), "v")["kayit"]


def test_bootstrap_needs_distinct_days():
    data = {"meta": [.6, .4], "motor": [.5, .5]}
    assert m.comparison([(1, data, 0)] * 1000, "motor") is None
    assert m.comparison([(i, data, 0) for i in range(30)], "motor")[1] < 0


def test_newer_invalid_board_blocks_previous_quote(tmp_path):
    ledger = book(tmp_path)
    ledger.append("nesine", [dict(ROW, kayit_utc=m.ik.iso(NOW + dt.timedelta(seconds=5)), fiyat_eski=True)])
    outcome = m.record(ledger, lambda: NOW + dt.timedelta(seconds=10), "v")
    assert outcome["kayit"] == 0
    assert outcome["atlanan"]["tam_taze_pazar_yok"] == ["a"]


def test_initial_is_frozen_on_same_fixture_and_reports_paired_125(tmp_path):
    ledger = book(tmp_path)
    calls = []
    ledger.append("nesine", [dict(ROW, lig_adi="Nesine league")])

    def initial(fixture, as_of):
        calls.append((fixture["id"], fixture["lig_adi"], as_of))
        return {"MS 1": .2, "MS X": .7, "MS 2": .1}

    m.record(ledger, lambda: NOW, "v", initial=initial, observed=NOW)
    row, = ledger.read("meta_golge")
    assert calls == [("a", "Nesine league", NOW)]
    assert row["pazarlar"]["MS"]["ilk"] == pytest.approx([.2, .7, .1])
    assert not m.record(ledger, lambda: NOW, "v", initial=initial, observed=NOW)["kayit"]
    assert len(calls) == 1
    ledger.append("sonuclar", [FT])
    summary = m.report(ledger)
    assert "## İlk Motor ve piyasa motoru (yalnız ortak maçlar)" in summary
    assert "| MS | İlk Motor | 1 | 0 | 1 | 0.0% | 100.0% |" in summary
    assert "| MS | Temel motor (aynı maçlar) | 1 | 1 | 0 | 100.0% | 100.0% |" in summary


def test_current_board_and_missing_price_are_enforced(tmp_path):
    ledger = book(tmp_path)
    later = NOW + dt.timedelta(minutes=1)
    assert m.record(ledger, lambda: later, "v", observed=later)["kayit"] == 0
    sample = [(NOW.date(), {"ilk": [.7, .1, .2], "oranlar": [o, 3., 4.]}, 0)
              for o in (1.0, 1.05, 1.26)]
    assert m.odds_accuracy(sample, "ilk") == (2, 2, 0)


def test_promotion_requires_accuracy_lift_at_equal_or_better_coverage(monkeypatch):
    monkeypatch.setattr(m, "MIN_REVIEW", 30)
    data = {"meta": [.7, .3], "motor": [.4, .6], "oranlar": [1.25, 2.]}
    sample = [(day, data, 0) for day in range(30)]
    assert m._accuracy_improved(sample, "motor")
    assert not m._accuracy_improved([(day, data, 1) for day in range(30)], "motor")
    excluded_for_meta = dict(data, oranlar=[1.0, 2.])
    assert not m._accuracy_improved(sample + [(30, excluded_for_meta, 0)], "motor")
    assert not m._accuracy_improved(sample[:-1], "motor")


def test_three_way_report_rejects_stale_inputs_and_uses_identical_cohort(tmp_path):
    ledger = book(tmp_path)
    initial = lambda *_: {"MS 1": .2, "MS X": .7, "MS 2": .1}  # noqa: E731
    m.record(ledger, lambda: NOW, "v", initial=initial)
    row, = ledger.read("meta_golge")
    ledger.append("sonuclar", [FT])
    assert m._fresh_frozen_row(row)
    assert not m._fresh_frozen_row(dict(row, bulten_gozlem_utc="2026-12-15T11:54:59Z"))
    assert not m._fresh_frozen_row(dict(row, kiyas_utc="2026-12-15T12:00:01Z"))
    assert not m._fresh_frozen_row(dict(row, model_ou25_utc="2026-12-15T09:59:59Z"))
    text = m.report(ledger)
    assert "İlk Motor, Kapanış ve Nesine" in text
    assert "| MS | 1/1 | 0/1 | 1/1 | 1/1 |" in text
    assert "| MS | 1 | 0/1 | 1/1 | 1/1 |" in text
    valid = row["pazarlar"]["MS"]
    for bad in ({**valid, "ilk": []}, {**valid, "nesine": [1.1, -.1, 0]}, {**valid, "oranlar": [float("inf"), 2, 3]}):
        assert not m._three_way_valid("MS", bad)


def test_late_halftime_is_not_available_for_earlier_meta_fit():
    mixed = dict(ROW, motor_p={**ROW["motor_p"], "İY 1": .2, "İY X": .6, "İY 2": .2},
                 oranlar={**ROW["oranlar"], "İY 1": 4, "İY X": 1.8, "İY 2": 4})
    recovered = dict(FT, ht=[0, 0], ht_verified_utc="2026-12-17T10:00:00Z")
    def fit(cutoff):
        return m.train({"a": FIX}, [mixed], {"a": PRO}, {"a": recovered}, m.ik.utc(cutoff))
    before = fit("2026-12-17T10:00:00Z")
    assert set(before) == {("MS", True), ("MS", False)}
    after = fit("2026-12-17T10:00:01Z")
    assert len(after["İY", False]) == 1
    assert all(after[key] == samples for key, samples in before.items())


def test_board_comparison_cannot_be_after_its_own_record():
    after = NOW + dt.timedelta(seconds=20)
    assert not m.snapshot(dict(ROW, kiyas_utc=m.ik.iso(after)), FIX, after)


def test_closed_market_cannot_enter_meta_snapshot_with_orphaned_prices():
    assert not m.snapshot(dict(ROW, pazar_durum={"MS": "kapalı"}), FIX, NOW)
