"""Offline checks for frozen full-time count-model mixtures; no live capture."""
from collections import defaultdict
from hashlib import sha256
import json
from math import fsum, isclose, isfinite
from numbers import Real

MODELS = ("current_ratings", "logistic_counts", "catboost_counts")
COUNTS = {"corners": 61, "cards": 51}


def _validate_mass(values):
    values = tuple(values)
    if not values or any(isinstance(v, bool) or not isinstance(v, Real) or
                         not isfinite(v) or not 0 <= v <= 1 for v in values):
        raise ValueError("Invalid probability mass")
    if not isclose(fsum(values), 1.0, abs_tol=1e-12, rel_tol=0):
        raise ValueError("Probability mass must sum to one")


def candidate_weights(policy, family):
    """Check scope, model order, and both frozen probability vectors."""
    if family not in COUNTS or policy.get("production_enabled") is not False:
        raise ValueError("Not a supported research-only candidate")
    scope = policy.get("scope", {})
    if (scope.get("male_only") is not True or scope.get("full_time_only") is not True
            or any(scope.get(name) != count for name, count in COUNTS.items())):
        raise ValueError("Unexpected candidate scope")
    if tuple(policy.get("models", ())) != MODELS:
        raise ValueError("Unexpected model order")
    vectors = policy.get("weights", {})
    if set(vectors) != set(COUNTS):
        raise ValueError("Missing or unexpected weight vector")
    for vector in vectors.values():
        if not isinstance(vector, (list, tuple)) or len(vector) != len(MODELS):
            raise ValueError("Wrong number of weights")
        _validate_mass(vector)
    return dict(zip(MODELS, vectors[family]))


def blend(components, weights):
    """Mix complete joint home/away distributions, not separate market options."""
    if set(components) != set(weights):
        raise ValueError("Components must exactly match the weight keys")
    _validate_mass(weights.values())
    mass = defaultdict(list)
    for model, weight in weights.items():
        states = components[model]
        _validate_mass(states.values())
        for state, prob in states.items():
            if (not isinstance(state, tuple) or len(state) != 2 or
                    any(type(count) is not int or count < 0 for count in state)):
                raise ValueError("Count states must be nonnegative integer pairs")
            mass[state].append(weight * prob)
    result = {state: fsum(parts) for state, parts in sorted(mass.items())}
    _validate_mass(result.values())
    return result


def verify_option_pair(candidate, replay, independent, *, expected_identity, catalog):
    """Check offline option-surface parity, not live input or provider authenticity.

    The caller pins the exact named event catalog and a hash of its settlement
    definitions. Do not infer card points or red events from total-card states.
    The independent reference must be obtained separately by the caller.
    """
    fields = {"fixture", "family", "input_sha", "settlement_sha"}
    if (set(expected_identity) != fields or expected_identity["family"] not in COUNTS
            or not isinstance(expected_identity["fixture"], str) or not expected_identity["fixture"].strip()):
        raise ValueError("Invalid expected identity")
    for key in ("input_sha", "settlement_sha"):
        digest = expected_identity[key]
        if not isinstance(digest, str) or len(digest) != 64 or any(c not in "0123456789abcdef" for c in digest):
            raise ValueError("Invalid expected identity digest")
    catalog = tuple(catalog)
    if (not catalog or any(not isinstance(key, str) or not key.strip() for key in catalog)
            or len(set(catalog)) != len(catalog)):
        raise ValueError("Invalid expected catalog")

    def extract(record):
        if record.get("identity") != expected_identity:
            raise ValueError("Surface identity mismatch")
        probs = record.get("probabilities")
        if not isinstance(probs, dict) or set(probs) != set(catalog):
            raise ValueError("Surface catalog mismatch")
        for value in probs.values():
            if isinstance(value, bool) or not isinstance(value, Real) or not isfinite(value) or not 0 <= value <= 1:
                raise ValueError("Invalid option probability")
        return {name: float(probs[name]) for name in catalog}

    candidate_probs, replay_probs, independent_probs = map(extract, (candidate, replay, independent))
    if any(not isclose(replay_probs[key], independent_probs[key], abs_tol=1e-12, rel_tol=0) for key in catalog):
        raise ValueError("Reference probability mismatch")
    return {"identity": dict(expected_identity), "catalog": list(catalog),
            "candidate": candidate_probs, "reference": independent_probs}


def pack_pair(pair):
    """Canonical offline bytes and checksum; checksum alone is not authentication."""
    wire = json.dumps(pair, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")
    return wire, sha256(wire).hexdigest()


def read_pair(wire, expected_digest):
    """Read bytes back only if they match an externally pinned digest and encoding."""
    if sha256(wire).hexdigest() != expected_digest:
        raise ValueError("Pair digest mismatch")
    decoded = json.loads(wire)
    if not isinstance(decoded, dict) or pack_pair(decoded)[0] != wire:
        raise ValueError("Pair is not canonical")
    return decoded


# Direct output labels only; expected-count scalars are not probability options.
DAILY_COUNT_OPTIONS = {
    "corners": (
        *(f"Korner {line}.5 Üst" for line in range(7, 13)),
        *(f"{side} Korner {line}.5 Üst" for side in ("Ev", "Dep") for line in range(3, 6)),
        "Korner 1", "Korner 2",
    ),
    "cards": (
        *(f"Kart {line}.5 Üst" for line in range(2, 7)),
        *(f"{side} Kart {line}.5 Üst" for side in ("Ev", "Dep") for line in range(3)),
    ),
}


def daily_reference_surface(row, *, expected_identity):
    """Project an already-produced daily LightGBM prediction onto the research overlap.

    Does not load data, infer missing options or start capture. The caller must
    independently verify identity, input cutoff and settlement definitions before
    passing the pinned identity to the offline pair verifier. Card options here
    describe yellow-plus-red counts, not booking points or red-only markets.
    """
    family = expected_identity.get("family")
    if family not in DAILY_COUNT_OPTIONS:
        raise ValueError("Unsupported daily reference family")
    catalog = DAILY_COUNT_OPTIONS[family]
    missing = [key for key in catalog if key not in row]
    if missing:
        raise ValueError(f"Daily reference missing options: {', '.join(missing)}")
    result = {}
    for key in catalog:
        value = row[key]
        if isinstance(value, bool) or not isinstance(value, Real) or not isfinite(value) or not 0 <= value <= 1:
            raise ValueError(f"Invalid daily probability: {key}")
        result[key] = float(value)
    return {"identity": dict(expected_identity), "probabilities": result}
