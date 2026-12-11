"""Kadro haber katmanı: yeni sakatlık/ceza haberi piyasa fiyatına yansımış mı?

Kaynak ücretsiz ve zaten repoda: ``data/sakatlar/<TM kodu>.json`` (Transfermarkt sakat ve cezalı listeleri,
``sakatlar.yml``) ile ``data/global_odds/latest/references.json`` (keskin referans fiyatları,
``global-odds.yml``). İkisi de git'e zaman damgalı anlık görüntü olarak işlendiği için git geçmişi, haberin
görüldüğü an ile o anki fiyatın ücretsiz kaydıdır.

Etki büyüklükleri ``reports/research/ilk11_piyasa.json`` ölçümünden gelir (açılış fiyatına göre sürpriz eksik
düzenli oyuncunun gol oranına etkisi, %). Tahmin standart hatasına göre küçültülerek kullanılır, böylece
anlamsız etkiler (orta saha, forvet) neredeyse sıfıra iner.

Bu modül tahmin üretmez ve bahis tavsiyesi değildir; yalnızca "haber var, fiyat henüz oynamadı" durumunu
işaretler.
"""

from __future__ import annotations

from dataclasses import dataclass, field
import datetime as dt
import json
import math
from pathlib import Path
from typing import Any, Iterable

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
EFFECTS_PATH = ROOT / "reports" / "research" / "ilk11_piyasa.json"
GROUPS = ("GK", "DEF", "MID", "FWD")
MAX_GOALS = 12

#: Önem etiketi -> "düzenli oyuncu" ağırlığı. Etki katsayıları düzenli oyuncu (ilk 11 payı >= 0,5) içindir.
IMPORTANCE_WEIGHT = {"GK1": 1.0, "TOP_SCORER": 1.0, "TOP_ASSIST": 1.0, "CORE": 1.0, "ROT": 0.3, "BENCH": 0.0}
UNKNOWN_WEIGHT = 0.5
UNKNOWN_GK_WEIGHT = 0.3   # TM listesindeki kalecilerin çoğu yedek kaleci

#: Haberin fiyatlanmamış sayılması için beklenen olasılık kaymasının en az bu kadarı (yüzde puan) olmalı.
MIN_EXPECTED_SHIFT_PP = 0.8


# --------------------------------------------------------------------------- oyuncu ve etki
def _fold(text: Any) -> str:
    table = str.maketrans("İIıŞşĞğÜüÖöÇç", "iiissgguuoocc")
    return str(text or "").translate(table).lower()


def position_group(pos: Any, is_gk: bool = False) -> str | None:
    """Transfermarkt mevkisini (Türkçe ya da İngilizce) GK/DEF/MID/FWD grubuna çevirir."""
    p = _fold(pos)
    if is_gk or "kaleci" in p or "goalkeeper" in p:
        return "GK"
    if "on libero" in p or "defensive mid" in p:
        return "MID"
    if any(w in p for w in ("stoper", "bek", "defans", "libero", "back", "defen")):
        return "DEF"
    if any(w in p for w in ("santrafor", "santrfor", "forvet", "kanat", "on numara", "hucum", "wing",
                             "forward", "striker", "attacking")):
        return "FWD"
    if any(w in p for w in ("orta saha", "midfield", "merkez")):
        return "MID"
    return None


def regular_weight(item: dict) -> float:
    """Oyuncunun "düzenli ilk 11 oyuncusu" sayılma ağırlığı (0..1), TM önem etiketinden."""
    imp = str(item.get("importance") or "UNKNOWN")
    if imp == "UNKNOWN":
        return UNKNOWN_GK_WEIGHT if item.get("is_gk") or position_group(item.get("pos")) == "GK" else UNKNOWN_WEIGHT
    best = 0.0
    for tag in imp.split("+"):
        best = max(best, IMPORTANCE_WEIGHT.get(tag.split("(")[0], 0.0))
    return best


def missing_by_group(items: Iterable[dict]) -> dict[str, float]:
    out = dict.fromkeys(GROUPS, 0.0)
    for it in items:
        g = position_group(it.get("pos"), bool(it.get("is_gk")))
        if g:
            out[g] += regular_weight(it)
    return out


def load_effects(path: Path | None = None, kind: str = "opening") -> dict[str, float]:
    """Eksik düzenli oyuncu başına gol oranı çarpanı farkı: {'own_GK': +0.004, 'opp_GK': +0.056, ...}.

    Ölçülen yüzde etki, ``tahmin² / (tahmin² + se²)`` ile küçültülür (gürültülü etki sıfıra çekilir)."""
    data = json.loads((path or EFFECTS_PATH).read_text(encoding="utf-8"))
    raw = data[kind]["goals"]["pct_goal_rate_per_missing_regular"]
    out = {}
    for key, (est, se) in raw.items():
        shrink = est * est / (est * est + se * se) if se > 0 else 1.0
        out[key] = est * shrink / 100.0
    return out


# --------------------------------------------------------------------------- fiyat
def devig_power(odds: Iterable[float]) -> np.ndarray:
    inv = 1.0 / np.asarray(list(odds), dtype=float)
    lo, hi = 0.5, 3.0
    for _ in range(60):
        k = 0.5 * (lo + hi)
        if (inv ** k).sum() > 1.0:
            lo = k
        else:
            hi = k
    p = inv ** (0.5 * (lo + hi))
    return p / p.sum()


def _pois(lam: float) -> np.ndarray:
    k = np.arange(MAX_GOALS + 1)
    logp = k * math.log(lam) - lam - np.array([math.lgamma(i + 1) for i in k])
    return np.exp(logp)


def score_probs(lam_h: float, lam_a: float) -> dict[str, float]:
    m = np.outer(_pois(lam_h), _pois(lam_a))
    m /= m.sum()
    i = np.arange(MAX_GOALS + 1)
    tot = i[:, None] + i[None, :]
    return {"1": float(np.tril(m, -1).sum()), "X": float(np.trace(m)), "2": float(np.triu(m, 1).sum()),
            "U2.5": float(m[tot > 2.5].sum()), "A2.5": float(m[tot < 2.5].sum())}


def implied_rates(p1: float, p2: float, p_over: float) -> tuple[float, float]:
    from quantfoot.models.market_ratings import implied_goal_rates

    lh, la = implied_goal_rates([p1], [p2], [p_over])
    return float(lh[0]), float(la[0])


def price_probs(ref: dict) -> dict[str, float] | None:
    """Referans kaydından (``x12`` ve 2,5 ``ou``) adil olasılıklar."""
    x12 = ref.get("x12")
    if not x12 or len(x12) != 3 or min(x12) <= 1:
        return None
    p = devig_power(x12)
    out = {"1": float(p[0]), "X": float(p[1]), "2": float(p[2])}
    ou = ref.get("ou")
    if ou and len(ou) == 2 and abs(float(ou[0]) - 2.5) < 1e-9 and len(ou[1]) == 2 and min(ou[1]) > 1:
        po = devig_power(ou[1])
        out["U2.5"], out["A2.5"] = float(po[0]), float(po[1])
    return out


def adjust(probs: dict[str, float], home_missing: dict[str, float], away_missing: dict[str, float],
           effects: dict[str, float]) -> dict[str, Any]:
    """Fiyatın ima ettiği gol oranlarını yeni eksiklere göre kaydırır, yeni 1X2 ve 2,5 olasılıklarını verir."""
    p_over = probs.get("U2.5")
    if p_over is None:
        # 2,5 fiyatı yoksa lig ortalamasına yakın bir toplam varsayılır; yalnızca yön için kullanılır.
        p_over = 0.52
    lh, la = implied_rates(probs["1"], probs["2"], p_over)
    mult_h = 1.0 + sum(effects.get(f"own_{g}", 0.0) * home_missing.get(g, 0.0)
                       + effects.get(f"opp_{g}", 0.0) * away_missing.get(g, 0.0) for g in GROUPS)
    mult_a = 1.0 + sum(effects.get(f"own_{g}", 0.0) * away_missing.get(g, 0.0)
                       + effects.get(f"opp_{g}", 0.0) * home_missing.get(g, 0.0) for g in GROUPS)
    base = score_probs(lh, la)
    new = score_probs(lh * max(mult_h, 0.5), la * max(mult_a, 0.5))
    shift = {k: new[k] - base[k] for k in new}
    return {"lam": (lh, la), "lam_new": (lh * mult_h, la * mult_a), "base": base, "new": new, "shift": shift}


# --------------------------------------------------------------------------- haber
def _items(league: dict, club_id: str) -> list[dict]:
    out = []
    for kind in ("injuries", "suspensions"):
        for x in (league.get(kind) or {}).get(club_id) or []:
            out.append({**x, "kind": "sakat" if kind == "injuries" else "ceza"})
    return out


def annotate(league: dict, squads: dict[str, dict] | None = None) -> dict[str, list[dict]]:
    """Kulüp kimliği -> önem etiketli eksik listesi (``annotate_club_absences`` ile)."""
    from quantfoot.data.absences import annotate_club_absences

    out = {}
    for cid, club in (league.get("clubs") or {}).items():
        sq = (squads or {}).get(cid)
        rec = annotate_club_absences(club, (league.get("injuries") or {}).get(cid, []),
                                     (league.get("suspensions") or {}).get(cid, []), sq)
        items = []
        for kind, key in (("sakat", "injuries"), ("ceza", "suspensions")):
            for x in rec[key]:
                x.setdefault("importance", "UNKNOWN")
                items.append({**x, "kind": kind})
        out[cid] = items
    return out


def news_confirmed(older: dict, previous: dict, current: dict, squads: dict[str, dict] | None = None) -> list[dict]:
    """Ard arda üç TM lig görüntüsünden doğrulanmış haberler.

    Transfermarkt listesi görüntüden görüntüye oynuyor (2026 Aralık ölçümünde yeni görünen eksiklerin yaklaşık
    üçte biri bir sonraki görüntüde yoktu). Bu yüzden bir eksik, ``older``'da yokken ``previous`` ve ``current``'ta
    varsa "out"; ``older``'da varken ikisinde de yoksa "back" sayılır. Haber anı ``current`` görüntüsünün
    zamanıdır; geleceğe bakılmaz. Üç görüntüde de bulunan kulüpler karşılaştırılır."""
    snaps = (older, previous, current)
    if any(not x or not x.get("ok") for x in snaps):
        return []
    ann = [annotate(x, squads) for x in snaps]
    clubs = set(older.get("clubs") or {}) & set(previous.get("clubs") or {}) & set(current.get("clubs") or {})
    events = []
    for cid in sorted(clubs):
        names = [{x["name"]: x for x in a.get(cid, [])} for a in ann]
        club = current["clubs"][cid].get("name")
        for name, x in names[2].items():
            if name in names[1] and name not in names[0]:
                events.append({"club_id": cid, "club": club, "change": "out", **x})
        for name, x in names[0].items():
            if name not in names[1] and name not in names[2]:
                events.append({"club_id": cid, "club": club, "change": "back", **x})
    return events


def team_news_missing(events: list[dict]) -> dict[str, float]:
    """Bir takımın haber listesinden net eksik düzenli oyuncu ağırlığı (dönenler eksiye yazılır)."""
    out = dict.fromkeys(GROUPS, 0.0)
    for e in events:
        g = position_group(e.get("pos"), bool(e.get("is_gk")))
        if g:
            out[g] += regular_weight(e) * (1.0 if e.get("change") == "out" else -1.0)
    return out


# --------------------------------------------------------------------------- eşleme
def find_match(club: str, refs: list[dict], league_codes: set[str], after: dt.datetime,
               within_h: float = 7 * 24, min_score: float = 0.80,
               rivals: Iterable[str] = ()) -> tuple[dict, str] | None:
    """Kulübün ``after`` sonrasındaki ilk maçı (``within_h`` saat içinde) ve tarafı.

    ``rivals``: aynı TM ligindeki diğer kulüp adları. Fiyattaki takım adı bunlardan birine daha çok
    benziyorsa eşleşme reddedilir ("FC Zürich" ile "Grasshopper Club Zürich" karışmasın)."""
    from quantfoot.data.match_dossier import name_similarity

    cands = []
    for r in refs:
        if league_codes and r.get("league") not in league_codes:
            continue
        ko = parse_utc(r.get("kickoff_utc"))
        if ko is None or not after < ko <= after + dt.timedelta(hours=within_h):
            continue
        for side in ("home", "away"):
            name = r.get(side) or ""
            s = name_similarity(club, name)
            if s >= min_score and not any(name_similarity(o, name) > s for o in rivals if o != club):
                cands.append((s, ko, r, side))
    if not cands:
        return None
    top = max(c[0] for c in cands)
    s, ko, r, side = min((c for c in cands if c[0] >= top - 0.02), key=lambda c: c[1])
    return r, side


def parse_utc(text: Any) -> dt.datetime | None:
    if not text:
        return None
    try:
        t = dt.datetime.fromisoformat(str(text).replace("Z", "+00:00"))
    except ValueError:
        return None
    return t if t.tzinfo else t.replace(tzinfo=dt.timezone.utc)


def match_key(ref: dict) -> tuple:
    """Lig etiketi geçmişte tutarsız olduğu için anahtar yalnızca takımlar ve başlama saatidir."""
    ko = parse_utc(ref.get("kickoff_utc"))
    return (ref.get("home"), ref.get("away"), ko.isoformat() if ko else None)


# --------------------------------------------------------------------------- canlı sinyal
@dataclass
class Signal:
    match: str
    league: str
    kickoff_utc: str
    team: str
    side: str
    news: list[str]
    selection: str
    price_prob: float
    news_prob: float
    shift_pp: float
    min_odds: float
    price_at: str
    news_at: str
    status: str
    notes: list[str] = field(default_factory=list)


def signals_for_match(ref: dict, side_events: dict[str, list[dict]], effects: dict[str, float],
                      news_at: dt.datetime) -> list[Signal]:
    """Bir maç için haber sinyalleri. ``side_events``: {'home': [...], 'away': [...]}.

    Fiyat haberin görülmesinden sonra alınmışsa durum "fiyat_sonra" olur (piyasa haberi görmüş olabilir);
    yalnızca fiyat haberden önceyse "fiyatlanmamış_olabilir" verilir."""
    probs = price_probs(ref)
    if not probs:
        return []
    hm = team_news_missing(side_events.get("home", []))
    am = team_news_missing(side_events.get("away", []))
    res = adjust(probs, hm, am, effects)
    price_at = parse_utc(ref.get("fetched_utc"))
    status = "fiyatlanmamış_olabilir" if price_at and price_at <= news_at else "fiyat_sonra"
    out = []
    for sel in ("1", "X", "2", "U2.5", "A2.5"):
        if sel not in probs:
            continue
        shift = res["shift"][sel]
        if shift * 100 < MIN_EXPECTED_SHIFT_PP:
            continue
        p_new = min(max(probs[sel] + shift, 1e-4), 0.9999)
        side = "home" if side_events.get("home") else "away"
        news = [f"{e.get('club')}: {e.get('name')} ({e.get('pos')}, {e.get('importance')}, "
                f"{'eksik' if e.get('change') == 'out' else 'döndü'})"
                for s in ("home", "away") for e in side_events.get(s, [])]
        out.append(Signal(match=f"{ref.get('home')} - {ref.get('away')}", league=str(ref.get("league")),
                          kickoff_utc=str(ref.get("kickoff_utc")), team=str(ref.get(side)), side=side, news=news,
                          selection=sel, price_prob=round(probs[sel], 4), news_prob=round(p_new, 4),
                          shift_pp=round(shift * 100, 2), min_odds=round(1.0 / p_new, 3),
                          price_at=str(ref.get("fetched_utc")), news_at=news_at.isoformat(), status=status))
    return out
