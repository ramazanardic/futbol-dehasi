import pandas as pd

import motor_denetimi as MD


def test_iki_fiyat_ayni_maclarda_puanlanir():
    cols = [c for x12, ou in MD.PRICES.values() for c in x12 + ou]
    base = {c: 2.0 for c in cols} | {"FTHome": 1, "FTAway": 0, "MatchDate": "2024-01-01"}
    rows = [base, {**base, "PSHome": None}, {**base, "PSCOver25": 1.0}, {**base, "MatchDate": "2022-01-01"}]
    d = MD.eligible(pd.DataFrame(rows), since="2023-07-01")
    assert len(d) == 1  # erken fiyatı eksik, geçersiz kapanış ve tarih dışı maçlar ikisinden de düşer
    assert set(MD.PRICES) == {"kapanis", "erken"} and MD.PRICES["erken"][0][0] == "PSHome"
