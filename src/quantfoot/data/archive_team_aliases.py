"""Exact provider renames that refer to the same club in the same division."""

TEAM_ALIASES = {
    "MEX": {
        "U.N.A.M.- Pumas": "UNAM Pumas",
        "U.A.N.L.- Tigres": "Tigres UANL",
    },
}


def archive_team_identity(division, name):
    if not isinstance(name, str):
        return name
    name = name.strip()
    return TEAM_ALIASES.get(division, {}).get(name, name)
