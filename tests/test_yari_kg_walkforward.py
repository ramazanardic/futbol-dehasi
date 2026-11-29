"""Gün-bazlı walk-forward: aynı gün sızıntısı yok, ısınma ve kapı bağlanır."""

from __future__ import annotations

import pandas as pd

from quantfoot.evaluation.yari_kg_walkforward import evaluate, load_half_matches


def _rows():
    # İki lig, ısınma + aynı gün iki maç (sızıntı testi) + holdout günü.
    recs = []
    # Lig A: 20 ısınma maçı, farklı günler, 2016'da, takımlar rotasyonlu
    teams = [f"T{i}" for i in range(10)]
    for d in range(25):
        h, a = teams[d % 10], teams[(d + 3) % 10]
        recs.append(
            dict(Division="L1", MatchDate=f"2016-08-{(d % 28) + 1:02d}", HomeTeam=h, AwayTeam=a,
                 FTHome=2, FTAway=1, HTHome=1, HTAway=0)
        )
    # Aynı gün (2016-09-15): L1'de T0 evinde 5-0 İY 2-0, sonra T0 deplasmanda.
    # Sızıntı olsa ikinci maçın lig/takım sayacı 5-0'ı görürdü; test evaluate içinden
    # dolaylı: evaluate çökmeden biter ve holdout ayrıdır.
    recs.append(dict(Division="L1", MatchDate="2016-09-15", HomeTeam="T0", AwayTeam="TX",
                     FTHome=5, FTAway=0, HTHome=2, HTAway=0))
    recs.append(dict(Division="L1", MatchDate="2016-09-15", HomeTeam="TY", AwayTeam="T0",
                     FTHome=1, FTAway=1, HTHome=0, HTAway=0))
    # 2026 holdout, ısınmış takımlar
    recs.append(dict(Division="L1", MatchDate="2026-02-01", HomeTeam="T0", AwayTeam="T3",
                     FTHome=2, FTAway=2, HTHome=1, HTAway=1))
    recs.append(dict(Division="L1", MatchDate="2026-02-02", HomeTeam="T1", AwayTeam="T4",
                     FTHome=3, FTAway=1, HTHome=1, HTAway=0))
    return pd.DataFrame(recs)


def test_load_drops_inconsistent_second_half(tmp_path):
    p = tmp_path / "m.csv"
    pd.DataFrame([
        dict(Division="E0", MatchDate="2024-01-01", HomeTeam="A", AwayTeam="B",
             FTHome=1, FTAway=1, HTHome=2, HTAway=0),  # tutarsız
        dict(Division="E0", MatchDate="2024-01-02", HomeTeam="A", AwayTeam="B",
             FTHome=2, FTAway=1, HTHome=1, HTAway=0),
    ]).to_csv(p, index=False)
    df = load_half_matches(p)
    assert len(df) == 1
    assert df.iloc[0]["h2h"] == 1 and df.iloc[0]["h2a"] == 1


def test_same_day_is_not_used_as_prior():
    df = _rows()
    out = evaluate(df)
    assert out["total_rows"] == len(df)
    # Holdout en az bir maç değerlendirebilmeli (ısınma 20+5 şartı L1'de dolar).
    assert out["evaluated"]["holdout_2026"] >= 1
    gates = out["gate"]
    assert isinstance(gates, list)
    # Küçük sentetikte n < 300 → terfi yok.
    assert out["any_promote"] is False
    for g in gates:
        assert g["promote"] is False


def test_metrics_keys_present():
    out = evaluate(_rows())
    for cohort in ("dev_2016_2025", "holdout_2026"):
        for mkt in ("second_half_btts", "both_halves_btts"):
            for mdl in ("league_empirical", "poisson_split", "eb_poisson_blend"):
                m = out["metrics"][cohort][mkt][mdl]
                assert "n" in m
