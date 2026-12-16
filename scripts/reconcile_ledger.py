"""Keep unpublished append-only ledger rows across concurrent GitHub writers."""

import argparse
import re
import subprocess
from pathlib import Path

from quantfoot.evaluation.ileri_kayit import append_distinct_lines, restore_pending_appends

ROOT = Path(__file__).resolve().parents[1]


def snapshot(ledger: Path, backup: Path, kind: str) -> int:
    count = 0
    for path in sorted(ledger.glob(f"*/{kind}.jsonl")):
        if not re.fullmatch(r"\d{4}-\d{2}", path.parent.name):
            continue
        rel = path.relative_to(ROOT).as_posix()
        tracked = subprocess.run(["git", "ls-files", "--error-unmatch", "--", rel], cwd=ROOT, capture_output=True)
        if tracked.returncode not in (0, 1):
            raise RuntimeError(f"Could not identify ledger history: {rel}")
        old = subprocess.check_output(["git", "show", f"HEAD:{rel}"], cwd=ROOT) if tracked.returncode == 0 else b""
        current = path.read_bytes()
        if not current.startswith(old):
            raise ValueError(f"Refusing to snapshot non-append changes to {rel}")
        count += append_distinct_lines(backup / path.parent.name / path.name, current[len(old):], kind)
    return count


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("snapshot", "restore", "clear"))
    parser.add_argument("kind", choices=("polymarket_golge", "uyari"))
    parser.add_argument("backup", type=Path)
    args = parser.parse_args()
    ledger = ROOT / "data" / "ileri_kayit"
    if args.action == "snapshot":
        print(f"Pending append rows saved: {snapshot(ledger, args.backup, args.kind)}")
    elif args.action == "restore":
        print(f"Pending append rows restored: {restore_pending_appends(args.backup, ledger, args.kind)}")
    else:
        for path in args.backup.glob(f"*/{args.kind}.jsonl"):
            if re.fullmatch(r"\d{4}-\d{2}", path.parent.name):
                path.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
