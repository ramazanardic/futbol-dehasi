"""Üretim kabul kapısı: yeni bir model/katman yalnız sabit holdout'ta kanıtlanırsa açılır.

Kural (docs/MODEL_ADAYLARI.md ile aynı fikir, burada kodlanır):

1. Örneklem n >= MIN_N (varsayılan 300).
2. Aday eksi baz log-loss farkının %95 bootstrap güven aralığı tamamen 0'ın altındadır
   (düşük log-loss iyidir; aralık sıfırı keserse veya üzerine çıkarsa terfi yok).
3. Brier güvenle kötüleşmez: Brier farkının aralığı tamamen 0'ın üstünde olamaz.
4. Banko dilimi (baz P >= 0,70) n >= BANKO_MIN_N ise, o dilimde de log-loss ve Brier
   güvenle kötüleşmez. Dilim çok küçükse (ör. seyrek pazarlar) bu madde şart değildir,
   raporda "dilim yetersiz" yazılır; genel holdout kuralı durur.
5. Yalnız özet (n, log-loss, Brier) varsa güven aralığı kurulamaz → terfi yok.
   Özet log-loss kötüleşmişse ret; iyileşmiş görünüyorsa "bekletildi, ham çift yok".

Bu modül kupon kurallarını değiştirmez ve varsayılan üretim bayrağını kendi başına açmaz.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field

import numpy as np

MIN_N = 300
BANKO_MIN_N = 100
N_BOOT = 2000
SEED = 7
BANKO_P = 0.70
EPS = 1e-12


def _clip(p: np.ndarray) -> np.ndarray:
    return np.clip(np.asarray(p, dtype=float), EPS, 1.0 - EPS)


def logloss_vec(p: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Satır satır Bernoulli log-loss."""
    p = _clip(p)
    y = np.asarray(y, dtype=float)
    return -(y * np.log(p) + (1.0 - y) * np.log(1.0 - p))


def brier_vec(p: np.ndarray, y: np.ndarray) -> np.ndarray:
    p = _clip(p)
    y = np.asarray(y, dtype=float)
    return (p - y) ** 2


@dataclass(frozen=True)
class MetricCI:
    n: int
    baseline: float
    candidate: float
    diff: float
    ci_low: float
    ci_high: float

    @property
    def improved_ci(self) -> bool:
        """Farkın aralığı tamamen negatif: aday güvenle daha iyi."""
        return self.ci_high < 0.0

    @property
    def confidently_worse(self) -> bool:
        return self.ci_low > 0.0


def paired_diff_ci(
    p_base: np.ndarray,
    p_cand: np.ndarray,
    y: np.ndarray,
    *,
    kind: str = "logloss",
    fixtures=None,
    n_boot: int = N_BOOT,
    seed: int = SEED,
) -> MetricCI:
    """Aday − baz ortalama farkı ve yüzdelik bootstrap %95 aralığı."""
    y = np.asarray(y, dtype=float)
    fn = logloss_vec if kind == "logloss" else brier_vec
    loss_b = fn(p_base, y)
    loss_c = fn(p_cand, y)
    if fixtures is not None:
        groups: dict = {}
        for fixture, b, c in zip(fixtures, loss_b, loss_c, strict=True):
            groups.setdefault(fixture, []).append((float(b), float(c)))
        means = np.asarray([vals[0] if len(set(vals)) == 1 else np.mean(vals, axis=0) for vals in groups.values()])
        if len(means):
            loss_b, loss_c = means.T
    delta = loss_c - loss_b
    n = int(delta.size)
    if n == 0:
        return MetricCI(n=0, baseline=float("nan"), candidate=float("nan"),
                        diff=float("nan"), ci_low=float("nan"), ci_high=float("nan"))
    mean_b = float(loss_b.mean())
    mean_c = float(loss_c.mean())
    diff = float(delta.mean())
    if n == 1:
        return MetricCI(n=1, baseline=mean_b, candidate=mean_c, diff=diff, ci_low=diff, ci_high=diff)
    rng = np.random.default_rng(seed)
    boots = np.empty(n_boot)
    batch = max(1, 1_000_000 // n)
    for start in range(0, n_boot, batch):
        stop = min(start + batch, n_boot)
        boots[start:stop] = rng.choice(delta, size=(stop - start, n), replace=True).mean(axis=1)
    return MetricCI(
        n=n,
        baseline=mean_b,
        candidate=mean_c,
        diff=diff,
        ci_low=float(np.quantile(boots, 0.025)),
        ci_high=float(np.quantile(boots, 0.975)),
    )


@dataclass
class GateDecision:
    promote: bool
    reason: str
    n: int
    logloss: MetricCI | None = None
    brier: MetricCI | None = None
    banko: dict | None = None
    source: str = ""
    extra: dict = field(default_factory=dict)

    def to_dict(self) -> dict:
        out = asdict(self)
        return out


def decide(
    p_base: np.ndarray,
    p_cand: np.ndarray,
    y: np.ndarray,
    *,
    min_n: int = MIN_N,
    fixtures=None,
    banko_min_n: int = BANKO_MIN_N,
    banko_p: float = BANKO_P,
    n_boot: int = N_BOOT,
    seed: int = SEED,
    source: str = "",
) -> GateDecision:
    """Ham (p, y) çiftlerinden yalnız kimliği doğrulanabilir farklı maçlarla terfi kararı."""
    p_base = np.asarray(p_base, dtype=float)
    p_cand = np.asarray(p_cand, dtype=float)
    y = np.asarray(y, dtype=float)
    if p_base.ndim != 1 or p_base.shape != p_cand.shape or p_base.shape != y.shape:
        raise ValueError("p_base, p_cand ve y aynı uzunlukta 1B olmalı.")
    groups = tuple(str(g).strip() if g is not None else "" for g in fixtures) if fixtures is not None else ()
    invalid_id = {"", "nan", "none", "null"}
    if len(groups) != y.size or not all(g.casefold() not in invalid_id for g in groups):
        return GateDecision(False, "maç kimliği kanıtı yetersiz; satır sayısı maç sayısı değil", 0, source=source)
    n = len(set(groups))
    extra = {"inference_unit": "fixture", "n_fixtures": n, "n_rows": int(y.size)}
    if (not (np.isfinite(p_base).all() and np.isfinite(p_cand).all() and np.isin(y, [0., 1.]).all())
            or np.any((p_base < 0) | (p_base > 1) | (p_cand < 0) | (p_cand > 1))):
        return GateDecision(False, "geçersiz tahmin veya sonuç olasılığı", n, source=source, extra=extra)
    p_base, p_cand = _clip(p_base), _clip(p_cand)
    if n < max(2, min_n) or n_boot <= 0:
        return GateDecision(
            promote=False,
            reason=f"bağımsız maç veya bootstrap sayısı yetersiz (n={n}, eşik={max(2, min_n)})",
            n=n,
            source=source, extra=extra,
        )
    ll = paired_diff_ci(p_base, p_cand, y, kind="logloss", fixtures=groups, n_boot=n_boot, seed=seed)
    br = paired_diff_ci(p_base, p_cand, y, kind="brier", fixtures=groups, n_boot=n_boot, seed=seed + 1)
    reasons: list[str] = []
    if not ll.improved_ci:
        reasons.append(
            f"log-loss GA sıfırı kesiyor veya iyileşmiyor "
            f"(fark {ll.diff:+.6f}, GA [{ll.ci_low:+.6f}, {ll.ci_high:+.6f}])"
        )
    if br.confidently_worse:
        reasons.append(
            f"Brier güvenle kötüleşiyor (fark {br.diff:+.6f}, GA [{br.ci_low:+.6f}, {br.ci_high:+.6f}])"
        )
    banko_info: dict | None = None
    mask = p_base >= banko_p
    banko_groups = [g for g, eligible in zip(groups, mask, strict=True) if eligible]
    n_banko = len(set(banko_groups))
    if n_banko >= max(2, banko_min_n):
        ll_b = paired_diff_ci(p_base[mask], p_cand[mask], y[mask], kind="logloss", fixtures=banko_groups,
                              n_boot=n_boot, seed=seed + 2)
        br_b = paired_diff_ci(p_base[mask], p_cand[mask], y[mask], kind="brier", fixtures=banko_groups,
                              n_boot=n_boot, seed=seed + 3)
        banko_info = {"n": n_banko, "logloss": asdict(ll_b), "brier": asdict(br_b)}
        if ll_b.confidently_worse or br_b.confidently_worse:
            reasons.append(
                f"banko dilimi (P≥{banko_p:.2f}, n={n_banko}) güvenle kötüleşiyor"
            )
    else:
        banko_info = {"n": n_banko, "logloss": None, "brier": None, "not": "dilim yetersiz, şart değil"}

    if reasons:
        return GateDecision(
            promote=False,
            reason="; ".join(reasons),
            n=n,
            logloss=ll,
            brier=br,
            banko=banko_info,
            source=source, extra=extra,
        )
    return GateDecision(
        promote=True,
        reason=(
            f"holdout log-loss güvenle düşüyor (fark {ll.diff:+.6f}, "
            f"GA [{ll.ci_low:+.6f}, {ll.ci_high:+.6f}]); Brier kötüleşmiyor"
        ),
        n=n,
        logloss=ll,
        brier=br,
        banko=banko_info,
        source=source, extra=extra,
    )


def decide_from_summary(
    base: dict,
    cand: dict,
    *,
    banko_base: dict | None = None,
    banko_cand: dict | None = None,
    min_n: int = MIN_N,
    source: str = "",
) -> GateDecision:
    """Yalnız özet istatistik: CI yok, terfi yok. Nokta tahminle ret veya bekletme."""
    n = int(cand.get("n") or base.get("n") or 0)
    ll_b = base.get("logloss")
    ll_c = cand.get("logloss")
    br_b = base.get("brier")
    br_c = cand.get("brier")
    extra = {"baseline": base, "candidate": cand}
    if n < min_n:
        return GateDecision(False, f"örneklem yetersiz (n={n} < {min_n})", n, source=source, extra=extra)
    if ll_b is None or ll_c is None:
        return GateDecision(False, "özet log-loss eksik; terfi yok", n, source=source, extra=extra)
    ll_diff = float(ll_c) - float(ll_b)
    br_diff = None if br_b is None or br_c is None else float(br_c) - float(br_b)
    banko = None
    if banko_base and banko_cand and banko_base.get("logloss") is not None:
        b_diff = float(banko_cand["logloss"]) - float(banko_base["logloss"])
        banko = {"n": banko_cand.get("n") or banko_base.get("n"), "logloss_diff": b_diff,
                 "baseline": banko_base, "candidate": banko_cand}
        if b_diff > 0:
            return GateDecision(
                False,
                f"özet: banko diliminde log-loss kötüleşiyor ({b_diff:+.6f}); terfi yok",
                n,
                banko=banko,
                source=source,
                extra=extra,
            )
    if ll_diff > 0 or (br_diff is not None and br_diff > 0):
        return GateDecision(
            False,
            f"özet: nokta tahmin kötüleşiyor (log-loss {ll_diff:+.6f}"
            + (f", Brier {br_diff:+.6f}" if br_diff is not None else "")
            + "); ham çift olmadan da ret",
            n,
            banko=banko,
            source=source,
            extra=extra,
        )
    return GateDecision(
        False,
        f"özet: log-loss {ll_diff:+.6f} iyileşir görünüyor ama %95 GA yok; terfi yok (bekletildi)",
        n,
        banko=banko,
        source=source,
        extra=extra,
    )


def evaluate_gfi_etki_report(payload: dict, *, source: str = "gfi_etki") -> list[GateDecision]:
    """reports/research/gfi_etki_*.json biçimindeki özetlere kapıyı uygula."""
    hepsi = payload.get("hepsi") or {}
    banko = payload.get("P>=0.70") or {}
    base = hepsi.get("p")
    if not base:
        return [GateDecision(False, "gfi_etki: baz 'p' yok", 0, source=source)]
    out: list[GateDecision] = []
    for name, cand in hepsi.items():
        if name == "p":
            continue
        out.append(
            decide_from_summary(
                base,
                cand,
                banko_base=banko.get("p"),
                banko_cand=banko.get(name),
                source=f"{source}:{name}",
            )
        )
    return out
