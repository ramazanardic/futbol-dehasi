"""Audit regressions: semantic market names, quote identity and coupon bounds."""
import pytest

from quantfoot.coupons.pazar_politikasi import policy_reason
from quantfoot.strategy import kupon_modu as km


def _legs():
    return [
        {"code": i, "match": f"A{i} - B{i}", "name": name, "odds": 1.40, "p": .85,
         "league": "İngiltere Premier Lig", "offered": True, "direct": True, "reference": "Pinnacle"}
        for i, name in enumerate(("MS 1", "2.5 Üst", "İY 0.5 Üst"), 1)
    ]


@pytest.mark.parametrize(("name", "league"), [
    ("Korner 9.50 Ust", "E0"), ("Korner 9.5Üst", "E0"), (" KORNER 9,500ÜST ", "E0"),
    ("3.50 Alt", "D2"), ("3,500Alt", "D2"), ("İY 1,500alt", "E0"),
])
def test_policy_uses_the_same_market_for_equivalent_spellings(name, league):
    legs = _legs()
    legs[0].update(name=name, league=league)
    result = km.guard_legs(legs, at_selection=False)
    assert result.ok


def test_market_without_measured_league_list_keeps_numeric_floor():
    policy = {"secimler": {"3.5 Alt": {"banko_min_p": .75, "yalniz_olculen_lig": True}}}
    assert policy_reason("3.5 Alt", .85, "İngiltere Premier Lig", banko=True, policy=policy) is None
    assert policy_reason("3.5 Alt", .72, "İngiltere Premier Lig", banko=True, policy=policy)


def test_exact_key_is_required_if_supplied():
    legs = _legs()
    legs[0]["key"] = "original"
    bulletin = {leg["code"]: {f"name:{leg['name']}": 1.40} for leg in legs}
    bulletin[1]["different"] = 1.42
    assert not km.guard_legs(legs, offered=km.bulletin_offered(bulletin), at_selection=False).ok
    bulletin[1]["original"] = 1.31
    result = km.guard_legs(legs, offered=km.bulletin_offered(bulletin), at_selection=False)
    assert result.ok
    assert result.total_odds == pytest.approx(1.31 * 1.4 * 1.4)
    del legs[0]["key"]
    assert km.guard_legs(legs, offered=km.bulletin_offered(bulletin), at_selection=False).ok


def test_supplied_bulletin_without_name_or_key_evidence_cannot_confirm_leg():
    legs = _legs()
    bulletin = {leg["code"]: {f"name:{leg['name']}": 1.40} for leg in legs}
    bulletin[1] = {"different": 1.35}
    assert not km.guard_legs(legs, offered=km.bulletin_offered(bulletin), at_selection=False).ok


def test_target_bound_does_not_assume_a_fixed_margin():
    assert km.target_reachable(10, "banko")
    assert km.target_reachable(20, "banko")  # 4 Ara: toplam oran tavanı yok
    assert not km.target_reachable(10, "banko", max_legs=1)
    assert km.target_reachable(10, "banko", max_legs=3)
    assert not km.target_reachable(float("nan"), "banko")


def test_repair_does_not_restore_the_removed_banko_leg_ceiling():
    legs = _legs()
    legs[0]["odds"] = 2.40
    assert km.policy("banko").max_leg_odds is None
    assert km.guard_legs(legs, "banko", at_selection=False).ok
    legs[0]["odds"] = 1.19
    assert not km.guard_legs(legs, "banko", at_selection=False).ok


@pytest.mark.parametrize("mode", km.MODES)
def test_no_mode_accepts_an_empty_coupon(mode):
    result = km.guard_legs([], mode)
    assert not result.ok
    assert result.p_win == 0
    assert result.total_odds == 0


def test_bulletin_cli_validates_saved_keys_against_real_selection_identity(tmp_path, monkeypatch):
    import json
    from types import SimpleNamespace

    import banko_kontrol
    from nesine_global import selection_key
    from quantfoot.data import nesine

    legs = _legs()
    selections = [SimpleNamespace(market_id=i, name=leg["name"], negate=False, odds=1.40)
                  for i, leg in enumerate(legs, 1)]
    events = [SimpleNamespace(code=leg["code"], selections=[selection])
              for leg, selection in zip(legs, selections)]
    for leg, selection in zip(legs, selections):
        leg["key"] = selection_key(selection)
    monkeypatch.setattr(nesine, "fetch_bulletin", lambda: object())
    monkeypatch.setattr(nesine, "parse_bulletin", lambda _raw: events)
    path = tmp_path / "coupon.json"
    args = [str(path), "--bulten", "--maruziyetsiz"]
    path.write_text(json.dumps({"legs": legs}), encoding="utf-8")
    assert banko_kontrol.main(args) == 0

    # The same display name survives, but its original provider key no longer exists.
    selections[0].market_id += 1000
    assert banko_kontrol.main(args) == 1
