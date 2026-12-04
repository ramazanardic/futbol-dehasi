"""Score frozen pre-match lineup pairs against identified 90-minute results; no network."""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from quantfoot.evaluation.lineup_shadow import score


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tahmin", type=Path, nargs="+", required=True)
    parser.add_argument("--sonuc", type=Path, required=True)
    args = parser.parse_args()
    try:
        pairs = []
        for path in args.tahmin:
            obj = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(obj, dict) or not isinstance(obj.get("pairs"), list):
                raise ValueError("Geçersiz tahmin paketi")
            pairs.extend(obj["pairs"])
        results = json.loads(args.sonuc.read_text(encoding="utf-8"))
        if not isinstance(results, list):
            raise ValueError("Sonuç dosyası bir liste olmalıdır")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(score(pairs, results), ensure_ascii=False, allow_nan=False))


if __name__ == "__main__":
    main()
