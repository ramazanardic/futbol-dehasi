"""Maçın lig etiketi (football-data kodu, "espn/..." kodu ya da Nesine adı) -> ESPN'deki kendi yarışması ve kıtası.

Lig istatistiği takımın son oynadığı yarışmadan değil, maçın kendi yarışmasından yazılsın diye. Tanınmayan etiket ``None``.
"""

from __future__ import annotations

from functools import lru_cache

from quantfoot.data.ad_anahtari import bosluklu_anahtar
from quantfoot.data.ulke import kita, lig_ulkesi

# 2025-07 sonrası aynı tarih, skor ve takımlı maçlarla ölçüldü (24 Ara 2026): her kod tek ESPN ligiyle örtüştü.
_FD = {
    "ARG": "arg.1", "AUT": "aut.1", "B1": "bel.1", "BRA": "bra.1", "CHN": "chn.1", "D1": "ger.1", "D2": "ger.2",
    "DEN": "den.1", "E0": "eng.1", "E1": "eng.2", "E2": "eng.3", "E3": "eng.4", "EC": "eng.5", "F1": "fra.1",
    "F2": "fra.2", "G1": "gre.1", "I1": "ita.1", "I2": "ita.2", "JAP": "jpn.1", "MEX": "mex.1", "N1": "ned.1",
    "NOR": "nor.1", "P1": "por.1", "RUS": "rus.1", "SC0": "sco.1", "SC1": "sco.2", "SP1": "esp.1", "SP2": "esp.2",
    "SWE": "swe.1", "T1": "tur.1", "USA": "usa.1",
}
# Kupalar yalnız buradan: ``engine_archive.LEAGUES`` kupayı takımların ulusal ligine bağlar (İskoçya Lig Kupası -> SC0).
_KUPA = {
    "uefa sampiyonlar ligi": "uefa.champions", "uefa avrupa ligi": "uefa.europa",
    "uefa konferans ligi": "uefa.europa.conf", "uefa avrupa konferans ligi": "uefa.europa.conf",
    "afrika caf sampiyonlar ligi": "caf.champions", "afrika caf konfederasyon kupasi": "caf.confed",
    "libertadores kupasi": "conmebol.libertadores", "sudamericana kupasi": "conmebol.sudamericana",
    "almanya kupasi": "ger.dfb_pokal", "fransa kupasi": "fra.coupe_de_france", "hollanda kupasi": "ned.cup",
    "ingiltere lig kupasi": "eng.league_cup", "iskocya lig kupasi": "sco.cis",
    "ispanya kral kupasi": "esp.copa_del_rey", "italya kupasi": "ita.coppa_italia", "kolombiya kupasi": "col.copa",
    "portekiz kupasi": "por.taca.portugal", "sili kupasi": "chi.copa_chi",
}
_KITA_BASI = {"uefa": "uefa.", "afrika": "caf.", "caf": "caf.", "afc": "afc.", "asya": "afc.", "concacaf": "concacaf.",
              "conmebol": "conmebol.", "libertadores": "conmebol.", "sudamericana": "conmebol."}


def _koddan(kod: str) -> str | None:
    return kod[5:] if kod.startswith("espn/") else _FD.get(kod)


@lru_cache(maxsize=1)
def _adlar() -> dict[str, str]:
    from quantfoot.data.engine_archive import LEAGUES

    out = {}
    for ad, kodlar in LEAGUES.items():
        kodlar = kodlar if isinstance(kodlar, (tuple, list)) else (kodlar,)
        # "espn/" kodu yarışmanın kendisidir (ör. play-off); football-data kodu ancak o yoksa
        espn = [e for k in sorted(kodlar, key=lambda k: not k.startswith("espn/")) if (e := _koddan(k))]
        if espn and "kupa" not in (anahtar := bosluklu_anahtar(ad)):
            out[anahtar] = espn[0]
    return out


def mac_ligi(lig: str | None) -> str | None:
    """Maçın kendi yarışmasının ESPN kodu; ESPN'de yoksa ya da ad tanınmıyorsa ``None``."""
    lig = str(lig or "").strip()
    ad = bosluklu_anahtar(lig)
    return _koddan(lig) or _KUPA.get(ad) or _adlar().get(ad)


def mac_kitasi(lig: str | None) -> frozenset[str] | None:
    """Kıta kupası etiketinin ülkeleri; ulusal lig, hazırlık ya da tanınmayan etikette ``None``."""
    if lig_ulkesi(lig or ""):
        return None
    return kita(mac_ligi(lig) or _KITA_BASI.get(bosluklu_anahtar(lig or "").partition(" ")[0], ""))
