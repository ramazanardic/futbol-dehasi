"""Ön yüzün saf işlevleri Node'da, sahte tarayıcı ortamında çalıştırılır (Node yoksa atlanır)."""

from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

import pytest

JS = Path(__file__).resolve().parents[1] / "src" / "quantfoot" / "uygulama" / "arayuz" / "uygulama.js"
pytestmark = pytest.mark.skipif(shutil.which("node") is None, reason="node yok")
SAHTE = """
const sahte = new Proxy(function () {}, { get: (t, k) => k === Symbol.toPrimitive ? () => "" : k === Symbol.iterator ?
  function* () {} : k === "then" ? undefined : sahte, apply: () => sahte, construct: () => sahte, set: () => true });
globalThis.document = sahte; globalThis.window = sahte; globalThis.setInterval = () => 0; globalThis.Node = class {};
"""


def _calistir(govde: str):
    kod = SAHTE + JS.read_text(encoding="utf-8").replace('"use strict";', "") + \
        f"\nprocess.stdout.write(JSON.stringify((() => {{ {govde} }})())); process.exit(0);"
    r = subprocess.run(["node", "-"], input=kod, capture_output=True, text=True, timeout=30, encoding="utf-8")
    assert r.returncode == 0, r.stderr[-800:]
    return json.loads(r.stdout)


def test_gece_yarisindan_sonra_gunler_yer_degistirir():
    gun, bugun, yarin, kalan = _calistir("""
      durum.ekran = "gecmis"; durum.bugun = "2026-12-23"; durum.yarin = "2026-12-24"; durum.gun = "2026-12-23";
      durum.listeler = { "2026-12-23": {}, "2026-12-24": {} };
      gunKontrol(Date.parse("2026-12-23T20:59:00Z")); const once = durum.bugun;
      gunKontrol(Date.parse("2026-12-23T21:01:00Z"));
      return [once + "|" + durum.gun, durum.bugun, durum.yarin, Object.keys(durum.listeler)];""")
    assert (gun, bugun, yarin) == ("2026-12-23|2026-12-24", "2026-12-24", "2026-12-25")
    assert kalan == []  # dünün listesi atılır, bugünkü yeniden istenir


def test_en_net_sonuc_oran_tabanina_uyar():
    sonuc = _calistir("""
      const m = (ad, ms, nesine_ms) => ({ ad, ms, nesine_ms });
      const l = [m("favori", [0.9, 0.07, 0.03], [1.06, 7, 15]), m("oransiz", [0.88, 0.08, 0.04], null),
                 m("orta", [0.15, 0.25, 0.6], [5, 3.2, 1.35])];
      const ad = (t) => { const e = enNetSonuc(l, t); return e && [e.m.ad, e.i]; };
      return [ad(1), ad(1.2), ad(1.5)];""")
    assert sonuc == [["favori", 0], ["orta", 2], None]


def test_en_emin_eski_gol_fiyatini_kullanmaz():
    sonuc = _calistir("""
      const m = (eski_gol_fiyati) => ({ ms: [0.5, 0.3, 0.2], gol_fiyati: true, eski_gol_fiyati, ust25: 0.7, kg: 0.6 });
      return [enEmin(m(false)).ad, enEmin(m(true)).ad];""")
    assert sonuc == ["2,5 Üst", "MS 1"]


def test_fiyat_yasi_acildigi_andan_hesaplanir():
    taze, gecmis, yok = _calistir("""
      const once = new Date(Date.now() - 4 * 3600000).toISOString(), ileri = new Date(Date.now() + 3600000).toISOString();
      const f = { yas_sa: 1.0, alindi_utc: once };
      return [fiyatYasi(f, { baslama_utc: ileri }), fiyatYasi(f, { baslama_utc: once }), fiyatYasi({ yas_sa: null }, {})];""")
    assert taze == pytest.approx(4, abs=0.01) and gecmis == 1.0 and yok is None
