#!/usr/bin/env python3
"""Kesin ilk 11'ler açıklanınca tahminleri güncelle (ESPN, ücretsiz).

Ne yapar
1. ``data/ileri_kayit`` defterinde başlamasına ``--ufuk`` dakikadan az kalmış (ya da 10 dakikadan kısa süre önce
   başlamış) ve ilk 11'i henüz işlenmemiş maçları seçer.
2. ESPN günlük fikstüründe maçı ad + saat ile bulur, maç özetinden iki takımın ilk 11'ini okur. İlk 11 yoksa
   (henüz açıklanmamış) maçı bir sonraki çalışmaya bırakır.
3. Her takımın son 10 lig maçının ilk 11'inden "düzenli oyuncu"ları çıkarır; bugünkü ilk 11'de olmayanlar eksiktir.
4. ``markets/ilk11_guncelleme.update_forecast`` kuralı: fiyat ilk 11'den önce alınmışsa ölçülen eksik etkisi
   uygulanır (kaleci, defans), sonra alınmışsa tahmin değişmez (piyasa kadroyu zaten fiyatlıyor).
5. Sonucu ekrana ve ``tahminler/ilk11/<gün>.md`` dosyasına yazar; ``--defter`` ile ``data/ileri_kayit/*/kadro.jsonl``
   defterine maç başına bir kez ekler (ileri kayıt özeti önce/sonra isabetini ölçer).

Kullanım::

    python scripts/ilk11_guncelle.py                 # bir kez bak
    python scripts/ilk11_guncelle.py --dongu 10 --git-pull   # bilgisayarda: 10 dakikada bir, Ctrl+C ile dur
    python scripts/ilk11_guncelle.py --defter        # GitHub işi: deftere de yaz

Zamanlama: GitHub zamanlanmış işleri yoğun saatlerde 15 dakikadan 1-2 saate kadar gecikebilir; ilk 11 başlamadan
yaklaşık 60 dakika önce açıklandığı için gecikmeli bir çalışma maçı kaçırabilir. Kaçırmamak için aynı betik
bilgisayarda ``--dongu 10`` ile çalıştırılabilir (docs/ILK11_GUNCELLEME.md).
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path
import sys
import time
from typing import Callable

ROOT = Path(__file__).resolve().parents[1]
for p in (ROOT / "src", ROOT / "scripts"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from quantfoot.evaluation import ileri_kayit as IK  # noqa: E402
from quantfoot.markets import ilk11_guncelleme as M  # noqa: E402

ESPN = "https://site.api.espn.com/apis/site/v2/sports/soccer"
UA = {"User-Agent": "QuantFoot/3.0 (kisisel futbol arastirmasi; dusuk hizli okuma)"}
CACHE = ROOT / "data" / "cache" / "espn_ilk11_canli"
OUT = ROOT / "tahminler" / "ilk11"
UFUK_DK = 100          # başlamasına bundan az kalan maçlara bakılır
GEC_DK = 10            # başladıktan bu kadar sonrasına kadar hâlâ bakılır (yeni başlamış maç)
_ISLENEN: set[str] = set()   # --dongu çalışırken defter yazılmasa da aynı maç iki kez işlenmesin


# ------------------------------------------------------------------------------------------------ ağ
class Espn:
    """Basit ESPN okuyucu; bitmiş maçların ilk 11'ini diskte saklar (bir daha indirilmez)."""

    def __init__(self, cache: Path = CACHE, session=None, pause: float = 0.2):
        import requests

        self.cache = cache
        self.s = session or requests.Session()
        self.pause = pause
        self.calls = 0

    def get(self, url: str, **params) -> dict | None:
        for i in range(3):
            try:
                self.calls += 1
                r = self.s.get(url, params=params, headers=UA, timeout=25)
                if r.status_code == 200:
                    time.sleep(self.pause)
                    return r.json()
                if r.status_code in (400, 404):
                    return None
            except Exception:  # noqa: BLE001 - ağ hatası: tekrar dene
                pass
            time.sleep(1.5 * (i + 1))
        return None

    def scoreboard(self, day: dt.date) -> list[dict]:
        return M.parse_scoreboard(self.get(f"{ESPN}/all/scoreboard", dates=f"{day:%Y%m%d}", limit=1000))

    def starters(self, event_id: str) -> dict | None:
        return M.summary_starters(self.get(f"{ESPN}/all/summary", event=event_id))

    def past_starters(self, event_id: str) -> dict | None:
        """Bitmiş maçın ilk 11'i (önbellekli)."""
        path = self.cache / f"{event_id}.json"
        if path.exists():
            try:
                return json.loads(path.read_text(encoding="utf-8"))
            except ValueError:
                pass
        st = self.starters(event_id)
        if st is not None:
            path.parent.mkdir(parents=True, exist_ok=True)
            slim = {side: {"team_id": st[side]["team_id"], "xi": [list(p) for p in st[side]["xi"]]}
                    for side in ("home", "away")}
            path.write_text(json.dumps(slim, ensure_ascii=False), encoding="utf-8")
            return slim
        return None

    def team_history(self, league: str, team_id: str, before: dt.datetime) -> list[list[tuple]] | None:
        """Takımın ``before`` öncesi son 10 lig maçındaki ilk 11'leri, en eskiden en yeniye.

        Fikstür okunamazsa (ağ hatası) None: "geçmiş yetersiz" diye kalıcı kayda geçmesin, sonraki turda denensin."""
        schedule = self.get(f"{ESPN}/{league}/teams/{team_id}/schedule")
        if schedule is None:
            return None
        out = []
        for eid in reversed(M.completed_league_events(schedule, before)):
            st = self.past_starters(eid)
            if st is None:
                continue
            side = next((s for s in ("home", "away") if str(st[s]["team_id"]) == str(team_id)), None)
            if side is not None:
                out.append([tuple(p) for p in st[side]["xi"]])
        return out


# ------------------------------------------------------------------------------------------------ seçim ve fiyat
def candidates(ledger: IK.Ledger, now: dt.datetime, ufuk_dk: int = UFUK_DK) -> list[dict]:
    """Başlamasına ``ufuk_dk``'dan az kalmış, defterde tahmini olan ve ilk 11'i işlenmemiş maçlar."""
    done = {k["id"] for k in ledger.read("kadro")} | _ISLENEN
    seen, out = set(), []
    for t in ledger.read("tahminler"):
        if t["id"] in done or t["id"] in seen:
            continue
        mins = (IK.utc(t["kickoff_utc"]) - now).total_seconds() / 60
        if -GEC_DK <= mins <= ufuk_dk:
            seen.add(t["id"])
            out.append(t)
    return sorted(out, key=lambda t: t["kickoff_utc"])


def latest_price(rec: dict, fiyatlar: list[dict], refs: list[dict] | None, now: dt.datetime) -> dict:
    """Maçın şu ana kadarki en taze keskin fiyatı: defterdeki fiyat satırları ve (varsa) references.json."""
    rows = [{"kaynak": rec.get("kaynak"), "fetched_utc": rec.get("fetched_utc"), "x12": rec.get("x12"),
             "ou25": rec.get("ou25")}]
    rows += [f for f in fiyatlar if f.get("id") == rec["id"]]
    if refs:
        import gunun_maclari as G
        import ileri_kayit as IKS

        for group in G.group_references(refs):
            if IKS._find_record(group, [rec]) is not None:
                rows.append(IKS._latest_prices(group))
                break

    def _t(r):
        try:
            return IK.utc(r.get("fetched_utc"))
        except (TypeError, ValueError):
            return dt.datetime.min.replace(tzinfo=dt.timezone.utc)

    rows = [r for r in rows if r.get("x12") and _t(r) <= now]
    best = max(rows, key=_t)
    if not best.get("ou25"):  # 2.5 fiyatı aynı satırda yoksa en tazesi
        ou = next((r["ou25"] for r in sorted(rows, key=_t, reverse=True) if r.get("ou25")), None)
        best = {**best, "ou25": ou}
    return best


# ------------------------------------------------------------------------------------------------ tek maç
def process(rec: dict, price: dict, espn: Espn, events: list[dict], now: dt.datetime) -> dict | None:
    """İlk 11 açıklanmışsa defter satırı (``kadro``), açıklanmamışsa None."""
    from quantfoot.data.espn_eslestir import match_event

    ev = match_event({"home": rec["home"], "away": rec["away"], "kickoff_utc": rec["kickoff_utc"]}, events)
    if ev is None:
        return None
    st = espn.starters(ev["id"])
    if st is None:
        return None
    ko = IK.utc(rec["kickoff_utc"])
    league = st.get("league")
    miss = {}
    for side in ("home", "away"):
        hist = espn.team_history(league, st[side]["team_id"], ko) if league and st[side]["team_id"] else []
        if hist is None:  # ESPN geçici olarak okunamadı: satır yazılmaz, maç sonraki turda yeniden denenir
            print(f"{rec['home']} - {rec['away']}: takım geçmişi okunamadı, sonraki turda denenecek", file=sys.stderr)
            return None
        miss[side] = M.missing_regulars(hist, st[side]["xi"])
    seen = M.lineup_time(IK.iso(now), rec["kickoff_utc"])
    u = M.update_forecast(price["x12"], price.get("ou25"), miss["home"], miss["away"],
                          price_fetched=price.get("fetched_utc"), lineup_seen=seen, league=rec.get("lig"))
    return {"id": rec["id"], "kickoff_utc": rec["kickoff_utc"], "kayit_utc": IK.iso(now), "home": rec["home"],
            "away": rec["away"], "espn_id": ev["id"], "espn_lig": league, "ilk11_kabul_utc": seen,
            "fiyat_utc": price.get("fetched_utc"), "kaynak": price.get("kaynak"), "x12": price["x12"],
            "ou25": price.get("ou25"), "uygulandi": u.applied, "neden": u.reason,
            "gecmis": {"ev": miss["home"].history, "dep": miss["away"].history},
            "eksik": {"ev": miss["home"].players, "dep": miss["away"].players},
            "eksik_grup": {"ev": M.round_probs(miss["home"].by_group), "dep": M.round_probs(miss["away"].by_group)},
            "once": {"kapanis": IK.slim(u.before, IK.KAPANIS_KEYS), "yari": IK.slim(u.yari_before, IK.YARI_KEYS)},
            "sonra": {"kapanis": IK.slim(u.after, IK.KAPANIS_KEYS), "yari": IK.slim(u.yari_after, IK.YARI_KEYS)}}


def describe(row: dict) -> list[str]:
    """Bir maç için kısa Türkçe özet satırları."""
    ko = IK.utc(row["kickoff_utc"]).astimezone(IK.TSI)
    lines = [f"### {row['home']} - {row['away']} ({ko:%d.%m %H:%M} TSİ)", ""]
    for side, name in (("ev", row["home"]), ("dep", row["away"])):
        eks = row["eksik"][side]
        txt = ", ".join(f"{p['ad']} ({p['mevki']}, son maçların %{100 * p['pay']:.0f}'inde ilk 11)" for p in eks)
        lines.append(f"- {name} eksik düzenli oyuncu: {txt or 'yok'}"
                     + (f" (yalnız {row['gecmis'][side]} geçmiş maç)" if row["gecmis"][side] < M.MIN_HISTORY else ""))
    lines.append(f"- Karar: {row['neden']}.")
    if row["uygulandi"]:
        ch = []
        for field in ("kapanis", "yari"):
            b, a = row["once"][field], row["sonra"][field]
            for k in sorted(a, key=lambda k: -abs(a[k] - b.get(k, a[k]))):
                if k in b and abs(a[k] - b[k]) * 100 >= M.REPORT_MIN_SHIFT_PP:
                    ch.append(f"{k} %{100 * b[k]:.1f} → %{100 * a[k]:.1f}")
        lines.append("- Güncellenmiş tahmin (deneme; geçmiş testte kanıtlanmış iyileşme yok): "
                     + ("; ".join(ch[:6]) if ch else "hepsi 1 puandan az") + ".")
    lines.append("")
    return lines


# ------------------------------------------------------------------------------------------------ çalışma
def run_once(args, espn: Espn | None = None, now: dt.datetime | None = None,
             load_refs: Callable[[], list[dict] | None] | None = None) -> list[dict]:
    fixed_now = now
    now = now or dt.datetime.now(dt.timezone.utc)
    if getattr(args, "git_pull", False):
        import subprocess

        subprocess.run(["git", "-C", str(ROOT), "pull", "-q", "--ff-only"], check=False, timeout=120)
    ledger = IK.Ledger(args.kok)
    todo = candidates(ledger, now, args.ufuk)
    if not todo:
        print(f"{now.astimezone(IK.TSI):%H:%M} TSİ: başlamasına {args.ufuk} dakikadan az kalan, ilk 11'i "
              "bakılmamış maç yok.")
        return []
    espn = espn or Espn()
    days = sorted({d for t in todo for d in (IK.utc(t["kickoff_utc"]).date(),
                                             (IK.utc(t["kickoff_utc"]) - dt.timedelta(hours=6)).date())})
    events = [e for d in days for e in espn.scoreboard(d)]
    refs = (load_refs or _load_refs)()
    fiyatlar = ledger.read("fiyatlar")
    rows = []
    for rec in todo:
        try:
            row = process(rec, latest_price(rec, fiyatlar, refs, now), espn, events, now)
        except (KeyError, TypeError, ValueError) as exc:  # bozuk veri: maç atlanır, iş durmaz
            print(f"{rec['home']} - {rec['away']}: atlandı ({exc})", file=sys.stderr)
            continue
        if row is not None:
            row["kayit_utc"] = IK.iso(fixed_now or dt.datetime.now(dt.timezone.utc))
            rows.append(row)
    waiting = len(todo) - len(rows)
    print(f"{now.astimezone(IK.TSI):%H:%M} TSİ: {len(todo)} maç bakıldı, ilk 11'i açıklanan {len(rows)}, "
          f"bekleyen {waiting}. ESPN isteği: {espn.calls}.")
    if not rows:
        return []
    text = [line for r in rows for line in describe(r)]
    print("\n".join(text))
    out = Path(args.cikti) / f"{now.astimezone(IK.TSI):%Y-%m-%d}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("a", encoding="utf-8") as fh:
        fh.write(f"## {now.astimezone(IK.TSI):%H:%M} TSİ\n\n" + "\n".join(text) + "\n")
    _ISLENEN.update(r["id"] for r in rows)
    if args.defter:
        ledger.append("kadro", rows)
    return rows


def _load_refs() -> list[dict] | None:
    path = ROOT / "data" / "global_odds" / "latest" / "references.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return list(data.get("references") or []) if isinstance(data, dict) else list(data)


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--kok", type=Path, default=ROOT / "data" / "ileri_kayit", help="ileri kayıt defteri")
    ap.add_argument("--cikti", type=Path, default=OUT, help="Markdown özetlerin klasörü")
    ap.add_argument("--ufuk", type=int, default=UFUK_DK, help="başlamasına kaç dakikadan az kalan maçlara bakılır")
    ap.add_argument("--defter", action="store_true", help="sonucu data/ileri_kayit/*/kadro.jsonl defterine ekle")
    ap.add_argument("--dongu", type=float, default=0, help="N dakikada bir tekrarla (0 = bir kez)")
    ap.add_argument("--git-pull", action="store_true", help="her turdan önce git pull (güncel defter ve fiyatlar)")
    ap.add_argument("--bekleyen", action="store_true",
                    help="ağa çıkmadan yalnız bakılacak maç var mı: sayıyı yazar, varsa 0, yoksa 1 ile çıkar "
                         "(oran-tazele döngüsü işi boşuna başlatmasın diye)")
    return ap


def main(argv: list[str] | None = None, now: dt.datetime | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.bekleyen:
        n = len(candidates(IK.Ledger(args.kok), now or dt.datetime.now(dt.timezone.utc), args.ufuk))
        print(n)
        return 0 if n else 1
    if args.dongu <= 0:
        run_once(args)
        return 0
    print(f"Her {args.dongu:g} dakikada bir bakılacak; durdurmak için Ctrl+C.")
    try:
        while True:
            try:
                run_once(args)
            except Exception as exc:  # noqa: BLE001 - döngü tek bir hatada durmasın
                print(f"hata: {exc}", file=sys.stderr)
            time.sleep(args.dongu * 60)
    except KeyboardInterrupt:
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
