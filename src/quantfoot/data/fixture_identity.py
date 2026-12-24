"""Provider aliases and kickoff tolerance for fixture matching."""

from functools import lru_cache

MAX_GAP_MINUTES = 30

_FIXTURE_NAME_ALIASES = {
    "inter milan": "internazionale", "sd eibar": "eibar",
    "kv mechelen": "mechelen", "saint louis city": "st louis city",
    "st louis": "st louis city", "red bull salzburg": "salzburg",
    "caykur rizespor": "rizespor", "aek athens": "aek", "nfc volos": "volos nfc",
    "nacional da madeira": "nacional", "hertha berlin": "hertha bsc",
    "darmstadt 98": "darmstadt", "ayr": "ayr united",
    "m gladbach": "borussia monchengladbach", "ein frankfurt": "eintracht frankfurt",
    "al hazem saudi": "al hazem", "al hazm": "al hazem",
    "queens park rangers": "qpr", "erzurum bb": "erzurumspor", "erzurum": "erzurumspor",
    "nac": "nac breda", "flyeralarm admira": "admira wacker",
    "peterboro": "peterborough", "sheff united": "sheffield united",
    "mk dons": "milton keynes dons", "west brom": "west bromwich albion",
    "stade lavallois": "laval", "usl dunkerque": "dunkerque",
    "buyuksehyr": "istanbul basaksehir", "basaksehir": "istanbul basaksehir",
    "sp gijon": "sporting gijon", "real sporting gijon": "sporting gijon",
    "rz pellets wac": "wolfsberger",
    "fcv dender": "dender",
    "k lierse": "lierse kempenzonen", "lierse": "lierse kempenzonen",
    "ksk lierse kempenzonen": "lierse kempenzonen",
    "hamarkameratene": "hamkam",
    "stade rennais": "rennes",
    "st gilloise": "union saint gilloise", "union st gilloise": "union saint gilloise",
    "st truiden": "sint truidense", "sint truidense vv": "sint truidense", "sint truidense": "sint truidense",
    "kaa gent": "gent",
    "nxt": "club brugge reserve", "club nxt": "club brugge reserve",
    "olympique lyonnais": "lyon", "olympique marseille": "marseille",
    "football estrela": "estrela amadora", "estrela": "estrela amadora",
    "emami east bengal": "east bengal", "quess east bengal": "east bengal",
    "kispest honved": "budapest honved",
    "sp braga": "braga", "sporting braga": "braga",
    "airdrie united": "airdrieonians", "airdrie": "airdrieonians",
    "queen of sth": "queen of the south", "queen of south": "queen of the south",
    "wsg swarovski wattens": "wsg tirol", "wsg wattens": "wsg tirol",
    "cashpoint scr altach": "scr altach",
    "grasshoppers": "grasshopper club zurich",
    "celta reserve": "celta vigo reserve", "celta fortuna": "celta vigo reserve",
    "erzurumspor fk": "erzurumspor",
    "a klagenfurt": "austria klagenfurt",
    "a lustenau": "austria lustenau",
    "admira": "admira wacker",
    "accrington": "accrington stanley",
    "paris sg": "paris saint germain",
    # ESPN adları (ileri kayıt sonuç eşleşmesi, 17 Ara 2026 denetimi)
    "atletico clube portugal": "atletico cp",
    "academia balompie boliviano": "abb",
    "al feiha": "al fayha",
    # Nesine ↔ keskin fiyat adları (17 Ara 2026: bu farklar yüzünden 13 maçta Nesine değer kontrolü yapılamadı)
    "atletico kolkata": "mohun bagan", "atk mohun bagan": "mohun bagan", "mohun bagan super giant": "mohun bagan",
    "svay rieng": "preah khan reach svay rieng", "preah khan r s": "preah khan reach svay rieng",
    "preah khan svay rieng": "preah khan reach svay rieng", "lion c sailors": "lion city sailors",
    "mardin buyuksehir belediyespor": "mardin 1969", "sariyer g k": "sariyer",
    "s gijon": "sporting gijon", "ath bilbao": "athletic club", "athletic bilbao": "athletic club",
    "ks egnatia rrogozhine": "egnatia", "kf egnatia r": "egnatia", "kf egnatia": "egnatia", "ks egnatia": "egnatia",
    "un craiova": "universitatea craiova", "cs universitatea craiova": "universitatea craiova",
    "kopenhag": "copenhagen", "saburtalo tbilisi": "iberia 1999", "saburtalo": "iberia 1999",
    "kuopion": "kups", "kups kuopio": "kups", "k almaty": "kairat", "kairat almaty": "kairat",
    "twente enschede": "twente", "zalgiris kaunas": "kauno zalgiris", "pafos": "paphos",
    "kizil yildiz": "red star belgrade", "crvena zvezda": "red star belgrade",
    "cska sofya": "cska sofia", "pfc cska sofia": "cska sofia",
    "phu dong": "ninh binh", "ninh binh football": "ninh binh", "hong linh": "hong linh ha tinh",
    "cong an nhan dan": "cong an ha noi",
    # Nesine adları ↔ arşiv (17 Ara 2026 denetimi: İlk motor bu yazımlar yüzünden maçı atlıyordu)
    "hearts": "heart of midlothian", "agf aarhus": "agf", "aarhus": "agf",
    "kopenhagen": "copenhagen", "kobenhavn": "copenhagen", "kbenhavn": "copenhagen", "karabag": "qarabag",
    "hyderabad": "sporting club delhi",  # 2025'te Sporting Club Delhi adını aldı; ESPN aynı saatte bu adla yazıyor
    # Aynı saat, aynı rakip ve aynı fiyatla iki kez kaydedilen adlar (23 Ara 2026 defter denetimi)
    "inter milano": "internazionale", "sporting": "sporting cp", "sporting lisbon": "sporting cp",
    "sp lisbon": "sporting cp", "gyori eto": "wkw eto gyor", "ofi crete": "ofi", "willem ii tilburg": "willem ii",
    "racing santander": "real racing",
    "cologne": "koln", "fc cologne": "koln",  # ESPN adı
    "masr": "zed",  # Mısır: ZED FC'nin 2021'e kadarki adı FC Masr (El Masry başka kulüp)
    "real union de irun": "real union", "rc celta fortuna": "celta vigo reserve",
    "inter milano u23": "internazionale u23", "anderlecht futures": "anderlecht b",
    "rsc anderlecht futures": "anderlecht b",
}


def _fixture_name(name: str) -> str:
    from quantfoot.data.match_dossier import _norm

    return _FIXTURE_NAME_ALIASES.get(_norm(name), name)


@lru_cache(maxsize=65536)
def fixture_similarity(a: str, b: str) -> float:
    from quantfoot.data.match_dossier import name_similarity

    return name_similarity(_fixture_name(a), _fixture_name(b))


def _fair(x12):
    try:
        inverse = [1 / float(v) for v in x12]
        return [v / sum(inverse) for v in inverse] if len(inverse) == 3 and min(inverse) > 0 else None
    except (TypeError, ValueError, ZeroDivisionError):
        return None


def same_fixture_names(home_a, away_a, home_b, away_b, x12_a=None, x12_b=None) -> bool:
    """Başlama saati BİREBİR aynı iki kayıt tek maç mı? Saat eşitliğini çağıran denetler.

    Bir takım aynı anda iki maç oynamaz: bir taraf kesin aynıysa öbür tarafın yazım farkı hoş görülür. Kesin değilse
    iki kaydın 1X2 olasılıkları da tutmalıdır. Açıkça çelişen fiyat her durumda reddeder.
    Eşikler 1.497 kayıtlı maçta ölçüldü (23 Ara 2026): docs/SISTEM_HARITASI.md, "Maç kimliği".
    """
    fair_a, fair_b = _fair(x12_a), _fair(x12_b)
    gap = max(abs(p - q) for p, q in zip(fair_a, fair_b)) if fair_a and fair_b else None
    if gap is not None and gap > 0.15:
        return False
    low, high = sorted((fixture_similarity(home_a, home_b), fixture_similarity(away_a, away_b)))
    return low >= 0.86 or (low >= 0.40 and (high >= 0.95 or (high >= 0.75 and gap is not None and gap <= 0.03)))


def ayni_an_ayni_fiyat(home_a, away_a, home_b, away_b, x12_a, x12_b) -> bool:
    """Defterde aynı dakikadaki iki kayıt, bir takım kesin aynı ve fiyat neredeyse aynıysa tek maçtır.

    Öbür takımın adı hiç benzemese de ("FC Masr" / "ZED FC", "Hatta - Dubai United" / "Hatta - United FC"): bir takım
    aynı anda iki maç oynamaz. Yalnız defter tekilleştirmesi kullanır; Nesine bağı ve sonuç eşleşmesi ad ister."""
    fair_a, fair_b = _fair(x12_a), _fair(x12_b)
    if not fair_a or not fair_b or max(abs(p - q) for p, q in zip(fair_a, fair_b)) > 0.015:
        return False
    return max(fixture_similarity(home_a, home_b), fixture_similarity(away_a, away_b)) >= 0.95


def nesine_x12(row):
    """Nesine satırının MS üçlüsü ([1, X, 2]); eksikse None."""
    odds = row.get("odds") or {}
    trio = [odds.get(k) for k in ("MS 1", "MS X", "MS 2")]
    return trio if all(trio) else row.get("nesine_x12")


def same_nesine_fixture(nesine, ref) -> bool:
    """Kısaltılmış Nesine adı ("B. Leverkusen") ile keskin fiyat satırı aynı maç mı?

    Ad benzerliği eşiği (``MIN_NAME_SCORE``) tutmadığında ikinci yoldur: başlama saati birebir aynı olmalı ve
    ``same_fixture_names`` (bir taraf kesin ya da iki taraf benzer + aynı 1X2 olasılığı) kabul etmelidir.
    """
    from quantfoot.data.fixture_time import fixture_time

    ko = fixture_time(nesine.get("kickoff_utc"))
    if ko is None or ko != fixture_time(ref.get("kickoff_utc")):
        return False
    names = [str(row.get(side) or "") for row in (nesine, ref) for side in ("home", "away")]
    return all(names) and same_fixture_names(*names, nesine_x12(nesine), ref.get("x12"))


def fixture_key(row):
    """Exact normalized pair. Matching also requires the same kickoff and compatible IDs."""
    from quantfoot.data.match_dossier import _norm

    names = tuple(_norm(_fixture_name(row.get(k) or "")) for k in ("home", "away"))
    return names if all(names) and names[0] != names[1] else None
