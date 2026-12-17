# Python for AI/ML: top-level commands.
# Each chapter has its own Makefile (make local / make check).
# Windows PowerShell has no make: use the py commands in each README.

SHELL    := /bin/bash
PY       ?= $(shell [ -x .venv/bin/python ] && echo .venv/bin/python || echo python3)
CHAPTERS := $(sort $(wildcard chapter-*))

.DEFAULT_GOAL := help
.PHONY: help box run check

help: ## List the commands
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  make %-6s %s\n", $$1, $$2}'
	@echo ""
	@echo "  To work on one chapter: cd chapter-01-python-that-runs-anywhere && make help"

box: ## Build the box: .venv with the pinned tools
	python3 -m venv .venv && .venv/bin/pip install -r requirements.txt

run: ## Run the whole course in order (free: Chapter 03 runs --offline)
	@set -e; for c in $(CHAPTERS); do $(MAKE) --no-print-directory -C $$c local; done

check: ## Every number the slides promise, all chapters (the same thing CI runs)
	$(PY) -m unittest discover -s tests -v
