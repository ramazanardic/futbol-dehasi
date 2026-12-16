"""Audited Spanish men's U19 calendar links, kept separate from odds and scores."""

import csv
import datetime as dt
from collections import Counter, defaultdict
from urllib.parse import urlsplit

from quantfoot.data import rfef_referees
from quantfoot.data.fixture_scope import excluded
from quantfoot.data.fixture_time import fixture_time

LEAGUE = "İspanya Gençler Onur Klasmanı"
GROUP1 = "verified/es.dhj.u19.g1"
GROUP1_FUTBOLME = ("https://nuevo.futbolme.com/resultados-directo/torneo/division-de-honor-juvenil-grupo-1/31/"
                   "?id_competicion=31&tipo=liga")
GROUP1_TEAMS = frozenset(t + " U19" for t in (
    "C.D. Marina Sport", "CD Lugo", "Club Bansander", "E.D. Val Miñor Nigran", "R.C. Celta de Vigo",
    "R.C. Deportivo de A Coruña", "RS Gimnastica de Torrelavega", "Real Avilés Industrial", "Real Oviedo",
    "Real Racing Club de Santander", "Real Sporting de Gijón", "SD Compostela", "SD Solares-Medio Cudeyo",
    "Tsk Roces", "URAL ESPAÑOL C.F.", "VICTORIA C.F.",
))
_GROUP1_CALENDAR_NAMES = {
    "R.C. Deportivo de La Coruña": "R.C. Deportivo de A Coruña",
    "Real Avilés Industrial C.F. SAD": "Real Avilés Industrial",
    "R.S. Gimnastica de Torrelavega": "RS Gimnastica de Torrelavega",
    "S.D. Compostela": "SD Compostela",
}
SAMPLE = "rfef_dhj_2026_12_16_fixtures.csv"


def load(root, day, now):
    """Load calendar facts only after observation; discard contested identifiers."""
    matched = defaultdict(list)
    path = root / "arsiv" / SAMPLE
    if not path.is_file():
        return {}
    with path.open(encoding="utf-8", newline="") as source:
        for row in csv.DictReader(source):
            try:
                code = row["nesine_code"]
                kickoff = fixture_time(row["nesine_kickoff_utc"])
                observed = fixture_time(row["observed_utc"])
                group, jornada = int(row["group"]), int(row["round"])
                url = urlsplit(row["source"])
                if (
                    not code.isdecimal() or kickoff is None or observed is None
                    or not observed <= now < kickoff
                    or dt.date.fromisoformat(row["calendar_day"]) != day
                    or not 1 <= group <= 7 or not 1 <= jornada <= (34 if group == 4 else 30)
                    or url.scheme != "https" or url.netloc != "rfef.es"
                    or url.path != f"/sites/default/files/2026-07/DHJ_Calendario_Grupo_{group}.pdf"
                    or url.query or url.fragment
                    or excluded(row)
                    or not all(row[k].endswith(" U19") for k in ("nesine_home", "nesine_away"))
                    or not all(row[k].strip() for k in ("home", "away"))
                    or row["home"] == row["away"]
                ):
                    continue
            except (KeyError, AttributeError, TypeError, ValueError):
                continue
            matched[code].append(row)
    return {code: rows[0] for code, rows in matched.items() if len(rows) == 1}


def for_fixture(row, index):
    """Never apply a calendar link to a changed team, kickoff or league."""
    hit = index.get(str(row.get("code")))
    if (
        not hit or row.get("league") != LEAGUE
        or (row.get("home"), row.get("away")) != (hit["nesine_home"], hit["nesine_away"])
        or fixture_time(row.get("kickoff_utc")) != fixture_time(hit["nesine_kickoff_utc"])
    ):
        return None
    return {
        "kapsam": "resmi_takvim_kimligi_saat_teyidi_degil",
        "ev": hit["home"], "dep": hit["away"],
        "tarih": hit["calendar_day"], "grup": int(hit["group"]), "hafta": int(hit["round"]),
        "gozlem_utc": hit["observed_utc"], "kaynak": hit["source"],
    }


def group1_pair(row, index):
    evidence = for_fixture(row, index)
    if not evidence or evidence["grup"] != 1:
        return None
    home, away = (_GROUP1_CALENDAR_NAMES.get(evidence[k], evidence[k]) + " U19" for k in ("ev", "dep"))
    if home == away or not {home, away} <= GROUP1_TEAMS:
        return None
    return home, away


def group1_score_sources(a, b):
    first = "https://rfef.es/es/resultados?competition=33836116&group=33836117&journey="
    return b == GROUP1_FUTBOLME and a in {first + str(j) for j in range(1, 14)}


def exact_bulletin_rows(matches, bulletin):
    """Pass one unchanged ordered Nesine row per research fixture, never an inferred ID."""
    def key(home, away, stamp):
        return home, away, fixture_time(stamp)

    rows = defaultdict(list)
    bulletin = list(bulletin)
    counts = Counter(str(b.get("code")) for b in bulletin)
    for b in bulletin:
        if excluded(b) or counts[str(b.get("code"))] != 1:
            continue
        if b.get("league") == LEAGUE:
            names = {(b.get("home"), b.get("away"))}
        elif display := rfef_referees.display_pair(b):
            names = {(b.get("home"), b.get("away")), display}
        else:
            continue
        for home, away in names:
            rows[key(home, away, b.get("kickoff_utc"))].append(b)
    by_code = defaultdict(list)
    for m in matches:
        k = key(m.home, m.away, m.kickoff_utc)
        if k[-1] is None or len(rows[k]) != 1:
            continue
        b = rows[k][0]
        if b.get("code") is not None:
            by_code[str(b["code"])].append((id(m), b))
    return {entries[0][0]: entries[0][1] for entries in by_code.values() if len(entries) == 1}
