#!/usr/bin/env python3
"""Zamanlama: motor maç öncesi son keskin fiyatla yeniden çalışsaydı Nesine pazarlarında olasılık kalitesi değişir miydi?

İleri kayıtta (``data/ileri_kayit``) pazar karnesinin C bölümü her maçın başlamadan önceki son Nesine satırındaki motor
olasılığını kullanır. Bu satır yalnız Nesine oranı değişince yazıldığından motorun girdisi olan keskin fiyat (borsa,
Pinnacle) kickoff'tan saatler önceye ait kalabiliyor; ``fiyatlar.jsonl`` ise daha yeni fiyatı tutuyor.

İki tahmin de aynı (bugünkü) kodla, maç başlamadan önce bilinen fiyatlarla üretilir; yalnız fiyatın zamanı farklıdır:

* erken: Nesine satırının yazıldığı anda ``fiyatlar.jsonl``'daki son keskin fiyat (satırın gördüğü fiyat),
* geç:   maç başlamadan önceki son keskin fiyat.

Ölçüt: Nesine'nin tüm seçeneklerini listelediği pazar ailelerinde aile içinde normalleştirilmiş log-loss (pazar
karnesi C ile aynı), maç kümeli %95 bootstrap. Ayrıca her iki tahmin Nesine marjsızına göre.

    python scripts/zamanlama_olcum.py      # reports/research/zamanlama.{json,md}
"""

from __future__ import annotations

import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
for p in (ROOT / "src", ROOT / "scripts"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import ileri_kayit as IKS  # noqa: E402
import pazar_karnesi as pk  # noqa: E402
from quantfoot.evaluation.ileri_kayit import Ledger, outcome, utc  # noqa: E402

OUT = ROOT / "reports" / "research" / "zamanlama"
YARI_ON = ("İY", "2Y ", "İki Yarıda ", "En Çok Gol")


def _motor(price: dict, lig: str | None, mac: tuple[str, str, str], keys) -> dict[str, float]:
    _k, yari, full = IKS._probs(price["x12"], price.get("ou25"), lig, mac)
    out = {}
    for k in keys:
        p = (yari if k.startswith(YARI_ON) else full).get(k)
        if p is not None and p > 0:
            out[k] = float(p)
    return out


def frame() -> tuple[pd.DataFrame, dict]:
    led = Ledger(ROOT / "data" / "ileri_kayit")
    nesine, sonuc, tah = led.read_canonical("nesine", "sonuclar", "tahminler")
    fiyat = led.read("fiyatlar")
    res = {r["id"]: r for r in sonuc if r.get("ft")}
    lig = {t["id"]: t.get("lig") for t in tah}
    taraf = {t["id"]: (str(t.get("home")), str(t.get("away"))) for t in tah}
    last: dict[str, dict] = {}
    for r in nesine:
        if not r.get("motor_p") or not r.get("oranlar") or utc(r["kayit_utc"]) >= utc(r["kickoff_utc"]):
            continue
        if r["id"] in res and (r["id"] not in last or utc(r["kayit_utc"]) > utc(last[r["id"]]["kayit_utc"])):
            last[r["id"]] = r
    by_id: dict[str, list[dict]] = {}
    for f in fiyat:
        if f.get("x12") and f.get("kickoff_utc") and utc(f["kayit_utc"]) < utc(f["kickoff_utc"]):
            by_id.setdefault(f["id"], []).append(f)
    rows, meta = [], {"mac": 0, "yeni_fiyatli": 0, "yas_erken_sa": [], "yas_gec_sa": []}
    for mid, r in last.items():
        fs = sorted(by_id.get(mid, []), key=lambda f: utc(f["kayit_utc"]))
        early = [f for f in fs if utc(f["kayit_utc"]) <= utc(r["kayit_utc"])]
        if not early:
            continue
        e, g = early[-1], fs[-1]
        if bool(e.get("ou25")) != bool(g.get("ou25")):
            g = e  # gol fiyatı kaybolmuş/eklenmiş: aileler değişmesin diye erken fiyatta kal
        ko = utc(r["kickoff_utc"])
        mac = (ko.astimezone(IKS.G.TSI).date().isoformat(), *taraf.get(mid, ("", "")))
        keys = list(r["oranlar"])
        try:
            pe = _motor(e, lig.get(mid), mac, keys)
            pg = pe if g is e else _motor(g, lig.get(mid), mac, keys)
        except ValueError:
            continue
        meta["mac"] += 1
        meta["yeni_fiyatli"] += int(g is not e)
        meta["yas_erken_sa"].append((ko - utc(e["fetched_utc"])).total_seconds() / 3600)
        meta["yas_gec_sa"].append((ko - utc(g["fetched_utc"])).total_seconds() / 3600)
        rr = res[mid]
        for k, o in r["oranlar"].items():
            y = outcome(k, rr.get("ft"), rr.get("ht"))
            if y is None or k not in pe or k not in pg or not float(o) > 1:
                continue
            rows.append({"id": mid, "pazar": k, "aile": pk.family(k), "pe": pe[k], "pg": pg[k], "oran": float(o),
                         "y": int(y), "yeni": g is not e})
    for k in ("yas_erken_sa", "yas_gec_sa"):
        meta[k] = [round(float(x), 2) for x in np.quantile(meta[k], [0.25, 0.5, 0.75, 0.9])]
    return pd.DataFrame(rows), meta


def compare(d: pd.DataFrame) -> dict:
    d = d.copy()
    d["imp"] = 1 / d.oran
    key = ["id", "aile"]
    agg = d.groupby(key).agg(imp_top=("imp", "sum"), pe_top=("pe", "sum"), pg_top=("pg", "sum"),
                             y_top=("y", "sum")).reset_index()
    d = d.merge(agg, on=key)
    d = d[(d.y_top == 1) & (d.imp_top > 0.98)]
    w = d[d.y == 1]
    le = -np.log(np.clip(w.pe / w.pe_top, 1e-9, None))
    lg = -np.log(np.clip(w.pg / w.pg_top, 1e-9, None))
    ln = -np.log(np.clip(w.imp / w.imp_top, 1e-9, None))
    out = {}
    for fam in ["hepsi", *sorted(w.aile.unique())]:
        s = np.ones(len(w), bool) if fam == "hepsi" else (w.aile == fam).to_numpy()
        if s.sum() < 30:
            continue
        ids = w.id.to_numpy()[s]
        row = {"n": int(s.sum()), "yeni_fiyatli": int(w.yeni.to_numpy()[s].sum()),
               "erken": round(float(le[s].mean()), 4), "gec": round(float(lg[s].mean()), 4),
               "nesine": round(float(ln[s].mean()), 4)}
        for lab, dd in (("gec_eksi_erken", lg[s] - le[s]), ("erken_eksi_nesine", le[s] - ln[s]),
                        ("gec_eksi_nesine", lg[s] - ln[s])):
            lo, hi = pk._boot_mean(dd.to_numpy(), ids)
            row[lab] = [round(float(dd.mean()), 5), round(lo, 5), round(hi, 5)]
        out[fam] = row
    return out


def render(meta: dict, tab: dict) -> str:
    def ci(v):
        return f"{v[0]:+.4f} [{v[1]:+.4f}, {v[2]:+.4f}]"

    L = ["# Zamanlama: Nesine satırındaki motor fiyatı ile maç öncesi son keskin fiyat", "",
         "Üreten: `scripts/zamanlama_olcum.py`. Log-loss (düşük iyi), aile içinde normalleştirilmiş; %95 aralık maç "
         "kümeli. İki tahmin de bugünkü kodla; yalnız girdi fiyatının zamanı farklı.", "",
         f"Maç: {meta['mac']}, satırdan sonra daha yeni keskin fiyatı olan: {meta['yeni_fiyatli']}. Fiyatın maç "
         f"başlangıcına göre yaşı (saat, çeyrekler 25/50/75/90): erken {meta['yas_erken_sa']}, geç {meta['yas_gec_sa']}.",
         "", "| Aile | n | yeni fiyatlı | erken | geç | Nesine | geç − erken %95 | erken − Nesine | geç − Nesine |",
         "|---|---:|---:|---:|---:|---:|---|---|---|"]
    for fam, r in tab.items():
        L.append(f"| {fam} | {r['n']} | {r['yeni_fiyatli']} | {r['erken']:.4f} | {r['gec']:.4f} | {r['nesine']:.4f} | "
                 f"{ci(r['gec_eksi_erken'])} | {ci(r['erken_eksi_nesine'])} | {ci(r['gec_eksi_nesine'])} |")
    return "\n".join(L) + "\n"


def main() -> int:
    d, meta = frame()
    tab = compare(d)
    OUT.with_suffix(".json").write_text(json.dumps({"meta": meta, "aileler": tab}, ensure_ascii=False, indent=1) + "\n",
                                        encoding="utf-8")
    OUT.with_suffix(".md").write_text(render(meta, tab), encoding="utf-8")
    print(render(meta, tab))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
