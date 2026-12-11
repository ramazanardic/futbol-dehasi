"""Transfermarkt injuries through Firecrawl (scripts/sakat_cek.py) and their use in the daily research."""

from __future__ import annotations

import datetime as dt
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import sakat_cek as SC  # noqa: E402

from quantfoot.data import free_absences as FA  # noqa: E402

NOW = dt.datetime(2026, 12, 4, 6, 0, tzinfo=dt.timezone.utc)


def _league(code: str, fetched: dt.datetime, ok: bool = True) -> dict:
    return {"code": code, "ok": ok, "fetched_utc": fetched.isoformat(),
            "clubs": {"995": {"club_id": "995", "name": "FC Nantes", "league_code": code},
                      "969": {"club_id": "969", "name": "Montpellier HSC", "league_code": code}},
            "injuries": {"995": [{"name": "Tylel Tati", "pos": "Stoper", "reason": "Menisküs", "mv_eur": 12e6, "is_gk": False}]},
            "suspensions": {"969": [{"name": "X Y", "pos": "Santrafor", "reason": "Kırmızı kart", "until": "", "is_gk": False}]}}


def test_tm_cache_records_reads_fresh_files_only(tmp_path):
    (tmp_path / "FR2.json").write_text(json.dumps(_league("FR2", NOW - dt.timedelta(hours=3))), encoding="utf-8")
    (tmp_path / "FR1.json").write_text(json.dumps(_league("FR1", NOW - dt.timedelta(hours=60))), encoding="utf-8")
    (tmp_path / "IT1.json").write_text(json.dumps(_league("IT1", NOW, ok=False)), encoding="utf-8")
    recs = FA.tm_cache_records(tmp_path, now=NOW)
    assert set(recs) == {"FC Nantes", "Montpellier HSC"}
    nantes = recs["FC Nantes"]
    assert nantes["source"] == "transfermarkt" and nantes["injuries"][0]["name"] == "Tylel Tati"
    assert nantes["injuries"][0]["state"] == "out" and nantes["injuries"][0]["importance"] == "UNKNOWN"
    assert not nantes["gk1_out"] and not nantes["critical_absences"]  # no squad stats -> no critical flags
    assert recs["Montpellier HSC"]["suspensions"][0]["name"] == "X Y"
    merged = FA.merge_records(nantes)
    assert merged["injuries"][0]["name"] == "Tylel Tati"


def test_pick_leagues_bootstraps_and_filters_by_upcoming_clubs(tmp_path):
    (tmp_path / "FR2.json").write_text(json.dumps(_league("FR2", NOW)), encoding="utf-8")
    (tmp_path / "IT1.json").write_text(json.dumps(_league("IT1", NOW) | {"clubs": {"1": {"name": "AS Roma"}}}),
                                       encoding="utf-8")
    core = ("FR2", "IT1", "TR1")
    assert SC.pick_leagues({"Nantes"}, tmp_path, core) == ["FR2", "TR1"]  # TR1: never fetched
    assert SC.pick_leagues(set(), tmp_path, core) == ["TR1"]


def test_pick_leagues_skips_recently_fetched_leagues(tmp_path):
    (tmp_path / "FR2.json").write_text(json.dumps(_league("FR2", NOW - dt.timedelta(hours=2))), encoding="utf-8")
    (tmp_path / "FR1.json").write_text(json.dumps(_league("FR1", NOW - dt.timedelta(hours=20))), encoding="utf-8")
    (tmp_path / "L1.json").write_text(json.dumps(_league("L1", NOW - dt.timedelta(hours=2), ok=False)), encoding="utf-8")
    core = ("FR2", "FR1", "L1")
    # FR2 is fresh; FR1 is stale; L1 is fresh but did not parse, so it is fetched again.
    assert SC.pick_leagues({"Nantes"}, tmp_path, core, now=NOW) == ["FR1", "L1"]
    assert SC.pick_leagues({"Nantes"}, tmp_path, core, now=NOW, fresh_h=0) == ["FR2", "FR1", "L1"]


def test_upcoming_teams_uses_horizon(tmp_path):
    refs = {"references": [
        {"home": "Nantes", "away": "Montpellier", "kickoff_utc": (NOW + dt.timedelta(hours=10)).isoformat()},
        {"home": "Roma", "away": "Bologna", "kickoff_utc": (NOW + dt.timedelta(hours=80)).isoformat()},
        {"home": "Old", "away": "Game", "kickoff_utc": (NOW - dt.timedelta(hours=2)).isoformat()}]}
    f = tmp_path / "references.json"
    f.write_text(json.dumps(refs), encoding="utf-8")
    assert SC.upcoming_teams(f, now=NOW) == {"Nantes", "Montpellier"}


def test_scrape_sends_key_and_returns_html(monkeypatch):
    seen = {}

    class R:
        status_code = 200
        headers: dict = {}

        def raise_for_status(self):
            pass

        def json(self):
            return {"success": True, "data": {"rawHtml": "<html/>", "metadata": {"statusCode": 200, "creditsUsed": 5}}}

    def post(url, timeout, headers, json):  # noqa: A002
        seen.update(url=url, auth=headers["Authorization"], body=json)
        return R()

    monkeypatch.setattr(SC.requests, "post", post)
    html, credits = SC.scrape("https://www.transfermarkt.com.tr/x", "k")
    assert (html, credits) == ("<html/>", 5.0)
    assert seen["auth"] == "Bearer k" and seen["body"]["formats"] == ["rawHtml"]


def test_main_without_key_exits_2(monkeypatch):
    monkeypatch.delenv("FIRECRAWL_API_KEY", raising=False)
    monkeypatch.setattr(sys, "argv", ["sakat_cek.py"])
    assert SC.main() == 2


def test_scrape_waits_and_retries_on_rate_limit(monkeypatch):
    calls, waits = [], []

    class R:
        def __init__(self, code):
            self.status_code, self.headers = code, {"Retry-After": "7"}

        def raise_for_status(self):
            if self.status_code >= 400:
                raise SC.requests.HTTPError(str(self.status_code))

        def json(self):
            return {"success": True, "data": {"rawHtml": "ok", "metadata": {"statusCode": 200, "creditsUsed": 1}}}

    def post(url, timeout, headers, json):  # noqa: A002
        calls.append(1)
        return R(429 if len(calls) < 3 else 200)

    monkeypatch.setattr(SC.requests, "post", post)
    assert SC.scrape("u", "k", sleep=waits.append) == ("ok", 1.0)
    assert waits == [7.0, 7.0] and len(calls) == 3


def test_tm_match_accepts_prefixed_names_only_inside_the_match_league():
    from quantfoot.data.web_research import tm_match

    recs = {"AS Roma": {"league_code": "IT1"}, "Bologna FC": {"league_code": "IT1"},
            "Red Bull Salzburg": {"league_code": "A1"}, "Sporting CP": {"league_code": "PO1"},
            "SC Braga": {"league_code": "PO1"}, "FC Barcelona": {"league_code": "ES1"},
            "Espanyol Barcelona": {"league_code": "ES1"}}
    assert tm_match("Roma", "İtalya Serie A", recs) == "AS Roma"
    assert tm_match("Salzburg", "Avusturya Bundesliga", recs) == "Red Bull Salzburg"
    assert tm_match("Sporting Lizbon", "Portekiz Premier Lig", recs) == "Sporting CP"
    assert tm_match("Barcelona", "İspanya La Liga", recs) == "FC Barcelona"
    assert tm_match("Espanyol", "İspanya La Liga", recs) == "Espanyol Barcelona"
    assert tm_match("Roma", "Almanya Bundesliga", recs) is None  # other league: no loose match
    assert tm_match("Roma", None, recs) is None


def _squad(fetched: dt.datetime) -> dict:
    players = [{"name": "Tylel Tati", "pos": "Stoper", "is_gk": False, "apps": 14, "goals": 1, "assists": 0,
                "minutes": 1200, "min_pct": 92.0},
               {"name": "Anthony Lopes", "pos": "Kaleci", "is_gk": True, "apps": 15, "goals": 0, "assists": 0,
                "minutes": 1300, "min_pct": 100.0}]
    return {"club_id": "995", "ok": True, "num1_gk": "Anthony Lopes", "top_scorers": [], "top_assists": [],
            "players": players, "fetched_utc": fetched.isoformat()}


def test_tm_cache_records_marks_importance_from_fresh_squad_file(tmp_path):
    (tmp_path / "FR2.json").write_text(json.dumps(_league("FR2", NOW - dt.timedelta(hours=3))), encoding="utf-8")
    (tmp_path / "kadro").mkdir()
    sq = tmp_path / "kadro" / "995.json"
    sq.write_text(json.dumps(_squad(NOW - dt.timedelta(days=2))), encoding="utf-8")
    nantes = FA.tm_cache_records(tmp_path, now=NOW)["FC Nantes"]
    assert nantes["injuries"][0]["importance"] == "CORE"
    assert [a["name"] for a in nantes["critical_absences"]] == ["Tylel Tati"] and nantes["def_core_out"] == 1
    sq.write_text(json.dumps(_squad(NOW - dt.timedelta(days=30))), encoding="utf-8")  # too old -> ignored
    assert FA.tm_cache_records(tmp_path, now=NOW)["FC Nantes"]["injuries"][0]["importance"] == "UNKNOWN"


def test_squad_targets_only_soon_playing_clubs_with_absences_and_stale_squads(tmp_path):
    (tmp_path / "FR2.json").write_text(json.dumps(_league("FR2", NOW)), encoding="utf-8")
    teams = {"Nantes", "Montpellier"}
    assert SC.squad_targets(teams, tmp_path, now=NOW) == ["969", "995"]  # one absence each; id order
    assert SC.squad_targets({"Nantes"}, tmp_path, now=NOW) == ["995"]
    (tmp_path / "kadro").mkdir()
    (tmp_path / "kadro" / "995.json").write_text(json.dumps(_squad(NOW - dt.timedelta(days=1))), encoding="utf-8")
    assert SC.squad_targets(teams, tmp_path, now=NOW) == ["969"]


def test_squad_parser_ignores_nested_player_rows():
    from quantfoot.data.absences import parse_tm_squad_stats_html

    row = ("<tr><td>1</td><td><table class='inline-table'><tbody><tr><td><a href='/x/profil/spieler/1'>A B</a></td></tr>"
           "<tr><td>Kaleci</td></tr></tbody></table></td><td></td><td></td><td></td><td>10</td><td>0</td><td>0</td>"
           "<td>900'</td></tr>")
    sq = parse_tm_squad_stats_html(f"<table class='items'><tbody>{row}</tbody></table>", "1")
    assert [(p["name"], p["minutes"], p["is_gk"]) for p in sq["players"]] == [("A B", 900, True)]


def test_future_injury_snapshot_does_not_tag_absences(tmp_path):
    (tmp_path / "FR2.json").write_text(json.dumps(_league("FR2", NOW + dt.timedelta(minutes=1))), encoding="utf-8")
    assert FA.tm_cache_records(tmp_path, now=NOW) == {}
    assert SC.squad_targets({"Nantes"}, tmp_path, now=NOW) == []


def test_wrong_club_squad_is_not_used_and_naive_cache_clock_does_not_abort(tmp_path):
    (tmp_path / "FR2.json").write_text(json.dumps(_league("FR2", NOW)), encoding="utf-8")
    (tmp_path / "kadro").mkdir()
    path = tmp_path / "kadro" / "995.json"
    path.write_text(json.dumps({**_squad(NOW), "club_id": "1000"}), encoding="utf-8")
    assert FA.tm_cache_records(tmp_path, now=NOW)["FC Nantes"]["injuries"][0]["importance"] == "UNKNOWN"
    assert SC.squad_targets({"Nantes"}, tmp_path, now=NOW) == ["995"]
    path.write_text(json.dumps(_squad(NOW.replace(tzinfo=None))), encoding="utf-8")
    assert SC.squad_targets({"Nantes"}, tmp_path, now=NOW) == ["995"]


def test_out_of_credits_stops_after_the_first_request(tmp_path, monkeypatch, capsys):
    import requests

    calls = []

    def fake_fetch(code, key, get=None):
        calls.append(code)
        resp = requests.Response()
        resp.status_code = 402
        raise requests.HTTPError("402 Client Error: Payment Required", response=resp)

    monkeypatch.setenv("FIRECRAWL_API_KEY", "x")
    monkeypatch.setattr(SC, "OUT", tmp_path)
    monkeypatch.setattr(SC, "upcoming_teams", lambda: set())
    monkeypatch.setattr(SC, "fetch_league", fake_fetch)
    monkeypatch.setattr(sys, "argv", ["sakat_cek.py", "--lig", "TR1", "GB1", "ES1"])
    assert SC.main() == 0  # no credits is a warning, not a failed job (AGENTS.md fetches the pages instead)
    assert calls == ["TR1"]
    out = capsys.readouterr().out
    assert "402" in out and "::warning" in out and "::error" not in out


def test_page_names_cover_league_and_squad_pages():
    inj, sus = SC.league_urls("TR1")
    assert SC.page_name(inj) == "TR1_sakat" and SC.page_name(sus) == "TR1_ceza"
    assert SC.page_name(SC.squad_url("141")) == "kadro_141"


def test_saved_pages_import_without_an_api_key(tmp_path, monkeypatch):
    pages = tmp_path / "pages"
    pages.mkdir()
    (pages / "TR1_sakat.json").write_text(json.dumps({"rawHtml": "<html>sakat</html>"}), encoding="utf-8")
    (pages / "TR1_ceza.html").write_text("<html>ceza</html>", encoding="utf-8")
    seen = []

    def inj(html, code):
        seen.append(html)
        return {"1": {"name": "Galatasaray SK"}}, {"1": [{"name": "X", "is_gk": False}]}

    def sus(html, code):
        seen.append(html)
        return {}, {}

    monkeypatch.delenv("FIRECRAWL_API_KEY", raising=False)
    monkeypatch.setattr(SC, "OUT", tmp_path / "out")
    monkeypatch.setattr(SC, "upcoming_teams", lambda: set())
    monkeypatch.setattr(SC, "parse_tm_injuries_html", inj)
    monkeypatch.setattr(SC, "parse_tm_suspensions_html", sus)
    monkeypatch.setattr(SC, "pick_leagues", lambda teams: ["TR1", "GB1"])  # GB1 not saved -> skipped
    monkeypatch.setattr(sys, "argv", ["sakat_cek.py", "--html-dir", str(pages), "--kadro-limit", "0"])
    assert SC.main() == 0
    assert seen == ["<html>sakat</html>", "<html>ceza</html>"]
    out = json.loads((tmp_path / "out" / "TR1.json").read_text(encoding="utf-8"))
    assert out["ok"] and out["injuries"]["1"][0]["name"] == "X"
    assert not (tmp_path / "out" / "GB1.json").exists()


def test_old_file_keeps_injuries_but_drops_suspensions_and_reports_its_age(tmp_path):
    (tmp_path / "FR2.json").write_text(json.dumps(_league("FR2", NOW - dt.timedelta(hours=60))), encoding="utf-8")
    assert FA.tm_cache_records(tmp_path, now=NOW) == {}  # default 36 h: unchanged for the research veto path
    recs = FA.tm_cache_records(tmp_path, now=NOW, max_age_h=168, susp_max_age_h=36)
    assert recs["FC Nantes"]["injuries"][0]["name"] == "Tylel Tati"
    assert recs["Montpellier HSC"]["suspensions"] == [] and recs["Montpellier HSC"]["ceza_eski"]
    assert recs["FC Nantes"]["kayit_saat"] == 60.0
    fresh = tmp_path / "fresh"
    fresh.mkdir()
    (fresh / "FR2.json").write_text(json.dumps(_league("FR2", NOW - dt.timedelta(hours=3))), encoding="utf-8")
    recs = FA.tm_cache_records(fresh, now=NOW, max_age_h=168, susp_max_age_h=36)
    assert recs["Montpellier HSC"]["suspensions"][0]["name"] == "X Y" and not recs["Montpellier HSC"]["ceza_eski"]


def test_report_line_names_the_age_of_an_old_record():
    import gunun_maclari as G

    assert G._kayit_yasi({"kayit_saat": 20.0}) == ""
    assert G._kayit_yasi({"kayit_saat": 40.0, "ceza_eski": True}) == ", 40 saat önce alındı, cezalılar eski olduğu için yok"
    assert G._kayit_yasi({"kayit_saat": 72.0}) == ", 3 gün önce alındı"
    assert G.build_parser().parse_args([]).sakat_saat == 168.0
