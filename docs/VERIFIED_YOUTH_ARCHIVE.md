# Audited youth-league score samples

The Initial Motor consumes the two small, source-linked factual score samples in
`data/arsiv/`. These are closed result observations, not raw source HTML,
standings, lineups, quotes, odds, or a full-season export.

- Portugal U23: 51 results reconciled between 433Portugal, Kodata and, for two
  additional records, official Benfica and Estoril reports.
- England PDL U21: 54 results with exact date, home/away and final score
  agreement. Fifty rows use xGoalsPro, Stadiro or ScoreTable; four additional
  Bolton U21 matches were matched between BeSoccer and YouthHawk.
  A listing containing only a reserve label is not assumed to be the U21 team.

Publishing agreement does not prove upstream feed independence. Each row links
the sources used. Timestamp provenance, prior-match date, league and age scope,
and two distinct approved hosts are checked on read. The senior archive and
selection rules are unchanged. The recorded observation time is not the kickoff
time and prevents any earlier replay from gaining this evidence retroactively.
Future refreshes should append newly reconciled facts without changing the
first verification timestamp on existing rows. This is not a complete feed
or proof of higher prediction accuracy.
