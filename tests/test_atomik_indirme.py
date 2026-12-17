"""O51: indirme atomik; yarım ya da sağlaması tutmayan dosya eski dosyanın yerine geçmiyor."""

import hashlib

import pytest
import requests

from quantfoot.data import loader as L


class _Resp:
    def __init__(self, body: bytes, headers=None, code=200, kes=None):
        self.body, self.headers, self.status_code, self.kes = body, headers or {}, code, kes
        self.closed = False

    def raise_for_status(self):
        if self.status_code != 200:
            raise requests.HTTPError(str(self.status_code))

    def iter_content(self, chunk_size=1):
        yield self.body[: len(self.body) // 2]
        if self.kes:
            raise self.kes
        yield self.body[len(self.body) // 2:]

    def close(self):
        self.closed = True


def _kur(monkeypatch, resp):
    monkeypatch.setattr(L.requests, "get", lambda url, timeout=60, stream=False: resp)


def test_good_download_replaces_file_and_records_hash(tmp_path, monkeypatch):
    body = b"a,b\n1,2\n"
    sha = hashlib.sha256(body).hexdigest()
    resp = _Resp(body, {"Content-Length": str(len(body)), "X-Linked-Etag": f'"{sha}"'})
    _kur(monkeypatch, resp)
    p = tmp_path / "m.csv"
    p.write_bytes(b"eski")
    assert L.ensure_file(p, "u", refresh=True) == p
    assert p.read_bytes() == body
    assert (tmp_path / "m.csv.sha256").read_text().split()[0] == sha
    assert not (tmp_path / "m.csv.part").exists() and resp.closed


def test_linked_etag_on_redirect_is_checked(tmp_path, monkeypatch):
    resp = _Resp(b"govde", {})
    resp.history = [_Resp(b"", {"X-Linked-Etag": '"' + "1" * 64 + '"'})]
    _kur(monkeypatch, resp)
    with pytest.raises(L.IndirmeHatasi, match="sha256"):
        L.ensure_file(tmp_path / "m.csv", "u")
    assert not (tmp_path / "m.csv").exists()


@pytest.mark.parametrize("resp", [
    _Resp(b"a,b\n1,2\n", {"Content-Length": "999"}),
    _Resp(b"a,b\n1,2\n", {"X-Linked-Etag": '"' + "0" * 64 + '"'}),
    _Resp(b"a,b\n1,2\n", kes=requests.ConnectionError("koptu")),
    _Resp(b"", {}),
    _Resp(b"x", code=503),
])
def test_bad_download_keeps_old_file(tmp_path, monkeypatch, resp):
    _kur(monkeypatch, resp)
    p = tmp_path / "m.csv"
    p.write_bytes(b"eski")
    with pytest.raises((L.IndirmeHatasi, requests.RequestException)):
        L.ensure_file(p, "u", refresh=True)
    assert p.read_bytes() == b"eski"
    assert not (tmp_path / "m.csv.part").exists()


def test_plain_etag_is_not_a_checksum_but_expected_sha_is(tmp_path, monkeypatch):
    body = b"veri"
    _kur(monkeypatch, _Resp(body, {"ETag": '"' + "a" * 64 + '"'}))
    p = tmp_path / "x.csv"
    L.ensure_file(p, "u")
    assert p.read_bytes() == body
    _kur(monkeypatch, _Resp(body, {"ETag": '"5d41402abc4b2a76b9719d911017c592"'}))
    with pytest.raises(L.IndirmeHatasi):
        L.ensure_file(p, "u", refresh=True, expected_sha256="f" * 64)
    assert p.read_bytes() == body


def test_existing_file_not_downloaded_without_refresh(tmp_path, monkeypatch):
    monkeypatch.setattr(L.requests, "get", lambda *a, **k: pytest.fail("indirmemeliydi"))
    p = tmp_path / "x.csv"
    p.write_bytes(b"var")
    assert L.ensure_file(p, "u") == p
