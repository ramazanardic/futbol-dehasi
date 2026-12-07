from typing import get_type_hints
from unittest.mock import Mock

import pytest

import gunluk_kupon as coupon
import gunluk_tahmin as daily
import kupon_politikasi as policy
from quantfoot.coupons import coupon_rules as rules
from quantfoot.data import oddspapi


@pytest.mark.parametrize("exit_code", [0, 3])
def test_day_is_frozen_on_every_validation_path(monkeypatch, tmp_path, exit_code):
    monkeypatch.setattr(coupon, "ROOT", tmp_path)
    monkeypatch.setenv("QUANTFOOT_AI", "chatgbttahmin")
    day = tmp_path / "tahminler" / "chatgbttahmin" / "2026-12-07"
    day.mkdir(parents=True)
    clock = Mock(side_effect=["2026-12-07", "2026-12-08"])
    run, validate = Mock(return_value=exit_code), Mock(return_value=(0, {"ok": True}))
    monkeypatch.setattr(coupon, "betting_day", clock)
    monkeypatch.setattr(coupon.G, "main", run)
    monkeypatch.setattr(coupon, "hard_validate", validate)
    monkeypatch.setattr(coupon, "_print_report", Mock())
    assert coupon.main([]) == (0 if exit_code == 0 else coupon.EXIT_VIOLATION)
    clock.assert_called_once_with()
    run.assert_called_once_with(["--tarih", "2026-12-07", "--ai", "chatgbttahmin"])
    validate.assert_called_once_with(day)


@pytest.mark.parametrize("name", ["ODDSPAPI_KEY", "ODDSPAPI_API_KEY"])
def test_dotenv_key_reaches_odds_client(monkeypatch, tmp_path, name):
    settings = tmp_path / ".env"
    settings.write_text(f"{name}=test-only", encoding="utf-8")
    env = {}
    assert daily.load_env_keys(settings, env) == ["ODDSPAPI_KEY"]
    monkeypatch.setenv("ODDSPAPI_KEY", env["ODDSPAPI_KEY"])
    req = Mock(return_value=Mock(status_code=200, json=Mock(return_value=[])))
    monkeypatch.setattr(oddspapi.requests, "get", req)
    assert oddspapi.fetch_oddspapi_references(["2026-12-07"]) == []
    assert req.call_args.kwargs["params"]["apiKey"] == "test-only"


@pytest.mark.parametrize("payload", [None, "unavailable", True, {"fixtures": {"code": "bad"}}, {"data": "bad"}])
def test_odds_provider_rejects_invalid_json_shape(monkeypatch, payload):
    response = Mock(status_code=200, json=Mock(return_value=payload))
    monkeypatch.setattr(oddspapi.requests, "get", Mock(return_value=response))
    parser = Mock(side_effect=AssertionError("invalid input reached parser"))
    monkeypatch.setattr(oddspapi, "parse_oddspapi_fixtures", parser)
    assert oddspapi.fetch_oddspapi_references(["2026-12-07"], api_key="test-only") == []
    parser.assert_not_called()


def test_policy_type_annotations_resolve():
    for fn in (policy._parse_opt_bool, policy._extract_leg_meta, policy._guard_payload):
        assert get_type_hints(fn)


def test_explicit_family_ban_is_enforced(monkeypatch):
    family = "Maç sonucu"
    assert rules.family_allowed(family)
    monkeypatch.setattr(rules, "BANNED_FAMILIES", frozenset({family}))
    assert not rules.family_allowed(family)
    assert rules.family_banned(family, "MS 1")
    assert not rules.family_banned("Alt/Üst", "2.5 Üst")
