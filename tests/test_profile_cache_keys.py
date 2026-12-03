"""Lazy profile references must not become mutable dictionary keys."""
from pathlib import Path

import pytest

from quantfoot.paths import VALID_AIS, LazyAiArea, LazyAiName


@pytest.mark.parametrize("factory", [LazyAiArea, LazyAiName])
def test_lazy_profile_references_cannot_be_cache_keys(factory, monkeypatch):
    monkeypatch.setenv("QUANTFOOT_AI", sorted(VALID_AIS)[0])
    with pytest.raises(TypeError, match="unhashable"):
        hash(factory())


def test_resolved_cache_keys_survive_profile_switch(tmp_path, monkeypatch):
    first, second, *_ = sorted(VALID_AIS)
    area, name = LazyAiArea(tmp_path) / "reports", LazyAiName()
    monkeypatch.setenv("QUANTFOOT_AI", first)
    first_path, first_name = Path(area), str(name)
    cache = {(first_path, first_name): "first"}
    monkeypatch.setenv("QUANTFOOT_AI", second)
    second_path, second_name = Path(area), str(name)
    assert second_path == tmp_path / "tahminler" / second / "reports"
    assert first_path == tmp_path / "tahminler" / first / "reports"
    assert cache[(first_path, first_name)] == "first"
    assert (second_path, second_name) not in cache
