import gzip
import json

import defter_ekleme_denetimi as D


def _line(mid, **kw):
    return json.dumps({"id": mid, "home": kw.get("home", "A"), "away": kw.get("away", "B"), **kw}).encode() + b"\n"


def test_ekleme_gecer_silme_yakalanir():
    old = {("d", "t"): _line("m1") + _line("m2")}
    assert D.compare(old, {("d", "t"): _line("m1") + _line("m2") + _line("m3")}) == ([], 0)
    errors, _ = D.compare(old, {("d", "t"): _line("m1") + _line("m3")})
    assert errors and "1 satır" in errors[0]
    errors, _ = D.compare(old, {})
    assert errors  # akışın tamamı silindi


def test_sira_degisimi_yakalanir():
    old = {("d", "t"): _line("m1") + _line("m2")}
    errors, _ = D.compare(old, {("d", "t"): _line("m2") + _line("m1")})
    assert errors


def test_kadin_futbolu_satiri_cikarilabilir_ve_crlf_serbest():
    women = _line("w1", home="Arsenal Women", away="Chelsea Women")
    old = {("d", "t"): (_line("m1") + women + _line("m2")).replace(b"\n", b"\r\n")}
    errors, purged = D.compare(old, {("d", "t"): _line("m1") + _line("m2") + _line("m3")})
    assert errors == [] and purged == 1


def test_gz_ve_duz_dosya_tek_akis():
    files = {"data/ileri_kayit/2026-12-12/kor_pazar.jsonl": _line("m3"),
             "data/ileri_kayit/2026-12-12/kor_pazar.jsonl.gz": gzip.compress(_line("m1") + _line("m2")),
             "data/ileri_kayit/2026-12-12/notlar.txt": b"x"}
    streams = D._assemble(files)
    assert streams == {("data/ileri_kayit/2026-12-12", "kor_pazar"): _line("m1") + _line("m2") + _line("m3")}
    # sıkıştırma (düz -> gz) içeriği korursa denetim geçer; gz içinden satır kaybolursa yakalanır
    after = D._assemble({"data/ileri_kayit/2026-12-12/kor_pazar.jsonl.gz":
                         gzip.compress(_line("m1") + _line("m2") + _line("m3"))})
    assert D.compare(streams, after) == ([], 0)
    lost = D._assemble({"data/ileri_kayit/2026-12-12/kor_pazar.jsonl.gz": gzip.compress(_line("m1") + _line("m3"))})
    assert D.compare(streams, lost)[0]
