"""Eksik oyuncunun önemi: piyasa değeri, süre payı ve mevki.

Bir takımın önceki maçlarındaki oynama sürelerinden (azalan ağırlıklı) "düzenli oyuncular" çıkarılır. İlk 11'de
olmayan düzenli oyuncular için şu ölçüler hesaplanır (yalnız maçtan ÖNCE bilinen veriyle, ileriye bakış yok):

* ``eksik_sure``: eksik düzenlilerin süre payı toplamı (1 = her maç 90 dk oynayan bir oyuncu),
* ``eksik_deger``: eksik düzenlilerin piyasa değeri / takımın en değerli 11 düzenlisinin değeri,
* ``eksik_onem``: süre payı x değer payı ağırlıklı ölçü (kilit oyuncu = çok oynayan ve değerli),
* mevki kırılımı ``deger_GK/DEF/MID/FWD`` ve ``kaleci_degisti``,
* ``kilit_eksik``: en önemli 3 düzenliden biri ilk 11'de yok.

Araştırma: ``scripts/kadro_onem_olcum.py`` (sonuç ``reports/research/kadro_onem.md``).
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field
from typing import Iterable

GROUPS = ("GK", "DEF", "MID", "FWD")
WINDOW = 10
DECAY = 0.85
REGULAR = 0.5
MIN_HISTORY = 5


def position_group(pos: str | None) -> str:
    """Transfermarkt / ESPN / Türkçe mevki adı -> GK/DEF/MID/FWD."""
    p = (pos or "").strip().lower()
    if not p:
        return "MID"
    if p in ("g", "gk") or "goalkeeper" in p or "kaleci" in p:
        return "GK"
    if any(k in p for k in ("back", "defender", "defence", "stoper", "bek", "libero", "sweeper")) or p in (
            "cd", "cb", "lb", "rb", "lwb", "rwb", "d", "cd-l", "cd-r"):
        return "DEF"
    if any(k in p for k in ("forward", "striker", "winger", "attack", "santrafor", "kanat", "forvet")) or p in (
            "f", "cf", "st", "lw", "rw", "s"):
        return "FWD"
    return "MID"


@dataclass
class TeamHistory:
    """Bir takımın son ``WINDOW`` maçındaki oyuncu süreleri (dakika/90)."""

    games: list[dict[str, float]] = field(default_factory=list)

    def add(self, minutes: dict[str, float]) -> None:
        self.games.append({p: max(0.0, min(1.0, m / 90.0)) for p, m in minutes.items()})
        if len(self.games) > WINDOW:
            self.games.pop(0)

    def shares(self) -> dict[str, float]:
        n = len(self.games)
        if n == 0:
            return {}
        w = [DECAY ** (n - 1 - i) for i in range(n)]
        tot = sum(w)
        out: dict[str, float] = defaultdict(float)
        for wi, g in zip(w, self.games):
            for p, s in g.items():
                out[p] += wi * s / tot
        return dict(out)


def missing_importance(history: TeamHistory, xi: Iterable[str], value: dict[str, float],
                       position: dict[str, str], prev_gk: str | None = None) -> dict[str, float] | None:
    """İlk 11'e göre eksik düzenlilerin önem ölçüleri. Geçmiş yetersizse ``None``.

    ``value``: oyuncu -> maç gününden önceki son piyasa değeri (yoksa 0 sayılır),
    ``position``: oyuncu -> mevki adı, ``prev_gk``: bir önceki maçın kalecisi.
    """
    if len(history.games) < MIN_HISTORY:
        return None
    xi = set(xi)
    share = history.shares()
    regulars = {p: s for p, s in share.items() if s >= REGULAR}
    if not regulars:
        return None
    top_vals = sorted((value.get(p, 0.0) for p in regulars), reverse=True)[:11]
    base_val = sum(top_vals) or 1.0
    imp = {p: s * value.get(p, 0.0) / base_val for p, s in regulars.items()}
    imp_tot = sum(sorted(imp.values(), reverse=True)[:11]) or 1.0
    key3 = sorted(imp, key=imp.get, reverse=True)[:3]
    out = {"eksik_sure": 0.0, "eksik_deger": 0.0, "eksik_onem": 0.0, "kilit_eksik": 0.0,
           **{f"deger_{g}": 0.0 for g in GROUPS}, **{f"sure_{g}": 0.0 for g in GROUPS}}
    for p, s in regulars.items():
        if p in xi:
            continue
        g = position_group(position.get(p))
        v = value.get(p, 0.0) / base_val
        out["eksik_sure"] += s
        out["eksik_deger"] += v
        out["eksik_onem"] += imp[p] / imp_tot
        out[f"deger_{g}"] += v
        out[f"sure_{g}"] += s
        if p in key3 and value.get(p, 0.0) > 0:
            out["kilit_eksik"] = 1.0
    gk_now = next((p for p in xi if position_group(position.get(p)) == "GK"), None)
    out["kaleci_degisti"] = float(prev_gk is not None and gk_now is not None and gk_now != prev_gk
                                  and share.get(gk_now, 0.0) < REGULAR)
    return {k: round(v, 5) for k, v in out.items()}
