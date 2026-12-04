"""Settlement must agree with pricing: every priced selection settles to exactly win or lose."""

import pytest

from quantfoot.evaluation.settlement import settle_selection
from quantfoot.markets.goal_markets import price_goal_markets
from quantfoot.markets.omni_markets import compute_omni_markets


@pytest.mark.parametrize(
    "sel,ht,ft,expected",
    [
        ("MS 1", (0, 0), (2, 1), True),
        ("İY/MS 0/1", (0, 0), (2, 1), True),
        ("İY/MS 2/1", (0, 1), (1, 1), False),
        ("2.5 Üst & KG Var", (1, 0), (2, 1), True),
        ("Ev İki Yarıda Gol", (1, 1), (2, 1), True),
        ("Ev İki Yarıda Gol", (2, 0), (2, 1), False),
        ("6+ Gol", (2, 2), (4, 2), True),
        ("İY 1.5 Üst", (1, 0), (3, 0), False),
        ("Dep Gol Yemeden Kazanır", (0, 0), (0, 2), True),
        ("Bilinmeyen Pazar", (0, 0), (0, 0), None),
    ],
)
def test_settle_examples(sel, ht, ft, expected):
    assert settle_selection(sel, ht, ft) is expected


def test_every_priced_market_settles():
    names = [n for fam in price_goal_markets(compute_omni_markets(1.5, 1.2).joint).values() for n in fam if "Diğer" not in n]
    for n in names:
        assert settle_selection(n, (1, 0), (2, 1)) in (True, False), n


def test_halftime_cannot_exceed_fulltime():
    with pytest.raises(ValueError):
        settle_selection("MS 1", (2, 0), (1, 0))


def test_first_goal_settles_when_the_scores_decide_it():
    from quantfoot.evaluation.settlement import settle_selection

    assert settle_selection("İlk Gol Ev", (1, 0), (2, 1)) is True  # only the home side scored before half time
    assert settle_selection("İlk Gol Dep", (0, 0), (0, 2)) is True
    assert settle_selection("İlk Gol Yok", (0, 0), (0, 0)) is True
    assert settle_selection("İlk Gol Ev", (1, 1), (1, 1)) is None  # both scored in the same half: order unknown


def test_corner_and_card_settle_only_with_stats():
    from quantfoot.evaluation.settlement import is_known_selection, settle_selection

    # without stats the market is known but the result is unknown (never invent 0)
    assert is_known_selection("Korner 11.5 Alt")
    assert is_known_selection("Kart 3.5 Üst")
    assert is_known_selection("DEĞİL(Korner 8.5 Üst)")
    assert settle_selection("Korner 11.5 Alt", (0, 0), (1, 0)) is None
    assert settle_selection("Kart 3.5 Üst", (1, 0), (2, 1)) is None

    # 12 corners, 11.5 Alt loses, 8.5 Üst wins
    stats = {"corners": [7, 5], "yellows": [2, 1], "reds": [0, 0]}
    assert settle_selection("Korner 11.5 Alt", (0, 0), (1, 0), stats=stats) is False
    assert settle_selection("Korner 8.5 Üst", (0, 0), (1, 0), stats=stats) is True
    assert settle_selection("Korner 1", (0, 0), (1, 0), stats=stats) is True  # ev 7-5, en çok ev
    assert settle_selection("Ev Korner 6.5 Üst", (0, 0), (1, 0), stats=stats) is True
    assert settle_selection("Korner Tek", (0, 0), (1, 0), stats=stats) is False  # 12 even
    assert settle_selection("DEĞİL(Korner 11.5 Alt)", (0, 0), (1, 0), stats=stats) is True

    assert settle_selection("Kart 3.5 Üst", (1, 0), (2, 1), stats=stats) is False  # 3 cards
    assert settle_selection("Kart 2.5 Üst", (1, 0), (2, 1), stats=stats) is True
    assert settle_selection("Kırmızı Kart Yok", (1, 0), (2, 1), stats=stats) is True
    # 3 yellow * 10 = 30 points
    assert settle_selection("Kart Puanı 25.5 Alt", (1, 0), (2, 1), stats=stats) is False
    assert settle_selection("Kart Puanı 35.5 Alt", (1, 0), (2, 1), stats=stats) is True

    # first-half corners only when provided; first-corner side stays unknown
    assert settle_selection("İY Korner 4.5 Üst", (0, 0), (1, 0), stats=stats) is None
    assert settle_selection("İY Korner 4.5 Üst", (0, 0), (1, 0), stats={**stats, "corners_ht": [3, 2]}) is True
    assert settle_selection("İlk Korner Ev", (0, 0), (1, 0), stats=stats) is None
    assert settle_selection("İlk Korner Yok", (0, 0), (0, 0), stats={"corners": [0, 0]}) is True


def test_parse_espn_boxscore_and_merge():
    from quantfoot.evaluation.settlement import merge_stats, parse_espn_boxscore

    payload = {"boxscore": {"teams": [
        {"homeAway": "home", "statistics": [
            {"name": "wonCorners", "displayValue": "9"},
            {"name": "yellowCards", "displayValue": "1"},
            {"name": "redCards", "displayValue": "0"},
        ]},
        {"homeAway": "away", "statistics": [
            {"name": "wonCorners", "displayValue": "3"},
            {"name": "yellowCards", "displayValue": "2"},
            {"name": "redCards", "displayValue": "0"},
        ]},
    ]}}
    st = parse_espn_boxscore(payload)
    assert st["corners"] == [9, 3] and st["yellows"] == [1, 2] and st["reds"] == [0, 0]
    assert st["stats_source"] == "espn"
    rec = {"completed": True, "ht": [1, 0], "ft90": [2, 1]}
    merge_stats(rec, st)
    assert rec["corners"] == [9, 3] and rec["ht"] == [1, 0]
    merge_stats(rec, {"corners": [99, 99], "stats_source": "other"})
    assert rec["corners"] == [9, 3] and rec["stats_source"] == "espn"  # do not overwrite existing stats


def test_football_data_stats_unique_match(tmp_path):
    from quantfoot.evaluation.settlement import enrich_results_stats, football_data_stats

    csv = tmp_path / "E0.csv"
    csv.write_text(
        "Div,Date,HomeTeam,AwayTeam,FTHG,FTAG,HC,AC,HY,AY,HR,AR\n"
        "E0,21/08/2026,Arsenal,Coventry,3,0,8,2,1,1,0,0\n"
        "E0,21/08/2026,Other,Side,1,1,3,3,0,0,0,0\n",
        encoding="utf-8",
    )
    st = football_data_stats("Arsenal", "Coventry", "2026-08-21", data_dir=tmp_path)
    assert [st[k] for k in ("corners", "yellows", "reds", "stats_source", "ft90")] == [[8, 2], [1, 1], [0, 0], "football-data", (3, 0)]
    assert football_data_stats("Arsenal", "Nobody", "2026-08-21", data_dir=tmp_path) is None
    recs = {7: {"completed": True, "ht": [1, 0], "ft90": [3, 0]}}
    n = enrich_results_stats(
        recs,
        [{"code": 7, "home": "Arsenal", "away": "Coventry", "date": "2026-08-21"}],
        fetch_espn=lambda eid: (_ for _ in ()).throw(RuntimeError("no network")),
        fd_lookup=lambda h, a, d: football_data_stats(h, a, d, data_dir=tmp_path),
    )
    assert n == 1 and recs[7]["corners"] == [8, 2]
    from quantfoot.evaluation.settlement import settle_selection
    assert settle_selection("Korner 8.5 Üst", (1, 0), (3, 0), stats=recs[7]) is True
    assert settle_selection("Korner 11.5 Alt", (1, 0), (3, 0), stats=recs[7]) is True


def test_grade_uses_fotmob_corner_stats():
    from quantfoot.evaluation.leg_grading import grade

    leg = {"name": "Korner 11.5 Alt", "market": "Korner", "sel": "11,5 Alt"}
    unfinished = {"state": "canlı", "ht": [0, 0], "ft": [1, 0], "corners": [8, 1]}
    assert grade(leg, unfinished) is None
    done = {"state": "bitti", "status": "FT", "ht": [0, 0], "ft": [1, 0], "corners": [8, 1]}
    assert grade(leg, done) is True
    assert grade({"name": "Korner 8.5 Üst"}, done) is True
    assert grade({"name": "Korner 11.5 Alt"}, {"state": "bitti", "status": "FT", "ht": [0, 0], "ft": [1, 0]}) is None


def test_gun_degerlendirme_settles_corners_when_stats_present():
    import importlib.util
    import sys
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(root / "scripts"))
    path = root / "scripts" / "gun_degerlendirme.py"
    spec = importlib.util.spec_from_file_location("gun_degerlendirme_settle", path)
    G = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(G)
    res = {"completed": True, "ht": [0, 0], "ft90": [1, 0], "corners": [8, 1]}
    assert G._settle("Korner 11.5 Alt", res) is True
    assert G._settle("Korner 8.5 Üst", res) is True
    assert G._settle("Korner 11.5 Alt", {"completed": True, "ht": [0, 0], "ft90": [1, 0]}) is None
    assert G.row_name({"secim_adi": ""}, "pazar", "secim", None, {("Korner", "11,5 Alt"): "x"}) is None
    assert G.is_known_selection("Korner 11.5 Alt")
    assert G.row_name({"secim_adi": "", "secim": "Korner 11.5 Alt", "pazar": ""}, "pazar", "secim", None) == "Korner 11.5 Alt"


def test_missing_red_card_counts_do_not_become_zero(tmp_path):
    from quantfoot.evaluation.settlement import football_data_stats

    (tmp_path / "E0.csv").write_text(
        "Date,HomeTeam,AwayTeam,HC,AC,HY,AY,HR,AR\n21/08/2026,Arsenal,Coventry,8,2,1,1,,0\n",
        encoding="utf-8",
    )
    rec = football_data_stats("Arsenal", "Coventry", "2026-08-21", data_dir=tmp_path)
    assert rec["corners"] == [8, 2]
    assert "reds" not in rec


def test_extra_time_total_corners_do_not_settle_regulation_market():
    import gun_degerlendirme as G

    result = {"completed": True, "status": "UZT", "ht": [0, 0], "ft90": [1, 1], "corners": [8, 4]}
    assert G._settle("Korner 11.5 Üst", result) is None
    assert G._settle("MS 0", result) is True
    assert G._settle("Korner 11.5 Üst", {**result, "stats_regulation": True}) is True
