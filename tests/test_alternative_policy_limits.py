import csv

import pytest

from quantfoot.strategy.accumulator_policy import Leg, PolicyConfig, search_target_plan


def test_target_plan_enforces_cash_caps_and_unique_matches():
    legs = [Leg(str(i), "MS 1", 1.55, .73) for i in range(6)]
    cfg = PolicyConfig(max_coupon_odds=19.99, max_stake_frac=.10, max_daily_frac=.30)
    plan = search_target_plan(legs, 500, 1.1, reserve=100, cfg=cfg, n_plans=100, n_sims=200)
    assert plan is not None
    ids = [leg.match_id for c in plan.coupons for leg in c.legs]
    assert len(ids) == len(set(ids))
    assert sum(plan.stakes) <= 150 and max(plan.stakes) <= 50


def _inputs(tmp_path, rows, extra_cols=None):
    f = tmp_path / "legs.csv"
    with f.open("w", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(["match_id", "selection", "odds", "prob", *(extra_cols or ())])
        writer.writerows(rows)
    return f


def test_offline_target_does_not_output_prohibited_banko_coupons(tmp_path, monkeypatch, capsys):
    import sys
    import kupon_politikasi as kp

    f = _inputs(tmp_path, [(f"M{i}", "1.5 Alt", 1.55, .72) for i in range(4)])
    monkeypatch.setattr(sys, "argv", ["kp", "--adaylar", str(f), "--kasa", "500", "--hedef-kat", "2",
                                      "--canli-rezerv", "200", "--gunluk-limit-oran", ".6"])
    kp.main()
    out = capsys.readouterr().out
    assert "maç öncesi bütçe 300 TL" in out
    assert "hedef planı kurulamaz, pay 0 TL" in out
    assert "== hedef kupon" not in out
    assert "kupon başı tavan uygulanmaz" not in out


@pytest.mark.parametrize("odds,prob", [("nan", .8), (1.5, "inf"), (1.5, 1.2)])
def test_bad_csv_values_fail_before_allocating(tmp_path, monkeypatch, capsys, odds, prob):
    import sys
    import kupon_politikasi as kp

    f = _inputs(tmp_path, [("A", "MS 1", odds, prob)])
    monkeypatch.setattr(sys, "argv", ["kp", "--adaylar", str(f), "--kasa", "500"])
    with pytest.raises(SystemExit) as exc:
        kp.main()
    assert exc.value.code == 2
    assert "geçersiz" in capsys.readouterr().err.lower()


def test_positive_target_simulation_reports_actual_limits_and_preserves_reserve_file(tmp_path, monkeypatch, capsys):
    import re
    import sys
    from quantfoot import paths
    import kupon_politikasi as kp

    live_cfg = tmp_path / "canli" / "rezerv.json"
    live_cfg.parent.mkdir()
    live_cfg.write_text('{"canli_rezerv_tl":12}')
    monkeypatch.setattr(paths, "ai_area", lambda: tmp_path)
    monkeypatch.setattr(kp.KM, "open_exposure", lambda area: {})
    monkeypatch.setattr(kp, "risk_lines", lambda *args: [])
    f = _inputs(tmp_path, [(f"M{i}", "MS 1", 1.40, .82, "true", "keskin") for i in range(6)],
                extra_cols=("offered", "tier"))
    monkeypatch.setattr(sys, "argv", ["kp", "--adaylar", str(f), "--kasa", "500", "--hedef-kat", "1.1",
                                      "--canli-rezerv", "100", "--gunluk-limit-oran", ".30", "--kupon-limit-oran", ".10"])
    kp.main()
    out = capsys.readouterr().out
    assert "maç öncesi bütçe 150 TL" in out and "kupon başı tavan 50 TL" in out
    pays = [int(x) for x in re.findall(r"== hedef kupon \d+ — pay (\d+) TL", out)]
    assert pays and max(pays) <= 50 and sum(pays) <= 150
    assert live_cfg.read_text() == '{"canli_rezerv_tl":12}'
