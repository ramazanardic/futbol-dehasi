#!/usr/bin/env python3
"""Anlık Nesine gecikme uyarısı: bir tur (bülten + taze borsa fiyatı → aday → bildirim → deftere kayıt).

    python scripts/nesine_uyari.py                 # canlı: Nesine + Smarkets + Matchbook, bildirim gönderir
    python scripts/nesine_uyari.py --kuru          # bildirim ve kayıt yok, adayları yazar
    python scripts/nesine_uyari.py --bulten b.json --referans r.json --kuru   # kayıtlı dosyalarla
    python scripts/nesine_uyari.py --coklu-kaynak --ek-pazarlar               # çoklu kaynak kapısı + İY/KG/3.5

``nesine-uyari`` iş akışı bunu 10 dakikada bir çalıştırır. Kural ve eşik: ``src/quantfoot/markets/nesine_uyari.py``.

Bildirim yolları (ikisi de ücretsiz):
- GitHub: ``GH_TOKEN`` (ya da ``GITHUB_TOKEN``) ve ``GITHUB_REPOSITORY`` varsa repodaki "Nesine gecikme uyarıları"
  konusuna (issue) yorum yazılır, repo sahibi etiketlenir; GitHub mobil uygulaması bildirim gönderir. Konu yoksa
  açılır. Konu kapatılırsa bildirim durur (uyarılar deftere yazılmaya devam eder); yeniden açılınca sürer.
- Telegram (isteğe bağlı): ``TELEGRAM_BOT_TOKEN`` ve ``TELEGRAM_CHAT_ID`` tanımlıysa aynı uyarı oraya da gider
  (kurulum: ``docs/NESINE_UYARI.md``).

Aynı maç ve seçim bir kez bildirilir: defterdeki ``uyari.jsonl`` ve konudaki gizli işaretler birlikte kontrol edilir.

Nesine bülteni okunamazsa Ramazan'ın bilgisayarının GitHub'a gönderdiği sık kayıt (``data/nesine_kayit``, son tur en çok
20 dakika önce) yedek olarak kullanılır; o da yoksa tur eskisi gibi hata verir.
Firecrawl ya da ücretli servis kullanılmaz.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
import time
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
for p in (ROOT / "src", ROOT / "scripts"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from quantfoot.evaluation import ileri_kayit as IK  # noqa: E402
from quantfoot.evaluation import nesine_kayit as NK  # noqa: E402
from quantfoot.markets import nesine_deger as nd  # noqa: E402
from quantfoot.markets import nesine_uyari as NU  # noqa: E402

KONU = "Nesine gecikme uyarıları"
API = "https://api.github.com"
KONU_GOVDE = (
    "Bu konu otomatik açıldı. `nesine-uyari` iş akışı 10 dakikada bir Nesine oranlarını borsa (Smarkets, Matchbook) "
    "adil oranıyla karşılaştırır; Nesine oranı adil oranı %4 ya da daha fazla geçince buraya yorum yazar.\n\n"
    "- Aynı maç ve seçim bir kez bildirilir.\n- Bildirimleri durdurmak için bu konuyu kapat; açınca yeniden başlar.\n"
    "- Kural ve gerekçe: `docs/NESINE_UYARI.md`. Bahis tavsiyesi değildir; hiçbir seçim garanti değildir.")


# ------------------------------------------------------------------------------------------------ GitHub
class GitHub:
    def __init__(self, repo: str, token: str, session=None):
        import requests

        self.repo, self.s = repo, session or requests.Session()
        self.s.headers.update({"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json",
                               "X-GitHub-Api-Version": "2022-11-28"})

    def _get(self, path: str, **params) -> Any:
        r = self.s.get(f"{API}{path}", params=params, timeout=30)
        r.raise_for_status()
        return r.json()

    def konu(self, bahset: str | None) -> dict:
        """"Nesine gecikme uyarıları" konusu (açık ya da kapalı); yoksa açar."""
        for page in range(1, 6):
            got = self._get(f"/repos/{self.repo}/issues", state="all", per_page=100, page=page,
                            sort="created", direction="asc")
            for it in got:
                if it.get("title") == KONU and "pull_request" not in it:
                    return it
            if len(got) < 100:
                break
        body = (f"@{bahset} " if bahset else "") + KONU_GOVDE
        r = self.s.post(f"{API}/repos/{self.repo}/issues", json={"title": KONU, "body": body}, timeout=30)
        r.raise_for_status()
        return r.json()

    def yorumlar(self, number: int) -> list[str]:
        out: list[str] = []
        for page in range(1, 21):
            got = self._get(f"/repos/{self.repo}/issues/{number}/comments", per_page=100, page=page)
            out += [str(c.get("body") or "") for c in got]
            if len(got) < 100:
                break
        return out

    def yorum(self, number: int, body: str) -> None:
        r = self.s.post(f"{API}/repos/{self.repo}/issues/{number}/comments", json={"body": body}, timeout=30)
        r.raise_for_status()


def telegram(text: str, token: str, chat_id: str, session=None) -> None:
    import requests

    s = session or requests
    r = s.post(f"https://api.telegram.org/bot{token}/sendMessage", json={"chat_id": chat_id, "text": text},
               timeout=30)
    r.raise_for_status()


# ------------------------------------------------------------------------------------------------ veri
def taze_fiyatlar(pencere_h: float, *, direct_hours: float = 0.0) -> tuple[list[dict], list[str]]:
    """Smarkets + Matchbook + Polymarket'ten pencere içindeki maçların taze fiyatları."""
    import fetch_global_odds as fga

    fga.DEADLINE = time.monotonic() + 5 * 60
    refs, errors = [], []
    for name, fn in (("smarkets", lambda: fga.smarkets(window_hours=pencere_h, direct_hours=direct_hours)),
                     ("matchbook", lambda: fga.matchbook(window_hours=pencere_h)),
                     ("polymarket", lambda: fga.polymarket(window_hours=pencere_h, include_history=True))):
        try:
            refs += fn()
        except Exception as exc:  # noqa: BLE001 - bir borsa düşerse öbürüyle sürer
            errors.append(f"{name}: {type(exc).__name__}: {str(exc)[:150]}")
    return refs, errors


def _ledger_id(row: dict, tahminler: list[dict]) -> str | None:
    import gunun_maclari as G

    m = {"home": row.get("home"), "away": row.get("away"), "kickoff_utc": row.get("kickoff_utc")}
    ko = NU._utc(row.get("kickoff_utc"))
    if ko is None:
        return None
    matched = set()
    for t in tahminler:
        try:
            if NU._utc(t.get("kickoff_utc")) == ko and G.same_match(m, t):
                matched.add(t["id"])
        except (KeyError, TypeError, ValueError):
            continue
    return next(iter(matched)) if len(matched) == 1 else None


def _gun_kullanilan(rows: list[dict]) -> dict[str, float]:
    from quantfoot.strategy.bahis_miktari import _gun

    out: dict[str, float] = {}
    for r in rows:
        day = _gun(r.get("kickoff_utc"))
        out[day] = out.get(day, 0.0) + float(r.get("miktar_pay") or 0.0)
    return out


def kayit_satiri(row: dict, now: dt.datetime, mid: str | None, bildirim: list[str]) -> dict[str, Any]:
    ko = NU._utc(row.get("kickoff_utc"))
    satir: dict[str, Any] = {
        "id": mid, "kickoff_utc": IK.iso(ko) if ko else row.get("kickoff_utc"), "kayit_utc": now.isoformat(),
        "tur": "uyari", "secim": IK.norm_market(row["selection"]), "oran": float(row["nesine_odds"]),
        "adil_p": row["fair_prob"], "ev": row["ev"], "keskin": row["sharp_source"], "lig_adi": row.get("league"),
        "nesine_kod": row.get("code"), "home": row.get("home"), "away": row.get("away"),
        "miktar_pay": row.get("miktar_pay"), "anahtar": NU.anahtar(row), "bildirim": bildirim,
    }
    if row.get("sharp_fetched_utc") is not None:
        satir["referans_utc"] = row["sharp_fetched_utc"]
    if "sharp_evidence" in row:
        satir["keskin_kanit"] = row["sharp_evidence"]
    if row.get("bulten_gozlem_utc") is not None:
        satir["bulten_gozlem_utc"] = row["bulten_gozlem_utc"]
    if mid is not None and not IK.pick_matches_fixture(satir, satir["kickoff_utc"]):
        satir["id"] = None  # Keep the alert audit row; never score unsupported evidence.
    if row.get("kaynak_kalite"):
        satir["kaynak_kalite"] = row["kaynak_kalite"]
    if "steam_delta" in row:
        satir["steam_delta"] = row["steam_delta"]
        satir["steam_lag_signal"] = bool(row.get("steam_lag_signal"))
    return satir


# ------------------------------------------------------------------------------------------------ tur
def tur(args, now: dt.datetime, *, clock=None) -> dict[str, Any]:
    from quantfoot.evaluation.lig_karnesi import dislanan_ligler

    run: dict[str, Any] = {"kayit_utc": IK.iso(now)}
    bulten_gozlem = None
    if args.bulten:
        bulten = nd.parse_prebulten(json.loads(Path(args.bulten).read_text(encoding="utf-8")))
        run["nesine_kaynak"] = "dosya"
    else:
        try:
            bulten = nd.parse_prebulten(nd.fetch_prebulten())
            run["nesine_kaynak"] = "canlı"
            bulten_gozlem = clock().isoformat() if clock is not None else None
        except RuntimeError as exc:
            # Bülten okunamadı: Ramazan'ın bilgisayarındaki sık kayıt (data/nesine_kayit) tazeyse onu kullan.
            yedek = NK.bulten(args.kayit_kok, now)
            if yedek is None:
                raise
            bulten = yedek
            run.update(nesine_kaynak="yerel kayıt", nesine_hata=str(exc)[:200])
    ek_pazarlar = bool(getattr(args, "ek_pazarlar", False))
    coklu_kaynak = bool(getattr(args, "coklu_kaynak", False))
    if args.referans:
        refs = nd.load_references(args.referans)
        run["keskin_hata"] = []
    else:
        if ek_pazarlar:
            refs, run["keskin_hata"] = taze_fiyatlar(args.pencere, direct_hours=min(float(args.pencere), 3.0))
        else:
            refs, run["keskin_hata"] = taze_fiyatlar(args.pencere)
        if not args.simdi:
            # Borsa fiyatları çekildikleri anın saatini taşır; tur saati çekimden önce alınırsa hepsi "gelecekte"
            # görünür ve taze sayılmaz (hiç uyarı çıkmaz). Saat çekimden sonra yenilenir.
            now = dt.datetime.now(dt.timezone.utc)
            run["kayit_utc"] = IK.iso(now)
    onceki_ref_path = getattr(args, "onceki_referans", None)
    onceki_refs = nd.load_references(onceki_ref_path) if onceki_ref_path else (
        nd.load_references(nd.REFERENCES_PATH) if not args.referans and nd.REFERENCES_PATH.exists() else None
    )
    ledger = IK.Ledger(args.kok)
    onceki = ledger.read("uyari")
    sent = {str(u.get("anahtar")) for u in onceki if u.get("anahtar")}
    dislanan = dislanan_ligler(args.rapor / "lig_karnesi.json")
    rows = NU.adaylar(
        bulten, refs, now, esik=args.esik, pencere_h=args.pencere, dislanan=dislanan,
        gun_kullanilan=_gun_kullanilan(onceki), haric=sent,
        coklu_kaynak_zorunlu=coklu_kaynak, onceki_refs=onceki_refs, ek_pazarlar=ek_pazarlar,
    )
    decision = clock() if clock is not None else now
    run.update(nesine_mac=len(bulten), keskin=len(refs), aday=len(rows), dislanan_lig=sorted(dislanan))

    gh = None
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    repo = os.environ.get("GITHUB_REPOSITORY")
    bahset = args.bahset or os.environ.get("GITHUB_REPOSITORY_OWNER")
    tg = (os.environ.get("TELEGRAM_BOT_TOKEN", "").strip(), os.environ.get("TELEGRAM_CHAT_ID", "").strip())
    konu = None
    if not args.kuru and token and repo and rows:
        gh = GitHub(repo, token)
        konu = gh.konu(bahset)
        sent |= NU.gonderilmis(gh.yorumlar(int(konu["number"])))
        run["konu"] = {"numara": konu["number"], "durum": konu.get("state")}

    new, yeni_satir = [], []
    tahminler = None  # defter bir kez okunur
    for r in rows:
        key = NU.anahtar(r)
        if key in sent:
            continue
        sent.add(key)
        new.append(r)
        if args.kuru:
            print(NU.mesaj(r, now, bahset), "\n")
            continue
        bildirim: list[str] = []
        if gh is not None and konu is not None:
            if konu.get("state") == "open":
                try:
                    gh.yorum(int(konu["number"]), NU.mesaj(r, now, bahset))
                    bildirim.append("github")
                except Exception as exc:  # noqa: BLE001
                    run.setdefault("hata", []).append(f"github: {str(exc)[:150]}")
                    sent.discard(key)
                    continue  # gönderilemedi: deftere yazma, bir sonraki turda yeniden dene
            else:
                bildirim.append("github: konu kapalı")
        if all(tg):
            try:
                telegram(NU.mesaj(r, now, markdown=False), *tg)
                bildirim.append("telegram")
            except Exception as exc:  # noqa: BLE001
                run.setdefault("hata", []).append(f"telegram: {type(exc).__name__}")
        if tahminler is None:
            (tahminler,) = ledger.read_canonical("tahminler")
        evidence = r.get("bulten_gozlem_utc") or bulten_gozlem
        recorded = {**r, "bulten_gozlem_utc": evidence} if evidence is not None else r
        yeni_satir.append(kayit_satiri(recorded, decision, _ledger_id(r, tahminler), bildirim))
    if yeni_satir:
        ledger.append("uyari", yeni_satir)
    run.update(yeni_uyari=len(new), kayit=len(yeni_satir))
    return run


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--esik", type=float, default=NU.ESIK, help="Nesine oranı × adil olasılık − 1 alt sınırı")
    ap.add_argument("--pencere", type=float, default=NU.PENCERE_H, help="başlamasına bu kadar saat kalan maçlar")
    ap.add_argument("--bulten", type=Path, help="kayıtlı Nesine bülten JSON'u (verilmezse indirilir)")
    ap.add_argument("--referans", type=Path, help="kayıtlı keskin fiyat dosyası (verilmezse borsalardan çekilir)")
    ap.add_argument("--onceki-referans", type=Path, help="önceki keskin fiyat dosyası (steam gecikme ölçümü için)")
    ap.add_argument("--coklu-kaynak", action="store_true",
                    help="tek borsa fiyatını reddet (Pinnacle ya da 2+ uyumlu borsa zorunlu)")
    ap.add_argument("--ek-pazarlar", action="store_true",
                    help="İY, 2Y, KG, 3.5 ve MS+KG türev pazarlarını da tara (yarı pazarlarda %5 eşik)")
    ap.add_argument("--kok", type=Path, default=ROOT / "data" / "ileri_kayit", help="defter klasörü")
    ap.add_argument("--kayit-kok", type=Path, default=NK.DEFAULT_ROOT,
                    help="bülten okunamazsa kullanılacak sık Nesine kaydı (scripts/oran_kaydi.py --git-push)")
    ap.add_argument("--rapor", type=Path, default=ROOT / "reports" / "ileri_kayit", help="lig karnesi klasörü")
    ap.add_argument("--bahset", help="bildirimde etiketlenecek GitHub kullanıcısı (varsayılan repo sahibi)")
    ap.add_argument("--kuru", action="store_true", help="bildirim ve kayıt yok; adayları yazdır")
    ap.add_argument("--simdi", help="ISO saat (test için)")
    return ap


def tur_sorunlari(run: dict[str, Any]) -> list[str]:
    """Turun işini yapamadığı durumlar: bildirim gönderilemedi ya da hiç borsa fiyatı alınamadı (uyarı çıkamaz)."""
    out = [str(h) for h in run.get("hata") or []]
    if run.get("keskin_hata") and not run.get("keskin"):
        out.append("borsa fiyatı alınamadı: " + "; ".join(run["keskin_hata"]))
    return out


def main(argv: list[str] | None = None) -> int:
    """Tur işini yapamazsa 1 döner (iş akışı başarısız turları sayar ve iş kırmızı biter)."""
    args = build_parser().parse_args(argv)
    now = IK.utc(args.simdi) if args.simdi else dt.datetime.now(dt.timezone.utc)
    try:
        run = tur(args, now) if args.simdi else tur(args, now, clock=lambda: dt.datetime.now(dt.timezone.utc))
    except RuntimeError as exc:  # Nesine erişilemedi: bu tur atlanır, sonraki turda yeniden denenir
        print(json.dumps({"kayit_utc": IK.iso(now), "hata": str(exc)[:300]}, ensure_ascii=False))
        print(f"::error title=nesine-uyari::Nesine bülteni okunamadı: {str(exc)[:200]}")
        return 1
    print(json.dumps(run, ensure_ascii=False, indent=1))
    sorun = tur_sorunlari(run)
    for s in sorun:
        print(f"::error title=nesine-uyari::{s[:300]}")
    return 1 if sorun else 0


if __name__ == "__main__":
    raise SystemExit(main())
