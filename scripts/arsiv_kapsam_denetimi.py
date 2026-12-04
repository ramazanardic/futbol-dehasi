"""Report archive coverage without changing the source CSV or training inputs."""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from quantfoot.data.archive_quality import ARCHIVE_COLUMNS, regulation_rows  # noqa: E402
from quantfoot.data.arsiv import team_key  # noqa: E402


def coverage(path: Path, start: dt.date) -> dict:
    raw = pd.read_csv(path, usecols=list(ARCHIVE_COLUMNS), low_memory=False)
    as_text = raw["tarih"].astype("string")
    dates = pd.to_datetime(as_text.where(as_text.str.fullmatch(r"\d{4}-\d{2}-\d{2}", na=False)),
                           format="%Y-%m-%d", errors="coerce")
    window = raw.loc[dates.ge(pd.Timestamp(start))].copy()
    # Same production loader: missing half-times stay missing, conflicts never train both labels.
    final = regulation_rows(window)
    verified = final.iy_ev.notna() & final.iy_dep.notna()
    candidates = window.loc[window.durum.eq("FT")].copy()
    for column in ("hg", "ag", "iy_ev", "iy_dep"):
        candidates[column] = pd.to_numeric(candidates[column], errors="coerce")
    known_ft = (candidates.hg.ge(0) & candidates.ag.ge(0)
                & candidates.hg.mod(1).eq(0) & candidates.ag.mod(1).eq(0))
    candidates = candidates.loc[known_ft].copy()
    candidates = candidates.assign(home=candidates.ev.fillna("").map(team_key),
                                       away=candidates.dep.fillna("").map(team_key))
    candidates = candidates.loc[candidates.home.ne("") & candidates.away.ne("")
                                & candidates.home.ne(candidates.away)].copy()
    candidates["ft"] = list(zip(candidates.hg, candidates.ag))
    key = ["tarih", "yarisma", "home", "away"]
    scores = candidates.groupby(key, sort=False)["ft"].nunique()
    groups = final.assign(valid_half=verified).groupby("yarisma", sort=True)["valid_half"].agg(["size", "sum"])
    return {
        "source": path.name,
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "start_inclusive": start.isoformat(),
        "archive_rows": len(raw),
        "missing_or_invalid_dates": int(dates.isna().sum()),
        "dated_rows_in_window": len(window),
        "conflicting_final_score_fixture_keys": int(scores.gt(1).sum()),
        "eligible_regulation_matches": len(final),
        "eligible_halftime_matches": int(verified.sum()),
        "eligible_matches_without_verified_halftime": int((~verified).sum()),
        "competitions": {
            comp: {"regulation": int(row["size"]), "halftime": int(row["sum"])}
            for comp, row in groups.iterrows()
        },
    }


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--arsiv", type=Path, default=ROOT / "data" / "arsiv" / "maclar.csv.gz")
    ap.add_argument("--baslangic", type=dt.date.fromisoformat, default=dt.date(2020, 1, 1))
    args = ap.parse_args()
    print(json.dumps(coverage(args.arsiv, args.baslangic), ensure_ascii=False, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
