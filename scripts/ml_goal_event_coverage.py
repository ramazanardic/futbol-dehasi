"""Read-only eligibility audit of existing goal events for research families 15–17."""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re

import pandas as pd

from advanced_ml_shadow import KEY, SCORES, clean
from quantfoot.data.arsiv import team_key
from quantfoot.data.fixture_scope import is_women_match

# Explicit competition mapping only; no guessed competition or fuzzy identity.
COMP = {
    "eng-premier-league": "E0", "bundesliga": "D1", "ita-serie-a": "I1",
    "esp-primera-division": "SP1", "fra-ligue-1": "F1", "ned-eredivisie": "N1",
    "por-primeira-liga": "P1", "bel-pro-league": "B1", "tur-sueperlig": "T1",
    # Verified competition labels: exact date, normalized teams and FT-score match audit.
    "belgien_jupiler-league": "B1", "deutschland_bundesliga": "D1",
    "england_premier-league": "E0", "frankreich_ligue-1": "F1",
    "italien_serie-a": "I1", "niederlande_eredivisie": "N1",
    "portugal_liga-portugal": "P1", "spanien_la-liga": "SP1",
}
EVENT_COLS = ["tarih", "yarisma", "ev", "dep", "hg", "ag", "dakika", "ilk_yari",
              "gol_takim", "oyuncu", "asist", "kaynak"]


def minute(value):
    m = re.fullmatch(r"(\d{1,2})(?:\+(\d{1,2}))?", str(value).strip())
    if not m:
        return None
    base, extra = int(m[1]), int(m[2] or 0)
    if not 1 <= base <= 90 or (m[2] and (base not in (45, 90) or extra == 0)):
        return None
    return base, extra


def fixture_key(day, league, home, away):
    return str(day)[:10], league, team_key(home), team_key(away)


def validate_events(rows, score, halves, home, away):
    if len(rows) != sum(score):
        return "event_count_mismatch", None
    if not rows:
        return "verified_no_goal", []
    out = []
    for row in rows:
        t = minute(row["dakika"])
        side = team_key(row["gol_takim"])
        h, a = team_key(home), team_key(away)
        if t is None or side not in (h, a) or h == a:
            return "invalid_minute_or_team", None
        if str(row["ilk_yari"]) != str(int(t[0] <= 45)):
            return "half_flag_mismatch", None
        try:
            source_score = (int(row["hg"]), int(row["ag"]))
        except (ValueError, TypeError):
            return "invalid_event_score", None
        if source_score != score:
            return "event_score_mismatch", None
        out.append((t, int(side == a), row["oyuncu"], row["asist"]))
    actual = tuple(sum(x[1] == side for x in out) for side in (0, 1))
    actual_half = tuple(sum(x[1] == side and x[0][0] <= 45 for x in out) for side in (0, 1))
    if actual != score or actual_half != halves:
        return "score_reconciliation_failed", None
    return "verified_event_sequence", sorted(out)


def reconcile_events(rows, score, halves, home, away):
    """Recover timing only when a complete identity agrees with every other identity.

    A partial source may corroborate but cannot fill an unverified sequence.
    Multiplicity is preserved: two genuine same-minute goals must not collapse.
    """
    if not rows:
        return validate_events(rows, score, halves, home, away)
    identities = defaultdict(list)
    for row in rows:
        identities[(row["yarisma"], row["ev"], row["dep"])].append(row)
    if len(identities) == 1:
        return validate_events(rows, score, halves, home, away)
    complete = []
    fragments = []
    for part in identities.values():
        status, seq = validate_events(part, score, halves, home, away)
        if status == "verified_event_sequence":
            complete.append(seq)
        else:
            # An incomplete identity can only corroborate a complete source.
            if len(part) >= sum(score):
                return "conflicting_event_identity", None
            fragment = []
            for row in part:
                t = minute(row["dakika"])
                side = team_key(row["gol_takim"])
                h, a = team_key(home), team_key(away)
                try:
                    source_score = (int(row["hg"]), int(row["ag"]))
                except (ValueError, TypeError):
                    return "conflicting_event_identity", None
                if (t is None or side not in (h, a) or h == a or source_score != score
                        or str(row["ilk_yari"]) != str(int(t[0] <= 45))):
                    return "conflicting_event_identity", None
                fragment.append((t, int(side == a)))
            fragments.append(Counter(fragment))
    if not complete:
        return "no_complete_event_identity", None
    timing = Counter((x[0], x[1]) for x in complete[0])
    if any(Counter((x[0], x[1]) for x in seq) != timing for seq in complete[1:]):
        return "conflicting_event_identity", None
    if any(fragment - timing for fragment in fragments):
        return "conflicting_event_identity", None
    # Multi-source timing agreement does not certify scorer/assist identity.
    sequence = [(t, side, "", "") for t, side, _, _ in complete[0]]
    return "reconciled_timing_only", sequence


def cohort_gate(stat, min_positive=100, min_coverage=.95):
    """Data adequacy screen, not a statistical guarantee or model promotion criterion."""
    positive = stat.get("scoring_fixtures", 0)
    verified = stat.get("verified_scoring_fixtures", 0)
    first_last = stat.get("verified_scoring_first_last", 0)
    rate = verified / positive if positive else None
    team_rate = first_last / positive if positive else None
    ambiguous = stat.get("ambiguous_fixture", 0)
    return {
        "scoring_fixture_coverage": rate,
        "scoring_first_last_coverage": team_rate,
        "timing_cohort_eligible": not ambiguous and positive >= min_positive and rate >= min_coverage,
        "first_last_cohort_eligible": not ambiguous and positive >= min_positive and team_rate >= min_coverage,
    }


def audit(matches, events):
    fixtures = defaultdict(list)
    identity_index = defaultdict(set)
    for row in clean(matches).itertuples(index=False):
        key = fixture_key(row.MatchDate, row.Division, row.HomeTeam, row.AwayTeam)
        identity_index[(key[0], key[2], key[3], int(row.FTHome), int(row.FTAway))].add(row.Division)
        if row.Division in COMP.values():
            fixtures[key].append(row)
    groups = defaultdict(list)
    ignored = Counter()
    inventory = Counter()
    candidate_matches = defaultdict(set)
    for row in events.to_dict("records"):
        league = COMP.get(row["yarisma"])
        if is_women_match(row["yarisma"], row["ev"], row["dep"]):
            ignored["outside_verified_scope"] += 1
            continue
        inventory[(row["yarisma"], row["tarih"][:4])] += 1
        if not league:
            ignored["outside_verified_scope"] += 1
            try:
                ident = (row["tarih"][:10], team_key(row["ev"]), team_key(row["dep"]), int(row["hg"]), int(row["ag"]))
            except (ValueError, TypeError):
                continue
            leagues = identity_index.get(ident, set())
            if len(leagues) == 1:
                candidate_matches[(row["yarisma"], next(iter(leagues)))].add(ident)
            continue
        key = fixture_key(row["tarih"], league, row["ev"], row["dep"])
        if key not in fixtures:
            ignored["unmatched_event_rows"] += 1
            continue
        groups[key].append(row)
    coverage = defaultdict(Counter)
    for key, candidates in fixtures.items():
        day, league, _, _ = key
        if not "2020-01-01" <= day < "2026-12-14":
            continue
        stat = coverage[(day[:4], league)]
        stat["fixtures"] += len(candidates)
        if len(candidates) != 1:
            stat["ambiguous_fixture"] += len(candidates)
            continue
        m = candidates[0]
        score, halves = (int(m.FTHome), int(m.FTAway)), (int(m.HTHome), int(m.HTAway))
        stat['scoring_fixtures'] += int(sum(score) > 0)
        rows = groups.get(key, [])
        if sum(score) and not rows:
            stat["missing_event_rows"] += 1
            continue
        status, sequence = reconcile_events(rows, score, halves, m.HomeTeam, m.AwayTeam)
        stat[status] += 1
        if sequence is None:
            continue
        stat["goal_minute_eligible"] += 1
        if not sequence:
            stat["first_last_team_eligible"] += 1
            continue
        stat["verified_scoring_fixtures"] += 1
        first = [x for x in sequence if x[0] == sequence[0][0]]
        last = [x for x in sequence if x[0] == sequence[-1][0]]
        if len({x[1] for x in first}) == len({x[1] for x in last}) == 1:
            stat["first_last_team_eligible"] += 1
            stat["verified_scoring_first_last"] += 1
        else:
            stat["same_minute_order_ambiguous"] += 1
        if all(str(x[2]).strip() for x in sequence):
            stat["scorer_names_present_not_settlement_verified"] += 1
        if all(str(x[3]).strip() for x in sequence):
            stat["all_assist_fields_present_not_settlement_verified"] += 1
    return {"groups": [{"year": y, "league": lg, **s, **cohort_gate(s)} for (y, lg), s in sorted(coverage.items())],
            "ignored_event_rows": dict(ignored),
            "source_inventory": [{"competition": k, "year": y, "event_rows": n} for (k,y),n in sorted(inventory.items())],
            "unmapped_alias_candidates": [{"source_competition": k, "candidate_division": lg, "distinct_score_matching_fixtures": len(ids)} for (k,lg),ids in sorted(candidate_matches.items())]}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--matches", type=Path, default=Path("data/matches.csv"))
    p.add_argument("--events", type=Path, default=Path("data/arsiv/gol_dakikalari.csv.gz"))
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    matches = pd.read_csv(a.matches, usecols=KEY+SCORES, low_memory=False)
    events = pd.read_csv(a.events, usecols=EVENT_COLS, dtype=str, keep_default_na=False)
    report = audit(matches, events)
    report.update(status="coverage_only_not_model_performance", event_rows=len(events),
                  inputs={str(x): hashlib.sha256(x.read_bytes()).hexdigest() for x in (a.matches, a.events)},
                  limitations=["Only explicit competition aliases; no fuzzy matches.",
                               "Verified 0-0 fixtures do not require event rows.",
                               "Multi-source reconciliation is timing only; no inferred player names.",
                               "Selection bias: missing scoring fixtures are excluded while 0-0 fixtures are known; coverage is not a representative forecast sample.",
                               "Named scorer does not establish own-goal rules, starting XI or eligibility.",
                               "No player prop negatives inferred from missing data."])
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    totals = Counter()
    for row in report["groups"]:
        totals.update({k:v for k,v in row.items() if k not in ("year","league") and type(v) is int})
    print(json.dumps(dict(totals), ensure_ascii=False))
    print("Coverage gates:", json.dumps({"cohorts": len(report["groups"]), "timing_pass": sum(x["timing_cohort_eligible"] for x in report["groups"]), "first_last_pass": sum(x["first_last_cohort_eligible"] for x in report["groups"]), "min_positive": 100, "min_coverage": .95}))
    print("Alias candidates (not automatically approved):")
    for row in report["unmapped_alias_candidates"]:
        if row["distinct_score_matching_fixtures"] >= 10:
            print(json.dumps(row, ensure_ascii=False))


if __name__ == "__main__":
    main()
