"""Version-neutral constructors for scikit-learn estimators whose arguments are being renamed.

scikit-learn 1.10 deprecates ``LogisticRegression(C=...)`` in favour of ``alpha = 1 / C`` (removal in 1.14),
while the ``alpha`` argument does not exist before 1.10. ``logistic_regression`` keeps the familiar inverse
regularisation strength ``C`` and passes whichever argument the installed version understands, so results
are identical across versions and no FutureWarning is raised.
"""

from __future__ import annotations

import inspect
from functools import lru_cache
from typing import Any

from sklearn.linear_model import LogisticRegression


@lru_cache(maxsize=1)
def _uses_alpha() -> bool:
    return "alpha" in inspect.signature(LogisticRegression.__init__).parameters


def logistic_regression(C: float = 1.0, **kwargs: Any) -> LogisticRegression:
    if C <= 0:
        raise ValueError("C must be positive")
    if _uses_alpha():
        return LogisticRegression(alpha=1.0 / C, **kwargs)
    return LogisticRegression(C=C, **kwargs)
