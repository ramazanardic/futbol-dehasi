"""ESPN maç kadroları ve oyuncu istatistikleri geçmişi (2020-01-01 → 2026-07-02), erkek ligleri.

``data/arsiv/oyuncu_mac_2527.csv.gz`` yalnız Temmuz 2026'dan beri tutulduğu için kadro modelleri birkaç aylık
veriyle sınanabiliyordu. Bu betik aynı ESPN herkese açık API'sinden (``site.api.espn.com``, kimlik doğrulamasız;
depo zaten günlük işlerde kullanıyor) ``data/matches.csv`` liglerinin 2020'den beri her maçının kadrosunu çeker:

* ``data/arsiv/kadro/oyuncu_mac_<sezon>.csv.gz``: oyuncu × maç satırları, ``oyuncu_mac_2527`` ile aynı sütunlar
  (ilk 11, oyuna girdi mi, gol, asist, şut, isabetli şut, faul, kart, kurtarış) ve ``olay`` (ESPN maç kimliği).
* ``data/arsiv/kadro/dizilim.csv.gz``: takım × maç dizilişi (ör. ``4-2-3-1``) ve ilk 11 sayısı.

Ham JSON saklanmaz; yalnız olgusal satırlar. Kadın futbolu alınmaz (``fixture_scope`` süzgeci, lig ve takım adı).

İki adım (GitHub Actions ``kadro-gecmisi`` işi lig başına paralel çalıştırır):

    python scripts/espn_kadro_gecmisi.py cek --lig eng.1 --cikti out/eng.1.jsonl.gz
    python scripts/espn_kadro_gecmisi.py birlestir out/*.jsonl.gz
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import gzip
import io
import json
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.data.arsiv import espn_completed_phase  # noqa: E402
from quantfoot.data.fixture_scope import espn_fixture_excluded, is_women_match  # noqa: E402

ESPN_BASE = "https://site.api.espn.com/apis/site/v2/sports/soccer/{slug}/{what}"
UA = {"User-Agent": "QuantFoot/3.0 (kisisel futbol arastirmasi; github.com/ramazanardic/futbol-dehasi)"}
KADRO_DIR = ROOT / "data" / "arsiv" / "kadro"
BASLANGIC = dt.date(2020, 1, 1)
BITIS = dt.date(2026, 7, 2)  # 2026-07-03'ten sonrası oyuncu_mac_2527.csv.gz'de

# data/matches.csv bölümleri ↔ ESPN lig kodu (scripts/arsiv_guncelle.py ESPN_FILL ile aynı ligler)
LIGLER = (
    "eng.1", "eng.2", "eng.3", "eng.4", "eng.5", "esp.1", "esp.2", "ger.1", "ger.2", "ita.1", "ita.2",
    "fra.1", "fra.2", "ned.1", "bel.1", "por.1", "tur.1", "gre.1", "sco.1", "sco.2", "aut.1", "den.1",
    "nor.1", "swe.1", "rus.1", "arg.1", "bra.1", "chn.1", "mex.1", "usa.1", "jpn.1",
)

OYUNCU_COLS = [
    "tarih", "sezon", "yarisma", "takim", "rakip", "ev_dep", "oyuncu", "mevki", "ilk11", "sure_var", "gol", "asist",
    "sut", "isabetli_sut", "faul_yapan", "faul_alan", "sari", "kirmizi", "kurtaris", "kaynak", "olay",
    "oyuncu_id", "takim_id", "oyuna_girdi", "oyundan_cikti",
]
DIZILIM_COLS = [
    "olay", "tarih", "sezon", "yarisma", "takim", "rakip", "ev_dep", "dizilim", "ilk11_sayisi", "takim_id", "hg", "ag",
]


def sezon_of(day: str) -> str:
    y, m = int(day[:4]), int(day[5:7])
    s = y if m >= 7 else y - 1
    return f"{s}/{str(s + 1)[2:]}"


def _int_str(val: object) -> str:
    try:
        f = float(str(val).strip())
    except (TypeError, ValueError):
        return ""
    return str(int(f)) if f == f and f >= 0 else ""


def _score(raw: object) -> int | None:
    try:
        return int(float(str(raw)))
    except (TypeError, ValueError):
        return None


def kadro_satirlari(summary: dict, *, olay: str, day: str, comp: str, home: str, away: str
                    ) -> tuple[list[dict[str, str]], list[dict[str, str]]]:
    """ESPN ``/summary`` cevabından oyuncu ve diziliş satırları."""
    oyuncular: list[dict[str, str]] = []
    dizilim: list[dict[str, str]] = []
    sezon = sezon_of(day)
    for tm in summary.get("rosters") or []:
        if not isinstance(tm, dict):
            continue
        ha = str(tm.get("homeAway") or "").strip().lower()
        if ha not in ("home", "away"):
            continue
        team, opp = (home, away) if ha == "home" else (away, home)
        ev_dep = "E" if ha == "home" else "D"
        ilk11 = 0
        tid = str((tm.get("team") or {}).get("id") or "")
        for p in tm.get("roster") or []:
            if not isinstance(p, dict):
                continue
            st = {s.get("name"): s.get("displayValue") for s in (p.get("stats") or []) if isinstance(s, dict)}
            starter = bool(p.get("starter"))
            played = starter or _int_str(st.get("appearances")) == "1" or _int_str(st.get("subIns")) == "1" \
                or bool(p.get("subbedIn"))
            if not played:
                continue
            name = str((p.get("athlete") or {}).get("displayName") or "").strip()
            if not name:
                continue
            ilk11 += starter
            oyuncular.append({
                "tarih": day, "sezon": sezon, "yarisma": comp, "takim": team, "rakip": opp, "ev_dep": ev_dep,
                "oyuncu": name, "mevki": str((p.get("position") or {}).get("abbreviation") or "").strip(),
                "ilk11": "1" if starter else "0", "sure_var": "1",
                "gol": _int_str(st.get("totalGoals")) or "0", "asist": _int_str(st.get("goalAssists")) or "0",
                "sut": _int_str(st.get("totalShots")), "isabetli_sut": _int_str(st.get("shotsOnTarget")),
                "faul_yapan": _int_str(st.get("foulsCommitted")), "faul_alan": _int_str(st.get("foulsSuffered")),
                "sari": _int_str(st.get("yellowCards")) or "0", "kirmizi": _int_str(st.get("redCards")) or "0",
                "kurtaris": _int_str(st.get("saves")), "kaynak": "espn", "olay": olay,
                "oyuncu_id": str((p.get("athlete") or {}).get("id") or ""), "takim_id": tid,
                "oyuna_girdi": "1" if p.get("subbedIn") else "0", "oyundan_cikti": "1" if p.get("subbedOut") else "0",
            })
        form = str(tm.get("formation") or "").strip()
        if form or ilk11:
            dizilim.append({"olay": olay, "tarih": day, "sezon": sezon, "yarisma": comp, "takim": team,
                            "rakip": opp, "ev_dep": ev_dep, "dizilim": form, "ilk11_sayisi": str(ilk11),
                            "takim_id": tid})
    return oyuncular, dizilim


class Getter:
    def __init__(self, pause: float) -> None:
        import requests

        self.requests = requests
        self.sess = requests.Session()
        self.sess.headers.update(UA)
        self.pause = pause
        self.say = Counter()

    def __call__(self, url: str, params: dict) -> dict | None:
        for attempt in range(4):
            try:
                r = self.sess.get(url, params=params, timeout=25)
            except self.requests.RequestException:
                self.say["ag_hatasi"] += 1
                time.sleep(2 * (attempt + 1))
                continue
            time.sleep(self.pause)
            if r.status_code == 200:
                self.say["ok"] += 1
                try:
                    return r.json()
                except ValueError:
                    return None
            self.say[f"http_{r.status_code}"] += 1
            if r.status_code in (400, 404):
                return None
            time.sleep((30 if r.status_code in (403, 429) else 3) * (attempt + 1))
        return None


def _pencereler(bas: dt.date, bit: dt.date, gun: int):
    d = bas
    while d <= bit:
        e = min(d + dt.timedelta(days=gun - 1), bit)
        yield d, e
        d = e + dt.timedelta(days=1)


def cek(slug: str, cikti: Path, bas: dt.date, bit: dt.date, pause: float) -> dict:
    get = Getter(pause)
    comp = f"espn/{slug}"
    sayac: Counter = Counter()
    box_adlari: Counter = Counter()
    gorulen: set[str] = set()
    cikti.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(cikti, "wt", encoding="utf-8") as out:
        for d0, _d1 in _pencereler(bas, bit, 1):
            sb = get(ESPN_BASE.format(slug=slug, what="scoreboard"), {"dates": f"{d0:%Y%m%d}", "limit": 200})
            if sb is None:
                sayac["pencere_okunamadi"] += 1
                continue
            league_name = ""
            for lg in sb.get("leagues") or []:
                league_name = str(lg.get("name") or "")
            for ev in sb.get("events") or []:
                ev_id = str(ev.get("id") or "")
                if not ev_id or ev_id in gorulen:
                    continue
                gorulen.add(ev_id)
                c = (ev.get("competitions") or [{}])[0]
                if espn_completed_phase((c.get("status") or {}).get("type") or {}) != "FT":
                    sayac["bitmemis"] += 1
                    continue
                cs = {x.get("homeAway"): x for x in (c.get("competitors") or []) if isinstance(x, dict)}
                if "home" not in cs or "away" not in cs:
                    continue
                home = str((cs["home"].get("team") or {}).get("displayName") or "").strip()
                away = str((cs["away"].get("team") or {}).get("displayName") or "").strip()
                if not home or not away:
                    continue
                if espn_fixture_excluded(ev, home, away, league_name) or is_women_match(comp, home, away):
                    sayac["kadin_ya_da_kapsam_disi"] += 1
                    continue
                day = str(ev.get("date") or "")[:10]
                if not (bas.isoformat() <= day <= bit.isoformat()):
                    continue
                sm = get(ESPN_BASE.format(slug=slug, what="summary"), {"event": ev_id})
                if not sm:
                    sayac["ozet_yok"] += 1
                    continue
                for tm in (sm.get("boxscore") or {}).get("teams") or []:
                    for st in tm.get("statistics") or []:
                        if isinstance(st, dict) and st.get("name"):
                            box_adlari[str(st["name"])] += 1
                oy, dz = kadro_satirlari(sm, olay=ev_id, day=day, comp=comp, home=home, away=away)
                if not oy:
                    sayac["kadro_yok"] += 1
                    continue
                rec = {"olay": ev_id, "hg": _score(cs["home"].get("score")), "ag": _score(cs["away"].get("score")),
                       "oyuncu": oy, "dizilim": dz}
                out.write(json.dumps(rec, ensure_ascii=False) + "\n")
                sayac["mac"] += 1
                sayac["oyuncu_satiri"] += len(oy)
    rapor = {"lig": slug, **sayac, "http": dict(get.say), "box_istatistik_adlari": dict(box_adlari.most_common())}
    print(json.dumps(rapor, ensure_ascii=False))
    return rapor


def _yaz_csv(path: Path, cols: list[str], rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=cols, extrasaction="ignore", lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    with gzip.GzipFile(path, "wb", mtime=0) as fh:
        fh.write(buf.getvalue().encode("utf-8"))


def birlestir(parcalar: list[Path], hedef: Path = KADRO_DIR) -> dict:
    oyuncu: dict[str, list[dict[str, str]]] = defaultdict(list)
    dizilim: list[dict[str, str]] = []
    gorulen: set[str] = set()
    for p in sorted(parcalar):
        with gzip.open(p, "rt", encoding="utf-8") as fh:
            for line in fh:
                rec = json.loads(line)
                if rec["olay"] in gorulen:
                    continue
                rows = [r for r in rec["oyuncu"] if not is_women_match(r["yarisma"], r["takim"], r["rakip"])]
                if not rows:
                    continue
                gorulen.add(rec["olay"])
                for r in rows:
                    oyuncu[r["sezon"]].append(r)
                for d in rec.get("dizilim") or []:
                    d["hg"], d["ag"] = rec.get("hg"), rec.get("ag")
                    dizilim.append(d)
    sayim = {}
    for sezon, rows in sorted(oyuncu.items()):
        rows.sort(key=lambda r: (r["tarih"], r["yarisma"], r["olay"], r["ev_dep"], r["ilk11"] != "1", r["oyuncu"]))
        _yaz_csv(hedef / f"oyuncu_mac_{sezon.replace('/', '-')}.csv.gz", OYUNCU_COLS, rows)
        sayim[sezon] = {"mac": len({r["olay"] for r in rows}), "satir": len(rows)}
    dizilim.sort(key=lambda r: (r["tarih"], r["yarisma"], r["olay"], r["ev_dep"]))
    _yaz_csv(hedef / "dizilim.csv.gz", DIZILIM_COLS, dizilim)
    out = {"mac": len(gorulen), "sezonlar": sayim, "dizilim_satiri": len(dizilim)}
    (hedef / "ozet.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False))
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="komut", required=True)
    c = sub.add_parser("cek")
    c.add_argument("--lig", required=True, choices=LIGLER)
    c.add_argument("--cikti", type=Path, required=True)
    c.add_argument("--baslangic", type=dt.date.fromisoformat, default=BASLANGIC)
    c.add_argument("--bitis", type=dt.date.fromisoformat, default=BITIS)
    c.add_argument("--bekle", type=float, default=0.1, help="istekler arası saniye")
    b = sub.add_parser("birlestir")
    b.add_argument("parcalar", nargs="+", type=Path)
    b.add_argument("--hedef", type=Path, default=KADRO_DIR)
    a = ap.parse_args(argv)
    if a.komut == "cek":
        cek(a.lig, a.cikti, a.baslangic, a.bitis, a.bekle)
        return 0
    return 0 if birlestir(a.parcalar, a.hedef)["mac"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
