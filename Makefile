PYTHON ?= python3

.PHONY: test test-py test-js forecast backtest

test: test-py test-js

test-py:
	PYTHONPATH=src $(PYTHON) -m unittest discover -s tests -p "test_world_class_predictor.py" -v
	PYTHONPATH=src $(PYTHON) -m unittest tests/test_audit_hardening.py -v

test-js:
	npm test

forecast:
	PYTHONPATH=src $(PYTHON) scripts/mac_tahmin.py --help

backtest:
	PYTHONPATH=src $(PYTHON) scripts/backtest_karsilastir.py
