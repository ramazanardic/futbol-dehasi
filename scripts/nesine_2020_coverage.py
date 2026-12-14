"""Read-only inventory: observed Nesine league labels against 2020+ local source coverage.

Rows from separate archive sources are NOT added together as unique matches.
No new network access, no prediction or production writes.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import csv
import datetime as dt
import gzip
import json
import math
from pathlib import Path
import sys
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from quantfoot.data.fixture_scope import excluded, is_women_match
from quantfoot.markets.league_halves import NESINE_TO_CODES
from deep_data_audit import _name, _score, _valid_half

# Explicit provider-key candidates; confirm the competition identity before ingestion.
# No fuzzy league-name matching, no tier guessing.
MAP = {
    "İngiltere Premier Lig": ("E0", "espn/eng.1"),
    "İngiltere Championship": ("E1", "espn/eng.2"),
    "İngiltere 1. Lig": ("E2", "espn/eng.3"),
    "İngiltere 2. Lig": ("E3", "espn/eng.4"),
    "İngiltere Ulusal Lig": ("EC", "espn/eng.5"),
    "Almanya Bundesliga": ("D1", "espn/ger.1"),
    "Almanya Bundesliga 2": ("D2", "espn/ger.2"),
    "Almanya 3. Lig": ("", "espn/ger.3", "deutschland/3-liga3", "openligadb/bl3"),
    "İspanya La Liga": ("SP1", "espn/esp.1"),
    "İspanya La Liga 2": ("SP2", "espn/esp.2"),
    "İspanya 2. Lig": ("SP2", "espn/esp.2"),
    "İtalya Serie A": ("I1", "espn/ita.1"),
    "İtalya Serie B": ("I2", "espn/ita.2"),
    "Fransa Ligue 1": ("F1", "espn/fra.1"),
    "Fransa Ligue 2": ("F2", "espn/fra.2"),
    "Hollanda Eredivisie": ("N1", "espn/ned.1"),
    "Portekiz Premier Lig": ("P1", "espn/por.1"),
    "Portekiz Süper Lig": ("P1", "espn/por.1"),
    "Türkiye Süper Lig": ("T1", "espn/tur.1"),
    "Türkiye Süper Ligi": ("T1", "espn/tur.1"),
    "Türkiye 1. Lig": ("", "espn/tur.2", "europe/turkey/tr2"),
    "Belçika Pro Lig": ("B1", "espn/bel.1"),
    "Avusturya Bundesliga": ("AUT", "espn/aut.1"),
    "Yunanistan Süper Lig": ("G1", "espn/gre.1"),
    "İskoçya Premier Lig": ("SC0", "espn/sco.1"),
    "İskoçya Premiership": ("SC0", "espn/sco.1"),
    "İskoçya Championship": ("SC1", "espn/sco.2"),
    "Rusya Premier Lig": ("RUS", "espn/rus.1"),
    "Rusya Premier Ligi": ("RUS", "espn/rus.1"),
    "Danimarka Süper Ligi": ("DEN", "espn/den.1"),
    "Polonya Ekstraklasa": ("POL", "espn/pol.1"),
    "Brezilya Serie A": ("BRA", "espn/bra.1"),
    "Brezilya Serie B": ("", "espn/bra.2"),
    "Arjantin Premier Lig": ("ARG", "espn/arg.1"),
    "Arjantin Premier Ligi": ("ARG", "espn/arg.1"),
    "Arjantin Primera Lig": ("ARG", "espn/arg.1"),
    "Arjantin Liga Profesional": ("ARG", "espn/arg.1"),
    "Çin Süper Lig": ("CHN", "espn/chn.1"),
    "Çin Süper Ligi": ("CHN", "espn/chn.1"),
    "Meksika Liga MX": ("MEX", "espn/mex.1"),
    "Meksika P. Ligi": ("MEX", "espn/mex.1"),
    "ABD MLS": ("USA", "espn/usa.1"),
    "ABD Major Lig": ("USA", "espn/usa.1"),
    "Japonya J Ligi": ("JAP", "espn/jpn.1"),
    "Japonya J1 Ligi": ("JAP", "espn/jpn.1"),
    "UEFA Şampiyonlar Ligi": ("", "champions-league/cl", "champions-league/clq", "espn/uefa.champions"),
    "UEFA Avrupa Ligi": ("", "champions-league/el", "champions-league/elq", "espn/uefa.europa"),
    "UEFA Konferans Ligi": ("", "champions-league/conf", "champions-league/confq", "espn/uefa.europa.conf"),
}
MAP.update({
    "Almanya Böl. Lig, Batı": ("", "deutschland/4-regionalliga-west"),
    "Almanya Böl. Lig, Kuzey": ("", "deutschland/4-regionalliga-nord"),
    "Almanya Böl. Lig, Kuzey Doğu": ("", "deutschland/4-regionalliga-nordost"),
    "Afrika (CAF) Konfederasyon Kupası": ("", "espn/caf.confed"),
    "Andorra Primera Division": ("", "europe/andorra/ad1"),
    "Arnavutluk Süper Ligi": ("", "europe/albania/al1", "wiki/arnavutluk"),
    "Avustralya A-Ligi": ("", "espn/aus.1"),
    "Azerbaycan Premier Lig": ("", "wiki/azerbaycan"),
    "BAE - Arap Körfez Ligi": ("", "wiki/bae"),
    "Bolivya Profesyonel Ligi": ("", "espn/bol.1", "wiki/bolivya"),
    "Bosna Hersek Premier Lig": ("", "wiki/bosna"),
    "Cezayir 1. Lig": ("", "wiki/cezayir"),
    "Ekvador Pro Lig": ("", "espn/ecu.1", "wiki/ekvador"),
    "FIFA Kıtalararası Kupa": ("", "espn/fifa.intercontinental_cup"),
    "Gana Premier Lig": ("", "wiki/gana"),
    "Güney Afrika Premier Lig": ("", "espn/rsa.1", "wiki/guney_afrika"),
    "Gürcistan Erovnuli Ligi": ("", "wiki/gurcistan"),
    "Hindistan Süper Ligi": ("", "espn/ind.1", "wiki/hindistan"),
    "Hollanda 1. Lig": ("", "espn/ned.2"),
    "Hırvatistan 1. HNL": ("", "wiki/hirvatistan"),
    "İngiltere Lig Kupası": ("", "espn/eng.league_cup", "england/eflcup"),
    "İngiltere FA Trophy Kupası": ("", "espn/eng.trophy"),
    "İran Pro Ligi": ("", "wiki/iran"),
    "İskoçya Lig Kupası": ("", "espn/sco.cis", "espn/sco.tennents"),
    "İspanya Kral Kupası": ("", "espn/esp.copa_del_rey", "espana/cup"),
    "İsviçre Süper Lig": ("SWZ", "wiki/isvicre"),
    "İtalya Kupası": ("", "espn/ita.coppa_italia"),
    "Karadağ 1. CFL": ("", "wiki/karadag"),
    "Kolombiya Kupası": ("", "espn/col.copa"),
    "Kolombiya Primera A": ("", "espn/col.1", "wiki/kolombiya"),
    "Kuzey İrlanda Premiership": ("", "wiki/kuzey_irlanda"),
    "Kuzey Makedonya 1. MFL": ("", "wiki/makedonya"),
    "Macaristan 1. Ligi": ("", "wiki/macaristan"),
    "Mısır Premier Lig": ("", "wiki/misir"),
    "Nijerya Premier Ligi": ("", "wiki/nijerya"),
    "Norveç Eliteserien": ("NOR", "espn/nor.1", "wiki/norvec"),
    "Romanya 1. Lig": ("ROM", "wiki/romanya"),
    "Suudi Arabistan Pro Lig": ("", "espn/ksa.1", "wiki/suudi"),
    "Tayland 1. Lig": ("", "wiki/tayland"),
    "Tunus 1. Lig": ("", "wiki/tunus"),
    "Ukrayna Premier Ligi": ("", "wiki/ukrayna"),
    "Venezuela Prmr Ligi": ("", "espn/ven.1", "wiki/venezuela"),
    "Çekya 1. Lig": ("CZE", "wiki/cekya"),
    "Şili Kupası": ("", "espn/chi.copa_chi"),
    "Arjantin Primera Lpf, Clausura Playoff": ("", "espn/arg.1"),
    "Arjantin Prmr Nacional, Yük. PO": ("", "espn/arg.2"),
    "Arjantin Primera B, Yükselme Playofflar": ("", "espn/arg.3"),
    "Meksika P. Ligi, Açılış Playoff": ("MEX", "espn/mex.1"),
    "ABD Major Lig Playoff": ("USA", "espn/usa.1"),
    "K. Rika Prmr Division, Apertura": ("", "espn/crc.1", "wiki/kosta_rika"),
    "El Salvador Prmr Division, Açılış": ("", "espn/slv.1"),
    "Guatemala Ulusal Lig, Açılış Playoff": ("", "espn/gua.1"),
    "Honduras Ulusal Lig, Açılış Playoff": ("", "espn/hon.1"),
    "Peru Prmr Ligi, Finaller": ("", "espn/per.1", "wiki/peru"),
})


def league_key(name):
    """Preserve groups and stages; punctuation/spacing only."""
    return " ".join(name.replace("İ", "i").replace("I", "ı").lower().replace(".", " ").replace(",", " , ").split())


KEYS = {league_key(k): v for k, v in MAP.items()}
ISTANBUL = ZoneInfo("Europe/Istanbul")


def read_snapshots(directory):
    leagues = defaultdict(lambda: {"labels": set(), "fixtures": set(), "snapshot_days": set()})
    files = []
    metadata = {}
    diagnostics = dict.fromkeys(("invalid_json", "non_object", "excluded_scope", "weekly_market",
                                 "missing_identity", "missing_kickoff", "missing_snapshot_time",
                                 "invalid_kickoff", "invalid_snapshot_time", "naive_timestamp",
                                 "at_or_after_kickoff", "accepted_observations"), 0)
    for path in sorted(directory.rglob("*")):
        if not path.is_file() or not path.name.endswith((".jsonl", ".jsonl.gz")):
            continue
        files.append(str(path.relative_to(directory)))
        opener = gzip.open if path.suffix == ".gz" else open
        with opener(path, "rt", encoding="utf-8") as stream:
            for line in stream:
                try:
                    row = json.loads(line)
                except ValueError:
                    diagnostics["invalid_json"] += 1
                    continue
                if not isinstance(row, dict):
                    diagnostics["non_object"] += 1
                    continue
                # The recorder emits metadata only on the first occurrence per day.
                # Carry it forward only for the exact provider code and kickoff.
                # Do not borrow metadata from another fixture or a future row.
                if row.get("kod") is not None and isinstance(row.get("ko"), str):
                    fixture = (str(row["kod"]), row["ko"])
                    saved = metadata.setdefault(fixture, {})
                    saved.update({k: row[k] for k in ("home", "away", "lig", "gender", "sex", "women", "isWomen")
                                  if row.get(k) is not None})
                    row = {**saved, **row}
                if excluded(row):
                    diagnostics["excluded_scope"] += 1
                    continue
                label = str(row.get("lig") or "").strip()
                if "haftalık bahisler" in league_key(label):
                    diagnostics["weekly_market"] += 1
                    continue
                if not label or not row.get("home") or not row.get("away") or row.get("kod") is None:
                    diagnostics["missing_identity"] += 1
                    continue
                parsed = {}
                for field, name in (("ko", "kickoff"), ("t", "snapshot_time")):
                    if not row.get(field):
                        diagnostics["missing_" + name] += 1
                        break
                    try:
                        parsed[field] = dt.datetime.fromisoformat(row[field].replace("Z", "+00:00"))
                    except (ValueError, TypeError, AttributeError):
                        diagnostics["invalid_" + name] += 1
                        break
                if len(parsed) != 2:
                    continue
                ko, stamp = parsed["ko"], parsed["t"]
                if ko.tzinfo is None or stamp.tzinfo is None:
                    diagnostics["naive_timestamp"] += 1
                    continue
                if stamp >= ko:
                    diagnostics["at_or_after_kickoff"] += 1
                    continue
                item = leagues[league_key(label)]
                item["labels"].add(label)
                item["fixtures"].add((str(row["kod"]), ko.astimezone(dt.timezone.utc).isoformat()))
                item["snapshot_days"].add(stamp.astimezone(ISTANBUL).date().isoformat())
                diagnostics["accepted_observations"] += 1
    return leagues, files, diagnostics


def source_counts(path, primary, since):
    result = defaultdict(lambda: defaultdict(lambda: defaultdict(int)))
    opener = open if primary else gzip.open
    with opener(path, "rt", encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            if excluded(row):
                continue
            if primary:
                key, date = row["Division"], row["MatchDate"]
                ft, ht = _score(row["FTHome"], row["FTAway"]), _score(row["HTHome"], row["HTAway"])
            else:
                if row["durum"] != "FT":
                    continue
                key, date = row["yarisma"], row["tarih"]
                ft, ht = _score(row["hg"], row["ag"]), _score(row["iy_ev"], row["iy_dep"])
            try:
                day = dt.date.fromisoformat(date)
            except (ValueError, TypeError):
                continue
            if day < since or ft is None:
                continue
            counts = result[key][str(day.year)]
            counts["score_rows"] += 1
            counts["half_rows"] += int(_valid_half(ht, ft))
            if primary:
                for label, cols in {
                    "shot_rows": ("HomeShots", "AwayShots"),
                    "target_rows": ("HomeTarget", "AwayTarget"),
                    "corner_rows": ("HomeCorners", "AwayCorners"),
                    "yellow_rows": ("HomeYellow", "AwayYellow"),
                    "red_rows": ("HomeRed", "AwayRed"),
                }.items():
                    counts[label] += int(_score(*(row.get(c) for c in cols)) is not None)
                for label, cols in {
                    "observed_1x2_rows": ("OddHome", "OddDraw", "OddAway"),
                    "pinnacle_1x2_rows": ("PSHome", "PSDraw", "PSAway"),
                    "pinnacle_closing_rows": ("PSCHome", "PSCDraw", "PSCAway"),
                }.items():
                    try:
                        prices = [float(row.get(c) or "") for c in cols]
                        valid = all(math.isfinite(x) and x > 1 for x in prices)
                    except ValueError:
                        valid = False
                    counts[label] += int(valid)
    return result


def inventory(data, since=dt.date(2020, 1, 1)):
    observed, files, diagnostics = read_snapshots(data / "nesine_kayit")
    known = defaultdict(set)
    for name in NESINE_TO_CODES:
        if not excluded({"lig": name}):
            known[league_key(name)].add(name)
    primary = source_counts(data / "matches.csv", True, since)
    extended = source_counts(data / "arsiv/maclar.csv.gz", False, since)
    entries = []
    for key in sorted(observed.keys() | known.keys()):
        obs = observed.get(key, {})
        mapping = KEYS.get(key, ())
        pcode = mapping[0] if mapping else ""
        ecodes = mapping[1:] if mapping else ()
        entries.append({
            "labels": sorted(known.get(key, set()) | obs.get("labels", set())),
            "observed_fixture_count": len(obs.get("fixtures", ())),
            "observed_snapshot_days": sorted(obs.get("snapshot_days", ())),
            "primary_key": pcode or None,
            "primary_year_counts": primary.get(pcode, {}),
            "extended_candidate_keys": list(ecodes),
            "extended_year_counts_by_key": {code: extended.get(code, {}) for code in ecodes},
            "mapping_status": "explicit_candidate" if mapping else "unmapped",
            "has_local_score_rows": bool(primary.get(pcode) or any(extended.get(c) for c in ecodes)),
        })
    return {"start": since.isoformat(), "snapshot_files": files, "snapshot_diagnostics": diagnostics, "snapshot_rows": sum(diagnostics.values()),
            "observed_league_labels": len(observed), "configured_league_labels": len(known),
            "union_league_labels": len(entries),
            "observed_unmapped": sum(e["observed_fixture_count"] > 0 and e["mapping_status"] == "unmapped" for e in entries),
            "observed_without_local_score_rows": sum(e["observed_fixture_count"] > 0 and not e["has_local_score_rows"] for e in entries),
            "leagues": entries,
            "limitations": ["Snapshot scope is not a historical Nesine league catalogue.",
                            "Normalized labels are not unique official competition IDs.",
                            "Extended candidates are counted separately; no cross-source deduplication.",
                            "Raw valid-shape rows are not verified unique matches or completeness percentages.",
                            "Unknown fields and absent source mappings are not evidence of no football data.",
                            "No injury/player/xG/event completeness or historical Nesine odds claim."]}



# Source codes published in Football Charts' lower-league catalogue.
# A group-specific source is not evidence of the whole parent league.
CHARTS_LOWER = {
    "austria2": "Austria", "belgium2": "Belgium", "czech2": "Czech Republic",
    "eng1": "England", "eng2": "England", "national": "England",
    "north": "England", "south": "England", "france3": "France",
    "germany-north": "Germany", "greece2": "Greece", "hungary2": "Hungary",
    "italy3a": "Italy", "italy3b": "Italy", "japan2": "Japan",
    "holland2": "Netherlands", "holland3": "Netherlands", "poland2": "Poland",
    "portugal2": "Portugal", "saudi2": "Saudi Arabia", "scot1": "Scotland",
    "scot2": "Scotland", "slovakia2": "Slovakia", "korea2": "South Korea",
    "primera1": "Spain", "primera2": "Spain", "segunda1": "Spain",
    "segunda2": "Spain", "segunda3": "Spain", "segunda4": "Spain",
    "segunda5": "Spain", "swiss2": "Switzerland", "turkey2": "Turkey",
}



# Verified existing catalogue keys for selected lower divisions. Sources not
# mapped here remain unknown rather than being treated as absent.
CHARTS_ARCHIVE = {
    "austria2": ("", ("austria/2-liga2", "austria/at.2")),
    "czech2": ("", ("europe/czech-republic/cz2",)),
    "eng1": ("E2", ("england/3-league1", "england/eng.3", "espn/eng.3")),
    "eng2": ("E3", ("england/4-league2", "england/eng.4", "espn/eng.4")),
    "national": ("EC", ("england/5-nationalleague", "espn/eng.5")),
    "germany-north": ("", ("deutschland/4-regionalliga-nord",)),
    "holland2": ("", ("europe/netherlands/nl2", "espn/ned.2")),
    "italy3a": ("", ("italy/3-seriec_a",)),
    "italy3b": ("", ("italy/3-seriec_b",)),
    "poland2": ("", ("europe/poland/pl2",)),
    "portugal2": ("", ("europe/portugal/pt2",)),
    "swiss2": ("", ("europe/switzerland/ch2",)),
    "turkey2": ("", ("europe/turkey/tr2", "espn/tur.2")),
}


def lower_archive_review(records, data, candidate_rows=None, unmatched_rows=None):
    """Fixture-level exact and diagnostic normalized identity comparison.

    Missing mapping is unknown. No candidate is not proof of a missing fixture.
    Scores are never used for identity; candidates never become training rows.
    """
    from deep_data_audit import _name, _nearby_dates
    from quantfoot.data.arsiv import team_key

    # Narrow, explicitly corroborated provider-name variants in men's Eerste Divisie.
    # Source review: Actions run 49271862646. Do not equate senior and reserve teams.
    dutch_aliases = {"az alkmaar j": "jong az", "sbv excelsior": "excelsior"}

    def known_key(date, home, away):
        return (date, dutch_aliases.get(home, home), dutch_aliases.get(away, away))

    exact = defaultdict(lambda: defaultdict(set))
    known_dutch = defaultdict(set)
    aliases = defaultdict(lambda: defaultdict(set))
    for primary, path in ((True, data / "matches.csv"), (False, data / "arsiv/maclar.csv.gz")):
        lookup = defaultdict(set)
        for code, (division, competitions) in CHARTS_ARCHIVE.items():
            for key in ([division] if primary and division else competitions if not primary else []):
                lookup[key].add(code)
        opener = open if primary else gzip.open
        with opener(path, "rt", encoding="utf-8-sig", newline="") as stream:
            for row in csv.DictReader(stream):
                codes = lookup.get(row.get("Division" if primary else "yarisma"), ())
                if not codes or excluded(row) or (not primary and row.get("durum") != "FT"):
                    continue
                date, home, away, hg, ag, hh, ha = (row.get(c) for c in (
                    ("MatchDate", "HomeTeam", "AwayTeam", "FTHome", "FTAway", "HTHome", "HTAway")
                    if primary else ("tarih", "ev", "dep", "hg", "ag", "iy_ev", "iy_dep")))
                ft, ht = _score(hg, ag), _score(hh, ha)
                if not date or date < "2020-01-01" or ft is None or not home or not away:
                    continue
                if not _valid_half(ht, ft):
                    ht = None
                key = (date, _name(home), _name(away))
                h, a = team_key(home), team_key(away)
                for code in codes:
                    exact[code][key].add((ft, ht))
                    if code == "holland2":
                        known_dutch[known_key(*key)].add((ft, ht))
                    if h and a and h != a:
                        aliases[code][(date, h, a)].add(key)
    out = {}
    for code, fixtures in records.items():
        if code not in CHARTS_ARCHIVE:
            continue
        counts = dict.fromkeys(("source_consistent", "exact_full_time_agrees",
                                "exact_both_scores_agree", "exact_missing_archive_half",
                                "exact_full_time_conflict", "exact_half_time_conflict",
                                "normalized_identity_candidate", "ambiguous_identity",
                                "no_identity_candidate", "known_alias_half_already_present"), 0)
        for (date, home, away), scores in fixtures.items():
            if len(scores) != 1:
                continue
            counts["source_consistent"] += 1
            ft, ht = next(iter(scores))
            old = exact[code].get((date, _name(home), _name(away)))
            if old:
                original_halves = {v[1] for v in old if v[1] is not None}
                if code == "holland2":
                    old = old | known_dutch.get(known_key(date, _name(home), _name(away)), set())
                finals = {v[0] for v in old}
                if finals != {ft}:
                    counts["exact_full_time_conflict"] += 1
                    continue
                counts["exact_full_time_agrees"] += 1
                halves = {v[1] for v in old if v[1] is not None}
                if ht is not None and not halves:
                    counts["exact_missing_archive_half"] += 1
                    if candidate_rows is not None:
                        candidate_rows.append({"source_competition": code, "source_date": date,
                                               "home_normalized": _name(home), "away_normalized": _name(away),
                                               "ft_home": ft[0], "ft_away": ft[1],
                                               "ht_home": ht[0], "ht_away": ht[1],
                                               "status": "exact_identity_and_ft_missing_ht_review",
                                               "source": "Football Charts CC BY 4.0 snapshot 58fb2c95",
                                               "source_url": "https://huggingface.co/datasets/Damir81/football-charts-results-goal-timing"})
                elif ht is not None and halves == {ht}:
                    counts["exact_both_scores_agree"] += 1
                    if not original_halves:
                        counts["known_alias_half_already_present"] += 1
                elif ht is not None:
                    counts["exact_half_time_conflict"] += 1
            else:
                h, a = team_key(home), team_key(away)
                hits = set().union(*(aliases[code].get((d, h, a), set()) for d in _nearby_dates(date))) if h and a else set()
                counts["normalized_identity_candidate" if len(hits) == 1 else
                       "ambiguous_identity" if hits else "no_identity_candidate"] += 1
                if not hits and unmatched_rows is not None:
                    unmatched_rows.append({"source_competition": code, "source_date": date,
                                           "home_normalized": _name(home), "away_normalized": _name(away),
                                           "ft_home": ft[0], "ft_away": ft[1],
                                           "ht_home": ht[0] if ht is not None else None,
                                           "ht_away": ht[1] if ht is not None else None})
        out[code] = counts
    return out



def review_unmatched_globally(rows, data):
    """Diagnostic duplicate veto across all competitions, without using scores.

    Date tolerance and undated rows are review signals, never confirmed matches.
    Retain only archive team pairs occurring in the source candidates.
    """
    from quantfoot.data.arsiv import team_key

    pairs = {(team_key(r["home_normalized"]), team_key(r["away_normalized"])) for r in rows}
    dated = defaultdict(set)
    undated = defaultdict(set)
    for primary, path in ((True, data / "matches.csv"), (False, data / "arsiv/maclar.csv.gz")):
        opener = open if primary else gzip.open
        with opener(path, "rt", encoding="utf-8-sig", newline="") as stream:
            for row in csv.DictReader(stream):
                cols = ("HomeTeam", "AwayTeam", "MatchDate", "Division") if primary else ("ev", "dep", "tarih", "yarisma")
                home, away, date, comp = (row.get(col) or "" for col in cols)
                if not home or not away or excluded(row):
                    continue
                pair = (team_key(home), team_key(away))
                if pair not in pairs or not all(pair) or pair[0] == pair[1]:
                    continue
                try:
                    day = dt.date.fromisoformat(date)
                except ValueError:
                    undated[pair].add(comp)
                    continue
                if day >= dt.date(2019, 12, 25):
                    dated[pair].add((day, comp))
    totals = defaultdict(lambda: defaultdict(int))
    output = []
    for row in rows:
        pair = (team_key(row["home_normalized"]), team_key(row["away_normalized"]))
        day = dt.date.fromisoformat(row["source_date"])
        close = {comp for date, comp in dated[pair] if abs((date - day).days) <= 1}
        nearby = {comp for date, comp in dated[pair] if abs((date - day).days) <= 7}
        if close:
            status, codes = "global_pair_within_one_day", close
        elif nearby:
            status, codes = "global_pair_within_seven_days", nearby
        elif undated[pair]:
            status, codes = "undated_pair_candidate", undated[pair]
        elif dated[pair]:
            status, codes = "pair_seen_other_dates", {comp for _, comp in dated[pair]}
        else:
            status, codes = "pair_not_found_by_normalizer", set()
        totals[row["source_competition"]][status] += 1
        output.append({**row, "review_status": status, "archive_competition_candidates": "|".join(sorted(codes)),
                       "source": "Football Charts CC BY 4.0 snapshot 58fb2c95"})
    return {"counts": {code: dict(counts) for code, counts in totals.items()}, "rows": output,
            "limitations": ["All competitions inspected without assuming correct competition codes.",
                            "Pair matching uses lossy team normalization, not official IDs.",
                            "No date or identity candidate is not proof of a new match."]}


def charts_lower_coverage(path, data=None):
    """Read-only scope of the pinned public CSV, not the paid API's full history."""
    records = defaultdict(lambda: defaultdict(set))
    rejected = defaultdict(int)
    with path.open("rt", encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            code = row["league"]
            if code not in CHARTS_LOWER:
                continue
            if row["country"] != CHARTS_LOWER[code]:
                rejected[code] += 1
                continue
            try:
                day = dt.date.fromisoformat(row["match_date"])
            except (ValueError, TypeError):
                rejected[code] += 1
                continue
            if day < dt.date(2020, 1, 1):
                continue
            ft = _score(row["home_goals"], row["away_goals"])
            parts = row["ft_result"].split(":")
            home, away = row["home_team"].strip().casefold(), row["away_team"].strip().casefold()
            if ft is None or len(parts) != 2 or _score(*parts) != ft or not home or not away or home == away:
                rejected[code] += 1
                continue
            parts = row["ht_result"].split(":")
            ht = _score(*parts) if len(parts) == 2 else None
            if not _valid_half(ht, ft):
                ht = None
            records[code][(day.isoformat(), home, away)].add((ft, ht))
    result = {}
    for code in sorted(CHARTS_LOWER):
        years = defaultdict(lambda: {"consistent_score_fixtures": 0, "valid_half_fixtures": 0,
                                     "conflicting_score_or_half_fixtures": 0})
        for (day, _, _), scores in records[code].items():
            counts = years[day[:4]]
            if len(scores) != 1:
                counts["conflicting_score_or_half_fixtures"] += 1
                continue
            _, ht = next(iter(scores))
            counts["consistent_score_fixtures"] += 1
            counts["valid_half_fixtures"] += int(ht is not None)
        result[code] = {"country": CHARTS_LOWER[code], "years": dict(years),
                        "rejected_rows": rejected[code]}
    candidates, unmatched = [], []
    review = lower_archive_review(records, data, candidates, unmatched) if data is not None else None
    global_review = review_unmatched_globally(unmatched, data) if data is not None else None
    return {"competitions": result,
            **({"archive_review": review, "exact_missing_half_review_rows": candidates,
                "global_unmatched_review": global_review} if review is not None else {}),
            "limitations": [
        "Public snapshot only; absence is not proof of no historical data.",
        "Explicit men's lower-tier codes; no cross-source identity or completeness claim.",
        "No data ingestion or prediction."]}


def _iter_archive_rows(data, include_primary=True):
    """Yield normalized metadata dicts from primary and extended archives without women rows."""
    specs = []
    if include_primary:
        specs.append((True, data / "matches.csv",
                      ("MatchDate", "HomeTeam", "AwayTeam", "FTHome", "FTAway", "HTHome", "HTAway", "Division")))
    specs.append((False, data / "arsiv/maclar.csv.gz",
                  ("tarih", "ev", "dep", "hg", "ag", "iy_ev", "iy_dep", "yarisma")))
    for primary, path, cols in specs:
        opener = open if primary else gzip.open
        with opener(path, "rt", encoding="utf-8-sig", newline="") as stream:
            for row in csv.DictReader(stream):
                date, home, away, hg, ag, hh, ha, comp = (row.get(c) or "" for c in cols)
                if excluded(row) or is_women_match(comp, home, away):
                    continue
                played = True if primary else row.get("durum") == "FT"
                yield {
                    "primary": primary,
                    "file": str(path),
                    "date": date,
                    "home": home,
                    "away": away,
                    "competition": comp,
                    "hg": hg,
                    "ag": ag,
                    "hh": hh,
                    "ha": ha,
                    "played": played,
                    "source": "matches.csv" if primary else (row.get("kaynak") or "unknown"),
                }


def review_remaining_half_gaps(candidates, data):
    """Classify unmatched missing-half candidates across primary and extended archives."""
    from quantfoot.data.arsiv import team_key

    wanted = defaultdict(set)
    for row in candidates:
        pair = (team_key(row["home_normalized"]), team_key(row["away_normalized"]))
        if all(pair) and pair[0] != pair[1]:
            wanted[pair].add(dt.date.fromisoformat(row["source_date"]))
    hits = defaultdict(list)
    for row in _iter_archive_rows(data, include_primary=True):
        pair = (team_key(row["home"]), team_key(row["away"]))
        if pair not in wanted:
            continue
        try:
            day = dt.date.fromisoformat(row["date"])
        except ValueError:
            continue
        ft = _score(row["hg"], row["ag"]) if row["played"] else None
        ht = _score(row["hh"], row["ha"])
        if ft is None or not _valid_half(ht, ft):
            ht = None
        for target in wanted[pair]:
            if abs((day - target).days) <= 1:
                hits[(target, pair)].append({
                    "file": row["file"],
                    "date": row["date"],
                    "home": row["home"],
                    "away": row["away"],
                    "competition": row["competition"],
                    "ft": ft,
                    "ht": ht,
                    "raw_half": [row["hh"], row["ha"]],
                })
    counts = defaultdict(Counter)
    details, ft_conflicts = [], []
    for row in candidates:
        code = row["source_competition"]
        day = dt.date.fromisoformat(row["source_date"])
        pair = (team_key(row["home_normalized"]), team_key(row["away_normalized"]))
        old = hits[(day, pair)] if all(pair) and pair[0] != pair[1] else []
        division, extended = CHARTS_ARCHIVE[code]
        ft = (row["ft_home"], row["ft_away"])
        ht = (row["ht_home"], row["ht_away"])
        same = [x for x in old if x["date"] == day.isoformat() and
                (x["competition"] in extended or (division and x["competition"] == division))]
        if any(x["ft"] != ft for x in same):
            status = "same_day_mapped_ft_conflict"
        elif any(x["ht"] is not None and x["ht"] != ht for x in same):
            status = "same_day_mapped_ht_conflict"
        elif any(x["ht"] == ht for x in same):
            status = "same_day_mapped_alias_has_half"
        elif len(old) == 1 and len(same) == 1 and not any(v.strip() for v in same[0]["raw_half"]):
            status = ("single_blank_archive_row_zero_zero"
                      if ft == (0, 0) and ht == (0, 0) else "single_blank_archive_row_nonzero_ft")
        elif same:
            status = "multiple_or_partial_archive_rows"
        else:
            status = "identity_requires_review"
        counts[code][status] += 1
        entry = {**row, "review_status": status, "archive_hits": old}
        details.append(entry)
        if status == "same_day_mapped_ft_conflict":
            ft_conflicts.append({
                "source_competition": code,
                "source_date": row["source_date"],
                "home_normalized": row["home_normalized"],
                "away_normalized": row["away_normalized"],
                "source_ft": list(ft),
                "source_ht": list(ht),
                "archive_hits": same,
            })
    return {
        "total": len(candidates),
        "counts": {k: dict(v) for k, v in sorted(counts.items())},
        "ft_conflicts": ft_conflicts,
        "candidates": details,
        "source": "Damir Devetak / Football Charts, CC BY 4.0; see candidate source URLs.",
        "limits": "Diagnostic normalization only, not a verified identity or a repair. No archive writes.",
    }


def zero_zero_blank_half_inventory(data, since=dt.date(2020, 1, 1)):
    """Count completed FT=0-0 men's archive rows by source and halftime completeness."""
    by_source = defaultdict(lambda: {"has_valid_zero_half": 0, "blank_half": 0, "partial_or_invalid_half": 0})
    totals = {"has_valid_zero_half": 0, "blank_half": 0, "partial_or_invalid_half": 0}
    for row in _iter_archive_rows(data, include_primary=True):
        if not row["played"]:
            continue
        try:
            day = dt.date.fromisoformat(row["date"])
        except ValueError:
            continue
        if day < since:
            continue
        if _score(row["hg"], row["ag"]) != (0, 0):
            continue
        if _score(row["hh"], row["ha"]) == (0, 0):
            bucket = "has_valid_zero_half"
        elif not row["hh"].strip() and not row["ha"].strip():
            bucket = "blank_half"
        else:
            bucket = "partial_or_invalid_half"
        by_source[row["source"]][bucket] += 1
        totals[bucket] += 1
    return {
        "since": since.isoformat(),
        "by_source": dict(sorted(by_source.items())),
        "totals": totals,
        "limitations": [
            "Read-only diagnostic count of completed FT=0-0 men's rows; no archive writes.",
            "Separate archive sources are not deduplicated across files.",
        ],
    }


def review_staged_serie_c(csv_path, data):
    """Compare staged CC0 Serie C 2024/25 rows against extended archive without score-based IDs."""
    from quantfoot.data.arsiv import team_key

    comp_map = {
        "Serie C A": "italy/3-seriec_a",
        "Serie C B": "italy/3-seriec_b",
        "Serie C C": "italy/3-seriec_c",
    }
    staged = []
    seen = set()
    with csv_path.open("rt", encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            assert row["license"] == "CC0-1.0"
            comp = row["competition"]
            assert comp in comp_map
            dt.date.fromisoformat(row["date"])
            ft = _score(row["ft_home"], row["ft_away"])
            ht = _score(row["ht_home"], row["ht_away"])
            assert ft is not None and (ht is None or _valid_half(ht, ft))
            key = (comp, row["date"], _name(row["home"]), _name(row["away"]))
            assert key not in seen
            seen.add(key)
            staged.append((row, ft, ht))
    target_comps = set(comp_map.values())
    index = defaultdict(list)
    for row in _iter_archive_rows(data, include_primary=False):
        if not row["played"] or row["competition"] not in target_comps:
            continue
        pair = (team_key(row["home"]), team_key(row["away"]))
        if not all(pair) or pair[0] == pair[1]:
            continue
        ft = _score(row["hg"], row["ag"])
        ht = _score(row["hh"], row["ha"])
        if ft is None or not _valid_half(ht, ft):
            ht = None
        index[(row["competition"], row["date"], pair[0], pair[1])].append({
            "date": row["date"],
            "home": row["home"],
            "away": row["away"],
            "ft": ft,
            "ht": ht,
            "raw_half": [row["hh"], row["ha"]],
            "source": row["source"],
        })
    fields = ("source_rows", "both_scores_agree", "zero_zero_both_blank_ht",
              "source_half_missing_nonzero_ft", "archive_missing_half_candidate",
              "ft_conflict", "ht_conflict", "no_same_day_pair", "ambiguous_archive_rows")
    by_group = {comp: dict.fromkeys(fields, 0) for comp in sorted(comp_map)}
    totals = dict.fromkeys(fields, 0)
    issues = []
    for row, ft, ht in staged:
        comp = row["competition"]
        pair = (team_key(row["home"]), team_key(row["away"]))
        arch_rows = index.get((comp_map[comp], row["date"], pair[0], pair[1]), []) if all(pair) else []
        if not arch_rows:
            status = "no_same_day_pair"
        elif len(arch_rows) > 1 or any(x["ft"] is None for x in arch_rows):
            status = "ambiguous_archive_rows"
        else:
            arch = arch_rows[0]
            if arch["ft"] != ft:
                status = "ft_conflict"
            elif ht is None:
                status = ("zero_zero_both_blank_ht"
                          if ft == (0, 0) and arch["ht"] is None and not any(v.strip() for v in arch["raw_half"])
                          else "source_half_missing_nonzero_ft")
            elif arch["ht"] == ht:
                status = "both_scores_agree"
            elif arch["ht"] is None and not any(v.strip() for v in arch["raw_half"]):
                status = "archive_missing_half_candidate"
            else:
                status = "ht_conflict"
        by_group[comp]["source_rows"] += 1
        totals["source_rows"] += 1
        by_group[comp][status] += 1
        totals[status] += 1
        if status in ("archive_missing_half_candidate", "ft_conflict", "ht_conflict", "ambiguous_archive_rows"):
            issues.append({
                "competition": comp,
                "date": row["date"],
                "home": row["home"],
                "away": row["away"],
                "source_ft": list(ft),
                "source_ht": list(ht) if ht is not None else None,
                "status": status,
                "archive_rows": arch_rows,
            })
    return {
        "source": "openfootball/italy CC0-1.0",
        "by_competition": by_group,
        "totals": totals,
        "issues": issues,
        "limitations": [
            "Read-only comparison against extended archive only; no archive writes.",
            "Team normalization is diagnostic and not an official club ID.",
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=ROOT / "data")
    parser.add_argument("--since", type=dt.date.fromisoformat, default=dt.date(2020, 1, 1))
    parser.add_argument("--charts-csv", type=Path, help="Pinned public Football Charts snapshot")
    args = parser.parse_args()
    result = inventory(args.data, args.since)
    if args.charts_csv is not None:
        result["football_charts_lower"] = charts_lower_coverage(args.charts_csv, args.data)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
