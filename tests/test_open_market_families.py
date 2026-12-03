import pytest
from quantfoot.coupons import coupon_rules as R, pazar_politikasi as P

@pytest.mark.parametrize("name", [
    "MS 0", "İY 0", "2Y 0", "ÇŞ 1X", "İY ÇŞ 12", "DEĞİL(MS 1)", "0.5 Alt",
    "İY 1.5 Alt", "KG Var", "KG Yok", "2Y KG Var", "İY KG Var", "İlk Gol Ev",
    "Ev 1.5 Alt", "Ev İY 0.5 Üst", "MS 1 & KG Var", "İY/MS 1/2", "Skor 2-1",
    "İY Skor 0-0", "Hnd(+1) 1", "Tek", "Korner 11.5 Alt", "İY Korner 4.5 Üst", "Kart 3.5 Üst",
])
def test_family_alone_does_not_block_candidate(name):
    assert P.user_removed_reason(name) is None
    assert R.mode_banned_reason(name, banko=True) is None
    assert R.mode_banned_reason(name, banko=False) is None
    assert R.leg_decision({"name": name, "p": .99, "odds": 1.5}).ok


def test_policy_keeps_numeric_gates_and_ignores_categorical_closures():
    data = {"secimler": {"3.5 Alt": {"banko_min_p": .75, "hedef_min_p": .70,
            "kapali_ligler": ["D2"], "yalniz_olculen_lig": True},
            "Korner 11.5 Alt": {"banko_min_p": None, "hedef_min_p": None}}}
    assert P.policy_reason("3,5 Alt", .76, "Almanya 2. Bundesliga", banko=True, policy=data) is None
    assert P.policy_reason("3,5 Alt", .72, banko=True, policy=data)
    assert P.policy_reason("Korner 11.5 Alt", .9, banko=True, policy=data) is None
    assert not R.leg_decision({"name": "KG Var", "p": .99, "odds": 1.19}).ok
    assert not R.leg_decision({"name": "KG Var", "p": .69, "odds": 1.5}).ok


def test_parity_is_adjusted_not_categorically_rejected():
    from quantfoot.markets.market_diagnosis import diagnose_selection
    result = diagnose_selection("Tek", .85, {"reference": "Pinnacle", "league": "İngiltere Premier Lig"})
    assert result.ok and result.residual_adjustment < 0
