"""Pre-match 1X2 challenger. State is scoped to one league and one season."""
from datetime import date

import numpy as np

from quantfoot.markets.devig import devig


class SeasonMarketForm:
    """Track each team's points-share surprise against pre-match consensus."""

    def __init__(self):
        self.history = {}

    def _state(self, team: str, day: date):
        if team not in self.history:
            return 0.0, 0.0
        last, surprise, count = self.history[team]
        days = (day - last).days
        if days < 0:
            raise ValueError("Season history must be chronological")
        decay = 0.5 ** (days / 60)
        return decay * surprise, decay * count

    def predict(self, home, away, day, avg_odds, exchange_odds=None):
        market = devig(avg_odds, method="power", n_outcomes=3).probabilities
        anchor = market
        if exchange_odds is not None:
            exchange = devig(exchange_odds, method="power", n_outcomes=3).probabilities
            anchor = np.sqrt(market * exchange)
            anchor /= anchor.sum()
        adjustment = []
        for team in (home, away):
            total, count = self._state(team, day)
            adjustment.append(total / (20 + count))
        shift = adjustment[0] - adjustment[1]
        adjusted = anchor * np.exp([shift, 0.0, -shift])
        return market, anchor, adjusted / adjusted.sum()

    def observe(self, home, away, day, anchor, result):
        """Call only after the match day has been predicted in full."""
        surprise = (1.0, 0.5, 0.0)[result] - (anchor[0] + 0.5 * anchor[1])
        for team, residual in ((home, surprise), (away, -surprise)):
            total, count = self._state(team, day)
            self.history[team] = day, total + residual, count + 1
