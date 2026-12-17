"""Nesine MS + KG (MTID 414) konum sırası: sonuç başına Var/Yok çifti (17 Ara 2026 düzeltmesi)."""

from quantfoot.markets import nesine_deger as nd

# Al-Hilal - Abha, 17.12.2026 canlı bülten: 1-Var, 1-Yok, X-Var, X-Yok, 2-Var, 2-Yok
KONUM = [2.35, 1.33, 16.05, 34.5, 34.5, 34.5]
MS = {"MS 1": 1.04, "MS X": 12.0, "MS 2": 21.0}


def test_parser_reads_pairs_per_result():
    markets = [{"MTID": 414, "OCA": [{"N": i + 1, "O": o} for i, o in enumerate(KONUM)]}]
    got = nd.extended_markets(markets)
    assert got["MS 1 + KG Var"] == 2.35 and got["MS 1 + KG Yok"] == 1.33
    assert got["MS X + KG Var"] == 16.05 and got["MS 2 + KG Yok"] == 34.5


def test_old_mislabelled_ledger_row_is_corrected_and_correct_row_untouched():
    eski = {**dict(zip(nd._ESKI_MS_KG, KONUM)), **MS}  # eski ayrıştırıcının yazdığı biçim
    duz = nd.ms_kg_duzelt(eski)
    assert duz["MS 1 + KG Yok"] == 1.33 and duz["MS X + KG Var"] == 16.05 and duz["MS 1 + KG Var"] == 2.35
    dogru = {**dict(zip(nd.MS_KG_SIRASI, KONUM)), **MS}
    assert nd.ms_kg_duzelt(dogru) == dogru
    assert nd.ms_kg_duzelt({"MS 1": 1.5}) == {"MS 1": 1.5}  # eksik veri: dokunulmaz


ONCE, SONRA = "2026-12-16T15:58:37+00:00", "2026-12-17T13:14:58+00:00"


def test_row_without_ms_odds_is_corrected_by_record_time():
    # MS oranı olmayan eski satır (ör. PSG - Mamelodi, 16 Ara): yalnız kayıt zamanı karar verebilir
    eski = dict(zip(nd._ESKI_MS_KG, KONUM))
    duz = nd.ms_kg_duzelt(eski, ONCE)
    assert duz["MS 1 + KG Yok"] == 1.33 and duz["MS X + KG Var"] == 16.05
    yeni = dict(zip(nd.MS_KG_SIRASI, KONUM))
    assert nd.ms_kg_duzelt(yeni, SONRA) == yeni  # düzeltilmiş ayrıştırıcıdan sonra: dokunulmaz
    assert nd.ms_kg_duzelt(eski) == eski  # zaman da yoksa: dokunulmaz


def test_ambiguous_ms_row_falls_back_to_record_time():
    # Denk maçta iki okuma da MS ile uyumlu görünür (sapma farkı < 0,1): zaman karar verir
    konum = [6.0, 8.0, 5.5, 8.0, 5.5, 9.5]  # 1-Yok = X-Yok, X-Var = 2-Var: iki okumanın MS toplamı aynı
    ms = {"MS 1": 2.6, "MS X": 3.1, "MS 2": 2.7}
    eski = {**dict(zip(nd._ESKI_MS_KG, konum)), **ms}
    assert nd.ms_kg_duzelt(eski, ONCE) == {**dict(zip(nd.MS_KG_SIRASI, konum)), **ms}
    assert nd.ms_kg_duzelt(eski, SONRA) == eski


def test_clear_ms_evidence_beats_record_time():
    # Kesim sonrasında eski kodla yazılmış satır (ör. eski sürümle çalışan ev bilgisayarı) MS ile yakalanır
    eski = {**dict(zip(nd._ESKI_MS_KG, KONUM)), **MS}
    assert nd.ms_kg_duzelt(eski, SONRA)["MS 1 + KG Yok"] == 1.33
    dogru = {**dict(zip(nd.MS_KG_SIRASI, KONUM)), **MS}
    assert nd.ms_kg_duzelt(dogru, ONCE) == dogru


def test_ledger_read_applies_record_time(tmp_path):
    from quantfoot.evaluation.ileri_kayit import Ledger

    led = Ledger(tmp_path)
    row = {"id": "x", "kickoff_utc": "2026-12-16T16:00:00+00:00", "kayit_utc": ONCE,
           "oranlar": dict(zip(nd._ESKI_MS_KG, KONUM))}
    led.append("nesine", [row])
    got = led.read("nesine")[0]["oranlar"]
    assert got["MS 1 + KG Yok"] == 1.33 and got["MS 2 + KG Var"] == 34.5


def test_ledger_read_recomputes_ev_of_corrected_odds(tmp_path):
    # motor_p doğru adla yazıldı; ev ise yanlış adlı orandan hesaplandı → okurken düzelen oranla yeniden kurulur
    from quantfoot.evaluation.ileri_kayit import Ledger

    eski = dict(zip(nd._ESKI_MS_KG, KONUM))
    mp = {k: 0.1 for k in nd.MS_KG_SIRASI} | {"MS 1 + KG Yok": 0.7, "2.5 Üst": 0.5}
    ev = {k: round(eski[k] * mp[k] - 1, 4) for k in nd.MS_KG_SIRASI} | {"2.5 Üst": 0.05}
    row = {"id": "x", "kickoff_utc": "2026-12-16T16:00:00+00:00", "kayit_utc": ONCE,
           "oranlar": eski | {"2.5 Üst": 2.1}, "motor_p": mp, "ev": ev}
    led = Ledger(tmp_path)
    led.append("nesine", [row])
    got = led.read("nesine")[0]
    for k in nd.MS_KG_SIRASI:
        assert got["ev"][k] == round(got["oranlar"][k] * mp[k] - 1, 4)
    assert got["ev"]["MS 1 + KG Yok"] == round(1.33 * 0.7 - 1, 4)
    assert got["ev"]["2.5 Üst"] == 0.05  # düzelmeyen pazara dokunulmaz
