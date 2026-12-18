# Python for AI/ML: top-level shortcuts (Mac, Linux, WSL).
# Each chapter has its own Makefile too (make local / make check).
# Windows PowerShell has no make: use the py commands in each README.

SHELL    := /bin/bash
PY       ?= $(shell [ -x .venv/bin/python ] && echo .venv/bin/python || echo python3)
CHAPTERS := $(sort $(wildcard chapter-*))

.DEFAULT_GOAL := help
.PHONY: help box run check ship clean

help: ## List the commands
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  make %-6s %s\n", $$1, $$2}'
	@echo ""
	@echo "  One chapter:  python3 check.py 3     (or: cd chapter-03-making-decisions && make check)"

box: ## Build the box: .venv with the pinned tools (Chapter 07 explains it)
	python3 -m venv .venv && .venv/bin/pip install -r requirements.txt

run: ## Run every chapter's build, in order (free: Chapter 10 runs --offline)
	@set -e; for c in $(CHAPTERS); do echo "== $$c"; $(MAKE) --no-print-directory -C $$c local; done

check: ## Check every chapter (the same thing CI runs)
	$(PY) check.py all

ship: ## The finished system: train, gate, smoke-test, drift-check (Chapter 14)
	$(PY) -m fraudkit ship

clean: ## Delete the files the course creates (they rebuild in seconds)
	rm -rf artifacts summary.json profile.json metrics.json summary.md tiny_model.joblib tiny_model_card.json
