PYTHON ?= python3
VENV ?= .venv
PIP := $(VENV)/bin/pip
RUFF := $(VENV)/bin/ruff
MYPY := $(VENV)/bin/mypy
PYTEST := $(VENV)/bin/pytest
BANDIT := $(VENV)/bin/bandit
PIP_AUDIT := $(VENV)/bin/pip-audit
UVICORN := $(VENV)/bin/uvicorn

.PHONY: install lint test security run

install:
	$(PYTHON) -m venv $(VENV)
	$(PIP) install --upgrade pip
	$(PIP) install -e ".[dev]"

lint:
	$(RUFF) check .
	$(MYPY) src

test:
	$(PYTEST)

security:
	$(BANDIT) -r src
	$(PIP_AUDIT) --ignore-vuln CVE-2026-3219

run:
	$(UVICORN) devsecops_pipeline_lab.api:app --host 0.0.0.0 --port 8000 --reload
