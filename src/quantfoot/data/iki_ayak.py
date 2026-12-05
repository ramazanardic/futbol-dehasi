"""Kupa / iki ayaklı eşleşme bağlamı (5 Ara, Ramazan onayı).

Rövanş maçında ilk ayak skoru API-Football'dan okunur (``fixtures`` satırındaki takım/lig kimliği ve tur adı +
``fixtures/headtohead``: aynı lig, aynı sezon, aynı tur, ters saha, bitmiş maç). Toplamda büyük farkla önde olan
takımın lehine taraf bacakları ve Üst/KG Var bacakları rövanşta elenir (tempo düşer, rotasyon artar). Not olasılığa,
orana veya eşiğe dokunmaz; yalnız eler (veto) ya da işaretler (uyarı). Kupa maçında veri yoksa ``veri_yok`` işaretlenir.
API-Football günde en çok 60 istek: yalnız kupa adlı maçlarda, maç başına 1 istek, kalıcı önbellek, ``api_budget``.
"""

from __future__ import annotations

import datetime as dt
import json
from pathlib import Path
from typing import Any

import requests

from quantfoot.data import free_absences as FA
from quantfoot.data.kadro_kontrol import _is_cup, _sides_for

AF_H2H = "https://v3.football.api-sports.io/fixtures/headtohead"
SECOND_LEG_AGG_VETO = 3   # rövanş öncesi toplamda ≥ 3 gol önde: öndeki taraf / Üst bacakları veto
SECOND_LEG_AGG_WARN = 2   # 2 gol önde: uyarı
FIRST_LEG_MAX_DAYS = 60   # ilk ayak en çok bu kadar gün önce oynanmış olmalı
_FINISHED = {"FT", "AET", "PEN"}


def _over_like(name: str) -> bool:
    n = (name or "").strip()
    return n == "KG Var" or ("Üst" in n and "Alt" not in n and not n.startswith("DEĞİL("))


def first_leg_from_h2h(payload: Any, *, home_id: int, away_id: int, league_id: int | None, season: int | None,
                       round_name: str | None, kickoff: dt.datetime) -> dict[str, Any] | None:
    """Bugünkü ev sahibinin deplasmanda oynadığı ilk ayak (aynı lig/sezon/tur). Yoksa None."""
    rows = payload.get("response") if isinstance(payload, dict) else payload
    best = None
    for r in rows if isinstance(rows, list) else []:
        try:
            fx, lg, teams, goals = r["fixture"], r.get("league") or {}, r["teams"], r["goals"]
            when = dt.datetime.fromisoformat(str(fx["date"]).replace("Z", "+00:00"))
        except (KeyError, TypeError, ValueError):
            continue
        if ((fx.get("status") or {}).get("short") not in _FINISHED or teams["home"].get("id") != away_id
                or teams["away"].get("id") != home_id or not (kickoff - dt.timedelta(days=FIRST_LEG_MAX_DAYS) < when < kickoff)):
            continue
        if (league_id is not None and lg.get("id") != league_id) or (season is not None and lg.get("season") != season):
            continue
        if round_name and lg.get("round") and lg.get("round") != round_name:
            continue
        if goals.get("home") is None or goals.get("away") is None:
            continue
        if best is None or when > best[0]:
            best = (when, int(goals["away"]), int(goals["home"]), fx.get("id"))
    if best is None:
        return None
    when, home_goals, away_goals, fid = best  # bugünkü ev sahibinin bakışıyla
    return {"durum": "rovans", "ilk_ayak_tarih": when.date().isoformat(), "ilk_ayak_fixture": fid,
            "ev_toplam": home_goals, "dep_toplam": away_goals, "fark": home_goals - away_goals}


def fetch_first_leg(row: dict, kickoff: dt.datetime, *, budget=None, key: str | None = None,
                    cache_dir: Path | None = None) -> dict[str, Any]:
    """Bir kupa maçının rövanş bağlamı: ``{"durum": "rovans"|"rovans_degil"|"veri_yok", ...}``. 1 istek, önbellek."""
    try:
        home_id, away_id = int(row["home_id"]), int(row["away_id"])
    except (KeyError, TypeError, ValueError):
        return {"durum": "veri_yok", "neden": "API-Football fikstüründe takım kimliği yok"}
    cache_dir = Path(cache_dir) if cache_dir is not None else FA.CACHE
    f = cache_dir / f"af_h2h_{home_id}_{away_id}_{row.get('league_id')}_{row.get('season')}.json"
    raw = None
    if f.exists():
        try:
            raw = json.loads(f.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            raw = None
    if raw is None:
        key = FA._live_key(key)
        budget = FA._budget_or_none(budget)
        if not key or budget is None or not budget.spend(1, f"fixtures/headtohead?h2h={home_id}-{away_id}"):
            return {"durum": "veri_yok", "neden": "API-Football anahtarı/kotası yok"}
        params = {"h2h": f"{home_id}-{away_id}", "last": 10}
        if row.get("league_id") is not None and row.get("season") is not None:
            params.update(league=row["league_id"], season=row["season"])
        try:
            r = requests.get(AF_H2H, params=params, headers={"x-apisports-key": key}, timeout=40)
            r.raise_for_status()
            raw = r.json()
        except (requests.RequestException, ValueError):
            return {"durum": "veri_yok", "neden": "API-Football isteği başarısız"}
        if not isinstance(raw, dict) or raw.get("errors"):
            return {"durum": "veri_yok", "neden": "API-Football hata döndü"}
        from quantfoot.paths import atomic_write_json
        atomic_write_json(f, raw)
    leg = first_leg_from_h2h(raw, home_id=home_id, away_id=away_id, league_id=row.get("league_id"),
                             season=row.get("season"), round_name=row.get("round"), kickoff=kickoff)
    return leg or {"durum": "rovans_degil", "tur": row.get("round")}


def attach_second_legs(matches: list[dict], fixtures: list[dict], *, budget=None, key: str | None = None,
                       cache_dir: Path | None = None) -> dict[Any, dict[str, Any]]:
    """Kupa adlı maçlar için {kod: bağlam}. Eşleşen AF fikstürü yoksa ``veri_yok``."""
    from quantfoot.data.fixture_time import fixture_time, recorded_kickoff

    out: dict[Any, dict[str, Any]] = {}
    for m in matches:
        kickoff = recorded_kickoff(m)
        if kickoff is None:
            continue
        hits = []
        for f in fixtures or []:
            if fixture_time(f.get("kickoff")) != kickoff:
                continue
            if all(FA._match_key(m.get(side) or "", {f.get(side) or "": 1}) for side in ("home", "away")):
                hits.append(f)
        lg_name = " ".join(str(x) for x in (m.get("league"), *(h.get("league") for h in hits)) if x)
        if not _is_cup(lg_name):
            continue
        if len(hits) != 1:
            out[m.get("code")] = {"durum": "veri_yok", "neden": "API-Football fikstürü eşleşmedi"}
            continue
        out[m.get("code")] = fetch_first_leg(hits[0], kickoff, budget=budget, key=key, cache_dir=cache_dir)
    return out


def iki_ayak_karar(research: dict | None, selection: str = "") -> dict[str, Any]:
    """``{"karar": "veto"|"uyari"|"onay"|"veri_yok"|"yok", "gerekce": str|None}`` (``yok``: kupa bağlamı yok)."""
    ctx = (research or {}).get("iki_ayak")
    if not isinstance(ctx, dict):
        return {"karar": "yok", "gerekce": None}
    if ctx.get("durum") == "veri_yok":
        return {"karar": "veri_yok", "gerekce": f"iki ayak verisi yok ({ctx.get('neden') or 'kaynak yok'})"}
    if ctx.get("durum") != "rovans":
        return {"karar": "onay", "gerekce": None}
    try:
        fark = int(ctx["fark"])
    except (KeyError, TypeError, ValueError):
        return {"karar": "veri_yok", "gerekce": "iki ayak verisi yok (ilk ayak skoru okunamadı)"}
    lead = abs(fark)
    if lead < SECOND_LEG_AGG_WARN:
        return {"karar": "onay", "gerekce": None}
    leader = "home" if fark > 0 else "away"
    lab = {"home": "Ev", "away": "Dep"}[leader]
    why = f"rövanş: {lab} ilk ayaktan toplamda {lead} gol önde ({ctx.get('ev_toplam')}-{ctx.get('dep_toplam')})"
    hits_leader = _sides_for(selection) == {leader} and "Alt" not in selection
    if lead >= SECOND_LEG_AGG_VETO and (_over_like(selection) or hits_leader):
        return {"karar": "veto", "gerekce": why + " — öndeki taraf/Üst temkini"}
    return {"karar": "uyari", "gerekce": why}
