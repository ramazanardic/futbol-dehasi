"""Multi-model Logarithmic Opinion Pool, out-of-sample calibration, proper scoring & uncertainty.

Provides bookmaker-agnostic probability engineering:
- Power devigging for sharp global markets (Matchbook, Smarkets, Betfair, Pinnacle)
- Logarithmic Opinion Pool fusion & walk-forward simplex weight learning
- Out-of-sample Temperature Calibration (1X2) and Beta Calibration (binary markets)
- Proper scoring suite: Log-Loss, Brier Score, Ranked Probability Score (RPS), ECE
- Predictive uncertainty profile: Shannon entropy & model-vs-market Jensen-Shannon divergence
"""

from __future__ import annotations

from dataclasses import dataclass
import logging
import math
from typing import Any, Mapping, Sequence

EPS = 1e-12
# Sıcaklık uydurmasının tek aralığı (ensemble.fit_temperature_scaling ve TemperatureCalibrator aynı sınırı kullanır).
TEMPERATURE_BOUNDS = (0.25, 4.0)
_LOG = logging.getLogger(__name__)


def _normalize(probs: Sequence[float]) -> list[float]:
    clipped: list[float] = []
    for p in probs:
        val = float(p)
        clipped.append(max(EPS, val) if math.isfinite(val) else EPS)
    total = sum(clipped)
    return [p / total for p in clipped]


def devig_power(odds: Sequence[float]) -> list[float]:
    """Remove bookmaker overround using the exact Power method (FLB-aware, pure Python).

    Solves ``sum((1/o)**k) == 1`` for ``k``. This is the single canonical scalar implementation; the other
    scalar helpers (``nesine_deger``, ``kadro_haber``, ``ileri_kayit``) delegate here. Underround prices
    (``sum(1/o) < 1``) use the same equation with ``k < 1`` so every caller gets one answer.
    """
    clean = [float(o) for o in odds]
    if len(clean) < 2 or any(not math.isfinite(o) or o <= 1.0 for o in clean):
        raise ValueError("All decimal odds must be finite and greater than 1.0.")
    inv = [1.0 / o for o in clean]
    overround = sum(inv)
    if abs(overround - 1.0) <= 1e-12:
        return _normalize(inv)

    if overround > 1.0:
        lo, hi = 1.0, 2.0
        while sum(p ** hi for p in inv) > 1.0 and hi < 64.0:
            hi *= 2.0
    else:
        lo, hi = 0.5, 1.0
        while sum(p ** lo for p in inv) < 1.0 and lo > 1e-6:
            lo *= 0.5
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if sum(p ** mid for p in inv) > 1.0:
            lo = mid
        else:
            hi = mid
    k = 0.5 * (lo + hi)
    return _normalize([p ** k for p in inv])


def log_opinion_pool(
    prob_vectors: Sequence[Sequence[float]],
    weights: Sequence[float] | None = None,
) -> list[float]:
    """Fuse multiple probability distributions via normalized Logarithmic Opinion Pool."""
    if not prob_vectors:
        raise ValueError("At least one probability vector is required.")
    k = len(prob_vectors[0])
    if any(len(v) != k for v in prob_vectors):
        raise ValueError("All probability vectors must have identical length.")

    if weights is None:
        w = [1.0 / len(prob_vectors)] * len(prob_vectors)
    else:
        if len(weights) != len(prob_vectors):
            raise ValueError("Weights length must match number of probability vectors.")
        w_pos = [max(0.0, float(x)) for x in weights]
        w_sum = sum(w_pos)
        if w_sum <= 0.0:
            raise ValueError("At least one weight must be strictly positive.")
        w = [x / w_sum for x in w_pos]

    # Bozuk (NaN/inf/negatif) bir model çıktısı havuza "makul" bir olasılık gibi girmesin (denetim Y11): o kaynak
    # havuzdan çıkarılır, ağırlıklar kalanlar arasında yeniden ölçeklenir; hiç geçerli kaynak kalmazsa hata.
    valid = [all(math.isfinite(float(p)) and float(p) >= 0.0 for p in vec) and sum(float(p) for p in vec) > 0.0
             for vec in prob_vectors]
    if not all(valid):
        dropped = [i for i, ok in enumerate(valid) if not ok]
        _LOG.warning("log_opinion_pool: %d/%d bozuk olasılık vektörü havuzdan çıkarıldı (sıra %s)",
                     len(dropped), len(prob_vectors), dropped)
        kept_w = sum(x for x, ok in zip(w, valid) if ok)
        if kept_w <= 0.0:
            raise ValueError("No valid (finite, non-negative) probability vector with positive weight.")
        prob_vectors = [v for v, ok in zip(prob_vectors, valid) if ok]
        w = [x / kept_w for x, ok in zip(w, valid) if ok]

    log_acc = [0.0] * k
    for vec, weight in zip(prob_vectors, w):
        normed = _normalize(vec)
        for i in range(k):
            log_acc[i] += weight * math.log(normed[i])
    m = max(log_acc)
    exp_vals = [math.exp(v - m) for v in log_acc]
    return _normalize(exp_vals)


def log_loss(probs: Sequence[Sequence[float]], outcomes: Sequence[int]) -> float:
    """Mean multi-class log-loss (lower is better)."""
    if not probs:
        return 0.0
    total = 0.0
    for p, y in zip(probs, outcomes):
        normed = _normalize(p)
        total -= math.log(max(EPS, normed[int(y)]))
    return total / len(probs)


def brier_score(probs: Sequence[Sequence[float]], outcomes: Sequence[int]) -> float:
    """Mean multi-class Brier score (lower is better)."""
    if not probs:
        return 0.0
    total = 0.0
    for p, y in zip(probs, outcomes):
        normed = _normalize(p)
        yi = int(y)
        total += sum((normed[i] - (1.0 if i == yi else 0.0)) ** 2 for i in range(len(normed)))
    return total / len(probs)


def ranked_probability_score(probs_1x2: Sequence[Sequence[float]], outcomes: Sequence[int]) -> float:
    """Mean Ranked Probability Score (RPS) for ordinal 1X2 outcomes [Home=0, Draw=1, Away=2]."""
    if not probs_1x2:
        return 0.0
    total = 0.0
    for p, y in zip(probs_1x2, outcomes):
        normed = _normalize(p)
        yi = int(y)
        cdf_p = 0.0
        cdf_y = 0.0
        acc = 0.0
        for i in range(len(normed) - 1):
            cdf_p += normed[i]
            cdf_y += 1.0 if i == yi else 0.0
            acc += (cdf_p - cdf_y) ** 2
        total += acc / max(1, len(normed) - 1)
    return total / len(probs_1x2)


def expected_calibration_error(
    probs: Sequence[float],
    outcomes: Sequence[int],
    *,
    n_bins: int = 10,
) -> float:
    """Expected Calibration Error (ECE) for binary probabilities."""
    if not probs:
        return 0.0
    bins: list[list[tuple[float, int]]] = [[] for _ in range(n_bins)]
    for p, y in zip(probs, outcomes):
        pc = max(0.0, min(1.0, float(p)))
        idx = min(n_bins - 1, int(pc * n_bins))
        bins[idx].append((pc, int(y)))
    n = len(probs)
    ece = 0.0
    for bucket in bins:
        if not bucket:
            continue
        avg_p = sum(x[0] for x in bucket) / len(bucket)
        avg_y = sum(x[1] for x in bucket) / len(bucket)
        ece += (len(bucket) / n) * abs(avg_p - avg_y)
    return ece


def _project_simplex(v: Sequence[float]) -> list[float]:
    """Euclidean projection onto the probability simplex {w >= 0, sum(w) = 1}."""
    u = sorted(v, reverse=True)
    cssv = 0.0
    rho = 0
    for i, val in enumerate(u):
        cssv += val
        if val - (cssv - 1.0) / (i + 1) > 0:
            rho = i
    theta = (sum(u[: rho + 1]) - 1.0) / (rho + 1)
    return [max(0.0, x - theta) for x in v]


def fit_log_pool_weights(
    model_predictions: Sequence[Sequence[Sequence[float]]] | Mapping[str, Sequence[Sequence[float]]],
    outcomes: Sequence[int],
    *,
    metric: str = "log_loss",
    l2: float = 0.02,
    steps: int = 120,
    tol: float = 1e-6,
    prior: Sequence[float] | Mapping[str, float] | None = None,
) -> list[float] | dict[str, float]:
    """Learn non-negative simplex weights for log-opinion pooling across M models.

    ``model_predictions`` is ``[M][N][K]`` (M models, N settled matches, K classes) or a mapping
    ``name -> [N][K]``; a mapping returns a ``name -> weight`` dict, a sequence returns a list.

    The weights are a softmax of free parameters, minimised with L-BFGS on the exact mean loss (multi-class
    log-loss, or ordinal RPS when ``metric="rps"``) with analytic gradients, plus
    ``l2 * ||w - prior||^2`` (prior defaults to uniform). ``steps`` caps the optimiser iterations.

    The previous projected-gradient learner moved only a few hundredths per step against RPS gradients of
    ~1e-2 and pulled hard toward uniform, so it stayed near equal weights even when one model dominated
    (22-league walk-forward: learned pool RPS 0.2067 vs 0.2048 at the optimum, which this solver reaches).
    """
    import numpy as np
    from scipy.optimize import minimize

    names: list[str] | None = None
    if isinstance(model_predictions, Mapping):
        names = list(model_predictions.keys())
        model_predictions = [model_predictions[k] for k in names]
    if isinstance(prior, Mapping):
        prior = [float(prior[k]) for k in (names or [])]

    m_models = len(model_predictions)

    def _out(w: Sequence[float]) -> list[float] | dict[str, float]:
        vals = [float(x) for x in w]
        return dict(zip(names, vals)) if names is not None else vals

    if m_models == 0:
        return _out([])
    if m_models == 1:
        return _out([1.0])
    n_obs = len(outcomes)
    if n_obs == 0:
        return _out([1.0 / m_models] * m_models)

    logs = np.stack([
        np.log(np.asarray([_normalize(row) for row in preds], dtype=float)) for preds in model_predictions
    ])  # (M, N, K)
    y = np.asarray([int(v) for v in outcomes], dtype=int)
    k_classes = logs.shape[2]
    use_rps = metric == "rps" and k_classes >= 2
    onehot = np.eye(k_classes)[y]
    center = np.full(m_models, 1.0 / m_models)
    if prior is not None:
        pr = np.clip(np.asarray(list(prior), dtype=float), 0.0, None)
        if pr.shape == (m_models,) and pr.sum() > 0:
            center = pr / pr.sum()

    def loss_and_grad_w(w: np.ndarray) -> tuple[float, np.ndarray]:
        z = np.tensordot(w, logs, axes=1)  # (N, K)
        z -= z.max(axis=1, keepdims=True)
        q = np.exp(z)
        q /= q.sum(axis=1, keepdims=True)
        if use_rps:
            diff = np.cumsum(q, axis=1)[:, :-1] - np.cumsum(onehot, axis=1)[:, :-1]  # (N, K-1)
            loss = float((diff ** 2).sum(axis=1).mean() / (k_classes - 1))
            g_q = np.zeros_like(q)
            g_q[:, :-1] = 2.0 / (k_classes - 1) * np.cumsum(diff[:, ::-1], axis=1)[:, ::-1]
            dz = q * (g_q - (q * g_q).sum(axis=1, keepdims=True))
        else:
            loss = float(-np.log(np.clip(q[np.arange(n_obs), y], EPS, 1.0)).mean())
            dz = q - onehot
        grad = np.einsum("nk,mnk->m", dz, logs) / n_obs
        loss += l2 * float(((w - center) ** 2).sum())
        grad = grad + 2.0 * l2 * (w - center)
        return loss, grad

    def objective(theta: np.ndarray) -> tuple[float, np.ndarray]:
        e = np.exp(theta - theta.max())
        w = e / e.sum()
        loss, g_w = loss_and_grad_w(w)
        return loss, w * (g_w - float(w @ g_w))  # softmax Jacobian

    theta0 = np.log(np.clip(center, 1e-6, None))
    res = minimize(objective, theta0, jac=True, method="L-BFGS-B",
                   options={"maxiter": max(20, int(steps)), "gtol": tol})
    e = np.exp(res.x - res.x.max())
    w = e / e.sum()
    w = np.where(w < 1e-4, 0.0, w)
    w = w / w.sum()
    return _out(w.tolist())


@dataclass
class TemperatureCalibrator:
    """Single-parameter out-of-sample temperature scaling for multi-class probabilities."""

    temperature: float = 1.0

    def transform_one(self, probs: Sequence[float]) -> list[float]:
        t = max(TEMPERATURE_BOUNDS[0], min(TEMPERATURE_BOUNDS[1], float(self.temperature)))
        normed = _normalize(probs)
        logits = [math.log(p) / t for p in normed]
        m = max(logits)
        return _normalize([math.exp(z - m) for z in logits])

    def fit(self, probs: Sequence[Sequence[float]], outcomes: Sequence[int]) -> "TemperatureCalibrator":
        if not probs:
            return self
        log_probs = [[math.log(p) for p in _normalize(vec)] for vec in probs]
        y_ints = [int(y) for y in outcomes]
        inv_n = 1.0 / len(log_probs)

        def _eval_temp(t: float) -> float:
            inv_t = 1.0 / t
            total = 0.0
            for lp, yi in zip(log_probs, y_ints):
                scaled = [v * inv_t for v in lp]
                m = max(scaled)
                exps = [math.exp(v - m) for v in scaled]
                total -= math.log(max(EPS, exps[yi] / (sum(exps) or EPS)))
            return total * inv_n

        best_t = 1.0
        best_ll = _eval_temp(1.0)
        # Coarse-to-fine search over the shared TEMPERATURE_BOUNDS (önceden 0,5-2,5, uygulamada 0,25-4).
        lo, hi = TEMPERATURE_BOUNDS
        for _ in range(3):
            step = (hi - lo) / 40.0
            for i in range(41):
                t = lo + i * step
                ll = _eval_temp(t)
                if ll < best_ll:
                    best_ll = ll
                    best_t = t
            lo = max(TEMPERATURE_BOUNDS[0], best_t - 2 * step)
            hi = min(TEMPERATURE_BOUNDS[1], best_t + 2 * step)
        self.temperature = round(best_t, 4)
        return self


@dataclass
class BetaCalibrator:
    """Beta calibration (Kull, Silva Filho & Flach 2017) for binary market probabilities."""

    a: float = 1.0
    b: float = 1.0
    c: float = 0.0

    def transform_one(self, p: float) -> float:
        pf = float(p)
        if not math.isfinite(pf):
            raise ValueError(f"Probability must be finite (got {p!r})")
        pc = max(1e-6, min(1.0 - 1e-6, pf))
        z = self.a * math.log(pc) - self.b * math.log(1.0 - pc) + self.c
        if z >= 0:
            return 1.0 / (1.0 + math.exp(-z))
        ez = math.exp(z)
        return ez / (1.0 + ez)

    def fit(
        self,
        probs: Sequence[float],
        outcomes: Sequence[int],
        *,
        steps: int = 120,
        tol: float = 1e-6,
    ) -> "BetaCalibrator":
        if len(probs) < 10:
            return self
        rows: list[tuple[float, float, float]] = []
        for p, y in zip(probs, outcomes):
            pf = float(p)
            if not math.isfinite(pf):
                continue
            pc = max(1e-6, min(1.0 - 1e-6, pf))
            rows.append((math.log(pc), math.log(1.0 - pc), float(y)))
        if len(rows) < 10:
            return self
        a, b, c = 1.0, 1.0, 0.0
        lr = 0.15
        inv_n = 1.0 / float(len(rows))
        for _ in range(steps):
            ga = gb = gc = 0.0
            for lp, lq, yf in rows:
                z = a * lp - b * lq + c
                pred = 1.0 / (1.0 + math.exp(-max(-20.0, min(20.0, z))))
                err = pred - yf
                ga += err * lp
                gb += -err * lq
                gc += err
            # Mild regularization toward identity (a=1, b=1, c=0)
            na = max(0.1, min(4.0, a - lr * (ga * inv_n + 0.02 * (a - 1.0))))
            nb = max(0.1, min(4.0, b - lr * (gb * inv_n + 0.02 * (b - 1.0))))
            nc = max(-2.0, min(2.0, c - lr * (gc * inv_n + 0.02 * c)))
            delta = max(abs(na - a), abs(nb - b), abs(nc - c))
            a, b, c = na, nb, nc
            if delta < tol:
                break
        self.a, self.b, self.c = round(a, 4), round(b, 4), round(c, 4)
        return self


def jensen_shannon_divergence(p: Sequence[float], q: Sequence[float]) -> float:
    """Symmetric bounded divergence in [0, ln(2)] measuring model-vs-market disagreement."""
    pn = _normalize(p)
    qn = _normalize(q)
    m = [0.5 * (pi + qi) for pi, qi in zip(pn, qn)]
    kl_pm = sum(pi * math.log(pi / mi) for pi, mi in zip(pn, m))
    kl_qm = sum(qi * math.log(qi / mi) for qi, mi in zip(qn, m))
    return max(0.0, 0.5 * (kl_pm + kl_qm))


def predictability_profile(
    probs_1x2: Sequence[float],
    *,
    market_1x2: Sequence[float] | None = None,
) -> dict[str, Any]:
    """Quantify prediction certainty via Shannon entropy and optional model-vs-market agreement."""
    pn = _normalize(probs_1x2)
    entropy = -sum(p * math.log(p) for p in pn)
    max_entropy = math.log(len(pn))
    norm_entropy = entropy / max_entropy if max_entropy > 0 else 1.0
    certainty = max(0.0, min(1.0, 1.0 - norm_entropy))

    jsd = jensen_shannon_divergence(pn, market_1x2) if market_1x2 is not None else 0.0
    agreement = max(0.0, min(1.0, 1.0 - jsd / math.log(2.0)))

    # Composite confidence score blends sharpness (low entropy) with model-market agreement
    confidence = certainty * (0.7 + 0.3 * agreement) if market_1x2 is not None else certainty
    if confidence >= 0.22 and agreement >= 0.85:
        tier = "Yüksek Güven"
    elif confidence >= 0.08 and agreement >= 0.72:
        tier = "Orta Güven"
    else:
        tier = "Yüksek Belirsizlik"

    return {
        "entropy": round(entropy, 4),
        "normalized_entropy": round(norm_entropy, 4),
        "certainty": round(certainty, 4),
        "model_market_jsd": round(jsd, 4),
        "model_market_agreement": round(agreement, 4),
        "confidence_score": round(confidence, 4),
        "tier": tier,
    }
