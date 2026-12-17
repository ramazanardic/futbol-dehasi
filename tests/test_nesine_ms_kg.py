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
