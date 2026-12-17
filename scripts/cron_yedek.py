#!/usr/bin/env python3
"""Zamanlanmış işlerin yedeği: GitHub cron'u başlatmadıysa işi workflow_dispatch ile başlat.

Neden: GitHub zamanlanmış işleri yoğunlukta geciktiriyor ve çoğunu hiç başlatmıyor. 11 Ara'da global-odds'un
15 cron'undan 4'ü çalıştı; ilk11-guncelle'nin 15 dakikalık cron'u ilk 80 dakikada bir kez bile başlamadı;
ileri-kayit'in :47 cron'u gün boyu hiç başlamadı. oran-tazele döngüsü kendini yeniden başlattığı için güvenilir;
bu betik o döngüden saatte bir çağrılır ve aşağıdaki işlerden son çalıştırması (başarısız da olsa, sıradaki ya
da süren de olsa) ``saat`` değerinden eski olanı başlatır. Böylece hiçbir iş tasarlanandan sık çalışmaz:
global-odds'un tam çekimi (The Odds API kotası) cron'la günde 4 kez tasarlanmıştır, yedek en fazla 6 saatte bir.
global-odds'ta çalıştırma yaşı yerine son tam çekimin saatine bakılır (``TAM_ISARET``): hafif cron çalıştırmaları
tam çekim yapmaz ama çalıştırma olarak görünür.

Haftalık işler (``HAFTALIK``) saat yaşına değil takvime bakar: haftanın belirtilen gününde belirtilen UTC saatinden
sonra o eşikten beri başlamış (iptal edilmemiş) bir çalıştırma yoksa başlatılır. Başarısız çalıştırma da sayılır ama
eşikten sonra en fazla ``HAFTALIK_DENEME`` kez denenir: haftalık karne pazartesi sabahı mutlaka üretilsin, bozuksa
da bütün hafta saatte bir boşuna çalışmasın.

Kullanım (GitHub Actions içinde, GH_TOKEN ve GITHUB_REPOSITORY ortamda)::

    python scripts/cron_yedek.py            # gerekeni başlat
    python scripts/cron_yedek.py --kuru     # yalnız yaz, başlatma
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Callable, Iterable, Mapping

ROOT = Path(__file__).resolve().parents[1]

# iş akışı dosyası -> en fazla kaç saatte bir çalışmalı
YEDEK: dict[str, float] = {
    "global-odds.yml": 6.0,   # tam çekim: yeni maç satırları, Pinnacle, yerel Elo
    "xg-guncelle.yml": 26.0,  # günlük Understat xG
    "faz6-golge.yml": 26.0,   # günlük Faz 6 gölge motor paketi (saatlik ileri-kayit önbellekten okur)
    "arsiv-guncelle.yml": 26.0,  # günlük oynanan maçlar -> data/matches.csv (modellerin eğitim arşivi)
}

# iş akışı dosyası -> (haftanın günü: pazartesi 0, UTC saat, dakika): bu andan sonra o hafta bir kez çalışmalı
HAFTALIK: dict[str, tuple[int, int, int]] = {
    "haftalik-karne.yml": (0, 2, 30),   # pazartesi 05:30 TSİ; dosya 08:00 TSİ'den önce hazır olmalı
}
HAFTALIK_DENEME = 3
RADAR = "poly-para-akisi.yml"

# iş akışı -> (çıktı dosyası, alan): son TAM çalıştırmanın saati. global-odds'un hafif cron'ları (yalnız yakın maçlar,
# günde ~12 kez) da global-odds çalıştırması olarak görünür; çalıştırma yaşına bakılırsa tam çekim hiç kaçırılmamış
# sayılır. Bu işlerde yedek, son tam çekimin saatine bakar (fetch_global_odds.py hafif çalıştırmada alanı korur).
TAM_ISARET: dict[str, tuple[Path, str]] = {
    "global-odds.yml": (ROOT / "data" / "global_odds" / "latest" / "references.json", "full_utc"),
}


def _utc(s: str) -> dt.datetime:
    return dt.datetime.fromisoformat(str(s).replace("Z", "+00:00")).astimezone(dt.timezone.utc)


def gerekli(runs: Iterable[Mapping], now: dt.datetime, saat: float) -> bool:
    """Son çalıştırma ``saat``'ten eskiyse (ya da hiç yoksa) True. İptal edilenler sayılmaz; sıradaki/süren sayılır."""
    son = None
    for r in runs:
        if r.get("conclusion") == "cancelled":
            continue
        try:
            t = _utc(r.get("run_started_at") or r.get("created_at"))
        except (TypeError, ValueError):
            continue
        son = t if son is None or t > son else son
    return son is None or (now - son).total_seconds() > saat * 3600


def son_tam_oku(wf: str) -> dt.datetime | None:
    """``TAM_ISARET``'teki dosyadan son tam çalıştırmanın saati; okunamazsa None."""
    path, alan = TAM_ISARET[wf]
    try:
        return _utc(json.loads(path.read_text(encoding="utf-8"))[alan])
    except (OSError, ValueError, KeyError, TypeError):
        return None


def tam_gerekli(runs: Iterable[Mapping], now: dt.datetime, saat: float, son_tam: dt.datetime | None) -> bool:
    """Son tam çalıştırma ``saat``'ten eskiyse True; ama sırada/süren bir çalıştırma varsa ya da yedek (elle başlatma)
    son ``saat`` içinde zaten başlattıysa False. Böylece tam çekim başarısız kalsa bile yedek en fazla ``saat``'te bir
    başlatır."""
    if son_tam is not None and (now - son_tam).total_seconds() <= saat * 3600:
        return False
    for r in runs:
        if r.get("conclusion") == "cancelled":
            continue
        if r.get("status") not in (None, "completed") or (r.get("status") is None and r.get("conclusion") is None):
            return False  # sırada ya da sürüyor: çift başlatma olmasın
        if r.get("event") != "workflow_dispatch":
            continue
        try:
            t = _utc(r.get("run_started_at") or r.get("created_at"))
        except (TypeError, ValueError):
            continue
        if (now - t).total_seconds() <= saat * 3600:
            return False
    return True


def son_esik(now: dt.datetime, gun: int, saat: int, dakika: int) -> dt.datetime:
    """``now``'dan önceki (ya da ona eşit) en son haftalık eşik anı (UTC)."""
    now = now.astimezone(dt.timezone.utc)
    esik = (now - dt.timedelta(days=(now.weekday() - gun) % 7)).replace(hour=saat, minute=dakika, second=0,
                                                                         microsecond=0)
    return esik if esik <= now else esik - dt.timedelta(days=7)


def haftalik_gerekli(runs: Iterable[Mapping], now: dt.datetime, gun: int, saat: int, dakika: int,
                     deneme: int = HAFTALIK_DENEME) -> bool:
    """Son eşikten beri başarılı, sıradaki ya da süren çalıştırma yoksa ve deneme hakkı bitmediyse True."""
    esik = son_esik(now, gun, saat, dakika)
    sonra = []
    for r in runs:
        if r.get("conclusion") == "cancelled":
            continue
        try:
            t = _utc(r.get("run_started_at") or r.get("created_at"))
        except (TypeError, ValueError):
            continue
        if t >= esik:
            sonra.append(r)
    if any(r.get("conclusion") in (None, "success") for r in sonra):
        return False
    return len(sonra) < deneme


def _gh(args: list[str]) -> str:
    return subprocess.run(["gh", *args], check=True, capture_output=True, text=True, timeout=60).stdout


def son_calistirmalar(repo: str, wf: str, gh: Callable[[list[str]], str] = _gh) -> list[dict]:
    out = gh(["api", f"repos/{repo}/actions/workflows/{wf}/runs?per_page=10"])
    return list(json.loads(out).get("workflow_runs") or [])


def main(argv: list[str] | None = None, now: dt.datetime | None = None,
         gh: Callable[[list[str]], str] = _gh,
         son_tam: Callable[[str], dt.datetime | None] = son_tam_oku) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY", ""))
    ap.add_argument("--radar-only", action="store_true", help="yalnız Polymarket radarını kontrol et")
    ap.add_argument("--kuru", action="store_true", help="başlatma, yalnız ne yapılacağını yaz")
    args = ap.parse_args(argv)
    now = now or dt.datetime.now(dt.timezone.utc)
    if not args.repo:
        print("repo bilinmiyor (GITHUB_REPOSITORY ya da --repo)", file=sys.stderr)
        return 2
    isler = [(wf, lambda runs, saat=saat: gerekli(runs, now, saat), f"son {saat:g} saatte çalışmış",
              f"{saat:g} saattir çalışmamış") for wf, saat in YEDEK.items() if wf not in TAM_ISARET]
    isler += [(wf, lambda runs, wf=wf, saat=saat: tam_gerekli(runs, now, saat, son_tam(wf)),
               f"son {saat:g} saatte tam çalışmış ya da sırada", f"{saat:g} saattir tam çalışmamış")
              for wf, saat in YEDEK.items() if wf in TAM_ISARET]
    isler += [(wf, lambda runs, z=z: haftalik_gerekli(runs, now, *z), "bu haftanın çalıştırması var",
               "bu hafta çalışmamış") for wf, z in HAFTALIK.items()]
    if args.radar_only:
        def radar_needed(runs):
            return (not any(r.get("status") in {"queued", "in_progress", "waiting", "pending", "requested"}
                            for r in runs)
                    and gerekli(runs, now, 0.5))

        isler = [(RADAR, radar_needed, "son 30 dakikada denenmiş ya da sırada", "30 dakikadır taranmamış")]
    for wf, kontrol, tamam, neden in isler:
        try:
            runs = son_calistirmalar(args.repo, wf, gh)
        except (subprocess.SubprocessError, OSError, ValueError) as exc:
            print(f"{wf}: okunamadı ({exc}); atlandı")
            continue
        if not kontrol(runs):
            print(f"{wf}: {tamam}")
            continue
        if args.kuru:
            print(f"{wf}: başlatılmalı (kuru)")
            continue
        try:
            gh(["workflow", "run", wf, "--ref", "main", "--repo", args.repo])
            print(f"{wf}: {neden}, başlatıldı")
        except (subprocess.SubprocessError, OSError) as exc:
            print(f"{wf}: başlatılamadı ({exc})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
