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
import math
from typing import Any, Sequence

EPS = 1e-12


def _normalize(probs: Sequence[float]) -> list[float]:
    clipped: list[float] = []
    for p in probs:
        val = float(p)
        clipped.append(max(EPS, val) if math.isfinite(val) else EPS)
    total = sum(clipped)
    return [p / total for p in clipped]


def devig_power(odds: Sequence[float]) -> list[float]:
    """Remove bookmaker overround using exact Power method (FLB-aware, pure Python)."""
    clean = [float(o) for o in odds]
    if len(clean) < 2 or any(not math.isfinite(o) or o <= 1.0 for o in clean):
        raise ValueError("All decimal odds must be finite and greater than 1.0.")
    inv = [1.0 / o for o in clean]
    overround = sum(inv)
    if overround <= 1.0 + 1e-12:
        return _normalize(inv)

    lo, hi = 1.0, 2.0
    while sum(p ** hi for p in inv) > 1.0 and hi < 64.0:
        hi *= 2.0
    for _ in range(80):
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
    model_predictions: Sequence[Sequence[Sequence[float]]],
    outcomes: Sequence[int],
    *,
    metric: str = "log_loss",
    l2: float = 0.02,
    steps: int = 120,
    tol: float = 1e-6,
) -> list[float]:
    """Learn optimal non-negative simplex weights for log-opinion pooling across M models.

    Uses precomputed log-probabilities and exact analytical gradients (for both multi-class
    log-loss and ordinal Ranked Probability Score) with projected gradient descent and
    early convergence stopping.

    ``model_predictions`` has shape ``[M][N][K]`` (M models, N settled matches, K classes).
    """
    m_models = len(model_predictions)
    if m_models == 0:
        return []
    if m_models == 1:
        return [1.0]
    n_obs = len(outcomes)
    if n_obs == 0:
        return [1.0 / m_models] * m_models

    k_classes = len(model_predictions[0][0])
    use_rps = metric == "rps" and k_classes >= 2

    # Precompute log-probabilities once: log_table[i][m][k] = log(p_{m,i,k})
    log_table: list[list[list[float]]] = []
    y_ints: list[int] = [int(y) for y in outcomes]
    for i in range(n_obs):
        obs_logs: list[list[float]] = []
        for m in range(m_models):
            normed = _normalize(model_predictions[m][i])
            obs_logs.append([math.log(p) for p in normed])
        log_table.append(obs_logs)

    uniform = 1.0 / m_models
    inv_n = 1.0 / n_obs
    inv_km1 = 1.0 / max(1, k_classes - 1)
    w = [uniform] * m_models

    def loss_and_grad(weights: Sequence[float]) -> tuple[float, list[float]]:
        total_loss = 0.0
        grad = [0.0] * m_models

        for i in range(n_obs):
            obs_logs = log_table[i]
            yi = y_ints[i]

            # Combined log-opinion logits z_k = sum_m w_m * log(p_{m,i,k})
            z = [0.0] * k_classes
            for m in range(m_models):
                wm = weights[m]
                if wm == 0.0:
                    continue
                lm = obs_logs[m]
                for k in range(k_classes):
                    z[k] += wm * lm[k]

            z_max = max(z)
            exps = [math.exp(v - z_max) for v in z]
            exp_sum = sum(exps) or EPS
            q = [v / exp_sum for v in exps]

            if use_rps:
                # RPS = (1/(K-1)) * sum_{r=0}^{K-2} (C_r - Y_r)^2
                cdf_p = 0.0
                cdf_y = 0.0
                diffs: list[float] = []
                acc = 0.0
                for r in range(k_classes - 1):
                    cdf_p += q[r]
                    if r == yi:
                        cdf_y = 1.0
                    d = cdf_p - cdf_y
                    diffs.append(d)
                    acc += d * d
                total_loss += acc * inv_km1

                # g_k = d(RPS)/d(q_k) = (2/(K-1)) * sum_{r=k}^{K-2} (C_r - Y_r)
                g_q = [0.0] * k_classes
                running = 0.0
                for r in range(k_classes - 2, -1, -1):
                    running += diffs[r]
                    g_q[r] = 2.0 * inv_km1 * running

                dot_qg = sum(q[k] * g_q[k] for k in range(k_classes))
                dz = [q[k] * (g_q[k] - dot_qg) for k in range(k_classes)]
            else:
                total_loss -= math.log(max(EPS, q[yi]))
                dz = [q[k] - (1.0 if k == yi else 0.0) for k in range(k_classes)]

            for m in range(m_models):
                lm = obs_logs[m]
                g_m = 0.0
                for k in range(k_classes):
                    g_m += dz[k] * lm[k]
                grad[m] += g_m

        reg_loss = l2 * sum((wt - uniform) ** 2 for wt in weights)
        mean_loss = total_loss * inv_n + reg_loss
        for m in range(m_models):
            grad[m] = grad[m] * inv_n + 2.0 * l2 * (weights[m] - uniform)
        return mean_loss, grad

    best_w = list(w)
    best_loss, grad = loss_and_grad(best_w)
    lr = 0.6 if use_rps else 0.35

    for step in range(steps):
        step_size = lr / math.sqrt(1.0 + 0.05 * step)
        cand = _project_simplex([w[m] - step_size * grad[m] for m in range(m_models)])
        delta = max(abs(cand[m] - w[m]) for m in range(m_models))
        cand_loss, cand_grad = loss_and_grad(cand)
        if cand_loss < best_loss:
            best_loss = cand_loss
            best_w = cand
        w = cand
        grad = cand_grad
        if delta < tol:
            break
    return best_w


@dataclass
class TemperatureCalibrator:
    """Single-parameter out-of-sample temperature scaling for multi-class probabilities."""

    temperature: float = 1.0

    def transform_one(self, probs: Sequence[float]) -> list[float]:
        t = max(0.25, min(4.0, float(self.temperature)))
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
        # Coarse-to-fine search over T in [0.5, 2.5]
        lo, hi = 0.5, 2.5
        for _ in range(3):
            step = (hi - lo) / 40.0
            for i in range(41):
                t = lo + i * step
                ll = _eval_temp(t)
                if ll < best_ll:
                    best_ll = ll
                    best_t = t
            lo = max(0.35, best_t - 2 * step)
            hi = min(3.0, best_t + 2 * step)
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
