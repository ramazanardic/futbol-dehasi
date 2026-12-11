"""Canlı kadro haber izleyici: doğrulanmış yeni sakat/cezalı haberi ve fiyatın haberden önce mi alındığı.

Girdi repodaki ücretsiz dosyalardır: ``data/sakatlar/<TM>.json`` (son hali ve git'teki önceki iki hali) ile
``data/global_odds/latest/references.json``. Ağdan bir şey indirmez; önce ``git pull``.

    python scripts/kadro_haber.py                 # son 36 saatte doğrulanan haberler, 72 saat içindeki maçlar
    python scripts/kadro_haber.py --json out.json

Her satır: haber, etkilenen seçim, fiyatın olasılığı, haberle düzeltilmiş olasılık ve bu olasılık için gereken
en düşük oran. Bahis tavsiyesi değildir. Geçmiş ölçüm (``reports/research/kadro_haber.md``) bu sinyalin kapanışa
göre kazanç sağladığını göstermedi; kayıt birikince yeniden ölçülmeli.
"""

from __future__ import annotations

import argparse
from dataclasses import asdict
import datetime as dt
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.markets import kadro_haber as kh  # noqa: E402

SAKAT = ROOT / "data" / "sakatlar"
REFS = ROOT / "data" / "global_odds" / "latest" / "references.json"


def _git_versions(path: Path, need: int = 3) -> list[dict]:
    """Dosyanın çalışma kopyası + git'teki eski halleri, farklı ``fetched_utc`` ile, yeniden eskiye."""
    out: list[dict] = []
    seen: set = set()

    def add(data):
        if isinstance(data, dict) and data.get("ok") and data.get("fetched_utc") not in seen:
            seen.add(data.get("fetched_utc"))
            out.append(data)

    try:
        add(json.loads(path.read_text(encoding="utf-8")))
    except (OSError, ValueError):
        return []
    rel = path.relative_to(ROOT).as_posix()
    try:
        shas = subprocess.run(["git", "-C", str(ROOT), "log", "--format=%H", "-n", "20", "--", rel],
                              check=True, capture_output=True, text=True).stdout.split()
    except (OSError, subprocess.CalledProcessError):
        shas = []
    for sha in shas:
        if len(out) >= need:
            break
        try:
            add(json.loads(subprocess.run(["git", "-C", str(ROOT), "show", f"{sha}:{rel}"], check=True,
                                          capture_output=True, text=True).stdout))
        except (subprocess.CalledProcessError, ValueError):
            continue
    return out


def _squads() -> dict[str, dict]:
    out = {}
    for f in (SAKAT / "kadro").glob("*.json") if (SAKAT / "kadro").exists() else []:
        try:
            out[f.stem] = json.loads(f.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
    return out


def run(now: dt.datetime, news_h: float, match_h: float) -> tuple[list[kh.Signal], list[str]]:
    effects = kh.load_effects()
    refs = json.loads(REFS.read_text(encoding="utf-8")).get("references") or []
    squads = _squads()
    signals: list[kh.Signal] = []
    notes: list[str] = []
    for f in sorted(SAKAT.glob("*.json")):
        versions = _git_versions(f)
        if len(versions) < 3:
            notes.append(f"{f.stem}: üç farklı görüntü yok, haber doğrulanamadı")
            continue
        cur, prev, older = versions
        at = kh.parse_utc(cur.get("fetched_utc"))
        if at is None or (now - at).total_seconds() > news_h * 3600:
            continue
        rivals = [c.get("name") for c in (cur.get("clubs") or {}).values() if c.get("name")]
        by_club: dict[str, list[dict]] = {}
        for e in kh.news_confirmed(older, prev, cur, squads):
            if kh.regular_weight(e) > 0:
                by_club.setdefault(e["club"], []).append(e)
        for club, evs in by_club.items():
            found = kh.find_match(club, refs, set(), max(at, now - dt.timedelta(hours=2)), within_h=match_h,
                                  rivals=rivals)
            if not found:
                notes.append(f"{club}: {match_h:.0f} saat içinde fiyatlı maç bulunamadı")
                continue
            ref, side = found
            signals.extend(kh.signals_for_match(ref, {side: evs}, effects, at))
    return signals, notes


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--haber-saat", type=float, default=36.0, help="bu kadar saat içinde görülen haberler")
    ap.add_argument("--mac-saat", type=float, default=72.0, help="bu kadar saat içinde başlayan maçlar")
    ap.add_argument("--json", type=Path)
    args = ap.parse_args()
    now = dt.datetime.now(dt.timezone.utc)
    signals, notes = run(now, args.haber_saat, args.mac_saat)
    if not signals:
        print("Doğrulanmış ve fiyatı etkileyecek büyüklükte yeni kadro haberi yok.")
    for s in sorted(signals, key=lambda x: (x.status != "fiyatlanmamış_olabilir", -x.shift_pp)):
        flag = "FİYAT HABERDEN ÖNCE" if s.status == "fiyatlanmamış_olabilir" else "fiyat haberden sonra alındı"
        print(f"{s.match} ({s.kickoff_utc[:16]} UTC) | {s.selection}: fiyat %{s.price_prob * 100:.1f} -> "
              f"haberle %{s.news_prob * 100:.1f} ({s.shift_pp:+.1f} puan), en az oran {s.min_odds:.2f} | {flag}")
        for n in s.news:
            print(f"    {n}")
    if notes:
        print(f"\n{len(notes)} not (ayrıntı için --json).")
    print("\nBahis tavsiyesi değildir. Geçmiş ölçümde bu haberlerin kapanış fiyatına göre kazanç sağladığı görülmedi.")
    if args.json:
        args.json.write_text(json.dumps({"generated_utc": now.isoformat(), "signals": [asdict(s) for s in signals],
                                         "notes": notes}, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
