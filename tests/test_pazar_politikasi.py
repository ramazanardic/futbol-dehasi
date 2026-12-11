"""4 Aralık: açık pazar aileleri, sayısal pazar eşikleri ve tekli liste."""

from __future__ import annotations

import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "src"))

REOPENED = ["0.5 Alt", "1.5 Alt", "İY 0.5 Alt", "İY 1.5 Alt", "2Y 0.5 Alt", "2Y 1.5 Alt", "Ev 0.5 Alt", "Ev 1.5 Alt",
           "Dep 0.5 Alt", "Dep 1.5 Alt", "Ev İY 0.5 Alt", "Dep İY 1.5 Alt", "MS 1 & 1.5 Alt", "MS 2 & 1.5 Alt",
           "İY 1 & İY 1.5 Alt", "1.5 Alt & KG Yok", "ÇŞ 1X", "ÇŞ 12", "ÇŞ X2", "İY ÇŞ 1X", "İY ÇŞ X2", "İY ÇŞ 12",
           "Çifte Şans 1-X", "DEĞİL(MS 0)", "DEĞİL(MS 1)", "DEĞİL(MS 2)"]
KEPT = ["2.5 Alt", "3.5 Alt", "4.5 Alt", "11.5 Alt", "1.5 Üst", "0.5 Üst", "İY 0.5 Üst", "MS 1 & 1.5 Üst", "MS 1",
        "2Y KG Yok", "Korner 11.5 Alt", "Korner 7.5 Üst", "DEĞİL(Ev En Az Bir Yarıyı Kazanır)", "İY 2.5 Alt"]


def test_combo_probability_is_joint_not_product():
    from quantfoot.markets.goal_markets import goal_probability
    from quantfoot.markets.omni_markets import compute_omni_markets
    j = compute_omni_markets(1.7, 1.0, league="e0").joint
    ms1, o15, combo = (goal_probability(n, j) for n in ("MS 1", "1.5 Üst", "MS 1 & 1.5 Üst"))
    assert combo <= min(ms1, o15) + 1e-9
    assert abs(combo - ms1 * o15) > 0.005  # ortak skor dağılımından; bağımsız çarpım değil


# ---------------------------------------------------------------- 29 Kas t285: takım golü Üst açıldı
TEAM_OVER = ["Ev 0.5 Üst", "Ev 1.5 Üst", "Ev 2.5 Üst", "Dep 0.5 Üst", "Dep 1.5 Üst", "Dep 2.5 Üst"]
REOPENED_TEAM_AND_OTHER_MARKETS = ["Ev 2.5 Alt", "Dep 2.5 Alt", "Ev Gol Atar", "Dep Gol Atamaz", "Ev İY 0.5 Üst", "Dep İY 0.5 Üst",
                "MS 1 & Ev 1.5 Üst", "KG Var", "KG Yok", "DEĞİL(Ev İki Yarıda Gol)", "Ev İki Yarıda Gol",
                "İlk Gol Ev", "Hnd(-1) 1", "MS 0", "ÇŞ 1X", "Ev 1.5 Alt", "Dep 0.5 Alt"]


# ---------------------------------------------------------------- 29 Kas t287u: KG Var banko dışı P ≥ 0,60
