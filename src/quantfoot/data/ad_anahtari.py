"""Takım/oyuncu adları için tek ortak ASCII katlama.

``unicodedata`` NFKD ayrıştırması aksanları (é, ü, ç, ş, ğ) temel harfe indirir; ama ayrışmayan harfleri
(``ı``, ``ø``, ``ß``, ``æ``, ``ł``, ``đ``) ``encode("ascii", "ignore")`` sırasında **siler**: "Kasımpaşa"
"kasmpasa" olur ve "Kasimpasa" ile eşleşmez. Bu modül önce o harfleri çevirir, sonra katlar; böylece aynı
takımın aksanlı ve aksansız yazımları aynı anahtarı verir.
"""

from __future__ import annotations

import re
import unicodedata
from typing import Any

__all__ = ["ascii_katla", "bosluklu_anahtar", "sikisik_anahtar"]

_AYRISMAYAN = str.maketrans({
    "ı": "i", "İ": "i", "ø": "o", "Ø": "o", "ß": "ss", "æ": "ae", "Æ": "ae", "œ": "oe", "Œ": "oe",
    "ł": "l", "Ł": "l", "đ": "d", "Đ": "d", "ð": "d", "Ð": "d", "þ": "th", "Þ": "th", "ħ": "h",
})
_ALNUM_DISI = re.compile(r"[^a-z0-9]+")


def ascii_katla(metin: Any) -> str:
    """Küçük harf, aksansız ASCII metin (noktalama korunur)."""
    s = str(metin or "").translate(_AYRISMAYAN)
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode("ascii").lower()


def sikisik_anahtar(metin: Any) -> str:
    """Yalnız ``[a-z0-9]``: "Beşiktaş J.K." -> "besiktasjk"."""
    return _ALNUM_DISI.sub("", ascii_katla(metin))


def bosluklu_anahtar(metin: Any) -> str:
    """Harf/rakam dışı her şey tek boşluk: "Atlético-Madrid" -> "atletico madrid"."""
    return " ".join(_ALNUM_DISI.sub(" ", ascii_katla(metin)).split())
