#!/usr/bin/env bash
# The checks of math3-classics. CI runs this script, and each author runs it before a pull request.
set -euo pipefail
cd "$(dirname "$0")/.."

step() { printf '\n== %s\n' "$*"; }

step "programs: style"
uv run --locked ruff check
uv run --locked ruff format --check

step "programs: tests"
uv run --locked pytest

step "catalogue"
uv run --locked mcl catalogue check

step "rights"
uv run --locked mcl gate
uv run --locked mcl status

step "texts"
uv run --locked mcl check

step "documents"
uv run --locked mcl docs check

printf '\nci: all checks passed\n'
