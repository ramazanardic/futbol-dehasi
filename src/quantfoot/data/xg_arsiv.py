"""Ücretsiz maç xG arşivi: Understat (EPL, La Liga, Bundesliga, Serie A, Ligue 1, RFPL), 2014/15'ten bugüne.

Understat 2025'ten beri lig verisini sayfaya gömmüyor; sayfanın kendi kullandığı
``/getLeagueData/<lig>/<sezon>`` JSON'u (``X-Requested-With`` + ``Referer`` başlıklarıyla) okunur. Eski gömülü
``JSON.parse('...')`` biçimi de yedek olarak çözülür. Giriş, ücret ya da bot korumasını aşma yok; düz GET, istekler
arası bekleme.

Saklanan dosya ``data/xg/understat_maclar.csv.gz`` (biten maçlar):
``tarih,lig,sezon,us_id,ev,dep,hg,ag,ev_xg,dep_xg,div,ev_fd,dep_fd``. ``div/ev_fd/dep_fd`` ``data/matches.csv``
ile aynı maçın (±1 gün, aynı skor) lig kodu ve takım adlarıdır; eşleşmeyen satırda boş kalır.
"""

from __future__ import annotations

from collections import Counter, defaultdict
import csv
import datetime as dt
import difflib
import gzip
import json
import math
from pathlib import Path
import re
import time
from typing import Any, Iterable

ROOT = Path(__file__).resolve().parents[3]
XG_FILE = ROOT / "data" / "xg" / "understat_maclar.csv.gz"
BASE = "https://understat.com"
UA = "QuantFoot/3.0 (kisisel futbol arastirmasi; github.com/ramazanardic/futbol-dehasi)"
# Understat lig kodu -> data/matches.csv Division
LEAGUES: dict[str, str] = {"EPL": "E0", "La_liga": "SP1", "Bundesliga": "D1", "Serie_A": "I1",
                           "Ligue_1": "F1", "RFPL": "RUS"}
FIRST_SEASON = 2014
FIELDS = ["tarih", "lig", "sezon", "us_id", "ev", "dep", "hg", "ag", "ev_xg", "dep_xg", "div", "ev_fd", "dep_fd"]
_BLOB = re.compile(r"var\s+(\w+)\s*=\s*JSON\.parse\('((?:[^'\\]|\\.)*)'\)")


def current_season(today: dt.date | None = None) -> int:
    """Understat sezonu başladığı yılla anılır (2025 = 2025/26). RFPL de Temmuz'da başlar."""
    today = today or dt.date.today()
    return today.year if today.month >= 7 else today.year - 1


def _finite(x: Any) -> float | None:
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) and v >= 0 else None


def parse_dates(dates: Iterable[dict], league: str, season: int) -> list[dict]:
    """``dates`` listesinden biten maçlar (isResult) -> satırlar. Eksik/bozuk değerli maç atlanır."""
    rows = []
    for m in dates or []:
        if not isinstance(m, dict) or not m.get("isResult"):
            continue
        try:
            stamp = str(m["datetime"])[:10]
            dt.date.fromisoformat(stamp)
            home, away = str(m["h"]["title"]).strip(), str(m["a"]["title"]).strip()
            hg, ag = int(m["goals"]["h"]), int(m["goals"]["a"])
        except (KeyError, TypeError, ValueError):
            continue
        hx, ax = _finite((m.get("xG") or {}).get("h")), _finite((m.get("xG") or {}).get("a"))
        if hx is None or ax is None or not home or not away:
            continue
        rows.append({"tarih": stamp, "lig": league, "sezon": season, "us_id": str(m.get("id") or ""),
                     "ev": home, "dep": away, "hg": hg, "ag": ag, "ev_xg": round(hx, 4), "dep_xg": round(ax, 4),
                     "div": "", "ev_fd": "", "dep_fd": ""})
    return rows


def dates_from_html(html: str) -> list[dict] | None:
    """Eski sayfa biçimi: ``var datesData = JSON.parse('...')``."""
    import codecs

    for name, raw in _BLOB.findall(html or ""):
        if name != "datesData":
            continue
        try:
            return json.loads(codecs.decode(raw, "unicode_escape"))
        except (ValueError, UnicodeDecodeError):
            return None
    return None


def fetch_league_season(session, league: str, season: int, *, timeout: float = 30.0) -> tuple[list[dict], str]:
    """Bir lig-sezonun biten maçları. Dönen ikinci değer durum metnidir ("tamam" ya da neden)."""
    import requests

    page = f"{BASE}/league/{league}/{season}"
    base_headers = {"User-Agent": UA, "Accept-Encoding": "gzip, deflate", "Accept-Language": "en-US,en;q=0.9"}
    html = None
    try:  # önce sayfa: hem eski gömülü biçim hem de sitenin kendi çerezleri için
        r = session.get(page, headers={**base_headers, "Accept": "text/html,application/xhtml+xml"}, timeout=timeout)
        html = r.text if r.status_code == 200 else None
        page_status = f"sayfa HTTP {r.status_code}"
    except requests.RequestException as exc:
        page_status = f"sayfa hata: {type(exc).__name__}"
    dates = dates_from_html(html) if html else None
    if dates is not None:
        return parse_dates(dates, league, season), "tamam (sayfa)"
    headers = {**base_headers, "X-Requested-With": "XMLHttpRequest", "Referer": page,
               "Accept": "application/json, text/javascript, */*; q=0.01"}
    try:
        r = session.get(f"{BASE}/getLeagueData/{league}/{season}", headers=headers, timeout=timeout)
        if r.status_code == 200:
            data = _loads(r.text)
            if isinstance(data, dict) and isinstance(data.get("dates"), list):
                return parse_dates(data["dates"], league, season), "tamam"
            snippet = re.sub(r"\s+", " ", r.text[:160])
            return [], (f"{page_status}; getLeagueData HTTP 200 ama JSON değil "
                        f"({r.headers.get('Content-Type', '?')}, {len(r.text)} bayt): {snippet!r}")
        return [], f"{page_status}; getLeagueData HTTP {r.status_code}, veri yok"
    except requests.RequestException as exc:
        return [], f"{page_status}; getLeagueData hata: {type(exc).__name__}"


def _loads(text: str):
    try:
        return json.loads(text.lstrip("\ufeff"))
    except ValueError:
        return None


# --------------------------------------------------------------------------- takım adı eşleme
def _norm(name: str) -> str:
    s = name.lower()
    for a, b in (("ü", "u"), ("ö", "o"), ("é", "e"), ("è", "e"), ("á", "a"), ("í", "i"), ("ó", "o"), ("ñ", "n"),
                 ("ç", "c"), ("ş", "s"), ("ğ", "g"), ("ı", "i"), ("ä", "a"), ("ø", "o")):
        s = s.replace(a, b)
    s = re.sub(r"\b(fc|cf|ac|as|sc|ssc|afc|rc|cd|ud|sd|ca|club|de|calcio|1\.)\b", " ", s)
    return re.sub(r"[^a-z0-9]+", "", s)


def _sim(a: str, b: str) -> float:
    na, nb = _norm(a), _norm(b)
    if not na or not nb:
        return 0.0
    if na in nb or nb in na:
        return 0.95
    return difflib.SequenceMatcher(None, na, nb).ratio()


def build_team_map(rows: list[dict], fd_rows: list[dict]) -> dict[tuple[str, str], str]:
    """(lig, Understat adı) -> matches.csv adı.

    Aynı gün (±1) ve aynı skorlu maç çiftlerinden oy toplanır; bir ad en çok oyu alan adla eşlenir. Oy yoksa ya da
    belirsizse ad benzerliği >= 0.8 ile, o da yoksa eşleme yapılmaz (satır boş kalır; uydurma yok).
    """
    by_key: dict[tuple[str, str, int, int], list[dict]] = defaultdict(list)
    names_by_div: dict[str, set[str]] = defaultdict(set)
    for f in fd_rows:
        names_by_div[f["div"]].update((f["home"], f["away"]))
        for shift in (-1, 0, 1):
            day = (dt.date.fromisoformat(f["date"]) + dt.timedelta(days=shift)).isoformat()
            by_key[(f["div"], day, f["hg"], f["ag"])].append(f)
    votes: dict[tuple[str, str], Counter] = defaultdict(Counter)
    for r in rows:
        div = LEAGUES.get(r["lig"])
        cands = by_key.get((div, r["tarih"], int(r["hg"]), int(r["ag"])), [])
        if not cands:
            continue
        best = max(cands, key=lambda f: _sim(r["ev"], f["home"]) + _sim(r["dep"], f["away"]))
        if len(cands) > 1:
            scores = sorted((_sim(r["ev"], f["home"]) + _sim(r["dep"], f["away"]) for f in cands), reverse=True)
            if scores[0] - scores[1] < 0.15:
                continue
        votes[(r["lig"], r["ev"])][best["home"]] += 1
        votes[(r["lig"], r["dep"])][best["away"]] += 1
    out: dict[tuple[str, str], str] = {}
    all_names = {(r["lig"], r["ev"]) for r in rows} | {(r["lig"], r["dep"]) for r in rows}
    for key in all_names:
        c = votes.get(key)
        if c:
            (top, n), *rest = c.most_common(2) + [(None, 0)]
            if n >= 3 and n >= 2 * rest[0][1]:
                out[key] = top
                continue
        names = names_by_div.get(LEAGUES.get(key[0], ""), set())
        scored = sorted(((_sim(key[1], n), n) for n in names), reverse=True)
        if scored and scored[0][0] >= 0.8 and (len(scored) == 1 or scored[0][0] - scored[1][0] >= 0.05):
            out[key] = scored[0][1]
    return out


def load_fd_rows(path: Path | None = None, divisions: Iterable[str] = tuple(LEAGUES.values()),
                 since: str = "2014-07-01") -> list[dict]:
    path = path or ROOT / "data" / "matches.csv"
    keep = set(divisions)
    out = []
    with path.open(encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh):
            if r["Division"] not in keep or r["MatchDate"] < since:
                continue
            try:
                hg, ag = int(float(r["FTHome"])), int(float(r["FTAway"]))
            except (TypeError, ValueError):
                continue
            out.append({"div": r["Division"], "date": r["MatchDate"], "home": r["HomeTeam"], "away": r["AwayTeam"],
                        "hg": hg, "ag": ag})
    return out


def attach_fd_names(rows: list[dict], fd_rows: list[dict]) -> dict[str, int]:
    """Satırlara ``div/ev_fd/dep_fd`` yazar; eşleşme sayılarını döndürür."""
    team_map = build_team_map(rows, fd_rows)
    n_ok = 0
    for r in rows:
        h, a = team_map.get((r["lig"], r["ev"])), team_map.get((r["lig"], r["dep"]))
        if h and a and h != a:
            r["div"], r["ev_fd"], r["dep_fd"] = LEAGUES[r["lig"]], h, a
            n_ok += 1
        else:
            r["div"] = r["ev_fd"] = r["dep_fd"] = ""
    unmapped = sorted({f"{k[0]}:{k[1]}" for k in ({(r["lig"], r["ev"]) for r in rows} | {(r["lig"], r["dep"]) for r in rows})
                       if k not in team_map})
    return {"satir": len(rows), "eslesen": n_ok, "eslesmeyen_takim": len(unmapped), "eslesmeyen_ornek": unmapped[:20]}


# --------------------------------------------------------------------------- dosya
def read_xg(path: Path | None = None) -> list[dict]:
    path = path or XG_FILE
    if not path.exists():
        return []
    with gzip.open(path, "rt", encoding="utf-8", newline="") as fh:
        out = []
        for r in csv.DictReader(fh):
            r["sezon"], r["hg"], r["ag"] = int(r["sezon"]), int(r["hg"]), int(r["ag"])
            r["ev_xg"], r["dep_xg"] = float(r["ev_xg"]), float(r["dep_xg"])
            out.append(r)
        return out


def write_xg(rows: list[dict], path: Path | None = None) -> None:
    path = path or XG_FILE
    path.parent.mkdir(parents=True, exist_ok=True)
    rows = sorted(rows, key=lambda r: (r["tarih"], r["lig"], r["ev"]))
    # mtime=0: aynı içerik aynı bayt -> gereksiz commit yok
    with open(path, "wb") as raw, gzip.GzipFile(fileobj=raw, mode="wb", mtime=0) as gz:
        import io

        txt = io.TextIOWrapper(gz, encoding="utf-8", newline="")
        w = csv.DictWriter(txt, FIELDS, lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in FIELDS})
        txt.flush()
        txt.detach()


def merge(old: list[dict], new: list[dict]) -> list[dict]:
    """Aynı (lig, sezon, ev, dep, tarih) için yeni satır eskisinin yerine geçer."""
    key = lambda r: (r["lig"], int(r["sezon"]), r["ev"], r["dep"], r["tarih"])  # noqa: E731
    out = {key(r): r for r in old}
    out.update({key(r): r for r in new})
    return list(out.values())


def update(seasons: Iterable[int], leagues: Iterable[str] = tuple(LEAGUES), *, pause_s: float = 3.0,
           session=None, path: Path | None = None, fd_path: Path | None = None) -> dict[str, Any]:
    """Seçilen lig-sezonları çek, dosyaya birleştir, matches.csv adlarını yeniden eşle."""
    import requests

    session = session or requests.Session()
    old = read_xg(path)
    new: list[dict] = []
    durum: dict[str, str] = {}
    first = True
    for league in leagues:
        for season in seasons:
            if not first:
                time.sleep(pause_s)
            first = False
            rows, status = fetch_league_season(session, league, season)
            durum[f"{league}/{season}"] = f"{status}, {len(rows)} maç"
            new.extend(rows)
    rows = merge(old, new)
    stats = attach_fd_names(rows, load_fd_rows(fd_path)) if rows else {"satir": 0}
    if rows:
        write_xg(rows, path)
    return {"durum": durum, "yeni_satir": len(new), **stats}


def team_lookup(rows: list[dict]) -> dict[tuple[str, str, str, str], tuple[float, float]]:
    """(div, tarih, ev_fd, dep_fd) -> (ev_xg, dep_xg); tarih ±1 gün kaymaları için üç anahtar yazılır."""
    out: dict[tuple[str, str, str, str], tuple[float, float]] = {}
    for r in rows:
        if not r.get("div"):
            continue
        d = dt.date.fromisoformat(r["tarih"])
        for shift in (0, -1, 1):
            k = (r["div"], (d + dt.timedelta(days=shift)).isoformat(), r["ev_fd"], r["dep_fd"])
            out.setdefault(k, (float(r["ev_xg"]), float(r["dep_xg"])))
    return out
