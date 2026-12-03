"""Tekli liste (Ramazan, 29 Kas t281u): her maçta oranı ≥ --min-oran olan izinli bütün pazar ve kombinasyonlar
arasından EN YÜKSEK kalibre P'li tek seçim; maçlar P'ye göre sıralanır, maç başına 1 seçimle en iyi N verilir.

    python scripts/kupon_kur.py --tekli --min-oran 1.50 --adet 5 [--tarih YYYY-AA-GG]

Kurallar: çifte şans ve 0.5/1.5 Alt (bütün versiyonları) yasak; KURALLAR §6 yasakları (beraberlik, KG, takım golü,
handikap, skor, İY/MS …) aynen geçerli; pazar politikası (data/calibration/pazar_politikasi.json) hedef-oran eşikleri
ve kapalı ligleri uygulanır; sert taban P ≥ 0,60. Sakat/kadro veto ve araştırma notu veto bacakları zaten havuza girmez.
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
         "izinli bütün pazarlardan en yüksek kalibre P seçildi. Başa baş P = 1 / oran; EV gerçekleşmiş getiri değildir.", "",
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
        L.append("| — | — | Kurala uyan seçim yok (kural gevşetilmedi) | | | | | | | | | |")
    return "\n".join(L) + "\n"


def run(date: str, min_odds: float, n: int, *, max_price_age_h: float | None = None,
        live_odds: bool = True) -> Path | None:
    import sys
    sys.path.insert(0, str(ROOT / "scripts"))
    import nesine_kupon as NK
    from nesine_global import analyze_day
    from quantfoot.data import arastirma_notu as AN
    if not math.isfinite(min_odds) or min_odds < NK.MIN_LEG_ODDS:
        raise ValueError("En düşük oran sonlu ve en az 1,20 olmalıdır.")
    max_age = NK.MAX_PRICE_AGE_H if max_price_age_h is None else float(max_price_age_h)
    if not 0 < max_age <= NK.MAX_PRICE_AGE_OVERRIDE_CAP_H:
        raise ValueError("Referans fiyat yaşı sınır dışı.")
    matches, _, _ = analyze_day(dt.date.fromisoformat(date), verbose=False)
    notes = AN.load_day(date, root=NK.AI_AREA / "arastirma")
    now = dt.datetime.now(NK.TSI)
    if max_age > NK.MAX_PRICE_AGE_H + 1e-9:
        print(NK.stale_override_warning(max_age))
    print(NK.reference_age_line(matches, now, max_age))
    live = {}
    if live_odds:
        # 29 Kas: tekli liste de canlı Nesine oranıyla kurulur; kapanmış pazar/askıdaki seçim listeye girmez.
        live, _ = NK.read_bulletin_odds()
        print(NK.live_odds_note(NK.apply_live_odds(matches, live)))
    now = dt.datetime.now(NK.TSI)
    by_code = {}
    for m in matches:
        ko = NK.aware_timestamp(m.get("kickoff_iso"))
        if ko is not None:
            by_code[int(m["code"])] = ko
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
            quote = NK.confirmed_quote(live, code, leg.get("key"), by_code.get(code), decision)
            if quote is not None and quote.price == leg["odds"]:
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
