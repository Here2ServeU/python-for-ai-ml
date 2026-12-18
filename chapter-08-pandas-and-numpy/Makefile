# Chapter 08: Pandas And Numpy
#   make local    Stage 1  profile the data with pandas, save profile.json
#   make check    Stage 2  check every number this chapter promises
# Run from this folder or the repo root. The README shows the plain commands first:
# make is the shortcut, not the lesson. Windows PowerShell has no make: use the py commands.

SHELL := /bin/bash
ROOT  := $(abspath ..)
PY    ?= $(shell [ -x $(ROOT)/.venv/bin/python ] && echo $(ROOT)/.venv/bin/python || echo python3)

.DEFAULT_GOAL := help
.PHONY: help local check

help: ## List the commands
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  make %-6s %s\n", $$1, $$2}'

local: ## Stage 1: profile the data with pandas, save profile.json
	cd $(ROOT) && $(PY) chapter-08-pandas-and-numpy/stage-1-local/explore_data.py

check: ## Stage 2: check this chapter
	cd $(ROOT) && $(PY) check.py 8
