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
            "xg-guncelle.yml": [{"run_started_at": "2026-12-11T18:54:04Z", "conclusion": "success"}]}

    def gh(args):
        calls.append(args)
        if args[0] == "api":
            return json.dumps({"workflow_runs": runs[args[1].split("/workflows/")[1].split("/")[0]]})
        return ""

    assert m.main(["--repo", "o/r"], now=NOW, gh=gh) == 0
    started = [a[2] for a in calls if a[:2] == ["workflow", "run"]]
    assert started == ["global-odds.yml"]
    calls.clear()
    assert m.main(["--repo", "o/r", "--kuru"], now=NOW, gh=gh) == 0
    assert not [a for a in calls if a[:2] == ["workflow", "run"]]


def test_backup_never_runs_full_fetch_more_often_than_designed():
    m = _mod()
    assert m.YEDEK["global-odds.yml"] >= 6  # cron'la günde 4 tam çekim; The Odds API kotası aşılmasın
    assert set(m.YEDEK) <= {p.name for p in (ROOT / ".github" / "workflows").glob("*.yml")}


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
    assert "python scripts/cron_yedek.py" in loop and 'echo "cron yedeği çalışmadı"' in loop
    assert 'sleep "$wait"' in loop and "TUR_DK * 60" in loop
    ik = (ROOT / ".github" / "workflows" / "ilk11-guncelle.yml").read_text(encoding="utf-8")
    assert "workflow_dispatch:" in ik and "group: ilk11-guncelle" in ik
