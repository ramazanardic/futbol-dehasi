"""Research pilot only: freeze then score three 1X2 estimates on identical fixtures."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import sys
import tempfile

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from quantfoot.data.fixture_time import ISTANBUL, provider_dates
from quantfoot.data.nesine import fetch_results
from quantfoot.evaluation.forecast_timing import aware_timestamp
from quantfoot.evaluation.matchday_triplet import HISTORY_COLUMNS, METHOD, History, freeze, scorecard
from quantfoot.evaluation.goal_triplet import METHOD as GOALS_METHOD, freeze_goals, goal_scorecard


def _exclusive_json(dest, data):
    # Link a fully written file. Readers never see a partial or overwritten receipt.
    path = None
    try:
        with tempfile.NamedTemporaryFile(dir=dest.parent, mode="w", encoding="utf-8", delete=False) as handle:
            path = Path(handle.name)
            json.dump(data, handle, ensure_ascii=False, allow_nan=False, indent=2)
            handle.flush()
            os.fsync(handle.fileno())
        os.link(path, dest)
    finally:
        if path is not None:
            path.unlink(missing_ok=True)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="mode", required=True)
    cap = commands.add_parser("kaydet")
    cap.add_argument("--analiz", type=Path, required=True)
    cap.add_argument("--arsiv", type=Path, required=True)
    cap.add_argument("--revizyon", required=True)
    cap.add_argument("--kayit", type=Path, required=True)
    cap.add_argument("--gol-piyasa", type=Path, help="Bağımsız 90 dakika 2,5 gol ve KG ham çift oranları")
    grade = commands.add_parser("olc")
    grade.add_argument("--kayit", type=Path, nargs="+", required=True)
    dst = grade.add_mutually_exclusive_group(required=True)
    dst.add_argument("--sonuc", type=Path)
    dst.add_argument("--nesine", action="store_true")
    a = parser.parse_args(argv)
    try:
        if a.mode == "kaydet":
            data = json.loads(a.analiz.read_text(encoding="utf-8"))
            if not isinstance(data, dict) or not isinstance(data.get("matches"), list):
                raise ValueError("Geçersiz analiz paketi")
            history = History(pd.read_csv(a.arsiv, usecols=list(HISTORY_COLUMNS), low_memory=False))
            timing = {"now": datetime.now(timezone.utc), "generated": aware_timestamp(data.get("generated_at")),
                      "revision": a.revizyon}
            if a.gol_piyasa:
                quotes = json.loads(a.gol_piyasa.read_text(encoding="utf-8"))
                if not isinstance(quotes, list):
                    raise ValueError("Gol piyasası dosyası bir liste olmalı")
                batch = freeze_goals(data["matches"], quotes, history, **timing)
            else:
                batch = freeze(data["matches"], history, **timing)
            _exclusive_json(a.kayit, batch)
            result = {"method": batch["method"], "counts": batch["counts"], "promotion_allowed": False}
        else:
            records, modes = [], set()
            for p in a.kayit:
                data = json.loads(p.read_text(encoding="utf-8"))
                if not isinstance(data, dict) or data.get("method") not in (METHOD, GOALS_METHOD) or not isinstance(data.get("records"), list):
                    raise ValueError("Geçersiz maç önü kaydı")
                records.extend(data["records"])
                modes.add(data["method"])
            if len(modes) != 1:
                raise ValueError("1X2 ve gol karne dosyalarını ayrı puanlayın")
            if a.sonuc:
                results = json.loads(a.sonuc.read_text(encoding="utf-8"))
                if not isinstance(results, list):
                    raise ValueError("Sonuç dosyası bir liste olmalı")
            else:
                dates = provider_dates([r.get("kickoff_iso") for r in records if isinstance(r, dict)], (ISTANBUL,))
                remote = fetch_results([d.isoformat() for d in dates], strict=True)
                now = datetime.now(timezone.utc)
                results = [dict(v, code=k, observed_at=now.isoformat()) for k, v in remote.items()]
            result = (goal_scorecard if GOALS_METHOD in modes else scorecard)(records, results)
    except (OSError, ValueError, RuntimeError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, allow_nan=False))


if __name__ == "__main__":
    main()
