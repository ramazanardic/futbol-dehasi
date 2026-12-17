"""Avrupa geneli sakat/cezalı oyuncu ve hakem kart ortalaması toplayıcısı (0 TL).

FPL (yalnız Premier Lig) sınırını aşmak için anahtarsız ESPN Soccer v2 uç noktalarını
kullanır: yaklaşan maçlarda eksik listesi + atanan hakem, biten maçlarda hakem kart
istatistiği biriktirerek Kart ve Yarı pazarları için sinyal üretir.
"""

from __future__ import annotations

import datetime as dt
from typing import Any, Iterable, Mapping

import requests

from quantfoot.data.arsiv import NON_PLAYED, espn_completed_phase, espn_head_referee
from quantfoot.data.fixture_scope import espn_fixture_excluded

ESPN_SCOREBOARD = "https://site.api.espn.com/apis/site/v2/sports/soccer/{league}/scoreboard"
ESPN_SUMMARY = "https://site.api.espn.com/apis/site/v2/sports/soccer/{league}/summary"
EUROPE_LEAGUES = (
    "eng.1",
    "esp.1",
    "ita.1",
    "ger.1",
    "fra.1",
    "tur.1",
    "ned.1",
    "por.1",
    "uefa.champions",
    "uefa.europa",
)
HTTP_HEADERS = {
    "User-Agent": "QuantFoot/0.2 (+https://github.com/ramazanardic/futbol-dehasi)",
    "Accept": "application/json",
}


def extract_official_and_injuries(summary: Mapping[str, Any]) -> dict[str, Any]:
    """ESPN maç özetinden hakem adı, takım sakat/cezalıları ve bitmiş maç kart sayısını çıkarır."""
    game_info = summary.get("gameInfo") or {}
    referee = espn_head_referee(game_info.get("officials"))

    injuries_by_team: dict[str, list[dict[str, str]]] = {}
    blocks = summary.get("injuries")
    # ESPN takım blokları gönderdiyse (boş olsalar bile) eksik bilgisi var demektir; hiç blok yoksa bilinmiyor.
    injuries_reported = isinstance(blocks, list) and any(isinstance(b, Mapping) and b.get("team") for b in blocks)
    for block in blocks or []:
        team_name = str(((block.get("team") or {}).get("displayName")) or "").strip()
        if not team_name:
            continue
        items: list[dict[str, str]] = []
        for inj in block.get("injuries") or []:
            athlete = inj.get("athlete") or {}
            player = str(athlete.get("displayName") or athlete.get("shortName") or "").strip()
            status = str(inj.get("status") or (inj.get("type") or {}).get("description") or "").strip()
            reason = str(inj.get("shortComment") or inj.get("longComment") or "").strip()
            if player:
                items.append({"player": player, "status": status or "Out", "reason": reason[:120]})
        if items:
            injuries_by_team[team_name] = items

    yellow_cards = 0
    red_cards = 0
    for ev in summary.get("keyEvents") or []:
        etype = str(((ev.get("type") or {}).get("text")) or "").lower()
        if "yellow card" in etype:
            yellow_cards += 1
        elif "red card" in etype:
            red_cards += 1

    return {
        "referee": referee,
        "injuries": injuries_by_team,
        "injuries_reported": injuries_reported,
        "yellow_cards": yellow_cards,
        "red_cards": red_cards,
    }


def update_referee_ledger(
    ledger: Mapping[str, Any],
    finished_matches: Iterable[Mapping[str, Any]],
) -> dict[str, Any]:
    """Biten maçların kart verisiyle hakem kart defterini idempotent olarak günceller."""
    out: dict[str, Any] = {
        "seen_event_ids": list(ledger.get("seen_event_ids") or []),
        "referees": {k: dict(v) for k, v in (ledger.get("referees") or {}).items()},
    }
    seen = set(out["seen_event_ids"])
    for m in finished_matches:
        ev_id = str(m.get("event_id") or "").strip()
        ref = str(m.get("referee") or "").strip()
        if not ev_id or not ref or ev_id in seen:
            continue
        seen.add(ev_id)
        out["seen_event_ids"].append(ev_id)
        rec = out["referees"].setdefault(
            ref,
            {"matches": 0, "yellow": 0, "red": 0, "avg_yellow": 0.0, "avg_red": 0.0, "avg_total_cards": 0.0},
        )
        rec["matches"] += 1
        rec["yellow"] += int(m.get("yellow_cards") or 0)
        rec["red"] += int(m.get("red_cards") or 0)
        n = rec["matches"]
        rec["avg_yellow"] = round(rec["yellow"] / n, 2)
        rec["avg_red"] = round(rec["red"] / n, 2)
        rec["avg_total_cards"] = round((rec["yellow"] + rec["red"]) / n, 2)
    out["updated_at"] = dt.datetime.now(dt.timezone.utc).isoformat()
    return out


def classify_card_and_injury_signal(
    ref_stats: Mapping[str, Any] | None,
    injuries: Mapping[str, list[dict[str, str]]],
    min_ref_matches: int = 3,
    injuries_reported: bool | None = None,
) -> dict[str, Any]:
    """Hakem kart ortalaması ve takım eksik sayısından Kart/Yarı pazar sinyali üretir.

    Kaynak eksik listesi vermediyse sinyal ``NORMAL`` değil ``VERI_YOK`` olur: eksik bilgisinin yokluğu,
    eksik oyuncunun yokluğu değildir. ``injuries_reported`` verilmezse boş liste de veri yok sayılır.
    """
    card_signal = "VERI_YOK"
    avg_cards = None
    if ref_stats and int(ref_stats.get("matches") or 0) >= min_ref_matches:
        avg_cards = float(ref_stats.get("avg_total_cards") or 0.0)
        if avg_cards >= 4.8:
            card_signal = "YUKSEK_KART"
        elif avg_cards <= 3.0:
            card_signal = "DUSUK_KART"
        else:
            card_signal = "ORTA_KART"

    if injuries_reported is None:
        injuries_reported = bool(injuries)
    max_absences = max((len(v) for v in injuries.values()), default=0)
    if not injuries_reported and max_absences == 0:
        injury_signal = "VERI_YOK"
    else:
        injury_signal = "KRITIK_EKSIK" if max_absences >= 4 else ("DIKKAT" if max_absences >= 2 else "NORMAL")
    return {
        "card_signal": card_signal,
        "ref_avg_cards": avg_cards,
        "injury_signal": injury_signal,
        "max_team_absences": max_absences,
    }


def scan_europe_leagues(
    dates: Iterable[str],
    leagues: tuple[str, ...] = EUROPE_LEAGUES,
    ledger: Mapping[str, Any] | None = None,
    timeout: float = 15.0,
    session: requests.Session | None = None,
    *,
    strict: bool = False,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Avrupa liglerinde yaklaşan maç eksik/hakem listesini ve güncel hakem defterini döndürür."""
    sess = session or requests.Session()
    upcoming: list[dict[str, Any]] = []
    finished: list[dict[str, Any]] = []
    seen_upcoming: set[str] = set()
    boards_ok = summary_attempts = summaries_ok = 0

    days = tuple(dates)
    for lg in leagues:
        for day in days:
            try:
                sb = sess.get(
                    ESPN_SCOREBOARD.format(league=lg),
                    params={"dates": day.replace("-", "")},
                    headers=HTTP_HEADERS,
                    timeout=timeout,
                )
                sb.raise_for_status()
                events = sb.json().get("events")
                if not isinstance(events, list):
                    continue
                boards_ok += 1
            except Exception:
                continue
            for ev in events:
                ev_id = str(ev.get("id") or "").strip()
                if not ev_id:
                    continue
                comp = (ev.get("competitions") or [{}])[0]
                participants = comp.get("competitors") or []
                names = {p.get("homeAway"): (p.get("team") or {}).get("displayName") for p in participants}
                if espn_fixture_excluded(ev, names.get("home"), names.get("away"), lg):
                    continue
                status = (comp.get("status") or ev.get("status") or {}).get("type") or {}
                state = str(status.get("state") or "").lower()
                if (ev.get("wasSuspended") or comp.get("wasSuspended")
                        or NON_PLAYED.search(str(status.get("name") or "").replace("_", " "))):
                    continue
                if state == "post":
                    if espn_completed_phase(status) != "FT":
                        continue
                elif state != "pre" or status.get("completed") is True:
                    continue
                summary_attempts += 1
                try:
                    sm = sess.get(
                        ESPN_SUMMARY.format(league=lg),
                        params={"event": ev_id},
                        headers=HTTP_HEADERS,
                        timeout=timeout,
                    )
                    sm.raise_for_status()
                    summary = sm.json()
                    info = extract_official_and_injuries(summary)
                    summaries_ok += 1
                except Exception:
                    continue
                if state == "post":
                    if not isinstance(summary.get("keyEvents"), list):
                        continue
                    finished.append({"event_id": ev_id, "league": lg, **info})
                elif ev_id not in seen_upcoming:
                    seen_upcoming.add(ev_id)
                    upcoming.append(
                        {
                            "event_id": ev_id,
                            "league": lg,
                            "name": ev.get("name"),
                            "kickoff": ev.get("date"),
                            "referee": info["referee"],
                            "injuries": info["injuries"],
                            "injuries_reported": info.get("injuries_reported", False),
                        }
                    )

    if strict and (boards_ok == 0 or (summary_attempts > 0 and summaries_ok == 0)):
        raise RuntimeError("ESPN: bülten veya maç özetleri doğrulanamadı; eski dosyalar korundu.")
    new_ledger = update_referee_ledger(ledger or {}, finished)
    ref_map = new_ledger.get("referees") or {}
    for row in upcoming:
        rstats = ref_map.get(row["referee"]) if row.get("referee") else None
        row["signals"] = classify_card_and_injury_signal(
            rstats, row.get("injuries") or {}, injuries_reported=row.get("injuries_reported")
        )
    return upcoming, new_ledger
