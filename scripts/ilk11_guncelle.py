#!/usr/bin/env python3
"""Kesin ilk 11'ler açıklanınca tahminleri güncelle (ESPN, ücretsiz).

Ne yapar
1. ``data/ileri_kayit`` defterinde başlamasına ``--ufuk`` dakikadan az kalmış (ya da 10 dakikadan kısa süre önce
   başlamış) ve ilk 11'i henüz işlenmemiş maçları seçer.
2. ESPN günlük fikstüründe maçı ad + saat ile bulur, maç özetinden iki takımın ilk 11'ini okur. İlk 11 yoksa
   (henüz açıklanmamış) maçı bir sonraki çalışmaya bırakır. Görülen ilk 11, geçmiş sorgularından önce ayrı yazılır.
3. Her takımın son 10 lig maçının ilk 11'inden "düzenli oyuncu"ları çıkarır; bugünkü ilk 11'de olmayanlar eksiktir.
4. ``markets/ilk11_guncelleme.update_forecast`` kuralı: fiyat ilk 11'den önce alınmışsa ölçülen eksik etkisi
   uygulanır (kaleci, defans), sonra alınmışsa tahmin değişmez (piyasa kadroyu zaten fiyatlıyor).
5. Sonucu ekrana ve ``tahminler/ilk11/<gün>.md`` dosyasına yazar; ``--defter`` ile ``data/ileri_kayit/*/kadro.jsonl``
   defterine maç başına bir kez ekler (ileri kayıt özeti önce/sonra isabetini ölçer).

Kullanım::

    python scripts/ilk11_guncelle.py                 # bir kez bak
    python scripts/ilk11_guncelle.py --dongu 10 --git-pull   # bilgisayarda: 10 dakikada bir, Ctrl+C ile dur
    python scripts/ilk11_guncelle.py --defter        # GitHub işi: deftere de yaz

Zamanlama: GitHub zamanlanmış işleri yoğun saatlerde 15 dakikadan 1-2 saate kadar gecikebilir; ilk 11 başlamadan
yaklaşık 60 dakika önce açıklandığı için gecikmeli bir çalışma maçı kaçırabilir. Kaçırmamak için aynı betik
bilgisayarda ``--dongu 10`` ile çalıştırılabilir (docs/ILK11_GUNCELLEME.md).
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import math
from pathlib import Path
import sys
import time
from typing import Callable

ROOT = Path(__file__).resolve().parents[1]
for p in (ROOT / "src", ROOT / "scripts"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from quantfoot.data.fixture_time import fixture_time
from quantfoot.evaluation import ileri_kayit as IK  # noqa: E402
from quantfoot.markets import ilk11_guncelleme as M  # noqa: E402

ESPN = "https://site.api.espn.com/apis/site/v2/sports/soccer"
UA = {"User-Agent": "QuantFoot/3.0 (kisisel futbol arastirmasi; dusuk hizli okuma)"}
CACHE = ROOT / "data" / "cache" / "espn_ilk11_canli"
OUT = ROOT / "tahminler" / "ilk11"
UFUK_DK = 100          # başlamasına bundan az kalan maçlara bakılır
GEC_DK = 10            # başladıktan bu kadar sonrasına kadar hâlâ bakılır (yeni başlamış maç)
_ISLENEN: set[str] = set()   # --dongu çalışırken defter yazılmasa da aynı maç iki kez işlenmesin


# ------------------------------------------------------------------------------------------------ ağ
class Espn:
    """Basit ESPN okuyucu; bitmiş maçların ilk 11'ini diskte saklar (bir daha indirilmez)."""

    def __init__(self, cache: Path = CACHE, session=None, pause: float = 0.2):
        import requests

        self.cache = cache
        self.s = session or requests.Session()
        self.pause = pause
        self.calls = 0

    def get(self, url: str, **params) -> dict | None:
        for i in range(3):
            try:
                self.calls += 1
                r = self.s.get(url, params=params, headers=UA, timeout=25)
                if r.status_code == 200:
                    time.sleep(self.pause)
                    return r.json()
                if r.status_code in (400, 404):
                    return None
            except Exception:  # noqa: BLE001 - ağ hatası: tekrar dene
                pass
            time.sleep(1.5 * (i + 1))
        return None

    def scoreboard(self, day: dt.date) -> list[dict]:
        return M.parse_scoreboard(self.get(f"{ESPN}/all/scoreboard", dates=f"{day:%Y%m%d}", limit=1000))

    def starters(self, event_id: str) -> dict | None:
        return M.summary_starters(self.get(f"{ESPN}/all/summary", event=event_id))

    def fpl_status(self) -> dict | None:
        """Ağdan tek okuma; önbellekten yeni bir gözlem saati üretme."""
        import requests
        from quantfoot.data.free_absences import FPL_BOOTSTRAP

        try:
            self.calls += 1
            response = self.s.get(FPL_BOOTSTRAP, headers=UA, timeout=8)
            return response.json() if response.status_code == 200 else None
        except (requests.RequestException, ValueError):
            return None

    @staticmethod
    def _past_teams(record, event_id):
        if (not isinstance(record, dict) or str(record.get("event_id")) != str(event_id)
                or fixture_time(record.get("kickoff")) is None or record.get("phase") not in {"FT", "AET", "PEN"}
                or record.get("state") in {"pre", "in"}):
            return None
        try:
            sides = [record[side] for side in ("home", "away")]
            ids = tuple(str(side["team_id"] or "") for side in sides)
            if not all(ids) or ids[0] == ids[1] or not all(M.lineup_positions_usable(side["xi"]) for side in sides):
                return None
            if {str(p[0]) for p in sides[0]["xi"]} & {str(p[0]) for p in sides[1]["xi"]}:
                return None
        except (KeyError, TypeError, ValueError, IndexError):
            return None
        return ids

    def past_starters(self, event_id: str) -> dict | None:
        """Verify old cache entries against provider identity; refresh unverifiable ones."""
        if not str(event_id).isdigit():
            return None
        path = self.cache / f"{event_id}.json"
        try:
            stored = json.loads(path.read_text(encoding="utf-8"))
            if self._past_teams(stored, event_id) is not None:
                return stored
        except (OSError, ValueError):
            pass
        st = self.starters(event_id)
        if self._past_teams(st, event_id) is None:
            return None
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(st, ensure_ascii=False), encoding="utf-8")
        return st

    def team_history(self, league: str, team_id: str, before: dt.datetime) -> list[list[tuple]] | None:
        """Verified unique previous league lineups, oldest first; an outage is not empty history."""
        schedule = self.get(f"{ESPN}/{league}/teams/{team_id}/schedule")
        if not isinstance(schedule, dict):
            return None
        out = []
        for eid, kickoff, scheduled_teams in reversed(M.completed_league_fixtures(schedule, before)):
            if not scheduled_teams or str(team_id) not in scheduled_teams:
                continue
            st = self.past_starters(eid)
            teams = self._past_teams(st, eid)
            if (teams is None or teams != scheduled_teams or fixture_time(st.get("kickoff")) != kickoff
                    or st.get("league") not in (league, None)):
                continue
            side = "home" if teams[0] == str(team_id) else "away"
            out.append([tuple(p) for p in st[side]["xi"]])
        return out


# ------------------------------------------------------------------------------------------------ seçim ve fiyat
def candidates(ledger: IK.Ledger, now: dt.datetime, ufuk_dk: int = UFUK_DK) -> list[dict]:
    """Başlamasına ``ufuk_dk``'dan az kalmış, defterde tahmini olan ve ilk 11'i işlenmemiş maçlar."""
    done = {k["id"] for k in ledger.read("kadro")} | _ISLENEN
    seen, out = set(), []
    (predictions,) = ledger.read_canonical("tahminler")
    for t in predictions:
        if t["id"] in done or t["id"] in seen:
            continue
        mins = (IK.utc(t["kickoff_utc"]) - now).total_seconds() / 60
        if -GEC_DK <= mins <= ufuk_dk:
            seen.add(t["id"])
            out.append(t)
    return sorted(out, key=lambda t: t["kickoff_utc"])


def _valid_price(value, n: int) -> bool:
    return isinstance(value, (list, tuple)) and len(value) == n and all(
        type(x) in (int, float) and math.isfinite(x) and x > 1.0 for x in value
    )


def _observed_prices(rec: dict, rows: list[dict], now: dt.datetime, *, require_proof=False) -> list[dict]:
    """Yalnız o anda defterde bulunduğu doğrulanabilen, zaman damgalı fiyatlar."""
    ko = fixture_time(rec["kickoff_utc"])
    eligible = []
    for row in [rec, *(r for r in rows if r.get("id") == rec["id"])]:
        recorded = fixture_time(row.get("kayit_utc"))
        if (ko is None or recorded is None or not recorded <= now or recorded >= ko
                or fixture_time(row.get("kickoff_utc")) != ko
                or str(row.get("kaynak") or "").casefold() == "nesine"):
            continue
        point = {"deftere_giris_utc": recorded.isoformat()}
        for field, stamp_key, source_key, date_key, size in (
            ("x12", "fetched_utc", "kaynak", "fiyat_utc", 3),
            ("ou25", "ou25_fetched_utc", "ou25_source", "ou25_fetched_utc", 2),
        ):
            obs = fixture_time(row.get(stamp_key))
            provider_key = field + "_kickoff_utc"
            if (obs is None or obs > recorded or not _valid_price(row.get(field), size)
                    or ((require_proof or provider_key in row) and fixture_time(row.get(provider_key)) != ko)
                    or (require_proof and not str(row.get(source_key) or "").strip())):
                continue
            point.update({field: row[field], date_key: obs.isoformat(), source_key: row.get(source_key)})
        if point.get("x12") or point.get("ou25"):
            eligible.append(point)
    return eligible


def _last_undisputed(rows, field, time_key):
    candidates = [r for r in rows if r.get(field)]
    if not candidates:
        return {}
    most_recent = max(IK.utc(r[time_key]) for r in candidates)
    tied = [r for r in candidates if IK.utc(r[time_key]) == most_recent]
    if len({tuple(r[field]) for r in tied}) != 1:
        return {}
    return min(tied, key=lambda r: (r.get("deftere_giris_utc") or "", str(r.get("kaynak") or ""),
                                   str(r.get("ou25_source") or "")))


def latest_price(rec: dict, fiyatlar: list[dict], refs: list[dict] | None, now: dt.datetime) -> dict:
    """Defter ve varsa eşleşen referans: bilinmeyen veya ileride kaydedilen fiyat kullanılmaz."""
    rows = _observed_prices(rec, fiyatlar, now)
    if refs:
        import gunun_maclari as G
        import ileri_kayit as IKS

        for group in G.group_references(refs):
            if IKS._find_record(group, [rec]) is not None:
                latest = IKS._latest_prices(group, now, rec["kickoff_utc"])
                if latest:
                    rows.append({**latest, "fiyat_utc": latest.get("fetched_utc"),
                                 "deftere_giris_utc": now.isoformat()})
                if latest:
                    break
    best = _last_undisputed(rows, "x12", "fiyat_utc")
    if not best:
        return {}
    goals = [row for row in rows if row.get("ou25") and
             now - dt.timedelta(hours=IK.MAX_SHARP_AGE_H) <= IK.utc(row["ou25_fetched_utc"])]
    goal = _last_undisputed(goals, "ou25", "ou25_fetched_utc")
    return {**best, "fetched_utc": best["fiyat_utc"], "ou25": goal.get("ou25"),
            "ou25_source": goal.get("ou25_source"), "ou25_fetched_utc": goal.get("ou25_fetched_utc")}


def early_lineup_price(rec: dict, prices: list[dict], seen: dt.datetime) -> dict:
    """An exact, timestamped archive quote from before the conservative lineup cutoff."""
    cutoff = fixture_time(M.lineup_time(seen, rec["kickoff_utc"]))
    if cutoff is None:
        return {}
    oldest = seen - dt.timedelta(hours=IK.MAX_SHARP_AGE_H)
    rows = _observed_prices(rec, prices, seen, require_proof=True)
    best = _last_undisputed([r for r in rows if r.get("x12") and oldest <= IK.utc(r["fiyat_utc"]) < cutoff],
                            "x12", "fiyat_utc")
    if not best:
        return {}
    goal = _last_undisputed(
        [r for r in rows if r.get("ou25") and oldest <= IK.utc(r["ou25_fetched_utc"]) < cutoff],
        "ou25", "ou25_fetched_utc",
    )
    return {"x12": best["x12"], "fiyat_utc": best["fiyat_utc"], "kaynak": best["kaynak"],
            "fiyat_defter_utc": best["deftere_giris_utc"], "ou25": goal.get("ou25"),
            "ou25_fiyat_utc": goal.get("ou25_fetched_utc"), "ou25_kaynak": goal.get("ou25_source"),
            "ou25_defter_utc": goal.get("deftere_giris_utc")}


def _context_row(rec: dict, kind: str, now: dt.datetime, **data) -> dict:
    return {k: rec[k] for k in ("id", "kickoff_utc", "home", "away")} | {
        "tur": kind, "gozlem_utc": IK.iso(now), **data}


def _fpl_players(payload: dict, fixture: dict) -> dict | None:
    """Nedeni yalnız FPL durum kodundan etiketle; ilk 11 dışında kalmak sakatlık/ceza değildir."""
    from quantfoot.data.match_dossier import name_similarity

    teams = payload.get("teams") or []
    players = payload.get("elements") or []
    if not teams or not players:
        return None
    ids = {}
    for side in ("home", "away"):
        ranked = sorted(((name_similarity(fixture[side], str(t.get("name") or "")), t.get("id"))
                         for t in teams if t.get("id") is not None), key=lambda p: p[0], reverse=True)
        if not ranked or ranked[0][0] < .85 or (len(ranked) > 1 and ranked[0][0] - ranked[1][0] < .08):
            return None
        ids[side] = ranked[0][1]
    if ids["home"] == ids["away"] or not set(ids.values()).issubset({p.get("team") for p in players}):
        return None
    reasons = {"i": "sakat", "s": "cezalı", "d": "şüpheli", "n": "uygun_değil"}
    return {out: [{"id": p.get("id"), "ad": p.get("web_name"), "durum": reasons[p["status"]],
                   "kaynak_kodu": p["status"], "haber": str(p.get("news") or "")[:160],
                   "oynama_yuzdesi": p.get("chance_of_playing_next_round"),
                   "dakika": p.get("minutes"), "gol": p.get("goals_scored")}
                  for p in players if p.get("team") == ids[side] and p.get("status") in reasons]
            for side, out in (("home", "ev"), ("away", "dep"))}


def _observe(rec: dict, espn: Espn, events: list[dict], clock):
    from quantfoot.data.espn_eslestir import match_event

    ko = fixture_time(rec.get("kickoff_utc"))
    if ko is None:
        return None
    exact = {str(e["id"]): e for e in events if fixture_time(e.get("kickoff")) == ko}
    ev = match_event(rec, list(exact.values()))
    st = espn.starters(ev["id"]) if ev else None
    at = clock()  # Response completion, not run start or guessed publication time.
    if st is None or fixture_time(st.get("kickoff")) != ko:
        return None
    if st.get("event_id") is not None and str(st["event_id"]) != str(ev["id"]):
        return None
    if any(ev.get(side + "_id") and str(st[side].get("team_id")) != str(ev[side + "_id"])
           for side in ("home", "away")):
        return None
    if st.get("state") is not None and st["state"] != "pre":
        ev = {**ev, "state": st["state"]}
    return ev, st, at


# ------------------------------------------------------------------------------------------------ tek maç
def process(rec: dict, price: dict, espn: Espn, events: list[dict], now: dt.datetime, *, observed=None, early=None) -> dict | None:
    """İlk 11'den tahmin denemesi; ham gözlem bu hesaplamadan ayrı saklanır."""
    item = observed or _observe(rec, espn, events, lambda: now)
    if item is None or not price.get("x12"):
        return None
    ev, st, first_seen = item
    ko = IK.utc(rec["kickoff_utc"])
    league = st.get("league")
    miss = {}
    for side in ("home", "away"):
        hist = espn.team_history(league, st[side]["team_id"], min(first_seen, ko)) if league and st[side]["team_id"] else []
        if hist is None:  # ESPN geçici olarak okunamadı: satır yazılmaz, maç sonraki turda yeniden denenir
            print(f"{rec['home']} - {rec['away']}: takım geçmişi okunamadı, sonraki turda denenecek", file=sys.stderr)
            return None
        miss[side] = M.missing_regulars(hist, st[side]["xi"])
    is_prematch = first_seen < ko and ev.get("state") == "pre"
    seen = M.lineup_time(IK.iso(first_seen), rec["kickoff_utc"]) if is_prematch else None
    input_times = [fixture_time(price.get("fetched_utc"))]
    if price.get("ou25"):
        input_times.append(fixture_time(price.get("ou25_fetched_utc")))
    last_input = max(input_times) if all(t is not None and t <= first_seen for t in input_times) else None
    u = M.update_forecast(price["x12"], price.get("ou25"), miss["home"], miss["away"],
                          price_fetched=last_input, lineup_seen=seen, league=rec.get("lig"))
    def vectors(full, half):
        return {"kapanis": IK.slim(full, (*IK.KAPANIS_KEYS, IK.KADRO_JOINT)), "yari": IK.slim(half, IK.YARI_KEYS)}

    research = {}
    if early and seen and M.price_before_lineup(last_input, seen) is False and not u.applied:
        earliest_inputs = [IK.utc(early["fiyat_utc"])]
        if early["ou25"]:
            earliest_inputs.append(IK.utc(early["ou25_fiyat_utc"]))
        trial = M.update_forecast(early["x12"], early["ou25"], miss["home"], miss["away"],
                                  price_fetched=max(earliest_inputs), lineup_seen=seen, league=rec.get("lig"))
        base, adjusted = vectors(trial.before, trial.yari_before), vectors(trial.after, trial.yari_after)
        if trial.applied and base != adjusted:
            research["erken_fiyat_deneyi"] = {**early, "once": base, "sonra": adjusted}

    return {"id": rec["id"], "kickoff_utc": rec["kickoff_utc"], "kayit_utc": IK.iso(now), "home": rec["home"],
            "away": rec["away"], "espn_id": ev["id"], "espn_lig": league,
            "espn_kickoff_utc": ev["kickoff"], "ilk11_kabul_utc": seen,
            "ilk11_gozlem_utc": IK.iso(first_seen), "ilk11_mac_onu": is_prematch,
            "fiyat_utc": price.get("fetched_utc"), "ou25_fiyat_utc": price.get("ou25_fetched_utc"),
            "kaynak": price.get("kaynak"), "x12": price["x12"],
            "ou25": price.get("ou25"), "uygulandi": u.applied,
            "neden": u.reason if is_prematch else "ilk 11 maç öncesinde gözlenmedi: yalnız denetim",
            "gecmis": {"ev": miss["home"].history, "dep": miss["away"].history},
            "eksik": {"ev": miss["home"].players, "dep": miss["away"].players},
            "eksik_grup": {"ev": M.round_probs(miss["home"].by_group), "dep": M.round_probs(miss["away"].by_group)},
            "once": vectors(u.before, u.yari_before), "sonra": vectors(u.after, u.yari_after), **research}


def describe(row: dict) -> list[str]:
    """Bir maç için kısa Türkçe özet satırları."""
    ko = IK.utc(row["kickoff_utc"]).astimezone(IK.TSI)
    lines = [f"### {row['home']} - {row['away']} ({ko:%d.%m %H:%M} TSİ)", ""]
    for side, name in (("ev", row["home"]), ("dep", row["away"])):
        eks = row["eksik"][side]
        txt = ", ".join(f"{p['ad']} ({p['mevki']}, son maçların %{100 * p['pay']:.0f}'inde ilk 11)" for p in eks)
        lines.append(f"- {name} eksik düzenli oyuncu: {txt or 'yok'}"
                     + (f" (yalnız {row['gecmis'][side]} geçmiş maç)" if row["gecmis"][side] < M.MIN_HISTORY else ""))
    lines.append(f"- Karar: {row['neden']}.")
    if row["uygulandi"]:
        ch = []
        for field in ("kapanis", "yari"):
            b, a = row["once"][field], row["sonra"][field]
            for k in sorted(a, key=lambda k: -abs(a[k] - b.get(k, a[k]))):
                if k in b and abs(a[k] - b[k]) * 100 >= M.REPORT_MIN_SHIFT_PP:
                    ch.append(f"{k} %{100 * b[k]:.1f} → %{100 * a[k]:.1f}")
        lines.append("- Güncellenmiş tahmin (deneme; geçmiş testte kanıtlanmış iyileşme yok): "
                     + ("; ".join(ch[:6]) if ch else "hepsi 1 puandan az") + ".")
    lines.append("")
    return lines


# ------------------------------------------------------------------------------------------------ çalışma
def run_once(args, espn: Espn | None = None, now: dt.datetime | None = None,
             load_refs: Callable[[], list[dict] | None] | None = None) -> list[dict]:
    fixed_now = now
    now = now or dt.datetime.now(dt.timezone.utc)
    if getattr(args, "git_pull", False):
        import subprocess

        subprocess.run(["git", "-C", str(ROOT), "pull", "-q", "--ff-only"], check=False, timeout=120)
    ledger = IK.Ledger(args.kok)
    todo = candidates(ledger, now, args.ufuk)
    if not todo:
        print(f"{now.astimezone(IK.TSI):%H:%M} TSİ: başlamasına {args.ufuk} dakikadan az kalan, ilk 11'i "
              "bakılmamış maç yok.")
        return []
    espn = espn or Espn()
    days = sorted({d for t in todo for d in (IK.utc(t["kickoff_utc"]).date(),
                                             (IK.utc(t["kickoff_utc"]) - dt.timedelta(hours=6)).date())})
    events = [e for d in days for e in espn.scoreboard(d)]
    refs = (load_refs or _load_refs)()
    fiyatlar = ledger.read("fiyatlar")
    def clock():
        return fixed_now or dt.datetime.now(dt.timezone.utc)

    done = {(r["id"], r.get("tur")) for r in ledger.read("mac_onu")} if args.defter else set()
    observations = []
    archived = 0
    # Gather and save every public XI first. A slower or failed team-history lookup must not delay or erase it.
    for rec in todo:
        try:
            item = _observe(rec, espn, events, clock)
            if item is None:
                continue
            observations.append((rec, item))
            ev, st, seen = item
            if (args.defter and ev.get("state") == "pre" and seen < IK.utc(rec["kickoff_utc"])
                    and (rec["id"], "ilk11") not in done):
                known = sorted((r for r in _observed_prices(rec, fiyatlar, seen) if r.get("x12")),
                               key=lambda r: (IK.utc(r["fiyat_utc"]), IK.utc(r["deftere_giris_utc"])))
                ledger.append("mac_onu", [_context_row(
                    rec, "ilk11", seen, kaynak="ESPN", espn_id=ev["id"], espn_kickoff_utc=ev["kickoff"],
                    ilk11={"ev": st["home"]["xi"], "dep": st["away"]["xi"]},
                    fiyat_ilk=known[0] if known else None, fiyat_son=known[-1] if known else None)])
                done.add((rec["id"], "ilk11"))
                archived += 1
        except (KeyError, TypeError, ValueError) as exc:
            print(f"{rec['home']} - {rec['away']}: ilk 11 gözlemi atlandı ({exc})", file=sys.stderr)

    fpl_targets = [r for r in todo if args.defter and r.get("lig") == "E0"
                   and (r["id"], "fpl_durum") not in done and clock() < IK.utc(r["kickoff_utc"])]
    provider = getattr(espn, "fpl_status", None)
    if fpl_targets and provider is not None:
        payload = provider()
        fpl_seen = clock()
        if isinstance(payload, dict):
            for rec in fpl_targets:
                if fpl_seen >= IK.utc(rec["kickoff_utc"]):
                    continue
                players = _fpl_players(payload, rec)
                if players is not None:
                    ledger.append("mac_onu", [_context_row(rec, "fpl_durum", fpl_seen, kaynak="Premier League FPL",
                                                           oyuncular=players)])
                    archived += 1

    rows = []
    for rec, item in observations:
        try:
            _, _, seen = item
            price = latest_price(rec, fiyatlar, refs, seen)
            row = process(rec, price, espn, events, seen, observed=item,
                          early=early_lineup_price(rec, fiyatlar, seen) if args.defter else None)
        except (KeyError, TypeError, ValueError) as exc:
            print(f"{rec['home']} - {rec['away']}: atlandı ({exc})", file=sys.stderr)
            continue
        if row is not None:
            finished_at = clock()
            row["kayit_utc"] = IK.iso(finished_at)
            if finished_at >= IK.utc(rec["kickoff_utc"]):
                row["uygulandi"] = False
                row["neden"] = "maç başlamadan hesap tamamlanmadı: yalnız denetim"
                row["sonra"] = row["once"]
            if row.get("erken_fiyat_deneyi") and not IK.kadro_trial_valid(row):
                row.pop("erken_fiyat_deneyi")
            rows.append(row)
    if archived:
        print(f"Maç önü veri arşivi: {archived} zaman damgalı gözlem.")
    waiting = len(todo) - len(rows)
    print(f"{now.astimezone(IK.TSI):%H:%M} TSİ: {len(todo)} maç bakıldı, ilk 11'i açıklanan {len(rows)}, "
          f"bekleyen {waiting}. ESPN isteği: {espn.calls}.")
    if not rows:
        return []
    text = [line for r in rows for line in describe(r)]
    print("\n".join(text))
    out = Path(args.cikti) / f"{now.astimezone(IK.TSI):%Y-%m-%d}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("a", encoding="utf-8") as fh:
        fh.write(f"## {now.astimezone(IK.TSI):%H:%M} TSİ\n\n" + "\n".join(text) + "\n")
    _ISLENEN.update(r["id"] for r in rows)
    if args.defter:
        ledger.append("kadro", rows)
    return rows


def _load_refs() -> list[dict] | None:
    path = ROOT / "data" / "global_odds" / "latest" / "references.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return list(data.get("references") or []) if isinstance(data, dict) else list(data)


# "Bakılacak maç yok" çöküşten (Python: 1) ayrı kod alır; döngü bir çöküşü bir daha "maç yok" sanmasın.
BEKLEYEN_YOK = 3


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--kok", type=Path, default=ROOT / "data" / "ileri_kayit", help="ileri kayıt defteri")
    ap.add_argument("--cikti", type=Path, default=OUT, help="Markdown özetlerin klasörü")
    ap.add_argument("--ufuk", type=int, default=UFUK_DK, help="başlamasına kaç dakikadan az kalan maçlara bakılır")
    ap.add_argument("--defter", action="store_true", help="kadro ve maç önü gözlemlerini ileri kayıt defterine ekle")
    ap.add_argument("--dongu", type=float, default=0, help="N dakikada bir tekrarla (0 = bir kez)")
    ap.add_argument("--git-pull", action="store_true", help="her turdan önce git pull (güncel defter ve fiyatlar)")
    ap.add_argument("--bekleyen", action="store_true",
                    help="ağa çıkmadan yalnız bakılacak maç var mı: sayıyı yazar, varsa 0, yoksa "
                         f"{BEKLEYEN_YOK} ile çıkar (oran-tazele döngüsü işi boşuna başlatmasın diye; 1 = çöküş)")
    return ap


def main(argv: list[str] | None = None, now: dt.datetime | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.bekleyen:
        n = len(candidates(IK.Ledger(args.kok), now or dt.datetime.now(dt.timezone.utc), args.ufuk))
        print(n)
        return 0 if n else BEKLEYEN_YOK
    if args.dongu <= 0:
        run_once(args)
        return 0
    print(f"Her {args.dongu:g} dakikada bir bakılacak; durdurmak için Ctrl+C.")
    try:
        while True:
            try:
                run_once(args)
            except Exception as exc:  # noqa: BLE001 - döngü tek bir hatada durmasın
                print(f"hata: {exc}", file=sys.stderr)
            time.sleep(args.dongu * 60)
    except KeyboardInterrupt:
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
