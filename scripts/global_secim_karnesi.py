#!/usr/bin/env python3
"""Global fiyat kuralının canlı karnesi: maç öncesi kaydedilen seçimler ve gerçek sonuçlar.

Kural ``quantfoot.markets.global_fiyat`` içinde (olasılık ≥ %55, en yüksek büro oranı ≥ 1,30 ve Pinnacle'ın
adil oranının üstünde). Seçimler ``scripts/ileri_kayit.py`` her saat maç başlamadan
``data/ileri_kayit/<AY>/global_secim.jsonl`` dosyasına yazar (yalnız ekleme). Bu betik o kaydı sonuçlarla
(``sonuclar.jsonl``) birleştirir: isabet, ortalama oran, 1 birim sabit bahisle getiri ve önümüzdeki 24 saatin listesi.
Çıktı: ``reports/ileri_kayit/GLOBAL_SECIM.md`` ve ``global_secim.json``. Olasılık ya da tahmin değiştirmez.

    python scripts/global_secim_karnesi.py
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import math
from pathlib import Path
import sys
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from quantfoot.evaluation import ileri_kayit as IK  # noqa: E402
from quantfoot.markets import global_fiyat as GF  # noqa: E402

OUT_MD = ROOT / "reports" / "ileri_kayit" / "GLOBAL_SECIM.md"
OUT_JSON = ROOT / "reports" / "ileri_kayit" / "global_secim.json"
ARSIV = {"secim": 4414, "isabet": 0.641, "oran": 1.62, "getiri": 0.031, "aralik": 0.023}


def ozet(rows: list[dict[str, Any]]) -> dict[str, Any]:
    n = len(rows)
    if not n:
        return {"secim": 0}
    g = [r["oran"] - 1 if r["tuttu"] else -1.0 for r in rows]
    ort = sum(g) / n
    se = math.sqrt(sum((x - ort) ** 2 for x in g) / (n - 1) / n) if n > 1 else 0.0
    return {"secim": n, "tuttu": sum(r["tuttu"] for r in rows), "isabet": round(sum(r["tuttu"] for r in rows) / n, 4),
            "oran": round(sum(r["oran"] for r in rows) / n, 3), "getiri": round(ort, 4), "aralik": round(1.96 * se, 4),
            "kar_birim": round(sum(g), 2)}


def run(ledger: IK.Ledger, now: dt.datetime) -> dict[str, Any]:
    secimler, sonuclar = ledger.read_canonical("global_secim", "sonuclar")
    ft = {r["id"]: r.get("ft") for r in sonuclar}
    ilk: dict[tuple, dict] = {}
    for r in secimler:  # aynı maç ve seçim için ilk (en erken) kayıt sayılır
        if IK.utc(r["kayit_utc"]) < IK.utc(r["kickoff_utc"]):
            ilk.setdefault((r["id"], r["secim"]), r)
    biten, bekleyen = [], []
    for r in ilk.values():
        y = GF.sonuc(r["secim"], ft.get(r["id"]))
        if y is not None:
            biten.append({**r, "tuttu": y})
        elif IK.utc(r["kickoff_utc"]) > now - dt.timedelta(hours=3):
            bekleyen.append(r)
    pazar = {}
    for ad in ("MS", "2.5"):
        pazar[ad] = ozet([r for r in biten if r["secim"].startswith(ad)])
    yakin = sorted((r for r in bekleyen if now < IK.utc(r["kickoff_utc"]) <= now + dt.timedelta(hours=24)),
                   key=lambda r: (r["kickoff_utc"], -r["adil_p"]))
    return {"uretim_utc": IK.iso(now), "kural": {"min_olasilik": GF.MIN_OLASILIK, "taban_oran": GF.TABAN_ORAN},
            "toplam": ozet(biten), "pazar": pazar, "sonuc_bekleyen": len(bekleyen), "yakin": yakin,
            "son": sorted(biten, key=lambda r: r["kickoff_utc"])[-15:], "arsiv": ARSIV}


def _y(x: float) -> str:
    return f"%{100 * x:.1f}".replace(".", ",")


def _g(x: float) -> str:
    return f"{100 * x:+.1f}%".replace(".", ",")


def _o(x: float) -> str:
    return f"{x:.2f}".replace(".", ",")


def _b(x: float) -> str:
    return f"{100 * x:.1f}".replace(".", ",")


def _tsi(iso: str) -> str:
    return IK.utc(iso).astimezone(IK.TSI).strftime("%d.%m %H:%M")


def write_md(o: dict[str, Any]) -> str:
    t, a = o["toplam"], o["arsiv"]
    L = ["# Global fiyat kuralı: canlı karne", "",
         f"Güncelleme: {_tsi(o['uretim_utc'])} (TSİ). Kural: tutma ihtimali en az %55, piyasadaki en yüksek oran en az "
         "1,30 ve Pinnacle'ın adil oranının üstünde. Seçim maç başlamadan kaydedilir, sonradan değişmez. "
         "Getiri her seçime 1 birim yatırılmış gibi hesaplanır. Nesine'ye taşınmaz (Nesine adil oranın ~%80'ini öder).", "",
         "## Sonuç", ""]
    if not t["secim"]:
        L.append("- Henüz sonuçlanmış seçim yok.")
    else:
        L.append(f"- {t['secim']} seçim sonuçlandı, {t['tuttu']} tuttu ({_y(t['isabet'])}). Ortalama oran {_o(t['oran'])}. "
                 f"Getiri {_g(t['getiri'])} (± {_b(t['aralik'])} puan), toplam {_o(t['kar_birim'])} birim.")
        for ad, s in o["pazar"].items():
            if s["secim"]:
                L.append(f"- {ad}: {s['secim']} seçim, isabet {_y(s['isabet'])}, oran {_o(s['oran'])}, getiri {_g(s['getiri'])}.")
        if t["secim"] < 300:
            L.append("- Örnek küçük: birkaç yüz seçim olmadan getiri şanstan ayrılmaz.")
    L.append(f"- Arşiv beklentisi: {a['secim']} seçim, isabet {_y(a['isabet'])}, oran {_o(a['oran'])}, getiri "
             f"{_g(a['getiri'])} (± {_b(a['aralik'])} puan).")
    L.append(f"- Sonucu beklenen seçim: {o['sonuc_bekleyen']}.")
    L += ["", "## Önümüzdeki 24 saat", ""]
    if not o["yakin"]:
        L.append("- Şu an kayıtlı seçim yok. Fiyatlar maçtan en çok 45 dakika önce alınır, liste yalnız yaklaşan maçları gösterir.")
    for r in o["yakin"]:
        L.append(f"- {_tsi(r['kickoff_utc'])} {r.get('home')} - {r.get('away')}: {r['secim']}, en yüksek oran "
                 f"{_o(r['oran'])} ({r.get('buro')}), Pinnacle {_o(r['pinnacle_oran'])}, ihtimal {_y(r['adil_p'])}")
    if o["son"]:
        L += ["", "## Son sonuçlananlar", ""]
        for r in reversed(o["son"]):
            L.append(f"- {_tsi(r['kickoff_utc'])} {r.get('home')} - {r.get('away')}: {r['secim']} {_o(r['oran'])}, "
                     f"{'tuttu' if r['tuttu'] else 'tutmadı'}")
    L.append("")
    return "\n".join(L)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--defter", type=Path, default=ROOT / "data" / "ileri_kayit")
    a = ap.parse_args(argv)
    o = run(IK.Ledger(a.defter), dt.datetime.now(dt.timezone.utc))
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(o, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    OUT_MD.write_text(write_md(o), encoding="utf-8")
    print(f"{OUT_MD.relative_to(ROOT)}: {o['toplam']['secim']} sonuçlanmış, {len(o['yakin'])} yakın seçim")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
