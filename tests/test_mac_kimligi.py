"""Aynı maçın farklı yazımları tek maç sayılır; benzer adlı farklı maçlar asla birleşmez."""
import datetime as dt

import pytest

from quantfoot.data.fixture_identity import same_fixture_names
from quantfoot.data.verified_results import match_by_name
from quantfoot.evaluation import ileri_kayit as IK

KO = dt.datetime(2026, 12, 19, 13, tzinfo=dt.timezone.utc)
X = [2.0, 3.5, 4.0]


@pytest.mark.parametrize("a, b", [
    (("Istanbul Basaksehir", "Erzurum FK"), ("Rams Başakşehir FK", "Erzurumspor FK")),
    (("Vanspor FK", "Esenler Erokspor"), ("Van Büyüksehir Belediyespor", "Esenler Erokspor")),
])
def test_one_certain_side_is_enough(a, b):
    assert same_fixture_names(*a, *b)


def test_two_uncertain_sides_need_matching_prices():
    a, b = ("SEF Torres Sassari", "Vis Pesaro 1898"), ("S.E.F. Torres 1903", "Vis Pesaro")
    assert not same_fixture_names(*a, *b)
    assert same_fixture_names(*a, *b, X, [2.01, 3.5, 3.98])
    assert not same_fixture_names(*a, *b, X, [2.4, 3.4, 3.0])


@pytest.mark.parametrize("a, b", [
    (("Al-Riffa", "Al-Muharraq"), ("East Riffa", "Al Khalidiyah")),
    (("Al Riyadh Saudi Club", "Al Hilal Saudi Club"), ("Al Ittihad Saudi Club", "Al Shabab Saudi Club")),
    (("Doncaster", "Bromley"), ("Chester FC", "Chorley")),
    (("Farnham Town", "Dagenham and Redbridge FC"), ("Fakenham Town", "Redbridge")),
])
def test_lookalike_fixtures_stay_apart(a, b):
    assert not same_fixture_names(*a, *b)


def test_audited_aliases_join_without_merging_reserves():
    assert same_fixture_names("Inter Milan", "Lazio", "Inter Milano", "Lazio Rome", X, X)
    assert same_fixture_names("Sporting CP", "Estoril-Praia", "Sporting Lisbon", "Estoril", X, X)
    assert not same_fixture_names("Sporting CP", "Estoril", "Sporting CP B", "Estoril", X, X)
    assert not same_fixture_names("Sporting CP", "Estoril", "Sporting Gijon", "Estoril", X, X)


def test_contradicting_price_vetoes_same_names():
    assert not same_fixture_names("Arsenal", "Everton", "Arsenal", "Everton", [1.2, 7, 15], [4, 3.5, 1.9])


def _index(*pairs, stamp=KO):
    return {(stamp, p): {"ft": [1, 0], "livescore_event": str(i), "kaynak_takimlar": {"home": p[0], "away": p[1]}}
            for i, p in enumerate(pairs)}


def test_result_by_name_requires_time_and_a_single_candidate():
    fixture = {"home": "Hassania Agadir", "away": "CODM de Meknes"}
    pair = ("Hassania Agadir", "COD Meknes")
    got = match_by_name(fixture, KO, _index(pair, ("Al-Riffa", "Manama")))
    assert got["livescore_event"] == "0" and got["eslesme"] == "ad_benzerligi"
    assert match_by_name(fixture, KO, _index(pair, stamp=KO + dt.timedelta(minutes=5))) is None
    assert match_by_name(fixture, KO, _index(pair, ("Hassania Agadir", "COD Meknès"))) is None


def _ledger(tmp_path, *names, x12=X, events=()):
    led = IK.Ledger(tmp_path)
    rows = [{"id": str(i), "home": h, "away": a, "kickoff_utc": IK.iso(KO), "x12": x12,
             "kayit_utc": IK.iso(KO - dt.timedelta(hours=5 - i))} for i, (h, a) in enumerate(names)]
    led.append("tahminler", rows)
    led.append("sonuclar", [{"id": i, "kickoff_utc": IK.iso(KO), field: event, "ft": [1, 0]}
                            for i, field, event in events])
    return led


NAMES = [("SS Monopoli", "AZ Picerno"), ("S.S. Monopoli 1966", "AZ Picerno ASD")]


def test_ledger_counts_respelled_fixture_once(tmp_path):
    led = _ledger(tmp_path, *NAMES)
    assert led.nesine_identities()[1] == {"1": "0"}
    assert len({r["id"] for r in led.read_canonical("tahminler")[0]}) == 1


def test_ledger_merges_unknown_spelling_with_same_minute_team_and_price(tmp_path):
    names = [("Hatta SC", "Dubai United FC"), ("Hatta", "United FC")]
    assert _ledger(tmp_path / "a", *names).nesine_identities()[1] == {"1": "0"}
    led = _ledger(tmp_path / "b", names[0])
    led.append("tahminler", [{"id": "1", "home": "Hatta", "away": "United FC", "kickoff_utc": IK.iso(KO),
                              "x12": [X[2], X[1], X[0]], "kayit_utc": IK.iso(KO - dt.timedelta(hours=4))}])
    assert led.nesine_identities()[1] == {}  # fiyat tutmuyor


def _saati_degisen(tmp_path, *sonuclar):
    led = IK.Ledger(tmp_path)
    led.append("tahminler", [
        {"id": mid, "home": "Durban City", "away": "Al Ahly Tripoli", "kickoff_utc": IK.iso(ko), "x12": X,
         "kayit_utc": IK.iso(KO - dt.timedelta(hours=h))}
        for mid, ko, h in (("eski", KO, 9), ("yeni", KO + dt.timedelta(hours=3), 5))])
    led.append("sonuclar", [{"id": mid, "kickoff_utc": IK.iso(KO), "ft": [1, 0]} for mid in sonuclar])
    return led


def test_moved_kickoff_keeps_one_fixture(tmp_path):
    led = _saati_degisen(tmp_path / "a")
    assert led.nesine_identities()[1] == {"eski": "yeni"}  # son kaydedilen saat
    assert [r["id"] for r in led.read_canonical("tahminler")[0]] == ["yeni"]
    assert _saati_degisen(tmp_path / "b", "eski").nesine_identities()[1] == {"yeni": "eski"}  # sonucu olan
    assert _saati_degisen(tmp_path / "c", "eski", "yeni").nesine_identities()[1] == {}


def test_masr_is_zed_not_el_masry():
    from quantfoot.data.fixture_identity import fixture_similarity

    assert fixture_similarity("FC Masr", "ZED FC") >= 0.95
    assert fixture_similarity("El Masry", "ZED FC") < 0.8


def test_different_provider_events_are_never_merged(tmp_path):
    led = _ledger(tmp_path, *NAMES, events=[("0", "espn_event", "7"), ("1", "espn_event", "8")])
    assert led.nesine_identities()[1] == {}
