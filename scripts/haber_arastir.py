"""Önümüzdeki 24 saatin maç haberlerini bilgisayar kapalıyken araştırır (``haber-arastir`` işi).

Uygulamanın araştırmasını (``quantfoot.uygulama.yapay_zeka``) aynı maç listesiyle çalıştırır; yeni bulguları
``data/haber/<gün>.jsonl`` dosyasına ekler. Repo herkese açık olduğu için haber alıntısı yazılmaz, bağlantı yazılır.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from quantfoot.uygulama import motor, otomatik, yapay_zeka, yollar  # noqa: E402

SURE_SN = 20 * 60  # bundan sonra yeni maça başlanmaz; kalan bir sonraki saatte sürer
TSI = dt.timezone(dt.timedelta(hours=3))


def maclar(now: dt.datetime) -> list[dict[str, Any]]:
    bugun = now.astimezone(TSI).date()
    son = (now + dt.timedelta(hours=otomatik.PENCERE_SA)).isoformat()
    satirlar = [s for g in (0, 1) for s in motor.gun_listesi(bugun + dt.timedelta(days=g), now)["maclar"]]
    return sorted((s for s in satirlar if s["baslama_utc"] <= son), key=lambda s: s["baslama_utc"])


def calistir(satirlar: list[dict[str, Any]], now: dt.datetime) -> tuple[int, int]:
    """(yeni kayıt, hata) sayısı."""
    t0 = time.monotonic()

    def bir(s: dict[str, Any]) -> bool | None:
        if time.monotonic() - t0 > SURE_SN:
            return False
        try:
            return yapay_zeka.arastir(s, now)
        except Exception as exc:  # noqa: BLE001 - bir maç düşse de öbürleri sürer
            print(f"::warning::{s['ev']} - {s['dep']}: {type(exc).__name__}: {str(exc)[:150]}")
            return None

    with ThreadPoolExecutor(yapay_zeka.ES_ZAMANLI) as ex:
        sonuc = list(ex.map(bir, satirlar))
    yeni = yollar.durum_klasoru() / "yapay_zeka" / "kayit.jsonl"
    if any(sonuc):
        yapay_zeka.SUNUCU.mkdir(parents=True, exist_ok=True)
        with (yapay_zeka.SUNUCU / f"{now.date()}.jsonl").open("a", encoding="utf-8", newline="\n") as f:
            for satir in yeni.read_text(encoding="utf-8").splitlines():
                k = json.loads(satir)
                k["bilgiler"] = [{a: v for a, v in b.items() if a != "alinti"} for b in k["bilgiler"]]
                f.write(json.dumps(k, ensure_ascii=False) + "\n")
    return sonuc.count(True), sonuc.count(None)


def main() -> int:
    if not yapay_zeka.anahtar():
        print("::warning::NVIDIA_API_KEY secret'ı yok; haber araştırması yapılmadı.")
        return 0
    now = dt.datetime.now(dt.timezone.utc)
    with tempfile.TemporaryDirectory() as gecici:
        os.environ["FUTBOL_DEHASI_VERI"] = gecici
        satirlar = maclar(now)
        yeni, hata = calistir(satirlar, now)
    print(f"{len(satirlar)} maç, {yeni} yeni araştırma, {hata} hata")
    return 1 if hata and not yeni else 0


if __name__ == "__main__":
    raise SystemExit(main())
