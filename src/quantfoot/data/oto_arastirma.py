"""Günün maçları için ücretsiz yerel arşiv ve açık kaynaklardan otomatik ön araştırma.

Kurallar (AGENTS.md):
- Yalnız tarih öncesi (``MatchDate < day``) doğrulanmış arşiv, FPL ve herkese açık ESPN verisini kullanır.
- Bulunamayan başlıkları asla tahminle doldurmaz (boş bırakır ki yapay zekâ web araması tamamlasın).
- Kullanıcı veya yapay zekâ tarafından daha önce doldurulmuş ``arastirma.json`` alanlarının üzerine YAZMAZ.
- Her doldurulan başlığa/kayda kaynak ve tarih ekler; ``kadro_kontrol.kadro_karar`` için risk girdisi hazırlar.
"""

from __future__ import annotations

from quantfoot.data.fixture_scope import excluded, is_women_match, kadin_disi
import datetime as dt
import gzip
import json
import logging
import math
import os
from pathlib import Path
from typing import Any, Mapping, Sequence

import numpy as np
import pandas as pd

from quantfoot.data.fixture_identity import MAX_GAP_MINUTES, fixture_similarity
from quantfoot.data.fixture_time import fixture_time
from quantfoot.data.match_dossier import select_named_fixture
from quantfoot.data.sezon import season_code, season_start
from quantfoot.paths import REPO_ROOT

log = logging.getLogger(__name__)

TSI = dt.timezone(dt.timedelta(hours=3))
UNDERSTAT_LOOKBACK_DAYS = 120
_EMPTY_COLS = (
    "MatchDate", "Division", "HomeTeam", "AwayTeam", "FTHome", "FTAway", "FTResult",
    "HomeShots", "AwayShots", "HomeTarget", "AwayTarget",
    "HomeCorners", "AwayCorners", "HomeYellow", "AwayYellow", "HomeRed", "AwayRed",
)


_season_code = season_code


def legacy_archive_day(day: dt.date, observed_at: dt.datetime | None) -> dt.date:
    """Bound date-only data by both the report day and the UTC decision day."""
    if observed_at is None:
        return day
    if observed_at.tzinfo is None or observed_at.utcoffset() is None:
        raise ValueError("Archive observation requires a timezone")
    return min(day, observed_at.astimezone(dt.timezone.utc).date())


def load_archive_history(data_root: Path | str = REPO_ROOT / "data", before_day: dt.date | None = None,
                         min_year: int = 2021) -> pd.DataFrame:
    """``matches.csv`` + varsa güncel ``season_XXXX/*.csv`` arşivini tek temiz tabloda birleştirir."""
    root = Path(data_root)
    frames: list[pd.DataFrame] = []
    matches_csv = root / "matches.csv"
    if matches_csv.is_file():
        header = list(pd.read_csv(matches_csv, nrows=0).columns)
        cols = [c for c in _EMPTY_COLS if c in header]
        if {"MatchDate", "HomeTeam", "AwayTeam", "FTHome", "FTAway"} <= set(cols):
            df = pd.read_csv(matches_csv, usecols=cols, low_memory=False)
            df["MatchDate"] = pd.to_datetime(df["MatchDate"], errors="coerce")
            df = df.dropna(subset=["MatchDate", "HomeTeam", "AwayTeam", "FTHome", "FTAway"])
            df = df[df["MatchDate"] >= pd.Timestamp(f"{min_year}-01-01")]
            frames.append(df)

    season_dir = root / "global_odds" / "latest" / f"season_{_season_code(before_day or dt.date.today())}"
    if not season_dir.is_dir():
        # Y26: güncel sezon klasörü yoksa sezon içi form sessizce eksik kalmasın.
        log.warning("Güncel sezon klasörü yok: %s (yalnız matches.csv kullanılıyor)", season_dir)
    else:
        rename = {
            "Div": "Division", "Date": "MatchDate", "FTHG": "FTHome", "FTAG": "FTAway", "FTR": "FTResult",
            "HS": "HomeShots", "AS": "AwayShots", "HST": "HomeTarget", "AST": "AwayTarget",
            "HC": "HomeCorners", "AC": "AwayCorners", "HY": "HomeYellow", "AY": "AwayYellow",
            "HR": "HomeRed", "AR": "AwayRed",
        }
        for csv_path in sorted(season_dir.glob("*.csv")):
            try:
                sdf = pd.read_csv(csv_path, low_memory=False).rename(columns=rename)
            except Exception:  # noqa: BLE001
                continue
            if "Division" not in sdf:
                sdf["Division"] = csv_path.stem
            if not {"MatchDate", "HomeTeam", "AwayTeam", "FTHome", "FTAway"} <= set(sdf.columns):
                continue
            sdf["MatchDate"] = pd.to_datetime(sdf["MatchDate"], dayfirst=True, format="mixed", errors="coerce")
            sdf = sdf.dropna(subset=["MatchDate", "HomeTeam", "AwayTeam", "FTHome", "FTAway"])
            keep = [c for c in _EMPTY_COLS if c in sdf.columns]
            frames.append(sdf[keep])

    if not frames:
        return pd.DataFrame(columns=list(_EMPTY_COLS))
    out = kadin_disi(pd.concat(frames, ignore_index=True))
    for col in _EMPTY_COLS:
        if col not in out:
            out[col] = np.nan
    for col in ("FTHome", "FTAway", "HomeShots", "AwayShots", "HomeTarget", "AwayTarget",
                "HomeCorners", "AwayCorners", "HomeYellow", "AwayYellow", "HomeRed", "AwayRed"):
        out[col] = pd.to_numeric(out[col], errors="coerce")
    out = out.dropna(subset=["MatchDate", "HomeTeam", "AwayTeam", "FTHome", "FTAway"])
    if before_day is not None:
        out = out[out["MatchDate"].dt.date < before_day]
    out["_day"] = out["MatchDate"].dt.strftime("%Y-%m-%d")
    out = out.sort_values(["MatchDate", "Division", "HomeTeam"], kind="stable")
    # Preserve the competition and quarantine conflicting final scores before
    # preferring the later source for duplicate copies of an identical score.
    identity = ["_day", "Division", "HomeTeam", "AwayTeam"]
    out = out.drop_duplicates(identity + ["FTHome", "FTAway"], keep="last")
    out = out.drop_duplicates(identity, keep=False).drop(columns=["_day"])
    return out.reset_index(drop=True)


def load_understat_xg(data_root: Path | str = REPO_ROOT / "data", before_day: dt.date | None = None) -> pd.DataFrame:
    path = Path(data_root) / "xg" / "understat_maclar.csv.gz"
    if not path.is_file():
        return pd.DataFrame()
    try:
        with gzip.open(path, "rt", encoding="utf-8") as f:
            df = pd.read_csv(f, low_memory=False)
    except Exception:  # noqa: BLE001
        return pd.DataFrame()
    native = {"tarih", "div", "ev_fd", "dep_fd", "ev_xg", "dep_xg"}
    if native <= set(df.columns):
        df = df.rename(columns={"tarih": "date", "ev_fd": "home", "dep_fd": "away",
                                "ev_xg": "home_xg", "dep_xg": "away_xg"})
    date_col = "date" if "date" in df else "MatchDate" if "MatchDate" in df else None
    keys = ["_dt", "div", "home", "away"]
    values = ["home_xg", "away_xg"]
    if not date_col or not set(keys[1:] + values) <= set(df.columns):
        return pd.DataFrame()
    df["_dt"] = pd.to_datetime(df[date_col], errors="coerce", utc=True).dt.normalize()
    for col in values:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=keys + values)
    df = df[(df[values] >= 0).all(axis=1) & np.isfinite(df[values]).all(axis=1)]
    for col in ("div", "home", "away"):
        df = df[df[col].map(lambda value: isinstance(value, str) and bool(value.strip()))]
    if before_day is not None:
        start = before_day - dt.timedelta(days=UNDERSTAT_LOOKBACK_DAYS)
        df = df[(df["_dt"].dt.date >= start) & (df["_dt"].dt.date < before_day)]
    df = df.drop_duplicates(keys + values).drop_duplicates(keys, keep=False)
    return df.sort_values("_dt", kind="stable").reset_index(drop=True)


def load_elo_map(data_root: Path | str = REPO_ROOT / "data") -> dict[str, float]:
    path = Path(data_root) / "clubelo_fallback.json"
    if not path.is_file():
        return {}
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return {}
    if isinstance(raw, dict):
        if isinstance(raw.get("ratings"), dict):
            return {str(k): float(v) for k, v in raw["ratings"].items() if isinstance(v, (int, float))}
        out: dict[str, float] = {}
        for k, v in raw.items():
            if isinstance(v, (int, float)):
                out[str(k)] = float(v)
            elif isinstance(v, dict) and isinstance(v.get("elo"), (int, float)):
                out[str(k)] = float(v["elo"])
        return out
    return {}


def match_archive_team(name: str, pool: Sequence[str] | set[str], min_sim: float = 0.82) -> str | None:
    if not name or not pool:
        return None
    if name in pool:
        return name
    scores = sorted(((fixture_similarity(name, cand), cand) for cand in set(pool)), reverse=True)
    if scores[0][0] < min_sim:
        return None
    if len(scores) > 1 and scores[0][0] - scores[1][0] < .04:
        return None
    return scores[0][1]


_DIV_COUNTRY = {
    "E0": "ENG", "E1": "ENG", "E2": "ENG", "E3": "ENG", "EC": "ENG",
    "SC0": "SCO", "SC1": "SCO", "SC2": "SCO", "SC3": "SCO",
    "D1": "GER", "D2": "GER",
    "I1": "ITA", "I2": "ITA",
    "SP1": "ESP", "SP2": "ESP",
    "F1": "FRA", "F2": "FRA",
    # Domestic cups: their clubs are rated in the country's league archives. Without these the cup code was its
    # own "country", no club was found and corners/cards were skipped (17 Ara 2026: League Cup, Copa del Rey).
    "england/eflcup": "ENG", "espn/eng.league_cup": "ENG", "espn/eng.fa": "ENG", "espn/eng.trophy": "ENG",
    "espn/esp.copa_del_rey": "ESP", "espana/cup": "ESP",
    "espn/ita.coppa_italia": "ITA", "italy/cup": "ITA",
    "espn/ger.dfb_pokal": "GER", "espn/fra.coupe_de_france": "FRA",
}


def div_country(div: str | None) -> str | None:
    if not div:
        return None
    d = str(div).strip()
    if not d:
        return None
    return _DIV_COUNTRY.get(d, d)


def _resolve_teams(
    df: pd.DataFrame,
    home: str,
    away: str,
    league: str | None,
    *,
    nesine_league: str | None = None,
) -> tuple[str | None, str | None, str | None]:
    if df.empty:
        return None, None, league
    eff_league = league
    if not eff_league and nesine_league:
        from quantfoot.data.engine_archive import primary_division

        eff_league = primary_division(nesine_league)
    last_div = dict(zip(df["HomeTeam"], df["Division"])) | dict(zip(df["AwayTeam"], df["Division"]))
    if eff_league:
        sub = df[df["Division"] == eff_league]
        if not sub.empty:
            pool = set(sub["HomeTeam"]) | set(sub["AwayTeam"])
            h = match_archive_team(home, pool, min_sim=0.80)
            a = match_archive_team(away, pool, min_sim=0.80)
            if h and a and h != a:
                return h, a, eff_league
        c_grp = div_country(eff_league)
        if c_grp:
            c_sub = df[df["Division"].map(div_country) == c_grp]
            if not c_sub.empty:
                c_pool = set(c_sub["HomeTeam"]) | set(c_sub["AwayTeam"])
                h = match_archive_team(home, c_pool, min_sim=0.86)
                a = match_archive_team(away, c_pool, min_sim=0.86)
                if h and a and h != a:
                    return h, a, eff_league
        return None, None, eff_league
    recent_pool = set(df.tail(25000)["HomeTeam"]) | set(df.tail(25000)["AwayTeam"])
    h = match_archive_team(home, recent_pool, min_sim=0.88)
    a = match_archive_team(away, recent_pool, min_sim=0.88)
    if not h or not a or h == a:
        return None, None, league
    ch, ca = div_country(last_div.get(h)), div_country(last_div.get(a))
    if not ch or ch != ca:
        return None, None, league
    if not league:
        mask = (df["HomeTeam"] == h) | (df["AwayTeam"] == a)
        divs = df.loc[mask, "Division"].dropna()
        if not divs.empty:
            league = str(divs.iloc[-1])
    return h, a, league


def _team_games(df: pd.DataFrame, team: str) -> pd.DataFrame:
    m = df[(df["HomeTeam"] == team) | (df["AwayTeam"] == team)].copy()
    if m.empty:
        return m
    is_h = m["HomeTeam"] == team
    m["is_home"] = is_h
    m["opp"] = np.where(is_h, m["AwayTeam"], m["HomeTeam"])
    m["gf"] = np.where(is_h, m["FTHome"], m["FTAway"]).astype(int)
    m["ga"] = np.where(is_h, m["FTAway"], m["FTHome"]).astype(int)
    m["res"] = np.where(m["gf"] > m["ga"], "G", np.where(m["gf"] == m["ga"], "B", "M"))
    m["sh"] = np.where(is_h, m["HomeShots"], m["AwayShots"])
    m["st"] = np.where(is_h, m["HomeTarget"], m["AwayTarget"])
    m["sa"] = np.where(is_h, m["AwayShots"], m["HomeShots"])
    m["sta"] = np.where(is_h, m["AwayTarget"], m["HomeTarget"])
    return m.sort_values("MatchDate", kind="stable")


def _format_form(team_label: str, g: pd.DataFrame, n: int = 5) -> str:
    if g.empty:
        return ""
    tail = g.tail(n)
    seq = " ".join(tail["res"].tolist())
    gf, ga = int(tail["gf"].sum()), int(tail["ga"].sum())
    recents = ", ".join(
        f"{r.MatchDate:%d.%m} {r.opp} {r.gf}-{r.ga}{' (E)' if r.is_home else ' (D)'}"
        for r in tail.iloc[::-1].itertuples(index=False)
    )
    return f"{team_label} son {len(tail)} [{seq}] {gf}:{ga} ({recents})"


def _format_venue_split(team_label: str, g: pd.DataFrame, season_dt: dt.date, *, is_home: bool) -> str:
    sub = g[(g["MatchDate"].dt.date >= season_dt) & (g["is_home"] == is_home)]
    if len(sub) < 2:
        return ""
    w = int((sub["res"] == "G").sum())
    d = int((sub["res"] == "B").sum())
    l = int((sub["res"] == "M").sum())
    gf, ga = int(sub["gf"].sum()), int(sub["ga"].sum())
    side = "iç saha" if is_home else "deplasman"
    ppg = (3 * w + d) / len(sub)
    return f"{team_label} {side}: {len(sub)} maç {w}G-{d}B-{l}M ({gf}:{ga}, {ppg:.2f} p/maç)"


def _league_table(df_season: pd.DataFrame) -> list[dict[str, Any]]:
    stats: dict[str, list[int]] = {}  # [O, G, B, M, AG, YG, P]
    for r in df_season.itertuples(index=False):
        hg, ag = int(r.FTHome), int(r.FTAway)
        for tm, gf, ga in ((r.HomeTeam, hg, ag), (r.AwayTeam, ag, hg)):
            st = stats.setdefault(tm, [0, 0, 0, 0, 0, 0, 0])
            st[0] += 1
            st[4] += gf
            st[5] += ga
            if gf > ga:
                st[1] += 1
                st[6] += 3
            elif gf == ga:
                st[2] += 1
                st[6] += 1
            else:
                st[3] += 1
    rows = [{"team": k, "o": v[0], "g": v[1], "b": v[2], "m": v[3], "gf": v[4], "ga": v[5],
             "av": v[4] - v[5], "p": v[6]} for k, v in stats.items()]
    rows.sort(key=lambda r: (-r["p"], -r["av"], -r["gf"], r["team"]))
    for i, r in enumerate(rows, 1):
        r["sira"] = i
    return rows


def _fetch_espn_scoreboard(day: dt.date) -> dict[str, Any] | None:
    if os.environ.get("PYTEST_CURRENT_TEST") or os.environ.get("QF_WEB_RESEARCH") == "0":
        return None
    try:
        from quantfoot.data.web_research import CACHE, ESPN_SB, Http

        http = Http(cache_dir=CACHE, timeout=8)
        data = http.get("ESPN scoreboard", ESPN_SB, params={"dates": day.strftime("%Y%m%d")}, ttl=5400)
        return data if isinstance(data, dict) else None
    except Exception:  # noqa: BLE001
        return None


def _espn_day_index(payload: dict[str, Any] | None) -> list[dict[str, Any]]:
    out = []
    for ev in (payload or {}).get("events") or []:
        comp = (ev.get("competitions") or [{}])[0]
        cs = {c.get("homeAway"): c for c in comp.get("competitors") or []}
        h, a = cs.get("home") or {}, cs.get("away") or {}
        hn = (h.get("team") or {}).get("displayName")
        an = (a.get("team") or {}).get("displayName")
        if not hn or not an or excluded(ev) or excluded(ev.get("season") or {}) or excluded({"home": hn, "away": an}):
            continue
        venue = comp.get("venue") or {}
        officials = [o.get("displayName") for o in comp.get("officials") or [] if o.get("displayName")]
        out.append({
            "home": hn,
            "away": an,
            "id": ev.get("id") or comp.get("id"),
            "utc": comp.get("date") or ev.get("date"),
            "officials": officials,
            "venue": venue.get("fullName"),
            "city": (venue.get("address") or {}).get("city"),
            "league": (ev.get("league") or {}).get("name") or (ev.get("season") or {}).get("slug"),
        })
    return out


def _fetch_espn_summary(event_id: Any) -> dict[str, Any] | None:
    """Tek maçın ESPN özeti (kadro, haber); ağ, kota ya da biçim sorununda sessizce ``None``."""
    if os.environ.get("PYTEST_CURRENT_TEST") or os.environ.get("QF_WEB_RESEARCH") == "0":
        return None
    try:
        from quantfoot.data.web_research import CACHE, Http

        http = Http(cache_dir=CACHE, timeout=8)
        data = http.get("ESPN özet", ESPN_SUMMARY, params={"event": str(event_id)}, ttl=1800)
        return data if isinstance(data, dict) else None
    except Exception:  # noqa: BLE001 - ön araştırma ek kaynağı; yoksa başlık boş kalır
        return None


ESPN_SUMMARY = "https://site.api.espn.com/apis/site/v2/sports/soccer/all/summary"
HABER_GUN = 7
HABER_EN_FAZLA = 4


def espn_ozet_basliklari(summary: Mapping[str, Any] | None, now: dt.datetime) -> dict[str, str]:
    """ESPN maç özetinden doğrulanabilir iki başlık: açıklanan ilk 11 ve takım etiketli haberler.

    - ``muhtemel_11``: yalnız iki takımın da en az 11 ``starter`` oyuncusu varsa ("Açıklanan ilk 11"); muhtemel
      kadro tahmini yazılmaz.
    - ``haberler``: son ``HABER_GUN`` günde yayımlanmış, kategorisinde iki takımdan biri geçen ESPN haberleri.
    Veri yoksa boş sözlük; hiçbir şey uydurulmaz.
    """
    if not isinstance(summary, Mapping):
        return {}
    out: dict[str, str] = {}
    eid = ((summary.get("header") or {}).get("id")) if isinstance(summary.get("header"), Mapping) else None
    takimlar: list[str] = []
    satirlar = []
    for r in summary.get("rosters") or []:
        if not isinstance(r, Mapping):
            continue
        ad = str((r.get("team") or {}).get("displayName") or "").strip()
        if ad:
            takimlar.append(ad)
        ilk = [p for p in r.get("roster") or [] if isinstance(p, Mapping) and p.get("starter")]
        isimler = [str((p.get("athlete") or {}).get("displayName") or "").strip() for p in ilk]
        isimler = [i for i in isimler if i]
        if ad and len(isimler) >= 11:
            dizilis = f" ({r['formation']})" if r.get("formation") else ""
            satirlar.append(f"{ad}{dizilis}: {', '.join(isimler[:11])}")
    if len(satirlar) == 2:
        out["muhtemel_11"] = f"Açıklanan ilk 11 (ESPN, {now:%Y-%m-%d %H:%M} UTC kontrol): " + " | ".join(satirlar)
    if not takimlar:
        for c in (((summary.get("header") or {}).get("competitions") or [{}])[0].get("competitors") or []):
            ad = str(((c or {}).get("team") or {}).get("displayName") or "").strip()
            if ad:
                takimlar.append(ad)
    hedef = {t.casefold() for t in takimlar}
    haberler = []
    for a in ((summary.get("news") or {}).get("articles") or []):
        if not isinstance(a, Mapping) or not hedef:
            continue
        etiket = {str(c.get("description") or "").casefold() for c in a.get("categories") or [] if isinstance(c, Mapping)}
        try:
            yayin = dt.datetime.fromisoformat(str(a.get("published")).replace("Z", "+00:00"))
        except ValueError:
            continue
        if yayin.tzinfo is None or not (now - dt.timedelta(days=HABER_GUN) <= yayin <= now) or not (etiket & hedef):
            continue
        link = ((a.get("links") or {}).get("web") or {}).get("href") or ""
        baslik = str(a.get("headline") or "").strip()
        if baslik:
            haberler.append((yayin, f"{yayin:%Y-%m-%d} {baslik}" + (f" ({link})" if link else "")))
    if haberler:
        haberler.sort(reverse=True)
        out["haberler"] = "ESPN: " + " | ".join(t for _, t in haberler[:HABER_EN_FAZLA])
    if out:
        url = f"https://www.espn.com/soccer/match/_/gameId/{eid}" if eid else "https://www.espn.com/soccer/"
        out["kaynak"] = f"ESPN maç özeti - {url} - {now:%Y-%m-%d %H:%M} UTC"
    return out


def _match_espn(home: str, away: str, espn_events: list[dict[str, Any]], *, kickoff) -> dict[str, Any] | None:
    expected = fixture_time(kickoff)
    if expected is None:
        return None
    # The same team names can recur on the same scoreboard day. Require explicit fixture time and ID.
    candidates = [ev for ev in espn_events
                  if (ko := fixture_time(ev.get("utc"))) is not None
                  and abs(ko - expected) <= dt.timedelta(minutes=MAX_GAP_MINUTES)]
    return select_named_fixture(candidates, home, away, min_score=.80, kickoff=expected)


def build_auto_research(
    matches: Sequence[Any],
    day: dt.date,
    now: dt.datetime,
    *,
    data_root: Path | str = REPO_ROOT / "data",
    allow_network: bool = True,
    engine_groups: dict | None = None,
    verified_bulletin: dict | None = None,
    lig_adlari: Mapping[str, str] | None = None,
) -> tuple[dict[str, dict[str, Any]], dict[str, dict[str, Any]]]:
    """Maç listesi için otomatik ön araştırma (``arastirma_girdileri``) ve ``kadro_kontrol`` payload'ları üretir.

    Dönen ilk sözlük ``{match.key: {"arastirma": {...}, "kaynaklar": [...]}}``,
    ikincisi ``{match.key: kadro_research_dict}`` biçimindedir. ``lig_adlari`` (maç anahtarı -> lig adı), maç kaydında
    lig yoksa ESPN arşivindeki takımı doğrulamak içindir.
    """
    matches = [m for m in matches if not is_women_match(m.league, m.home, m.away)]
    if not matches:
        return {}, {}
    from quantfoot.data import engine_archive, rfef_fixture_evidence, rfef_referees

    root = Path(data_root)
    rfef_index = rfef_fixture_evidence.load(root, day, now) if verified_bulletin else {}
    archive_day = legacy_archive_day(day, now)
    df = load_archive_history(root, before_day=archive_day)
    xg_df = load_understat_xg(root, before_day=archive_day)
    season_dt = season_start(day)
    today_iso = day.isoformat()

    espn_events: list[dict[str, Any]] = []
    if allow_network:
        espn_events = _espn_day_index(_fetch_espn_scoreboard(day))

    from quantfoot.data import espn_istatistik, espn_lig

    espn_yol = root / "arsiv" / espn_istatistik.DOSYA.name
    espn_arsiv = espn_istatistik.Arsiv.yukle(espn_yol) if espn_yol.is_file() else None

    season_df_cache: dict[str, pd.DataFrame] = {}
    table_cache: dict[str, list[dict[str, Any]]] = {}

    auto_out: dict[str, dict[str, Any]] = {}
    kadro_out: dict[str, dict[str, Any]] = {}

    for m in matches:
        heads: dict[str, str] = {}
        sources: list[str] = []
        bulletin_row = (verified_bulletin or {}).get(id(m))
        is_dhj = (bulletin_row or {}).get("league") == rfef_fixture_evidence.LEAGUE or (
            getattr(m, "nesine_lig", None) or m.league) == rfef_fixture_evidence.LEAGUE
        h_arc, a_arc, div = ((None, None, None) if is_dhj else
                             _resolve_teams(df, m.home, m.away, m.league, nesine_league=getattr(m, "nesine_lig", None)))
        supplemental = False
        history_df = df
        if not (h_arc and a_arc):
            if engine_groups is None:
                engine_groups = engine_archive.history(root, day, now)
            if is_dhj:
                linked, _ = engine_archive.resolve(bulletin_row, engine_groups, rfef_index=rfef_index) if bulletin_row else (None, None)
            else:
                linked, _ = engine_archive.resolve(
                    {"home": m.home, "away": m.away, "league": getattr(m, "nesine_lig", None) or m.league},
                    engine_groups,
                )
            if linked:
                div, h_arc, a_arc = linked
                history_df = engine_groups[div].reindex(columns=_EMPTY_COLS)
                supplemental = True
        hg = _team_games(history_df, h_arc) if h_arc else pd.DataFrame()
        ag = _team_games(history_df, a_arc) if a_arc else pd.DataFrame()

        if not hg.empty or not ag.empty:
            f_parts = [p for p in (_format_form(m.home, hg), _format_form(m.away, ag)) if p]
            if f_parts:
                heads["form"] = ("Arşivdeki sonuç örneği: " if supplemental else "") + "; ".join(f_parts)
            v_parts = [p for p in (
                _format_venue_split(m.home, hg, season_dt, is_home=True),
                _format_venue_split(m.away, ag, season_dt, is_home=False),
            ) if p]
            if v_parts:
                heads["ic_dis"] = ("Arşivdeki sonuç örneği: " if supplemental else "") + "; ".join(v_parts)

            # Aralarındaki
            if h_arc and a_arc:
                h2h = history_df[((history_df["HomeTeam"] == h_arc) & (history_df["AwayTeam"] == a_arc))
                         | ((history_df["HomeTeam"] == a_arc) & (history_df["AwayTeam"] == h_arc))].sort_values("MatchDate")
                if not h2h.empty:
                    h2h_txt = "; ".join(
                        f"{r.MatchDate:%d.%m.%Y} {r.HomeTeam} {int(r.FTHome)}-{int(r.FTAway)} {r.AwayTeam}"
                        for r in h2h.tail(5).iloc[::-1].itertuples(index=False)
                    )
                    heads["aralarindaki"] = f"Son {min(5, len(h2h))} maç: {h2h_txt}"

            # Fikstür yoğunluğu / dinlenme
            fik_parts = []
            team_meta: dict[str, dict[str, Any]] = {}
            for side_key, lbl, g_side in (("home", m.home, hg), ("away", m.away, ag)):
                if g_side.empty:
                    continue
                last_d = g_side["MatchDate"].iloc[-1].date()
                rest_days = max(0, (day - last_d).days)
                n14 = int((g_side["MatchDate"].dt.date >= (day - dt.timedelta(days=14))).sum())
                team_meta[side_key] = {"rest_days": rest_days, "last_competition": str(g_side["Division"].iloc[-1] or "")}
                flag = " (kısa dinlenme)" if rest_days <= 4 else ""
                fik_parts.append(f"{lbl}: son maç {rest_days} gün önce ({last_d:%d.%m}), son 14 günde {n14} maç{flag}")
            if fik_parts:
                heads["fikstur"] = "; ".join(fik_parts)
        else:
            team_meta = {}

        # Lig durumu ve istatistikleri
        if div and not supplemental and not df.empty:
            if div not in season_df_cache:
                season_df_cache[div] = df[(df["Division"] == div) & (df["MatchDate"].dt.date >= season_dt)]
            sdf = season_df_cache[div]
            if len(sdf) >= 15:
                tg = sdf["FTHome"] + sdf["FTAway"]
                o25 = float((tg > 2.5).mean())
                kg = float(((sdf["FTHome"] > 0) & (sdf["FTAway"] > 0)).mean())
                cs = float((((sdf["FTHome"] == 0) | (sdf["FTAway"] == 0)).mean()))
                stat_txt = f"{div} ({len(sdf)} maç): maç başı {tg.mean():.2f} gol, 2.5 Üst %{100*o25:.0f}, KG Var %{100*kg:.0f}, GYM %{100*cs:.0f}"
                if sdf["HomeCorners"].notna().sum() >= 10:
                    tc = (sdf["HomeCorners"] + sdf["AwayCorners"]).dropna().mean()
                    stat_txt += f", korner {tc:.1f}"
                if sdf["HomeYellow"].notna().sum() >= 10:
                    ty = (sdf["HomeYellow"] + sdf["AwayYellow"] + sdf["HomeRed"].fillna(0) + sdf["AwayRed"].fillna(0)).dropna().mean()
                    stat_txt += f", kart {ty:.1f}"
                heads["lig_istatistik"] = stat_txt

                if div not in table_cache:
                    table_cache[div] = _league_table(sdf)
                tbl = table_cache[div]
                t_by_name = {r["team"]: r for r in tbl}
                if tbl and h_arc in t_by_name and a_arc in t_by_name:
                    hr, ar = t_by_name[h_arc], t_by_name[a_arc]
                    heads["lig_durumu"] = (
                        f"{div} ({len(tbl)} takım): {m.home} {hr['sira']}. ({hr['o']}M {hr['p']}P, {hr['av']:+d}); "
                        f"{m.away} {ar['sira']}. ({ar['o']}M {ar['p']}P, {ar['av']:+d}); lider {tbl[0]['team']} {tbl[0]['p']}P"
                    )

        # Gol beklentisi (Understat xG yoksa şut/isabet vekili + piyasa beklentisi)
        xg_parts = []
        if not is_dhj and div and h_arc and a_arc and not xg_df.empty:
            linked_xg = xg_df[xg_df["div"] == div]
            for lbl, tm_x in ((m.home, h_arc), (m.away, a_arc)):
                subx = linked_xg[(linked_xg["home"] == tm_x) | (linked_xg["away"] == tm_x)].tail(8)
                if len(subx) >= 3:
                    xgf = np.where(subx["home"] == tm_x, subx["home_xg"], subx["away_xg"]).mean()
                    xga = np.where(subx["home"] == tm_x, subx["away_xg"], subx["home_xg"]).mean()
                    xg_parts.append(f"{lbl} son {len(subx)} Understat xG {xgf:.2f} / xGA {xga:.2f}")
            if xg_parts:
                sources.append(f"Understat xG arşivi - data/xg/understat_maclar.csv.gz - son {UNDERSTAT_LOOKBACK_DAYS} gün")
        if not xg_parts:
            sh_parts = []
            for lbl, g_side in ((m.home, hg), (m.away, ag)):
                if g_side.empty:
                    continue
                sub = g_side[(g_side["sh"].fillna(0) + g_side["sa"].fillna(0)) > 0].dropna(subset=["sh", "st"]).tail(8)
                if len(sub) >= 3:
                    sh_parts.append(f"{lbl} son {len(sub)} şut {sub['sh'].mean():.1f} (isabet {sub['st'].mean():.1f})")
            if sh_parts:
                xg_parts.append("Şut vekili (gerçek xG değil): " + "; ".join(sh_parts))
        if m.korner_kart and math.isfinite(float(m.korner_kart.get("Beklenen korner", float("nan")))):
            xg_parts.append(f"Korner/Kart model beklenen korner {m.korner_kart['Beklenen korner']:.1f}")
        if xg_parts:
            heads["gol_beklentisi"] = "; ".join(xg_parts)

        if heads:
            if supplemental and div == rfef_fixture_evidence.GROUP1:
                sources.extend([
                    "RFEF Grup 1: https://rfef.es/es/resultados?competition=33836116&group=33836117&journey=13",
                    "Futbolme Grup 1: " + rfef_fixture_evidence.GROUP1_FUTBOLME,
                ])
            if supplemental:
                sources.append(f"İlk Motor ortak maç arşivi - {div} - {today_iso}")
            else:
                sources.append(f"QuantFoot maç arşivi - data/matches.csv - {today_iso}")
        if supplemental:
            # Kısmi arşivde diğer turnuvaların yokluğu, dinlenme/veto kanıtı değildir.
            heads.pop("fikstur", None)
            team_meta = {}

        # FPL sakat/cezalılar (önceden st_sakatlar tarafından m.eksikler içine yüklenmişse)
        sak_parts = []
        tm_absences: dict[str, dict[str, Any]] = {}
        for side_key, e_side, lbl in (("home", "ev", m.home), ("away", "dep", m.away)):
            rec = (m.eksikler or {}).get(e_side)
            if isinstance(rec, dict) and rec.get("liste"):
                sak_parts.append(f"{lbl} ({rec.get('kaynak', 'FPL')}): " + "; ".join(rec["liste"][:8]))
                if isinstance(rec.get("raw"), dict):
                    tm_absences[side_key] = rec["raw"]
        if sak_parts:
            heads["sakat_cezali"] = " | ".join(sak_parts)
            sources.append(f"Premier League FPL API - fantasy.premierleague.com - {today_iso}")

        # ESPN günün fikstüründen hakem ve stat/şehir (ağ açıksa tek scoreboard çağrısından)
        espn_hit = (_match_espn(m.home, m.away, espn_events, kickoff=getattr(m, "kickoff_utc", None))
                    if espn_events else None)
        if espn_hit:
            if espn_hit.get("officials"):
                heads["hakem"] = f"{', '.join(espn_hit['officials'])} (ESPN fikstür)"
            if espn_hit.get("venue"):
                city = f", {espn_hit['city']}" if espn_hit.get("city") else ""
                heads["hava_saha"] = f"Stat: {espn_hit['venue']}{city} (ESPN)"
            if espn_hit.get("officials") or espn_hit.get("venue"):
                sources.append(f"ESPN fikstür - https://www.espn.com/soccer/match/_/gameId/{espn_hit['id']} - {today_iso}")
            if allow_network and espn_hit.get("id"):
                ozet = espn_ozet_basliklari(_fetch_espn_summary(espn_hit["id"]), now)
                for k, v in ozet.items():
                    if k != "kaynak":
                        heads.setdefault(k, v)
                if ozet.get("kaynak"):
                    sources.append(ozet["kaynak"])

        # matches.csv dışındaki ligler (ve korner/kart/faul) için ESPN maç özeti arşivi; yalnız maç gününden önceki maçlar
        if espn_arsiv is not None and ("korner_kart_faul" not in heads or "lig_istatistik" not in heads):
            kapsam = espn_lig.mac_kapsami(getattr(m, "nesine_lig", None), m.league, (lig_adlari or {}).get(m.key))
            if kapsam is None and h_arc and a_arc and not supplemental and (k := espn_lig.mac_kapsami(div)):
                # Lig yazmıyor ama iki takım da aynı ülkenin arşivinde: ülke belli, yarışma (lig mi kupa mı) değil.
                kapsam = espn_lig.Kapsam(k.grup)
            ek = espn_istatistik.arastirma_basliklari(espn_arsiv, m.home, m.away, archive_day, kapsam)
            for k, v in ek.items():
                heads.setdefault(k, v)
            if ek:
                sources.append(f"{espn_istatistik.KAYNAK} arşivi - data/arsiv/{espn_yol.name} - {today_iso}")

        if referee := rfef_referees.for_fixture(bulletin_row, day, now):
            heads["hakem"] = f"{referee} (RFEF resmî atama)"
            sources.append(rfef_referees.SOURCE)

        auto_out[m.key] = {"arastirma": heads, "kaynaklar": list(dict.fromkeys(sources))}
        kadro_out[m.key] = {"tm_absences": tm_absences, "teams": team_meta}

    return auto_out, kadro_out


def unpriced_first_engine_probs(
    home: str,
    away: str,
    league: str | None,
    day: dt.date,
    df: pd.DataFrame,
    elo_map: Mapping[str, float],
) -> dict[str, float] | None:
    """Keskin fiyatı olmayan bülten maçı için İlk Motor (takım gol ortalamaları + varsa Elo) olasılıkları.

    Yalnız her iki takım da arşivde bulunduğunda ve en az 4 maçı olduğunda ``MS 1/X/2``, ``2.5 Üst``, ``KG Var``
    olasılıklarını döndürür; sonuçlar ``Model tahmini`` olarak etiketlenir.
    """
    from quantfoot.models.kapanis_motoru import DEFAULT_RHO, _grid, market_probabilities

    h_arc, a_arc, div = _resolve_teams(df, home, away, league)
    if not h_arc or not a_arc:
        return None
    hg = _team_games(df, h_arc)
    ag = _team_games(df, a_arc)
    if len(hg) < 4 or len(ag) < 4:
        return None
    sub_lg = df[df["Division"] == div] if div else pd.DataFrame()
    base_df = sub_lg.tail(400) if len(sub_lg) >= 30 else df.tail(3000)
    lg_h = float(base_df["FTHome"].mean()) if not base_df.empty else 1.45
    lg_a = float(base_df["FTAway"].mean()) if not base_df.empty else 1.15
    lg_avg = max(0.7, 0.5 * (lg_h + lg_a))

    def _decay_rates(g: pd.DataFrame) -> tuple[float, float]:
        tail = g.tail(25)
        days_ago = np.array([max(0, (day - d.date()).days) for d in tail["MatchDate"]], dtype=float)
        w = np.exp(-days_ago / 180.0)
        gf = float((w * tail["gf"].to_numpy(float)).sum() / w.sum())
        ga = float((w * tail["ga"].to_numpy(float)).sum() / w.sum())
        # Küçük örneklemde lig ortalamasına yumuşak büzülme (k=6 maç)
        n = float(len(tail))
        gf_s = (n * gf + 6.0 * lg_avg) / (n + 6.0)
        ga_s = (n * ga + 6.0 * lg_avg) / (n + 6.0)
        return gf_s, ga_s

    h_att, h_def = _decay_rates(hg)
    a_att, a_def = _decay_rates(ag)
    lh = max(0.20, min(4.2, lg_h * (h_att / lg_avg) * (a_def / lg_avg)))
    la = max(0.20, min(4.2, lg_a * (a_att / lg_avg) * (h_def / lg_avg)))

    eh = elo_map.get(h_arc) or elo_map.get(home)
    ea = elo_map.get(a_arc) or elo_map.get(away)
    if eh is not None and ea is not None:
        diff = float(eh) - float(ea)
        tilt = math.exp(max(-0.35, min(0.35, diff / 800.0)))
        lh *= tilt
        la /= tilt

    grid = _grid(np.array([lh]), np.array([la]), DEFAULT_RHO)
    probs = market_probabilities(grid)
    return {k: float(probs[k][0]) for k in ("MS 1", "MS X", "MS 2", "2.5 Üst", "KG Var")}
