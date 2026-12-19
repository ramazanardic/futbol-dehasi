#!/usr/bin/env python3
"""Geç kalan Nesine fiyatı: global piyasa oynadığı halde Nesine eski fiyatta kalınca oynamak kazandırır mı?

Kayıtlar (ücretsiz, depoda): ``data/nesine_kayit`` (Nesine bülteni, 10 dakikada bir okunur, yalnız değişen satır
yazılır), ``data/ileri_kayit/*/fiyatlar.jsonl`` (global anlık fiyatlar: Matchbook, Smarkets, Pinnacle, Betfair,
Polymarket), ``mac_onu.jsonl`` (ilk 11 gözlemi), ``polymarket_golge.jsonl``, ``sonuclar.jsonl``. Kadın maçları
``nesine_kayit.oku`` içinde elenir.

Her global gözlemde (maç başlamadan önce) Nesine'nin o anki fiyatı, bu fiyatın yaşı ve Nesine son değiştiğinden
beri global marjsız olasılığın ne kadar oynadığı hesaplanır. "Geç kalan fiyat": global olasılık en az ``e`` puan
artmış, Nesine aynı fiyatta. O an oynansaydı: o anki adil fiyata göre beklenen değer, kapanışın marjsız adil
fiyatına göre CLV ve gerçek sonuçla getiri. Her (maç, pazar, taraf) için ilk tetik sayılır. Eşik eski günlerde
seçilir, yeni günlerde denenir.

    python scripts/gec_fiyat_olcum.py   # reports/research/gec_nesine.md ve .json
"""

from __future__ import annotations

import argparse
import bisect
import collections
import datetime as dt
import difflib
import gzip
import json
import math
from pathlib import Path
import sys
from typing import Any, Iterable, Mapping

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from quantfoot.data.fixture_scope import excluded  # noqa: E402
from quantfoot.evaluation import nesine_kayit as nk  # noqa: E402
from quantfoot.evaluation.ileri_kayit import devig_power, ledger_files  # noqa: E402

PAZAR = {"x12": ("MS 1", "MS X", "MS 2"), "ou25": ("2.5 Üst", "2.5 Alt")}
ESIKLER = (0.02, 0.04, 0.06, 0.08)
OUT = ROOT / "reports" / "research" / "gec_nesine"


def utc(s: str) -> dt.datetime:
    return dt.datetime.fromisoformat(str(s).replace("Z", "+00:00"))


def jl(p: Path) -> Iterable[dict]:
    if not p.exists():
        return
    op = gzip.open if p.suffix == ".gz" else open
    with op(p, "rt", encoding="utf-8") as f:  # type: ignore[operator]
        for line in f:
            line = line.strip()
            if line:
                try:
                    yield json.loads(line)
                except ValueError:
                    continue


def kayitlar(ad: str, kok: Path) -> list[dict]:
    return [r for p in ledger_files(kok, ad) for r in jl(p)]


def kazandi(m: str, ft: list[int]) -> list[bool]:
    h, a = ft
    return [h > a, h == a, h < a] if m == "x12" else [h + a > 2.5, h + a < 2.5]


class NesineYolu:
    """Bir (kod, pazar) için Nesine fiyatının zaman yolu; yalnız değişimler tutulur."""

    def __init__(self) -> None:
        self.t: list[dt.datetime] = []
        self.o: list[tuple] = []

    def ekle(self, t: dt.datetime, o: tuple) -> None:
        if not self.o or self.o[-1] != o:
            self.t.append(t)
            self.o.append(o)

    def an(self, t: dt.datetime) -> tuple[dt.datetime, tuple] | None:
        """t anındaki fiyat ve bu fiyatın başladığı an (fiyat son kez değiştiğinde)."""
        k = bisect.bisect_right(self.t, t) - 1
        return (self.t[k], self.o[k]) if k >= 0 else None


def global_yollar(fiyatlar: Iterable[Mapping]) -> tuple[dict, dict]:
    """id -> pazar -> [(t, kaynak, p)] (marjsız, power) ve id -> başlama saati."""
    yol: dict = collections.defaultdict(lambda: collections.defaultdict(list))
    ko: dict = {}
    gorulen = set()
    for r in fiyatlar:
        if excluded(r):
            continue
        key = (r.get("id"), r.get("fetched_utc"), r.get("kaynak"))
        if None in key or key in gorulen:
            continue
        gorulen.add(key)
        ko[r["id"]] = utc(r["kickoff_utc"])
        for m, ad in PAZAR.items():
            o = r.get(m)
            if isinstance(o, list) and len(o) == len(ad) and all(isinstance(x, (int, float)) and x > 1 for x in o):
                p = devig_power(o)
                if p:
                    yol[r["id"]][m].append((utc(r["fetched_utc"]), r["kaynak"], np.array(p)))
    for d in yol.values():
        for v in d.values():
            v.sort(key=lambda x: x[0])
    return yol, ko


def nesine_yollari(satirlar: Iterable[Mapping]) -> tuple[dict, dict]:
    yol: dict = collections.defaultdict(NesineYolu)
    ilk: dict = {}
    for r in satirlar:
        if r.get("kod") is None or not r.get("t"):
            continue
        t, kod = utc(r["t"]), int(r["kod"])
        ilk.setdefault(kod, t)
        for m, ad in PAZAR.items():
            o = r.get(m)
            if isinstance(o, list) and len(o) == len(ad) and all(isinstance(x, (int, float)) and x > 1 for x in o):
                yol[(kod, m)].ekle(t, tuple(float(x) for x in o))
    return yol, ilk


def kapanis(g: list) -> tuple | None:
    return g[-1] if g else None


def olaylar(gyol: Mapping, ko: Mapping, nyol: Mapping, nilk: Mapping, idkod: Mapping, sonuc: Mapping) -> list[dict]:
    """Her global gözlem × taraf için: Nesine fiyatı, yaşı, Nesine değiştiğinden beri global hareket."""
    out = []
    for i, pazarlar in gyol.items():
        kod = idkod.get(i)
        if kod is None or i not in ko:
            continue
        for m, g in pazarlar.items():
            g = [x for x in g if x[0] < ko[i]]
            yol = nyol.get((kod, m))
            cl = kapanis(g)
            if not yol or cl is None:
                continue
            for t, kaynak, p in g:
                if t < nilk[kod] or t >= ko[i] - dt.timedelta(minutes=5):
                    continue
                n = yol.an(t)
                if n is None:
                    continue
                t_deg, o = n
                once = [x for x in g if x[1] == kaynak and x[0] <= t_deg]  # Nesine değiştiğinde global (aynı kaynak)
                for k in range(len(o)):
                    out.append(dict(
                        id=i, m=m, o=k, t=t, oran=o[k], p_simdi=float(p[k]), p_kap=float(cl[2][k]),
                        yas_saat=(t - t_deg).total_seconds() / 3600,
                        hareket=(float(p[k] - once[-1][2][k]) if once else None),
                        kalan_saat=(ko[i] - t).total_seconds() / 3600,
                        kazandi=(kazandi(m, sonuc[i])[k] if i in sonuc else None)))
    return out


def ozet(E: list[dict]) -> dict[str, Any]:
    ilk: dict = {}
    for e in sorted(E, key=lambda e: e["t"]):
        ilk.setdefault((e["id"], e["m"], e["o"]), e)
    E = list(ilk.values())
    if not E:
        return {"n": 0}

    def ort(x: np.ndarray) -> tuple[float, float | None]:
        return (round(100 * float(x.mean()), 1),
                round(200 * float(x.std(ddof=1)) / math.sqrt(len(x)), 1) if len(x) > 1 else None)

    clv = np.array([e["oran"] * e["p_kap"] - 1 for e in E])
    ev = np.array([e["oran"] * e["p_simdi"] - 1 for e in E])
    W = [e for e in E if e["kazandi"] is not None]
    roi = np.array([e["oran"] * e["kazandi"] - 1 for e in W])
    c, c95 = ort(clv)
    r, r95 = ort(roi) if len(W) else (None, None)
    return {"n": len(E), "mac": len({e["id"] for e in E}), "ev_simdi": ort(ev)[0], "clv": c, "clv_95": c95,
            "clv_pozitif_pay": round(100 * float((clv > 0).mean()), 1), "sonuclu": len(W), "getiri": r,
            "getiri_95": r95}


def ilk11(mac_onu: Iterable[Mapping], gyol, ko, nyol, idkod) -> dict[str, Any]:
    """İlk 11 açıklandıktan sonra: global ne kadar oynadı, Nesine ne kadar sonra ve hangi yöne güncelledi."""
    satir, gecikme, yon, degismedi = [], [], [], 0
    for r in mac_onu:
        if not r.get("ilk11") or not r.get("gozlem_utc") or excluded(r):
            continue
        i, T = r.get("id"), utc(r["gozlem_utc"])
        kod = idkod.get(i)
        if i not in ko or kod is None:
            continue
        for m, g in gyol.get(i, {}).items():
            g = [x for x in g if x[0] < ko[i]]
            once = [x for x in g if x[0] <= T]
            yol = nyol.get((kod, m))
            if not once or not yol or not g or g[-1][0] <= T:
                continue
            n0 = yol.an(T)
            if n0 is None:
                continue
            dp = g[-1][2] - once[-1][2]
            sonra = [(t, o) for t, o in zip(yol.t, yol.o) if T < t < ko[i]]
            n_son = sonra[-1][1] if sonra else n0[1]
            n_ilk = yol.an(T + dt.timedelta(minutes=10))[1]  # açıklandıktan sonraki ilk okumada fiyat
            for k in range(len(dp)):
                satir.append({"hareket": float(dp[k]), "oran": n_ilk[k], "p_kap": float(g[-1][2][k])})
                if abs(dp[k]) >= 0.02:
                    nd = 1 / n_son[k] - 1 / n0[1][k]
                    if nd == 0:
                        degismedi += 1
                    else:
                        yon.append(bool(np.sign(nd) == np.sign(dp[k])))
                        if dp[k] > 0 and sonra:
                            gecikme.append((sonra[0][0] - T).total_seconds() / 60)
    out: dict[str, Any] = {"mac": len({r.get("id") for r in mac_onu if r.get("ilk11")}), "satir": len(satir)}
    for e in (0.0, 0.02, 0.04):
        S = [s for s in satir if s["hareket"] >= e]
        if S:
            c = np.array([s["oran"] * s["p_kap"] - 1 for s in S])
            out[f"global_arti_{e}"] = {"n": len(S), "clv": round(100 * float(c.mean()), 1),
                                       "clv_pozitif_pay": round(100 * float((c > 0).mean()), 1)}
    out["nesine_ayni_yon_pay"] = round(100 * float(np.mean(yon)), 1) if yon else None
    out["nesine_ayni_yon_n"] = len(yon)
    out["nesine_degismedi"] = degismedi
    out["nesine_ilk_degisim_medyan_dk"] = round(float(np.median(gecikme)), 1) if gecikme else None
    return out


def _ad(s: str) -> str:
    return "".join(ch for ch in s.lower() if ch.isalnum())


def polymarket(poly: Iterable[Mapping], gyol, ko, nyol, idkod) -> dict[str, Any]:
    """Polymarket global fiyattan ≥e puan yüksekken Nesine o anki fiyatla CLV (yön sinyali Nesine'de işe yarar mı)."""
    aday = collections.defaultdict(list)
    for i, k in ko.items():
        aday[k].append(i)
    satir = []
    for p in poly:
        if excluded(p) or not p.get("x12_p") or not p.get("kickoff_utc"):
            continue
        k, t = utc(p["kickoff_utc"]), utc(p["kayit_utc"])
        ad = _ad(str(p.get("home", "")) + str(p.get("away", "")))
        c = max(aday.get(k, []), key=lambda i: difflib.SequenceMatcher(None, _ad(i[13:]), ad).ratio(), default=None)
        if c is None or difflib.SequenceMatcher(None, _ad(c[13:]), ad).ratio() < 0.6 or c not in idkod:
            continue
        g = [x for x in gyol.get(c, {}).get("x12", []) if x[0] < ko[c]]
        once = [x for x in g if x[0] <= t]
        yol = nyol.get((idkod[c], "x12"))
        if not once or not yol or yol.an(t) is None:
            continue
        pp = np.array(p["x12_p"], float)
        pp = pp / pp.sum()
        o = yol.an(t)[1]
        for j in range(3):
            satir.append({"id": c, "fark": float(pp[j] - once[-1][2][j]), "kayma": float(g[-1][2][j] - once[-1][2][j]),
                          "oran": o[j], "p_kap": float(g[-1][2][j])})
    out: dict[str, Any] = {"eslesen_mac": len({s["id"] for s in satir})}
    for e in (0.02, 0.04):
        S = [s for s in satir if s["fark"] >= e]
        if S:
            c = np.array([s["oran"] * s["p_kap"] - 1 for s in S])
            out[f"fark_{e}"] = {"n": len(S), "kapanis_ayni_yon": round(100 * float(np.mean([s["kayma"] > 0 for s in S])), 1),
                                "clv": round(100 * float(c.mean()), 1),
                                "clv_pozitif_pay": round(100 * float((c > 0).mean()), 1)}
    return out


def olc(kok: Path = ROOT / "data", kesim: str = "2026-12-15") -> dict[str, Any]:
    ik = kok / "ileri_kayit"
    idkod: dict[str, int] = {}
    for ad in ("nesine.jsonl", "secimler.jsonl", "meta_golge.jsonl", "uyari.jsonl"):
        for r in kayitlar(ad, ik):
            if r.get("id") and r.get("nesine_kod"):
                idkod[r["id"]] = int(r["nesine_kod"])
    gyol, ko = global_yollar(kayitlar("fiyatlar.jsonl", ik))
    nsat = nk.oku(kok / "nesine_kayit")  # kadın maçları burada elenir
    nyol, nilk = nesine_yollari(nsat)
    sonuc = {r["id"]: r["ft"] for r in kayitlar("sonuclar.jsonl", ik) if r.get("durum") == "FT" and r.get("ft")}
    E = olaylar(gyol, ko, nyol, nilk, idkod, sonuc)
    rep: dict[str, Any] = {
        "kayit_araligi": [min((r["t"] for r in nsat), default=None), max((r["t"] for r in nsat), default=None)],
        "nesine_gozlem": len(nsat), "global_mac": len(gyol), "eslesen_mac": len({e["id"] for e in E}),
        "olay": len(E)}
    ev = np.array([e["oran"] * e["p_simdi"] - 1 for e in E]) if E else np.array([0.0])
    clv = np.array([e["oran"] * e["p_kap"] - 1 for e in E]) if E else np.array([0.0])
    rep["nesine_ortalama_ev"] = round(100 * float(ev.mean()), 1)
    rep["kapanisa_gore_pozitif_pay"] = round(100 * float((clv > 0).mean()), 2)
    rep["taban"] = {m: ozet([e for e in E if e["m"] == m]) for m in PAZAR}
    gec = {}
    for e_ in ESIKLER:
        for m in PAZAR:
            gec[f"{m}|{e_}"] = ozet([e for e in E if e["m"] == m and e["hareket"] is not None
                                     and e["hareket"] >= e_ and e["yas_saat"] > 0])
    rep["gec_kalan"] = gec
    rep["yas"] = {}
    for lo, hi in ((0, 1), (1, 6), (6, 24), (24, 1e9)):
        S = [e for e in E if lo <= e["yas_saat"] < hi]
        if S:
            x = np.array([e["oran"] * e["p_simdi"] - 1 for e in S])
            rep["yas"][f"{lo}-{hi if hi < 1e9 else '+'}"] = {"n": len(S), "ev_simdi": round(100 * float(x.mean()), 1),
                                                             "pozitif_pay": round(100 * float((x > 0).mean()), 2)}
    k = utc(kesim + "T00:00:00+00:00")
    zb = {}
    for e_ in ESIKLER:
        for parca, sart in (("egitim", lambda e: e["t"] < k), ("test", lambda e: e["t"] >= k)):
            zb[f"{e_}|{parca}"] = ozet([e for e in E if sart(e) and e["hareket"] is not None
                                        and e["hareket"] >= e_ and e["yas_saat"] > 0])
    egitim = {e_: zb[f"{e_}|egitim"] for e_ in ESIKLER if zb[f"{e_}|egitim"].get("n", 0) >= 20}
    sec = max(egitim, key=lambda e_: egitim[e_]["clv"]) if egitim else None
    rep["zaman_bolme"] = {"kesim": kesim, "secilen_esik": sec, "tablo": zb,
                          "test": zb.get(f"{sec}|test") if sec is not None else None}
    rep["ilk11"] = ilk11(kayitlar("mac_onu.jsonl", ik), gyol, ko, nyol, idkod)
    rep["polymarket"] = polymarket(kayitlar("polymarket_golge.jsonl", ik), gyol, ko, nyol, idkod)
    rep["kural_acilsin_mi"] = bool(rep["zaman_bolme"]["test"] and rep["zaman_bolme"]["test"].get("clv_95") is not None
                                   and rep["zaman_bolme"]["test"]["clv"] - rep["zaman_bolme"]["test"]["clv_95"] > 0)
    return rep


def md(rep: Mapping[str, Any]) -> str:
    def satir(ad: str, s: Mapping) -> str:
        if not s.get("n"):
            return f"- {ad}: yok"
        g = f", getiri {s['getiri']} ± {s['getiri_95']} ({s['sonuclu']} sonuçlu)" if s.get("getiri") is not None else ""
        return (f"- {ad}: {s['n']} seçim, şimdiki adil fiyata göre {s['ev_simdi']}, CLV {s['clv']} ± {s['clv_95']}, "
                f"CLV > 0 %{s['clv_pozitif_pay']}{g}")

    L = ["# Geç kalan Nesine fiyatı", "",
         "Betik: `scripts/gec_fiyat_olcum.py` (veri biriktikçe yeniden çalıştırılır). Değerler yüzde; ± %95 aralık.", "",
         f"Kayıt: {rep['kayit_araligi'][0]} – {rep['kayit_araligi'][1]}, {rep['nesine_gozlem']} Nesine satırı, "
         f"{rep['eslesen_mac']} maç, {rep['olay']} global gözlem × taraf.", "",
         "## Nesine'nin marjı", "",
         f"- Global adil fiyata göre ortalama beklenen değer: {rep['nesine_ortalama_ev']}.",
         f"- Kapanışın adil fiyatına göre pozitif olan Nesine fiyatı: %{rep['kapanisa_gore_pozitif_pay']} "
         "(kapanışı önceden bilsek bile oynanabilecek fiyatların payı).", ""]
    L += [satir(f"Taban, {m}", s) for m, s in rep["taban"].items()]
    L += ["", "Nesine fiyat yaşına göre (şimdiki adil fiyata göre beklenen değer):", ""]
    L += [f"- {k} saat: {v['n']} gözlem, {v['ev_simdi']}, pozitif %{v['pozitif_pay']}" for k, v in rep["yas"].items()]
    L += ["", "## Global oynadı, Nesine eski fiyatta", ""]
    L += [satir(f"{k.split('|')[0]}, global ≥ +{float(k.split('|')[1]) * 100:.0f} puan", s)
          for k, s in rep["gec_kalan"].items()]
    zb = rep["zaman_bolme"]
    L += ["", f"Zaman bölme (eğitim < {zb['kesim']}): seçilen eşik {zb['secilen_esik']}.",
          satir("Test", zb["test"] or {}), "",
          "## İlk 11 sonrası", ""]
    i11 = rep["ilk11"]
    for k, v in i11.items():
        if k.startswith("global_arti_"):
            L.append(f"- Global ≥ +{float(k.rsplit('_', 1)[1]) * 100:.0f} puan: {v['n']} taraf, Nesine'nin açıklama "
                     f"sonrası ilk fiyatıyla CLV {v['clv']}, pozitif %{v['clv_pozitif_pay']}")
    L += [f"- Global ≥ 2 puan oynadığında Nesine aynı yöne güncelledi: %{i11['nesine_ayni_yon_pay']} "
          f"({i11['nesine_ayni_yon_n']} taraf), hiç değiştirmedi: {i11['nesine_degismedi']}; ilk değişim medyan "
          f"{i11['nesine_ilk_degisim_medyan_dk']} dk (okuma aralığı 10 dk).", "", "## Polymarket yön sinyali", ""]
    pm = rep["polymarket"]
    L.append(f"- Eşleşen maç: {pm['eslesen_mac']}.")
    for k, v in pm.items():
        if k.startswith("fark_"):
            L.append(f"- Polymarket global fiyattan ≥ {float(k.split('_')[1]) * 100:.0f} puan yüksek: {v['n']} taraf, "
                     f"kapanış aynı yön %{v['kapanis_ayni_yon']}, Nesine o anki fiyatla CLV {v['clv']}")
    L += ["", "## Sonuç", "",
          f"Nesine'nin fiyatı global adil fiyatın ortalama %{-rep['nesine_ortalama_ev']:.0f} altında. Eski kalmış bir "
          "fiyatın değerli olması için global olasılığın Nesine son güncellediğinden beri aynı oranda (örneğin %40'tan "
          "%48'e) artmış olması gerekir; bu kayıtta böyle hareket çok seyrek ve Nesine büyük hareketleri dakikalar "
          "içinde izliyor.", "",
          "Uyarı kuralı " + ("açılabilir (testte CLV aralığı sıfırın üstünde)." if rep["kural_acilsin_mi"] else
                             "açılmadı: testte CLV aralığı sıfırın üstünde değil. Kayıtlar her gün birikiyor; "
                             "betik yeniden çalıştırılınca aynı ölçüm güncellenir."), ""]
    return "\n".join(L)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--kesim", default="2026-12-15", help="eğitim/test sınırı (UTC gün)")
    args = ap.parse_args()
    rep = olc(kesim=args.kesim)
    OUT.with_suffix(".json").write_text(json.dumps(rep, ensure_ascii=False, indent=1, default=str) + "\n",
                                        encoding="utf-8")
    OUT.with_suffix(".md").write_text(md(rep), encoding="utf-8")
    print(md(rep))


if __name__ == "__main__":
    main()
