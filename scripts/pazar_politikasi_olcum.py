#!/usr/bin/env python3
"""Pazar politikası: son 2 sezonda her pazar/kombinasyon için ileri-yürüyen (walk-forward) isabet ve kalibrasyon.

    python scripts/pazar_politikasi_olcum.py            # ölç + data/calibration/pazar_politikasi.json + rapor

Kaynak: ``reports/research/backtest_cache_bahis_aileleri.npz`` (``scripts/bahis_aileleri_kalibrasyon.py onbellek``):
üretim fiyatlama hattının her arşiv maçı için verdiği P (121 seçim) ve gerçekleşen sonuç. P piyasa oranından,
maç oynanmadan önce hesaplanır (geleceği görmez). Yalnız son 2 sezon (2024-07-01+) kullanılır (Ramazan, 29 Kas).

Ileri-yürüyen eşik seçimi (sızıntısız):
  * Seçim dönemi = 2024/25 sezonu (2024-07-01 .. 2025-06-30), doğrulama dönemi = 2025-07-01 .. son maç.
  * Her seçim için aday eşikler (banko 0,70/0,75/0,80/0,85; hedef 0,60/0,65/0,70/0,75/0,80/0,85) içinde,
    seçim döneminde n ≥ MIN_N ve gerçekleşme ≥ ort. P − AZAMI_EKSIK olan EN DÜŞÜK eşik seçilir.
    Yalnız bu dondurulmuş eşik doğrulanır; doğrulama verisinde yeni eşik aranmaz. Örnek yoksa mevcut kural korunur.
  * Ayrıca seçim döneminde kurulan izotonik kalibratörün doğrulama döneminde log-loss kazancı (%95 bootstrap GA)
    raporlanır; GA üst ucu < 0 değilse "yeniden kalibrasyon gerekmez" denir (P'ye dokunulmaz).
  * Lig kırılımı: o eşik diliminde n ≥ LIG_MIN_N ve (gerçekleşme − ort. P) ≤ −LIG_EKSIK olan ligler o pazar için kapatılır.
Korner çizgileri bu önbellekte yok; ``reports/research/korner_banko_2026-11-28.json`` (test 2024-07+) ve
28–29 Kas canlı sonuçlar (``tahminler/grokbottahmin/2026-11-29/pazar_isabet_28_29.md``) birlikte değerlendirilir.
"""

from __future__ import annotations

import datetime as dt
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

CACHE = ROOT / "reports" / "research" / "backtest_cache_bahis_aileleri.npz"
OUT_JSON = ROOT / "data" / "calibration" / "pazar_politikasi.json"
OUT_MD = ROOT / "reports" / "research" / "pazar_politikasi_2026-11-29.md"
OUT_RAW = ROOT / "reports" / "research" / "pazar_politikasi_2026-11-29.json"

START = "2024-07-01"
SPLIT = "2025-07-01"
MIN_N = 150
AZAMI_EKSIK = 0.02
LIG_MIN_N = 40
LIG_EKSIK = 0.07
BANKO_ESIK = (0.70, 0.75, 0.80, 0.85)
HEDEF_ESIK = (0.60, 0.65, 0.70, 0.75, 0.80, 0.85)
BANDS = (0.60, 0.65, 0.70, 0.75, 0.80)

# Ramazan (29 Kas, t277u): sistemden TAMAMEN kaldırıldı — ölçülür ama politika "kaldirildi".
KALDIRILAN = ("çifte şans", "0.5 Alt", "1.5 Alt")

def _derived(sel: list[str], P: np.ndarray, Y: np.ndarray, goals: np.ndarray) -> tuple[list[str], np.ndarray, np.ndarray]:
    ix = {s: i for i, s in enumerate(sel)}
    names, ps, ys = [], [], []

    def add(n, p, y):
        names.append(n)
        ps.append(p.astype(np.float32))
        ys.append(np.where((y == 0) | (y == 1), y, -1).astype(np.int8))

    for s in sel:
        add(s, P[:, ix[s]], Y[:, ix[s]])
    comp = {}
    for line in ("0.5", "1.5", "2.5", "3.5", "4.5", "5.5"):
        comp[f"{line} Alt"] = f"{line} Üst"
    for line in ("0.5", "1.5", "2.5"):
        comp[f"İY {line} Alt"] = f"İY {line} Üst"
        comp[f"Ev {line} Alt"] = f"Ev {line} Üst"
        comp[f"Dep {line} Alt"] = f"Dep {line} Üst"
    comp.update({"2Y 0.5 Alt": "2Y 0.5 Üst", "2Y 1.5 Alt": "2Y 1.5 Üst", "KG Yok": "KG Var", "2Y KG Yok": "2Y KG Var",
                 "İY KG Yok": "İY KG Var", "DEĞİL(Ev En Az Bir Yarıyı Kazanır)": "Ev En Az Bir Yarıyı Kazanır",
                 "DEĞİL(Dep En Az Bir Yarıyı Kazanır)": "Dep En Az Bir Yarıyı Kazanır"})
    for a, b in comp.items():
        if b in ix:
            add(a, 1 - P[:, ix[b]], 1 - Y[:, ix[b]])
    ft = goals[:, 2:4]
    score_ok = (np.isfinite(ft) & (ft >= 0) & (ft == np.floor(ft))).all(axis=1)
    tot = ft.sum(axis=1)
    # toplam gol aralıkları (Nesine'de 0-1/2-3/4-5/6+ var; 1-3 ve 2-4 bilgi amaçlı)
    for low, high in ((1, 3), (2, 4)):
        a, b = f"{low - 0.5} Üst", f"{high + 0.5} Üst"
        if a in ix and b in ix:
            pa, pb = P[:, ix[a]], P[:, ix[b]]
            valid = score_ok & np.isfinite(pa) & np.isfinite(pb) & (pa <= 1) & (pb >= 0) & (pa >= pb)
            add(f"{low}-{high} Gol", pa - pb, np.where(valid, (tot >= low) & (tot <= high), -1))
    return names, np.stack(ps, 1), np.stack(ys, 1)


def removed(name: str) -> bool:
    from quantfoot.coupons.pazar_politikasi import user_removed_reason
    return user_removed_reason(name) is not None


def banko_banned(name: str) -> str | None:
    from quantfoot.coupons.coupon_rules import hard_banned_reason, is_draw_leg
    if is_draw_leg(name):
        return "beraberlik bacağı yasak"
    return hard_banned_reason(name)


def valid_rows(p: np.ndarray, y: np.ndarray) -> np.ndarray:
    return np.isfinite(p) & (p >= 0) & (p <= 1) & ((y == 0) | (y == 1))


def band_stats(p: np.ndarray, y: np.ndarray, t: float) -> dict:
    m = valid_rows(p, y) & (p >= t - 1e-9)
    n = int(m.sum())
    if n == 0:
        return {"n": 0}
    hit = float(y[m].mean())
    mp = float(p[m].mean())
    se = float(np.sqrt(max(hit * (1 - hit), 1e-6) / n))
    return {"n": n, "isabet": round(hit, 4), "ort_p": round(mp, 4), "fark": round(hit - mp, 4), "se": round(se, 4)}


def ll(p, y):
    p = np.clip(p, 1e-6, 1 - 1e-6)
    return -(y * np.log(p) + (1 - y) * np.log(1 - p))


def recal_gain(p_tr, y_tr, p_te, y_te, rng) -> dict:
    from sklearn.isotonic import IsotonicRegression
    if len(p_tr) < 500 or len(p_te) < 500 or y_tr.min() == y_tr.max():
        return {}
    iso = IsotonicRegression(out_of_bounds="clip", y_min=1e-4, y_max=1 - 1e-4).fit(p_tr, y_tr)
    d = ll(iso.predict(p_te), y_te) - ll(p_te, y_te)
    idx = rng.integers(0, len(d), size=(300, len(d)))
    bs = d[idx].mean(1)
    lo, hi = np.percentile(bs, [2.5, 97.5])
    return {"ll_fark": round(float(d.mean()), 5), "ga": [round(float(lo), 5), round(float(hi), 5)],
            "anlamli": bool(hi < 0)}


def pick_threshold(p1, y1, p2, y2, cands) -> tuple[float | None, list[str], str]:
    """Choose on the first period alone, then verify the frozen threshold once."""
    why, failed = [], False
    for t in sorted(set(cands)):
        a = band_stats(p1, y1, t)
        if a["n"] < MIN_N:
            why.append(f"P≥{t:.2f}: seçim n {a['n']} < {MIN_N}")
            continue
        if a["fark"] < -AZAMI_EKSIK:
            why.append(f"P≥{t:.2f}: seçim farkı {a['fark']:+.3f}")
            failed = True
            continue
        b = band_stats(p2, y2, t)
        if b["n"] < MIN_N:
            why.append(f"P≥{t:.2f}: doğrulama n {b['n']} < {MIN_N}")
            return None, why, "az_ornek"
        if b["fark"] < -AZAMI_EKSIK:
            why.append(f"P≥{t:.2f}: doğrulama farkı {b['fark']:+.3f}")
            return None, why, "kotu"
        return t, why, "gecti"
    return None, why, ("kotu" if failed else "az_ornek")


def league_breakdown(p, y, div, t) -> tuple[list[dict], list[str]]:
    m = p >= t - 1e-9
    rows, closed = [], []
    for d in sorted(set(div[m])):
        mm = m & (div == d)
        n = int(mm.sum())
        if n < 15:
            continue
        hit, mp = float(y[mm].mean()), float(p[mm].mean())
        rows.append({"lig": d, "n": n, "isabet": round(hit, 3), "ort_p": round(mp, 3), "fark": round(hit - mp, 3)})
        if n >= LIG_MIN_N and hit - mp <= -LIG_EKSIK:
            closed.append(d)
    return rows, closed


def corner_policy() -> dict:
    """Arşiv testi (2024-07+) + 28–29 Kas canlı. Canlıda Alt çizgileri belirgin kötü: 10.5 Alt 11/25 (P %59,8),
    11.5 Alt 12/22 (P %69,0), 12.5 Alt 4/10 (P %74,5) → toplam 27/57 vs beklenen ≈38 (z ≈ −3)."""
    res = {}
    rep = ROOT / "reports" / "research" / "korner_banko_2026-11-28.json"
    test = {}
    try:
        raw = json.loads(rep.read_text(encoding="utf-8"))
        for r in raw.get("secim", raw.get("selections", [])) or []:
            if r.get("donem") == "test":
                test[r["secim"]] = r
    except (OSError, ValueError, KeyError, TypeError):
        pass
    canli = {"Korner 10.5 Alt": (11, 25, 0.598), "Korner 11.5 Alt": (12, 22, 0.690), "Korner 12.5 Alt": (4, 10, 0.745)}
    for line in ("6.5", "7.5", "8.5"):
        res[f"Korner {line} Üst"] = {"banko_min_p": 0.70, "hedef_min_p": 0.70, "karar": "tut (P≥%70)",
                                     "gerekce": "arşiv testi (2024-07+) P≥0,70'te kalibre (fark −0,5..−1,8 puan); canlıda kötü sinyal yok (7.5 Üst 3/3). P<0,70 ölçülmedi → hedef kuponda da P≥%70"}
    for line in ("10.5", "11.5", "12.5", "13.5"):
        n = f"Korner {line} Alt"
        res[n] = {"banko_min_p": None, "hedef_min_p": 0.80 if line in ("12.5", "13.5") else None,
                  "karar": "kaldır (banko)" if line in ("12.5", "13.5") else "kaldır",
                  "gerekce": ("arşivde kalibre görünse de 28–29 Kas canlıda Alt çizgileri tahminin 10–35 puan altında "
                              "(10.5/11.5/12.5 Alt birlikte 27/57, beklenen ≈38). Canlıda ≥50 sonuçlu bacakla "
                              "yeniden ölçülene kadar banko'dan çıkarıldı.")}
        if n in canli:
            w, t, p = canli[n]
            res[n]["canli"] = {"n": t, "tutan": w, "ort_p": p}
    res["Korner 10.5 Alt"]["gerekce"] += " Arşiv testinde de P≥0,70 diliminde −2,3 puan (n=765)."
    for line in ("9.5",):
        for side in ("Üst", "Alt"):
            res[f"Korner {line} {side}"] = {
                "banko_min_p": None,
                "hedef_min_p": None,
                "karar": "az örnek (kapalı)",
                "gerekce": "kalibrasyon aralığı dışında; arşivde ve canlıda yeterli örnek yok.",
            }
    return res


def read_existing_policy() -> dict:
    if not OUT_JSON.exists():
        return {}
    policy = json.loads(OUT_JSON.read_text(encoding="utf-8"))
    entries = policy.get("secimler")
    if not isinstance(entries, dict):
        raise ValueError("Mevcut pazar politikası okunamadı; üzerine yazılmadı.")
    return entries


def main() -> None:
    from quantfoot.markets.market_calibration import NESINE_TO_DIVISION  # noqa: F401  (lig eşlemesi üretimde)
    z = np.load(CACHE, allow_pickle=False)
    date = z["date"]
    keep = date >= START
    sel = [str(s) for s in z["sel"]]
    P, Y, goals, div, date = z["P"][keep], z["Y"][keep], z["goals"][keep], z["div"][keep], date[keep]
    s1 = date < SPLIT
    s2 = ~s1
    if s1.sum() < MIN_N or s2.sum() < MIN_N:
        raise ValueError(f"Politika yazılmadı: iki dönem de en az {MIN_N} maç gerektirir "
                         f"(seçim={s1.sum()}, doğrulama={s2.sum()}).")
    names, PP, YY = _derived(sel, P, Y, goals)
    previous = read_existing_policy()
    from quantfoot.coupons.coupon_rules import TEAM_OVER_MIN_P, team_over_allowed
    rng = np.random.default_rng(29)
    out, pol = [], {}
    for j, name in enumerate(names):
        p, y = PP[:, j].astype(float), YY[:, j].astype(float)
        ok = valid_rows(p, y)
        p, y, dv, a, b = p[ok], y[ok], div[ok], s1[ok], s2[ok]
        row = {"secim": name, "n": int(len(p)), "isabet": round(float(y.mean()), 4) if len(y) else None,
               "ort_p": round(float(p.mean()), 4) if len(p) else None,
               "dilim": {f"{t:.2f}": band_stats(p[b], y[b], t) for t in BANDS},
               "dilim_secim": {f"{t:.2f}": band_stats(p[a], y[a], t) for t in BANDS}}
        row["yeniden_kalibrasyon"] = recal_gain(p[a], y[a], p[b], y[b], rng)
        rm = removed(name)
        bb = banko_banned(name)
        target_cands = tuple(t for t in HEDEF_ESIK if not team_over_allowed(name) or t >= TEAM_OVER_MIN_P)
        tb, why_b, st_b = pick_threshold(p[a], y[a], p[b], y[b], BANKO_ESIK)
        th, why_h, st_h = pick_threshold(p[a], y[a], p[b], y[b], target_cands)
        lig_t = tb or th or 0.70
        lig_rows, closed = league_breakdown(p[a], y[a], dv[a], lig_t)
        extra = {}
        if name == "3.5 Alt":
            # Arşivde P≥0,70 kalibre (−0,3 puan) ama 28–29 Kas canlıda P≥0,70 diliminde 43/63 (%68,3, P %74,8).
            # Güvenlik payı: banko P≥0,75 (arşiv 2025-07+: n=2789, isabet %77,7), hedef P≥0,70; yalnız arşivde ölçülen
            # liglerde banko; P≥0,75 diliminde −3 puandan kötü ligler kapalı.
            tb, th = 0.75, 0.70
            lig_rows, closed = league_breakdown(p[a], y[a], dv[a], 0.75)
            closed = sorted({x["lig"] for x in lig_rows if x["n"] >= 150 and x["fark"] <= -0.03} | set(closed))
            measured = sorted({x["lig"] for x in lig_rows})
            if not lig_rows:
                previous_under = previous.get(name, {})
                closed = previous_under.get("kapali_ligler", [])
                measured = previous_under.get("olculen_ligler", [])
            extra = {"yalniz_olculen_lig": True, "olculen_ligler": measured,
                     "canli_28_29": {"n": 63, "tutan": 43, "ort_p": 0.748},
                     "esik_kaynagi": "önceden tanımlı güvenlik kuralı"}
        if rm:
            karar = "kaldırıldı (Ramazan)"
            tb = th = None
        elif extra:
            karar = "mevcut güvenlik kuralı"
        elif st_b == "az_ornek" and st_h == "az_ornek":
            karar = "az örnek (mevcut kural)"
        elif tb is None and th is None:
            karar = "kaldır"
        elif (tb or 0) > 0.70 or (th or 0) > 0.60 or "kotu" in (st_b + st_h):
            karar = "eşik"
        else:
            karar = "tut"
        prior = previous.get(name) or {}
        if not rm and not extra:
            if st_b == "az_ornek":
                tb = prior.get("banko_min_p", 0.70)
            if st_h == "az_ornek":
                th = prior.get("hedef_min_p", target_cands[0])
            if st_b == "az_ornek" or st_h == "az_ornek":
                closed = sorted(set(closed) | set(prior.get("kapali_ligler") or []))
                extra = {"esik_kaynagi": "yetersiz örnekte mevcut kural korundu"}
        row.update({"banko_min_p": tb, "hedef_min_p": th, "karar": karar, "banko_yasak": bb, "durum": [st_b, st_h],
                    "neden_banko": why_b, "neden_hedef": why_h, "ligler": lig_rows, "kapali_ligler": closed, **extra})
        out.append(row)
        if not rm and st_b == st_h == "az_ornek" and name != "3.5 Alt":
            if prior:
                pol[name] = prior
            continue  # yeni, doğrulanmış eşik yok
        pol[name] = {"banko_min_p": None if bb else tb, "hedef_min_p": th, "karar": karar, "kapali_ligler": closed, **extra}
        if bb:
            pol[name]["banko_yasak"] = bb
    # A partial historical cache cannot silently remove rules for absent markets.
    for name, entry in previous.items():
        if name not in names:
            pol.setdefault(name, entry)
    pol.update(corner_policy())
    last = max(date.tolist())
    policy = {
        "surum": 1,
        "uretim": dt.date.today().isoformat(),
        "kaynak": "scripts/pazar_politikasi_olcum.py (backtest_cache_bahis_aileleri.npz, son 2 sezon)",
        "pencere": [START, last],
        "olcut": {"secim_donemi": [START, (dt.date.fromisoformat(SPLIT) - dt.timedelta(days=1)).isoformat()],
                  "dogrulama_donemi": [SPLIT, last], "min_n": MIN_N,
                  "azami_eksik": AZAMI_EKSIK, "lig_min_n": LIG_MIN_N, "lig_eksik": LIG_EKSIK},
        "kaldirilan": ["Çifte şans (ÇŞ 1X/12/X2, İY ÇŞ, DEĞİL(MS x))", "0.5 Alt (maç, İY, 2Y, Ev/Dep, kombine parça)",
                       "1.5 Alt (maç, İY, 2Y, Ev/Dep, kombine parça)"],
        "bilinmeyen": "ölçülmeyen seçim: mevcut kurallar (banko P≥0,70, hedef P≥0,60) aynen",
        "secimler": pol,
    }
    OUT_JSON.write_text(json.dumps(policy, ensure_ascii=False, indent=1, allow_nan=False) + "\n", encoding="utf-8")
    OUT_RAW.write_text(json.dumps({"pencere": [START, last], "satirlar": out}, ensure_ascii=False, indent=1, allow_nan=False), encoding="utf-8")
    OUT_MD.write_text(to_md(out, pol, last, int(keep.sum())), encoding="utf-8")
    print(f"{len(out)} seçim ölçüldü ({int(keep.sum())} maç, {START}..{last}) -> {OUT_JSON}, {OUT_MD}")


def _pct(x):
    return "—" if x is None else f"%{100 * x:.0f}"


def to_md(rows, pol, last, n) -> str:
    L = [f"# Pazar politikası — son 2 sezon ileri-yürüyen ölçüm ({START} .. {last}, {n} maç)", "",
         f"Seçim dönemi: {START} ≤ tarih < {SPLIT}; doğrulama: {SPLIT}..{last}. "
         f"İlk dönemde n ≥ {MIN_N} ve gerçekleşme ≥ ort. P − {100 * AZAMI_EKSIK:.0f} puan koşulunu geçen "
         "en düşük eşik seçilir, ikinci dönemde yalnız bu eşik sınanır. Yetersiz örnekte mevcut kural korunur. "
         "Tablo doğrulama dönemi rakamlarıdır. Fark = gerçekleşen − tahmin (puan).", "",
         "| Seçim | P≥.60 n / isabet / fark | P≥.70 n / isabet / fark | P≥.75 n / isabet / fark | Banko eşik | Hedef eşik | Karar | Kapalı lig |",
         "|---|---|---|---|---|---|---|---|"]

    def cell(d):
        return "—" if not d or d.get("n", 0) == 0 else f"{d['n']} / %{100 * d['isabet']:.1f} / {100 * d['fark']:+.1f}"
    for r in rows:
        if r["secim"].startswith(("Skor", "İY Skor", "İY/MS", "Hnd", "Tek", "İY Tek", "Fark", "En Çok", "Ev En Çok", "Dep En Çok")):
            continue
        L.append(f"| {r['secim']} | {cell(r['dilim']['0.60'])} | {cell(r['dilim']['0.70'])} | {cell(r['dilim']['0.75'])} | "
                 f"{'yasak' if r['banko_yasak'] else _pct(r['banko_min_p'])} | {_pct(r['hedef_min_p'])} | {r['karar']} | "
                 f"{', '.join(r['kapali_ligler']) or '—'} |")
    L += ["", "## Korner (arşiv testi + 28–29 Kas canlı)", ""]
    for k, v in pol.items():
        if k.startswith("Korner"):
            L.append(f"- **{k}**: banko {_pct(v['banko_min_p'])}, hedef {_pct(v['hedef_min_p'])} — {v['karar']}. {v['gerekce']}")
    L += ["", "## Yeniden kalibrasyon (izotonik, 2024/25'te kurulup 2025-07+'da test)", "",
          "| Seçim | log-loss farkı | %95 GA | anlamlı |", "|---|---|---|---|"]
    for r in rows:
        g = r.get("yeniden_kalibrasyon") or {}
        if g and g["anlamli"]:
            L.append(f"| {r['secim']} | {g['ll_fark']:+.5f} | {g['ga'][0]:+.5f} .. {g['ga'][1]:+.5f} | evet |")
    L += ["", "Anlamlı kazanç gösterenlere P düzeltmesi bu PR'da UYGULANMADI (yalnız eşik/kapama); ayrı ölçüm gerekir.", ""]
    for r in rows:
        if r["secim"] == "3.5 Alt":
            L += ["## 3.5 Alt lig kırılımı (mevcut güvenlik eşiği, seçim dönemi)", "", "| Lig | n | isabet | ort. P | fark |", "|---|---|---|---|---|"]
            for x in sorted(r["ligler"], key=lambda x: x["fark"]):
                L.append(f"| {x['lig']} | {x['n']} | %{100 * x['isabet']:.1f} | %{100 * x['ort_p']:.1f} | {100 * x['fark']:+.1f} |")
            L += ["", "Seçim dönemi dilimleri: " + "; ".join(f"P≥{k}: {cell(v)}" for k, v in r["dilim_secim"].items()),
                  "", "Ayrı banko arşiv testi: " + ("; ".join(r["neden_banko"]) or "ilk aday geçti"), ""]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    main()
