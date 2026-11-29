"""Maç öncesi sakat/kadro kontrolü: veto ve uyarı notu.

API-Football / FPL / ESPN kadro verisi ``research["tm_absences"]`` (ve varsa ``research["web"]``) üzerinden okunur.
Not olasılığı, oranı veya eşiği değiştirmez; yalnız eleyebilir (veto) veya işaretleyebilir (uyarı).
Veri yoksa bacak elenmez (kota/anahtar/önbellek boş olabilir).
"""

from __future__ import annotations

from typing import Any


def _sides_for(selection: str) -> set[str]:
    """Which teams the selection leans on for a keeper/core absence veto.

    Overs (gol/korner Üst) are not vetoed for a missing keeper (that can raise totals);
    unders, clean-sheet-style and the supported side of 1X2 / 'yarıyı kazanır' are.
    """
    n = (selection or "").strip()
    if n.startswith("DEĞİL(") and n.endswith(")"):
        n = n[6:-1].strip()
    if not n:
        return {"home", "away"}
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


def kadro_karar(research: dict | None, selection: str = "") -> dict[str, Any]:
    """``{"karar": "veto"|"uyari"|"onay"|"veri_yok", "gerekce": str|None, "kaynak": str|None}``."""
    sides = _absences(research)
    if not sides:
        return {"karar": "veri_yok", "gerekce": None, "kaynak": None}
    kaynak = " / ".join(sorted({(sides[s].get("source") or "kadro") for s in sides}))
    depend = _sides_for(selection)
    veto_bits: list[str] = []
    warn_bits: list[str] = []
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
    if veto_bits:
        return {"karar": "veto", "gerekce": "; ".join(veto_bits) + " — banko değil", "kaynak": kaynak}
    if warn_bits:
        return {"karar": "uyari", "gerekce": "; ".join(warn_bits), "kaynak": kaynak}
    return {"karar": "onay", "gerekce": None, "kaynak": kaynak}
