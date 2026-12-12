"""Provider aliases and kickoff tolerance for fixture matching."""

MAX_GAP_MINUTES = 30

_FIXTURE_NAME_ALIASES = {
    "al hazem saudi": "al hazem", "al hazm": "al hazem",
    "queens park rangers": "qpr", "erzurum bb": "erzurumspor", "erzurum": "erzurumspor",
    "nac": "nac breda", "flyeralarm admira": "admira wacker",
    "peterboro": "peterborough", "sheff united": "sheffield united",
    "mk dons": "milton keynes dons", "west brom": "west bromwich albion",
    "stade lavallois": "laval", "usl dunkerque": "dunkerque",
}


def _fixture_name(name: str) -> str:
    from quantfoot.data.match_dossier import _norm

    return _FIXTURE_NAME_ALIASES.get(_norm(name), name)


def fixture_similarity(a: str, b: str) -> float:
    from quantfoot.data.match_dossier import name_similarity

    return name_similarity(_fixture_name(a), _fixture_name(b))
