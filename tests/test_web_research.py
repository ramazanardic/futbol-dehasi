"""web_research: ağ çağrısı yok (sahte oturum / enjekte havuz). Önbellek, zaman aşımı kaydı, robots, bilinmiyor işareti,
kalkanın bayrağa bağlılığı ve ESPN kaydının üzerine yazılmaması."""

from __future__ import annotations

import time

import pytest
import requests

from quantfoot.data import free_absences as FA
from quantfoot.data import recent_form as RF
from quantfoot.data import web_research as W


class _Resp:
    def __init__(self, status=200, payload=None, text=""):
        self.status_code, self._p, self.text = status, payload, text

    def json(self):
        return self._p


class _Sess:
    def __init__(self, plan):
        self.plan, self.calls, self.headers = plan, [], {}

    def get(self, url, params=None, timeout=None):
        self.calls.append((url, params, timeout))
        r = self.plan(url) if callable(self.plan) else self.plan
        if isinstance(r, Exception):
            raise r
        return r


def _http(tmp_path, plan, **kw):
    return W.Http(cache_dir=tmp_path, session=_Sess(plan), min_gap=0, **kw)


def test_http_cache_hit_skips_network_and_logs(tmp_path):
    h = _http(tmp_path, _Resp(payload={"a": 1}))
    assert h.get("T", "https://x.test/a", ttl=100) == {"a": 1}
    assert h.get("T", "https://x.test/a", ttl=100) == {"a": 1}
    assert len(h.s.calls) == 1
    assert [x["onbellek"] for x in h.log] == [False, True]
    assert all(x["zaman"] and x["kaynak"] == "T" for x in h.log)
    assert h.s.calls[0][2] == W.TIMEOUT_S  # zaman aşımı her istekte verilir


def test_http_timeout_returns_none_and_is_logged(tmp_path):
    h = _http(tmp_path, requests.Timeout())
    assert h.get("T", "https://x.test/b") is None
    assert h.log[0]["ok"] is False and h.log[0]["hata"] == "Timeout"


def test_http_stale_copy_used_when_source_down(tmp_path):
    ok = _http(tmp_path, _Resp(payload={"v": 1}))
    ok.get("T", "https://x.test/c", ttl=0)
    down = _http(tmp_path, requests.ConnectionError())
    assert down.get("T", "https://x.test/c", ttl=0) == {"v": 1}
    assert down.log[0]["eski"] is True  # eski kopya etiketli


def test_http_respects_robots(tmp_path):
    def plan(url):
        return _Resp(text="User-agent: *\nDisallow: /w/") if url.endswith("robots.txt") else _Resp(payload={"x": 1})

    h = _http(tmp_path, plan)
    assert h.get("W", "https://wiki.test/w/api.php", check_robots=True) is None
    assert h.log[-1]["hata"] == "robots.txt yasak"
    assert h.get("W", "https://wiki.test/wiki/Page", check_robots=True) == {"x": 1}


def test_candidate_filter():
    base = {"status": "fiyatlandı", "price_tier": "keskin", "selections": [{"fair_prob": 0.72, "odds": 1.4}]}
    assert W.is_candidate(base)
    assert not W.is_candidate({**base, "price_tier": "ozel_bahis"})
    assert not W.is_candidate({**base, "status": "global referans bulunamadı — fiyatlanmadı"})
    # Sabit olasılık ya da oran eşiği yok: düşük olasılıklı ve düşük oranlı seçimler de aday olur.
    assert W.is_candidate({**base, "selections": [{"fair_prob": 0.50, "odds": 2.0}]})
    assert W.is_candidate({**base, "selections": [{"fair_prob": 0.9, "odds": 1.05}]})
    assert not W.is_candidate({**base, "selections": [{"fair_prob": None, "odds": 1.5}]})
    assert not W.is_candidate({**base, "selections": []})


def _row(day, h, a, hg, ag, league="XXX_1_lig", src="openmatchday", **kw):
    return RF._row(day, h, a, hg, ag, src, league=league, **kw)


POOL = [_row("2026-11-01", "Alpha FC", "Beta FC", 2, 0), _row("2026-11-08", "Gamma FC", "Alpha FC", 1, 1),
        _row("2026-11-15", "Alpha FC", "Gamma FC", 3, 1), _row("2026-11-20", "Beta FC", "Gamma FC", 0, 2),
        _row("2026-11-21", "Beta FC", "Alpha FC", 1, 0)]


def test_table_from_pool_excludes_match_day_and_later():
    t = W.table_from_pool(POOL, "XXX_1_lig", "2026-11-21")
    assert next(x["team"] for x in t) == "Alpha FC" and t[0]["points"] == 7
    e = W.table_entry(t, "Beta FC")
    assert e["rank"] == 3 and e["played"] == 2 and e["size"] == 3
    assert W.table_entry(t, "Totally Else") is None


def _ctx(tmp_path, fpl=None, wiki=None):
    return W.Ctx("2026-11-22", _http(tmp_path, _Resp(404)), pool=POOL, fpl=fpl or {}, wiki=wiki or (lambda *a: None))


def test_research_match_marks_unknown_and_never_invents(tmp_path):
    ctx = _ctx(tmp_path)
    w = W.research_match({"home": "Alpha FC", "away": "Nowhere United"}, ctx)
    home, away = w["takimlar"]["home"], w["takimlar"]["away"]
    assert home["form"] and len(home["son_maclar"]) == 4 and home["son_maclar"][0]["rakip"]
    assert home["ev_dep_formu"] == {
        "ev": {"n": 2, "form": "GG", "beraberlik": 0},
        "dep": {"n": 2, "form": "BM", "beraberlik": 1},
    }
    assert "son_maclar" not in away and "away.son_maclar" in w["bilinmiyor"]
    assert away["sakat_cezali"] == W.UNKNOWN and away["hoca_degisikligi"] == W.UNKNOWN
    assert w["haber"] == W.UNKNOWN and "home.xg" in w["bilinmiyor"]  # xG: ESPN yok + şut verisi yok -> bilinmiyor
    assert home["puan_durumu"]["kaynak"].startswith("Open Matchday")
    assert all("kaynak" in k and "zaman" in k for k in w["kaynaklar"])


def test_club_history_and_absences_do_not_inherit_national_team(tmp_path):
    h = _http(tmp_path, _Resp(404))
    pool = [_row("2026-11-01", "Ethiopia", "Sudan", 0, 1, src="espn")]
    af = {"Ethiopia": {**FA._empty_rec("Ethiopia", "fixture"), "gk1_out": True}}
    ctx = W.Ctx("2026-11-22", h, pool=pool, af=af, wiki=lambda *args: None)
    result = W.research_match({"home": "Ethiopia Electricity", "away": "Wolaita Dicha"}, ctx)
    home = result["takimlar"]["home"]
    assert "son_maclar" not in home
    assert home["sakat_cezali"] == W.UNKNOWN
    assert not result["alerts"]


def test_espn_zero_xg_is_unknown():
    assert W._espn_xg({"xG (beklenen gol)": "0", "xGA (beklenen yenen gol)": "0"}) is None
    assert W._espn_xg({"xG (beklenen gol)": "1.4", "xGA (beklenen yenen gol)": "0.9"})["xg"] == 1.4


def test_fpl_short_names_match_and_alerts(tmp_path):
    fpl = {"Man Utd": {**FA._empty_rec("Man Utd", "fpl"), "gk1_out": True}}
    assert W.match_any("Manchester United", fpl) == "Man Utd"
    ctx = _ctx(tmp_path, fpl=fpl)
    w = W.research_match({"home": "Manchester United", "away": "Alpha FC", "league": "İngiltere Premier Lig"}, ctx)
    assert "Ev: 1. kaleci eksik" in w["alerts"]


def test_verified_aliases_select_the_right_squad():
    teams = {"Paris FC": {}, "Paris Saint-Germain": {}, "Çaykur Rizespor": {}}
    assert W.match_any("Paris SG", teams) == "Paris Saint-Germain"
    assert W.match_any("Paris SG", {"Paris FC": {}}) is None
    assert W.match_any("Rizespor", teams) == "Çaykur Rizespor"


def test_normalize_does_not_create_teams_or_overwrite_espn(tmp_path):
    ctx = _ctx(tmp_path)
    rec = {"home": "Alpha FC", "away": "Beta FC", "research": {"teams": {}, "flags": []}}
    w = W.research_match(rec, ctx)
    W.normalize_into(rec, w, shield=False)
    assert rec["research"]["teams"] == {}  # teams varlığı kupon uygunluğunu belirler: web tek başına açmaz
    assert rec["research"]["web"] is w
    espn = {"name": "Alpha FC", "form": "GGGGG", "last5": ["x"], "table": {"rank": 1}}
    rec2 = {"home": "Alpha FC", "away": "Beta FC", "research": {"teams": {"home": dict(espn)}, "flags": []}}
    W.normalize_into(rec2, W.research_match(rec2, ctx), shield=False)
    assert rec2["research"]["teams"]["home"] == espn
    assert "tm_absences" not in rec2["research"]


def test_shield_only_with_flag_and_never_overrides_transfermarkt(tmp_path):
    fpl = {"Alpha FC": {**FA._empty_rec("Alpha FC", "fpl"), "gk1_out": True}}
    ctx = _ctx(tmp_path, fpl=fpl)
    rec = {"home": "Alpha FC", "away": "Beta FC", "league": "E0", "research": {"teams": {}, "flags": []}}
    w = W.research_match(rec, ctx)
    W.normalize_into(rec, w, shield=False)
    assert "tm_absences" not in rec["research"]
    W.normalize_into(rec, w, shield=True)
    assert rec["research"]["tm_absences"]["home"]["gk1_out"] is True
    assert "Web: Ev: 1. kaleci eksik" in rec["research"]["flags"]
    tm = {"home": {"gk1_out": False}, "away": None, "alerts": []}
    rec3 = {"home": "Alpha FC", "away": "Beta FC", "research": {"teams": {}, "flags": [], "tm_absences": tm}}
    W.normalize_into(rec3, w, shield=True)
    assert rec3["research"]["tm_absences"] is tm


def test_lineup_from_espn_flags_missing_regulars():
    assert W.lineup_from_espn("X", {"lineup_announced": False}) is None
    r = W.lineup_from_espn("X", {"lineup_announced": True, "top_scorer_missing": True,
                                 "missing_regulars": [{"name": "K", "pos": "G"}, {"name": "D", "pos": "CD-L"}]})
    assert r["gk1_out"] and r["def_core_out"] == 1 and r["top_scorer_out"]


def test_manager_changes_window_and_ambiguous_dates():
    rows = [{"team": "Venezia", "out": "A", "manner": "Sacked", "date": "13 October 2026", "in": "B", "in_date": "14 October 2026"},
            {"team": "Venezia", "out": "Old", "manner": "Sacked", "date": "1 June 2026", "in": "C", "in_date": ""},
            {"team": "Villarreal", "out": "M", "manner": "End of contract", "date": "Iñigo Pérez", "in": "Pre-season", "in_date": ""},
            {"team": "Other", "out": "Z", "manner": "", "date": "1 November 2026", "in": "Q", "in_date": ""}]
    got = W.manager_changes_for("Venezia", rows, "2026-11-28")
    assert [g["out"] for g in got] == ["A"]
    amb = W.manager_changes_for("Villarreal", rows, "2026-11-28")
    assert amb == [{"team": "Villarreal", "out": "M", "manner": "End of contract", "tarih": "belirsiz"}]  # giren adı verilmez


def test_parse_wiki_tables_standings_and_managers():
    pytest.importorskip("lxml")
    html = """<table><tr><th>Pos</th><th>Team</th><th>Pld</th><th>W</th><th>D</th><th>L</th><th>GF</th><th>GA</th><th>GD</th><th>Pts</th></tr>
    <tr><td>1</td><td>Alpha</td><td>10</td><td>7</td><td>2</td><td>1</td><td>20</td><td>8</td><td>+12</td><td>23</td></tr></table>
    <table><tr><th>Team</th><th>Outgoing manager</th><th>Manner of departure</th><th>Date of vacancy</th><th>Incoming manager</th><th>Date of appointment</th></tr>
    <tr><td>Alpha</td><td>Mr A</td><td>Sacked</td><td>3 November 2026</td><td>Mr B</td><td>4 November 2026</td></tr></table>"""
    r = W.parse_wiki_tables(html)
    assert r["table"][0]["points"] == 23 and r["table"][0]["goal_diff"] == 12
    assert r["managers"][0]["in"] == "Mr B" and r["managers"][0]["date"] == "3 November 2026"


def test_attach_limits_to_candidates_and_respects_budget(tmp_path):
    import datetime as dt

    cand = {"status": "fiyatlandı", "price_tier": "keskin", "selections": [{"fair_prob": 0.8, "odds": 1.3}]}
    out = [{"home": "Alpha FC", "away": "Beta FC", **cand}, {"home": "Gamma FC", "away": "Beta FC", "status": "x", "selections": []}]
    ctx = _ctx(tmp_path)
    s = W.attach(out, dt.date(2026, 11, 22), shield=False, http=ctx.http, ctx=ctx)
    assert s["aday"] == 1 and s["islenen"] == 1
    assert "web" in out[0]["research"] and "research" not in out[1]
    out2 = [{"home": "Alpha FC", "away": "Beta FC", **cand}]
    s2 = W.attach(out2, dt.date(2026, 11, 22), shield=False, http=ctx.http, ctx=ctx, budget_s=-1)
    assert s2["islenen"] == 0 and s2["atlanan_sure"] == 1


def test_full_web_research_covers_unpriced_fixtures_without_candidate_cap(tmp_path, freeze_module_clock):
    import datetime as dt

    ctx = _ctx(tmp_path)
    today = dt.datetime(2026, 12, 16, 12, tzinfo=dt.timezone.utc)
    freeze_module_clock(W, today)
    future = (today + dt.timedelta(hours=1)).isoformat()
    past = (today - dt.timedelta(hours=1)).isoformat()
    unpriced = {"home": "Alpha FC", "away": "Beta FC", "status": "fiyat yok", "kickoff_iso": future}
    rows = [unpriced, {**unpriced, "home": "Gamma FC"}, {**unpriced, "kickoff_iso": past},
            {**unpriced, "price_tier": "ozel_bahis"}]
    summary = W.attach(rows, today.date(), all_upcoming=True, max_matches=1, budget_s=None,
                       ctx=ctx, http=ctx.http, shield=False)
    assert summary["aday"] == summary["islenen"] == 2
    assert all("web" in r["research"] for r in rows[:2])
    assert all("research" not in r for r in rows[2:])


def test_refresh_pool_degrades_when_all_sources_down(tmp_path):
    h = _http(tmp_path, requests.ConnectionError())
    t0 = time.time()
    pool, st = W.refresh_pool("2026-11-22", h, window=3)
    assert pool == [] and st["espn_gun"] == 0 and time.time() - t0 < 5


def test_scoped_history_does_not_mix_clubs_sharing_a_name():
    from quantfoot.data import recent_form as RF
    from quantfoot.data.web_research import scoped_history

    def g(day, home, away, league, hg, ag, nh=None, na=None):
        return {"day": day, "home": home, "away": away, "league": league, "hg": hg, "ag": ag, "src": "t",
                "nh": nh or home.lower().replace(" fc", ""), "na": na or away.lower().replace(" fc", "")}

    pool = [g("2026-11-10", "Aurora", "Vinto", "BOL", 0, 1, nh="aurora"),
            g("2026-11-21", "ABB", "Aurora", "BOL", 1, 2, na="aurora"),
            g("2026-11-21", "Academia del Balompie", "Aurora", "BOL", 1, 2, na="aurora"),  # same game, second name
            g("2026-11-12", "Aurora FC", "Mixco", "GUA", 0, 1, nh="aurora"),
            g("2026-11-23", "Marquense", "Aurora FC", "GUA", 2, 1, na="aurora"),
            g("2026-11-15", "Independiente", "Vinto", "BOL", 1, 1)]
    idx = RF.build_index(pool)
    bol = scoped_history("Aurora", "Independiente", idx)
    assert {x["league"] for x in bol} == {"BOL"} and len(bol) == 2  # Guatemalan club dropped, duplicate kept once
    assert scoped_history("Aurora", "Unknown Club", idx) == []  # cannot tell the two clubs apart -> unknown


def test_fpl_injury_cannot_cross_league_scope(tmp_path):
    fpl = {"Man Utd": {**FA._empty_rec("Man Utd", "fpl"), "gk1_out": True}}
    fixture = dict(home="Manchester United", away="Alpha FC", league="Another league", lig="E0")
    assert W.research_match(fixture, _ctx(tmp_path, fpl=fpl))["takimlar"]["home"]["sakat_cezali"] == W.UNKNOWN
    assert W.research_match({**fixture, "league": "İngiltere Premier Lig"}, _ctx(tmp_path, fpl=fpl))["alerts"]


def test_api_football_absence_requires_independent_fixture_and_team_ids(tmp_path):
    stamp = "2026-11-22T17:00:00Z"
    m = dict(home="Alpha FC", away="Beta FC", kickoff_iso=stamp, code=10)
    provider = dict(id=20, home="Alpha FC", away="Beta FC", kickoff=stamp, home_id=300, away_id=400)
    payload = {"response": [
        {"team": {"name": "Alpha FC", "id": team_id}, "player": {"name": name}, "fixture": {"id": match_id}}
        for team_id, match_id, name in ((300, 20, "Correct"), (300, 21, "Wrong fixture"), (301, 20, "Wrong team"))
    ]}
    af = FA.af_injury_records(payload)
    ctx = W.Ctx("2026-11-22", _http(tmp_path, _Resp(404)), pool=POOL, af=af, wiki=lambda *a: None)
    assert W.research_match(m, ctx)["takimlar"]["home"]["sakat_cezali"] == W.UNKNOWN
    ctx.af_fixtures = [provider]
    rec = W.research_match(m, ctx)["takimlar"]["home"]["sakat_cezali"]
    assert [row["name"] for row in rec["injuries"]] == ["Correct"]
    ctx.af_fixtures = [provider, dict(provider, id=21)]
    assert W.research_match(m, ctx)["takimlar"]["home"]["sakat_cezali"] == W.UNKNOWN


def test_http_cok_eski_kopya_donmez(tmp_path):
    """Y29: kaynak çökünce eski kopya yalnız max_stale içinde döner."""
    saat = [1000.0]
    ok = _http(tmp_path, _Resp(payload={"v": 1}), now=lambda: saat[0])
    ok.get("T", "https://x.test/s", ttl=60)
    down = _http(tmp_path, requests.ConnectionError(), now=lambda: saat[0])
    saat[0] += 2 * 86400
    assert down.get("T", "https://x.test/s", ttl=60) == {"v": 1}
    assert down.log[-1]["eski"] is True
    saat[0] += 2 * 86400  # 4 gün: varsayılan 3 günlük sınırın dışında
    assert down.get("T", "https://x.test/s", ttl=60) is None
    assert down.get("T", "https://x.test/s", ttl=60, max_stale=10 * 86400) == {"v": 1}


def test_http_404_uzun_ttl_ile_kalici_olmaz(tmp_path):
    """Y29: 400 günlük TTL'li istekte geçici 404 en çok NEG_TTL boyunca önbellekten döner."""
    saat = [1000.0]
    yok = _http(tmp_path, _Resp(status=404), now=lambda: saat[0])
    assert yok.get("T", "https://x.test/e", ttl=400 * 86400) is None
    var = _http(tmp_path, _Resp(payload={"v": 2}), now=lambda: saat[0])
    assert var.get("T", "https://x.test/e", ttl=400 * 86400) is None  # 404 kaydı hâlâ taze
    assert var.s.calls == []
    saat[0] += W.Http.NEG_TTL + 1
    assert var.get("T", "https://x.test/e", ttl=400 * 86400) == {"v": 2}
