"""Build the historical GitHub Pages dashboard payload (`docs/data/dashboard.json`).

    python scripts/build_dashboard.py

Packages the latest analyzed days from ``reports/daily/<date>/``, automatic coupons
(``kupon_*.json``), and the self-learning calibration snapshot (``data/calibration/live_calibration.json``)
into a compact, fast-loading JSON consumed by ``docs/index.html``.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
from pathlib import Path
import sys
import tempfile
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from gunluk_analiz import best_pick  # noqa: E402
from nesine_global import PREDICTIONS_FILE, TSI, classify_price_tier  # noqa: E402
from quantfoot.data.fixture_time import result_matches_fixture
from quantfoot.data.nesine import FINISHED, betting_day, fetch_results

DAILY = ROOT / "reports" / "daily"  # public staging only; never assume an AI workspace is publishable
from quantfoot.data.absences import format_tm_absence_brief  # noqa: E402


def _compact_team_research(r: dict[str, Any] | None, side: str) -> dict[str, Any]:
    r = r or {}
    t = (r.get("teams") or {}).get(side) or {}
    tm = (r.get("tm_absences") or {}).get(side) or {}
    tab = t.get("table") or {}
    out: dict[str, Any] = {}
    if t.get("form"):
        out["form"] = t["form"]
    if tab.get("rank"):
        out["rank"] = f"{int(tab['rank'])}/{tab.get('size', '?')}"
        out["points"] = tab.get("points")
    elif tm.get("rank"):
        out["rank"] = f"#{tm['rank']} (TM)"
        out["points"] = tm.get("points")
    if t.get("rest_days") not in (None, "-"):
        out["rest_days"] = t["rest_days"]
    if tm:
        out["tm_brief"] = format_tm_absence_brief(tm, max_items=4)
        out["gk1_out"] = bool(tm.get("gk1_out"))
        out["top_scorer_out"] = bool(tm.get("top_scorer_out"))
        out["critical_n"] = len(tm.get("critical_absences") or [])
        if tm.get("top_scorers"):
            out["top_scorers"] = [f"{p['name']} ({p['goals']}G)" for p in tm["top_scorers"][:2]]
    if t.get("likely_absent"):
        out["espn_absent"] = [p["name"] for p in t["likely_absent"][:3]]
    return out


def _official_final(record: object) -> bool:
    if not isinstance(record, dict) or record.get("completed") is not True or record.get("result_conflict"):
        return False
    status = record.get("status")
    if not isinstance(status, str) or status not in FINISHED:
        return False
    ht, ft = record.get("ht"), record.get("ft90")
    return (isinstance(ht, (list, tuple)) and isinstance(ft, (list, tuple))
            and len(ht) == len(ft) == 2
            and all(type(n) is int and n >= 0 for n in (*ht, *ft))
            and all(h <= f for h, f in zip(ht, ft)))


def _code(raw: object) -> int | None:
    if isinstance(raw, str) and re.fullmatch(r"[0-9]{1,19}", raw):
        raw = int(raw)
    return raw if type(raw) is int and raw > 0 else None


def _public_input(path: Path) -> bool:
    return not path.resolve().is_relative_to((ROOT / "tahminler").resolve())


class OfficialResultsUnavailable(RuntimeError):
    """The result service could not verify a day during this build."""


def build_day_payload(day_dir: Path) -> dict[str, Any] | None:
    ng_path = day_dir / "nesine_global.json"
    if not ng_path.exists() or not _public_input(day_dir) or not _public_input(ng_path):
        return None
    try:
        data = json.loads(ng_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None

    if not isinstance(data, dict) or not isinstance(data.get("matches"), list):
        return None
    if any(not isinstance(m, dict) for m in data["matches"]):
        return None
    real = [m for m in data["matches"] if (m.get("price_tier") or classify_price_tier(m.get("status", ""), m.get("reference"))) != "ozel_bahis"]
    codes = {_code(match.get("code")) for match in real}
    if not codes or None in codes:
        return None
    try:
        date = dt.date.fromisoformat(day_dir.name)
    except ValueError:
        return None
    try:
        official = fetch_results([date.isoformat(), (date + dt.timedelta(days=1)).isoformat()], timeout=5, strict=True)
    except (OSError, RuntimeError, ValueError) as exc:
        raise OfficialResultsUnavailable(day_dir.name) from exc
    if not isinstance(official, dict):
        return None
    for match in real:
        result = official.get(_code(match.get("code")))
        if not _official_final(result) or not result_matches_fixture(match, result, require_evidence=True):
            return None

    store_path = day_dir / PREDICTIONS_FILE
    store = {}
    if store_path.exists() and _public_input(store_path):
        try:
            store = json.loads(store_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            store = {}

    matches_out: list[dict[str, Any]] = []
    tiers = {"keskin": 0, "global_buro": 0, "dusuk_guven": 0, "fiyatsiz": 0, "ozel_bahis": 0}
    researched_n = 0
    steam_warn_n = 0
    tm_warn_n = 0
    weather_warn_n = 0

    for m in sorted(data.get("matches") or [], key=lambda x: x.get("kickoff", "")):
        tier = m.get("price_tier") or classify_price_tier(m.get("status", ""), m.get("reference"))
        tiers[tier] = tiers.get(tier, 0) + 1
        if tier == "ozel_bahis":
            continue

        r = m.get("research") or {}
        has_res = bool(r.get("teams") or r.get("tm_absences") or r.get("user_absences"))
        if has_res:
            researched_n += 1
        flags = list(r.get("flags") or [])
        if any("Sharp steam" in f for f in flags):
            steam_warn_n += 1
        if any(f.startswith("TM:") for f in flags):
            tm_warn_n += 1
        if any(f.startswith("Hava uyarısı:") for f in flags):
            weather_warn_n += 1

        sels = m.get("selections") or []
        sel_map = {s.get("name"): s.get("fair_prob") for s in sels}
        pick, pick_tag = best_pick(m)
        dist = (store.get(str(m.get("code"))) or {}).get("dist") or {}
        top_scores = [[k, round(float(v), 4)] for k, v in list((dist.get("ft") or {}).items())[:4]]
        htft_top = next(iter((dist.get("htft") or {}).items()), None)

        top_sels = sorted(
            [s for s in sels if (s.get("odds") or 0) >= 1.20 and (s.get("ev") or 0) <= 0.25],
            key=lambda s: -(s.get("fair_prob") or 0.0),
        )[:10]

        matches_out.append(
            {
                "code": m.get("code"),
                "kickoff": m.get("kickoff"),
                "league": m.get("league"),
                "home": m.get("home"),
                "away": m.get("away"),
                "tier": tier,
                "reference": m.get("reference") or "-",
                "fair_1x2": m.get("fair_1x2"),
                "nesine_ms": m.get("nesine_ms"),
                "mu_home": m.get("mu_home"),
                "mu_away": m.get("mu_away"),
                "p_o25": sel_map.get("2.5 Üst"),
                "p_btts": sel_map.get("KG Var"),
                "steam_1x2": m.get("steam_1x2"),
                "top_scores": top_scores,
                "htft": [htft_top[0], round(float(htft_top[1]), 4)] if htft_top else None,
                "best_pick": (
                    {
                        "market": pick["market"],
                        "selection": pick["selection"],
                        "name": pick["name"],
                        "prob": pick["fair_prob"],
                        "odds": pick["odds"],
                        "direct": bool(pick.get("direct")),
                        "tag": pick_tag,
                    }
                    if pick
                    else None
                ),
                "best_pick_note": pick_tag if not pick else "",
                "top_selections": [
                    {
                        "market": s["market"],
                        "selection": s["selection"],
                        "odds": s["odds"],
                        "prob": s["fair_prob"],
                        "ev": s["ev"],
                        "direct": bool(s.get("direct")),
                    }
                    for s in top_sels
                ],
                "flags": flags,
                "weather": r.get("weather"),
                "research": {
                    "has_data": has_res,
                    "h2h": r.get("h2h"),
                    "home": _compact_team_research(r, "home"),
                    "away": _compact_team_research(r, "away"),
                },
            }
        )

    from quantfoot.evaluation.coupon_history import coupon_is_published

    coupons_out: list[dict[str, Any]] = []
    coupon_files = [p for p in day_dir.glob("kupon_*.json") if _public_input(p)]
    for kf in sorted(coupon_files, key=lambda f: f.name, reverse=True)[:8]:
        try:
            kd = json.loads(kf.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if not isinstance(kd, dict) or not isinstance(kd.get("coupons"), list) or not coupon_is_published(kf, kd):
            continue
        coupons = []
        for coupon in kd["coupons"]:
            legs = coupon.get("legs") if isinstance(coupon, dict) else None
            if not isinstance(legs, list) or not legs:
                continue
            if all(isinstance(leg, dict) and _code(leg.get("code")) in codes for leg in legs):
                coupons.append(coupon)
        if coupons:
            coupons_out.append({"file": kf.name, "target": kd.get("target"),
                                "created": kd.get("created"), "coupons": coupons})

    real_total = len(matches_out)
    global_total = tiers["keskin"] + tiers["global_buro"]
    return {
        "date": day_dir.name,
        "official_verified_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "generated_at": data.get("generated_at"),
        "summary": {
            "real_matches": real_total,
            "global_priced": global_total,
            "global_pct": round(global_total / real_total * 100.0, 1) if real_total else 0.0,
            "keskin": tiers["keskin"],
            "global_buro": tiers["global_buro"],
            "dusuk_guven": tiers["dusuk_guven"],
            "fiyatsiz": tiers["fiyatsiz"],
            "ozel_bahis": tiers["ozel_bahis"],
            "researched": researched_n,
            "steam_alerts": steam_warn_n,
            "tm_alerts": tm_warn_n,
            "weather_alerts": weather_warn_n,
        },
        "matches": matches_out,
        "coupons": coupons_out,
    }



def current_betting_day(now: dt.datetime | None = None) -> str:
    """The Nesine betting day runs 07:00-07:00 TSİ; before 07:00 the current slate is still yesterday's."""
    return betting_day(now)

def build_dashboard_data(
    *,
    daily_dir: Path = DAILY,
    calibration_path: Path = ROOT / "data" / "calibration" / "live_calibration.json",
    out_dir: Path = ROOT / "docs" / "data",
    max_days: int = 7,
    open_from: str | None = None,
) -> Path:
    """Export per-day compact JSON files + main ``docs/data/dashboard.json`` index for GitHub Pages."""
    if not all(_public_input(p) for p in (daily_dir, calibration_path, out_dir)):
        raise ValueError("Özel AI çalışma alanı ortak arşive aktarılamaz.")
    out_dir.mkdir(parents=True, exist_ok=True)
    # Only settled betting days are published (user, 20 Nov): today's and future predictions must not be visible on
    # GitHub, where other AIs look; a day appears here once the next morning's settlement has run.
    active_date = current_betting_day()
    open_from = min(dt.date.fromisoformat(open_from).isoformat(), active_date) if open_from is not None else active_date
    day_dirs = sorted(
        [p for p in daily_dir.iterdir() if p.is_dir() and _public_input(p) and (p / "nesine_global.json").exists()
         and len(p.name) == 10 and p.name < open_from],
        reverse=True,
    ) if daily_dir.exists() else []

    available_dates: list[dict[str, Any]] = []
    latest_payload: dict[str, Any] | None = None

    for d in day_dirs[:max_days]:
        target_day = out_dir / f"{d.name}.json"
        try:
            day_payload = build_day_payload(d)
        except OfficialResultsUnavailable:
            print(f"{d.name}: Resmî sonuç kaynağı geçici olarak doğrulanamadı.", file=sys.stderr)
            try:
                previous = json.loads(target_day.read_text(encoding="utf-8")) if not target_day.is_symlink() else None
            except (OSError, UnicodeError, ValueError):
                previous = None
            day_payload = previous if (
                isinstance(previous, dict) and previous.get("date") == d.name
                and isinstance(previous.get("official_verified_utc"), str)
                and isinstance(previous.get("matches"), list)
                and isinstance(previous.get("summary"), dict)
                and isinstance(previous.get("coupons"), list)
            ) else None
        else:
            if day_payload:
                _write_json(target_day, day_payload)
        if not day_payload:
            continue
        available_dates.append({"date": d.name, "summary": day_payload["summary"]})
        if latest_payload is None:
            latest_payload = day_payload

    # Only remove files belonging to this date-indexed output format; keep unrelated files.
    current = {row["date"] + ".json" for row in available_dates}
    for f in out_dir.glob("????-??-??.json"):
        if f.name in current or f.is_symlink() or not f.is_file():
            continue
        try:
            previous = json.loads(f.read_text(encoding="utf-8"))
        except (OSError, UnicodeError, json.JSONDecodeError):
            continue
        if (isinstance(previous, dict) and previous.get("date") == f.stem
                and {"matches", "summary", "coupons"} <= previous.keys()):
            f.unlink()

    calibration = {}
    if calibration_path.exists():
        try:
            calibration = json.loads(calibration_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            calibration = {}

    dashboard = {
        "built_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "built_tsi": dt.datetime.now(TSI).isoformat(timespec="seconds"),
        "default_date": latest_payload["date"] if latest_payload else None,
        "dates": available_dates,
        "latest": latest_payload,
        "calibration": calibration,
    }
    target = out_dir / "dashboard.json"
    _write_json(target, dashboard)
    return target


def _write_json(path: Path, payload: dict[str, Any]) -> None:
    temp: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, encoding="utf-8", delete=False) as stream:
            temp = Path(stream.name)
            json.dump(payload, stream, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
        temp.replace(path)
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--daily-dir", type=Path, default=DAILY)
    ap.add_argument("--calibration", type=Path, default=ROOT / "data" / "calibration" / "live_calibration.json")
    ap.add_argument("--out-dir", type=Path, default=ROOT / "docs" / "data")
    ap.add_argument("--max-days", type=int, default=7)
    args = ap.parse_args()

    target = build_dashboard_data(
        daily_dir=args.daily_dir,
        calibration_path=args.calibration,
        out_dir=args.out_dir,
        max_days=args.max_days,
    )
    print(f"Dashboard verisi üretildi -> {target}")


if __name__ == "__main__":
    main()
