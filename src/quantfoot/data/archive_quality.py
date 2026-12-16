"""Non-destructive quality gate for match archives used as model inputs."""

from __future__ import annotations

import re

import numpy as np
import pandas as pd

from .arsiv import NON_PLAYED, team_key

ARCHIVE_COLUMNS = ("tarih", "sezon", "yarisma", "ev", "dep", "hg", "ag",
                   "iy_ev", "iy_dep", "durum", "ham_skor", "kaynak")
_BAD_TEAM_FIELD = re.compile(r"^(?:\d{1,2}[:.]\d{2}\s+|(?:19|20)\d{2}-\d\d-\d\d\s+)"
                             r"|\b\d{1,2}:\d{2}\b|(?:\s|^)(?:[A-Z]{2,5})[+-]\d{1,2}(?::\d\d)?\b")
_FT = ["hg", "ag"]
_HT = ["iy_ev", "iy_dep"]


def _valid_scores(scores: pd.DataFrame) -> pd.Series:
    return (np.isfinite(scores) & scores.ge(0) & scores.eq(np.floor(scores))).all(axis=1)


def valid_half_score_rows(full: pd.DataFrame, half: pd.DataFrame) -> pd.Series:
    """Both halves of the score pair must be observed integers consistent with full time."""
    valid = _valid_scores(full) & _valid_scores(half)
    return valid & (half.iloc[:, 0] <= full.iloc[:, 0]) & (half.iloc[:, 1] <= full.iloc[:, 1])


def regulation_rows(rows: pd.DataFrame, *, half_required: bool = False) -> pd.DataFrame:
    """Keep verified-shape 90-minute results; mask questionable half-times rather than inventing them."""
    x = rows.copy()
    dates = x["tarih"].astype("string")
    x["tarih"] = dates.where(dates.str.fullmatch(r"\d{4}-\d{2}-\d{2}", na=False))
    parsed = pd.to_datetime(x["tarih"], format="%Y-%m-%d", errors="coerce")
    good = x["durum"].fillna("").eq("FT") & parsed.notna()
    for key in ("ev", "dep"):
        text = x[key].fillna("").astype(str).str.strip()
        good &= text.ne("") & ~text.str.contains(NON_PLAYED) & ~text.str.contains(_BAD_TEAM_FIELD)
    good &= ~x["ham_skor"].astype("string").str.contains(NON_PLAYED, na=False)
    x = x.loc[good].copy()
    for c in _FT + _HT:
        x[c] = pd.to_numeric(x[c], errors="coerce")
    x = x.loc[_valid_scores(x[_FT])].copy()
    ht_ok = valid_half_score_rows(x[_FT], x[_HT])
    # Audited OpenFootball cohorts contain copied FT scores. Keep 0–0 and the
    # trustworthy FT result, but do not learn from identical nonzero HT fields.
    copied_group = (x["kaynak"].eq("openfootball") & x["yarisma"].fillna("").str.startswith("england/")
                    & x["sezon"].isin(("2004/05", "2005/06"))
                    & x.iy_ev.eq(x.hg) & x.iy_dep.eq(x.ag) & (x.hg + x.ag).gt(0))
    x.loc[~ht_ok | copied_group, _HT] = np.nan
    x = x.assign(_home=x.ev.map(team_key), _away=x.dep.map(team_key))
    x = x.loc[x._home.ne("") & x._away.ne("") & x._home.ne(x._away)].copy()
    key = ["tarih", "yarisma", "_home", "_away"]
    x["_score"] = list(zip(x.hg, x.ag))
    counts = x.groupby(key, sort=False)["_score"].transform("nunique")
    x = x.loc[counts.eq(1)].copy()  # inconsistent FT for same fixture: no implicit winner
    x["_half_score"] = [None if pd.isna(h) else (h, a) for h, a in zip(x.iy_ev, x.iy_dep)]
    half_counts = x.groupby(key, sort=False)["_half_score"].transform("nunique")
    x.loc[half_counts.gt(1), _HT] = np.nan
    x["_has_half"] = x.iy_ev.notna() & x.iy_dep.notna()
    # Prefer the earliest row with usable HT, without changing fixture chronology.
    x["_row_order"] = range(len(x))
    x = (x.sort_values("_has_half", ascending=False, kind="stable").drop_duplicates(key)
         .sort_values("_row_order", kind="stable"))
    if half_required:
        x = x.loc[x["_has_half"]]
    return x.drop(columns=["_home", "_away", "_score", "_half_score", "_has_half", "_row_order"])


def read_regulation_archive(path, *, half_required: bool = False, competitions=None) -> pd.DataFrame:
    rows = pd.read_csv(path, low_memory=False, usecols=list(ARCHIVE_COLUMNS))
    if competitions is not None:
        rows = rows[rows.yarisma.isin(competitions)]
    return regulation_rows(rows, half_required=half_required)
