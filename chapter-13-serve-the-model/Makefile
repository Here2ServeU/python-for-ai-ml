# Chapter 13: Serve The Model
#   make local    Stage 1  train, gate and save the model to artifacts/
#   make check    Stage 2  check every number this chapter promises
# Run from this folder or the repo root. The README shows the plain commands first:
# make is the shortcut, not the lesson. Windows PowerShell has no make: use the py commands.

SHELL := /bin/bash
ROOT  := $(abspath ..)
PY    ?= $(shell [ -x $(ROOT)/.venv/bin/python ] && echo $(ROOT)/.venv/bin/python || echo python3)

.DEFAULT_GOAL := help
.PHONY: help local check serve

help: ## List the commands
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  make %-6s %s\n", $$1, $$2}'

local: ## Stage 1: train, gate and save the model to artifacts/
	cd $(ROOT) && $(PY) -m fraudkit train

check: ## Stage 2: check this chapter
	cd $(ROOT) && $(PY) check.py 13

serve: ## Start the web API on http://127.0.0.1:8000 (Ctrl + C stops it)
	cd $(ROOT) && $(PY) -m fraudkit serve
