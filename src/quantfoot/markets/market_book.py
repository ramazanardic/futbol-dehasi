"""One call that prices all 20 market families for a match.

    book = build_market_book(1.7, 1.1, league="eng.1", division="E0",
                             corners=(6.0, 4.2), yellows=(1.7, 1.9),
                             players=[PlayerProfile("Kane", "Ev", goal_share=0.35)])
    book["4. Alt/Üst"]["2.5 Üst"]          # probability
    book["9. Asya Handikabı"]["Ev -0.25"]   # Outcome (win / half-win / push / ...)

Families 1-14 and the goal part of 20 come from the coherent joint goal tensor
(`goal_markets`), 15 from `goal_timing`, 16-17 from `player_markets`, 18-19 from
`corners_cards`.  Same-game combinations of any legs: `bet_builder.price_bet_builder`.
"""

from __future__ import annotations

import math
from typing import Any, Mapping

import numpy as np

from quantfoot.markets.corners_cards import CardDistribution, CornerDistribution, corner_joint_pmf, league_baseline
from quantfoot.markets.goal_markets import price_asian_markets, price_goal_markets
from quantfoot.markets.goal_timing import GoalTimingModel
from quantfoot.markets.omni_markets import OmniMarketBundle, compute_omni_markets
from quantfoot.markets.player_markets import PlayerProfile, price_player_markets


def _complete_calibrated(mkts: dict[str, float], calibrated: Mapping[str, float]) -> None:
    """Kalibre modelin verdiği seçeneğin tümleyenlerini aynı olasılıktan türet (denetim K5).

    Kalibre model yalnız bazı seçenekleri veriyor; geri kalanı başka dağılımdan kalırsa Alt+Üst 1 etmez ve aynı
    maçta hem Alt hem Üst değerli görünebilir. Alt = 1 − Üst, eşitlik = 1 − ev − dep, ±0,5 handikap = taraf
    olasılığı.
    """
    given = {k: float(v) for k, v in calibrated.items() if isinstance(v, (int, float)) and not k.startswith("Beklenen")}
    for k, v in given.items():
        if k.endswith(" Üst") and k in mkts:
            alt = k.removesuffix("Üst") + "Alt"
            if alt in mkts:
                mkts[alt] = 1.0 - mkts[k]
    if "Korner 1" in given and "Korner 2" in given and "Korner 1" in mkts:
        p1, p2 = mkts["Korner 1"], mkts["Korner 2"]
        mkts.pop("Korner X", None)  # kitapta eşitlik "Korner 0"
        derived = {"Korner 0": max(0.0, 1.0 - p1 - p2), "Korner Hnd Ev -0.5": p1, "Korner Hnd Dep -0.5": p2,
                   "Korner Hnd Ev +0.5": 1.0 - p2, "Korner Hnd Dep +0.5": 1.0 - p1}
        mkts.update({k: v for k, v in derived.items() if k in mkts})


def _assemble_book(
    joint: np.ndarray,
    *,
    division: str | None = None,
    corners: tuple[float, float] | None = None,
    yellows: tuple[float, float] | None = None,
    reds: tuple[float, float] | None = None,
    players: list[PlayerProfile] | None = None,
    calibrated_corner_card: Mapping[str, float] | None = None,
) -> dict[str, Any]:
    goals = price_goal_markets(joint)
    asian = price_asian_markets(joint)
    timing = GoalTimingModel.from_joint(joint)
    t_mk = timing.markets()

    base = league_baseline(division)
    cal = {k: float(v) for k, v in (calibrated_corner_card or {}).items()
           if isinstance(v, (int, float)) and math.isfinite(float(v))}
    total_var, team_var = base[2], base[3]
    if corners is not None:
        c_h, c_a = corners
    elif "Beklenen ev korner" in cal and "Beklenen dep korner" in cal:
        # kalibre modelin kendi ev/dep beklentisi ve yayılımı: ezilmeyen seçenekler (handikap, tek/çift, İY,
        # kombine) ezilen Üst/Alt ile aynı dağılımdan gelsin (denetim K5)
        c_h, c_a = cal["Beklenen ev korner"], cal["Beklenen dep korner"]
        total_var = cal.get("Beklenen korner yayılımı", total_var)
        team_var = cal.get("Beklenen takım korner yayılımı", team_var)
    elif cal.get("Beklenen korner") is not None:
        tot_c = cal["Beklenen korner"]
        share_h = base[0] / max(1e-6, base[0] + base[1])
        c_h, c_a = tot_c * share_h, tot_c * (1.0 - share_h)
    else:
        c_h, c_a = base[0], base[1]
    corner_dist = CornerDistribution(corner_joint_pmf(c_h, c_a, total_var, team_var))

    if yellows is not None:
        y_h, y_a = yellows
    elif "Beklenen ev kart" in cal and "Beklenen dep kart" in cal:
        y_h, y_a = cal["Beklenen ev kart"], cal["Beklenen dep kart"]
    elif calibrated_corner_card and calibrated_corner_card.get("Beklenen kart") is not None:
        tot_y = float(calibrated_corner_card["Beklenen kart"])
        share_y = base[4] / max(1e-6, base[4] + base[5])
        y_h, y_a = tot_y * share_y, tot_y * (1.0 - share_y)
    else:
        y_h, y_a = base[4], base[5]
    r_h, r_a = reds if reds is not None else (base[7] * y_h / base[4], base[8] * y_a / base[5])
    card_dist = CardDistribution.from_expectations(y_h, y_a, r_h, r_a, base[6])
    card_factor = (y_h + y_a) / (base[4] + base[5])

    corner_mkts = {k: v for fam in corner_dist.markets().values() for k, v in fam.items()}
    card_mkts = {k: v for fam in card_dist.markets().values() for k, v in fam.items()}
    if calibrated_corner_card:
        for k, v in calibrated_corner_card.items():
            if not isinstance(v, (int, float)) or k.startswith("Beklenen"):
                continue
            if k.startswith(("Korner", "Ev Korner", "Dep Korner")):
                corner_mkts[k] = float(v)
            elif k.startswith(("Kart", "Ev Kart", "Dep Kart")):
                card_mkts[k] = float(v)
        _complete_calibrated(corner_mkts, calibrated_corner_card)
        _complete_calibrated(card_mkts, calibrated_corner_card)

    first_half = {k: v for k, v in goals["İlk Yarı"].items()}
    book: dict[str, Any] = {
        "1. Maç Sonucu": goals["Maç Sonucu"],
        "2. Çifte Şans": goals["Çifte Şans"],
        "3. Beraberlikte İade": asian["Beraberlikte İade"],
        "4. Alt/Üst": goals["Alt/Üst"],
        "5. Toplam Gol Aralığı": goals["Toplam Gol Aralığı"],
        "6. Tek/Çift": goals["Tek/Çift"],
        "7. Karşılıklı Gol": goals["Karşılıklı Gol"],
        "8. Avrupa Handikabı": goals["Avrupa Handikabı"],
        "9. Asya Handikabı": asian["Asya Handikabı"],
        "9b. Asya Alt/Üst": asian["Asya Alt/Üst"],
        "10. Doğru Skor": goals["Doğru Skor"],
        "11. İlk Yarı": first_half,
        "12. İkinci Yarı": goals["İkinci Yarı"],
        "13. İY/MS": goals["İY/MS"],
        "14. Takım Golleri": goals["Takım Golleri"],
        "15. Gol Zamanı": {**t_mk["İlk Golü Atan Takım"], **t_mk["Son Golü Atan Takım"], **t_mk["İlk Gol Dakikası"],
                           **t_mk["Son Gol Dakikası"], **t_mk["Gol Dakikası Aralığı"], **goals["En Çok Gol Olan Yarı"]},
        "18. Korner": corner_mkts,
        "19. Kart": card_mkts,
        "20. Kombine": goals["Kombine"],
    }
    if players:
        pm = price_player_markets(joint, players, timing, card_factor=card_factor)
        goal_props = ("Gol Atar", "2+ Gol", "Hat-trick", "İlk Golü Atar", "Son Golü Atar")
        book["16. Golcü"] = {f"{n}: {k}": v for n, row in pm.items() for k, v in row.items() if k in goal_props}
        book["17. Oyuncu Özel"] = {f"{n}: {k}": v for n, row in pm.items() for k, v in row.items() if k not in goal_props}
        if any(pl.yellow_p90 > 0 for pl in players):
            book["19. Kart"].update({f"{n}: Kart Görür": row["Kart Görür"] for n, row in pm.items() if "Kart Görür" in row})
    book["_modeller"] = {"joint": joint, "timing": timing, "corners": corner_dist, "cards": card_dist}
    return book


def build_market_book(
    mu_home: float,
    mu_away: float,
    league: str | None = None,
    division: str | None = None,
    corners: tuple[float, float] | None = None,
    yellows: tuple[float, float] | None = None,
    reds: tuple[float, float] | None = None,
    players: list[PlayerProfile] | None = None,
    bundle: OmniMarketBundle | None = None,
    calibrated_corner_card: Mapping[str, float] | None = None,
) -> dict[str, Any]:
    """Price every market family. `league` selects goal regimes, `division` corner/card baselines."""
    bundle = bundle or compute_omni_markets(mu_home, mu_away, league=league)
    return _assemble_book(
        bundle.joint,
        division=division,
        corners=corners,
        yellows=yellows,
        reds=reds,
        players=players,
        calibrated_corner_card=calibrated_corner_card,
    )


def build_market_book_from_joint(
    joint_h1_a1_h2_a2: np.ndarray,
    *,
    division: str | None = None,
    corners: tuple[float, float] | None = None,
    yellows: tuple[float, float] | None = None,
    reds: tuple[float, float] | None = None,
    players: list[PlayerProfile] | None = None,
    calibrated_corner_card: Mapping[str, float] | None = None,
) -> dict[str, Any]:
    """Price all 20 families directly from a pre-computed 4-D joint distribution J[h1, a1, h2, a2]."""
    j = np.asarray(joint_h1_a1_h2_a2, dtype=float)
    if j.ndim != 4 or j.sum() <= 0:
        raise ValueError("joint_h1_a1_h2_a2 must be a 4-D positive array.")
    j = j / j.sum()
    return _assemble_book(
        j,
        division=division,
        corners=corners,
        yellows=yellows,
        reds=reds,
        players=players,
        calibrated_corner_card=calibrated_corner_card,
    )


def _to_nesine_label(label: str) -> str:
    if label == "MS 0":
        return "MS X"
    if label == "İY 0":
        return "İY X"
    if label == "2Y 0":
        return "2Y X"
    if label.startswith("Hnd(") and label.endswith(") 0"):
        return label[:-1] + "X"
    if " & " in label:
        parts = [_to_nesine_label(p.strip()) for p in label.split(" & ")]
        return " + ".join(parts)
    return label


def flatten_nesine_goals(book: Mapping[str, Any]) -> dict[str, float]:
    """Extract Nesine-labelled goal/half/combo probabilities from MarketBook (excludes Çifte Şans & Tek/Çift)."""
    out: dict[str, float] = {}
    families = (
        "1. Maç Sonucu",
        "4. Alt/Üst",
        "5. Toplam Gol Aralığı",
        "7. Karşılıklı Gol",
        "8. Avrupa Handikabı",
        "10. Doğru Skor",
        "11. İlk Yarı",
        "12. İkinci Yarı",
        "13. İY/MS",
        "14. Takım Golleri",
        "15. Gol Zamanı",
        "20. Kombine",
    )
    for fam in families:
        block = book.get(fam) or {}
        for k, v in block.items():
            if not isinstance(v, (int, float)) or "ÇŞ" in k or "Çifte" in k:
                continue
            out[_to_nesine_label(k)] = float(v)
    return out


def summarize_market_book(book: Mapping[str, Any], *, nesine_odds: Mapping[str, float] | None = None) -> dict[str, Any]:
    """Summarize calculated families, option counts and Nesine overlap without breaking AGENTS.md rules."""
    families = {}
    total_options = 0
    for k, v in book.items():
        if k.startswith("_") or not isinstance(v, Mapping):
            continue
        families[k] = len(v)
        total_options += len(v)
    nesine_flat = flatten_nesine_goals(book)
    if "18. Korner" in book:
        for ck, cv in book["18. Korner"].items():
            if isinstance(cv, (int, float)):
                nesine_flat[ck] = float(cv)
    matched = [k for k in (nesine_odds or {}) if k in nesine_flat]
    return {
        "aile_sayisi": len(families),
        "toplam_secenek": total_options,
        "aileler": families,
        "nesine_eslesen_sayisi": len(matched),
        "haric_tutulan_politikalar": {
            "2. Çifte Şans": "AGENTS.md yasağı (tercih dışı)",
            "16. Golcü": "Oyuncu kadro/keskin piyasa verisi yok" if "16. Golcü" not in book else "kadro girdisiyle hesaplandı",
            "17. Oyuncu Özel": "Oyuncu kadro/keskin piyasa verisi yok" if "17. Oyuncu Özel" not in book else "kadro girdisiyle hesaplandı",
        },
    }
