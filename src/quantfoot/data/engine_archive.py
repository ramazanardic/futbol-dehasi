"""League-scoped history for independent daily estimates."""

from pathlib import Path
import pandas as pd
from quantfoot.data.fixture_scope import excluded
from quantfoot.data.fixture_identity import fixture_similarity
from quantfoot.data.oto_arastirma import load_archive_history

LEAGUES = {
    "Türkiye Süper Ligi": "T1",
    "Türkiye Süper Lig": "T1",
    "Türkiye 1. Lig": "wiki/turkiye2",
    "İngiltere Premier Lig": "E0",
    "İngiltere Championship": "E1",
    "İtalya Serie A": "I1",
    "İtalya Serie B": "I2",
    "İspanya La Liga": "SP1",
    "İspanya 2. Lig": "SP2",
    "Fransa Ligue 1": "F1",
    "Fransa Ligue 2": "F2",
    "Almanya Bundesliga": "D1",
    "Almanya 2. Bundesliga": "D2",
    "Hollanda Eredivisie": "N1",
    "Hollanda 1. Lig": "espn/ned.2",
    "Portekiz Premier Lig": "P1",
    "Portekiz 2. Lig": "wiki/portekiz2",
    "Yunanistan Süper Lig": "G1",
    "Polonya Ekstraklasa": "POL",
    "Romanya 1. Lig": "ROM",
    "Endonezya 1. Lig": "IDN",
    "Hindistan Süper Ligi": "espn/ind.1",
    "Ukrayna Premier Ligi": "wiki/ukrayna",
    "Çekya 1. Lig": "wiki/cekya",
    "Cezayir 1. Lig": "wiki/cezayir",
    "Nijerya Premier Ligi": "world/africa/nigeria/ng1",
    "Ruanda Ulusal Lig": "world/africa/rwanda/rw1",
    "Uganda Premier Ligi": "world/africa/uganda/ug1",
    "İran Pro Ligi": "wiki/iran",
    "Danimarka Kupası": "DEN",
}
ALIASES = {
    "DEN": {"Nordsjælland": "Nordsjaelland"},
    "E0": {"Hull City": "Hull"},
    "SP1": {"Espanyol": "Espanol", "Celta Vigo": "Celta"},
    "SP2": {"C. Dep. Eldense": "Eldense"},
    "P1": {"Braga": "Sp Braga"},
    "POL": {"Zaglebie Lubin": "Zaglebie"},
    "ROM": {"Otelul Galati": "Otelul", "Petrolul Ploiesti": "Petrolul"},
    "G1": {"AE Kifisia": "Kifisia", "Ofi Crete": "OFI Crete"},
    "wiki/portekiz2": {"Felgueiras 1932": "Felgueiras"},
    "wiki/cekya": {"Sparta Prag": "Sparta Prague"},
    "wiki/ukrayna": {"Obolon Kiev": "Obolon Kyiv", "Kryvbas K. R.": "Kryvbas Kryvyi Rih"},
    "espn/ned.2": {"Helmond": "Helmond Sport"},
    "wiki/cezayir": {"Ben Aknoun": "ES Ben Aknoun"},
    "IDN": {
        "Bhayangkara": "Bhayangkara Presisi",
        "Persita Tangerang": "Persita",
        "Arema": "Arema Indonesia",
        "Persijap Jepara": "Persijap",
    },
}
FIELDS = ["MatchDate", "Division", "HomeTeam", "AwayTeam", "FTHome", "FTAway"]


def history(root, day):
    root = Path(root)
    frames = [load_archive_history(root, before_day=day, min_year=2023)[FIELDS]]
    for name in ("maclar", "eksik_ligler_son_2_sezon"):
        path = root / "arsiv" / (name + ".csv.gz")
        if not path.exists():
            continue
        for part in pd.read_csv(path, usecols=["tarih", "yarisma", "ev", "dep", "hg", "ag", "durum"], chunksize=100000):
            q = part.loc[
                (part.durum == "FT") & part.yarisma.isin(LEAGUES.values()) & (part.tarih >= "2023-01-01"),
                ["tarih", "yarisma", "ev", "dep", "hg", "ag"],
            ].copy()
            if len(q):
                q.columns = FIELDS
                frames.append(q)
    for file, div in (("POL", "POL"), ("ROU", "ROM"), ("DNK", "DEN")):
        path = root / "global_odds" / "latest" / "new_leagues" / (file + ".csv")
        if not path.exists():
            continue
        q = pd.read_csv(path, encoding_errors="replace", usecols=["Date", "Home", "Away", "HG", "AG"])
        q["Date"] = pd.to_datetime(q.Date, dayfirst=True, errors="coerce")
        q = q.assign(div=div)[["Date", "div", "Home", "Away", "HG", "AG"]]
        q.columns = FIELDS
        frames.append(q)
    df = pd.concat([f for f in frames if not f.empty] or frames[:1], ignore_index=True)
    df["MatchDate"] = pd.to_datetime(df.MatchDate, errors="coerce").dt.normalize()
    for k in FIELDS[-2:]:
        df[k] = pd.to_numeric(df[k], errors="coerce")
        df = df[(df[k] >= 0) & (df[k] % 1 == 0)]
    df = df.dropna(subset=FIELDS)
    df = df[(df.MatchDate < pd.Timestamp(day)) & (df.MatchDate >= "2023-01-01")]
    if df.empty:
        return {}
    df = df[~df.HomeTeam.map(blocked) & ~df.AwayTeam.map(blocked) & ~df.Division.map(lambda d: excluded({"league": d}))]
    df = df.drop_duplicates(FIELDS).drop_duplicates(FIELDS[:4], keep=False)
    return {k: g.sort_values("MatchDate", kind="stable") for k, g in df.groupby("Division")}


def blocked(team):
    return excluded({"home": team})


def identify(name, pool, div):
    if name in pool:
        return name
    query = ALIASES.get(div, {}).get(name, name)
    if query in pool:
        return query
    scores = sorted(((fixture_similarity(query, t), t) for t in pool), reverse=True)
    if scores and scores[0][0] >= 0.90 and (len(scores) == 1 or scores[0][0] - scores[1][0] >= 0.05):
        return scores[0][1]
    return None


def resolve(b, groups):
    lg = b.get("league")
    div = LEAGUES.get(lg, lg)
    if div not in groups:
        return None, "lig_yok"
    g = groups[div]
    pool = set(g.HomeTeam) | set(g.AwayTeam)
    h, a = [identify(b[k], pool, div) for k in ("home", "away")]
    if not h or not a or h == a:
        return None, "takim_belirsiz"
    for team in (h, a):
        if ((g.HomeTeam == team) | (g.AwayTeam == team)).sum() < 4:
            return None, "dort_mac_yok"
    return (div, h, a), None


def rates(home_games, away_games, league_games, day, elo_diff=0.0):
    """Chronological (day, scored, conceded) tuples. Only use completed days."""
    import numpy as np
    import math

    games = [g for g in league_games if g[0] < day][-400:]
    if not games:
        return None
    home, away = np.mean([g[1:] for g in games], axis=0)
    avg = max(0.7, (home + away) / 2)

    def form(history):
        recent = [g for g in history if g[0] < day][-25:]
        if len(recent) < 4:
            return None
        weights = np.exp([-((day - g[0]).days) / 180 for g in recent])
        gf, ga = np.average([g[1:] for g in recent], axis=0, weights=weights)
        n = len(recent)
        return (gf * n + 6 * avg) / (n + 6), (ga * n + 6 * avg) / (n + 6)

    h, a = form(home_games), form(away_games)
    if h is None or a is None:
        return None
    tilt = math.exp(max(-0.35, min(0.35, elo_diff / 800)))
    return (
        min(4.2, max(0.2, home * h[0] * a[1] / avg**2)) * tilt,
        min(4.2, max(0.2, away * a[0] * h[1] / avg**2)) / tilt,
    )


def estimate(group, home, away, day, elo):
    import numpy as np
    from quantfoot.models.kapanis_motoru import _grid, DEFAULT_RHO, market_probabilities

    def games(team):
        return [
            (t.date(), x, y) if h == team else (t.date(), y, x)
            for t, _, h, a, x, y in group.itertuples(index=False, name=None)
            if team in (h, a)
        ]

    lg = [(t.date(), x, y) for t, _, _, _, x, y in group.itertuples(index=False, name=None)]
    from quantfoot.data.elo_context import _canonical_club_key

    eh, ea = (elo.get(t, elo.get(_canonical_club_key(t))) for t in (home, away))
    diff = eh - ea if eh is not None and ea is not None else 0
    means = rates(games(home), games(away), lg, day, diff)
    if means is None:
        return {}
    p = market_probabilities(_grid(np.array([means[0]]), np.array([means[1]]), DEFAULT_RHO))
    return {k: float(v[0]) for k, v in p.items()}


def compare(first, closing, odds):
    """Compare identical contracts. Agreement is never an approval."""
    out = {}
    for keys in (("MS 1", "MS X", "MS 2"), ("2.5 Alt", "2.5 Üst"), ("KG Var", "KG Yok")):
        if not all(k in first and k in closing and k in odds for k in keys):
            continue
        picks = [max(keys, key=p.get) for p in (first, closing)]
        out[keys[0].split()[0]] = {
            "ilk": picks[0],
            "kapanis": picks[1],
            "durum": "aynı" if picks[0] == picks[1] else "farklı",
            "pazarlar": {
                k: {
                    "ilk": round(first[k], 5),
                    "kapanis": round(closing[k], 5),
                    "oran": odds[k],
                    "oran_uygun": odds[k] >= 1.30,
                }
                for k in keys
            },
        }
    return out
