"""Kupon kuralları — 21 Kasım 2026 kupon post-mortem'undan.

Tahminler tek tek büyük ölçüde kalibreydi; kuponlar yatma nedeni bacak seçimiydi
(beraberlik, KG, ev/deplasman golü, düşük P'li yüksek oran, 5+ bacak çarpımı).

Bu modül banko kupon bacaklarını şu kurallarla süzgeçler:

* Aile listesi kalibrasyon dosyasından, tek günlük residualin büzülmesiyle
  (önsel n = 150). n < 40 aileler kabul edilmez. Pozitif residual P'ye eklenmez.
* Düzeltilmiş P = model P + min(0, büzülmüş aile/isim residuali) + min(0, büzülmüş
  bant residuali); taban ``MIN_CALIBRATED_P`` (%70).
* Aynı maçtan tek bacak; beraberlik bacağı yok (MS 0, İY X, İY/MS …/X …);
  Karşılıklı gol, İlk gol, ev/deplasman gol bacakları yasak.
* Toplam korner Alt/Üst (ölçümle doğrulanmış çizgiler) izinli banko ailesidir; aynı kurallara tabidir.
* Bacak oranı ≥ 1.20 (Nesine tabanı).
* 2–5 bacak (gerekçeliyse açıkça 6). P(kupon) düzeltilmiş P'lerin çarpımıdır;
  2 kurala uygun bacak bile yoksa kupon boş döner ve dürüst not yazılır (kural gevşetilmez).
* 29 Kas post-mortem: aynı pazar + aynı kickoff penceresinde iki yazı-tura (P < 0,50) bacak yok;
  aynı maçta çelişen bacak yok; korner çizgisi beklentiden en az 1,5 uzak; kupon başına en çok 2 korner;
  banko'da bir maç en çok bir kupona girer; Asya/alt lig zayıf referans "zayıf ref, banko değil".

Üretim yolu: ``scripts/nesine_kupon.py`` banko modunda havuzu bu süzgeçten geçirir
(eski ``filter_pools_for_mode`` 0.65 tabanı durur; bu kurallar daha sıkıdır).
"""

from __future__ import annotations

import datetime as dt
import json
import math
import re
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path
from typing import Any

from quantfoot import settings as S
from quantfoot.markets.market_diagnosis import (
    MarketDiagnosis,
    canonical_name,
    classify_family,
    diagnose_selection,
)
from quantfoot.paths import REPO_ROOT

MIN_CALIBRATED_P = 0.70
DEFAULT_MIN_LEGS = 2   # Ramazan'ın kuralı (kural onarımı 28 Kas): banko kupon 2–5 bacak
DEFAULT_MAX_LEGS = 5   # varsayılan üst sınır; gerekçeliyse açıkça 6 istenebilir
HARD_MAX_LEGS = 6      # hiçbir banko kupon 6 bacağı aşmaz
HONEST_EMPTY_NOTE = ("Banko kurallarına (düzeltilmiş P ≥ %70, oran ≥ 1,20, maç başına tek bacak, yasak aile yok) "
                     "uyan yeterli bacak yok; kupon kurulmadı, kural gevşetilmedi.")
DEFAULT_CALIBRATION_PATH = REPO_ROOT / "data/calibration/coupon_family_calibration.json"

# 29 Kas 2026 post-mortem kuralları (Faz 1)
COIN_FLIP_P = 0.50
KICKOFF_WINDOW_MINUTES = 60
CORNER_MIN_DISTANCE = 1.5
MAX_CORNER_LEGS = 2
WEAK_REF_REASON = "zayıf ref, banko değil"

# Asya ve alt ligler: eğitim/kalibrasyon setinde yok veya referanslar ince (29 Kas sabah kuponları).
# "Japonya" tek başına J1'i (matches.csv'de var) işaretlemesin; yalnız J2/J3 ve açıkça zayıf ligler.
_THIN_LEAGUE_TOKENS: tuple[str, ...] = (
    "hong kong", "hongkong",
    "endonezya", "indonesia", "indonezya",
    "tayvan", "taiwan",
    "guney kore", "güney kore", "k-league", "k league", "kore 2", "kore k-league",
    "japonya 2", "japonya 3", "j-league 2", "j-league 3", "j2 lig", "j3 lig",
    "japan football league", "jfl",
    "vietnam", "tayland", "thailand", "malezya", "malaysia",
    "singapur", "singapore", "hindistan", "filipin", "philippines",
    "kambocya", "kamboçya", "myanmar", "laos",
)

BANNED_FAMILIES = frozenset({
    "Karşılıklı gol",
    "Ev sahibi golleri",
    "Deplasman golleri",
    "İlk gol",
    "Çifte şans",
    "Handikap",
})

# Ramazan onayı (29 Kas, t285): takım golü ÜST çizgileri (Ev/Dep 0.5/1.5/2.5 Üst) kupona açık — P ≥ 0,70 ve
# data/calibration/pazar_politikasi.json eşik/kapalı lig. Takım golü Alt, "Gol Atar/Atamaz", İY takım golü ve kombine
# parça olarak takım golü yasak kalır.
TEAM_OVER_ALLOWED = re.compile(r"^(Ev|Dep)\s+[012][.,]5\s+Üst$")
TEAM_OVER_MIN_P = 0.70


def team_over_allowed(name: str | None) -> bool:
    return bool(TEAM_OVER_ALLOWED.match(" ".join((name or "").split())))


def family_banned(family: str, name: str | None = None) -> bool:
    """Yasak aile mi? (izinli takım golü Üst çizgileri hariç)"""
    return family in BANNED_FAMILIES and not team_over_allowed(name)


# 2Y KG ailesi bugün yalnız "Yok" ile ölçüldü; "Var" aynı ailede olsa da yasak.
FAMILY_NAME_ALLOW = {
    "2Y karşılıklı gol": frozenset({"2Y KG Yok"}),
}

_DRAW_EXACT = frozenset({
    "MS 0", "MS X", "İY 0", "İY X", "2Y 0", "2Y X", "X", "0",
    "Skor 0-0", "İY Skor 0-0", "2Y Skor 0-0",
})


def is_draw_leg(name: str | None) -> bool:
    """MS 0 / İY X / İY/MS …/X / 0-0 skor — banko kuponunda yok."""
    n = canonical_name(name)
    inner = n
    if inner.startswith("DEĞİL(") and inner.endswith(")"):
        return False  # "DEĞİL(MS 0)" beraberlik değil
    if inner in _DRAW_EXACT:
        return True
    if re.search(r"\b(beraberlik|berabere)\b", inner, re.IGNORECASE):
        return True
    if inner.startswith("İY/MS"):
        rest = inner[len("İY/MS"):].strip()
        parts = [p for p in re.split(r"[/\s]+", rest) if p]
        if any(p in {"0", "X"} for p in parts):
            return True
    return False


def _combo_parts(name: str) -> list[str]:
    if "&" not in name and " ve " not in name:
        return [name]
    return [p.strip() for p in re.split(r"\s*&\s*|\s+ve\s+", name) if p.strip()]


def shrink_residual(residual: float, n: int, prior_n: int) -> float:
    """James–Stein / önsel büzme: residual · n/(n+prior_n). n=0 → 0."""
    if n <= 0 or prior_n < 0:
        return 0.0
    return float(residual) * (n / (n + prior_n))


def _clip_positive(delta: float) -> float:
    """Tek günlük şanslı residual P'yi şişirmesin."""
    return delta if delta < 0 else 0.0


@dataclass(frozen=True)
class Calibration:
    """Aile / bant / isim-kalıbı residual tablosu (dosyadan veya testten)."""

    prior_n: int = 150
    min_family_n: int = 40
    max_negative_residual: float = -0.01
    headline_min_n: int = 30
    headline_max_negative_residual: float = -0.02
    families: Mapping[str, Mapping[str, Any]] = field(default_factory=dict)
    bands: Sequence[Mapping[str, Any]] = field(default_factory=tuple)
    name_patterns: Sequence[Mapping[str, Any]] = field(default_factory=tuple)

    @classmethod
    def from_dict(cls, raw: Mapping[str, Any]) -> "Calibration":
        return cls(
            prior_n=int(raw.get("prior_n", 150)),
            min_family_n=int(raw.get("min_family_n", 40)),
            max_negative_residual=float(raw.get("max_negative_residual", -0.01)),
            headline_min_n=int(raw.get("headline_min_n", 30)),
            headline_max_negative_residual=float(raw.get("headline_max_negative_residual", -0.02)),
            families=dict(raw.get("families") or {}),
            bands=tuple(raw.get("bands") or ()),
            name_patterns=tuple(raw.get("name_patterns") or ()),
        )


@lru_cache(maxsize=4)
def load_calibration(path: str | Path | None = None) -> Calibration:
    p = Path(path) if path is not None else DEFAULT_CALIBRATION_PATH
    return Calibration.from_dict(json.loads(p.read_text(encoding="utf-8")))


def default_calibration() -> Calibration:
    return load_calibration()


def family_shrunk_residual(family: str, cal: Calibration) -> float | None:
    """Aile residuali büzülmüş; aile yoksa None."""
    rec = cal.families.get(family)
    if not rec:
        return None
    return shrink_residual(float(rec.get("residual") or 0.0), int(rec.get("n") or 0), cal.prior_n)


def family_allowed(family: str, cal: Calibration | None = None) -> bool:
    """Sert yasak listesi + büzülmüş residual / örnek sayısı süzgeci."""
    cal = cal or default_calibration()
    if family in BANNED_FAMILIES:
        return False
    rec = cal.families.get(family)
    if not rec:
        return False
    n = int(rec.get("n") or 0)
    if n < cal.min_family_n:
        return False
    shrunk = shrink_residual(float(rec.get("residual") or 0.0), n, cal.prior_n)
    if shrunk < cal.max_negative_residual:
        return False
    hl = rec.get("headline") or {}
    hn = int(hl.get("n") or 0)
    if hn >= cal.headline_min_n:
        hres = hl.get("residual")
        if hres is not None:
            h_shrunk = shrink_residual(float(hres), hn, cal.prior_n)
            if h_shrunk < cal.headline_max_negative_residual:
                return False
    return True


def _name_pattern_residual(name: str, cal: Calibration) -> tuple[float, int] | None:
    for pat in cal.name_patterns:
        try:
            if re.search(str(pat["pattern"]), name):
                return float(pat.get("residual") or 0.0), int(pat.get("n") or 0)
        except re.error:
            continue
    return None


def _band_residual(p: float, cal: Calibration) -> tuple[float, int]:
    for b in cal.bands:
        lo, hi = float(b["lo"]), float(b["hi"])
        if lo <= p < hi:
            return float(b.get("residual") or 0.0), int(b.get("n") or 0)
    return 0.0, 0


def calibrate_p(p: float, name: str | None, cal: Calibration | None = None,
                family: str | None = None) -> float:
    """Model P + (yalnız negatif) büzülmüş aile/isim ve bant düzeltmesi, [0, 1] aralığında."""
    cal = cal or default_calibration()
    n = canonical_name(name)
    fam = family or classify_family(n)
    name_hit = _name_pattern_residual(n, cal)
    if name_hit is not None:
        raw, nn = name_hit
        fam_delta = _clip_positive(shrink_residual(raw, nn, cal.prior_n))
    else:
        rec = cal.families.get(fam)
        if rec:
            fam_delta = _clip_positive(shrink_residual(float(rec.get("residual") or 0.0),
                                                       int(rec.get("n") or 0), cal.prior_n))
        else:
            fam_delta = 0.0
    b_raw, b_n = _band_residual(float(p), cal)
    band_delta = _clip_positive(shrink_residual(b_raw, b_n, cal.prior_n))
    return min(1.0, max(0.0, float(p) + fam_delta + band_delta))


_TEAM_PREFIX = re.compile(r"^(ev|dep|deplasman|ev sahibi|evsahibi|misafir)\b", re.IGNORECASE)
_HARD_BANNED_PATTERNS: tuple[tuple[re.Pattern[str], str], ...] = (
    (re.compile(r"İY\s*/\s*MS|IY\s*/\s*MS|İlk\s*Yarı\s*/\s*Maç\s*Sonucu", re.IGNORECASE), "İY/MS bacağı yasak"),
    (re.compile(r"İY\s*/\s*2Y|IY\s*/\s*2Y", re.IGNORECASE), "İY/2Y bacağı yasak"),
    (re.compile(r"^(doğru\s*)?skor\b|\bskor\s*\d", re.IGNORECASE), "skor bacağı yasak"),
    (re.compile(r"\bKG\b|karşılıklı\s*gol|\bBTTS\b", re.IGNORECASE), "KG/BTTS bacağı yasak"),
    (re.compile(r"ilk\s*gol", re.IGNORECASE), "ilk gol bacağı yasak"),
    (re.compile(r"çifte\s*şans|cifte\s*sans|^ÇŞ\b|^CS\b|\bİY\s*ÇŞ\b", re.IGNORECASE), "çifte şans bacağı yasak"),
    (re.compile(r"handikap|^hnd\b|^hnd\s*\(|^AH\b", re.IGNORECASE), "handikap bacağı yasak"),
    (re.compile(r"\btek\s*/\s*çift\b|^(İY\s+|2Y\s+)?(tek|çift)$", re.IGNORECASE), "tek/çift bacağı yasak"),
)


# İzinli istisnalar (Ramazan, 28 Kas ince ayar): 2. yarı KG Yok iyi aile (denetimde 13'te 10); maç geneli KG ve
# 2Y KG Var yasak kalır.
_ALLOWED_KG = re.compile(r"^(2Y|2\.?\s*Yarı|İkinci\s*Yarı)\s*KG\s*Yok$", re.IGNORECASE)
# Takımın yarı KAZANMA pazarları izinli ("Ev En Az Bir Yarıyı Kazanır", "Dep Her İki Yarıyı Kazanamaz" ...);
# yalnız "iki yarıda gol atar/atamaz" takım golü sayılır.
_HALF_WIN = re.compile(r"yarıyı\s+kazan", re.IGNORECASE)
# DEĞİL(MS 0) = 12 → çifte şans
_DC_NEGATED_DRAW = re.compile(r"^(MS\s*)?(0|X|1|2)$", re.IGNORECASE)  # DEĞİL(MS 0/1/2) = 12 / X2 / 1X


def normalize_leg_name(name: str) -> str:
    """Eşanlamlı yazımları tek ada indir ("2. Yarı KG Yok" → "2Y KG Yok", "Herhangi Bir Yarıyı" → "En Az Bir Yarıyı")."""
    n = " ".join((name or "").split())
    if _ALLOWED_KG.match(n):
        return "2Y KG Yok"
    n = re.sub(r"herhangi\s+bir\s+yarıyı", "En Az Bir Yarıyı", n, flags=re.IGNORECASE)
    m = re.match(r"^(.*Yarıyı)\s+Kazanamaz$", n, re.IGNORECASE)
    if m:  # "Dep En Az Bir Yarıyı Kazanamaz" = Nesine'deki DEĞİL(Dep En Az Bir Yarıyı Kazanır)
        n = f"DEĞİL({m.group(1)} Kazanır)"
    return n


def hard_banned_reason(name: str) -> str | None:
    """Ramazan'ın kesin yasakları (kural onarımı 28 Kas) — rehabilitasyon/kalibrasyon bunları AÇAMAZ.

    İY/MS, İY/2Y, skor, maç geneli KG/BTTS, 2Y KG Var, İY KG, ilk gol, TAKIM golü ("Ev İki Yarıda Gol Atamaz",
    "Dep Gol Atar", "Ev 0.5 Üst" ...), çifte şans (DEĞİL(MS 0) = 12 dahil), handikap, tek/çift.
    İzinli: "2Y KG Yok" ve takımın yarı kazanma pazarları ("Ev En Az Bir Yarıyı Kazanır" ...).
    """
    n = normalize_leg_name(name).strip()
    if not n:
        return None
    from quantfoot.coupons.pazar_politikasi import user_removed_reason  # 29 Kas: ÇŞ, 0.5 Alt, 1.5 Alt tamamen kalktı
    removed = user_removed_reason(n)
    if removed:
        return removed
    parts = [x.strip() for x in re.split(r"\s*&\s*|\s+ve\s+", n) if x.strip()]
    if len(parts) > 1:  # kombine: her parça ayrı denetlenir ("MS 1 & 2Y KG Yok" izinli, "MS 1 & KG Var" yasak)
        for part in parts:
            why = hard_banned_reason(part)
            if why:
                return f"{why} (kombine parça: {part})"
        return None
    m = re.match(r"^(DEĞİL|DEGIL|NOT)\s*\((.*)\)\s*$", n, re.IGNORECASE)
    if m:  # "DEĞİL(Ev İki Yarıda Gol)" = "Ev iki yarıda gol atamaz" → yine takım golü
        n = normalize_leg_name(m.group(2)).strip()
        if _DC_NEGATED_DRAW.match(n):
            return f"çifte şans bacağı yasak (DEĞİL(MS {n.split()[-1]}) = çifte şans)"
    if n == "2Y KG Yok" or team_over_allowed(n):
        return None
    for pat, why in _HARD_BANNED_PATTERNS:
        if pat.search(n):
            return why
    if _HALF_WIN.search(n):
        return None
    if _TEAM_PREFIX.search(n) and re.search(r"gol|üst|alt|\d", n, re.IGNORECASE):
        return "takım golü bacağı yasak"
    return None


# Ramazan onayı (29 Kas, t287u): maç geneli "KG Var" banko DIŞI (hedef oranlı kupon, tekli liste) P ≥ 0,60 ile açık
# (2025-07+ doğrulama P ≥ 0,60: 1469 maç, %61,8, −1,6 puan). Banko'da yasak kalır (P ≥ 0,70: 50 maç, %58, −14,2).
NONBANKO_ALLOWED = frozenset({"KG Var"})
NONBANKO_KG_VAR_MIN_P = 0.60


def mode_banned_reason(name: str | None, *, banko: bool) -> str | None:
    """Moda göre kesin yasak: banko'da ``hard_banned_reason`` + beraberlik; banko dışında KG Var açık."""
    n = " ".join((name or "").split())
    if not banko and n in NONBANKO_ALLOWED:
        return None
    if is_draw_leg(n):
        return "beraberlik bacağı yasak"
    return hard_banned_reason(n)


@dataclass(frozen=True)
class RuleDecision:
    ok: bool
    reasons: tuple[str, ...]
    family: str
    name: str
    p_cal: float | None
    odds: float | None


def _get(obj: Any, *names: str, default: Any = None) -> Any:
    for n in names:
        v = obj.get(n) if isinstance(obj, Mapping) else getattr(obj, n, None)
        if v is not None:
            return v
    return default


_DIAG_CTX_KEYS = (
    "mu_home",
    "mu_away",
    "home_gk1_out",
    "away_gk1_out",
    "home_top_scorer_out",
    "away_top_scorer_out",
    "home_rate",
    "away_rate",
    "min_side_rate",
    "flags",
    "steam_pp",
    "sharp_steam_pp",
)


def _has_diagnosis_context(obj: Any) -> bool:
    for k in _DIAG_CTX_KEYS:
        if _get(obj, k, default=None) is not None:
            return True
    return False


def _korner_banko_ok(family: str, name: str) -> bool:
    """Toplam korner Alt/Üst (28 Kas, t179u): ölçümle doğrulanmış (çizgi, yön) için izinli banko ailesi.

    Yalnız "Korner <x.5> Üst/Alt"; ilk yarı korneri, kart ve diğer çizgiler beyaz listede kalmaz. Geçerli liste
    ``data/calibration/korner_kalibrasyon.json`` içinde (``scripts/korner_olcum.py``); dosya yok / etkin=false ise kapalı.
    P ≥ 0,70, oran ≥ 1,20 ve diğer tüm kurallar aynen geçerlidir.
    """
    if family != "Korner":
        return False
    from quantfoot.markets.korner_banko import banko_name_allowed

    return banko_name_allowed(name)


def leg_decision(obj: Any, cal: Calibration | None = None, *,
                 min_p: float = MIN_CALIBRATED_P,
                 min_odds: float = S.MIN_LEG_ODDS,
                 max_odds: float | None = S.BANKO_MAX_LEG_ODDS) -> RuleDecision:
    """Tek bacak kural ve teşhis/rehabilitasyon süzgecinden geçer mi?"""
    cal = cal or default_calibration()
    raw_name = _get(obj, "name", "sel", "selection", default="") or ""
    name = canonical_name(normalize_leg_name(raw_name))
    # kısa ad boşsa pazar+seçimden dene
    if not name:
        name = canonical_name(_get(obj, "sel", "selection", default="") or "")
    family = classify_family(name)
    odds_v = _get(obj, "odds", default=None)
    try:
        odds = float(odds_v) if odds_v is not None else None
    except (TypeError, ValueError):
        odds = None
    p_v = _get(obj, "p", "p_cal", "probability", default=None)
    try:
        p = float(p_v) if p_v is not None else None
    except (TypeError, ValueError):
        p = None

    if p is not None and not (math.isfinite(p) and 0 <= p <= 1):
        p = None
    if odds is not None and not math.isfinite(odds):
        odds = None

    diag: MarketDiagnosis | None = None
    if name and _has_diagnosis_context(obj):
        diag = diagnose_selection(name, p if p is not None else 0.0, obj, for_coupon=True)
    explicit_rehab = _get(obj, "rehabilitated", default=None)
    is_rehabilitated = (
        (explicit_rehab is True and (diag is None or diag.ok))
        or (explicit_rehab is None and diag is not None and diag.ok and diag.rehabilitated)
    )

    if p is not None:
        if is_rehabilitated:
            # Rehabilite edilmiş alt-dilim negatif aile/isim sapmasından arındırılmıştır;
            # yalnız bant düzeltmesi ve varsa negatif teşhis düzeltmesi uygulanır.
            b_raw, b_n = _band_residual(float(p), cal)
            band_delta = _clip_positive(shrink_residual(b_raw, b_n, cal.prior_n))
            diag_delta = min(0.0, float(diag.residual_adjustment)) if diag is not None else 0.0
            p_cal = min(1.0, max(0.0, float(p) + band_delta + diag_delta))
        else:
            base_cal = calibrate_p(p, name, cal, family)
            diag_delta = min(0.0, float(diag.residual_adjustment)) if diag is not None else 0.0
            p_cal = min(1.0, max(0.0, base_cal + diag_delta))
    else:
        p_cal = None

    reasons: list[str] = []
    if not name:
        reasons.append("seçim adı yok")
    if is_draw_leg(name):
        reasons.append("beraberlik bacağı yasak")
    hard = hard_banned_reason(name)
    if hard:
        reasons.append(hard)
    if family_banned(family, name):
        reasons.append(f"{family} ailesi yasak")
    elif (not is_rehabilitated and not family_allowed(family, cal) and not _korner_banko_ok(family, name)
          and not team_over_allowed(name)):
        reasons.append(f"{family} ailesi kupon beyaz listesinde değil")
    allowed_names = FAMILY_NAME_ALLOW.get(family)
    if allowed_names is not None and name not in allowed_names:
        reasons.append(f"{family} ailesinde yalnız {', '.join(sorted(allowed_names))} kabul")
    if diag is not None and not diag.ok:
        for r in diag.reasons:
            reasons.append(r)
    for part in _combo_parts(name):
        if part == name and "&" not in name and " ve " not in name:
            continue
        pf = classify_family(part)
        if is_draw_leg(part):
            reasons.append(f"kombine parça beraberlik: {part}")
        if pf in BANNED_FAMILIES:
            reasons.append(f"kombine parça yasak aile ({pf}): {part}")
    if odds is None:
        reasons.append("oran yok")
    else:
        if odds + 1e-12 < min_odds:
            reasons.append(f"oran {odds:.2f} < {min_odds:.2f}")
        if max_odds is not None and odds > max_odds + 1e-12:
            reasons.append(f"oran {odds:.2f} > {max_odds:.2f}")
    if p_cal is None:
        reasons.append("olasılık yok")
    elif p_cal + 1e-12 < min_p:
        reasons.append(f"düzeltilmiş P %{100 * p_cal:.1f} < %{100 * min_p:.0f}")
    league = _get(obj, "league", "lig", "lg", default=None)
    from quantfoot.coupons.pazar_politikasi import policy_reason
    policy_block = policy_reason(name, p_cal, league, banko=True)
    if policy_block:
        reasons.append(policy_block)
    wr = weak_ref_banko_reason(league, _get(obj, "reference", "ref", "kaynak", default=None))
    if wr:
        reasons.append(wr)
    cr = corner_distance_reason(name, corner_expected(obj), require=False)
    if cr:
        reasons.append(cr)
    # unique reasons, keep order
    seen: set[str] = set()
    uniq = []
    for r in reasons:
        if r not in seen:
            seen.add(r)
            uniq.append(r)
    return RuleDecision(not uniq, tuple(uniq), family, name, p_cal, odds)


def filter_legs(legs: Iterable[Any], cal: Calibration | None = None, **kw: Any) -> list[Any]:
    """Kuralı geçen bacakları (orijinal nesneler, giriş sırası) döndür."""
    return [leg for leg in legs if leg_decision(leg, cal, **kw).ok]


@dataclass(frozen=True)
class RuleLeg:
    match_id: str
    match: str
    name: str
    family: str
    odds: float
    p: float
    p_cal: float
    kickoff: str | None = None
    market: str | None = None
    league: str | None = None
    source: Any = None


@dataclass(frozen=True)
class RuleCoupon:
    legs: tuple[RuleLeg, ...]
    total_odds: float
    p_win: float
    short: bool
    notes: tuple[str, ...]
    rejected: int = 0

    def as_dict(self) -> dict[str, Any]:
        return {
            "n_legs": len(self.legs),
            "total_odds": round(self.total_odds, 4),
            "p_win": self.p_win,
            "p_win_pct": round(100 * self.p_win, 2),
            "short": self.short,
            "notes": list(self.notes),
            "rejected": self.rejected,
            "legs": [
                {
                    "code": L.match_id,
                    "match": L.match,
                    "kickoff": L.kickoff,
                    "league": L.league,
                    "market": L.market,
                    "name": L.name,
                    "family": L.family,
                    "odds": L.odds,
                    "p": L.p,
                    "p_cal": round(L.p_cal, 4),
                }
                for L in self.legs
            ],
        }


def _to_rule_leg(obj: Any, dec: RuleDecision) -> RuleLeg:
    code = _get(obj, "code", "match_id", "event_id", default="?")
    match = _get(obj, "match", default=None)
    if match is None and _get(obj, "home") is not None:
        match = f"{_get(obj, 'home')} - {_get(obj, 'away')}"
    p = float(_get(obj, "p", "p_cal", "probability"))
    return RuleLeg(
        match_id=str(code),
        match=str(match or code),
        name=dec.name,
        family=dec.family,
        odds=float(dec.odds or 0.0),
        p=p,
        p_cal=float(dec.p_cal or 0.0),
        kickoff=_get(obj, "ko", "kickoff", "kickoff_tsi", default=None),
        market=_get(obj, "market", default=None),
        league=_get(obj, "league", "lg", default=None),
        source=obj,
    )



def _ascii_league(name: str) -> str:
    tr = str.maketrans("İIıŞşĞğÜüÖöÇç", "iiissgguuoocc")
    return " ".join((name or "").translate(tr).lower().split())


def is_thin_coverage_league(league: str | None) -> bool:
    """Asya/alt lig: model arşivinde yok ya da referansları ince. J1 ('Japonya J Ligi' vb.) dahil değil."""
    if not league:
        return False
    low = _ascii_league(league)
    return any(tok in low for tok in _THIN_LEAGUE_TOKENS)


def is_weak_reference(reference: str | None) -> bool:
    """Keskin borsa/Pinnacle dışı veya Nesine yedeği."""
    ref = str(reference or "").strip()
    if not ref:
        return True
    if ref.startswith("Nesine"):
        return True
    sharp = ("Pinnacle", "Smarkets", "Matchbook", "Betfair", "OddsMath (BetInAsia", "OddsMath (Borsa")
    return not ref.startswith(sharp)


def weak_ref_banko_reason(league: str | None, reference: str | None) -> str | None:
    """Asya/alt lig + zayıf referans (veya ince ligin kendisi) banko bacağı olamaz."""
    if not is_thin_coverage_league(league):
        return None
    # İnce ligde tek borsa kotası bile zayıf sayılır (HK/Endonezya/Tayvan 29 Kas).
    return WEAK_REF_REASON


def parse_kickoff(ko: Any) -> dt.datetime | None:
    """ISO, 'YYYY-MM-DD HH:MM' veya yalnız saat ('14:15') → datetime (saatsiz None)."""
    if ko is None:
        return None
    if isinstance(ko, dt.datetime):
        return ko
    s = str(ko).strip()
    if not s:
        return None
    try:
        return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        pass
    for fmt in ("%Y-%m-%d %H:%M", "%Y-%m-%d %H:%M:%S", "%d.%m.%Y %H:%M", "%H:%M", "%H:%M:%S"):
        try:
            parsed = dt.datetime.strptime(s[:19] if len(s) > 8 and fmt.startswith("%Y") else s, fmt)
            if fmt.startswith("%H"):
                parsed = parsed.replace(year=2000, month=1, day=1)
            return parsed
        except ValueError:
            continue
    return None


def same_kickoff_window(a: Any, b: Any, minutes: int = KICKOFF_WINDOW_MINUTES) -> bool:
    """İki kickoff aynı pencerede mi (varsayılan 60 dk — 'aynı saat')."""
    ta, tb = parse_kickoff(a), parse_kickoff(b)
    if ta is None or tb is None:
        return False
    tsi = dt.timezone(dt.timedelta(hours=3))
    ta = ta.replace(tzinfo=tsi) if ta.utcoffset() is None else ta.astimezone(tsi)
    tb = tb.replace(tzinfo=tsi) if tb.utcoffset() is None else tb.astimezone(tsi)
    if isinstance(a, str) and re.fullmatch(r"\d{1,2}:\d{2}(?::\d{2})?", a.strip()):
        ta = ta.replace(year=tb.year, month=tb.month, day=tb.day)
    if isinstance(b, str) and re.fullmatch(r"\d{1,2}:\d{2}(?::\d{2})?", b.strip()):
        tb = tb.replace(year=ta.year, month=ta.month, day=ta.day)
    return abs((ta - tb).total_seconds()) <= minutes * 60 + 1e-6


def _leg_p(obj: Any) -> float | None:
    v = _get(obj, "p", "p_cal", "probability", "olasilik", default=None)
    try:
        p = float(v)
    except (TypeError, ValueError):
        return None
    return p if math.isfinite(p) else None


def _leg_name(obj: Any) -> str:
    raw = _get(obj, "name", "sel", "selection", "secim_adi", "secim", default="") or ""
    return canonical_name(normalize_leg_name(raw)) or str(raw).strip()


def _leg_market_key(obj: Any) -> str:
    name = _leg_name(obj)
    fam = classify_family(name)
    return fam or name


def _leg_kickoff(obj: Any) -> Any:
    return _get(obj, "ko", "kickoff", "kickoff_tsi", "kickoff_iso", "saat", default=None)


def _leg_match_id(obj: Any) -> str:
    return str(_get(obj, "code", "match_id", "event_id", "nesine_kodu", default="") or "")


def is_corner_name(name: str | None) -> bool:
    n = canonical_name(normalize_leg_name(name or ""))
    return n.startswith("Korner ") or classify_family(n) == "Korner"


def corner_expected(obj: Any) -> float | None:
    v = _get(obj, "korner_beklenen", "corner_expected", "expected_corners", default=None)
    try:
        x = float(v)
    except (TypeError, ValueError):
        return None
    return x if math.isfinite(x) else None


def corner_line_distance(name: str | None, expected: float | None) -> float | None:
    """|çizgi − beklenti|; seçim korner değilse veya beklenti yoksa None."""
    from quantfoot.markets.korner_banko import parse_selection

    sel = parse_selection(canonical_name(normalize_leg_name(name or "")))
    if sel is None or expected is None:
        return None
    line, _side = sel
    return abs(float(line) - float(expected))


def corner_distance_reason(name: str | None, expected: float | None, *, require: bool = False) -> str | None:
    """Banko korner: çizgi beklentiden en az 1,5 uzak olmalı. ``require`` ve beklenti yoksa ret."""
    if not is_corner_name(name):
        return None
    d = corner_line_distance(name, expected)
    if d is None:
        return "korner beklentisi yok (çizgi mesafesi ölçülememedi)" if require else None
    if d + 1e-12 < CORNER_MIN_DISTANCE:
        return (f"korner çizgisi beklentiden {d:.2f} uzak (en az {CORNER_MIN_DISTANCE:g} gerekli; "
                f"beklenti {float(expected):.2f})")
    return None


def stacked_coinflip_reason(legs: Sequence[Any], minutes: int = KICKOFF_WINDOW_MINUTES) -> str | None:
    """Aynı pazar ve aynı kickoff penceresinde iki P < 0,50 bacak varsa gerekçe."""
    items: list[tuple[Any, str, float, Any]] = []
    for leg in legs:
        p = _leg_p(leg)
        if p is None or p >= COIN_FLIP_P - 1e-12:
            continue
        items.append((leg, _leg_market_key(leg), p, _leg_kickoff(leg)))
    for i, (a, ka, pa, koa) in enumerate(items):
        for b, kb, pb, kob in items[i + 1 :]:
            if ka != kb:
                continue
            if same_kickoff_window(koa, kob, minutes=minutes):
                return (f"aynı pazarda ({ka}) ve aynı saatte iki yazı-tura bacak "
                        f"(P < {COIN_FLIP_P:.2f}: {pa:.2f} ve {pb:.2f})")
    return None


def selections_compatible(a: str, b: str) -> bool:
    """True if some 90-minute + HT score settles both names; unknown syntax assumed compatible."""
    from quantfoot.evaluation.settlement import settle_selection
    from itertools import product

    def win(name: str, h1: int, a1: int, h2: int, a2: int) -> bool | None:
        neg = name.startswith("DEĞİL(")
        base = name[6:-1] if neg else name
        try:
            v = settle_selection(base, (h1, a1), (h1 + h2, a1 + a2))
        except (KeyError, ValueError):
            return None
        return None if v is None else (not v if neg else v)

    na, nb = canonical_name(normalize_leg_name(a)), canonical_name(normalize_leg_name(b))
    for h1, a1, h2, a2 in product(range(5), repeat=4):
        wa, wb = win(na, h1, a1, h2, a2), win(nb, h1, a1, h2, a2)
        if wa is None or wb is None:
            return True
        if wa and wb:
            return True
    return False


def contradiction_reason(legs: Sequence[Any]) -> str | None:
    """Aynı maçta hiç birlikte tutmayan (çelişen) iki bacak."""
    from quantfoot.strategy.coupon_builder import _conflicting_selections

    by: dict[str, list[Any]] = {}
    for leg in legs:
        mid = _leg_match_id(leg)
        if not mid:
            mid = str(_get(leg, "match", default="") or "")
        if mid:
            by.setdefault(mid, []).append(leg)
    for mid, group in by.items():
        for i, a in enumerate(group):
            na = _leg_name(a)
            for b in group[i + 1 :]:
                nb = _leg_name(b)
                if na in _conflicting_selections(nb) or nb in _conflicting_selections(na):
                    return f"aynı maçta çelişen bacaklar: {na} ve {nb}"
                if not selections_compatible(na, nb):
                    return f"aynı maçta çelişen bacaklar: {na} ve {nb}"
    return None


def corner_count_reason(legs: Sequence[Any], max_n: int = MAX_CORNER_LEGS) -> str | None:
    n = sum(1 for leg in legs if is_corner_name(_leg_name(leg)))
    if n > max_n:
        return f"kuponda {n} korner bacağı var (en çok {max_n})"
    return None


def match_in_multiple_coupons_reason(
    coupons: Sequence[Sequence[Any]],
    max_n: int = S.BANKO_MAX_COUPONS_PER_MATCH,
) -> str | None:
    """Aynı maç birden çok kupona girdiyse (banko: en çok 1)."""
    seen: dict[str, int] = {}
    for c in coupons:
        ids = {_leg_match_id(leg) or str(_get(leg, "match", default="") or "") for leg in c}
        for mid in ids:
            if not mid:
                continue
            seen[mid] = seen.get(mid, 0) + 1
            if seen[mid] > max_n:
                return f"maç {mid} {seen[mid]} kuponda (banko'da en çok {max_n})"
    return None


def banko_shape_violations(n: int, total_odds: float, *, six_leg_approved: bool = False) -> list[str]:
    """Common banko coupon sizing/odds gate for live and CSV validation."""
    maximum = HARD_MAX_LEGS if six_leg_approved else DEFAULT_MAX_LEGS
    issues = []
    if not DEFAULT_MIN_LEGS <= n <= maximum:
        extra = " (6 bacak için açık gerekçe yok)" if n == HARD_MAX_LEGS and not six_leg_approved else ""
        issues.append(f"{n} bacak (kural {DEFAULT_MIN_LEGS}–{maximum}){extra}")
    if not math.isfinite(total_odds):
        issues.append("geçersiz toplam oran")
    elif total_odds >= S.BANKO_MAX_TOTAL_ODDS - 1e-9:
        issues.append(f"toplam oran {total_odds:.2f} ≥ {S.BANKO_MAX_TOTAL_ODDS:g} (20+ oranlı kupon yok)")
    return issues


def portfolio_violations(legs: Sequence[Any], *, require_corner_distance: bool = False) -> list[str]:
    """Bir kuponun post-mortem portföy ihlalleri (sırayla, tekrarsız)."""
    issues: list[str] = []
    for fn in (
        lambda: stacked_coinflip_reason(legs),
        lambda: contradiction_reason(legs),
        lambda: corner_count_reason(legs),
    ):
        r = fn()
        if r:
            issues.append(r)
    if require_corner_distance:
        for leg in legs:
            r = corner_distance_reason(_leg_name(leg), corner_expected(leg), require=True)
            if r:
                issues.append(f"{_leg_name(leg)}: {r}")
    return issues


def would_violate(chosen: Sequence[Any], new_leg: Any, *, require_corner_distance: bool = False) -> str | None:
    """``new_leg`` mevcut kuponun yanına eklenirse ilk ihlal."""
    issues = portfolio_violations([*chosen, new_leg], require_corner_distance=require_corner_distance)
    return issues[0] if issues else None


def build_rules_coupon(
    candidates: Iterable[Any],
    cal: Calibration | None = None,
    *,
    min_p: float = MIN_CALIBRATED_P,
    min_odds: float = S.MIN_LEG_ODDS,
    max_odds: float | None = S.BANKO_MAX_LEG_ODDS,
    min_legs: int = DEFAULT_MIN_LEGS,
    max_legs: int = DEFAULT_MAX_LEGS,
    prefer_n: int = DEFAULT_MAX_LEGS,
) -> RuleCoupon:
    """Adaylardan kurala uygun banko kupon kur (aynı maçtan en yüksek p_cal, sonra en yüksek p_cal sıralı).

    ``prefer_n`` varsayılan 5: 6. bacak ürün P'yi düşürür, yalnız aday havuzu 5'i dolduramıyorsa
    veya çağıran açıkça 6 isterse 6'ya çıkılır (``prefer_n=6``). 5 bacak yoksa kısa kupon + not.
    """
    cal = cal or default_calibration()
    max_legs = min(int(max_legs), HARD_MAX_LEGS)
    prefer_n = min(int(prefer_n), max_legs)
    min_legs = max(int(min_legs), DEFAULT_MIN_LEGS)
    notes: list[str] = []
    rejected = 0
    best: dict[str, RuleLeg] = {}
    for obj in candidates:
        dec = leg_decision(obj, cal, min_p=min_p, min_odds=min_odds, max_odds=max_odds)
        if not dec.ok:
            rejected += 1
            continue
        leg = _to_rule_leg(obj, dec)
        prev = best.get(leg.match_id)
        if prev is None or leg.p_cal > prev.p_cal + 1e-12 or (
            abs(leg.p_cal - prev.p_cal) <= 1e-12 and leg.odds < prev.odds
        ):
            best[leg.match_id] = leg
    ranked = sorted(best.values(), key=lambda L: (-L.p_cal, L.odds, L.match_id))
    n_take = prefer_n if len(ranked) >= prefer_n else min(max_legs, len(ranked))
    if n_take > max_legs:
        n_take = max_legs
    picked: list[RuleLeg] = []
    for L in ranked:
        if would_violate(picked, L):
            continue
        # KURALLAR: 20+ toplam oranlı banko kupon yok — sınırı aşacak bacak alınmaz.
        odds_with_min_legs = math.prod(P.odds for P in picked) * L.odds * min_odds ** max(0, min_legs - len(picked) - 1)
        if odds_with_min_legs >= S.BANKO_MAX_TOTAL_ODDS - 1e-9:
            continue
        picked.append(L)
        if len(picked) >= n_take:
            break
    chosen = tuple(picked)
    short = len(chosen) < min_legs
    if short:
        # Dürüst ret (Ramazan'ın kuralı): asgari bacak sayısına ulaşılamıyorsa kupon UYDURULMAZ, boş döner.
        notes.append(
            f"Kural süzgecinden yalnızca {len(chosen)} bacak geçti (hedef {min_legs}–{max_legs}). {HONEST_EMPTY_NOTE}"
        )
        chosen = ()
    if rejected:
        notes.append(f"{rejected} aday kural süzgecinden elendi.")
    total_odds = math.prod(L.odds for L in chosen) if chosen else 1.0
    p_win = math.prod(L.p_cal for L in chosen) if chosen else 0.0
    if not chosen:
        notes.append("Uygun bacak yok.")
        p_win = 0.0
        total_odds = 1.0
    return RuleCoupon(chosen, float(total_odds), float(p_win), short, tuple(notes), rejected)
