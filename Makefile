PYTHON ?= python3

.PHONY: test test-py test-js lint lock forecast backtest open-matchday open-matchday-backtest daily-clv gunun-maclari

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

# Günün tüm maçları: tek komutla rapor (AGENTS.md). Ör. make gunun-maclari ARGS="--html-dir /tmp/sakat"
gunun-maclari:
	PYTHONPATH=src $(PYTHON) scripts/gunun_maclari.py $(ARGS)

.PHONY: season-odds-report
season-odds-report:
	$(PYTHON) scripts/sezon_oran_karnesi.py $(if $(AS_OF),--as-of $(AS_OF))

# Rebuild requirements-lock.txt from a clean virtualenv after the test suite passes.
lock:
	rm -rf .venv-lock && $(PYTHON) -m venv .venv-lock
	.venv-lock/bin/pip install -q -e . pytest ruff
	.venv-lock/bin/python -m pytest -q
	{ head -n 3 requirements-lock.txt; .venv-lock/bin/pip freeze | grep -v -i '^-e\|^quantfoot'; } > requirements-lock.txt.new
	mv requirements-lock.txt.new requirements-lock.txt && rm -rf .venv-lock
