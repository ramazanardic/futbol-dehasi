"""Pre-kick-off check of every coupon leg, and closing-price (CLV) record.

    python scripts/kupon_kontrol.py kontrol --date 2026-11-20   # after running nesine_global.py on request
    python scripts/kupon_kontrol.py ozet                         # all days: does the pick beat the closing price?

`kontrol` compares each not-started leg of the day's coupons (tahminler/<QUANTFOOT_AI>/<date>/kupon_*x_*.json) with the
newest analysis (nesine_global.json, re-run with line-ups ~1 h before kick-off) and warns when a leg should be
reviewed: verified same-source raw market probability down >= 5 points, Nesine selection suspended, Nesine
odds under 1.20, an important absence announced after the price (research_block) or a new risk/steam flag.
Output: tahminler/<QUANTFOOT_AI>/<date>/kupon_kontrol.md (+ optional Telegram; Windows pop-up only on Windows).

Line-ups: in the 15-minute watcher (live odds), each not-started leg of a coupon in force whose kick-off is at most
LINEUP_WINDOW_MIN away is re-checked on the announced ESPN line-up (regular goalkeeper / top scorer / 3+ regulars
missing); until the line-up is out it is asked again on the next run, then the result is kept in kupon_kontrol_durum.json.

The watcher state keeps alerts separately from CLV. Both displays use the shared verified CLV ledger:
frozen coupon odds × the same direct source's pre-kickoff fair probability − 1.
"""

from __future__ import annotations

import argparse
from contextlib import redirect_stdout
import datetime as dt
import json
import logging
import math
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

from filelock import FileLock

ROOT = Path(__file__).resolve().parents[1]
from kupon_dosyalari import latest_coupons
from quantfoot.data.disabled_sources import discard_fotmob_snapshot
from quantfoot.evaluation.coupon_history import coupon_is_published
from quantfoot.data.nesine import TSI, betting_day
from quantfoot.evaluation.forecast_timing import aware_timestamp
from quantfoot.evaluation import clv_ledger
from quantfoot.settings import MAX_PRICE_AGE_H
from quantfoot.strategy.kupon_modu import is_known_sharp_ref
from quantfoot.paths import LazyAiArea  # noqa: E402

AREA = LazyAiArea()  # the asking AI's own folder
DAILY = AREA  # analysis, coupons, checks and CLV all live there
MIN_ODDS = 1.20
DROP_ALERT = 0.05   # global probability fell this much since the coupon was built
LINEUP_WINDOW_MIN = 75


def lineup_flags(m: dict) -> list[str] | None:
    """Line-up warnings of an ESPN-linked match; None while the line-ups are not announced (or no ESPN event)."""
    ev = (m.get("research") or {}).get("espn_event")
    if not ev:
        return None
    sys.path.insert(0, str(ROOT / "src"))
    from quantfoot.data import match_research as mr
    res = mr.research(str(ev))
    if not res or not any(t.get("lineup_announced") for t in (res.get("teams") or {}).values()):
        return None
    return mr.staleness_flags(res, None)


def _load(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


_META_JSON_PREFIXES = ("kupon_clv", "kupon_kontrol", "kupon_postmortem", "kupon_denetim")
_TARGET_STEM_RE = re.compile(r"^kupon_(\d+(?:\.\d+)?)x_")


def _iter_coupon_files(date: str) -> list[Path]:
    """Günün tüm kupon JSON dosyalarını döndür (CLV / kontrol / postmortem meta dosyaları hariç)."""
    day_dir = AREA / date
    if not day_dir.exists():
        return []
    return [
        f for f in sorted(day_dir.glob("kupon_*.json"))
        if not any(f.stem.startswith(pfx) for pfx in _META_JSON_PREFIXES)
        and isinstance(data := _load(f), dict) and coupon_is_published(f, data)
    ]


def _extract_coupons(data: dict) -> list[dict]:
    """Çoklu ('coupons'), tekil ('legs') ve sistem ('primary_system.legs') kupon şemalarını ortak listeye çevir."""
    if not isinstance(data, dict):
        return []
    if isinstance(data.get("coupons"), list):
        return [c for c in data["coupons"] if isinstance(c, dict) and isinstance(c.get("legs"), list) and c["legs"]]
    if isinstance(data.get("legs"), list) and data["legs"]:
        return [data]
    ps = data.get("primary_system")
    if isinstance(ps, dict) and isinstance(ps.get("legs"), list) and ps["legs"]:
        return [ps]
    return []


def active_coupons(date: str) -> set[str]:
    """Stems of the coupons currently in force: the latest file of every (target, family, mode) group."""
    standard = {path.stem for path in latest_coupons(AREA / date).values()}
    special = {path.stem for path in _iter_coupon_files(date)
               if not _TARGET_STEM_RE.match(path.stem) or not re.search(r"_[0-9]{4}$", path.stem)}
    return standard | special


def _number(value) -> float | None:
    try:
        n = float(value)
        return n if not isinstance(value, bool) and math.isfinite(n) else None
    except (TypeError, ValueError, OverflowError):
        return None


def _kickoff(leg: dict) -> dt.datetime | None:
    if "kickoff_iso" in leg:
        return aware_timestamp(leg["kickoff_iso"])
    raw = str(leg.get("kickoff") or "")
    if (stamp := aware_timestamp(raw)) is not None:
        return stamp
    # Older displays explicitly used TSİ and a complete local calendar date.
    for fmt in ("%Y-%m-%d %H:%M", "%Y-%m-%dT%H:%M"):
        try:
            return dt.datetime.strptime(raw, fmt).replace(tzinfo=TSI).astimezone(dt.timezone.utc)
        except ValueError:
            pass
    return None


def _normalize_leg(leg) -> dict | None:
    if not isinstance(leg, dict) or not str(leg.get("code", "")).isdigit():
        return None
    o = _number(leg.get("odds"))
    p = _number(next((leg[k] for k in ("p", "p_cal", "p_raw") if leg.get(k) is not None), None))
    if o is None or o <= 1:
        return None
    return {**leg, "code": int(leg["code"]), "odds": o, "p": p if p is not None and 0 < p < 1 else None,
            "match": str(leg.get("match") or ""), "market": str(leg.get("market") or ""),
            "selection": str(leg.get("selection") or leg.get("name") or ""),
            "kickoff": str(leg.get("kickoff") or leg.get("kickoff_iso") or "")}


def _leg_key(leg: dict) -> str:
    kick = _kickoff(leg)
    return json.dumps([leg["code"], leg.get("key") or leg["selection"], leg["match"],
                       kick.isoformat() if kick else leg["kickoff"], leg["odds"], leg["p"]],
                      ensure_ascii=False, separators=(",", ":"))


def coupon_legs(date: str) -> dict[str, dict]:
    """Keep different fixture identities and different recommendation prices separate."""
    legs: dict[str, dict] = {}
    for f in _iter_coupon_files(date):
        for i, c in enumerate(_extract_coupons(_load(f)), 1):
            for raw in c["legs"]:
                if (leg := _normalize_leg(raw)) is None:
                    continue
                entry = legs.setdefault(_leg_key(leg), {**leg, "coupons": []})
                label = f"{f.stem} #{i}"
                if label not in entry["coupons"]:
                    entry["coupons"].append(label)
    return legs


def live_odds() -> dict[int, dict[str, float]] | None:
    """Live Nesine odds (lower of two bulletin reads). The analysis file can be older than the coupons: on 20 Nov an
    older analysis showed a leg at 1.44 while the coupon was built and re-checked live at 1.61-1.64."""
    try:
        sys.path.insert(0, str(ROOT / "scripts"))
        from nesine_kupon import read_bulletin_odds  # noqa: PLC0415
        return read_bulletin_odds()[0] or None
    except Exception:  # noqa: BLE001 - fall back to the analysis odds
        return None


def _match_index(payload: dict) -> dict:
    out = {}
    for m in payload.get("matches") or []:
        if not isinstance(m, dict) or not str(m.get("code", "")).isdigit():
            continue
        code = int(m["code"])
        out[code] = None if code in out else m
    return out


def _save_alert_state(path: Path, state: dict) -> None:
    with tempfile.NamedTemporaryFile(dir=path.parent, encoding="utf-8", mode="w", delete=False) as fh:
        temp = Path(fh.name)
        try:
            json.dump(state, fh, ensure_ascii=False, indent=1)
            fh.close()
            temp.replace(path)
        finally:
            temp.unlink(missing_ok=True)


def watch_probability(leg, match, selection, snapshot_at, now):
    """Return same-layer probabilities only when the selected quote is independently fresh."""
    source, stamp = clv_ledger.direct_quote_identity(match, selection)
    current = _number(selection.get("fair_prob"))
    if (not source or not is_known_sharp_ref(source) or not stamp or not snapshot_at or stamp > snapshot_at
            or not dt.timedelta() <= now - stamp <= dt.timedelta(hours=MAX_PRICE_AGE_H)
            or current is None or not 0 < current < 1):
        return None, None
    opening = leg.get("opening_reference")
    old = _number(leg.get("p_raw"))
    if not isinstance(opening, dict) or opening.get("source") != source or old is None or not 0 < old < 1:
        return None, current
    original_at, original = aware_timestamp(opening.get("at")), _number(opening.get("fair_prob"))
    if (original_at is None or original is None or not original_at <= stamp or abs(original - old) > 1e-6
            or (original_at == stamp and abs(current - old) > 1e-6)):
        return None, current
    return old, current


def check(date: str, now: dt.datetime | None = None, live: dict | None = None,
          lineups=None, active: set[str] | None = None) -> tuple[list[dict], dict]:
    """Show fixture-verified watcher observations; never write standalone CLV estimates."""
    if dt.date.fromisoformat(date).isoformat() != date:
        raise ValueError("date must be YYYY-MM-DD")
    now = aware_timestamp(now if now is not None else dt.datetime.now(TSI))
    if now is None:
        raise ValueError("watcher clock must have a timezone")
    raw = discard_fotmob_snapshot(_load(DAILY / date / "nesine_global.json"))
    analysis = raw if isinstance(raw, dict) else {}
    by_code = _match_index(analysis)
    snap = aware_timestamp(analysis.get("generated_at"))
    fresh = snap is not None and dt.timedelta() <= now - snap <= clv_ledger.MAX_NESINE_AGE
    legs = coupon_legs(date)
    if not legs:
        return [], {}
    state_path = Path(AREA / date / "kupon_kontrol_durum.json")
    rows = []
    with FileLock(str(state_path) + ".lock", timeout=15):
        raw_state = _load(state_path)
        state = raw_state if isinstance(raw_state, dict) else {}
        for lid, leg in legs.items():
            code, kick = int(leg["code"]), _kickoff(leg)
            m = by_code.get(code)
            same_fixture = bool(m and kick and aware_timestamp(m.get("kickoff_iso")) == kick
                                and m.get("home") and m.get("away")
                                and f"{m['home']} - {m['away']}" == leg["match"])
            started = kick is not None and kick <= now
            row = {"lid": lid, "leg": leg, "started": started, "p_now": None, "p_then_raw": None, "odds_now": None, "odds_source": None, "warn": []}
            rec = state.get(lid)
            if not isinstance(rec, dict):
                rec = state[lid] = {}
            if not started:
                warn = row["warn"]
                if live is not None:
                    from nesine_kupon import confirmed_quote
                    q = confirmed_quote(live, code, leg.get("key"), kick, now,
                                        expected_match=leg.get("match") or "", min_lead=dt.timedelta())
                    if q is not None and now - q.observed_at <= clv_ledger.MAX_NESINE_AGE:
                        row.update(odds_now=q.price, odds_source="live")
                        if q.price < MIN_ODDS:
                            warn.append(f"Nesine oranı {q.price:.2f}: 1,20 altında")
                    else:
                        warn.append("Nesine'de yok / askıda veya oran doğrulanamadı")
                if not same_fixture:
                    warn.append("maç kimliği veya başlama saati doğrulanamadı")
                elif not fresh or m.get("status") != "fiyatlandı":
                    warn.append("güncel analiz fiyatı doğrulanamadı")
                else:
                    key = leg.get("key")
                    picks = [x for x in m.get("selections") or []
                             if isinstance(x, dict) and key and x.get("key") == key]
                    s = picks[0] if len(picks) == 1 else None
                    if s is None:
                        warn.append("pazar anahtarı doğrulanamadı")
                    else:
                        old, current = watch_probability(leg, m, s, snap, now)
                        row["p_then_raw"], row["p_now"] = old, current
                        if current is None:
                            warn.append("seçimin güncel referans fiyatı doğrulanamadı")
                        elif old is None:
                            warn.append("ham olasılık değişimi aynı kaynakla doğrulanamadı")
                        elif old - current >= DROP_ALERT - 1e-12:
                            warn.append(f"ham piyasa olasılığı {100 * (old - current):.0f} puan düştü")
                        if live is None:
                            observed = aware_timestamp(m.get("nesine_captured_utc"))
                            o = _number(s.get("odds")) if observed and dt.timedelta() <= now - observed <= clv_ledger.MAX_NESINE_AGE else None
                            if o is not None and o > 1:
                                row.update(odds_now=o, odds_source="analysis")
                                if o < MIN_ODDS:
                                    warn.append(f"Nesine analiz kaydı {o:.2f}: 1,20 altında")
                            else:
                                warn.append("Nesine analiz oranı doğrulanamadı")
                    if m.get("research_block"):
                        warn.append(f"önemli eksik: {m['research_block']}")
                    res = m.get("research") or {}
                    warn.extend(f"uyarı: {fl}" for fl in res.get("flags") or [])
                    in_force = active is None or any(c.split(" #")[0] in active for c in leg["coupons"])
                    if lineups and in_force and "lineup" not in rec and kick - now <= dt.timedelta(minutes=LINEUP_WINDOW_MIN):
                        try:
                            flags = lineups(m)
                        except Exception as exc:  # noqa: BLE001
                            flags = None
                            print(f"ilk 11 alınamadı ({leg['match']}): {type(exc).__name__}")
                        if flags is not None:
                            rec["lineup"] = flags
                    warn.extend(f"ilk 11: {fl}" for fl in rec.get("lineup") or [])
            alerted = set(rec.get("delivered_warnings") or [])
            row["new_warn"] = [w for w in row["warn"] if w not in alerted]
            rows.append(row)
        _save_alert_state(state_path, state)
    closes = clv_ledger.verified_coupon_closings(Path(AREA / "clv_defteri.jsonl"), now=now, date=date)
    return rows, {r["id"]: r for r in closes}


def coupon_totals(date: str, rows: list[dict]) -> list[dict]:
    """Each coupon's total Nesine odds on the live odds of its not-started legs (started legs keep their odds):
    the target is a MINIMUM (user rule), so a coupon that slipped under it must be flagged before it is played."""
    now_odds = {r["lid"]: r["odds_now"] for r in rows if not r["started"]}
    out = []
    for f in _iter_coupon_files(date):
        data = _load(f) or {}
        m_tgt = _TARGET_STEM_RE.match(f.stem)
        raw_tgt = data.get("target")
        if raw_tgt is None and m_tgt:
            raw_tgt = m_tgt.group(1)
        if raw_tgt is None:
            continue
        target = _number(raw_tgt)
        if target is None or target <= 1:
            continue
        for i, c in enumerate(_extract_coupons(data), 1):
            built = _number(c.get("nesine_odds", c.get("total_odds")))
            if built is None or built <= 1:
                continue
            total, missing = 1.0, False
            for raw in c["legs"]:
                if (leg := _normalize_leg(raw)) is None:
                    missing = True
                    continue
                lid = _leg_key(leg)
                if lid in now_odds and now_odds[lid] is None:
                    missing = True
                total *= now_odds.get(lid) or leg["odds"]
            out.append({"coupon": f"{f.stem} #{i}", "target": target, "built": built, "now": round(total, 2),
                        "below": not missing and total < target - 1e-9, "missing": missing})
    return out


def _clv_stats(verified: list[dict]) -> dict:
    vals = [float(r["clv"]) for r in verified]
    n = len(vals)
    return {"n": n, "mean": sum(vals) / n if n else None, "pos": sum(x > .0005 for x in vals),
            "neg": sum(x < -.0005 for x in vals)}


def _fmt_stats(st: dict) -> str:
    if not st["n"]:
        return "doğrulanmış kapanış kaydı yok"
    return (f"{st['n']} bacak · ortalama CLV **{st['mean']:+.2%}** · lehimize {st['pos']}, "
            f"aleyhimize {st['neg']}, değişmeyen {st['n'] - st['pos'] - st['neg']}")


def _closing_for_leg(closes, leg: dict) -> dict | None:
    kick = _kickoff(leg)
    filenames = {c.partition(" #")[0] + ".json" for c in leg["coupons"]}
    matching = [r for r in closes if r["code"] == leg["code"] and r["market_key"] == leg.get("key")
                and r["match"] == leg["match"] and aware_timestamp(r["kickoff_utc"]) == kick
                and float(r["odds_taken"]) == leg["odds"] and r["coupon_file"] in filenames]
    return matching[0] if len(matching) == 1 else None


def _notify(text: str) -> bool:
    delivered = False
    topic = os.environ.get("NTFY_TOPIC", "").strip()
    if topic:  # telefona anlık bildirim (ntfy uygulaması); konu adını kullanıcı seçer
        try:
            import requests  # noqa: PLC0415
            requests.post(f"https://ntfy.sh/{topic}", data=text.encode("utf-8"), timeout=15,
                          headers={"Title": "QuantFoot kupon uyarisi"}).raise_for_status()
            delivered = True
        except Exception as exc:  # noqa: BLE001 - optional channel
            logging.getLogger(__name__).warning("ntfy bildirimi gönderilemedi: %s", type(exc).__name__)
    try:
        sys.path.insert(0, str(ROOT / "scripts"))
        from notify_telegram import send_telegram_message  # noqa: PLC0415
        delivered = bool(send_telegram_message(text)) or delivered
    except Exception as exc:  # noqa: BLE001 - optional channel
        logging.getLogger(__name__).warning("Telegram bildirimi gönderilemedi: %s", type(exc).__name__)
    if os.name == "nt":
        try:
            result = subprocess.run(["msg", os.environ.get("USERNAME", "*"), "/TIME:900", text[:250]],
                                    capture_output=True, timeout=30)
            delivered = delivered or (result.returncode == 0 and len(text) <= 250)
        except (OSError, subprocess.SubprocessError):
            logging.getLogger(__name__).warning("Windows msg uyarısı gönderilemedi", exc_info=True)
    return delivered


def deliver_watch_alerts(date, rows, active, now, *, sender=None):
    """Record alerts only after a channel accepted them, not while preparing a report."""
    if sender is None:
        sender = _notify
    candidates = []
    for row in rows:
        leg = row["leg"]
        kickoff = _kickoff(leg)
        if (not row["started"] and kickoff is not None and now < kickoff and row["warn"]
                and any(c.split(" #")[0] in active for c in leg["coupons"])):
            candidates.append((row, leg))
    if not candidates:
        return 0
    state_path = Path(AREA / date / "kupon_kontrol_durum.json")
    delivered = 0
    with FileLock(str(state_path) + ".lock", timeout=15):
        state = _load(state_path)
        state = state if isinstance(state, dict) else {}
        for row, leg in candidates:
            rec = state.get(row["lid"])
            if not isinstance(rec, dict):
                rec = state[row["lid"]] = {}
            sent = set(rec.get("delivered_warnings") or [])
            # Individual alerts avoid marking a truncated Windows notification as complete.
            for warning in row["warn"]:
                if warning not in sent and sender(f"QuantFoot kupon uyarısı: {leg['match']} {leg['selection']}: {warning}") is True:
                    sent.add(warning)
                    rec["delivered_warnings"] = sorted(sent)
                    _save_alert_state(state_path, state)
                    delivered += 1
    return delivered


def cmd_kontrol(date: str, notify: bool = True) -> None:
    if dt.date.fromisoformat(date).isoformat() != date:
        raise ValueError("date must be YYYY-MM-DD")
    live = live_odds()
    now = dt.datetime.now(TSI)
    lpath = Path(AREA / "clv_defteri.jsonl")
    payload = discard_fotmob_snapshot(_load(DAILY / date / "nesine_global.json"))
    if isinstance(payload, dict) and lpath.is_file():
        clv_ledger.update_closing_lines(lpath, payload, date_filter=date, now=now)
    rows, clv = check(date, now, live, lineups=lineup_flags, active=active_coupons(date))
    if not rows:
        print(f"{date}: kupon yok")
        return
    md = [f"# {date} — kupon bacakları maç öncesi kontrol ({now:%H:%M} TSİ)", "",
          "İlk 11'ler ~1 saat önce açıklandıktan sonra yeniden yapılan analizle karşılaştırma. "
          "Olasılık sütunu yalnız ham piyasa olasılığıdır; kuponun kalibre edilmiş P'siyle karıştırılmaz. "
          "Anlık bülten okunamadıysa oran bir analiz kaydı olarak işaretlenir.", "",
          "| Saat | Maç | Seçim | Oran (kupon → şimdi) | Ham piyasa P (ilk → şimdi) | Durum | Kupon |",
          "|---|---|---|---|---|---|---|"]
    for r in sorted(rows, key=lambda x: x["leg"]["kickoff"]):
        leg = r["leg"]
        if r["started"]:
            rec = _closing_for_leg(clv.values(), leg)
            durum = "başladı" + (f" · doğrulanmış CLV {float(rec['clv']):+.2%}" if rec else "")
            odds, prob = f"{leg['odds']:.2f}", "-"
        else:
            durum = "⚠ " + "; ".join(r["warn"]) if r["warn"] else "✓ kontrol edildi"
            odds = f"{leg['odds']:.2f} → {r['odds_now']:.2f}" if r["odds_now"] else f"{leg['odds']:.2f} → -"
            if r["odds_source"] == "analysis":
                odds += " (analiz kaydı)"
            p_then = f"%{100 * r['p_then_raw']:.1f}" if r["p_then_raw"] is not None else "-"
            p_now = f"%{100 * r['p_now']:.1f}" if r["p_now"] is not None else "-"
            prob = f"{p_then} → {p_now}"
        md.append(f"| {leg['kickoff'][-5:]} | {leg['match']} | {leg['market']}: {leg['selection']} | {odds} | {prob} | "
                  f"{durum} | {', '.join(leg['coupons'])} |")
    totals = coupon_totals(date, rows)
    if totals:
        md += ["", "**Kupon toplam oranları (son doğrulanmış kayıt; kupon yeniden kurulmaz):**", "",
               "| Kupon | En az | Kurulduğunda | Şimdi | Durum |", "|---|---|---|---|---|"]
        md += [f"| {t['coupon']} | {t['target']:g} | {t['built']:.2f} | {t['now']:.2f} | "
               + ("⚠ oranı doğrulanamayan bacak var" if t["missing"] else
                  "⚠ minimumun altına düştü" if t["below"] else "✓") + " |"
               for t in totals]
    md += ["", f"**Kapanış fiyatı (CLV), bugün:** {_fmt_stats(_clv_stats(list(clv.values())))}", ""]
    out = AREA / date / "kupon_kontrol.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(md), encoding="utf-8")
    active = active_coupons(date)
    fresh = [r for r in rows if r["new_warn"] and not r["started"]
             and any(c.split(" #")[0] in active for c in r["leg"]["coupons"])]  # alerts only for coupons in force
    print(f"{len(rows)} bacak kontrol edildi, {sum(1 for r in rows if r['warn'] and not r['started'])} uyarı "
          f"({len(fresh)} yeni) -> {out}")
    if fresh and notify:
        deliver_watch_alerts(date, rows, active, dt.datetime.now(TSI))

LINEUP_ALERT_DROP_PP = 5.0


def _lineup_alert_entries(checks, drop_pp):
    """Only like-for-like raw sharp-market moves, never the calibrated banko threshold."""
    for c in checks:
        if c.get("status") != "refreshed" or c.get("same_reference_source") is not True:
            continue
        old, new, odds = (_number(c.get(k)) for k in ("old_p", "new_p", "odds"))
        kickoff = aware_timestamp(c.get("kickoff_iso"))
        if (old is None or new is None or not 0 < old < 1 or not 0 < new < 1 or odds is None or odds <= 1
                or not c.get("code") or not c.get("key") or kickoff is None or not c.get("match")):
            continue
        if round((old - new) * 100, 3) >= drop_pp:
            identity = json.dumps([c["code"], kickoff.isoformat(), c["key"]], separators=(",", ":"))
            yield identity, (f"{c['match']} {c.get('selection')}: ham piyasa P %{100 * old:.0f} → %{100 * new:.0f} "
                             f"(ilk 11 sonrası, aynı kaynak, oran {odds:.2f})")


def lineup_alerts(checks: list[dict], drop_pp: float = LINEUP_ALERT_DROP_PP) -> list[str]:
    return [message for _, message in _lineup_alert_entries(checks, drop_pp)]


def deliver_lineup_alerts(checks, sent_path, *, sender=None):
    if sender is None:
        sender = _notify
    entries = list(_lineup_alert_entries(checks, LINEUP_ALERT_DROP_PP))
    if not entries:
        return 0
    sent_path.parent.mkdir(parents=True, exist_ok=True)
    delivered = 0
    with FileLock(str(sent_path) + ".lock", timeout=15):
        old = _load(sent_path)
        sent = {k for k in old if isinstance(k, str)} if isinstance(old, list) else set()
        for key, message in entries:
            if key not in sent and sender(f"İlk 11 sonrası oran hareketi: {message}") is True:
                sent.add(key)
                _save_alert_state(sent_path, sorted(sent))
                delivered += 1
    return delivered

def cmd_ilk11(date: str, *, shadow_out: Path | None = None) -> list[dict]:
    """Opt-in check: confirmed ESPN line-ups trigger one targeted, in-memory pricing batch."""
    if dt.date.fromisoformat(date).isoformat() != date:
        raise ValueError("date must be YYYY-MM-DD")
    if shadow_out is not None and shadow_out.exists():
        raise FileExistsError(shadow_out)
    from nesine_global import analyze_day
    from post_lineup_recheck import compare_leg, confirmed_xi, first_seen
    from quantfoot.data import match_research as mr

    now = dt.datetime.now(dt.timezone.utc)
    original = discard_fotmob_snapshot(_load(DAILY / date / "nesine_global.json")) or {}
    index = _match_index(original)
    active = active_coupons(date)
    eligible, reports, observed = [], [], {}
    for leg in coupon_legs(date).values():
        if not any(c.split(" #")[0] in active for c in leg["coupons"]):
            continue
        kickoff, m = _kickoff(leg), index.get(leg["code"])
        if (kickoff is None or not dt.timedelta() < kickoff - now <= dt.timedelta(minutes=LINEUP_WINDOW_MIN)
                or not m or aware_timestamp(m.get("kickoff_iso")) != kickoff
                or f"{m.get('home')} - {m.get('away')}" != leg["match"]):
            continue
        event = str((m.get("research") or {}).get("espn_event") or "")
        cache_key = (leg["code"], event, kickoff)
        if cache_key not in observed:
            summary = None
            try:
                summary = mr._summary(event) if event else None
                xi = confirmed_xi(summary, event, kickoff, mr._starters) if event else None
            except Exception as exc:
                logging.getLogger(__name__).warning("İlk 11 doğrulanamadı: %s", type(exc).__name__)
                xi = None
            observed[cache_key] = xi, dt.datetime.now(dt.timezone.utc), summary
        xi, checked, summary = observed[cache_key]
        if xi is None or checked >= kickoff:
            reports.append({"code": leg["code"], "match": leg["match"], "selection": leg["selection"],
                            "status": "lineup_unverified"})
        else:
            eligible.append((leg, kickoff, m, xi, checked, summary))
    if not eligible:
        return reports

    state_path = Path(AREA / date / "kupon_kontrol_ilk11.json")
    with FileLock(str(state_path) + ".lock", timeout=15):
        old = _load(state_path)
        state = old if isinstance(old, dict) else {}
        checked = [(leg, kickoff, first_seen(state, m, kickoff, xi, seen))
                   for leg, kickoff, m, xi, seen, _ in eligible]
        _save_alert_state(state_path, state)
    if shadow_out is not None:
        from quantfoot.evaluation.lineup_shadow import METHOD, freeze

        pairs, tried = [], set()
        for (_, kickoff, m, xi, seen, summary), (_, _, first) in zip(eligible, checked):
            key = (str(m["code"]), kickoff)
            if key in tried:
                continue
            tried.add(key)
            try:
                with redirect_stdout(sys.stderr):
                    research = mr.research(str(m["research"]["espn_event"]), summary=summary)
                pair = freeze({**m, "analysis_generated_at": original.get("generated_at")},
                              xi, research, first, seen, dt.datetime.now(dt.timezone.utc))
            except Exception as exc:
                logging.getLogger(__name__).warning("Gölge kadro verisi alınamadı: %s", type(exc).__name__)
                continue
            if pair is not None:
                pairs.append(pair)
        with shadow_out.open("x", encoding="utf-8") as f:
            json.dump({"method": METHOD, "checked_fixtures": len(tried), "pairs": pairs}, f,
                      ensure_ascii=True, allow_nan=False)
    try:
        with redirect_stdout(sys.stderr):
            new_rows, _, _ = analyze_day(dt.date.fromisoformat(date), verbose=False, with_research=False,
                                         match_codes={leg["code"] for leg, _, _ in checked},
                                         use_weather=False, with_web_research=False)
    except Exception as exc:
        logging.getLogger(__name__).warning("İlk 11 sonrası fiyat alınamadı: %s", type(exc).__name__)
        new_rows = []
    current = dt.datetime.now(dt.timezone.utc)
    fresh = _match_index({"matches": new_rows})
    return reports + [compare_leg(leg, kickoff, seen, current, fresh.get(leg["code"]))
                      for leg, kickoff, seen in checked]


def cmd_ozet() -> None:
    now = dt.datetime.now(TSI)
    verified = clv_ledger.verified_coupon_closings(Path(AREA / "clv_defteri.jsonl"), now=now)
    md = ["# Kupon bacakları: doğrulanmış kapanış oranı (CLV)", "",
          "CLV = kupondaki Nesine oranı × doğrulanmış kapanış olasılığı − 1. "
          "Eski kupon takip dosyasındaki zaman ve kaynak kanıtı olmayan sayılar bu özete girmez.", "",
          "| Gün | Bacak | Ortalama CLV | Lehimize | Aleyhimize |", "|---|---|---|---|---|"]
    days = sorted({r["date"] for r in verified})
    for day in days:
        st = _clv_stats([r for r in verified if r["date"] == day])
        md.append(f"| {day} | {st['n']} | {st['mean']:+.2%} | {st['pos']} | {st['neg']} |")
    md += ["", f"**Toplam:** {_fmt_stats(_clv_stats(verified))}", ""]
    out = AREA / "clv.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(md), encoding="utf-8")
    print(f"-> {out}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    k = sub.add_parser("kontrol")
    k.add_argument("--date", default=betting_day())
    k.add_argument("--sessiz", action="store_true", help="Pop-up / Telegram uyarısı gönderme")
    lineup = sub.add_parser("ilk11", help="Teyitli ilk 11 sonrası oranları kuponu değiştirmeden yeniden hesapla")
    lineup.add_argument("--date", default=betting_day())
    lineup.add_argument("--golge-dosya", type=Path, help="Kadro etki testi için yeni yerel tahmin paketi")
    lineup.add_argument("--bildir", action="store_true",
                        help=f"Aynı kaynakta ham piyasa P’si {LINEUP_ALERT_DROP_PP:g}+ puan düşerse uyarı gönder")
    sub.add_parser("ozet")
    args = ap.parse_args()
    if args.cmd == "kontrol":
        cmd_kontrol(args.date, notify=not args.sessiz)
    elif args.cmd == "ilk11":
        try:
            checks = cmd_ilk11(args.date, shadow_out=args.golge_dosya)
        except FileExistsError:
            ap.error("Gölge dosyası mevcut; üzerine yazılmaz")
        print(json.dumps({"checks": checks}, ensure_ascii=True))
        if args.bildir:
            sent_path = Path(AREA / args.date / "kupon_kontrol_ilk11_bildirim.json")
            deliver_lineup_alerts(checks, sent_path)
    else:
        cmd_ozet()


if __name__ == "__main__":
    main()
