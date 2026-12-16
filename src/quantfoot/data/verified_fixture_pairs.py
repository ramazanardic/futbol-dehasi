"""Source-checked exceptions for exact provider pairs, never global aliases."""

from quantfoot.data.fixture_time import fixture_time

# (league, kickoff, ordered Nesine names, ordered reference names, official fixture)
_FIXTURES = {
    "3392102": (
        "Suudi Arabistan Pro Lig", "2026-12-16T14:45:00Z",
        ("AL Shabab (Sar)", "Neom SC"), ("Al-Shabab Riyadh", "Neom SC"),
        "https://www.neom.com/en-us/neom-sports-club/Tickets",
    ),
    "3454621": (
        "Polonya Ekstraklasa", "2026-12-16T19:00:00Z",
        ("J. Bialystok", "Pogon Szczecin"), ("Jagiellonia Bialystok", "Pogon Szczecin"),
        "https://ekstraklasa.org/kalendarz/?day=2026-12-16&entry=match-1dd7e99b-6754-4e60-b11e-0cfff498471d&month=12&year=2026",
    ),
    "3425434": (
        "İspanya Kral Kupası", "2026-12-16T20:00:00Z",
        ("UE Sant Andreu", "Valencia"), ("Unió Esportiva Sant Andreu", "Valencia"),
        "https://www.valenciacf.com/cuando-y-donde-ver-en-directo-el-ue-sant-andreu-valencia-cf",
    ),
}


def _names(row):
    return tuple(str(row.get(k) or "").strip().casefold() for k in ("home", "away"))


def evidence_for(reference, bulletin):
    """Return the exact fixture's evidence URL; no fuzzy, reversed or shifted lookup."""
    item = _FIXTURES.get(str(bulletin.get("code")))
    if item is None:
        return None
    league, stamp, left, right, url = item
    kickoff = fixture_time(stamp)
    if (bulletin.get("league") == league
            and fixture_time(bulletin.get("kickoff_utc")) == kickoff
            and fixture_time(reference.get("kickoff_utc")) == kickoff
            and _names(bulletin) == tuple(n.casefold() for n in left)
            and _names(reference) == tuple(n.casefold() for n in right)):
        return url
    return None
