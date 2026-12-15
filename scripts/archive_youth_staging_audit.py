"""Read-only audit of staged, independently corroborated youth-league results."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from datetime import date
import json
from pathlib import Path
from urllib.parse import urlsplit

SOURCES = {
    "PT_U23": {
        "433portugal.com": "433", "this.is.football": "433", "diadejogo.pt": "dia",
        "ligaportugal.pt": "organizer", "www.ligaportugal.pt": "organizer",
        "bet.kodataltd.org": "kodata", "www.slbenfica.pt": "club_benfica", "www.estorilpraia.pt": "club_estoril",
    },
    "ENG_PDL_U21": {
        "www.scoretable.live": "scoretable", "scoretable.live": "scoretable",
        "oleball.com": "oleball", "www.cu-fc.com": "colchester",
        "www.sofascore.com": "sofascore", "www.coludata.co.uk": "coludata",
        "this.is.football": "433", "433portugal.com": "433",
    },
}
SUFFIX = {"PT_U23": " U23", "ENG_PDL_U21": " U21"}


def audit(rows, upcoming, as_of, minimum=4):
    """Take normalized source observations, return counts only, never archive writes.

    Rows need explicit final status, normalized age-scoped names, a source event
    ID and URL. Use externally verified aliases only; this function does no fuzzy joins.
    """
    votes = defaultdict(lambda: defaultdict(set))
    ids = defaultdict(set)
    reasons = Counter()
    observed = Counter()
    for row in rows:
        league = row.get("league")
        url = urlsplit(row.get("source_url", ""))
        fn = SOURCES.get(league, {}).get(url.hostname) if url.scheme == "https" else None
        if not fn or row.get("status") != "FT" or not row.get("source_event_id"):
            reasons["invalid_provenance_or_nonfinal"] += 1
            continue
        try:
            day = date.fromisoformat(row["day"])
        except (KeyError, TypeError, ValueError):
            reasons["invalid_day"] += 1
            continue
        home, away = row.get("home"), row.get("away")
        if day >= as_of or not all(isinstance(t, str) and t.endswith(SUFFIX[league]) for t in (home, away)) or home == away:
            reasons["cutoff_or_scope"] += 1
            continue
        score = row.get("home_goals"), row.get("away_goals")
        if not all(type(n) is int and 0 <= n <= 99 for n in score):
            reasons["invalid_ft"] += 1
            continue
        identity = league, day, home, away
        observed[league] += 1
        votes[identity][score].add(fn)
        ids[(league, fn, row["source_event_id"])].add(identity)
    conflicts = {i for records in ids.values() if len(records) > 1 for i in records}
    teams_on_day = defaultdict(set)
    for ident in votes:
        league, day, home, away = ident
        for team in (home, away):
            teams_on_day[(league, day, team)].add(ident)
    conflicts.update(i for entries in teams_on_day.values() if len(entries) > 1 for i in entries)
    accepted = Counter()
    team_history = Counter()
    for ident, scores in votes.items():
        league, _, home, away = ident
        if ident in conflicts or len(scores) != 1:
            reasons["date_identity_or_score_conflict"] += 1
            continue
        if len(next(iter(scores.values()))) < 2:
            reasons["no_independent_corroboration"] += 1
            continue
        accepted[league] += 1
        team_history[league, home] += 1
        team_history[league, away] += 1
    covered = Counter()
    fixtures = {(m["league"], m["home"], m["away"]) for m in upcoming}
    for league, home, away in fixtures:
        if min(team_history[league, home], team_history[league, away]) >= minimum:
            covered[league] += 1
    return {"observations": dict(observed), "accepted_fixture_counts": dict(accepted), "reasons": dict(reasons),
            "upcoming_at_sample_floor": dict(covered), "minimum_prior_games_per_team": minimum}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Local JSON with observations and upcoming; no data is written")
    parser.add_argument("--as-of", type=date.fromisoformat, required=True)
    args = parser.parse_args()
    data = json.loads(args.input.read_text(encoding="utf-8"))
    print(json.dumps(audit(data["observations"], data["upcoming"], args.as_of), indent=2))


if __name__ == "__main__":
    main()
