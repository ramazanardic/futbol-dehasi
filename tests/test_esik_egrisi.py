import math

import esik_egrisi as ee


def _row(mac, t, oranlar, motor_p, ko="2026-12-12T18:00:00+00:00"):
    return {"id": mac, "kayit_utc": t, "kickoff_utc": ko, "oranlar": oranlar, "motor_p": motor_p}


def test_first_crossing_per_match_market_and_kickoff_cut():
    rows = [
        _row("a", "2026-12-12T10:00:00+00:00", {"MS 1": 2.0}, {"MS 1": 0.50}),   # EV 0
        _row("a", "2026-12-12T12:00:00+00:00", {"MS 1": 2.2}, {"MS 1": 0.50}),   # EV +0.10
        _row("a", "2026-12-12T19:00:00+00:00", {"MS 1": 3.0}, {"MS 1": 0.50}),   # başladıktan sonra: sayılmaz
        _row("b", "2026-12-12T10:00:00+00:00", {"MS 1 + KG Var": 5.0}, {"MS 1 + KG Var": 0.25}),
    ]
    cands = ee.adaylar(rows)
    assert len(cands) == 3
    sec = ee.secimler(cands, 0.04)
    assert sorted((s[0], s[1], s[3]) for s in sec) == [("a", "MS 1", 2.2), ("b", "MS 1 + KG Var", 5.0)]
    only_today = ee.secimler(cands, 0.04, lambda k: ee.aile(k) in ee.BUGUNKU)
    assert [(s[0], s[1]) for s in only_today] == [("a", "MS 1")]
    assert [(s[0], s[1]) for s in ee.secimler(cands, 0.30)] == []  # EV +0.25 < 0.30
    assert [s[0] for s in ee.secimler(cands, 0.20)] == ["b"]


def test_summary_uses_closing_probability_and_settles():
    sec = [("a", "MS 1", "t", 2.2, 0.5), ("b", "MS 2", "t", 4.0, 0.3)]
    kp = {"a": {"MS 1": 0.40}, "b": {"MS 2": 0.30}}
    sonuc = {"a": ([2, 1], [1, 0]), "b": ([2, 1], [1, 0])}
    o = ee.ozet(sec, kp, sonuc, gun=2)
    assert o["oneri"] == 2 and o["gunde"] == 1.0
    assert math.isclose(o["clv"], ((2.2 * 0.4 - 1) + (4.0 * 0.3 - 1)) / 2)
    assert math.isclose(o["roi"], (1.2 - 1.0) / 2)


def test_clustered_se_counts_matches_not_picks():
    tek = ee._kumeli([("a", 1.0), ("b", -1.0)])
    cift = ee._kumeli([("a", 1.0), ("a", 1.0), ("b", -1.0), ("b", -1.0)])
    assert tek[0] == cift[0] == 0.0
    assert math.isclose(tek[1], cift[1])  # aynı maçı ikiye bölmek hata payını küçültmez
    assert math.isnan(ee._kumeli([("a", 1.0)])[1])


def test_low_threshold_list_is_separate_from_value_list():
    import ileri_kayit as K

    probs = {"MS 1": 0.50, "MS X": 0.28, "MS 2": 0.22, "2.5 Üst": 0.50, "İY 1": 0.37, "İY/MS 1/1": 0.30,
             "KG Var": 0.55}
    offered = {"MS 1": 1.90,       # EV -0.05: düşük eşikli listede
               "MS X": 3.20,       # EV -0.104: eşiğin altında
               "MS 2": 4.80,       # EV +0.056: değer listesinde, burada yok
               "2.5 Üst": 1.85,    # EV -0.075: dahil
               "İY/MS 1/1": 3.40,  # EV +0.02: yarı değer eşiği %5'in altında, dahil
               "KG Var": 1.75}     # kapsam dışı pazar
    picks = K.dusuk_esik_secimleri(probs, offered)
    assert [p.market for p in picks] == ["İY/MS 1/1", "MS 1", "2.5 Üst"]
    assert all(-0.08 - 1e-9 <= p.edge < 0.05 for p in picks)
