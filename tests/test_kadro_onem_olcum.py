import importlib.util
from pathlib import Path

import pandas as pd

spec = importlib.util.spec_from_file_location("kom", Path(__file__).resolve().parents[1] / "scripts" / "kadro_onem_olcum.py")
kom = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kom)


def _tables(n_games=12):
    games, lu, app = [], [], []
    clubs = {1: "Arsenal Football Club", 2: "Chelsea Football Club"}
    for g in range(n_games):
        day = f"2020-{1 + g // 4:02d}-{1 + 7 * (g % 4):02d}"
        h, a = (1, 2) if g % 2 == 0 else (2, 1)
        games.append({"game_id": g, "competition_id": "GB1", "date": day, "home_club_id": h, "away_club_id": a,
                      "home_club_goals": g % 3, "away_club_goals": (g + 1) % 2,
                      "home_club_name": clubs[h], "away_club_name": clubs[a]})
        for c in (1, 2):
            xi = [f"{c}-{i}" for i in range(11)]
            if c == 1 and g == n_games - 1:
                xi[9] = "1-sub"  # son maçta yıldız forvet yok
            for p in xi:
                lu.append({"game_id": g, "club_id": c, "player_id": p, "type": "starting_lineup",
                           "position": "Goalkeeper" if p.endswith("-0") else "Centre-Forward"})
                app.append({"game_id": g, "player_club_id": c, "player_id": p, "date": day, "minutes_played": 90})
    val = [{"player_id": f"{c}-{i}", "date": "2019-06-01", "market_value_in_eur": 80e6 if i == 9 else 5e6}
           for c in (1, 2) for i in range(11)]
    players = [{"player_id": f"{c}-{i}", "position": "Goalkeeper" if i == 0 else "Attack",
                "sub_position": "Goalkeeper" if i == 0 else "Centre-Forward"} for c in (1, 2) for i in range(11)]
    return {"games": pd.DataFrame(games), "game_lineups": pd.DataFrame(lu), "appearances": pd.DataFrame(app),
            "player_valuations": pd.DataFrame(val), "players": pd.DataFrame(players)}


def test_build_features_and_join():
    t = _tables()
    feat = kom.build_features(t)
    assert len(feat) == 12 - 5  # ilk 5 maç geçmiş biriktirir
    last = feat[feat.game_id == 11].iloc[0]
    side = "h" if t["games"].iloc[11].home_club_id == 1 else "a"
    assert last[f"{side}_kilit_eksik"] == 1.0 and last[f"{side}_deger_FWD"] > 0.5
    assert last[f"{side}_eski_sure"] == 1.0
    g = t["games"]
    names = {1: "Arsenal", 2: "Chelsea"}
    m = pd.DataFrame({"Division": "E0", "MatchDate": g.date, "HomeTeam": g.home_club_id.map(names),
                      "AwayTeam": g.away_club_id.map(names), "FTHome": g.home_club_goals, "FTAway": g.away_club_goals,
                      "FTResult": "H", **{c: 2.5 for c in kom.OPEN_1X2 + kom.CLOSE_1X2},
                      **{c: 1.9 for c in kom.OPEN_OU + kom.CLOSE_OU}})
    joined = kom.join_prices(feat, m)
    assert len(joined) == len(feat) and set(joined.columns) >= {"PSCHome", "res", "h_eksik_onem"}
