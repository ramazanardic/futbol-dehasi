"""Takım araştırması: takımların ESPN arşivindeki son maçlarından form, devre, oyuncu, eksik ve hedef bilgisi.

Maçın ESPN fikstüründe bulunması gerekmez (kupalarda çoğu zaman yoktur); takım kendi son maçlarından tanınır. Yalnız
maç gününden önceki maçlar kullanılır. Bulunamayan başlık boş kalır, tahmin yazılmaz. Muhtemel eksikler maç
kadrolarından çıkarımdır, resmî sakatlık bilgisi değildir ve metinde böyle yazar.
"""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
import datetime as dt
import re
import threading
from typing import Any

from quantfoot.data import espn_istatistik as E
from quantfoot.data import match_research as MR
from quantfoot.data.espn_lig import Kapsam

KAYNAK = "ESPN takım kadroları ve son maç özetleri (site.api.espn.com)"
SON = 10
GUNCEL_GUN = 30  # son arşiv maçı bundan eskiyse takım güncel sayılmaz (ligi arşivde yok ya da ara vermiş)
LIG_KODU = r"[a-z]{3}\.\d"  # ulusal lig; kupalar ("tur.cup") uymaz
_KILIT = threading.Lock()
_ARSIV: tuple[Any, E.Arsiv] | None = None
_AG_GUNU: dt.date | None = None


def arsiv() -> E.Arsiv | None:
    """ESPN arşivi; dosya değişince yeniden okunur."""
    global _ARSIV
    try:
        st = E.DOSYA.stat()
    except OSError:
        return None
    imza = (st.st_size, st.st_mtime_ns)
    with _KILIT:
        if _ARSIV is None or _ARSIV[0] != imza:
            _ARSIV = (imza, E.Arsiv.yukle())
        return _ARSIV[1]


def _maclar(a: E.Arsiv, takim: str, gun: dt.date, kapsam: Kapsam | None = None) -> list[dict[str, Any]]:
    """Takımın son maçları (yeniden eskiye), kendi gözünden: attığı/yediği ve ilk yarı attığı/yediği."""
    out = []
    for r, yon in a.maclar(takim, kapsam):
        if not (gun - dt.timedelta(days=365)).isoformat() <= r["tarih"] < gun.isoformat():
            continue
        diger = "dep" if yon == "ev" else "ev"
        at, ye = E._sayi(r.get(f"{yon}_gol")), E._sayi(r.get(f"{diger}_gol"))
        if at is None or ye is None:
            continue
        out.append({"olay": r["olay"], "tarih": r["tarih"], "lig_kodu": r["lig_kodu"], "yer": yon, "rakip": r[diger],
                    "at": int(at), "ye": int(ye), "iy_at": E._sayi(r.get(f"iy_{yon}")),
                    "iy_ye": E._sayi(r.get(f"iy_{diger}"))})
    return out


def _guncel(m: list[dict[str, Any]], gun: dt.date) -> bool:
    return m[0]["tarih"] >= (gun - dt.timedelta(days=GUNCEL_GUN)).isoformat()


def _harf(m: dict[str, Any]) -> str:
    return "G" if m["at"] > m["ye"] else "M" if m["at"] < m["ye"] else "B"


def _ort(xs: list[float]) -> str:
    return f"{sum(xs) / len(xs):.1f}"


def _yer(ad: str, m: list[dict[str, Any]], yer: str) -> str | None:
    x = [i for i in m if i["yer"] == yer][:SON]
    if len(x) < 3:
        return None
    h = [_harf(i) for i in x]
    return (f"{ad} {'evinde' if yer == 'ev' else 'deplasmanda'} son {len(x)} maç: {h.count('G')}G {h.count('B')}B "
            f"{h.count('M')}M, maç başı attığı {_ort([i['at'] for i in x])}, yediği {_ort([i['ye'] for i in x])}")


def _devre(ad: str, m: list[dict[str, Any]]) -> str | None:
    x = [i for i in m if i["iy_at"] is not None and i["iy_ye"] is not None][:SON]
    if len(x) < 5:
        return None

    def yari(at: list[float], ye: list[float]) -> str:
        return (f"attığı {_ort(at)}, yediği {_ort(ye)} (gol attığı maç {sum(v > 0 for v in at)}/{len(x)}, "
                f"yediği {sum(v > 0 for v in ye)}/{len(x)})")

    return (f"{ad} son {len(x)} maç: ilk yarı {yari([i['iy_at'] for i in x], [i['iy_ye'] for i in x])}; ikinci yarı "
            f"{yari([i['at'] - i['iy_at'] for i in x], [i['ye'] - i['iy_ye'] for i in x])}")


def _lig_devre(a: E.Arsiv, lig_kodu: str, gun: dt.date) -> str | None:
    bas = (gun - dt.timedelta(days=365)).isoformat()
    x = [(float(r["iy_ev"]) + float(r["iy_dep"]), int(r["ev_gol"]) + int(r["dep_gol"])) for r in a.satirlar
         if r.get("lig_kodu") == lig_kodu and bas <= r["tarih"] < gun.isoformat() and r.get("iy_ev") and r.get("iy_dep")]
    if len(x) < 30:
        return None
    return (f"lig ortalaması ({lig_kodu}, {len(x)} maç): ilk yarı {sum(i for i, _ in x) / len(x):.2f} gol, "
            f"ikinci yarı {sum(t - i for i, t in x) / len(x):.2f} gol")


def _moral(ad: str, m: list[dict[str, Any]]) -> str | None:
    """Süren seri; iki maçtan kısa seri yazılmaz."""
    h = [_harf(i) for i in m]
    for olmaz, ne in (("BM", "maçtır kazanıyor"), ("GB", "maçtır kaybediyor"), ("M", "maçtır yenilmiyor"),
                      ("G", "maçtır kazanamıyor")):
        n = next((k for k, c in enumerate(h) if c in olmaz), len(h))
        if n >= 2:
            return f"{ad} {n} {ne}"
    return None


def yerel_basliklar(a: E.Arsiv, ev: str, dep: str, gun: dt.date, kapsam: Kapsam | None = None) -> dict[str, str]:
    """Ağ gerektirmeyen başlıklar."""
    parca: dict[str, list[str]] = {}

    def ekle(k: str, v: str | None) -> None:
        if v:
            parca.setdefault(k, []).append(v)

    bulunan, lig_kodu = {}, None
    for ad, yer in ((ev, "ev"), (dep, "dep")):
        t = a.takim_bul(ad, kapsam)
        m = _maclar(a, t, gun, kapsam) if t else []
        if not m:
            continue
        bulunan[yer] = (t, m)
        if not _guncel(m, gun):
            continue
        lig_kodu = lig_kodu or next((i["lig_kodu"] for i in m if re.fullmatch(LIG_KODU, i["lig_kodu"])), None)
        ekle("form", f"{ad}: " + ", ".join(
            f"{_harf(i)} {i['at']}-{i['ye']} {i['rakip']} ({'ev' if i['yer'] == 'ev' else 'dep'})" for i in m[:5]))
        ekle("ic_dis", _yer(ad, m, yer))
        ekle("devre_performansi", _devre(ad, m))
        ekle("fikstur", f"{ad}: arşivdeki son maçı {(gun - dt.date.fromisoformat(m[0]['tarih'])).days} gün önce, son 14 "
                        f"günde en az {sum(i['tarih'] >= (gun - dt.timedelta(days=14)).isoformat() for i in m)} maç")
        ekle("motivasyon", _moral(ad, m))
    ekle("devre_performansi", _lig_devre(a, lig_kodu, gun) if lig_kodu else None)
    if len(bulunan) == 2:
        (t1, m1), (t2, _) = bulunan["ev"], bulunan["dep"]
        ara = [i for i in m1 if i["rakip"] == t2][:5]
        if ara:
            ekle("aralarindaki", "; ".join(f"{i['tarih']} " + (f"{t1} {i['at']}-{i['ye']} {t2}" if i["yer"] == "ev"
                                           else f"{t2} {i['ye']}-{i['at']} {t1}") for i in ara) + " (son 1 yıl)")
    return {k: "; ".join(v) for k, v in parca.items()}


def _oyuncu(p: dict[str, Any]) -> str:
    return f"{p['name']} {p['goals']} gol {p['assists']} asist ({p['apps']} maç)"


def _takim_agdan(ad: str, takim: str, maclar: list[dict[str, Any]]) -> dict[str, str]:
    lig = next((m for m in maclar if re.fullmatch(LIG_KODU, m["lig_kodu"])), None)
    son = maclar[:5]
    olaylar = list(dict.fromkeys([m["olay"] for m in son] + ([lig["olay"]] if lig else [])))
    with ThreadPoolExecutor(3) as ex:
        ozet = dict(zip(olaylar, ex.map(lambda i: MR._summary(str(i)), olaylar), strict=True))

    def kimlik(olay: str) -> str | None:
        comp = (((ozet.get(olay) or {}).get("header") or {}).get("competitions") or [{}])[0]
        return next((str(c["team"]["id"]) for c in comp.get("competitors", [])
                     if (c.get("team") or {}).get("displayName") == takim and c["team"].get("id")), None)

    tid = next((k for o in olaylar if (k := kimlik(o))), None)
    if not tid:
        return {}
    out: dict[str, str] = {}
    kadrolar = [k for m in reversed(son) if ozet.get(m["olay"]) and (k := MR._squad(ozet[m["olay"]], tid))]
    if eksik := MR.likely_absentees(kadrolar):
        out["sakat_cezali"] = f"{ad}: " + ", ".join(f"{p['name']} ({p['reason']})" for p in eksik[:5])
    oyuncu = []
    if lig:
        profil = MR.team_profile(lig["lig_kodu"], tid) or {}
        if profil.get("top_scorers"):
            oyuncu.append("sezonun golcüleri " + ", ".join(map(_oyuncu, profil["top_scorers"])))
        if (gk := profil.get("goalkeeper")) and gk.get("conceded_per_game") is not None:
            oyuncu.append(f"kaleci {gk['name']} maç başı {gk['conceded_per_game']} gol yedi ({gk['apps']} maç)")
        for g in ((ozet.get(lig["olay"]) or {}).get("standings") or {}).get("groups") or []:
            girdiler = (g.get("standings") or {}).get("entries") or []
            for e in girdiler:
                if str(e.get("id")) != tid:
                    continue
                st = {x["name"]: x.get("value") for x in e.get("stats", []) if "name" in x}
                if st.get("rank") is None or st.get("points") is None:
                    continue
                tablo = {"rank": st["rank"], "points": st["points"], "size": len(girdiler)}
                out["lig_durumu"] = (f"{ad} {int(st['rank'])}./{len(girdiler)}, {int(st['points'])} puan, "
                                     f"{int(st.get('gamesPlayed') or 0)} maç, averaj {int(st.get('pointDifferential') or 0):+d}")
                if hedef := MR.motivation({"table": tablo}, lig["lig_kodu"]):
                    out["motivasyon"] = f"{ad} ligde {hedef}"
    formda = [p for p in MR.summarize_recent_player_form(kadrolar)["hot_players"] if p["goals"] or p["assists"]][:3]
    if formda:
        oyuncu.append(f"son {len(kadrolar)} maçta formda " + ", ".join(map(_oyuncu, formda)))
    if oyuncu:
        out["oyuncu_istatistik"] = f"{ad}: " + "; ".join(oyuncu)
    return out


def ag_basliklari(a: E.Arsiv, ev: str, dep: str, gun: dt.date, kapsam: Kapsam | None = None) -> dict[str, str]:
    """Oyuncu, muhtemel eksik, puan durumu ve hedef. Bir takım düşerse öbürü yine yazılır."""
    global _AG_GUNU
    with _KILIT:
        if _AG_GUNU != gun:  # uygulama günlerce açık kalabilir: kadro ve puan durumu her gün yeniden alınır
            MR._summary.cache_clear()
            MR.team_profile.cache_clear()
            _AG_GUNU = gun
    parca: dict[str, list[str]] = {}
    for ad in (ev, dep):
        t = a.takim_bul(ad, kapsam)
        m = _maclar(a, t, gun, kapsam) if t else []
        if not m or not _guncel(m, gun):
            continue
        try:
            bilgi = _takim_agdan(ad, t, m)
        except (KeyError, TypeError, ValueError, AttributeError):  # ESPN yanıtı beklenen biçimde değil
            continue
        for k, v in bilgi.items():
            parca.setdefault(k, []).append(v)
    return {k: "; ".join(v) for k, v in parca.items()}


def basliklar(ev: str, dep: str, gun: dt.date, *, ag: bool = True, kapsam: Kapsam | None = None) -> dict[str, str]:
    """``kapsam`` (maçın ligi/ülkesi) biliniyorsa takım onunla doğrulanır; bilinmiyorsa yalnız ada bakılır."""
    a = None if E.kadin_mi("", "", ev, dep) else arsiv()
    if a is None:
        return {}
    out = yerel_basliklar(a, ev, dep, gun, kapsam)
    for k, v in (ag_basliklari(a, ev, dep, gun, kapsam) if ag else {}).items():
        out[k] = f"{v}; {out[k]}" if k in out else v
    return out
