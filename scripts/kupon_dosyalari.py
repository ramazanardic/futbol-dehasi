"""Find the current coupon for each target and market family in one betting day."""

import datetime as dt
import json
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from quantfoot.data.nesine import BETTING_DAY_START, TSI


def coupon_group(path: Path) -> tuple[str, str]:
    parts = path.stem.split("_")
    return parts[1], "_".join(parts[2:-1]) if len(parts) >= 4 else "karma"


def latest_coupons(day: Path) -> dict[tuple[str, str], Path]:
    latest = {}
    for path in day.glob("kupon_*x_*.json"):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(data, dict):
                continue
            stamp = data.get("created")
            if stamp:
                created = dt.datetime.fromisoformat(stamp)
            else:  # Legacy filenames record only Istanbul time within the betting day.
                hhmm = path.stem.rsplit("_", 1)[1]
                if len(hhmm) != 4:
                    continue
                clock = dt.time(int(hhmm[:2]), int(hhmm[2:]))
                date = dt.date.fromisoformat(day.name) + dt.timedelta(days=clock < BETTING_DAY_START)
                created = dt.datetime.combine(date, clock)
            if created.tzinfo is None:
                created = created.replace(tzinfo=TSI)
            group = coupon_group(path)
            candidate = (created.timestamp(), path)
        except (OSError, ValueError, TypeError, IndexError):
            continue
        if group not in latest or candidate > latest[group]:
            latest[group] = candidate
    return {group: path for group, (_, path) in latest.items()}


def coupon_metadata(day: Path, stem: str) -> dict:
    """Read only a safely named, own-day coupon metadata record."""
    if not isinstance(stem, str) or not stem.startswith("kupon_") or Path(stem).name != stem:
        return {}
    try:
        obj = json.loads((day / f"{stem}.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return obj if isinstance(obj, dict) else {}


def six_leg_exception(day: Path, stem: str) -> bool:
    """Only a generated banko coupon with an explicit recorded reason permits six legs."""
    metadata = coupon_metadata(day, stem)
    reason = metadata.get("six_leg_reason")
    return metadata.get("mode") == "banko" and isinstance(reason, str) and bool(reason.strip())


def recorded_floor_violations(metadata: dict, total: float, odds: list[float]) -> list[str]:
    """Do not re-approve stored offers below their recorded target or request-specific floor."""
    issues = []
    for key, actual, label in (("target", total, "hedef toplam"),
                               ("hard_min_odds", min(odds, default=0.0), "talep edilen bacak")):
        v = metadata.get(key)
        if v is None:
            continue
        if not isinstance(v, (int, float)) or isinstance(v, bool) or not math.isfinite(v) or v < 1:
            issues.append(f"geçersiz {label} oranı kaydı")
        elif actual < v - 1e-9:
            issues.append(f"{label} oranı {v:g} karşılanmadı")
    return issues
