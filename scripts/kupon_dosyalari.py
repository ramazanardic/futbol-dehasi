"""Find the current coupon for each target and market family in one betting day."""

import datetime as dt
import json
import math
import re
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from filelock import FileLock
from quantfoot.data.nesine import BETTING_DAY_START, TSI
from quantfoot.paths import atomic_write_text


STAGE_ENV = "QUANTFOOT_COUPON_AUDIT_RUN"


_RUN_SUFFIX = re.compile(r"__v([0-9]{4,})$")
_COUPON_MODES = frozenset(("banko", "risk", "yuksek_oran"))


def staging_area(day: Path, token: str) -> Path:
    """A run-specific area outside every active, watcher and scoring glob."""
    if not isinstance(token, str) or not re.fullmatch(r"[a-f0-9]{32}", token):
        raise ValueError("Geçersiz kupon denetim kimliği")
    return day / ".kupon_taslaklari" / token


def build_coupon_files(day: Path, token: str | None = None) -> dict[tuple[str, str, str], Path]:
    """Allow this run's drafts to reserve choices, without exposing them externally."""
    active = latest_coupons(day)
    if token:
        active.update(latest_coupons(staging_area(day, token)))
    return active


def coupon_group(path: Path) -> tuple[str, str]:
    """Target and family from either a legacy name or a new exclusive publication."""
    head = path.stem.rsplit("_", 1)[0]
    head = _RUN_SUFFIX.sub("", head)
    parts = head.split("_", 2)
    return parts[1], parts[2] if len(parts) == 3 else "karma"


def latest_coupons(day: Path) -> dict[tuple[str, str, str], Path]:
    latest = {}
    for path in day.glob("kupon_*x_*.json"):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(data, dict):
                continue
            stamp = data.get("decision_utc") or data.get("created")
            head, _, hhmm = path.stem.rpartition("_")
            if stamp:
                created = dt.datetime.fromisoformat(stamp)
            else:  # Legacy filenames record only Istanbul time within the betting day.
                if len(hhmm) != 4:
                    continue
                clock = dt.time(int(hhmm[:2]), int(hhmm[2:]))
                date = dt.date.fromisoformat(day.name) + dt.timedelta(days=clock < BETTING_DAY_START)
                created = dt.datetime.combine(date, clock)
            if created.tzinfo is None:
                created = created.replace(tzinfo=TSI)
            mode = data.get("mode")
            mode = mode if isinstance(mode, str) and mode in _COUPON_MODES else "legacy"
            group = (*coupon_group(path), mode)
            seq = _RUN_SUFFIX.search(head)
            candidate = (created.timestamp(), int(seq[1]) if seq else 0, path)
        except (OSError, ValueError, TypeError, IndexError):
            continue
        if group not in latest or candidate > latest[group]:
            latest[group] = candidate
    return {group: value[-1] for group, value in latest.items()}


def publish_coupon_files(day: Path, target: float, family: str, now: dt.datetime,
                         payload: dict, markdown: str, *, new_set_file: str | None = None) -> Path:
    """Publish to a new stem, even if builds complete in the same minute."""
    if not math.isfinite(target) or target <= 1 or not re.fullmatch(r"[a-z0-9_]+", family):
        raise ValueError("Geçersiz kupon hedefi veya ailesi")
    day.mkdir(parents=True, exist_ok=True)
    content = json.dumps(payload, ensure_ascii=False, indent=2, allow_nan=False)
    root = f"kupon_{target:g}x" + ("" if family == "karma" else f"_{family}")
    hhmm = now.strftime("%H%M")
    with FileLock(str(day / ".kupon_yazim.lock"), timeout=30):
        version = 1
        while True:
            # Concatenate extensions: a decimal target is part of the filename, not an extension.
            stem = f"{root}__v{version:04d}_{hhmm}"
            report, packet = day / (stem + ".md"), day / (stem + ".json")
            if not (report.exists() or packet.exists() or report.is_symlink() or packet.is_symlink()):
                break
            version += 1
        atomic_write_text(report, markdown)
        atomic_write_text(packet, content)
        if new_set_file:
            atomic_write_text(day / new_set_file, now.isoformat(timespec="seconds") + "\n")
    return packet

def promote_coupons(day: Path, token: str, packets: dict[Path, dict], audited_at: dt.datetime) -> dict[str, str]:
    """Publish approved drafts without changing or removing the original audit evidence."""
    stage = staging_area(day, token)
    prepared = []
    for path, payload in packets.items():
        if path.parent != stage or not isinstance(payload, dict) or not payload.get("coupons"):
            raise ValueError("Onaylanan kupon taslağı geçersiz")
        stamp = dt.datetime.fromisoformat(payload["created"])
        md = path.with_suffix(".md").read_text(encoding="utf-8")
        prepared.append((path, payload, md, stamp))
    published = {}
    for path, payload, md, stamp in prepared:
        marker = f"> Son canlı denetim geçti · taslak: `{path.stem}`.\n\n"
        approved = {**payload, "approved_utc": audited_at.astimezone(dt.timezone.utc).isoformat()}
        final = publish_coupon_files(day, payload["target"], payload["family"], stamp, approved, marker + md)
        extra = path.with_name(path.stem + "_derin.md")
        if extra.is_file():
            atomic_write_text(final.with_name(final.stem + "_derin.md"), extra.read_text(encoding="utf-8"))
        published[path.stem] = final.stem
    return published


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
