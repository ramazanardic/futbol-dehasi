"""Exercise the local terminal over HTTP without fetching live prices."""

from http.client import HTTPConnection
import json
from threading import Thread
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from terminal import TerminalServer, command


def test_terminal_runs_the_shared_commands():
    assert command("2026-11-23", "analiz")[-6:] == [
        "--tarih", "2026-11-23", "--yalniz", "bulten", "tahmin", "derin",
    ]
    assert command("2026-11-23", "derin")[-5:] == ["--derin-veri", "--yalniz", "bulten", "tahmin", "derin"]
    assert command("2026-11-23", "kupon")[-2:] == ["--tarih", "2026-11-23"]
    assert command("2026-11-23", "kontrol")[-4:] == ["kontrol", "--date", "2026-11-23", "--sessiz"]


def test_terminal_requires_same_origin_and_serves_own_reports(tmp_path, monkeypatch):
    area = tmp_path / "chatgbttahmin"
    folder = area / "2026-11-23"
    folder.mkdir(parents=True)
    (folder / "nesine_global.json").write_text('{"matches":[]}', encoding="utf-8")
    started = []

    with TerminalServer(0, area) as server:
        monkeypatch.setattr(server, "start", lambda day, mode: started.append((day, mode)) or True)
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        connection = HTTPConnection("127.0.0.1", server.server_port, timeout=5)

        def request(method, path, body=None, headers=None):
            connection.request(method, path, body=body, headers=headers or {})
            response = connection.getresponse()
            return response.status, response.read()

        try:
            status, payload = request("GET", "/api/terminal")
            assert status == 200 and json.loads(payload)["profile"] == "chatgbttahmin"
            assert request("GET", "/api/reports/2026-11-23/bulten") == (200, b'{"matches":[]}')
            assert request("GET", "/api/reports/2026-02-30/bulten")[0] == 400
            assert request("GET", "/.env")[0] == 404
            headers = {"Origin": "https://example.com", "Content-Type": "application/json", "X-QuantFoot-Terminal": "1"}
            body = '{"date":"2026-11-23","mode":"analiz"}'
            assert request("POST", "/api/terminal", body, headers)[0] == 403
            assert not started
            headers["Origin"] = server.origin
            assert request("POST", "/api/terminal", body, headers)[0] == 202
            assert started == [("2026-11-23", "analiz")]
        finally:
            connection.close()
            server.shutdown()
            thread.join()


def test_terminal_serves_own_local_csv_and_published_shared_boards(tmp_path):
    area = tmp_path / "chatgbttahmin"
    day = area / "2026-11-21"
    day.mkdir(parents=True)
    (day / "mac_tahminleri.csv").write_bytes(b"nesine_kodu,match\n1,A - B\n")
    (day / "kuponlar.csv").write_bytes(b"kupon_no,match\n1,A - B\n")
    with TerminalServer(0, area) as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        connection = HTTPConnection("127.0.0.1", server.server_port, timeout=4)
        try:
            connection.request("GET", "/api/terminal")
            assert json.loads(connection.getresponse().read())["local_archives"] == [
                "tahmin-2026-11-21.csv", "kupon-2026-11-21.csv",
            ]
            for route, content_type, marker in [
                ("tahmin-2026-11-21.csv", "text/csv", b"nesine_kodu"),
                ("kupon-2026-11-21.csv", "text/csv", b"kupon_no"),
                ("arena-2026-11-20.json", "application/json", b'"2026-11-20"'),
                ("arena-2026-11-21.json", "application/json", b'"2026-11-21"'),
                ("arena-2026-11-22.json", "application/json", b'"2026-11-22"'),
            ]:
                connection.request("GET", "/terminal/archive/" + route)
                response = connection.getresponse()
                assert response.status == 200 and response.getheader("Content-Type").startswith(content_type)
                assert marker in response.read()
            connection.request("GET", "/terminal/archive/other.json")
            response = connection.getresponse()
            assert response.status == 404
            response.read()
        finally:
            connection.close()
            server.shutdown()
            thread.join()


def test_terminal_archive_csv_does_not_fall_back_to_another_profile(tmp_path):
    private = tmp_path / "chatgbttahmin" / "2026-11-21"
    private.mkdir(parents=True)
    (private / "mac_tahminleri.csv").write_bytes(b"private report")
    for area in (tmp_path / "claudetahmin", tmp_path / "empty" / "chatgbttahmin"):
        with TerminalServer(0, area) as server:
            thread = Thread(target=server.serve_forever, daemon=True)
            thread.start()
            connection = HTTPConnection("127.0.0.1", server.server_port, timeout=4)
            try:
                connection.request("GET", "/api/terminal")
                assert json.loads(connection.getresponse().read())["local_archives"] == []
                connection.request("GET", "/terminal/archive/tahmin-2026-11-21.csv")
                response = connection.getresponse()
                assert response.status == 404
                assert b"private report" not in response.read()
            finally:
                connection.close()
                server.shutdown()
                thread.join()


def test_terminal_releases_busy_state_if_worker_progress_stream_fails(tmp_path, monkeypatch):
    import terminal

    class BrokenWorker:
        def __enter__(self):
            return self
        def __exit__(self, *args):
            pass
        @property
        def stdout(self):
            raise RuntimeError("progress stream broke")

    monkeypatch.setattr(terminal.subprocess, "Popen", lambda *args, **kwargs: BrokenWorker())
    with TerminalServer(0, tmp_path / "chatgbttahmin") as server:
        server.run = {"state": "running"}
        server.execute("2026-11-21", "analiz")
        assert server.run["state"] == "error"


def test_terminal_child_runs_with_repo_source_on_pythonpath(tmp_path, monkeypatch):
    import terminal
    captured = {}
    class Worker:
        stdout = iter(["[bulten] test fixture\n"])
        def __enter__(self): return self
        def __exit__(self, *args): pass
        def wait(self): return 0

    def launch(*args, **kwargs):
        captured.update(kwargs)
        folder = tmp_path / "chatgbttahmin" / "2026-11-21"
        folder.mkdir(parents=True)
        for key, (filename, _) in terminal.RUN_OUTPUTS.items():
            if key != "kupon":
                (folder / filename).write_text("new output")
        return Worker()

    monkeypatch.setattr(terminal.subprocess, "Popen", launch)
    monkeypatch.delenv("PYTHONPATH", raising=False)
    with TerminalServer(0, tmp_path / "chatgbttahmin") as server:
        server.execute("2026-11-21", "analiz")
        assert server.run["state"] == "finished"
    assert str(terminal.ROOT / "src") in captured["env"].get("PYTHONPATH", "")


def test_terminal_does_not_expose_another_profiles_historical_coupon(tmp_path):
    with TerminalServer(0, tmp_path / "other-profile") as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        connection = HTTPConnection("127.0.0.1", server.server_port, timeout=4)
        try:
            connection.request("GET", "/terminal/archive/kupon-2026-11-21.csv")
            response = connection.getresponse()
            assert response.status == 404
            response.read()
            connection.request("GET", "/terminal/archive/arena-2026-11-21.json")
            response = connection.getresponse()
            assert response.status == 200
            response.read()
        finally:
            connection.close()
            server.shutdown()
            thread.join()


def test_zero_exit_with_old_family_report_is_partial(tmp_path, monkeypatch):
    import terminal
    area = tmp_path / "chatgbttahmin"
    day = "2026-11-23"
    folder = area / day
    folder.mkdir(parents=True)
    (folder / "bahis_aileleri.md").write_text("prior run")

    class Worker:
        stdout = ()
        def __enter__(self):
            for key, (filename, _) in terminal.RUN_OUTPUTS.items():
                if key not in {"aile", "kupon", "ekstrem"}:
                    (folder / filename).write_text("new output")
            return self
        def __exit__(self, *args):
            pass
        def wait(self):
            return 0

    monkeypatch.setattr(terminal.subprocess, "Popen", lambda *args, **kwargs: Worker())
    with TerminalServer(0, area) as server:
        server.execute(day, "derin")
        assert server.run["state"] == "partial"
        assert server.run["missing_outputs"] == ["aile", "ekstrem"]
        assert server.run["outputs"] == ["bulten", "derin", "gunluk", "tahmin"]
