"""Tekli liste (Ramazan, 29 Kas t281u): her maçta oranı ≥ --min-oran olan izinli bütün pazar ve kombinasyonlar
arasından EN YÜKSEK kalibre P'li tek seçim; maçlar P'ye göre sıralanır, maç başına 1 seçimle en iyi N verilir.

    python scripts/kupon_kur.py --tekli --min-oran 1.50 --adet 5 [--tarih YYYY-AA-GG]

Kurallar: bütün bahis aileleri aday olabilir; sayısal pazar eşikleri ve sert P ≥ 0,60 tabanı korunur.
Sakat/kadro ve araştırma vetoları geçerlidir.
Her satırda P, oran, neden (aynı maçta en iyi 3 alternatif), form ve kadro/motivasyon notu yazılır.
"""

from __future__ import annotations

import csv
import json
import math
import datetime as dt
import re
from pathlib import Path

from quantfoot.data.fixture_time import ISTANBUL, fixture_time, recorded_kickoff

ROOT = Path(__file__).resolve().parents[1]
FORM_CSV = ROOT / "data" / "form" / "takim_son120_form.csv"
HARD_MIN_P = 0.60
# 5 Ara (Ramazan onayı): kâr tabanı; kalibre P × oran − 1 bunun altındaysa seçim listeye girmez (settings gerekçesi).
from quantfoot.settings import VALUE_PICK_MIN_EV as MIN_EV  # noqa: E402

_FORM: dict[str, dict] = {}


def _key(s: str) -> str:
    tr = str.maketrans("İIıŞşĞğÜüÖöÇç", "iiissgguuoocc")
    s = re.sub(r"[^a-z0-9 ]", " ", (s or "").translate(tr).lower())
    return " ".join(w for w in s.split() if w not in {"fc", "cf", "sc", "ac", "fk", "sk", "cd", "ud", "afc", "u19", "u21", "u23"})


def team_form(name: str) -> dict | None:
    if not _FORM:
        try:
            with FORM_CSV.open(encoding="utf-8") as fh:
                for r in csv.DictReader(fh):
                    _FORM.setdefault(_key(r.get("takim") or r.get("anahtar") or ""), r)
        except OSError:
            return None
    k = _key(name)
    if k in _FORM:
        return _FORM[k]
    cands = [v for kk, v in _FORM.items() if kk and (kk.startswith(k) or k.startswith(kk)) and min(len(k), len(kk)) >= 5]
    return cands[0] if len(cands) == 1 else None


def form_note(home: str, away: str) -> str:
    """Sezon içi son maç formu (data/form/takim_son120_form.csv: son 120 gün, en çok 10 maç)."""
    bits = []
    for lbl, t in (("Ev", home), ("Dep", away)):
        f = team_form(t)
        if not f:
            bits.append(f"{lbl}: form verisi yok")
            continue
        try:
            bits.append(f"{lbl} son {int(float(f['n']))} maç: attı {float(f['at']):.2f}, yedi {float(f['yedi']):.2f} (son maç {f['son_mac']})")
        except (KeyError, ValueError):
            bits.append(f"{lbl}: form verisi eksik")
    return "; ".join(bits)


def context_note(leg: dict) -> str:
    """Kadro/sakatlık (kadro_karar), araştırma notu, ölü maç ve uyarı bayrakları."""
    out = []
    k = leg.get("kadro") or {}
    if k:
        out.append(f"kadro: {k.get('karar', '?')}" + (f" ({k.get('gerekce') or k.get('neden')})" if (k.get("gerekce") or k.get("neden")) else ""))
    a = leg.get("arastirma") or {}
    if a:
        out.append(f"araştırma notu: {a.get('durum', 'yok')}" + (f" ({a.get('gerekce')})" if a.get("gerekce") else ""))
    if (leg.get("iki_ayak") or {}).get("gerekce"):
        out.append(leg["iki_ayak"]["gerekce"])
    if leg.get("dead_rubber"):
        out.append("motivasyon: ölü maç riski")
    if leg.get("flags"):
        out.append("bayrak: " + ", ".join(map(str, leg["flags"][:3])))
    for side in ("home", "away"):
        if leg.get(f"{side}_gk1_out"):
            out.append(f"{'ev' if side == 'home' else 'dep'} 1. kaleci yok")
        if leg.get(f"{side}_top_scorer_out"):
            out.append(f"{'ev' if side == 'home' else 'dep'} gol kralı yok")
    return "; ".join(out) or "kadro/motivasyon notu yok (araştırma yapılmadı)"


def allowed(leg: dict) -> str | None:
    from quantfoot.coupons.coupon_rules import mode_banned_reason
    return mode_banned_reason(leg.get("name") or "", banko=False)  # KG Var tekli listede P ≥ 0,60 ile açık (t287u)


def build_list(pools: list[list[dict]], min_odds: float, n: int) -> list[dict]:
    rows = []
    for pool in pools:
        ok = [x for x in pool if x["odds"] + 1e-9 >= min_odds
              and float(x["p"]) + 1e-12 >= HARD_MIN_P and not allowed(x)
              and float(x["p"]) * x["odds"] - 1 + 1e-12 >= MIN_EV
              and x.get("diagnosis_ok", True)]
        if not ok:
            continue
        ok.sort(key=lambda x: (-float(x["p"]), -x["odds"], x["name"]))
        best = ok[0]
        alts = []
        for x in ok[1:]:
            if x["name"] != best["name"] and x["name"] not in {a["name"] for a in alts}:
                alts.append(x)
            if len(alts) == 3:
                break
        rows.append({**best, "alternatifler": [
            {k: a[k] for k in ("name", "p", "odds", "key", "odds_source", "odds_observed_at", "kickoff_iso") if k in a}
            for a in alts]})
    rows.sort(key=lambda r: (-float(r["p"]), -r["odds"], str(r["code"])))
    return rows[:n]


def to_markdown(date: str, min_odds: float, rows: list[dict], n: int, *,
                candidate_count: int | None = None,
                live_verified: bool = True, as_of: dt.datetime | None = None) -> str:
    ts = (fixture_time(as_of, legacy_istanbul=True) or dt.datetime.now(ISTANBUL)).astimezone(ISTANBUL)
    L = [f"# Tekli liste — {date}, oran ≥ {min_odds:.2f}, en iyi {n}", "",
         f"Üretim: {ts:%Y-%m-%d %H:%M} TSİ. Maç başına 1 seçim; her maçta oranı ≥ {min_odds:.2f} olan "
         "izinli bütün pazarlardan EV ≥ %" + f"{100 * MIN_EV:+.0f}" + " olanlar arasında en yüksek kalibre P seçildi. "
         "Başa baş P = 1 / oran; EV gerçekleşmiş getiri değildir.", "",
         f"Kurala uyan maç: {candidate_count if candidate_count is not None else len(rows)}. Gösterilen: {len(rows)}/{n}.", "",
         "| # | Saat | Maç | Lig | Seçim | Oran | Model P | Başa baş P | EV | Diğer uygun seçimler | Form | Kadro/motivasyon |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    if not live_verified:
        L[2:2] = ["> Canlı Nesine bülteni doğrulanamadı; oynanabilir öneri yok.", ""]
    for i, r in enumerate(rows, 1):
        alts = "; ".join(f"{a['name']} %{100 * a['p']:.0f} @ {a['odds']:.2f}" for a in r["alternatifler"]) or "başka uygun seçim yok"
        home, away = (r["match"].split(" - ", 1) + [""])[:2]
        kickoff = recorded_kickoff(r)
        clock = kickoff.astimezone(ISTANBUL).strftime("%H:%M") if kickoff else "—"
        L.append(f"| {i} | {clock} | {r['match']} | {r['league']} | {r['name']} | {r['odds']:.2f} | %{100 * r['p']:.1f} | "
                 f"%{100/r['odds']:.1f} | %{100*(r['p']*r['odds']-1):+.1f} | {alts} | {form_note(home, away)} | {context_note(r)} |")
    if not rows:
        L.append(f"| — | — | Kurala uyan seçim yok — uygun değer yok (P ≥ %{100 * HARD_MIN_P:.0f} ve EV ≥ "
                 f"%{100 * MIN_EV:+.0f} geçen yok; kural gevşetilmedi) | | | | | | | | | |")
    return "\n".join(L) + "\n"


def _load_cached_matches(date: str, area: Path, refs_path: Path) -> list[dict] | None:
    """Return cached day matches from nesine_global.json when present and not older than references.json."""
    from quantfoot.data.disabled_sources import discard_fotmob_snapshot

    snap = area / date / "nesine_global.json"
    if not snap.is_file():
        return None
    try:
        if refs_path.is_file() and snap.stat().st_mtime + 1.0 < refs_path.stat().st_mtime:
            return None
        payload = discard_fotmob_snapshot(json.loads(snap.read_text(encoding="utf-8")))
    except (OSError, ValueError):
        return None
    rows = payload.get("matches") if isinstance(payload, dict) else None
    return rows if isinstance(rows, list) and rows else None


def run(date: str, min_odds: float, n: int, *, max_price_age_h: float | None = None,
        live_odds: bool = True, fresh_analysis: bool = False) -> Path | None:
    import sys
    sys.path.insert(0, str(ROOT / "scripts"))
    import nesine_kupon as NK
    import nesine_global as NG
    from quantfoot.data import arastirma_notu as AN
    if not math.isfinite(min_odds) or min_odds < NK.MIN_LEG_ODDS:
        raise ValueError("En düşük oran sonlu ve en az 1,20 olmalıdır.")
    max_age = NK.publication_price_age_limit(max_price_age_h)
    matches = None if fresh_analysis else _load_cached_matches(date, Path(NK.AI_AREA), Path(NG.GLOBAL_FILE))
    if matches is None:
        matches, _, _ = NG.analyze_day(dt.date.fromisoformat(date), verbose=False)
    notes = AN.load_day(date, root=NK.AI_AREA / "arastirma", matches=matches)
    now = dt.datetime.now(NK.TSI)
    print(NK.reference_age_line(matches, now, max_age))
    live = {}
    if live_odds:
        # 29 Kas: tekli liste de canlı Nesine oranıyla kurulur; kapanmış pazar/askıdaki seçim listeye girmez.
        live, _ = NK.read_bulletin_odds()
        print(NK.live_odds_note(NK.apply_live_odds(matches, live)))
    now = dt.datetime.now(NK.TSI)
    by_code = {}
    match_by_code = {}
    for m in matches:
        ko = NK.aware_timestamp(m.get("kickoff_iso"))
        if ko is not None:
            by_code[int(m["code"])] = ko
            match_by_code[int(m["code"])] = m
        else:
            m["selections"] = []
    pools = NK.candidates([m for m in matches if m.get("selections")], now, max(1.20, min_odds), HARD_MIN_P, allow_espn=False, keep_all=True,
                          mode="tekli", notes=notes, max_price_age_h=max_age) if live else []
    decision = dt.datetime.now(dt.timezone.utc)
    confirmed = []
    for pool in pools:
        selected = []
        for leg in pool:
            code = int(leg["code"])
            quote = NK.confirmed_quote(live, code, leg.get("key"), by_code.get(code), decision, expected_match=leg["match"])
            if (quote is not None and quote.price == leg["odds"]
                    and NK.publication_reference_fresh(match_by_code[code], leg, decision, max_age)):
                selected.append({**leg, **NK.quote_fields(quote)})
        if selected:
            confirmed.append(selected)
    ranked = build_list(confirmed, min_odds, len(confirmed))
    rows = ranked[:n]
    out = NK.AI_AREA / date / f"tekli_{min_odds:.2f}_{n}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(to_markdown(date, min_odds, rows, n,
                               candidate_count=len(ranked), live_verified=bool(live), as_of=decision.astimezone(NK.TSI)), encoding="utf-8")
    fields = ("code", "match", "name", "key", "p", "odds", "kickoff_iso", "odds_source", "odds_observed_at", "alternatifler")
    data = {"decision_utc": decision.isoformat(), "rows": [{k: row[k] for k in fields} for row in rows]}
    out.with_suffix(".json").write_text(json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False), encoding="utf-8")
    print(out.read_text(encoding="utf-8"))
    print(f"-> {out}")
    return out
