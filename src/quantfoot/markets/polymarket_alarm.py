"""Bağımsız Polymarket Maç Önü + Canlı Para Akışı / Steam Alarm Motoru.

Nesine'nin +%4/+%6 EV kapısından tamamen bağımsız çalışır:
  * Maç önü (15 dk - 24 saat): sert 1s/6s steam, balina nakit akışı ve emir duvarı dengesizliği
  * Canlı maç (0 - 125 dk): 5 dk / 15 dk hızlı kayma ve canlı balina süpürmesi (bitmiş maç korumalı)
"""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from typing import Any, Mapping, Sequence

TSI = dt.timezone(dt.timedelta(hours=3))
_SIDE_TR = {"HOME": "MS 1", "DRAW": "MS X", "AWAY": "MS 2"}
_SIDE_IDX = {"HOME": 0, "DRAW": 1, "AWAY": 2}


@dataclass(frozen=True)
class AlarmThresholds:
    # Maç önü eşikleri
    pre_min_minutes: float = 15.0
    pre_min_volume_usd: float = 20_000.0
    pre_max_spread: float = 0.035
    pre_steam_1h: float = 0.035          # son 1 saatte >= +%3,5 olasılık kayması
    pre_steam_6h: float = 0.060          # son 6 saatte >= +%6,0 olasılık kayması
    pre_whale_net_usd: float = 5_000.0   # son 60 dk net balina alımı >= $5.000
    pre_wall_imbalance: float = 0.60     # alış duvarı dengesizliği >= +0.60
    pre_wall_bid_usd: float = 4_000.0    # alış duvarı >= $4.000
    pre_wall_min_delta_1h: float = 0.020 # duvar + en az +%2 1s hareket
    pre_cooldown_min: float = 120.0
    pre_resurge_extra: float = 0.025
    # Canlı maç eşikleri
    live_min_volume_usd: float = 25_000.0
    live_max_spread: float = 0.050
    live_surge_5m: float = 0.060         # canlıda 5 dk içinde >= +%6 olasılık sıçraması
    live_surge_15m: float = 0.080        # canlıda 15 dk içinde >= +%8 olasılık sıçraması
    live_whale_net_usd: float = 4_000.0  # canlıda son 20 dk >= $4.000 balina alımı
    live_whale_min_delta_5m: float = 0.025
    live_cooldown_min: float = 20.0
    live_resurge_extra: float = 0.050


def _pick_best_side(rec: Mapping[str, Any], th: AlarmThresholds) -> dict[str, Any] | None:
    pm = rec.get("polymarket_meta") or {}
    is_live = bool(pm.get("is_live"))
    vol = float(pm.get("volume_usd") or 0.0)
    spread = float(rec.get("x12_spread") or 1.0)
    x12 = rec.get("x12") or []
    if len(x12) != 3:
        return None

    if is_live:
        if vol < th.live_min_volume_usd or spread > th.live_max_spread:
            return None
    else:
        if vol < th.pre_min_volume_usd or spread > th.pre_max_spread:
            return None

    steam_map = pm.get("steam") or {}
    depth_map = pm.get("side_depth") or {}
    side_whales = pm.get("side_whales") or {}

    best: dict[str, Any] | None = None
    for side in ("HOME", "DRAW", "AWAY"):
        whales = side_whales.get(side) or {}
        whale_net = float(whales.get("net_buy_usd") or 0.0)
        whale_max = float(whales.get("max_trade_usd") or 0.0)
        sd = steam_map.get(side) or {}
        if sd.get("stale_history"):
            continue
        d5 = float(sd.get("delta_5m") or 0.0)
        d15 = float(sd.get("delta_15m") or 0.0)
        d1h = float(sd.get("delta_1h") or 0.0)
        d6h = float(sd.get("delta_6h") or 0.0)
        dep = depth_map.get(side) or {}
        bid_usd = float(dep.get("bid_usd") or 0.0)
        imb = float(dep.get("imbalance") or 0.0)

        reasons: list[str] = []
        score = 0.0
        if is_live:
            if d5 >= th.live_surge_5m:
                reasons.append("CANLI_5DK_SICRAMA")
                score += d5 * 120.0
            if d15 >= th.live_surge_15m:
                reasons.append("CANLI_15DK_STEAM")
                score += d15 * 90.0
            if whale_net >= th.live_whale_net_usd and d5 >= th.live_whale_min_delta_5m:
                reasons.append("CANLI_BALINA")
                score += 6.0 + d5 * 80.0
        else:
            if d1h >= th.pre_steam_1h:
                reasons.append("STEAM_1S")
                score += d1h * 100.0
            if d6h >= th.pre_steam_6h:
                reasons.append("STEAM_6S")
                score += d6h * 60.0
            if whale_net >= th.pre_whale_net_usd and d1h >= 0.015:
                reasons.append("BALINA_AKISI")
                score += 5.0 + d1h * 80.0
            if imb >= th.pre_wall_imbalance and bid_usd >= th.pre_wall_bid_usd and d1h >= th.pre_wall_min_delta_1h:
                reasons.append("EMIR_DUVARI")
                score += 4.0 + imb * 3.0

        if not reasons:
            continue
        idx = _SIDE_IDX[side]
        fair_odds = float(x12[idx])
        prob = round(1.0 / fair_odds, 4) if fair_odds > 0 else 0.0
        cand = {
            "mode": "LIVE" if is_live else "PRE",
            "side": side,
            "selection": _SIDE_TR[side],
            "home": rec.get("home"),
            "away": rec.get("away"),
            "league": rec.get("league") or "-",
            "kickoff_utc": rec.get("kickoff_utc"),
            "elapsed_min": pm.get("elapsed_min"),
            "score": pm.get("score"),
            "prob": prob,
            "fair_odds": round(fair_odds, 2),
            "spread": round(spread, 4),
            "delta_5m": round(d5, 4),
            "delta_15m": round(d15, 4),
            "delta_1h": round(d1h, 4),
            "delta_6h": round(d6h, 4),
            "volume_usd": vol,
            "open_interest_usd": pm.get("open_interest_usd"),
            "bid_usd": bid_usd,
            "imbalance": imb,
            "whale_net_usd": whale_net,
            "whale_max_usd": whale_max,
            "reasons": reasons,
            "strength": round(score, 2),
            "key_delta": round(max(d5, d15) if is_live else max(d1h, d6h * 0.6), 4),
            "url": pm.get("url"),
        }
        if best is None or cand["strength"] > best["strength"]:
            best = cand
    return best


def scan_polymarket_alerts(
    refs: Sequence[Mapping[str, Any]],
    *,
    now: dt.datetime,
    thresholds: AlarmThresholds | None = None,
    state: Mapping[str, Mapping[str, Any]] | None = None,
) -> list[dict[str, Any]]:
    """Referans listesinden eşiği geçen ve soğuma süresinde olmayan alarmları döner."""
    thresholds = thresholds or AlarmThresholds()
    prev_state = state or {}
    out: list[dict[str, Any]] = []
    for rec in refs:
        cand = _pick_best_side(rec, thresholds)
        if cand is None:
            continue
        if cand["mode"] == "PRE":
            try:
                kickoff = dt.datetime.fromisoformat(str(cand["kickoff_utc"]).replace("Z", "+00:00"))
                if kickoff.tzinfo is None or kickoff - now < dt.timedelta(minutes=thresholds.pre_min_minutes):
                    continue
            except ValueError:
                continue
        key = f"{cand['mode']}|{cand['kickoff_utc']}|{cand['home']}|{cand['away']}|{cand['side']}"
        cand["alert_key"] = key
        prev = prev_state.get(key)
        if isinstance(prev, Mapping):
            last_ts = float(prev.get("ts") or 0.0)
            last_delta = float(prev.get("key_delta") or 0.0)
            age_min = (now.timestamp() - last_ts) / 60.0
            cool = thresholds.live_cooldown_min if cand["mode"] == "LIVE" else thresholds.pre_cooldown_min
            extra = thresholds.live_resurge_extra if cand["mode"] == "LIVE" else thresholds.pre_resurge_extra
            if age_min < cool and (cand["key_delta"] - last_delta) < extra:
                continue
        out.append(cand)
    out.sort(key=lambda a: (a["mode"] == "LIVE", a["strength"]), reverse=True)
    return out


def record_alert(state: dict[str, dict[str, Any]], alert: Mapping[str, Any], now: dt.datetime) -> None:
    state[str(alert["alert_key"])] = {
        "ts": now.timestamp(),
        "key_delta": float(alert.get("key_delta") or 0.0),
    }
    cutoff = now.timestamp() - 24 * 3600.0
    for k in [k for k, v in state.items() if float(v.get("ts") or 0.0) < cutoff]:
        del state[k]


def _pct_tr(val: float) -> str:
    sign = "+" if val >= 0 else "-"
    return f"{sign}%{abs(100.0 * val):.1f}".replace(".", ",")


def format_telegram_alert(alert: Mapping[str, Any]) -> str:
    """Polymarket canlı veya maç önü sinyalini kısa, okunaklı Telegram mesajına çevirir."""
    is_live = alert.get("mode") == "LIVE"
    badge = "🔴 CANLI POLYMARKET" if is_live else "⚡ POLYMARKET PARA AKIŞI"
    ko_raw = str(alert.get("kickoff_utc") or "")
    try:
        ko_str = dt.datetime.fromisoformat(ko_raw.replace("Z", "+00:00")).astimezone(TSI).strftime("%d.%m %H:%M")
    except ValueError:
        ko_str = ko_raw
    header_extra = f"(başlama saatinden ~{int(alert['elapsed_min'])} dk sonra)" if is_live and alert.get("elapsed_min") is not None else f"({ko_str} TSİ)"
    score_txt = f" · Skor {alert['score']}" if is_live and alert.get("score") else ""

    lines = [
        f"{badge} {header_extra}{score_txt}",
        f"⚽ {alert['home']} - {alert['away']} [{alert.get('league', '-')}]",
        f"🎯 Yön: {alert['selection']} | Olasılık %{100 * float(alert['prob']):.1f} (Adil ~{float(alert['fair_odds']):.2f} · Spread %{100 * float(alert['spread']):.1f})".replace(".", ","),
    ]
    moves: list[str] = []
    if is_live:
        if alert.get("delta_5m"):
            moves.append(f"5dk {_pct_tr(float(alert['delta_5m']))}")
        if alert.get("delta_15m"):
            moves.append(f"15dk {_pct_tr(float(alert['delta_15m']))}")
    else:
        if alert.get("delta_1h"):
            moves.append(f"1s {_pct_tr(float(alert['delta_1h']))}")
        if alert.get("delta_6h"):
            moves.append(f"6s {_pct_tr(float(alert['delta_6h']))}")
    if moves:
        lines.append(f"📈 Hareket: {' · '.join(moves)} ({', '.join(alert.get('reasons') or [])})")

    money_parts = [f"Hacim ${float(alert['volume_usd']):,.0f}"]
    if alert.get("open_interest_usd"):
        money_parts.append(f"OI ${float(alert['open_interest_usd']):,.0f}")
    if float(alert.get("whale_net_usd") or 0.0) > 0:
        money_parts.append(f"Balina net +${float(alert['whale_net_usd']):,.0f}")
    if float(alert.get("bid_usd") or 0.0) >= 2_000 and float(alert.get("imbalance") or 0.0) >= 0.4:
        money_parts.append(f"Alış duvarı ${float(alert['bid_usd']):,.0f} ({float(alert['imbalance']):+.2f})")
    lines.append(f"💰 {' · '.join(money_parts)}")
    if alert.get("url"):
        lines.append(f"🔗 {alert['url']}")
    return "\n".join(lines)
