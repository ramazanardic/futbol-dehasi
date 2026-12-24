"""Ücretsiz maç xG arşivi: Understat (EPL, La Liga, Bundesliga, Serie A, Ligue 1, RFPL), 2014/15'ten bugüne.

Understat 2025'ten beri lig verisini sayfaya gömmüyor; sayfanın kendi kullandığı
``/getLeagueData/<lig>/<sezon>`` JSON'u (``X-Requested-With`` + ``Referer`` başlıklarıyla) okunur. Eski gömülü
``JSON.parse('...')`` biçimi de yedek olarak çözülür. Giriş, ücret ya da bot korumasını aşma yok; düz GET, istekler
arası bekleme.

Understat kapalıyken (Aralık 2026'da bakımda) geçmiş, aynı Understat şutlarının worldfootballR_data GitHub sürümündeki
ücretsiz arşivinden doldurulur (``fetch_wfr_league``, ``pyreadr`` gerekir). İlk motor bu dosyayı
``real_xg_lookup`` ile kullanır.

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
import os
from pathlib import Path
import re
import time
from typing import Any, Iterable, NamedTuple

from quantfoot.data.fixture_scope import excluded
from quantfoot.data.veri_kesimi import VERI_BASLANGIC, min_tarih, satir_tutulur

ROOT = Path(__file__).resolve().parents[3]
XG_FILE = ROOT / "data" / "xg" / "understat_maclar.csv.gz"
FD_XG_FILE = ROOT / "data" / "xg" / "fd_xg_maclar.csv.gz"
BASE = "https://understat.com"
UA = "QuantFoot/3.0 (kisisel futbol arastirmasi; github.com/ramazanardic/futbol-dehasi)"
# Understat lig kodu -> data/matches.csv Division
LEAGUES: dict[str, str] = {"EPL": "E0", "La_liga": "SP1", "Bundesliga": "D1", "Serie_A": "I1",
                           "Ligue_1": "F1", "RFPL": "RUS"}
FIRST_SEASON = int(VERI_BASLANGIC[:4])  # veri başlangıcı (2020); öncesi arşive yazılmaz
FIELDS = ["tarih", "lig", "sezon", "us_id", "ev", "dep", "hg", "ag", "ev_xg", "dep_xg", "div", "ev_fd", "dep_fd"]
FD_XG_FIELDS = ["tarih", "div", "sezon", "ev", "dep", "hg", "ag", "ev_xg", "dep_xg", "kaynak"]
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
    if dates is not None and (rows := parse_dates(dates, league, season)):
        return rows, "tamam (sayfa)"
    headers = {**base_headers, "X-Requested-With": "XMLHttpRequest", "Referer": page,
               "Accept": "application/json, text/javascript, */*; q=0.01"}
    try:
        r = session.get(f"{BASE}/getLeagueData/{league}/{season}", headers=headers, timeout=timeout)
        if r.status_code == 200:
            data = _loads(r.text)
            if isinstance(data, dict) and isinstance(data.get("dates"), list):
                rows = parse_dates(data["dates"], league, season)
                return rows, "tamam" if rows else "getLeagueData: doğrulanmış biten maç yok"
            snippet = re.sub(r"\s+", " ", r.text[:160])
            bakim = " [bakım sayfası]" if re.search(r"come back soon|maintenance", r.text, re.I) else ""
            return [], (f"{page_status}; getLeagueData HTTP 200 ama JSON değil{bakim} "
                        f"({r.headers.get('Content-Type', '?')}, {len(r.text)} bayt): {snippet!r}")
        return [], f"{page_status}; getLeagueData HTTP {r.status_code}, veri yok"
    except requests.RequestException as exc:
        return [], f"{page_status}; getLeagueData hata: {type(exc).__name__}"


WFR_URL = "https://github.com/JaseZiv/worldfootballR_data/releases/download/understat_shots/{league}_shot_data.rds"


def shots_to_matches(shots, league: str) -> list[dict]:
    """worldfootballR şut tablosu (Understat şutları) -> maç satırları; xG iki takımın şutlarının toplamı.

    Hiç şutu olmayan taraf 0 xG alır; tarihi/skoru bozuk maç atlanır."""
    import pandas as pd

    need = {"match_id", "date", "home_team", "away_team", "home_goals", "away_goals", "h_a", "xG", "season"}
    if shots is None or len(shots) == 0 or not need.issubset(shots.columns):
        return []
    df = shots[list(need)].copy()
    if "home_away" in shots.columns:  # 2022/23'ten sonra taraf bu sütunda
        df["h_a"] = df["h_a"].where(df["h_a"].isin(["h", "a"]), shots["home_away"])
    df["xG"] = pd.to_numeric(df["xG"], errors="coerce").fillna(0.0).clip(lower=0)
    xg = df.pivot_table(index="match_id", columns="h_a", values="xG", aggfunc="sum", fill_value=0.0)
    meta = df.drop_duplicates("match_id").set_index("match_id")
    xg = xg.reindex(meta.index, fill_value=0.0)
    rows = []
    for mid, m in meta.iterrows():
        try:
            stamp = str(m["date"])[:10]
            dt.date.fromisoformat(stamp)
            hg, ag, season = int(m["home_goals"]), int(m["away_goals"]), int(m["season"])
        except (TypeError, ValueError):
            continue
        home, away = str(m["home_team"]).strip(), str(m["away_team"]).strip()
        if not home or not away:
            continue
        hx = float(xg.at[mid, "h"]) if "h" in xg.columns else 0.0
        ax = float(xg.at[mid, "a"]) if "a" in xg.columns else 0.0
        rows.append({"tarih": stamp, "lig": league, "sezon": season, "us_id": str(int(mid)),
                     "ev": home, "dep": away, "hg": hg, "ag": ag, "ev_xg": round(hx, 4), "dep_xg": round(ax, 4),
                     "div": "", "ev_fd": "", "dep_fd": ""})
    return rows


def fetch_wfr_league(session, league: str, *, timeout: float = 120.0) -> tuple[list[dict], str]:
    """Understat şutlarının worldfootballR_data GitHub sürümündeki arşivi (2014/15'ten, ara ara güncellenir).

    Understat sitesi kapalıyken geçmişi doldurmak için. ``pyreadr`` gerekir (yalnız bu kaynakta)."""
    import tempfile

    try:
        import pyreadr
    except ImportError:
        return [], "pyreadr kurulu değil"
    try:
        r = session.get(WFR_URL.format(league=league), headers={"User-Agent": UA}, timeout=timeout)
    except Exception as exc:  # noqa: BLE001
        return [], f"arşiv hata: {type(exc).__name__}"
    if r.status_code != 200 or not r.content:
        return [], f"arşiv HTTP {r.status_code}"
    with tempfile.TemporaryDirectory() as tmp:
        f = Path(tmp) / "shots.rds"
        f.write_bytes(r.content)
        try:
            shots = next(iter(pyreadr.read_r(str(f)).values()))
        except Exception as exc:  # noqa: BLE001
            return [], f"arşiv okunamadı: {type(exc).__name__}"
    rows = shots_to_matches(shots, league)
    return rows, "tamam (arşiv)" if rows else "arşiv boş"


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


def build_team_map(rows: list[dict], fd_rows: list[dict], *, league_divs: dict[str, str] | None = None,
                   exact_dates: bool = False) -> dict[tuple[str, str], str]:
    """(lig, Understat adı) -> matches.csv adı.

    Aynı gün (±1) ve aynı skorlu maç çiftlerinden oy toplanır; bir ad en çok oyu alan adla eşlenir. Oy yoksa ya da
    belirsizse ad benzerliği >= 0.8 ile, o da yoksa eşleme yapılmaz (satır boş kalır; uydurma yok).
    """
    league_divs = LEAGUES if league_divs is None else league_divs
    by_key: dict[tuple[str, str, int, int], list[dict]] = defaultdict(list)
    names_by_div: dict[str, set[str]] = defaultdict(set)
    for f in fd_rows:
        names_by_div[f["div"]].update((f["home"], f["away"]))
        for shift in ((0,) if exact_dates else (-1, 0, 1)):
            day = (dt.date.fromisoformat(f["date"]) + dt.timedelta(days=shift)).isoformat()
            by_key[(f["div"], day, f["hg"], f["ag"])].append(f)
    votes: dict[tuple[str, str], Counter] = defaultdict(Counter)
    for r in rows:
        div = league_divs.get(r["lig"])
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
        names = names_by_div.get(league_divs.get(key[0], ""), set())
        if exact_dates and key[1] in names:
            out[key] = key[1]
            continue
        c = votes.get(key)
        if c:
            (top, n), *rest = c.most_common(2) + [(None, 0)]
            if n >= 3 and n >= 2 * rest[0][1]:
                out[key] = top
                continue
        scored = sorted(((_sim(key[1], n), n) for n in names), reverse=True)
        if scored and scored[0][0] >= 0.8 and (len(scored) == 1 or scored[0][0] - scored[1][0] >= 0.05):
            out[key] = scored[0][1]
    return out


def load_fd_rows(path: Path | None = None, divisions: Iterable[str] = tuple(LEAGUES.values()),
                 since: str = VERI_BASLANGIC) -> list[dict]:
    path = path or ROOT / "data" / "matches.csv"
    keep = set(divisions)
    since = min_tarih(since)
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
            if not excluded({"league": r.get("lig"), "home": r.get("ev"), "away": r.get("dep")}):
                out.append(r)
        return out


FD_XG_UST = 8.0  # bir takımın gerçek xG'si bunu aşmaz; aşan hücre xG değil şut sayısıdır


def fd_xg_gecerli(ev_xg: Any, dep_xg: Any, ev_sut: Any = None, dep_sut: Any = None) -> bool:
    """football-data satırındaki xG gerçekten xG mi? Kaynak bir kez iki sütunu eksik yayınlayınca şut sayıları xG
    sütununa kaymıştı (16 Ara 2026 Atromitos - AEK: 10/11, doğrusu 0,63/2,25)."""
    hx, ax, hs, as_ = (_finite(v) for v in (ev_xg, dep_xg, ev_sut, dep_sut))
    if hx is None or ax is None or max(hx, ax) > FD_XG_UST:
        return False
    return not (hs is not None and as_ is not None and hs + as_ > 0 and (hx, ax) == (hs, as_))


def fd_xg_satirlari(sezon_kok: Path, since: str = "2025-07-01") -> list[dict]:
    """``season_*/*.csv`` dosyalarındaki oynanmış maçların ``HxG/AxG`` satırları."""
    out = []
    for path in sorted(sezon_kok.glob("season_*/*.csv")):
        text = path.read_text(encoding="utf-8-sig", errors="ignore")
        for r in csv.DictReader(text.splitlines()):
            gun = None
            for fmt in ("%d/%m/%Y", "%d/%m/%y"):
                try:
                    gun = dt.datetime.strptime((r.get("Date") or "").strip(), fmt).date()
                    break
                except ValueError:
                    continue
            hg, ag = _finite(r.get("FTHG")), _finite(r.get("FTAG"))
            div, ev, dep = ((r.get(k) or "").strip() for k in ("Div", "HomeTeam", "AwayTeam"))
            if (gun is None or gun.isoformat() < since or hg is None or ag is None or not div or not ev or not dep
                    or ev == dep or excluded({"Div": div, "home": ev, "away": dep})
                    or not fd_xg_gecerli(r.get("HxG"), r.get("AxG"), r.get("HS"), r.get("AS"))):
                continue
            yil = gun.year if gun.month >= 7 else gun.year - 1
            out.append({"tarih": gun.isoformat(), "div": div, "sezon": f"{yil}/{(yil + 1) % 100:02d}", "ev": ev, "dep": dep,
                        "hg": int(hg), "ag": int(ag), "ev_xg": round(float(r["HxG"]), 4), "dep_xg": round(float(r["AxG"]), 4),
                        "kaynak": f"football-data:{path.parent.name}"})
    return out


def fd_xg_yenile(sezon_kok: Path | None = None, path: Path | None = None) -> dict[str, int]:
    """Depodaki sezon dosyalarından ``fd_xg_maclar.csv.gz``'yi yeniler; kaynaktaki düzeltme eski satırın yerine geçer."""
    path = path or FD_XG_FILE
    eski = read_fd_xg(path)
    anahtar = lambda r: (r["tarih"], r["div"], r["ev"], r["dep"])  # noqa: E731
    satirlar = {anahtar(r): r for r in eski}
    satirlar.update({anahtar(r): r for r in fd_xg_satirlari(sezon_kok or ROOT / "data" / "global_odds" / "latest")})
    rows = sorted(satirlar.values(), key=anahtar)
    if rows != sorted(eski, key=anahtar) or not path.exists():
        import io

        buf = io.StringIO()
        w = csv.DictWriter(buf, FD_XG_FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
        path.parent.mkdir(parents=True, exist_ok=True)
        gecici = path.with_suffix(".tmp")
        gecici.write_bytes(gzip.compress(buf.getvalue().encode("utf-8"), mtime=0))
        gecici.replace(path)
    return {"satir": len(rows), "yeni": len(rows) - len(eski)}


def read_fd_xg(path: Path | None = None) -> list[dict]:
    """football-data.co.uk ``HxG/AxG`` arşivini (``data/xg/fd_xg_maclar.csv.gz``) okur."""
    path = path or FD_XG_FILE
    if not path.exists():
        return []
    with gzip.open(path, "rt", encoding="utf-8", newline="") as fh:
        out = []
        for r in csv.DictReader(fh):
            if (excluded({"Div": r.get("div"), "home": r.get("ev"), "away": r.get("dep")})
                    or not fd_xg_gecerli(r.get("ev_xg"), r.get("dep_xg"))):
                continue
            try:
                out.append({
                    "tarih": str(r["tarih"]).strip(),
                    "div": str(r["div"]).strip(),
                    "sezon": str(r["sezon"]).strip(),
                    "ev": str(r["ev"]).strip(),
                    "dep": str(r["dep"]).strip(),
                    "hg": int(r["hg"]),
                    "ag": int(r["ag"]),
                    "ev_xg": float(r["ev_xg"]),
                    "dep_xg": float(r["dep_xg"]),
                    "kaynak": str(r.get("kaynak") or "football-data").strip(),
                })
            except (KeyError, TypeError, ValueError):
                continue
        return out


def write_xg(rows: list[dict], path: Path | None = None) -> None:
    path = path or XG_FILE
    path.parent.mkdir(parents=True, exist_ok=True)
    # Veri başlangıcı öncesi sezon/maç arşive yazılmaz (--hepsi eski sezonları çekse bile).
    rows = sorted((r for r in rows if satir_tutulur(r.get("tarih"), r.get("sezon"))
                   and not excluded({"league": r.get("lig"), "home": r.get("ev"), "away": r.get("dep")})),
                  key=lambda r: (r["tarih"], r["lig"], r["ev"]))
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
           session=None, path: Path | None = None, fd_path: Path | None = None,
           arsiv: bool = False) -> dict[str, Any]:
    """Seçilen lig-sezonları çek, dosyaya birleştir, matches.csv adlarını yeniden eşle.

    ``arsiv=True``: önce her lig için worldfootballR arşivini indir (geçmiş), sonra Understat'ı dene (güncel).
    Understat aynı maç için veri verirse onunki kalır (merge sırası)."""
    import requests

    session = session or requests.Session()
    old = read_xg(path)
    new: list[dict] = []
    durum: dict[str, str] = {}
    first = True
    leagues = list(leagues)
    if arsiv:
        for league in leagues:
            rows, status = fetch_wfr_league(session, league)
            durum[f"{league}/arsiv"] = f"{status}, {len(rows)} maç"
            new.extend(rows)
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


# ------------------------------------------------------------------------------------------------ ilk motor bağlantısı
# Açık maç günü (ilk motor) lig kodu -> matches.csv bölümü. Rusya ligi ilk motorun lig listesinde yok.
OPEN_MATCHDAY_DIV = {"ENG_1_premier-league": "E0", "ESP_1_la-liga": "SP1", "ITA_1_serie-a": "I1",
                     "GER_1_bundesliga": "D1", "FRA_1_ligue-1": "F1"}
_XG_CACHE: dict[str, tuple[float, list[dict]]] = {}
_FD_XG_CACHE: dict[str, tuple[float, list[dict]]] = {}


def _cached_xg(path: Path | None = None) -> list[dict]:
    path = path or XG_FILE
    try:
        mtime = path.stat().st_mtime
    except OSError:
        return []
    hit = _XG_CACHE.get(str(path))
    if hit is None or hit[0] != mtime:
        hit = (mtime, read_xg(path))
        _XG_CACHE[str(path)] = hit
    return hit[1]


def _cached_fd_xg(path: Path | None = None) -> list[dict]:
    path = path or FD_XG_FILE
    try:
        mtime = path.stat().st_mtime
    except OSError:
        return []
    hit = _FD_XG_CACHE.get(str(path))
    if hit is None or hit[0] != mtime:
        hit = (mtime, read_fd_xg(path))
        _FD_XG_CACHE[str(path)] = hit
    return hit[1]


class SourcedXG(NamedTuple):
    home: float
    away: float
    source: str


FixtureKey = tuple[str, str, str]


def _verified_xg(rows: list[dict], results: list[dict], league: str, aliases: dict[tuple[str, str], str],
                 source: str) -> dict[FixtureKey, SourcedXG]:
    # Compare the full fixture identity and reject ambiguity, independent of provider row order.
    records: dict[FixtureKey, set[tuple[int, int, float, float]]] = defaultdict(set)
    for r in rows:
        h, a = aliases.get((league, r["ev"])), aliases.get((league, r["dep"]))
        hx, ax = _finite(r["ev_xg"]), _finite(r["dep_xg"])
        if not h or not a or h == a or hx is None or ax is None or min(hx, ax) < 0:
            continue
        records[(r["tarih"], h, a)].add((r["hg"], r["ag"], hx, ax))

    scores: dict[FixtureKey, set[tuple[int, int]]] = defaultdict(set)
    for r in results:
        scores[(r["date"], r["home"], r["away"])].add((r["hg"], r["ag"]))
    out = {}
    for key in scores.keys() & records.keys():
        if len(scores[key]) != 1 or len(records[key]) != 1:
            continue
        hg, ag, hx, ax = next(iter(records[key]))
        if (hg, ag) in scores[key]:
            out[key] = SourcedXG(hx, ax, source)
    return out


def sourced_xg_lookup(league_code: str, results: Iterable[dict], *, path: Path | None = None,
                      fd_xg_path: Path | None = None) -> dict[FixtureKey, SourcedXG]:
    """Oynanmış maç için kaynaklı xG: aynı lig, gün, sıralı takımlar ve tam zaman skoru.

    Önce Understat arşivi, sonra football-data HxG/AxG. Yakın tarih veya çelişki eşleşme sayılmaz.
    """
    if os.environ.get("QUANTFOOT_GERCEK_XG", "1") == "0":
        return {}
    div = OPEN_MATCHDAY_DIV.get(league_code, league_code)
    lig = next((k for k, v in LEAGUES.items() if v == div), None)
    fd = []
    for r in results:
        day = str(r.get("date") or "").strip()[:10]
        try:
            dt.date.fromisoformat(day)
        except ValueError:
            continue
        hg, ag = _finite(r.get("ft_home")), _finite(r.get("ft_away"))
        home, away = str(r.get("home") or "").strip(), str(r.get("away") or "").strip()
        if hg is None or ag is None or min(hg, ag) < 0 or not hg.is_integer() or not ag.is_integer():
            continue
        if home and away and home != away:
            fd.append({"div": div, "date": day, "home": home, "away": away, "hg": int(hg), "ag": int(ag)})
    if not fd:
        return {}
    days = {f["date"] for f in fd}
    out: dict[FixtureKey, SourcedXG] = {}
    if lig is not None:
        rows = [r for r in _cached_xg(path) if r["lig"] == lig and r["tarih"] in days]
        aliases = build_team_map(rows, fd, exact_dates=True)
        out = _verified_xg(rows, fd, lig, aliases, "understat")
    if fd_xg_path is not None or path is None:
        rows = [dict(r, lig=div) for r in _cached_fd_xg(fd_xg_path) if r["div"] == div and r["tarih"] in days]
        aliases = build_team_map(rows, fd, league_divs={div: div}, exact_dates=True)
        fallback = _verified_xg(rows, fd, div, aliases, "football-data")
        for key, value in fallback.items():
            out.setdefault(key, value)
    return out


def real_xg_lookup(league_code: str, results: Iterable[dict], *, path: Path | None = None,
                   fd_xg_path: Path | None = None) -> dict[FixtureKey, tuple[float, float]]:
    """Compatibility wrapper for callers that only need the pair of xG values."""
    return {key: (xg.home, xg.away) for key, xg in
            sourced_xg_lookup(league_code, results, path=path, fd_xg_path=fd_xg_path).items()}
