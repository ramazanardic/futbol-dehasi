"""Daily request budget for API-Football (free plan: 100 requests/day, shared by every script and every AI).

Every network call to API-Football must ``spend()`` first; when the day's cap is reached the call is skipped and the
pipeline continues with its other sources. The counter lives in data/cache/api_football/butce_<TSİ day>.json
(git-ignored). Cap: ``API_FOOTBALL_MAX_REQ`` (default 60, leaving headroom for manual use and the coupon watcher).
Pre-match use only; live polling must never use API-Football.
"""

from __future__ import annotations

import datetime as dt
import json
import os
from pathlib import Path

from filelock import FileLock, Timeout

from quantfoot.paths import REPO_ROOT

TSI = dt.timezone(dt.timedelta(hours=3))
DEFAULT_DIR = REPO_ROOT / "data" / "cache" / "api_football"
DEFAULT_CAP = 60


def cap() -> int:
    try:
        return max(0, int(os.environ.get("API_FOOTBALL_MAX_REQ", DEFAULT_CAP)))
    except ValueError:
        return DEFAULT_CAP


def _today_tsi() -> dt.date:
    return dt.datetime.now(TSI).date()


def _read_state(path: Path) -> tuple[int, list]:
    try:
        state = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return 0, []
    if not isinstance(state, dict):
        raise ValueError("Invalid API budget state")
    used, log = state.get("used"), state.get("log", [])
    if type(used) is not int or used < 0 or not isinstance(log, list):
        raise ValueError("Invalid API budget state")
    return used, log


class ApiBudget:
    def __init__(self, directory: Path | None = None, limit: int | None = None, today: str | None = None):
        self.dir = Path(directory) if directory is not None else DEFAULT_DIR
        self.limit = cap() if limit is None else max(0, limit)
        self._fixed_day = dt.date.fromisoformat(today) if today is not None else None

    @property
    def today(self) -> str:
        return (self._fixed_day or _today_tsi()).isoformat()

    @property
    def path(self) -> Path:
        return self.dir / f"butce_{self.today}.json"

    def used(self) -> int | None:
        try:
            return _read_state(self.path)[0]
        except (OSError, ValueError):
            return None  # unknown, not zero

    def remaining(self) -> int:
        used = self.used()
        return max(0, self.limit - used) if used is not None else 0

    def spend(self, n: int = 1, what: str = "") -> bool:
        """Reserve requests; never contact the provider if the counter is unavailable."""
        if type(n) is not int or n < 1:
            raise ValueError("Request count must be a positive integer")
        if n > self.limit:
            return False
        try:
            self.dir.mkdir(parents=True, exist_ok=True)
            path = self.path  # one day and one lock for the entire reservation
            with FileLock(str(path) + ".lock", timeout=5):
                used, log = _read_state(path)
                if used + n > self.limit:
                    return False
                log.append({"t": dt.datetime.now(TSI).isoformat(timespec="seconds"), "n": n, "what": what})
                updated = {"used": used + n, "limit": self.limit, "log": log[-200:]}
                temp = path.with_suffix(".tmp")
                temp.write_text(json.dumps(updated, ensure_ascii=False), encoding="utf-8")
                temp.replace(path)
                return True
        except (OSError, ValueError, Timeout):
            return False


def default_budget() -> ApiBudget:
    return ApiBudget()
