"""Yerel kulüp Elo'sunu (data/clubelo_fallback.json) ESPN sonuçlarıyla bugüne taşır.

api.clubelo.com GitHub sunucularından gelen bağlantıyı kabul etmiyor (11 Ara ölçümü: 80 ve 443'te bağlantı zaman
aşımı), bu yüzden data/global_odds/latest/clubelo.csv hiç oluşmadı ve tahminler arşivden hesaplanan yerel Elo'yu
kullanıyor (``elo_context.fetch_clubelo_ratings`` -> ``load_local_elo_fallback``). Arşiv elle güncellendiği için bu
tablo eskiyordu. Bu betik ``through_date``'ten bütün maçları bitmiş son güne (``KAPANIS_SAAT``) kadar her gün için
ESPN'in herkese açık scoreboard'ını bir kez okur (scripts/arsiv_espn_tara.py ile aynı uç nokta) ve sonuçları aynı Elo
kuralıyla uygular. Okunamayan ilk günde durur, böylece ``through_date`` hep kesintisiz kalır. global-odds iş akışı günde bir çalıştırır.

    python scripts/elo_yerel_guncelle.py            # through_date'ten bitmiş son güne
    python scripts/elo_yerel_guncelle.py --gun 10   # en fazla son 10 gün
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import sys
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
from arsiv_espn_tara import UA, fetch_day  # noqa: E402

from quantfoot.data.arsiv import espn_rows  # noqa: E402
from quantfoot.data.elo_context import advance_local_elo, build_local_elo_from_archive, load_elo_start_ratings  # noqa: E402
from quantfoot.data.fixture_scope import espn_fixture_excluded  # noqa: E402

FALLBACK = ROOT / "data" / "clubelo_fallback.json"
LEAGUES = ROOT / "data" / "arsiv" / "espn_ligler.csv"
MAX_DAYS = 30
# ESPN günü ABD (Doğu) saatiyle: bir günün son maçları ertesi gün ~03:00-06:00 UTC'de biter ve scoreboard bitmemiş
# maçları vermez. Gün, bitişinden bu kadar saat sonra (ertesi gün 09:00 UTC) okunur; 02:00 UTC'deki çalıştırma dünkü
# günü okuyup ``through_date``'i ilerletirse o gece süren maçlar bir daha hiç uygulanmazdı.
KAPANIS_SAAT = 9


def espn_leagues(path: Path = LEAGUES) -> dict[str, tuple[str, str]]:
    with path.open(encoding="utf-8") as fh:
        return {r["id"]: (r["slug"], r["ad"]) for r in csv.DictReader(fh)}


def due_days(through: str, now: dt.date | dt.datetime, max_days: int = MAX_DAYS,
             kapanis_saat: float = KAPANIS_SAAT) -> list[dt.date]:
    """Okunacak günler. ``now`` saat ise yalnız bütün maçları bitmiş günler (gün sonu + ``kapanis_saat``);
    yalın tarih ise o tarihten önceki her gün."""
    if isinstance(now, dt.datetime):
        end = (now.astimezone(dt.timezone.utc) - dt.timedelta(hours=24 + kapanis_saat)).date() + dt.timedelta(days=1)
        today = now.astimezone(dt.timezone.utc).date()
    else:
        end = today = now
    start = dt.date.fromisoformat(through) + dt.timedelta(days=1)
    start = max(start, today - dt.timedelta(days=max_days))
    return [start + dt.timedelta(days=i) for i in range((end - start).days)]


def run(path: Path = FALLBACK, today: dt.date | dt.datetime | None = None, max_days: int = MAX_DAYS,
        get_day=None) -> dict:
    today = today or dt.datetime.now(dt.timezone.utc)
    payload = json.loads(path.read_text(encoding="utf-8"))
    if "adaslar" not in payload and path == FALLBACK:  # ülke ayrımı olmayan eski tablo: arşivden bir kez yeniden kur
        build_local_elo_from_archive(output_path=path, start_ratings=load_elo_start_ratings())
        payload = json.loads(path.read_text(encoding="utf-8"))
    through = str(payload.get("through_date") or "")
    if not through:
        raise SystemExit(f"{path} through_date taşımıyor; önce build_local_elo_from_archive ile yeniden kur")
    leagues = espn_leagues()
    if get_day is None:
        session = requests.Session()
        session.headers.update(UA)
        get_day = lambda day: fetch_day(day, session)  # noqa: E731
    applied, read, stopped = 0, [], None
    for day in due_days(through, today, max_days):
        compact = get_day(day)
        if compact is None:  # okunamadı: through_date bu günün öncesinde kalır, yarın yeniden denenir
            stopped = day.isoformat()
            break
        senior = [r for r in compact if not espn_fixture_excluded(
            r, r.get("h"), r.get("a"), f'{r.get("s", "")} {leagues.get(str(r.get("l")), ("", ""))[0]}',
            senior_only=True,
        )]
        rows = espn_rows(senior, leagues)  # ESPN günü ABD saatiyle: geç maçlar ertesi UTC tarihini taşıyabilir
        applied += advance_local_elo(payload, rows)
        payload["through_date"] = day.isoformat()
        read.append(day.isoformat())
    if read:
        payload["source"] = ("QuantFoot Local Cross-League Elo (data/arsiv/maclar.csv.gz, "
                             "ESPN scoreboard sonuçlarıyla günlük ilerletilir)")
        payload["updated_utc"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
        path.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    return {"through_date": payload["through_date"], "days_read": len(read), "applied": applied, "stopped_at": stopped}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--gun", type=int, default=MAX_DAYS, help=f"en fazla bu kadar geçmiş gün (varsayılan {MAX_DAYS})")
    ap.add_argument("--dosya", type=Path, default=FALLBACK)
    args = ap.parse_args()
    out = run(args.dosya, max_days=args.gun)
    print(json.dumps(out, ensure_ascii=False))
    if out["stopped_at"]:
        print(f"::warning title=yerel-elo::ESPN {out['stopped_at']} günü okunamadı; Elo {out['through_date']} "
              "tarihine kadar güncel")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
