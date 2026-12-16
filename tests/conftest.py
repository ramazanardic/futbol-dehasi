"""Suite-wide guard: tests must be hermetic, so any real outbound connection fails loudly.

Loopback stays allowed for local servers spun up by a test. Fake HTTP responses with monkeypatch instead.
"""

from __future__ import annotations

import socket

import pytest

_LOCAL_HOSTS = {"127.0.0.1", "::1", "localhost"}


@pytest.fixture(autouse=True)
def _no_network(monkeypatch, request):
    real_connect = socket.socket.connect

    def guarded_connect(self, address):
        host = address[0] if isinstance(address, tuple) else address
        if isinstance(host, str) and (host in _LOCAL_HOSTS or self.family == getattr(socket, "AF_UNIX", None)):
            return real_connect(self, address)
        raise RuntimeError(f"{request.node.nodeid} tried to open a network connection to {address!r}; "
                           "fake the HTTP call instead")

    monkeypatch.setattr(socket.socket, "connect", guarded_connect)


@pytest.fixture
def freeze_module_clock(monkeypatch):
    """Freeze an individual module's datetime alias without changing other tests' clocks."""
    import datetime as dt
    from types import SimpleNamespace

    def freeze(module, at):
        clock = at if callable(at) else lambda: at

        class FrozenDateTime(dt.datetime):
            @classmethod
            def now(cls, tz=None):
                stamp = clock()
                return stamp.astimezone(tz) if tz is not None else stamp.astimezone().replace(tzinfo=None)

        monkeypatch.setattr(module, "dt", SimpleNamespace(**{**vars(dt), "datetime": FrozenDateTime}))

    return freeze
