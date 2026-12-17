"""Maç öncesi sakat/kadro kontrolü: yalnız uyarı notu.

API-Football / FPL / ESPN kadro verisi ``research["tm_absences"]`` (ve varsa ``research["web"]``) üzerinden okunur.
Not olasılığı, oranı veya eşiği değiştirmez ve hiçbir seçimi elemez. Ölçüm (``data/ileri_kayit``, 234 sonuçlanmış maç):
eksik farkı keskin kapanış fiyatının üstüne bilgi eklemiyor (korelasyon 0,03); fiyat kadro haberini zaten içeriyor.
``sabah_kadro_riski`` riskleri güçlü (``veto`` listesi, eski adıyla) ve hafif (``uyari``) diye ayırır; ikisi de nottur.
"""

from __future__ import annotations

import re
import unicodedata
from typing import Any

from quantfoot.data.ad_anahtari import bosluklu_anahtar

# ---- Ağırlıklı eksik endeksi (5 Ara, Ramazan onayı) -------------------------------------------------------------
# Eksikler sayılmaz, tartılır: oyuncu ağırlığı = sezon dakika payı (CORE ≥ %50, ROT %20–50; ``min_pct``) × piyasa değeri
# çarpanı (Transfermarkt ``mv_eur`` varsa 0,75 + 0,5·mv/(mv + 5 M€), yoksa 1). Endeks ≈ "kaybedilen ilk-11 eşdeğeri".
# Eşik: ESPN ilk-11 kalkanı ölçümünde (reports/research/kalkan_etki_2026-11-28.json) "sık (≥4 düzenli eksik)" kuralı
# işaretli bacakları %62,6, işaretsizleri %71,0 tutturdu (ort. P ~%66); 4 düzenli × ~%75 dakika payı ≈ 3,0 → veto.
# Sayı bazlı uyarılar (≥2 savunma / ≥2 hücum / ≥3 kritik) aynen sürer; endeks ek kapıdır, hiçbir şeyi gevşetmez.
ABSENCE_INDEX_VETO = 3.0
ABSENCE_INDEX_WARN = 1.5
ABSENCE_VALUE_HALF_EUR = 5_000_000.0
_IMPORTANCE_SHARE = (("GK1", 0.75), ("CORE", 0.75), ("TOP_SCORER", 0.75), ("TOP_ASSIST", 0.6), ("ROT", 0.35),
                     ("BENCH", 0.10), ("P3", 1.0), ("P2", 0.75), ("P1", 0.25))
_NOTE_ONEM_SHARE = {3: 1.0, 2: 0.75, 1: 0.25}

# ---- Sabah kadro riski (resmî ilk 11 maçtan ~60 dk önce gelir; kupon sabah kurulur) -----------------------------
ROTATION_WINDOW_DAYS = 4.0   # son ~4 günde Avrupa/kupa maçı oynayan taraf: rotasyon riski
XI_CONFLICT_MIN_DIFF = 3     # iki tahmini ilk 11 kaynağı en az 3 oyuncuda ayrışıyorsa: çelişkili kaynak
_CUP_WORDS = ("uefa", "champions", "europa", "conference", "şampiyonlar", "sampiyonlar", "avrupa", "konferans", "cup",
              "copa", "coupe", "coppa", "pokal", "kupa", "kupası", "kupasi", "taça", "taca", "beker", "libertadores",
              "sudamericana", "concacaf", "afc", "caf ", "shield", "trophy")


def _sides_for(selection: str) -> set[str]:
    """Which teams the selection leans on for a keeper/core absence veto.

    Handles ``DEĞİL(...)`` negation (reverses lean: e.g. ``DEĞİL(MS 1)`` leans away/draw,
    ``DEĞİL(2.5 Üst)`` leans under -> both keepers matter) and combined ``A & B`` legs.
    """
    n = (selection or "").strip()
    if not n:
        return {"home", "away"}
    if n.startswith("DEĞİL(") and n.endswith(")"):
        inner = n[6:-1].strip()
        if not inner or "&" in inner:
            return {"home", "away"}
        if "Alt" in inner and "Üst" not in inner:
            return set()
        if "Üst" in inner and "Alt" not in inner:
            if inner.startswith("Ev "):
                return {"away"}
            if inner.startswith("Dep "):
                return {"home"}
            return {"home", "away"}
        inner_sides = _sides_for(inner)
        if inner_sides == {"home"}:
            return {"away"}
        if inner_sides == {"away"}:
            return {"home"}
        return {"home", "away"}
    if "&" in n:
        parts = [p.strip() for p in n.split("&") if p.strip()]
        return set().union(*(_sides_for(part) for part in parts)) if parts else {"home", "away"}
    over = "Üst" in n and "Alt" not in n
    if over:
        return set()
    if n.startswith("MS 1") or n.startswith("Ev ") or "Ev En Az Bir Yarı" in n or "Ev Her İki Yarı" in n:
        return {"home"}
    if n.startswith("MS 2") or n.startswith("Dep ") or "Dep En Az Bir Yarı" in n or "Dep Her İki Yarı" in n:
        return {"away"}
    # Alt, KG Yok, 2Y KG Yok, korner Alt, unknown banko: both keepers matter
    return {"home", "away"}


def _absences(research: dict | None) -> dict[str, dict]:
    res = research or {}
    tm = res.get("tm_absences") or {}
    out: dict[str, dict] = {}
    for side in ("home", "away"):
        rec = tm.get(side)
        if not rec and isinstance((res.get("web") or {}).get("takimlar"), dict):
            rec = ((res["web"]["takimlar"].get(side) or {}).get("sakat_cezali"))
            if not isinstance(rec, dict):
                rec = None
        if isinstance(rec, dict):
            out[side] = rec
    return out


def _share(row: dict) -> float:
    try:
        pct = float(row.get("min_pct"))
    except (TypeError, ValueError):
        pct = None
    if pct is not None and pct == pct:
        return min(1.0, max(0.0, pct / 100.0))
    imp = str(row.get("importance") or "")
    return max((v for tag, v in _IMPORTANCE_SHARE if tag in imp), default=0.0)  # UNKNOWN: tartılamaz, 0


def _value_mult(row: dict) -> float:
    try:
        mv = float(row.get("mv_eur") or 0.0)
    except (TypeError, ValueError):
        return 1.0
    return 0.75 + 0.5 * mv / (mv + ABSENCE_VALUE_HALF_EUR) if mv > 0 else 1.0


def weighted_absence_index(rec: dict | None) -> float:
    """Kesin eksiklerin (``state`` "out" ya da yok) dakika payı × değer çarpanı toplamı; şüpheliler sayılmaz."""
    if not isinstance(rec, dict):
        return 0.0
    seen: set[str] = set()
    total = 0.0
    for row in list(rec.get("injuries") or []) + list(rec.get("suspensions") or []) + list(rec.get("critical_absences") or []):
        if not isinstance(row, dict) or (row.get("state") or "out") != "out":
            continue
        key = _norm(row.get("name"))
        if not key or key in seen:
            continue
        seen.add(key)
        total += _share(row) * _value_mult(row)
    return round(total, 3)


def note_absence_index(team: dict | None) -> float:
    """Araştırma notundaki ``kesin_eksik`` (önem 1–3) için aynı endeks."""
    rows = (team or {}).get("kesin_eksik") or [] if isinstance(team, dict) else []
    return round(sum(_NOTE_ONEM_SHARE.get(r.get("onem"), 0.0) for r in rows if isinstance(r, dict) and r.get("oyuncu")), 3)


def _norm(name: Any) -> str:
    return bosluklu_anahtar(name)


def _surname(name: Any) -> str:
    parts = _norm(name).split()
    return parts[-1] if parts else ""


def _is_cup(competition: Any) -> bool:
    c = f"{str(competition or '').casefold()} "
    return any(w in c for w in _CUP_WORDS)


def _xi_lists(research: dict, team: dict, side: str) -> list[tuple[str, list[str]]]:
    del research, side  # FotMob proje genelinde kapalı; tahmini ilk 11 kaynakları yalnız araştırma notundan okunur
    out: list[tuple[str, list[str]]] = []
    muh = (team or {}).get("muhtemel_11") or {}
    if muh.get("durum") != "aciklandi" and len(muh.get("oyuncular") or []) >= 9:
        out.append((str(muh.get("kaynak") or "araştırma notu"), list(muh["oyuncular"])))
    for alt in muh.get("kaynaklar") or []:  # isteğe bağlı: notta birden çok tahmini ilk 11
        if isinstance(alt, dict) and len(alt.get("oyuncular") or []) >= 9:
            out.append((str(alt.get("kaynak") or "araştırma notu"), list(alt["oyuncular"])))
    return out


def sabah_kadro_riski(research: dict | None, selection: str = "", note: dict | None = None) -> dict[str, Any]:
    """Sabah (resmî ilk 11 öncesi) kadro riski: ``{"veto": [...], "uyari": [...]}``.

    Veto: bağlı tarafta şüpheli kaleci / önemli oyuncu, son ``ROTATION_WINDOW_DAYS`` günde Avrupa/kupa maçı,
    birbiriyle çelişen tahmini ilk 11 kaynakları ya da ağırlıklı eksik endeksi ≥ ``ABSENCE_INDEX_VETO``.
    Resmî ilk 11 açıklanınca tahmini kadro kıyası atlanır; oyuncu şüphesi yalnız listede adı varsa kapanır."""
    res = research or {}
    sides = _absences(res)
    gk_sides = _sides_for(selection)
    any_sides = gk_sides or {"home", "away"}  # Üst bacakları her iki tarafın hücum/kadro durumuna bağlıdır
    takimlar = (note or {}).get("takimlar") or {} if isinstance(note, dict) else {}
    teams = res.get("teams") or {}
    labels = {"home": "Ev", "away": "Dep"}
    veto: list[str] = []
    warn: list[str] = []
    for side, nkey in (("home", "ev"), ("away", "dep")):
        lab = labels[side]
        rec = sides.get(side) or {}
        team = takimlar.get(nkey) if isinstance(takimlar.get(nkey), dict) else {}
        confirmed = bool(rec.get("lineup_confirmed")) or ((team.get("muhtemel_11") or {}).get("durum") == "aciklandi")
        # 1) A confirmation flag is not evidence that a particular player starts.
        manual = team.get("muhtemel_11") or {}
        evidence = []
        for names in (rec.get("start_xi") if rec.get("lineup_confirmed") else None,
                      manual.get("oyuncular") if manual.get("durum") == "aciklandi" else None):
            if isinstance(names, list) and len(names) == 11:
                normalized = {_norm(name) for name in names if isinstance(name, str)} - {""}
                if len(normalized) == 11:
                    evidence.append(normalized)
        starters = set.intersection(*evidence) if evidence and not rec.get("lineup_conflict") else set()
        doubts = []
        for row in list(rec.get("injuries") or []) + list(rec.get("suspensions") or []):
            if isinstance(row, dict) and row.get("state") == "doubt":
                imp = str(row.get("importance") or "")
                pos = _norm(row.get("pos"))
                is_gk = "GK1" in imp or bool(row.get("is_gk")) or "kaleci" in pos or "goalkeeper" in pos
                key = is_gk or any(t in imp for t in ("TOP_SCORER", "TOP_ASSIST", "CORE"))
                doubts.append((row.get("name"), is_gk, key))
        for row in team.get("supheli") or []:
            if isinstance(row, dict) and row.get("oyuncu"):
                rol = _norm(row.get("rol"))
                is_gk = rol in ("gk", "gk1", "kaleci") or "kaleci" in rol or "goalkeeper" in rol
                doubts.append((row.get("oyuncu"), is_gk, is_gk or row.get("onem") in (2, 3)))
        for name, is_gk, key in doubts:
            if _norm(name) in starters:
                continue
            if is_gk and side in gk_sides:
                veto.append(f"{lab}: kaleci şüpheli ({name})")
            elif key and not is_gk and side in any_sides:
                veto.append(f"{lab}: önemli oyuncu şüpheli ({name})")
            elif key:
                warn.append(f"{lab}: şüpheli {name}")
        # 2) rotasyon: son ~4 günde Avrupa/kupa maçı
        rot = team.get("rotasyon") or {}
        rest = rot.get("dinlenme_gun")
        comp = rot.get("avrupa_maci")
        t = teams.get(side) or {}
        if rest is None:
            rest = t.get("rest_days")
        if not comp:
            comp = t.get("last_competition")
        try:
            rest_f = float(rest) if rest is not None else None
        except (TypeError, ValueError):
            rest_f = None
        if side in any_sides:
            if rot.get("risk") == "yuksek":
                veto.append(f"{lab}: rotasyon riski yüksek ({rot.get('gerekce') or 'araştırma notu'})")
            elif rest_f is not None and rest_f <= ROTATION_WINDOW_DAYS and comp and (comp is True or _is_cup(comp)):
                veto.append(f"{lab}: {rest_f:g} gün önce Avrupa/kupa maçı ({comp if comp is not True else 'not'}) — rotasyon riski")
            elif rest_f is not None and rest_f <= ROTATION_WINDOW_DAYS and comp in (None, ""):
                warn.append(f"{lab}: {rest_f:g} gün dinlenme (önceki maçın yarışması bilinmiyor)")
        # 3) çelişkili tahmini ilk 11 kaynakları
        if not confirmed and side in any_sides:
            muh = team.get("muhtemel_11") or {}
            if muh.get("celiski"):
                veto.append(f"{lab}: tahmini ilk 11 kaynakları çelişkili ({muh['celiski'] if isinstance(muh['celiski'], str) else 'araştırma notu'})")
            else:
                lists = _xi_lists(res, team, side)
                for i in range(len(lists)):
                    for j in range(i + 1, len(lists)):
                        a = {_surname(x) for x in lists[i][1] if _surname(x)}
                        b = {_surname(x) for x in lists[j][1] if _surname(x)}
                        diff = min(len(a), len(b)) - len(a & b)
                        if diff >= XI_CONFLICT_MIN_DIFF:
                            veto.append(f"{lab}: tahmini ilk 11 çelişkili ({lists[i][0]} / {lists[j][0]}: {diff} oyuncu farklı)")
        # 4) ağırlıklı eksik endeksi (ek kapı)
        idx = max(weighted_absence_index(rec), note_absence_index(team))
        if idx >= ABSENCE_INDEX_VETO and side in any_sides:
            veto.append(f"{lab}: ağırlıklı eksik endeksi {idx:.2f} ≥ {ABSENCE_INDEX_VETO:g}")
        elif idx >= ABSENCE_INDEX_WARN:
            warn.append(f"{lab}: ağırlıklı eksik endeksi {idx:.2f}")
    return {"veto": list(dict.fromkeys(veto)), "uyari": list(dict.fromkeys(warn))}


def kadro_karar(research: dict | None, selection: str = "", note: dict | None = None) -> dict[str, Any]:
    """``{"karar": "uyari"|"onay"|"veri_yok", "gerekce": str|None, "kaynak": str|None}`` (hiçbir seçimi elemez).

    ``note``: aynı maçın doğrulanmış araştırma notu (şüpheli/rotasyon/tahmini ilk 11); sabah kadro riski buradan da okunur."""
    sides = _absences(research)
    morning = sabah_kadro_riski(research, selection, note)
    if not sides and not morning["veto"] and not morning["uyari"]:
        return {"karar": "veri_yok", "gerekce": None, "kaynak": None}
    kaynak = " / ".join(sorted({(sides[s].get("source") or "kadro") for s in sides})) or "sabah kadro riski"
    depend = _sides_for(selection)
    veto_bits: list[str] = list(morning["veto"])
    warn_bits: list[str] = list(morning["uyari"])
    labels = {"home": "Ev", "away": "Dep"}
    for side, rec in sides.items():
        lab = labels[side]
        if rec.get("gk1_out"):
            if side in depend:
                veto_bits.append(f"{lab}: 1. kaleci eksik")
            else:
                warn_bits.append(f"{lab}: 1. kaleci eksik")
        if rec.get("top_scorer_out"):
            warn_bits.append(f"{lab}: golcü eksik")
        if int(rec.get("def_core_out") or 0) >= 2:
            warn_bits.append(f"{lab}: {int(rec['def_core_out'])} kilit savunma eksiği")
        if int(rec.get("att_core_out") or 0) >= 2 and not rec.get("top_scorer_out"):
            warn_bits.append(f"{lab}: {int(rec['att_core_out'])} kilit hücum eksiği")
        crit = rec.get("critical_absences") or []
        if len(crit) >= 3 and not rec.get("gk1_out"):
            warn_bits.append(f"{lab}: {len(crit)} kritik eksik")
    if veto_bits or warn_bits:
        return {"karar": "uyari", "gerekce": "; ".join(veto_bits + warn_bits), "kaynak": kaynak}
    return {"karar": "onay", "gerekce": None, "kaynak": kaynak}
