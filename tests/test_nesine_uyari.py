"""Anlık Nesine gecikme uyarısı: taze fiyat şartı, iki borsa kuralı, eşik, pencere, tek bildirim, lig dışlama."""

from __future__ import annotations

import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import nesine_uyari as S  # noqa: E402

from quantfoot.evaluation import ileri_kayit as IK  # noqa: E402
from quantfoot.markets import nesine_deger as nd  # noqa: E402
from quantfoot.markets import nesine_uyari as NU  # noqa: E402

NOW = dt.datetime(2026, 12, 12, 14, 0, tzinfo=dt.timezone.utc)
KO = "2026-12-12T17:00:00+00:00"


def _payload(ms=(2.40, 3.40, 3.00), ou=(1.80, 1.95), ko="2026-12-12T20:00:00", league="Süper Lig", code=101):
    return {"sg": {"EA": [{"TYPE": 1, "C": code, "HN": "Galatasaray", "AN": "Fenerbahçe", "LN": league,
                           "ESD": ko,
                           "MA": [{"MTID": 1, "MS": 1, "OCA": [{"N": i + 1, "O": o} for i, o in enumerate(ms)]},
                                  {"MTID": 12, "MS": 1, "OCA": [{"N": 1, "O": ou[0]}, {"N": 2, "O": ou[1]}]}]}]}}


def _ref(source="Smarkets (borsa)", x12=(2.10, 3.60, 3.70), ou=(1.85, 2.02), fetched="2026-12-12T13:55:00+00:00",
         home="Galatasaray", away="Fenerbahce"):
    return {"source": source, "home": home, "away": away, "kickoff_utc": KO, "fetched_utc": fetched,
            "x12": list(x12), "ou": [2.5, list(ou)]}


def _bulten(**kw):
    return nd.parse_prebulten(_payload(**kw))


def test_alerts_only_above_threshold_with_kelly_amount():
    rows = NU.adaylar(_bulten(), [_ref()], NOW)
    assert [r["selection"] for r in rows] == ["MS 1"]   # 2.40 × ~0.46 − 1 ≈ %10
    r = rows[0]
    assert r["ev"] >= NU.ESIK and r["nesine_odds"] == 2.40 and 0 < r["miktar_pay"] <= 0.02
    assert r["code"] == 101 and r["sharp_n"] == 1
    # Eşik %4: %2-%4 arası fark uyarı değildir (değer listesine girer ama telefona gitmez).
    fair = nd.devig_power([2.10, 3.60, 3.70])[0]
    odds = round(1.03 / fair, 2)
    assert NU.adaylar(_bulten(ms=(odds, 3.40, 3.00)), [_ref()], NOW) == []


def test_stale_sharp_price_never_alerts():
    old = _ref(fetched="2026-12-12T13:20:00+00:00")  # 40 dk önce
    assert NU.adaylar(_bulten(), [old], NOW) == []


def test_both_exchanges_must_confirm_the_edge():
    smarkets = _ref()
    matchbook = _ref(source="Matchbook (borsa)", x12=(2.45, 3.40, 3.00))  # Matchbook farkı doğrulamıyor
    assert NU.adaylar(_bulten(), [smarkets, matchbook], NOW) == []
    both = _ref(source="Matchbook (borsa)", x12=(2.12, 3.60, 3.65))
    [r] = NU.adaylar(_bulten(), [smarkets, both], NOW)
    assert r["sharp_n"] == 2 and "Matchbook" in r["sharp_source"] and "Smarkets" in r["sharp_source"]


def test_window_and_last_minutes_and_excluded_league():
    far = NOW - dt.timedelta(hours=9)  # maç 9 saat sonra: pencere dışı
    assert NU.adaylar(_bulten(), [_ref()], far, pencere_h=8) == []
    soon = dt.datetime(2026, 12, 12, 16, 57, tzinfo=dt.timezone.utc)  # başlamaya 3 dk
    assert NU.adaylar(_bulten(), [_ref(fetched="2026-12-12T16:55:00+00:00")], soon) == []
    assert NU.adaylar(_bulten(), [_ref()], NOW, dislanan={"Süper Lig"}) == []


def test_day_cap_counts_earlier_alerts():
    [r] = NU.adaylar(_bulten(), [_ref()], NOW, gun_kullanilan={"2026-12-12": 0.10})
    assert r["miktar_pay"] == 0.0


def test_message_has_all_fields_and_hidden_marker():
    [r] = NU.adaylar(_bulten(), [_ref()], NOW)
    text = NU.mesaj(r, NOW, "ramazanardic")
    for part in ("@ramazanardic", "Galatasaray - Fenerbahçe", "Süper Lig", "MS 1", "Nesine oranı: 2,40",
                 "Adil oran", "Fark: %", "Önerilen miktar: kasanın %", "20:00 TSİ"):
        assert part in text, part
    assert NU.gonderilmis([text]) == {NU.anahtar(r)}
    assert "<!--" not in NU.mesaj(r, NOW, markdown=False)


def test_key_is_stable_when_odds_change():
    [a] = NU.adaylar(_bulten(), [_ref()], NOW)
    [b] = NU.adaylar(_bulten(ms=(2.55, 3.40, 2.80)), [_ref()], NOW)
    assert NU.anahtar(a) == NU.anahtar(b)


class FakeGH:
    def __init__(self, state="open", comments=()):
        self.state, self.comments, self.posted = state, list(comments), []

    def konu(self, bahset):
        return {"number": 7, "state": self.state}

    def yorumlar(self, number):
        return list(self.comments)

    def yorum(self, number, body):
        self.posted.append(body)
        self.comments.append(body)


def _run(tmp_path, monkeypatch, gh, bulten=None):
    tmp_path.mkdir(parents=True, exist_ok=True)
    b = tmp_path / "b.json"
    b.write_text(json.dumps(bulten or _payload()), encoding="utf-8")
    r = tmp_path / "r.json"
    r.write_text(json.dumps({"references": [_ref()]}), encoding="utf-8")
    monkeypatch.setenv("GH_TOKEN", "x")
    monkeypatch.setenv("GITHUB_REPOSITORY", "o/r")
    monkeypatch.delenv("TELEGRAM_BOT_TOKEN", raising=False)
    monkeypatch.setattr(S, "GitHub", lambda repo, token: gh)
    args = S.build_parser().parse_args(["--bulten", str(b), "--referans", str(r), "--kok", str(tmp_path / "led"),
                                        "--rapor", str(tmp_path / "rap"), "--bahset", "ramazanardic"])
    return S.tur(args, NOW)


def test_one_notification_per_opportunity_and_ledger_row(tmp_path, monkeypatch):
    gh = FakeGH()
    out = _run(tmp_path, monkeypatch, gh)
    assert out["yeni_uyari"] == 1 and len(gh.posted) == 1 and "@ramazanardic" in gh.posted[0]
    [row] = IK.Ledger(tmp_path / "led").read("uyari")
    assert row["tur"] == "uyari" and row["secim"] == "MS 1" and row["bildirim"] == ["github"]
    assert row["lig_adi"] == "Süper Lig" and row["anahtar"] == NU.anahtar({**row, "code": 101, "selection": "MS 1"})
    # Oran biraz değişti: aynı fırsat, ikinci bildirim yok (defter ve konu işareti).
    out = _run(tmp_path, monkeypatch, gh, _payload(ms=(2.50, 3.40, 2.90)))
    assert out["yeni_uyari"] == 0 and len(gh.posted) == 1
    # Defter silinse bile konudaki işaret tekrarı önler.
    other = FakeGH(comments=gh.posted)
    assert _run(tmp_path / "x", monkeypatch, other)["yeni_uyari"] == 0


def test_closed_issue_stops_notifications_but_keeps_ledger(tmp_path, monkeypatch):
    gh = FakeGH(state="closed")
    out = _run(tmp_path, monkeypatch, gh)
    assert gh.posted == [] and out["kayit"] == 1
    [row] = IK.Ledger(tmp_path / "led").read("uyari")
    assert row["bildirim"] == ["github: konu kapalı"]


def test_failed_post_is_retried_next_round(tmp_path, monkeypatch):
    class Boom(FakeGH):
        def yorum(self, number, body):
            raise RuntimeError("HTTP 502")

    out = _run(tmp_path, monkeypatch, Boom())
    assert out["kayit"] == 0 and out["hata"]
    gh = FakeGH()
    assert _run(tmp_path, monkeypatch, gh)["yeni_uyari"] == 1 and len(gh.posted) == 1


def test_live_round_reads_clock_after_fetching_prices(tmp_path, monkeypatch):
    # Canlı turda borsa fiyatları çekildiği anın saatini taşır; tur saati çekimden önce alınırsa fiyatlar "gelecekte"
    # kalır ve hiç uyarı çıkmazdı.
    real = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
    ko = real + dt.timedelta(hours=3)
    esd = ko.astimezone(NU.TSI).strftime("%Y-%m-%dT%H:%M:%S")
    fetched = real + dt.timedelta(seconds=30)  # fiyat, tur başladıktan sonra çekildi
    live = {**_ref(fetched=fetched.isoformat()), "kickoff_utc": ko.isoformat()}
    monkeypatch.setattr(S, "taze_fiyatlar", lambda pencere: ([live], []))
    b = tmp_path / "b.json"
    b.write_text(json.dumps(_payload(ko=esd)), encoding="utf-8")
    args = S.build_parser().parse_args(["--bulten", str(b), "--kok", str(tmp_path / "led"),
                                        "--rapor", str(tmp_path / "rap"), "--kuru"])
    out = S.tur(args, real)
    assert out["aday"] == 1 and out["yeni_uyari"] == 1


def test_small_clock_skew_is_tolerated_but_future_prices_are_not():
    ahead = _ref(fetched="2026-12-12T14:01:00+00:00")
    assert len(NU.taze([ahead], NOW)) == 1
    far_ahead = _ref(fetched="2026-12-12T14:10:00+00:00")
    assert NU.taze([far_ahead], NOW) == []


def _two_match_payload():
    one = _payload()["sg"]["EA"][0]
    two = {**one, "C": 202, "HN": "Beşiktaş", "AN": "Trabzonspor"}
    return {"sg": {"EA": [one, two]}}


def test_already_sent_alert_does_not_eat_the_day_cap_twice():
    bulten = nd.parse_prebulten(_two_match_payload())
    refs = [_ref(), _ref(home="Besiktas", away="Trabzonspor")]
    rows = NU.adaylar(bulten, refs, NOW)
    assert len(rows) == 2
    sent_key = NU.anahtar(rows[0])
    used = {"2026-12-12": 0.085}  # gönderilen uyarı dahil o güne yazılmış pay
    # Gönderilen uyarı aday listesinde kalırsa kalan %1,5'i yeni uyarıyla paylaşır ve yeni miktar yarıya iner.
    [new] = NU.adaylar(bulten, refs, NOW, gun_kullanilan=used, haric={sent_key})
    assert NU.anahtar(new) != sent_key
    assert new["miktar_pay"] == min(rows[1]["miktar_pay"], 0.015)


def test_round_problems_make_the_step_fail():
    assert S.tur_sorunlari({"keskin": 5, "keskin_hata": ["smarkets: Timeout"]}) == []  # öbür borsa çalıştı
    assert S.tur_sorunlari({"keskin": 0, "keskin_hata": []}) == []  # pencerede maç yok
    assert S.tur_sorunlari({"keskin": 0, "keskin_hata": ["smarkets: x", "matchbook: y"]})
    assert S.tur_sorunlari({"keskin": 3, "keskin_hata": [], "hata": ["github: HTTP 502"]}) == ["github: HTTP 502"]


def test_main_returns_error_when_nesine_unreachable(monkeypatch, capsys):
    def down(*a, **k):
        raise RuntimeError("HTTP 403")

    monkeypatch.setattr(S, "tur", down)
    assert S.main(["--simdi", "2026-12-11T14:00:00+00:00"]) == 1
    assert "::error" in capsys.readouterr().out
    monkeypatch.setattr(S, "tur", lambda args, now: {"keskin": 4, "keskin_hata": [], "aday": 0})
    assert S.main(["--simdi", "2026-12-11T14:00:00+00:00"]) == 0
