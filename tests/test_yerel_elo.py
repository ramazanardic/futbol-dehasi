"""Yerel Elo'nun ESPN sonuçlarıyla ilerletilmesi ve Club Elo'ya erişilemezken hızlı vazgeçme."""

import datetime as dt
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import elo_yerel_guncelle as Y  # noqa: E402

from quantfoot.data.elo_context import _canonical_club_key, advance_local_elo  # noqa: E402


def _row(d, h, a, hg, ag, durum="FT", comp="espn/eng.1"):
    return {"tarih": d, "yarisma": comp, "ev": h, "dep": a, "hg": hg, "ag": ag, "durum": durum}


def _payload():
    a, b = _canonical_club_key("Arsenal"), _canonical_club_key("Chelsea")
    return {"through_date": "2026-11-28", "matches_processed": 10, "ratings": {a: 1700.0, b: 1650.0}}, a, b


def test_advance_applies_only_new_finished_matches_between_rated_clubs():
    p, a, b = _payload()
    n = advance_local_elo(p, [
        _row("2026-11-28", "Arsenal", "Chelsea", 0, 3),        # through_date'te: zaten arşivde
        _row("2026-11-30", "Arsenal", "Chelsea", 0, 3, "AET"),  # uzatma: arşiv kuralıyla atlanır
        _row("2026-11-30", "Arsenal", "Unknown Town FC", 0, 5),  # puansız rakip: atlanır
        _row("2026-11-30", "Chelsea", "Arsenal", 2, 0),          # uygulanır
    ])
    assert n == 1 and p["matches_processed"] == 11
    assert p["ratings"][b] > 1650.0 and p["ratings"][a] < 1700.0
    assert abs(p["ratings"][a] + p["ratings"][b] - 3350.0) < 0.2  # Elo toplamı korunur
    assert "unknown town fc" not in p["ratings"]


def test_daily_update_stops_at_the_first_unread_day(tmp_path):
    p, a, b = _payload()
    path = tmp_path / "elo.json"
    path.write_text(json.dumps(p), encoding="utf-8")
    game = {"d": "2026-11-29", "l": "23", "s": "2026-27-english-premier-league", "h": "Arsenal", "a": "Chelsea",
            "hg": 2, "ag": 0, "st": "FT"}
    days = {dt.date(2026, 11, 29): [game], dt.date(2026, 11, 30): None, dt.date(2026, 12, 1): []}
    out = Y.run(path, today=dt.date(2026, 12, 2), get_day=days.get)
    saved = json.loads(path.read_text(encoding="utf-8"))
    assert out == {"through_date": "2026-11-29", "days_read": 1, "applied": 1, "stopped_at": "2026-11-30"}
    assert saved["through_date"] == "2026-11-29" and saved["ratings"][a] > 1700.0
    # ertesi gün okunabilirse 30 Kasım'dan devam eder, 29 Kasım maçı ikinci kez uygulanmaz
    days[dt.date(2026, 11, 30)] = [game]
    out = Y.run(path, today=dt.date(2026, 12, 2), get_day=days.get)
    assert out["through_date"] == "2026-12-01" and out["applied"] == 0


def test_due_days_waits_until_the_espn_day_is_over():
    # ESPN günü ABD saatiyle; 12 Ara 02:00 UTC'de 11 Ara'nın akşam maçları sürüyor: o gün henüz okunmaz.
    early = dt.datetime(2026, 12, 12, 2, 0, tzinfo=dt.timezone.utc)
    assert Y.due_days("2026-12-09", early) == [dt.date(2026, 12, 10)]
    late = dt.datetime(2026, 12, 12, 10, 0, tzinfo=dt.timezone.utc)
    assert Y.due_days("2026-12-09", late) == [dt.date(2026, 12, 10), dt.date(2026, 12, 11)]
    assert Y.due_days("2026-12-11", early) == []


def test_due_days_is_capped_and_ends_yesterday():
    assert Y.due_days("2026-11-28", dt.date(2026, 12, 1)) == [dt.date(2026, 11, 29), dt.date(2026, 11, 30)]
    assert len(Y.due_days("2020-01-01", dt.date(2026, 12, 1), max_days=5)) == 5


def test_shipped_local_elo_is_carried_forward_from_its_archive_end():
    d = json.loads((ROOT / "data" / "clubelo_fallback.json").read_text(encoding="utf-8"))
    assert d.get("through_date") and len(d["ratings"]) > 3000


@pytest.mark.parametrize("a,b", [
    ("1. FC Köln", "FC Cologne"), ("1. FSV Mainz 05", "Mainz"), ("CR Flamengo", "Flamengo"),
    ("SE Palmeiras", "Palmeiras"), ("UANL Tigres", "Tigres UANL"), ("Sporting Clube de Portugal", "Sporting CP"),
    ("F.C. København", "FC Copenhagen"), ("Rapid Vienna", "SK Rapid Wien"), ("Union St.-Gilloise", "Union SG"),
])
def test_same_club_under_two_archive_names_shares_one_rating(a, b):
    assert _canonical_club_key(a) == _canonical_club_key(b)


def test_different_clubs_with_shared_words_stay_apart():
    assert _canonical_club_key("Racing Club") != _canonical_club_key("Racing (Montevideo)")
    assert _canonical_club_key("Santos") != _canonical_club_key("Santos Laguna")
    assert _canonical_club_key("Universitatea Craiova") != _canonical_club_key("FCU 1948 Craiova")


def test_adas_kulupler_ulkeye_gore_ayrilir():
    from quantfoot.data.elo_context import _adaslari_ayir, adas_haritasi, resolve_clubelo_rating

    def lig(comp, *takim):
        return [(f"2025-{1 + i // 28:02d}-{1 + i % 28:02d}", comp, takim[i % 2], takim[1 - i % 2], 1, 0) for i in range(30)]

    rows = (lig("espn/eng.1", "liverpool", "everton") + lig("odc/uruguay", "liverpool", "nacional")
            + lig("espn/chi.1", "everton", "colo colo") + [("2025-03-01", "espn/uefa.champions", "liverpool", "porto", 2, 0),
            ("2025-03-02", "espn/conmebol.libertadores", "liverpool", "nacional", 0, 1),
            ("2025-03-03", "espn/club.friendly", "liverpool", "colo colo", 0, 1)])
    adas = adas_haritasi(rows)
    assert adas["liverpool"] == {"eng": "liverpool", "uru": "liverpool (uru)"}
    assert adas["everton"] == {"chi": "everton (chi)", "eng": "everton"} and "nacional" not in adas
    son = {(c, h) for _, c, h, *_ in _adaslari_ayir(rows, adas)}
    assert ("espn/uefa.champions", "liverpool") in son and ("espn/conmebol.libertadores", "liverpool (uru)") in son
    assert not any(c == "espn/club.friendly" for c, _ in son)  # hangi Liverpool belli değil
    puan = {"liverpool": 2030.0, "liverpool (uru)": 1650.0}
    assert resolve_clubelo_rating("Liverpool", puan, "URU_1_primera") == 1650.0
    assert resolve_clubelo_rating("Liverpool", puan, "ENG_1_premier-league") == resolve_clubelo_rating("Liverpool", puan) == 2030.0


def test_uefa_katsayisi_yalniz_uefa_kulup_kupalarinda():
    from quantfoot.data.elo_context import _UEFA_KULUP

    assert all(_UEFA_KULUP.search(c) for c in ("espn/uefa.champions", "espn/uefa.europa.conf", "odc/uefa-cl", "champions-league/el"))
    assert not any(_UEFA_KULUP.search(c) for c in ("wiki/venezuela", "espn/caf.champions", "espn/uefa.nations", "odc/venezuela"))


@pytest.mark.parametrize("kod,ulke", [("espn/eng.1", "eng"), ("wiki/turkiye2", "tur"), ("world/africa/kenya/ke1", "ken"),
                                      ("fc/italy3a", "ita"), ("odc/benin", "benin"), ("BRA_1_serie-a", "bra"),
                                      ("espn/uefa.champions", None), ("odc/copa-lib", None), ("espn/club.friendly", None)])
def test_yarisma_ulkesi(kod, ulke):
    from quantfoot.data.ulke import yarisma_ulkesi

    assert yarisma_ulkesi(kod) == ulke


@pytest.mark.parametrize("lig,ulke", [("Güney Kore K-Lig 1, Düş./Yük.", "kor"), ("K. Rika Prmr Division, Apertura", "crc"),
                                      ("BAE - Arap Körfez Ligi", "uae"), ("Uganda Premier Ligi", "uga"),
                                      ("UEFA Konferans Ligi", None), ("Uluslararası Hazırlık Maçları", None)])
def test_nesine_ulkesi(lig, ulke):
    from quantfoot.data.ulke import nesine_ulkesi

    assert nesine_ulkesi(lig) == ulke


def test_same_club_aliases_point_at_final_keys():
    from quantfoot.data.elo_context import _SAME_CLUB_ALIASES, _strip_affixes

    for alias, target in _SAME_CLUB_ALIASES.items():
        assert _strip_affixes(alias) == alias  # anahtar ekleri atılmış haliyle yazılır
        assert target not in _SAME_CLUB_ALIASES  # zincir yok: hedef bir kez çözülür


def test_archive_build_counts_a_match_once_across_sources(tmp_path):
    import csv
    import gzip

    from quantfoot.data.elo_context import build_local_elo_from_archive

    cols = ["tarih", "sezon", "yarisma", "tur", "ev", "dep", "hg", "ag", "iy_ev", "iy_dep", "durum", "ham_skor", "kaynak"]
    rows = []
    for i in range(12):
        d = (dt.date(2024, 8, 1) + dt.timedelta(days=7 * i)).isoformat()
        nxt = (dt.date(2024, 8, 2) + dt.timedelta(days=7 * i)).isoformat()
        h, a = ("1. FC Köln", "SC Freiburg") if i % 2 == 0 else ("SC Freiburg", "1. FC Köln")
        rows.append({"tarih": d, "yarisma": "germany/1-bundesliga", "ev": h, "dep": a, "hg": 2, "ag": 1,
                     "durum": "FT", "kaynak": "openfootball"})
        # aynı maç ESPN'de UTC tarihiyle (ertesi gün) ve başka adla
        rows.append({"tarih": nxt, "yarisma": "espn/ger.1", "ev": h.replace("1. FC Köln", "FC Cologne"),
                     "dep": a.replace("1. FC Köln", "FC Cologne"), "hg": 2, "ag": 1, "durum": "FT", "kaynak": "espn"})
    # aynı iki kulüp üç gün sonra kupada yeniden: ayrı maç, sayılır
    rows.append({"tarih": "2024-10-20", "yarisma": "germany/cup", "ev": "SC Freiburg", "dep": "1. FC Köln", "hg": 0,
                 "ag": 1, "durum": "FT", "kaynak": "openfootball"})
    arch = tmp_path / "maclar.csv.gz"
    with gzip.open(arch, "wt", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, cols)
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in cols})
    out = tmp_path / "elo.json"
    ratings = build_local_elo_from_archive(arch, since_date="2024-01-01", min_matches=12, output_path=out)
    payload = json.loads(out.read_text(encoding="utf-8"))
    assert payload["matches_processed"] == 13
    assert set(ratings) == {_canonical_club_key("FC Cologne"), _canonical_club_key("SC Freiburg")}


def test_archive_build_uses_full_history_by_default(tmp_path):
    import csv
    import gzip

    from quantfoot.data.elo_context import build_local_elo_from_archive

    cols = ["tarih", "sezon", "yarisma", "tur", "ev", "dep", "hg", "ag", "iy_ev", "iy_dep", "durum", "ham_skor", "kaynak"]
    arch = tmp_path / "maclar.csv.gz"
    with gzip.open(arch, "wt", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, cols)
        w.writeheader()
        for i in range(12):  # 2021'de oynanan maçlar da hesaba girer
            d = (dt.date(2021, 8, 1) + dt.timedelta(days=7 * i)).isoformat()
            w.writerow({c: "" for c in cols} | {"tarih": d, "yarisma": "germany/1-bundesliga", "ev": "SC Freiburg",
                                                "dep": "1. FC Köln", "hg": 3, "ag": 0, "durum": "FT",
                                                "kaynak": "openfootball"})
    out = tmp_path / "elo.json"
    ratings = build_local_elo_from_archive(arch, output_path=out)
    payload = json.loads(out.read_text(encoding="utf-8"))
    assert payload["since_date"] == "2021-08-01"
    assert payload["matches_processed"] == 12
    assert ratings[_canonical_club_key("SC Freiburg")] > 1600 > 1400 > ratings[_canonical_club_key("1. FC Köln")]
    # açık bir başlangıç tarihi hâlâ eski maçları dışarıda bırakır
    assert build_local_elo_from_archive(arch, since_date="2023-07-01") == {}
