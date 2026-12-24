#!/usr/bin/env python3
"""Yerel oran kaydı: Nesine bülteninin MS, 2,5 Alt/Üst, İY ve İY/MS oranlarını gün içinde sık aralıkla kaydet.

Neden yerelde: GitHub sunucuları saatte bir çalışır ve gecikebilir; Nesine oranı gün içinde değişir. Bu betik
Ramazan'ın bilgisayarında (Türkiye'den Nesine'ye erişim sorunsuz) birkaç dakikada bir çalışır ve yalnız **değişen**
oranları yazar.

Kayıt biçimi ``data/ileri_kayit`` defteriyle aynı (``evaluation/ileri_kayit.Ledger``): ``<kök>/<YYYY-AA>/fiyatlar.jsonl``,
satır başına ``id, kayit_utc, fetched_utc, kaynak, kickoff_utc, x12, ou25`` (+ ``nesine_kod, home, away, lig, oranlar``).
``x12`` = [MS 1, MS X, MS 2], ``ou25`` = [2,5 Üst, 2,5 Alt], ``iy`` = [İY 1, İY X, İY 2], ``iyms`` = 9 İY/MS oranı
(sıra 1/1 1/0 1/2 0/1 0/0 0/2 2/1 2/0 2/2). Bültendeki önümüzdeki 7 günün maçları yazılır (``--ufuk``). Maç ileri
kayıt defterinde varsa (önce ``git pull``)
aynı ``id`` kullanılır, böylece iki kayıt birleştirilebilir; yoksa ``id`` Nesine adlarından üretilir ve
``eslesme`` alanı ``yok`` olur.

``--keskin`` verilirse depodaki ``data/global_odds/latest/references.json``'un (GitHub işi tazeler) eşleşen maç
fiyatları da değiştikçe aynı dosyaya yazılır (``kaynak`` alanı kaynağı söyler). ``--git-pull`` her turdan önce
depoyu günceller.

``--git-push`` her turda değişen Nesine oranlarını ``data/nesine_kayit`` altına da yazar (kısa biçim:
``quantfoot/evaluation/nesine_kayit.py``; bültendeki bütün pazarlar ``p`` alanında, ``--ana-pazar`` ile yalnız
MS, 2,5, İY, İY/MS), yalnız o klasörü commit edip GitHub'a gönderir; haftalık karne ve Nesine
uyarısı bu kaydı kullanır. Gönderim başarısız olursa döngü durmaz; commit bilgisayarda kalır, sonraki turda yeniden
gönderilir.

Tur aralığı: ``--dongu`` dakikada bir; ayrıca bir maçın başlamasına ``--kapanis-dk`` dakika kala ek tur atılır (kapanış
oranı tam yakalansın diye). İki tur arası en az 2 dakika; Nesine'ye saatte en çok ~10 istek gider.

Kullanım::

    python scripts/oran_kaydi.py                       # bir kez kaydet
    python scripts/oran_kaydi.py --dongu 10            # 10 dakikada bir, Ctrl+C ile dur
    python scripts/oran_kaydi.py --dongu 10 --git-pull --keskin
    python scripts/oran_kaydi.py --dongu 10 --git-pull --git-push --keskin --log tahminler/oran_kaydi.log

Windows'ta pencere açmadan arka planda: ``scripts/oran_kaydi_arkaplan.ps1``. Varsayılan kök ``tahminler/oran_kaydi`` (git'e girmez). Kurulum: docs/ORAN_KAYDI.md.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
for p in (ROOT / "src", ROOT / "scripts"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from quantfoot.data.fixture_scope import excluded
from quantfoot.evaluation import ileri_kayit as IK  # noqa: E402
from quantfoot.evaluation import nesine_kayit as NK  # noqa: E402

DEFAULT_ROOT = ROOT / "tahminler" / "oran_kaydi"
UFUK_H = 168         # başlamasına bundan çok kalan maç yazılmaz (bültenin en uzak maçı genelde bir hafta içinde)
KAPANIS_DK = 3       # maç başlamasına bu kadar dakika kala ek tur (0 = kapalı)
EN_AZ_ARA_DK = 2     # iki tur arası en az (Nesine'ye yük)
GIT_DIR = "data/nesine_kayit"
EK_DIR = "data/ev_toplama"       # scripts/ev_toplama.py'nin yazdığı ek veriler (sonuçlar, kapanış teyidi)
GIT_DIRS = (GIT_DIR, EK_DIR)
EK_TIMEOUT = 300
GIT_TIMEOUT = 120
# Windows'ta pythonw (pencere yok) altında git her çağrıldığında konsol penceresi açılmasın.
NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0) if os.name == "nt" else 0


def nesine_rows(matches: list[dict], records: list[dict], now: dt.datetime, ufuk_h: float = UFUK_H) -> list[dict]:
    """Bülten maçları -> defter satırları (henüz başlamamış ve ``ufuk_h`` içinde başlayacak olanlar)."""
    import gunun_maclari as G
    import ileri_kayit as IKS

    stamp = IK.iso(now)
    out = []
    for m in matches:
        if excluded(m):
            continue
        ko = m.get("kickoff_utc")
        try:
            hours = (IK.utc(ko) - now).total_seconds() / 3600
        except (TypeError, ValueError):
            continue
        if not 0 < hours <= ufuk_h:
            continue
        odds = m.get("odds") or {}
        yari = m.get("yari_odds") or {}
        x12 = [odds.get(k) for k in ("MS 1", "MS X", "MS 2")]
        ou = [odds.get("2,5 Üst"), odds.get("2,5 Alt")]
        iy = [yari.get(k) for k in ("İY 1", "İY X", "İY 2")]
        iyms = [yari.get(f"İY/MS {k}") for k in NK.HTFT_ORDER]
        rec = None
        near = [r for r in records if abs((IK.utc(r["kickoff_utc"]) - IK.utc(ko)).total_seconds()) <= G.MAX_GAP_MINUTES * 60]
        for r in near:
            if IKS._pair_bulten(r, [m]) is not None:
                rec = r
                break
        mid = rec["id"] if rec else f"{IK.utc(ko):%Y%m%d%H%M}-{G._slug(str(m.get('home')))}-{G._slug(str(m.get('away')))}"
        out.append({"id": mid, "eslesme": "ileri_kayit" if rec else "yok", "kayit_utc": stamp, "fetched_utc": stamp,
                    "kaynak": "Nesine", "kickoff_utc": IK.iso(IK.utc(ko)), "nesine_kod": m.get("code"),
                    "home": m.get("home"), "away": m.get("away"), "lig": m.get("league"),
                    "x12": x12 if all(x12) else None, "ou25": ou if all(ou) else None,
                    "iy": iy if all(iy) else None, "iyms": iyms if all(iyms) else None,
                    "oranlar": {k: v for k, v in sorted({**odds, **yari}.items())}})
    return out


def diger_maclar(payload: dict, bilinen: set) -> list[dict]:
    """Bültende olup MS ya da 2,5 oranı açık olmadığı için ``parse_prebulten``'in atladığı futbol maçları (yalnız
    kimlik ve başlama; tüm pazarlarını kaydetmek için)."""
    from quantfoot.markets import nesine_deger as nd

    ligler = nd.league_names(payload)
    out = []
    for e in ((payload or {}).get("sg") or {}).get("EA") or []:
        if excluded(e) or excluded({"league": ligler.get(str(e.get("LC")))}):
            continue
        if e.get("TYPE") not in (1, None) or e.get("C") is None or e.get("C") in bilinen:
            continue
        ko = nd._parse_time(e.get("ESD")) or nd._parse_time(f"{e.get('D', '')}T{e.get('T', '')}")
        out.append({"code": e.get("C"), "home": e.get("HN"), "away": e.get("AN"),
                    "league": e.get("LN") or ligler.get(str(e.get("LC"))),
                    "kickoff_utc": ko.isoformat() if ko else None, "odds": {}})
    return out


def sharp_rows(nes: list[dict], refs: list[dict]) -> list[dict]:
    """Nesine'de eşleşen maçların keskin fiyatları (references.json), defter biçiminde."""
    import gunun_maclari as G
    import ileri_kayit as IKS

    by_id = {r["id"]: r for r in nes if r["eslesme"] == "ileri_kayit"}
    out = []
    if not by_id:
        return out
    for group in G.group_references(refs):
        candidates = [{"id": r["id"], "home": r["home"], "away": r["away"], "kickoff_utc": r["kickoff_utc"]}
                      for r in by_id.values()]
        rec = IKS._find_record(group, candidates)
        if rec is None:
            continue
        n = by_id[rec["id"]]
        p = IKS._latest_prices(group, IK.utc(n["kayit_utc"]), n["kickoff_utc"])
        if p.get("x12"):
            out.append({"id": rec["id"], "kayit_utc": n["kayit_utc"], "kickoff_utc": n["kickoff_utc"], **p})
    return out


def _key(row: dict) -> tuple:
    # Nesine satırı maç koduyla tanınır: uzak maç önce adlardan üretilen kimlikle yazılır, ileri kayda girince kimliği
    # değişir; kod değişmez (aynı oran iki kez yazılmaz).
    if row["kaynak"] == "Nesine" and row.get("nesine_kod") is not None:
        return (row["nesine_kod"], row["kaynak"])
    return (row["id"], row["kaynak"])


def _sig(row: dict) -> str:
    signature = [row.get("x12"), row.get("ou25"), row.get("oranlar"),
                 None if row["kaynak"] == "Nesine" else row.get("fetched_utc"), row.get("kickoff_utc")]
    if row["kaynak"] != "Nesine":
        signature.extend(row.get(key) for key in ("x12_kickoff_utc", "ou25_kickoff_utc", "ou25_fetched_utc"))
    return json.dumps(signature, sort_keys=True)


class Recorder:
    """Son yazılan fiyatı bilir; yalnız değişen satırları ekler."""

    def __init__(self, root: Path):
        self.ledger = IK.Ledger(root)
        self.last: dict[tuple, str] = {}
        for r in self.ledger.read("fiyatlar"):
            self.last[_key(r)] = _sig(r)

    def add(self, rows: list[dict]) -> int:
        new = [r for r in rows if self.last.get(_key(r)) != _sig(r)]
        self.son = new
        if new:
            self.ledger.append("fiyatlar", new)
            for r in new:
                self.last[_key(r)] = _sig(r)
        return len(new)


# ------------------------------------------------------------------------------------------------ git
def _git(*args: str, timeout: int = GIT_TIMEOUT, env: dict | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True, timeout=timeout,
                          encoding="utf-8", errors="replace", env=env, creationflags=NO_WINDOW, check=False)


def _git_env() -> dict:
    # Kimlik bilgisi yoksa git terminalde soru sorup döngüyü dondurmasın; hata verip devam edilsin.
    return {**os.environ, "GIT_TERMINAL_PROMPT": "0", "GCM_INTERACTIVE": "never"}


def git_pull(push: bool) -> str | None:
    """Depoyu güncelle. ``push`` açıkken bilgisayarda gönderilmemiş kayıt commit'i olabilir: rebase ile çekilir."""
    args = ["pull", "-q", "--rebase", "--autostash", "origin", "main"] if push else ["pull", "-q", "--ff-only"]
    try:
        r = _git(*args, env=_git_env())
    except (OSError, subprocess.TimeoutExpired) as exc:
        return f"git pull: {type(exc).__name__}"
    if r.returncode != 0:
        if push:
            _git("rebase", "--abort")
        lines = (r.stderr or r.stdout).strip().splitlines()
        return "git pull başarısız" + (f": {lines[-1][:200]}" if lines else "")
    # --autostash yerel değişikliği geri koyarken çakışırsa git yine 0 döner; çakışma işaretli dosyayla sürme.
    cakisan = _git("diff", "--name-only", "--diff-filter=U").stdout.split()
    if cakisan:
        return "git pull: yerel değişiklik çakıştı: " + ", ".join(cakisan)[:200]
    return None


def _kayit_disi_dosyalar() -> list[str]:
    """Gönderilmemiş commit'lerin dokunduğu, kayıt klasörleri dışındaki dosyalar."""
    r = _git("log", "--format=", "--name-only", "origin/main..HEAD")
    if r.returncode != 0:
        raise OSError((r.stderr or "git log").strip()[:200])
    return sorted({f for f in r.stdout.splitlines() if f and not f.startswith(tuple(f"{d}/" for d in GIT_DIRS))})


def git_gonder(now: dt.datetime, deneme: int = 3) -> str:
    """``data/nesine_kayit`` ve ``data/ev_toplama``'yı commit edip GitHub'a gönderir. Sonuç: "gönderildi", "değişiklik yok" ya da hata."""
    try:
        branch = _git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
        if branch != "main":
            return f"gönderilmedi: depo '{branch}' dalında (main olmalı)"
        dirs = [d for d in GIT_DIRS if (ROOT / d).exists()]
        _git("add", "-A", "--", *dirs)
        if _git("diff", "--cached", "--quiet", "--", *dirs).returncode != 0:
            ident = []
            if not _git("config", "user.email").stdout.strip():
                ident = ["-c", "user.name=oran-kaydi", "-c", "user.email=oran-kaydi@users.noreply.github.com"]
            # [skip ci]: her 10 dakikadaki veri commit'i testleri (ci-tests) boşuna çalıştırmasın.
            msg = f"data(nesine-kayit): {now:%Y-%m-%dT%H:%MZ} [skip ci]"
            c = _git(*ident, "commit", "-q", "-m", msg, "--", *dirs)
            if c.returncode != 0:
                return "commit başarısız: " + (c.stderr or c.stdout).strip()[:200]
        ahead = _git("rev-list", "--count", "origin/main..HEAD").stdout.strip()
        if ahead in ("", "0"):
            return "değişiklik yok"
        # Bilgisayarda elle yapılmış başka commit'ler testten ve onaydan geçmeden ana koda gitmesin.
        baska = _kayit_disi_dosyalar()
        if baska:
            return "gönderilmedi: gönderilmemiş commit'lerde kayıt dışı dosya var: " + ", ".join(baska)[:200]
        env = _git_env()
        err = ""
        for i in range(deneme):
            p = _git("push", "-q", "origin", "HEAD:main", env=env)
            if p.returncode == 0:
                return "gönderildi"
            err = (p.stderr or p.stdout).strip()
            # Araya GitHub işleri commit attı: en yeni main'in üstüne al (yalnız kendi klasörlerimize dokunduğumuz
            # için çakışma olmaz) ve yeniden dene.
            if git_pull(push=True):
                break
            time.sleep(3 * (i + 1))
        son = err.splitlines()[-1][:200] if err else ""
        return "gönderilemedi (sonraki turda yeniden denenecek)" + (f": {son}" if son else "")
    except (OSError, subprocess.TimeoutExpired) as exc:
        return f"gönderilemedi: {type(exc).__name__}"


_CCALL_DENENDI = False


def _ccall_eksik_adlari_tamamla(git_kok: Path, eksikler: set[str]) -> dict[str, str]:
    """İsimsiz pazar kimlikleri kalırsa Nesine CCAll.min.js'ten başlıkları bir kez öğrenip ``pazar_adlari.json``'a yazar."""
    global _CCALL_DENENDI
    if _CCALL_DENENDI or not eksikler:
        return {}
    _CCALL_DENENDI = True
    try:
        import requests

        hdr = {"User-Agent": "Mozilla/5.0"}
        hp = requests.get("https://www.nesine.com/iddaa", headers=hdr, timeout=15).text
        urls = re.findall(r"((?:https?:)?//[^\s'\"]+CCAll[^\s'\"]*\.js[^\s'\"]*)", hp)
        if not urls:
            return {}
        url = f"https:{urls[0]}" if urls[0].startswith("//") else urls[0]
        js = requests.get(url, headers=hdr, timeout=20).text
        bulunan = {k: v for k, v in re.findall(r'(?:^|[,{])(\d+):\{Title:"([^"]+)"', js) if k in eksikler}
        if not bulunan:
            return {}
        mevcut = NK.ogrenilen_adlar(git_kok)
        hepsi = {**mevcut, **bulunan}
        git_kok.mkdir(parents=True, exist_ok=True)
        text = json.dumps(dict(sorted(hepsi.items(), key=lambda kv: (len(kv[0]), kv[0]))),
                          ensure_ascii=False, indent=1)
        with (git_kok / NK.PAZAR_ADLARI).open("w", encoding="utf-8", newline="\n") as fh:
            fh.write(text + "\n")
        return bulunan
    except Exception:  # noqa: BLE001 - ağ/ayrıştırma hatası oran kaydını durdurmaz
        return {}


# ------------------------------------------------------------------------------------------------ tur
def run_once(args, rec: Recorder, now: dt.datetime | None = None, payload: dict | None = None,
             ayna: NK.Ayna | None = None) -> dict[str, Any]:
    from quantfoot.markets import nesine_deger as nd

    now = now or dt.datetime.now(dt.timezone.utc)
    canli_bulten = payload is None
    push = bool(getattr(args, "git_push", False))
    if args.git_pull or push:
        if (hata := git_pull(push)):
            print(f"{now.astimezone(IK.TSI):%H:%M} TSİ: {hata}", file=sys.stderr)
    try:
        payload = payload if payload is not None else nd.fetch_prebulten()
    except RuntimeError as exc:
        print(f"{now.astimezone(IK.TSI):%H:%M} TSİ: Nesine okunamadı: {exc}", file=sys.stderr)
        return {"nesine": "hata", "yeni": 0, "baslamalar": []}
    (records,) = IK.Ledger(args.defter).read_canonical("tahminler")
    nes = nesine_rows(nd.parse_prebulten(payload), records, now, args.ufuk)
    n = rec.add(nes)
    k = 0
    if args.keskin:
        refs = nd.load_references(ROOT / "data" / "global_odds" / "latest" / "references.json")
        k = rec.add(sharp_rows(nes, refs))
    out: dict[str, Any] = {"nesine": "tamam", "mac": len(nes), "yeni": n, "keskin": k,
                           "baslamalar": sorted({r["kickoff_utc"] for r in nes})}
    ek = ""
    if ayna is not None:
        pz = NK.tum_pazarlar(payload) if not getattr(args, "ana_pazar", False) else {}
        ayna_rows = list(nes)
        if pz:  # MS/2,5'i kapalı ama başka pazarı açık maçlar da yazılsın
            bilinen = {r.get("nesine_kod") for r in nes}
            ayna_rows += [r for r in nesine_rows(diger_maclar(payload, bilinen), records, now, args.ufuk)
                          if r.get("nesine_kod") in pz]
            ads = NK.pazar_etiketleri(payload)
            ayna_rows = [{**r, "p": pz.get(r.get("nesine_kod")), "ad": ads.get(r.get("nesine_kod"))}
                         for r in ayna_rows]
        out["git_satir"] = ayna.ekle(ayna_rows)
        if canli_bulten and ayna.adsiz:
            eklenen = _ccall_eksik_adlari_tamamla(ayna.root, set(ayna.adsiz))
            if eklenen:
                ayna.adsiz -= set(eklenen)
        ayna.durum_yaz(now, nes, len(nes))
        if ayna.adsiz:
            out["adsiz"] = sorted(ayna.adsiz, key=lambda x: (len(x), x))
            print(f"{now.astimezone(IK.TSI):%H:%M} TSİ: adı bulunamayan pazar kimlikleri: "
                  + ", ".join(out["adsiz"]), file=sys.stderr)
        ayna.arsivle(now)
        if push:
            print(ek_toplama(now), flush=True)
            out["git"] = git_gonder(now)
            ek = f"; GitHub: {out['git_satir']} satır, {out['git']}"
    print(f"{now.astimezone(IK.TSI):%H:%M} TSİ: Nesine {len(nes)} maç, değişen {n} satır yazıldı"
          + (f"; keskin {k} satır" if args.keskin else "") + ek + f" ({args.kok}).", flush=True)
    return out


def ek_toplama(now: dt.datetime) -> str:
    """``scripts/ev_toplama.py``'yi ayrı süreçle çalıştırır (her turda güncel kodla; döngüyü yeniden başlatmak
    gerekmez). Hata ya da zaman aşımı oran kaydını durdurmaz."""
    try:
        # Alt süreç UTF-8 yazsın: okurken UTF-8 çözülüyor (yoksa Windows'ta "TSİ" günlükte "TS�" olur).
        env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "ev_toplama.py")], capture_output=True, text=True,
                           timeout=EK_TIMEOUT, cwd=str(ROOT), creationflags=NO_WINDOW, check=False,
                           encoding="utf-8", errors="replace", env=env)
    except (OSError, subprocess.TimeoutExpired) as exc:
        return f"ek veri: {type(exc).__name__}"
    lines = (r.stdout or "").strip().splitlines() or (r.stderr or "").strip().splitlines()
    son = lines[-1][:300] if lines else ""
    return son if r.returncode == 0 else f"ek veri hata ({r.returncode}): {son}"


def bekleme_sn(now: dt.datetime, baslamalar: list[str], aralik_dk: float, kapanis_dk: float = KAPANIS_DK,
               en_az_dk: float = EN_AZ_ARA_DK) -> float:
    """Sonraki tura kadar beklenecek saniye: normalde ``aralik_dk``; bir maçın başlamasına ``kapanis_dk`` kala
    ek tur (kapanış oranı). İki tur arası en az ``en_az_dk``."""
    nxt = now + dt.timedelta(minutes=aralik_dk)
    if kapanis_dk > 0:
        alt = now + dt.timedelta(minutes=en_az_dk)
        for ko in baslamalar:
            try:
                target = IK.utc(ko) - dt.timedelta(minutes=kapanis_dk)
            except (TypeError, ValueError):
                continue
            if alt <= target < nxt:
                nxt = target
    return max((nxt - now).total_seconds(), 0.0)


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--kok", type=Path, default=DEFAULT_ROOT, help="kayıt klasörü (varsayılan tahminler/oran_kaydi)")
    ap.add_argument("--defter", type=Path, default=ROOT / "data" / "ileri_kayit",
                    help="maç kimliklerinin alındığı ileri kayıt defteri")
    ap.add_argument("--ufuk", type=float, default=UFUK_H, help="başlamasına en çok kaç saat kalan maç yazılır")
    ap.add_argument("--dongu", type=float, default=0, help="N dakikada bir tekrarla (0 = bir kez)")
    ap.add_argument("--keskin", action="store_true", help="references.json'daki keskin fiyatları da yaz")
    ap.add_argument("--git-pull", action="store_true", help="her turdan önce git pull (güncel defter ve fiyatlar)")
    ap.add_argument("--git-push", action="store_true",
                    help=f"değişen Nesine oranlarını {GIT_DIR} altına yazıp GitHub'a gönder (her turda)")
    ap.add_argument("--git-kok", type=Path, default=ROOT / GIT_DIR, help=argparse.SUPPRESS)
    ap.add_argument("--kapanis-dk", type=float, default=KAPANIS_DK,
                    help="maç başlamasına bu kadar dakika kala ek tur (0 = kapalı)")
    ap.add_argument("--ana-pazar", action="store_true",
                    help="GitHub kopyasına yalnız MS, 2,5, İY, İY/MS yaz (tüm pazarları değil; boyut sorun olursa)")
    ap.add_argument("--log", type=Path, help="çıktıyı bu dosyaya ekle (arka planda, pencere yokken)")
    return ap


def _log_ac(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fh = path.open("a", encoding="utf-8", buffering=1)
    sys.stdout = sys.stderr = fh


def tek_kopya(path: Path):
    """Döngü tek kopya çalışsın: kilit dosyası alınamazsa ``None`` (başka kopya çalışıyor)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fh = path.open("a+")
    try:
        if os.name == "nt":
            import msvcrt

            fh.seek(0)
            msvcrt.locking(fh.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl

            fcntl.flock(fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        fh.close()
        return None
    return fh


KOD_YOLLARI = ("scripts/oran_kaydi.py", "scripts/gunun_maclari.py", "scripts/ileri_kayit.py", "src/quantfoot")


def kod_imzasi() -> str | None:
    """Döngünün belleğe yüklediği kodun git imzası (``KOD_YOLLARI``). Veri commit'leri
    değiştirmez; okunamazsa ``None`` (o zaman yeniden başlatma denenmez)."""
    try:
        r = _git("rev-parse", *(f"HEAD:{y}" for y in KOD_YOLLARI))
    except (OSError, subprocess.TimeoutExpired):
        return None
    out = r.stdout.strip()
    return out if r.returncode == 0 and out else None


def yeni_kodla_baslat(argv: list[str]) -> bool:
    """Aynı argümanlarla yeni bir kopya başlatır (``git pull`` döngünün kodunu değiştirdiyse; elle yeniden
    başlatmak gerekmesin). Başlatılamazsa ``False``."""
    flags = 0
    if os.name == "nt":
        flags = NO_WINDOW | getattr(subprocess, "DETACHED_PROCESS", 0) | getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)
    try:
        subprocess.Popen([sys.executable, str(Path(__file__).resolve()), *argv], cwd=str(ROOT), creationflags=flags,
                         stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                         close_fds=True, start_new_session=os.name != "nt")
    except OSError as exc:
        print(f"yeni kodla başlatılamadı: {exc}", file=sys.stderr, flush=True)
        return False
    return True


def cikti_kodlamasi_guvenli() -> None:
    """Türkçe harfler (TSİ, ş, ğ) konsol/boru kodlamasında yoksa betik çökmesin: yazılamayan harf ``?`` olur.
    Çıktı bir boruya gidiyorsa (başka bir program okuyorsa) UTF-8 yazılır."""
    for ad in ("stdout", "stderr"):
        akis = getattr(sys, ad, None)
        if akis is None or not hasattr(akis, "reconfigure"):
            continue
        try:
            if akis.isatty():
                akis.reconfigure(errors="replace")
            else:
                akis.reconfigure(encoding="utf-8", errors="replace")
        except (OSError, ValueError):
            pass


def main(argv: list[str] | None = None) -> int:
    cikti_kodlamasi_guvenli()
    args = build_parser().parse_args(argv)
    kilit = None
    if args.dongu > 0:
        kilit = tek_kopya(Path(args.kok) / ".kilit")
        if kilit is None:
            # Zamanlanmış görevin bekçi tetiği 10 dakikada bir buraya gelir: döngü çalışıyorsa sessizce çık
            # (günlüğe her seferinde satır yazılmasın); döngü çökmüşse kilit boştur ve bu kopya devralır.
            if not args.log:
                print("Kayıt zaten çalışıyor (başka bir kopya); bu kopya çıkıyor.", flush=True)
            return 0
    if args.log:
        _log_ac(args.log)
    rec = Recorder(args.kok)
    ayna = NK.Ayna(args.git_kok) if args.git_push else None
    if args.dongu <= 0:
        return 0 if run_once(args, rec, ayna=ayna)["nesine"] == "tamam" else 2
    print(f"Her {args.dongu:g} dakikada bir kaydedilecek"
          + (f", maç başlamasına {args.kapanis_dk:g} dakika kala ek tur" if args.kapanis_dk > 0 else "")
          + "; durdurmak için Ctrl+C.", flush=True)
    argv = list(sys.argv[1:] if argv is None else argv)
    imza = kod_imzasi() if (args.git_pull or args.git_push) else None
    try:
        while True:
            baslamalar: list[str] = []
            try:
                baslamalar = run_once(args, rec, ayna=ayna).get("baslamalar", [])
            except Exception as exc:  # noqa: BLE001 - döngü tek hatada durmasın
                print(f"hata: {exc}", file=sys.stderr, flush=True)
            if imza and (yeni := kod_imzasi()) and yeni != imza:
                # git pull döngünün kodunu değiştirdi: kilidi bırak, yeni kodla yeni kopya başlat, bu kopya çıksın.
                print("Kod güncellendi; yeni kodla yeniden başlıyor.", flush=True)
                if kilit is not None:
                    kilit.close()
                    kilit = None
                if yeni_kodla_baslat(argv):
                    return 0
                kilit = tek_kopya(Path(args.kok) / ".kilit")
                if kilit is None:  # arada başka kopya kilidi aldı
                    return 0
                imza = yeni
            now = dt.datetime.now(dt.timezone.utc)
            time.sleep(bekleme_sn(now, baslamalar, args.dongu, args.kapanis_dk))
    except KeyboardInterrupt:
        return 0
    finally:
        if kilit is not None:
            kilit.close()


if __name__ == "__main__":
    raise SystemExit(main())
