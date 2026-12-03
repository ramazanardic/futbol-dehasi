"""Aggregate archived standard coupons and transcribed transactions separately.

Reads the frozen evaluation archive. Never mutates the prediction files or
infers a quote timestamp from a prediction timestamp, Git commit, or receipt.
"""
from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path

from ai_history_audit import AIS, ROOT, audit_coupons, audit_placed_ledger, index_reference, load_references


FIELDS = ("coupons", "verified", "won", "outcome_and_prices_complete", "outcome_and_prematch_price_proven")


def summarize(root: Path):
    refs = load_references(root)
    by_name = index_reference(refs)
    out = {"reference_matches": len(refs), "proposal_scope": "standard archived coupon CSVs only", "ai": {}}
    total = Counter(dict.fromkeys(FIELDS, 0))
    for ai in AIS:
        dates = {}
        subtotal = Counter(dict.fromkeys(FIELDS, 0))
        for csv in sorted((root / "tahminler" / ai).glob("????-??-??/kuponlar.csv")):
            r = audit_coupons(root, refs, by_name, ai, csv.parent.name, csv)
            summary = {**r["summary"], "legs": r["rows"]}
            dates[csv.parent.name] = summary
            subtotal.update(summary)
        out["ai"][ai] = {"days":dates, "totals":dict(subtotal)}
        # Do not sum a per-file maximum across windows.
        total.update({k:v for k,v in subtotal.items() if k!="max_coupons_using_same_match"})
    total["outcome_unverified"] = total["coupons"] - total["verified"]
    out["proposals_total"] = dict(total)
    transcript = audit_placed_ledger(root)
    fields = ("ticket_ids", "fully_specified_with_payout", "known_stakes_tl", "known_payouts_tl", "known_net_tl")
    out["cashflow_transcribed"] = {
        name: {**{k:v[k] for k in fields}, "exclusion_counts":dict(Counter(x["reason"] for x in v["excluded"]))}
        for name,v in transcript.items()
    }
    out["caution"] = "Proposal results are not placed bets; screen transcriptions are not independently verified transactions."
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",type=Path,default=ROOT)
    p.add_argument("--out",type=Path)
    a = p.parse_args()
    payload = json.dumps(summarize(a.root),ensure_ascii=False,indent=2,allow_nan=False)
    if a.out:
        # Refuse to replace existing files, including archives supplied as inputs.
        with a.out.open("x",encoding="utf-8") as target:
            target.write(payload+"\n")
    else:
        print(payload)


if __name__ == "__main__":
    main()
