"""Common selection thresholds; these never alter a motor's probabilities."""
import math
import re
from collections.abc import Iterable

MIN_EDGE = 0.04
HALF_MIN_EDGE = 0.05
MAX_EDGE = 0.50
MAX_SHARP_AGE_H = 2.0

MIN_BOOK_TOTAL = 0.97
MAX_BOOK_TOTAL = 1.12


def valid_market_odds(odds: Iterable[float], size: int | None = None) -> bool:
    try:
        values = [float(o) for o in odds]
    except (TypeError, ValueError, OverflowError):
        return False
    return (len(values) >= 2 and (size is None or len(values) == size)
            and all(math.isfinite(v) and v > 1.0 for v in values)
            and MIN_BOOK_TOTAL <= sum(1.0 / v for v in values) <= MAX_BOOK_TOTAL)


_HALF = re.compile(
    r"(?<!\w)(?:İY|IY|1Y|2Y)(?!\w)|"
    r"(?:ilk|ikinci|İlk|İkinci|Ilk|Ikinci) yar[ıi]|"
    r"iki yarıda|yarıyı kazanır|en çok gol (?:1Y|2Y|eşit)",
    re.IGNORECASE,
)


def market_min_edge(market: str) -> float:
    """Half-dependent selections use the same threshold whoever produced them."""
    return HALF_MIN_EDGE if _HALF.search(market) else MIN_EDGE


def value_threshold(market: str, *, minimum: float = MIN_EDGE) -> float:
    """An optional caller floor may tighten, but never weaken, the common policy."""
    return max(market_min_edge(market), minimum)
