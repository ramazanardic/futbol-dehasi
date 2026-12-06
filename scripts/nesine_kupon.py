"""Nesine kuponu: olasılıklar global keskin fiyattan, toplam oran Nesine oranlarından.

    python scripts/nesine_kupon.py --hedef 10              # en çok 7 maç, her bacak ≥ %55 ve ≥ 1.20
    python scripts/nesine_kupon.py --hedef 5 --adet 3 --max-mac 6 --min-oran 1.20

Kural:
  * Her seçimin tutma olasılığı global referanstan gelir (Pinnacle → Smarkets → Betfair borsası;
    ESPN yalnızca --espn ile). Bkz. scripts/nesine_global.py.
  * Kupon oranı NESİNE oranlarının çarpımıdır: "10 oranlık kupon" Nesine'de oynanınca 10'u geçer.
  * Hedef orana ulaşan kuponlar arasında global birleşik tutma olasılığı en yüksek olan seçilir.
    log P(kupon) = Σ log(1 + EV_i) − log(Nesine oranı) olduğundan bu, Nesine'nin en az kestiği
    (global fiyata en yakın ya da üstünde ödediği) bacakları seçmek demektir.
  * Maç başına tek seçim; Nesine MBS kuralı (kupondaki maç sayısı ≥ bacakların en büyük MBS'i).
  * Logaritmik hedef ve olasılıkla tamsayılı optimizasyon. Dilimleme yok; geçersiz kupon yayımlanmaz.

Not: Aynı hedef oran için daha az maç genellikle daha yüksek tutma olasılığı verir, çünkü her ek maç
Nesine marjını yeniden ekler. Kombine isteniyorsa --min-mac ve --min-olasilik ile sınırlanır
(ör. --min-mac 4 --min-olasilik 0.60: en az 4 maç, her bacak en az %60).

Uyarı: Nesine marjı pazarların çoğunda ~%20'dir; kupon EV'si bu yüzden genellikle negatiftir.
Bu araç kayıp beklentisini en aza indirir, kazanç garanti etmez.
"""

from __future__ import annotations

import argparse
from collections.abc import Callable, Iterator
import datetime as dt
import json
import math
import os
import re
from functools import lru_cache
from itertools import product
from pathlib import Path
import sys
from typing import NamedTuple

# Windows: a redirected stdout uses the ANSI code page (cp1254), where "≥" in the help text and messages crashes.
for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure") and (_stream.encoding or "").lower().replace("-", "") != "utf8":
        _stream.reconfigure(encoding="utf-8", errors="replace")

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nesine_global import DAILY, GLOBAL_FILE, MAX_PLAUSIBLE_EV, PRICED, TSI, analyze_day, is_sharp_source, selection_key  # noqa: E402
_DEFAULT_ANALYZE_DAY = analyze_day
from kupon_dosyalari import STAGE_ENV, build_coupon_files, coupon_group as coupon_group, meets_total, publish_coupon_files, staging_area  # noqa: E402
import kupon_calisma_kaydi as RK  # noqa: E402
from quantfoot.data.fixture_time import fixture_teams, teams_from_match  # noqa: E402
from quantfoot.data.probability_consistency import BTTS_EVENTS, btts_conflicts, canonical_btts  # noqa: E402
from quantfoot.paths import ai_name  # noqa: E402

from quantfoot.data import arastirma_notu as AN  # noqa: E402
from quantfoot.data.kadro_kontrol import kadro_karar  # noqa: E402
from quantfoot.data.iki_ayak import iki_ayak_karar  # noqa: E402
from quantfoot.coupons.coupon_rules import selection_bias_shrink  # noqa: E402
from quantfoot.data.nesine import fetch_bulletin, parse_bulletin  # noqa: E402
from quantfoot.evaluation.auto_learn import calibrated_probability, calibration_sigma_adjustment, load_live_calibration  # noqa: E402
from quantfoot.evaluation.clv_ledger import MAX_REF_AGE, direct_quote_identity  # noqa: E402
from quantfoot.evaluation.coupon_history import coupon_is_published  # noqa: E402
from quantfoot.settings import HIGH_TARGET as SETTINGS_HIGH_TARGET  # noqa: E402
from quantfoot.settings import MAX_LEGS as SETTINGS_MAX_LEGS  # noqa: E402
from quantfoot.settings import MAX_LEGS_HIGH as SETTINGS_MAX_LEGS_HIGH  # noqa: E402
from quantfoot.settings import MAX_PRICE_AGE_H as SETTINGS_MAX_PRICE_AGE_H  # noqa: E402
from quantfoot.settings import MIN_LEG_ODDS as SETTINGS_MIN_LEG_ODDS  # noqa: E402
from quantfoot.evaluation.settlement import settle_selection  # noqa: E402
from quantfoot.evaluation.forecast_timing import aware_timestamp  # noqa: E402
from quantfoot.markets.market_calibration import calibrate_market_probability, load_market_calibration  # noqa: E402
from quantfoot.markets.market_diagnosis import diagnose_selection  # noqa: E402
from quantfoot.markets.families import family_rule, leg_min_ev  # noqa: E402
from quantfoot.settings import BANKO_MAX_COUPONS_PER_MATCH, HARD_MARKET_MIN_EV, HARD_MARKET_SIGMA_ADD  # noqa: E402
from quantfoot.coupons.coupon_rules import MIN_CALIBRATED_P, would_violate  # noqa: E402
from quantfoot.coupons.pazar_politikasi import policy_reason  # noqa: E402
from quantfoot.coupons.target_optimizer import (  # noqa: E402
    TARGET_ODDS_HARD_MIN_P,
    TARGET_ODDS_PREFER_MIN_P,
    comparison_markdown,
    diversity_markdown,
    plan_target_coupon,
    unreachable_message,
)
from quantfoot.strategy import kupon_modu as KM  # noqa: E402
from quantfoot.strategy.coupon_builder import (  # noqa: E402
    _conflicting_selections,
    is_cup_competition,
    is_main_market_selection,
    is_uncalibrated_competition,
)

MID_GLOBAL_PREFIXES = ("OddsMath (", "OddsPapi (", "API-Football (")
MID_GLOBAL_MIN_PROB = 0.62  # researched mid-tier global books (e.g. Marathonbet/1XBET) must clear >= 62%


def _has_full_research(m: dict, note: dict | None = None) -> bool:
    """True when ESPN, Transfermarkt, user absence file, or an AI web-research note covers the match."""
    return AN.has_full_research(m, note)
MIN_LEG_ODDS = SETTINGS_MIN_LEG_ODDS  # user rule: never a selection below 1.20
MAX_LEGS = SETTINGS_MAX_LEGS  # user rule (19 Nov): at most 7 matches per coupon
HIGH_TARGET = SETTINGS_HIGH_TARGET   # user rule (20 Nov): from a 20x minimum upwards a coupon may have up to 8 matches
MAX_LEGS_HIGH = SETTINGS_MAX_LEGS_HIGH

# Single-family coupons (user request, 20 Nov): only that bet family, each coupon still >= its minimum odds.
FAMILIES = {
    "karma": "bütün bahis aileleri karışık",
    "iyms": "yalnız İlk Yarı / Maç Sonucu (1/1, 1/0, 1/2, 0/1, 0/0, 0/2, 2/1, 2/0, 2/2)",
    "altust": "yalnız maç sonu toplam gol Alt/Üst (0,5 – 6,5)",
    "kg": "yalnız Karşılıklı Gol Var / Yok",
    "ms12": "yalnız Maç Sonucu 1 ya da 2 (beraberlik yok)",
    "iyx": "ilk yarı beraberlik",
    "msx": "maç sonu beraberlik",
    "iki_yari_kg": "iki yarıda da karşılıklı gol",
    "yuksek_gol": "yüksek gol beklentisi — maç toplam gol Üst",
    "iyms_donus": "İY/MS 1/2, 2/1",
    "iyms_devam": "İY/MS 1/1, 2/2, 0/2, 0/1",
}
_ALTUST = re.compile(r"^\d\.5 (Alt|Üst)$")
FAMILY_MIN_PROB = {"iyms": 0.30}  # an HT/FT leg is rarely above 55 %; the coupon still maximises the joint probability


def in_family(name: str, family: str) -> bool:
    if family == "iyms":
        return name.startswith("İY/MS ")
    if family == "altust":
        return bool(_ALTUST.match(name))
    if family == "kg":
        return name in ("KG Var", "KG Yok")
    if family == "ms12":
        return name in ("MS 1", "MS 2")
    if family == "yuksek_gol":
        return bool(_ALTUST.fullmatch(name)) and name.endswith(" Üst")
    named = {
        "iyx": ("İY X", "İY 0"),
        "msx": ("MS 0", "MS X"),
        "iki_yari_kg": ("İki Yarıda KG Var",),
        "iyms_donus": ("İY/MS 1/2", "İY/MS 2/1"),
        "iyms_devam": ("İY/MS 1/1", "İY/MS 2/2", "İY/MS 0/2", "İY/MS 0/1"),
    }
    return name in named[family] if family in named else family == "karma"


def max_legs_for(target: float) -> int:
    return MAX_LEGS_HIGH if target >= HIGH_TARGET - 1e-9 else MAX_LEGS


MAX_PRICE_AGE_H = SETTINGS_MAX_PRICE_AGE_H  # global price older than this is not used in coupons


def publication_price_age_limit(value: float | None = None) -> float:
    """A publication caller may tighten but never extend reference freshness."""
    try:
        limit = MAX_PRICE_AGE_H if value is None else float(value)
    except (TypeError, ValueError, OverflowError):
        limit = math.nan
    if isinstance(value, bool) or not 0 < limit <= MAX_PRICE_AGE_H:
        raise ValueError(f"--max-fiyat-yasi pozitif ve en fazla {MAX_PRICE_AGE_H:g} saat olmalı. "
                         "Eski referansla kupon veya tekli yayımlanmaz.")
    return limit


def price_age_hours(m: dict, now: dt.datetime, selection: dict | None = None) -> float | None:
    """Age of the oldest actual quote; explicit invalid provenance never falls back."""
    if now.utcoffset() is None:
        return None
    owner = selection if selection is not None and "reference_members" in selection else m
    if "reference_members" in owner:
        members = owner["reference_members"]
        if not isinstance(members, list) or not members or any(
            not isinstance(x, dict) or not isinstance(x.get("source"), str) or not x["source"].strip()
            for x in members
        ):
            return None
        timestamps = [x.get("at") for x in members]
    else:
        timestamps = [(selection or {}).get("ref_fetched_utc", m.get("ref_fetched_utc"))]
    ages = []
    for value in timestamps:
        if not isinstance(value, str) or not value:
            return None
        try:
            stamp = dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
            if stamp.utcoffset() is None:
                return None
            ages.append((now - stamp).total_seconds() / 3600)
        except (TypeError, ValueError, OverflowError):
            return None
    return min(ages) if min(ages) < 0 else max(ages)


def fmt_ref_age(age_h: float | None) -> str:
    if age_h is None or age_h < 0:
        return "doğrulanamadı"
    txt = f"{age_h:.1f} sa"
    return f"⚠ {txt}" if age_h > MAX_PRICE_AGE_H + 1e-9 else txt


def reference_age_line(matches: list[dict], now: dt.datetime, max_age: float) -> str:
    """Fiyatlı maçların keskin referans yaşı özeti (en genç / en yaşlı) ve kullanılan sınır."""
    ages = [a for m in matches if m.get("status") == "fiyatlandı" and (a := price_age_hours(m, now)) is not None and a >= 0]
    if not ages:
        return f"Referans fiyat yaşı: bilinmiyor (sınır {max_age:g} saat)."
    return (f"Referans (keskin) fiyat yaşı: en genç {min(ages):.1f} sa, en yaşlı {max(ages):.1f} sa; kupon sınırı "
            f"{max_age:g} sa (varsayılan {MAX_PRICE_AGE_H:g}). {sum(a <= max_age for a in ages)}/{len(ages)} maç sınır içinde.")


def publication_reference_fresh(match: dict, leg: dict, decision: dt.datetime, max_age_h: float) -> bool:
    """Re-check the oldest contributing quote at the actual decision time."""
    age = price_age_hours(match, decision, leg)
    return age is not None and 0 <= age <= publication_price_age_limit(max_age_h)


def match_context(m: dict) -> str:
    """Short research summary of a match for the coupon's reasoning column."""
    r = m.get("research") or {}
    parts = []
    teams = r.get("teams") or {}
    for side, label in (("home", "Ev"), ("away", "Dep")):
        t = teams.get(side) or {}
        bits = []
        if t.get("form"):
            bits.append(f"form {t['form']}")
        tab = t.get("table") or {}
        if tab.get("rank"):
            bits.append(f"{int(tab['rank'])}./{tab['size']}")
        ua = (r.get("user_absences") or {}).get(side) or {}
        n_inj, n_card = len(ua.get("injuries") or []), len(ua.get("cards") or [])
        if n_inj or n_card:
            bits.append(f"{n_inj} sakat, {n_card} cezalı" + (" (kaleci yok)" if ua.get("gk_out") else ""))
        tm = (r.get("tm_absences") or {}).get(side) or {}
        if tm:
            crit_n = len(tm.get("critical_absences") or [])
            if tm.get("gk1_out"):
                bits.append("TM: 1. kaleci eksik")
            elif tm.get("top_scorer_out"):
                bits.append("TM: golcü eksik")
            elif crit_n:
                bits.append(f"TM: {crit_n} kilit eksik")
        la = [x for x in t.get("likely_absent") or [] if "rotasyon" not in x["reason"]]
        if la:
            bits.append(f"son kadroda yok: {', '.join(x['name'] for x in la[:2])}")
        if bits:
            parts.append(f"{label}: {', '.join(bits)}")
    if r.get("flags"):
        parts.append("⚠ " + "; ".join(r["flags"]))
    return " · ".join(parts)


def leg_reason(leg: dict) -> str:
    if leg.get("korner_modeli"):
        src = "ileri-yürüyen kalibre korner modeli, data/matches.csv"
    else:
        src = "kendi borsa fiyatı" if leg.get("direct") else "global 1X2+Alt/Üst'ten gol modeli"
    text = f"Global olasılık %{leg['p'] * 100:.0f} ({src}, {leg['reference']}); adil oran {1 / leg['p']:.2f}, Nesine {leg['odds']:.2f}"
    if leg.get("scores"):
        text += " · bu bacakla uyumlu en olası skorlar: " + ", ".join(f"{sc} %{p * 100:.1f}" for sc, p in leg["scores"])
    text += f" · {leg['context']}" if leg.get("context") else ""
    return text + research_note_text(leg)


def research_notes_section(notes: dict, matches: list[dict]) -> list[str]:
    """Rapor başı: nota göre elenen bacaklar ve not kapsamı (notu olmayan maçlar için davranış değişmez)."""
    by_code = {str(m["code"]): m for m in matches}
    mine = {c: n for c, n in (notes or {}).items() if c in by_code and AN.matches_fixture(n, by_code[c])}
    if not mine:
        return [
            f"> Bu gün için araştırma notu yok (tahminler/{os.environ.get('QUANTFOOT_AI') or '<ai>'}/arastirma/): bacaklar yalnız modelle seçildi; not yoksa kural değişmez.",
            "",
        ]
    out = [f"> Araştırma notu: {len(mine)} maç için var (veto = bacak kupona girmez, uyarı = işaretlenir; not olasılığı yükseltemez)."]
    for c, n in mine.items():
        for d in n.get("bacak_kararlari") or []:
            if d.get("karar") == "veto":
                out.append(f"> - VETO: {n['mac']['ev']} - {n['mac']['dep']} · {d['secim']} — {d.get('gerekce')}")
    return out + [""]


def research_note_text(leg: dict) -> str:
    """Rapor eki: araştırma notu kararı (uyarı işaretlenir; not yoksa 'araştırma notu yok')."""
    v = leg.get("arastirma") or {"durum": "not_yok"}
    d = v.get("durum")
    if d == "uyari":
        text = f" · ⚠ ARAŞTIRMA NOTU UYARI: {v.get('gerekce')}"
    elif d == "onay":
        text = f" · araştırma notu: onay ({v.get('gerekce') or 'gerekçe yok'}; eşikleri gevşetmez)"
    elif d == "karar_yok":
        text = " · araştırma notu var, bu bacak için karar yok"
    else:
        text = " · araştırma notu yok"
    k = leg.get("kadro") or {}
    if k.get("karar") == "uyari":
        text += f" · ⚠ KADRO UYARI: {k.get('gerekce')}"
    elif k.get("karar") == "onay" and k.get("kaynak"):
        text += f" · kadro kontrolü: temiz ({k.get('kaynak')})"
    elif k.get("karar") == "veri_yok":
        text += " · kadro kontrolü: veri yok"
    ia = leg.get("iki_ayak") or {}
    if ia.get("karar") == "uyari":
        text += f" · ⚠ {ia.get('gerekce')}"
    elif ia.get("karar") == "veri_yok":
        text += f" · {ia.get('gerekce')}"
    return text


def consistent_scores(joint, name: str, top: int = 3) -> list[tuple[str, float]]:
    """Most likely full-time scores on which the leg WINS (probability of score and leg together), so a score
    shown next to a coupon leg can never contradict it. joint[h1, a1, h2, a2] = first / second half goals."""
    import numpy as np
    j = np.asarray(joint)
    g = j.shape[0]
    neg = name.startswith("DEĞİL(")
    base = name[6:-1] if neg else name
    win: dict[tuple[int, int], float] = {}
    for h1, a1, h2, a2 in product(range(g), repeat=4):
        p = float(j[h1, a1, h2, a2])
        if p <= 0:
            continue
        ft = (h1 + h2, a1 + a2)
        try:
            w = settle_selection(base, (h1, a1), ft)
        except (KeyError, ValueError):
            return []
        if w is None:
            return []
        if w != neg:
            win[ft] = win.get(ft, 0.0) + p
    total = float(j.sum()) or 1.0
    best = sorted(win.items(), key=lambda kv: -kv[1])[:top]
    return [(f"{h}-{a}", p / total) for (h, a), p in best]


HALF_TOKENS = ("İY", "2Y", "İki Yarıda", "En Çok Gol", "Yarıyı", "Yarıda")
Z_LOW = 1.28  # one-sided 90 % lower bound


def leg_sigma(
    name: str,
    direct: bool,
    reference: str,
    researched: bool,
    flagged: bool,
    calibration: dict | None = None,
    *,
    consensus_kl: float | None = None,
    n_books: int = 1,
) -> float:
    """Uncertainty (probability points) of a leg's probability, from what the calibration work measured:
    a direct exchange quote is within ~1 pt, a goal-model derivative ~2-3 pts, half-time / second-half
    model markets less certain still; a single exchange, non-sharp global book, missing research, high
    multi-book KL disagreement, or a team-news flag widen it. Optional ``calibration`` applies Empirical-Bayes
    deltas learned from settled days."""
    if direct:
        sigma = 0.010
    elif any(t in name for t in HALF_TOKENS):
        sigma = 0.035
    else:
        sigma = 0.025
    if "+" not in reference:  # one exchange instead of two agreeing ones
        sigma += 0.005
    elif n_books >= 3 and (consensus_kl is None or consensus_kl <= 0.006):
        sigma = max(0.008, sigma - 0.003)
    if consensus_kl is not None and consensus_kl > 0.010:
        sigma += min(0.025, 0.012 + 0.5 * (consensus_kl - 0.010))
    if not KM.is_known_sharp_ref(reference):  # mid-tier global book (e.g. Marathonbet/1XBET) carries extra margin noise
        sigma += 0.020
    if not researched:
        sigma += 0.010
    if flagged:
        sigma += 0.020
    if calibration:
        sigma = max(0.008, sigma + calibration_sigma_adjustment(reference, name, calibration))
    return sigma


def is_hard_market(name: str, odds: float) -> bool:
    """Markets the user lost most on (21 Nov post-mortem): Üst 2.5/3.5, KG Var, weak-favourite MS 1, İY/MS, exact
    score. Not banned — they need HARD_MARKET_MIN_EV over the calibrated fair price and a wider uncertainty."""
    n = (name or "").strip()
    if n in ("2.5 Üst", "3.5 Üst", "KG Var") or n.startswith(("İY/MS", "Skor ")):
        return True
    return n == "MS 1" and 1.70 <= float(odds) <= 2.30


_MCAL_DEFAULT = object()


def candidates(
    matches: list[dict],
    now: dt.datetime,
    min_odds: float,
    min_prob: float,
    allow_espn: bool,
    direct_only: bool = False,
    *,
    exclude_cups: bool = False,
    main_markets_only: bool = False,
    allow_mid_researched: bool = True,
    family: str = "karma",
    calibration: dict | None = None,
    market_calibration=_MCAL_DEFAULT,
    family_ev: bool = True,
    keep_all: bool = False,
    mode: str | None = None,
    notes: dict | None = None,
    max_price_age_h: float | None = None,
) -> list[list[dict]]:
    """Per match: non-dominated legs (higher Nesine odds AND higher global probability dominates).

    ``market_calibration``: per-market/per-league Platt curves (data/calibration/market_calibration.json, only
    markets whose walk-forward test improved out-of-sample); default = load the file, None = off.
    ``family_ev``: per-family σ on every leg and, for MODEL-DERIVED legs (no direct global quote), the per-family EV
    floor (settings.FAMILY_VALUE_RULES); directly quoted legs keep the PR #3 rule (floor only on hard markets).
    Banko applies its EV floor after final coupon probability calibration.
    ``notes``: {nesine kodu: araştırma notu} (data/arastirma_notu.py). Not yalnız ELEYEBİLİR (veto: bacak havuza girmez, Pareto
    cephesinden ÖNCE çıkarılır) ya da İŞARETLEYEBİLİR (uyari); ``p``/``p_low``/oran/eşikler ASLA değişmez. ``notes`` yok
    ya da maçın notu yok: davranış değişmez."""
    age_limit = publication_price_age_limit(max_price_age_h)
    mcal = load_market_calibration() if market_calibration is _MCAL_DEFAULT else market_calibration
    pools = []
    for m in matches:
        if m.get("status") != "fiyatlandı":
            continue
        if mode is not None and is_uncalibrated_competition(m.get("league")):
            continue
        is_sharp = KM.is_known_sharp_ref(m["reference"])
        note = (notes or {}).get(str(m["code"]))
        if not AN.matches_fixture(note, m):
            note = None
        AN.apply_note_to_match(m, note)
        res = m.get("research") or {}
        flagged = bool(res.get("flags"))
        full_research = _has_full_research(m, note=note)
        is_mid_global = (not is_sharp) and m["reference"].startswith(MID_GLOBAL_PREFIXES)
        if not is_sharp:
            if is_mid_global and allow_mid_researched:
                # Researched mid-tier global book: allowed ONLY when both teams have live research,
                # zero risk/steam flags, and competition is inside calibration domain.
                if not full_research or flagged or is_uncalibrated_competition(m.get("league")):
                    continue
            elif not allow_espn:
                continue
        if exclude_cups and is_cup_competition(m.get("league")):
            continue  # cup/playoff knockout rotation & 90' draw guard (--kupasiz)
        if dt.datetime.fromisoformat(m["kickoff_iso"]) <= now + dt.timedelta(minutes=5):
            continue  # started or about to start
        if m.get("research_block"):
            continue  # important absence announced after the global price was fetched
        legs = []
        context = match_context(m)
        researched = bool(res.get("teams") or res.get("user_absences") or res.get("tm_absences"))
        eff_min_prob = max(min_prob, MID_GLOBAL_MIN_PROB) if (not is_sharp and is_mid_global) else min_prob
        f1x2 = m.get("fair_1x2") or []
        p1 = float(f1x2[0]) if len(f1x2) == 3 else None
        p_draw = float(f1x2[1]) if len(f1x2) == 3 else None  # beraberlik riski (21 Kas gece analizi, banko_guard)
        p2 = float(f1x2[2]) if len(f1x2) == 3 else None
        p_over25 = next((float(x["fair_prob"]) for x in m["selections"] if x.get("name") == "2.5 Üst"), None)
        mu_home = m.get("mu_home")
        mu_away = m.get("mu_away")
        tm = res.get("tm_absences") or {}
        ua = res.get("user_absences") or {}
        aa = res.get("ai_absences") or {}
        home_gk1_out = bool((tm.get("home") or {}).get("gk1_out") or (ua.get("home") or {}).get("gk_out") or (aa.get("home") or {}).get("gk1_out"))
        away_gk1_out = bool((tm.get("away") or {}).get("gk1_out") or (ua.get("away") or {}).get("gk_out") or (aa.get("away") or {}).get("gk1_out"))
        home_top_scorer_out = bool((tm.get("home") or {}).get("top_scorer_out") or (aa.get("home") or {}).get("top_scorer_out"))
        away_top_scorer_out = bool((tm.get("away") or {}).get("top_scorer_out") or (aa.get("away") or {}).get("top_scorer_out"))
        home_def_cluster = int((aa.get("home") or {}).get("def_core_out") or (tm.get("home") or {}).get("def_core_out") or 0)
        away_def_cluster = int((aa.get("away") or {}).get("def_core_out") or (tm.get("away") or {}).get("def_core_out") or 0)
        home_mid_cluster = int((aa.get("home") or {}).get("mid_core_out") or (tm.get("home") or {}).get("mid_core_out") or 0)
        away_mid_cluster = int((aa.get("away") or {}).get("mid_core_out") or (tm.get("away") or {}).get("mid_core_out") or 0)
        mot_reg = res.get("motivation_regime") or {}
        dead_rubber = bool(mot_reg.get("dead_rubber"))
        if not dead_rubber and isinstance(res.get("motivation"), dict):
            from quantfoot.markets.lineup_xg import assess_motivation_risk
            dead_rubber = assess_motivation_risk(res["motivation"].get("home"), res["motivation"].get("away")).dead_rubber
        ref_card_z = (res.get("referee_profile") or {}).get("card_zscore") if isinstance(res.get("referee_profile"), dict) else res.get("referee_card_zscore")
        cons_disp = m.get("consensus_dispersion") or {}
        consensus_kl = cons_disp.get("max_kl_divergence") if isinstance(cons_disp, dict) else None
        n_books = int(cons_disp.get("n_books") or (2 if "+" in m["reference"] else 1)) if isinstance(cons_disp, dict) else 1
        has_diag_ctx = any(
            x is not None for x in (mu_home, mu_away, ref_card_z, consensus_kl)
        ) or home_gk1_out or away_gk1_out or home_top_scorer_out or away_top_scorer_out or home_def_cluster >= 2 or away_def_cluster >= 2 or home_mid_cluster >= 2 or away_mid_cluster >= 2 or dead_rubber or bool(res.get("flags")) or bool(m.get("steam_1x2"))
        raw_bad = btts_conflicts(m["selections"])
        calibrated_btts = [
            {"name": s["name"], "fair_prob": calibrate_market_probability(
                s["name"], calibrated_probability(s["fair_prob"], bool(s.get("direct")), calibration),
                m.get("league"), mcal, direct=bool(s.get("direct")))}
            for s in m["selections"]
            if canonical_btts(s.get("name", ""))[0] in BTTS_EVENTS
        ]
        calibrated_bad = btts_conflicts(calibrated_btts)
        for s in m["selections"]:
            canonical = canonical_btts(s.get("name", ""))[0]
            if canonical in raw_bad or canonical in calibrated_bad:
                continue  # a logical impossibility must not enter coupon or single-pick candidate pools
            age = price_age_hours(m, now, s)
            if (mode is not None and age is None) or (age is not None and not 0 <= age <= age_limit):
                continue  # require appropriately fresh evidence for this selection, not another market
            p_cal = calibrated_probability(s["fair_prob"], bool(s.get("direct")), calibration)  # settled-history correction
            p_cal = calibrate_market_probability(s.get("name", ""), p_cal, m.get("league"), mcal, direct=bool(s.get("direct")))  # archive walk-forward curve
            if mode in ("risk", "tekli"):  # hedef oranlı / tekli; banko'da aynı büzme leg_decision içinde (çift sayım yok)
                p_cal = min(1.0, max(0.0, p_cal + selection_bias_shrink(p_cal, s.get("name", ""))))
            hard = is_hard_market(s.get("name", ""), s["odds"])
            if policy_reason(s.get("name", ""), p_cal, m.get("league"), banko=(mode == "banko")):
                continue  # pazar politikası (29 Kas): ölçüme dayalı sayısal eşik
            if not math.isfinite(s["odds"]) or not 0 <= p_cal <= 1 or s["odds"] < min_odds or p_cal < eff_min_prob:
                continue
            if s["ev"] > MAX_PLAUSIBLE_EV:
                if mode != "banko":
                    continue
                # A large discrepancy needs evidence for this exact market, not a match-level price.
                source, observed_at = direct_quote_identity(m, s)
                if not (source and KM.is_known_sharp_ref(source) and observed_at):
                    continue
            if hard and p_cal * s["odds"] - 1.0 < HARD_MARKET_MIN_EV:
                continue  # hard market: allowed only with a real margin over the calibrated global fair price
            if (family_ev and mode != "banko" and s.get("direct") is False
                    and p_cal * s["odds"] - 1.0 < leg_min_ev(s.get("name", ""), hard)):
                continue  # model-derived leg: per-family value floor (settings.FAMILY_VALUE_RULES, 21 Nov audit)
            if direct_only and not s.get("direct") and not s.get("korner_modeli"):
                continue  # model-derived price: no direct global quote (total-corner model is the validated exception)
            if family == "yuksek_gol" and not all(
                isinstance(mu, (int, float)) and not isinstance(mu, bool) and math.isfinite(mu) and mu > 0
                for mu in (mu_home, mu_away)
            ):
                continue
            if not in_family(s.get("name", ""), family):
                continue  # single-family coupon (--aile)
            if main_markets_only and not is_main_market_selection(s.get("name", "")):
                continue  # core main markets only (--ana-pazar)
            if family != "iyms" and not s.get("direct") and s.get("name", "").startswith(("İY/MS", "2Y 0", "2Y 1", "2Y 2")):
                # model HT/FT is the weakest derived market (calibration: ~3x the error); model second-half result
                # legs went 1/5 in the 19 Nov coupons (favourites: 46 % hit vs 62 % predicted): direct quotes only
                continue
            ref_lbl = m["reference"] if is_sharp else f"{m['reference']} [orta]"
            leg_obj = {
                "code": m["code"], "kickoff": m["kickoff"], "league": m["league"], "match": f"{m['home']} - {m['away']}",
                "market": s["market"], "selection": s["selection"], "odds": s["odds"], "p": p_cal, "p_raw": s["fair_prob"],
                "ev": s["ev"], "mbs": int(s["mbs"] or 1), "reference": ref_lbl,
                "direct": bool(s.get("direct")), "korner_modeli": bool(s.get("korner_modeli")),
                "korner_beklenen": s.get("korner_beklenen"),
                "context": context, "key": s.get("key"),
                "name": s.get("name", ""), "researched": researched, "tier": "keskin" if is_sharp else "orta",
                "offered": True,
                "ev_cal": round(p_cal * s["odds"] - 1.0, 4), "hard": hard,
                "p1": p1, "p2": p2, "p_draw": p_draw, "p_over25": p_over25,
                "mu_home": mu_home, "mu_away": mu_away,
                "flags": list(res.get("flags") or []),
                "steam_1x2": m.get("steam_1x2"),
                "consensus_gap": m.get("consensus_gap"),
                "consensus_kl": consensus_kl,
                "home_gk1_out": home_gk1_out, "away_gk1_out": away_gk1_out,
                "home_top_scorer_out": home_top_scorer_out, "away_top_scorer_out": away_top_scorer_out,
                "home_def_cluster_out": home_def_cluster, "away_def_cluster_out": away_def_cluster,
                "home_mid_cluster_out": home_mid_cluster, "away_mid_cluster_out": away_mid_cluster,
                "dead_rubber": dead_rubber, "referee_card_zscore": ref_card_z,
                "ref_age_h": None if age is None else round(age, 2),
                "ref_fetched_utc": s.get("ref_fetched_utc", m.get("ref_fetched_utc")),
                "odds_morning": s.get("odds_morning"),
                **({"reference_members": s["reference_members"]} if "reference_members" in s else
                   {"reference_members": m["reference_members"]} if "reference_members" in m else {}),
            }
            if has_diag_ctx:
                diag = diagnose_selection(s.get("name", ""), p_cal, leg_obj, for_coupon=True)
                leg_obj["rehabilitated"] = bool(diag.rehabilitated)
                leg_obj["diagnosis_ok"] = bool(diag.ok)
                if diag.shadow_reasons:  # gölge kural: karar ve P değişmez, yalnız maç önü kayıt
                    leg_obj["golge_ceza"] = diag.shadow_p_penalty
                    leg_obj["golge_gerekce"] = list(diag.shadow_reasons)
                if mode in ("risk", "tekli") and not diag.ok:
                    continue
            verdict = AN.leg_verdict(note, s.get("name", ""))
            if verdict["durum"] == "veto":
                continue  # araştırma notu veto: bacak kupona giremez (P/eşik gevşemez, yalnız elenir)
            leg_obj["arastirma"] = verdict
            kadro = kadro_karar(res, s.get("name", ""), note=note)
            if kadro["karar"] == "veto":
                continue  # maç öncesi sakat/kadro veto (sabah kadro riski + ağırlıklı eksik endeksi): P değişmez
            iki_ayak = iki_ayak_karar(res, s.get("name", ""))
            if iki_ayak["karar"] == "veto":
                continue  # rövanş: toplamda büyük farkla öndeki taraf / Üst temkini
            if iki_ayak["karar"] in ("uyari", "veri_yok"):
                leg_obj["iki_ayak"] = iki_ayak
            leg_obj["kadro"] = kadro
            sig = leg_sigma(
                s.get("name", ""), bool(s.get("direct")), m["reference"], researched, flagged,
                calibration=calibration, consensus_kl=consensus_kl, n_books=n_books,
            )
            if hard:
                sig += HARD_MARKET_SIGMA_ADD
            if family_ev:
                sig += family_rule(s.get("name", ""))[1]
            leg_obj["sigma"] = sig
            leg_obj["p_low"] = max(0.001, p_cal - Z_LOW * sig)
            legs.append(leg_obj)
        legs.sort(key=lambda x: (-x["odds"], -x["p_low"]))
        if keep_all:
            if legs:
                pools.append(legs)
            continue
        front, best_p, best_p_clean = [], -1.0, -1.0
        for leg in legs:  # descending odds: a trap/rejected leg cannot Pareto-dominate a diagnosis-clean leg
            is_clean = bool(leg.get("diagnosis_ok", True))
            if leg["p_low"] > best_p + 1e-12:
                front.append(leg)
                best_p = leg["p_low"]
                if is_clean:
                    best_p_clean = max(best_p_clean, leg["p_low"])
            elif is_clean and leg["p_low"] > best_p_clean + 1e-12:
                front.append(leg)
                best_p_clean = leg["p_low"]
        if front:
            pools.append(front)
    return pools


def best_coupon(pools: list[list[dict]], target: float, max_legs: int, min_legs: int = 1,
                *, max_total_odds: float | None = None,
                probability_fn: Callable[[dict], float] | None = None,
                strict_target: bool = False) -> dict | None:
    """Maximize calibrated joint probability (independent-match estimate).

    Binary selection with exact log-odds coefficients instead of rounded bins.
    Preserve the production portfolio guard with cuts on violating subsets.
    Fail closed if optimum cannot be verified within the solver budget.
    """
    import time

    import numpy as np
    from scipy.optimize import Bounds, LinearConstraint, milp
    from scipy.sparse import csr_matrix
    from quantfoot.coupons.coupon_rules import MAX_CORNER_LEGS, is_corner_name

    max_legs, min_legs = int(max_legs), max(int(min_legs), 1)
    if max_legs < min_legs or not math.isfinite(target) or target < 1:
        return None
    if max_total_odds is not None and (not math.isfinite(max_total_odds) or target >= max_total_odds):
        return None
    groups: dict[object, list[int]] = {}
    legs, values, log_odds, mbs = [], [], [], []
    for pool_i, pool in enumerate(pools):
        for leg in pool:
            try:
                prob = float(probability_fn(leg) if probability_fn else leg["p"])
                odd = float(leg["odds"])
                required = max(1, int(leg.get("mbs", 1)))
            except (KeyError, TypeError, ValueError, OverflowError):
                continue
            if not (0 < prob <= 1 and math.isfinite(odd) and odd > 1 and required <= max_legs):
                continue
            idx = len(legs)
            groups.setdefault(leg.get("code") if leg.get("code") is not None else ("pool", pool_i), []).append(idx)
            legs.append(leg)
            values.append(-math.log(prob))
            log_odds.append(math.log(odd))
            mbs.append(required)
    n = len(legs)
    if len(groups) < min_legs:
        return None

    rr, cc, vv, lo, hi = [], [], [], [], []

    def row(indices, coefficients, lower=-np.inf, upper=np.inf):
        rr.extend([len(lo)] * len(indices))
        cc.extend(indices)
        vv.extend(coefficients)
        lo.append(lower)
        hi.append(upper)

    all_indices = list(range(n))
    aux = {k: n + i for i, k in enumerate(sorted(set(mbs) - {1}))}
    dimension = n + len(aux)
    row(all_indices, [1] * n, min_legs, max_legs)
    row(all_indices, log_odds, math.log(target),
        math.log(max_total_odds) if max_total_odds is not None else np.inf)
    for idxs in groups.values():
        if len(idxs) > 1:
            row(idxs, [1] * len(idxs), upper=1)
    for required, marker in aux.items():
        # x_i from this MBS group requires marker=1, which requires total legs >= MBS.
        required_idxs = [i for i, req in enumerate(mbs) if req == required]
        row(required_idxs + [marker], [1]*len(required_idxs) + [-max_legs], upper=0)
        row(all_indices + [marker], [1]*n + [-required], lower=0)
    corners = [i for i, leg in enumerate(legs) if is_corner_name(leg.get("name", ""))]
    if len(corners) > MAX_CORNER_LEGS:
        row(corners, [1] * len(corners), upper=MAX_CORNER_LEGS)

    deadline = time.monotonic() + 5.0
    while (remaining := deadline - time.monotonic()) > 0:
        ans = milp(c=np.asarray(values + [0]*len(aux)), integrality=np.ones(dimension), bounds=Bounds(0, 1),
                   constraints=LinearConstraint(csr_matrix((vv, (rr, cc)), shape=(len(lo), dimension)), lo, hi),
                   options={"mip_rel_gap": 0.0, "time_limit": remaining})
        if ans.status == 2:
            return None  # infeasible
        if ans.status != 0 or ans.x is None:
            raise RuntimeError("Kupon optimizasyonu tamamlanamadı; en iyi kupon doğrulanmadan önerilmez.")
        ids = np.flatnonzero(ans.x[:n] > 0.5).tolist()
        selected = [legs[i] for i in ids]
        if selected:
            odd = math.prod(float(l["odds"]) for l in selected)
            count_ok = min_legs <= len(ids) <= max_legs and len(ids) >= max(mbs[i] for i in ids)
            if (count_ok and meets_total([l["odds"] for l in selected], target, strict_target)
                    and (max_total_odds is None or odd < max_total_odds - 1e-10)
                    and not would_violate(selected[:-1], selected[-1])):
                result = _summary(selected)
                if probability_fn is not None:
                    result["probability_model"] = result["probability"]
                    result["probability"] = math.exp(-sum(values[i] for i in ids))
                    result["ev"] = result["probability"] * odd - 1.0
                return result
        if not ids:
            return None
        # Exact no-good cut (also excludes this assignment when min-odds tolerance caused it).
        chosen = set(ids)
        row(all_indices, [1 if i in chosen else -1 for i in all_indices], upper=len(ids) - 1)
    raise RuntimeError("Kupon optimizasyonu zaman sınırında kaldı; doğrulanmamış sonuç önerilmez.")


def highest_goal_coupon(pools, build):
    """Find the highest feasible minimum match goal expectation, then use the standard optimizer."""
    ordered = sorted(pools, key=lambda pool: -(pool[0]["mu_home"] + pool[0]["mu_away"]))
    groups = [i for i in range(1, len(ordered) + 1) if i == len(ordered)
              or (ordered[i - 1][0]["mu_home"] + ordered[i - 1][0]["mu_away"])
              != (ordered[i][0]["mu_home"] + ordered[i][0]["mu_away"])]
    if not groups:
        return None
    lo, hi = 0, len(groups) - 1
    best = build(ordered)
    if best is None:
        return None
    while lo < hi:
        mid = (lo + hi) // 2
        candidate = build(ordered[:groups[mid]])
        if candidate is None:
            lo = mid + 1
        else:
            best, hi = candidate, mid
    return best


def _summary(legs: list[dict]) -> dict:
    odds = math.prod(x["odds"] for x in legs)
    p = math.prod(x["p"] for x in legs)
    p_low = math.prod(x.get("p_low", x["p"]) for x in legs)
    return {"legs": list(sorted(legs, key=lambda x: x["kickoff"])), "nesine_odds": round(odds, 2), "probability": p,
            "probability_low": p_low, "global_fair_odds": round(1 / p, 2), "ev": p * odds - 1.0,
            "min_mbs": max(x["mbs"] for x in legs)}


@lru_cache(maxsize=20000)
def compatible(a: str, b: str) -> bool:
    """True when some half-time / full-time score settles both selections as winners (else the two bets
    can never win together, e.g. 'ÇŞ 12' and 'İY Skor 0-0 & Skor 0-0'). Unknown syntax: assume compatible."""
    def win(name: str, h1: int, a1: int, h2: int, a2: int) -> bool | None:
        neg = name.startswith("DEĞİL(")
        base = name[6:-1] if neg else name
        try:
            v = settle_selection(base, (h1, a1), (h1 + h2, a1 + a2))
        except (KeyError, ValueError):
            return None
        return None if v is None else (not v if neg else v)
    for h1, a1, h2, a2 in product(range(5), repeat=4):
        wa, wb = win(a, h1, a1, h2, a2), win(b, h1, a1, h2, a2)
        if wa is None or wb is None:
            return True
        if wa and wb:
            return True
    return False


def drop_conflicts(pools: list[list[dict]], chosen: list[dict]) -> list[list[dict]]:
    """Remove legs that repeat a chosen bet, contradict its direction, or can never win together on the same match."""
    by_code: dict = {}
    for leg in chosen:
        by_code.setdefault(str(leg["code"]).strip(), []).append(leg)
    out = []
    for pool in pools:
        taken = by_code.get(str(pool[0]["code"]).strip(), [])
        keep = [
            x for x in pool
            if all(
                x.get("key") != t.get("key")
                and x.get("name", "") not in _conflicting_selections(t.get("name", ""))
                and t.get("name", "") not in _conflicting_selections(x.get("name", ""))
                and compatible(x.get("name", ""), t.get("name", ""))
                for t in taken
            )
        ]
        if keep:
            out.append(keep)
    return out


def _trust(leg: dict) -> float:
    # Reliability-adjusted probability: the lower bound already penalises model prices, missing research
    # and team-news flags.
    return leg.get("p_low", leg["p"])


def safest_first_coupon(pools: list[list[dict]], target: float, max_legs: int, partial: bool = False,
                        *, min_legs: int = 1, max_total_odds: float | None = None) -> dict | None:
    """User's method: take each match's most probable selection (any market family), sort the matches from the
    surest downwards and add them one by one until the product of Nesine odds reaches the target (MBS kept).
    With partial=True an unreachable target returns every safe leg instead of None (flagged reached=False)."""
    best = [max(pool, key=lambda x: (_trust(x), x["odds"])) for pool in pools]
    best.sort(key=lambda x: (-_trust(x), -x["odds"]))
    legs: list[dict] = []
    total_odds = 1.0
    for leg in best:
        if len(legs) >= max_legs:
            break
        if would_violate(legs, leg):
            continue
        new_total = total_odds * leg["odds"]
        if (max_total_odds is not None
                and new_total * MIN_LEG_ODDS ** max(0, min_legs - len(legs) - 1) >= max_total_odds - 1e-9):
            continue
        legs.append(leg)
        total_odds = new_total
        if total_odds >= target and len(legs) >= max(min_legs, max(x["mbs"] for x in legs)):
            return {**_summary(legs), "reached": True}
    if partial and legs and len(legs) >= max(min_legs, max(x["mbs"] for x in legs)):
        return {**_summary(legs), "reached": False}
    return None


AI_AREA = DAILY  # the asking AI's own folder (nesine_global.DAILY = tahminler/<QUANTFOOT_AI>)


def prior_coupon_codes(date: str, target: float, family: str = "karma", *, mode: str = "banko") -> set:
    """Match codes in the main coupon (Kupon 1) of today's latest coupon for each OTHER target: a 10x built after a 5x should not
    stack the same matches, because one losing shared leg would sink both coupons."""
    latest = build_coupon_files(AI_AREA / date, os.environ.get(STAGE_ENV))
    codes = set()
    for (tgt, fam, saved_mode), f in latest.items():
        try:
            rebuilding_mode = saved_mode == mode or (mode == "banko" and saved_mode == "legacy")
            if fam != family or (rebuilding_mode and abs(float(tgt.rstrip("x")) - target) < 1e-9):
                continue
            data = json.loads(f.read_text(encoding="utf-8"))
        except (ValueError, OSError):
            continue
        codes |= {leg["code"] for c in data.get("coupons", [])[:1] for leg in c.get("legs", [])}  # main coupon
    return codes


SET_FILE = "kupon_seti.txt"  # created time of the first coupon of the current set (--yeni-set)


def _set_start(date: str) -> str:
    try:
        return (AI_AREA / date / SET_FILE).read_text(encoding="utf-8").strip()
    except OSError:
        return ""


def all_coupon_legs_today(date: str) -> list[dict]:
    """Every leg of every coupon file written today (all builds, all sets, all families): for a coupon that must be
    entirely new (user, 20 Nov: "daha önce bugün hiç oluşturmadığın bir kupon")."""
    legs = []
    for f in sorted((AI_AREA / date).glob("kupon_*x_*.json")):
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
        except (ValueError, OSError):
            continue
        if isinstance(data, dict) and coupon_is_published(f, data):
            legs += [leg for c in data.get("coupons", []) for leg in c.get("legs", [])]
    return legs


def prior_coupon_legs(date: str, target: float, family: str = "karma", *, ignore_set: bool = False, mode: str = "banko") -> list[dict]:
    """Every leg of the current set's other coupons — the latest file of every OTHER (target, family, mode) group, of ALL
    families — so a selection is never repeated in any coupon (user rule, 20 Nov: "ben ekstra istemediğim sürece
    asla kuponlarda aynı tercihler olmayacak"); the same match with another compatible selection is allowed.
    Files older than the current set (``--yeni-set``) are ignored."""
    start = "" if ignore_set else _set_start(date)
    latest = build_coupon_files(AI_AREA / date, os.environ.get(STAGE_ENV))
    legs = []
    for (tgt, fam, saved_mode), f in latest.items():
        try:
            rebuilding_mode = saved_mode == mode or (mode == "banko" and saved_mode == "legacy")
            if fam == family and rebuilding_mode and abs(float(tgt.rstrip("x")) - target) < 1e-9:
                continue  # the group being rebuilt
            data = json.loads(f.read_text(encoding="utf-8"))
        except (ValueError, OSError):
            continue
        if start and (data.get("created") or "") < start:
            continue  # belongs to an earlier set
        legs += [leg for c in data.get("coupons", []) for leg in c.get("legs", [])]
    return legs


def filter_pools_for_mode(pools: list[list[dict]], pol: "KM.ModePolicy") -> list[list[dict]]:
    """Kupon modu bacak sınırları: varsa modun oran tavanı, keskin referans zorunlu, büzülmüş P ≥ mod
    tabanı ve banko'da zayıf aile kuralı (strategy/banko_guard.py)."""
    out = []
    for pool in pools:
        kept = [leg for leg in pool if math.isfinite(leg["odds"])
                and (pol.max_leg_odds is None or leg["odds"] <= pol.max_leg_odds + 1e-9)
                and (pol.name != "risk" or leg.get("diagnosis_ok") is not False)
                and (not pol.sharp_only or leg.get("tier", "keskin") == "keskin")
                and KM.leg_mode_ok(leg, pol.name)]  # P tabanı büzülmüş P ile; zayıf aileler (21 Kas akşam denetimi)
        if kept:
            out.append(kept)
    return out


HONEST_NO_COUPON = ("Bu hedefe banko kurallarına (bacak P ≥ %70, oran ≥ 1,20, maç başına tek bacak, veri ve oran doğrulanmış) "
                    "uyan kupon kurulamadı. Kural gevşetilmedi; daha düşük hedef ya da daha az bacak dene.")
BANKO_DEFAULT_MIN_EV = -0.115  # 22 Kas 428 maç: EV < -%14 bacaklar -%17,3 ROI (-%61 5'li kayıp); -%11,5 üstü marj koruma sınırı


def apply_coupon_rules_to_pools(
    pools: list[list[dict]],
    mode: str = "banko",
    *,
    min_ev: float | None = None,
    min_p: float | None = None,
) -> list[list[dict]]:
    """Kupon kuralları (aile yasağı yok; düzeltilmiş P ≥ %70, teşhis kalkanları ve EV marj freni).

    Yalnız banko modunda uygulanır; risk/yüksek oran süzgecine dokunulmaz. ``min_ev`` verilirse
    düzeltilmiş olasılıkla ``p_cal * odds - 1 < min_ev`` olan ağır Nesine marjı bacakları elenir.
    """
    if mode != "banko":
        return pools
    from quantfoot.coupons.coupon_rules import (
        MIN_CALIBRATED_P, corner_distance_reason, is_corner_name, leg_decision,
    )
    eff_min_p = MIN_CALIBRATED_P if min_p is None else min_p
    out: list[list[dict]] = []
    for pool in pools:
        kept = []
        for leg in pool:
            decision = leg_decision(leg, min_p=eff_min_p, min_odds=MIN_LEG_ODDS)
            if decision.ok and is_corner_name(decision.name):
                dist = corner_distance_reason(decision.name, leg.get("korner_beklenen"), require=True)
                if dist:
                    continue
            if decision.ok:
                p = decision.p_cal
                ev_cal = round(p * leg["odds"] - 1, 4)
                if min_ev is not None and ev_cal < min_ev - 1e-9:
                    continue
                margin = leg["p"] - leg.get("p_low", leg["p"])
                kept.append({**leg, "p_before_rules": leg["p"], "p": p,
                             "p_low": max(0.001, p - margin), "ev_cal": ev_cal})
        if kept:
            out.append(kept)
    return out


def iter_coupon_pool_tiers(
    matches: list[dict],
    now: dt.datetime,
    pol: "KM.ModePolicy",
    *,
    min_odds: float,
    min_prob: float,
    allow_espn: bool,
    direct_only: bool,
    exclude_cups: bool,
    main_markets_only: bool,
    allow_mid_researched: bool,
    family: str,
    calibration: dict | None,
    family_ev: bool,
    banko_min_ev: float | None,
    notes: dict | None = None,
    keep_all: bool | None = None,
    max_price_age_h: float | None = None,
    hard_min_odds: float = MIN_LEG_ODDS,
    requested_min_p: float | None = None,
    allow_ev_fallback: bool = True,
) -> Iterator[list[list[dict]]]:
    """Try the preferred pool first, then existing odds/EV fallback, never loosen hard inputs."""
    min_odds = max(min_odds, hard_min_odds)
    p_floor = max(min_prob, requested_min_p or 0.0)
    rule_min_p = max(0.70, requested_min_p or 0.0)
    sharp_only_flag = pol.sharp_only or not allow_mid_researched
    tiers = [(min_odds, banko_min_ev)]
    if pol.name == "banko":
        softer_ev = min(banko_min_ev, -0.165) if banko_min_ev is not None and allow_ev_fallback else banko_min_ev
        if (hard_min_odds, softer_ev) != tiers[0]:
            tiers.append((hard_min_odds, softer_ev))
    for t_min_odds, ev_floor in tiers:
        raw = candidates(
            matches,
            now,
            t_min_odds,
            p_floor,
            allow_espn,
            direct_only,
            exclude_cups=exclude_cups,
            main_markets_only=main_markets_only,
            allow_mid_researched=not sharp_only_flag,
            family=family,
            calibration=calibration,
            family_ev=family_ev,
            keep_all=(pol.name == "banko" if keep_all is None else keep_all),
            mode=pol.name,
            notes=notes,
            max_price_age_h=max_price_age_h,
        )
        filtered = filter_pools_for_mode(raw, pol)
        if pol.name == "banko":
            # Kural onarımı (28 Kas): her kademede kurallı süzgeç (düzeltilmiş P ≥ 0.70, veri ve oran doğrulanmış);
            # 0.68 / 0.65 kademeleri ve kuralsız "son kademe" kaldırıldı.
            filtered = apply_coupon_rules_to_pools(filtered, pol.name, min_ev=ev_floor, min_p=rule_min_p)
        yield filtered


def build_Pool_fallback_pools(*args, **kwargs) -> list[list[dict]]:
    """The complete eligible pool for callers not solving a specific coupon."""
    return list(iter_coupon_pool_tiers(*args, **kwargs))[-1]


def attach_insured_system(coupon: dict, budget_tl: float = 100.0) -> dict | None:
    """4–7 bacaklı banko kupona 100 TL tek-bacak sigortalı sistem (Sistem n-1, n) karşılaştırmasını ekle."""
    legs = coupon.get("legs") or []
    if not (4 <= len(legs) <= 7):
        return None
    from quantfoot.coupons.system_builder import SystemLeg, optimize_system

    sys_legs = [
        SystemLeg(
            match_id=str(lg.get("code") or lg.get("match")),
            match=str(lg.get("match") or ""),
            name=str(lg.get("name") or lg.get("selection") or ""),
            odds=float(lg.get("odds") or 1.0),
            p=float(lg.get("p") or 0.0),
            mbs=int(lg.get("mbs") or 1),
            kickoff=lg.get("kickoff"),
            league=lg.get("league"),
        )
        for lg in legs
    ]
    evals = optimize_system(sys_legs, budget_tl=budget_tl, mode="banko_sigorta", top_n=6)
    sig = next((e for e in evals if min(e.sizes) == len(legs) - 1), evals[0] if evals else None)
    if sig is None:
        return None
    n = len(legs)
    lo_miss, hi_miss = sig.hit_table.get(n - 1, (0.0, 0.0))
    info = {
        "sizes": list(sig.sizes),
        "n_cols": sig.n_cols,
        "stake_per_col": sig.stake_per_col,
        "total_cost": sig.total_cost,
        "max_payout": sig.max_payout,
        "one_miss_payout_range": [lo_miss, hi_miss],
        "p_at_least_n_minus_1": round(sig.p_at_least.get(n - 1, 0.0), 4),
        "p_all": round(sig.p_at_least.get(n, 0.0), 4),
        "p_profit": round(sig.p_profit, 4),
        "expected_return": sig.expected_return,
    }
    coupon["insured_system_100tl"] = info
    return info


def apply_mode_guard(coupons: list[dict], mode: str, live: dict | None = None,
                     exposure: dict | None = None) -> tuple[list[dict], list[str]]:
    """Her kuponu kupon modunun koruyucusundan geçir (strategy/kupon_modu.py). Geçemeyen kupon verilmez; geçenlere
    ``guard`` alanı (uyarılar + dürüst tutma ihtimali) eklenir. ``live``: son Nesine bülten okuması (bültende olmayan
    seçim reddi); ``exposure``: maç → oynanmış açık kupon sayısı (aynı maça ikiden fazla kuponla yüklenme yok)."""
    offered = KM.bulletin_offered(live) if live else None
    kept, notes = [], []
    batch_exposure = {str(code).strip(): count for code, count in (exposure or {}).items()}
    for c in coupons:
        res = KM.guard_legs(c["legs"], mode, open_exposure=batch_exposure, offered=offered, at_selection=True)
        c["guard"] = {"mode": mode, "ok": res.ok, "errors": res.errors, "warnings": res.warnings,
                      "p_win": round(res.p_win, 4), "total_odds": round(res.total_odds, 2), "honest": KM.honest_line(res)}
        if res.ok:
            # The published coupon probability must match the FINAL guard, not the
            # earlier builder product (which may omit shrink/tail/draw corrections).
            # Keep both stages for audit; never silently display a higher P than
            # the last safety gate actually approved.
            c["probability_before_guard"] = c.get("probability")
            c["probability"] = res.p_win
            if c.get("probability_low") is not None:
                c["probability_low"] = min(float(c["probability_low"]), res.p_win)
            else:
                c["probability_low"] = res.p_win
            if res.p_win > 0:
                c["global_fair_odds"] = round(1.0 / res.p_win, 2)
            c["ev"] = res.p_win * float(c.get("nesine_odds", res.total_odds)) - 1.0
            for leg in c["legs"]:
                leg["probability_trace"] = {
                    "market_raw": leg.get("p_raw"),
                    "market_and_history_calibrated": leg.get("p_before_rules"),
                    "coupon_rules": leg.get("p"),
                    "guard_final": KM.leg_effective_prob(leg, mode),
                }
            kept.append(c)
            for code in {str(leg["code"]).strip() for leg in c["legs"]}:
                batch_exposure[code] = batch_exposure.get(code, 0) + 1
        else:
            notes.append(f"{mode} kontrolünden geçmeyen kupon verilmedi: " + "; ".join(res.errors))
    return kept, notes


RECHECK_READS = 2
MAX_BUILD_ATTEMPTS = 3  # build, re-read the bulletin, rebuild on the lower odds while a coupon is under the minimum
RECHECK_GAP_S = 4.0


class BulletinQuote(NamedTuple):
    price: float
    observed_at: dt.datetime
    kickoff: dt.datetime | None
    teams: tuple[str, str] | None = None


class BulletinOdds(dict[int, dict[str, float]]):
    """Compatible with existing odds-map readers; observations are tied to the chosen price."""

    def __init__(self):
        super().__init__()
        self.quotes: dict[tuple[int, str], BulletinQuote] = {}


def _utc_now() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc)


def read_bulletin_odds(reads: int = RECHECK_READS, gap_s: float = RECHECK_GAP_S
                       ) -> tuple[dict[int, dict[str, float]], dict[tuple[int, str], tuple[float, float]]]:
    """Read the Nesine bulletin several times and keep the LOWEST odds per selection: on 20 Nov the feed served
    1.65 and 1.71 for the same selection within minutes, so one read can overstate a coupon's total odds.
    Returns (odds by code and key, {(code, key): (low, high)} for selections whose reads disagreed)."""
    import time
    low = BulletinOdds()
    high: dict[tuple[int, str], float] = {}
    for r in range(max(1, reads)):
        if r:
            time.sleep(gap_s)
        current = BulletinOdds()
        try:
            raw = fetch_bulletin()
            observed_at = _utc_now()  # local receipt, not a provider timestamp or time of placement
            events = parse_bulletin(raw)
        except Exception:
            return {}, {}
        fixture_by_code = {}
        conflicted_codes = set()
        for e in events:
            code = int(e.code)
            event_kickoff = aware_timestamp(getattr(e, "kickoff", None))
            teams = fixture_teams(getattr(e, "home", None), getattr(e, "away", None))
            fixture = (event_kickoff, teams)
            if event_kickoff is None or teams is None or fixture_by_code.setdefault(code, fixture) != fixture:
                conflicted_codes.add(code)
            for selection in e.selections:
                k = selection_key(selection)
                odd = selection.odds
                identity = (code, k)
                prior = low.quotes.get(identity)
                if not math.isfinite(odd) or odd <= 1 or (r and (prior is None or (prior.kickoff, prior.teams) != fixture)):
                    continue
                winner = min((q for q in (prior, current.quotes.get(identity),
                                          BulletinQuote(odd, observed_at, event_kickoff, teams)) if q is not None),
                             key=lambda q: (q.price, q.observed_at))
                current.setdefault(code, {})[k] = winner.price
                current.quotes[identity] = winner
                high[identity] = max(high.get(identity, odd), odd)
        if conflicted_codes:
            for code in conflicted_codes:
                for key in current.pop(code, {}):
                    current.quotes.pop((code, key), None)
        if not current:
            return {}, {}
        low = current
    flicker = {ck: (low[ck[0]][ck[1]], hi) for ck, hi in high.items()
               if ck[1] in low.get(ck[0], {}) and hi - low[ck[0]][ck[1]] > 1e-9}
    return low, flicker


def confirmed_quote(live: dict, code: int, key: str, expected_kickoff,
                    now: dt.datetime, *, expected_match: str | None = None,
                    min_lead: dt.timedelta = dt.timedelta(minutes=5)) -> BulletinQuote | None:
    """Require an exact live quote; active readers also supply both expected teams."""
    quotes = getattr(live, "quotes", None)
    if not isinstance(quotes, dict):
        return None
    quote = quotes.get((code, key))
    kickoff = aware_timestamp(expected_kickoff)
    if (quote and kickoff and quote.kickoff == kickoff and quote.observed_at <= now
            and now + min_lead < kickoff
            and (expected_match is None or (quote.teams is not None and quote.teams == teams_from_match(expected_match)))
            and math.isfinite(quote.price) and quote.price > 1
            and live.get(code, {}).get(key) == quote.price):
        return quote
    return None


def quote_fields(quote: BulletinQuote) -> dict[str, str]:
    return {"odds_source": "nesine_bulletin", "odds_observed_at": quote.observed_at.astimezone(dt.timezone.utc).isoformat(),
            "kickoff_iso": quote.kickoff.astimezone(dt.timezone.utc).isoformat()}


def apply_live_odds(matches: list[dict], live: dict[int, dict[str, float]]) -> dict:
    """Set each selection's odds to the LIVE Nesine bulletin odds (the lowest of the bulletin reads, see
    read_bulletin_odds) and drop selections Nesine no longer offers.

    29 Kas düzeltmesi: eskiden canlı oran sabah oranından YÜKSEKSE sabah oranı tutuluyordu ("yalnız düşür").
    Nesine'de kupon oynandığı andaki oranla ödenir; sabah oranı artık oynanamaz. Sallanan fiyata karşı koruma
    zaten iki okumanın DÜŞÜĞÜNÜ almakla sağlanıyor. Bu yüzden canlı oran her iki yönde de esastır; sabah oranı
    ``odds_morning`` alanında iz olarak kalır.

    Canlıda anahtarı olmayan seçim (29 Kas ölçümü: anahtar biçimi aynı — ``market_id|ad|negate``; eşleşmeyenler
    Nesine'de kapanmış pazar (MS=0), oranı 1,00'e çekilmiş/askıya alınmış tek sonuç, değişmiş handikap çizgisi
    ya da bültenden kalkmış maç) kupondan düşer: sabah oranıyla oynanamaz.

    Returns counts: {"live_read", "kept", "lowered", "raised", "dropped", "dropped_examples"}."""
    stats = {"live_read": bool(live), "kept": 0, "lowered": 0, "raised": 0, "dropped": 0, "dropped_examples": []}
    if not live:
        return stats
    for m in matches:
        code = int(m["code"])
        book = live.get(code, {})
        expected = (aware_timestamp(m.get("kickoff_iso")), fixture_teams(m.get("home"), m.get("away")))
        kept = []
        for s in m.get("selections", []):
            o = book.get(s.get("key"))
            if isinstance(live, BulletinOdds):
                quote = live.quotes.get((code, s.get("key")))
                if quote is None or expected[1] is None or (quote.kickoff, quote.teams) != expected:
                    o = None
            if o is None:
                stats["dropped"] += 1
                if len(stats["dropped_examples"]) < 8:
                    stats["dropped_examples"].append(f"{m['code']}|{s.get('key')}")
                continue  # closed / suspended / line changed since the analysis: not playable
            s.setdefault("odds_morning", s["odds"])
            if abs(o - s["odds"]) > 1e-9:
                stats["lowered" if o < s["odds"] else "raised"] += 1
                s["odds"], s["ev"] = o, s["fair_prob"] * o - 1
            kept.append(s)
        stats["kept"] += len(kept)
        m["selections"] = kept
    return stats


def live_odds_note(stats: dict) -> str:
    """Kullanıcıya/rapora tek satır: canlı bülten eşleşmesi."""
    if not stats.get("live_read"):
        return "⚠ Canlı Nesine bülteni okunamadı veya doğrulanamadı; arşiv oranı ile öneri yapılmaz."
    return (f"Canlı Nesine bülteni: {stats['kept']} seçim eşleşti ({stats['lowered']} oran düştü, {stats['raised']} yükseldi — "
            f"canlı oran esas); {stats['dropped']} seçim Nesine'de artık yok (kapalı pazar / askıda sonuç / değişen çizgi / "
            "bültenden kalkan maç) ve kupondan düşürüldü.")


def recheck_odds(coupons: list[dict], current: dict | None = None, flicker: dict | None = None) -> list[str]:
    """Fetch the Nesine bulletin again and compare every leg's odds; update legs and coupon totals in place.
    Returns human-readable change notes (empty = all odds unchanged)."""
    if current is None:
        current, flicker = read_bulletin_odds()
    flicker = flicker or {}
    notes = []
    quotes = current.quotes if isinstance(current, BulletinOdds) else {}
    for i, c in enumerate(coupons, 1):
        for leg in c["legs"]:
            identity = (int(leg["code"]), leg.get("key"))
            now_odds = current.get(identity[0], {}).get(identity[1])
            quote = quotes.get(identity)
            for field in ("odds_observed_at", "odds_source", "kickoff_iso", "flicker"):
                leg.pop(field, None)
            if isinstance(current, BulletinOdds) and (quote is None or quote.teams is None
                    or quote.teams != teams_from_match(leg.get("match"))):
                now_odds = None
            if quote is not None and quote.price == now_odds:
                leg["odds_observed_at"] = quote.observed_at.isoformat()
                leg["odds_source"] = "nesine_bulletin"
                if quote.kickoff is not None:
                    leg["kickoff_iso"] = quote.kickoff.isoformat()
            pair = flicker.get(identity)
            if pair:
                leg["flicker"] = list(pair)
                notes.append(f"Kupon {i}: {leg['match']} {leg['selection']} — Nesine iki okumada farklı oran verdi "
                             f"({pair[0]:.2f} / {pair[1]:.2f}): düşük olan esas alındı")
            if now_odds is None:
                leg["status"] = "bültende yok / askıda"
                notes.append(f"Kupon {i}: {leg['match']} {leg['selection']} — Nesine'de şu an yok ya da askıda")
            elif abs(now_odds - leg["odds"]) > 1e-9:
                low = now_odds < MIN_LEG_ODDS
                notes.append(f"Kupon {i}: {leg['match']} {leg['selection']} — oran {leg['odds']:.2f} → {now_odds:.2f}"
                             + (" (1,20 altına düştü: oynamayın / değiştirin)" if low else ""))
                leg["odds"], leg["status"] = now_odds, ("oran 1,20 altına düştü" if low else "oran değişti")
            else:
                leg["odds"], leg["status"] = now_odds, "kontrol edildi"
        available = all(x["status"] != "bültende yok / askıda" for x in c["legs"])
        odds = math.prod(x["odds"] for x in c["legs"]) if available else 0.0
        c["nesine_odds"] = round(odds, 2)
        if "probability" in c:
            c["ev"] = c["probability"] * odds - 1 if available else None
        c["odds_checked_at"] = dt.datetime.now(TSI).strftime("%H:%M:%S")
    return notes


def refresh_global_data() -> str:
    """Update clean main without rebasing or stashing a working branch."""
    import subprocess

    def git(*args):
        return subprocess.run(["git", *args], cwd=DAILY.parents[1], capture_output=True,
                              text=True, encoding="utf-8", errors="replace", timeout=180)

    try:
        branch = git("branch", "--show-current")
        if branch.returncode or branch.stdout.strip() != "main":
            return "atlanıldı (yalnız temiz main çalışma kopyası otomatik güncellenir)"
        status = git("status", "--porcelain=v1")
        if status.returncode or status.stdout.strip():
            return "atlanıldı (yerel değişiklikler korunuyor)"
        fetched = git("fetch", "-q", "origin", "main")
        if fetched.returncode:
            return f"çekilemedi ({fetched.stderr.strip()[:80]})"
        # Re-check since fetching may take time and an edit could arrive meanwhile.
        branch = git("branch", "--show-current")
        status = git("status", "--porcelain=v1")
        if branch.returncode or branch.stdout.strip() != "main" or status.returncode or status.stdout.strip():
            return "atlanıldı (çalışma kopyası güncelleme sırasında değişti)"
        merged = git("merge", "--ff-only", "-q", "FETCH_HEAD")
        return "güncel" if merged.returncode == 0 else "atlanıldı (main ayrışmış; otomatik birleştirilmedi)"
    except (OSError, subprocess.TimeoutExpired):
        return "çekilemedi (Git çalışmadı veya zaman aşımına uğradı)"


def main(argv: list[str] | None = None, *, review: Callable[[list[dict], list[dict]], bool] | None = None) -> Path | None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--hedef", type=float, required=True, help="Hedef toplam Nesine oranı (ör. 10)")
    ap.add_argument("--tarih", default=dt.datetime.now(TSI).date().isoformat())
    ap.add_argument("--hedef-ustu", action="store_true", help="Toplam oran hedefe eşit değil, kesin olarak üstünde olmalı")
    ap.add_argument("--adet", type=int, default=3, help="Kaç alternatif kupon (maçlar birbirinden ayrı)")
    ap.add_argument("--yontem", choices=("optimum", "guvenli"), default="optimum",
                    help="optimum: hedefe ulaşan kuponlar arasında kuponun tamamının tutma olasılığı en yüksek olan "
                         "(varsayılan, kullanıcı kararı 19 Kasım); guvenli: en olası maçtan başlayıp hedefe kadar ekle")
    ap.add_argument("--max-mac", type=int, default=None, help="En çok maç (banko varsayılan 5)")
    ap.add_argument("--mod", choices=KM.MODES, default=KM.DEFAULT_MODE,
                    help="banko (VARSAYILAN, docs/ORTAK_SISTEM.md): düzeltilmiş bacak P ≥ %%70 (coupon_rules), oran ≥ 1.20, 5 maç (gerekirse 6), keskin "
                         "referans; risk: YALNIZ kullanıcı banko ile ulaşılamayan bir hedef isterse — bacak oranı ≤ 2.10, "
                         "dürüst tutma ihtimali yazılır")
    ap.add_argument("--min-mac", type=int, default=None, help="Kupondaki en az maç sayısı (varsayılan: banko 2, risk 3)")
    ap.add_argument("--bacak", type=int, default=None,
                    help="Tam bacak sayısı (ör. --hedef 10 --bacak 5). min=max bu sayıya eşitlenir")
    ap.add_argument("--alti-bacak-gerekce", default="", help="Banko 6 bacak için açık kullanıcı gerekçesi (--bacak 6 ile)")
    ap.add_argument("--en-fazla-bacak", type=int, default=None,
                    help="En fazla N bacak (kullanıcı 'en fazla 5' derse). Birleşik P en yüksek kombinasyon seçilir")
    ap.add_argument("--min-oran", type=float, default=None,
                    help="Bacak başına en düşük Nesine oranı (varsayılan 1.25 — oynayana kadar 1.20 altına kaymasın; taban 1.20)")
    ap.add_argument("--min-olasilik", type=float, default=None,
                    help="Bacak başına en düşük kalibre olasılık (banko: 0.70; hedef oranlı: sert 0.60, tercih 0.65)")
    ap.add_argument("--espn", action="store_true", help="Keskin olmayan global büro/ESPN referanslı maçları da kullan")
    ap.add_argument("--aile", choices=tuple(FAMILIES), default="karma",
                    help="Kupon ailesi: " + "; ".join(f"{k} = {v}" for k, v in FAMILIES.items()))
    ap.add_argument("--tampon", type=float, default=0.0,
                    help="Kupon minimumun bu oranda üstüne kurulur (varsayılan 0; 0.05 = %%5: 5x için en az 5,25); "
                         "minimumun altı yine asla verilmez")
    ap.add_argument("--mac-limit", type=int, default=None,
                    help="Bir maç setin en çok kaç kuponunda yer alabilir (modun portföy sınırını aşamaz)")
    ap.add_argument("--min-ev", type=float, default=None,
                    help="Banko bacak EV tabanı (varsayılan -0.115: ağır Nesine marjı tuzağını keser; kapatmak için -1.0)")
    ap.add_argument("--hic-kullanilmamis", action="store_true",
                    help="Bugün kurulan BÜTÜN kuponlardaki tercihler yasak; bugün --mac-limit kez kullanılmış maçlar da girmez")
    ap.add_argument("--tekrar-serbest", action="store_true",
                    help="Yalnız kullanıcı açıkça isterse: bugünkü öteki kuponlardaki tercihler bu kuponda tekrar edilebilir")
    ap.add_argument("--yeni-set", action="store_true",
                    help="Yeni bir kupon setinin ilk kuponu: bugünkü önceki kuponların tercihleri yasaklanmaz "
                         "(setin sonraki kuponları bu kuponu ve birbirini dikkate alır)")
    ap.add_argument("--ayri-mac", action="store_true",
                    help="Eski kural: her maç yalnız bir kuponda. Varsayılan (kullanıcı kuralı 20 Kasım): bir maç birden "
                         "çok kuponda olabilir ama AYNI tercihle asla; birbirini kesin yatıran tercihler de yasak")
    ap.add_argument("--dogrudan", action="store_true", default=True,
                    help="Yalnızca doğrudan global fiyatı olan seçimler (VARSAYILAN, 20 Kasım: kupon bölgesinde model türevi "
                         "seçimler %%63 tahmin / %%52 gerçekleşti, kupon bacaklarında 2/6)")
    ap.add_argument("--model-bacak", action="store_true",
                    help="Model türevi (doğrudan global fiyatı olmayan) bacaklara da izin ver")
    ap.add_argument("--haric", nargs="*", action="extend", default=[],
                    help="Kupona alınmayacaklar: '<Nesine kodu>|<seçim anahtarı>' (tek seçim, derin araştırma yeniden "
                         "kurulumu) ya da yalnız '<Nesine kodu>' (maçın tamamı, ör. kullanıcının zaten oynadığı maçlar)")
    ap.add_argument("--aile-ev-kapali", action="store_true",
                    help="Aile bazlı EV tabanını ve belirsizlik payını kapat (yalnız araştırma; zor pazar kuralı yine geçerli)")
    ap.add_argument("--kupasiz", action="store_true", help="Kupa, eleme ve playoff maçlarını kupon havuzundan çıkar")
    ap.add_argument("--ana-pazar", action="store_true", help="Yalnızca ana pazarlar (MS, ÇŞ, 1.5/2.5/3.5 Alt/Üst, KG)")
    ap.add_argument("--oddsmath", action="store_true", help="OddsMath referanslarını açıkça etkinleştir (varsayılan açık)")
    ap.add_argument("--no-oddsmath", action="store_true", help="OddsMath canlı referans çekimini kapat")
    ap.add_argument("--tm", action="store_true", help="Transfermarkt 2026/27 sakat/cezalı çekimini aç (varsayılan: kapalı)")
    ap.add_argument("--no-tm", action="store_true", help="Transfermarkt çekimini kapat")
    ap.add_argument("--yalniz-keskin", action="store_true",
                    help="Araştırmalı orta güven global büroları (Marathonbet/1XBET) kupon havuzundan çıkar")
    ap.add_argument("--max-ortak", type=int, default=-1,
                    help="İsteğe bağlı: bugünkü farklı hedefli ana kuponla paylaşılabilecek en çok maç (-1 = sınır yok, "
                         "varsayılan; aynı tercih zaten hiçbir kuponda tekrar edilmez)")
    ap.add_argument("--max-fiyat-yasi", type=float, default=None, metavar="SAAT",
                    help=f"Referans yaşı sınırı (saat): varsayılan ve üst sınır {MAX_PRICE_AGE_H:g}. Yalnızca daraltılabilir.")
    ap.add_argument("--pull", action="store_true", help="Kupon öncesi git pull (isteğe bağlı; varsayılan: kapalı)")
    ap.add_argument("--no-pull", action="store_true", help="Kupon öncesi git pull yapma (varsayılan; kupon_kur uyumu)")
    args = ap.parse_args(argv)
    if args.aile_ev_kapali:
        ap.error("--aile-ev-kapali yalnız araştırma içindir; normal kupon yayımlama hattında kullanılamaz.")
    if args.mac_limit is not None and args.mac_limit < 1:
        ap.error("--mac-limit en az 1 olmalıdır.")
    if not math.isfinite(args.hedef) or args.hedef <= 1:
        ap.error("Hedef oran sonlu ve 1’den büyük olmalıdır.")
    if args.min_oran is not None and (not math.isfinite(args.min_oran) or args.min_oran < MIN_LEG_ODDS):
        ap.error("Bacak başına oran en az 1,20 olmalıdır.")
    if args.min_olasilik is not None and (not math.isfinite(args.min_olasilik) or not 0 <= args.min_olasilik <= 1):
        ap.error("Bacak olasılığı 0 ile 1 arasında olmalıdır.")
    if args.min_olasilik is not None:
        print(f"Talep edilen kalibre bacak olasılığı tabanı: %{100 * args.min_olasilik:g} (gevşetilmez).")
    hard_min_odds = args.min_oran if args.min_oran is not None else MIN_LEG_ODDS
    try:
        max_age = publication_price_age_limit(args.max_fiyat_yasi)
    except ValueError as exc:
        ap.error(str(exc))
    pol = KM.policy(args.mod)
    if args.ayri_mac:
        args.mac_limit = 1  # old behaviour: every match in one coupon only
    elif args.mac_limit is None:
        args.mac_limit = pol.guard.max_coupons_per_match
    else:
        args.mac_limit = min(args.mac_limit, pol.guard.max_coupons_per_match)
    banko_min_ev = BANKO_DEFAULT_MIN_EV if (pol.name == "banko" and args.min_ev is None) else args.min_ev
    args.min_oran = max(MIN_LEG_ODDS, args.min_oran if args.min_oran is not None else pol.prefer_min_odds)
    if args.min_mac is None:
        args.min_mac = pol.min_legs
    if args.max_mac is None:
        args.max_mac = pol.max_legs
    if args.bacak is not None:
        if args.bacak < 2:
            ap.error("--bacak en az 2 olmalıdır")
        args.min_mac = args.max_mac = args.bacak
    elif args.en_fazla_bacak is not None:
        if args.en_fazla_bacak < 2:
            ap.error("--en-fazla-bacak en az 2 olmalıdır")
        args.max_mac = args.en_fazla_bacak
        if args.min_mac > args.max_mac:
            args.min_mac = min(pol.min_legs, args.max_mac)
    if pol.sharp_only:
        args.yalniz_keskin = True
    if args.mod == "banko":
        if args.bacak == KM.S.BANKO_HARD_MAX_LEGS and not args.alti_bacak_gerekce.strip():
            ap.error("Banko 6 bacak için --alti-bacak-gerekce zorunludur.")
        args.mac_limit = BANKO_MAX_COUPONS_PER_MATCH
        # Ramazan'ın kuralı: banko modda 6 bacak üstü yok (4 Ara: toplam oran tavanı kaldırıldı).
        args.max_mac = min(args.max_mac, KM.S.BANKO_HARD_MAX_LEGS)
        if not KM.target_reachable(args.hedef, "banko"):
            print(f"⚠ {args.hedef:g} oran banko modda kurulmaz (en çok {args.max_mac} bacak).")
            return None
        if args.min_mac > args.max_mac:
            print(f"⚠ En az {args.min_mac} maç istendi, ancak en fazla {args.max_mac} maça izin var.")
            return None
    exposure = KM.open_exposure(AI_AREA)
    repo = Path(__file__).resolve().parents[1]
    initial_checkout = RK.checkout(repo)

    if args.pull and not args.no_pull:
        print(f"Global veri: {refresh_global_data()}")
    matches = None
    if analyze_day is _DEFAULT_ANALYZE_DAY and not args.no_oddsmath and not (bool(args.tm) and not args.no_tm):
        snap = Path(AI_AREA) / args.tarih / "nesine_global.json"
        if snap.is_file():
            try:
                refs_file = Path(GLOBAL_FILE)
                if not refs_file.is_file() or snap.stat().st_mtime + 1.0 >= refs_file.stat().st_mtime:
                    from quantfoot.data.disabled_sources import discard_fotmob_snapshot
                    payload = discard_fotmob_snapshot(json.loads(snap.read_text(encoding="utf-8")))
                    rows = payload.get("matches") if isinstance(payload, dict) else None
                    if isinstance(rows, list) and rows:
                        matches = rows
            except (OSError, ValueError):
                matches = None
    if matches is None:
        matches, _, _ = analyze_day(
            dt.date.fromisoformat(args.tarih),
            verbose=False,
            use_oddsmath=not args.no_oddsmath,
            use_tm=bool(args.tm) and not args.no_tm,
        )
    kickoff = {int(m["code"]): dt.datetime.fromisoformat(m["kickoff_iso"]) for m in matches}
    by_code = {int(m["code"]): m for m in matches}
    # Araştırma notları (tahminler/<ai>/arastirma/<gün>/): yalnız veto (elenir) ve uyarı (işaret); P'ye dokunmaz.
    notes = AN.load_day(args.tarih, root=AI_AREA / "arastirma", matches=matches)
    run_inputs = RK.setup_input(matches, notes, exposure, vars(args))
    now = dt.datetime.now(TSI)
    if pol.name == "banko":
        min_prob = args.min_olasilik if args.min_olasilik is not None else pol.min_prob
    elif pol.name == "yuksek_oran":
        # Rare selections are screened by the mode's sharp-concordance and EV guard.
        # Keep any explicitly requested minimum rather than replacing it with risk's.
        min_prob = max(pol.min_prob, args.min_olasilik or 0.0)
    else:
        # hedef oranlı / risk: sert taban 0,60 (Ramazan, 29 Kas); tercih eşiği plan_target_coupon içinde 0,65
        if args.min_olasilik is not None and args.min_olasilik + 1e-12 < TARGET_ODDS_HARD_MIN_P:
            print(f"⚠ --min-olasilik {args.min_olasilik:g} sert tabanın (%{TARGET_ODDS_HARD_MIN_P * 100:.0f}) altında; taban uygulandı.")
        min_prob = max(TARGET_ODDS_HARD_MIN_P, args.min_olasilik if args.min_olasilik is not None else TARGET_ODDS_HARD_MIN_P)
    live_cal = load_live_calibration()
    # Build on the LOWER of two bulletin reads (the feed can serve two prices for one selection), re-read after
    # building, and rebuild once if a coupon fell under the target on the re-read odds.
    if args.model_bacak:
        args.dogrudan = False
    if args.haric:  # selections ruled out by the deep-research check (scripts/kupon_kur.py)
        drop = {tuple(x.split("|", 1)) for x in args.haric if "|" in x}
        whole = {x.strip() for x in args.haric if "|" not in x}
        for m in matches:
            m["selections"] = [] if str(m["code"]) in whole else                 [x for x in m.get("selections") or [] if (str(m["code"]), x.get("key")) not in drop]
    live, _ = read_bulletin_odds()
    live_stats = apply_live_odds(matches, live)
    print(live_odds_note(live_stats))
    if not live_stats["live_read"]:
        print("Canlı oranlar doğrulanamadı; kupon önerilmedi.")
        return None
    rebuilt = False
    last_plans: list[dict] = []
    # Optional user-selected margin over the minimum: Nesine odds can flicker between reads
    # (20 Nov: coupons built at 5.00-5.04 were 4.86-4.93 minutes later). The minimum itself stays the hard floor.
    build_target = args.hedef * (1 + max(args.tampon, 0.0))
    for attempt in range(MAX_BUILD_ATTEMPTS):
        now = dt.datetime.now(TSI)
        tier_iterator = iter_coupon_pool_tiers(
            matches,
            now,
            pol,
            min_odds=args.min_oran,
            min_prob=min_prob,
            allow_espn=args.espn,
            direct_only=args.dogrudan,
            exclude_cups=args.kupasiz,
            main_markets_only=args.ana_pazar,
            allow_mid_researched=not args.yalniz_keskin,
            family=args.aile,
            calibration=live_cal or None,
            family_ev=not args.aile_ev_kapali,
            banko_min_ev=banko_min_ev,
            notes=notes,
            keep_all=True if (args.bacak or args.en_fazla_bacak or args.aile == "karma") else None,
            max_price_age_h=max_age,
            hard_min_odds=hard_min_odds,
            requested_min_p=args.min_olasilik,
            allow_ev_fallback=args.min_ev is None,
        )
        pools = next(tier_iterator)
        cached_tiers = [pools]

        def tiers():
            yield from cached_tiers
            for tier in tier_iterator:
                cached_tiers.append(tier)
                yield tier

        n_mid_pools = sum(1 for p in pools if p[0].get("tier") == "orta")
        if attempt == 0:
            print(f"{sum(1 for m in matches if m.get('status') == 'fiyatlandı')} maç global fiyatlı; {len(pools)} maç kupona uygun "
                  f"({len(pools) - n_mid_pools} keskin + {n_mid_pools} araştırmalı orta güven).")
        stale = sum(1 for m in matches if m.get("status") == "fiyatlandı" and (price_age_hours(m, now) or 0) > max_age)
        if attempt == 0:
            print(reference_age_line(matches, now, max_age))
        if stale and attempt == 0:
            print(f"⚠ {stale} maçın genel referansı {max_age:g} saatten eski; uygunluk her seçimin kendi referansıyla denetlenir.")

        max_legs = min(KM.S.BANKO_HARD_MAX_LEGS if pol.name == "banko" and args.bacak == KM.S.BANKO_HARD_MAX_LEGS else pol.max_legs, args.max_mac or max_legs_for(args.hedef))
        prior = ({str(code).strip() for code in prior_coupon_codes(args.tarih, args.hedef, args.aile, mode=pol.name)}
                 if args.max_ortak >= 0 else set())
        if prior and attempt == 0:
            print(f"Bugünkü diğer kuponlarda {len(prior)} maç var: her kupon bunlardan en çok {args.max_ortak} tanesini paylaşır.")
        if args.hic_kullanilmamis:
            earlier = all_coupon_legs_today(args.tarih)
        elif pol.name == "banko":
            earlier = prior_coupon_legs(args.tarih, args.hedef, args.aile, ignore_set=True, mode=pol.name)
        else:
            earlier = [] if (args.yeni_set or args.tekrar_serbest) else prior_coupon_legs(args.tarih, args.hedef, args.aile, mode=pol.name)
        if earlier and attempt == 0:
            mac_msg = ("banko'da bir maç en çok 1 kupona girer" if pol.name == "banko"
                       else f"bir maç setin en çok {args.mac_limit} kuponunda, farklı tercihle yer alabilir")
            print(f"Setin diğer kuponlarında {len(earlier)} tercih ({len({x['code'] for x in earlier})} maç) var: aynı tercih "
                  f"tekrar edilmez; {mac_msg}.")
        coupons = []
        for _ in range(args.adet):
            chosen = earlier + [leg for c in coupons for leg in c["legs"]]
            # User rule (20 Nov): never the same selection twice; the same match may come back with another compatible
            # selection (e.g. 3,5 Alt in one coupon, MS 1 or KG in another), but at most --mac-limit coupons per match
            # so the set is spread over the ~200 matches of the day.
            n_used: dict = {}
            for leg in chosen:
                code = str(leg["code"]).strip()
                n_used[code] = n_used.get(code, 0) + 1

            cap = None  # 4 Ara (Ramazan): toplam oran tavanı yok

            def solve(pl, target, *, max_legs, min_legs=1):
                return best_coupon(pl, target, max_legs, min_legs, max_total_odds=cap,
                                   probability_fn=lambda leg: KM.leg_effective_prob(leg, pol.name),
                                   **({"strict_target": True} if args.hedef_ustu else {}))

            def build(pl):
                use_opt = args.bacak is not None or args.en_fazla_bacak is not None or pol.name != "banko"
                if use_opt and args.yontem != "guvenli":
                    plan = plan_target_coupon(
                        pl, build_target, args.min_mac, max_legs,
                        exact=args.bacak is not None, banko=pol.name == "banko", best_fn=solve,
                        hard_p=min_prob if pol.name == "yuksek_oran" else TARGET_ODDS_HARD_MIN_P,
                        prefer_p=min_prob if pol.name == "yuksek_oran" else TARGET_ODDS_PREFER_MIN_P,
                    )
                    last_plans.append(plan)
                    if plan["unreachable"]:
                        return None
                    return plan["coupon"]
                return (safest_first_coupon(pl, build_target, max_legs, min_legs=args.min_mac,
                                             max_total_odds=cap) if args.yontem == "guvenli"
                        else solve(pl, build_target, max_legs=max_legs, min_legs=args.min_mac))

            c = None
            for tier_index, tier in enumerate(tiers()):
                free = drop_conflicts([p for p in tier if n_used.get(str(p[0]["code"]).strip(), 0) < args.mac_limit
                                       and exposure.get(str(p[0]["code"]).strip(), 0) < pol.guard.max_coupons_per_match], chosen)
                if len(free) < args.min_mac:
                    continue
                try:
                    c = highest_goal_coupon(free, build) if args.aile == "yuksek_gol" else build(free)
                    shared = [leg for leg in (c or {}).get("legs", []) if str(leg["code"]).strip() in prior]
                    if c is not None and args.max_ortak >= 0 and len(shared) > args.max_ortak:
                        keep = {str(leg["code"]).strip() for leg in sorted(shared, key=lambda x: -x["p_low"])[:args.max_ortak]}
                        c = build([p for p in free if str(p[0]["code"]).strip() not in prior or str(p[0]["code"]).strip() in keep])
                except RuntimeError as exc:
                    print(exc)
                    return None
                if c is not None:
                    pools = tier
                    if tier_index:
                        print("İlk havuzda hedefe uygun kupon yok; mevcut kurallara uyan genişletilmiş havuz kullanıldı.")
                    break
            if c is None:
                break
            coupons.append(c)

        if review is not None and (not coupons or not review([leg for c in coupons for leg in c["legs"]], matches)):
            return None
        live, flicker = read_bulletin_odds() if coupons else ({}, {})
        now = dt.datetime.now(TSI)
        change_notes = recheck_odds(coupons, live, flicker) if coupons else []
        eff_min_odds = hard_min_odds if pol.name == "banko" else args.min_oran
        invalid = [c for c in coupons if any(kickoff[int(x["code"])] <= now
                   or (args.min_olasilik is not None and x["p"] + 1e-12 < args.min_olasilik)
                   or live.get(int(x["code"]), {}).get(x["key"], 0) < eff_min_odds
                   or (age := price_age_hours(by_code[int(x["code"])], now, x)) is None or not 0 <= age <= max_age
                   for x in c["legs"])
                   or not meets_total([x["odds"] for x in c["legs"]], args.hedef, args.hedef_ustu)
                   or not (args.min_mac <= len(c["legs"]) <= max_legs)]
        if coupons and not live:
            print("Son canlı kontrol başarısız; kupon önerilmedi.")
            return None
        if coupons:
            # Do not fail every live run because an unrelated quote moves. Re-optimize
            # when a selected price differs or a selected leg fails the final checks.
            changed = any(x.get("status") != "kontrol edildi" for c in coupons for x in c["legs"])
            if attempt < MAX_BUILD_ATTEMPTS - 1 and (invalid or changed):
                apply_live_odds(matches, live)
                rebuilt = True
                continue
            if changed and not invalid:
                print("Seçilen oranlar kararlı değil; en iyi kupon yeniden doğrulanamadı, öneri yok.")
                return None
        break
    if rebuilt:
        change_notes.insert(0, "Son bülten kontrolünden sonra kupon güncel oranlarla yeniden kuruldu")
    # The target is a MINIMUM (user rule, 20 Nov: "minimum 5 oran" — 6 or 7 is fine, under 5 never). A coupon that
    # is still under it on the live re-read is never offered.
    if invalid:
        coupons = [c for c in coupons if c not in invalid]
        change_notes.append(f"{len(invalid)} kupon son bültende bacak veya toplam oran koşulunu karşılamadığı için çıkarıldı")
    coupons, guard_notes = apply_mode_guard(coupons, args.mod, live or None, exposure)
    change_notes += guard_notes
    if not coupons:
        # Kullanıcı kuralı (Ramazan, 22 Kas; kural onarımı 28 Kas): banko bacaklarla kurulamıyorsa kupon UYDURULMAZ.
        plan = next((p for p in reversed(last_plans) if p.get("unreachable") or p.get("warning")), None)
        print(plan["warning"] if plan and plan.get("warning") else HONEST_NO_COUPON)
        return None
    decision = _utc_now()
    retained = []
    for c in coupons:
        if all((observed := aware_timestamp(leg.get("odds_observed_at"))) is not None
               and (feed_kickoff := aware_timestamp(leg.get("kickoff_iso"))) is not None
               and feed_kickoff == kickoff[int(leg["code"])]
               and observed <= decision < feed_kickoff
               and publication_reference_fresh(by_code[int(leg["code"])], leg, decision, max_age)
               for leg in c["legs"]):
            retained.append(c)
    if len(retained) != len(coupons):
        change_notes.append(f"{len(coupons) - len(retained)} kuponun oran zamanı, referans tazeliği veya bülten başlama saati doğrulanamadı")
    coupons = retained
    if not coupons:
        print("Son bülten oranı, referans tazeliği ve maçın başlama saati birlikte doğrulanamadı; kupon önerilmedi.")
        return None
    for c in coupons:  # scores consistent with each leg + 100 TL tek-bacak sigortalı sistem alternatifi
        for leg in c["legs"]:
            m = by_code[int(leg["code"])]
            matching = [s for s in m.get("selections", []) if s.get("key") == leg.get("key")]
            if len(matching) == 1:
                selection = matching[0]
                source, observed_at = direct_quote_identity(m, selection)
                fair = selection.get("fair_prob")
                if (is_sharp_source(source) and observed_at and dt.timedelta(0) <= decision - observed_at <= MAX_REF_AGE
                        and isinstance(fair, (float, int)) and 0 < fair < 1):
                    leg["opening_reference"] = {"source": source, "at": observed_at.isoformat(), "fair_prob": fair}
            priced = PRICED.get(int(leg["code"]))
            leg["scores"] = consistent_scores(priced["joint"], leg.get("name", "")) if priced else []
        if pol.name == "banko":
            attach_insured_system(c, budget_tl=100.0)
    fam_txt = "" if args.aile == "karma" else f" — {FAMILIES[args.aile]}"
    plan_md = next((p for p in last_plans if p.get("coupon")), None) or next((p for p in reversed(last_plans) if p.get("warning")), None)
    md = [f"# {args.tarih} — Nesine en az {args.hedef:g} oranlık kupon{fam_txt} ({now:%H:%M} TSİ)", ""]
    if plan_md and plan_md.get("warning"):
        md += [f"> {plan_md['warning']}", ""]
    md += [
          "Olasılıklar global keskin fiyattan (Pinnacle / Smarkets / Matchbook / Betfair borsası), oranlar Nesine'den. "
          + ("Yöntem: her maçın en olası seçimi alınır, maçlar **%100'e en yakından** başlayarak sıralanır ve Nesine "
             "oranı hedefe ulaşana kadar eklenir." if args.yontem == "guvenli" else
             "Yöntem: toplam Nesine oranı **en az** hedef olan (daha yüksek olabilir, altı asla) kuponlar arasında "
             "**birleşik tutma olasılığı en yüksek** olan.")
          + " Oranlar maç saatine kadar değişebilir; oynamadan önce Nesine'de kontrol edin.", ""]
    md += research_notes_section(notes, matches)
    md += [f"> {reference_age_line(matches, now, max_age)}", "", f"> {live_odds_note(live_stats)}", ""]
    if stale:
        md += [f"> ⚠ {stale} maçın global fiyatı {max_age:g} saatten eski olduğu için kupona alınmadı "
               "(eski fiyat sakatlık / kadro haberinden önce kalmış olabilir).", ""]
    if coupons:
        md += [f"> **Oran kontrolü {coupons[0]['odds_checked_at']} TSİ:** kupon kurulduktan sonra Nesine bülteni yeniden "
               "çekildi ve her tercih tek tek karşılaştırıldı. "
               + ("Tüm oranlar aynı." if not change_notes else "Değişenler: " + "; ".join(change_notes)), ""]
    for i, c in enumerate(coupons, 1):
        md += [f"## Kupon {i}: Nesine oranı **{c['nesine_odds']:.2f}** · tutma olasılığı **%{c['probability'] * 100:.1f}** "
               f"(güvenilir alt sınır %{c.get('probability_low', c['probability']) * 100:.1f}) "
               f"· global adil oranı {c['global_fair_odds']:.2f} · {len(c['legs'])} maç (MBS en az {c['min_mbs']})", "",
               # 26 Nov: on settled 18-21 Nov selections Nesine paid on average 17 % less than the true odds, so the
               # expected return is shown for every coupon (tutma olasılığı x Nesine oranı - 1)
               f"> **Beklenen getiri: %{c['probability'] * c['nesine_odds'] * 100 - 100:+.0f}** — 100 TL'lik bu kupon "
               f"uzun vadede ortalama {c['probability'] * c['nesine_odds'] * 100 - 100:+.0f} TL getirir "
               "(eksi = Nesine bu kuponu gerçek olasılığın altında ödüyor; yalnız --min-ev 0 ile kurulan kuponlar artıda).",
               "",
               "| Saat | Maç | Pazar | Seçim | Nesine oranı | Global olasılık | Global adil oran | Uyumlu skor | MBS | Referans | Ref. yaşı | Fiyat | Araştırma |",
               "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for leg in c["legs"]:
            md.append(f"| {leg['kickoff'][11:]} | {leg['match']} | {leg['market']} | {leg['selection']} | {leg['odds']:.2f} | "
                      f"%{leg['p'] * 100:.1f} | {1 / leg['p']:.2f} | "
                      f"{(leg['scores'][0][0] + ' (%' + format(leg['scores'][0][1] * 100, '.1f') + ')') if leg.get('scores') else '-'} | {leg['mbs']} | {leg['reference']} | "
                      f"{fmt_ref_age(leg.get('ref_age_h'))} | "
                      f"{'doğrudan' if leg.get('direct') else 'model'} | {'var' if leg.get('researched') else 'yok'}"
                      + (" · ⚠ NOT UYARI" if (leg.get("arastirma") or {}).get("durum") == "uyari"
                         else " · not yok" if (leg.get("arastirma") or {}).get("durum", "not_yok") == "not_yok" else "") + " |"
                      + (f" ⚠ {leg['status']}" if leg.get("status") not in (None, "kontrol edildi") else ""))
        md += ["", "**Gerekçeler**", ""]
        md += [f"- **{leg['match']} — {leg['market']}: {leg['selection']}** — {leg_reason(leg)}" for leg in c["legs"]]
        g = c.get("guard") or {}
        if g:
            md += ["", f"**{g['mode'].capitalize()} kontrolü geçti** — {g['honest']}."
                   + ("" if not g["warnings"] else " Uyarılar: " + "; ".join(g["warnings"]))]
        md += ["", f"Kuponun tutma olasılığı %{c['probability'] * 100:.1f} · **beklenen değer (EV) %{100 * (c.get('ev') or 0.0):+.1f}**: "
                   "düşük oranlı bir bacak bile kesin değildir (1,20 oranlı seçim globalde ~%75-80 ihtimal demektir).", ""]
        if (c.get("ev") or 0.0) < -0.25:
            md += [f"> ⚠ **KASA KORUMA UYARISI (Yüksek Bileşik Nesine Marjı):** Bu düz kombinenin beklenen getirisi "
                   f"**%{100 * (c['ev']):+.1f}**. Sermayeyi korumak için tüm parayı düz kombineye yatırmak yerine "
                   "aşağıdaki tek-bacak sigortalı sistemi veya 2–3 maçlı düşük-marjlı değer kuponunu tercih edin.", ""]
        ins = c.get("insured_system_100tl")
        if ins:
            sz_s = ",".join(str(x) for x in ins["sizes"])
            lo_m, hi_m = ins["one_miss_payout_range"]
            md += [f"- **100 TL Tek-Bacak Sigorta Alternatifi (`Sistem {sz_s}`):** {ins['n_cols']} kolon × {ins['stake_per_col']:.0f} TL = "
                   f"**{ins['total_cost']:.0f} TL** · En az {len(c['legs']) - 1}/{len(c['legs'])} isabet: **%{100 * ins['p_at_least_n_minus_1']:.1f}** "
                   f"(1 firede **{lo_m:.0f}–{hi_m:.0f} TL** kurtarma vs düzde 0 TL · tam isabette **{ins['max_payout']:.0f} TL**)", ""]
    if plan_md:
        if plan_md.get("used_floor") is not None and pol.name != "banko":
            md += [f"> Bacak tabanı: kalibre P ≥ %{100 * plan_md['used_floor']:.0f} "
                   f"(tercih %{TARGET_ODDS_PREFER_MIN_P * 100:.0f}, sert %{TARGET_ODDS_HARD_MIN_P * 100:.0f}; banko %{MIN_CALIBRATED_P * 100:.0f}).", ""]
        md += comparison_markdown(plan_md.get("alternatives") or [])
        md += diversity_markdown(plan_md.get("diversity") or [])
    if args.yontem == "guvenli" and coupons:
        ref = best_coupon(pools, args.hedef, max_legs)
        if ref:
            md += [f"> Karşılaştırma: aynı hedef için birleşik olasılığı en yüksek kupon {len(ref['legs'])} maçla "
                   f"%{ref['probability'] * 100:.1f} (bkz. --yontem optimum).", ""]
    if args.yontem == "optimum" and coupons:
        ref = safest_first_coupon(pools, args.hedef, max_legs)
        md += [("> Karşılaştırma: en düşük oranları biriktiren eski 'güvenli' yöntem aynı hedef için "
                f"{len(ref['legs'])} maçla %{ref['probability'] * 100:.1f}." if ref else
                f"> Karşılaştırma: eski 'güvenli' yöntem bu hedefe {max_legs} maçla ulaşamıyor."), ""]
    md += ["> Fiyat: **doğrudan** = olasılık bu seçimin kendi global borsa fiyatından; **model** = global 1X2 ve Alt/Üst "
           "fiyatından gol modeliyle türetildi (daha az güvenilir). Yalnız doğrudan için: --dogrudan."]
    run_record = RK.make_record(start=initial_checkout, end=RK.checkout(repo), inputs=run_inputs,
                                profile=ai_name(), mode=pol.name, date=args.tarih, family=args.aile,
                                target=args.hedef, decision=decision, legs=[leg for c in coupons for leg in c["legs"]])
    md += ["", RK.markdown(run_record), ""]
    d = AI_AREA / args.tarih  # coupons live only in this AI's own folder (user rule)
    payload = {"target": args.hedef, "family": args.aile, "mode": args.mod, "hard_min_odds": hard_min_odds,
               "created": now.isoformat(timespec="seconds"), "decision_utc": decision.isoformat(),
               "run_record": run_record, "coupons": coupons}
    if args.hedef_ustu:
        payload["strict_target"] = True
    if args.min_olasilik is not None:
        payload["hard_min_probability"] = args.min_olasilik
    if pol.name == "banko" and args.bacak == KM.S.BANKO_HARD_MAX_LEGS:
        payload["six_leg_reason"] = args.alti_bacak_gerekce.strip()
    stage_token = os.environ.get(STAGE_ENV)
    dest = staging_area(d, stage_token) if stage_token else d
    path = publish_coupon_files(dest, args.hedef, args.aile, now, payload, "\n".join(md) + "\n",
                                new_set_file=SET_FILE if args.yeni_set and not stage_token else None)
    if stage_token:
        print(f"Son canlı denetim bekleniyor; henüz yayımlanmadı: {path.stem}")
        return path
    print("\n".join(md))
    print(f"\n-> {path.with_suffix('.md').relative_to(DAILY.parents[1])}")
    try:  # keep this AI's mac_tahminleri.csv in step with the new coupons
        import ai_tahmin  # noqa: PLC0415
        ai_tahmin.export(args.tarih, matches)  # this run's own analysis, not the shared report files
    except Exception as exc:
        raise RuntimeError(f"Kupon kaydedildi ancak CSV güncellenemedi: {path}") from exc
    return path


if __name__ == "__main__":
    main()
