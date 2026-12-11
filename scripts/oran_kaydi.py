#!/usr/bin/env python3
"""Yerel oran kaydı: Nesine bülteninin MS ve 2,5 Alt/Üst oranlarını gün içinde sık aralıkla kaydet.

Neden yerelde: GitHub sunucuları saatte bir çalışır ve gecikebilir; Nesine oranı gün içinde değişir. Bu betik
Ramazan'ın bilgisayarında (Türkiye'den Nesine'ye erişim sorunsuz) birkaç dakikada bir çalışır ve yalnız **değişen**
oranları yazar.

Kayıt biçimi ``data/ileri_kayit`` defteriyle aynı (``evaluation/ileri_kayit.Ledger``): ``<kök>/<YYYY-AA>/fiyatlar.jsonl``,
satır başına ``id, kayit_utc, fetched_utc, kaynak, kickoff_utc, x12, ou25`` (+ ``nesine_kod, home, away, lig, oranlar``).
``x12`` = [MS 1, MS X, MS 2], ``ou25`` = [2,5 Üst, 2,5 Alt]. Maç ileri kayıt defterinde varsa (önce ``git pull``)
aynı ``id`` kullanılır, böylece iki kayıt birleştirilebilir; yoksa ``id`` Nesine adlarından üretilir ve
``eslesme`` alanı ``yok`` olur.

``--keskin`` verilirse depodaki ``data/global_odds/latest/references.json``'un (GitHub işi tazeler) eşleşen maç
fiyatları da değiştikçe aynı dosyaya yazılır (``kaynak`` alanı kaynağı söyler). ``--git-pull`` her turdan önce
depoyu günceller.

Kullanım::

    python scripts/oran_kaydi.py                       # bir kez kaydet
    python scripts/oran_kaydi.py --dongu 10            # 10 dakikada bir, Ctrl+C ile dur
    python scripts/oran_kaydi.py --dongu 10 --git-pull --keskin

Varsayılan kök ``tahminler/oran_kaydi`` (git'e girmez). Kurulum: docs/ORAN_KAYDI.md.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path
import subprocess
import sys
import time
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
for p in (ROOT / "src", ROOT / "scripts"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from quantfoot.evaluation import ileri_kayit as IK  # noqa: E402

DEFAULT_ROOT = ROOT / "tahminler" / "oran_kaydi"
UFUK_H = 48          # başlamasına bundan çok kalan maç yazılmaz (bülten çok büyük)


def nesine_rows(matches: list[dict], records: list[dict], now: dt.datetime, ufuk_h: float = UFUK_H) -> list[dict]:
    """Bülten maçları -> defter satırları (henüz başlamamış ve ``ufuk_h`` içinde başlayacak olanlar)."""
    import gunun_maclari as G
    import ileri_kayit as IKS

    stamp = IK.iso(now)
    out = []
    for m in matches:
        ko = m.get("kickoff_utc")
        try:
            hours = (IK.utc(ko) - now).total_seconds() / 3600
        except (TypeError, ValueError):
            continue
        if not 0 < hours <= ufuk_h:
            continue
        odds = m.get("odds") or {}
        x12 = [odds.get(k) for k in ("MS 1", "MS X", "MS 2")]
        ou = [odds.get("2,5 Üst"), odds.get("2,5 Alt")]
        rec = None
        near = [r for r in records if abs((IK.utc(r["kickoff_utc"]) - IK.utc(ko)).total_seconds()) <= 3 * 3600]
        for r in near:
            if IKS._pair_bulten(r, [m]) is not None:
                rec = r
                break
        mid = rec["id"] if rec else f"{IK.utc(ko):%Y%m%d%H%M}-{G._slug(str(m.get('home')))}-{G._slug(str(m.get('away')))}"
        out.append({"id": mid, "eslesme": "ileri_kayit" if rec else "yok", "kayit_utc": stamp, "fetched_utc": stamp,
                    "kaynak": "Nesine", "kickoff_utc": IK.iso(IK.utc(ko)), "nesine_kod": m.get("code"),
                    "home": m.get("home"), "away": m.get("away"), "lig": m.get("league"),
                    "x12": x12 if all(x12) else None, "ou25": ou if all(ou) else None,
                    "oranlar": {k: odds[k] for k in sorted(odds)}})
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
        p = IKS._latest_prices(group)
        n = by_id[rec["id"]]
        out.append({"id": rec["id"], "kayit_utc": n["kayit_utc"], "fetched_utc": p["fetched_utc"],
                    "kaynak": p["kaynak"], "kickoff_utc": n["kickoff_utc"], "x12": p["x12"], "ou25": p["ou25"]})
    return out


def _key(row: dict) -> tuple:
    return (row["id"], row["kaynak"])


def _sig(row: dict) -> str:
    return json.dumps([row.get("x12"), row.get("ou25"), row.get("oranlar"),
                       None if row["kaynak"] == "Nesine" else row.get("fetched_utc")], sort_keys=True)


class Recorder:
    """Son yazılan fiyatı bilir; yalnız değişen satırları ekler."""

    def __init__(self, root: Path):
        self.ledger = IK.Ledger(root)
        self.last: dict[tuple, str] = {}
        for r in self.ledger.read("fiyatlar"):
            self.last[_key(r)] = _sig(r)

    def add(self, rows: list[dict]) -> int:
        new = [r for r in rows if self.last.get(_key(r)) != _sig(r)]
        if new:
            self.ledger.append("fiyatlar", new)
            for r in new:
                self.last[_key(r)] = _sig(r)
        return len(new)


def run_once(args, rec: Recorder, now: dt.datetime | None = None, payload: dict | None = None) -> dict[str, Any]:
    from quantfoot.markets import nesine_deger as nd

    now = now or dt.datetime.now(dt.timezone.utc)
    if args.git_pull:
        subprocess.run(["git", "-C", str(ROOT), "pull", "-q", "--ff-only"], check=False, timeout=120)
    try:
        payload = payload if payload is not None else nd.fetch_prebulten()
    except RuntimeError as exc:
        print(f"{now.astimezone(IK.TSI):%H:%M} TSİ: Nesine okunamadı: {exc}", file=sys.stderr)
        return {"nesine": "hata", "yeni": 0}
    records = IK.Ledger(args.defter).read("tahminler")
    nes = nesine_rows(nd.parse_prebulten(payload), records, now, args.ufuk)
    n = rec.add(nes)
    k = 0
    if args.keskin:
        refs = nd.load_references(ROOT / "data" / "global_odds" / "latest" / "references.json")
        k = rec.add(sharp_rows(nes, refs))
    print(f"{now.astimezone(IK.TSI):%H:%M} TSİ: Nesine {len(nes)} maç, değişen {n} satır yazıldı"
          + (f"; keskin {k} satır" if args.keskin else "") + f" ({args.kok}).")
    return {"nesine": "tamam", "mac": len(nes), "yeni": n, "keskin": k}


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--kok", type=Path, default=DEFAULT_ROOT, help="kayıt klasörü (varsayılan tahminler/oran_kaydi)")
    ap.add_argument("--defter", type=Path, default=ROOT / "data" / "ileri_kayit",
                    help="maç kimliklerinin alındığı ileri kayıt defteri")
    ap.add_argument("--ufuk", type=float, default=UFUK_H, help="başlamasına en çok kaç saat kalan maç yazılır")
    ap.add_argument("--dongu", type=float, default=0, help="N dakikada bir tekrarla (0 = bir kez)")
    ap.add_argument("--keskin", action="store_true", help="references.json'daki keskin fiyatları da yaz")
    ap.add_argument("--git-pull", action="store_true", help="her turdan önce git pull (güncel defter ve fiyatlar)")
    return ap


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    rec = Recorder(args.kok)
    if args.dongu <= 0:
        return 0 if run_once(args, rec)["nesine"] == "tamam" else 2
    print(f"Her {args.dongu:g} dakikada bir kaydedilecek; durdurmak için Ctrl+C.")
    try:
        while True:
            try:
                run_once(args, rec)
            except Exception as exc:  # noqa: BLE001 - döngü tek hatada durmasın
                print(f"hata: {exc}", file=sys.stderr)
            time.sleep(args.dongu * 60)
    except KeyboardInterrupt:
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
