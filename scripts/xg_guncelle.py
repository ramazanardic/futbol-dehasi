"""Understat'tan ücretsiz maç xG'sini çek -> data/xg/understat_maclar.csv.gz (bkz. quantfoot.data.xg_arsiv).

    python scripts/xg_guncelle.py                    # bu sezon + geçen sezon (günlük güncelleme)
    python scripts/xg_guncelle.py --hepsi            # 2020/21'den bugüne tüm sezonlar (veri başlangıcı)
    python scripts/xg_guncelle.py --sezon 2023 2024 --lig EPL RFPL
    python scripts/xg_guncelle.py --arsiv --sezon        # yalnız worldfootballR arşivi (Understat kapalıyken)

--arsiv: Understat şutlarının worldfootballR_data GitHub sürümündeki arşivini de indirir (pyreadr gerekir).

İstekler arasında varsayılan 3 sn beklenir. GitHub Actions'ta .github/workflows/xg-guncelle.yml çalıştırır.
Erişilemeyen lig-sezon atlanır, eski satırlar korunur. Hiçbir Understat lig-sezonu okunamazsa komut 1 koduyla çıkar
(GitHub Actions'ta iş kırmızı görünür; arşivden gelen satırlar yine kaydedilir).
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from quantfoot.data.xg_arsiv import FIRST_SEASON, LEAGUES, XG_FILE, current_season, read_xg, update  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--hepsi", action="store_true", help=f"{FIRST_SEASON}'ten bu sezona tüm sezonlar")
    ap.add_argument("--sezon", type=int, nargs="*", help="sezon başlangıç yılları (2025 = 2025/26)")
    ap.add_argument("--lig", nargs="*", choices=sorted(LEAGUES), help="Understat lig kodları")
    ap.add_argument("--arsiv", action="store_true", help="worldfootballR arşivini de indir (geçmiş, pyreadr)")
    ap.add_argument("--bekle", type=float, default=3.0, help="istekler arası saniye")
    ap.add_argument("--bakimda-uyar", action="store_true",
                    help="Understat genel bakımdaysa ve mevcut arşiv sağlamsa uyarı verip 0 ile çık")
    args = ap.parse_args(argv)
    now = current_season()
    seasons = args.sezon if args.sezon is not None else (list(range(FIRST_SEASON, now + 1)) if args.hepsi else [now - 1, now])
    res = update(seasons, args.lig or tuple(LEAGUES), pause_s=args.bekle, arsiv=args.arsiv)
    print(json.dumps(res, ensure_ascii=False, indent=1))
    ok = sum(1 for v in res["durum"].values() if v.startswith("tamam"))
    print(f"Başarılı lig-sezon: {ok}/{len(res['durum'])}")
    if not basarili(res["durum"]):
        if args.bakimda_uyar and bakimda_mi(res["durum"]) and XG_FILE.exists() and XG_FILE.stat().st_size > 0:
            son = max((r["tarih"] for r in read_xg()), default="yok")
            print(f"::warning title=xg-guncelle::Understat bakımda; mevcut arşiv korundu, son maçı {son}. "
                  "Güncel gerçek xG football-data dosyasından okunur (arsiv-guncelle)")
            return 0
        print("::error title=xg-guncelle::Understat'tan hiçbir lig-sezon okunamadı; xG verisi güncellenmedi "
              "(eski satırlar korundu)")
        return 1
    return 0


def bakimda_mi(durum: dict[str, str]) -> bool:
    """Understat'ın tüm lig-sezonları bakım/kesinti sayfası döndürdüyse True."""
    understat = [v for k, v in durum.items() if not k.endswith("/arsiv")]
    if not understat or any(v.startswith("tamam") for v in understat):
        return False
    imzalar = ("/css/errors.css", "HTTP 502", "HTTP 503", "HTTP 504", "[bakım sayfası]")
    return all(any(imza in v for imza in imzalar) for v in understat)


def basarili(durum: dict[str, str]) -> bool:
    """İstenen Understat lig-sezonlarından en az biri okunduysa True. Yalnız arşiv istendiyse (``--sezon`` boş)
    arşivden en az bir lig yeterli. worldfootballR arşivi durağan olduğundan Understat kapalıyken onu okumak güncel
    veri getirmez; iş başarılı sayılmaz."""
    understat = [v for k, v in durum.items() if not k.endswith("/arsiv")]
    secilen = understat if understat else list(durum.values())
    return any(v.startswith("tamam") for v in secilen)


if __name__ == "__main__":
    raise SystemExit(main())
