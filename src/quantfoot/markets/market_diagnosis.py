"""Pazar teşhis ve rehabilitasyon motoru — 'yasaklama yerine kök hatayı bul ve geliştir' (22 Kasım 2026).

18–21 Kasım 2026 denetiminde (4.192 sonuçlanmış seçim, 5 yapay zekâ) 'kupon katili' görünen bahis ailelerinin
neden yattığı alt kırılımlarla ölçüldü:

1. **Karşılıklı Gol (KG Var / KG Yok):**
   - ``KG Var`` genel %59,8 (P≥%65'te %48,0) kaldı çünkü tek taraflı maçlarda (``min(mu_ev, mu_dep) < 0.90`` → %25,0)
     ve 2. kademe kısır maçlarda oynandı. Oysa **iki takımın da gol beklentisi dengeli (``min(mu_ev, mu_dep) >= 1.10``)**
     olduğunda **125/201 (%62,2 vs P %62,1, +0,1p)** ile birebir kalibre çıktı.
   - ``KG Yok`` genel %50,9 kaldı çünkü 35/53 seçim keskin olmayan orta bürolardan (%45,7) veya yüksek toplamlı
     fark maçlarından (teselli golü tuzağı: Vihren 6-1, Galatasaray 2-1) geldi. Oysa **keskin referanslı (``sharp``),
     düşük toplamlı (``mu_toplam <= 2.45``) ve zayıf tarafın ``min(mu) <= 0.75``** olduğu maçlarda **11/18 (%61,1 vs %60,3)** tuttu.

2. **Deplasman Golleri ve Ev Sahibi Golleri:**
   - Bütün aile yasaklanmıştı; oysa aileyi aşağı çeken **İlk Yarı Takım Golleri** (``Ev İY 0.5 Üst``: 39/90 = %43,3,
     **-17,2p** kapanan savunma tuzağı; ``Dep İY 0.5 Alt`` dengeli maçlarda 27/64 = %42,2) ve yüksek rakip xG'li
     ``Dep 1.5 Alt`` (%56,2) idi.
   - Buna karşılık ``P >= %65 & sharp`` diliminde:
     * ``Dep 0.5 Üst``: **33/47 (%70,2 vs P %67,6, +2,6p)**
     * ``Dep 2.5 Alt``: **8/8 (%100,0; tümü 15/20 = %75,0)**
     * ``Dep 1.5 Üst``: **5/7 (%71,4 vs P %68,1)**
     * ``Ev 1.5 Alt``: **23/34 (%67,6 vs P %67,3)**
     * ``Ev 2.5 Alt``: **36/48 (%75,0 vs P %63,7, +11,3p)**
     * ``Dep İY 0.5 Alt`` yalnız ``mu_dep < 0.85`` + yetişkin keskin ligde: **24/35 (%68,6 vs P %68,3, +0,2p)**!

3. **İlk Yarı 1.5 Alt (İY 1.5 Alt) ve Yarı Özel İçindeki Gizli Tuzaklar:**
   - ``İY 1.5 Alt`` izinli ailede olduğu için sorgusuz geçiyordu; oysa ``P >= %65`` diliminde iki takımın da gol
     beklentisi yüksekken (``min(mu_ev, mu_dep) >= 1.05``) 2. lig / diğer liglerde **11/25 (%44,0 vs P %67,0, -23,0p)**
     ile çöktü! Büyük liglerde (5/5 = %100) veya düşük toplamlı maçlarda (``mu_toplam <= 2.35``, ``min(mu) < 0.90``) ise çalıştı.
   - ``Yarı özel`` ailesinde ``DEĞİL(Dep İki Yarıda Gol)`` **18/21 (%85,7)** ve ``DEĞİL(Ev İki Yarıda Gol)`` **45/63 (%71,4)**
     tutarken, aynı ailedeki ``Ev En Az Bir Yarıyı Kazanır`` **13/27 (%48,1 vs P %62,4, -14,3p)** ile gizli kupon katiliydi.

4. **Çifte Şans, Handikap, İlk Gol ve Maç Sonucu (MS 1 / MS 2):**
   - ``ÇŞ 12`` (``P >= %65 & sharp`` ve düşük beraberlik riski ``p_draw < 0.24``, ``mu_toplam >= 2.75``): **13/17 (%76,5)**
   - ``Hnd(+1) 1`` (``P >= %65 & sharp``): **9/12 (%75,0)**; ``Hnd(-2) 2``: **7/10 (%70,0)**
   - ``Hnd(-1) 2`` / ``ÇŞ X2`` ise güçlü ev favorisine karşı (``p_draw < 0.25``) veya çok gollü maçlarda (%42,3–%51,0) çöktü.
   - ``İlk Gol 1/2`` dengeli maçlarda (``min(mu) >= 1.00``) yazı-tura (%44,0) iken, net favorili asimetrik maçlarda
     (``min(mu) < 0.85``, ``p_draw < 0.24``, Üst/Orta lig) **7/10 (%70,0)** tuttu.
   - ``MS 1 / MS 2``: ``P >= %65 & sharp`` + beraberlik süzgeciyle **25/33 (%75,8)** tuttu.

Bu modül her aday seçimi maçın gol beklentisi (``mu_home``, ``mu_away``), marjsız 1X2 olasılıkları (``p_draw``),
kaynak kalitesi (``sharp``, ``direct``, ``league_tier``), her iki takımın ayrı ayrı geçmiş uyumu (``home_rate``,
``away_rate``, ``min_side_rate``) ve kadro/sakatlık bayrakları (``gk1_out``, ``top_scorer_out``) ile teşhis eder.
Kök hatası temiz olan seçimleri ``rehabilitated=True`` ile rehabilite eder; izinli ailelerin içindeki gizli tuzakları
ise ``ok=False`` ile yakalar.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
import math
import re
from typing import Any

from quantfoot.evaluation.auto_learn import market_family

_NAMEFIX = {
    "MS 0 (beraberlik)": "MS 0",
    "X": "MS 0",
    "0": "MS 0",
    "1": "MS 1",
    "2": "MS 2",
}


def canonical_name(name: str | None) -> str:
    n = (name or "").strip()
    n = _NAMEFIX.get(n, n)
    n = n.replace(",", ".")
    if re.fullmatch(r"[12X0]", n):
        n = "MS " + ("0" if n in "X0" else n)
    return n


def classify_family(name: str | None) -> str:
    return market_family(canonical_name(name))
from quantfoot.markets import market_reliability as MR
from quantfoot.strategy.banko_guard import league_tier


@dataclass(frozen=True)
class MarketDiagnosis:
    ok: bool
    rehabilitated: bool
    name: str
    family: str
    p_adj: float
    residual_adjustment: float = 0.0
    reasons: tuple[str, ...] = ()
    strengths: tuple[str, ...] = ()
    # Gölge moddaki kurallar (ör. mevkisel yığılma): uygulanmış olsaydı p_adj'den düşülecek pay ve gerekçeleri.
    shadow_p_penalty: float = 0.0
    shadow_reasons: tuple[str, ...] = ()


def _flt(val: Any) -> float | None:
    if val is None or val == "":
        return None
    try:
        v = float(val)
        return v if math.isfinite(v) else None
    except (TypeError, ValueError):
        return None


def _get(ctx: Mapping[str, Any] | Any, *keys: str, default: Any = None) -> Any:
    if ctx is None:
        return default
    for k in keys:
        if isinstance(ctx, Mapping) and k in ctx and ctx[k] is not None:
            return ctx[k]
        v = getattr(ctx, k, None)
        if v is not None:
            return v
    return default


def parse_steam_pp(ctx: Mapping[str, Any] | Any, extra_flags: Any = None) -> float:
    """Keskin borsa steam büyüklüğünü (puan, mutlak değer) ctx/maç sözlüğünden çıkar."""
    res = _get(ctx, "research") if isinstance(ctx, Mapping) else None
    direct = _flt(_get(ctx, "steam_pp", "sharp_steam_pp"))
    if direct is None and isinstance(res, Mapping):
        direct = _flt(res.get("steam_pp") or res.get("sharp_steam_pp"))
    if direct is not None:
        return abs(direct)
    raw_flags = _get(ctx, "flags")
    if not raw_flags and isinstance(res, Mapping):
        raw_flags = res.get("flags")
    if not raw_flags:
        raw_flags = extra_flags
    flag_text = " ".join(str(x) for x in raw_flags) if isinstance(raw_flags, (list, tuple)) else str(raw_flags or "")
    if "steam" not in flag_text.lower():
        return 0.0
    steam_vals = [
        abs(float(x.replace(",", ".")))
        for x in re.findall(r"(?:steam[^0-9+-]{0,24})([+-]?\d+(?:[.,]\d+)?)p\b", flag_text, flags=re.I)
    ]
    if steam_vals:
        return max(steam_vals)
    mags = [abs(float(x.replace(",", "."))) for x in re.findall(r"([+-]?\d+(?:[.,]\d+)?)p\b", flag_text)]
    return max(mags) if mags else 0.0


def parse_directional_steam(ctx: Mapping[str, Any] | Any, cname: str) -> float | None:
    """Return signed sharp probability move (in probability units, + = steam WITH our pick, - = AGAINST) when steam_1x2 is known."""
    s1x2 = _get(ctx, "steam_1x2")
    if not isinstance(s1x2, (list, tuple)) or len(s1x2) != 3:
        return None
    try:
        dh, dx, da = float(s1x2[0]), float(s1x2[1]), float(s1x2[2])
    except (TypeError, ValueError):
        return None
    if cname == "MS 1":
        return dh
    if cname == "MS 0":
        return dx
    if cname == "MS 2":
        return da
    if cname in ("ÇŞ 1X", "ÇŞ 10"):
        return dh + dx
    if cname in ("ÇŞ X2", "ÇŞ 02"):
        return dx + da
    if cname == "ÇŞ 12":
        return dh + da
    return None


def diagnose_selection(
    name: str | None,
    p: float,
    ctx: Mapping[str, Any] | Any = None,
    *,
    for_coupon: bool = True,
) -> MarketDiagnosis:
    """Seçimi kök-hata teşhisinden geçir.

    ``ctx`` içinde olabilecek alanlar (hepsi isteğe bağlı; yoksa yalnız bilinen alanlar denetlenir):
      - ``mu_home`` / ``mu_h``, ``mu_away`` / ``mu_a``: beklenen goller
      - ``p_draw``, ``p_over25``, ``p1``, ``p2``: marjsız 1X2 / 2.5 Üst olasılıkları
      - ``sharp`` (bool) veya ``tier`` ('keskin' / 'orta'), ``direct`` (bool), ``league`` (str)
      - ``home_rate``, ``away_rate``, ``mean``: takım geçmişinde bu bahsin tutma oranları
      - ``home_n``, ``away_n``: takım geçmişi maç sayıları
      - ``home_gk1_out``, ``away_gk1_out``, ``home_top_scorer_out``, ``away_top_scorer_out`` (veya ``teams`` sözlüğü)
      - ``home_gf``, ``away_gf``, ``home_ga``, ``away_ga``, ``home_score1H``, ``away_score1H``, ``home_concede1H``, ``away_concede1H``
      - ``sim_verdict`` ('üçlü onay', 'kısmi onay', 'çelişki')
    """
    cname = canonical_name(name)
    family = classify_family(cname)
    reasons: list[str] = []
    strengths: list[str] = []
    p_adj = float(p)

    if ctx is None:
        return MarketDiagnosis(ok=True, rehabilitated=False, name=cname, family=family, p_adj=p_adj)

    mu_h = _flt(_get(ctx, "mu_home", "mu_h"))
    mu_a = _flt(_get(ctx, "mu_away", "mu_a"))
    mu = _get(ctx, "mu")
    if (mu_h is None or mu_a is None) and isinstance(mu, (list, tuple)) and len(mu) == 2:
        mu_h = _flt(mu[0]) if mu_h is None else mu_h
        mu_a = _flt(mu[1]) if mu_a is None else mu_a
    mu_tot = (mu_h + mu_a) if (mu_h is not None and mu_a is not None) else None
    min_mu = min(mu_h, mu_a) if (mu_h is not None and mu_a is not None) else None
    max_mu = max(mu_h, mu_a) if (mu_h is not None and mu_a is not None) else None

    f1x2 = _get(ctx, "fair_1x2")
    p1 = _flt(_get(ctx, "p1"))
    p_draw = _flt(_get(ctx, "p_draw"))
    p2 = _flt(_get(ctx, "p2"))
    if isinstance(f1x2, (list, tuple)) and len(f1x2) == 3:
        p1 = _flt(f1x2[0]) if p1 is None else p1
        p_draw = _flt(f1x2[1]) if p_draw is None else p_draw
        p2 = _flt(f1x2[2]) if p2 is None else p2
    p_over25 = _flt(_get(ctx, "p_over25"))

    sharp_v = _get(ctx, "sharp")
    tier_s = str(_get(ctx, "tier", default="") or "")
    ref_s = str(_get(ctx, "reference", default="") or "")
    if sharp_v is not None:
        sharp = bool(sharp_v)
    elif tier_s:
        sharp = tier_s == "keskin"
    elif ref_s:
        sharp = ref_s.startswith(("Pinnacle", "Smarkets", "Matchbook", "Betfair", "OddsMath (BetInAsia", "OddsMath (Borsa"))
    else:
        sharp = True  # bağlamda kaynak belirtilmemişse kaynak engeli koyma

    direct_v = _get(ctx, "direct")
    direct = bool(direct_v) if direct_v is not None else False
    lg_name = _get(ctx, "league")
    lg_tier = league_tier(lg_name) if lg_name else None

    # Takım geçmişi: tek taraf maskelemesini yakala (bir takım %85, öteki %40 ise ortalama %62.5 yanıltır)
    hr = _flt(_get(ctx, "home_rate"))
    ar = _flt(_get(ctx, "away_rate"))
    hn = int(_flt(_get(ctx, "home_n")) or 0)
    an = int(_flt(_get(ctx, "away_n")) or 0)
    side_rates = [r for r, n in ((hr, hn), (ar, an)) if r is not None and (n >= 5 or (hn == 0 and an == 0))]
    min_side = min(side_rates) if side_rates else None
    mean_hist = _flt(_get(ctx, "mean", "hist"))
    if mean_hist is None and side_rates:
        mean_hist = sum(side_rates) / len(side_rates)

    # Takım profilleri ve eksikler
    teams = _get(ctx, "teams") or {}
    th = (teams.get("home") if isinstance(teams, Mapping) else None) or {}
    ta = (teams.get("away") if isinstance(teams, Mapping) else None) or {}
    h_gk_out = bool(_get(ctx, "home_gk1_out") or th.get("gk1_out"))
    a_gk_out = bool(_get(ctx, "away_gk1_out") or ta.get("gk1_out"))
    h_sc_out = bool(_get(ctx, "home_top_scorer_out") or th.get("top_scorer_out"))
    a_sc_out = bool(_get(ctx, "away_top_scorer_out") or ta.get("top_scorer_out"))
    h_gf = _flt(_get(ctx, "home_gf") or th.get("gf"))
    a_gf = _flt(_get(ctx, "away_gf") or ta.get("gf"))
    h_ga = _flt(_get(ctx, "home_ga") or th.get("ga"))
    a_ga = _flt(_get(ctx, "away_ga") or ta.get("ga"))
    h_s1 = _flt(_get(ctx, "home_score1H") or th.get("score1H"))
    a_s1 = _flt(_get(ctx, "away_score1H") or ta.get("score1H"))
    h_c1 = _flt(_get(ctx, "home_concede1H") or th.get("concede1H"))
    a_c1 = _flt(_get(ctx, "away_concede1H") or ta.get("concede1H"))

    sim_verdict = str(_get(ctx, "sim_verdict", default="") or "")

    # Keskin borsa steam büyüklüğü (puan): 22 Kas 427 maç denetiminde ≥6p sert steam varken
    # MS 1/2 %43,8 (-20,6p; steam yokken %68,6) ve Alt bahisleri %58,6 (-3,0p; Getafe İY 0-2, Huancayo İY 3-0) çöktü!
    steam_pp = parse_steam_pp(ctx)

    # Genel kural 1: Tek taraf geçmiş çelişkisi (bir takımın son maçlarında bu bahis <%45 veya modelin >20p altında)
    if min_side is not None and len(side_rates) == 2:
        if min_side < 0.45 or min_side < p - 0.22:
            reasons.append(f"tek taraf geçmiş çelişkisi: zayıf taraf %{100 * min_side:.0f} (ortalama %{100 * (mean_hist or 0):.0f} maskeliyor)")
        elif min_side >= p - 0.05:
            strengths.append(f"iki takım geçmişi de ayrı ayrı destekliyor (en düşük %{100 * min_side:.0f})")

    if sim_verdict == "çelişki":
        reasons.append("simülasyon çelişkisi: bağımsız gol simülasyonu piyasa fiyatını desteklemiyor")
    elif sim_verdict == "üçlü onay":
        strengths.append("piyasa + simülasyon + geçmiş üçlü onaylı")

    rehabilitated = False

    # ------------------------------------------------------------------ 0. Tek/Çift (Parite Gürültüsü — İY Çift dahil!)
    # Not: market_family("İY Çift") "İlk yarı" döndürdüğü için aileye değil isme göre en başta yakalanır!
    if family == "Tek/Çift" or cname in ("Tek", "Çift", "İY Tek", "İY Çift", "2Y Tek", "2Y Çift"):
        # 22 Kas: İY Çift 26/58 (%44,8 vs P %56,4 = -11,6p); parite pazarları yüksek varyanslı gürültüdür
        p_adj = max(0.0, p_adj - 0.06)

    # ------------------------------------------------------------------ 1. Karşılıklı Gol (KG Var / KG Yok)
    elif family == "Karşılıklı gol":
        if not sharp:
            reasons.append("KG ailesinde keskin referans zorunlu (21 Kas: orta bürolarda KG Yok %45,7'de kaldı)")
        if cname == "KG Var":
            if min_mu is not None and min_mu < 1.12:
                reasons.append(f"KG Var tek taraflı xG tuzağı: zayıf taraf xG {min_mu:.2f} < 1.12 (21-22 Kas: dengesiz maçta çöküyor)")
            if mu_tot is not None and mu_tot < 2.75:
                reasons.append(f"KG Var düşük toplam gol riski: toplam xG {mu_tot:.2f} < 2.75")
            if h_sc_out or a_sc_out:
                reasons.append("KG Var riskli: takımlardan birinin 1. golcüsü eksik")
            if (h_gf is not None and h_gf < 1.05) or (a_gf is not None and a_gf < 1.05):
                reasons.append("KG Var riskli: takımlardan birinin maç başı gol ortalaması < 1.05")
            if lg_tier in ("2", "other") and not direct and (min_side is None or min_side < 0.60):
                reasons.append("KG Var 2. kademe/diğer ligde doğrudan borsa kotasyonu veya ≥%60 çift taraflı geçmiş şart")
            if not reasons and (min_mu is not None and min_mu >= 1.12) and (mu_tot is None or mu_tot >= 2.75) and (min_side is None or min_side >= 0.60):
                rehabilitated = True
                strengths.append("KG Var rehabilite: dengeli çift taraflı xG (≥1.12), tempo ≥2.75 ve geçmiş uyumlu")
        elif cname == "KG Yok":
            if mu_tot is not None and mu_tot > 2.45:
                reasons.append(f"KG Yok yüksek toplam gol tuzağı: toplam xG {mu_tot:.2f} > 2.45 (fark maçlarında teselli golü riski)")
            if min_mu is not None and min_mu > 0.75:
                reasons.append(f"KG Yok riskli: zayıf tarafın gol beklentisi {min_mu:.2f} > 0.75")
            if h_gk_out or a_gk_out:
                reasons.append("KG Yok riskli: 1. kaleci eksikliği temiz çarşaf olasılığını düşürüyor")
            if not reasons and sharp and (mu_tot is not None and mu_tot <= 2.45) and (min_mu is not None and min_mu <= 0.75):
                rehabilitated = True
                strengths.append("KG Yok rehabilite: keskin referans + düşük toplam xG (≤2.45) + kısır zayıf taraf (≤0.75)")

    # ------------------------------------------------------------------ 2. Ev Sahibi / Deplasman Takım Golleri
    elif family in ("Ev sahibi golleri", "Deplasman golleri"):
        is_home_team = family == "Ev sahibi golleri"
        team_mu = mu_h if is_home_team else mu_a
        opp_gk_out = a_gk_out if is_home_team else h_gk_out
        my_gk_out = h_gk_out if is_home_team else a_gk_out
        my_sc_out = h_sc_out if is_home_team else a_sc_out
        my_gf = h_gf if is_home_team else a_gf
        opp_ga = a_ga if is_home_team else h_ga
        my_s1 = h_s1 if is_home_team else a_s1
        opp_c1 = a_c1 if is_home_team else h_c1
        is_half_team_market = (" İY " in cname) or (" 2Y " in cname)

        if cname in ("Ev İY 0.5 Üst", "Dep İY 0.5 Üst"):
            # 21 Kas Ev İY 0.5 Üst: %43,3 (-17,2p); 22 Kas Dep İY 0.5 Üst: %37,5 (-21,5p, kuponda 0/4).
            # Deplasman takımları gollerinin yalnız ~%41,7'sini 1. yarıda atıyor; asla tam-maç kuralına düşmemeli!
            p_adj = max(0.0, p_adj - 0.08)
            need_mu_1h = 1.90 if is_home_team else 1.95
            need_s1 = 0.70 if is_home_team else 0.68
            need_c1 = 0.60 if is_home_team else 0.58
            if lg_tier == "3":
                reasons.append(f"{cname}: alt/genç/kadın liglerinde ilk yarı takım golü varyansı aşırı yüksek")
            if my_s1 is None or my_s1 < need_s1 or opp_c1 is None or opp_c1 < need_c1 or (team_mu is not None and team_mu < need_mu_1h):
                reasons.append(f"{cname} ilk yarı düşük blok / geç açılma tuzağı (21-22 Kas: -17p ila -21p sapma)")
            elif my_sc_out or not sharp:
                reasons.append(f"{cname}: keskin referans ve 1. golcünün kadroda olması şart")
            elif not reasons:
                rehabilitated = True
                strengths.append(f"{cname} rehabilite: 1Y gol ≥%{int(100*need_s1)} ve rakip 1Y gol yeme ≥%{int(100*need_c1)}")
        elif " İY 0.5 Alt" in cname:
            # Dep İY 0.5 Alt / Ev İY 0.5 Alt: yalnız karşı takımın xG'si < 0.88, yetişkin keskin lig, steam < 5.0p ve kaleci tam ise kalibre
            # (22 Kas: Dep İY 0.5 Alt steam<5p 55/76 = %72,4 vs steam≥5p 8/17 = %47,1, -17,2p; Ev İY 0.5 Alt steam<5p %69,0 vs ≥5p %57,1)
            if not sharp:
                reasons.append(f"{cname}: orta büroda %44,4'te kaldı, keskin referans şart")
            if lg_tier == "3":
                reasons.append(f"{cname}: alt/genç/kadın liglerinde %39,1'de kaldı (erken gol varyansı yüksek)")
            if steam_pp >= 5.0:
                p_adj = max(0.0, p_adj - 0.06)
                reasons.append(f"{cname} sert steam tuzağı ({steam_pp:.1f}p ≥ 5.0p; 22 Kas: %47,1 vs steam yokken %72,4)")
            mu_cap = 0.88 if lg_tier in ("1", "2", None) else 0.80
            if team_mu is not None and team_mu >= mu_cap:
                reasons.append(f"{cname}: takımın maç gol beklentisi {team_mu:.2f} ≥ {mu_cap:.2f} (dengeli maçta %42,2'ye düşüyor)")
            if my_s1 is not None and my_s1 >= 0.42:
                reasons.append(f"{cname}: takım son maçlarının %{100 * my_s1:.0f}'inde ilk yarı gol attı")
            if opp_gk_out:
                reasons.append(f"{cname}: savunan takımın 1. kalecisi eksik")
            if not reasons and sharp and lg_tier in ("1", "2", "other", None) and (team_mu is not None and team_mu < mu_cap):
                rehabilitated = True
                strengths.append(f"{cname} rehabilite: düşük rakip xG ({team_mu:.2f} < {mu_cap:.2f}) + keskin referans + steam temiz")
        elif is_half_team_market:
            # Ev/Dep 2Y ... veya İY 1.5 ... gibi diğer takım-yarı pazarları yüksek varyanslı; tam-maç dalına düşmez
            p_adj = max(0.0, p_adj - 0.05)
            reasons.append(f"{cname}: takım yarı-bazlı türev pazar (yüksek varyans, kupon rehabilitasyonu kapalı)")
        elif cname.endswith("1.5 Alt"):
            # 22 Kas: Dep 1.5 Alt %66,3 (+3,6p), Ev 1.5 Alt %64,4 (+2,6p) — kaleci sağlam + xG < 1.12 iken güçlü
            if not sharp:
                reasons.append(f"{cname}: keskin referans şart")
            if team_mu is not None and team_mu >= 1.12:
                reasons.append(f"{cname}: takım gol beklentisi {team_mu:.2f} ≥ 1.12 (2+ gol sürpriz riski yüksek)")
            if my_gf is not None and my_gf >= 1.45:
                reasons.append(f"{cname}: takım maç başı {my_gf:.2f} gol atıyor")
            if opp_gk_out:
                reasons.append(f"{cname}: savunan takımın 1. kalecisi eksik")
            if is_home_team is False and lg_tier == "other" and (min_side is None or min_side < 0.68):
                reasons.append("Dep 1.5 Alt 'diğer' lig kademesinde %50,8'de kaldı; çift taraflı ≥%68 geçmiş şart")
            if not reasons and sharp and (team_mu is not None and team_mu < 1.12) and (min_side is None or min_side >= 0.65):
                rehabilitated = True
                strengths.append(f"{cname} rehabilite: takım xG {team_mu:.2f} < 1.12 ve geçmiş uyumlu")
        elif cname.endswith("2.5 Alt"):
            # Ev 2.5 Alt (21 Kas %75,0; 22 Kas 16/21 = %76,2) ve Dep 2.5 Alt (%75+): ailenin en sağlam dilimi!
            if team_mu is not None and team_mu >= 1.68:
                reasons.append(f"{cname}: takım gol beklentisi {team_mu:.2f} ≥ 1.68")
            if opp_gk_out:
                reasons.append(f"{cname}: savunan takımın 1. kalecisi eksik")
            if not reasons and sharp and (team_mu is None or team_mu < 1.68):
                rehabilitated = True
                strengths.append(f"{cname} rehabilite: 21-22 Kas denetiminde %75+ isabetli güvenli dilim")
        elif cname.endswith(("0.5 Üst", "1.5 Üst")):
            # Yalnız TAM MAÇ takım gol üstleri (İY/2Y yukarıda ayrıldı)
            if cname.endswith("0.5 Üst"):
                need_mu = 1.25
            else:
                # 22 Kas: Ev 1.5 Üst rehabilite 12/19 (%63,2, +3,3p), Dep 1.5 Üst 8/15 (%53,3, -7,3p) → Dep eşiği 2.00
                need_mu = 1.85 if is_home_team else 2.00
            if not sharp:
                reasons.append(f"{cname}: keskin referans şart")
            if not is_home_team and cname.endswith("1.5 Üst"):
                # 3 günlük oz_gelistirme (716 maç): Dep 1.5 Üst 19/35 = %54.3 (-9.6p; 25 Kas: Lille-Bayern 2-1)
                p_adj = max(0.0, p_adj - 0.04)
                if lg_tier == "3":
                    reasons.append("Dep 1.5 Üst: alt/genç/kadın liglerinde deplasman 2+ gol varyansı yüksek")
                if not direct and (team_mu is None or team_mu < 2.15):
                    reasons.append("Dep 1.5 Üst: doğrudan borsa fiyatı yoksa deplasman xG ≥ 2.15 şart (22 Kas: türetilmiş Dep 1.5 Üst %44,4)")
                if for_coupon and hr is not None and hr < 0.45:
                    reasons.append(f"Dep 1.5 Üst: ev sahibi son maçlarının yalnız %{100*hr:.0f}'inde 2+ gol yedi (<%45; 25 Kas: Lille %33 -> 2-1)")
            if my_sc_out:
                reasons.append(f"{cname}: gol beklenen takımın 1. golcüsü eksik")
            if team_mu is not None and team_mu < need_mu:
                reasons.append(f"{cname}: takım gol beklentisi {team_mu:.2f} < {need_mu:.2f}")
            if opp_ga is not None and opp_ga < 0.95:
                reasons.append(f"{cname}: rakip maç başı yalnız {opp_ga:.2f} gol yiyor (katı savunma)")
            if not reasons and sharp and (team_mu is not None and team_mu >= need_mu) and (min_side is None or min_side >= 0.65):
                rehabilitated = True
                strengths.append(f"{cname} rehabilite: güçlü takım xG ({team_mu:.2f} ≥ {need_mu:.2f}) ve geçmiş uyumlu")

    # ------------------------------------------------------------------ 3. İlk Gol (İlk Gol Ev / İlk Gol Dep)
    elif family == "İlk gol":
        if "Yok" in cname or re.search(r"\d+\s*-\s*\d+", cname):
            pass  # "İlk Gol Yok" ve zaman aralığı ("İlk Gol 1-15") ev/dep yön kuralına girmez
        else:
            is_home_first = cname.endswith("Ev") or cname.endswith(" 1") or " Ev " in f" {cname} "
            my_mu = mu_h if is_home_first else mu_a
            opp_mu = mu_a if is_home_first else mu_h
            my_sc_out = h_sc_out if is_home_first else a_sc_out
            my_s1 = h_s1 if is_home_first else a_s1
            opp_s1 = a_s1 if is_home_first else h_s1
            if not sharp or lg_tier in ("other", "3"):
                reasons.append("İlk Gol yalnız 1. ve 2. kademe keskin liglerde güvenilir (diğer/alt ligde %45,8)")
            if min_mu is not None and min_mu >= 0.90:
                reasons.append(f"İlk Gol dengeli maç tuzağı: rakip xG {min_mu:.2f} ≥ 0.90 (21 Kas: dengeli maçta %44,0 yazı-tura)")
            if my_mu is not None and opp_mu is not None and (my_mu - opp_mu) < 1.05:
                reasons.append("İlk Gol için net xG üstünlüğü (≥1.05 fark) şart")
            if p_draw is not None and p_draw >= 0.25:
                reasons.append(f"İlk Gol beraberlik/0-0 riski yüksek (P(X)={p_draw:.2f} ≥ 0.25)")
            if my_sc_out:
                reasons.append("İlk Gol beklenen takımın 1. golcüsü eksik")
            if (my_s1 is not None and my_s1 < 0.55) or (opp_s1 is not None and opp_s1 > 0.38):
                reasons.append("İlk Gol: takımın ilk yarı gol bulma hızı düşük veya rakip erken gol atıyor")
            if not reasons and sharp and (min_mu is not None and min_mu < 0.90) and (my_mu is not None and my_mu >= 1.85):
                rehabilitated = True
                strengths.append("İlk Gol rehabilite: net asimetrik favori (rakip xG < 0.90) + üst/orta kademe keskin lig")

    # ------------------------------------------------------------------ 4. Çifte Şans ve Handikap
    elif family in ("Çifte şans", "Handikap"):
        if not sharp:
            reasons.append(f"{family}: keskin referans zorunlu")
        if cname == "ÇŞ 12":
            dr_risk = MR.draw_risk(p_draw, p_over25) if p_draw is not None else None
            if (dr_risk is not None and dr_risk >= 0.24) or (p_draw is not None and p_draw >= 0.24):
                reasons.append(f"ÇŞ 12 beraberlik tuzağı: beraberlik riski yüksek ({(dr_risk or p_draw):.2f} ≥ 0.24)")
            if mu_tot is not None and mu_tot < 2.75:
                reasons.append(f"ÇŞ 12 düşük toplam gol tuzağı: toplam xG {mu_tot:.2f} < 2.75 (0-0 / 1-1 riski)")
            if not reasons and sharp and (mu_tot is not None and mu_tot >= 2.75) and (p_draw is not None and p_draw < 0.24):
                rehabilitated = True
                strengths.append("ÇŞ 12 rehabilite: yüksek tempo (xG ≥ 2.75) ve düşük beraberlik riski (<%24)")
        elif cname in ("ÇŞ 1X", "ÇŞ 10", "ÇŞ X2", "ÇŞ 02", "Hnd(+1) 1", "Hnd(+2) 1", "Hnd(-1) 2", "Hnd(-2) 2"):
            backing_home = cname in ("ÇŞ 1X", "ÇŞ 10", "Hnd(+1) 1", "Hnd(+2) 1")
            my_gk = h_gk_out if backing_home else a_gk_out
            my_sc = h_sc_out if backing_home else a_sc_out
            if my_gk or my_sc:
                reasons.append(f"{cname}: desteklenen tarafın 1. kalecisi veya gol kralı eksik")
            if cname in ("ÇŞ X2", "ÇŞ 02", "Hnd(-1) 2"):
                # 21 Kas: p_draw < 0.25 veya mu_tot >= 2.8 iken Hnd(-1) 2 / ÇŞ X2 %42–%51'e çöktü
                # 22 Kas: engellenen ÇŞ X2 %45,2 (-16p), rehabilite edilen ÇŞ X2 6/8 (%75,0, +9,2p)!
                if p1 is not None and p1 >= 0.42:
                    reasons.append(f"{cname}: ev sahibi güçlü ({p1:.2f} ≥ 0.42), deplasman çifte şans %42,3'e düşüyor")
                if mu_tot is not None and mu_tot >= 2.80 and cname == "Hnd(-1) 2":
                    reasons.append(f"{cname}: yüksek gollü maçta ({mu_tot:.2f} ≥ 2.80) +1 handikap %51,0'da kaldı")
            if cname == "Hnd(-2) 2":
                # 22 Kas: mu_h >= 1.50 veya mu_tot >= 2.95 iken Hnd(-2) 2 (Dep +2) 4/9 (%44,4, -20,1p; River 3-1, Liverpool 4-0) çöktü!
                if mu_h is not None and mu_h >= 1.50:
                    reasons.append(f"Hnd(-2) 2 güçlü ev hücum tuzağı: ev xG {mu_h:.2f} ≥ 1.50 (22 Kas: 4/9 = %44,4, 2+ fark riski yüksek)")
                if mu_tot is not None and mu_tot >= 2.95:
                    reasons.append(f"Hnd(-2) 2 yüksek toplam gol tuzağı: toplam xG {mu_tot:.2f} ≥ 2.95")
            if cname in ("ÇŞ 1X", "ÇŞ 10"):
                # 22 Kas: rehabilite ÇŞ 1X 2/5 (%40,0) — güçlü deplasmana karşı ev çifte şans tuzağı
                if p2 is not None and p2 >= 0.36:
                    reasons.append(f"ÇŞ 1X: deplasman güçlü ({p2:.2f} ≥ 0.36), ev çifte şansı kırılgan")
                if mu_a is not None and mu_a >= 1.30:
                    reasons.append(f"ÇŞ 1X: deplasman gol beklentisi yüksek ({mu_a:.2f} ≥ 1.30)")
            if lg_tier in ("2", "other") and not direct and cname not in ("Hnd(-2) 2", "Hnd(+2) 1") and (min_side is None or min_side < 0.70):
                reasons.append(f"{cname}: 2. kademe/diğer ligde doğrudan borsa kotasyonu veya ≥%70 çift taraflı geçmiş şart")
            if not reasons and sharp and (direct or lg_tier == "1" or cname in ("Hnd(+1) 1", "Hnd(+2) 1", "Hnd(-2) 2")) and (min_side is None or min_side >= 0.68):
                rehabilitated = True
                strengths.append(f"{cname} rehabilite: keskin referans + sağlam savunma/geçmiş profili")
        elif cname.endswith((" 0", " X")):
            if not sharp:
                reasons.append(f"{cname}: handikap beraberliği için keskin referans şart")
        else:
            # Hnd(-1) 1, Hnd(+2) 2 vb. 2+ fark gerektiren handikaplar
            backing_home = "1" in cname.split()[-1]
            my_mu = mu_h if backing_home else mu_a
            opp_mu = mu_a if backing_home else mu_h
            if my_mu is None or opp_mu is None or (my_mu - opp_mu) < 1.35 or opp_mu > 0.75:
                reasons.append(f"{cname}: 2+ fark handikabı için xG farkı ≥ 1.35 ve rakip xG ≤ 0.75 şart")
            if (h_sc_out if backing_home else a_sc_out) or (h_gk_out if backing_home else a_gk_out):
                reasons.append(f"{cname}: favoride kilit kaleci/golcü eksik")
            if not reasons and sharp and (min_side is not None and min_side >= 0.68):
                rehabilitated = True
                strengths.append(f"{cname} rehabilite: baskın xG farkı (≥1.35) + çift taraflı geçmiş ≥%68")

    # ------------------------------------------------------------------ 5. İzinli Ailelerin İçindeki Gizli Tuzaklar
    elif family == "İlk yarı":
        if cname == "İY ÇŞ 12":
            # 22 Kas 428 maç: İY ÇŞ 12 genel 48/99 (%48,5, -14,4p); en ekstrem xG≥3.20 dilimi bile 8/15 (%53,3, -11,9p, ROI -%33,3)!
            # Keep the historical penalty, not an unconditional family veto.
            p_adj = max(0.0, p_adj - 0.10)
            diff_mu = abs(mu_h - mu_a) if (mu_h is not None and mu_a is not None) else None
            if (mu_tot is None or mu_tot < 3.20) or (diff_mu is None or diff_mu < 1.10):
                reasons.append("İY ÇŞ 12 gizli ilk-yarı beraberlik tuzağı (22 Kas: %48,5, -14,4p)")
        elif cname in ("İY ÇŞ X2", "İY ÇŞ 02", "İY ÇŞ 1X", "İY ÇŞ 10"):
            # 22-24 Kas: İY ÇŞ X2/1X karşı tarafın xG'si >= 1.50, simetrik çift-hücum (min_mu >= 1.42) veya steam >= 5.0p iken çöküyor
            opp_mu_1h = mu_h if cname in ("İY ÇŞ X2", "İY ÇŞ 02") else mu_a
            my_gk_1h = a_gk_out if cname in ("İY ÇŞ X2", "İY ÇŞ 02") else h_gk_out
            if opp_mu_1h is not None and opp_mu_1h >= 1.50:
                p_adj = max(0.0, p_adj - 0.04)
                reasons.append(f"{cname} güçlü rakip 1Y baskı tuzağı: rakip xG {opp_mu_1h:.2f} ≥ 1.50")
            if for_coupon and min_mu is not None and min_mu >= 1.42 and mu_h is not None and mu_a is not None and abs(mu_h - mu_a) <= 0.15:
                p_adj = max(0.0, p_adj - 0.04)
                reasons.append(f"{cname} simetrik çift taraflı hücum tuzağı: iki takım xG {mu_h:.2f}-{mu_a:.2f} (24 Kas: Sheff Utd-Southampton İY 0-1)")
            if steam_pp >= 5.0:
                reasons.append(f"{cname} sert steam volatilitesi ({steam_pp:.1f}p ≥ 5.0p)")
            if my_gk_1h:
                reasons.append(f"{cname}: desteklenen takımın 1. kalecisi eksik")
        elif cname in ("İY 1", "İY 2") and for_coupon:
            # 22 Kas 428 maç: İY 1/2 45 dk yarı sonucu 6/12 (%50,0, -12,2p, ROI -%24,7) — 0-0 devre riski yüksek
            diff_mu = abs(mu_h - mu_a) if (mu_h is not None and mu_a is not None) else None
            backing_home = cname == "İY 1"
            if not direct or diff_mu is None or diff_mu < 1.85:
                p_adj = max(0.0, p_adj - 0.06)
                reasons.append(f"{cname} 45 dk yarı sonucu yüksek varyans tuzağı (22 Kas: %50,0; doğrudan keskin + xG farkı ≥ 1.85 şart)")
            if steam_pp >= 4.5:
                reasons.append(f"{cname} steam volatilitesi ({steam_pp:.1f}p ≥ 4.5p)")
            if (h_sc_out if backing_home else a_sc_out) or (h_gk_out if backing_home else a_gk_out):
                reasons.append(f"{cname}: favoride kilit kaleci/golcü eksik")
        elif cname == "İY 1.5 Alt" and for_coupon:
            # 22 Kas 428 maç: mt<=2.65 & min_mu<1.00 & steam<5.0 dilimi 8/12 (%66,7 vs %68,5); dışarısı %56–%62'ye çöküyor!
            if min_mu is not None and min_mu >= 1.00:
                reasons.append(f"İY 1.5 Alt tuzağı (çift taraflı hücum): zayıf taraf xG {min_mu:.2f} ≥ 1.00")
            if mu_tot is not None and mu_tot > 2.65:
                reasons.append(f"İY 1.5 Alt tuzağı (yüksek toplam gol): toplam xG {mu_tot:.2f} > 2.65 (22 Kas: %56,0, -11,1p)")
            if steam_pp >= 5.0:
                p_adj = max(0.0, p_adj - 0.04)
                reasons.append(f"İY 1.5 Alt sert steam tuzağı ({steam_pp:.1f}p ≥ 5.0p; 22 Kas: Getafe İY 0-2, Huancayo İY 3-0)")
            if h_gk_out or a_gk_out:
                reasons.append("İY 1.5 Alt riskli: 1. kaleci eksik")
        elif cname == "İY 0.5 Üst":
            if mu_tot is not None and mu_tot < 2.50:
                reasons.append(f"İY 0.5 Üst düşük tempo tuzağı: toplam xG {mu_tot:.2f} < 2.50")
            if for_coupon and mu_h is not None and mu_a is not None and abs(mu_h - mu_a) <= 0.25 and (mu_tot is None or mu_tot < 2.95):
                p_adj = max(0.0, p_adj - 0.04)
                reasons.append(
                    f"İY 0.5 Üst dengeli taktik kilitlenme (0-0 devre) tuzağı: |ΔxG|={abs(mu_h-mu_a):.2f} ≤ 0.25 ve toplam xG {(mu_tot or 0.0):.2f} < 2.95 "
                    "(25 Kas: Pisa-Modena 0-0/1-1, Shakhtar-FB 0-0/0-1, Watford-Blackburn 0-0/0-1)"
                )
            if for_coupon and lg_tier == "3" and not sharp and (mu_tot is None or mu_tot < 2.75):
                p_adj = max(0.0, p_adj - 0.04)
                reasons.append(f"İY 0.5 Üst 3. lig düşük ilk-yarı temposu tuzağı: toplam xG {(mu_tot or 0.0):.2f} < 2.75 (25 Kas: Parceiro 0-0/0-2, Osaka 0-0/1-0)")
            if for_coupon and not sharp and min_mu is not None and min_mu < 0.95 and (mu_tot is None or mu_tot < 2.65):
                p_adj = max(0.0, p_adj - 0.03)
                reasons.append(f"İY 0.5 Üst tek taraflı düşük tempo tuzağı: zayıf taraf xG {min_mu:.2f} < 0.95, toplam {(mu_tot or 0.0):.2f} < 2.65")
            if steam_pp >= 6.0:
                p_adj = max(0.0, p_adj - 0.04)
                reasons.append(f"İY 0.5 Üst sert steam volatilitesi ({steam_pp:.1f}p ≥ 6.0p; 22 Kas: UD Llanera İY 0-0)")
            if h_sc_out and a_sc_out:
                reasons.append("İY 0.5 Üst riskli: iki takımın da golcüsü eksik")
        elif cname == "İY 1.5 Üst" and for_coupon:
            # 25 Kas gece otopsisi: Inter-Stuttgart (İY 0-0/MS 2-0, Stuttgart İY 1.5 Üst %27), Slavia-Villarreal (0-0/0-1), Brugge-Liverpool (0-1/0-3)
            if min_side is not None and min_side < 0.38:
                p_adj = max(0.0, p_adj - 0.05)
                reasons.append(f"İY 1.5 Üst yavaş başlayan takım tuzağı: takımlardan birinin İY 1.5 Üst geçmişi yalnız %{100*min_side:.0f} (<%38; 25 Kas: Stuttgart %27 -> İY 0-0)")
            if mu_tot is not None and mu_tot < 3.25:
                p_adj = max(0.0, p_adj - 0.04)
                reasons.append(f"İY 1.5 Üst düşük toplam xG tuzağı: toplam xG {mu_tot:.2f} < 3.25 (ilk 45 dk 2 gol için ≥3.25 xG şart)")
            if min_mu is not None and min_mu < 1.10 and (mu_tot is None or mu_tot < 3.60):
                reasons.append(f"İY 1.5 Üst tek taraflı ilk yarı tuzağı: zayıf taraf xG {min_mu:.2f} < 1.10")

    elif family == "İY karşılıklı gol":
        if cname == "İY KG Yok":
            # 22 Kas: mu_tot > 2.65 iken İY KG Yok 5/8 (%62,5 vs P %69,2, -6,7p; Aalesunds 1-1, Santander 2-1)
            if mu_tot is not None and mu_tot > 2.65:
                p_adj = max(0.0, p_adj - 0.05)
                reasons.append(f"İY KG Yok yüksek toplam gol tuzağı: toplam xG {mu_tot:.2f} > 2.65")
            if min_mu is not None and min_mu >= 1.05:
                reasons.append(f"İY KG Yok çift taraflı hücum tuzağı: zayıf taraf xG {min_mu:.2f} ≥ 1.05")
            if h_gk_out or a_gk_out:
                reasons.append("İY KG Yok riskli: 1. kaleci eksik")
        elif cname == "İY KG Var":
            if min_mu is not None and min_mu < 1.35:
                reasons.append(f"İY KG Var düşük ilk-yarı gol beklentisi tuzağı: zayıf taraf xG {min_mu:.2f} < 1.35")

    elif family == "İkinci yarı":
        if cname in ("2Y 1", "2Y 2") and for_coupon:
            # 22 Kas 428 maç: P>=65% 2Y 1 = 2/5 (%40,0, -27,9p; ör. Trabzonspor 1-0/1-0 — devreyi önde kapatan favori 2Y rölantiye alır)
            p_adj = max(0.0, p_adj - 0.06)
            reasons.append(f"{cname} 2. yarı oyun-durumu tuzağı (22 Kas P≥%65: 2/5 = %40,0 — 1Y önde olan favori 2Y skoru korur)")

    elif family == "2Y karşılıklı gol":
        if cname == "2Y KG Yok":
            # 24-25 Kas denetimi: keskin referanslı 2Y KG Yok 7/7 (%100), ancak orta büro (!sharp) + mu_tot >= 2.90 diliminde 0/6 (%0)!
            if for_coupon and not sharp and mu_tot is not None and mu_tot >= 2.90:
                p_adj = max(0.0, p_adj - 0.04)
                reasons.append(f"2Y KG Yok orta-büro yüksek tempo tuzağı: toplam xG {mu_tot:.2f} ≥ 2.90 (24 Kas: 0/6; keskin referans şart)")
            if for_coupon and steam_pp >= 6.0:
                p_adj = max(0.0, p_adj - 0.04)
                reasons.append(f"2Y KG Yok sert steam volatilite tuzağı ({steam_pp:.1f}p ≥ 6.0p; 25 Kas: Tokyo-Hiroshima İY 0-1 / MS 2-2)")
            if for_coupon and not sharp and min_mu is not None and min_mu >= 1.28 and mu_tot is not None and mu_tot >= 2.85:
                p_adj = max(0.0, p_adj - 0.04)
                reasons.append(f"2Y KG Yok çift taraflı yüksek 2. yarı gol baskısı: zayıf taraf xG {min_mu:.2f} ≥ 1.28, toplam {mu_tot:.2f} ≥ 2.85")
            if h_gk_out or a_gk_out:
                reasons.append("2Y KG Yok riskli: 1. kaleci eksik")

    elif family == "Kombine (A & B)":
        if cname == "İY KG Yok & 2Y KG Yok":
            # 22 Kas 427 maç: 19/26 (%73,1 vs P %63,0 = +10,0p) — kaleci sağlam ve toplam xG ≤ 2.65 iken çok güçlü!
            if mu_tot is not None and mu_tot > 2.65:
                reasons.append(f"İY KG Yok & 2Y KG Yok: toplam xG {mu_tot:.2f} > 2.65 (yüksek tempo riski)")
            if h_gk_out or a_gk_out:
                reasons.append("İY KG Yok & 2Y KG Yok: 1. kaleci eksik")
            if not reasons and sharp and (mu_tot is not None and mu_tot <= 2.65):
                rehabilitated = True
                strengths.append("İY KG Yok & 2Y KG Yok rehabilite: 22 Kas 19/26 (%73,1, +10p) + düşük tempo")

    elif family == "Yarı özel":
        if cname == "Ev En Az Bir Yarıyı Kazanır":
            # 21 Kas: 13/27 (%48.1 vs P %62.4, -14.3p) — ailenin içindeki gizli kayıp dilimi
            p_adj = max(0.0, p_adj - 0.06)
            if p_draw is not None and p_draw >= 0.23:
                reasons.append("Ev En Az Bir Yarıyı Kazanır beraberlik tuzağı (21 Kas: %48,1 tuttu, -14,3p)")
            if mu_h is None or mu_a is None or (mu_h - mu_a) < 1.10:
                reasons.append("Ev En Az Bir Yarıyı Kazanır gizli tuzak dilimi (21 Kas: %48,1 tuttu; net xG farkı ≥ 1.10 şart)")
            if h_sc_out or h_gk_out:
                reasons.append("Ev En Az Bir Yarıyı Kazanır: ev sahibinde kaleci/golcü eksik")
        elif cname == "Dep En Az Bir Yarıyı Kazanır":
            p_adj = max(0.0, p_adj - 0.05)
            if p_draw is not None and p_draw >= 0.23:
                reasons.append("Dep En Az Bir Yarıyı Kazanır beraberlik tuzağı (P(X) ≥ 0.23)")
            if mu_h is None or mu_a is None or (mu_a - mu_h) < 1.10:
                reasons.append("Dep En Az Bir Yarıyı Kazanır için net deplasman xG farkı ≥ 1.10 şart")
            if a_sc_out or a_gk_out:
                reasons.append("Dep En Az Bir Yarıyı Kazanır: deplasmanda kaleci/golcü eksik")
        elif cname == "DEĞİL(Ev İki Yarıda Gol)":
            # 22 Kas 428 maç: mu_h 1.50–1.60 dilimi 0/3 (%0,0, -70,7p), mu_h ≥ 1.60 dilimi 17/30 (%56,7) — eşik 1.45!
            if mu_h is not None and mu_h >= 1.45:
                p_adj = max(0.0, p_adj - 0.06)
                reasons.append(f"DEĞİL(Ev İki Yarıda Gol) güçlü ev hücum tuzağı: ev xG {mu_h:.2f} ≥ 1.45 (22 Kas: 1.50+ diliminde %51,5)")
            if h_gf is not None and h_gf >= 1.80:
                reasons.append(f"DEĞİL(Ev İki Yarıda Gol): ev sahibi maç başı {h_gf:.2f} gol atıyor")
            if a_gk_out:
                reasons.append("DEĞİL(Ev İki Yarıda Gol): deplasman 1. kalecisi eksik")
        elif cname == "DEĞİL(Dep İki Yarıda Gol)":
            if mu_a is not None and mu_a >= 1.45:
                p_adj = max(0.0, p_adj - 0.05)
                reasons.append(f"DEĞİL(Dep İki Yarıda Gol) güçlü deplasman hücum tuzağı: dep xG {mu_a:.2f} ≥ 1.45")
            if a_gf is not None and a_gf >= 1.75:
                reasons.append(f"DEĞİL(Dep İki Yarıda Gol): deplasman maç başı {a_gf:.2f} gol atıyor")
            if h_gk_out:
                reasons.append("DEĞİL(Dep İki Yarıda Gol): ev sahibi 1. kalecisi eksik")
        elif cname == "DEĞİL(Dep En Az Bir Yarıyı Kazanır)":
            # 22 Kas: mu_a >= 0.92 iken 5/9 (%55,6; Marsilya-Le Mans 2-3, Nashville 0-1) vs mu_a < 0.92 iken 4/5 (%80,0)
            if mu_a is not None and mu_a >= 0.92:
                p_adj = max(0.0, p_adj - 0.04)
                reasons.append(f"DEĞİL(Dep En Az Bir Yarıyı Kazanır) deplasman tehdit tuzağı: dep xG {mu_a:.2f} ≥ 0.92")
            if h_gk_out:
                reasons.append("DEĞİL(Dep En Az Bir Yarıyı Kazanır): ev sahibi 1. kalecisi eksik")
        elif cname == "DEĞİL(Ev En Az Bir Yarıyı Kazanır)":
            # 22 Kas: 3/5 (%60,0 vs P %64,7; Atalanta 4-4, Beveren 1-0) — ev xG >= 0.95 iken kırılgan
            if mu_h is not None and mu_h >= 0.95:
                p_adj = max(0.0, p_adj - 0.04)
                reasons.append(f"DEĞİL(Ev En Az Bir Yarıyı Kazanır) ev sahibi tehdit tuzağı: ev xG {mu_h:.2f} ≥ 0.95")
            if a_gk_out:
                reasons.append("DEĞİL(Ev En Az Bir Yarıyı Kazanır): deplasman 1. kalecisi eksik")
        elif cname == "DEĞİL(Ev Her İki Yarıyı Kazanır)" and for_coupon:
            # 24 Kas: Wolverhampton-Derby (xG 2.30-0.68 -> İY 1-0 / MS 3-0) — rakip hücumu kısırken (<=0.70) ağır ev favorisi iki yarıyı da alır
            if mu_h is not None and mu_a is not None and mu_h >= 2.25 and mu_a <= 0.70 and (mu_h - mu_a) >= 1.60:
                p_adj = max(0.0, p_adj - 0.04)
                reasons.append(f"DEĞİL(Ev Her İki Yarıyı Kazanır) ağır asimetri tuzağı: ev xG {mu_h:.2f} vs dep xG {mu_a:.2f} (24 Kas: Wolves 1-0/3-0)")
        elif cname in ("Ev İki Yarıda Gol", "Dep İki Yarıda Gol") and for_coupon:
            # 24 Kas: Dunfermline-Kelty Hearts (xG 3.36-0.52 -> İY 0-0 / MS 3-0) — iki devrede ayrı ayrı gol şartı orta büroda kırılgan
            if not sharp:
                p_adj = max(0.0, p_adj - 0.05)
                reasons.append(f"{cname}: her iki yarıda gol şartı için keskin referans zorunlu (24 Kas: Dunfermline İY 0-0 / MS 3-0)")

    elif family == "Alt/Üst":
        if cname == "1.5 Üst":
            if mu_tot is not None and mu_tot < 2.15:
                p_adj = max(0.0, p_adj - 0.04)
                reasons.append(f"1.5 Üst kısır maç (0-0 / 1-0) tuzağı: toplam xG {mu_tot:.2f} < 2.15 (25 Kas: Hollyhock 1-0, Bokelj 0-0)")
        elif cname == "2.5 Üst":
            if mu_tot is not None and mu_tot < 2.80:
                reasons.append(f"2.5 Üst düşük toplam xG tuzağı: {mu_tot:.2f} < 2.80")
            if min_mu is not None and min_mu < 0.85:
                reasons.append(f"2.5 Üst tek taraflı maç tuzağı: zayıf taraf xG {min_mu:.2f} < 0.85 (1-0 / 2-0 bitme riski)")
            if for_coupon and min_mu is not None and min_mu < 0.95 and mu_h is not None and mu_a is not None and abs(mu_h - mu_a) >= 1.80:
                p_adj = max(0.0, p_adj - 0.03)
                reasons.append(f"2.5 Üst aşırı tek-taraflı maç tuzağı: zayıf taraf xG {min_mu:.2f} < 0.95, fark ≥ 1.80 (24 Kas: Bratislava-Betis 0-2; MS & 1.5 Üst daha güvenli)")
            if h_sc_out and a_sc_out:
                reasons.append("2.5 Üst riskli: iki takımın da golcüsü eksik")
        elif cname == "3.5 Üst":
            # 20–25 Kas denetimi: 3.5 Üst 4/11 (%36,4 vs P %58,1 = -21,7p) — düşük xG veya tek taraflı maçlarda çöküyor
            if mu_tot is not None and mu_tot < 3.45:
                p_adj = max(0.0, p_adj - 0.05)
                reasons.append(f"3.5 Üst düşük toplam xG tuzağı: toplam xG {mu_tot:.2f} < 3.45 (4+ gol için ≥3.45 şart)")
            if min_mu is not None and min_mu < 1.05 and (mu_tot is None or mu_tot < 3.85):
                p_adj = max(0.0, p_adj - 0.04)
                reasons.append(f"3.5 Üst tek taraflı maç tuzağı: zayıf taraf xG {min_mu:.2f} < 1.05 (2-0 / 3-0 bitme riski)")
            if h_sc_out or a_sc_out:
                reasons.append("3.5 Üst riskli: takımlardan birinin 1. golcüsü eksik")
            if for_coupon and steam_pp >= 6.0:
                reasons.append(f"3.5 Üst sert steam volatilitesi ({steam_pp:.1f}p ≥ 6.0p)")
        elif cname == "3.5 Alt":
            # 21 Kas %69,7 (+6,8p), 22 Kas %66,7 (+1,8p DIR) — 3.10 dengeli tavan; tier 3 (Serie C vb.) iki taraf >=1.15 iken patlama riski
            if mu_tot is not None and mu_tot > 3.10:
                reasons.append(f"3.5 Alt yüksek gol beklentisi tuzağı: toplam xG {mu_tot:.2f} > 3.10")
            if for_coupon and lg_tier == "3" and min_mu is not None and min_mu >= 1.15:
                reasons.append(f"3.5 Alt alt/3. lig çift taraflı gol varyansı (zayıf taraf xG {min_mu:.2f} ≥ 1.15; 22 Kas: Sambenedettese 1-4, Picerno 4-2)")
            if for_coupon and steam_pp >= 6.5:
                reasons.append(f"3.5 Alt sert steam volatilitesi ({steam_pp:.1f}p ≥ 6.5p)")
            if h_gk_out or a_gk_out:
                reasons.append("3.5 Alt riskli: 1. kaleci eksik (4+ gol patlama riski)")
        elif cname == "4.5 Alt":
            if mu_tot is not None and mu_tot > 3.45:
                reasons.append(f"4.5 Alt yüksek gol beklentisi tuzağı: toplam xG {mu_tot:.2f} > 3.45 (22 Kas: Santander-Sociedad 3-2)")
            if for_coupon and steam_pp >= 6.5:
                reasons.append(f"4.5 Alt sert steam volatilitesi ({steam_pp:.1f}p ≥ 6.5p)")
            if h_gk_out or a_gk_out:
                reasons.append("4.5 Alt riskli: 1. kaleci eksik")
        elif cname == "2.5 Alt":
            if mu_tot is not None and mu_tot > 2.25:
                reasons.append(f"2.5 Alt gol beklentisi yüksek: toplam xG {mu_tot:.2f} > 2.25")
            if for_coupon and steam_pp >= 5.5:
                reasons.append(f"2.5 Alt sert steam volatilitesi ({steam_pp:.1f}p ≥ 5.5p)")
            if h_gk_out or a_gk_out:
                reasons.append("2.5 Alt riskli: 1. kaleci eksik")

    elif family == "Maç sonucu":
        if cname in ("MS 1", "MS 2"):
            backing_home = cname == "MS 1"
            dr_risk = MR.draw_risk(p_draw, p_over25) if p_draw is not None else None
            if (dr_risk is not None and dr_risk >= 0.26) or (p_draw is not None and p_draw >= 0.26):
                reasons.append(f"{cname} yüksek beraberlik riski ({(dr_risk or p_draw):.2f} ≥ 0.26)")
            if mu_tot is not None and mu_tot < 2.25 and max_mu is not None and min_mu is not None and (max_mu - min_mu) < 1.00:
                reasons.append(f"{cname} kısır maç 0-0/1-1 tuzağı (toplam xG {mu_tot:.2f} < 2.25, fark < 1.00)")
            if for_coupon and steam_pp >= 6.0:
                # 22 Kas 427 maç: no_steam MS 1/2 = 48/70 (%68,6) vs strong_steam>=6p = 7/16 (%43,8, -20,6p)!
                p_adj = max(0.0, p_adj - 0.08)
                reasons.append(f"{cname} sert steam volatilite tuzağı ({steam_pp:.1f}p ≥ 6.0p; 22 Kas: %43,8 vs steam yokken %68,6)")
            if (h_gk_out if backing_home else a_gk_out) or (h_sc_out if backing_home else a_sc_out):
                reasons.append(f"{cname}: favori takımda 1. kaleci veya gol kralı eksik")

    # Opsiyonel v8 bağlam sinyalleri (yalnız ctx içinde açıkça verilirse devreye girer; eski çağrıları etkilemez):
    # - dead_rubber: iki tarafın da hedefsiz olduğu maçlarda yüksek varyans / rotasyon riski
    # - referee_card_zscore >= 2.0: sert kartlı hakem kırmızı kart / penaltı varyansını artırır (Alt pazarlarında risk)
    # - directional sharp steam (tipsaudit n=7,348: yön-uyumlu +%19.2 ROI vs ters yön -%10.3 ROI)
    # - consensus_kl > 0.020: keskin borsalar arası şiddetli uyumsuzluk (adverse selection)
    dir_steam = parse_directional_steam(ctx, cname)
    if dir_steam is not None:
        if dir_steam <= -0.04:
            p_adj = max(0.0, p_adj - 0.05)
            reasons.append(f"{cname}: keskin piyasa bu tercihe TERS yönde hareket etti ({100*dir_steam:+.1f}p — adverse selection)")
        elif dir_steam >= 0.03:
            strengths.append(f"keskin steam destekli ({100*dir_steam:+.1f}p yön uyumlu)")

    cons_kl = _flt(_get(ctx, "consensus_kl"))
    kl_limit = 0.020 if for_coupon else 0.030
    if cons_kl is not None and cons_kl > kl_limit:
        p_adj = max(0.0, p_adj - 0.03)
        reasons.append(f"{cname}: keskin borsalar arası yüksek dağılım/uyumsuzluk (KL={cons_kl:.4f} > {kl_limit:.3f})")

    dead_rubber = bool(_get(ctx, "dead_rubber"))
    if for_coupon and dead_rubber and family in ("Maç sonucu", "Handikap", "Çifte şans", "Alt/Üst"):
        p_adj = max(0.0, p_adj - 0.03)
        reasons.append(f"{cname}: iki takım da hedefsiz (dead rubber — rotasyon/tempo oynaklığı yüksek)")

    ref_card_z = _flt(_get(ctx, "referee_card_zscore"))
    if for_coupon and ref_card_z is not None and ref_card_z >= 2.0 and ("Alt" in cname or cname == "KG Yok"):
        p_adj = max(0.0, p_adj - 0.025)
        reasons.append(f"{cname}: aşırı kartlı hakem (kart z-skoru {ref_card_z:+.2f} ≥ +2.00 — kırmızı/penaltı varyansı yüksek)")

    h_def_cluster = int(_get(ctx, "home_def_cluster_out") or th.get("def_core_out") or 0)
    a_def_cluster = int(_get(ctx, "away_def_cluster_out") or ta.get("def_core_out") or 0)
    h_mid_cluster = int(_get(ctx, "home_mid_cluster_out") or th.get("mid_core_out") or 0)
    a_mid_cluster = int(_get(ctx, "away_mid_cluster_out") or ta.get("mid_core_out") or 0)
    from quantfoot.settings import CLUSTER_PENALTY_LIVE

    c_pen, c_reasons = 0.0, []
    if for_coupon and (h_def_cluster >= 2 or a_def_cluster >= 2):
        max_dc = max(h_def_cluster, a_def_cluster)
        if "Alt" in cname or cname == "KG Yok":
            c_pen += 0.04
            c_reasons.append(f"{cname}: mevkisel savunma yığılması ({max_dc} savunmacı eksik — üstel gol yeme riski)")
        elif (h_def_cluster >= 2 and cname in ("MS 1", "ÇŞ 1X", "MS 1 & 1.5 Üst")) or (
            a_def_cluster >= 2 and cname in ("MS 2", "ÇŞ X2", "MS 2 & 1.5 Üst")
        ):
            c_pen += 0.035
            c_reasons.append(f"{cname}: desteklenen tarafta savunma yığılma eksiği ({max_dc} savunmacı eksik)")
    if for_coupon and (h_mid_cluster >= 2 or a_mid_cluster >= 2) and ("Alt" in cname or cname == "KG Yok"):
        c_pen += 0.025
        c_reasons.append(f"{cname}: orta saha kesici yığılma eksiği ({max(h_mid_cluster, a_mid_cluster)} orta saha eksik)")

    shadow_pen, shadow_reasons = 0.0, ()
    if CLUSTER_PENALTY_LIVE:
        p_adj = max(0.0, p_adj - c_pen)
        reasons.extend(c_reasons)
    elif c_reasons:
        shadow_pen, shadow_reasons = round(c_pen, 5), tuple(f"{r} (gölge, uygulanmadı)" for r in c_reasons)

    # Alt/genç/kadın liglerinde (tier 3) türetilmiş + yüksek-P (≥%70) aşırı iyimserlik koruması
    # (yetişkin liglerde bant kırpması coupon_rules.calibrate_p ile uygulanır, çift sayım yapılmaz).
    if for_coupon and not direct and float(p or 0.0) >= 0.70 and lg_tier == "3":
        p_adj = max(0.0, p_adj - 0.025)

    p_base = float(p or 0.0)
    final_p_adj = round(min(1.0, max(0.0, p_adj)), 5)
    return MarketDiagnosis(
        ok=not reasons,
        rehabilitated=rehabilitated and not reasons,
        name=cname,
        family=family,
        p_adj=final_p_adj,
        residual_adjustment=round(final_p_adj - p_base, 5),
        reasons=tuple(reasons),
        strengths=tuple(strengths),
        shadow_p_penalty=shadow_pen,
        shadow_reasons=shadow_reasons,
    )


def rank_macro_coherent_scores(
    ft_dist: Mapping[str, float] | None,
    f1x2: Sequence[float] | None = None,
    p_o25: float | None = None,
    p_btts: float | None = None,
    mu_home: float | None = None,
    mu_away: float | None = None,
    *,
    market_score_odds: Mapping[str, float] | None = None,
    ref_ah: Sequence[Any] | None = None,
    steam_1x2: Sequence[float] | None = None,
) -> list[tuple[str, float]]:
    """v5.6 6-Altın-Skor (1-0, 0-1, 2-0, 0-2, 2-1, 1-2) ve Gerçek Beraberlik (0-0, 1-1) Sıralama Motoru.

    Poisson dağılımında mu < 2.0 iken P(1) = mu*e^-mu her zaman en büyük terim olduğu için
    ham matris maçların %55-61'inde mekanik olarak '1-1' üretir (gerçekte 1-1 oranı %7.6–%10.3'tür,
    oysa 6 altın skor {1-0, 0-1, 2-0, 0-2, 2-1, 1-2} maçların %45–51'ini oluşturur).
    Bu motor:
      1. margin_tilt raking bozulmasını temiz Poisson tabanıyla (%50-%50) dengeler,
      2. Canlı Nesine MTID 777 skor oranları (`market_score_odds`) varsa marjı arındırıp %18 harmanlar,
      3. Keskin steam (`steam_1x2`) ve varsa Asya Handikabı (`ref_ah`) yönüyle skoru ince ayarlar,
      4. Maçı 1X2 taraf rejimine (Favori vs Gerçek Beraberlik) koşullandırır,
      5. Favori kazanma rejiminde 2-1/1-2 (KG + Üst), 1-0/0-1 (dengeli temiz galibiyet) ve
         2-0/0-2 (net favori temiz galibiyet) kümelerini ayrıştırır.
    """
    if not ft_dist:
        return []
    p1 = float(f1x2[0]) if f1x2 and len(f1x2) == 3 and f1x2[0] is not None else 0.34
    px = float(f1x2[1]) if f1x2 and len(f1x2) == 3 and f1x2[1] is not None else 0.32
    p2 = float(f1x2[2]) if f1x2 and len(f1x2) == 3 and f1x2[2] is not None else 0.34
    fav_side = 1 if p1 >= p2 else 2
    p_fav = max(p1, p2)
    gap_12 = abs(p1 - p2)

    mh = float(mu_home) if mu_home is not None else 1.30
    ma = float(mu_away) if mu_away is not None else 1.15
    mu_tot = mh + ma
    mu_fav = mh if fav_side == 1 else ma
    mu_dog = ma if fav_side == 1 else mh

    if p_o25 is None:
        p_o25 = 1.0 - math.exp(-mu_tot) * (1.0 + mu_tot + 0.5 * mu_tot * mu_tot)
    if p_btts is None:
        p_btts = (1.0 - math.exp(-mh)) * (1.0 - math.exp(-ma))

    # Canlı Nesine MTID 777 skor oranlarını marjsız piyasa olasılığına çevir
    mkt_sc_probs: dict[str, float] = {}
    if market_score_odds:
        valid_inv: dict[str, float] = {}
        for k_sc, raw_o in market_score_odds.items():
            ov = _flt(raw_o)
            if ov is not None and ov > 1.01:
                norm_k = str(k_sc).replace("Skor ", "").replace(":", "-").strip()
                valid_inv[norm_k] = 1.0 / ov
        if len(valid_inv) >= 8:
            tot_inv = sum(valid_inv.values())
            if tot_inv > 0:
                # Diğer kuyruk skorlar için ~%6 kütle ayırarak normalleştir
                mkt_sc_probs = {k: 0.94 * (v / tot_inv) for k, v in valid_inv.items()}

    # Keskin borsa steam yönü (Ev vs Dep)
    s_home = s_away = 0.0
    if steam_1x2 and len(steam_1x2) == 3:
        s_home = _flt(steam_1x2[0]) or 0.0
        s_away = _flt(steam_1x2[2]) or 0.0

    # Opsiyonel Asya Handikabı hattı (ör. [-0.75, [1.88, 1.98]])
    ah_line = None
    if ref_ah and len(ref_ah) >= 1:
        ah_line = _flt(ref_ah[0])

    is_draw_regime = (gap_12 <= 0.075 and px >= 0.275 and p_fav < 0.395) or (px >= p_fav - 0.02)
    is_very_low_xg = mu_tot <= 2.08 and min(mh, ma) < 0.99
    is_btts_win_cluster = (
        mu_dog >= 0.98
        and (p_fav < 0.65 or mu_dog >= 1.00)
        and p_btts >= 0.525
        and p_o25 >= 0.465
        and mu_tot >= 2.52
    )
    is_clean_win_cluster = p_fav >= 0.40 and not is_btts_win_cluster

    has_explicit_mu = mu_home is not None and mu_away is not None
    ph_base = [math.exp(-mh) * (mh ** i) / math.factorial(i) for i in range(10)]
    pa_base = [math.exp(-ma) * (ma ** j) / math.factorial(j) for j in range(10)]

    scored: list[tuple[float, float, str]] = []
    for sc, p_raw in ft_dist.items():
        parts = str(sc).replace(":", "-").split("-")
        if len(parts) != 2 or not parts[0].isdigit() or not parts[1].isdigit():
            continue
        h, a = int(parts[0]), int(parts[1])
        sc_norm = f"{h}-{a}"
        p_m = float(p_raw)
        p_pois = (ph_base[h] * pa_base[a]) if (has_explicit_mu and h < 10 and a < 10) else p_m
        p_eff = (0.50 * p_m + 0.50 * p_pois) if has_explicit_mu else p_m
        if sc_norm in mkt_sc_probs:
            p_eff = 0.82 * p_eff + 0.18 * mkt_sc_probs[sc_norm]
        side = 1 if h > a else (2 if a > h else 0)
        fav_g = h if fav_side == 1 else a
        dog_g = a if fav_side == 1 else h

        w = 1.0
        if side == 1 and abs(s_home) >= 0.03:
            w *= 1.0 + max(-0.08, min(0.08, s_home * 1.5))
        elif side == 2 and abs(s_away) >= 0.03:
            w *= 1.0 + max(-0.08, min(0.08, s_away * 1.5))
        if ah_line is not None and side == fav_side:
            margin_g = h - a
            if ah_line <= -1.0 and margin_g >= 2:
                w *= 1.08
            elif ah_line >= 1.0 and margin_g <= -2:
                w *= 1.08
        if side == 0:
            if is_draw_regime:
                w *= 1.22
                if is_very_low_xg and h == 0 and a == 0:
                    w *= 1.30
                elif not is_very_low_xg and h == 1 and a == 1:
                    w *= 1.18
            else:
                draw_penalty = max(0.42, 0.82 - 1.35 * max(0.0, p_fav - 0.37) - 0.80 * max(0.0, gap_12 - 0.06))
                w *= draw_penalty
                if h == 0 and a == 0 and is_very_low_xg and p_fav <= 0.46:
                    w *= 1.45
        elif side == fav_side:
            w *= 1.08 + 0.85 * max(0.0, p_fav - 0.36)
        else:
            w *= max(0.35, 0.85 - 1.40 * max(0.0, gap_12 - 0.05))

        if side == fav_side:
            if is_btts_win_cluster:
                if fav_g == 2 and dog_g == 1:
                    w *= 1.48
                elif fav_g == 1 and dog_g == 0:
                    w *= 0.78
                elif fav_g == 2 and dog_g == 0 and mu_dog >= 1.10:
                    w *= 0.88
            elif is_clean_win_cluster:
                if not (mu_fav >= 1.60 and (p_fav >= 0.54 or mu_fav >= 1.75)):
                    if fav_g == 1 and dog_g == 0:
                        w *= 1.34
                elif mu_fav < 3.05:
                    if fav_g == 2 and dog_g == 0:
                        w *= 1.32
                    elif fav_g == 1 and dog_g == 0:
                        w *= 0.90
                else:
                    if fav_g == 3 and dog_g in (0, 1):
                        w *= 1.28
                    elif fav_g == 2 and dog_g == 0:
                        w *= 1.15

        scored.append((p_eff * w, p_m, f"{h}-{a}"))

    if not scored:
        return []
    scored.sort(key=lambda x: (-x[0], -x[1]))
    return [(sc, p_m) for _, p_m, sc in scored]


def macro_coherent_top_score(
    ft_dist: Mapping[str, float] | None,
    f1x2: Sequence[float] | None = None,
    p_o25: float | None = None,
    p_btts: float | None = None,
    mu_home: float | None = None,
    mu_away: float | None = None,
    *,
    market_score_odds: Mapping[str, float] | None = None,
    ref_ah: Sequence[Any] | None = None,
    steam_1x2: Sequence[float] | None = None,
) -> tuple[str, float] | None:
    """Return the single #1 macro-coherent exact score (score_str, raw_prob)."""
    ranked = rank_macro_coherent_scores(
        ft_dist, f1x2=f1x2, p_o25=p_o25, p_btts=p_btts, mu_home=mu_home, mu_away=mu_away,
        market_score_odds=market_score_odds, ref_ah=ref_ah, steam_1x2=steam_1x2,
    )
    return ranked[0] if ranked else None
