"""Offline checks for frozen full-time count-model mixtures; no live capture."""
from collections import defaultdict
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
