#!/usr/bin/env python3
"""2025/26 ve 2026/27 sezonları öncelikli veri tamamlama ve doğrulama betiği.

Tamamı açık/serbest kaynaklı, gelecek sızıntısız (strict pre-match) ve kadın futbolu
yasağına (``quantfoot.data.fixture_scope``) %100 uyumlu 6 aşamadan oluşur:

1. ``sync_global_odds_2527``: ``data/global_odds/latest/season_2526/*.csv``, ``season_2627/*.csv``
   ve ``new_leagues/*.csv`` içindeki gerçek ``HxG/AxG`` değerlerini ``data/xg/fd_xg_maclar.csv.gz``
   altına, Betfair Exchange keskin borsa oranları (``BFE*``) ile hakem bilgisini
   ``data/arsiv/keskin_borsa_2527.csv.gz`` altına yazar; ``matches.csv``'deki eksik İY/istatistik/oran
   hücrelerini doldurur.
2. ``fill_missing_form_rows``: ``data/matches.csv`` içindeki eksik ``Form3Home/Form5Home/Form3Away/Form5Away``
   hücrelerini yalnızca maç tarihinden önceki aynı lig sonuçlarından doldurur.
3. ``fill_missing_elo_2527``: 2020-01-01 sonrası kronolojik ``matches.csv`` akışında yalnızca geçmiş
   ClubElo çıpasıyla hizalı ``_elo_step`` kullanarak eksik ``HomeElo/AwayElo`` çiftlerini doldurur
   (bilinen 2026/27 satırlarında kör korelasyon ≥ 0.80 kapısı zorunludur).
4. ``sync_openligadb_2527``: OpenLigaDB ``bl1/bl2/bl3`` (2025 ve 2026) biten maçlarından İY skorlarını
   ``data/arsiv/maclar.csv.gz`` içine ve gol dakikalarını ``data/arsiv/gol_dakikalari.csv.gz`` içine ekler.
5. ``sync_espn_summary_2527``: Eksik İY/istatistik bulunan öncelikli 2025/26 ve 2026/27 liglerinin ESPN
   ``/scoreboard`` + ``/summary`` verisinden 4 hedefi tek seferde günceller: ``matches.csv`` boş İY &
   şut/korner/faul/kart hücreleri, ``maclar.csv.gz`` boş İY skorları, ``gol_dakikalari.csv.gz`` ve
   ``data/arsiv/oyuncu_mac_2527.csv.gz`` (oyuncu maç istatistikleri).
"""

from __future__ import annotations

import argparse
from collections import defaultdict
import csv
import datetime as dt
import gzip
import io
import json
import math
from pathlib import Path
import statistics
import sys
import time
from typing import Callable, Iterable

import numpy as np
import pandas as pd
import requests

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

from arsiv_2020_tamamla import (  # noqa: E402
    _atomic_write_bytes,
    _parse_score,
    _season_of,
    _valid_half,
    _write_csv_crlf,
)
from arsiv_derin_tamamla import (  # noqa: E402
    GOAL_COLS,
    _is_first_half_minute,
    _norm_minute,
    write_gol_dakikalari,
)
from arsiv_guncelle import (  # noqa: E402
    ESPN_ALIAS,
    ESPN_FILL,
    FORM_COLS,
    NEW_LEAGUES,
    _team_col,
    resolve_espn_team,
)
from quantfoot.data.xg_arsiv import fd_xg_gecerli  # noqa: E402
from quantfoot.data.arsiv import COLS as ARCHIVE_COLS, espn_completed_phase, team_key  # noqa: E402
from quantfoot.data.elo_context import _canonical_club_key, _elo_step  # noqa: E402
from quantfoot.data.fixture_scope import excluded, is_women_match  # noqa: E402
from quantfoot.data.xg_arsiv import FD_XG_FIELDS  # noqa: E402
from quantfoot.evaluation.settlement import parse_espn_score_evidence  # noqa: E402

ESPN_BASE = "https://site.api.espn.com/apis/site/v2/sports/soccer/{slug}/{what}"
OPENLIGA_URL = "https://api.openligadb.de/getmatchdata/{league}/{season}"
UA = {"User-Agent": "QuantFoot/3.0 (kisisel futbol arastirmasi; github.com/ramazanardic/futbol-dehasi)"}

KESKIN_BORSA_COLS = [
    "tarih", "div", "sezon", "ev", "dep", "hg", "ag",
    "bfeh", "bfed", "bfea", "bfech", "bfecd", "bfeca",
    "bfe_o25", "bfe_u25", "bfec_o25", "bfec_u25",
    "hakem", "kaynak",
]
OYUNCU_MAC_COLS = [
    "tarih", "sezon", "yarisma", "takim", "rakip", "ev_dep", "oyuncu", "mevki",
    "ilk11", "sure_var", "gol", "asist", "sut", "isabetli_sut",
    "faul_yapan", "faul_alan", "sari", "kirmizi", "kurtaris", "kaynak",
]

# 2025/26 ve 2026/27'de eksik İY, istatistik ve gol dakikası olan öncelikli erkek ligleri
PRIORITY_ESPN_SLUGS: tuple[str, ...] = (
    "tur.1",
    "uefa.champions",
    "uefa.europa",
    "uefa.europa.conf",
    "uefa.champions_qual",
    "uefa.europa_qual",
    "uefa.europa.conf_qual",
    "rus.1",
    "eng.1",
    "eng.2",
    "eng.3",
    "eng.4",
    "eng.5",
    "esp.1",
    "esp.2",
    "ita.1",
    "ita.2",
    "ger.1",
    "ger.2",
    "fra.1",
    "fra.2",
    "ned.1",
    "bel.1",
    "por.1",
    "gre.1",
    "sco.1",
    "sco.2",
    "aut.1",
    "den.1",
    "nor.1",
    "swe.1",
    "usa.1",
    "mex.1",
    "bra.1",
    "arg.1",
    "jpn.1",
    "chn.1",
)

_REVERSE_ESPN_FILL: dict[str, str] = {v: k for k, v in ESPN_FILL.items()}

_ESPN_BOX_TO_MATCHES = {
    "totalShots": ("HomeShots", "AwayShots"),
    "shotsOnTarget": ("HomeTarget", "AwayTarget"),
    "foulsCommitted": ("HomeFouls", "AwayFouls"),
    "wonCorners": ("HomeCorners", "AwayCorners"),
    "yellowCards": ("HomeYellow", "AwayYellow"),
    "redCards": ("HomeRed", "AwayRed"),
}

_ODDS_FILL_MAP: dict[str, tuple[str, ...]] = {
    "MatchTime": ("Time",),
    "HTHome": ("HTHG",),
    "HTAway": ("HTAG",),
    "HTResult": ("HTR",),
    "HomeShots": ("HS",),
    "AwayShots": ("AS",),
    "HomeTarget": ("HST",),
    "AwayTarget": ("AST",),
    "HomeFouls": ("HF",),
    "AwayFouls": ("AF",),
    "HomeCorners": ("HC",),
    "AwayCorners": ("AC",),
    "HomeYellow": ("HY",),
    "AwayYellow": ("AY",),
    "HomeRed": ("HR",),
    "AwayRed": ("AR",),
    "OddHome": ("AvgH", "B365H"),
    "OddDraw": ("AvgD", "B365D"),
    "OddAway": ("AvgA", "B365A"),
    "MaxHome": ("MaxH",),
    "MaxDraw": ("MaxD",),
    "MaxAway": ("MaxA",),
    "Over25": ("Avg>2.5", "B365>2.5"),
    "Under25": ("Avg<2.5", "B365<2.5"),
    "MaxOver25": ("Max>2.5",),
    "MaxUnder25": ("Max<2.5",),
    "HandiSize": ("AHh",),
    "HandiHome": ("AvgAHH", "B365AHH"),
    "HandiAway": ("AvgAHA", "B365AHA"),
    "PSHome": ("PSH",),
    "PSDraw": ("PSD",),
    "PSAway": ("PSA",),
    "PSCHome": ("PSCH",),
    "PSCDraw": ("PSCD",),
    "PSCAway": ("PSCA",),
    "PSOver25": ("P>2.5",),
    "PSUnder25": ("P<2.5",),
    "PSCOver25": ("PC>2.5",),
    "PSCUnder25": ("PC<2.5",),
}
_NEW_ODDS_FILL_MAP: dict[str, tuple[str, ...]] = {
    "MatchTime": ("Time",),
    "OddHome": ("AvgCH", "PSCH", "B365CH"),
    "OddDraw": ("AvgCD", "PSCD", "B365CD"),
    "OddAway": ("AvgCA", "PSCA", "B365CA"),
    "MaxHome": ("MaxCH",),
    "MaxDraw": ("MaxCD",),
    "MaxAway": ("MaxCA",),
    "PSCHome": ("PSCH",),
    "PSCDraw": ("PSCD",),
    "PSCAway": ("PSCA",),
}


def _clean_num(val: object, *, is_odds: bool = False, min_val: float | None = None) -> str:
    text = str(val or "").strip()
    if not text:
        return ""
    try:
        parsed = float(text)
    except ValueError:
        return ""
    if not math.isfinite(parsed):
        return ""
    if is_odds and parsed <= 1.0:
        return ""
    if min_val is not None and parsed < min_val:
        return ""
    return text


def _clean_int_str(val: object) -> str:
    text = str(val or "").strip()
    if not text:
        return ""
    try:
        parsed = float(text)
    except ValueError:
        return ""
    if not math.isfinite(parsed) or parsed < 0 or parsed != math.floor(parsed):
        return ""
    return str(int(parsed))


def _parse_fd_date(raw: object) -> str:
    text = str(raw or "").strip()
    if not text:
        return ""
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d/%m/%y"):
        try:
            return dt.datetime.strptime(text, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    return ""


def _write_gz_csv(path: Path, fieldnames: list[str], rows: Iterable[dict[str, object]]) -> int:
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=fieldnames, lineterminator="\n", extrasaction="ignore")
    writer.writeheader()
    count = 0
    for row in rows:
        writer.writerow({c: ("" if row.get(c) is None else row[c]) for c in fieldnames})
        count += 1
    out = io.BytesIO()
    with gzip.GzipFile(fileobj=out, mode="wb", mtime=0) as gz:
        gz.write(buf.getvalue().encode("utf-8"))
    _atomic_write_bytes(path, out.getvalue())
    return count


def _read_gz_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with gzip.open(path, "rt", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        return list(reader.fieldnames or []), list(reader)


# --------------------------------------------------------------------------- 1. football-data xG / BFE* / missing cells
def _match_lookup_key(div: str, day: str, home: str, away: str) -> tuple[str, str, str, str]:
    return (div.strip(), day.strip(), team_key(home), team_key(away))


def sync_global_odds_2527(
    matches_path: Path,
    seasons_dir: Path,
    fd_xg_path: Path,
    keskin_path: Path,
    *,
    since: str = "2025-07-01",
    dry_run: bool = False,
) -> dict[str, int]:
    """``season_2526/season_2627/new_leagues`` CSV'lerinden xG, BFE* ve boş hücreleri aktarır."""
    xg_by_key: dict[tuple[str, str, str, str], dict[str, object]] = {}
    bfe_by_key: dict[tuple[str, str, str, str], dict[str, object]] = {}
    fd_backfill: dict[tuple[str, str, str, str], tuple[tuple[int, int], dict[str, str]]] = {}

    season_files = sorted(seasons_dir.glob("season_*/*.csv"))
    for fpath in season_files:
        folder = fpath.parent.name
        with fpath.open("rt", encoding="utf-8-sig", errors="ignore", newline="") as fh:
            for row in csv.DictReader(fh):
                day = _parse_fd_date(row.get("Date"))
                if not day or day < since:
                    continue
                div = (row.get("Div") or fpath.stem).strip()
                home = (row.get("HomeTeam") or "").strip()
                away = (row.get("AwayTeam") or "").strip()
                ft = _parse_score(row.get("FTHG"), row.get("FTAG"))
                if not div or not home or not away or ft is None:
                    continue
                if excluded({"yarisma": div, "ev": home, "dep": away}) or is_women_match(div, home, away):
                    continue
                k = _match_lookup_key(div, day, home, away)
                if not k[2] or not k[3] or k[2] == k[3]:
                    continue

                hx = _clean_num(row.get("HxG"), min_val=0.0)
                ax = _clean_num(row.get("AxG"), min_val=0.0)
                if hx and ax and fd_xg_gecerli(hx, ax, row.get("HS"), row.get("AS")):
                    xg_by_key[k] = {
                        "tarih": day, "div": div, "sezon": _season_of(day),
                        "ev": home, "dep": away, "hg": ft[0], "ag": ft[1],
                        "ev_xg": round(float(hx), 4), "dep_xg": round(float(ax), 4),
                        "kaynak": f"football-data:{folder}",
                    }

                bfe_vals = {
                    "bfeh": _clean_num(row.get("BFEH"), is_odds=True),
                    "bfed": _clean_num(row.get("BFED"), is_odds=True),
                    "bfea": _clean_num(row.get("BFEA"), is_odds=True),
                    "bfech": _clean_num(row.get("BFECH"), is_odds=True),
                    "bfecd": _clean_num(row.get("BFECD"), is_odds=True),
                    "bfeca": _clean_num(row.get("BFECA"), is_odds=True),
                    "bfe_o25": _clean_num(row.get("BFE>2.5"), is_odds=True),
                    "bfe_u25": _clean_num(row.get("BFE<2.5"), is_odds=True),
                    "bfec_o25": _clean_num(row.get("BFEC>2.5"), is_odds=True),
                    "bfec_u25": _clean_num(row.get("BFEC<2.5"), is_odds=True),
                    "hakem": (row.get("Referee") or "").strip(),
                }
                if any(bfe_vals.values()):
                    bfe_by_key[k] = {
                        "tarih": day, "div": div, "sezon": _season_of(day),
                        "ev": home, "dep": away, "hg": ft[0], "ag": ft[1],
                        **bfe_vals, "kaynak": f"football-data:{folder}",
                    }

                fill_payload: dict[str, str] = {}
                for target_col, srcs in _ODDS_FILL_MAP.items():
                    val = next(((row.get(s) or "").strip() for s in srcs if (row.get(s) or "").strip()), "")
                    if not val:
                        continue
                    if target_col in ("HTHome", "HTAway", "HomeShots", "AwayShots", "HomeTarget", "AwayTarget",
                                      "HomeFouls", "AwayFouls", "HomeCorners", "AwayCorners",
                                      "HomeYellow", "AwayYellow", "HomeRed", "AwayRed"):
                        val = _clean_int_str(val)
                    elif target_col not in ("MatchTime", "HTResult", "HandiSize"):
                        val = _clean_num(val, is_odds=True)
                    elif target_col == "HandiSize":
                        val = _clean_num(val)
                    if val:
                        fill_payload[target_col] = val
                ht = _parse_score(fill_payload.get("HTHome"), fill_payload.get("HTAway"))
                if not _valid_half(ht, ft):
                    fill_payload.pop("HTHome", None)
                    fill_payload.pop("HTAway", None)
                    fill_payload.pop("HTResult", None)
                if fill_payload:
                    fd_backfill[k] = (ft, fill_payload)

    new_league_dir = seasons_dir / "new_leagues"
    if new_league_dir.is_dir():
        for fpath in sorted(new_league_dir.glob("*.csv")):
            div = NEW_LEAGUES.get(fpath.stem)
            if not div:
                continue
            with fpath.open("rt", encoding="utf-8-sig", errors="ignore", newline="") as fh:
                for row in csv.DictReader(fh):
                    day = _parse_fd_date(row.get("Date"))
                    if not day or day < since:
                        continue
                    home = (row.get("Home") or "").strip()
                    away = (row.get("Away") or "").strip()
                    ft = _parse_score(row.get("HG"), row.get("AG"))
                    if not home or not away or ft is None:
                        continue
                    if excluded({"yarisma": div, "ev": home, "dep": away}) or is_women_match(div, home, away):
                        continue
                    k = _match_lookup_key(div, day, home, away)
                    if not k[2] or not k[3] or k[2] == k[3]:
                        continue
                    bfe_vals = {
                        "bfeh": _clean_num(row.get("BFEH"), is_odds=True),
                        "bfed": _clean_num(row.get("BFED"), is_odds=True),
                        "bfea": _clean_num(row.get("BFEA"), is_odds=True),
                        "bfech": _clean_num(row.get("BFECH"), is_odds=True),
                        "bfecd": _clean_num(row.get("BFECD"), is_odds=True),
                        "bfeca": _clean_num(row.get("BFECA"), is_odds=True),
                        "bfe_o25": "", "bfe_u25": "", "bfec_o25": "", "bfec_u25": "",
                        "hakem": "",
                    }
                    if any(bfe_vals.values()) and k not in bfe_by_key:
                        bfe_by_key[k] = {
                            "tarih": day, "div": div, "sezon": _season_of(day),
                            "ev": home, "dep": away, "hg": ft[0], "ag": ft[1],
                            **bfe_vals, "kaynak": "football-data:new_leagues",
                        }
                    fill_payload = {}
                    for target_col, srcs in _NEW_ODDS_FILL_MAP.items():
                        val = next(((row.get(s) or "").strip() for s in srcs if (row.get(s) or "").strip()), "")
                        if not val:
                            continue
                        if target_col != "MatchTime":
                            val = _clean_num(val, is_odds=True)
                        if val:
                            fill_payload[target_col] = val
                    if fill_payload and k not in fd_backfill:
                        fd_backfill[k] = (ft, fill_payload)

    xg_rows = sorted(xg_by_key.values(), key=lambda r: (str(r["tarih"]), str(r["div"]), str(r["ev"])))
    bfe_rows = sorted(bfe_by_key.values(), key=lambda r: (str(r["tarih"]), str(r["div"]), str(r["ev"])))
    if not dry_run:
        if xg_rows:
            _write_gz_csv(fd_xg_path, FD_XG_FIELDS, xg_rows)
        if bfe_rows:
            _write_gz_csv(keskin_path, KESKIN_BORSA_COLS, bfe_rows)

    cells_filled = 0
    ht_filled = 0
    rows_updated = 0
    if matches_path.is_file() and fd_backfill:
        with matches_path.open("rt", encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            m_fields = list(reader.fieldnames or [])
            m_rows = list(reader)
        for row in m_rows:
            day = (row.get("MatchDate") or "").strip()
            if day < since:
                continue
            ft = _parse_score(row.get("FTHome"), row.get("FTAway"))
            if ft is None:
                continue
            k = _match_lookup_key(row.get("Division", ""), day, row.get("HomeTeam", ""), row.get("AwayTeam", ""))
            hit = fd_backfill.get(k)
            if not hit or hit[0] != ft:
                continue
            changed = False
            for col, val in hit[1].items():
                if col in row and (row.get(col) or "").strip() == "":
                    row[col] = val
                    cells_filled += 1
                    if col == "HTHome":
                        ht_filled += 1
                    changed = True
            if changed:
                rows_updated += 1
        if not dry_run and cells_filled > 0:
            _write_csv_crlf(matches_path, m_fields, m_rows)

    return {
        "fd_xg_rows": len(xg_rows),
        "keskin_borsa_rows": len(bfe_rows),
        "matches_rows_updated": rows_updated,
        "matches_cells_filled": cells_filled,
        "matches_ht_filled": ht_filled,
    }


# --------------------------------------------------------------------------- 2. Deterministic Form3 / Form5
def fill_missing_form_rows(
    matches_path: Path,
    *,
    since: str = "2020-01-01",
    dry_run: bool = False,
) -> dict[str, int]:
    """``matches.csv`` içindeki boş ``Form3/5`` hücrelerini kronolojik geçmişten doldurur."""
    df = pd.read_csv(matches_path, low_memory=False)
    if not all(c in df.columns for c in FORM_COLS):
        return {"rows_filled": 0, "cells_filled": 0}

    df["_orig_idx"] = np.arange(len(df))
    df["_t"] = df["MatchTime"].astype("string").fillna("").astype(str)
    df["_hnorm"] = _team_col(df, "HomeTeam")
    df["_anorm"] = _team_col(df, "AwayTeam")
    ordered = df.sort_values(["MatchDate", "_t", "_orig_idx"], kind="stable")

    pts: dict[tuple[str, str], list[int]] = defaultdict(list)
    with matches_path.open("rt", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        m_fields = list(reader.fieldnames or [])
        m_rows = list(reader)

    rows_filled = 0
    cells_filled = 0
    for idx, day, div, h, a, fh_raw, fa_raw in zip(
        ordered["_orig_idx"],
        ordered["MatchDate"].astype(str),
        ordered["Division"].astype(str),
        ordered["_hnorm"],
        ordered["_anorm"],
        pd.to_numeric(ordered["FTHome"], errors="coerce"),
        pd.to_numeric(ordered["FTAway"], errors="coerce"),
    ):
        if day >= since:
            ph, pa = pts[(div, h)], pts[(div, a)]
            targets = {
                "Form3Home": float(sum(ph[-3:])),
                "Form5Home": float(sum(ph[-5:])),
                "Form3Away": float(sum(pa[-3:])),
                "Form5Away": float(sum(pa[-5:])),
            }
            row = m_rows[int(idx)]
            any_written = False
            for col, val in targets.items():
                if col in row and (row.get(col) or "").strip() == "":
                    row[col] = f"{val:.1f}"
                    cells_filled += 1
                    any_written = True
            if any_written:
                rows_filled += 1

        if pd.isna(fh_raw) or pd.isna(fa_raw):
            continue
        p_h, p_a = (3, 0) if fh_raw > fa_raw else (0, 3) if fh_raw < fa_raw else (1, 1)
        pts[(div, h)].append(p_h)
        pts[(div, a)].append(p_a)

    if not dry_run and cells_filled > 0:
        _write_csv_crlf(matches_path, m_fields, m_rows)

    return {"rows_filled": rows_filled, "cells_filled": cells_filled}


# --------------------------------------------------------------------------- 3. Strict Pre-Match Carry-Forward + Local Elo
def fill_missing_elo_2527(
    matches_path: Path,
    *,
    history_since: str = "2020-01-01",
    target_since: str = "2025-07-01",
    val_since: str = "2026-07-01",
    min_corr: float = 0.80,
    dry_run: bool = False,
) -> dict[str, object]:
    """Geçmiş ClubElo çıpalı + yerel ``_elo_step`` ile eksik ``HomeElo/AwayElo`` doldurur.

    Gelecek sızıntısı olmaması için her satır yalnız tarih sırasıyla işlenir: bilinen ClubElo
    değeri yalnızca maç öncesinde gözlemlenen takımlar için çıpayı günceller; doğrulama için
    ``target_since..val_since`` arası bilinen ClubElo'dan ``val_since+`` dönemi kör test edilir.
    """
    with matches_path.open("rt", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        m_fields = list(reader.fieldnames or [])
        m_rows = list(reader)

    indexed: list[tuple[str, str, int, dict[str, str]]] = []
    for i, row in enumerate(m_rows):
        day = (row.get("MatchDate") or "").strip()
        if not day or day < history_since:
            continue
        indexed.append((day, (row.get("MatchTime") or "").strip(), i, row))
    indexed.sort(key=lambda x: (x[0], x[1], x[2]))

    elo: dict[tuple[str, str], float] = {}
    blind_elo: dict[tuple[str, str], float] = {}
    preds: list[float] = []
    trues: list[float] = []
    filled_rows = 0
    filled_cells = 0

    for day, _tm, _idx, row in indexed:
        div = (row.get("Division") or "").strip()
        home = (row.get("HomeTeam") or "").strip()
        away = (row.get("AwayTeam") or "").strip()
        hk_raw, ak_raw = _canonical_club_key(home) or home.lower(), _canonical_club_key(away) or away.lower()
        hk, ak = (div, hk_raw), (div, ak_raw)

        he_raw = _clean_num(row.get("HomeElo"), min_val=400.0)
        ae_raw = _clean_num(row.get("AwayElo"), min_val=400.0)
        he_val = float(he_raw) if he_raw else None
        ae_val = float(ae_raw) if ae_raw else None

        # Kör doğrulama: val_since öncesindeki ClubElo ile ilerleyen blind_elo'yu val_since+ bilinenlerle ölç
        if day >= val_since and he_val is not None and hk in blind_elo:
            preds.append(blind_elo[hk])
            trues.append(he_val)

        if day >= target_since:
            wrote = False
            if he_val is None:
                row["HomeElo"] = f"{round(elo.get(hk, 1500.0), 2)}"
                filled_cells += 1
                wrote = True
            if ae_val is None:
                row["AwayElo"] = f"{round(elo.get(ak, 1500.0), 2)}"
                filled_cells += 1
                wrote = True
            if wrote:
                filled_rows += 1

        # Yalnız geçmişte gerçek ClubElo gözlemlendiyse çıpayı güncelle (asla gelecekten okuma)
        if he_val is not None:
            elo[hk] = he_val
            if day < val_since:
                blind_elo[hk] = he_val
        if ae_val is not None:
            elo[ak] = ae_val
            if day < val_since:
                blind_elo[ak] = ae_val

        ft = _parse_score(row.get("FTHome"), row.get("FTAway"))
        if ft is not None and hk != ak:
            _elo_step(elo, div, hk, ak, ft[0], ft[1])
            _elo_step(blind_elo, div, hk, ak, ft[0], ft[1])

    corr = 1.0
    med_diff = 0.0
    if len(trues) >= 20:
        mx, my = sum(preds) / len(preds), sum(trues) / len(trues)
        vx = sum((x - mx) ** 2 for x in preds)
        vy = sum((y - my) ** 2 for y in trues)
        corr = sum((x - mx) * (y - my) for x, y in zip(preds, trues)) / math.sqrt(vx * vy) if vx > 0 and vy > 0 else 0.0
        med_diff = statistics.median(abs(x - y) for x, y in zip(preds, trues))
        if corr < min_corr:
            raise ValueError(f"Elo kör doğrulama kapısı başarısız: r={corr:.4f} < {min_corr}")

    if not dry_run and filled_cells > 0:
        _write_csv_crlf(matches_path, m_fields, m_rows)

    return {
        "elo_val_n": len(trues),
        "elo_val_corr": round(corr, 4),
        "elo_val_median_diff": round(med_diff, 2),
        "elo_rows_filled": filled_rows,
        "elo_cells_filled": filled_cells,
    }


# --------------------------------------------------------------------------- 4. OpenLigaDB 25/26 & 26/27
def _openligadb_league_comp(league: str) -> str:
    return {"bl1": "deutschland/1-bundesliga", "bl2": "deutschland/2-bundesliga", "bl3": "deutschland/3-liga"}.get(
        league, f"openligadb/{league}",
    )


def parse_openligadb_matches(
    payload: list[dict],
    league: str,
) -> tuple[list[dict[str, object]], list[dict[str, str]]]:
    """OpenLigaDB maç listesinden (İY + gol olayları) temiz kayıtlar çıkarır."""
    comp = _openligadb_league_comp(league)
    matches_out: list[dict[str, object]] = []
    goals_out: list[dict[str, str]] = []

    for m in payload or []:
        if not isinstance(m, dict) or not m.get("matchIsFinished"):
            continue
        raw_dt = str(m.get("matchDateTimeUTC") or m.get("matchDateTime") or "").strip()
        if len(raw_dt) < 10:
            continue
        day = raw_dt[:10]
        try:
            dt.date.fromisoformat(day)
        except ValueError:
            continue
        t1 = (m.get("team1") or {})
        t2 = (m.get("team2") or {})
        home = str(t1.get("teamName") or "").strip()
        away = str(t2.get("teamName") or "").strip()
        if not home or not away or excluded({"yarisma": comp, "ev": home, "dep": away}) or is_women_match(comp, home, away):
            continue
        res_map = {r.get("resultTypeID"): r for r in (m.get("matchResults") or []) if isinstance(r, dict)}
        ft_r = res_map.get(2)
        if not ft_r:
            continue
        ft = _parse_score(ft_r.get("pointsTeam1"), ft_r.get("pointsTeam2"))
        if ft is None:
            continue
        ht_r = res_map.get(1)
        reported_ht = _parse_score(ht_r.get("pointsTeam1"), ht_r.get("pointsTeam2")) if ht_r else None
        raw_goals = [g for g in (m.get("goals") or []) if isinstance(g, dict)]
        timeline = []
        for g in raw_goals:
            raw_minute = g.get("matchMinute")
            minute_str = _norm_minute(raw_minute)
            if not minute_str:
                continue
            minute, _, stoppage = minute_str.partition("+")
            if not minute.isdecimal() or (stoppage and not stoppage.isdecimal()):
                continue
            m_int = int(minute)
            if g.get("isOvertime") and "+" not in minute_str:
                if m_int == 45:
                    minute_str = "45+"
                elif m_int >= 90:
                    minute_str = "90+"
                else:
                    # No reliable half boundary for an unqualified overtime minute.
                    continue
            timeline.append((m_int, int("+" in minute_str), int(stoppage or 0),
                             str(g.get("goalID") or "").zfill(16), minute_str, g))
        timeline.sort(key=lambda entry: entry[:4])

        sezon = _season_of(day)
        previous = half_score = (0, 0)
        verified_goals = []
        for *_, minute_str, g in timeline:
            score = _parse_score(g.get("scoreTeam1"), g.get("scoreTeam2"))
            if score is None or not _valid_half(score, ft):
                break
            before_home, before_away = previous
            if score == (before_home + 1, before_away):
                scorer_team = home
            elif score == (before_home, before_away + 1):
                scorer_team = away
            else:
                break
            previous = score
            first_half = _is_first_half_minute(minute_str)
            if first_half:
                half_score = score
            verified_goals.append({
                "tarih": day, "sezon": sezon, "yarisma": comp,
                "ev": home, "dep": away, "hg": str(ft[0]), "ag": str(ft[1]),
                "dakika": minute_str, "ilk_yari": "1" if first_half else "0",
                "gol_takim": scorer_team,
                "oyuncu": str(g.get("goalGetterName") or "").strip(),
                "asist": "", "kaynak": "openligadb",
            })

        complete = previous == ft and len(verified_goals) == len(m.get("goals") or [])
        # A complete timeline overrides placeholders; a partial timeline only
        # corroborates a non-zero reported HT when all provided events reconcile.
        ht = half_score if complete else None
        if len(verified_goals) == len(m.get("goals") or []) and reported_ht not in (None, (0, 0)):
            if reported_ht == half_score:
                ht = reported_ht
        matches_out.append({
            "tarih": day, "sezon": sezon, "yarisma": comp, "ev": home, "dep": away,
            "hg": ft[0], "ag": ft[1], "ht": ht,
        })
        goals_out.extend(verified_goals)

    return matches_out, goals_out


def _goal_dedupe_key(row: dict[str, str]) -> tuple[str, str, str, str, str, str]:
    return (
        row.get("tarih", "").strip(),
        team_key(row.get("ev", "")),
        team_key(row.get("dep", "")),
        _norm_minute(row.get("dakika", "")),
        team_key(row.get("oyuncu", "")),
        team_key(row.get("gol_takim", "")),
    )


def _merge_goal_archive(
    goals_path: Path,
    new_goals: list[dict[str, str]],
    *,
    dry_run: bool = False,
) -> int:
    existing: list[dict[str, str]] = []
    if goals_path.is_file():
        _, existing = _read_gz_csv(goals_path)
    seen = {_goal_dedupe_key(r) for r in existing}
    added = 0
    for row in new_goals:
        k = _goal_dedupe_key(row)
        if k in seen:
            continue
        seen.add(k)
        existing.append({c: str(row.get(c, "")) for c in GOAL_COLS})
        added += 1
    if not dry_run and added > 0:
        existing.sort(key=lambda r: (r["tarih"], r["yarisma"], r["ev"], r["dakika"], r["oyuncu"]))
        write_gol_dakikalari(goals_path, existing, dry_run=False)
    return added


def _fill_maclar_ht_map(
    maclar_path: Path,
    ht_map: dict[tuple[str, str, str, tuple[int, int]], tuple[int, int]],
    *,
    since: str = "2025-07-01",
    dry_run: bool = False,
) -> int:
    if not maclar_path.is_file() or not ht_map:
        return 0
    a_fields, a_rows = _read_gz_csv(maclar_path)
    if not a_fields:
        a_fields = list(ARCHIVE_COLS)
    filled = 0
    for row in a_rows:
        day = (row.get("tarih") or "").strip()
        if day < since or row.get("durum") != "FT":
            continue
        if (row.get("iy_ev") or "").strip() or (row.get("iy_dep") or "").strip():
            continue
        if excluded(row) or is_women_match(row.get("yarisma", ""), row.get("ev", ""), row.get("dep", "")):
            continue
        ft = _parse_score(row.get("hg"), row.get("ag"))
        if ft is None:
            continue
        hk, ak = team_key(row.get("ev", "")), team_key(row.get("dep", ""))
        ht_val = ht_map.get((day, hk, ak, ft))
        if ht_val is None or not _valid_half(ht_val, ft):
            continue
        row["iy_ev"] = str(ht_val[0])
        row["iy_dep"] = str(ht_val[1])
        filled += 1
    if not dry_run and filled > 0:
        _write_gz_csv(maclar_path, a_fields, a_rows)
    return filled


def sync_openligadb_2527(
    maclar_path: Path,
    goals_path: Path,
    *,
    leagues: tuple[str, ...] = ("bl1", "bl2", "bl3"),
    seasons: tuple[str, ...] = ("2025", "2026"),
    fetch_json: Callable[[str], list[dict]] | None = None,
    dry_run: bool = False,
) -> dict[str, int]:
    """OpenLigaDB 2025/26–2026/27 verisinden ``maclar.csv.gz`` İY ve ``gol_dakikalari`` doldurur."""
    sess = requests.Session()
    sess.headers.update(UA)

    def _get(url: str) -> list[dict]:
        resp = sess.get(url, timeout=25)
        resp.raise_for_status()
        data = resp.json()
        return data if isinstance(data, list) else []

    getter = fetch_json or _get
    ht_cands: dict[tuple[str, str, str, tuple[int, int]], set[tuple[int, int]]] = defaultdict(set)
    goals_all: list[dict[str, str]] = []
    parsed_matches = 0
    for league in leagues:
        for season in seasons:
            try:
                payload = getter(OPENLIGA_URL.format(league=league, season=season))
            except (requests.RequestException, ValueError):
                continue
            m_list, g_list = parse_openligadb_matches(payload, league)
            parsed_matches += len(m_list)
            goals_all.extend(g_list)
            for item in m_list:
                if item["ht"] is None:
                    continue
                hk, ak = team_key(str(item["ev"])), team_key(str(item["dep"]))
                if hk and ak and hk != ak:
                    ft = (int(item["hg"]), int(item["ag"]))  # type: ignore[arg-type]
                    ht_cands[(str(item["tarih"]), hk, ak, ft)].add(item["ht"])  # type: ignore[arg-type]

    unambiguous_ht = {k: next(iter(v)) for k, v in ht_cands.items() if len(v) == 1}
    maclar_ht_filled = _fill_maclar_ht_map(maclar_path, unambiguous_ht, dry_run=dry_run)
    goals_added = _merge_goal_archive(goals_path, goals_all, dry_run=dry_run)
    return {
        "openliga_matches": parsed_matches,
        "openliga_maclar_ht_filled": maclar_ht_filled,
        "openliga_goals_added": goals_added,
    }


# --------------------------------------------------------------------------- 5. ESPN /summary 2025/26 & 2026/27
def _extract_espn_goal_events(
    summary: dict,
    *,
    day: str,
    comp: str,
    home: str,
    away: str,
    ft: tuple[int, int],
    ht: tuple[int, int] | None,
) -> list[dict[str, str]]:
    goals: list[dict[str, str]] = []
    sezon = _season_of(day)
    for ke in summary.get("keyEvents") or []:
        if not isinstance(ke, dict):
            continue
        type_text = str((ke.get("type") or {}).get("text") or "").strip()
        tl = type_text.lower()
        is_scoring = bool(ke.get("scoringPlay")) or (
            ("goal" in tl or "penalty - scored" in tl or "own goal" in tl)
            and not any(bad in tl for bad in ("missed", "disallowed", "no goal", "cancelled", "saved", "offside"))
        )
        if not is_scoring:
            continue
        minute_raw = (ke.get("clock") or {}).get("displayValue") or ""
        minute_str = _norm_minute(minute_raw)
        if not minute_str:
            continue
        period = (ke.get("period") or {}).get("number")
        first_half = (int(period) == 1) if isinstance(period, int) else _is_first_half_minute(minute_str)
        team_name = str((ke.get("team") or {}).get("displayName") or "").strip()
        if "own goal" in tl or ke.get("ownGoal") is True:
            # ESPN's event team can describe either side of an own goal.
            # This extractor has no verified oriented score progression.
            continue
        parts = ke.get("participants") or []
        scorer = str(((parts[0] if parts else {}).get("athlete") or {}).get("displayName") or "").strip()
        goals.append({
            "tarih": day, "sezon": sezon, "yarisma": comp,
            "ev": home, "dep": away, "hg": str(ft[0]), "ag": str(ft[1]),
            "dakika": minute_str, "ilk_yari": "1" if first_half else "0",
            "gol_takim": team_name, "oyuncu": scorer, "asist": "", "kaynak": "espn",
        })
    # Çoklu gol olayında gol sayısı toplam skordan fazla çıkarsa güvenme (shootout karışması vb. engeli)
    if len(goals) > ft[0] + ft[1]:
        return [g for g in goals if _norm_minute(g["dakika"]).replace("+", "").isdigit()
                and int(_norm_minute(g["dakika"]).split("+")[0]) <= 120][:ft[0] + ft[1]]
    return goals


def _extract_espn_roster_stats(
    summary: dict,
    *,
    day: str,
    comp: str,
    home: str,
    away: str,
) -> list[dict[str, str]]:
    out: list[dict[str, str]] = []
    sezon = _season_of(day)
    for tm in summary.get("rosters") or []:
        if not isinstance(tm, dict):
            continue
        ha = str(tm.get("homeAway") or "").strip().lower()
        if ha not in ("home", "away"):
            continue
        team = home if ha == "home" else away
        opp = away if ha == "home" else home
        ev_dep = "E" if ha == "home" else "D"
        for player in tm.get("roster") or []:
            if not isinstance(player, dict):
                continue
            stats = {st.get("name"): st.get("displayValue") for st in (player.get("stats") or []) if isinstance(st, dict)}
            played = bool(player.get("starter")) or _clean_int_str(stats.get("appearances")) == "1" or _clean_int_str(stats.get("subIns")) == "1"
            if not played:
                continue
            name = str((player.get("athlete") or {}).get("displayName") or "").strip()
            if not name:
                continue
            out.append({
                "tarih": day, "sezon": sezon, "yarisma": comp,
                "takim": team, "rakip": opp, "ev_dep": ev_dep, "oyuncu": name,
                "mevki": str((player.get("position") or {}).get("abbreviation") or "").strip(),
                "ilk11": "1" if player.get("starter") else "0",
                "sure_var": "1" if played else "0",
                "gol": _clean_int_str(stats.get("totalGoals")) or "0",
                "asist": _clean_int_str(stats.get("goalAssists")) or "0",
                "sut": _clean_int_str(stats.get("totalShots")),
                "isabetli_sut": _clean_int_str(stats.get("shotsOnTarget")),
                "faul_yapan": _clean_int_str(stats.get("foulsCommitted")),
                "faul_alan": _clean_int_str(stats.get("foulsSuffered")),
                "sari": _clean_int_str(stats.get("yellowCards")) or "0",
                "kirmizi": _clean_int_str(stats.get("redCards")) or "0",
                "kurtaris": _clean_int_str(stats.get("saves")),
                "kaynak": "espn",
            })
    return out


def _extract_espn_boxstats(summary: dict) -> dict[str, str]:
    out: dict[str, str] = {}
    for tm in (summary.get("boxscore") or {}).get("teams") or []:
        if not isinstance(tm, dict):
            continue
        ha = str(tm.get("homeAway") or "").strip().lower()
        if ha not in ("home", "away"):
            continue
        idx = 0 if ha == "home" else 1
        for st in tm.get("statistics") or []:
            if not isinstance(st, dict):
                continue
            name = st.get("name")
            if name in _ESPN_BOX_TO_MATCHES:
                val = _clean_int_str(st.get("displayValue"))
                if val:
                    out[_ESPN_BOX_TO_MATCHES[name][idx]] = val
    return out


def _collect_espn_targets(
    matches_path: Path,
    maclar_path: Path,
    *,
    since: str,
    priority_slugs: tuple[str, ...],
) -> tuple[dict[str, set[str]], dict[tuple[str, str], list[int]]]:
    """Eksik İY/istatistikli maçlardan taranacak ``(slug, tarih)`` hedeflerini toplar."""
    slug_dates: dict[str, set[str]] = defaultdict(set)
    match_idx_by_slug_day: dict[tuple[str, str], list[int]] = defaultdict(list)

    if matches_path.is_file():
        with matches_path.open("rt", encoding="utf-8-sig", newline="") as stream:
            for idx, row in enumerate(csv.DictReader(stream)):
                day = (row.get("MatchDate") or "").strip()
                if day < since:
                    continue
                div = (row.get("Division") or "").strip()
                comp = ESPN_FILL.get(div)
                if not comp:
                    continue
                slug = comp.split("/", 1)[1]
                need = (
                    (row.get("HTHome") or "").strip() == ""
                    or (row.get("HomeShots") or "").strip() == ""
                    or (row.get("HomeCorners") or "").strip() == ""
                    or (row.get("HomeYellow") or "").strip() == ""
                )
                if need:
                    slug_dates[slug].add(day)
                    match_idx_by_slug_day[(slug, day)].append(idx)

    if maclar_path.is_file():
        _, a_rows = _read_gz_csv(maclar_path)
        prio = set(priority_slugs)
        for row in a_rows:
            day = (row.get("tarih") or "").strip()
            if day < since or row.get("durum") != "FT":
                continue
            if excluded(row) or is_women_match(row.get("yarisma", ""), row.get("ev", ""), row.get("dep", "")):
                continue
            comp = (row.get("yarisma") or "").strip()
            if not comp.startswith("espn/"):
                continue
            slug = comp.split("/", 1)[1]
            # Öncelik: 2026/27 tüm espn/* ve 2025/26 öncelikli liglerde eksik İY (veya 26/27 oyuncu/gol verisi)
            need_ht = (row.get("iy_ev") or "").strip() == ""
            if need_ht and (day >= "2026-07-01" or slug in prio):
                slug_dates[slug].add(day)

    return slug_dates, match_idx_by_slug_day


def sync_espn_summary_2527(
    matches_path: Path,
    maclar_path: Path,
    goals_path: Path,
    players_path: Path,
    cache_path: Path,
    *,
    since: str = "2025-07-01",
    priority_slugs: tuple[str, ...] = PRIORITY_ESPN_SLUGS,
    max_events: int = 2000,
    pause_s: float = 0.08,
    http_get: Callable[[str, dict], dict | None] | None = None,
    dry_run: bool = False,
) -> dict[str, int]:
    """Öncelikli 2025/26–2026/27 ESPN ``/summary`` taramasıyla İY, istatistik, gol ve oyuncu ekler."""
    slug_dates, _ = _collect_espn_targets(matches_path, maclar_path, since=since, priority_slugs=priority_slugs)

    # Önbellek varsa yükle (devam edilebilir)
    cached_summaries: dict[str, dict] = {}
    if cache_path.is_file():
        try:
            with gzip.open(cache_path, "rt", encoding="utf-8") as fh:
                for line in fh:
                    rec = json.loads(line)
                    if rec.get("id"):
                        cached_summaries[str(rec["id"])] = rec
        except (OSError, ValueError):
            cached_summaries = {}

    sess = requests.Session()
    sess.headers.update(UA)

    def _default_get(url: str, params: dict) -> dict | None:
        for attempt in range(3):
            try:
                resp = sess.get(url, params=params, timeout=20)
                if pause_s > 0:
                    time.sleep(pause_s)
                if resp.status_code == 200:
                    return resp.json()
                if resp.status_code in (400, 404):
                    return None
                if resp.status_code in (403, 429):
                    raise RuntimeError(f"ESPN HTTP {resp.status_code} ({url})")
            except requests.RequestException:
                time.sleep(1.5 * (attempt + 1))
        return None

    getter = http_get or _default_get

    # Öncelik sırası: (1) 2026/27 & matches.csv eksikleri, (2) 2025/26 öncelikli ligler
    prio_rank = {s: i for i, s in enumerate(priority_slugs)}
    ordered_pairs: list[tuple[int, int, str, str]] = []
    for slug, days in slug_dates.items():
        r_slug = prio_rank.get(slug, 999)
        for day in days:
            # 2026/27 maçlarını her zaman ilk öne al
            tier = 0 if day >= "2026-07-01" else 1
            ordered_pairs.append((tier, r_slug, day, slug))
    ordered_pairs.sort(key=lambda x: (x[0], x[1], -int(x[2].replace("-", "")), x[3]))

    fetched_events = 0
    seen_event_days: set[tuple[str, str]] = set()
    ht_cands: dict[tuple[str, str, str, tuple[int, int]], set[tuple[int, int]]] = defaultdict(set)
    match_records: list[dict] = list(cached_summaries.values())
    cached_ids = set(cached_summaries)

    for _tier, _rank, day, slug in ordered_pairs:
        if fetched_events >= max_events:
            break
        if (slug, day) in seen_event_days:
            continue
        seen_event_days.add((slug, day))
        sb = getter(ESPN_BASE.format(slug=slug, what="scoreboard"), {"dates": day.replace("-", ""), "limit": 200}) or {}
        for ev in sb.get("events") or []:
            if fetched_events >= max_events:
                break
            ev_id = str(ev.get("id") or "")
            if not ev_id:
                continue
            comp = (ev.get("competitions") or [{}])[0]
            if espn_completed_phase((comp.get("status") or {}).get("type") or {}) != "FT":
                continue
            cs = {c.get("homeAway"): c for c in (comp.get("competitors") or []) if isinstance(c, dict)}
            if "home" not in cs or "away" not in cs:
                continue
            home = str(((cs["home"].get("team") or {}).get("displayName")) or "").strip()
            away = str(((cs["away"].get("team") or {}).get("displayName")) or "").strip()
            ft = _parse_score(cs["home"].get("score"), cs["away"].get("score"))
            if not home or not away or ft is None:
                continue
            comp_name = f"espn/{slug}"
            if excluded({"yarisma": comp_name, "ev": home, "dep": away}) or is_women_match(comp_name, home, away):
                continue
            if ev_id in cached_ids:
                continue
            sm = getter(ESPN_BASE.format(slug=slug, what="summary"), {"event": ev_id})
            if not sm:
                continue
            parsed_ev = parse_espn_score_evidence(sm, ev_id)
            if parsed_ev.get("result_conflict") or not parsed_ev.get("completed") or parsed_ev.get("status") != "FT":
                continue
            if tuple(parsed_ev["ft90"]) != ft:
                continue
            ht = tuple(parsed_ev["ht"]) if parsed_ev.get("ht") is not None else None
            if not _valid_half(ht, ft):
                ht = None
            rec = {
                "id": ev_id, "d": day, "slug": slug, "comp": comp_name,
                "h": home, "a": away, "hg": ft[0], "ag": ft[1],
                "ht": list(ht) if ht is not None else None,
                "box": _extract_espn_boxstats(sm),
                "goals": _extract_espn_goal_events(sm, day=day, comp=comp_name, home=home, away=away, ft=ft, ht=ht),
                "players": _extract_espn_roster_stats(sm, day=day, comp=comp_name, home=home, away=away),
            }
            cached_summaries[ev_id] = rec
            match_records.append(rec)
            cached_ids.add(ev_id)
            fetched_events += 1
            if fetched_events % 250 == 0 and not dry_run:
                cache_path.parent.mkdir(parents=True, exist_ok=True)
                with gzip.open(cache_path, "wt", encoding="utf-8") as fh:
                    for item in sorted(cached_summaries.values(), key=lambda x: (x["d"], x["slug"], x["id"])):
                        fh.write(json.dumps(item, ensure_ascii=False) + "\n")

    if fetched_events > 0 and not dry_run:
        cache_path.parent.mkdir(parents=True, exist_ok=True)
        with gzip.open(cache_path, "wt", encoding="utf-8") as fh:
            for rec in sorted(cached_summaries.values(), key=lambda x: (x["d"], x["slug"], x["id"])):
                fh.write(json.dumps(rec, ensure_ascii=False) + "\n")

    # Tüm önbelleklenmiş (mevcut + yeni) ESPN özetlerinden çıktıları besle
    goals_all: list[dict[str, str]] = []
    players_by_key: dict[tuple[str, str, str, str], dict[str, str]] = {}
    box_by_div_day_ft: dict[tuple[str, str, tuple[int, int]], list[dict]] = defaultdict(list)

    for rec in cached_summaries.values():
        day = rec["d"]
        if day < since:
            continue
        ft = (int(rec["hg"]), int(rec["ag"]))
        ht_t = tuple(rec["ht"]) if rec.get("ht") else None
        if ht_t is not None and _valid_half(ht_t, ft):  # type: ignore[arg-type]
            hk, ak = team_key(rec["h"]), team_key(rec["a"])
            if hk and ak and hk != ak:
                ht_cands[(day, hk, ak, ft)].add(ht_t)  # type: ignore[arg-type]
        goals_all.extend(rec.get("goals") or [])
        for pl in rec.get("players") or []:
            pk = (pl["tarih"], team_key(pl["takim"]), team_key(pl["rakip"]), team_key(pl["oyuncu"]))
            players_by_key[pk] = pl
        div = _REVERSE_ESPN_FILL.get(rec["comp"])
        if div:
            box_by_div_day_ft[(div, day, ft)].append(rec)

    unambiguous_ht = {k: next(iter(v)) for k, v in ht_cands.items() if len(v) == 1}
    maclar_ht_filled = _fill_maclar_ht_map(maclar_path, unambiguous_ht, since=since, dry_run=dry_run)
    goals_added = _merge_goal_archive(goals_path, goals_all, dry_run=dry_run)

    # Oyuncu maç istatistikleri birleştirme
    if players_path.is_file():
        _, old_players = _read_gz_csv(players_path)
        for pl in old_players:
            pk = (pl["tarih"], team_key(pl["takim"]), team_key(pl["rakip"]), team_key(pl["oyuncu"]))
            players_by_key.setdefault(pk, pl)
    players_rows = sorted(players_by_key.values(), key=lambda r: (r["tarih"], r["yarisma"], r["takim"], r["oyuncu"]))
    if not dry_run and players_rows:
        _write_gz_csv(players_path, OYUNCU_MAC_COLS, players_rows)

    # matches.csv boş İY ve şut/korner/faul/kart hücrelerini doldur
    matches_cells_filled = 0
    matches_ht_filled = 0
    if matches_path.is_file():
        with matches_path.open("rt", encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            m_fields = list(reader.fieldnames or [])
            m_rows = list(reader)
        known_by_div: dict[str, set[str]] = defaultdict(set)
        for row in m_rows:
            known_by_div[row.get("Division", "")].update((row.get("HomeTeam", ""), row.get("AwayTeam", "")))
        for row in m_rows:
            day = (row.get("MatchDate") or "").strip()
            if day < since:
                continue
            div = (row.get("Division") or "").strip()
            ft = _parse_score(row.get("FTHome"), row.get("FTAway"))
            if ft is None or not div:
                continue
            known = known_by_div.get(div, set())
            alias = ESPN_ALIAS.get(div, {})
            matched_rec = None
            for cand in box_by_div_day_ft.get((div, day, ft), []):
                rh = resolve_espn_team(cand["h"], known, alias)
                ra = resolve_espn_team(cand["a"], known, alias)
                if rh == row.get("HomeTeam") and ra == row.get("AwayTeam"):
                    matched_rec = cand
                    break
            if matched_rec is None:
                # Yalnız İY için team_key fallback (çakışmasız)
                hk, ak = team_key(row.get("HomeTeam", "")), team_key(row.get("AwayTeam", ""))
                ht_val = unambiguous_ht.get((day, hk, ak, ft))
                if ht_val and (row.get("HTHome") or "").strip() == "" and (row.get("HTAway") or "").strip() == "":
                    row["HTHome"] = str(ht_val[0])
                    row["HTAway"] = str(ht_val[1])
                    if "HTResult" in row and (row.get("HTResult") or "").strip() == "":
                        row["HTResult"] = "H" if ht_val[0] > ht_val[1] else "A" if ht_val[0] < ht_val[1] else "D"
                    matches_ht_filled += 1
                    matches_cells_filled += 3 if "HTResult" in row else 2
                continue
            if matched_rec.get("ht") and (row.get("HTHome") or "").strip() == "" and (row.get("HTAway") or "").strip() == "":
                ht_val = tuple(matched_rec["ht"])
                row["HTHome"] = str(ht_val[0])
                row["HTAway"] = str(ht_val[1])
                if "HTResult" in row and (row.get("HTResult") or "").strip() == "":
                    row["HTResult"] = "H" if ht_val[0] > ht_val[1] else "A" if ht_val[0] < ht_val[1] else "D"
                matches_ht_filled += 1
                matches_cells_filled += 3 if "HTResult" in row else 2
            for col, val in (matched_rec.get("box") or {}).items():
                if col in row and (row.get(col) or "").strip() == "" and val:
                    row[col] = val
                    matches_cells_filled += 1
        if not dry_run and matches_cells_filled > 0:
            _write_csv_crlf(matches_path, m_fields, m_rows)

    return {
        "espn_new_events": fetched_events,
        "espn_total_cached": len(cached_summaries),
        "espn_maclar_ht_filled": maclar_ht_filled,
        "espn_matches_ht_filled": matches_ht_filled,
        "espn_matches_cells_filled": matches_cells_filled,
        "espn_goals_added": goals_added,
        "espn_player_rows": len(players_rows),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--data", type=Path, default=ROOT / "data")
    parser.add_argument("--cache", type=Path, default=ROOT / ".cache" / "espn_summary_2527.jsonl.gz")
    parser.add_argument("--since", default="2025-07-01")
    parser.add_argument("--max-espn", type=int, default=2000)
    parser.add_argument("--skip-odds", action="store_true")
    parser.add_argument("--skip-form", action="store_true")
    parser.add_argument("--skip-elo", action="store_true")
    parser.add_argument("--skip-openliga", action="store_true")
    parser.add_argument("--skip-espn", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    matches_path = args.data / "matches.csv"
    maclar_path = args.data / "arsiv" / "maclar.csv.gz"
    goals_path = args.data / "arsiv" / "gol_dakikalari.csv.gz"
    players_path = args.data / "arsiv" / "oyuncu_mac_2527.csv.gz"
    fd_xg_path = args.data / "xg" / "fd_xg_maclar.csv.gz"
    keskin_path = args.data / "arsiv" / "keskin_borsa_2527.csv.gz"
    seasons_dir = args.data / "global_odds" / "latest"

    summary: dict[str, object] = {"dry_run": args.dry_run}
    if not args.skip_odds:
        summary["global_odds_2527"] = sync_global_odds_2527(
            matches_path, seasons_dir, fd_xg_path, keskin_path, since=args.since, dry_run=args.dry_run,
        )
    if not args.skip_form:
        summary["form"] = fill_missing_form_rows(matches_path, since="2020-01-01", dry_run=args.dry_run)
    if not args.skip_elo:
        summary["elo"] = fill_missing_elo_2527(
            matches_path, target_since=args.since, dry_run=args.dry_run,
        )
    if not args.skip_openliga:
        summary["openligadb"] = sync_openligadb_2527(maclar_path, goals_path, dry_run=args.dry_run)
    if not args.skip_espn:
        summary["espn_summary"] = sync_espn_summary_2527(
            matches_path, maclar_path, goals_path, players_path, args.cache,
            since=args.since, max_events=args.max_espn, dry_run=args.dry_run,
        )

    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
