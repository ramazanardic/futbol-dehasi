#!/usr/bin/env python3
"""Açık kaynaklı derin tamamlama ve çapraz doğrulamalı arşiv onarım betiği.

Uygulanan işlemler (tamamı kadın futbolundan arındırılmış ve doğrulama kapılıdır):
1. MIT ``xgabora/Club-Football-Match-Data-2000-2025`` (``EloRatings.csv``, SHA-256 doğrulamalı)
   üzerinden ``data/matches.csv`` içindeki eksik 2020+ ``HomeElo``/``AwayElo`` alanlarını doldurur
   (mevcut dolu Elo değerleri üzerinde medyan fark ≤ 5.0 kapısı zorunludur).
2. ODC-BY 1.0 ``schochastics/football-data`` (``goals_time`` 23 CSV + ``goals_time2`` 2020–2025
   JSON'ları) üzerinden 2020+ kulüp golcü/asist/gol-dakikası arşivi
   (``data/arsiv/gol_dakikalari.csv.gz``) üretir, tüm golleri tam maçlardan İY skoru türetir
   (bilinen İY'lerle ≥ %99,0 uyum kapısı zorunludur) ve hem ``matches.csv`` hem ``maclar.csv.gz``
   eksik İY alanlarını doldurur.
3. CC0-1.0 ``openfootball`` (``england``, ``deutschland``, ``italy``, ``espana``, ``europe``)
   2025-26 ve 2026-27 taze sezon dosyalarından eksik maç ve İY skorlarını çelişki ve tekrar
   kontrolüyle ekler (3 bilinen hatalı York City kaydını kesin dışlar).
4. ``data/arsiv/ozet.json`` özetini ``arsiv_ozet.refresh_summary`` ile yeniler.
"""

from __future__ import annotations

import argparse
import bisect
from collections import defaultdict
import csv
import datetime as dt
import gzip
import io
import json
import re
from pathlib import Path
import statistics
import sys

import requests

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

from arsiv_2020_tamamla import (  # noqa: E402
    BAD_OF_NATIONAL_ROWS,
    _atomic_write_bytes,
    _download_verified_bytes,
    _load_intl_dedupe_keys,
    _load_matches_dedupe_keys,
    _match_keys,
    _parse_score,
    _season_of,
    _valid_half,
    _write_csv_crlf,
)
from arsiv_kur import of_key  # noqa: E402
from arsiv_ozet import refresh_summary  # noqa: E402
from quantfoot.data.arsiv import (  # noqa: E402
    COLS as ARCHIVE_COLS,
    parse_football_txt,
    team_key,
    tur_of,
)
from quantfoot.data.fixture_scope import excluded, is_women_match  # noqa: E402

XGABORA_SHA = "25882a58a736daf7ece3781940eac17ae1117a66"
XGABORA_ELO_URL = (
    f"https://raw.githubusercontent.com/xgabora/Club-Football-Match-Data-2000-2025/{XGABORA_SHA}/data/EloRatings.csv"
)
XGABORA_ELO_SHA256 = "1bbd3f8b171407483cf6e0a5a37fa983b9e9bf53a62a92f537bbe40d7dbb36f1"

SCHOCHASTICS_SHA = "6ba5e7e8f8657b6ccdeb0e89778765423f8d5aaf"
SCHOCHASTICS_RAW_BASE = f"https://raw.githubusercontent.com/schochastics/football-data/{SCHOCHASTICS_SHA}/data"
SCHOCHASTICS_GT2_API = f"https://api.github.com/repos/schochastics/football-data/contents/data/goals_time2?ref={SCHOCHASTICS_SHA}"

GOALS_TIME_FILES = (
    "aut-bundesliga.csv",
    "bel-pro-league.csv",
    "bundesliga.csv",
    "champions-league.csv",
    "cze-1-fotbalova-liga.csv",
    "dfb-pokal.csv",
    "eng-fa-cup.csv",
    "eng-league-cup.csv",
    "eng-premier-league.csv",
    "esp-copa-del-rey.csv",
    "esp-primera-division.csv",
    "europa-league.csv",
    "fra-coupe-de-france.csv",
    "fra-ligue-1.csv",
    "gre-super-league.csv",
    "ita-serie-a.csv",
    "ned-eredivisie.csv",
    "nor-eliteserien.csv",
    "pol-ekstraklasa.csv",
    "por-primeira-liga.csv",
    "sco-premiership.csv",
    "sui-super-league.csv",
    "tur-sueperlig.csv",
)
GOALS_TIME2_SEASONS = ("2020-2021", "2021-2022", "2022-2023", "2023-2024", "2024-2025")

GOAL_COLS = [
    "tarih", "sezon", "yarisma", "ev", "dep", "hg", "ag",
    "dakika", "ilk_yari", "gol_takim", "oyuncu", "asist", "kaynak",
]
_GAME_RE = re.compile(r"^(.+?)\s+vs\.\s+(.+?)\s+(\d+):(\d+)$")
_OF_SKIP_RE = re.compile(r"(?:^|/)(?:readme|notes)\.txt$", re.I)

BAD_YORK_CONFLICTS = frozenset({
    ("2025-11-05", "york", "gateshead"),
    ("2025-11-08", "eastleigh", "york"),
    ("2025-11-15", "york", "morecambe"),
})


def _is_first_half_minute(raw_minute: object) -> bool:
    text = str(raw_minute or "").strip().rstrip("'")
    if not text:
        return False
    if text.startswith("45+"):
        return True
    if text.isdigit():
        return int(text) <= 45
    return False


def _norm_minute(raw_minute: object) -> str:
    return str(raw_minute or "").strip().rstrip("'")


def _build_elo_series(elo_bytes: bytes, *, min_date: str = "2019-01-01") -> dict[str, list[tuple[str, float]]]:
    series: dict[str, list[tuple[str, float]]] = defaultdict(list)
    for row in csv.DictReader(io.StringIO(elo_bytes.decode("utf-8-sig"))):
        day = (row.get("date") or "").strip()
        club = (row.get("club") or "").strip()
        raw_elo = (row.get("elo") or "").strip()
        if not day or day < min_date or not club or not raw_elo:
            continue
        try:
            dt.date.fromisoformat(day)
            val = float(raw_elo)
        except ValueError:
            continue
        series[club].append((day, val))
        tk = team_key(club)
        if tk and tk != club:
            series[tk].append((day, val))
    for key in series:
        series[key].sort()
    return series


def _lookup_elo(
    series: dict[str, list[tuple[str, float]]],
    team: str,
    match_date: str,
    *,
    max_age_days: int = 180,
) -> float | None:
    try:
        md = dt.date.fromisoformat(match_date)
    except ValueError:
        return None
    for cand in (team, team_key(team)):
        arr = series.get(cand)
        if not arr:
            continue
        idx = bisect.bisect_right(arr, (match_date, float("inf"))) - 1
        if idx >= 0:
            ed, val = arr[idx]
            if (md - dt.date.fromisoformat(ed)).days <= max_age_days:
                return val
    return None


def fill_matches_elo_from_xgabora(
    matches_path: Path,
    *,
    elo_bytes: bytes | None = None,
    cache_path: Path | None = None,
    session: requests.Session | None = None,
    since: str = "2020-01-01",
    max_age_days: int = 180,
    max_median_diff: float = 5.0,
    dry_run: bool = False,
) -> dict[str, object]:
    """2020+ matches.csv boş HomeElo/AwayElo alanlarını MIT xgabora/EloRatings ile doldurur."""
    if not matches_path.is_file():
        return {"rows_read": 0, "filled": 0, "verified_n": 0, "median_abs_diff": None}
    raw_bytes = (
        elo_bytes
        if elo_bytes is not None
        else _download_verified_bytes(
            XGABORA_ELO_URL, XGABORA_ELO_SHA256, "xgabora EloRatings",
            cache_path=cache_path, session=session,
        )
    )
    series = _build_elo_series(raw_bytes)

    with matches_path.open("rt", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        fieldnames = list(reader.fieldnames or [])
        rows = list(reader)

    diffs: list[float] = []
    filled = 0
    for row in rows:
        day = (row.get("MatchDate") or "").strip()
        if not day or day < since:
            continue
        if excluded(row) or is_women_match(row.get("Division", ""), row.get("HomeTeam", ""), row.get("AwayTeam", "")):
            continue
        he_raw = (row.get("HomeElo") or "").strip()
        ae_raw = (row.get("AwayElo") or "").strip()
        if he_raw:
            try:
                known_h = float(he_raw)
                pred_h = _lookup_elo(series, row.get("HomeTeam", ""), day, max_age_days=max_age_days)
                if pred_h is not None:
                    diffs.append(abs(pred_h - known_h))
            except ValueError:
                pass
            continue
        if ae_raw:
            continue
        he = _lookup_elo(series, row.get("HomeTeam", ""), day, max_age_days=max_age_days)
        ae = _lookup_elo(series, row.get("AwayTeam", ""), day, max_age_days=max_age_days)
        if he is None or ae is None:
            continue
        row["HomeElo"] = f"{round(he, 2)}"
        row["AwayElo"] = f"{round(ae, 2)}"
        filled += 1

    median_diff = statistics.median(diffs) if diffs else None
    if diffs and median_diff is not None and median_diff > max_median_diff:
        raise ValueError(
            f"xgabora Elo çapraz doğrulama başarısız: medyan fark {median_diff:.2f} > {max_median_diff}"
        )

    if not dry_run and filled > 0:
        _write_csv_crlf(matches_path, fieldnames, rows)
    return {
        "rows_read": len(rows),
        "filled": filled,
        "verified_n": len(diffs),
        "median_abs_diff": round(median_diff, 3) if median_diff is not None else None,
    }


def parse_goals_time_csv(
    csv_text: str,
    comp_name: str,
    *,
    since: str = "2020-01-01",
) -> tuple[list[dict[str, str]], dict[tuple[str, str, str, tuple[int, int]], set[tuple[int, int]]]]:
    """schochastics goals_time CSV içeriğinden 2020+ gol olayları ve tam İY skorları çıkarır."""
    by_match: dict[tuple[str, str], list[dict[str, str]]] = defaultdict(list)
    for row in csv.DictReader(io.StringIO(csv_text)):
        day = (row.get("date") or "").strip()
        if day >= since:
            by_match[(day, (row.get("game") or "").strip())].append(row)

    events: list[dict[str, str]] = []
    derived_ht: dict[tuple[str, str, str, tuple[int, int]], set[tuple[int, int]]] = defaultdict(set)
    for (day, game), goals in by_match.items():
        m = _GAME_RE.match(game)
        if not m:
            continue
        home, away = m.group(1).strip(), m.group(2).strip()
        hg, ag = int(m.group(3)), int(m.group(4))
        if excluded({"competition": comp_name, "home": home, "away": away}) or is_women_match(comp_name, home, away):
            continue
        hk, ak = team_key(home), team_key(away)
        if not hk or not ak or hk == ak:
            continue
        season = _season_of(day)
        hh = ha = 0
        ht_ok = len(goals) == hg + ag
        for g in goals:
            minute = _norm_minute(g.get("time"))
            fh = _is_first_half_minute(minute)
            gteam = (g.get("scoring_team") or "").strip()
            gt_key = team_key(gteam)
            side = "home" if gt_key == hk else ("away" if gt_key == ak else "")
            if fh:
                if side == "home":
                    hh += 1
                elif side == "away":
                    ha += 1
                else:
                    ht_ok = False
            events.append({
                "tarih": day,
                "sezon": season,
                "yarisma": comp_name,
                "ev": home,
                "dep": away,
                "hg": str(hg),
                "ag": str(ag),
                "dakika": minute,
                "ilk_yari": "1" if fh else "0",
                "gol_takim": gteam,
                "oyuncu": (g.get("scoring_player") or "").strip(),
                "asist": "",
                "kaynak": "schochastics",
            })
        if ht_ok and 0 <= hh <= hg and 0 <= ha <= ag:
            derived_ht[(day, hk, ak, (hg, ag))].add((hh, ha))
    return events, derived_ht


def parse_goals_time2_json(
    payload: list[dict],
    *,
    since: str = "2020-01-01",
) -> tuple[list[dict[str, str]], dict[tuple[str, str, str, tuple[int, int]], set[tuple[int, int]]]]:
    """schochastics goals_time2 JSON listesinden gol+asist olayları ve İY skorları çıkarır."""
    events: list[dict[str, str]] = []
    derived_ht: dict[tuple[str, str, str, tuple[int, int]], set[tuple[int, int]]] = defaultdict(set)
    for item in payload:
        day = str(item.get("date") or "").strip()[:10]
        if not day or day < since:
            continue
        raw_league = str(item.get("league") or "").strip()
        comp_name = re.sub(r"-\d{4}-\d{4}$", "", raw_league)
        home = str(item.get("home") or "").strip()
        away = str(item.get("away") or "").strip()
        ft = _parse_score(item.get("GH"), item.get("GA"))
        if not comp_name or not home or not away or ft is None:
            continue
        if excluded({"competition": comp_name, "home": home, "away": away}) or is_women_match(comp_name, home, away):
            continue
        hk, ak = team_key(home), team_key(away)
        if not hk or not ak or hk == ak:
            continue
        hg, ag = ft
        incidents = (item.get("incident") or {}).get("incidents") or []
        goal_rows = [inc for inc in incidents if str(inc.get("incident_type") or "") == "Goal"]
        season = _season_of(day)
        hh = ha = 0
        ht_ok = len(goal_rows) == hg + ag
        for g in goal_rows:
            minute = _norm_minute(g.get("minute"))
            fh = _is_first_half_minute(minute)
            side = str(g.get("team") or "").strip().lower()
            gteam = home if side == "home" else (away if side == "away" else "")
            if fh:
                if side == "home":
                    hh += 1
                elif side == "away":
                    ha += 1
                else:
                    ht_ok = False
            events.append({
                "tarih": day,
                "sezon": season,
                "yarisma": comp_name,
                "ev": home,
                "dep": away,
                "hg": str(hg),
                "ag": str(ag),
                "dakika": minute,
                "ilk_yari": "1" if fh else "0",
                "gol_takim": gteam,
                "oyuncu": str(g.get("player_name") or "").strip(),
                "asist": str(g.get("assist_player_name") or "").strip(),
                "kaynak": "schochastics",
            })
        if ht_ok and 0 <= hh <= hg and 0 <= ha <= ag:
            derived_ht[(day, hk, ak, ft)].add((hh, ha))
    return events, derived_ht


def _merge_goal_events_and_ht(
    batches: list[tuple[list[dict[str, str]], dict[tuple[str, str, str, tuple[int, int]], set[tuple[int, int]]]]],
) -> tuple[list[dict[str, str]], dict[tuple[str, str, str, tuple[int, int]], tuple[int, int]]]:
    deduped: dict[tuple[str, str, str, str, str], dict[str, str]] = {}
    all_ht: dict[tuple[str, str, str, tuple[int, int]], set[tuple[int, int]]] = defaultdict(set)
    for events, ht_map in batches:
        for ev in events:
            hk, ak = team_key(ev["ev"]), team_key(ev["dep"])
            key = (ev["tarih"], hk, ak, ev["dakika"], ev["oyuncu"].casefold())
            prev = deduped.get(key)
            if prev is None or (not prev["asist"] and ev["asist"]):
                deduped[key] = ev
        for mk, vals in ht_map.items():
            all_ht[mk].update(vals)
    unambiguous_ht = {mk: next(iter(vals)) for mk, vals in all_ht.items() if len(vals) == 1}
    sorted_events = sorted(
        deduped.values(),
        key=lambda r: (r["tarih"], r["yarisma"], r["ev"], r["dakika"], r["oyuncu"]),
    )
    return sorted_events, unambiguous_ht


def collect_schochastics_goal_events(
    *,
    session: requests.Session | None = None,
    since: str = "2020-01-01",
) -> tuple[list[dict[str, str]], dict[tuple[str, str, str, tuple[int, int]], tuple[int, int]]]:
    """goals_time (23 CSV) + goals_time2 (2020-25 JSON) kaynaklarından gol olayları ve İY türetir."""
    client = session or requests.Session()
    batches = []
    for fname in GOALS_TIME_FILES:
        resp = client.get(f"{SCHOCHASTICS_RAW_BASE}/goals_time/{fname}", timeout=45)
        resp.raise_for_status()
        comp_name = fname[:-4]
        batches.append(parse_goals_time_csv(resp.text, comp_name, since=since))

    listing = client.get(SCHOCHASTICS_GT2_API, timeout=30)
    listing.raise_for_status()
    json_names = sorted(
        it["name"]
        for it in listing.json()
        if it["name"].endswith(".json") and any(s in it["name"] for s in GOALS_TIME2_SEASONS)
    )
    for jname in json_names:
        resp = client.get(f"{SCHOCHASTICS_RAW_BASE}/goals_time2/{jname}", timeout=45)
        resp.raise_for_status()
        batches.append(parse_goals_time2_json(resp.json(), since=since))

    return _merge_goal_events_and_ht(batches)


def write_gol_dakikalari(out_path: Path, events: list[dict[str, str]], *, dry_run: bool = False) -> int:
    if not dry_run:
        buf = io.StringIO()
        writer = csv.DictWriter(buf, fieldnames=GOAL_COLS, lineterminator="\r\n", extrasaction="ignore")
        writer.writeheader()
        writer.writerows(events)
        payload = gzip.compress(buf.getvalue().encode("utf-8"), compresslevel=9)
        _atomic_write_bytes(out_path, payload)
    return len(events)


def apply_derived_ht_with_gate(
    matches_path: Path,
    maclar_path: Path,
    derived_ht: dict[tuple[str, str, str, tuple[int, int]], tuple[int, int]],
    *,
    since: str = "2020-01-01",
    min_accuracy: float = 0.99,
    dry_run: bool = False,
) -> dict[str, object]:
    """İY skoru türetimini bilinen matches.csv skorlarıyla doğrular (>=%99) ve boş İY'leri doldurur."""
    with matches_path.open("rt", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        m_fields = list(reader.fieldnames or [])
        m_rows = list(reader)

    agree = diff = 0
    m_filled = 0
    to_fill: list[tuple[dict[str, str], tuple[int, int]]] = []
    for row in m_rows:
        day = (row.get("MatchDate") or "").strip()
        if day < since or excluded(row) or is_women_match(row.get("Division", ""), row.get("HomeTeam", ""), row.get("AwayTeam", "")):
            continue
        ft = _parse_score(row.get("FTHome"), row.get("FTAway"))
        if ft is None:
            continue
        hk, ak = team_key(row.get("HomeTeam", "")), team_key(row.get("AwayTeam", ""))
        if not hk or not ak or hk == ak:
            continue
        ht_pred = derived_ht.get((day, hk, ak, ft))
        if ht_pred is None or not _valid_half(ht_pred, ft):
            continue
        if (row.get("HTHome") or "").strip() and (row.get("HTAway") or "").strip():
            cur = _parse_score(row.get("HTHome"), row.get("HTAway"))
            if cur == ht_pred:
                agree += 1
            elif cur is not None:
                diff += 1
        elif (row.get("HTHome") or "").strip() == "" and (row.get("HTAway") or "").strip() == "":
            to_fill.append((row, ht_pred))

    total_checked = agree + diff
    accuracy = (agree / total_checked) if total_checked else 1.0
    if total_checked > 0 and accuracy < min_accuracy:
        raise ValueError(
            f"Gol dakikası İY doğrulama kapısı başarısız: {agree}/{total_checked} ({accuracy:.4f}) < {min_accuracy}"
        )

    for row, ht_pred in to_fill:
        row["HTHome"] = str(ht_pred[0])
        row["HTAway"] = str(ht_pred[1])
        if "HTResult" in row and (row.get("HTResult") or "").strip() == "":
            row["HTResult"] = "H" if ht_pred[0] > ht_pred[1] else "A" if ht_pred[0] < ht_pred[1] else "D"
        m_filled += 1

    if not dry_run and m_filled > 0:
        _write_csv_crlf(matches_path, m_fields, m_rows)

    a_filled = 0
    if maclar_path.is_file():
        with gzip.open(maclar_path, "rt", encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            a_fields = list(reader.fieldnames or ARCHIVE_COLS)
            a_rows = list(reader)
        for row in a_rows:
            day = (row.get("tarih") or "").strip()
            if day < since or row.get("durum") != "FT":
                continue
            if (row.get("iy_ev") or "").strip() != "" or (row.get("iy_dep") or "").strip() != "":
                continue
            if excluded(row) or is_women_match(row.get("yarisma", ""), row.get("ev", ""), row.get("dep", "")):
                continue
            ft = _parse_score(row.get("hg"), row.get("ag"))
            if ft is None:
                continue
            hk, ak = team_key(row.get("ev", "")), team_key(row.get("dep", ""))
            if not hk or not ak or hk == ak:
                continue
            ht_pred = derived_ht.get((day, hk, ak, ft))
            if ht_pred is None or not _valid_half(ht_pred, ft):
                continue
            row["iy_ev"] = str(ht_pred[0])
            row["iy_dep"] = str(ht_pred[1])
            a_filled += 1
        if not dry_run and a_filled > 0:
            buf = io.StringIO()
            writer = csv.DictWriter(buf, fieldnames=a_fields, lineterminator="\r\n", extrasaction="ignore")
            writer.writeheader()
            for row in a_rows:
                writer.writerow({c: ("" if row.get(c) is None else row[c]) for c in a_fields})
            _atomic_write_bytes(maclar_path, gzip.compress(buf.getvalue().encode("utf-8"), compresslevel=9))

    return {
        "matches_checked": total_checked,
        "matches_agree": agree,
        "matches_diff": diff,
        "accuracy": round(accuracy, 4),
        "matches_filled": m_filled,
        "maclar_filled": a_filled,
    }


def fetch_fresh_openfootball(
    *,
    session: requests.Session | None = None,
    min_date: str = "2025-07-01",
    max_date: str = "2026-12-14",
) -> list[dict]:
    """openfootball/england, deutschland, italy, espana, europe 2025-26/2026-27 taze maçlarını okur."""
    client = session or requests.Session()
    targets: list[tuple[str, str]] = []
    for repo in ("england", "deutschland", "italy", "espana"):
        for season in ("2025-26", "2026-27"):
            resp = client.get(f"https://api.github.com/repos/openfootball/{repo}/contents/{season}", timeout=20)
            if resp.status_code != 200:
                continue
            for item in resp.json():
                if item["name"].endswith(".txt") and not _OF_SKIP_RE.search(item["name"]):
                    targets.append((repo, item["path"]))

    eu_tree = client.get("https://api.github.com/repos/openfootball/europe/git/trees/master?recursive=1", timeout=25)
    if eu_tree.status_code == 200:
        for node in eu_tree.json().get("tree") or []:
            path = node.get("path") or ""
            if path.endswith(".txt") and ("2025-26" in path or "2026-27" in path) and not _OF_SKIP_RE.search(path):
                targets.append(("europe", path))

    rows: list[dict] = []
    for repo, rel_path in targets:
        raw_url = f"https://raw.githubusercontent.com/openfootball/{repo}/master/{rel_path}"
        resp = client.get(raw_url, timeout=30)
        if resp.status_code != 200:
            continue
        comp_key = of_key(Path(repo) / rel_path, Path("."))
        for r in parse_football_txt(resp.text, rel_path, comp_key, kaynak="openfootball"):
            day = str(r.get("tarih") or "").strip()
            if not day or day < min_date or day > max_date:
                continue
            if r.get("durum") != "FT":
                continue
            ft = _parse_score(r.get("hg"), r.get("ag"))
            if ft is None:
                continue
            if excluded(r) or is_women_match(r.get("yarisma", ""), r.get("ev", ""), r.get("dep", "")):
                continue
            hk, ak = team_key(r.get("ev", "")), team_key(r.get("dep", ""))
            if not hk or not ak or hk == ak:
                continue
            if (day, hk, ak) in BAD_YORK_CONFLICTS:
                continue
            ht = _parse_score(r.get("iy_ev"), r.get("iy_dep"))
            if not _valid_half(ht, ft):
                r["iy_ev"] = None
                r["iy_dep"] = None
            rows.append(r)
    return rows


def apply_openfootball_updates(
    maclar_path: Path,
    matches_path: Path,
    of_rows: list[dict],
    *,
    intl_path: Path | None = None,
    dry_run: bool = False,
) -> dict[str, int]:
    """CC0 openfootball 2025/26-2026/27 satırlarıyla boş İY doldurur ve yeni maç ekler."""
    with gzip.open(maclar_path, "rt", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        a_fields = list(reader.fieldnames or ARCHIVE_COLS)
        a_rows = list(reader)

    comp_types: dict[str, str] = {}
    known_keys: set[tuple] = set()
    same_day_scores: dict[tuple[str, str, str], set[tuple[int, int]]] = defaultdict(set)
    ht_fill_idx: dict[tuple[str, str, str, tuple[int, int]], list[dict[str, str]]] = defaultdict(list)

    for row in a_rows:
        comp = (row.get("yarisma") or "").strip()
        if comp and (row.get("tur") or "").strip():
            comp_types.setdefault(comp, row["tur"].strip())
        day = (row.get("tarih") or "").strip()
        ft = _parse_score(row.get("hg"), row.get("ag"))
        if not day or ft is None:
            continue
        hk, ak = team_key(row.get("ev", "")), team_key(row.get("dep", ""))
        if not hk or not ak or hk == ak:
            continue
        same_day_scores[(day, hk, ak)].add(ft)
        try:
            known_keys.update(_match_keys(day, hk, ak, ft))
        except ValueError:
            continue
        if row.get("durum") == "FT" and (row.get("iy_ev") or "").strip() == "" and (row.get("iy_dep") or "").strip() == "":
            ht_fill_idx[(day, hk, ak, ft)].append(row)

    known_keys |= _load_matches_dedupe_keys(matches_path)
    resolved_intl = intl_path if intl_path is not None else matches_path.with_name("international_results.csv")
    known_keys |= _load_intl_dedupe_keys(resolved_intl)

    # matches.csv'deki aynı gün FT skorlarını da çelişki korumasına ekle
    if matches_path.is_file():
        with matches_path.open("rt", encoding="utf-8-sig", newline="") as stream:
            for row in csv.DictReader(stream):
                day = (row.get("MatchDate") or "").strip()
                ft = _parse_score(row.get("FTHome"), row.get("FTAway"))
                if not day or day < "2025-07-01" or ft is None:
                    continue
                hk, ak = team_key(row.get("HomeTeam", "")), team_key(row.get("AwayTeam", ""))
                if hk and ak and hk != ak:
                    same_day_scores[(day, hk, ak)].add(ft)

    # Boş İY indeksle (OF içinden çelişkisiz)
    of_ht: dict[tuple[str, str, str, tuple[int, int]], set[tuple[int, int]]] = defaultdict(set)
    for item in of_rows:
        ht = _parse_score(item.get("iy_ev"), item.get("iy_dep"))
        ft = _parse_score(item.get("hg"), item.get("ag"))
        if ft is None or not _valid_half(ht, ft):
            continue
        hk, ak = team_key(item.get("ev", "")), team_key(item.get("dep", ""))
        if hk and ak and hk != ak:
            of_ht[(item["tarih"], hk, ak, ft)].add(ht)  # type: ignore[arg-type]

    maclar_ht_filled = 0
    for k, target_rows in ht_fill_idx.items():
        vals = of_ht.get(k)
        if not vals or len(vals) != 1:
            continue
        ht_val = next(iter(vals))
        for trow in target_rows:
            if (trow.get("iy_ev") or "").strip() == "" and (trow.get("iy_dep") or "").strip() == "":
                trow["iy_ev"] = str(ht_val[0])
                trow["iy_dep"] = str(ht_val[1])
                maclar_ht_filled += 1

    # Yeni maçları ekle (same_day_scores içinde farklı FT varsa çelişki nedeniyle ekleme!)
    added = 0
    conflict_skipped = 0
    for item in of_rows:
        day = item["tarih"]
        ft = _parse_score(item.get("hg"), item.get("ag"))
        yarisma = (item.get("yarisma") or "").strip()
        if ft is None or not yarisma:
            continue
        hk, ak = team_key(item.get("ev", "")), team_key(item.get("dep", ""))
        if not hk or not ak or hk == ak:
            continue
        sig = (
            day, yarisma, str(item.get("ev") or "").strip(),
            str(item.get("dep") or "").strip(), str(ft[0]), str(ft[1]),
        )
        if sig in BAD_OF_NATIONAL_ROWS:
            conflict_skipped += 1
            continue
        existing_fts = same_day_scores.get((day, hk, ak))
        if existing_fts and ft not in existing_fts:
            conflict_skipped += 1
            continue
        keys = _match_keys(day, hk, ak, ft)
        if any(k in known_keys for k in keys):
            continue
        known_keys.update(keys)
        same_day_scores[(day, hk, ak)].add(ft)
        ht = _parse_score(item.get("iy_ev"), item.get("iy_dep"))
        if not _valid_half(ht, ft):
            ht = None
        tur = comp_types.setdefault(yarisma, tur_of(yarisma))
        a_rows.append({
            "tarih": day,
            "sezon": (item.get("sezon") or _season_of(day)),
            "yarisma": yarisma,
            "tur": tur,
            "ev": item["ev"],
            "dep": item["dep"],
            "hg": str(ft[0]),
            "ag": str(ft[1]),
            "iy_ev": "" if ht is None else str(ht[0]),
            "iy_dep": "" if ht is None else str(ht[1]),
            "durum": "FT",
            "ham_skor": "",
            "kaynak": "openfootball",
        })
        added += 1

    # matches.csv içinde kalan boş 2025+ İY'leri de aynı OF haritasıyla doldur
    matches_ht_filled = 0
    if matches_path.is_file() and of_ht:
        with matches_path.open("rt", encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            m_fields = list(reader.fieldnames or [])
            m_rows = list(reader)
        for row in m_rows:
            day = (row.get("MatchDate") or "").strip()
            if day < "2025-07-01":
                continue
            if (row.get("HTHome") or "").strip() != "" or (row.get("HTAway") or "").strip() != "":
                continue
            ft = _parse_score(row.get("FTHome"), row.get("FTAway"))
            if ft is None:
                continue
            hk, ak = team_key(row.get("HomeTeam", "")), team_key(row.get("AwayTeam", ""))
            vals = of_ht.get((day, hk, ak, ft))
            if not vals or len(vals) != 1:
                continue
            ht_val = next(iter(vals))
            row["HTHome"] = str(ht_val[0])
            row["HTAway"] = str(ht_val[1])
            if "HTResult" in row and (row.get("HTResult") or "").strip() == "":
                row["HTResult"] = "H" if ht_val[0] > ht_val[1] else "A" if ht_val[0] < ht_val[1] else "D"
            matches_ht_filled += 1
        if not dry_run and matches_ht_filled > 0:
            _write_csv_crlf(matches_path, m_fields, m_rows)

    if not dry_run and (added > 0 or maclar_ht_filled > 0):
        buf = io.StringIO()
        writer = csv.DictWriter(buf, fieldnames=a_fields, lineterminator="\r\n", extrasaction="ignore")
        writer.writeheader()
        for row in a_rows:
            writer.writerow({c: ("" if row.get(c) is None else row[c]) for c in a_fields})
        _atomic_write_bytes(maclar_path, gzip.compress(buf.getvalue().encode("utf-8"), compresslevel=9))
        refresh_summary(maclar_path)

    return {
        "of_rows_parsed": len(of_rows),
        "maclar_ht_filled": maclar_ht_filled,
        "matches_ht_filled": matches_ht_filled,
        "maclar_added": added,
        "conflict_skipped": conflict_skipped,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=ROOT / "data")
    parser.add_argument("--since", default="2020-01-01")
    parser.add_argument("--skip-elo", action="store_true")
    parser.add_argument("--skip-goals", action="store_true")
    parser.add_argument("--skip-openfootball", action="store_true")
    parser.add_argument("--elo-cache", type=Path, default=None)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    matches_path = args.data / "matches.csv"
    maclar_path = args.data / "arsiv" / "maclar.csv.gz"
    goals_path = args.data / "arsiv" / "gol_dakikalari.csv.gz"
    summary: dict[str, object] = {"dry_run": args.dry_run}

    if not args.skip_elo:
        summary["elo"] = fill_matches_elo_from_xgabora(
            matches_path, cache_path=args.elo_cache, since=args.since, dry_run=args.dry_run,
        )

    if not args.skip_goals:
        events, derived_ht = collect_schochastics_goal_events(since=args.since)
        goals_n = write_gol_dakikalari(goals_path, events, dry_run=args.dry_run)
        ht_res = apply_derived_ht_with_gate(
            matches_path, maclar_path, derived_ht, since=args.since, dry_run=args.dry_run,
        )
        summary["schochastics_goals"] = {
            "goal_events_written": goals_n,
            "derived_ht_matches": len(derived_ht),
            **ht_res,
        }

    if not args.skip_openfootball:
        of_rows = fetch_fresh_openfootball()
        summary["openfootball"] = apply_openfootball_updates(
            maclar_path, matches_path, of_rows, dry_run=args.dry_run,
        )

    if not args.dry_run and maclar_path.is_file():
        refresh_summary(maclar_path)

    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
