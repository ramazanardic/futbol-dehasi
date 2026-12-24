"""Maçın lig etiketi (football-data kodu, "espn/..." kodu ya da Nesine adı) -> ESPN arşivindeki ülke/kıta ve lig.

``espn_istatistik.Arsiv`` takım adını bununla doğrular: "El-Ittihad" (Mısır) Suudi "Al Ittihad" değildir. Etiket
tanınmıyorsa ya da ülkenin ligi ESPN arşivinde yoksa kapsam boştur ve hiçbir takım doğrulanmış sayılmaz.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
import re

from quantfoot.data.ad_anahtari import bosluklu_anahtar
from quantfoot.data.fixture_scope import excluded

# ESPN ülke öneki -> kıta (arşivde ulusal ligi olan ülkeler)
KITA = {u: kita for kita, ulkeler in {
    "uefa": "aut bel den eng esp fra ger gre ita ned nor por rus sco swe tur",
    "conmebol": "arg bol bra chi col ecu par per uru ven",
    "concacaf": "crc gua hon mex slv usa",
    "afc": "aus chn ind jpn ksa",
    "caf": "rsa",
}.items() for u in ulkeler.split()}

# Nesine lig adının başındaki ülke/kıta (``bosluklu_anahtar`` biçiminde) -> grup
_BASLANGIC = {
    "abd": "usa", "almanya": "ger", "arjantin": "arg", "avustralya": "aus", "avusturya": "aut", "belcika": "bel",
    "bolivya": "bol", "brezilya": "bra", "cin": "chn", "danimarka": "den", "ekvador": "ecu", "el salvador": "slv",
    "fransa": "fra", "guatemala": "gua", "guney afrika": "rsa", "hindistan": "ind", "hollanda": "ned",
    "honduras": "hon", "ingiltere": "eng", "iskocya": "sco", "ispanya": "esp", "isvec": "swe", "italya": "ita",
    "japonya": "jpn", "k rika": "crc", "kolombiya": "col", "kosta rika": "crc", "meksika": "mex", "norvec": "nor",
    "paraguay": "par", "peru": "per", "portekiz": "por", "rusya": "rus", "sili": "chi", "suudi arabistan": "ksa",
    "turkiye": "tur", "uruguay": "uru", "venezuela": "ven", "yunanistan": "gre",
    "uefa": "uefa", "afrika": "caf", "caf": "caf", "afc": "afc", "asya": "afc", "concacaf": "concacaf",
    "conmebol": "conmebol", "libertadores": "conmebol", "sudamericana": "conmebol",
}
# football-data kodu -> ESPN ligi. 2025-07 sonrası aynı tarih, skor ve takımlı maçlarla ölçüldü (24 Ara 2026): her
# kod tek ligle örtüştü. İskoçya 3. ve 4. kademesinin (SC2, SC3) ESPN ligi yok, yalnız ülkesi bilinir.
_FD = {
    "ARG": "arg.1", "AUT": "aut.1", "B1": "bel.1", "BRA": "bra.1", "CHN": "chn.1", "D1": "ger.1", "D2": "ger.2",
    "DEN": "den.1", "E0": "eng.1", "E1": "eng.2", "E2": "eng.3", "E3": "eng.4", "EC": "eng.5", "F1": "fra.1",
    "F2": "fra.2", "G1": "gre.1", "I1": "ita.1", "I2": "ita.2", "JAP": "jpn.1", "MEX": "mex.1", "N1": "ned.1",
    "NOR": "nor.1", "P1": "por.1", "RUS": "rus.1", "SC0": "sco.1", "SC1": "sco.2", "SP1": "esp.1", "SP2": "esp.2",
    "SWE": "swe.1", "T1": "tur.1", "USA": "usa.1",
}
_FD_ULKE = {"SC2": "sco", "SC3": "sco"}
# Kupalar yalnız buradan: ``engine_archive.LEAGUES`` kupayı takımların ulusal ligine bağlar (ör. İskoçya Lig Kupası -> SC0),
# oysa lig istatistiği maçın kendi yarışmasından olmalıdır.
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
_KITA_KULUP = re.compile(r"(afc|caf|concacaf|conmebol|uefa)\."
                         r"(?:champions(?:_cup)?(?:_qual)?|cup(?:_qual)?|confed|europa(?:\.conf)?(?:_qual)?|super_cup"
                         r"|libertadores|sudamericana|recopa|central\.american\.cup|leagues\.cup)")
_MILLI = re.compile(r"(?:afc|aff|caf|concacaf|conmebol|uefa|fifa)\.")
# Ülke önekli ama başka ülkenin takımlarının da oynadığı davet turnuvaları ve üniversite ligi: ülke kanıtı değildir.
_KANIT_DEGIL = {"esp.joan_gamper", "jpn.world_challenge", "usa.ncaa.m.1"}


@dataclass(frozen=True)
class Kapsam:
    """``grup``: ülke öneki ("tur"), kıta kulüp kupası ("uefa") ya da "milli"; ``lig``: maçın kendi ESPN lig kodu.

    ``grup`` boşsa etiket var ama arşivle doğrulanamıyor demektir.
    """

    grup: str | None = None
    lig: str | None = None


def grup(lig_kodu: str) -> str | None:
    """ESPN lig kodunun takım hakkında kanıtladığı ülke, kıta kulüp kupası ya da "milli"; kanıt değilse ``None``."""
    kod = str(lig_kodu or "")
    if kod in _KANIT_DEGIL:
        return None
    onek = kod.partition(".")[0]
    if onek in KITA:
        return onek
    if m := _KITA_KULUP.fullmatch(kod):
        return m.group(1)
    if kod in ("fifa.cwc", "fifa.intercontinental_cup"):  # kulüp turnuvası, kıtası belirsiz
        return None
    return "milli" if _MILLI.match(kod) else None


def _koddan(kod: str) -> Kapsam | None:
    if kod.startswith("espn/"):
        return Kapsam(g, kod[5:]) if (g := grup(kod[5:])) else None
    if kod in _FD:
        return Kapsam(grup(_FD[kod]), _FD[kod])
    return Kapsam(_FD_ULKE[kod]) if kod in _FD_ULKE else None


@lru_cache(maxsize=1)
def _adlar() -> dict[str, Kapsam]:
    from quantfoot.data.engine_archive import LEAGUES

    out = {}
    for ad, kodlar in LEAGUES.items():
        kodlar = kodlar if isinstance(kodlar, (tuple, list)) else (kodlar,)
        # "espn/" kodu yarışmanın kendisidir (ör. play-off); football-data kodu ancak o yoksa
        for kod in sorted(kodlar, key=lambda k: not k.startswith("espn/")):
            if k := _koddan(kod):
                out[bosluklu_anahtar(ad)] = k
                break
    return out


def _etiketten(etiket: str) -> Kapsam | None:
    if k := _koddan(etiket):
        return k
    ad = bosluklu_anahtar(etiket)
    if ad in _KUPA:
        return Kapsam(grup(_KUPA[ad]), _KUPA[ad])
    if "kupa" not in ad and ad in _adlar():
        return _adlar()[ad]
    # Lig arşivde yok ya da adı tanınmıyor: ülke yine doğrulama için yeter, lig istatistiği yazılmaz.
    g = next((g for bas, g in _BASLANGIC.items() if f"{ad} ".startswith(f"{bas} ")), None)
    return Kapsam(g) if g else None


def mac_kapsami(*etiketler: str | None) -> Kapsam | None:
    """İlk tanınan etiketin kapsamı; hiç etiket yoksa ``None``, etiket var ama tanınmıyorsa boş ``Kapsam``.

    Etiketlerden biri kadın futbolunu gösteriyorsa kapsam boştur: hiçbir takım eşleşmez.
    """
    dolu = [t for e in etiketler if (t := str(e or "").strip())]
    if not dolu:
        return None
    if any(excluded({"league": e}) for e in dolu):
        return Kapsam()
    return next((k for e in dolu if (k := _etiketten(e))), Kapsam())
