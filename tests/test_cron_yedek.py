"""cron_yedek: GitHub cron'u başlatmayınca işi oran-tazele döngüsünden başlatan yedek."""

from __future__ import annotations

import datetime as dt
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOW = dt.datetime(2026, 12, 11, 19, 0, tzinfo=dt.timezone.utc)


def _mod():
    spec = importlib.util.spec_from_file_location("cron_yedek", ROOT / "scripts" / "cron_yedek.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)  # type: ignore[union-attr]
    return mod


def test_gerekli_by_age_and_ignores_cancelled():
    m = _mod()
    assert m.gerekli([], NOW, 6)
    assert not m.gerekli([{"run_started_at": "2026-12-11T17:35:10Z", "conclusion": "success"}], NOW, 6)
    assert m.gerekli([{"run_started_at": "2026-12-11T12:09:39Z", "conclusion": "failure"}], NOW, 6)
    # İptal edilen çalıştırma işi yapmamıştır; daha eski başarılıya bakılır.
    runs = [{"run_started_at": "2026-12-11T18:00:00Z", "conclusion": "cancelled"},
            {"run_started_at": "2026-12-11T11:00:00Z", "conclusion": "success"}]
    assert m.gerekli(runs, NOW, 6)
    # Sırada ya da sürmekte olan sayılır (çift başlatma olmasın).
    assert not m.gerekli([{"created_at": "2026-12-11T18:50:00Z", "conclusion": None}], NOW, 6)


def test_main_dispatches_only_stale_workflows():
    m = _mod()
    calls = []
    runs = {"global-odds.yml": [{"run_started_at": "2026-12-11T10:00:00Z", "conclusion": "success"}],
            "xg-guncelle.yml": [{"run_started_at": "2026-12-11T18:54:04Z", "conclusion": "success"}],
            "faz6-golge.yml": [{"run_started_at": "2026-12-11T03:17:00Z", "conclusion": "success"}],
            "arsiv-guncelle.yml": [{"run_started_at": "2026-12-11T06:20:00Z", "conclusion": "success"}],
            "haftalik-karne.yml": [{"run_started_at": "2026-12-07T02:41:00Z", "conclusion": "success"}]}

    def gh(args):
        calls.append(args)
        if args[0] == "api":
            return json.dumps({"workflow_runs": runs[args[1].split("/workflows/")[1].split("/")[0]]})
        return ""

    son_tam = lambda wf: m._utc("2026-12-11T10:00:00Z")  # noqa: E731
    assert m.main(["--repo", "o/r"], now=NOW, gh=gh, son_tam=son_tam) == 0
    started = [a[2] for a in calls if a[:2] == ["workflow", "run"]]
    assert started == ["global-odds.yml"]
    calls.clear()
    assert m.main(["--repo", "o/r", "--kuru"], now=NOW, gh=gh, son_tam=son_tam) == 0
    assert not [a for a in calls if a[:2] == ["workflow", "run"]]


def test_backup_never_runs_full_fetch_more_often_than_designed():
    m = _mod()
    assert m.YEDEK["global-odds.yml"] >= 6  # cron'la günde 4 tam çekim; The Odds API kotası aşılmasın
    assert set(m.YEDEK) | set(m.HAFTALIK) <= {p.name for p in (ROOT / ".github" / "workflows").glob("*.yml")}


def test_odds_loop_starts_lineups_and_backups():
    """ilk11-guncelle ve seyrek işler cron'a bırakılmaz: kendini yeniden başlatan oran-tazele döngüsü başlatır."""
    wf = (ROOT / ".github" / "workflows" / "oran-tazele.yml").read_text(encoding="utf-8")
    loop = wf.split("name: Fiyatları yenile (döngü)")[1].split("name: Zinciri sürdür")[0]
    tur = int(wf.split('TUR_DK: "')[1].split('"')[0])
    aralik = int(wf.split('ARALIK_DK: "')[1].split('"')[0])
    assert tur <= 15 and aralik % tur == 0  # ilk 11 ~60 dk önce açıklanır; 15 dk'lık tur yetişir
    assert "python scripts/ilk11_guncelle.py --bekleyen" in loop
    assert "gh workflow run ilk11-guncelle.yml --ref main" in loop and 'echo "ilk11-guncelle başlatılamadı"' in loop
    assert loop.index("--bekleyen") < loop.index("gh workflow run ilk11-guncelle.yml")
    # 16-17 Ara: filelock kurulmadığı için --bekleyen her turda çöktü, çöküş "maç yok" sanıldı ve yedek hiç başlamadı.
    install = wf.split("name: Install")[1].split("- name:")[0]
    assert "filelock" in install
    assert '"$rc" -ne 3' in loop and "::warning::ilk11_guncelle --bekleyen çöktü" in loop
    assert "python scripts/cron_yedek.py" in loop and 'echo "cron yedeği çalışmadı"' in loop
    assert 'sleep "$wait"' in loop and "TUR_DK * 60" in loop
    ik = (ROOT / ".github" / "workflows" / "ilk11-guncelle.yml").read_text(encoding="utf-8")
    assert "workflow_dispatch:" in ik and "group: ilk11-guncelle" in ik


def test_son_esik_is_last_monday_threshold():
    m = _mod()
    utc = dt.timezone.utc
    assert m.son_esik(NOW, 0, 2, 30) == dt.datetime(2026, 12, 7, 2, 30, tzinfo=utc)
    # Pazartesi eşikten önce: geçen haftanın eşiği; eşikte ve sonrasında: bugünün.
    assert m.son_esik(dt.datetime(2026, 12, 14, 2, 29, tzinfo=utc), 0, 2, 30) == dt.datetime(2026, 12, 7, 2, 30,
                                                                                               tzinfo=utc)
    assert m.son_esik(dt.datetime(2026, 12, 14, 2, 30, tzinfo=utc), 0, 2, 30) == dt.datetime(2026, 12, 14, 2, 30,
                                                                                               tzinfo=utc)


def test_weekly_job_runs_once_after_monday_threshold_with_limited_retries():
    m = _mod()
    mon = dt.datetime(2026, 12, 14, 3, 30, tzinfo=dt.timezone.utc)
    z = m.HAFTALIK["haftalik-karne.yml"]
    assert z == (0, 2, 30)
    # Geçen haftanın çalıştırması bu haftayı karşılamaz.
    assert m.haftalik_gerekli([{"run_started_at": "2026-12-07T02:41:00Z", "conclusion": "success"}], mon, *z)
    assert m.haftalik_gerekli([], mon, *z)
    # Bu haftanın başarılısı, sıradaki ya da süreni varsa yeniden başlatılmaz.
    assert not m.haftalik_gerekli([{"run_started_at": "2026-12-14T02:45:00Z", "conclusion": "success"}], mon, *z)
    assert not m.haftalik_gerekli([{"created_at": "2026-12-14T03:20:00Z", "conclusion": None}], mon, *z)
    # İptal sayılmaz; başarısız sayılır ama en fazla HAFTALIK_DENEME kez denenir.
    assert m.haftalik_gerekli([{"run_started_at": "2026-12-14T02:45:00Z", "conclusion": "cancelled"}], mon, *z)
    fails = [{"run_started_at": f"2026-12-14T0{h}:00:00Z", "conclusion": "failure"} for h in (2, 3)]
    fails[0]["run_started_at"] = "2026-12-14T02:40:00Z"
    assert m.haftalik_gerekli(fails, mon, *z)
    fails.append({"run_started_at": "2026-12-14T03:10:00Z", "conclusion": "failure"})
    assert not m.haftalik_gerekli(fails, mon, *z)


def test_main_starts_weekly_report_on_monday_morning():
    m = _mod()
    mon = dt.datetime(2026, 12, 14, 3, 0, tzinfo=dt.timezone.utc)
    calls = []

    def gh(args):
        calls.append(args)
        if args[0] == "api":
            wf = args[1].split("/workflows/")[1].split("/")[0]
            started = "2026-12-07T02:41:00Z" if wf == "haftalik-karne.yml" else "2026-12-14T02:50:00Z"
            return json.dumps({"workflow_runs": [{"run_started_at": started, "conclusion": "success"}]})
        return ""

    assert m.main(["--repo", "o/r"], now=mon, gh=gh, son_tam=lambda wf: m._utc("2026-12-14T02:55:00Z")) == 0
    assert [a[2] for a in calls if a[:2] == ["workflow", "run"]] == ["haftalik-karne.yml"]


def test_light_runs_do_not_hide_a_missing_full_fetch():
    # 11 Ara: tam çekim 17:40'ta; hafif cron'lar saat başı çalışınca eski kural yedeği hiç tetiklemiyordu.
    m = _mod()
    now = dt.datetime(2026, 12, 12, 1, 0, tzinfo=dt.timezone.utc)
    light = [{"run_started_at": "2026-12-12T00:23:00Z", "conclusion": "success", "status": "completed",
              "event": "schedule"}]
    full = m._utc("2026-12-11T17:40:20Z")
    assert not m.gerekli(light, now, 6)          # eski kural: kaçırılmamış sanıyordu
    assert m.tam_gerekli(light, now, 6, full)    # 7 saat 20 dk: tam çekim gerekli
    assert not m.tam_gerekli(light, now, 6, m._utc("2026-12-11T20:00:00Z"))
    # Sırada/süren bir çalıştırma ya da son 6 saatteki yedek başlatma varken yeniden başlatılmaz.
    queued = [{"created_at": "2026-12-12T00:55:00Z", "conclusion": None, "status": "queued", "event": "schedule"}]
    assert not m.tam_gerekli(queued, now, 6, full)
    dispatched = [{"run_started_at": "2026-12-11T21:00:00Z", "conclusion": "failure", "status": "completed",
                   "event": "workflow_dispatch"}] + light
    assert not m.tam_gerekli(dispatched, now, 6, full)
    assert m.tam_gerekli(dispatched, now + dt.timedelta(hours=3), 6, full)
    # Dosya okunamazsa (None) tam çekim gerekli sayılır, aynı sınırlarla.
    assert m.tam_gerekli(light, now, 6, None)


def test_full_fetch_marker_is_read_from_references(tmp_path, monkeypatch):
    m = _mod()
    f = tmp_path / "references.json"
    f.write_text(json.dumps({"full_utc": "2026-12-11T17:40:20+00:00", "references": []}), encoding="utf-8")
    monkeypatch.setitem(m.TAM_ISARET, "global-odds.yml", (f, "full_utc"))
    assert m.son_tam_oku("global-odds.yml") == m._utc("2026-12-11T17:40:20Z")
    f.write_text("{", encoding="utf-8")
    assert m.son_tam_oku("global-odds.yml") is None


def test_radar_backstop_only_dispatches_after_thirty_minutes_and_never_duplicates_queue():
    m = _mod()
    repo = "o/r"
    calls = []

    def run(rows):
        def gh(args):
            calls.append(args)
            return json.dumps({"workflow_runs": rows}) if args[0] == "api" else ""
        return m.main(["--repo", repo, "--radar-only"], now=NOW, gh=gh)

    assert run([{"status": "in_progress", "created_at": (NOW-dt.timedelta(hours=2)).isoformat()}]) == 0
    assert run([{"status": "completed", "conclusion": "failure",
                 "created_at": (NOW-dt.timedelta(minutes=15)).isoformat()}]) == 0
    assert not [a for a in calls if a[0] == "workflow"]
    assert run([]) == 0
    assert [a[2] for a in calls if a[0] == "workflow"] == ["poly-para-akisi.yml"]
