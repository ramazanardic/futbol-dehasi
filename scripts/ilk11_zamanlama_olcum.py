#!/usr/bin/env python3
"""İlk 11 zamanlaması (ileri kayıt): ilk 11 açıklanınca motoru güncellemek kapanışa göre kazandırır mı?

Ölçüm betiği; canlı motoru ve defteri değiştirmez. Her hafta yeniden çalıştırılabilir (``haftalik-karne``).

Her maç için (``data/ileri_kayit/*/kadro.jsonl``, maç başına ilk kayıt):

- Kabul anı: ``ilk11_kabul_utc`` (ilk görülme ile başlama − 75 dk'dan erken olanı; canlı kuralla aynı).
- Erken fiyat ``p0``: kabul anından önceki son keskin fiyat (``fiyatlar.jsonl``; en fazla ``MAX_SHARP_AGE_H`` saat
  eski). Kapanış ``pc``: aynı kaynağın kabul anı ile başlama arasındaki son fiyatı. İkisi de power ile marjsız.
- Güncellenmiş tahmin ``p1``: ``p0`` + kayıtlı eksik düzenli oyuncular (``eksik_grup``) ile canlı kuralın kaydırması
  (``ilk11_guncelleme.shifted_fair``, ölçülmüş etkiler). İki takımın da en az 5 geçmiş ilk 11'i yoksa maç dışarıda.

Sorular (fark negatifse güncelleme iyi):

1. Kapanışa yaklaşma (CLV vekili, sonuç gerektirmez): ``KL(pc‖p1) − KL(pc‖p0)``.
2. Yön: güncelleme yönü (``p1 − p0``) kapanışın erken fiyattan gittiği yönle (``pc − p0``) uyuşuyor mu?
3. Sonuca göre log-loss: ``LL(p1) − LL(p0)``; karşılaştırma için ``LL(pc) − LL(p0)`` (kabulden kapanışa gelen
   bilginin tamamı).

MS (1X2) ve 2.5 Alt/Üst. %95 aralıklar maç kümeli bootstrap. Kadın futbolu dışarıda.

    python scripts/ilk11_zamanlama_olcum.py    # reports/ileri_kayit/ILK11_ZAMANLAMA.md ve .json
"""

from __future__ import annotations

import argparse
from collections import defaultdict
import datetime as dt
import json
import math
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from quantfoot.data.fixture_scope import excluded  # noqa: E402
from quantfoot.data.fixture_time import fixture_time  # noqa: E402
from quantfoot.evaluation.ileri_kayit import verified_results  # noqa: E402
from quantfoot.markets import kadro_haber as kh  # noqa: E402
from quantfoot.markets.ilk11_guncelleme import MIN_HISTORY, fair_from_odds, shifted_fair  # noqa: E402
from quantfoot.markets.selection_policy import MAX_SHARP_AGE_H  # noqa: E402

DEFTER = ROOT / "data" / "ileri_kayit"
OUT_MD = ROOT / "reports" / "ileri_kayit" / "ILK11_ZAMANLAMA.md"
OUT_JSON = ROOT / "reports" / "ileri_kayit" / "ilk11_zamanlama.json"
EPS = 1e-12
MS = ("1", "X", "2")


def _oku(root: Path, tur: str) -> list[dict]:
    rows = []
    for f in sorted(root.glob(f"*/{tur}.jsonl")):
        for line in f.read_text(encoding="utf-8").splitlines():
            if line.strip():
                try:
                    rows.append(json.loads(line))
                except json.JSONDecodeError:
                    continue
    return rows


def _gecerli(odds) -> bool:
    return isinstance(odds, (list, tuple)) and all(isinstance(o, (int, float)) and o > 1 for o in odds)


def eslestir(kadro: list[dict], fiyatlar: list[dict], effects: dict[str, float]) -> list[dict]:
    """Maç başına erken fiyat, kapanış ve güncellenmiş tahmin."""
    snaps: dict[str, list[tuple[dt.datetime, dict]]] = defaultdict(list)
    for r in fiyatlar:
        t = fixture_time(r.get("fetched_utc"))
        if t is not None and _gecerli(r.get("x12")) and len(r["x12"]) == 3:
            snaps[r.get("id")].append((t, r))
    ilk: dict[str, dict] = {}
    for k in kadro:
        kayit = fixture_time(k.get("kayit_utc"))
        if kayit is None or excluded(k) or excluded({"league": k.get("espn_lig")}):
            continue
        if k["id"] not in ilk or kayit < fixture_time(ilk[k["id"]]["kayit_utc"]):
            ilk[k["id"]] = k
    out = []
    for mid, k in ilk.items():
        cut, ko = fixture_time(k.get("ilk11_kabul_utc")), fixture_time(k.get("kickoff_utc"))
        gec = k.get("gecmis") or {}
        grp = k.get("eksik_grup") or {}
        if cut is None or ko is None or not cut < ko:
            continue
        if min(gec.get("ev", 0), gec.get("dep", 0)) < MIN_HISTORY or "ev" not in grp or "dep" not in grp:
            continue
        v = sorted(snaps.get(mid, []), key=lambda tr: tr[0])
        sonra = [(t, r) for t, r in v if cut <= t < ko]
        if not sonra:
            continue
        tc, rc = sonra[-1]
        once = [(t, r) for t, r in v if t < cut and r.get("kaynak") == rc.get("kaynak")
                and cut - t <= dt.timedelta(hours=MAX_SHARP_AGE_H)]
        if not once:
            continue
        t0, r0 = once[-1]
        ou0 = r0.get("ou25") if _gecerli(r0.get("ou25")) else None
        ouc = rc.get("ou25") if _gecerli(rc.get("ou25")) else None
        p0 = fair_from_odds(r0["x12"], ou0)
        pc = fair_from_odds(rc["x12"], ouc)
        p1 = shifted_fair(p0, grp["ev"], grp["dep"], effects)
        out.append({"id": mid, "kickoff_utc": k["kickoff_utc"], "lig": k.get("espn_lig"), "kaynak": rc.get("kaynak"),
                    "fiyat_once_utc": t0.isoformat(), "kapanis_utc": tc.isoformat(), "kabul_utc": cut.isoformat(),
                    "eksik": any(grp["ev"].values()) or any(grp["dep"].values()),
                    "p0": p0, "p1": p1, "pc": pc})
    return out


def _kl(p, q) -> float:
    return float(sum(pi * math.log(max(pi, EPS) / max(qi, EPS)) for pi, qi in zip(p, q)))


def _boot(d: list[float], reps: int = 2000, seed: int = 5) -> dict:
    a = np.asarray(d, float)
    if len(a) < 2:
        return {"n": int(len(a))}
    rng = np.random.default_rng(seed)
    m = a[rng.integers(0, len(a), size=(reps, len(a)))].mean(axis=1)
    return {"n": int(len(a)), "fark": float(a.mean()), "lo": float(np.quantile(m, 0.025)),
            "hi": float(np.quantile(m, 0.975))}


def _yon(x: np.ndarray, y: np.ndarray, reps: int = 2000, seed: int = 9) -> dict:
    """Korelasyon ve eğim (y = b·x; b = 1 güncelleme tam kapanış kadar, b < 1 fazla büyük), %95 bootstrap."""
    if len(x) < 10 or x.std() == 0 or y.std() == 0:
        return {"yon_korelasyonu": None, "egim": None}
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(x), size=(reps, len(x)))
    kor = np.array([np.corrcoef(x[i], y[i])[0, 1] for i in idx])
    egim = (x[idx] * y[idx]).sum(axis=1) / np.maximum((x[idx] ** 2).sum(axis=1), EPS)
    return {"yon_korelasyonu": float(np.corrcoef(x, y)[0, 1]), "kor_lo": float(np.nanquantile(kor, 0.025)),
            "kor_hi": float(np.nanquantile(kor, 0.975)), "egim": float((x * y).sum() / max((x * x).sum(), EPS)),
            "egim_lo": float(np.quantile(egim, 0.025)), "egim_hi": float(np.quantile(egim, 0.975))}


def olc(rows: list[dict], sonuclar: list[dict]) -> dict:
    res = verified_results(sonuclar, {r["id"]: r for r in rows})
    out: dict = {"mac": len(rows), "eksikli": sum(r["eksik"] for r in rows),
                 "sonuclanan": sum(r["id"] in res for r in rows), "pazarlar": {}}
    for paz in ("MS", "2.5"):
        kl, ll1, llc, x, y = [], [], [], [], []
        for r in rows:
            if paz == "MS":
                keys = MS
            else:
                if "U2.5" not in r["p0"] or "U2.5" not in r["pc"]:
                    continue
                keys = ("U2.5", "A2.5")
            p0 = [r["p0"][k] for k in keys]
            p1 = [r["p1"][k] for k in keys]
            pc = [r["pc"][k] for k in keys]
            if not r["eksik"] or max(abs(a - b) for a, b in zip(p0, p1)) < 1e-9:
                continue  # güncellemenin değiştirmediği maç farka sıfır katar; ayrıca sayılır
            kl.append(_kl(pc, p1) - _kl(pc, p0))
            x.append(p1[0] - p0[0])
            y.append(pc[0] - p0[0])
            s = res.get(r["id"])
            if s is not None:
                h, a = s["ft"]
                i = (0 if h > a else 1 if h == a else 2) if paz == "MS" else (0 if h + a > 2.5 else 1)
                ll1.append(math.log(max(p0[i], EPS)) - math.log(max(p1[i], EPS)))
                llc.append(math.log(max(p0[i], EPS)) - math.log(max(pc[i], EPS)))
        xs, ys = np.asarray(x), np.asarray(y)
        out["pazarlar"][paz] = {
            "kapanisa_yaklasma": _boot(kl), "log_loss_guncelleme": _boot(ll1), "log_loss_kapanis": _boot(llc),
            **_yon(xs, ys),
            "yon_isabeti": float((np.sign(xs) == np.sign(ys)).mean()) if len(xs) else None,
            "ort_abs_guncelleme": float(np.abs(xs).mean()) if len(xs) else None,
            "ort_abs_hareket": float(np.abs(ys).mean()) if len(ys) else None}
    return out


def _f(r: dict, k: float = 1.0) -> str:
    if "fark" not in r:
        return f"n={r['n']}"
    return f"{r['fark'] * k:+.5f} [{r['lo'] * k:+.5f}, {r['hi'] * k:+.5f}] (n={r['n']})"


def render(o: dict) -> str:
    L = ["# İlk 11 zamanlaması: kadroya göre güncelleme kapanışa göre kazandırıyor mu?", "",
         "Üreten: `python scripts/ilk11_zamanlama_olcum.py` (her pazartesi `haftalik-karne` ile yenilenir). Ölçüm "
         "amaçlıdır; canlı motor ve defter değişmez. Erken fiyat: ilk 11 kabul anından önceki son keskin fiyat; "
         "kapanış: aynı kaynağın başlamadan önceki son fiyatı; güncelleme: canlı kuralın eksik düzenli oyuncu "
         "kaydırması. Fark negatifse güncelleme iyi. Aralıklar %95, maç kümeli bootstrap.", "",
         f"Eşleşen maç: {o['mac']}; düzenli oyuncu eksiği olan: {o['eksikli']}; sonucu doğrulanan: "
         f"{o['sonuclanan']}.", "",
         "| Pazar | Kapanışa yaklaşma KL(pc‖p1) − KL(pc‖p0) | Log-loss güncelleme − erken | "
         "Log-loss kapanış − erken (başvuru) | Yön korelasyonu %95 | Eğim %95 | Yön isabeti | "
         "ort. abs güncelleme | ort. abs hareket |",
         "|---|---|---|---|---|---|---:|---:|---:|"]
    for paz, r in o["pazarlar"].items():
        kor = (f"{r['yon_korelasyonu']:+.3f} [{r['kor_lo']:+.3f}, {r['kor_hi']:+.3f}]"
               if r["yon_korelasyonu"] is not None else "—")
        eg = f"{r['egim']:+.2f} [{r['egim_lo']:+.2f}, {r['egim_hi']:+.2f}]" if r["egim"] is not None else "—"
        isa = f"{r['yon_isabeti']:.3f}" if r["yon_isabeti"] is not None else "—"
        ag = f"{r['ort_abs_guncelleme']:.4f}" if r["ort_abs_guncelleme"] is not None else "—"
        ah = f"{r['ort_abs_hareket']:.4f}" if r["ort_abs_hareket"] is not None else "—"
        L.append(f"| {paz} | {_f(r['kapanisa_yaklasma'])} | {_f(r['log_loss_guncelleme'])} | "
                 f"{_f(r['log_loss_kapanis'])} | {kor} | {eg} | {isa} | {ag} | {ah} |")
    L += ["", "Eğim: kapanış hareketinin güncellemeye oranı (y = b·x). b > 0 yön doğru; b = 1 güncellemenin büyüklüğü "
          "kapanışla uyumlu; b < 1 güncelleme kapanışın gittiğinden fazla. Ev sahibi (MS 1) ve 2.5 Üst olasılığı.",
          "", "Yorum kuralı: aralık sıfırı dışlamıyorsa güncellemenin kapanışa göre kazancı kanıtlanmış değildir. "
          "Örneklem küçükken (birkaç yüz maç) yalnız büyük etkiler görülebilir; ilk 11 eksik etkisi ise küçüktür.", ""]
    return "\n".join(L)


def main(argv: list[str] | None = None) -> int:
    for akis in (sys.stdout, sys.stderr):
        if akis is not None and hasattr(akis, "reconfigure"):
            try:
                akis.reconfigure(encoding="utf-8", errors="replace")
            except (OSError, ValueError):
                pass
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--defter", type=Path, default=DEFTER)
    args = ap.parse_args(argv)
    rows = eslestir(_oku(args.defter, "kadro"), _oku(args.defter, "fiyatlar"), kh.load_effects())
    o = olc(rows, _oku(args.defter, "sonuclar"))
    OUT_JSON.write_text(json.dumps(o, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    OUT_MD.write_text(render(o), encoding="utf-8")
    print(json.dumps(o, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
