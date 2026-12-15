# Data-only youth archive staging (2026-12-15)

Current daily report: 91 Nesine fixtures, 18 modeled by İlk, 31 matched to the odds report, 11 shared. İlk noncoverage: 50 missing league histories, 22 ambiguous teams, 1 below sample floor. Portugal U23 and England PDL account for 16 of the missing-league fixtures. Do not replace these divisions with senior or other age groups.

## Source observations and verification

- [433Portugal](https://433portugal.com/en/competition/701/?season=2026&view=all), pages 1–2: 100 distinct displayed FT rows across 20 U23 teams. Today's 18 teams have 8–14 displayed FT entries each; the nine pairings and times are independently listed by [Dia de Jogo](https://diadejogo.pt/liga-revelacao). This is a single-provider result-history lead, not 100 corroborated results.
- [ScoreTable](https://www.scoretable.live/football/league/703-professional-development-league): 42 dated FT rows in the displayed subset; five of the seven upcoming matches have at least four displayed results per team. Huddersfield and Millwall have only three each on the displayed subset. The [official Colchester fixture](https://www.cu-fc.com/matches/u21s/2026/g2678564/) establishes December 1 for the Cardiff–Colchester match; [Coludata](https://www.coludata.co.uk/results/20261201-cardiff-city-u21s) corroborates the score. Oleball's conflicting December 2 date was excluded.
- Country/age and score example independently corroborated for one final per league: December 14 União Leiria U23–Sporting Braga U23 (both Portugal sources above); December 1 Cardiff City U21–Colchester United U21 (ScoreTable, Coludata, plus the official fixture day). The dry run accepted one fixture per league from four observations, with zero newly eligible matches at the four-result-per-team floor. This is **not** an ingestion or a changed prediction count.

## Repeat locally, without writing the archive

Run `python scripts/archive_youth_staging_audit.py local-normalized-input.json --as-of 2026-12-15`. Keep retrieved provider data locally. The input has `observations` and `upcoming` arrays. Observation fields: `league`, `day` (ISO UTC calendar day verified against kickoff), `home`, `away`, `status` (FT only), `home_goals`, `away_goals`, exact source URL and source event ID. Upcoming fields: confirmed `league`, `home`, `away`. Supported league keys are `PT_U23` and `ENG_PDL_U21`. Apply externally reviewed exact aliases and age suffixes before submitting. In particular, never assume that a bare club name or Res. label means this competition's U21 side.

The checker counts prior-day independently corroborated FT rows, quarantines score, fixture-ID and same-team/day conflicts, and reports the number of posted fixtures crossing the current minimum history floor. It writes no archive, model, odds, report, or picks. A result's cutoff and identity must still be independently confirmed before using it in a historical replay. A larger verified ingestion requires full event links, the complete score reconciliation, and data-rights review; this patch grants no permission to copy or redistribute a source's database.


## Repeatable Portugal U23 source fetch

Run `python -m scripts.pt_u23_sources --as-of 2026-12-15 --upcoming local-upcoming.json` from the repository root.
The optional JSON is a list of fixtures with `home` and `away`; the command uses an explicit U23 team list.
Install the optional `beautifulsoup4` and `requests` packages if needed.
The command downloads public results for the named competition from [433Portugal](https://433portugal.com/en/competition/701/?season=2026&view=results)
and [Kodata](https://bet.kodataltd.org/results/league/liga-revelacao-u23). It outputs aggregate counts only.
Agreement across sites is not evidence that their underlying feeds are independent.
Do not treat one site's two pages as two sources, or future fixtures as historical results.

The December 15 dry run read 110 observations. Date, home/away, and score agreed on 49 fixtures; 7/9 upcoming pairs
met the four prior results per team minimum. Adding the club match reports for
[Braga–Benfica](https://www.slbenfica.pt/pt-pt/agora/noticias/2026/10/23/futebol-formacao-jogo-sc-braga-benfica-liga-revelacao-1-fase-10-jornada)
and [Estoril–Santa Clara](https://www.estorilpraia.pt/blog/cronica-evandro-acendeu-a-luz-que-iluminou-reviravolta)
raised the corroborated count to 51 and the coverage floor to 9/9 in staging. The two club rows are not fetched by
the automated command. No raw score archive was committed or promoted to production; there is no demonstrated accuracy lift.
