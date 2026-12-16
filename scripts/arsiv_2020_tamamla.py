#!/usr/bin/env python3
"""2020 sonrası lisanslı/izinli arşiv tamamlama ve doğrulanmış onarım betiği.

Uygulanan işlemler (tamamı kadın futbolundan arındırılmış ve tekrar kontrollüdür):
1. ``maclar.csv.gz`` içindeki yarışma düzeyinde doğrulanmış kadın turnuvalarını temizler
   (erkek kulüplerindeki takma ad yanlış pozitiflerini korur).
2. Bağımsız resmî kaynaklarla yanlışlığı doğrulanan 3 OpenFootball National League
   satırını kaldırır (yerine doğru ESPN/Football Charts kayıtları korunur).
3. ``2020-01-01`` sonrası tamamlanmış ``FT=0-0`` erkek maçlarında boş İY alanlarını
   deterministik biçimde ``0-0`` (ve ``HTResult="D"``) olarak tamamlar.
4. CC BY 4.0 Football Charts (sabit commit ``58fb2c95``, SHA-256 doğrulamalı, 88 erkek
   ligi) verisiyle ``maclar.csv.gz`` boş İY alanlarını doldurur ve her iki arşivde de
   ±1 gün toleransla bulunmayan tarihli maçları ``fc/<lig>`` olarak ekler.
5. Herkese açık ESPN scoreboard (``site.api.espn.com``) ile istenen tarih aralığındaki
   tamamlanmış 90 dakika (``FT``) erkek maçlarını ``espn/<slug>`` olarak ekler.
6. ``data/arsiv/ozet.json`` özetini ``arsiv_ozet.refresh_summary`` ile yeniler.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import gzip
import hashlib
import io
import json
import math
import os
from pathlib import Path
import re
import sys
import tempfile

import pandas as pd
import requests

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

from arsiv_espn_tara import compact as espn_compact  # noqa: E402
from arsiv_ozet import refresh_summary  # noqa: E402
from quantfoot.data.arsiv import (  # noqa: E402
    COLS as ARCHIVE_COLS,
    espn_rows,
    team_key,
    tur_of,
)
from quantfoot.data.fixture_scope import excluded, is_women_match  # noqa: E402

FC_URL = (
    "https://huggingface.co/datasets/Damir81/football-charts-results-goal-timing/"
    "resolve/58fb2c95c88635843e68639cad13d20d6f4b315d/football_charts_matches.csv"
)
FC_SHA256 = "08d1a0863d703550fe6e7fb1ef9faed4ea3cea95c664012373b1a1e1f159be10"
FC_WOMEN_LEAGUES = frozenset({"wbelgium1", "wfrance1", "wgermany1", "wsweden"})

BAD_OF_NATIONAL_ROWS = frozenset({
    ("2025-11-05", "england/5-nationalleague", "York City", "Gateshead FC", "2", "1"),
    ("2025-11-08", "england/5-nationalleague", "Eastleigh FC", "York City", "2", "2"),
    ("2025-11-15", "england/5-nationalleague", "York City", "Morecambe FC", "3", "0"),
})

ESPN_SCOREBOARD_URL = "https://site.api.espn.com/apis/site/v2/sports/soccer/all/scoreboard"
ESPN_UA = {"User-Agent": "QuantFoot/3.0 (kisisel futbol arastirmasi; dusuk hizli okuma)"}

SCHOCHASTICS_URL = (
    "https://raw.githubusercontent.com/schochastics/football-data/"
    "6ba5e7e8f8657b6ccdeb0e89778765423f8d5aaf/data/results/games.parquet"
)
SCHOCHASTICS_SHA256 = "a3f4ec5d922179bd15a7fba889471e71cffa4800cb5109982e956610e658db8d"

MARTJ42_URL = (
    "https://raw.githubusercontent.com/martj42/international_results/"
    "ca84241bb3eed854a1956a2fab442fe4daad40dd/results.csv"
)


def _to_int(value: object) -> int | None:
    if value is None:
        return None
    text = str(value).strip()
    if not text:
        return None
    try:
        parsed = float(text)
    except ValueError:
        return None
    if not math.isfinite(parsed) or parsed < 0 or parsed != int(parsed):
        return None
    return int(parsed)


def _parse_score(home: object, away: object) -> tuple[int, int] | None:
    h, a = _to_int(home), _to_int(away)
    return None if h is None or a is None else (h, a)


def _valid_half(ht: tuple[int, int] | None, ft: tuple[int, int]) -> bool:
    return ht is not None and 0 <= ht[0] <= ft[0] and 0 <= ht[1] <= ft[1]


def _season_of(date_str: str) -> str:
    year, month = int(date_str[:4]), int(date_str[5:7])
    start = year if month >= 7 else year - 1
    return f"{start}/{str(start + 1)[2:]}"


def _atomic_write_bytes(path: Path, payload: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=f".{path.name}.", dir=str(path.parent))
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(payload)
        os.replace(tmp_name, path)
    except BaseException:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
        raise


def _write_csv_crlf(path: Path, fieldnames: list[str], rows: list[dict]) -> None:
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=fieldnames, lineterminator="\r\n", extrasaction="ignore")
    writer.writeheader()
    writer.writerows(rows)
    _atomic_write_bytes(path, buf.getvalue().encode("utf-8"))


def _download_verified_bytes(
    url: str,
    expected_sha256: str,
    label: str,
    *,
    cache_path: Path | None = None,
    session: requests.Session | None = None,
) -> bytes:
    if cache_path is not None and cache_path.is_file():
        candidate = cache_path.read_bytes()
        if hashlib.sha256(candidate).hexdigest() == expected_sha256:
            return candidate
    client = session or requests.Session()
    resp = client.get(url, timeout=120)
    resp.raise_for_status()
    raw = resp.content
    digest = hashlib.sha256(raw).hexdigest()
    if digest != expected_sha256:
        raise ValueError(f"{label} SHA-256 uyuşmazlığı: {digest} != {expected_sha256}")
    if cache_path is not None:
        _atomic_write_bytes(cache_path, raw)
    return raw


def clean_and_fill_matches_csv(
    matches_path: Path,
    *,
    since: str = "2020-01-01",
    dry_run: bool = False,
) -> dict[str, int]:
    """2020+ tamamlanmış FT=0-0 maçlarda boş İY alanlarını 0-0 (ve HTResult='D') yapar."""
    if not matches_path.is_file():
        return {"rows_read": 0, "zero_zero_filled": 0}
    with matches_path.open("rt", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        fieldnames = list(reader.fieldnames or [])
        rows = list(reader)
    filled = 0
    for row in rows:
        day = (row.get("MatchDate") or "").strip()
        if not day or day < since:
            continue
        if excluded(row) or is_women_match(row.get("Division", ""), row.get("HomeTeam", ""), row.get("AwayTeam", "")):
            continue
        if _parse_score(row.get("FTHome"), row.get("FTAway")) != (0, 0):
            continue
        if (row.get("HTHome") or "").strip() == "" and (row.get("HTAway") or "").strip() == "":
            row["HTHome"] = "0"
            row["HTAway"] = "0"
            if "HTResult" in row and (row.get("HTResult") or "").strip() == "":
                row["HTResult"] = "D"
            filled += 1
    if not dry_run and filled > 0:
        _write_csv_crlf(matches_path, fieldnames, rows)
    return {"rows_read": len(rows), "zero_zero_filled": filled}


def fill_matches_csv_halftime_from_sources(
    matches_path: Path,
    maclar_path: Path,
    fc_rows: list[dict] | None = None,
    *,
    since: str = "2020-01-01",
    dry_run: bool = False,
) -> dict[str, int]:
    """2020+ matches.csv boş İY alanlarını maclar.csv.gz + FC üzerinden tekil/çelişkisiz doldurur."""
    if not matches_path.is_file():
        return {"rows_read": 0, "filled": 0, "conflicts": 0}
    ht_lookup: dict[tuple[str, str, str, tuple[int, int]], set[tuple[int, int]]] = {}
    if maclar_path.is_file():
        with gzip.open(maclar_path, "rt", encoding="utf-8-sig", newline="") as stream:
            for row in csv.DictReader(stream):
                day = (row.get("tarih") or "").strip()
                if day < since or row.get("durum") != "FT":
                    continue
                if excluded(row) or is_women_match(row.get("yarisma", ""), row.get("ev", ""), row.get("dep", "")):
                    continue
                ft = _parse_score(row.get("hg"), row.get("ag"))
                ht = _parse_score(row.get("iy_ev"), row.get("iy_dep"))
                if ft is None or not _valid_half(ht, ft):
                    continue
                hk, ak = team_key(row.get("ev", "")), team_key(row.get("dep", ""))
                if hk and ak and hk != ak:
                    ht_lookup.setdefault((day, hk, ak, ft), set()).add(ht)  # type: ignore[arg-type]
    if fc_rows:
        for item in fc_rows:
            if item["date"] < since or item["ht"] is None:
                continue
            hk, ak = team_key(item["home"]), team_key(item["away"])
            if hk and ak and hk != ak:
                ht_lookup.setdefault((item["date"], hk, ak, item["ft"]), set()).add(item["ht"])

    with matches_path.open("rt", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        fieldnames = list(reader.fieldnames or [])
        rows = list(reader)

    filled = 0
    conflicts = 0
    for row in rows:
        day = (row.get("MatchDate") or "").strip()
        if not day or day < since:
            continue
        if excluded(row) or is_women_match(row.get("Division", ""), row.get("HomeTeam", ""), row.get("AwayTeam", "")):
            continue
        if (row.get("HTHome") or "").strip() != "" or (row.get("HTAway") or "").strip() != "":
            continue
        ft = _parse_score(row.get("FTHome"), row.get("FTAway"))
        if ft is None:
            continue
        hk, ak = team_key(row.get("HomeTeam", "")), team_key(row.get("AwayTeam", ""))
        if not hk or not ak or hk == ak:
            continue
        vals = ht_lookup.get((day, hk, ak, ft))
        if not vals:
            continue
        if len(vals) > 1:
            conflicts += 1
            continue
        ht = next(iter(vals))
        if not _valid_half(ht, ft):
            continue
        row["HTHome"] = str(ht[0])
        row["HTAway"] = str(ht[1])
        if "HTResult" in row and (row.get("HTResult") or "").strip() == "":
            row["HTResult"] = "H" if ht[0] > ht[1] else "A" if ht[0] < ht[1] else "D"
        filled += 1

    if not dry_run and filled > 0:
        _write_csv_crlf(matches_path, fieldnames, rows)
    return {"rows_read": len(rows), "filled": filled, "conflicts": conflicts}


def download_and_parse_fc(
    *,
    cache_path: Path | None = None,
    session: requests.Session | None = None,
) -> dict:
    """CC BY 4.0 Football Charts CSV dosyasını SHA-256 doğrulamasıyla okur."""
    raw = _download_verified_bytes(
        FC_URL, FC_SHA256, "Football Charts", cache_path=cache_path, session=session,
    )

    by_key: dict[tuple[str, str, str, str], set[tuple[tuple[int, int], tuple[int, int] | None, str, str]]] = {}
    rejected = 0
    reader = csv.DictReader(io.StringIO(raw.decode("utf-8-sig")))
    for row in reader:
        league = (row.get("league") or "").strip()
        if not league or league in FC_WOMEN_LEAGUES:
            continue
        home = (row.get("home_team") or "").strip()
        away = (row.get("away_team") or "").strip()
        if excluded(row) or is_women_match(league, home, away):
            continue
        day = (row.get("match_date") or "").strip()
        try:
            dt.date.fromisoformat(day)
        except ValueError:
            rejected += 1
            continue
        if day < "2020-01-01" or not home or not away or home.casefold() == away.casefold():
            continue
        ft = _parse_score(row.get("home_goals"), row.get("away_goals"))
        parts = (row.get("ft_result") or "").split(":")
        if ft is None or len(parts) != 2 or _parse_score(*parts) != ft:
            rejected += 1
            continue
        ht_parts = (row.get("ht_result") or "").split(":")
        ht = _parse_score(*ht_parts) if len(ht_parts) == 2 else None
        if ht is not None and not _valid_half(ht, ft):
            ht = None
        key = (league, day, home.casefold(), away.casefold())
        by_key.setdefault(key, set()).add((ft, ht, home, away))

    consistent: list[dict] = []
    conflicts = 0
    for (league, day, _, _), vals in sorted(by_key.items()):
        scores = {(ft, ht) for ft, ht, _, _ in vals}
        if len(scores) != 1:
            conflicts += 1
            continue
        ft, ht, home, away = next(iter(vals))
        consistent.append({
            "league": league,
            "date": day,
            "home": home,
            "away": away,
            "ft": ft,
            "ht": ht,
        })
    return {
        "rows": consistent,
        "leagues": sorted({r["league"] for r in consistent}),
        "rejected": rejected,
        "conflicts": conflicts,
    }


def fetch_espn_ft_rows(
    bas_date: str,
    bit_date: str,
    leagues_csv: Path,
    *,
    session: requests.Session | None = None,
) -> dict:
    """ESPN herkese açık scoreboard üzerinden tarih aralığındaki tamamlanmış FT erkek maçlarını çeker."""
    d0 = dt.date.fromisoformat(bas_date)
    d1 = dt.date.fromisoformat(bit_date)
    if d1 < d0:
        raise ValueError(f"Bitiş tarihi başlangıçtan küçük olamaz: {bit_date} < {bas_date}")
    leagues: dict[str, tuple[str, str]] = {}
    if leagues_csv.is_file():
        with leagues_csv.open("rt", encoding="utf-8-sig", newline="") as stream:
            for row in csv.DictReader(stream):
                leagues[row["id"]] = (row["slug"], row["ad"])

    client = session or requests.Session()
    client.headers.update(ESPN_UA)
    compact_rows: list[dict] = []
    days_fetched = 0
    for offset in range((d1 - d0).days + 1):
        day = d0 + dt.timedelta(days=offset)
        resp = client.get(
            ESPN_SCOREBOARD_URL,
            params={"dates": day.strftime("%Y%m%d"), "limit": 1000},
            timeout=40,
        )
        resp.raise_for_status()
        compact_rows.extend(espn_compact(resp.json()))
        days_fetched += 1

    mapped = espn_rows(compact_rows, leagues)
    ft_rows: list[dict] = []
    women_skipped = 0
    non_ft_skipped = 0
    for r in mapped:
        if r.get("durum") != "FT" or r.get("hg") is None or r.get("ag") is None:
            non_ft_skipped += 1
            continue
        if excluded(r) or is_women_match(r.get("yarisma", ""), r.get("ev", ""), r.get("dep", "")):
            women_skipped += 1
            continue
        ft_rows.append(r)
    return {
        "days_fetched": days_fetched,
        "compact_count": len(compact_rows),
        "ft_rows": ft_rows,
        "women_skipped": women_skipped,
        "non_ft_skipped": non_ft_skipped,
    }


def _match_keys(date_str: str, home_key: str, away_key: str, ft: tuple[int, int]) -> list[tuple]:
    day = dt.date.fromisoformat(date_str)
    return [((day + dt.timedelta(days=delta)).isoformat(), home_key, away_key, ft) for delta in (-1, 0, 1)]


def _load_matches_dedupe_keys(matches_path: Path) -> set[tuple]:
    seen: set[tuple] = set()
    if not matches_path.is_file():
        return seen
    with matches_path.open("rt", encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            day = (row.get("MatchDate") or "").strip()
            ft = _parse_score(row.get("FTHome"), row.get("FTAway"))
            if not day or ft is None:
                continue
            hk, ak = team_key(row.get("HomeTeam", "")), team_key(row.get("AwayTeam", ""))
            if not hk or not ak or hk == ak:
                continue
            try:
                seen.update(_match_keys(day, hk, ak, ft))
            except ValueError:
                continue
    return seen


def _load_intl_dedupe_keys(intl_path: Path) -> set[tuple]:
    seen: set[tuple] = set()
    if not intl_path.is_file():
        return seen
    with intl_path.open("rt", encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            day = (row.get("date") or "").strip()
            ft = _parse_score(row.get("home_score"), row.get("away_score"))
            if not day or ft is None:
                continue
            hk, ak = team_key(row.get("home_team", "")), team_key(row.get("away_team", ""))
            if not hk or not ak or hk == ak:
                continue
            try:
                seen.update(_match_keys(day, hk, ak, ft))
            except ValueError:
                continue
    return seen


def _metin(value: object) -> str:
    """Boş/NaN/None hücre -> ""; diğerleri kırpılmış metin."""
    if value is None or (isinstance(value, float) and value != value):
        return ""
    text = str(value).strip()
    return "" if text.casefold() in {"nan", "none", "null", "<na>"} else text


def download_and_parse_schochastics(
    *,
    cache_path: Path | None = None,
    session: requests.Session | None = None,
    since: str = "2020-01-01",
) -> dict:
    """ODC-BY 1.0 schochastics/football-data parquet arşivini SHA-256 doğrulamasıyla okur."""
    raw = _download_verified_bytes(
        SCHOCHASTICS_URL, SCHOCHASTICS_SHA256, "schochastics", cache_path=cache_path, session=session,
    )
    frame = pd.read_parquet(io.BytesIO(raw), columns=["home", "away", "date", "gh", "ga", "full_time", "competition", "level"])
    frame = frame[(frame["full_time"] == "F") & (frame["date"].astype(str) >= since)]
    rows: list[dict] = []
    leagues: set[str] = set()
    women_skipped = 0
    rejected = 0
    for rec in frame.itertuples(index=False):
        day = str(rec.date)[:10]
        try:
            dt.date.fromisoformat(day)
        except ValueError:
            rejected += 1
            continue
        # NaN "or" ile boşa düşmez (NaN doğru-değerlidir): str(NaN) "nan" takım adı üretiyordu (2.710 satır).
        comp, home, away = (_metin(v) for v in (rec.competition, rec.home, rec.away))
        ft = _parse_score(rec.gh, rec.ga)
        if not comp or not home or not away or home.casefold() == away.casefold() or ft is None:
            rejected += 1
            continue
        meta = {"competition": comp, "home": home, "away": away}
        if excluded(meta) or is_women_match(comp, home, away):
            women_skipped += 1
            continue
        slug = re.sub(r"[^a-z0-9-]+", "-", comp.lower()).strip("-")
        if not slug:
            rejected += 1
            continue
        yarisma = f"odc/{slug}"
        tur = "kita_kulup" if str(rec.level or "").strip().lower() == "international" else "lig"
        rows.append({
            "date": day,
            "yarisma": yarisma,
            "tur": tur,
            "home": home,
            "away": away,
            "ft": ft,
        })
        leagues.add(yarisma)
    return {
        "rows": rows,
        "leagues": sorted(leagues),
        "women_skipped": women_skipped,
        "rejected": rejected,
    }


def sync_international_results(
    intl_path: Path,
    *,
    session: requests.Session | None = None,
    dry_run: bool = False,
) -> dict[str, object]:
    """CC0 martj42/international_results güncel erkek milli maçlarını ekler."""
    if not intl_path.is_file():
        return {"before": 0, "after": 0, "added": 0, "max_date": ""}
    with intl_path.open("rt", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        fieldnames = list(reader.fieldnames or [])
        local_rows = list(reader)

    seen = {
        ((r.get("date") or "").strip(), (r.get("home_team") or "").strip(),
         (r.get("away_team") or "").strip(), (r.get("tournament") or "").strip())
        for r in local_rows
    }
    client = session or requests.Session()
    resp = client.get(MARTJ42_URL, timeout=60)
    resp.raise_for_status()
    added = 0
    for row in csv.DictReader(io.StringIO(resp.content.decode("utf-8-sig"))):
        tourn = (row.get("tournament") or "").strip()
        home = (row.get("home_team") or "").strip()
        away = (row.get("away_team") or "").strip()
        day = (row.get("date") or "").strip()
        if not day or not home or not away:
            continue
        if excluded(row) or is_women_match(tourn, home, away):
            continue
        if _parse_score(row.get("home_score"), row.get("away_score")) is None:
            continue
        key = (day, home, away, tourn)
        if key in seen:
            continue
        seen.add(key)
        local_rows.append(row)
        added += 1

    if not dry_run and added > 0:
        _write_csv_crlf(intl_path, fieldnames, local_rows)
    dates = [r.get("date", "") for r in local_rows if r.get("date")]
    return {
        "before": len(local_rows) - added,
        "after": len(local_rows),
        "added": added,
        "max_date": max(dates) if dates else "",
    }


def repair_and_extend_maclar(
    maclar_path: Path,
    matches_path: Path,
    *,
    fc_rows: list[dict] | None = None,
    espn_ft_rows: list[dict] | None = None,
    odc_rows: list[dict] | None = None,
    intl_path: Path | None = None,
    since: str = "2020-01-01",
    dry_run: bool = False,
) -> dict:
    """maclar.csv.gz üzerinde kadın temizliği, 3 yanlış satır, 0-0 İY ve FC/ESPN/ODC-BY eklemelerini uygular."""
    with gzip.open(maclar_path, "rt", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        fieldnames = list(reader.fieldnames or ARCHIVE_COLS)
        raw_rows = list(reader)

    kept_rows: list[dict[str, str]] = []
    removed_women = 0
    removed_bad_of = 0
    zero_zero_filled = 0
    comp_types: dict[str, str] = {}
    archive_keys: set[tuple] = set()
    ht_fill_index: dict[tuple[str, str, str, tuple[int, int]], list[dict[str, str]]] = {}

    for row in raw_rows:
        comp = (row.get("yarisma") or "").strip()
        if is_women_match(comp, "", ""):
            removed_women += 1
            continue
        sig = (
            (row.get("tarih") or "").strip(),
            comp,
            (row.get("ev") or "").strip(),
            (row.get("dep") or "").strip(),
            (row.get("hg") or "").strip(),
            (row.get("ag") or "").strip(),
        )
        if sig in BAD_OF_NATIONAL_ROWS:
            removed_bad_of += 1
            continue

        day = (row.get("tarih") or "").strip()
        durum = (row.get("durum") or "").strip()
        ft = _parse_score(row.get("hg"), row.get("ag"))
        if day >= since and durum == "FT" and ft == (0, 0):
            if (row.get("iy_ev") or "").strip() == "" and (row.get("iy_dep") or "").strip() == "":
                row["iy_ev"] = "0"
                row["iy_dep"] = "0"
                zero_zero_filled += 1

        if comp and (row.get("tur") or "").strip():
            comp_types.setdefault(comp, row["tur"].strip())

        if day and ft is not None:
            hk, ak = team_key(row.get("ev", "")), team_key(row.get("dep", ""))
            if hk and ak and hk != ak:
                try:
                    archive_keys.update(_match_keys(day, hk, ak, ft))
                    if durum == "FT" and (row.get("iy_ev") or "").strip() == "" and (row.get("iy_dep") or "").strip() == "":
                        ht_fill_index.setdefault((day, hk, ak, ft), []).append(row)
                except ValueError:
                    pass
        kept_rows.append(row)

    resolved_intl = intl_path if intl_path is not None else matches_path.with_name("international_results.csv")
    known_keys = archive_keys | _load_matches_dedupe_keys(matches_path) | _load_intl_dedupe_keys(resolved_intl)

    fc_ht_filled = 0
    fc_added = 0
    fc_added_leagues: set[str] = set()
    if fc_rows:
        # Mevcut arşivde İY alanı boş olan FT satırlarını FC ile doldur (aynı gün + aynı FT)
        fc_by_identity: dict[tuple[str, str, str, tuple[int, int]], set[tuple[int, int]]] = {}
        for item in fc_rows:
            if item["ht"] is None:
                continue
            hk, ak = team_key(item["home"]), team_key(item["away"])
            if hk and ak and hk != ak:
                fc_by_identity.setdefault((item["date"], hk, ak, item["ft"]), set()).add(item["ht"])
        for identity_key, target_rows in ht_fill_index.items():
            halves = fc_by_identity.get(identity_key)
            if not halves or len(halves) != 1:
                continue
            ht_val = next(iter(halves))
            for trow in target_rows:
                if (trow.get("iy_ev") or "").strip() == "" and (trow.get("iy_dep") or "").strip() == "":
                    trow["iy_ev"] = str(ht_val[0])
                    trow["iy_dep"] = str(ht_val[1])
                    fc_ht_filled += 1

        # Eksik maçları fc/<lig> yarışma adıyla ekle
        for item in fc_rows:
            hk, ak = team_key(item["home"]), team_key(item["away"])
            if not hk or not ak or hk == ak:
                continue
            keys = _match_keys(item["date"], hk, ak, item["ft"])
            if any(k in known_keys for k in keys):
                continue
            known_keys.update(keys)
            yarisma = f"fc/{item['league']}"
            comp_types.setdefault(yarisma, "lig")
            ht = item["ht"]
            kept_rows.append({
                "tarih": item["date"],
                "sezon": _season_of(item["date"]),
                "yarisma": yarisma,
                "tur": comp_types[yarisma],
                "ev": item["home"],
                "dep": item["away"],
                "hg": str(item["ft"][0]),
                "ag": str(item["ft"][1]),
                "iy_ev": "" if ht is None else str(ht[0]),
                "iy_dep": "" if ht is None else str(ht[1]),
                "durum": "FT",
                "ham_skor": "",
                "kaynak": "football_charts",
            })
            fc_added += 1
            fc_added_leagues.add(yarisma)

    espn_added = 0
    if espn_ft_rows:
        for item in espn_ft_rows:
            day = (item.get("tarih") or "").strip()
            ft = _parse_score(item.get("hg"), item.get("ag"))
            yarisma = (item.get("yarisma") or "").strip()
            if not day or ft is None or not yarisma:
                continue
            hk, ak = team_key(item.get("ev", "")), team_key(item.get("dep", ""))
            if not hk or not ak or hk == ak:
                continue
            keys = _match_keys(day, hk, ak, ft)
            if any(k in known_keys for k in keys):
                continue
            known_keys.update(keys)
            tur = comp_types.setdefault(yarisma, tur_of(yarisma))
            kept_rows.append({
                "tarih": day,
                "sezon": (item.get("sezon") or _season_of(day)),
                "yarisma": yarisma,
                "tur": tur,
                "ev": item["ev"],
                "dep": item["dep"],
                "hg": str(ft[0]),
                "ag": str(ft[1]),
                "iy_ev": "",
                "iy_dep": "",
                "durum": "FT",
                "ham_skor": "",
                "kaynak": "espn",
            })
            espn_added += 1

    odc_added = 0
    odc_added_leagues: set[str] = set()
    if odc_rows:
        for item in odc_rows:
            day = item["date"]
            ft = item["ft"]
            yarisma = item["yarisma"]
            hk, ak = team_key(item["home"]), team_key(item["away"])
            if not hk or not ak or hk == ak:
                continue
            keys = _match_keys(day, hk, ak, ft)
            if any(k in known_keys for k in keys):
                continue
            known_keys.update(keys)
            tur = comp_types.setdefault(yarisma, item["tur"])
            kept_rows.append({
                "tarih": day,
                "sezon": _season_of(day),
                "yarisma": yarisma,
                "tur": tur,
                "ev": item["home"],
                "dep": item["away"],
                "hg": str(ft[0]),
                "ag": str(ft[1]),
                "iy_ev": "",
                "iy_dep": "",
                "durum": "FT",
                "ham_skor": "",
                "kaynak": "schochastics",
            })
            odc_added += 1
            odc_added_leagues.add(yarisma)

    if not dry_run:
        buf = io.StringIO()
        writer = csv.DictWriter(buf, fieldnames=fieldnames, lineterminator="\r\n", extrasaction="ignore")
        writer.writeheader()
        for row in kept_rows:
            writer.writerow({col: ("" if row.get(col) is None else row[col]) for col in fieldnames})
        payload = gzip.compress(buf.getvalue().encode("utf-8"), compresslevel=9)
        _atomic_write_bytes(maclar_path, payload)
        refresh_summary(maclar_path)

    return {
        "input_rows": len(raw_rows),
        "output_rows": len(kept_rows),
        "removed_women_tournaments": removed_women,
        "removed_bad_openfootball": removed_bad_of,
        "zero_zero_filled": zero_zero_filled,
        "fc_ht_filled": fc_ht_filled,
        "fc_added": fc_added,
        "fc_added_leagues": sorted(fc_added_leagues),
        "espn_added": espn_added,
        "odc_added": odc_added,
        "odc_added_leagues": sorted(odc_added_leagues),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=ROOT / "data")
    parser.add_argument("--since", default="2020-01-01")
    parser.add_argument("--espn-bas", default="2026-11-29")
    parser.add_argument("--espn-bit", default="2026-12-13")
    parser.add_argument("--skip-fc", action="store_true")
    parser.add_argument("--skip-espn", action="store_true")
    parser.add_argument("--skip-odc", action="store_true")
    parser.add_argument("--skip-intl", action="store_true")
    parser.add_argument("--skip-matches-ht", action="store_true")
    parser.add_argument("--fc-cache", type=Path, default=None)
    parser.add_argument("--odc-cache", type=Path, default=None)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    matches_path = args.data / "matches.csv"
    intl_path = args.data / "international_results.csv"
    maclar_path = args.data / "arsiv" / "maclar.csv.gz"
    leagues_csv = args.data / "arsiv" / "espn_ligler.csv"

    fc_data = None if args.skip_fc else download_and_parse_fc(cache_path=args.fc_cache)
    odc_data = (
        None
        if args.skip_odc
        else download_and_parse_schochastics(cache_path=args.odc_cache, since=args.since)
    )
    espn_data = (
        None
        if args.skip_espn
        else fetch_espn_ft_rows(args.espn_bas, args.espn_bit, leagues_csv)
    )
    intl_res = None if args.skip_intl else sync_international_results(intl_path, dry_run=args.dry_run)
    matches_res = clean_and_fill_matches_csv(matches_path, since=args.since, dry_run=args.dry_run)
    maclar_res = repair_and_extend_maclar(
        maclar_path,
        matches_path,
        fc_rows=None if fc_data is None else fc_data["rows"],
        espn_ft_rows=None if espn_data is None else espn_data["ft_rows"],
        odc_rows=None if odc_data is None else odc_data["rows"],
        intl_path=intl_path,
        since=args.since,
        dry_run=args.dry_run,
    )
    matches_ht_res = (
        None
        if args.skip_matches_ht
        else fill_matches_csv_halftime_from_sources(
            matches_path,
            maclar_path,
            fc_rows=None if fc_data is None else fc_data["rows"],
            since=args.since,
            dry_run=args.dry_run,
        )
    )
    summary = {
        "dry_run": args.dry_run,
        "matches_csv": matches_res,
        **({"matches_csv_ht_fill": matches_ht_res} if matches_ht_res is not None else {}),
        **({"international_results_csv": intl_res} if intl_res is not None else {}),
        "maclar_csv_gz": maclar_res,
        **({"fc_summary": {"leagues": len(fc_data["leagues"]), "rows": len(fc_data["rows"]),
                           "rejected": fc_data["rejected"], "conflicts": fc_data["conflicts"]}}
           if fc_data is not None else {}),
        **({"odc_summary": {"leagues": len(odc_data["leagues"]), "rows": len(odc_data["rows"]),
                            "women_skipped": odc_data["women_skipped"], "rejected": odc_data["rejected"]}}
           if odc_data is not None else {}),
        **({"espn_summary": {"days": espn_data["days_fetched"], "ft_rows": len(espn_data["ft_rows"]),
                             "women_skipped": espn_data["women_skipped"], "non_ft_skipped": espn_data["non_ft_skipped"]}}
           if espn_data is not None else {}),
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
