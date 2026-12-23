#!/usr/bin/env bash
# Refuse bulky evidence among the staged files. The command in this checkout's own .venv
# is called directly: a `superclaude` on PATH may be older and have no `evidence` command,
# and a plain `uv run` could install packages during a commit.
set -euo pipefail

# This script's checkout, not the current directory's, holds the command to run.
root="$(cd -P "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P)"
cli="$root/.venv/bin/superclaude"

if [ ! -x "$cli" ]; then
  printf 'dev-evidence-guard: no runnable .venv/bin/superclaude in this checkout, so the commit is blocked.\n' >&2
  printf '   Run uv sync in %s, then commit again.\n' "$root" >&2
  exit 2
fi

status=0
PYTHONPATH="$root/src${PYTHONPATH:+:$PYTHONPATH}" "$cli" evidence check --staged || status=$?

# Every non-zero exit blocks. Above 1 the command reached no decision, so say so.
if [ "$status" -gt 1 ]; then
  printf 'dev-evidence-guard: the check reached no decision (exit %s), so the commit is blocked.\n' "$status" >&2
fi
exit "$status"
