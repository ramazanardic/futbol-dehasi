"""İki pazar karnesi sürümünü aynı maçlarda eşli karşılaştırır (birleştirme kuralı).

Kural (Ramazan, 17 Ara 2026): hiçbir pazar şans payını aşacak kadar kötüleşmez, toplam kazanç anlamlıdır.
Her pazar için maç maç log-loss farkı (B − A) alınır; standart hata aynı günün maçlarını birlikte sayar (gün
kümeli). Bir pazar fark − 2·SH > 0 ise "kötüleşti", fark + 2·SH < 0 ise "iyileşti" sayılır. Toplam: her maçta
bütün pazar gruplarının (MS, İY/MS, skorlar...) ve grubu olmayan tekil pazarların (KG Var, 2.5 Üst...) log-loss
farklarının toplamı; kazanç anlamlıysa toplam + 2·SH < 0.

Kullanım:
    python scripts/pazar_karnesi.py --tahmin-kaydet /tmp/a.npz     # eski sürüm
    python scripts/pazar_karnesi.py --tahmin-kaydet /tmp/b.npz     # yeni sürüm
    python scripts/karne_kiyas.py /tmp/a.npz /tmp/b.npz [--md rapor.md]
Çıkış kodu 0: kural geçti, 1: geçmedi.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

Z = 2.0
NOISE = 1e-9  # maç başına bundan küçük log-loss farkı (yeniden tartım artığı) sıfır sayılır


def load(path: Path) -> dict:
    with np.load(path, allow_pickle=False) as z:
        return {"P": z["P"].astype(float), "Y": z["Y"].astype(float), "gun": z["gun"].astype(str),
                "mac": z["mac"].astype(str), "names": [str(n) for n in z["names"]],
                "gruplar": json.loads(str(z["gruplar"]))}


def binary_ll(p: np.ndarray, y: np.ndarray) -> np.ndarray:
    p = np.clip(p, 1e-9, 1 - 1e-9)
    return -(y * np.log(p) + (1 - y) * np.log(1 - p))


def group_ll(P: np.ndarray, Y: np.ndarray) -> np.ndarray:
    P = P / P.sum(axis=1, keepdims=True)
    return -np.log(np.clip(P[np.arange(len(P)), Y.argmax(axis=1)], 1e-9, None))


def clustered_mean(d: np.ndarray, kume: np.ndarray) -> tuple[float, float]:
    """Ortalama ve küme (gün) dayanıklı standart hatası."""
    n = len(d)
    m = float(d.mean())
    _, inv = np.unique(kume, return_inverse=True)
    s = np.bincount(inv, weights=d - m)
    k = len(s)
    se = float(np.sqrt((s ** 2).sum() * k / max(k - 1, 1)) / n)
    return m, se


def verdict(m: float, se: float) -> str:
    if m - Z * se > 0:
        return "kötüleşti"
    if m + Z * se < 0:
        return "iyileşti"
    return "aynı"


def compare(a: dict, b: dict) -> dict:
    if a["names"] != b["names"]:
        raise SystemExit("iki dosyanın pazar listesi farklı")
    if len(a["mac"]) != len(b["mac"]) or (a["mac"] != b["mac"]).any() or not np.array_equal(a["Y"], b["Y"]):
        raise SystemExit("iki dosya aynı maçları aynı sırada içermiyor")
    col = {n: i for i, n in enumerate(a["names"])}
    gun = a["gun"]
    out: dict = {"mac": int(len(gun)), "pazarlar": {}, "gruplar": {}}
    grouped = {n for members in a["gruplar"].values() for n in members}
    total = np.zeros(len(gun))
    for n, i in col.items():
        d = binary_ll(b["P"][:, i], a["Y"][:, i]) - binary_ll(a["P"][:, i], a["Y"][:, i])
        d[np.abs(d) < NOISE] = 0.0  # yeniden tartılan pazarlarda 1e-12 düzeyi tartım artığı değişiklik sayılmaz
        if not d.any():
            continue
        if n not in grouped:  # grubu olmayan tekil pazar (KG Var, 2.5 Üst...) toplama kendi log-loss'uyla girer
            total += d
        m, se = clustered_mean(d, gun)
        out["pazarlar"][n] = {"fark": m, "sh": se, "karar": verdict(m, se)}
    for g, members in a["gruplar"].items():
        ix = [col[n] for n in members]
        d = group_ll(b["P"][:, ix], a["Y"][:, ix]) - group_ll(a["P"][:, ix], a["Y"][:, ix])
        d[np.abs(d) < NOISE] = 0.0
        total += d
        m, se = clustered_mean(d, gun)
        out["gruplar"][g] = {"fark": m, "sh": se, "karar": verdict(m, se)}
    m, se = clustered_mean(total, gun)
    out["toplam"] = {"fark": m, "sh": se, "karar": verdict(m, se)}
    bad = [n for n, r in {**out["pazarlar"], **out["gruplar"]}.items() if r["karar"] == "kötüleşti"]
    out["kotulesen"] = bad
    out["gecti"] = not bad and out["toplam"]["karar"] == "iyileşti"
    return out


def render(res: dict) -> str:
    def row(name: str, r: dict) -> str:
        return f"| {name} | {r['fark'] * 1e5:+.1f} | {r['sh'] * 1e5:.1f} | {r['karar']} |"

    t = res["toplam"]
    lines = [f"Eşli karşılaştırma, {res['mac']} maç. Fark: log-loss (yeni − eski) × 100.000; SH gün kümeli.", "",
             f"Kural: {'GEÇTİ' if res['gecti'] else 'GEÇMEDİ'}. Toplam {t['fark'] * 1e5:+.1f} ± {Z * t['sh'] * 1e5:.1f}; "
             f"anlamlı kötüleşen: {', '.join(res['kotulesen']) or 'yok'}.", "",
             "| Grup | Fark | SH | Karar |", "|---|---|---|---|"]
    lines += [row(g, r) for g, r in res["gruplar"].items()]
    changed = {n: r for n, r in res["pazarlar"].items() if r["karar"] != "aynı"}
    lines += ["", f"Anlamlı değişen pazarlar ({len(changed)} / {len(res['pazarlar'])} değişen):", "",
              "| Pazar | Fark | SH | Karar |", "|---|---|---|---|"]
    lines += [row(n, r) for n, r in sorted(changed.items(), key=lambda kv: kv[1]["fark"])]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("eski", type=Path)
    ap.add_argument("yeni", type=Path)
    ap.add_argument("--md", type=Path, default=None, help="tabloyu bu dosyaya da yaz")
    args = ap.parse_args(argv)
    res = compare(load(args.eski), load(args.yeni))
    text = render(res)
    print(text)
    if args.md:
        args.md.write_text(text, encoding="utf-8")
    return 0 if res["gecti"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
