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
