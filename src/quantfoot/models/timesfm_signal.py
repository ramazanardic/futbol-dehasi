"""Experimental TimesFM 2.5 signal. No production imports or automatic downloads."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date
import math
from statistics import fmean
from typing import Sequence

from quantfoot.models.xg_dixon_coles import MatchObservation

CHECKPOINT = "google/timesfm-2.5-200m-pytorch"
REVISION = "1d952420fba87f3c6dee4f240de0f1a0fbc790e3"


@dataclass(frozen=True)
class Signal:
    home_rate: float
    away_rate: float
    series_means: tuple[float, ...]
    series_q10: tuple[float, ...]
    series_q90: tuple[float, ...]
    target: str


def histories(matches: Sequence[MatchObservation], home: str, away: str, cutoff: date,
              *, context: int = 64, minimum: int = 24, target: str = "goals"):
    """Four venue-specific series: home attack, away defence, away attack, home defence.

    One step is one match at the relevant venue, not one calendar day.
    Missing xG is never replaced with goals or zeros.
    """
    if not 1 <= minimum <= context <= 128 or target not in {"goals", "xg"} or home == away:
        raise ValueError("Invalid history settings")
    result = [[], [], [], []]
    seen = set()
    for m in sorted(matches, key=lambda x: x.date):
        if m.date >= cutoff or m.neutral:
            continue
        key = (m.date, m.home, m.away)
        if key in seen:
            raise ValueError("Duplicate historical fixture")
        seen.add(key)
        h, a = (m.home_goals, m.away_goals) if target == "goals" else (m.home_xg, m.away_xg)
        if m.home == home:
            result[0].append(h)
            result[3].append(a)
        if m.away == away:
            result[1].append(h)
            result[2].append(a)
    result = [r[-context:] for r in result]
    if any(len(r) < minimum or any(x is None or not math.isfinite(x) or x < 0 for x in r)
           for r in result):
        return None
    return result


class TimesFMBackend:
    def __init__(self, *, context: int = 64, revision: str = REVISION):
        if not 1 <= context <= 128:
            raise ValueError("Invalid context")
        if len(revision) != 40 or any(c not in "0123456789abcdef" for c in revision):
            raise ValueError("Use a full checkpoint commit SHA")
        self.context = context
        self.revision = revision
        self.model = None

    def forecast(self, series):
        import numpy as np
        series = [np.asarray(x, dtype=float) for x in series]
        if not series or any(x.ndim != 1 or not 1 <= len(x) <= self.context
                             or not np.isfinite(x).all() or (x < 0).any() for x in series):
            raise ValueError("Invalid forecasting series")
        if self.model is None:
            import timesfm
            model = timesfm.TimesFM_2p5_200M_torch.from_pretrained(
                CHECKPOINT, revision=self.revision, force_download=False, torch_compile=False)
            model.compile(timesfm.ForecastConfig(
                max_context=self.context, max_horizon=128, normalize_inputs=True,
                per_core_batch_size=4, use_continuous_quantile_head=True,
                force_flip_invariance=True,
                infer_is_positive=True, fix_quantile_crossing=True))
            self.model = model
        # The pinned model is compiled with per_core_batch_size=4. Keep each
        # request at that size, including the final partial batch, and discard
        # only explicitly duplicated padding rows.
        batches = []
        for start in range(0, len(series), 4):
            batch = series[start:start+4]
            n = len(batch)
            padded = batch + [batch[-1]] * (4-n)
            _, q = self.model.forecast(horizon=1, inputs=padded)
            q = np.asarray(q)
            if q.shape != (4, 1, 10):
                raise ValueError(f"Unexpected TimesFM quantile shape {q.shape}; expected (4, 1, 10)")
            if not np.isfinite(q).all():
                raise ValueError(f"Nonfinite TimesFM quantile output in batch {start//4}")
            if (q < 0).any() or (np.diff(q[:, :, 1:], axis=-1) < -1e-6).any():
                raise ValueError(f"Invalid nonnegative quantiles in batch {start//4}")
            batches.append(q[:n])
        q = np.concatenate(batches, axis=0)
        return q[:, 0, 0], q[:, 0, 1], q[:, 0, 9]


def forecast_signal(series, backend, *, target="goals") -> Signal:
    if len(series) != 4:
        raise ValueError("Expected four series")
    means, lows, highs = (tuple(map(float, x)) for x in backend.forecast(series))
    if any(len(x) != 4 for x in (means, lows, highs)):
        raise ValueError("Invalid forecast length")
    if any(not math.isfinite(x) for x in (*means, *lows, *highs)):
        raise ValueError("Nonfinite forecast")
    if any(a > b for a, b in zip(lows, highs)):
        raise ValueError("Crossing interval")
    # Simple hypothesis, not a fitted matchup model. Test against the identical rolling-mean rule.
    h = max(0.05, min(8.0, fmean(means[:2])))
    a = max(0.05, min(8.0, fmean(means[2:])))
    return Signal(h, a, means, lows, highs, target)
