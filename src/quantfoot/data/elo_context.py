"""Live Cross-League ClubElo Bridge.

Pure Python standard library (zero external runtime dependencies):
1. Fetches daily cross-league ClubElo ratings exclusively from the allowlisted
   ``https://api.clubelo.com/<YYYY-MM-DD>`` endpoint with in-memory TTL caching
   and graceful offline fallback.
2. Resolves team names across Open-Matchday, ESPN, Football-Data, and Transfermarkt
   using Unicode folding, club-affix normalization, and curated European aliases.
"""

from __future__ import annotations

import datetime as dt
import gzip
import csv
import json
from pathlib import Path
import re
import time
from typing import Mapping
import unicodedata
from urllib.error import URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen

from quantfoot.data.fixture_scope import espn_fixture_excluded
from quantfoot.data.ulke import kita, yarisma_ulkesi
from quantfoot.data.shot_xg_lineup import parse_clubelo_csv

CLUBELO_HOST = "api.clubelo.com"
USER_AGENT = "QuantFoot-Pro/4.1 (+https://api.clubelo.com)"
_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

_CLUBELO_CACHE: dict[str, tuple[float, dict[str, float]]] = {}
_CLUBELO_TTL_SECONDS = 6 * 3600
_CLUBELO_FAIL_UNTIL: float = 0.0
_CLUBELO_FAIL_COOLDOWN = 600.0

# Canonical normalized key -> ClubElo club key (lowercase)
CLUBELO_ALIASES: dict[str, str] = {
    # England
    "man city": "man city",
    "manchester city": "man city",
    "man utd": "man united",
    "man united": "man united",
    "manchester utd": "man united",
    "manchester united": "man united",
    "spurs": "tottenham",
    "tottenham hotspur": "tottenham",
    "nottm forest": "forest",
    "nottingham forest": "forest",
    "nott m forest": "forest",
    "wolves": "wolves",
    "wolverhampton": "wolves",
    "wolverhampton wanderers": "wolves",
    "newcastle united": "newcastle",
    "west ham united": "west ham",
    "brighton hove albion": "brighton",
    "brighton and hove albion": "brighton",
    "crystal palace": "crystal palace",
    "aston villa": "aston villa",
    "leicester city": "leicester",
    "ipswich town": "ipswich",
    "leeds united": "leeds",
    "sheffield united": "sheffield united",
    "sheffield utd": "sheffield united",
    "west bromwich albion": "west brom",
    "west brom": "west brom",
    "blackburn rovers": "blackburn",
    "queens park rangers": "qpr",
    "qpr": "qpr",
    "preston north end": "preston",
    "coventry city": "coventry",
    "norwich city": "norwich",
    "bristol city": "bristol city",
    "stoke city": "stoke",
    "swansea city": "swansea",
    "cardiff city": "cardiff",
    "hull city": "hull",
    "luton town": "luton",
    "afc bournemouth": "bournemouth",
    "brentford": "brentford",
    # Spain
    "atletico madrid": "atletico",
    "atletico de madrid": "atletico",
    "athletic bilbao": "bilbao",
    "athletic club": "bilbao",
    "real betis": "betis",
    "real betis balompie": "betis",
    "real sociedad": "sociedad",
    "celta vigo": "celta",
    "rc celta": "celta",
    "deportivo alaves": "alaves",
    "rayo vallecano": "rayo vallecano",
    "espanyol": "espanyol",
    "rcd espanyol": "espanyol",
    "mallorca": "mallorca",
    "rcd mallorca": "mallorca",
    "las palmas": "las palmas",
    "real valladolid": "valladolid",
    "real madrid": "real madrid",
    "barcelona": "barcelona",
    "sevilla": "sevilla",
    "valencia": "valencia",
    "villarreal": "villarreal",
    "girona": "girona",
    "getafe": "getafe",
    "osasuna": "osasuna",
    "leganes": "leganes",
    # Italy
    "inter": "inter",
    "inter milan": "inter",
    "internazionale": "inter",
    "ac milan": "milan",
    "milan": "milan",
    "as roma": "roma",
    "ss lazio": "lazio",
    "hellas verona": "verona",
    "verona": "verona",
    "como 1907": "como",
    "atalanta": "atalanta",
    "juventus": "juventus",
    "napoli": "napoli",
    "fiorentina": "fiorentina",
    "bologna": "bologna",
    "torino": "torino",
    "udinese": "udinese",
    "genoa": "genoa",
    "cagliari": "cagliari",
    "empoli": "empoli",
    "lecce": "lecce",
    "parma": "parma",
    "monza": "monza",
    "venezia": "venezia",
    # Germany
    "bayern munich": "bayern",
    "bayern munchen": "bayern",
    "fc bayern munich": "bayern",
    "fc bayern munchen": "bayern",
    "borussia dortmund": "dortmund",
    "bayer leverkusen": "leverkusen",
    "bayer 04 leverkusen": "leverkusen",
    "rb leipzig": "rb leipzig",
    "rasenballsport leipzig": "rb leipzig",
    "eintracht frankfurt": "frankfurt",
    "borussia monchengladbach": "gladbach",
    "borussia m gladbach": "gladbach",
    "m gladbach": "gladbach",
    "vfb stuttgart": "stuttgart",
    "vfl wolfsburg": "wolfsburg",
    "sc freiburg": "freiburg",
    "werder bremen": "werder",
    "sv werder bremen": "werder",
    "tsg hoffenheim": "hoffenheim",
    "1899 hoffenheim": "hoffenheim",
    "mainz 05": "mainz",
    "fsv mainz 05": "mainz",
    "union berlin": "union berlin",
    "fc augsburg": "augsburg",
    "vfl bochum": "bochum",
    "heidenheim": "heidenheim",
    "st pauli": "st pauli",
    "holstein kiel": "kiel",
    "fc koln": "koeln",
    "koln": "koeln",
    "cologne": "koeln",
    "hamburger sv": "hsv",
    "hamburg": "hsv",
    # France
    "psg": "paris sg",
    "paris sg": "paris sg",
    "paris saint germain": "paris sg",
    "paris saint-germain": "paris sg",
    "olympique marseille": "marseille",
    "olympique de marseille": "marseille",
    "olympique lyon": "lyon",
    "olympique lyonnais": "lyon",
    "as monaco": "monaco",
    "lille osc": "lille",
    "losc lille": "lille",
    "ogc nice": "nice",
    "rc lens": "lens",
    "stade rennais": "rennes",
    "rennes": "rennes",
    "stade brestois": "brest",
    "stade brestois 29": "brest",
    "rc strasbourg": "strasbourg",
    "stade de reims": "reims",
    "montpellier": "montpellier",
    "nantes": "nantes",
    "toulouse": "toulouse",
    "auxerre": "auxerre",
    "angers": "angers",
    "le havre": "le havre",
    "saint etienne": "saint-etienne",
    "st etienne": "saint-etienne",
    # Turkey
    "galatasaray": "galatasaray",
    "fenerbahce": "fenerbahce",
    "besiktas": "besiktas",
    "trabzonspor": "trabzonspor",
    "basaksehir": "bueyueksehir",
    "istanbul basaksehir": "bueyueksehir",
    "rams basaksehir": "bueyueksehir",
    "samsunspor": "samsunspor",
    "goztepe": "goeztepe",
    "kasimpasa": "kasimpasa",
    "konyaspor": "konyaspor",
    "alanyaspor": "alanyaspor",
    "antalyaspor": "antalyaspor",
    "caykur rizespor": "rizespor",
    "rizespor": "rizespor",
    "gaziantep": "gaziantep",
    "kayserispor": "kayserispor",
    "eyupspor": "eyuepspor",
    "sivasspor": "sivasspor",
    "hatayspor": "hatayspor",
    "bodrumspor": "bodrum",
    "adana demirspor": "adana demirspor",
    "genclerbirligi": "genclerbirligi",
    "kocaelispor": "kocaelispor",
    "fatih karagumruk": "karaguemruek",
    "karagumruk": "karaguemruek",
    # Portugal, Netherlands, Belgium, Scotland, UEFA regulars
    "sporting cp": "sporting",
    "sporting lisbon": "sporting",
    "sl benfica": "benfica",
    "fc porto": "porto",
    "sc braga": "braga",
    "sporting braga": "braga",
    "vitoria guimaraes": "guimaraes",
    "psv eindhoven": "psv",
    "psv": "psv",
    "ajax amsterdam": "ajax",
    "feyenoord rotterdam": "feyenoord",
    "az alkmaar": "alkmaar",
    "fc twente": "twente",
    "fc utrecht": "utrecht",
    "club brugge": "brugge",
    "union saint gilloise": "saint-gilloise",
    "union sg": "saint-gilloise",
    "rsc anderlecht": "anderlecht",
    "krc genk": "genk",
    "kaa gent": "gent",
    "royal antwerp": "antwerp",
    "celtic": "celtic",
    "rangers": "rangers",
    "red bull salzburg": "salzburg",
    "rb salzburg": "salzburg",
    "sturm graz": "sturm graz",
    "olympiacos": "olympiakos",
    "olympiakos": "olympiakos",
    "olympiacos piraeus": "olympiakos",
    "paok": "paok",
    "paok salonika": "paok",
    "panathinaikos": "panathinaikos",
    "aek athens": "aek",
    "fc copenhagen": "fc kobenhavn",
    "copenhagen": "fc kobenhavn",
    "fc midtjylland": "midtjylland",
    "bodo glimt": "bodoe/glimt",
    "bodoe glimt": "bodoe/glimt",
    "shakhtar donetsk": "shakhtar",
    "dynamo kyiv": "dynamo kyiv",
    "dinamo zagreb": "dinamo zagreb",
    "slavia prague": "slavia praha",
    "sparta prague": "sparta praha",
    "viktoria plzen": "plzen",
    "red star belgrade": "crvena zvezda",
    "crvena zvezda": "crvena zvezda",
    "ferencvaros": "ferencvaros",
    "young boys": "young boys",
    "qarabag": "qarabag",
    "qarabag fk": "qarabag",
    "slovan bratislava": "slovan bratislava",
    "malmo ff": "malmoe",
    "malmo": "malmoe",
    "legia warsaw": "legia",
    "lech poznan": "lech",
}

# Same club under two names in data/arsiv/maclar.csv.gz (different sources: openfootball, ESPN, Wikipedia,
# OpenLigaDB). Each pair below played the same opponent, at the same venue, on the same day in several seasons, so the
# local Elo was splitting one club's results across two ratings (e.g. "1. FC Köln" and "FC Cologne"). Keys are
# affix-stripped normalized names; values are the key the club is rated under. Generic names that two different clubs
# share ("racing", "al ittihad", "sport", "rapid", "nacional", "santos" ...) are deliberately left out.
_SAME_CLUB_ALIASES: dict[str, str] = {
    # Germany
    "koln": "koeln", "1 koln": "koeln",
    "1 mainz": "mainz",
    "1 kaiserslautern": "kaiserslautern",
    "1 union berlin": "union berlin",
    "1 saarbrucken": "saarbrucken",
    "1 heidenheim 1846": "heidenheim", "heidenheim 1846": "heidenheim",
    "1 nurnberg": "nurnberg",
    "1 magdeburg": "magdeburg",
    "1 slovacko": "slovacko",
    "07 elversberg": "elversberg",
    "dsc arminia bielefeld": "arminia bielefeld",
    "ssv jahn regensburg": "jahn regensburg",
    "ssv ulm": "ssv ulm 1846",
    "hertha": "hertha berlin",
    "bochum 1848": "bochum",
    "bor monchengladbach": "gladbach",
    # Austria
    "rapid vienna": "rapid wien",
    "scr altach": "rheindorf altach",
    "wsg swarovski tirol": "wsg tirol",
    "lask linz": "lask",
    "josko ried": "ried",
    "austria vienna": "austria wien",
    "wolfsberg": "wolfsberger",
    "ertl glas amstetten": "sku amstetten",
    "first vienna 1894": "first vienna",
    "fac wien": "floridsdorfer",
    # Russia, Ukraine, Belarus
    "gazovik orenburg": "orenburg",
    "pari nizhny novgorod": "nizhny novgorod",
    "zenit saint petersburg": "zenit st petersburg",
    "cska moskva": "cska moscow",
    "dinamo moskva": "dynamo moscow", "dinamo moscow": "dynamo moscow",
    "dinamo makhachkala": "dynamo makhachkala",
    "ural yekaterinburg": "ural ekaterinburg",
    "dinamo kiev": "dynamo kyiv",
    "chernomorets odessa": "chornomorets odesa",
    "nk veres": "veres rivne",
    "obolon": "obolon kyiv",
    "dinamo brest": "dynamo brest",
    "slaviya mozyr": "slavia mozyr",
    "shakhtyor soligorsk": "shakhter soligorsk",
    # Denmark, Norway, Sweden, Finland, Iceland
    "f c kobenhavn": "fc kobenhavn", "kobenhavn": "fc kobenhavn",
    "aarhus gf": "agf",
    "vejle": "vejle boldklub", "vejle bk": "vejle boldklub",
    "lyngby": "lyngby boldklub", "lyngby bk": "lyngby boldklub",
    "ob": "odense boldklub", "odense bk": "odense boldklub",
    "sonderjyske fodbold": "sonderjyske",
    "aalborg bk": "aab",
    "hamkam": "hamarkameratene",
    "aik solna": "aik",
    "tromso il": "tromso",
    "gais goteborg": "gais",
    "odds bk": "odd",
    "stromsgodset if": "stromsgodset",
    "stabaek if": "stabaek",
    "kfum": "kfum oslo",
    "brei ablik": "breidablik",
    "umf stjarnan": "stjarnan",
    "ilves tampere": "ilves",
    "sjk seinajoki": "sjk",
    "vaasan ps": "vps",
    "kuopion ps": "kups", "kups kuopio": "kups",
    "hjk helsinki": "hjk",
    "haka valkeakoski": "haka",
    "ifk mariehamn": "mariehamn",
    # Belgium, Netherlands, Luxembourg
    "union st gilloise": "saint-gilloise", "royale union saint gilloise": "saint-gilloise",
    "racing genk": "genk",
    "sporting charleroi": "royal charleroi",
    "oud heverlee leuven": "oh leuven",
    "sint truidense vv": "sint truidense",
    "rwd molenbeek": "rwdm",
    "fcv dender eh": "dender",
    "rfcu luxemburg": "racing union",
    "mondorf": "mondorf bains",
    "u n kaerjeng 97": "un kaerjeng",
    "rodange 91": "rodange",
    "mvv": "mvv maastricht",
    "az alkmaar j": "jong az",
    "utrecht j": "jong utrecht",
    "excelsior": "sbv excelsior",
    "az": "alkmaar",
    "twente 65": "twente",
    "nec nijmegen": "nec",
    "sbv vitesse": "vitesse",
    "telstar 1963": "telstar",
    # Portugal, Spain, Italy, France, Switzerland
    "sporting portugal": "sporting",
    "sport lisboa e benfica": "benfica",
    "uniao torreense": "torreense",
    "os belenenses": "belenenses",
    "lank vilaverdense": "vilaverdense",
    "gd chaves": "chaves",
    "gd estoril praia": "estoril",
    "espanyol barcelona": "espanyol",
    "real madrid c f": "real madrid",
    "rayo vallecano madrid": "rayo vallecano",
    "acf fiorentina": "fiorentina",
    "lazio roma": "lazio",
    "bologna 1909": "bologna",
    "udinese calcio": "udinese",
    "parma calcio 1913": "parma",
    "spezia calcio": "spezia",
    "ssc napoli": "napoli",
    "internazionale milano": "inter",
    "stade rennais 1901": "rennes",
    "rodez af": "rodez aveyron",
    "racing lens": "lens",
    "angers sco": "angers",
    "estac troyes": "troyes",
    "usl dunkerque": "dunkerque",
    "stade laval": "stade lavallois",
    "girondins bordeaux": "bordeaux",
    "basel 1893": "basel",
    "thun berner oberland": "thun",
    "stade nyonnais": "nyon",
    "neuchatel xamax fcs": "xamax",
    "wil 1900": "wil",
    # Greece, Cyprus, Turkey, Israel
    "olympiakos piraeus": "olympiakos", "pae olympiakos sfp": "olympiakos",
    "paok saloniki": "paok",
    "aris saloniki": "aris",
    "ofi crete": "ofi", "ofi heraklion": "ofi",
    "athens kallithea": "gs kallithea",
    "ae kifisias": "kifisia",
    "volos": "volos nfc",
    "asteras tripoli": "asteras tripolis",
    "ae larissa": "larissa",
    "omonia nikosia": "omonia",
    "apoel nikosia": "apoel",
    "paphos": "pafos",
    "ae zakakiou": "aez zakakiou",
    "mke ankaragucu": "ankaragucu",
    "bnei sachnin": "bnei sakhnin",
    # Central and Eastern Europe, Balkans
    "dynamo ceske budejovice": "ceske budejovice",
    "bohemians praha": "bohemians",
    "dukla praha": "dukla prague",
    "fastav zlin": "zlin",
    "mfk karvina": "karvina",
    "zeleziarne podbrezova": "podbrezova",
    "msk zilina": "zilina",
    "dac 1904": "dac dunajska streda",
    "kfc komarno": "komarno",
    "fks stal mielec": "stal mielec",
    "ks cracovia": "cracovia",
    "jagiellonia bia ystok": "jagiellonia bialystok",
    "puskas akademia": "puskas",
    "arda": "arda kardzhali",
    "tsc": "tsc backa topola",
    "napredak krusevac": "napredak",
    "imt beograd": "imt",
    "javor": "javor matis",
    "ns mura": "mura",
    "nd primorje": "primorje",
    "kf tirane": "tirana",
    "egnatia rrogozhine": "egnatia",
    "kf teuta durres": "teuta",
    "kf skenderbeu": "skenderbeu",
    "kf laci": "laci",
    "ballkani": "kf ballkani",
    "erzeni shijak": "erzeni",
    "kf bylis ballsh": "bylis",
    "af elbasani": "elbasani",
    "kf drita": "drita gjilan",
    "decic": "decic tuzi",
    "amrun spartans": "hamrun spartans",
    "fiorita": "sp fiorita",
    "levadia tallinn": "fci levadia",
    "rigas futbola skola": "rfs",
    "zimbru chisinau": "zimbru",
    "milsami orhei": "milsami",
    "sheriff tiraspol": "sheriff",
    "qarabag agdam": "qarabag",
    "kairat almaty": "kairat",
    "tobyl kostanay": "tobol", "tobol kostanay": "tobol",
    "kaysar kyzylorda": "kaisar",
    "zhetysu taldykorgan": "zhetysu",
    "yelimay": "elimai",
    "shakhter karagandy": "shakter karaganda",
    "caspiy": "kaspiy aktau",
    "makhtaaral": "maktaaral",
    # Americas
    "cr flamengo": "flamengo", "flamengo rj": "flamengo",
    "se palmeiras": "palmeiras",
    "gremio fbpa": "gremio",
    "red bull bragantino": "bragantino",
    "ec bahia": "bahia",
    "ec vitoria": "vitoria", "vitoria ba": "vitoria",
    "ec juventude": "juventude",
    "ceara ce": "ceara",
    "cr brasil al": "crb",
    "gremio novorizontino sp": "novorizontino",
    "goias go": "goias", "goias ec": "goias",
    "cuiaba ec": "cuiaba", "cuiaba mt": "cuiaba",
    "atletico mg": "atletico mineiro", "ca mineiro": "atletico mineiro",
    "ca paranaense": "athletico paranaense", "athletico pr": "athletico paranaense",
    "abc rn": "abc",
    "remo pa": "remo",
    "uanl tigres": "tigres uanl", "uanl": "tigres uanl",
    "unam": "pumas unam",
    "gallos blancos": "queretaro",
    "atlas guadalajara": "atlas",
    "coyotes tlaxcala": "tlaxcala",
    "equidad": "internacional bogota",
    "ldu quito": "liga quito",
    "jorge wilstermann": "wilstermann",
    "santa fe": "independiente santa fe",
    "deportes copiapo": "copiapo",
    "deportes serena": "serena",
    "iquique": "deportes iquique",
    "manta f c": "manta",
    "universidad central": "ucv",
    "municipal perez zeledon": "perez zeledon",
    "ld alajuelense": "alajuelense",
    "new york": "red bull new york",
    "los angeles": "lafc",
    # Asia, Africa
    "hokkaido consadole sapporo": "consadole sapporo",
    "mohun bagan": "mohun bagan super giant",
    "bendel": "bendel insurance",
    "rangers international": "enugu rangers",
    "al ra ed": "al raed",
    "baladeyet al mahalla": "baladiyat el mahalla",
    "ghazl al mehalla": "ghazl el mahalla",
    "el dakhleya": "el daklyeh",
    "far": "far rabat",
    "petro atletico": "petro luanda",
    "gd sagrada esperanca": "sagrada esperanca",
    "stade d abidjan": "stade abidjan",
    "amed": "amed sfk",
    # football-data kısaltmaları: tek kelime eşleşmesi bunları başka kulübe bağlıyordu (denetim K1)
    "sporting kc": "sporting kansas city",
    "pari nn": "nizhny novgorod",
    "atletico go": "atletico goianiense",
    "magpies": "fcb magpies",
}
for _alias, _target in _SAME_CLUB_ALIASES.items():
    CLUBELO_ALIASES.setdefault(_alias, _target)

_CLUB_STOPWORDS = frozenset({
    "fc", "cf", "sc", "ac", "sk", "fk", "jk", "as", "ss", "us", "rc", "cd", "ud", "sd",
    "sv", "bv", "tsg", "vfb", "vfl", "fsv", "bsc", "rb", "afc", "cfc", "rcd", "sl", "ogc",
    "osc", "losc", "krc", "kaa", "rsc", "a.s.", "s.k.", "f.k.", "club", "clube", "de",
    "del", "la", "le", "les", "the", "1907", "1905", "1903", "1899", "04", "05", "29",
    "fk.", "futbol", "kulubu", "spor", "a.s",
})


def normalize_team_key(name: str) -> str:
    """Fold Unicode/Turkish characters and normalize whitespace for robust club matching."""
    text = str(name or "").strip()
    if not text:
        return ""
    # Explicit Turkish character handling before NFKD
    tr_map = str.maketrans({
        "İ": "i", "I": "i", "ı": "i",
        "Ğ": "g", "ğ": "g",
        "Ş": "s", "ş": "s",
        "Ö": "o", "ö": "o",
        "Ü": "u", "ü": "u",
        "Ç": "c", "ç": "c",
        "ø": "o", "Ø": "o",
        "æ": "ae", "Æ": "ae",
        "ß": "ss",
    })
    text = text.translate(tr_map).lower()
    text = unicodedata.normalize("NFKD", text)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    text = re.sub(r"[^a-z0-9]+", " ", text).strip()
    return text


def _strip_affixes(norm: str) -> str:
    tokens = [t for t in norm.split() if t and t not in _CLUB_STOPWORDS]
    return " ".join(tokens) if tokens else norm


def _validate_clubelo_url(url: str) -> str:
    parsed = urlparse(url)
    if parsed.scheme != "https" or parsed.netloc != CLUBELO_HOST:
        raise ValueError(f"Blocked non-allowlisted ClubElo URL: {url}")
    path = parsed.path.lstrip("/")
    if not _DATE_RE.match(path):
        raise ValueError(f"Invalid ClubElo date path: {path!r}")
    return url


_DISAMBIGUATED_CLUBS: dict[str, str] = {
    "barcelona sc": "barcelona guayaquil",
    "barcelona guayaquil": "barcelona guayaquil",
    "arsenal de sarandi": "arsenal sarandi",
    "arsenal sarandi": "arsenal sarandi",
    "liverpool montevideo": "liverpool montevideo",
    "liverpool fc montevideo": "liverpool montevideo",
    "juventus sp": "juventus sp",
}

_RESERVE_RE = re.compile(r"(?:^|\s)(?:ii|iii|b|u18|u19|u20|u21|u23|women|femenino|feminine|frauen)(?:\s|$)")


def _canonical_club_key(name: str) -> str:
    norm = normalize_team_key(name)
    if not norm:
        return ""
    if norm in _DISAMBIGUATED_CLUBS:
        return _DISAMBIGUATED_CLUBS[norm]
    if _RESERVE_RE.search(norm):
        return norm
    stripped = _strip_affixes(norm)
    return CLUBELO_ALIASES.get(norm) or CLUBELO_ALIASES.get(stripped) or stripped or norm


def _default_daily_clubelo_csv() -> Path:
    return Path(__file__).resolve().parents[3] / "data" / "global_odds" / "latest" / "clubelo.csv"


def _default_elo_fallback_path() -> Path:
    return Path(__file__).resolve().parents[3] / "data" / "clubelo_fallback.json"


def load_local_elo_fallback(fallback_path: Path | None = None) -> dict[str, float]:
    """Load local cross-league Elo ratings (prefers fresh daily ``clubelo.csv``, then ``clubelo_fallback.json``)."""
    if fallback_path is None:
        daily_csv = _default_daily_clubelo_csv()
        if daily_csv.is_file():
            try:
                parsed = parse_clubelo_csv(daily_csv.read_text(encoding="utf-8", errors="replace"))
                if parsed:
                    return parsed
            except OSError:
                pass
    fp = fallback_path if fallback_path is not None else _default_elo_fallback_path()
    if not fp.is_file():
        return {}
    try:
        payload = json.loads(fp.read_text(encoding="utf-8"))
        ratings = payload.get("ratings") if isinstance(payload, dict) else None
        if isinstance(ratings, dict):
            return {str(k).casefold(): float(v) for k, v in ratings.items() if isinstance(v, (int, float))}
    except (OSError, ValueError):
        return {}
    return {}


# Yalnız UEFA kulüp kupaları: çıplak "uel" araması "venezuela"yı, "champions" CAF/AFC kupalarını da büyütüyordu.
_UEFA_KULUP = re.compile(r"uefa[.-](?:champions|europa|cl|el|conf)|^champions-league/|^uefa_1_|^(?:ucl|uel|uecl)\b")
ADAS_EN_AZ_MAC = 10


def adas_haritasi(rows: list[tuple[str, str, str, str, int, int]]) -> dict[str, dict[str, str]]:
    """Birden çok ülkede lig maçı olan kulüp anahtarları: ``{anahtar: {ülke: puan anahtarı}}``.

    Yalın anahtar UEFA kupalarında oynayan kulüpte, yoksa önce Avrupa, sonra en çok lig maçı olan ülkede kalır; öbürleri
    ``"everton (chi)"`` gibi ülkeli anahtar alır. ``ADAS_EN_AZ_MAC``'tan az maçlı ülke (arşivdeki yanlış satır)
    ayrılmaz.
    """
    lig: dict[str, dict[str, int]] = {}
    for _, comp, hk, ak, _, _ in rows:
        if (ulke := yarisma_ulkesi(comp)) is not None:
            for k in (hk, ak):
                lig.setdefault(k, {})[ulke] = lig.get(k, {}).get(ulke, 0) + 1
    adas = {k: {u: n for u, n in v.items() if n >= ADAS_EN_AZ_MAC} for k, v in lig.items()}
    adas = {k: v for k, v in adas.items() if len(v) > 1}
    uefa: dict[str, int] = {}
    for _, comp, hk, ak, _, _ in rows:
        if _UEFA_KULUP.search(comp.lower()):
            for k in (hk, ak):
                uefa[k] = uefa.get(k, 0) + 1
    out = {}
    for k, v in adas.items():
        avrupa = kita("uefa")
        sahip = max(v, key=lambda u: (uefa.get(k, 0) if u in avrupa else 0, u in avrupa, v[u], u))
        out[k] = {u: k if u == sahip else f"{k} ({u})" for u in sorted(v)}
    return out


def ulkeli_anahtar(key: str, comp: str, adas: Mapping[str, Mapping[str, str]]) -> str | None:
    """Adaş kulübün bu yarışmadaki puan anahtarı; hangi kulüp olduğu anlaşılmıyorsa ``None`` (maç atlanır)."""
    ulkeler = adas.get(key)
    if not ulkeler:
        return key
    if (ulke := yarisma_ulkesi(comp)) is not None:
        return ulkeler.get(ulke)
    uyan = [v for u, v in ulkeler.items() if u in (kita(comp) or ())]
    return uyan[0] if len(uyan) == 1 else key if key in uyan else None


def _adaslari_ayir(rows, adas):
    out = []
    for d, comp, hk, ak, hg, ag in rows:
        h, a = ulkeli_anahtar(hk, comp, adas), ulkeli_anahtar(ak, comp, adas)
        if h and a:
            out.append((d, comp, h, a, hg, ag))
    return out


def _elo_step(elo: dict[str, float], comp: str, hk: str, ak: str, hg: int, ag: int) -> None:
    """One result's Elo update (home advantage 55, goal-margin K, x1.3 in UEFA club competitions)."""
    rh = elo.get(hk, 1500.0)
    ra = elo.get(ak, 1500.0)
    exp_h = 1.0 / (1.0 + 10.0 ** (-(rh - ra + 55.0) / 400.0))
    obs_h = 1.0 if hg > ag else (0.5 if hg == ag else 0.0)
    gd = abs(hg - ag)
    k = 20.0 * (1.0 + 0.35 * min(3, max(0, gd - 1)))
    if _UEFA_KULUP.search(comp.lower()):
        k *= 1.30
    delta = k * (obs_h - exp_h)
    elo[hk] = rh + delta
    elo[ak] = ra - delta


def _completed_elo_result(row: dict) -> tuple[str, int, int] | None:
    """Require an explicit calendar date and two nonnegative regulation scores."""
    if row.get("durum") != "FT":
        return None
    raw_day = str(row.get("tarih") or "").strip()
    try:
        day = dt.date.fromisoformat(raw_day).isoformat()
    except ValueError:
        return None
    if raw_day != day:
        return None
    hg, ag = (str(row.get(key)).strip() for key in ("hg", "ag"))
    if not all(score.isascii() and score.isdecimal() for score in (hg, ag)):
        return None
    return day, int(hg), int(ag)


def advance_local_elo(payload: dict, results: list[dict]) -> int:
    """Carry the local Elo snapshot forward with finished results newer than its ``through_date``.

    ``results`` use the archive schema (``tarih``, ``yarisma``, ``ev``, ``dep``, ``hg``, ``ag``, ``durum``), e.g. ESPN
    scoreboard rows through ``quantfoot.data.arsiv.espn_rows``. api.clubelo.com does not accept connections from
    GitHub's servers, so this keeps the Elo view fresh without it. Only matches between two clubs already rated are
    applied (an unrated club would enter at 1500 and pull its opponent off); the same update rule as
    ``build_local_elo_from_archive`` is used. Returns the number of results applied; updates the payload in place."""
    ratings = payload.setdefault("ratings", {})
    elo = {str(k): float(v) for k, v in ratings.items()}
    through = str(payload.get("through_date") or "")
    rows = []
    for r in results:
        result = _completed_elo_result(r)
        if result is None or result[0] <= through:
            continue
        d, hg, ag = result
        if espn_fixture_excluded(r, r.get("ev"), r.get("dep"), r.get("yarisma"), senior_only=True):
            continue
        nh, na = normalize_team_key(str(r.get("ev") or "")), normalize_team_key(str(r.get("dep") or ""))
        if _RESERVE_RE.search(nh) or _RESERVE_RE.search(na):
            continue
        comp = str(r.get("yarisma") or "")
        hk, ak = (ulkeli_anahtar(_canonical_club_key(str(r.get(t) or "")), comp, payload.get("adaslar") or {})
                  for t in ("ev", "dep"))
        if hk and ak and hk != ak and hk in elo and ak in elo:
            rows.append((d, comp, hk, ak, hg, ag))
    rows.sort(key=lambda x: x[0])
    for _, comp, hk, ak, hg, ag in rows:
        _elo_step(elo, comp, hk, ak, hg, ag)
    payload["ratings"] = {k: round(v, 1) for k, v in sorted(elo.items(), key=lambda kv: kv[1], reverse=True)}
    payload["matches_processed"] = int(payload.get("matches_processed") or 0) + len(rows)
    return len(rows)


# The archive keeps every source's copy of a match (openfootball, ESPN, Wikipedia ...), and their dates can differ by a
# day (local kick-off date vs UTC). A club never hosts the same opponent again the next day (a cup tie and a league
# game between the same two clubs can fall three days apart, so the window stays at one day).
_DUPLICATE_WINDOW_DAYS = 1


def _drop_cross_source_duplicates(
    rows: list[tuple[str, str, str, str, int, int]],
) -> list[tuple[str, str, str, str, int, int]]:
    """Sort by date and keep one copy of a fixture (same home and away club) seen again within a few days."""
    last_seen: dict[tuple[str, str], dt.date] = {}
    kept: list[tuple[str, str, str, str, int, int]] = []
    for row in sorted(rows, key=lambda x: x[0]):
        try:
            day = dt.date.fromisoformat(row[0][:10])
        except ValueError:
            continue
        key = (row[2], row[3])
        prev = last_seen.get(key)
        if prev is not None and (day - prev).days <= _DUPLICATE_WINDOW_DAYS:
            continue
        last_seen[key] = day
        kept.append(row)
    return kept


def build_local_elo_from_archive(
    archive_path: Path | None = None,
    *,
    since_date: str | None = None,
    min_matches: int = 12,
    output_path: Path | None = None,
    start_ratings: Mapping[str, float] | None = None,
) -> dict[str, float]:
    """Compute cross-league club Elo ratings from local ``data/arsiv/maclar.csv.gz``.

    ``start_ratings`` seeds clubs before the first archive match (``load_elo_start_ratings``: the 2020-01-01 ratings
    computed from the pre-cut archive, scripts/elo_baslangic_2020.py); unseeded clubs start at 1500.

    By default every dated result in the archive is used (it starts in 2020). Starting in 2023-07 left clubs only
    a season or two to move away from 1500: on the same 75,374 matches from 2025 on, the full history lowers the
    pre-match expected-score Brier from 0.16333 to 0.16279 (paired SE 0.00009)."""
    arch = archive_path if archive_path is not None else (Path(__file__).resolve().parents[3] / "data" / "arsiv" / "maclar.csv.gz")
    if not arch.is_file():
        return {}
    rows: list[tuple[str, str, str, str, int, int]] = []
    with gzip.open(arch, "rt", encoding="utf-8", errors="replace") as fh:
        for row in csv.DictReader(fh):
            result = _completed_elo_result(row)
            if result is None or (since_date is not None and result[0] < since_date):
                continue
            d, hg, ag = result
            raw_h = str(row.get("ev") or "")
            raw_a = str(row.get("dep") or "")
            if espn_fixture_excluded(row, raw_h, raw_a, row.get("yarisma"), senior_only=True):
                continue
            nh = normalize_team_key(raw_h)
            na = normalize_team_key(raw_a)
            if _RESERVE_RE.search(nh) or _RESERVE_RE.search(na):
                continue
            hk = _canonical_club_key(raw_h)
            ak = _canonical_club_key(raw_a)
            if not hk or not ak or hk == ak:
                continue
            rows.append((d, str(row.get("yarisma") or ""), hk, ak, hg, ag))

    rows = _drop_cross_source_duplicates(rows)
    adas = adas_haritasi(rows)
    rows = _adaslari_ayir(rows, adas)
    elo: dict[str, float] = {str(k): float(v) for k, v in (start_ratings or {}).items()}
    counts: dict[str, int] = {}
    for _, comp, hk, ak, hg, ag in rows:
        _elo_step(elo, comp, hk, ak, hg, ag)
        counts[hk] = counts.get(hk, 0) + 1
        counts[ak] = counts.get(ak, 0) + 1

    filtered = {k: round(v, 1) for k, v in elo.items() if counts.get(k, 0) >= min_matches}
    if output_path is not None and filtered:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "source": "QuantFoot Local Cross-League Elo (data/arsiv/maclar.csv.gz)",
            "since_date": since_date or (rows[0][0] if rows else None),
            "through_date": rows[-1][0] if rows else since_date,
            "matches_processed": len(rows),
            **({"start_ratings": len(start_ratings)} if start_ratings else {}),
            "clubs": len(filtered),
            "adaslar": adas,
            "ratings": dict(sorted(filtered.items(), key=lambda kv: kv[1], reverse=True)),
        }
        output_path.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    return filtered


def load_elo_start_ratings(path: Path | None = None) -> dict[str, float]:
    """2020-01-01 club Elo seeds (``data/elo_baslangic_2020.json``): ratings only, no pre-2020 match rows.

    Seeding the local Elo with them lowers the pre-match expected-score Brier on 2025+ archive matches by about
    0.0004 against starting every club at 1500 (scripts/elo_baslangic_2020.py olc)."""
    fp = path if path is not None else Path(__file__).resolve().parents[3] / "data" / "elo_baslangic_2020.json"
    try:
        ratings = json.loads(fp.read_text(encoding="utf-8")).get("ratings")
    except (OSError, ValueError, AttributeError):
        return {}
    if not isinstance(ratings, dict):
        return {}
    return {str(k): float(v) for k, v in ratings.items() if isinstance(v, (int, float))}


def fetch_clubelo_ratings(
    as_of_date: str | dt.date | None = None,
    *,
    timeout: float = 2.5,
    use_cache: bool = True,
    allow_local_fallback: bool = True,
) -> dict[str, float]:
    """Fetch daily cross-league ClubElo ratings from ``https://api.clubelo.com/<YYYY-MM-DD>``.

    Uses a 6-hour positive cache and 10-minute failure cooldown, falling back cleanly
    to the archive-derived local cross-league Elo snapshot if ``api.clubelo.com`` is unreachable.
    """
    global _CLUBELO_FAIL_UNTIL
    if as_of_date is None:
        date_str = dt.date.today().isoformat()
    elif isinstance(as_of_date, dt.date):
        date_str = as_of_date.isoformat()
    else:
        date_str = str(as_of_date).strip()[:10]
        if not _DATE_RE.match(date_str):
            raise ValueError(f"Invalid date string for ClubElo: {as_of_date!r}")

    now = time.time()
    if use_cache and date_str in _CLUBELO_CACHE:
        ts, cached = _CLUBELO_CACHE[date_str]
        if now - ts < _CLUBELO_TTL_SECONDS:
            return cached

    if now >= _CLUBELO_FAIL_UNTIL:
        url = _validate_clubelo_url(f"https://{CLUBELO_HOST}/{date_str}")
        req = Request(url, headers={"User-Agent": USER_AGENT, "Accept": "text/csv,*/*"})
        try:
            with urlopen(req, timeout=timeout) as resp:
                csv_text = resp.read().decode("utf-8", errors="replace")
            ratings = parse_clubelo_csv(csv_text)
            if ratings:
                _CLUBELO_CACHE[date_str] = (now, ratings)
                return ratings
        except (URLError, TimeoutError, OSError, ValueError):
            _CLUBELO_FAIL_UNTIL = now + _CLUBELO_FAIL_COOLDOWN

    if _CLUBELO_CACHE:
        latest = max(_CLUBELO_CACHE.values(), key=lambda x: x[0])
        return latest[1]
    if allow_local_fallback:
        fallback = load_local_elo_fallback()
        if fallback:
            # Return fallback without caching it under _CLUBELO_TTL_SECONDS (6h);
            # _CLUBELO_FAIL_UNTIL already throttles live retries for 10 minutes.
            return fallback
    return {}


def resolve_clubelo_rating(
    team_name: str,
    ratings_map: Mapping[str, float],
    league_code: str | None = None,
) -> float | None:
    """Resolve a club's ClubElo rating across naming conventions.

    ``league_code`` picks the right namesake: Everton in the Chilean league is ``"everton (chi)"``, never England's.
    """
    if not team_name or not ratings_map:
        return None
    if league_code and (ulke := yarisma_ulkesi(league_code)):
        if (adas := f"{_canonical_club_key(team_name)} ({ulke})") in ratings_map:
            return float(ratings_map[adas])

    raw_lower = team_name.strip().casefold()
    if raw_lower in ratings_map:
        return float(ratings_map[raw_lower])

    norm = normalize_team_key(team_name)
    if not norm:
        return None

    # 0. Namesakes and reserve sides must never borrow another club's
    #    rating through the fuzzy steps below (Barcelona SC is not
    #    Barcelona, Benfica B is not Benfica).
    if norm in _DISAMBIGUATED_CLUBS:
        key = _DISAMBIGUATED_CLUBS[norm]
        return float(ratings_map[key]) if key in ratings_map else None
    if _RESERVE_RE.search(norm):
        return float(ratings_map[norm]) if norm in ratings_map else None

    # 1. Curated alias lookup (both full normalized and affix-stripped)
    stripped = _strip_affixes(norm)
    for cand_key in (norm, stripped):
        alias = CLUBELO_ALIASES.get(cand_key)
        if alias and alias in ratings_map:
            return float(ratings_map[alias])
        if cand_key in ratings_map:
            return float(ratings_map[cand_key])

    # 2. Build normalized lookup table from ratings_map on demand
    compact_target = stripped.replace(" ", "")
    norm_index: dict[str, float] = {}
    compact_index: dict[str, float] = {}
    for k, v in ratings_map.items():
        nk = normalize_team_key(k)
        if nk:
            norm_index[nk] = float(v)
            ck = _strip_affixes(nk).replace(" ", "")
            if ck:
                compact_index[ck] = float(v)

    if norm in norm_index:
        return norm_index[norm]
    if stripped in norm_index:
        return norm_index[stripped]
    if compact_target and compact_target in compact_index:
        return compact_index[compact_target]

    # 3. Token match for abbreviations ("Sp Braga" -> "braga", "Raith Rvs" -> "raith rovers"). Short tokens are
    #    not ignored: each must abbreviate a token of the candidate, otherwise "Sporting KC" (1464) takes Sporting
    #    CP's rating (1838) and "Pari NN" takes Royal Pari's. A generic word alone ("sporting", "atletico") is never
    #    enough when the name carries anything else. Ambiguity returns None.
    all_tokens = _join_initials(stripped.split())
    tokens = [t for t in all_tokens if len(t) >= 4]
    short = [t for t in all_tokens if len(t) < 4]
    if len(tokens) == 1 and tokens[0] in norm_index:
        if not (short and tokens[0] in _GENERIC_CLUB_TOKENS):
            return norm_index[tokens[0]]
        return None
    if tokens and not (len(tokens) == 1 and tokens[0] in _GENERIC_CLUB_TOKENS and short):
        matches = [
            val
            for nk, val in norm_index.items()
            if all(tok in nk.split() for tok in tokens) and _abbreviates(short, nk.split(), tokens)
        ]
        if len(matches) == 1:
            return matches[0]

    return None


# A lone word like these names many clubs: "Sporting KC" is not Sporting CP, "Atletico GO" is not Atletico Madrid.
_GENERIC_CLUB_TOKENS = frozenset({
    "racing", "sporting", "real", "inter", "atletico", "athletic", "united", "city", "olympic", "olympique",
    "dynamo", "dinamo", "nacional", "national", "deportivo", "independiente", "universidad", "union", "sport",
    "santos", "rangers", "wanderers", "rovers", "academica", "saint", "santa",
})


def _join_initials(tokens: list[str]) -> list[str]:
    """Merge runs of single letters ("u a n l" -> "uanl") so dotted abbreviations survive normalisation."""
    out: list[str] = []
    run = ""
    for t in tokens:
        if len(t) == 1 and t.isalpha():
            run += t
            continue
        if run:
            out.append(run)
            run = ""
        out.append(t)
    if run:
        out.append(run)
    return out


def _is_subsequence(short: str, word: str) -> bool:
    it = iter(word)
    return bool(word) and short[0] == word[0] and all(ch in it for ch in short)


def _abbreviates(short: list[str], cand: list[str], matched: list[str]) -> bool:
    """Every short token abbreviates a candidate token (prefix-subsequence) or a run of them (initials)."""
    free = [t for t in cand if t not in matched]
    for s in short:
        if s in cand:
            continue
        if any(_is_subsequence(s, w) for w in free):
            continue
        if any("".join(w[0] for w in free[i:i + len(s)]) == s for i in range(len(free) - len(s) + 1)):
            continue
        return False
    return True
