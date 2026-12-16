from datetime import date

import pandas as pd
import pytest

from quantfoot.data import engine_archive as archive


@pytest.mark.parametrize(("league", "code", "home", "away", "official_home", "official_away"), [
    ("Japonya J Ligi", "JAP", "Kashima", "Machida Zelvia", "Kashima Antlers", "Machida"),
    ("Japonya J Ligi", "JAP", "Gamba Osaka", "Kashiwa", "Gamba Osaka", "Kashiwa Reysol"),
    ("Endonezya 1. Lig", "IDN", "Persija Jakarta", "Madura Utd", "Persija", "Madura United FC"),
    ("Vietnam V-Ligi", "odc/vietnam", "Song Lam", "SHB Da Nang", "Song Lam Nghe An", "Đà Nẵng"),
    ("İskoçya Championship", "SC1", "Dunfermline", "G. Morton", "Dunfermline", "Morton"),
    ("İskoçya 2. Lig", "SC3", "Spartans Edinburgh", "Dumbarton", "Spartans", "Dumbarton"),
    ("Güney Afrika Premier Lig", "espn/rsa.1", "Durban City 2024", "Marumo Gallants", "Durban City", "Marumo Gallants"),
])
def test_official_alias_resolves_inside_its_own_competition(league, code, home, away, official_home, official_away):
    today = date(2026, 12, 15)
    rows = [(pd.Timestamp(date(2026, 12, day)), code, official_home, official_away, 1, 0) for day in range(8, 12)]
    data = pd.DataFrame(rows, columns=archive.FIELDS)
    fixture = {"league": league, "home": home, "away": away}
    pair, error = archive.resolve(fixture, {code: data})
    assert error is None and pair == (code, official_home, official_away)
    assert archive.estimate(data, official_home, official_away, today, {})
    assert archive.resolve(fixture, {code: data.iloc[:3]}) == (None, "dort_mac_yok")
    assert archive.resolve(fixture, {"unrelated": data}) == (None, "lig_yok")
