"""Yarışma kodu, ESPN lig kodu ve Nesine lig adından ülke; aynı adlı kulüpleri ayırmak için.

Ülke üç harfli küçük koddur (ESPN'in lig kodlarıyla aynı). Kıta kupası, hazırlık maçı ve tanınmayan kod ``None``.
Aynı lig sisteminde oynayan ülkeler (Galler/İngiltere, Lihtenştayn/İsviçre, Kanada/ABD) tek sayılır.
"""

from __future__ import annotations

from functools import lru_cache
import re

from quantfoot.data.ad_anahtari import ascii_katla

# kod: arşiv klasör adları, wiki kısa adları ve Nesine'nin Türkçe ülke adları
_ADLAR = {
    "eng": "england ingiltere wales galler eng1 eng2 premier national north south wal", "sco": "scotland iskocya scot1 scot2 scot-champ",
    "nir": "northern-ireland kuzey_irlanda", "irl": "ireland ireland-republic irlanda ireland2",
    "esp": "spain espana ispanya spain1 spain2 primera1 primera2 segunda1 segunda2 segunda3 segunda4 segunda5",
    "ita": "italy italya italy19 italy2 italy3a italy3b it", "ger": "germany deutschland almanya bl3 germany1 germany2 germany3 germany-north de",
    "fra": "france fransa france1 france2 france3 fr", "ned": "netherlands hollanda holland1 holland2 holland3 nl",
    "bel": "belgium belcika belgium1", "por": "portugal portekiz portugal1 portugal2", "tur": "turkey turkiye turkey1 turkey2",
    "gre": "greece yunanistan greece1 greece2", "aut": "austria avusturya austria1 austria2",
    "sui": "switzerland isvicre swiss1 swiss2 liechtenstein lihtenstayn", "den": "denmark danimarka denmark2", "swe": "sweden isvec sweden2",
    "nor": "norway norvec", "fin": "finland finlandiya finland2", "isl": "iceland izlanda", "fro": "faroe-islands faroe",
    "rus": "russia rusya", "ukr": "ukraine ukrayna", "blr": "belarus", "pol": "poland polonya poland1 poland2",
    "cze": "czech-republic cekya czech1 czech2 czech3a czech3b", "svk": "slovakia slovakya", "svn": "slovenia slovenya slovenia1",
    "cro": "croatia hirvatistan", "srb": "serbia sirbistan serbia1", "bih": "bosnia-herzegovina bosna", "mne": "montenegro karadag",
    "mkd": "macedonia-fyr north-macedonia makedonya kuzey_makedonya", "alb": "albania arnavutluk", "kos": "kosovo kosova",
    "bul": "bulgaria bulgaristan bulgaria1", "rou": "romania romanya romania1", "hun": "hungary macaristan hungary1 hungary2",
    "mda": "moldova", "ltu": "lithuania litvanya", "lva": "latvia letonya", "est": "estonia estonya", "lux": "luxembourg luksemburg",
    "mlt": "malta", "and": "andorra", "smr": "san-marino", "gib": "gibraltar cebelitarik", "cyp": "cyprus kibris", "isr": "israel israil",
    "geo": "georgia gurcistan", "arm": "armenia ermenistan", "aze": "azerbaijan azerbaycan azer", "kaz": "kazakhstan kazakistan",
    "arg": "argentina arjantin", "bra": "brazil brezilya brazil2 br", "uru": "uruguay", "chi": "chile sili", "par": "paraguay",
    "per": "peru", "bol": "bolivia bolivya", "ecu": "ecuador ekvador", "col": "colombia kolombiya", "ven": "venezuela",
    "mex": "mexico meksika mx", "usa": "united-states abd major-league-soccer canada kanada", "crc": "costa-rica k.rika kosta_rika",
    "gua": "guatemala", "hon": "honduras", "slv": "el-salvador el_salvador", "nca": "nicaragua nikaragua", "pan": "panama",
    "jam": "jamaica jamaika", "hai": "haiti", "tri": "trinidad-and-tobago", "dom": "dominican-republic dominik",
    "jpn": "japan japonya japan1 japan2", "kor": "korea-republic guney_kore korea1 korea2", "chn": "china china-pr cin cn cha",
    "ind": "india hindistan india1", "idn": "indonesia endonezya", "tha": "thailand tayland thai1", "vie": "vietnam",
    "mas": "malaysia malezya", "sgp": "singapore singapur", "mya": "myanmar", "phi": "philippines filipinler", "cam": "cambodia kambocya",
    "hkg": "hong-kong hong_kong", "tpe": "chinese-taipei tayvan", "ban": "bangladesh banglades", "uzb": "uzbekistan ozbekistan",
    "ksa": "saudi-arabia suudi suudi_arabistan saudi1 saudi2", "uae": "united-arab-emirates bae", "qat": "qatar katar", "kuw": "kuwait kuveyt",
    "bhr": "bahrain bahreyn", "omn": "oman umman", "jor": "jordan urdun", "irq": "iraq irak", "irn": "iran", "lbn": "lebanon lubnan",
    "syr": "syria suriye", "aus": "australia avustralya", "nzl": "new-zealand yeni_zelanda", "egy": "egypt misir",
    "mar": "morocco fas", "alg": "algeria cezayir algir1", "tun": "tunisia tunus", "lby": "libya", "sdn": "sudan",
    "rsa": "south-africa guney_afrika", "nga": "nigeria nijerya", "gha": "ghana gana", "ken": "kenya", "uga": "uganda", "tan": "tanzania tanzanya",
    "zam": "zambia zambiya", "zim": "zimbabwe zimbabve", "mwi": "malawi", "rwa": "rwanda ruanda", "bdi": "burundi", "eth": "ethiopia etiyopya",
    "sen": "senegal", "civ": "cote-divoire fildisi", "cmr": "cameroon kamerun", "cod": "congo-dr", "cgo": "congo kongo", "ang": "angola",
    "moz": "mozambique mozambik", "bot": "botswana botsvana", "nam": "namibia namibya", "mli": "mali",
}
_KOD = {ad: kod for kod, adlar in _ADLAR.items() for ad in (kod, *adlar.split())}
_AVRUPA = frozenset("eng sco nir irl esp ita ger fra ned bel por tur gre aut sui den swe nor fin isl fro rus ukr blr pol cze svk svn cro srb "
                    "bih mne mkd alb kos bul rou hun mda ltu lva est lux mlt and smr gib cyp isr geo arm aze kaz".split())
_G_AMERIKA = frozenset("arg bra uru chi par per bol ecu col ven".split())
_K_AMERIKA = frozenset("mex usa crc gua hon slv nca pan jam hai tri dom".split())
_AFRIKA = frozenset("egy mar alg tun lby sdn rsa nga gha ken uga tan zam zim mwi rwa bdi eth sen civ cmr cod cgo ang moz bot nam mli".split())


@lru_cache(maxsize=None)
def yarisma_ulkesi(kod: str) -> str | None:
    """``espn/eng.1``, ``wiki/turkiye2``, ``world/africa/kenya/ke1``, ``TUR_1_super-lig`` -> ülke kodu."""
    k = str(kod or "").strip().lower()
    if not k:
        return None
    if k.startswith("espn/") or ("/" not in k and "." in k):  # ESPN lig kodu: ülke.kademe ya da ülke.kupa
        return _KOD.get(k.removeprefix("espn/").split(".")[0]) if len(k.removeprefix("espn/").split(".")[0]) == 3 else None
    if re.match(r"^[a-z]{3}_\d", k):
        return _KOD.get(k[:3])
    parcalar = k.split("/")
    if parcalar[0] in ("odc", "wiki", "fc", "openligadb"):
        ad = parcalar[1] if len(parcalar) > 1 else ""
        bulunan = _KOD.get(ad) or _KOD.get(re.sub(r"\d+[a-z]*$", "", ad))
        kupa = re.match(r"(?:afc|caf|cfu|concacaf|copa|fifa|ofc|uefa)-|recopa", ad)
        return bulunan or (ad if parcalar[0] == "odc" and not kupa else None)  # küçük ülke: klasör adı yeter
    if parcalar[0] == "world" and len(parcalar) == 2:
        return _KOD.get(parcalar[1].split(".")[0])
    for p in parcalar:
        if p in _KOD:
            return _KOD[p]
    return None


@lru_cache(maxsize=None)
def nesine_ulkesi(lig: str) -> str | None:
    """Nesine lig adı ("Güney Kore K-Lig 1", "Uganda Premier Ligi") -> ülke kodu; kıta kupası ve tanınmayan ``None``."""
    ad = ascii_katla(str(lig or "")).replace("k. rika", "k.rika").replace(".", " . ").replace("k . rika", "k.rika")
    kelime = ad.replace(",", " ").replace("-", " ").split()
    for n in (2, 1):
        if len(kelime) >= n and (k := "_".join(kelime[:n])) in _KOD:
            return _KOD[k]
    return None


_FD = {"E0": "eng", "E1": "eng", "E2": "eng", "E3": "eng", "EC": "eng", "SC0": "sco", "SC1": "sco", "SC2": "sco", "SC3": "sco",
       "D1": "ger", "D2": "ger", "I1": "ita", "I2": "ita", "SP1": "esp", "SP2": "esp", "F1": "fra", "F2": "fra", "N1": "ned",
       "B1": "bel", "P1": "por", "T1": "tur", "G1": "gre", "JAP": "jpn", "ROM": "rou"}


def lig_ulkesi(lig: str) -> str | None:
    """football-data kodu ("E0", "ROM"), ESPN kodu ya da Nesine lig adı -> ülke kodu."""
    lig = str(lig or "").strip()
    if lig in _FD:
        return _FD[lig]
    if re.fullmatch(r"[A-Z]{3}", lig):
        return _KOD.get(lig.lower())
    return nesine_ulkesi(lig) or (yarisma_ulkesi(lig) if "/" in lig or re.match(r"[a-z]{3}\.", lig) else None)


@lru_cache(maxsize=4096)
def parantez_ulkesi(ad: str) -> str | None:
    """Nesine'nin takım adına eklediği ülke kısaltması: "Barcelona (Ekv)" -> ecu, "AL Hilal (Sdn)" -> sdn."""
    m = re.search(r"\(([A-Za-zÇĞİÖŞÜçğıöşü]{3,4})\.?\)\s*$", str(ad or ""))
    if not m:
        return None
    k = ascii_katla(m.group(1))
    if k in _KOD:
        return _KOD[k]
    uyan = {kod for a, kod in _KOD.items() if a.startswith(k)}
    return uyan.pop() if len(uyan) == 1 else None

def kita(kod: str) -> frozenset[str] | None:
    """Kıta kupası kodunun ülkeleri; ülke ligi, hazırlık ya da tanınmayan kodda ``None``."""
    k = str(kod or "").lower()
    if "uefa" in k or k.startswith("champions-league/"):
        return _AVRUPA
    if re.search(r"conmebol|copa-(?:lib|sud)|recopa", k):
        return _G_AMERIKA
    if "concacaf" in k or "cfu" in k:
        return _K_AMERIKA
    if re.search(r"\bcaf\b|/caf-|/africa/(?:champions|african)", k):
        return _AFRIKA
    if re.search(r"\bafc\b|/afc-", k):
        return frozenset(_KOD.values()) - _AVRUPA - _G_AMERIKA - _K_AMERIKA - _AFRIKA
    return None
