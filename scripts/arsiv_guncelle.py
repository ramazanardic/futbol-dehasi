"""Bring the match archive data/matches.csv up to date from football-data.co.uk season files (user request, 21 Nov).

football-data.co.uk (free, attribution: www.football-data.co.uk) is not reachable from Turkey, so the season CSVs are
downloaded on GitHub's servers by scripts/fetch_global_odds.py into data/global_odds/latest/season_<yy><yy>/; this
script maps them to the archive's columns and appends the played matches the archive does not have yet (same
division, date and teams).

Ek ligler (28 Kas 2026): football-data.co.uk "new leagues" dosyaları (ARG, BRA, JPN, USA …) fetch_global_odds.py ile
data/global_odds/latest/new_leagues/ altına iner; kapanış ortalama/maks 1X2 oranlarıyla (AvgC*/MaxC*) arşive eklenir.
Arşivin eski ek lig satırlarında tarih bazen gün/ay ters okunmuş (12/08 → 12 Ara); çift kayıt olmasın diye eşleşmede
gün/ay ters tarih ancak aynı takım, skor ve dakika ile ve kaynak iki günü de doğrulamıyorsa denenir.

Form (Form3/5 Home/Away) yeni satırlar için arşivin kendi tanımıyla doldurulur: takımın aynı ligdeki son 3/5 maçından
topladığı puan (G=3, B=1, M=0; ev/deplasman ayrımı yok) — eski satırlarla %98/%94 birebir uyumlu. Elo sütunları boş
kalır (maç öncesi Club Elo geçmişi bu kaynakta yok); arşivi kullanan her betik bunları isteğe bağlı sayar.

    python scripts/arsiv_guncelle.py                      # football-data sezon + ESPN doldurma
    python scripts/arsiv_guncelle.py --espn-gun 14        # son 14 gün ESPN scoreboard'u tazele, sonra doldur
    python scripts/arsiv_guncelle.py --dry-run            # say, matches.csv yazma
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from pathlib import Path
import sys

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from quantfoot.data.fixture_scope import kadin_disi  # noqa: E402
from quantfoot.data.archive_quality import read_regulation_archive
from quantfoot.data.archive_team_aliases import TEAM_ALIASES
from quantfoot.data.arsiv import espn_score_status
ARCHIVE = ROOT / "data" / "matches.csv"
SEASONS = ROOT / "data" / "global_odds" / "latest"
# archive column <- football-data column(s), first one present wins
MAP = {"Division": ["Div"], "MatchTime": ["Time"], "HomeTeam": ["HomeTeam"], "AwayTeam": ["AwayTeam"],
       "FTHome": ["FTHG"], "FTAway": ["FTAG"], "FTResult": ["FTR"], "HTHome": ["HTHG"], "HTAway": ["HTAG"],
       "HTResult": ["HTR"], "HomeShots": ["HS"], "AwayShots": ["AS"], "HomeTarget": ["HST"], "AwayTarget": ["AST"],
       "HomeFouls": ["HF"], "AwayFouls": ["AF"], "HomeCorners": ["HC"], "AwayCorners": ["AC"], "HomeYellow": ["HY"],
       "AwayYellow": ["AY"], "HomeRed": ["HR"], "AwayRed": ["AR"], "OddHome": ["AvgH", "B365H"],
       "OddDraw": ["AvgD", "B365D"], "OddAway": ["AvgA", "B365A"], "MaxHome": ["MaxH"], "MaxDraw": ["MaxD"],
       "MaxAway": ["MaxA"], "Over25": ["Avg>2.5", "B365>2.5"], "Under25": ["Avg<2.5", "B365<2.5"],
       "MaxOver25": ["Max>2.5"], "MaxUnder25": ["Max<2.5"], "HandiSize": ["AHh"], "HandiHome": ["AvgAHH", "B365AHH"],
       "HandiAway": ["AvgAHA", "B365AHA"],
       # Pinnacle (28 Kas 2026; eski satırlar scripts/pinnacle_doldur.py ile geriye dolduruldu)
       "PSHome": ["PSH"], "PSDraw": ["PSD"], "PSAway": ["PSA"], "PSCHome": ["PSCH"], "PSCDraw": ["PSCD"],
       "PSCAway": ["PSCA"], "PSOver25": ["P>2.5"], "PSUnder25": ["P<2.5"], "PSCOver25": ["PC>2.5"],
       "PSCUnder25": ["PC<2.5"]}


def convert(fd: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    """football-data rows (played only) in the archive's column layout."""
    fd = fd.dropna(subset=["FTHG", "FTAG"])
    out = pd.DataFrame(index=fd.index, columns=columns)
    out["MatchDate"] = pd.to_datetime(fd["Date"], dayfirst=True, errors="coerce").dt.strftime("%Y-%m-%d")
    for col, src in MAP.items():
        have = next((s for s in src if s in fd.columns), None)
        if have and col in out.columns:
            out[col] = fd[have]
    return _numeric(out).dropna(subset=["MatchDate"])


# football-data ek lig dosya kodu -> arşiv Division kodu (fetch_global_odds.NEW_LEAGUES ile aynı)
NEW_LEAGUES = {"ARG": "ARG", "AUT": "AUT", "BRA": "BRA", "CHN": "CHN", "DNK": "DEN", "FIN": "FIN", "IRL": "IRL",
               "JPN": "JAP", "MEX": "MEX", "NOR": "NOR", "POL": "POL", "ROU": "ROM", "RUS": "RUS", "SWZ": "SUI",
               "SWE": "SWE", "USA": "USA"}
NEW_MAP = {"MatchTime": ["Time"], "HomeTeam": ["Home"], "AwayTeam": ["Away"], "FTHome": ["HG"], "FTAway": ["AG"],
           "FTResult": ["Res"], "OddHome": ["AvgCH", "PSCH", "B365CH"], "OddDraw": ["AvgCD", "PSCD", "B365CD"],
           "OddAway": ["AvgCA", "PSCA", "B365CA"], "MaxHome": ["MaxCH"], "MaxDraw": ["MaxCD"], "MaxAway": ["MaxCA"],
           "PSCHome": ["PSCH"], "PSCDraw": ["PSCD"], "PSCAway": ["PSCA"]}
FORM_COLS = ("Form3Home", "Form5Home", "Form3Away", "Form5Away")


def convert_new_league(fd: pd.DataFrame, division: str, columns: list[str]) -> pd.DataFrame:
    """football-data "new league" satırları (oynanmış) arşiv düzeninde."""
    fd = fd.dropna(subset=["HG", "AG"])
    out = pd.DataFrame(index=fd.index, columns=columns)
    out["Division"] = division
    out["MatchDate"] = pd.to_datetime(fd["Date"].astype("string").str.strip(), format="%d/%m/%Y",
                                      errors="coerce").dt.strftime("%Y-%m-%d")
    for col, src in NEW_MAP.items():
        have = next((s for s in src if s in fd.columns and fd[s].notna().any()), None)
        if have and col in out.columns:
            out[col] = fd[have]
    for c in ("HomeTeam", "AwayTeam"):
        out[c] = out[c].astype(str).str.strip()
    return _numeric(out).dropna(subset=["MatchDate"])


NUMERIC_COLS = ("FTHome", "FTAway", "HTHome", "HTAway", "HomeShots", "AwayShots", "HomeTarget", "AwayTarget",
                "HomeFouls", "AwayFouls", "HomeCorners", "AwayCorners", "HomeYellow", "AwayYellow", "HomeRed", "AwayRed",
                "OddHome", "OddDraw", "OddAway", "MaxHome", "MaxDraw", "MaxAway", "Over25", "Under25", "MaxOver25",
                "MaxUnder25", "HandiSize", "HandiHome", "HandiAway", "PSHome", "PSDraw", "PSAway", "PSCHome", "PSCDraw",
                "PSCAway", "PSOver25", "PSUnder25", "PSCOver25", "PSCUnder25")


ODDS_COLS = frozenset(("OddHome", "OddDraw", "OddAway", "MaxHome", "MaxDraw", "MaxAway",
                        "Over25", "Under25", "MaxOver25", "MaxUnder25", "HandiHome", "HandiAway",
                        "PSHome", "PSDraw", "PSAway", "PSCHome", "PSCDraw", "PSCAway",
                        "PSOver25", "PSUnder25", "PSCOver25", "PSCUnder25"))


def _numeric(out: pd.DataFrame) -> pd.DataFrame:
    """Parse numeric inputs; invalid decimal prices are missing, not playable odds."""
    for c in NUMERIC_COLS:
        if c in out.columns:
            out[c] = pd.to_numeric(out[c], errors="coerce")
            if c in ODDS_COLS:
                out[c] = out[c].where(np.isfinite(out[c]) & out[c].gt(1.0))
    return out


def _swap_day_month(dates: pd.Series) -> pd.Series:
    d = pd.to_datetime(dates, format="%Y-%m-%d", errors="coerce")
    ok = d.notna() & (d.dt.day <= 12)
    out = dates.astype(str).copy()
    out[ok] = d[ok].dt.strftime("%Y-%d-%m")
    return out


def fill_form(base: pd.DataFrame, add: pd.DataFrame) -> pd.DataFrame:
    """Yeni satırların form sütunları: aynı ligde son 3/5 maç puanı (arşiv geçmişi + yeni satırlar, tarih sırasıyla)."""
    if not len(add) or not all(c in add.columns for c in FORM_COLS):
        return add
    add = add.copy()
    hist = pd.concat([base[["Division", "MatchDate", "MatchTime", "HomeTeam", "AwayTeam", "FTHome", "FTAway"]].assign(_new=-1),
                      add[["Division", "MatchDate", "MatchTime", "HomeTeam", "AwayTeam", "FTHome", "FTAway"]]
                      .assign(_new=range(len(add)))], ignore_index=True)
    hist["_t"] = hist["MatchTime"].astype(str)
    hist = hist.sort_values(["MatchDate", "_t"], kind="stable")
    pts: dict[tuple[str, str], list[int]] = defaultdict(list)
    vals = {c: [None] * len(add) for c in FORM_COLS}
    for div, h, a, fh, fa, new in zip(hist["Division"].astype(str), _team_col(hist, "HomeTeam"),
                                      _team_col(hist, "AwayTeam"), pd.to_numeric(hist["FTHome"], errors="coerce"),
                                      pd.to_numeric(hist["FTAway"], errors="coerce"), hist["_new"]):
        if new >= 0:
            ph, pa = pts[(div, h)], pts[(div, a)]
            vals["Form3Home"][new] = float(sum(ph[-3:]))
            vals["Form5Home"][new] = float(sum(ph[-5:]))
            vals["Form3Away"][new] = float(sum(pa[-3:]))
            vals["Form5Away"][new] = float(sum(pa[-5:]))
        if pd.isna(fh) or pd.isna(fa):
            continue
        p_h, p_a = (3, 0) if fh > fa else (0, 3) if fh < fa else (1, 1)
        pts[(div, h)].append(p_h)
        pts[(div, a)].append(p_a)
    for c in FORM_COLS:
        add[c] = vals[c]
    return add


def _team_col(df: pd.DataFrame, column: str) -> pd.Series:
    names = df[column].astype(str).str.strip()
    for division, aliases in TEAM_ALIASES.items():
        mask = df["Division"].eq(division)
        if mask.any():
            names.loc[mask] = names.loc[mask].replace(aliases)
    return names


def key(df: pd.DataFrame) -> pd.Series:
    return (df["Division"].astype(str) + "|" + df["MatchDate"].astype(str) + "|" +
            _team_col(df, "HomeTeam") + "|" + _team_col(df, "AwayTeam"))


def _fixture_key(df: pd.DataFrame) -> pd.Series:
    """Exact provider minute and score; missing data cannot suppress a new result."""
    clock = df.get("MatchTime", pd.Series(index=df.index, dtype="string")).astype("string").str.strip().str.extract(r"^([0-2]\d:[0-5]\d)(?::00)?$", expand=False)
    h, a = (pd.to_numeric(df[k], errors="coerce") for k in ("FTHome", "FTAway"))
    valid = (clock.notna() & h.ge(0) & a.ge(0) & np.isfinite(h) & np.isfinite(a) &
             h.eq(np.floor(h)) & a.eq(np.floor(a)))
    return (key(df).astype("string") + "|" + clock + "|" + h.astype("float64").astype(str) + ":" + a.astype("float64").astype(str)).where(valid)


def _legacy_date_keys(ext: pd.DataFrame) -> dict:
    """Map a unique old transposition to the old archival date/fixture key."""
    # The legacy cohort ends in 2024. Never try date transposition for fresh rows.
    ext = ext.loc[ext["MatchDate"].astype(str).lt("2025-01-01")].copy()
    alt = _swap_day_month(ext["MatchDate"])
    ext = ext.loc[alt.ne(ext["MatchDate"].astype(str))]
    found = defaultdict(list)
    for candidate, old in zip(_fixture_key(ext.assign(MatchDate=alt.loc[ext.index])), key(ext)):
        if pd.notna(candidate):
            found[candidate].append(old)
    return {fixture: old[0] for fixture, old in found.items() if len(old) == 1}


# ESPN skor doldurma (28 Kas 2026): football-data bazı ligleri haftalarca güncellemiyor (P1 08 Kas'ta, RUS 02 Ağu'da
# kaldı). Bu ligler için data/arsiv/maclar.csv.gz'deki ESPN skorları (scripts/espn_lig_tara.py) football-data'nın son
# gününden SONRASI için eklenir: yalnız tarih, takımlar, tam skor; oran / İY / şut boş kalır, Source="espn".
# Aynı maç sonradan football-data'da çıkarsa (±1 gün, aynı takımlar) ESPN satırı silinip football-data satırı yazılır.
ARSIV_MACLAR = ROOT / "data" / "arsiv" / "maclar.csv.gz"
ESPN_ALIAS = {
    "P1": {"Braga": "Sp Braga", "C.D. Nacional": "Nacional", "FC Famalicao": "Famalicao", "FC Porto": "Porto",
           "Sporting CP": "Sp Lisbon", "Vitória de Guimaraes": "Guimaraes", "Vitoria de Guimaraes": "Guimaraes",
           "Académico de Viseu": "Academico Viseu", "Academico de Viseu": "Academico Viseu"},
    "RUS": {"Akron Tolyatti": "Akron Togliatti", "Dinamo Moscow": "Dynamo Moscow", "FC Baltika Kaliningrad": "Baltika",
            "Gazovik Orenburg": "Orenburg", "Krylia Sovetov": "Krylya Sovetov", "Nizhny Novgorod": "Pari NN",
            "Rostov": "FK Rostov", "Zenit St Petersburg": "Zenit"},
}
# football-data 38 liginin ESPN karşılığı (espn_ligler.csv + maclar.csv.gz'de olan slug'lar).
# ESPN'de olmayan arşiv ligleri (IRL, SUI, FIN, POL, ROM, SC2, SC3) doldurulamaz — belge: data/arsiv/BENIOKU.md.
ESPN_FILL = {
    "E0": "espn/eng.1", "E1": "espn/eng.2", "E2": "espn/eng.3", "E3": "espn/eng.4", "EC": "espn/eng.5",
    "SP1": "espn/esp.1", "SP2": "espn/esp.2", "D1": "espn/ger.1", "D2": "espn/ger.2",
    "I1": "espn/ita.1", "I2": "espn/ita.2", "F1": "espn/fra.1", "F2": "espn/fra.2",
    "N1": "espn/ned.1", "B1": "espn/bel.1", "P1": "espn/por.1", "T1": "espn/tur.1", "G1": "espn/gre.1",
    "SC0": "espn/sco.1", "SC1": "espn/sco.2", "AUT": "espn/aut.1", "DEN": "espn/den.1",
    "NOR": "espn/nor.1", "SWE": "espn/swe.1", "RUS": "espn/rus.1", "ARG": "espn/arg.1",
    "BRA": "espn/bra.1", "CHN": "espn/chn.1", "MEX": "espn/mex.1", "USA": "espn/usa.1", "JAP": "espn/jpn.1",
}
ESPN_RECENT = ROOT / "data" / "arsiv" / "espn_son_gunler.jsonl.gz"  # günlük tazeleme önbelleği (git'te yok)
ESPN_LIGLER = ROOT / "data" / "arsiv" / "espn_ligler.csv"


def _source(df: pd.DataFrame) -> pd.Series:
    return df["Source"].astype("string").fillna("").astype(str) if "Source" in df.columns else pd.Series("", index=df.index)


def _norm_team(name: str) -> str:
    from quantfoot.data.ad_anahtari import sikisik_anahtar

    return sikisik_anahtar(name)


_TEAM_AFFIX = (
    "footballclub", "soccerclub", "deportivo", "sporting", "athletic", "hotspur", "wanderers", "rovers",
    "united", "town", "city", "albion", "county", "calcio", "club", "afc", "cfc", "sfc", "rfc",
    "vfl", "vfb", "vfr", "bsc", "tsv", "sv", "fc", "cf", "sc", "fk", "bk", "if", "sk", "ac", "as", "cd", "rc",
    "ud", "rcd", "the",
)


def _core_team(name: str) -> str:
    import re
    n = _norm_team(name)
    n = re.sub(r"^\d+", "", n)  # "1. FC Heidenheim 1846" -> fcheidenheim1846
    changed = True
    while changed and n:
        changed = False
        for a in _TEAM_AFFIX:
            if n.startswith(a) and len(n) - len(a) >= 4:
                n, changed = n[len(a):], True
                break
            if n.endswith(a) and len(n) - len(a) >= 4:
                n, changed = n[:-len(a)], True
                break
    n = re.sub(r"\d+$", "", n)
    return n


def resolve_espn_team(name: str, known: set[str], alias: dict[str, str] | None = None) -> str | None:
    """ESPN takım adını arşiv adına çevir. Eşleşme yoksa veya birden fazla adaya düşerse None (uydurma yok)."""
    if not name:
        return None
    if alias and name in alias and alias[name] in known:
        return alias[name]
    if name in known:
        return name
    n = _norm_team(name)
    hits = [k for k in known if _norm_team(k) == n]
    if len(hits) == 1:
        return hits[0]
    core = _core_team(name)
    if len(core) >= 5:
        hits = [k for k in known if _core_team(k) == core]
        if len(hits) == 1:
            return hits[0]
        # "Doncaster Rovers" -> "Doncaster": arşiv adı ESPN adının çekirdeği (eşsiz)
        hits = [k for k in known if _norm_team(k) == core or _core_team(k) == core]
        if len(hits) == 1:
            return hits[0]
    return None


def _espn_rows_from_maclar(maclar: Path, comps: set[str]) -> pd.DataFrame:
    cols = ["tarih", "yarisma", "ev", "dep", "hg", "ag", "durum"]
    if not maclar.exists():
        return pd.DataFrame(columns=cols)
    return read_regulation_archive(maclar, competitions=comps)[cols]


def _espn_rows_from_recent(son: Path, comps: set[str]) -> pd.DataFrame:
    """espn_lig_tara / tazeleme biçimi: {d,l,h,a,hg,ag,st} (l = slug)."""
    import gzip
    import json
    cols = ["tarih", "yarisma", "ev", "dep", "hg", "ag", "durum"]
    if not son or not Path(son).exists():
        return pd.DataFrame(columns=cols)
    rows = []
    opener = gzip.open if str(son).endswith(".gz") else open
    with opener(son, "rt", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                r = json.loads(line)
            except ValueError:
                continue
            slug = str(r.get("l") or r.get("slug") or "")
            yarisma = slug if slug.startswith("espn/") else (f"espn/{slug}" if slug else "")
            st = espn_score_status(r.get("st") or r.get("durum"))
            if yarisma not in comps or st != "FT":
                continue
            try:
                rows.append({"tarih": str(r.get("d") or r.get("tarih") or ""), "yarisma": yarisma,
                             "ev": r.get("h") or r.get("ev"), "dep": r.get("a") or r.get("dep"),
                             "hg": int(r.get("hg")), "ag": int(r.get("ag")),
                             "durum": st})
            except (KeyError, TypeError, ValueError):
                continue
    return pd.DataFrame(rows, columns=cols) if rows else pd.DataFrame(columns=cols)


def load_espn_results(maclar: Path = ARSIV_MACLAR, son: Path | None = ESPN_RECENT) -> pd.DataFrame:
    comps = set(ESPN_FILL.values())
    parts = [_espn_rows_from_maclar(maclar, comps), _espn_rows_from_recent(son, comps)]
    parts = [p for p in parts if len(p)]
    if not parts:
        return _espn_rows_from_maclar(maclar, comps)
    a = pd.concat(parts, ignore_index=True)
    a = a.dropna(subset=["tarih", "ev", "dep", "hg", "ag"])
    return a.drop_duplicates(["yarisma", "tarih", "ev", "dep"], keep="last")


def espn_fill(base: pd.DataFrame, columns: list[str], maclar: Path = ARSIV_MACLAR,
              son: Path | None = ESPN_RECENT) -> pd.DataFrame:
    """football-data'nın son gününden sonraki ESPN skorları (yalnız eşlenen takımlar) arşiv düzeninde."""
    if "Source" not in columns:
        return pd.DataFrame(columns=columns)
    a = load_espn_results(maclar, son)
    if a.empty:
        return pd.DataFrame(columns=columns)
    fd = base[_source(base) == ""]
    out = []
    for div, comp in ESPN_FILL.items():
        mine = fd[fd["Division"] == div]
        if mine.empty:
            continue
        last = str(mine["MatchDate"].max())
        recent = mine[mine["MatchDate"] >= f"{int(last[:4]) - 1}{last[4:]}"]
        known = set(recent["HomeTeam"].astype(str)) | set(recent["AwayTeam"].astype(str))
        alias = ESPN_ALIAS.get(div, {})
        x = a[(a.yarisma == comp) & (a.tarih.astype(str) > last)]
        for t, ev, dep, hg, ag in zip(x.tarih, x.ev, x.dep, x.hg, x.ag):
            h, w = resolve_espn_team(ev, known, alias), resolve_espn_team(dep, known, alias)
            if not h or not w:
                continue  # eşlenemeyen takım: satır yazılmaz (uydurma eşleşme yok)
            hg, ag = int(hg), int(ag)
            out.append({"Division": div, "MatchDate": str(t), "HomeTeam": h, "AwayTeam": w, "FTHome": hg, "FTAway": ag,
                        "FTResult": "H" if hg > ag else "A" if hg < ag else "D", "Source": "espn"})
    return pd.DataFrame(out, columns=columns) if out else pd.DataFrame(columns=columns)


def refresh_espn_days(days: int, out: Path = ESPN_RECENT, fetch_day=None, ligler: Path = ESPN_LIGLER) -> int:
    """Son ``days`` günün ESPN /soccer/all scoreboard'unu indirir (günde 1 istek), ``out`` jsonl.gz yazar."""
    import datetime as dt
    import gzip
    import json
    import time

    if days <= 0:
        return 0
    if fetch_day is None:
        import importlib.util
        import requests
        ev = ROOT / "scripts" / "arsiv_espn_tara.py"
        spec = importlib.util.spec_from_file_location("arsiv_espn_tara_rutin", ev)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        sess = requests.Session()
        sess.headers.update({"User-Agent": "QuantFoot/3.0 (kisisel futbol arastirmasi; dusuk hizli okuma)"})

        def fetch_day(day, session=sess):  # noqa: N803
            return mod.fetch_day(day, session)
    id_to_slug = {}
    if Path(ligler).exists():
        import csv
        with Path(ligler).open(encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                if row.get("id") and row.get("slug"):
                    id_to_slug[str(row["id"])] = row["slug"]
    today = dt.date.today()
    onceki: dict[str, list[dict]] = {}  # okunamayan gün boş sayılmasın: önceki kaydı koru
    if Path(out).exists():
        try:
            with gzip.open(out, "rt", encoding="utf-8") as fh:
                for line in fh:
                    r = json.loads(line)
                    onceki.setdefault(str(r.get("d") or ""), []).append(r)
        except (OSError, ValueError, EOFError):
            onceki = {}
    rows = []
    for i in range(days, 0, -1):
        day = today - dt.timedelta(days=i - 1)
        payload = fetch_day(day)
        if payload is None:
            rows.extend(onceki.get(str(day), []))
            continue
        events = payload if isinstance(payload, list) else []
        # fetch_day in arsiv_espn_tara returns compact list already
        for r in events or []:
            lid = str(r.get("l") or "")
            slug = lid if lid and not lid.isdigit() else id_to_slug.get(lid, "")
            if not slug:
                continue
            rec = dict(r)
            rec["l"] = slug
            rec["d"] = rec.get("d") or str(day)
            rows.append(rec)
        time.sleep(0.15)
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(out, "wt", encoding="utf-8") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    return len(rows)


def _near_keys(df: pd.DataFrame) -> pd.Series:
    """±1 gün toleranslı eşleşme için (lig, ev, dep, gün sayısı)."""
    d = pd.to_datetime(df["MatchDate"], errors="coerce")
    return df["Division"].astype(str) + "|" + _team_col(df, "HomeTeam") + "|" + _team_col(df, "AwayTeam"), d


def _drop_lines(archive: Path, drop: set[int]) -> None:
    """Veri satırı indekslerini (0 tabanlı) metin düzeyinde siler; diğer satırlar bayt bayt aynı kalır."""
    lines = archive.read_text(encoding="utf-8").split("\n")
    # pandas boş satırları atlar: veri indeksi yalnız boş olmayan satırlarda ilerler (tarihsel boş satır kaydırmasın)
    keep, j = [lines[0]], 0
    for ln in lines[1:]:
        if ln.strip() == "":
            keep.append(ln)
            continue
        if j not in drop:
            keep.append(ln)
        j += 1
    archive.write_text("\n".join(keep), encoding="utf-8")


def update(archive: Path = ARCHIVE, seasons: Path = SEASONS, *, fill_form_cols: bool = True,
           maclar: Path = ARSIV_MACLAR, son: Path | None = ESPN_RECENT, dry_run: bool = False) -> int:
    base = kadin_disi(pd.read_csv(archive, low_memory=False))
    src = _source(base)
    is_espn = src == "espn"
    seen = set(key(base[~is_espn]))
    ext = base[base["Division"].isin(set(NEW_LEAGUES.values())) & ~is_espn]
    legacy_dates = _legacy_date_keys(ext) if len(ext) else {}
    espn_rows = base[is_espn]
    ek, ed = _near_keys(espn_rows)
    espn_by_pair: dict[str, list[tuple[int, pd.Timestamp]]] = defaultdict(list)
    for i, k, d in zip(espn_rows.index, ek, ed):
        espn_by_pair[k].append((i, d))
    replaced: set[int] = set()

    def _take(rows: pd.DataFrame, *, reconcile_legacy: bool = False) -> pd.DataFrame:
        if reconcile_legacy and legacy_dates:
            provider_days = set(key(rows))
            old = _fixture_key(rows).map(legacy_dates)
            rows = rows[~(old.notna() & ~old.isin(provider_days))]
        rows = rows[~key(rows).isin(seen)]
        rows = rows[~key(rows).duplicated()]
        seen.update(key(rows))
        rk, rd = _near_keys(rows)
        for k, d in zip(rk, rd):
            for i, d0 in espn_by_pair.get(k, []):
                if pd.notna(d) and pd.notna(d0) and abs((d - d0).days) <= 1:
                    replaced.add(i)
        return rows

    new = []
    for f in sorted((seasons / "new_leagues").glob("*.csv")):
        div = NEW_LEAGUES.get(f.stem)
        if not div:
            continue
        try:
            fd = pd.read_csv(f, encoding="utf-8", on_bad_lines="skip")
        except (OSError, ValueError, pd.errors.ParserError):
            continue
        if not {"Date", "Home", "Away", "HG", "AG"} <= set(fd.columns):
            continue
        new.append(_take(convert_new_league(fd, div, list(base.columns)), reconcile_legacy=True))
    for f in sorted(seasons.glob("season_*/*.csv")):
        try:
            fd = pd.read_csv(f, encoding="utf-8", on_bad_lines="skip")
        except (OSError, ValueError, pd.errors.ParserError):
            continue
        if not {"Div", "Date", "HomeTeam", "AwayTeam", "FTHG", "FTAG"} <= set(fd.columns):
            continue
        new.append(_take(convert(fd, list(base.columns))))
    # ESPN: football-data'da olmayan, mevcut ESPN satırı da olmayan maçlar
    kept_base = base.drop(index=list(replaced))
    es = espn_fill(kept_base, list(base.columns), maclar, son=son)
    if len(es):
        fd_pairs = defaultdict(list)
        for x in [kept_base[_source(kept_base) == ""], *[y for y in new if len(y)]]:
            xk, xd = _near_keys(x)
            for k, d in zip(xk, xd):
                fd_pairs[k].append(d)
        have_espn = set(key(kept_base[_source(kept_base) == "espn"]))
        sk, sd = _near_keys(es)
        ok = [key(es).iloc[j] not in have_espn and not any(pd.notna(d0) and abs((d - d0).days) <= 1 for d0 in fd_pairs.get(k, []))
              for j, (k, d) in enumerate(zip(sk, sd))]
        new.append(es[ok])
    new = [x for x in new if len(x)]
    add = pd.concat(new, ignore_index=True) if new else pd.DataFrame(columns=base.columns)
    add = _sema_kapisi(add)
    if dry_run:
        return len(add)
    if replaced:
        _drop_lines(archive, {base.index.get_loc(i) for i in replaced})
    if len(add):  # appended at the end, the existing rows stay byte for byte as they are
        add = add.sort_values(["MatchDate", "Division"], kind="stable").reset_index(drop=True)
        if fill_form_cols:
            add = fill_form(kept_base, add)
        with archive.open("a", encoding="utf-8", newline="") as fh:
            add.to_csv(fh, index=False, header=False, lineterminator="\n")
    return len(add)


def _sema_kapisi(add: pd.DataFrame) -> pd.DataFrame:
    """Yeni satırları ``quantfoot.data.sema`` kapısından geçirir.

    Kaynağın bozuk 1X2 fiyatı (marj %97–%125 dışı ya da 1,01 altı; ör. ek liglerde 3,80 / 3,50 / 11,88) maçı silmez,
    yalnız o fiyat hücrelerini boşaltır. Bozuk şut, korner ya da kart hücresi de öyle: maç ve skoru korunur
    (29 Eki 2026 Fiorentina - Atalanta 2-2, "şut 2, isabetli 5" yüzünden arşive hiç girmiyordu). Yine şemadan geçmeyen
    satır (tutarsız skor, aynı takım vb.) eklenmez.
    """
    if not len(add):
        return add
    from quantfoot.data.sema import MARJ_ARALIGI, MacSatiri, satir_hatasi

    add = add.copy()
    for ana, en_iyi in ((("OddHome", "OddDraw", "OddAway"), ("MaxHome", "MaxDraw", "MaxAway")),):
        for grup in (ana, en_iyi):
            if not set(grup) <= set(add.columns):
                continue
            o = add[list(grup)].apply(pd.to_numeric, errors="coerce")
            tam = o.notna().all(axis=1)
            marj = (1.0 / o).sum(axis=1)
            bozuk = tam & ((o.min(axis=1) < 1.01) | (marj < MARJ_ARALIGI[0]) | (marj > MARJ_ARALIGI[1]))
            if bozuk.any():
                add.loc[bozuk, list(grup)] = np.nan
                print(f"şema: {int(bozuk.sum())} satırda bozuk {grup[0][:3]} 1X2 fiyatı boşaltıldı (maç korunur)")
    for sut, isabet in (("HomeShots", "HomeTarget"), ("AwayShots", "AwayTarget")):
        if {sut, isabet} <= set(add.columns):
            a, b = (pd.to_numeric(add[k], errors="coerce") for k in (sut, isabet))
            add.loc[b > a, [sut, isabet]] = np.nan
    for k in ("HomeShots", "AwayShots", "HomeTarget", "AwayTarget", "HomeCorners", "AwayCorners", "HomeFouls", "AwayFouls",
              "HomeYellow", "AwayYellow", "HomeRed", "AwayRed"):
        if k in add.columns:
            add.loc[pd.to_numeric(add[k], errors="coerce") < 0, k] = np.nan
    hatali = [i for i, r in zip(add.index, add.to_dict("records")) if satir_hatasi(MacSatiri, r)]
    if hatali:
        print(f"şema: {len(hatali)} satır şemadan geçmedi, eklenmedi")
        add = add.drop(index=hatali)
    return add


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--espn-gun", type=int, default=0, metavar="N",
                    help="Son N gün ESPN scoreboard'unu tazele (data/arsiv/espn_son_gunler.jsonl.gz), sonra doldur")
    ap.add_argument("--dry-run", action="store_true", help="Yeni satır sayısını yaz, matches.csv'ye dokunma")
    args = ap.parse_args(argv)
    if args.espn_gun:
        k = refresh_espn_days(args.espn_gun)
        print(f"ESPN tazeleme: {k} skor satırı -> {ESPN_RECENT}")
    n = update(dry_run=args.dry_run)
    if not args.dry_run:
        from quantfoot.data.xg_arsiv import fd_xg_yenile

        print(f"football-data xG: {fd_xg_yenile()}")
    print(f"arşiv: {n} yeni maç {'adayı (yazılmadı)' if args.dry_run else 'eklendi'} -> {ARCHIVE}")


if __name__ == "__main__":
    main()
