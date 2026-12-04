"""Gecikmiş oran avcısı: Nesine'nin keskin borsa adil fiyatının üstünde verdiği, başlamamış ve taze fiyatlı seçimler.

    python scripts/oran_firsat.py                  # canlı Nesine bülteni + son keskin referanslar (git pull sonrası)
    python scripts/oran_firsat.py --dosya tahminler/claudetahmin/2026-12-04/nesine_global.json
    python scripts/oran_firsat.py --ntfy           # yeni fırsatları telefona gönder (NTFY_TOPIC ortam değişkeni)

Yalnız doğrudan keskin fiyatlı (Smarkets / Matchbook / Betfair ...) seçimler sayılır; model türevi pazarlar ve
EV > MAX_PLAUSIBLE_EV (veri hatası şüphesi) listelenmez. Kupon kurmaz, bahis oynamaz. Çıktı:
tahminler/<ai>/<gün>/oran_firsatlari.md. Bildirim için telefona ntfy uygulamasını kurup kendine gizli bir konu
adı seç ve ``NTFY_TOPIC`` olarak ayarla; aynı seçim aynı oranla ikinci kez gönderilmez.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path
import os
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

for _stream in (sys.stdout, sys.stderr):  # Windows cp1254 konsolunda "≥" çökmesin
    if hasattr(_stream, "reconfigure") and (_stream.encoding or "").lower().replace("-", "") != "utf8":
        _stream.reconfigure(encoding="utf-8", errors="replace")

from quantfoot.paths import LazyAiArea  # noqa: E402
from quantfoot.settings import MAX_PLAUSIBLE_EV, MAX_PRICE_AGE_H  # noqa: E402

DAILY = LazyAiArea()
MIN_EV = 0.02
MIN_ODDS = 1.20
HORIZON_H = 12.0
MAX_NESINE_AGE_H = 1.0


def _ts(value) -> dt.datetime | None:
    try:
        t = dt.datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError:
        return None
    return t if t.utcoffset() is not None else None


def opportunities(matches: list[dict], now: dt.datetime, *, min_ev: float = MIN_EV, min_odds: float = MIN_ODDS,
                  horizon_h: float = HORIZON_H, max_age_h: float = MAX_PRICE_AGE_H,
                  max_nesine_age_h: float = MAX_NESINE_AGE_H) -> list[dict]:
    """Başlamamış maçlarda doğrudan keskin fiyatlı, taze ve makul EV'li seçimler; EV'ye göre azalan."""
    from nesine_kupon import price_age_hours

    out = []
    for m in matches:
        if m.get("status") != "fiyatlandı" or m.get("betting_ok") is False:
            continue
        ko, seen = _ts(m.get("kickoff_iso")), _ts(m.get("nesine_captured_utc"))
        if ko is None or seen is None or not 0 < (ko - now).total_seconds() / 3600 <= horizon_h:
            continue
        if not 0 <= (now - seen).total_seconds() / 3600 <= max_nesine_age_h:
            continue
        for s in m.get("selections") or []:
            if not s.get("direct") or not min_ev <= (s.get("ev") or -1) <= MAX_PLAUSIBLE_EV:
                continue
            if (s.get("odds") or 0) < min_odds:
                continue
            age = price_age_hours(m, now, s)
            if age is None or not 0 <= age <= max_age_h:
                continue
            out.append({"code": m["code"], "kickoff": m["kickoff"], "match": f"{m['home']} - {m['away']}",
                        "league": m.get("league", ""), "name": s["name"], "odds": s["odds"],
                        "fair_odds": s["fair_odds"], "fair_prob": s["fair_prob"], "ev": s["ev"],
                        "mbs": s.get("mbs"), "source": s.get("clv_ref_source") or m.get("reference", ""),
                        "ref_age_h": round(age, 2)})
    return sorted(out, key=lambda r: -r["ev"])


def markdown(rows: list[dict], now: dt.datetime) -> str:
    md = [f"# Oran fırsatları ({now.astimezone(dt.timezone(dt.timedelta(hours=3))):%Y-%m-%d %H:%M} TSİ)", "",
          "> Nesine oranı keskin borsa adil fiyatının üstünde. Fiyatlar dakikalar içinde değişebilir; oynamadan önce "
          "Nesine'de oranı kontrol et. Bahis önerisi değil, fiyat farkı listesidir.", ""]
    if not rows:
        return "\n".join(md + ["_Şu an eşiği geçen fırsat yok._", ""])
    md += ["| Saat | Maç | Seçim | Nesine | Adil oran | P | EV | MBS | Kaynak (yaş) |", "|---|---|---|---|---|---|---|---|---|"]
    md += [f"| {r['kickoff'][11:]} | {r['match']} | {r['name']} | {r['odds']:.2f} | {r['fair_odds']:.2f} | "
           f"%{100 * r['fair_prob']:.0f} | {r['ev']:+.1%} | {r['mbs']} | {r['source']} ({60 * r['ref_age_h']:.0f} dk) |"
           for r in rows]
    return "\n".join(md + [""])


def notify(rows: list[dict], topic: str, sent_path: Path, post=None) -> int:
    """Yeni (maç, seçim, oran) üçlülerini ntfy.sh konusuna tek mesajla gönderir; gönderilen sayısını döner."""
    try:
        sent = set(json.loads(sent_path.read_text(encoding="utf-8")))
    except (OSError, ValueError):
        sent = set()
    new = [r for r in rows if f"{r['code']}|{r['name']}|{r['odds']:.2f}" not in sent]
    if not new:
        return 0
    if post is None:
        import requests
        post = requests.post
    body = "\n".join(f"{r['kickoff'][11:]} {r['match']}: {r['name']} {r['odds']:.2f} (adil {r['fair_odds']:.2f}, "
                     f"EV {r['ev']:+.1%})" for r in new[:10])
    resp = post(f"https://ntfy.sh/{topic}", data=body.encode("utf-8"), timeout=15,
             headers={"Title": f"Nesine oran firsati: {len(new)}", "Tags": "soccer"})
    resp.raise_for_status()
    sent.update(f"{r['code']}|{r['name']}|{r['odds']:.2f}" for r in new)
    sent_path.parent.mkdir(parents=True, exist_ok=True)
    sent_path.write_text(json.dumps(sorted(sent), ensure_ascii=False), encoding="utf-8")
    return len(new)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--dosya", type=Path, help="var olan nesine_global.json (varsayılan: canlı Nesine bülteni)")
    ap.add_argument("--tarih", help="bahis günü (varsayılan: bugün)")
    ap.add_argument("--min-ev", type=float, default=MIN_EV, help=f"en düşük EV (varsayılan {MIN_EV:.0%})")
    ap.add_argument("--min-oran", type=float, default=MIN_ODDS)
    ap.add_argument("--saat", type=float, default=HORIZON_H, help="kaç saat içinde başlayan maçlar")
    ap.add_argument("--ntfy", action="store_true", help="yeni fırsatları NTFY_TOPIC konusuna gönder")
    a = ap.parse_args(argv)
    now = dt.datetime.now(dt.timezone.utc)
    if a.dosya:
        data = json.loads(a.dosya.read_text(encoding="utf-8"))
        matches, day = data.get("matches") or [], data.get("date") or a.tarih
    else:
        import nesine_global as NG

        day = a.tarih or NG.betting_day()
        matches, _, _ = NG.analyze_day(dt.date.fromisoformat(day), verbose=False, with_research=False,
                                       use_oddsmath=False, use_tm=False, use_weather=False, with_web_research=False)
    rows = opportunities(matches, now, min_ev=a.min_ev, min_odds=a.min_oran, horizon_h=a.saat)
    text = markdown(rows, now)
    print(text)
    if day:
        out = DAILY / day / "oran_firsatlari.md"
        Path(out).parent.mkdir(parents=True, exist_ok=True)
        Path(out).write_text(text, encoding="utf-8")
    if a.ntfy:
        topic = os.environ.get("NTFY_TOPIC", "").strip()
        if not topic:
            print("NTFY_TOPIC yok; bildirim gönderilmedi", file=sys.stderr)
            return 2
        n = notify(rows, topic, Path(DAILY / "takip" / "oran_firsat_gonderilen.json"))
        print(f"bildirim: {n} yeni fırsat")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
