"""Kısaltılmış Nesine adı keskin fiyata bağlanır; benzer adlı başka maç, başka saat ya da çelişen fiyat bağlanmaz.

Adlar ve oranlar 12-19 Aralık 2026 kayıtlarından (``data/nesine_kayit`` ve o anki ``references.json``)."""
import datetime as dt

import pytest

import ileri_kayit as S
from quantfoot.markets import nesine_deger as nd
from quantfoot.markets import nesine_uyari as nu

KO = "2026-12-19T14:30:00+00:00"
NOW = dt.datetime(2026, 12, 19, 12, tzinfo=dt.timezone.utc)


def _nesine(home, away, ms, code=1, ko=KO):
    return {"code": code, "home": home, "away": away, "league": "Lig", "kickoff_utc": ko,
            "odds": dict(zip(("MS 1", "MS X", "MS 2"), ms))}


def _keskin(home, away, x12, ko=KO, source="Smarkets (borsa)"):
    return {"home": home, "away": away, "kickoff_utc": ko, "x12": list(x12), "source": source,
            "fetched_utc": "2026-12-19T11:50:00+00:00"}


KISALTMALAR = [
    (("B. Leverkusen", "E. Frankfurt", (1.25, 4.98, 4.98)),
     ("Bayer Leverkusen", "Eintracht Frankfurt", (1.461, 6.0296, 6.6798))),
    (("Lyon", "Marsilya", (1.93, 3.04, 2.82)), ("Lyon", "Marseille", (2.2702, 3.625, 3.5254))),
    (("W. Bromwich", "Sheffield Utd", (1.87, 2.93, 3.09)), ("West Brom", "Sheff Utd", (2.2219, 3.437, 3.8613))),
    (("F. Karagümrük", "Bodrum FK", (1.78, 2.93, 2.92)),
     ("Fatih Karagumruk Istanbul", "Bodrum FK", (2.1739, 3.7037, 3.7037))),
]


@pytest.mark.parametrize("nesine, keskin", KISALTMALAR)
def test_abbreviated_nesine_name_is_linked_everywhere(nesine, keskin):
    n, r = _nesine(*nesine), _keskin(*keskin)
    assert S._pair_bulten(r, [n]) is n
    assert nd.match_reference(n, [r]) is r
    assert nu._matched_refs(n, [r]) == [r]


def test_other_kickoff_or_contradicting_price_is_not_linked():
    nesine, keskin = KISALTMALAR[0]
    r = _keskin(*keskin)
    for n in (_nesine(*nesine, ko="2026-12-19T14:35:00+00:00"), _nesine(*nesine[:2], (4.98, 4.98, 1.25))):
        assert S._pair_bulten(r, [n]) is None and nd.match_reference(n, [r]) is None and nu._matched_refs(n, [r]) == []


@pytest.mark.parametrize("nesine, keskin", [
    (("Doncaster", "Bromley"), ("Chester FC", "Chorley")),
    (("Celta Vigo", "Eldense"), ("Celta Fortuna", "Eldense")),
    (("Yokohama FC", "V Varen"), ("Kawasaki Frontale", "V-Varen Nagasaki")),
])
def test_lookalike_fixture_is_not_linked(nesine, keskin):
    n, r = _nesine(*nesine, (2.0, 2.9, 2.9)), _keskin(*keskin, (3.0, 3.5, 2.4))
    assert S._pair_bulten(r, [n]) is None and nd.match_reference(n, [r]) is None


def test_clear_name_wins_and_two_abbreviations_stay_unlinked():
    nesine, keskin = KISALTMALAR[0]
    r, kisa = _keskin(*keskin), _nesine(*nesine)
    net = _nesine("Bayer Leverkusen", "Eintracht Frankfurt", nesine[2], code=2)
    assert S._pair_bulten(r, [kisa, net]) is net
    assert S._pair_bulten(r, [kisa, {**kisa, "code": 3}]) is None


def test_hourly_ledger_writes_nesine_row_for_abbreviated_match(tmp_path):
    from quantfoot.evaluation import ileri_kayit as IK

    nesine, keskin = KISALTMALAR[0]
    led = IK.Ledger(tmp_path)
    S.kaydet(led, {"references": [_keskin(*keskin)]}, NOW, [_nesine(*nesine)])
    [rec], [row] = led.read("tahminler"), led.read("nesine")
    assert row["id"] == rec["id"] and row["nesine_kod"] == 1 and row["oranlar"]["MS 1"] == 1.25
