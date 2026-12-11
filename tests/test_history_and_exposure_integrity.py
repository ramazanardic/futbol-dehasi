import json

from quantfoot.evaluation.auto_learn import analyze_settled_history


def test_own_history_counts_same_coupon_once_without_merging_different_quotes(tmp_path):
    own = tmp_path / "tahminler" / "chatgbttahmin"
    day = own / "2026-11-26"
    day.mkdir(parents=True)
    store = {str(i): {"s": {"MS 1": [.7, 1.5, True]}} for i in (1, 2)}
    results = {str(i): {"completed": True, "won": {"MS 1": True}} for i in (1, 2)}
    (day / "takip_kayit.json").write_text(json.dumps(store))
    (day / "takip_sonuc.json").write_text(json.dumps(results))
    ticket = {"nesine_odds": 2.25, "probability": .49,
              "legs": [{"code": 1, "name": "MS 1", "odds": 1.5}, {"code": 2, "name": "MS 1", "odds": 1.5}]}
    for stamp, c in (("1200", ticket), ("1201", {**ticket, "legs": ticket["legs"][::-1]}),
                     ("1202", {**ticket, "nesine_odds": 2.40})):
        (day / f"kupon_2x_{stamp}.json").write_text(json.dumps({"coupons": [c]}))
    values = analyze_settled_history(own)
    assert [c["odds"] for c in values["coupons"]] == [2.25, 2.40]


def test_unknown_and_nonfinite_rows_do_not_bias_learning(tmp_path):
    own = tmp_path / "tahminler" / "chatgbttahmin"
    day = own / "2026-11-26"
    day.mkdir(parents=True)
    store = {"1": {"s": {"MS 1": [.7, 1.5, True], "KG Var": [.8, 1.3, True], "MS 2": ["nan", 2.1, True]}}}
    results = {"1": {"completed": True, "won": {"MS 1": True, "KG Var": None, "MS 2": False}}}
    (day / "takip_kayit.json").write_text(json.dumps(store))
    (day / "takip_sonuc.json").write_text(json.dumps(results))
    assert analyze_settled_history(own)["overall"]["n"] == 1


