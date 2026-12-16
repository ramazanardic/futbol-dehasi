"""Reviewed RFEF appointments. Exact one-day evidence, never a selection input."""

import datetime as dt

from quantfoot.data.fixture_time import fixture_time

SOURCE = ("https://rfef.es/es/noticias/designaciones-estos-son-los-arbitros-para-los-partidos-del-"
          "miercoles-16-de-diciembre-de-la")
OBSERVED = dt.datetime(2026, 12, 16, 3, 18, tzinfo=dt.timezone.utc)
DAY = dt.date(2026, 12, 16)
LEAGUE = "İspanya Kral Kupası"
# Nesine ordered names, observed report display pair, UTC hour (CET minus 1), official PDF's referee label.
_APPOINTMENTS = {
    "3425437": (("Girona", "Alaves"), ("Girona", "Deportivo Alaves"), 18, "Javier Alberola"),
    "3425441": (("Reus Reddis", "R. Sociedad"), ("Reus FC Reddis", "Real Sociedad"), 18, "Miguel Ángel Ortiz"),
    "3425427": (("Castellon", "Albacete"), ("CD Castellon", "Albacete Balompié"), 18, "Rafael Sánchez"),
    "3425434": (("UE Sant Andreu", "Valencia"), ("Unió Esportiva Sant Andreu", "Valencia"), 20, "José Luis Munuera"),
    "3425428": (("Arosa SC", "Atl Madrid"), ("Arosa Sociedad Cultural", "Atlético de Madrid"), 20, "Miguel Sesma"),
    "3425431": (("Rayo Majadah", "Osasuna"), ("Rayo Majadahonda", "Osasuna"), 20, "César Soto"),
    "3425433": (("Mirandes", "Dep. La Coruna"), ("Mirandés", "Deportivo La Coruña"), 20, "Adrián Cordero"),
}


def _appointment(row):
    if not row or row.get("league") != LEAGUE:
        return None
    hit = _APPOINTMENTS.get(str(row.get("code")))
    if not hit:
        return None
    kickoff = dt.datetime.combine(DAY, dt.time(hit[2], tzinfo=dt.timezone.utc))
    if (row.get("home"), row.get("away")) != hit[0] or fixture_time(row.get("kickoff_utc")) != kickoff:
        return None
    return hit


def display_pair(row):
    """A second precisely observed pair, not a reusable team alias."""
    hit = _appointment(row)
    return hit[1] if hit else None


def for_fixture(row, day, now):
    hit = _appointment(row)
    at = fixture_time(now)
    if hit and day == DAY and at is not None and OBSERVED <= at < fixture_time(row["kickoff_utc"]):
        return hit[3]
    return None
