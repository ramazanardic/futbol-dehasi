PYTHON ?= python3

.PHONY: test test-py test-js lint forecast backtest open-matchday open-matchday-backtest daily-clv

test: test-py test-js

test-py:
	$(PYTHON) -m pytest -q

.PHONY: coverage
coverage:
	$(PYTHON) -m pytest -q --cov --cov-report=term:skip-covered --cov-report=html

lint:
	$(PYTHON) -m ruff check src scripts tests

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

.PHONY: season-odds-report
season-odds-report:
	$(PYTHON) scripts/sezon_oran_karnesi.py $(if $(AS_OF),--as-of $(AS_OF))
