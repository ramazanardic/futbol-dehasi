"""CLV (closing line value) raporu — yalnız QUANTFOOT_AI klasörü.

    QUANTFOOT_AI=claudetahmin python scripts/clv_rapor.py [--gun 21] [--max-kapanis-saat 6]

Ne ölçer (her seçim için):
  * Keskin CLV  = p_kapanış / p_seçim − 1  — aynı keskin kaynağın (Smarkets/Matchbook/Betfair/Pinnacle) marjsız
    fiyatı seçimden sonra bizim yönümüze geldi mi? (> 0: piyasa bize hak verdi; Nesine marjından bağımsız)
  * Nesine CLV  = Nesine oranı × p_kapanış − 1  — aldığımız Nesine oranı adil kapanışa göre değerli miydi?
    (> 0: gerçek beklenen kazanç; Nesine marjı burada içeride)
  * Nesine oran hareketi = alınan oran / Nesine'nin maç önü son oranı − 1 (nesine_history.jsonl varsa)

Seçimler (yeniden yazmadan, mevcut kayıtlardan):
  * <alan>/clv_defteri.jsonl (scripts/clv_defteri.py / gunluk_tahmin.py yazar; kanıtlı açılış fiyatı burada)
  * <alan>/<gün>/mac_tahminleri.csv ana seçimleri ve kuponlar.csv bacakları (defterde olmayanlar)
  * degerlendirme/<gün>.json içindeki yalnız bu AI'nın seçimleri (eski günler; sonuç burada)

Kapanış (maç başlangıcından önceki en geç keskin fiyat):
  * <alan>/<gün>/nesine_history.jsonl — nesine_global'in her çalıştırmadaki doğrudan keskin gözlemi
  * data/global_odds/latest/references.json — çalışma kopyası ve git geçmişindeki her anlık görüntü
  * data/global_odds/latest/season_2627/*.csv — football-data Betfair borsası kapanışı (BFEC)
Keskin CLV için maç önü seçim zamanı ve o anda gözlenmiş aynı kaynak fiyatı gerekir.
Defterdeki açılış yalnız kendi zaman damgasıyla doğrulanır; ilk gözlem seçim fiyatı yerine geçmez.
Yalnız doğrudan fiyatlanan pazarlar (MS, ÇŞ, referansın ana Alt/Üst çizgisi, borsanın doğrudan pazarları) ölçülür;
modelden türetilmiş fiyat kapanış sayılmaz.

Çıktı: <alan>/takip/clv_raporu.md ve clv_raporu.json. Ağ kullanmaz; geçmiş çıktıların üstüne yazmaz.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import math
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any, Iterable

ROOT = Path(__file__).resolve().parents[1]
for _p in (ROOT / "src", ROOT / "scripts"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

from quantfoot.evaluation.auto_learn import market_family  # noqa: E402
from quantfoot.evaluation.clv_ledger import _verified, load_ledger  # noqa: E402
from quantfoot.evaluation.clv_tracker import clv_significance  # noqa: E402
from quantfoot.evaluation.settlement import settle_result  # noqa: E402
from quantfoot.paths import ai_name  # noqa: E402
from quantfoot.settings import SHARP_SOURCE_PREFIXES  # noqa: E402

UTC = dt.timezone.utc
TSI = dt.timezone(dt.timedelta(hours=3))
REF_PATH = "data/global_odds/latest/references.json"
PROB_BINS = ((0.0, 0.55, "< %55"), (0.55, 0.65, "%55–65"), (0.65, 0.75, "%65–75"), (0.75, 1.01, "≥ %75"))
FIXTURE_SIM = 0.80
FIXTURE_HOURS = 3.0
DEFAULT_MAX_CLOSE_HOURS = 6.0
MAX_PAIR_MOVE = 0.25  # aynı keskin kaynakta seçim→kapanış 25 puandan büyük oynama: eşleşme/ayrıştırma hatası


# ---- küçük yardımcılar ---------------------------------------------------------------------------------------------

def _utc(value: Any) -> dt.datetime | None:
    if value is None or value == "":
        return None
    try:
        s = str(value).strip().replace("Z", "+00:00")
        t = value if isinstance(value, dt.datetime) else dt.datetime.fromisoformat(s)
    except (TypeError, ValueError):
        return None
    return t.astimezone(UTC) if t.tzinfo is not None else None


def _f(value: Any) -> float | None:
    try:
        v = float(str(value).replace(",", "."))
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) else None


def _p(value: Any) -> float | None:
    v = _f(value)
    return v if v is not None and 0 < v < 1 else None


def _sharp(source: Any) -> bool:
    return isinstance(source, str) and source.startswith(SHARP_SOURCE_PREFIXES)


def _split_match(match: str) -> tuple[str, str]:
    home, sep, away = str(match or "").partition(" - ")
    return (home.strip(), away.strip()) if sep else ("", "")


def _team_sim(a: str, b: str) -> float:
    from quantfoot.data.oddsmath import _team_sim as sim
    return sim(a, b)


def _read_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


_SCOPE = {"": "", "Ev Sahibi ": "Ev ", "Deplasman ": "Dep ", "1. Yarı ": "İY ", "2. Yarı ": "2Y "}
_DC = {"1-X": "10", "X-2": "02", "1-2": "12"}
_KG = {"Var": "KG Var", "Yok": "KG Yok"}


def nesine_pick_name(text: str) -> str | None:
    """'2,5 Gol Alt/Üst: 2,5 Üst' (değerlendirme biçimi) → '2.5 Üst' (kanonik seçim adı).

    Kapsam (Ev/Dep/İY/2Y) pazar adındadır; yalnız seçim kısmını almak '1. Yarı 1,5 Alt'ı maç 1.5 Alt yapar.
    Tanınmayan pazar kendi adıyla kalır (doğrudan fiyatlanmaz, yalnız sayılır).
    """
    from quantfoot.evaluation.coupon_postmortem import canonical_leg

    raw = str(text or "").strip()
    market, sep, sel = raw.partition(": ")
    if not sep:
        return raw or None
    market, sel = market.strip(), re.sub(r"(\d),(\d)", r"\1.\2", sel.strip())
    try:
        name = canonical_leg(market, sel, None).name
    except Exception:  # noqa: BLE001 — bilinmeyen pazar: aşağıdaki dönüşüm
        name = None
    if name:
        return name
    m = re.fullmatch(r"(Ev Sahibi |Deplasman |1\. Yarı |2\. Yarı |)(?:\d+,\d )?Gol Alt/Üst", market)
    if m and re.fullmatch(r"\d+\.\d (?:Alt|Üst)", sel):
        return _SCOPE[m.group(1)] + sel
    if re.fullmatch(r"(?:Ev Sahibi|Deplasman) 1\.Y Gol Alt/Üst", market) and sel.startswith(("Ev İY ", "Dep İY ")):
        return sel
    if market in ("1. Yarı Karşılıklı Gol", "2. Yarı Karşılıklı Gol") and sel in _KG:
        return _SCOPE[market[:8]] + _KG[sel]
    if market == "1. Yarı Çifte Şans" and sel in _DC:
        return f"İY ÇŞ {_DC[sel]}"
    if market == "1. Yarı Sonucu" and sel in ("1", "X", "2"):
        return f"İY {sel.replace('X', '0')}"
    if market == "Handikaplı Maç Sonucu" and sel.startswith("Hnd("):
        return sel
    return raw


# ---- seçimler ------------------------------------------------------------------------------------------------------

def _pick(**kw) -> dict[str, Any]:
    base = {"date": None, "code": None, "match": "", "league": "", "selection": "", "kupon": False,
            "source": "", "odds_taken": None, "p_model": None, "kickoff": None, "decision_at": None,
            "p_open_ledger": None, "open_source_ledger": None, "open_at_ledger": None, "won": None}
    base.update(kw)
    base["family"] = market_family(base["selection"])
    return base


def _league_index(day_dir: Path) -> dict[int, str]:
    out: dict[int, str] = {}
    takip = _read_json(day_dir / "takip_kayit.json")
    if isinstance(takip, dict):
        for code, rec in takip.items():
            if isinstance(rec, dict) and str(code).isdigit() and rec.get("league"):
                out[int(code)] = rec["league"]
    ng = _read_json(day_dir / "nesine_global.json")
    for m in (ng or {}).get("matches") or [] if isinstance(ng, dict) else []:
        try:
            out.setdefault(int(m["code"]), m.get("league") or "")
        except (KeyError, TypeError, ValueError):
            continue
    return out


def ledger_picks(area: Path) -> list[dict[str, Any]]:
    out = []
    leagues: dict[str, dict[int, str]] = {}
    for rec in load_ledger(area / "clv_defteri.jsonl").values():
        if not _verified(rec):
            continue
        date = str(rec.get("date") or "")
        if date not in leagues:
            leagues[date] = _league_index(area / date)
        code = int(rec["code"])
        decision = _utc(rec.get("decision_utc") or rec.get("snapshot_at"))
        out.append(_pick(
            date=date, code=code, match=rec.get("match") or "", league=leagues[date].get(code, ""),
            selection=str(rec.get("selection") or ""), kupon=rec.get("source_file") == "kuponlar.csv",
            source="defter", odds_taken=_f(rec.get("odds_taken")), p_model=_p(rec.get("p_model")),
            kickoff=_utc(rec.get("kickoff_utc")), decision_at=decision,
            p_open_ledger=_p(rec.get("p_open_sharp")), open_source_ledger=rec.get("ref_source"),
            open_at_ledger=_utc(rec.get("opening_quote_at")),
            won=rec.get("won") if type(rec.get("won")) is bool else None,
        ))
    return out


def csv_picks(area: Path, dates: Iterable[str]) -> list[dict[str, Any]]:
    out = []
    for date in dates:
        day = area / date
        leagues = _league_index(day)
        first_seen = _read_json(day / "tahmin_clv.json")
        first_seen = first_seen if isinstance(first_seen, dict) else {}
        for fname, kupon in (("mac_tahminleri.csv", False), ("kuponlar.csv", True)):
            path = day / fname
            if not path.is_file():
                continue
            with path.open(encoding="utf-8-sig", newline="") as fh:
                for row in csv.DictReader(fh):
                    code_s = str(row.get("nesine_kodu") or "").strip()
                    name = (row.get("secim_adi") or "").strip()
                    odds, p = _f(row.get("nesine_oran")), _p(row.get("olasilik"))
                    if not code_s.isdigit() or not name or odds is None or odds <= 1 or p is None:
                        continue
                    code = int(code_s)
                    seen = first_seen.get(f"{code}|{name}") if not kupon else None
                    decision = _utc(row.get("decision_utc")) if kupon else _utc((seen or {}).get("first_seen"))
                    out.append(_pick(
                        date=date, code=code, match=row.get("mac") or "", league=row.get("lig") or leagues.get(code, ""),
                        selection=name, kupon=kupon, source=fname, odds_taken=odds, p_model=p,
                        kickoff=_utc(row.get("kickoff_iso")), decision_at=decision,
                        p_open_ledger=_p((seen or {}).get("p_market_open")),
                        open_source_ledger=(seen or {}).get("market_source"),
                        open_at_ledger=_utc((seen or {}).get("market_open_at")),
                    ))
    return out


def degerlendirme_picks(root: Path, ai: str) -> tuple[list[dict[str, Any]], dict[tuple[str, int], dict]]:
    """Yalnız etkin AI'nın seçimleri + o günlerin bitmiş skorları (sonuçlandırma için)."""
    picks, results = [], {}
    for path in sorted((root / "degerlendirme").glob("20*.json")):
        payload = _read_json(path)
        if not isinstance(payload, dict):
            continue
        date = str(payload.get("date") or path.stem)
        for code_s, m in (payload.get("matches") or {}).items():
            if not isinstance(m, dict) or not str(code_s).isdigit():
                continue
            code = int(code_s)
            if m.get("ft") is not None and m.get("ht") is not None and not m.get("is_live"):
                results[(date, code)] = {"completed": True, "ht": m["ht"], "ft90": m["ft"]}
            rec = (m.get("picks") or {}).get(ai)
            if not isinstance(rec, dict):
                continue
            name = nesine_pick_name(rec.get("pick") or "")
            odds, p = _f(rec.get("odds")), _p(rec.get("p"))
            if not name or odds is None or odds <= 1 or p is None:
                continue
            kickoff = None
            if re.fullmatch(r"\d{1,2}:\d{2}", str(m.get("kickoff") or "")):
                hh, mm = map(int, m["kickoff"].split(":"))
                kickoff = dt.datetime.fromisoformat(date).replace(hour=hh, minute=mm, tzinfo=TSI).astimezone(UTC)
            picks.append(_pick(
                date=date, code=code, match=m.get("match") or "", league=m.get("league") or "", selection=name,
                source="degerlendirme", odds_taken=odds, p_model=p, kickoff=kickoff,
                won=rec.get("won") if type(rec.get("won")) is bool else None,
            ))
    return picks, results


def merge_picks(*groups: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Bir gün/maç/seçim bir kez sayılır; ilk kayıt fiyat ve zaman kanıtını birlikte taşır."""
    merged: dict[tuple, dict[str, Any]] = {}
    for group in groups:
        for p in group:
            key = (p["date"], p["code"], p["selection"])
            if key not in merged:
                merged[key] = dict(p)
                continue
            cur = merged[key]
            cur["kupon"] = cur["kupon"] or p["kupon"]
            for k in ("league", "kickoff", "won"):
                if cur.get(k) in (None, "") and p.get(k) not in (None, ""):
                    cur[k] = p[k]
    return list(merged.values())


# ---- keskin fiyat gözlemleri ---------------------------------------------------------------------------------------

def history_quotes(area: Path, dates: Iterable[str]) -> dict[tuple[int, str], list[dict[str, Any]]]:
    """nesine_history.jsonl → (kod, seçim) başına zaman sıralı keskin gözlemler ve Nesine oranı."""
    out: dict[tuple[int, str], list[dict[str, Any]]] = defaultdict(list)
    for date in dates:
        path = area / date / "nesine_history.jsonl"
        if not path.is_file():
            continue
        for line in path.read_text(encoding="utf-8").splitlines():
            try:
                snap = json.loads(line)
            except ValueError:
                continue
            ts = _utc(snap.get("ts")) if isinstance(snap, dict) else None
            for code_s, rec in ((snap or {}).get("m") or {}).items() if ts else ():
                kickoff = _utc((rec or {}).get("kickoff_iso"))
                if not str(code_s).isdigit() or not kickoff or ts >= kickoff:
                    continue
                for key, obs in ((rec or {}).get("s") or {}).items():
                    parts = str(key).split("|")
                    if len(parts) != 3 or parts[2] != "0" or not isinstance(obs, list) or len(obs) != 4:
                        continue
                    p, at = _p(obs[1]), _utc(obs[3])
                    if p is None or at is None or at >= kickoff or not _sharp(obs[2]):
                        continue
                    out[(int(code_s), parts[1])].append({"p": p, "at": at, "source": obs[2], "kickoff": kickoff,
                                                         "nesine_odds": _f(obs[0]), "seen": ts, "via": "nesine_history"})
    for v in out.values():
        v.sort(key=lambda q: (q["at"], q["seen"]))
    return out


def _git(args: list[str], repo: Path) -> str | None:
    try:
        return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, encoding="utf-8",
                              timeout=60, check=True).stdout
    except (OSError, subprocess.SubprocessError):
        return None


def reference_snapshots(repo: Path, data_root: Path, since: dt.datetime | None) -> list[dict[str, Any]]:
    """references.json: çalışma kopyası + git geçmişindeki her sürüm (since'ten eskiler atlanır)."""
    payloads = []
    log = _git(["log", "--format=%H %cI", "--", REF_PATH], repo) or ""
    for line in log.splitlines():
        sha, _, stamp = line.partition(" ")
        when = _utc(stamp)
        if since and when and when < since:
            continue
        body = _git(["show", f"{sha}:{REF_PATH}"], repo)
        try:
            payloads.append(json.loads(body)) if body else None
        except ValueError:
            continue
    current = _read_json(data_root / REF_PATH)
    if isinstance(current, dict):
        payloads.append(current)
    refs, seen = [], set()
    for payload in payloads:
        if not isinstance(payload, dict):
            continue
        generated = _utc(payload.get("generated_utc"))
        for r in payload.get("references") or []:
            if not isinstance(r, dict) or not _sharp(r.get("source")):
                continue
            # Borsa satırında fetched_utc yoksa eski (19 Kas sabahı) ayrıştırıcının çıktısıdır: ters/bozuk
            # Alt/Üst ve 1X2 fiyatları içerir, kanıt sayılmaz. football-data satırlarının zamanı dosya zamanıdır.
            if "football-data" not in r["source"] and not r.get("fetched_utc"):
                continue
            kickoff, at = _utc(r.get("kickoff_utc")), _utc(r.get("fetched_utc")) or generated
            if not kickoff or not at or at >= kickoff or not r.get("home") or not r.get("away"):
                continue
            ident = (r["source"], r["home"], r["away"], kickoff, at)
            if ident in seen:
                continue
            seen.add(ident)
            refs.append({**r, "_kickoff": kickoff, "_at": at, "_via": "references.json"})
    return refs


def football_data_closings(data_root: Path) -> list[dict[str, Any]]:
    """football-data sezon CSV'lerindeki Betfair borsası kapanışı (BFEC); saat İngiltere saati (Kasım–Mart: UTC)."""
    out = []
    for f in sorted((data_root / "data" / "global_odds" / "latest" / "season_2627").glob("*.csv")):
        with f.open(encoding="utf-8-sig", newline="") as fh:
            for r in csv.DictReader(fh):
                try:
                    day = dt.datetime.strptime(r["Date"], "%d/%m/%Y")
                    hh, mm = map(int, (r.get("Time") or "").split(":"))
                except (KeyError, ValueError):
                    continue
                x12 = [_f(r.get(f"BFEC{s}")) for s in "HDA"]
                if any(v is None or v <= 1 for v in x12):
                    continue
                ou = [_f(r.get("BFEC>2.5")), _f(r.get("BFEC<2.5"))]
                kickoff = day.replace(hour=hh, minute=mm, tzinfo=UTC)
                out.append({"source": "Betfair Borsası kapanış (football-data)", "league": r.get("Div", ""),
                            "home": r.get("HomeTeam", ""), "away": r.get("AwayTeam", ""), "x12": x12,
                            "ou": [2.5, ou] if all(v and v > 1 for v in ou) else None,
                            "_kickoff": kickoff, "_at": kickoff, "_via": "football-data"})
    return out


def _devig(odds: list) -> list[float] | None:
    from quantfoot.markets.devig import devig
    try:
        return [float(x) for x in devig([float(o) for o in odds], method="power").probabilities]
    except (TypeError, ValueError):
        return None


def ref_probability(ref: dict[str, Any], name: str) -> float | None:
    """Referansın doğrudan fiyatladığı seçimin marjsız olasılığı (modelden türetme yok)."""
    x12 = ref.get("x12")
    if name.startswith(("MS ", "ÇŞ ")) and isinstance(x12, list) and len(x12) == 3:
        p = _devig(x12)
        if not p:
            return None
        table = {"MS 1": p[0], "MS 0": p[1], "MS 2": p[2], "ÇŞ 10": p[0] + p[1], "ÇŞ 02": p[1] + p[2],
                 "ÇŞ 12": p[0] + p[2]}
        return table.get(name)
    ou = ref.get("ou")
    m = re.fullmatch(r"(\d+\.5) (Üst|Alt)", name)
    if m and isinstance(ou, list) and len(ou) == 2 and isinstance(ou[1], list) and len(ou[1]) == 2:
        if _f(ou[0]) is not None and abs(float(ou[0]) - float(m.group(1))) < 1e-9 and all(_f(v) for v in ou[1]):
            p = _devig(ou[1])
            if p:
                return p[0] if m.group(2) == "Üst" else p[1]
    if ref.get("markets"):
        try:
            from nesine_global import direct_probabilities
            return _p(direct_probabilities(ref).get(name))
        except Exception:  # noqa: BLE001 — doğrudan pazar okunamazsa yalnız 1X2/ÇŞ/ana çizgi kalır
            return None
    return None


class RefIndex:
    """Maç adı + başlama saatiyle keskin referans gözlemlerini bulur."""

    def __init__(self, refs: list[dict[str, Any]]):
        self.by_day: dict[dt.date, list[dict[str, Any]]] = defaultdict(list)
        for r in refs:
            self.by_day[r["_kickoff"].date()].append(r)
        self._cache: dict[tuple, list[dict[str, Any]]] = {}

    def fixture(self, home: str, away: str, kickoff: dt.datetime | None, date: str | None) -> list[dict[str, Any]]:
        key = (home, away, kickoff, date)
        if key in self._cache:
            return self._cache[key]
        if kickoff is not None:
            days = {kickoff.date() + dt.timedelta(days=d) for d in (-1, 0, 1)}
        elif date:
            d0 = dt.date.fromisoformat(date)
            days = {d0, d0 + dt.timedelta(days=1)}
        else:
            days = set()
        found = []
        for day in days:
            for r in self.by_day.get(day, ()):
                if kickoff is not None and abs((r["_kickoff"] - kickoff).total_seconds()) > FIXTURE_HOURS * 3600:
                    continue
                if min(_team_sim(home, r["home"]), _team_sim(away, r["away"])) >= FIXTURE_SIM:
                    found.append(r)
        self._cache[key] = found
        return found


# ---- CLV hesabı ----------------------------------------------------------------------------------------------------

def _quotes_for(pick: dict[str, Any], hist: dict, refs: RefIndex) -> list[dict[str, Any]]:
    quotes = list(hist.get((pick["code"], pick["selection"]), ()))
    home, away = _split_match(pick["match"])
    if home and away:
        for r in refs.fixture(home, away, pick["kickoff"], pick["date"]):
            p = ref_probability(r, pick["selection"])
            if p is not None and 0 < p < 1:
                quotes.append({"p": p, "at": r["_at"], "source": r["source"], "kickoff": r["_kickoff"],
                               "nesine_odds": None, "seen": r["_at"], "via": r["_via"]})
    return quotes


def evaluate_pick(pick: dict[str, Any], hist: dict, refs: RefIndex, *, max_close_hours: float,
                  results: dict | None = None, now: dt.datetime | None = None) -> dict[str, Any]:
    row = dict(pick)
    quotes = _quotes_for(pick, hist, refs)
    kickoff = pick["kickoff"] or next((q["kickoff"] for q in quotes), None)
    row["kickoff"] = kickoff
    if row["won"] is None and results is not None:
        res = results.get((pick["date"], pick["code"]))
        outcome = settle_result(pick["selection"], res) if res else None
        row["won"] = outcome.binary if outcome is not None else None
    decision = pick["decision_at"]
    timed_decision = decision is not None and kickoff is not None and decision < kickoff
    close = None
    started = kickoff is not None and (now is None or kickoff <= now)
    if started:
        pre = [q for q in quotes if q["at"] < kickoff and abs((q["kickoff"] - kickoff).total_seconds()) <= 900]
        # Gerçek kapanış (football-data) önce; aynı anda birden çok gözlem varsa en geç görülen
        close = max(pre, key=lambda q: (q["at"], q["via"] == "football-data", q["seen"]), default=None)
    gap = (kickoff - close["at"]).total_seconds() / 3600 if close else None
    row.update(close_p=None, close_source=None, close_at=None, close_gap_h=None, close_via=None,
               open_p=None, open_source=None, open_at=None, open_kind=None,
               clv_sharp=None, clv_nesine=None, nesine_close_odds=None, nesine_move=None,
               reason=None)
    if kickoff is not None and not started:
        row["reason"] = "maç henüz başlamadı"
    elif close is None:
        row["reason"] = "doğrudan keskin fiyat yok" if not quotes else "maç saati/eşleşme yok"
    elif gap > max_close_hours:
        row["reason"] = f"son keskin fiyat maçtan {gap:.0f} sa önce"
    else:
        row.update(close_p=close["p"], close_source=close["source"], close_at=close["at"], close_gap_h=round(gap, 2),
                   close_via=close["via"])
        if not timed_decision:
            row["reason"] = "maç önü seçim zamanı doğrulanmadı"
        elif close["at"] < decision:
            row["reason"] = "seçimden sonra kapanış fiyatı yok"
        else:
            if row["odds_taken"]:
                row["clv_nesine"] = round(row["odds_taken"] * close["p"] - 1, 5)
            before = [q for q in quotes
                      if q["source"] == close["source"] and q["via"] == close["via"]
                      and q["at"] < close["at"] and q["at"] <= q["seen"] <= decision
                      and abs((q["kickoff"] - kickoff).total_seconds()) <= 900]
            opening = max(before, key=lambda q: (q["at"], q["seen"]), default=None)
            kind = "seçim anı"
            open_at = pick["open_at_ledger"]
            if (opening is None and pick["p_open_ledger"] is not None
                    and pick["open_source_ledger"] == close["source"]
                    and open_at is not None and open_at <= decision and open_at < close["at"]):
                opening = {"p": pick["p_open_ledger"], "source": pick["open_source_ledger"], "at": open_at}
                kind = "defter açılışı"
            if opening is None:
                row["reason"] = "seçim anında gözlenmiş keskin fiyat yok"
            elif abs(close["p"] - opening["p"]) > MAX_PAIR_MOVE:
                row["reason"] = "açılış–kapanış farkı > 25 puan (veri hatası şüphesi; keskin CLV sayılmadı)"
            else:
                row.update(open_p=opening["p"], open_source=opening["source"], open_at=opening["at"], open_kind=kind,
                           clv_sharp=round(close["p"] / opening["p"] - 1, 5))
    if started and timed_decision and row["odds_taken"]:
        nesine = [q for q in hist.get((pick["code"], pick["selection"]), ())
                  if q["nesine_odds"] and q["nesine_odds"] > 1 and decision <= q["seen"] < kickoff
                  and abs((q["kickoff"] - kickoff).total_seconds()) <= 900]
        last = max(nesine, key=lambda q: q["seen"], default=None)
        if last:
            row["nesine_close_odds"] = last["nesine_odds"]
            row["nesine_move"] = round(row["odds_taken"] / last["nesine_odds"] - 1, 5)
    return row


def prob_bin(p: float | None) -> str:
    for lo, hi, label in PROB_BINS:
        if p is not None and lo <= p < hi:
            return label
    return "bilinmiyor"


def group_stats(rows: list[dict[str, Any]]) -> dict[str, Any]:
    sharp = [r["clv_sharp"] for r in rows if r["clv_sharp"] is not None]
    nes = [r["clv_nesine"] for r in rows if r["clv_nesine"] is not None]
    settled = [r for r in rows if type(r["won"]) is bool]
    pnl = [(r["odds_taken"] - 1) if r["won"] else -1.0 for r in settled if r["odds_taken"]]

    def mean(v):
        return round(sum(v) / len(v), 5) if v else None

    def pos(v):
        return round(sum(x > 0 for x in v) / len(v), 4) if v else None

    return {"n": len(rows), "n_kapanis": len(nes), "n_keskin": len(sharp),
            "keskin_clv": mean(sharp), "keskin_pozitif": pos(sharp),
            "nesine_clv": mean(nes), "nesine_pozitif": pos(nes),
            "n_sonuc": len(settled), "tutma": mean([float(r["won"]) for r in settled]),
            "p_ort": mean([r["p_model"] for r in settled if r["p_model"] is not None]),
            "roi": mean(pnl)}


def significance(rows: list[dict[str, Any]], field: str) -> dict[str, Any]:
    vals = [(r[field], (r["date"], r["code"])) for r in rows if r[field] is not None]
    if not vals:
        return {"n": 0}
    rep = clv_significance([v for v, _ in vals], groups=[g for _, g in vals]).__dict__
    return {k: rep.get(k) for k in ("n", "n_units", "mean_clv", "median_clv", "positive_rate", "t_stat",
                                    "p_value_one_sided", "ci_95_low", "ci_95_high")}


def build_report(area: Path, root: Path, repo: Path, ai: str, *, days: int | None, max_close_hours: float,
                 now: dt.datetime | None = None) -> dict[str, Any]:
    today = (now or dt.datetime.now(UTC)).astimezone(TSI).date()
    cutoff = (today - dt.timedelta(days=days)).isoformat() if days else "0000"
    day_dirs = sorted(p.name for p in area.glob("20??-??-??") if p.is_dir() and p.name >= cutoff)
    ded, results = degerlendirme_picks(root, ai)
    picks = merge_picks(ledger_picks(area), csv_picks(area, day_dirs), ded)
    picks = [p for p in picks if p["date"] and cutoff <= p["date"] <= today.isoformat()]
    first = min((p["date"] for p in picks), default=None)
    since = dt.datetime.fromisoformat(first).replace(tzinfo=UTC) - dt.timedelta(days=3) if first else None
    refs = RefIndex(reference_snapshots(repo, root, since) + football_data_closings(root))
    hist = history_quotes(area, sorted({p["date"] for p in picks} | set(day_dirs)))
    now = now or dt.datetime.now(UTC)
    rows = [evaluate_pick(p, hist, refs, max_close_hours=max_close_hours, results=results, now=now) for p in picks]
    rows.sort(key=lambda r: (r["date"], r["kickoff"] or dt.datetime.max.replace(tzinfo=UTC), r["match"], r["selection"]))

    def grouped(key) -> dict[str, Any]:
        g: dict[str, list] = defaultdict(list)
        for r in rows:
            g[key(r)].append(r)
        return {k: group_stats(v) for k, v in sorted(g.items(), key=lambda kv: (-len(kv[1]), kv[0]))}

    return {
        "ai": ai, "built": dt.datetime.now(TSI).isoformat(timespec="minutes"), "max_close_hours": max_close_hours,
        "dates": sorted({r["date"] for r in rows}),
        "overall": group_stats(rows),
        "significance": {"keskin": significance(rows, "clv_sharp"), "nesine": significance(rows, "clv_nesine")},
        "by_role": {"Tüm seçimler": group_stats(rows), "Kupon bacakları": group_stats([r for r in rows if r["kupon"]]),
                    "Kupon dışı": group_stats([r for r in rows if not r["kupon"]])},
        "by_family": grouped(lambda r: r["family"]),
        "by_league": grouped(lambda r: r["league"] or "bilinmiyor"),
        "by_prob": grouped(lambda r: prob_bin(r["p_model"])),
        "by_date": grouped(lambda r: r["date"]),
        "by_close_via": grouped(lambda r: r["close_via"] or "kapanış yok"),
        "by_result": grouped(lambda r: {True: "tuttu", False: "tutmadı"}.get(r["won"], "sonuç yok")),
        "missing_reasons": dict(sorted(
            {k: sum(1 for r in rows if r["reason"] == k) for k in {r["reason"] for r in rows if r["reason"]}}.items(),
            key=lambda kv: -kv[1])),
        "nesine_move": group_stats([r for r in rows if r["nesine_move"] is not None])
        | {"ort_hareket": (lambda v: round(sum(v) / len(v), 5) if v else None)(
            [r["nesine_move"] for r in rows if r["nesine_move"] is not None])},
        "rows": rows,
    }


# ---- yazım ---------------------------------------------------------------------------------------------------------

def _pct(v: float | None, signed: bool = True) -> str:
    if v is None:
        return "—"
    return f"{v * 100:+.1f}%" if signed else f"{v * 100:.0f}%"


def _table(title: str, groups: dict[str, Any], limit: int | None = None, min_n: int = 1) -> list[str]:
    lines = [f"### {title}", "",
             "| Grup | Seçim | Kapanışlı | Keskin CLV | Keskin + | Nesine CLV | Nesine + | Sonuçlu | Tutma | Ort. p | ROI |",
             "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    shown = 0
    for name, s in groups.items():
        if s["n"] < min_n:
            continue
        if limit is not None and shown >= limit:
            break
        shown += 1
        lines.append(f"| {name} | {s['n']} | {s['n_kapanis']} | {_pct(s['keskin_clv'])} (n={s['n_keskin']}) | "
                     f"{_pct(s['keskin_pozitif'], False)} | {_pct(s['nesine_clv'])} | {_pct(s['nesine_pozitif'], False)} | "
                     f"{s['n_sonuc']} | {_pct(s['tutma'], False)} | {_pct(s['p_ort'], False)} | {_pct(s['roi'])} |")
    return lines + [""]


def _verdict(report: dict[str, Any]) -> list[str]:
    sk, sn = report["significance"]["keskin"], report["significance"]["nesine"]
    units_k, units_n = sk.get("n_units") or 0, sn.get("n_units") or 0
    out = []
    if not units_n:
        return ["- Henüz kapanış fiyatı bulunan seçim yok: değer bulup bulmadığı **ölçülemiyor**."]
    out.append(f"- Nesine CLV ortalaması {_pct(sn.get('mean_clv'))} ({sn.get('n')} seçim, {units_n} maç); "
               f"pozitif oran {_pct(sn.get('positive_rate'), False)}. "
               + ("Ortalama negatif: aldığımız Nesine oranları adil kapanışın altında — marj beklenen kazancı yiyor."
                  if (sn.get("mean_clv") or 0) < 0 else "Ortalama pozitif: alınan oranlar adil kapanışın üstünde."))
    if units_k:
        out.append(f"- Keskin CLV ortalaması {_pct(sk.get('mean_clv'))} ({sk.get('n')} seçim, {units_k} maç); "
                   f"pozitif oran {_pct(sk.get('positive_rate'), False)}. Bu, keskin piyasanın seçimden sonra bizim "
                   "yönümüze gelip gelmediğini gösterir (Nesine marjından bağımsız).")
    p = sk.get("p_value_one_sided") if units_k else sn.get("p_value_one_sided")
    if p is None:
        out.append("- İstatistiksel çıkarım için bağımsız maç sayısı ya da değişkenlik yetersiz.")
    else:
        out.append(f"- Tek yönlü p = {p:.3g} (maç bazında). p < 0,05 ve en az ~200 maç olmadan kesin hüküm verilmez.")
    if max(units_k, units_n) < 200:
        out.append(f"- Güven: **düşük** — {max(units_k, units_n)} maç. ±1 puan CLV'yi ayırt etmek için kabaca "
                   "200–300 bağımsız maç gerekir; o sayıya ulaşınca rapora tekrar bakın.")
    return out


def render_markdown(report: dict[str, Any]) -> str:
    o = report["overall"]
    lines = [f"# CLV raporu — {report['ai']}", "",
             f"Oluşturma: {report['built']} · Günler: {', '.join(report['dates']) or '—'} · "
             f"Kapanış en fazla maçtan {report['max_close_hours']:g} sa önce",
             "",
             "**Keskin CLV** = p_kapanış / p_seçim − 1 (aynı keskin kaynak; > 0: piyasa sonradan bizim yönümüze geldi). "
             "**Nesine CLV** = Nesine oranı × p_kapanış − 1 (> 0: alınan oran adil kapanıştan değerli). "
             "Yalnız maç önü seçim zamanı kayıtlı ve doğrudan fiyatlanan pazarlar ölçülür.", "",
             "## Kısa hüküm", "", *_verdict(report), "",
             "## Genel", "",
             f"- Seçim: {o['n']} · Nesine CLV ölçülen: {o['n_kapanis']} · keskin açılış–kapanış çifti: {o['n_keskin']} · "
             f"sonuçlu: {o['n_sonuc']} (tutma {_pct(o['tutma'], False)}, ort. p {_pct(o['p_ort'], False)}, "
             f"düz ROI {_pct(o['roi'])})"]
    for label, s in (("Keskin", report["significance"]["keskin"]), ("Nesine", report["significance"]["nesine"])):
        if s.get("n"):
            ci = (f", %95 GA [{_pct(s['ci_95_low'])}, {_pct(s['ci_95_high'])}]" if s.get("ci_95_low") is not None else "")
            tp = (f", t={s['t_stat']:.2f}, p={s['p_value_one_sided']:.3g}" if s.get("p_value_one_sided") is not None else "")
            lines.append(f"- {label} CLV: ort {_pct(s['mean_clv'])}, medyan {_pct(s['median_clv'])}, "
                         f"pozitif {_pct(s['positive_rate'], False)} ({s['n']} seçim / {s['n_units']} maç{tp}{ci})")
    nm = report["nesine_move"]
    if nm["n"]:
        lines.append(f"- Nesine açılış→kapanış: alınan oran Nesine'nin maç önü son oranından ortalama "
                     f"{_pct(nm['ort_hareket'])} ({nm['n']} seçim; > 0: Nesine oranı sonradan düştü)")
    if report["missing_reasons"]:
        lines.append("- Ölçümü sınırlayan nedenler: " + ", ".join(f"{k}: {v}" for k, v in report["missing_reasons"].items()))
    lines.append("")
    lines += _table("Rol: kupon bacağı ve tüm seçimler", report["by_role"], min_n=0)
    lines += _table("Pazar ailesi", report["by_family"])
    lines += _table("Olasılık dilimi (model p)", report["by_prob"])
    lines += _table("Sonuç", report["by_result"])
    lines += _table("Lig (en çok kapanışlı 20, en az 1 kapanış)",
                    dict(sorted(((k, v) for k, v in report["by_league"].items() if v["n_kapanis"]),
                                key=lambda kv: (-kv[1]["n_kapanis"], kv[0]))), limit=20)
    lines += _table("Gün", report["by_date"])
    lines += _table("Kapanış kaynağı", report["by_close_via"])
    lines += ["## Kapanışlı seçimler", "",
              "| Gün | Maç | Seçim | Rol | Oran | p model | p seçim | p kapanış | Keskin CLV | Nesine CLV | Kapanış | Sonuç |",
              "|---|---|---|---|---:|---:|---:|---:|---:|---:|---|---|"]
    for r in report["rows"]:
        if r["close_p"] is None:
            continue
        res = {True: "✓", False: "✗"}.get(r["won"], "—")
        lines.append(
            f"| {r['date']} | {r['match']} | {r['selection']} | {'kupon' if r['kupon'] else 'ana'} | {r['odds_taken']:.2f} | "
            f"{_pct(r['p_model'], False)} | {_pct(r['open_p'], False) if r['open_p'] else '—'} | {_pct(r['close_p'], False)} | "
            f"{_pct(r['clv_sharp'])} | {_pct(r['clv_nesine'])} | {r['close_source']} −{r['close_gap_h']:.1f} sa | {res} |")
    lines += ["", "Kaynak: scripts/clv_rapor.py (ağ kullanmaz). Yeniden üretmek için: "
              "`QUANTFOOT_AI=<klasör> python scripts/clv_rapor.py`", ""]
    return "\n".join(lines)


def _jsonable(v: Any) -> Any:
    if isinstance(v, dt.datetime):
        return v.isoformat()
    if isinstance(v, dict):
        return {k: _jsonable(x) for k, x in v.items()}
    if isinstance(v, list):
        return [_jsonable(x) for x in v]
    return v


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="CLV raporu (yalnız QUANTFOOT_AI klasörü; ağ yok)")
    ap.add_argument("--gun", type=int, default=None, help="Yalnız son N gün (varsayılan: eldeki tüm günler)")
    ap.add_argument("--max-kapanis-saat", type=float, default=DEFAULT_MAX_CLOSE_HOURS,
                    help="Kapanış sayılacak son keskin fiyatın maçtan en fazla kaç saat önce olabileceği")
    ap.add_argument("--kok", type=Path, default=ROOT,
                    help="Veri kökü (tahminler/, degerlendirme/, data/); varsayılan bu depo")
    args = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ai = ai_name()
    root = args.kok.resolve()
    area = root / "tahminler" / ai
    report = build_report(area, root, ROOT, ai, days=args.gun, max_close_hours=args.max_kapanis_saat)
    out_dir = area / "takip"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "clv_raporu.md").write_text(render_markdown(report), encoding="utf-8")
    (out_dir / "clv_raporu.json").write_text(json.dumps(_jsonable(report), ensure_ascii=False, indent=1), encoding="utf-8")
    o, sk, sn = report["overall"], report["significance"]["keskin"], report["significance"]["nesine"]
    print(f"[clv] {ai}: {o['n']} seçim, {o['n_kapanis']} kapanışlı ({sn.get('n_units') or 0} maç), "
          f"keskin CLV {_pct(sk.get('mean_clv'))}, Nesine CLV {_pct(sn.get('mean_clv'))} → {out_dir / 'clv_raporu.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
