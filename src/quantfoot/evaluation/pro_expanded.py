"""Separate prospective Pro ledger for explicitly verified calendar-year leagues."""
from __future__ import annotations

import csv
import datetime as dt
import hashlib
import io
import math
from collections import Counter, defaultdict
from pathlib import Path

from quantfoot.data.fixture_identity import fixture_similarity
from quantfoot.data.open_matchday import OpenMatchdayFixture, forecast_from_league_data
from quantfoot.evaluation import ileri_kayit as ik
from quantfoot.models.xg_dixon_coles import MatchObservation

SOURCE = "Betfair Borsası (football-data)"
LEAGUES = {"Argentina Liga Profesional": ("ARG", "Argentina", "Liga Profesional"),
           "USA MLS": ("USA", "USA", "MLS")}
MAX_SOURCE_AGE = dt.timedelta(hours=48)
MAX_FIXTURE_GAP = dt.timedelta(minutes=5)
MAX_TEAM_AGE = dt.timedelta(days=21)
MISSING = ("ilk11", "sakat_cezali", "oyuncu_istatistikleri", "devre_sut", "devre_xg", "tarafsiz_saha")


def calendar_history(raw: bytes, country: str, league: str, before: dt.date):
    """One score per prior game; a conflicting source invalidates the league for this run."""
    unique = {}
    for row in csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))):
        if (row.get("Country"), row.get("League"), row.get("Season")) != (country, league, str(before.year)):
            continue
        try:
            day = dt.datetime.strptime(row["Date"], "%d/%m/%Y").date()
            h, a = row["Home"].strip(), row["Away"].strip()
            hg, ag = int(row["HG"]), int(row["AG"])
            result = "H" if hg > ag else "A" if ag > hg else "D"
            if (not dt.date(before.year, 1, 1) <= day < before or min(hg, ag) < 0
                    or not h or not a or h == a or row.get("Res") != result):
                continue
        except (KeyError, TypeError, ValueError):
            continue
        key = (day, h, a)
        match = MatchObservation(h, a, hg, ag, day)
        if key in unique and unique[key] != match:
            raise ValueError("aynı maç için çelişkili skor")
        unique[key] = match
    return [unique[k] for k in sorted(unique)]


def _anchor(ref, candidates, now):
    kickoff = ik.utc(ref["kickoff_utc"])
    ranks = []
    for row in candidates:
        try:
            ko = ik.utc(row["kickoff_utc"])
            seen = ik.utc(row["kayit_utc"])
            gap = abs(ko - kickoff)
            if gap > MAX_FIXTURE_GAP or not seen <= now < ko:
                continue
            score = min(fixture_similarity(ref[k], row[k]) for k in ("home", "away"))
            if score >= .85:
                ranks.append(((score, -gap.total_seconds()), row))
        except (KeyError, TypeError, ValueError):
            continue
    ranks.sort(key=lambda x: x[0], reverse=True)
    if not ranks or (len(ranks) > 1 and ranks[0][0] == ranks[1][0]):
        return None
    return ranks[0][1]


def record(ledger, root: Path, refs: dict, now: dt.datetime, clock, version, *, horizon_hours=12):
    """Use already collected data, with a separate ledger not read by live selection logic."""
    stats = {"added": 0, "eksikler": {}}
    missing = Counter()
    try:
        observed = ik.utc(refs.get("full_utc"))
        if not dt.timedelta(0) <= now - observed <= MAX_SOURCE_AGE:
            raise ValueError
    except (TypeError, ValueError):
        return {**stats, "eksikler": {"kaynak_eski_veya_teyitsiz": 1}}
    existing = {r["id"] for r in ledger.read("pro") + ledger.read("pro_golge")}
    candidates = list(ik.prematch(ledger.read_canonical("tahminler")[0]).values())
    groups = defaultdict(list)
    associated = defaultdict(set)
    seen = set()
    for ref in refs.get("references", ()):
        key = ref.get("league")
        if key not in LEAGUES or ref.get("source") != SOURCE:
            continue
        try:
            kickoff = ik.utc(ref["kickoff_utc"])
            fetched = ik.utc(ref["fetched_utc"])
            if not now < kickoff <= now + dt.timedelta(hours=horizon_hours) or not dt.timedelta(0) <= now - fetched <= MAX_SOURCE_AGE:
                continue
            identity = (key, kickoff, ref["home"], ref["away"])
            if identity in seen:
                continue
            seen.add(identity)
            anchor = _anchor(ref, candidates, now)
            if anchor is None:
                missing[f"{key}:mac_kimligi"] += 1
                continue
        except (KeyError, TypeError, ValueError):
            missing[f"{key}:kaynak_satiri"] += 1
            continue
        if anchor["id"] in existing:
            continue
        associated[anchor["id"]].add(identity)
        groups[key].append((ref, anchor))
    for key, matches in sorted(groups.items()):
        code, country, league = LEAGUES[key]
        try:
            raw = (root / "new_leagues" / f"{code}.csv").read_bytes()
            past = calendar_history(raw, country, league, now.date())
        except (OSError, UnicodeError, ValueError):
            missing[f"{key}:skor_arsivi"] += len(matches)
            continue
        sha = hashlib.sha256(raw).hexdigest()
        by_team = defaultdict(list)
        for m in past:
            by_team[m.home].append(m.date)
            by_team[m.away].append(m.date)
        fixtures = []
        anchors = {}
        for ref, anchor in matches:
            mid = anchor["id"]
            if len(associated[mid]) != 1:
                missing[f"{key}:mac_kimligi"] += 1
                continue
            h, a = ref["home"], ref["away"]
            eligibility = [by_team.get(t, []) for t in (h, a)]
            if len(past) < 10 or any(len(dates) < 5 or now.date() - max(dates) > MAX_TEAM_AGE for dates in eligibility):
                missing[f"{key}:takim_gecmisi"] += 1
                continue
            ko = ik.utc(anchor["kickoff_utc"])
            fixtures.append(OpenMatchdayFixture(None, ko.date().isoformat(), ko.strftime("%H:%M"), h, a, ik.iso(ko), mid))
            anchors[mid] = (ko, ref)
        for offset in range(0, len(fixtures), 40):
            batch = fixtures[offset:offset + 40]
            output = forecast_from_league_data(code, key, str(now.year), past, {}, {}, batch, limit=len(batch),
                                               use_kapanis=False, auto_calibrate=False, market_weight=0.0)
            stamp = clock()
            frozen = []
            for f in output["fixtures"]:
                mid = f["id"]
                ko, ref = anchors[mid]
                if not now <= stamp < min(ko, ik.utc(ref["kickoff_utc"])):
                    missing[f"{key}:baslamis"] += 1
                    continue
                probabilities = f["forecast"]["1x2"]
                values = [probabilities.get(k) for k in ("home", "draw", "away")]
                if not all(isinstance(v, (int, float)) and math.isfinite(v) and 0 <= v <= 1 for v in values) or abs(sum(values) - 1) > .002:
                    missing[f"{key}:gecersiz_tahmin"] += 1
                    continue
                frozen.append({"id": mid, "lig": code, "kickoff_utc": ik.iso(ko), "kayit_utc": ik.iso(stamp),
                               "veri_kesimi_utc": ik.iso(now), "kaynak_gozlem_utc": ik.iso(observed),
                               "fikstur_gozlem_utc": ref["fetched_utc"], "kaynak_sha256": sha,
                               "kaynak": f"football-data.co.uk/new/{code}.csv", "surum": version,
                               "son_egitim_tarihi": output["latest_result_date"], "egitim_mac": len(past),
                               "eksik_veri": list(MISSING), "gol_gecmisi_disinda_girdi_yok": True,
                               "pro": dict(zip(("MS 1", "MS X", "MS 2"), values))})
            stats["added"] += ledger.append("pro_golge", frozen)
    stats["eksikler"] = dict(missing)
    return stats
