"""Sık Nesine kaydının GitHub kopyası: yalnız değişen satır, gün dosyası ve arşiv, kapanış, git gönderimi, tur saati,
uyarı yedeği ve haftalık karnede Nesine kapanışı (ağsız)."""

from __future__ import annotations

import argparse
import datetime as dt
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess

import pytest

from quantfoot.evaluation import haftalik_karne as HK
from quantfoot.evaluation import ileri_kayit as IK
from quantfoot.evaluation import nesine_kayit as NK

ROOT = Path(__file__).resolve().parents[1]
UTC = dt.timezone.utc
NOW = dt.datetime(2026, 12, 12, 9, 0, tzinfo=UTC)
IYMS = [4.1, 15.0, 30.0, 6.0, 5.5, 12.0, 25.0, 16.0, 9.0]


def _mod():
    spec = importlib.util.spec_from_file_location("oran_kaydi_nk", ROOT / "scripts" / "oran_kaydi.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)  # type: ignore[union-attr]
    return mod


def _row(t, ms1=2.30, kod=101, ko="2026-12-12T17:00:00+00:00", iyms=True):
    return {"id": "202612121700-galatasaray-fenerbahce", "eslesme": "ileri_kayit", "kayit_utc": IK.iso(t),
            "fetched_utc": IK.iso(t), "kaynak": "Nesine", "kickoff_utc": ko, "nesine_kod": kod,
            "home": "Galatasaray", "away": "Fenerbahçe", "lig": "Süper Lig", "x12": [ms1, 3.40, 2.90],
            "ou25": [1.95, 1.80], "iy": [3.0, 2.1, 3.6], "iyms": IYMS if iyms else None}


def test_mirror_writes_only_changes_with_meta_once_per_day(tmp_path):
    a = NK.Ayna(tmp_path, NOW)
    assert a.ekle([_row(NOW)]) == 1
    assert a.ekle([_row(NOW + dt.timedelta(minutes=10))]) == 0          # aynı oran
    assert a.ekle([_row(NOW + dt.timedelta(minutes=20), ms1=2.25)]) == 1
    p = tmp_path / "2026-12" / "2026-12-12.jsonl"
    raw = [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines()]
    assert raw[0]["home"] == "Galatasaray" and "home" not in raw[1]          # maç bilgisi günde bir kez
    assert raw[1]["x12"] == [2.25, 3.4, 2.9] and raw[1]["iyms"] == IYMS and "kaynak" not in raw[1]
    assert b"\r\n" not in p.read_bytes()
    # Yeniden başlayınca son durum dosyadan okunur: değişmeyen oran tekrar yazılmaz.
    again = NK.Ayna(tmp_path, NOW + dt.timedelta(hours=1))
    assert again.ekle([_row(NOW + dt.timedelta(hours=1), ms1=2.25)]) == 0
    rows = NK.oku(tmp_path)
    assert len(rows) == 2 and rows[1]["home"] == "Galatasaray"              # okuyucu taşır
    # Keskin satırlar kopyalanmaz (zaten depoda).
    assert again.ekle([{**_row(NOW, ms1=9.0), "kaynak": "Pinnacle"}]) == 0


def test_old_days_are_gzipped_once_and_still_read(tmp_path):
    a = NK.Ayna(tmp_path, NOW)
    a.ekle([_row(NOW)])
    nxt = NOW + dt.timedelta(days=1)
    a.ekle([_row(nxt, ms1=2.1, ko="2026-12-13T17:00:00+00:00")])
    changed = a.arsivle(nxt)
    assert (tmp_path / "2026-12" / "2026-12-12.jsonl.gz").exists()
    assert not (tmp_path / "2026-12" / "2026-12-12.jsonl").exists() and len(changed) == 2
    assert (tmp_path / "2026-12" / "2026-12-13.jsonl").exists()            # bugün düz kalır
    assert a.arsivle(nxt) == []
    assert [r["x12"][0] for r in NK.oku(tmp_path)] == [2.30, 2.1]
    gz = (tmp_path / "2026-12" / "2026-12-12.jsonl.gz").read_bytes()
    a2 = NK.Ayna(tmp_path / "b", NOW)
    a2.ekle([_row(NOW)])
    a2.arsivle(nxt)
    assert (tmp_path / "b" / "2026-12" / "2026-12-12.jsonl.gz").read_bytes() == gz  # aynı içerik aynı dosya


def test_closing_is_last_row_before_kickoff_and_fair_by_group():
    rows = [NK.satir(_row(NOW)), NK.satir(_row(NOW + dt.timedelta(hours=7), ms1=2.0)),
            NK.satir(_row(NOW + dt.timedelta(hours=9), ms1=1.5))]               # başladıktan sonra: sayılmaz
    by_kod, by_id = NK.kapanis(rows)
    assert by_kod[101]["x12"][0] == 2.0 and by_id["202612121700-galatasaray-fenerbahce"]["x12"][0] == 2.0
    m = NK.piyasa(by_kod[101])
    assert m["İY/MS 1/0"] == 15.0 and m["2.5 Üst"] == 1.95 and m["İY X"] == 2.1
    f = NK.adil(by_kod[101])
    assert abs(sum(v for k, v in f.items() if k.startswith("İY/MS")) - 1) < 1e-6
    assert abs(f["2.5 Üst"] + f["2.5 Alt"] - 1) < 1e-6
    assert abs(f["MS 1"] - (1 / 2.0) / (1 / 2.0 + 1 / m["MS X"] + 1 / m["MS 2"])) < 1e-9  # orantılı, Power değil


def test_hourly_rows_convert():
    n = [{"kayit_utc": "2026-12-12T10:00:00+00:00", "kickoff_utc": "2026-12-12T17:00:00+00:00", "nesine_kod": 5,
          "id": "x", "bulten_gozlem_utc": "2026-12-12T09:59:00Z",
          "bulten_kickoff_utc": "2026-12-12T17:00:00Z", "oranlar": {"MS 1": 2.0, "MS X": 3.0, "MS 2": 4.0, "İY 1": 2.5, "İY X": 2.0, "İY 2": 4.5}}]
    [r] = NK.saatlik_satirlar(n)
    assert r["x12"] == [2.0, 3.0, 4.0] and r["iy"] == [2.5, 2.0, 4.5] and "ou25" not in r and "iyms" not in r


def test_bulten_fallback_only_when_fresh(tmp_path):
    a = NK.Ayna(tmp_path, NOW)
    rows = [_row(NOW), _row(NOW, kod=202, ko="2026-12-15T17:00:00+00:00")]  # ikincisi 12 saatten uzak
    a.ekle(rows)
    a.durum_yaz(NOW, rows, 2)
    [b] = NK.bulten(tmp_path, NOW + dt.timedelta(minutes=5))
    assert b["code"] == 101 and b["odds"] == {"MS 1": 2.3, "MS X": 3.4, "MS 2": 2.9, "2,5 Üst": 1.95,
                                               "2,5 Alt": 1.8}
    assert b["yari_odds"]["İY/MS 2/2"] == 9.0 and b["home"] == "Galatasaray"
    assert NK.bulten(tmp_path, NOW + dt.timedelta(minutes=40)) is None       # kayıt eski
    assert NK.bulten(tmp_path / "yok", NOW) is None


def test_wait_adds_a_turn_just_before_kickoff():
    mod = _mod()
    now = dt.datetime(2026, 12, 12, 16, 50, tzinfo=UTC)
    assert mod.bekleme_sn(now, [], 10) == 600
    assert mod.bekleme_sn(now, ["2026-12-12T17:00:00+00:00"], 10) == 7 * 60     # 16:57
    assert mod.bekleme_sn(now, ["2026-12-12T16:52:00+00:00"], 10) == 600        # en az 2 dk kuralı
    assert mod.bekleme_sn(now, ["2026-12-12T17:00:00+00:00"], 10, kapanis_dk=0) == 600


def test_parse_rows_include_half_markets(tmp_path):
    mod = _mod()
    from quantfoot.markets import nesine_deger as nd

    ms = [2.0, 3.4, 4.0]
    # İY/MS oranları MS'le tutarlı (marjsız toplamlar örtüşsün diye MS'ten türetilir).
    p_ms = [1 / o for o in ms]
    p_ms = [x / sum(p_ms) for x in p_ms]
    ht = [0.42, 0.40, 0.18]
    p9 = [ht[i // 3] * p_ms[i % 3] / 1.0 for i in range(9)]
    for j in range(3):  # sütun toplamlarını MS'e eşitle
        col = sum(p9[i] for i in range(9) if i % 3 == j)
        for i in range(9):
            if i % 3 == j:
                p9[i] *= p_ms[j] / col
    o9 = [round(1 / (x * 1.08), 2) for x in p9]
    hts = [sum(p9[3 * j: 3 * j + 3]) for j in range(3)]
    o3 = [round(1 / (x * 1.06), 2) for x in hts]
    payload = {"sg": {"EA": [{"TYPE": 1, "C": 101, "HN": "A", "AN": "B", "LN": "L", "ESD": "2026-12-14T20:00:00",
                              "MA": [{"MTID": 1, "MS": 1, "OCA": [{"N": i + 1, "O": o} for i, o in enumerate(ms)]},
                                     {"MTID": 12, "MS": 1, "OCA": [{"N": 1, "O": 1.8}, {"N": 2, "O": 1.95}]},
                                     {"MTID": 5, "MS": 1, "OCA": [{"N": i + 1, "O": o} for i, o in enumerate(o9)]},
                                     {"MTID": 7, "MS": 1, "OCA": [{"N": i + 1, "O": o} for i, o in enumerate(o3)]}]}]}}
    [r] = mod.nesine_rows(nd.parse_prebulten(payload), [], NOW)  # 2,5 gün sonra: 7 günlük ufkun içinde
    assert r["iy"] == o3 and r["iyms"] == o9 and r["oranlar"]["İY/MS 1/1"] == o9[0]


def _git(cwd, *a):
    env = os.environ.copy()
    env["GIT_CONFIG_COUNT"] = "1"
    env["GIT_CONFIG_KEY_0"] = "safe.bareRepository"
    env["GIT_CONFIG_VALUE_0"] = "all"
    return subprocess.run(
        ["git", "-C", str(cwd), *a],
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=env,
    ).stdout.strip()


@pytest.mark.skipif(shutil.which("git") is None, reason="git yok")
def test_git_pull_reports_autostash_conflict(tmp_path, monkeypatch):
    """git, geri konan yerel değişiklik çakışsa da 0 döner; döngü çakışma işaretli dosyayla sürmemeli."""
    mod = _mod()
    origin, work, other = tmp_path / "origin.git", tmp_path / "work", tmp_path / "other"
    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(origin)], check=True)
    for d in (work, other):
        subprocess.run(["git", "clone", "-q", str(origin), str(d)], check=True, capture_output=True)
        _git(d, "config", "user.email", "t@example.com")
        _git(d, "config", "user.name", "t")
        _git(d, "checkout", "-q", "-B", "main")
    (work / "a.txt").write_text("bir\n")
    _git(work, "add", "a.txt")
    _git(work, "commit", "-q", "-m", "ilk")
    _git(work, "push", "-q", "origin", "main")
    _git(other, "pull", "-q", "origin", "main")
    (other / "a.txt").write_text("uzak\n")
    _git(other, "commit", "-q", "-am", "uzak")
    _git(other, "push", "-q", "origin", "main")
    monkeypatch.setattr(mod, "ROOT", work)
    (work / "a.txt").write_text("yerel\n")
    assert "a.txt" in mod.git_pull(push=True)


@pytest.mark.skipif(shutil.which("git") is None, reason="git yok")
def test_git_push_commits_only_record_and_survives_race(tmp_path, monkeypatch):
    mod = _mod()
    origin = tmp_path / "origin.git"
    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(origin)], check=True)
    work, other = tmp_path / "work", tmp_path / "other"
    for d in (work, other):
        subprocess.run(["git", "clone", "-q", str(origin), str(d)], check=True, capture_output=True)
        _git(d, "config", "user.email", "t@example.com")
        _git(d, "config", "user.name", "t")
        _git(d, "checkout", "-q", "-B", "main")
    (work / "README").write_text("x\n")
    _git(work, "add", "README")
    _git(work, "commit", "-q", "-m", "ilk")
    _git(work, "push", "-q", "origin", "main")
    _git(other, "pull", "-q", "origin", "main")
    (work / "yerel.txt").write_text("commit edilmemiş\n")  # kullanıcının başka değişikliği: commit'e girmez
    monkeypatch.setattr(mod, "ROOT", work)

    a = NK.Ayna(work / "data" / "nesine_kayit", NOW)
    a.ekle([_row(NOW)])
    assert mod.git_gonder(NOW) == "gönderildi"
    msg = _git(origin, "log", "-1", "--format=%s", "main")
    assert msg.startswith("data(nesine-kayit): ") and "[skip ci]" in msg
    assert _git(origin, "show", "--name-only", "--format=", "main") == "data/nesine_kayit/2026-12/2026-12-12.jsonl"
    assert mod.git_gonder(NOW) == "değişiklik yok"

    # Araya başka iş commit attı (GitHub'ın saatlik işi): rebase ile alınır, gönderim yine olur.
    (other / "data").mkdir()
    (other / "data" / "baska.txt").write_text("y\n")
    _git(other, "pull", "-q", "origin", "main")
    _git(other, "add", "data/baska.txt")
    _git(other, "commit", "-q", "-m", "github işi")
    _git(other, "push", "-q", "origin", "main")
    a.ekle([_row(NOW + dt.timedelta(minutes=10), ms1=2.2)])
    assert mod.git_gonder(NOW) == "gönderildi"
    log = _git(origin, "log", "--format=%s", "main").splitlines()
    assert log[0].startswith("data(nesine-kayit)") and log[1] == "github işi"
    assert (work / "yerel.txt").exists() and "yerel.txt" not in _git(origin, "ls-tree", "-r", "--name-only", "main")

    # Ek veri klasörü (data/ev_toplama) aynı commit'e girer.
    (work / "data" / "ev_toplama" / "nesine_sonuc" / "2026-12").mkdir(parents=True)
    (work / "data" / "ev_toplama" / "nesine_sonuc" / "2026-12" / "2026-12-12.jsonl").write_text("{}\n")
    assert mod.git_gonder(NOW) == "gönderildi"
    assert _git(origin, "show", "--name-only", "--format=", "main") == \
        "data/ev_toplama/nesine_sonuc/2026-12/2026-12-12.jsonl"

    # Elle yapılmış, gönderilmemiş başka commit varsa hiçbir şey gönderilmez.
    onceki = _git(origin, "rev-parse", "main")
    (work / "kod.py").write_text("print(1)\n")
    _git(work, "add", "kod.py")
    _git(work, "commit", "-q", "-m", "elle")
    a.ekle([_row(NOW + dt.timedelta(minutes=20), ms1=2.3)])
    sonuc = mod.git_gonder(NOW)
    assert sonuc.startswith("gönderilmedi") and "kod.py" in sonuc
    assert _git(origin, "rev-parse", "main") == onceki

    # Başka dalda: göndermez.
    _git(work, "checkout", "-q", "-b", "deneme")
    assert mod.git_gonder(NOW).startswith("gönderilmedi")


@pytest.mark.skipif(shutil.which("git") is None, reason="git yok")
def test_run_once_with_push_writes_mirror_and_status(tmp_path, monkeypatch):
    mod = _mod()
    calls = []
    monkeypatch.setattr(mod, "git_pull", lambda push: calls.append(push))
    monkeypatch.setattr(mod, "git_gonder", lambda now: "gönderildi")
    monkeypatch.setattr(mod, "ek_toplama", lambda now: "ek veri: test")
    payload = {"sg": {"EA": [{"TYPE": 1, "C": 101, "HN": "Galatasaray", "AN": "Fenerbahçe", "LN": "Süper Lig",
                              "ESD": "2026-12-12T20:00:00",
                              "MA": [{"MTID": 1, "MS": 1, "OCA": [{"N": 1, "O": 2.3}, {"N": 2, "O": 3.4},
                                                                  {"N": 3, "O": 2.9}]}]}]}}
    args = argparse.Namespace(kok=tmp_path / "kayit", defter=tmp_path / "defter", ufuk=168, keskin=False,
                              git_pull=False, git_push=True)
    ayna = NK.Ayna(tmp_path / "git", NOW)
    out = mod.run_once(args, mod.Recorder(args.kok), now=NOW, payload=payload, ayna=ayna)
    assert calls == [True] and out["git"] == "gönderildi" and out["git_satir"] == 1
    d = NK.durum_oku(tmp_path / "git")
    assert d["son_tur_utc"] == IK.iso(NOW) and d["yakin"] == [101] and d["mac"] == 1


def test_single_instance_lock(tmp_path):
    mod = _mod()
    first = mod.tek_kopya(tmp_path / ".kilit")
    assert first is not None
    assert mod.tek_kopya(tmp_path / ".kilit") is None
    first.close()
    assert mod.tek_kopya(tmp_path / ".kilit") is not None


def test_loop_restarts_itself_when_code_changes(tmp_path, monkeypatch):
    mod = _mod()
    imzalar = iter(["a", "a", "b"])  # başlangıç, 1. tur sonrası (aynı), 2. tur sonrası (git pull kodu değiştirdi)
    monkeypatch.setattr(mod, "kod_imzasi", lambda: next(imzalar))
    turlar = []
    monkeypatch.setattr(mod, "run_once", lambda args, rec, ayna=None: turlar.append(1) or {"baslamalar": []})
    monkeypatch.setattr(mod.time, "sleep", lambda s: None)
    baslatilan = []

    def baslat(argv):
        # yeni kopya kilidi alabilmeli: eski kopya bırakmış olmalı
        k = mod.tek_kopya(tmp_path / "kok" / ".kilit")
        baslatilan.append((list(argv), k is not None))
        k.close()
        return True

    monkeypatch.setattr(mod, "yeni_kodla_baslat", baslat)
    argv = ["--dongu", "10", "--git-pull", "--kok", str(tmp_path / "kok")]
    assert mod.main(argv) == 0
    assert len(turlar) == 2 and baslatilan == [(argv, True)]


def test_loop_keeps_running_if_restart_fails(tmp_path, monkeypatch):
    mod = _mod()
    imzalar = iter(["a", "b", "b", "c"])
    monkeypatch.setattr(mod, "kod_imzasi", lambda: next(imzalar))
    turlar = []

    def tur(args, rec, ayna=None):
        turlar.append(1)
        if len(turlar) == 3:
            raise KeyboardInterrupt
        return {"baslamalar": []}

    monkeypatch.setattr(mod, "run_once", tur)
    monkeypatch.setattr(mod.time, "sleep", lambda s: None)
    monkeypatch.setattr(mod, "yeni_kodla_baslat", lambda argv: False)
    assert mod.main(["--dongu", "10", "--git-pull", "--kok", str(tmp_path / "kok")]) == 0
    assert len(turlar) == 3  # başlatılamadı: kilidi geri alıp devam etti, aynı imzada bir daha denemedi
    assert mod.tek_kopya(tmp_path / "kok" / ".kilit") is not None  # çıkınca kilit bırakıldı


def test_watchdog_launch_exits_quietly_when_loop_runs(tmp_path, monkeypatch):
    mod = _mod()
    kok = tmp_path / "kok"
    calisan = mod.tek_kopya(kok / ".kilit")  # çalışan döngü
    monkeypatch.setattr(mod, "run_once", lambda *a, **k: (_ for _ in ()).throw(AssertionError("tur çalışmamalı")))
    log = tmp_path / "oran_kaydi.log"
    assert mod.main(["--dongu", "10", "--git-pull", "--kok", str(kok), "--log", str(log)]) == 0
    assert not log.exists()  # bekçi her 10 dakikada bir günlüğe satır yazmaz
    calisan.close()


def test_ek_toplama_reads_child_output_as_utf8(monkeypatch):
    mod = _mod()
    seen = {}

    class R:
        returncode = 0
        stdout = "20:17 TSİ: ek veri: teyit 0, sonuç 3 satır\n"
        stderr = ""

    def run(cmd, **kw):
        seen.update(kw)
        return R()

    monkeypatch.setattr(mod.subprocess, "run", run)
    assert mod.ek_toplama(NOW) == "20:17 TSİ: ek veri: teyit 0, sonuç 3 satır"
    assert seen["env"]["PYTHONIOENCODING"] == "utf-8" and seen["encoding"] == "utf-8"


def test_turkish_output_does_not_crash_on_narrow_console(monkeypatch):
    import io

    mod = _mod()
    dar = io.TextIOWrapper(io.BytesIO(), encoding="cp1252")  # İ yok
    monkeypatch.setattr(mod.sys, "stdout", dar)
    mod.cikti_kodlamasi_guvenli()
    print("20:52 TSİ: Nesine 690 maç", file=dar, flush=True)
    assert "TSİ".encode("utf-8") in dar.buffer.getvalue()


def test_kod_imzasi_reads_git_tree():
    mod = _mod()
    imza = mod.kod_imzasi()
    if imza is not None:  # git'siz ortamda (paket kurulumu) None
        assert len(imza.split()) == len(mod.KOD_YOLLARI)
    # Döngünün içe aktardığı betikler de imzada: değişirlerse döngü yeni kodla başlar.
    assert {"scripts/gunun_maclari.py", "scripts/ileri_kayit.py"} <= set(mod.KOD_YOLLARI)


def test_karne_uses_dense_record_for_nesine_closing(tmp_path):
    led = IK.Ledger(tmp_path / "ileri_kayit")
    ko = "2026-12-10T17:00:00+00:00"
    led.append("tahminler", [{"id": "m", "kickoff_utc": ko, "kayit_utc": "2026-12-10T07:55:00Z"}])
    led.append("sonuclar", [{"id": "m", "kickoff_utc": ko, "ft": [1, 0], "ht": [1, 0]}])
    led.append("secimler", [{"id": "m", "kickoff_utc": ko, "kayit_utc": "2026-12-10T08:00:00+00:00",
                             "tur": "yari_deger", "secim": "İY/MS 1/1", "oran": 4.6, "adil_p": 0.25,
                             "nesine_kod": 7},
                            {"id": "m", "kickoff_utc": ko, "kayit_utc": "2026-12-10T08:00:00+00:00",
                             "tur": "deger", "secim": "MS 1", "oran": 2.4, "adil_p": 0.45, "nesine_kod": 7}])
    # Saatlik kayıt: MS kapanışı 2,30 (16:45). Sık kayıt: 16:57'de 2,20 ve İY/MS.
    led.append("nesine", [{"id": "m", "kickoff_utc": ko, "kayit_utc": "2026-12-10T16:46:00+00:00",
                           "bulten_kickoff_utc": ko, "bulten_gozlem_utc": "2026-12-10T16:45:00Z",
                           "nesine_kod": 7, "oranlar": {"MS 1": 2.3, "MS X": 3.3, "MS 2": 3.1}}])
    mon = dt.datetime(2026, 12, 14, 3, 0, tzinfo=UTC)
    s, e = HK.gecen_hafta(mon)
    v = HK.veri(led)  # sık kayıt yok
    ms = next(p for p in v["degerli"] if p["secim"] == "MS 1")
    assert ms["nesine_kapanis"] == 2.3 and ms["nesine_kaynak"] == "saatlik kayıt"
    assert "Sık kayıt (bilgisayardan, 10 dakikada bir) bu hafta yok" in HK.render(v, s, e, mon)

    a = NK.Ayna(tmp_path / "nesine_kayit", NOW)
    t = dt.datetime(2026, 12, 10, 16, 57, tzinfo=UTC)
    a.ekle([{**_row(t, ms1=2.2, kod=7, ko=ko), "x12": [2.2, 3.4, 3.2], "iyms": [4.0] + IYMS[1:]}])
    v = HK.veri(led)
    ms = next(p for p in v["degerli"] if p["secim"] == "MS 1")
    iyms = next(p for p in v["degerli"] if p["secim"] == "İY/MS 1/1")
    assert ms["nesine_kapanis"] == 2.2 and ms["nesine_kaynak"] == "sık kayıt"
    assert abs(ms["nesine_fark"] - (2.4 / 2.2 - 1)) < 1e-9
    assert iyms["nesine_kapanis"] == 4.0 and iyms["nesine_clv"] is not None
    text = HK.render(v, s, e, mon)
    sec = text.split("## Nesine kapanışına göre")[1].split("\n## ")[0]
    assert "- Bu hafta: 2 seçim;" in sec and "İY/MS: 1 seçim" in sec
    assert "bu hafta 1 maç; ölçülen seçimlerin 2 tanesi bu kayıttan" in sec
    assert "|" not in text


def test_ci_skips_record_pushes_and_gitattributes():
    wf = (ROOT / ".github" / "workflows" / "ci-tests.yml").read_text(encoding="utf-8")
    assert "paths-ignore" in wf and "data/nesine_kayit/**" in wf and "data/ev_toplama/**" in wf
    attrs = (ROOT / ".gitattributes").read_text(encoding="utf-8")
    assert "data/nesine_kayit/** -text" in attrs or "data/nesine_kayit/**/*.jsonl text eol=lf" in attrs


def _ea(kod=101, ms="1", skor_o=9.5, korner_sov="9.5", extra=True):
    ma = [{"MTID": 1, "MS": 1, "OCA": [{"N": 1, "O": 2.3}, {"N": 2, "O": 3.4}, {"N": 3, "O": 2.9}]},
          {"MTID": 43, "MS": 1, "OCA": [{"N": i, "O": o} for i, o in ((1, 3.1), (2, 1.9), (3, 3.6), (4, 9.0))]},
          {"MTID": 205, "MS": 1, "OCA": [{"N": 1, "O": 7.0}, {"N": 3, "O": skor_o}]},
          {"MTID": 216, "SOV": korner_sov, "MS": ms, "OCA": [{"N": 1, "O": 1.85}, {"N": 2, "O": 1.85}]},
          {"MTID": 38, "MS": 1, "OCA": [{"N": 1, "O": "1,72"}, {"N": 2, "O": 1.95}]}]
    if not extra:
        ma = ma[:4]
    return {"TYPE": 1, "C": kod, "HN": "Galatasaray", "AN": "Fenerbahçe", "LN": "Süper Lig",
            "ESD": "2026-12-12T20:00:00", "MA": ma}


def test_all_markets_are_parsed_raw_and_named():
    pz = NK.tum_pazarlar({"sg": {"EA": [_ea(), {**_ea(kod=5), "TYPE": 2}]}})
    assert list(pz) == [101]                                              # yalnız futbol
    p = pz[101]
    assert p["43"] == [3.1, 1.9, 3.6, 9.0] and p["205"] == [7.0, None, 9.5] and p["38"] == [1.72, 1.95]
    assert p["216|9.5"] == [1.85, 1.85]
    assert "216|9.5" not in NK.tum_pazarlar({"sg": {"EA": [_ea(ms="0")]}})[101]  # kapalı pazar alınmaz
    names = NK.adlandir(p)
    assert names["Toplam Gol Aralığı: 0-1 Gol"] == 3.1 and names["Toplam Gol Aralığı: 6+ Gol"] == 9.0
    assert names["Maç Skoru: 1-0"] == 7.0 and names["Karşılıklı Gol: Var"] == 1.72
    assert names["9.5 Korner Alt/Üst: Üst"] == 1.85 and names["Maç Sonucu: X"] == 3.4
    assert NK.adlandir({"99999|1.5": [2.0]}) == {"Pazar 99999 (1.5): 1": 2.0}


def test_mirror_writes_only_changed_markets_and_closes(tmp_path):
    a = NK.Ayna(tmp_path, NOW)
    p1 = NK.tum_pazarlar({"sg": {"EA": [_ea()]}})[101]
    assert a.ekle([{**_row(NOW), "p": p1}]) == 1
    assert a.ekle([{**_row(NOW + dt.timedelta(minutes=10)), "p": p1}]) == 0    # hiçbir şey değişmedi
    p2 = NK.tum_pazarlar({"sg": {"EA": [_ea(skor_o=10.0, ms="0")]}})[101]          # skor değişti, korner kapandı
    assert a.ekle([{**_row(NOW + dt.timedelta(minutes=20)), "p": p2}]) == 1     # MS aynı: yalnız pazar farkı
    raw = [json.loads(x) for x in (tmp_path / "2026-12" / "2026-12-12.jsonl").read_text(encoding="utf-8").splitlines()]
    assert len(raw[0]["p"]) == 5 and raw[1]["p"] == {"205": [7.0, None, 10.0], "216|9.5": None}
    # Yeniden başlayınca son durum dosyadan kurulur.
    b = NK.Ayna(tmp_path, NOW + dt.timedelta(hours=1))
    assert b.ekle([{**_row(NOW + dt.timedelta(hours=1)), "p": p2}]) == 0
    by_kod, _ = NK.kapanis(NK.oku(tmp_path))
    assert by_kod[101]["p"] == p2 and "216|9.5" not in by_kod[101]["p"]
    assert NK.adlandir(by_kod[101]["p"])["Maç Skoru: 2-1"] == 10.0


def test_run_once_records_all_markets_unless_main_only(tmp_path, monkeypatch):
    mod = _mod()
    monkeypatch.setattr(mod, "git_pull", lambda push: None)
    monkeypatch.setattr(mod, "git_gonder", lambda now: "gönderildi")
    monkeypatch.setattr(mod, "ek_toplama", lambda now: "ek veri: test")
    yalniz_skor = {**_ea(kod=303), "HN": "Alanya", "AN": "Rize",
                   "MA": [{"MTID": 205, "MS": 1, "OCA": [{"N": 1, "O": 6.5}]}]}  # MS/2,5 yok: yine kaydedilir
    payload = {"sg": {"EA": [{**_ea(), "MA": _ea()["MA"] + [
        {"MTID": 12, "MS": 1, "OCA": [{"N": 1, "O": 1.8}, {"N": 2, "O": 1.95}]},
        {"MTID": 701, "MS": 1, "MN": "Golü Atacak Oyuncu", "OCA": [{"N": 1, "O": 2.5, "ON": "E. Haaland"}]}]},
        yalniz_skor]}}
    for ana, beklenen in ((False, True), (True, False)):
        args = argparse.Namespace(kok=tmp_path / f"k{ana}", defter=tmp_path / "defter", ufuk=168, keskin=False,
                                  git_pull=False, git_push=True, ana_pazar=ana)
        ayna = NK.Ayna(tmp_path / f"git{ana}", NOW)
        mod.run_once(args, mod.Recorder(args.kok), now=NOW, payload=payload, ayna=ayna)
        rows = NK.oku(tmp_path / f"git{ana}")
        assert [r["kod"] for r in rows] == ([101, 303] if beklenen else [101])
        assert ("p" in rows[0]) is beklenen
        if beklenen:
            assert rows[1]["p"] == {"205": [6.5]} and rows[1]["home"] == "Alanya" and "x12" not in rows[1]
            assert rows[0]["ad"] == {"701": {"b": "Golü Atacak Oyuncu", "s": ["E. Haaland"]}}
            assert NK.adlandir(rows[0]["p"], rows[0]["ad"])["Golü Atacak Oyuncu: E. Haaland"] == 2.5
        # Yerel kayıt dosyası tüm pazarları taşımaz (boyut).
        assert '"p"' not in "".join(p.read_text(encoding="utf-8") for p in (tmp_path / f"k{ana}").rglob("*.jsonl"))
    d = NK.durum_oku(tmp_path / "gitFalse")
    assert d["bugun_kb"] >= 0


def _oyuncu_ea(kod=101, mn="Golü Atacak Oyuncu", on=True):
    oca = [{"N": 1, "O": 2.5, **({"ON": "E. Haaland"} if on else {})},
           {"N": 2, "O": 4.1, **({"ON": "C. Palmer"} if on else {})}]
    ma = [{"MTID": 1, "MS": 1, "OCA": [{"N": 1, "O": 2.3}, {"N": 2, "O": 3.4}, {"N": 3, "O": 2.9}]},
          {"MTID": 701, "MS": 1, **({"MN": mn} if mn else {}), "OCA": oca},
          {"MTID": 777, "MS": 1, "OCA": [{"N": 1, "O": 7.5, "ON": "1-0"}, {"N": 2, "O": 9.0, "ON": "2-0"}]}]
    return {"TYPE": 1, "C": kod, "HN": "Man. City", "AN": "Chelsea", "ESD": "2026-12-12T20:00:00", "MA": ma}


def test_unknown_markets_take_names_from_the_bulletin(tmp_path):
    payload = {"sg": {"EA": [_oyuncu_ea()]}}
    ad = NK.pazar_etiketleri(payload)[101]
    assert "1" not in ad                                             # tabloda olan pazarın adı yazılmaz
    assert ad["701"] == {"b": "Golü Atacak Oyuncu", "s": ["E. Haaland", "C. Palmer"]}
    assert ad["777"] == {"s": ["1-0", "2-0"]}                          # adı tabloda, sonuçları bültende
    p = NK.tum_pazarlar(payload)[101]
    names = NK.adlandir(p, ad, ogrenilen={})
    assert names["Golü Atacak Oyuncu: E. Haaland"] == 2.5 and names["Maç Skoru: 2-0"] == 9.0
    assert names["Maç Sonucu: 1"] == 2.3
    assert NK.adsiz(p, ad, {}) == set()
    # Sonuç adı yoksa öğrenilen pazar adı ve sıra numarası; hiç ad yoksa "Pazar <MTID>" ve adsiz listesi.
    assert NK.adlandir({"701": [2.5]}, ogrenilen={"701": "Golü Atacak Oyuncu"}) == {"Golü Atacak Oyuncu: 1": 2.5}
    assert NK.adlandir({"999|1.5": [2.0]}, ogrenilen={}) == {"Pazar 999 (1.5): 1": 2.0}
    assert NK.adsiz({"999|1.5": [2.0], "1": [2.0, 3.0, 4.0]}, None, {}) == {"999"}


def test_names_are_recorded_once_per_day_and_learned(tmp_path):
    a = NK.Ayna(tmp_path, NOW)
    payload = {"sg": {"EA": [_oyuncu_ea()]}}
    p, ad = NK.tum_pazarlar(payload)[101], NK.pazar_etiketleri(payload)[101]
    assert a.ekle([{**_row(NOW), "p": p, "ad": ad}]) == 1
    assert a.ekle([{**_row(NOW + dt.timedelta(minutes=10)), "p": p, "ad": ad}]) == 0   # değişmeyen ad yazılmaz
    assert json.loads((tmp_path / NK.PAZAR_ADLARI).read_text(encoding="utf-8")) == {"701": "Golü Atacak Oyuncu"}
    ad2 = {**ad, "701": {"b": "Golü Atacak Oyuncu", "s": ["E. Haaland", "C. Palmer", "P. Foden"]}}
    assert a.ekle([{**_row(NOW + dt.timedelta(minutes=20)), "p": p, "ad": ad2}]) == 1
    raw = [json.loads(x) for x in (tmp_path / "2026-12" / "2026-12-12.jsonl").read_text(encoding="utf-8").splitlines()]
    assert set(raw[0]["ad"]) == {"701", "777"} and set(raw[1]["ad"]) == {"701"}
    by_kod, _ = NK.kapanis(NK.oku(tmp_path))
    assert by_kod[101]["ad"]["701"]["s"][2] == "P. Foden"
    assert NK.adlandir(by_kod[101]["p"], by_kod[101]["ad"])["Golü Atacak Oyuncu: C. Palmer"] == 4.1
    # Ertesi gün maçın ilk satırı bütün adları yeniden taşır; yeniden başlayan kayıt adları dosyadan kurar.
    ertesi = NOW + dt.timedelta(days=1)
    b = NK.Ayna(tmp_path, ertesi)
    assert b.ekle([{**_row(ertesi), "p": p, "ad": ad2}]) == 1
    son = [json.loads(x) for x in (tmp_path / "2026-12" / "2026-12-13.jsonl").read_text(encoding="utf-8").splitlines()]
    assert set(son[0]["ad"]) == {"701", "777"}
    assert b.ekle([{**_row(ertesi + dt.timedelta(minutes=10)), "p": p, "ad": ad2}]) == 0


def test_unnamed_markets_are_listed_in_status(tmp_path):
    a = NK.Ayna(tmp_path, NOW)
    payload = {"sg": {"EA": [_oyuncu_ea(mn=None, on=False)]}}
    p, ad = NK.tum_pazarlar(payload)[101], NK.pazar_etiketleri(payload).get(101)
    a.ekle([{**_row(NOW), "p": p, "ad": ad}])
    a.durum_yaz(NOW, [], 0)
    assert NK.durum_oku(tmp_path)["adsiz_pazarlar"] == ["701"]


def test_fallback_does_not_revive_closed_half_or_total_groups(tmp_path):
    archive = NK.Ayna(tmp_path, NOW)
    initial = _row(NOW)
    tick = NOW + dt.timedelta(minutes=10)
    next_row = {**_row(tick, iyms=False), "iy": None, "ou25": None}
    archive.ekle([initial])
    archive.durum_yaz(NOW, [initial], 1)
    archive.ekle([next_row])
    archive.durum_yaz(tick, [next_row], 1)
    [match] = NK.bulten(tmp_path, tick + dt.timedelta(minutes=1))
    assert set(match["odds"]) == {"MS 1", "MS X", "MS 2"}
    assert "yari_odds" not in match


def test_fallback_demands_last_turn_evidence_before_reusing_unchanged_prices(tmp_path):
    archive = NK.Ayna(tmp_path, NOW)
    initial = _row(NOW)
    archive.ekle([initial])
    tick = NOW + dt.timedelta(hours=1)
    current = _row(tick)
    assert archive.ekle([current]) == 0
    archive.durum_yaz(tick, [current], 1)
    assert NK.bulten(tmp_path, tick)[0]["gozlem_utc"] == IK.iso(tick)
    moved = {**current, "kickoff_utc": "2026-12-12T18:30:00+00:00"}
    # State arrives but its matching price row does not.
    archive.durum_yaz(tick, [moved], 1)
    assert not NK.bulten(tmp_path, tick)


def test_fallback_legacy_state_does_not_refresh_an_unseen_or_future_record(tmp_path):
    archive = NK.Ayna(tmp_path, NOW)
    archive.ekle([_row(NOW)])
    tick = NOW + dt.timedelta(hours=1)
    (tmp_path / NK.DURUM).write_text(json.dumps({"son_tur_utc": IK.iso(tick), "yakin": [101]}), encoding="utf-8")
    assert not NK.bulten(tmp_path, tick)
    assert NK.bulten(tmp_path, tick - dt.timedelta(minutes=1)) is None


def _closing_example():
    pick = {"id": "a", "nesine_kod": 101, "kickoff_utc": "2026-12-12T17:00:00Z",
            "kayit_utc": "2026-12-12T16:00:00Z", "secim": "2.5 Üst", "oran": 2.0}
    row = {"id": "a", "kod": 101, "ko": pick["kickoff_utc"], "t": "2026-12-12T16:54:00Z",
           "ou25": [1.9, 1.9]}
    return pick, row


def test_karne_cannot_revive_market_from_older_dense_or_hourly_quote():
    pick, row = _closing_example()
    closed = {k: v for k, v in row.items() if k != "ou25"} | {"t": "2026-12-12T16:57:00Z"}
    [out] = HK.nesine_kapanis_ekle([pick], [row, closed], [{**row, "t": "2026-12-12T16:55:00Z"}])
    assert "nesine_kapanis" not in out


def test_karne_uses_exact_kickoff_despite_reused_code_and_id():
    pick, row = _closing_example()
    rescheduled = {**row, "ko": "2026-12-13T17:00:00Z", "t": "2026-12-13T16:57:00Z", "ou25": [1.4, 3.2]}
    [out] = HK.nesine_kapanis_ekle([pick], [row, rescheduled], [])
    assert out["nesine_kapanis"] == 1.9


def test_karne_rejects_pre_pick_and_marks_distant_quote_only_as_observation():
    pick, row = _closing_example()
    [out] = HK.nesine_kapanis_ekle([pick], [{**row, "t": pick["kayit_utc"]}], [])
    assert "nesine_son_gozlem_orani" not in out
    [out] = HK.nesine_kapanis_ekle([pick], [{**row, "t": "2026-12-12T16:25:00Z"}], [])
    assert "nesine_clv" not in out and out["nesine_son_gozlem_orani"] == 1.9


def test_hourly_close_uses_real_board_time_and_provider_kickoff():
    pick, row = _closing_example()
    hourly = {"id": row["id"], "nesine_kod": row["kod"], "kickoff_utc": row["ko"],
              "bulten_kickoff_utc": row["ko"], "kayit_utc": row["t"],
              "bulten_gozlem_utc": "2026-12-12T15:59:00Z", "oranlar": {"2.5 Üst": 1.9, "2.5 Alt": 1.9}}
    [out] = HK.nesine_kapanis_ekle([pick], [], NK.saatlik_satirlar([hourly]))
    assert "nesine_kapanis" not in out
    [out] = HK.nesine_kapanis_ekle([pick], [], NK.saatlik_satirlar([
        {**hourly, "bulten_gozlem_utc": "2026-12-12T16:50:00Z", "bulten_kickoff_utc": "2026-12-12T17:05:00Z"}]))
    assert "nesine_kapanis" not in out


def test_archive_does_not_merge_compact_groups_from_earlier_snapshot():
    _, row = _closing_example()
    closed = {k: v for k, v in row.items() if k != "ou25"} | {"t": "2026-12-12T16:57:00Z"}
    by_kod, _ = NK.kapanis([row, closed])
    assert "2.5 Üst" not in NK.piyasa(by_kod[101])
