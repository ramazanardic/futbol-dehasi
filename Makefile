PYTHON ?= python3

.PHONY: test test-py test-js forecast backtest open-matchday open-matchday-backtest daily-clv

test: test-py test-js

test-py:
	PYTHONPATH=src $(PYTHON) -m unittest discover -s tests -p "test_world_class_predictor.py" -v
	PYTHONPATH=src $(PYTHON) -m unittest tests/test_audit_hardening.py -v
	PYTHONPATH=src $(PYTHON) -m unittest tests/test_daily_clv_loop.py -v

test-js:
	npm test

forecast:
	PYTHONPATH=src $(PYTHON) scripts/mac_tahmin.py --help

backtest:
	PYTHONPATH=src $(PYTHON) scripts/backtest_karsilastir.py

open-matchday:
	PYTHONPATH=src $(PYTHON) scripts/open_matchday_tahmin.py --league $(or $(LEAGUE),TUR_1_super-lig) --limit 10

open-matchday-backtest:
	PYTHONPATH=src $(PYTHON) scripts/open_matchday_tahmin.py --league $(or $(LEAGUE),ENG_1_premier-league) --backtest

daily-clv:
	PYTHONPATH=src $(PYTHON) scripts/gunluk_kalibrasyon_dongusu.py --status
