"""Kesin ilk 11 açıklanınca Kapanış ve Yarı Motoru tahminlerini güncelleme.

Ölçüm (``reports/research/ilk11_piyasa.md``, 5 büyük lig, modelin görmediği 5.179 maç):

- İlk 11 açıklanmadan alınmış fiyata karşı, son 10 maçın ilk 11'inden çıkarılan "düzenli oyuncu" eksikleri anlamlı
  bilgi taşıyor: kaleci eksikse rakibin gol oranı ≈ +%6,3 (±2,2), düzenli defans eksikse ≈ +%3,3 (±0,9).
  Orta saha ve forvet eksikleri yedekle telafi ediliyor (≈ −%1, anlamsız).
- İlk 11'den **sonra** alınmış (kapanış) fiyata karşı hiçbir katkı yok: piyasa kadroyu fiyatlıyor.

Bu yüzden kural basit: fiyat ilk 11 görülmeden önce alınmışsa, fiyatın ima ettiği gol oranları ölçülen (standart
hataya göre küçültülmüş) etkilerle kaydırılır ve Kapanış + Yarı Motoru yeni olasılıklarla yeniden çalışır. Fiyat ilk
11'den sonra alınmışsa hiçbir şey değişmez; yalnız eksikler raporlanır.

Bu modül ağdan indirmez; ESPN yanıtlarını ayrıştırır ve hesaplar. İndirme ``scripts/ilk11_guncelle.py``'dedir.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass, field
import datetime as dt
import math
from typing import Any, Iterable, Mapping, Sequence

import numpy as np

from quantfoot.data.arsiv import espn_completed_phase
from quantfoot.data.fixture_time import fixture_time
from quantfoot.markets import kadro_haber as kh

GROUPS = kh.GROUPS                 # GK, DEF, MID, FWD
WINDOW = 10                        # "düzenli oyuncu"yu tanımlayan önceki lig maçı (ilk11_piyasa_testi ile aynı)
DECAY = 0.85                       # bir maç geriye gidince ağırlık
REGULAR = 0.5                      # ağırlıklı ilk 11 payı bundan büyükse düzenli oyuncu
MIN_HISTORY = 5                    # bundan az geçmiş ilk 11 varsa takım değerlendirilmez (ölçümle aynı)
REPORT_MIN_SHIFT_PP = 1.0          # raporda "belirgin değişiklik" sayılan en küçük olasılık farkı (puan)


# ------------------------------------------------------------------------------------------------ ESPN ayrıştırma
def position_group(abbr: Any) -> str:
    """ESPN mevki kısaltması -> GK/DEF/MID/FWD (``scripts/ilk11_piyasa_testi.py`` ile birebir aynı)."""
    p = str(abbr or "").upper()
    if p in ("G", "GK"):
        return "GK"
    if p.startswith(("CD", "LB", "RB", "LWB", "RWB", "SW", "D")) and not p.startswith("DM"):
        return "DEF"
    if p.startswith(("F", "CF", "LW", "RW", "ST", "S")):
        return "FWD"
    return "MID"


def lineup_positions_usable(xi: Sequence[Sequence[Any]]) -> bool:
    """ESPN oyuncuyu starter olarak işaretlese de mevkii geçici olarak SUB/boş gelebilir."""
    return (len(xi) == 11
            and all(len(p) >= 2 and str(p[1] or "").strip().upper() not in ("", "SUB") for p in xi)
            and len({p[0] for p in xi}) == 11)


def _team_id(team: Mapping[str, Any]) -> str | None:
    tid = (team.get("team") or {}).get("id")
    return str(tid) if tid not in (None, "") else None


def summary_starters(summary: Mapping[str, Any] | None) -> dict[str, Any] | None:
    """ESPN maç özetinden iki takımın kesin ilk 11'i.

    Dönüş: ``{"home": {"team_id", "xi": [(oyuncu_id, mevki, ad), ...]}, "away": {...}, "league": slug|None,
    "kickoff": iso|None}``. İki tarafta da tam 11 farklı oyuncu yoksa ``None`` (ilk 11 henüz açıklanmamış).
    """
    if not isinstance(summary, Mapping):
        return None
    out: dict[str, Any] = {}
    for team in summary.get("rosters") or []:
        side = team.get("homeAway")
        if side not in ("home", "away"):
            continue
        xi = []
        for p in team.get("roster") or []:
            if not p.get("starter"):
                continue
            ath = p.get("athlete") or {}
            pid = ath.get("id")
            if pid in (None, ""):
                continue
            xi.append((str(pid), str((p.get("position") or {}).get("abbreviation") or ""),
                       str(ath.get("displayName") or ath.get("shortName") or pid)))
        out[side] = {"team_id": _team_id(team), "xi": xi}
    for side in ("home", "away"):
        side_xi = (out.get(side) or {}).get("xi") or []
        if len(side_xi) != 11 or len({p[0] for p in side_xi}) != 11:
            return None
    header = summary.get("header") or {}
    league = header.get("league") or {}
    comps = header.get("competitions") or [{}]
    out["league"] = league.get("slug") or None
    comp = comps[0] if len(comps) == 1 and isinstance(comps[0], Mapping) else {}
    ids = {str(i) for i in (header.get("id"), comp.get("id")) if i is not None}
    if len(ids) > 1:
        return None
    out["event_id"] = next(iter(ids), None)
    out["kickoff"] = comp.get("date")
    status = (comp.get("status") or {}).get("type") or {}
    out["state"] = status.get("state")
    out["phase"] = espn_completed_phase(status) if not comp.get("wasSuspended") else None
    return out


def parse_scoreboard(payload: Mapping[str, Any] | None) -> list[dict[str, Any]]:
    """ESPN ``all/scoreboard`` -> başlamamış ya da yeni başlamış maçlar (kimlik, adlar, takım kimlikleri, saat)."""
    out: list[dict[str, Any]] = []
    for e in (payload or {}).get("events") or []:
        try:
            comp = (e.get("competitions") or [{}])[0]
            state = ((comp.get("status") or {}).get("type") or {}).get("state")
            if state == "post":
                continue
            sides = {c.get("homeAway"): c for c in comp.get("competitors") or []}
            rec: dict[str, Any] = {"id": str(e["id"]), "kickoff": e.get("date"), "state": state}
            for side in ("home", "away"):
                team = sides[side]["team"]
                rec[f"{side}_names"] = [n for n in dict.fromkeys(
                    team.get(k) for k in ("displayName", "shortDisplayName", "name")) if isinstance(n, str) and n]
                rec[f"{side}_id"] = str(team.get("id") or "")
            if rec["home_names"] and rec["away_names"] and rec["id"].isdigit():
                out.append(rec)
        except (KeyError, TypeError, AttributeError, IndexError):
            continue
    return out


def completed_league_fixtures(schedule: Mapping[str, Any] | None, before: dt.datetime,
                              limit: int = WINDOW) -> list[tuple[str, dt.datetime, tuple[str, ...]]]:
    """One settled event per ESPN ID, with conflicting versions excluded."""
    observations: dict[str, set[tuple]] = defaultdict(set)
    for ev in (schedule or {}).get("events") or []:
        try:
            eid = str(ev["id"])
            comps = ev.get("competitions") or []
            if not eid.isdigit() or len(comps) != 1:
                continue
            comp = comps[0]
            when = fixture_time(ev.get("date"))
            match_clock_ok = when is not None and ("date" not in comp or fixture_time(comp["date"]) == when)
            status = (comp.get("status") or {}).get("type") or {}
            phase = espn_completed_phase(status) if not comp.get("wasSuspended") else None
            if "id" in comp and str(comp["id"]) != eid:
                phase = None
            competitors = comp.get("competitors") or []
            sides = {c["homeAway"]: str((c.get("team") or {}).get("id") or "") for c in competitors}
            teams = ((sides.get("home", ""), sides.get("away", "")) if competitors else ())
            if competitors and (len(competitors) != 2 or not all(teams) or len(set(teams)) != 2):
                phase = None
            observations[eid].add((when, teams, phase if match_clock_ok else None))
        except (KeyError, TypeError, AttributeError, IndexError):
            continue
    unique = []
    for eid, versions in observations.items():
        if len(versions) != 1:
            continue
        when, teams, phase = next(iter(versions))
        # Play cannot already be complete inside this conservative overlap window.
        if phase is not None and when is not None and when + dt.timedelta(minutes=90) <= before:
            unique.append((eid, when, teams))
    return sorted(unique, key=lambda row: (row[1], row[0]), reverse=True)[:limit]


def completed_league_events(schedule: Mapping[str, Any] | None, before: dt.datetime,
                            limit: int = WINDOW) -> list[str]:
    return [eid for eid, _, _ in completed_league_fixtures(schedule, before, limit)]


def _utc(text: Any) -> dt.datetime | None:
    if not text:
        return None
    try:
        d = dt.datetime.fromisoformat(str(text).replace("Z", "+00:00"))
    except ValueError:
        return None
    return d if d.tzinfo else d.replace(tzinfo=dt.timezone.utc)


# ------------------------------------------------------------------------------------------------ düzenli oyuncular
@dataclass
class Missing:
    """Bir takımın ilk 11'inde olmayan düzenli oyuncuları."""

    history: int                                   # kullanılan geçmiş ilk 11 sayısı
    by_group: dict[str, float] = field(default_factory=dict)   # GK/DEF/MID/FWD -> ağırlıklı pay toplamı
    players: list[dict[str, Any]] = field(default_factory=list)  # {ad, mevki, pay}

    @property
    def usable(self) -> bool:
        return self.history >= MIN_HISTORY


def missing_regulars(history: Sequence[Sequence[tuple]], xi: Iterable[tuple]) -> Missing:
    """``history``: takımın önceki ilk 11'leri, **en eskiden en yeniye**; her biri (id, mevki[, ad]) listesi.

    Ağırlık: en yeni maç 1, bir öncesi 0,85, ... (toplam 1'e ölçeklenir). Payı ``REGULAR`` ve üstü olup bugünkü ilk
    11'de olmayan oyuncu, en sık oynadığı mevki grubunda payı kadar "eksik" sayılır.
    """
    # Bugünkü kimlikler tek başına yeterli; mevki kullanan geçmişe SUB/boş etiketleri giremez.
    past = [xi for xi in list(history)[-WINDOW:] if lineup_positions_usable(xi)]
    if len(past) < MIN_HISTORY:
        return Missing(history=len(past), by_group={g: 0.0 for g in GROUPS})
    w = DECAY ** np.arange(len(past) - 1, -1, -1.0)
    w /= w.sum()
    share: dict[str, float] = defaultdict(float)
    positions: dict[str, Counter] = defaultdict(Counter)
    names: dict[str, str] = {}
    for wi, starters in zip(w, past):
        for p in starters:
            pid = str(p[0])
            share[pid] += float(wi)
            positions[pid][position_group(p[1])] += 1
            if len(p) > 2 and p[2]:
                names[pid] = str(p[2])
    today = {str(p[0]) for p in xi}
    by_group = {g: 0.0 for g in GROUPS}
    players = []
    for pid, v in sorted(share.items(), key=lambda kv: -kv[1]):
        if pid in today or v < REGULAR:
            continue
        g = positions[pid].most_common(1)[0][0]
        by_group[g] += v
        players.append({"ad": names.get(pid, pid), "mevki": g, "pay": round(v, 2)})
    return Missing(history=len(past), by_group=by_group, players=players)


# ------------------------------------------------------------------------------------------------ tahmin güncelleme
def fair_from_odds(x12: Sequence[float], ou25: Sequence[float] | None) -> dict[str, float]:
    p = kh.devig_power(x12)
    out = {"1": float(p[0]), "X": float(p[1]), "2": float(p[2])}
    if ou25 and len(ou25) == 2 and min(ou25) > 1:
        po = kh.devig_power(ou25)
        out["U2.5"], out["A2.5"] = float(po[0]), float(po[1])
    return out


def shifted_fair(fair: Mapping[str, float], home: Mapping[str, float], away: Mapping[str, float],
                 effects: Mapping[str, float]) -> dict[str, float]:
    """Fiyatın marjsız olasılıkları + eksiklerin Poisson gol oranı üzerinden kaydırması (``kadro_haber.adjust``).

    Kaydırma fiyatın kendi olasılığına eklenir (Poisson tablosunun fiyattan küçük sapması taşınmaz)."""
    adj = kh.adjust(dict(fair), dict(home), dict(away), dict(effects))
    out = {k: float(fair[k]) + float(adj["shift"][k]) for k in ("1", "X", "2")}
    s = sum(out.values())
    out = {k: min(max(v / s, 1e-4), 1 - 1e-4) for k, v in out.items()}
    if "U2.5" in fair:
        o = min(max(float(fair["U2.5"]) + float(adj["shift"]["U2.5"]), 1e-4), 1 - 1e-4)
        out["U2.5"], out["A2.5"] = o, 1.0 - o
    return out


def engines(fair: Mapping[str, float], league: str | None = None) -> tuple[dict[str, float], dict[str, float]]:
    """Marjsız olasılıklardan Kapanış ve Yarı Motoru (adil oran 1/p verilir; power devig onu değiştirmez)."""
    from quantfoot.models import yari_motoru as ym
    from quantfoot.models.kapanis_motoru import predict_from_odds

    x12 = [1.0 / fair[k] for k in ("1", "X", "2")]
    ou = [1.0 / fair["U2.5"], 1.0 / fair["A2.5"]] if "U2.5" in fair else None
    full = predict_from_odds(x12, ou)
    yari = ym.predict_from_odds(x12, ou, division=league)
    if ou is None:  # SISTEM_HARITASI kuralı: 2.5 fiyatı yoksa yalnız sonuç pazarları (gunun_maclari._result_only)
        full, yari = _result_only(full), _result_only(yari)
    return full, yari


_RESULT_PREFIXES = ("MS ", "İY ", "2Y ", "İY/MS ")
_GOAL_WORDS = ("Üst", "Alt", "KG", "Skor")


def _result_only(probs: Mapping[str, float]) -> dict[str, float]:
    return {k: v for k, v in probs.items()
            if k.startswith(_RESULT_PREFIXES) and not any(w in k for w in _GOAL_WORDS)}


LINEUP_EARLIEST_MIN = 75             # ilk 11 en erken başlamadan bu kadar önce açıklanmış sayılır (temkinli)


def lineup_time(first_seen: Any, kickoff: Any) -> str | None:
    """İlk 11'in açıklandığı kabul edilen an: ilk görüldüğü an ile (başlama − 75 dk) arasından erken olanı.

    İş ilk 11'i açıklandıktan bir süre sonra görebilir (GitHub zamanlayıcısı gecikir); o arada alınmış bir fiyat
    kadroyu zaten içeriyor olabilir. Erken ucu kabul etmek çift sayımı önler, pahası bazı maçları düzeltmemektir."""
    a, k = _utc(first_seen), _utc(kickoff)
    if a is None:
        return None
    if k is not None:
        a = min(a, k - dt.timedelta(minutes=LINEUP_EARLIEST_MIN))
    return a.isoformat()


def price_before_lineup(price_fetched: Any, lineup_seen: Any) -> bool | None:
    """Fiyat ilk 11 görülmeden önce mi alındı? Bilinmiyorsa ``None`` (o zaman düzeltme yapılmaz)."""
    a, b = _utc(price_fetched), _utc(lineup_seen)
    if a is None or b is None:
        return None
    return a < b


@dataclass
class Update:
    """Bir maçın ilk 11 sonrası değerlendirmesi."""

    applied: bool
    reason: str
    before: dict[str, float]
    after: dict[str, float]
    yari_before: dict[str, float]
    yari_after: dict[str, float]
    home: Missing
    away: Missing

    def biggest(self, n: int = 4) -> list[tuple[str, float, float]]:
        """En çok değişen pazarlar: (pazar, önce, sonra)."""
        keys = [k for k in self.after if k in self.before]
        keys.sort(key=lambda k: -abs(self.after[k] - self.before[k]))
        return [(k, self.before[k], self.after[k]) for k in keys[:n]]


def update_forecast(x12: Sequence[float], ou25: Sequence[float] | None, home: Missing, away: Missing, *,
                    price_fetched: Any, lineup_seen: Any, league: str | None = None,
                    effects: Mapping[str, float] | None = None) -> Update:
    """Kesin ilk 11'e göre güncellenmiş Kapanış + Yarı Motoru tahmini (kural modül açıklamasında)."""
    fair = fair_from_odds(x12, ou25)
    before, yari_before = engines(fair, league)
    timing = price_before_lineup(price_fetched, lineup_seen)
    if not (home.usable and away.usable):
        reason = "takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli)"
    elif timing is None:
        reason = "fiyat ya da ilk 11 zamanı bilinmiyor"
    elif not timing:
        reason = "fiyat ilk 11'den sonra alınmış: piyasa kadroyu zaten fiyatlıyor"
    elif not any(home.by_group.values()) and not any(away.by_group.values()):
        reason = "düzenli oyuncu eksiği yok"
    else:
        eff = dict(effects) if effects is not None else kh.load_effects()
        after, yari_after = engines(shifted_fair(fair, home.by_group, away.by_group, eff), league)
        return Update(True, "fiyat ilk 11'den önce alınmış: ölçülen eksik etkisi uygulandı", before, after,
                      yari_before, yari_after, home, away)
    return Update(False, reason, before, dict(before), yari_before, dict(yari_before), home, away)


def round_probs(probs: Mapping[str, float], keys: Iterable[str] | None = None) -> dict[str, float]:
    ks = list(keys) if keys is not None else list(probs)
    return {k: round(float(probs[k]), 4) for k in ks if k in probs and math.isfinite(float(probs[k]))}
