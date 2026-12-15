"""Count cross-checked Portugal U23 score history without writing a data archive.

Usage: python -m scripts.pt_u23_sources --as-of 2026-12-15 [--upcoming local.json]
Optional dependencies: requests, beautifulsoup4. No network calls on module import.
"""
from argparse import ArgumentParser
from datetime import date, datetime
import json
from pathlib import Path
import re
import unicodedata
from urllib.parse import urljoin, urlsplit

from scripts.archive_youth_staging_audit import audit

A = "https://433portugal.com/en/competition/701/?season=2026&view=results"
B = "https://bet.kodataltd.org/results/league/liga-revelacao-u23"
TEAMS = {
    "academico viseu": "Académico Viseu", "benfica": "Benfica", "estoril": "Estoril",
    "estrela": "Estrela", "famalicao": "Famalicão", "farense": "Farense", "felgueiras": "Felgueiras",
    "gil vicente": "Gil Vicente", "leixoes": "Leixões", "maritimo": "Marítimo",
    "moreirense": "Moreirense", "penafiel": "Penafiel", "portimonense": "Portimonense",
    "rio ave": "Rio Ave", "santa clara": "Santa Clara", "sporting": "Sporting",
    "sporting braga": "Sporting Braga", "torreense": "Torreense", "uniao leiria": "União Leiria",
    "vizela": "Vizela",
}
ALIASES = {
    "academico de viseu": "academico viseu", "academico v.": "academico viseu",
    "braga": "sporting braga", "estoril praia": "estoril", "estrela a.": "estrela",
    "estrela amadora": "estrela", "estrela da amadora": "estrela", "felgueiras 1932": "felgueiras",
    "sporting cp": "sporting", "uniao de leiria": "uniao leiria",
}


def team(value):
    value = "".join(c for c in unicodedata.normalize("NFKD", value.casefold()) if not unicodedata.combining(c))
    value = re.sub(r"\s+(?:sub[ -]?23|u23)$", "", value.strip())
    value = " ".join(re.sub(r"\b(?:fc|sc|cs|cd|sl)\b", " ", value).split())
    title = TEAMS.get(ALIASES.get(value, value))
    return f"{title} U23" if title else None


def _observation(locator, base, expected_path, day, teams, goals):
    href = locator.get("href")
    if not href or len(teams) != 2 or len(goals) != 2 or not all(goals):
        return None
    source = urljoin(base, href)
    parsed = urlsplit(source)
    match = re.fullmatch(expected_path, parsed.path)
    if parsed.scheme != "https" or parsed.netloc != urlsplit(base).netloc or not match:
        return None
    names = [team(n.get_text(" ", strip=True)) for n in teams]
    score_text = [g.get_text(" ", strip=True) if hasattr(g, "get_text") else g for g in goals]
    if not all(names) or not all(re.fullmatch(r"[0-9]{1,2}", n) for n in score_text):
        return None
    h, a = names
    hg, ag = map(int, score_text)
    return dict(league="PT_U23", status="FT", day=day.isoformat(), home=h, away=a,
                home_goals=hg, away_goals=ag, source_url=source, source_event_id=match.group(1))


def parse_433(html):
    from bs4 import BeautifulSoup

    output = []
    for row in BeautifulSoup(html, "html.parser").select('a.fixture[data-status="FINISHED"]'):
        stamp = row.select_one("time[datetime]")
        if not stamp:
            continue
        try:
            day = datetime.fromisoformat(stamp["datetime"]).date()
        except ValueError:
            continue
        obs = _observation(row, A, r"/(?:en/)?(?:match|jogo)/([0-9]+)/?", day,
                           row.select(".team-name"), [row.select_one(".goal-home"), row.select_one(".goal-away")])
        if obs:
            output.append(obs)
    return output


def parse_kodata(html):
    from bs4 import BeautifulSoup

    output = []
    for row in BeautifulSoup(html, "html.parser").select("a.result-row"):
        header = row.find_previous("h2")
        score = row.select_one(".result-score")
        meta = row.select_one(".result-meta")
        if not header or not score or not meta or meta.get_text(strip=True) != "FT":
            continue
        try:
            day = datetime.strptime(header.get_text(strip=True), "%A, %d %B %Y").date()
        except ValueError:
            continue
        match = re.fullmatch(r"([0-9]{1,2})\s*-\s*([0-9]{1,2})\s*FT", score.get_text(" ", strip=True))
        if not match:
            continue
        obs = _observation(row, B, r"/results/([0-9]+)/?", day,
                           row.select(".result-team strong"), list(match.groups()))
        if obs:
            output.append(obs)
    return output


def main():
    import requests

    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--as-of", type=date.fromisoformat, required=True)
    parser.add_argument("--upcoming", type=Path, help="Optional local array of home/away fixture names")
    args = parser.parse_args()
    matches = []
    if args.upcoming:
        for fixture in json.loads(args.upcoming.read_text(encoding="utf-8")):
            h, a = team(fixture["home"]), team(fixture["away"])
            if h and a and h != a:
                matches.append({"league": "PT_U23", "home": h, "away": a})
    observations = []
    for url, parse in ((A, parse_433), (B, parse_kodata)):
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        if urlsplit(response.url).netloc != urlsplit(url).netloc:
            parser.error("unexpected source redirect")
        observations.extend(parse(response.content.decode("utf-8")))
    print(json.dumps(audit(observations, matches, args.as_of), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
