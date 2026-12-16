"""Common selection thresholds; these never alter a motor's probabilities."""
import re

MIN_ODDS = 1.25
MIN_EDGE = 0.04
HALF_MIN_EDGE = 0.05
MAX_EDGE = 0.50
MAX_SHARP_AGE_H = 2.0

_HALF = re.compile(
    r"(?<!\w)(?:İY|IY|1Y|2Y)(?!\w)|"
    r"iki yarıda|yarıyı kazanır|en çok gol (?:1Y|2Y|eşit)",
    re.IGNORECASE,
)


def market_min_edge(market: str) -> float:
    """Half-dependent selections use the same threshold whoever produced them."""
    return HALF_MIN_EDGE if _HALF.search(market) else MIN_EDGE


def value_threshold(market: str, *, minimum: float = MIN_EDGE) -> float:
    """An optional caller floor may tighten, but never weaken, the common policy."""
    return max(market_min_edge(market), minimum)
