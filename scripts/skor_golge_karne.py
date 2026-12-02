#!/usr/bin/env python3
"""Evaluate only the active AI's frozen score forecasts using official Nesine final scores."""
import argparse
import datetime as dt
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from quantfoot.data.nesine import fetch_results
from quantfoot.evaluation.prospective_scores import FILE, scorecard
from quantfoot.paths import ai_area


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tarih", action="append", type=dt.date.fromisoformat, required=True)
    args = parser.parse_args()
    root = ai_area()
    files = [root / day.isoformat() / FILE for day in sorted(set(args.tarih))]
    result_dates = {d + dt.timedelta(days=i) for d in args.tarih for i in (0, 1)}
    results = {}
    if any(path.is_file() for path in files):
        for day in sorted(result_dates):
            stamp = day.isoformat()
            for code, result in fetch_results([stamp], strict=True).items():
                results[(stamp, code)] = result
    print(json.dumps(scorecard(files, results), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
