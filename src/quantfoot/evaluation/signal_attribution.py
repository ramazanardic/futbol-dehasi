"""Chronological archive replay with paired leave-one-signal-out measurements."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import asdict, dataclass
import datetime as dt
import json
from itertools import groupby
import math
import os
import tempfile
from pathlib import Path
from typing import Any

from quantfoot.markets.devig import devig
from quantfoot.markets.high_odds_engine import analyze_close_match
from quantfoot.markets.match_intelligence import (
    SEASON_DATA_DIR,
    _flt,
    _parse_csv_date,
    build_xg_match_view,
    build_half_split_view,
    load_division_rows,
)
from quantfoot.paths import REPO_ROOT

DEFAULT_WEIGHTS_PATH = REPO_ROOT / "data" / "calibration" / "signal_weights.json"
ARCHIVE_SIGNALS = ("xg_structural", "finishing_luck", "draw_regime")
NOT_MEASURABLE = ("directional_steam", "ah_anchor", "squad_unit_edge", "derby_tightening")
METHOD = "opening_archive_paired_ablation_v2"

BASELINE_SIGNAL_WEIGHTS: dict[str, float] = {
    "xg_weight_cap": 0.16,
    "ah_weight": 0.15,
    "luck_cap": 0.022,
    "steam_weight": 0.30,
    "scouting_cap": 0.018,
    "draw_regime_cap": 0.015,
}

_DIV_TO_LEAGUE: dict[str, str] = {
    "E0": "İngiltere Premier Lig",
    "E1": "İngiltere Championship",
    "D1": "Almanya Bundesliga",
    "D2": "Almanya 2. Bundesliga",
    "I1": "İtalya Serie A",
    "I2": "İtalya Serie B",
    "SP1": "İspanya La Liga",
    "SP2": "İspanya La Liga 2",
    "F1": "Fransa Ligue 1",
    "F2": "Fransa Ligue 2",
    "T1": "Türkiye Süper Lig",
    "N1": "Hollanda Eredivisie",
    "P1": "Portekiz Premier Lig",
    "B1": "Belçika Pro Lig",
}


def _brier_1x2(probs: Sequence[float], actual_idx: int) -> float:
    return sum((float(probs[i]) - (1.0 if i == actual_idx else 0.0)) ** 2 for i in range(3))


def _logloss_1x2(probs: Sequence[float], actual_idx: int) -> float:
    p = max(1e-6, min(1.0 - 1e-6, float(probs[actual_idx])))
    return -math.log(p)


@dataclass(frozen=True)
class SignalPerformance:
    """Paired loss with one signal removed versus the full archive replay."""

    signal_name: str
    fired_count: int
    without_signal_brier: float
    model_brier: float
    brier_improvement: float  # positive = lower loss with the signal
    without_signal_logloss: float
    model_logloss: float
    logloss_improvement: float
    hit_rate: float
    status: str  # "KATMA DEĞER" | "NÖTR" | "GÜRÜLTÜ — DARALT"

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class AttributionReport:
    """Full causal signal attribution & Empirical-Bayes recommended weights."""

    evaluated_matches: int
    close_matches: int
    overall_market_brier: float | None
    overall_model_brier: float | None
    overall_brier_gain: float | None
    signals: tuple[SignalPerformance, ...]
    recommended_weights: dict[str, float]
    generated_at: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "method": METHOD,
            "research_only": True,
            "not_measurable": list(NOT_MEASURABLE),
            "evaluated_matches": self.evaluated_matches,
            "close_matches": self.close_matches,
            "overall_market_brier": self.overall_market_brier,
            "overall_model_brier": self.overall_model_brier,
            "overall_brier_gain": self.overall_brier_gain,
            "signals": [s.to_dict() for s in self.signals],
            "recommended_weights": self.recommended_weights,
            "generated_at": self.generated_at,
        }


def recommend_signal_weights(
    signals: Sequence[SignalPerformance],
    *,
    prior_strength: float = 40.0,
) -> dict[str, float]:
    """Empirical-Bayes L2 shrinkage weight updater: rewards positive Brier-gain signals, damps noisy ones."""
    sig_map = {s.signal_name: s for s in signals}
    mapping = {
        "xg_structural": ("xg_weight_cap", 0.06, 0.22),
        "ah_anchor": ("ah_weight", 0.08, 0.22),
        "finishing_luck": ("luck_cap", 0.008, 0.030),
        "directional_steam": ("steam_weight", 0.15, 0.40),
        "squad_unit_edge": ("scouting_cap", 0.006, 0.022),
        "draw_regime": ("draw_regime_cap", 0.005, 0.020),
    }
    updated = dict(BASELINE_SIGNAL_WEIGHTS)
    for sig_key, (w_key, lo, hi) in mapping.items():
        base = BASELINE_SIGNAL_WEIGHTS[w_key]
        sp = sig_map.get(sig_key)
        if sp is None or sp.fired_count < 8:
            updated[w_key] = round(base, 4)
            continue
        # Shrink reliability factor toward 1.0 by sample size (n / (n + prior_strength))
        rel = sp.fired_count / (sp.fired_count + prior_strength)
        # +0.005 Brier gain -> +15% weight boost; -0.005 Brier loss -> -25% weight damp (asymmetric safety!)
        if sp.brier_improvement >= 0:
            mult = 1.0 + rel * min(0.25, sp.brier_improvement * 30.0)
        else:
            mult = 1.0 + rel * max(-0.45, sp.brier_improvement * 50.0)
        updated[w_key] = round(max(lo, min(hi, base * mult)), 4)
    return updated


def _archive_fixtures(rows) -> list[tuple[dt.date, dict]]:
    indexed: dict[tuple, dict] = {}
    ambiguous = set()
    today = dt.datetime.now(dt.timezone.utc).date()
    for row in rows:
        day = _parse_csv_date(row.get("Date"))
        home, away = row.get("HomeTeam"), row.get("AwayTeam")
        hg, ag = _flt(row.get("FTHG")), _flt(row.get("FTAG"))
        if not (day and day <= today and home and away and home != away
                and all(g is not None and g >= 0 and float(g).is_integer() for g in (hg, ag))):
            continue
        ident = (day, home, away)
        if ident in indexed and indexed[ident] != row:
            ambiguous.add(ident)
        indexed.setdefault(ident, row)
    return [(key[0], row) for key, row in sorted(indexed.items()) if key not in ambiguous]


def _as_probs(prediction) -> tuple[float, ...] | None:
    if prediction is None:
        return None
    values = tuple(_flt(prediction.model_1x2.get(k)) for k in ("MS 1", "MS 0", "MS 2"))
    if any(p is None or not 0 <= p <= 1 for p in values):
        return None
    total = sum(values)
    return tuple(p / total for p in values) if abs(total - 1.0) <= 0.002 else None


def _historical_research(league, home, away, day, data_dir):
    evidence = {}
    xg = build_xg_match_view(league, home, away, as_of=day, data_dir=data_dir)
    if xg is not None:
        evidence["xg_intelligence"] = xg.to_dict()
    halves = build_half_split_view(league, home, away, as_of=day, data_dir=data_dir)
    if halves is not None:
        evidence["half_split"] = halves.to_dict()
    return evidence


def run_causal_signal_attribution(
    divisions: Sequence[str] = ("E0", "D1", "I1", "SP1", "F1", "T1", "N1", "P1"),
    *,
    min_prior_matches: int = 30,
    data_dir: str = str(SEASON_DATA_DIR),
) -> AttributionReport:
    """Use only the complete opening 1X2 column family and earlier calendar-day team data.

    The archive does not independently timestamp opening quotes or cross-market availability.
    This replay does not estimate CLV, early market movement, or live squad effects.
    """
    if min_prior_matches < 0:
        raise ValueError("min_prior_matches must be non-negative")
    sig_buckets: dict[str, list[tuple[float, float, float, float, int]]] = {}
    all_mkt_brier: list[float] = []
    all_mod_brier: list[float] = []
    n_close = 0
    for div in dict.fromkeys(divisions):
        rows = _archive_fixtures(load_division_rows(div, data_dir=data_dir))
        league = _DIV_TO_LEAGUE.get(div, div)
        prior = 0
        for day, day_group in groupby(rows, key=lambda item: item[0]):
            group = list(day_group)
            if prior < min_prior_matches:
                prior += len(group)
                continue
            prior += len(group)
            for _, row in group:
                odds = tuple(_flt(row.get(field)) for field in ("BFEH", "BFED", "BFEA"))
                if any(o is None or o <= 1.01 for o in odds):
                    continue
                hg, ag = float(row["FTHG"]), float(row["FTAG"])
                actual = 0 if hg > ag else (1 if hg == ag else 2)
                p_mkt = devig(odds, method="power").probabilities
                home, away = row["HomeTeam"], row["AwayTeam"]
                rec = {
                    "league": league, "home": home, "away": away,
                    "fair_1x2": list(p_mkt),
                    "research": _historical_research(league, home, away, day, data_dir),
                }
                cm = analyze_close_match(rec)
                p = _as_probs(cm)
                if p is None:
                    continue
                n_close += int(bool(cm.is_close_match))
                pb, pl = _brier_1x2(p, actual), _logloss_1x2(p, actual)
                hit = int(max(range(3), key=lambda i: p[i]) == actual)
                all_mkt_brier.append(_brier_1x2(p_mkt, actual))
                all_mod_brier.append(pb)
                for name in ARCHIVE_SIGNALS:
                    if name not in cm.applied_signals:
                        continue
                    without = _as_probs(analyze_close_match(rec, disabled_signals=frozenset({name})))
                    if without is not None:
                        sig_buckets.setdefault(name, []).append((
                            _brier_1x2(without, actual), pb, _logloss_1x2(without, actual), pl, hit,
                        ))

    sig_results: list[SignalPerformance] = []
    for sig_name, items in sorted(sig_buckets.items()):
        cnt = len(items)
        mb_avg = sum(x[0] for x in items) / cnt
        pb_avg = sum(x[1] for x in items) / cnt
        ml_avg = sum(x[2] for x in items) / cnt
        pl_avg = sum(x[3] for x in items) / cnt
        b_gain = mb_avg - pb_avg
        l_gain = ml_avg - pl_avg
        hr = sum(x[4] for x in items) / cnt
        status = "KATMA DEĞER" if b_gain >= 0.001 else ("GÜRÜLTÜ — DARALT" if b_gain <= -0.003 else "NÖTR")
        sig_results.append(
            SignalPerformance(
                signal_name=sig_name,
                fired_count=cnt,
                without_signal_brier=round(mb_avg, 5),
                model_brier=round(pb_avg, 5),
                brier_improvement=round(b_gain, 5),
                without_signal_logloss=round(ml_avg, 5),
                model_logloss=round(pl_avg, 5),
                logloss_improvement=round(l_gain, 5),
                hit_rate=round(hr, 4),
                status=status,
            )
        )

    n_eval = len(all_mkt_brier)
    om = sum(all_mkt_brier) / n_eval if n_eval else None
    op = sum(all_mod_brier) / n_eval if n_eval else None
    weights = recommend_signal_weights(sig_results)

    return AttributionReport(
        evaluated_matches=n_eval,
        close_matches=n_close,
        overall_market_brier=round(om, 5) if om is not None else None,
        overall_model_brier=round(op, 5) if op is not None else None,
        overall_brier_gain=round(om - op, 5) if n_eval else None,
        signals=tuple(sig_results),
        recommended_weights=weights,
        generated_at=dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
    )


def save_signal_weights(report: AttributionReport, path: Path) -> Path:
    """Save a research artifact without overwriting the shared production calibration path."""
    if path.resolve() == DEFAULT_WEIGHTS_PATH.resolve():
        raise ValueError("signal attribution is research-only")
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, mode="w", encoding="utf-8", delete=False) as fp:
            temp = Path(fp.name)
            json.dump(report.to_dict(), fp, ensure_ascii=False, indent=2, allow_nan=False)
        os.replace(temp, path)
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)
    return path


def load_signal_weights(path: Path = DEFAULT_WEIGHTS_PATH) -> dict[str, float]:
    """Read v2 research candidates explicitly; older, incomparable scores return the defaults."""
    out = dict(BASELINE_SIGNAL_WEIGHTS)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or data.get("method") != METHOD or not data.get("research_only"):
            return out
        weights = data.get("recommended_weights")
        if isinstance(weights, dict):
            for k, base in BASELINE_SIGNAL_WEIGHTS.items():
                val = _flt(weights.get(k))
                if val is not None and base * .5 <= val <= base * 1.5:
                    out[k] = val
    except (OSError, ValueError):
        pass
    return out


def render_attribution_markdown(report: AttributionReport) -> str:
    lines = [
        "# Otomatik Sinyal Katkı Ölçümü",
        "",
        f"- Değerlendirilen arşiv maçı: **{report.evaluated_matches}** (denk maç: **{report.close_matches}**)",
        "- Baz: tam açılış 1X2 sütunları. Açılış fiyatının kesin gözlem saati bu arşivde yoktur.",
        "- Kapanış hareketi, eşzamanlı Asya handikabı, canlı kadro ve derbi katkısı bu arşivden ölçülemedi.",
        "- Her katkı aynı maçta, aynı modelden yalnız o sinyal çıkarılarak ölçülür. Katkılar toplanamaz.",
        "- Sonuçlar araştırma içindir; CLV, ROI veya canlı ağırlık güncellemesi değildir.",
    ]
    if report.overall_model_brier is not None:
        lines.append(f"- Genel Brier: Açılış **{report.overall_market_brier:.5f}** → Model **{report.overall_model_brier:.5f}** "
                     f"(Fark: **{report.overall_brier_gain:+.5f}**)")
    else:
        lines.append("- Geçerli açılış ve sonuç eşleşmediği için genel Brier ölçülemedi.")
    if report.signals:
        lines += ["", "| Sinyal | Maç | Sinyalsiz Brier | Tam model Brier | Brier farkı | Log-loss farkı | İsabet |",
                  "|---|---:|---:|---:|---:|---:|---:|"]
        for s in report.signals:
            lines.append(f"| {s.signal_name} | {s.fired_count} | {s.without_signal_brier:.5f} | {s.model_brier:.5f} | "
                         f"**{s.brier_improvement:+.5f}** | {s.logloss_improvement:+.5f} | %{100*s.hit_rate:.1f} |")
    lines += ["", "## Araştırma aday ağırlıkları (canlıya uygulanmadı)", ""]
    for k, v in report.recommended_weights.items():
        lines.append(f"- `{k}`: **{v:.4f}** (baz: {BASELINE_SIGNAL_WEIGHTS[k]:.4f})")
    return "\n".join(lines) + "\n"
