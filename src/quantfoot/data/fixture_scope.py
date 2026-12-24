"""Projedeki tek sabit kural: kadın futbolu hiçbir zaman tahmin edilmez ve incelenmez.

Veri çekme, arşiv, analiz, tahmin, kupon ve günlük araştırma bu modüldeki filtreyi kullanır.
``excluded`` tek satırı (sağlayıcı sözlüğü), ``kadin_maskesi`` / ``kadin_disi`` tabloları süzer.
Belirsizlikte maç dışarıda bırakılır.
"""
from collections.abc import Mapping
from functools import lru_cache
import re
import unicodedata

_MARKER = re.compile(
    r"\b(?:kadin(?:lar)?|bayan(?:lar)?|women(?:['’]?s)?|woman|ladies|girls?|female|"
    r"frauen(?:liga|bundesliga|fussball)?|damen\w*|vrouwen\w*|femenin\w*|feminin\w*|femminil\w*|femeni|femenil|liga f|fem|"
    r"damallsvenskan|nwsl|wsl2?|uwcl|uwec|wwc|wleague|wfc|superligafemenina|"
    r"usl super league|concacaf w|french premiere ligue|copa de la reina|shebelieves|herlens|arnold[\s.]+clark|pinatar[\s.]+cup|"
    r"toppserien|elitettan|kvinner|kvinde\w*|kvenna|naisten|kobiet|zeny|we league|wk league|nadeshiko|swpl|algarve cup|"
    r"svenska cupen dam|wu-?(?:17|19|20|21|23))\b"
    r"|[\[(]\s*(?:k|w|f|kad|fem)\s*[\])]|\.w\.(?=[a-z0-9])|\bfc\.w[a-z]+\d+\b"
)
_TEAM_SUFFIX = re.compile(r"\s+w(?:\s+u-?\d{2})?$", re.I)
# Nesine marks women's sides "Takım (K)"; once a label or slug loses the brackets only a bare " K" is left.
# A lone trailing K is too weak (men's clubs exist), so it excludes only when both sides carry it.
_PAIR_SUFFIX = re.compile(r"\s+[kw]$", re.I)
_PAIR_ID = re.compile(r"^\d{12}-.+-(?:k|w|women)-.+-(?:k|w|women)$")

# Adında kadın işareti olmayan ESPN kadın ligleri; takım adları da erkek kulübüyle aynı yazılır, yalnız kimlik ayırır:
# Première Ligue (Fransa), USL Super League (ABD), Northern Super League (Kanada), Concacaf W Gold / Champions Cup.
# Liste data/arsiv/espn_ligler.csv'deki kadın liglerinin tamamıdır (Liga F, Copa de la Reina, WSL kupası...).
_ESPN_LEAGUE_IDS = frozenset({
    "795", "3923", "3925", "5342", "5499", "8097", "18969", "18992", "19945", "20115", "20226", "20381", "20649",
    "20703", "20865", "20955", "20956", "21191", "21211", "22060", "22946", "23088", "23286", "23390", "23523",
    "23537", "23541", "23633", "24079", "24081", "24405",
})
_ESPN_UID_LEAGUE = re.compile(r"~l:(\d+)")


# Exact IDs of excluded historical fixtures removed from raw ledger files.
# Keep their price and other ID-only dependencies out of the canonical ledger.
_LEGACY_EXCLUDED_IDS = frozenset({
    "202612040400-yeni-zelanda-k-filipinler-k",
    "202612040700-arnavutluk-k-tayland-k",
    "202612041030-myanmar-k-hong-kong-k",
    "202612041135-cin-k-malavi-k",
    "202612041200-tanzanya-k-kenya-k",
    "202612041600-cezayir-k-nijerya-k",
    "202612041600-fildisi-sahili-k-senegal-k",
    "202612041600-tanzanya-k-kenya-k",
    "202612042200-argentina-w-uruguay-women",
    "202612050600-japan-w-brazil-w",
    "202612051100-azerbaijan-women-saudi-arabia-women",
    "202612051400-izlanda-k-portekiz-k",
    "202612051500-isvec-k-iskocya-k",
    "202612051510-avusturya-k-isvicre-k",
    "202612051700-guney-afrika-k-ozbekistan-k",
    "202612051700-irlanda-k-polonya-k",
    "202612052015-italy-w-finland-w",
    "202612081100-athletic-bilbao-women-deportivo-alaves-women",
    "202612081200-levante-las-planas-fc-k-valencia-k",
    "202612081500-atletico-madrid-k-granadilla-k",
    "202612090300-inac-kobe-leonessa-k-albirex-niigata-k",
    "202612091700-deportivo-la-coruna-k-real-sociedad-k",
    "202612091800-sd-eibar-k-cdef-logrono-k",
    "202612091900-sevilla-fc-k-granada-cf-k",
    "202612092000-racing-club-k-san-luis-fc-k",
    "202612092000-san-lorenzo-almagro-k-ca-river-plate-k",
    "202612100207-guadalajara-k-cf-monterrey-k",
    "202612111900-everton-w-arsenal-w",
    "202612111900-tottenham-hotspur-w-charlton-athletic-women",
    "202612111945-motherwell-lfc-women-glasgow-city-women",
    "202612112000-paris-fc-women-olympique-de-marseille-women",
    "202612120100-pumas-unam-women-america-women",
    "202612120600-canberra-united-women-wellington-phoenix-women",
    "202612120900-perth-glory-women-melbourne-city-fc-women",
    "202612121215-nottingham-forest-women-sunderland-afc-women",
    "202612121245-chelsea-women-london-city-lionesses-women",
    "202612121700-fleury-91-women-le-havre-ac-women",
    "202612121700-montpellier-hsc-women-strasbourg-women",
    "202612121930-deportivo-alaves-women-real-madrid-w",
    "202612130100-monterrey-women-guadalajara-women",
    "202612130600-central-coast-mariners-women-brisbane-roar-fc-women",
    "202612131200-crystal-palace-w-manchester-city-w",
    "202612131200-manchester-united-women-brighton-hove-albion-women",
    "202612131300-derby-county-women-leeds-united-women",
    "202612131300-durham-women-stoke-city-women",
    "202612131300-sheffield-united-women-burnley-women",
    "202612131330-ipswich-town-women-southampton-women",
    "202612131400-birmingham-city-ladies-liverpool-w",
    "202612131400-stockport-county-women-loughborough-lightning-women",
    "202612131400-west-ham-united-w-aston-villa-w",
})


@lru_cache(maxsize=8192)
def _marked(value: str, team: bool) -> bool:
    text = unicodedata.normalize("NFKD", value.casefold().replace("ı", "i").replace("_", " "))
    text = "".join(c for c in text if not unicodedata.combining(c)).strip()
    if not team and "-" in text:  # "liga-f", "copa-de-la-reina"
        return _marked(text.replace("-", " "), team) or bool(_MARKER.search(text))
    return bool(_MARKER.search(text) or (team and _TEAM_SUFFIX.search(text)))


_PAIR_KEYS = (("home", "away"), ("ev", "dep"), ("HN", "AN"), ("HomeTeam", "AwayTeam"), ("home_team", "away_team"))


def _pair_marked(home: object, away: object) -> bool:
    sides = [str(v or "").replace("_", " ").strip() for v in (home, away)]
    return all(sides) and all(_PAIR_SUFFIX.search(v) for v in sides)


def is_women_match(league: str, home: str, away: str) -> bool:
    return (_marked(str(league or ""), False) or _marked(str(home or ""), True)
            or _marked(str(away or ""), True) or _pair_marked(home, away))


def excluded(row: Mapping) -> bool:
    """Check provider metadata before names are shortened or detached from a fixture."""
    if not isinstance(row, Mapping):
        return _marked(str(row or ""), False)
    if isinstance(row.get("id"), str) and (row["id"] in _LEGACY_EXCLUDED_IDS or _PAIR_ID.match(row["id"])):
        return True
    uid = _ESPN_UID_LEAGUE.search(str(row.get("uid") or ""))
    if (uid and uid[1] in _ESPN_LEAGUE_IDS) or str(row.get("l") or "") in _ESPN_LEAGUE_IDS:
        return True
    if row.get("isWomen") is True or row.get("women") is True:
        return True
    if str(row.get("gender") or row.get("sex") or "").casefold() in {"f", "w", "female", "women"}:
        return True
    for key in ("league", "league_name", "league_slug", "league_code", "lig", "lig_adi", "competition", "yarisma",
                "tournament", "sport_key", "sport_title", "LN", "Div", "Division", "mac", "name", "slug"):
        if row.get(key) and _marked(str(row[key]), False):
            return True
    for key in ("home", "away", "ev", "dep", "HN", "AN", "HomeTeam", "AwayTeam", "home_team", "away_team",
                "displayName", "shortDisplayName"):
        if row.get(key) and _marked(str(row[key]), True):
            return True
    for home_key, away_key in _PAIR_KEYS:
        if _pair_marked(row.get(home_key), row.get(away_key)):
            return True
    return False


_ESPN_AGE = re.compile(r"(?:^|\W)(?:under[ -]?|u[ -]?|sub[ -]?)(?:1[5-9]|2[0-3])(?:$|\W)", re.I)


def espn_fixture_excluded(event: Mapping, home: str | None, away: str | None,
                          league: str | None = None, *, senior_only: bool = False) -> bool:
    """Scope ESPN on original league/team labels, before aliases can shorten them."""
    if excluded(event):
        return True
    season = event.get("season") or {}
    season_slug = season.get("slug") if isinstance(season, Mapping) else str(season)
    labels = (league, season_slug, event.get("name"), home, away)
    if excluded({"league": league, "competition": season_slug, "name": event.get("name"),
                 "home": home, "away": away}):
        return True
    return senior_only and any(_ESPN_AGE.search(str(v or "")) for v in labels)


# Tablolarda lig ve takım adı taşıyan sütunlar (arşiv, matches.csv, Nesine kaydı, xG arşivi, sezon CSV'leri).
_FRAME_LEAGUE_COLS = ("Division", "Div", "League", "league", "league_name", "lig", "lig_adi", "LN", "yarisma",
                      "competition", "tournament", "sezon_slug", "kaynak_lig")
_FRAME_TEAM_COLS = ("HomeTeam", "AwayTeam", "home", "away", "home_team", "away_team", "ev", "dep", "HN", "AN",
                    "Home", "Away", "team_h", "team_a", "fd_home", "fd_away")
_FRAME_PAIR_COLS = _PAIR_KEYS + (("Home", "Away"), ("team_h", "team_a"), ("fd_home", "fd_away"))


def kadin_maskesi(df):
    """``df`` satırlarından kadın futboluna ait olanlar için True maskesi (pandas DataFrame).

    Değerler tekil olarak bir kez denetlenir; 400 bin satırlık arşiv de saniyeler içinde süzülür.
    """
    import pandas as pd

    mask = pd.Series(False, index=df.index)
    for cols, team in ((_FRAME_LEAGUE_COLS, False), (_FRAME_TEAM_COLS, True)):
        for col in cols:
            if col not in df.columns:
                continue
            values = df[col]
            uniq = pd.unique(values.dropna())
            flagged = {v for v in uniq if _marked(str(v), team)}
            if flagged:
                mask |= values.isin(flagged)
    for col in ("isWomen", "women"):
        if col in df.columns:
            mask |= df[col].astype(str).str.casefold().isin({"true", "1"})
    for col in ("gender", "sex"):
        if col in df.columns:
            mask |= df[col].astype(str).str.casefold().isin({"f", "w", "female", "women"})
    for home_col, away_col in _FRAME_PAIR_COLS:
        if home_col in df.columns and away_col in df.columns:
            home = df[home_col].astype("string").fillna("").str.replace("_", " ").str.strip()
            away = df[away_col].astype("string").fillna("").str.replace("_", " ").str.strip()
            mask |= (home.str.contains(_PAIR_SUFFIX) & away.str.contains(_PAIR_SUFFIX)).fillna(False).astype(bool)
    if "id" in df.columns:
        ids = df["id"].astype("string")
        mask |= df["id"].isin(_LEGACY_EXCLUDED_IDS) | ids.str.match(_PAIR_ID).fillna(False).astype(bool)
    return mask


def kadin_disi(df):
    """``df`` tablosundan kadın futbolu satırlarını atar (indeks korunur)."""
    if df is None or len(df) == 0:
        return df
    mask = kadin_maskesi(df)
    return df[~mask].copy() if mask.any() else df
