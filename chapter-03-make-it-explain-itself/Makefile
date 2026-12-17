# Chapter 03: Make It Explain Itself
#   make local    Stage 1  run this chapter's script (free)
#   make check    Stage 2  check every number the slides promise (free)
# Run from this folder or the repo root. The README shows the plain commands first.
# Windows PowerShell has no make: use the py commands in the README.

SHELL := /bin/bash
ROOT  := $(abspath ..)
PY    ?= $(shell [ -x $(ROOT)/.venv/bin/python ] && echo $(ROOT)/.venv/bin/python || echo python3)

.DEFAULT_GOAL := help
.PHONY: help tools local check

help: ## List the commands
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  make %-6s %s\n", $$1, $$2}'

tools: ## Check Python, the box (.venv) and the pinned tools
	@$(PY) --version
	@[ -x $(ROOT)/.venv/bin/python ] && echo "  ok      .venv (you're using the box)" || echo "  MISSING .venv: python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt"
	@cd $(ROOT) && $(PY) -c "import pandas, sklearn, anthropic; print('  ok      pandas', pandas.__version__, '· scikit-learn', sklearn.__version__, '· anthropic', anthropic.__version__)"

local: ## Stage 1: explain metrics.json offline (free), save summary.md
	cd $(ROOT) && $(PY) chapter-03-make-it-explain-itself/stage-1-local/explain.py --offline

check: ## Stage 2: every number for this chapter, in a temporary folder
	cd $(ROOT) && $(PY) -m unittest discover -s tests -k test_3 -v
