"""Recheck legacy ESPN halftime scores; write verified evidence only when explicitly enabled."""
from __future__ import annotations

import argparse
from collections import Counter
import datetime as dt
import json
from pathlib import Path
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.data.arsiv import espn_score_status, team_key  # noqa: E402
from quantfoot.evaluation import ileri_kayit as ik  # noqa: E402
from quantfoot.evaluation.settlement import _pair, fetch_espn_result  # noqa: E402


def _eligible(raw, verified):
    return (
        verified is not None and verified.get("ht") is None
        and isinstance(raw.get("espn_event"), (str, int)) and str(raw["espn_event"]).isdigit()
        and str(raw["espn_event"]) == str(verified.get("espn_event"))
        and _pair(raw.get("ht")) == (0, 0) and _pair(raw.get("ft")) not in (None, (0, 0))
        and raw.get("ht_evidence") != "timeline"
        and raw.get("espn_ev") and raw.get("espn_dep")
    )


def _match_proof(row, fresh):
    if not fresh or fresh.get("result_conflict") or fresh.get("completed") is not True:
        return "sonuc_kaniti_yok"
    if str(fresh.get("espn_event_id")) != str(row["espn_event"]):
        return "olay_kimligi_celisiyor"
    if _pair(fresh.get("ft90")) != _pair(row.get("ft")) or (
        espn_score_status(fresh.get("status")) != espn_score_status(row.get("durum"))
    ):
        return "ms_celisiyor"
    try:
        if ik.utc(row["kickoff_utc"]) != ik.utc(fresh["kickoff_iso"]):
            return "saat_celisiyor"
    except (KeyError, TypeError, ValueError):
        return "saat_yok"
    for stored, side in (("espn_ev", "home"), ("espn_dep", "away")):
        key = team_key(row[stored])
        known = {team_key(x) for x in [fresh.get(side), *(fresh.get(side + "_aliases") or [])] if isinstance(x, str)}
        if not key or key not in known:
            return "takim_celisiyor"
    ht = _pair(fresh.get("ht"))
    if fresh.get("ht_evidence") != "timeline" or ht is None:
        return "devre_kaniti_yok"
    if any(h > f for h, f in zip(ht, _pair(row["ft"]), strict=True)):
        return "devre_celisiyor"
    return None


def recover(ledger, *, fetch, clock, limit=60, write=False):
    raw = ledger.read("sonuclar")
    verified = ik.verified_results(raw)
    candidates = {}
    for row in raw:
        if _eligible(row, verified.get(row.get("id"))):
            candidates.setdefault(row["id"], row)
    proofs = []
    counts = Counter()
    for mid, old in list(candidates.items())[:limit]:
        fresh = fetch(str(old["espn_event"]))
        reason = _match_proof(old, fresh)
        if reason:
            counts[reason] += 1
            continue
        known_at = clock()
        if ik.utc(old["kickoff_utc"]) >= known_at:
            counts["gecersiz_gozlem_saati"] += 1
            continue
        proof = {**old, "ht": list(_pair(fresh["ht"])), "ht_evidence": "timeline",
                 "ht_verified_utc": ik.iso(known_at), "ht_evidence_source": "ESPN"}
        proofs.append(proof)
        counts["dogrulandi"] += 1
    # Do not alter the old 90-minute observation timestamp: the halftime proof has its own clock.
    if write and proofs:
        current = ik.verified_results(ledger.read("sonuclar"))
        proofs = [p for p in proofs if _eligible(candidates[p["id"]], current.get(p["id"]))]
        written = ledger.append("sonuclar", proofs)
    else:
        written = 0
    return {"aday": len(candidates), "denenen": sum(counts.values()), "yazilan": written,
            "nedenler": dict(counts)}, proofs


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kok", type=Path, default=ROOT / "data" / "ileri_kayit")
    parser.add_argument("--limit", type=int, default=60, choices=range(1, 61))
    parser.add_argument("--yaz", action="store_true", help="Yalnız kesin kanıtları deftere ekle.")
    args = parser.parse_args(argv)

    def fetch(eid):
        time.sleep(.35)
        return fetch_espn_result(eid, timeout=6)

    summary, _ = recover(ik.Ledger(args.kok), fetch=fetch, clock=lambda: dt.datetime.now(dt.timezone.utc),
                         limit=args.limit, write=args.yaz)
    print(json.dumps(summary, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
