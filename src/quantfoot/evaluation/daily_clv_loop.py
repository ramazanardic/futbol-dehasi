"""Closed-loop Daily Calibration & Closing-Line Value (CLV) Tracker (Pure Python).

Records pre-match QuantFoot Pro 5-model forecasts alongside sharp opening odds,
tracks closing sharp lines to measure Power-devigged CLV, settles finished scores
under strictly proper scoring rules (RPS, Log-Loss, Brier), and safely promotes
shrunk out-of-sample Log-Pool weights + Temperature calibration when settled
evidence improves accuracy.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from functools import wraps
import datetime as dt
import json
import math
from pathlib import Path
from typing import Any, Mapping, Sequence

from quantfoot.config import DEFAULT_CONFIG
from quantfoot.models.probability_fusion import (
    TemperatureCalibrator,
    brier_score,
    devig_power,
    fit_log_pool_weights,
    log_loss,
    log_opinion_pool,
    ranked_probability_score,
)

ROOT = Path(__file__).resolve().parents[3]
DEFAULT_LEDGER_PATH = ROOT / "data" / "calibration" / "pro_clv_ledger.jsonl"
DEFAULT_STATE_PATH = ROOT / "data" / "calibration" / "pro_live_calibration.json"

_PRIOR_WEIGHTS: dict[str, float] = {
    "dixon_coles": 0.28,
    "bivariate_poisson": 0.22,
    "gas_poisson": 0.20,
    "pi_ratings": 0.18,
    "club_elo": 0.12,
}


def _utc_now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _clean_probs_1x2(vec: Mapping[str, Any] | Sequence[float]) -> list[float]:
    if isinstance(vec, Mapping):
        raw = [float(vec["home"]), float(vec["draw"]), float(vec["away"])]
    else:
        raw = [float(x) for x in vec]
    if len(raw) != 3 or any(not math.isfinite(x) or x < 0.0 for x in raw):
        raise ValueError("1X2 probabilities must contain 3 finite non-negative numbers.")
    total = sum(raw)
    if total <= 0.0:
        raise ValueError("1X2 probability sum must be positive.")
    return [x / total for x in raw]


def _clean_odds_1x2(odds: Sequence[float] | None) -> list[float] | None:
    if odds is None:
        return None
    vals = [float(x) for x in odds]
    if len(vals) != 3 or any(not math.isfinite(x) or x <= 1.01 or x >= 200.0 for x in vals):
        raise ValueError("1X2 decimal odds must contain 3 finite values in (1.01, 200.0).")
    return [round(x, 4) for x in vals]


def compute_clv_1x2(
    opening_odds: Sequence[float],
    closing_odds: Sequence[float],
    model_1x2: Mapping[str, Any] | Sequence[float] | None = None,
) -> dict[str, Any]:
    """Compute Power-devigged Closing Line Value (CLV) across 1X2 outcomes.

    Positive ``clv_pp`` means the closing sharp market moved *toward* our opening
    or model-backed side (i.e., the closing fair probability rose above opening).
    """
    o_open = _clean_odds_1x2(opening_odds)
    o_close = _clean_odds_1x2(closing_odds)
    assert o_open is not None and o_close is not None

    p_open = devig_power(o_open)
    p_close = devig_power(o_close)
    p_model = _clean_probs_1x2(model_1x2) if model_1x2 is not None else p_open

    sides = ("home", "draw", "away")
    per_side: dict[str, dict[str, float]] = {}
    for idx, side in enumerate(sides):
        edge_open = p_model[idx] - p_open[idx]
        clv_pp = p_close[idx] - p_open[idx]
        # Relative price CLV: opening_fair_odds / closing_fair_odds - 1 = p_close / p_open - 1
        clv_rel = (p_close[idx] / max(1e-9, p_open[idx])) - 1.0
        per_side[side] = {
            "open_prob": round(p_open[idx], 5),
            "close_prob": round(p_close[idx], 5),
            "model_edge_open_pp": round(edge_open, 5),
            "clv_pp": round(clv_pp, 5),
            "clv_rel": round(clv_rel, 5),
        }

    # Select the side where the model had the strongest positive pre-match edge over opening
    best_idx = max(range(3), key=lambda i: p_model[i] - p_open[i])
    best_side = sides[best_idx]
    return {
        "best_model_side": best_side,
        "best_model_clv_pp": per_side[best_side]["clv_pp"],
        "best_model_clv_rel": per_side[best_side]["clv_rel"],
        "sides": per_side,
    }


def _outcome_index(home_goals: int, away_goals: int) -> int:
    if home_goals > away_goals:
        return 0
    if home_goals == away_goals:
        return 1
    return 2


def _score_single_1x2(probs: list[float], outcome: int) -> dict[str, float]:
    return {
        "log_loss": round(log_loss([probs], [outcome]), 5),
        "brier": round(brier_score([probs], [outcome]), 5),
        "rps": round(ranked_probability_score([probs], [outcome]), 5),
    }


@dataclass
class CLVRecord:
    match_id: str
    date: str
    league: str
    home: str
    away: str
    recorded_at_utc: str
    model_1x2: dict[str, float]
    fundamental_1x2: dict[str, float] | None = None
    components: dict[str, dict[str, float]] | None = None
    opening_sharp_odds: list[float] | None = None
    closing_sharp_odds: list[float] | None = None
    clv: dict[str, Any] | None = None
    home_goals: int | None = None
    away_goals: int | None = None
    settled_at_utc: str | None = None
    metrics: dict[str, Any] | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


class ForecastWindowClosed(ValueError):
    """The fixture cannot accept a verified pre-match forecast."""


def _ledger_write(method):
    @wraps(method)
    def locked(self, *args, **kwargs):
        from filelock import FileLock

        self.ledger_path.parent.mkdir(parents=True, exist_ok=True)
        with FileLock(str(self.ledger_path) + ".lock"):
            return method(self, *args, **kwargs)
    return locked


class DailyCalibrationLoop:
    """Append-safe JSONL ledger & conservative auto-recalibration engine."""

    def __init__(
        self,
        ledger_path: Path | str = DEFAULT_LEDGER_PATH,
        state_path: Path | str = DEFAULT_STATE_PATH,
    ) -> None:
        self.ledger_path = Path(ledger_path)
        self.state_path = Path(state_path)

    def load_records(self) -> dict[str, dict[str, Any]]:
        if not self.ledger_path.exists():
            return {}
        records: dict[str, dict[str, Any]] = {}
        for line in self.ledger_path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                item = json.loads(line)
            except json.JSONDecodeError:
                continue
            mid = str(item.get("match_id") or "").strip()
            if mid:
                records[mid] = item
        return records

    def _save_records(self, records: dict[str, dict[str, Any]]) -> None:
        self.ledger_path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.ledger_path.with_suffix(".jsonl.tmp")
        ordered = sorted(
            records.values(),
            key=lambda r: (str(r.get("date") or ""), str(r.get("recorded_at_utc") or ""), str(r.get("match_id") or "")),
        )
        content = "\n".join(json.dumps(r, ensure_ascii=False, allow_nan=False) for r in ordered)
        tmp.write_text((content + "\n") if content else "", encoding="utf-8")
        tmp.replace(self.ledger_path)

    def load_state(self) -> dict[str, Any]:
        if self.state_path.exists():
            try:
                data = json.loads(self.state_path.read_text(encoding="utf-8"))
                if isinstance(data, dict):
                    return data
            except (OSError, json.JSONDecodeError):
                pass
        return {
            "version": 1,
            "temperature": 1.0,
            "weights": dict(_PRIOR_WEIGHTS),
            "settled_used": 0,
            "promoted": False,
            "last_recalibrated_utc": None,
            "baseline_log_loss": None,
            "calibrated_log_loss": None,
        }

    def _save_state(self, state: dict[str, Any]) -> None:
        self.state_path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.state_path.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(state, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")
        tmp.replace(self.state_path)

    @_ledger_write
    def record_forecast(
        self,
        *,
        match_id: str,
        date: str,
        kickoff_utc: str,
        league: str,
        home: str,
        away: str,
        model_1x2: Mapping[str, Any] | Sequence[float],
        fundamental_1x2: Mapping[str, Any] | Sequence[float] | None = None,
        components: Mapping[str, Mapping[str, Any] | Sequence[float]] | None = None,
        opening_sharp_odds: Sequence[float] | None = None,
    ) -> dict[str, Any]:
        mid = str(match_id).strip()
        if not mid:
            raise ValueError("match_id is required.")
        p_mod = _clean_probs_1x2(model_1x2)
        p_fund = _clean_probs_1x2(fundamental_1x2) if fundamental_1x2 is not None else None
        clean_open = _clean_odds_1x2(opening_sharp_odds)

        clean_components: dict[str, dict[str, float]] = {}
        if components:
            for name, vec in components.items():
                if vec is None:
                    continue
                try:
                    c_vec = _clean_probs_1x2(vec)
                except ValueError:
                    continue
                key = str(name).replace("_1x2", "")
                if key == "elo":
                    key = "club_elo"
                clean_components[key] = {"home": round(c_vec[0], 5), "draw": round(c_vec[1], 5), "away": round(c_vec[2], 5)}

        records = self.load_records()
        existing = records.get(mid)
        now = _utc_now_iso()
        if existing and (existing.get("settled_at_utc") or existing.get("metrics")
                         or existing.get("closing_sharp_odds")):
            raise ForecastWindowClosed("Forecast already closed")
        for value in (kickoff_utc, (existing or {}).get("kickoff_utc", kickoff_utc)):
            try:
                kickoff = dt.datetime.fromisoformat(value)
            except (ValueError, TypeError) as exc:
                raise ForecastWindowClosed("Missing or invalid kickoff") from exc
            if kickoff.tzinfo is None or kickoff <= dt.datetime.fromisoformat(now):
                raise ForecastWindowClosed("Pre-match recording requires a future zoned kickoff")
        rec = CLVRecord(
            match_id=mid,
            date=str(date).strip()[:10],
            league=str(league).strip()[:80],
            home=str(home).strip()[:80],
            away=str(away).strip()[:80],
            recorded_at_utc=now,
            model_1x2={"home": round(p_mod[0], 5), "draw": round(p_mod[1], 5), "away": round(p_mod[2], 5)},
            fundamental_1x2=({k: round(p, 5) for k, p in zip(("home", "draw", "away"), p_fund)}
                             if p_fund is not None else None),
            components=clean_components or None,
            opening_sharp_odds=clean_open,
        ).to_dict()
        rec["kickoff_utc"] = kickoff_utc
        if existing:
            snapshot = {"model_1x2": rec["model_1x2"], "components": rec["components"],
                        "fundamental_1x2": rec["fundamental_1x2"], "observed_odds": clean_open,
                        "kickoff_utc": kickoff_utc}
            revisions = existing.setdefault("revisions", [])
            previous = revisions[-1] if revisions else {
                **existing, "observed_odds": existing.get("opening_sharp_odds")
            }
            if all(previous.get(k) == v for k, v in snapshot.items()):
                return existing
            revisions.append({**snapshot, "recorded_at_utc": now})
            rec = existing
        records[mid] = rec
        self._save_records(records)
        return rec

    @_ledger_write
    def update_closing_odds(self, match_id: str, closing_sharp_odds: Sequence[float]) -> dict[str, Any]:
        mid = str(match_id).strip()
        records = self.load_records()
        if mid not in records:
            raise KeyError(f"Unknown match_id: {mid}")
        clean_close = _clean_odds_1x2(closing_sharp_odds)
        assert clean_close is not None
        rec = records[mid]
        rec["closing_sharp_odds"] = clean_close
        open_odds = rec.get("opening_sharp_odds")
        if open_odds:
            rec["clv"] = compute_clv_1x2(open_odds, clean_close, rec.get("model_1x2"))
        records[mid] = rec
        self._save_records(records)
        return rec

    @_ledger_write
    def settle_result(self, match_id: str, home_goals: int, away_goals: int) -> dict[str, Any]:
        mid = str(match_id).strip()
        if isinstance(home_goals, bool) or isinstance(away_goals, bool):
            raise ValueError("Goals must be non-negative integers.")
        hg, ag = int(home_goals), int(away_goals)
        if hg < 0 or ag < 0 or hg > 30 or ag > 30:
            raise ValueError("Goals must be in [0, 30].")
        records = self.load_records()
        if mid not in records:
            raise KeyError(f"Unknown match_id: {mid}")
        rec = records[mid]
        outcome = _outcome_index(hg, ag)
        p_mod = _clean_probs_1x2(rec["model_1x2"])
        comp_scores: dict[str, dict[str, float]] = {}
        for cname, cvec in (rec.get("components") or {}).items():
            try:
                comp_scores[cname] = _score_single_1x2(_clean_probs_1x2(cvec), outcome)
            except ValueError:
                continue

        rec["home_goals"] = hg
        rec["away_goals"] = ag
        rec["settled_at_utc"] = _utc_now_iso()
        rec["metrics"] = {
            "outcome": outcome,
            "ensemble": _score_single_1x2(p_mod, outcome),
            "components": comp_scores,
        }
        records[mid] = rec
        self._save_records(records)
        return rec

    def recalibrate(
        self,
        *,
        min_settled: int | None = None,
        shrink_toward_prior: float = 0.35,
    ) -> dict[str, Any]:
        """Refit Log-Pool weights & temperature on settled records with conservative guardrails."""
        threshold = DEFAULT_CONFIG.calibration.min_train_matches if min_settled is None else max(5, int(min_settled))
        records = list(self.load_records().values())
        settled = [r for r in records if r.get("home_goals") is not None and r.get("away_goals") is not None]
        state = self.load_state()
        if len(settled) < threshold:
            return {
                "promoted": False,
                "reason": f"insufficient_settled ({len(settled)} < {threshold})",
                "settled_count": len(settled),
                "state": state,
            }

        outcomes = [_outcome_index(int(r["home_goals"]), int(r["away_goals"])) for r in settled]
        ens_probs = [_clean_probs_1x2(r["model_1x2"]) for r in settled]

        # Check which component models appear consistently across settled matches
        model_keys = sorted(
            k for k in _PRIOR_WEIGHTS
            if all((r.get("components") or {}).get(k) is not None for r in settled)
        )
        baseline_ll = log_loss(ens_probs, outcomes)
        baseline_brier = brier_score(ens_probs, outcomes)

        candidate_weights = dict(state.get("weights") or _PRIOR_WEIGHTS)
        pooled_probs = ens_probs
        if len(model_keys) >= 2:
            per_model = {
                k: [_clean_probs_1x2(r["components"][k]) for r in settled]
                for k in model_keys
            }
            learned = fit_log_pool_weights(per_model, outcomes, l2=0.12)
            alpha = max(0.0, min(1.0, float(shrink_toward_prior)))
            prior_sub = {k: _PRIOR_WEIGHTS[k] for k in model_keys}
            prior_sum = sum(prior_sub.values()) or 1.0
            blended = {
                k: (1.0 - alpha) * learned[k] + alpha * (prior_sub[k] / prior_sum)
                for k in model_keys
            }
            w_sum = sum(blended.values()) or 1.0
            candidate_weights = {k: round(v / w_sum, 4) for k, v in blended.items()}
            pooled_probs = [
                log_opinion_pool(
                    [_clean_probs_1x2(r["components"][k]) for k in model_keys],
                    [candidate_weights[k] for k in model_keys],
                )
                for r in settled
            ]

        cal = TemperatureCalibrator().fit(pooled_probs, outcomes)
        # Shrink temperature gently toward 1.0 to avoid small-sample overconfidence
        shrunk_t = 1.0 + (1.0 - max(0.0, min(1.0, float(shrink_toward_prior)))) * (cal.temperature - 1.0)
        cal.temperature = max(
            DEFAULT_CONFIG.calibration.min_temperature,
            min(DEFAULT_CONFIG.calibration.max_temperature, shrunk_t),
        )
        cal_probs = [cal.transform_one(p) for p in pooled_probs]
        cal_ll = log_loss(cal_probs, outcomes)
        cal_brier = brier_score(cal_probs, outcomes)

        improved = cal_ll < baseline_ll - 1e-4 and cal_brier <= baseline_brier + 0.005
        if improved:
            state = {
                "version": int(state.get("version", 0)) + 1,
                "temperature": round(cal.temperature, 4),
                "weights": candidate_weights,
                "settled_used": len(settled),
                "promoted": True,
                "last_recalibrated_utc": _utc_now_iso(),
                "baseline_log_loss": round(baseline_ll, 5),
                "calibrated_log_loss": round(cal_ll, 5),
                "baseline_brier": round(baseline_brier, 5),
                "calibrated_brier": round(cal_brier, 5),
            }
            self._save_state(state)
        return {
            "promoted": improved,
            "reason": "promoted" if improved else "guardrail_no_improvement",
            "settled_count": len(settled),
            "baseline_log_loss": round(baseline_ll, 5),
            "candidate_log_loss": round(cal_ll, 5),
            "state": state,
        }

    def summary(self) -> dict[str, Any]:
        records = list(self.load_records().values())
        state = self.load_state()
        settled = [r for r in records if r.get("metrics") and isinstance(r["metrics"].get("ensemble"), dict)]
        clv_rows = [r for r in records if isinstance(r.get("clv"), dict) and r["clv"].get("best_model_clv_pp") is not None]

        mean_rps = round(sum(r["metrics"]["ensemble"]["rps"] for r in settled) / len(settled), 5) if settled else None
        mean_ll = round(sum(r["metrics"]["ensemble"]["log_loss"] for r in settled) / len(settled), 5) if settled else None
        mean_brier = round(sum(r["metrics"]["ensemble"]["brier"] for r in settled) / len(settled), 5) if settled else None

        mean_clv_pp = (
            round(sum(float(r["clv"]["best_model_clv_pp"]) for r in clv_rows) / len(clv_rows), 5)
            if clv_rows
            else None
        )
        pos_clv_rate = (
            round(sum(1 for r in clv_rows if float(r["clv"]["best_model_clv_pp"]) > 0.0) / len(clv_rows), 4)
            if clv_rows
            else None
        )

        comp_acc: dict[str, list[float]] = {}
        for r in settled:
            for cname, sc in (r["metrics"].get("components") or {}).items():
                if isinstance(sc, dict) and "rps" in sc:
                    comp_acc.setdefault(cname, []).append(float(sc["rps"]))
        component_rps = {k: round(sum(v) / len(v), 5) for k, v in sorted(comp_acc.items()) if v}

        return {
            "total_records": len(records),
            "settled_count": len(settled),
            "clv_tracked_count": len(clv_rows),
            "mean_best_clv_pp": mean_clv_pp,
            "positive_clv_rate": pos_clv_rate,
            "mean_rps": mean_rps,
            "mean_log_loss": mean_ll,
            "mean_brier": mean_brier,
            "component_rps": component_rps,
            "active_temperature": state.get("temperature", 1.0),
            "active_weights": state.get("weights", dict(_PRIOR_WEIGHTS)),
            "promoted": bool(state.get("promoted", False)),
            "last_recalibrated_utc": state.get("last_recalibrated_utc"),
            "min_settled_for_recalibration": DEFAULT_CONFIG.calibration.min_train_matches,
        }
