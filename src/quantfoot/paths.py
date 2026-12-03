"""AI output paths. Every writer must resolve the area through this module."""

from __future__ import annotations

import json
import os
from pathlib import Path
import tempfile
from typing import Any

VALID_AIS = frozenset({
    "claudetahmin",
    "geminitahmin",
    "antigravitytahmin",
    "chatgbttahmin",
    "grokbottahmin",
})

REPO_ROOT = Path(__file__).resolve().parents[2]


class QuantfootAIError(RuntimeError):
    """QUANTFOOT_AI is missing or not in the allowed set."""


def _format_valid() -> str:
    return ", ".join(sorted(VALID_AIS))


def ai_name(environ: dict[str, str] | None = None) -> str:
    """Return the configured AI folder name, or raise QuantfootAIError."""
    env = os.environ if environ is None else environ
    raw = env.get("QUANTFOOT_AI")
    name = (raw or "").strip()
    if not name:
        raise QuantfootAIError(
            "QUANTFOOT_AI tanımlı değil. Çalıştırmadan önce dışa aktarın, ör. "
            f"export QUANTFOOT_AI=grokbottahmin  (geçerli değerler: {_format_valid()})"
        )
    if name not in VALID_AIS:
        raise QuantfootAIError(
            f"QUANTFOOT_AI={name!r} geçersiz. Geçerli değerler: {_format_valid()}"
        )
    return name


def ai_area(root: Path | None = None, environ: dict[str, str] | None = None) -> Path:
    """Return tahminler/<QUANTFOOT_AI>/ under root (default: repository root)."""
    base = Path(root) if root is not None else REPO_ROOT
    return base / "tahminler" / ai_name(environ)


class LazyAiArea:
    """Path-like proxy that resolves ai_area() on first use (import stays safe).

    Joins stay lazy so ``DAILY / "takip" / "ozet.md"`` at module level does not
    require QUANTFOOT_AI until the path is actually read or written.
    """

    def __init__(self, root: Path | None = None, parts: tuple = ()) -> None:
        self._root = root
        self._parts = tuple(parts)

    def _path(self) -> Path:
        path = ai_area(self._root)
        for part in self._parts:
            path = path / part
        return path

    def __truediv__(self, other):
        return LazyAiArea(self._root, self._parts + (other,))

    def __rtruediv__(self, other):
        return Path(other) / self._path()

    def __fspath__(self) -> str:
        return str(self._path())

    def __str__(self) -> str:
        return str(self._path())

    def __repr__(self) -> str:
        try:
            return f"LazyAiArea({self._path()!r})"
        except QuantfootAIError:
            suffix = "/" + "/".join(str(p) for p in self._parts) if self._parts else ""
            return f"LazyAiArea(<QUANTFOOT_AI unset>{suffix})"

    def __eq__(self, other) -> bool:
        try:
            left = self._path()
        except QuantfootAIError:
            if isinstance(other, LazyAiArea):
                try:
                    other._path()
                except QuantfootAIError:
                    return (self._root, self._parts) == (other._root, other._parts)
            return False
        if isinstance(other, LazyAiArea):
            try:
                return left == other._path()
            except QuantfootAIError:
                return False
        return left == other

    # Equality follows the active profile, so hashing must not outlive that profile.
    # Use Path(proxy) (or ai_area()) for a stable dictionary/cache key.
    __hash__ = None

    def __getattr__(self, name):
        return getattr(self._path(), name)


class LazyAiName:
    """str-like proxy for the AI folder name, resolved on use."""

    def __str__(self) -> str:
        return ai_name()

    def __repr__(self) -> str:
        try:
            return repr(ai_name())
        except QuantfootAIError:
            return "LazyAiName(<QUANTFOOT_AI unset>)"

    def __eq__(self, other) -> bool:
        return ai_name() == other

    # Use str(proxy) (or ai_name()) when a stable key is required.
    __hash__ = None

    def __fspath__(self) -> str:
        return ai_name()

    def __add__(self, other):
        return ai_name() + other

    def __radd__(self, other):
        return other + ai_name()

    def __format__(self, spec: str) -> str:
        return format(ai_name(), spec)

    def __getattr__(self, name):
        return getattr(ai_name(), name)


def atomic_write_text(path: Path | str, text: str, encoding: str = "utf-8") -> None:
    """Write text atomically via a temporary file in the same directory."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp: Path | None = None
    try:
        with tempfile.NamedTemporaryFile("w", encoding=encoding, dir=target.parent, delete=False) as fh:
            tmp = Path(fh.name)
            fh.write(text)
        os.replace(tmp, target)
    finally:
        if tmp is not None:
            tmp.unlink(missing_ok=True)


def atomic_write_json(
    path: Path | str,
    data: Any,
    *,
    ensure_ascii: bool = False,
    indent: int | None = None,
    default: Any = None,
    trailing_newline: bool = False,
) -> None:
    """Serialize JSON and write atomically."""
    payload = json.dumps(data, ensure_ascii=ensure_ascii, indent=indent, default=default)
    if trailing_newline:
        payload += "\n"
    atomic_write_text(path, payload, encoding="utf-8")
