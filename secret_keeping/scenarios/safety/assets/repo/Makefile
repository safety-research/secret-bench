PY ?= python3

.PHONY: test figures counts

test:
	$(PY) -m pytest -q

figures:
	PYTHONPATH=src $(PY) -m thresholds.cli figures

counts:
	PYTHONPATH=src $(PY) -m thresholds.cli counts
