"""Read-only inventory: observed Nesine league labels against 2020+ local source coverage.

Rows from separate archive sources are NOT added together as unique matches.
No new network access, no prediction or production writes.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
import csv
import datetime as dt
import gzip
import json
from pathlib import Path
import sys
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from quantfoot.data.fixture_scope import excluded
from quantfoot.markets.league_halves import NESINE_TO_CODES, _norm_league_key
from deep_data_audit import _score, _valid_half

# Explicit provider-key candidates; confirm the competition identity before ingestion.
# No fuzzy league-name matching, no tier guessing.
MAP = {
    "İngiltere Premier Lig": ("E0", "espn/eng.1"),
    "İngiltere Championship": ("E1", "espn/eng.2"),
    "İngiltere 1. Lig": ("E2", "espn/eng.3"),
    "İngiltere 2. Lig": ("E3", "espn/eng.4"),
    "İngiltere Ulusal Lig": ("EC", "espn/eng.5"),
    "Almanya Bundesliga": ("D1", "espn/ger.1"),
    "Almanya Bundesliga 2": ("D2", "espn/ger.2"),
    "Almanya 3. Lig": ("", "espn/ger.3", "deutschland/3-liga3", "openligadb/bl3"),
    "İspanya La Liga": ("SP1", "espn/esp.1"),
    "İspanya La Liga 2": ("SP2", "espn/esp.2"),
    "İspanya 2. Lig": ("SP2", "espn/esp.2"),
    "İtalya Serie A": ("I1", "espn/ita.1"),
    "İtalya Serie B": ("I2", "espn/ita.2"),
    "Fransa Ligue 1": ("F1", "espn/fra.1"),
    "Fransa Ligue 2": ("F2", "espn/fra.2"),
    "Hollanda Eredivisie": ("N1", "espn/ned.1"),
    "Portekiz Premier Lig": ("P1", "espn/por.1"),
    "Portekiz Süper Lig": ("P1", "espn/por.1"),
    "Türkiye Süper Lig": ("T1", "espn/tur.1"),
    "Türkiye Süper Ligi": ("T1", "espn/tur.1"),
    "Türkiye 1. Lig": ("", "espn/tur.2", "europe/turkey/tr2"),
    "Belçika Pro Lig": ("B1", "espn/bel.1"),
    "Avusturya Bundesliga": ("AUT", "espn/aut.1"),
    "Yunanistan Süper Lig": ("G1", "espn/gre.1"),
    "İskoçya Premier Lig": ("SC0", "espn/sco.1"),
    "İskoçya Premiership": ("SC0", "espn/sco.1"),
    "İskoçya Championship": ("SC1", "espn/sco.2"),
    "Rusya Premier Lig": ("RUS", "espn/rus.1"),
    "Rusya Premier Ligi": ("RUS", "espn/rus.1"),
    "Danimarka Süper Ligi": ("DEN", "espn/den.1"),
    "Polonya Ekstraklasa": ("POL", "espn/pol.1"),
    "Brezilya Serie A": ("BRA", "espn/bra.1"),
    "Brezilya Serie B": ("", "espn/bra.2"),
    "Arjantin Premier Lig": ("ARG", "espn/arg.1"),
    "Arjantin Premier Ligi": ("ARG", "espn/arg.1"),
    "Arjantin Primera Lig": ("ARG", "espn/arg.1"),
    "Arjantin Liga Profesional": ("ARG", "espn/arg.1"),
    "Çin Süper Lig": ("CHN", "espn/chn.1"),
    "Çin Süper Ligi": ("CHN", "espn/chn.1"),
    "Meksika Liga MX": ("MEX", "espn/mex.1"),
    "Meksika P. Ligi": ("MEX", "espn/mex.1"),
    "ABD MLS": ("USA", "espn/usa.1"),
    "ABD Major Lig": ("USA", "espn/usa.1"),
    "Japonya J Ligi": ("JAP", "espn/jpn.1"),
    "Japonya J1 Ligi": ("JAP", "espn/jpn.1"),
    "UEFA Şampiyonlar Ligi": ("", "champions-league/cl", "champions-league/clq", "espn/uefa.champions"),
    "UEFA Avrupa Ligi": ("", "champions-league/el", "champions-league/elq", "espn/uefa.europa"),
    "UEFA Konferans Ligi": ("", "champions-league/conf", "champions-league/confq", "espn/uefa.europa.conf"),
}
KEYS = {_norm_league_key(k): v for k, v in MAP.items()}
ISTANBUL = ZoneInfo("Europe/Istanbul")


def read_snapshots(directory):
    leagues = defaultdict(lambda: {"labels": set(), "fixtures": set(), "snapshot_days": set()})
    files, malformed = [], 0
    for path in sorted(directory.rglob("*")):
        if not path.is_file() or not path.name.endswith((".jsonl", ".jsonl.gz")):
            continue
        files.append(str(path.relative_to(directory)))
        opener = gzip.open if path.suffix == ".gz" else open
        with opener(path, "rt", encoding="utf-8") as stream:
            for line in stream:
                try:
                    row = json.loads(line)
                    if not isinstance(row, dict) or excluded(row):
                        continue
                    label = str(row["lig"]).strip()
                    if not label or not row.get("home") or not row.get("away") or row.get("kod") is None:
                        continue
                    ko = dt.datetime.fromisoformat(row["ko"].replace("Z", "+00:00"))
                    stamp = dt.datetime.fromisoformat(row["t"].replace("Z", "+00:00"))
                    if ko.tzinfo is None or stamp.tzinfo is None or stamp >= ko:
                        continue
                except (ValueError, TypeError, KeyError, AttributeError):
                    malformed += 1
                    continue
                item = leagues[_norm_league_key(label)]
                item["labels"].add(label)
                item["fixtures"].add((str(row["kod"]), ko.astimezone(dt.timezone.utc).isoformat()))
                item["snapshot_days"].add(stamp.astimezone(ISTANBUL).date().isoformat())
    return leagues, files, malformed


def source_counts(path, primary, since):
    result = defaultdict(lambda: defaultdict(lambda: defaultdict(int)))
    opener = open if primary else gzip.open
    with opener(path, "rt", encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            if excluded(row):
                continue
            if primary:
                key, date = row["Division"], row["MatchDate"]
                ft, ht = _score(row["FTHome"], row["FTAway"]), _score(row["HTHome"], row["HTAway"])
            else:
                if row["durum"] != "FT":
                    continue
                key, date = row["yarisma"], row["tarih"]
                ft, ht = _score(row["hg"], row["ag"]), _score(row["iy_ev"], row["iy_dep"])
            try:
                day = dt.date.fromisoformat(date)
            except (ValueError, TypeError):
                continue
            if day < since or ft is None:
                continue
            counts = result[key][str(day.year)]
            counts["score_rows"] += 1
            counts["half_rows"] += int(_valid_half(ht, ft))
            if primary:
                for label, cols in {
                    "shot_rows": ("HomeShots", "AwayShots"),
                    "target_rows": ("HomeTarget", "AwayTarget"),
                    "corner_rows": ("HomeCorners", "AwayCorners"),
                    "yellow_rows": ("HomeYellow", "AwayYellow"),
                    "red_rows": ("HomeRed", "AwayRed"),
                }.items():
                    counts[label] += int(_score(*(row.get(c) for c in cols)) is not None)
                for label, cols in {
                    "observed_1x2_rows": ("OddHome", "OddDraw", "OddAway"),
                    "pinnacle_1x2_rows": ("PSHome", "PSDraw", "PSAway"),
                    "pinnacle_closing_rows": ("PSCHome", "PSCDraw", "PSCAway"),
                }.items():
                    try:
                        prices = [float(row.get(c) or "") for c in cols]
                        import math
                        valid = all(math.isfinite(x) and x > 1 for x in prices)
                    except ValueError:
                        valid = False
                    counts[label] += int(valid)
    return result


def inventory(data, since=dt.date(2020, 1, 1)):
    observed, files, malformed = read_snapshots(data / "nesine_kayit")
    known = defaultdict(set)
    for name in NESINE_TO_CODES:
        if not excluded({"lig": name}):
            known[_norm_league_key(name)].add(name)
    primary = source_counts(data / "matches.csv", True, since)
    extended = source_counts(data / "arsiv/maclar.csv.gz", False, since)
    entries = []
    for key in sorted(observed.keys() | known.keys()):
        obs = observed.get(key, {})
        mapping = KEYS.get(key, ())
        pcode = mapping[0] if mapping else ""
        ecodes = mapping[1:] if mapping else ()
        entries.append({
            "labels": sorted(known.get(key, set()) | obs.get("labels", set())),
            "observed_fixture_count": len(obs.get("fixtures", ())),
            "observed_snapshot_days": sorted(obs.get("snapshot_days", ())),
            "primary_key": pcode or None,
            "primary_year_counts": primary.get(pcode, {}),
            "extended_candidate_keys": list(ecodes),
            "extended_year_counts_by_key": {code: extended.get(code, {}) for code in ecodes},
            "mapping_status": "explicit_candidate" if mapping else "unmapped",
            "has_local_score_rows": bool(primary.get(pcode) or any(extended.get(c) for c in ecodes)),
        })
    return {"start": since.isoformat(), "snapshot_files": files, "malformed_lines": malformed,
            "observed_league_labels": len(observed), "configured_league_labels": len(known),
            "union_league_labels": len(entries),
            "observed_unmapped": sum(e["observed_fixture_count"] > 0 and e["mapping_status"] == "unmapped" for e in entries),
            "observed_without_local_score_rows": sum(e["observed_fixture_count"] > 0 and not e["has_local_score_rows"] for e in entries),
            "leagues": entries,
            "limitations": ["Snapshot scope is not a historical Nesine league catalogue.",
                            "Normalized labels are not unique official competition IDs.",
                            "Extended candidates are counted separately; no cross-source deduplication.",
                            "Raw valid-shape rows are not verified unique matches or completeness percentages.",
                            "Unknown fields and absent source mappings are not evidence of no football data.",
                            "No injury/player/xG/event completeness or historical Nesine odds claim."]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=ROOT / "data")
    parser.add_argument("--since", type=dt.date.fromisoformat, default=dt.date(2020, 1, 1))
    args = parser.parse_args()
    print(json.dumps(inventory(args.data, args.since), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
